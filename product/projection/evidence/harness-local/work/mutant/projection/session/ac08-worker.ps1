param([string]$Path, [string]$Name, [string]$ResultFile)
$ErrorActionPreference = "Stop"
$start = (Get-Date).ToString("o")
Set-Location $Path
$env:PYTHONPATH = Join-Path $Path "src"
python -m pytest "tests/test_$Name.py" -q *> (Join-Path $Path "worker-$Name.log")
$exit = $LASTEXITCODE
git add -A
git -c user.name="AC08 Worker" -c user.email="ac08@pa-ases.invalid" commit -q -m "AC08 disjoint change: $Name"
$end = (Get-Date).ToString("o")
[pscustomobject]@{
  name = $Name
  exit = $exit
  start = $start
  end = $end
  commit = (git rev-parse HEAD)
} | ConvertTo-Json -Compress | Set-Content -Encoding UTF8 $ResultFile
