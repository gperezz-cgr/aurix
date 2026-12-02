#Requires -Version 5.1
<#
.SYNOPSIS
  Instala la skill Aurix en Claude Code y/o Codex.
.EXAMPLE
  ./install.ps1                  # Claude Code y Codex (copia)
  ./install.ps1 -Target claude   # solo Claude Code
  ./install.ps1 -Link            # enlaza al repositorio (para desarrollar)
  ./install.ps1 -Force           # reemplaza una instalación existente
  ./install.ps1 -Uninstall       # desinstala
#>
param(
    [ValidateSet('all', 'claude', 'codex')] [string]$Target = 'all',
    [switch]$Link,
    [switch]$Force,
    [switch]$Uninstall
)
$ErrorActionPreference = 'Stop'

$repo  = $PSScriptRoot
$skill = Join-Path $repo 'skills\aurix'
$agent = Join-Path $repo 'agents\aurix.md'
$claudeHome = Join-Path $HOME '.claude'
$codexHome  = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }

if (-not (Test-Path (Join-Path $skill 'SKILL.md'))) { throw "No encuentro skills\aurix\SKILL.md junto a este script." }

function Remove-Install([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return }
    $item = Get-Item -LiteralPath $path -Force
    if ($item.LinkType) {
        # Enlace o junction: borra solo el enlace, nunca el contenido del repositorio.
        [System.IO.Directory]::Delete($path, $false)
    } elseif ($item.PSIsContainer) {
        Remove-Item -LiteralPath $path -Recurse -Force -Confirm:$false
    } else {
        Remove-Item -LiteralPath $path -Force -Confirm:$false
    }
}

function Install-Skill([string]$dest) {
    if (Test-Path -LiteralPath $dest) {
        if (-not $Force) { Write-Warning "Ya existe $dest — usa -Force para reemplazarlo."; return }
        Remove-Install $dest
    }
    New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
    if ($Link) {
        New-Item -ItemType Junction -Path $dest -Target $skill | Out-Null
        Write-Host "  enlazada  $dest -> $skill"
    } else {
        Copy-Item -LiteralPath $skill -Destination $dest -Recurse
        Get-ChildItem $dest -Recurse -Directory -Filter '__pycache__' | Remove-Item -Recurse -Force -Confirm:$false
        Write-Host "  copiada   $dest"
    }
}

function Install-Agent([string]$dest) {
    if ((Test-Path -LiteralPath $dest) -and -not $Force) { Write-Warning "Ya existe $dest — usa -Force para reemplazarlo."; return }
    New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
    Copy-Item -LiteralPath $agent -Destination $dest -Force
    Write-Host "  copiado   $dest"
}

$targets = if ($Target -eq 'all') { @('claude', 'codex') } else { @($Target) }

foreach ($t in $targets) {
    if ($t -eq 'claude') {
        $s = Join-Path $claudeHome 'skills\aurix'; $a = Join-Path $claudeHome 'agents\aurix.md'
        Write-Host "Claude Code:"
        if ($Uninstall) { Remove-Install $s; Remove-Install $a; Write-Host "  desinstalada" }
        else { Install-Skill $s; Install-Agent $a }
    } else {
        $s = Join-Path $codexHome 'skills\aurix'
        Write-Host "Codex:"
        if ($Uninstall) { Remove-Install $s; Write-Host "  desinstalada" }
        else { Install-Skill $s }
    }
}

if (-not $Uninstall) {
    $py = if (Get-Command python -ErrorAction SilentlyContinue) { 'python' } elseif (Get-Command py -ErrorAction SilentlyContinue) { 'py -3' } else { $null }
    if (-not $py) { Write-Warning "No encontré Python 3: los scripts de Aurix lo necesitan (python.org)." }
    Write-Host ""
    Write-Host "Listo. Reinicia el agente y escribe /aurix (Claude Code) o `$aurix (Codex)."
}
