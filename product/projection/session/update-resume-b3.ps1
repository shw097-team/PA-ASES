$ErrorActionPreference = "Stop"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
chcp 65001 | Out-Null
$lines = @(
  "# RESUME · PA-ASES-NATIVE-CONSTRUCTION",
  "",
  "| 欄位 | 值 |",
  "|---|---|",
  "| 產品候選（公開） | session-2026-12-07-product @ 6a4414b |",
  "| 受保護候選（根層） | session-2026-12-07-flat @ 04e3230 |",
  "| 受保護 verdict | **B3 PASS**（run 47817798586，10/10）＋ **vN+1 PASS**（run 47819543834，54/54） |",
  "| vN → vN+1 | 04e3230 → a6a7339（文件版本歷史；vN 保全） |",
  "| RESULT-MANIFEST | evidence\RESULT-MANIFEST.json（vN+1，sha256 564d8581…c50967） |",
  "| trust-root | 3873e4b（53 案 harness） |",
  "| ruleset | 28907936 active（已恢復） |",
  "| JQ | HOLD；僅 RCV 阻斷（受保護覆蓋 53/291） |",
  "| 下一步 | B6：乾淨重建＋BX01–10；B7：交付／D01–D18 |",
  "",
  "證據：evidence\QUALIFICATION-B3-FORMAL.json、evidence\qualification-flat\、evidence\JQ-BOUND.json"
)
Set-Content -Encoding UTF8 (Join-Path $base "RESUME.md") ($lines -join "`n")
Write-Output "resume updated"
