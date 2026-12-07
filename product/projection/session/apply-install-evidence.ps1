$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$ev = Join-Path $base "evidence"
$prod = Join-Path $base "product"
chcp 65001 | Out-Null
Copy-Item -Force (Join-Path $ws "work\chat-work-install.json") (Join-Path $ev "CHAT-WORK-INSTALL.json")
Copy-Item -Force (Join-Path $ws "work\chat-work-install.json") (Join-Path $base "delivery\CHAT-WORK-INSTALL.json")
Copy-Item -Force (Join-Path $ws "work\product\plugin-dist\pa-ases-blueprint-compiler.zip") (Join-Path $base "delivery\pa-ases-blueprint-compiler.zip")
Copy-Item -Force (Join-Path $ws "work\product\plugin-dist\pa-ases-fde-stack.zip") (Join-Path $base "delivery\pa-ases-fde-stack.zip")
Copy-Item -Force (Join-Path $ws "outputs\work-plugin-mounted.png") (Join-Path $base "delivery\work-plugin-mounted.png")
Set-Location $prod
$env:PYTHONPATH = Join-Path $prod "src"
python (Join-Path $prod "scripts\d-report.py") $prod $ev $ev
