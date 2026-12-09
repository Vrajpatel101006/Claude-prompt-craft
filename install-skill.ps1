param(
    [string]$ProjectPath,
    [switch]$Global
)

$ErrorActionPreference = "Stop"
$source = Join-Path $PSScriptRoot ".claude\skills\prompt-refiner"

if (-not (Test-Path -LiteralPath $source -PathType Container)) {
    throw "Could not find the skill folder: $source"
}

if ($Global) {
    $destination = Join-Path $HOME ".claude\skills\prompt-refiner"
}
else {
    if ([string]::IsNullOrWhiteSpace($ProjectPath)) {
        throw "Provide -ProjectPath <your-project-folder>, or use -Global for all projects."
    }
    if (-not (Test-Path -LiteralPath $ProjectPath -PathType Container)) {
        throw "Project folder does not exist: $ProjectPath"
    }
    $destination = Join-Path $ProjectPath ".claude\skills\prompt-refiner"
}

$destinationParent = Split-Path -Parent $destination
New-Item -ItemType Directory -Force -Path $destinationParent | Out-Null
Copy-Item -LiteralPath $source -Destination $destinationParent -Recurse -Force

Write-Host "Installed /prompt-refiner to: $destination" -ForegroundColor Green
Write-Host "Start or refresh Claude Code, then run: /prompt-refiner <your request>"
