$p = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\product"
Set-Location $p
$env:PYTHONPATH = Join-Path $p "src"
$env:PYTHONUTF8 = "1"
python -m pytest tests -q -rs 2>&1 | Select-Object -Last 6
Write-Output ("commits=" + (git rev-list --count HEAD))
