param(
    [switch]$SkipTests
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

Write-Host "==> Installing build dependencies ..."
python -m pip install --upgrade pip
python -m pip install pyinstaller pytest

if (-not $SkipTests) {
    Write-Host "==> Running tests ..."
    python -m pytest -q
}

Write-Host "==> Building hello-tool.exe ..."
python -m PyInstaller --onefile --clean --name hello-tool app.py

Write-Host ""
Write-Host "Done: $PSScriptRoot\dist\hello-tool.exe"
