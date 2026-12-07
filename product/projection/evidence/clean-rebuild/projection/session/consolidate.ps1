$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$base = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
chcp 65001 | Out-Null

Copy-Item -Force (Join-Path $ws "work\sources.json") (Join-Path $ws "work\product\sources.json")
robocopy (Join-Path $ws "work\product") $prod /E /XD __pycache__ .pytest_cache .git /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy failed" }
$global:LASTEXITCODE = 0
robocopy (Join-Path $ws "work\product\delivery") (Join-Path $base "delivery") /E /NFL /NDL /NJH /NJS /NP | Out-Null
$global:LASTEXITCODE = 0

Set-Location $prod
git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "B4 PoC0 50/50, AC08 local parallel merge, clean rebuild evidence" 2>$null
$head = git rev-parse HEAD

$b3 = Get-Content (Join-Path $ev "B3-EVIDENCE.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$b4 = Get-Content (Join-Path $ev "B4-EVIDENCE.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$ac = Get-Content (Join-Path $ev "AC08-EVIDENCE.json") -Raw -Encoding UTF8 | ConvertFrom-Json

$lines = [System.Collections.Generic.List[string]]::new()
$lines.Add("# RESUME · PA-ASES-NATIVE-CONSTRUCTION")
$lines.Add("")
$lines.Add("| 欄位 | 值 |")
$lines.Add("|---|---|")
$lines.Add("| Mission | PA-ASES-NATIVE-CONSTRUCTION（原生 Goal，未完成） |")
$lines.Add("| 基線 A | PA-ASES_AMBP/revisions/2026.12.05-local.4（spec 7e6478…bf15c 已核） |")
$lines.Add("| 工作副本 | _construction/PA-ASES-NATIVE-CONSTRUCTION/product @ " + $head + " |")
$lines.Add("| 唯一清單 | product/openspec/changes/build-private-ase-stack/tasks.md（12 項全未勾） |")
$lines.Add("| B3 薄鏈 | 9/9 PASS；bundle " + $b3.chain.summary.bundle_digest + "；receipt " + $b3.assurance.receipt_digest + " |")
$lines.Add("| B4 PoC0 | " + $b4.poc0.verdict + " 50/50；receipt " + $b4.poc0.receipt_digest + " |")
$lines.Add("| AC08 | " + $ac.verdict + "：重疊 " + $ac.overlapping_execution + "、merge " + $ac.merge.merge_commit.Substring(0,7) + "、合併後測試/薄鏈 exit " + $ac.post_merge.pytest_exit + "/" + $ac.post_merge.chain_exit + " |")
$lines.Add("| 乾淨重建 | 測試 exit " + $b4.clean_rebuild.pytest_exit + "、薄鏈 exit " + $b4.clean_rebuild.chain_exit + " |")
$lines.Add("| 受保護 verdict | 無（HOLD：trust-root 無產品 subject 接縫，實查 pytest/assure 皆 false） |")
$lines.Add("| 待對帳效果 | 無（未向 GitHub 派送） |")
$lines.Add("| 剩餘資源 | 額外費用 0；無購買、無延時 |")
$lines.Add("| 下一步（唯一安全動作） | Owner 核准 delivery/CHANGE-REQUEST-product-qualification-seam.md，再私裝 Chat/Work |")
$lines.Add("")
$lines.Add("重跑：work\run-b3.ps1、work\run-b4.ps1、work\ac08.ps1（需可寫工作根與 localhost）。")
Set-Content -Encoding UTF8 (Join-Path $base "RESUME.md") ($lines -join "`n")

$files = Get-ChildItem -Recurse -File $ev | Where-Object { $_.Name -ne "EVIDENCE-MANIFEST.json" }
$manifest = [ordered]@{
  schema_version = 1
  kind = "EVIDENCE_MANIFEST"
  created_at = (Get-Date).ToString("o")
  product_head = $head
  files = @($files | ForEach-Object {
    [ordered]@{ path = $_.FullName.Substring($ev.Length + 1).Replace('\','/');
                sha256 = (Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLower();
                bytes = $_.Length }
  })
}
$manifest | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "EVIDENCE-MANIFEST.json")

[ordered]@{ head = $head; b3 = $b3.assurance.verdict; b4 = $b4.poc0.verdict
            ac08 = $ac.verdict; clean = $b4.clean_rebuild; evidence_files = $files.Count } | ConvertTo-Json
