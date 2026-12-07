$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$A = Join-Path $R "PA-ASES_AMBP\revisions\2026.12.05-local.4"
$prod = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION\product"
if (-not (Test-Path (Join-Path $prod "openspec"))) {
  Copy-Item -Recurse -Force (Join-Path $A "openspec") (Join-Path $prod "openspec")
}
New-Item -ItemType Directory -Force -Path (Join-Path $prod "acceptance") | Out-Null
foreach ($f in @("cases.tsv","links.tsv","checkrun-contract.tsv","phase-case-bindings.tsv","pb-negative-alias.tsv","pb-negative-variants.tsv")) {
  Copy-Item -Force (Join-Path $A "acceptance\$f") (Join-Path $prod "acceptance\$f")
}
$spec = (Get-FileHash -Algorithm SHA256 (Join-Path $prod "openspec\changes\build-private-ase-stack\specs\private-engineering\spec.md")).Hash.ToLower()
Write-Output ("spec: " + $spec)
Write-Output ("match: " + ($spec -eq "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c"))
Set-Location $prod
git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "re-import approved openspec and acceptance refs (read-only)"
Write-Output ("head: " + (git rev-parse HEAD))
