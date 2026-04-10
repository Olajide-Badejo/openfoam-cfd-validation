param(
    [Parameter(Mandatory = $true)]
    [string]$CaseDir,

    [switch]$Parallel,

    [switch]$CleanFirst
)

$repoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$targetCase = Resolve-Path (Join-Path $repoRoot $CaseDir) -ErrorAction Stop

if (-not (Test-Path (Join-Path $targetCase "system"))) {
    throw "'$CaseDir' does not look like an OpenFOAM case (missing system/)."
}

$allrun = Join-Path $targetCase "Allrun"
$allrunPar = Join-Path $targetCase "Allrun_par"
$allclean = Join-Path $targetCase "Allclean"

if ($CleanFirst -and (Test-Path $allclean)) {
    Write-Host "Cleaning case first: $CaseDir"
    bash "$allclean"
    if ($LASTEXITCODE -ne 0) {
        throw "Allclean failed with exit code $LASTEXITCODE"
    }
}

if ($Parallel -and (Test-Path $allrunPar)) {
    Write-Host "Running parallel case: $CaseDir"
    bash "$allrunPar"
} elseif (Test-Path $allrun) {
    Write-Host "Running case: $CaseDir"
    bash "$allrun"
} else {
    throw "Neither Allrun_par nor Allrun found in '$CaseDir'."
}

if ($LASTEXITCODE -ne 0) {
    throw "Case run failed with exit code $LASTEXITCODE"
}

Write-Host "Case completed successfully: $CaseDir"
