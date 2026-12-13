param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$Version
)

# 用法: .\release.ps1 0.1.1   或   .\release.ps1 v0.1.1
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$tag = if ($Version -like "v*") { $Version } else { "v$Version" }

Write-Host "==> Pushing main ..."
git push

Write-Host "==> Creating tag $tag ..."
git tag $tag

Write-Host "==> Pushing tag $tag ..."
git push origin $tag

Write-Host ""
Write-Host "Done. GitHub Actions will build the exe and publish it at:"
Write-Host "  https://github.com/wenfuture2023/hello-tool/releases/tag/$tag"
