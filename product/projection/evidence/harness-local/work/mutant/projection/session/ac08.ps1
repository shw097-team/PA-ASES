$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$base = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$wt = Join-Path $base "worktrees"
$ev = Join-Path $base "evidence"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
chcp 65001 | Out-Null

if (Test-Path $wt) {
  git -C $prod worktree remove --force (Join-Path $wt "a") 2>$null
  git -C $prod worktree remove --force (Join-Path $wt "b") 2>$null
  Remove-Item -Recurse -Force $wt
}
Set-Location $prod
if (Test-Path (Join-Path $prod ".git\MERGE_HEAD")) { git merge --abort }
Set-Content -Encoding UTF8 (Join-Path $prod ".gitignore") "__pycache__/`n*.pyc`n.pytest_cache/`nprivate-data/`ndist/`n"
git rm -r --cached --force --quiet src/pa_ases/__pycache__ 2>$null
git rm -r --cached --force --quiet tests/__pycache__ 2>$null
git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "AC08 hygiene: ignore caches" 2>$null
$tracked = git ls-files | Select-String -Pattern "__pycache__|\.pyc$"
if ($tracked) { throw "pycache still tracked: $tracked" }

New-Item -ItemType Directory -Force -Path $wt | Out-Null
git -C $prod branch -D ac08/a 2>$null
git -C $prod branch -D ac08/b 2>$null
git -C $prod worktree add -b ac08/a (Join-Path $wt "a") HEAD | Out-Null
git -C $prod worktree add -b ac08/b (Join-Path $wt "b") HEAD | Out-Null

$bodyA = '"""AC08 change alpha: revision floor helper (disjoint module)."""' + "`n`n" +
  'def next_revision(current: int, changed: bool) -> int:' + "`n" +
  '    if current < 1:' + "`n" +
  '        raise ValueError("revision floor")' + "`n" +
  '    return current + 1 if changed else current' + "`n"
$testA = 'from pa_ases.ac08_alpha import next_revision' + "`n`n" +
  'def test_next_revision() -> None:' + "`n" +
  '    assert next_revision(1, True) == 2' + "`n" +
  '    assert next_revision(1, False) == 1' + "`n" +
  '    try:' + "`n" +
  '        next_revision(0, True)' + "`n" +
  '    except ValueError:' + "`n" +
  '        pass' + "`n" +
  '    else:' + "`n" +
  '        raise AssertionError("floor not enforced")' + "`n"

$bodyB = '"""AC08 change beta: size limit helper (disjoint module)."""' + "`n`n" +
  'LIMIT = 1048576' + "`n`n" +
  'def within_limit(size: int) -> bool:' + "`n" +
  '    return 0 <= size <= LIMIT' + "`n"
$testB = 'from pa_ases.ac08_beta import LIMIT, within_limit' + "`n`n" +
  'def test_within_limit() -> None:' + "`n" +
  '    assert within_limit(LIMIT) is True' + "`n" +
  '    assert within_limit(LIMIT + 1) is False' + "`n" +
  '    assert within_limit(-1) is False' + "`n"

Set-Content -Encoding UTF8 (Join-Path $wt "a\src\pa_ases\ac08_alpha.py") $bodyA
Set-Content -Encoding UTF8 (Join-Path $wt "a\tests\test_ac08_alpha.py") $testA
Set-Content -Encoding UTF8 (Join-Path $wt "b\src\pa_ases\ac08_beta.py") $bodyB
Set-Content -Encoding UTF8 (Join-Path $wt "b\tests\test_ac08_beta.py") $testB

$worker = Join-Path $PSScriptRoot "ac08-worker.ps1"
$resA = Join-Path $wt "res-a.json"
$resB = Join-Path $wt "res-b.json"
$baseHead = git rev-parse HEAD
$pa = Start-Process pwsh -WindowStyle Hidden -PassThru -ArgumentList @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", $worker, "-Path", (Join-Path $wt "a"), "-Name", "ac08_alpha", "-ResultFile", $resA)
$pb = Start-Process pwsh -WindowStyle Hidden -PassThru -ArgumentList @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", $worker, "-Path", (Join-Path $wt "b"), "-Name", "ac08_beta", "-ResultFile", $resB)
$pa.WaitForExit(); $pb.WaitForExit()
if (-not (Test-Path $resA) -or -not (Test-Path $resB)) { throw "worker result missing" }
$a = Get-Content $resA -Raw -Encoding UTF8 | ConvertFrom-Json
$b = Get-Content $resB -Raw -Encoding UTF8 | ConvertFrom-Json
if ($a.commit -eq $baseHead -or $b.commit -eq $baseHead) { throw "worker produced no commit" }

$overlap = ([datetime]$a.start -lt [datetime]$b.end) -and ([datetime]$b.start -lt [datetime]$a.end)

Set-Location $prod
git merge --no-ff -q -m "AC08 merge A" ac08/a
$mergeA = $LASTEXITCODE
if ($mergeA -ne 0) { git merge --abort; throw "merge A failed" }
git merge --no-ff -q -m "AC08 merge B" ac08/b
$mergeB = $LASTEXITCODE
if ($mergeB -ne 0) { git merge --abort; throw "merge B failed" }
$mergeHead = git rev-parse HEAD

$env:PYTHONPATH = Join-Path $prod "src"
python -m pytest tests -q *>&1 | Tee-Object -FilePath (Join-Path $ev "ac08-regression.txt") | Select-Object -Last 2
$regression = $LASTEXITCODE
$chainRoot = Join-Path $ev "ac08-chain"
python -m pa_ases chain --root $chainRoot --sources (Join-Path $prod "sources.json") | Out-Null
$chainExit = $LASTEXITCODE

$record = [ordered]@{
  kind = "AC08_LOCAL_PARALLEL_EVIDENCE"
  generated_at = (Get-Date).ToString("o")
  worktrees = @((Join-Path $wt "a"), (Join-Path $wt "b"))
  branch_a = @{ commit = $a.commit; exit = $a.exit; start = $a.start; end = $a.end }
  branch_b = @{ commit = $b.commit; exit = $b.exit; start = $b.start; end = $b.end }
  overlapping_execution = $overlap
  merge = @{ a_exit = $mergeA; b_exit = $mergeB; merge_commit = $mergeHead }
  post_merge = @{ pytest_exit = $regression; chain_exit = $chainExit
                  log = "ac08-regression.txt" }
  limitation = "overlap and merge are real; native-subagent identity not established"
  verdict = if ($overlap -and $a.exit -eq 0 -and $b.exit -eq 0 -and $regression -eq 0 -and $chainExit -eq 0) { "PASS_LOCAL" } else { "FAIL" }
}
$record | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "AC08-EVIDENCE.json")
$record | ConvertTo-Json -Depth 4 -Compress
