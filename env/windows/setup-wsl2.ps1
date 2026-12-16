# Cài WSL2 + Ubuntu (nếu chưa có) rồi cài công cụ lab trong đó.
# Chạy từ thư mục gốc repo:  powershell -ExecutionPolicy Bypass -File env\windows\setup-wsl2.ps1
param([string]$Distro = "Ubuntu")
$ErrorActionPreference = "Stop"
$env:WSL_UTF8 = "1"

$installed = (wsl.exe -l -q) -split "`r?`n" | ForEach-Object { $_.Trim() }
if ($installed -notcontains $Distro) {
    Write-Host "Chua co $Distro. Dang cai (can PowerShell Administrator, co the phai khoi dong lai)..."
    wsl.exe --install -d $Distro
    Write-Host "Tao user Linux trong cua so Ubuntu, roi chay lai script nay."
    exit 0
}

$repo = (Resolve-Path "$PSScriptRoot\..\..").Path
Push-Location $repo
try {
    wsl.exe -d $Distro -- bash env/linux/bootstrap.sh
    if ($LASTEXITCODE -ne 0) { throw "bootstrap.sh loi (ma $LASTEXITCODE)" }
    wsl.exe -d $Distro -- bash env/linux/verify.sh
} finally { Pop-Location }
