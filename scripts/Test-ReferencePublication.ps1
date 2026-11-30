# Read-only closeout check. Compares local files with the last verified Drive readback.
$ErrorActionPreference = 'Stop'
try {
    $referenceRoot = Split-Path -Parent $PSScriptRoot
    $referenceState = Get-Content -LiteralPath (Join-Path $referenceRoot 'tasks/reference-publication.json') -Raw | ConvertFrom-Json
    $referenceExpected = @{
        'README.md' = '1PwPYdXBRWiiXP5evNBguPRalbTIr-uXp'
        'tasks/STATUS.md' = '1NdX4bzaqscTLqlukchaDhOi8Cqa97kvj'
    }
    if ($referenceState.schemaVersion -ne 1 -or $referenceState.files.Count -ne 2) {
        throw 'Publication record is missing or has an unexpected schema.'
    }
    $referencePending = @()
    $referenceSeen = @{}
    foreach ($referenceFile in $referenceState.files) {
        if (-not $referenceExpected.ContainsKey($referenceFile.path) -or
            $referenceSeen.ContainsKey($referenceFile.path) -or
            $referenceExpected[$referenceFile.path] -cne $referenceFile.driveFileId -or
            $referenceFile.sha256 -notmatch '^[0-9a-fA-F]{64}$') {
            throw 'Publication record contains an unexpected file, ID, duplicate or hash.'
        }
        $referenceSeen[$referenceFile.path] = $true
        $referencePath = Join-Path $referenceRoot $referenceFile.path
        $referenceHash = (Get-FileHash -LiteralPath $referencePath -Algorithm SHA256).Hash
        if ($referenceHash -ine $referenceFile.sha256 -or
            (Get-Item -LiteralPath $referencePath).Length -ne $referenceFile.bytes) {
            $referencePending += $referenceFile.path
        }
    }
    if ($referencePending.Count) {
        Write-Output ('Drive publication pending: ' + ($referencePending -join ', ') + ' differ from the last verified Drive readback.')
        exit 1
    }
    Write-Output ('PASS: both reference files match the last verified Drive readback, Publication ' + $referenceState.publication + '.')
    Write-Output 'This local check does not perform a live Drive read or upload.'
    exit 0
} catch {
    Write-Output ('Drive publication pending: ' + $_.Exception.Message)
    exit 1
}
