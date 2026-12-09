param(
    [string]$ProjectPath,
    [switch]$Global
)

$ErrorActionPreference = "Stop"
$source = Join-Path $PSScriptRoot ".claude\skills\prompt-refiner"

if (-not (Test-Path -LiteralPath $source -PathType Container)) {
    throw "Could not find the skill folder: $source"
}

if ($Global -and -not [string]::IsNullOrWhiteSpace($ProjectPath)) {
    throw "Choose either -Global or -ProjectPath, not both."
}
if (-not $Global -and [string]::IsNullOrWhiteSpace($ProjectPath)) {
    throw "Provide -ProjectPath <your-project-folder>, or use -Global for all projects."
}

if ($Global) {
    $destination = Join-Path $HOME ".claude\skills\prompt-refiner"
}
else {
    if (-not (Test-Path -LiteralPath $ProjectPath -PathType Container)) {
        throw "Project folder does not exist: $ProjectPath"
    }
    $destination = Join-Path $ProjectPath ".claude\skills\prompt-refiner"
}

New-Item -ItemType Directory -Force -Path $destination | Out-Null
Get-ChildItem -LiteralPath $source -Force | ForEach-Object {
    Copy-Item -LiteralPath $_.FullName -Destination $destination -Recurse -Force
}

Write-Host "Installed /prompt-refiner to: $destination" -ForegroundColor Green
Write-Host "Start or refresh Claude Code, then run: /prompt-refiner <your request>"
