$ErrorActionPreference = "Stop"
$prod = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\product"
Set-Location $prod
$tracked = git ls-files openspec | Select-Object -First 3
Write-Output ("tracked sample: " + ($tracked -join ", "))
git restore --worktree -- openspec acceptance
Write-Output ("tasks.md: " + (Test-Path (Join-Path $prod "openspec\changes\build-private-ase-stack\tasks.md")))
Write-Output ("cases.tsv: " + (Test-Path (Join-Path $prod "acceptance\cases.tsv")))
$spec = (Get-FileHash -Algorithm SHA256 (Join-Path $prod "openspec\changes\build-private-ase-stack\specs\private-engineering\spec.md")).Hash.ToLower()
Write-Output ("spec: " + $spec)
