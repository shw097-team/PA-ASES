$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$base = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$A = Join-Path $R "PA-ASES_AMBP\revisions\2026.12.05-local.4"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
chcp 65001 | Out-Null

# 1. delivery copies + resume
robocopy (Join-Path $prod "delivery") (Join-Path $base "delivery") /E /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy delivery failed" }
$global:LASTEXITCODE = 0

$evidence = Get-Content (Join-Path $ev "B3-EVIDENCE.json") -Raw -Encoding UTF8 | ConvertFrom-Json
Set-Location $prod
git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "finalize product candidate and delivery set" 2>$null
$head = git rev-parse HEAD
$resumeLines = [System.Collections.Generic.List[string]]::new()
$resumeLines.Add("# RESUME · PA-ASES-NATIVE-CONSTRUCTION")
$resumeLines.Add("")
$resumeLines.Add("| 欄位 | 值 |")
$resumeLines.Add("|---|---|")
$resumeLines.Add("| Mission | PA-ASES-NATIVE-CONSTRUCTION（原生 Goal，未完成） |")
$resumeLines.Add("| 基線 A | PA-ASES_AMBP/revisions/2026.12.05-local.4（spec 7e6478…bf15c 已核） |")
$resumeLines.Add("| 工作副本 | _construction/PA-ASES-NATIVE-CONSTRUCTION/product @ " + $head + " |")
$resumeLines.Add("| 唯一清單 | product/openspec/changes/build-private-ase-stack/tasks.md（12 項全未勾） |")
$resumeLines.Add("| 最後合格 candidate | bundle " + $evidence.chain.summary.bundle_digest + " |")
$resumeLines.Add("| 本機驗收 | 9/9 PASS，consumer ACCEPTED，receipt " + $evidence.assurance.receipt_digest + " |")
$resumeLines.Add("| 受保護 verdict | 無（HOLD：trust-root 缺產品 subject 接縫） |")
$resumeLines.Add("| 待對帳效果 | 無（本輪未向 GitHub 派送） |")
$resumeLines.Add("| 剩餘資源 | 額外費用 0；無購買、無延時 |")
$resumeLines.Add("| 下一步（唯一安全動作） | Owner 核准 delivery/CHANGE-REQUEST-product-qualification-seam.md；再私裝 Chat/Work |")
$resumeLines.Add("")
$resumeLines.Add("重跑：powershell -File work\run-b3.ps1（需可寫工作根與 localhost）。")
$resume = ($resumeLines -join "`n")
Set-Content -Encoding UTF8 (Join-Path $base "RESUME.md") $resume

# 2. evidence manifest
$files = Get-ChildItem -Recurse -File $ev | Where-Object { $_.Name -notin @("EVIDENCE-MANIFEST.json") }
$manifest = [ordered]@{
  schema_version = 1
  kind = "EVIDENCE_MANIFEST"
  created_at = (Get-Date).ToString("o")
  files = @($files | ForEach-Object {
    [ordered]@{ path = $_.FullName.Substring($ev.Length + 1).Replace('\','/');
                sha256 = (Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLower();
                bytes = $_.Length }
  })
}
$json = $manifest | ConvertTo-Json -Depth 6
Set-Content -Encoding UTF8 (Join-Path $ev "EVIDENCE-MANIFEST.json") $json

# 3. AMBP entry verifiers (read-only)
$verify = @{}
try { $out = python -B (Join-Path $A "b2\verify-attestation-binding.py") 2>&1; $verify["attestation_binding"] = ($out -join "`n") } catch { $verify["attestation_binding"] = "ERROR $($_.Exception.Message)" }
try { $out2 = python -B (Join-Path $A "evidence\verify-repair.py") --sealed 2>&1; $verify["sealed"] = (($out2 | Select-Object -Last 3) -join "`n") } catch { $verify["sealed"] = "ERROR $($_.Exception.Message)" }
$verify | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $ev "AMBP-ENTRY-VERIFY.json")

# 4. GitHub read-only: does trust-root workflow execute a product subject?
$tokenFile = Join-Path $R "PA-ASES Maker (restricted)_API.txt"
if (-not (Test-Path $tokenFile)) { $tokenFile = Join-Path $R "PA-ASES Maker (restricted).txt" }
$gh = [ordered]@{ checked = $false }
if (Test-Path $tokenFile) {
  $tok = (Get-Content $tokenFile -Raw).Trim()
  $h = @{ Authorization = "Bearer $tok"; "X-GitHub-Api-Version" = "2022-11-28"; Accept = "application/vnd.github.raw+json" }
  try {
    $wf = Invoke-RestMethod -Headers $h -Uri "https://api.github.com/repos/shw097-team/PA-ASES/contents/.github/workflows/qualification.yml?ref=trust-root" -TimeoutSec 30
    $txt = if ($wf -is [string]) { $wf } else { [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($wf.content)) }
    $trigger = Invoke-RestMethod -Headers @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json" } -Uri "https://api.github.com/repos/shw097-team/PA-ASES/contents/.github/workflows/qualification-trigger.yml?ref=main" -TimeoutSec 30
    $trig = if ($trigger -is [string]) { $trigger } else { [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($trigger.content)) }
    $gh = [ordered]@{
      checked = $true
      http = 200
      trust_root_workflow_bytes = $txt.Length
      runs_candidate_pytest = [bool]($txt -match "pytest")
      runs_product_assure = [bool]($txt -match "assure-run|product-subject")
      trigger_bytes = $trig.Length
      dispatch_event = ([regex]::Match($trig, "types:\s*\[([^\]]*)\]")).Groups[1].Value
    }
  } catch {
    $gh = [ordered]@{ checked = $true; error = $_.Exception.Message; http = $_.Exception.Response.StatusCode.value__ }
  }
}
$gh | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $ev "GITHUB-SEAM-CHECK.json")

# 5. private skill install (Codex local)
$skills = Join-Path $env:USERPROFILE ".codex\skills"
New-Item -ItemType Directory -Force -Path $skills | Out-Null
$installed = @()
foreach ($pkg in @("blueprint-compiler", "fde-stack")) {
  $dest = Join-Path $skills ("pa-ases-" + $pkg)
  New-Item -ItemType Directory -Force -Path $dest | Out-Null
  robocopy (Join-Path $prod "packages\$pkg") $dest /E /NFL /NDL /NJH /NJS /NP | Out-Null
  robocopy (Join-Path $prod "core") (Join-Path $dest "core") /E /NFL /NDL /NJH /NJS /NP | Out-Null
  $global:LASTEXITCODE = 0
  $m = Get-Content (Join-Path $prod "packages\$pkg\manifest.json") -Raw -Encoding UTF8 | ConvertFrom-Json
  $ok = $true
  foreach ($f in $m.files) {
    if ($f.path -like "packages/*") {
      $rel = $f.path.Substring(("packages/" + $pkg + "/").Length)
      $target = Join-Path $dest $rel
    } else {
      $target = Join-Path $dest $f.path
    }
    if (-not (Test-Path $target)) { $ok = $false; continue }
    if ((Get-FileHash -Algorithm SHA256 $target).Hash.ToLower() -ne $f.sha256) { $ok = $false }
  }
  $installed += [ordered]@{ skill = "pa-ases-$pkg"; dest = $dest; package_digest = $m.package_digest; readback_ok = $ok }
}
$installed | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $ev "SKILL-INSTALL.json")

[ordered]@{
  head = $head
  evidence_manifest_files = $files.Count
  verify = $verify
  github = $gh
  skills = $installed
} | ConvertTo-Json -Depth 6
