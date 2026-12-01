# Market-only client for the existing gateway. Never opens credentials or account profiles.
[CmdletBinding()]
param(
    [ValidateSet('Health', 'Quotes', 'History', 'Hours')][string]$Action = 'Health',
    [string[]]$Symbols,
    [string]$Date,
    [Nullable[long]]$StartDate,
    [Nullable[long]]$EndDate,
    [ValidateRange(1, 30)][int]$Frequency = 1
)
$ErrorActionPreference = 'Stop'
$adapterPath = 'C:\Users\doubl\Projects\SchwabGateway\src\mcp.mjs'
if (-not (Test-Path -LiteralPath $adapterPath -PathType Leaf)) { throw 'Existing market adapter is unavailable.' }
function Invoke-MarketTool([string]$ToolName, [hashtable]$ToolArguments) {
    $request = @{ jsonrpc = '2.0'; id = 1; method = 'tools/call'; params = @{ name = $ToolName; arguments = $ToolArguments } } | ConvertTo-Json -Depth 6 -Compress
    $rawReply = $request | & node.exe $adapterPath
    if ($LASTEXITCODE -ne 0) { throw 'Existing market adapter failed. No fallback connection will be opened.' }
    $reply = $rawReply | ConvertFrom-Json
    if ($reply.error -or $reply.result.isError) { throw ('Market-only request refused: ' + $reply.result.content[0].text) }
    return ($reply.result.content[0].text | ConvertFrom-Json)
}
$health = Invoke-MarketTool 'gateway_health' @{}
if ($Action -eq 'Health') { $health; return }
if ($health.status -eq 'blocked' -or $health.error -or $health.auth -ne 'ok') {
    if ($health.error -eq 'ownership-conflict') {
        throw "Gateway ownership-conflict. The assistant must reset only this chat's JavaScript session using its supported reset tool, then retry health once. Do not stop other applications or change the gateway guard."
    }
    throw ('Gateway is not ready: status=' + $health.status + ', auth=' + $health.auth + ', error=' + $health.error)
}
switch ($Action) {
    'Quotes' {
        if (-not $Symbols -or $Symbols.Count -gt 50) { throw 'Supply 1-50 exact market symbols.' }
        Invoke-MarketTool 'market_quotes' @{ symbols = @($Symbols) }
    }
    'History' {
        if ($Symbols.Count -ne 1) { throw 'History requires one exact symbol.' }
        $historyArguments = @{ symbol = $Symbols[0]; frequencyType = 'minute'; frequency = $Frequency }
        if ($null -ne $StartDate) { $historyArguments.startDate = [long]$StartDate }
        if ($null -ne $EndDate) { $historyArguments.endDate = [long]$EndDate }
        Invoke-MarketTool 'market_history' $historyArguments
    }
    'Hours' {
        if ($Date -notmatch '^\d{4}-\d{2}-\d{2}$') { throw 'Supply a dated YYYY-MM-DD session.' }
        Invoke-MarketTool 'market_hours' @{ markets = @('equity'); date = $Date }
    }
}
