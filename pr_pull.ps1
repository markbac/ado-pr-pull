# Launcher for ado_pr_pull. Usage: .\pr_pull.ps1 <PR URL or number> [options]
$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'

$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) { $python = Get-Command py -ErrorAction SilentlyContinue }
if (-not $python) { Write-Error 'Python 3.9 or later was not found on PATH.'; exit 1 }

& $python.Source (Join-Path $PSScriptRoot 'pr_pull.py') @args
exit $LASTEXITCODE
