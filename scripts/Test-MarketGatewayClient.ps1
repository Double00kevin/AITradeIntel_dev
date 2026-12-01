# Isolated fake-adapter checks. No gateway, provider or credential operations.
$ErrorActionPreference = 'Stop'
$client = Join-Path $PSScriptRoot 'Read-MarketGateway.ps1'
$global:i006Calls = [System.Collections.Generic.List[object]]::new()
$global:i006Health = @{ status = 'streaming'; auth = 'ok'; error = $null; stale = $false }
$global:i006ProviderError = $false
function global:node.exe {
    process {
        $mockRequest = $_ | ConvertFrom-Json
        $global:i006Calls.Add($mockRequest.params)
        $global:LASTEXITCODE = 0
        $mockData = if ($mockRequest.params.name -eq 'gateway_health') {
            $global:i006Health
        } else { @{ kind = 'fixture'; data = @{}; receivedAt = 'SYNTHETIC' } }
        $mockResult = if ($global:i006ProviderError -and $mockRequest.params.name -ne 'gateway_health') {
            @{ isError = $true; content = @(@{ type = 'text'; text = 'http-400' }) }
        } else { @{ content = @(@{ type = 'text'; text = ($mockData | ConvertTo-Json -Compress) }) } }
        @{ jsonrpc = '2.0'; id = 1; result = $mockResult } | ConvertTo-Json -Depth 8 -Compress
    }
}
function Assert([bool]$Condition, [string]$Message) { if (-not $Condition) { throw $Message } }
function Assert-Throws([scriptblock]$Body, [string]$Expected) {
    $caught = $false
    try { & $Body | Out-Null } catch { $caught = $true; Assert ($_.Exception.Message -match $Expected) 'Unexpected error class' }
    Assert $caught 'Expected a refused request'
}
try {
    $null = & $client -Action Health
    Assert ($global:i006Calls.Count -eq 1 -and $global:i006Calls[0].name -eq 'gateway_health') 'Health must be market-only'
    $global:i006Calls.Clear()
    $null = & $client -Action Quotes -Symbols @('/NQZ26', '/ESZ26')
    Assert ($global:i006Calls.Count -eq 2 -and $global:i006Calls[1].name -eq 'market_quotes') 'Health must precede quotes'
    Assert ($global:i006Calls[1].arguments.symbols.Count -eq 2) 'Exact dated symbols lost'
    $global:i006Calls.Clear()
    $global:i006Health.error = 'ownership-conflict'
    $global:i006Health.status = 'blocked'
    Assert-Throws { & $client -Action Quotes -Symbols QQQ } 'ownership-conflict'
    Assert ($global:i006Calls.Count -eq 1) 'Blocked gateway must not receive a quote request'
    $global:i006Calls.Clear()
    $global:i006Health.error = $null
    $global:i006Health.status = 'streaming'
    $global:i006Health.auth = 'login-needed'
    Assert-Throws { & $client -Action Quotes -Symbols QQQ } 'not ready'
    Assert ($global:i006Calls.Count -eq 1) 'Expired auth must not open another connection'
    $global:i006Health.auth = 'ok'
    $global:i006Calls.Clear()
    Assert-Throws { & $client -Action Accounts } 'ValidateSet|does not belong|cannot validate'
    Assert ($global:i006Calls.Count -eq 0) 'Account action must be rejected before any adapter call'
    $null = & $client -Action History -Symbols /NQZ26 -StartDate 1794902400000 -EndDate 1794988800000
    Assert ($global:i006Calls[1].arguments.startDate -eq 1794902400000) 'History timestamp changed'
    $global:i006Calls.Clear()
    Assert-Throws { & $client -Action Hours -Date 'not-a-date' } 'YYYY-MM-DD'
    Assert ($global:i006Calls.Count -eq 1) 'Invalid date reached provider'
    $global:i006Calls.Clear()
    $null = & $client -Action Hours -Date '2026-12-01'
    Assert ($global:i006Calls[1].name -eq 'market_hours') 'Hours route mismatch'
    Assert ($global:i006Calls[1].arguments.markets[0] -eq 'equity') 'Unexpected market scope'
    $global:i006Calls.Clear()
    $global:i006ProviderError = $true
    Assert-Throws { & $client -Action Quotes -Symbols QQQ } 'refused: http-400'
    Write-Output 'PASS: 9 synthetic client checks; no network, account, credential or provider calls.'
} finally {
    Remove-Item -LiteralPath Function:\node.exe
    Remove-Variable -Name i006Calls,i006Health,i006ProviderError -Scope Global
}
