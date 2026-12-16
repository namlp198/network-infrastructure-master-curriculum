# Mo shell WSL tai thu muc goc repo.
param([string]$Distro = "Ubuntu")
$repo = (Resolve-Path "$PSScriptRoot\..\..").Path
Set-Location $repo
wsl.exe -d $Distro
