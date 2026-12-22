param(
    [string]$ProjectPath,
    [switch]$Global,
    [ValidateSet("all", "prompt-refiner", "app-discovery")]
    [string]$Skill = "all"
)

$ErrorActionPreference = "Stop"

if ($Global -and -not [string]::IsNullOrWhiteSpace($ProjectPath)) {
    throw "Choose either -Global or -ProjectPath, not both."
}
if (-not $Global -and [string]::IsNullOrWhiteSpace($ProjectPath)) {
    throw "Provide -ProjectPath <your-project-folder>, or use -Global for all projects."
}

if ($Global) {
    $skillsRoot = Join-Path $HOME ".claude\skills"
}
else {
    if (-not (Test-Path -LiteralPath $ProjectPath -PathType Container)) {
        throw "Project folder does not exist: $ProjectPath"
    }
    $skillsRoot = Join-Path (Resolve-Path -LiteralPath $ProjectPath).Path ".claude\skills"
}

$skillNames = if ($Skill -eq "all") { @("prompt-refiner", "app-discovery") } else { @($Skill) }
foreach ($skillName in $skillNames) {
    $source = Join-Path $PSScriptRoot ".claude\skills\$skillName"
    if (-not (Test-Path -LiteralPath $source -PathType Container) -or
        -not (Test-Path -LiteralPath (Join-Path $source "SKILL.md") -PathType Leaf)) {
        throw "Could not find the skill folder or SKILL.md: $source"
    }

    $destination = Join-Path $skillsRoot $skillName
    New-Item -ItemType Directory -Force -Path $destination | Out-Null
    Get-ChildItem -LiteralPath $source -Force | ForEach-Object {
        Copy-Item -LiteralPath $_.FullName -Destination $destination -Recurse -Force
    }
    Write-Host "Installed /$skillName to: $destination" -ForegroundColor Green
}

Write-Host "Start or refresh Claude Code to use the installed skill(s)."
