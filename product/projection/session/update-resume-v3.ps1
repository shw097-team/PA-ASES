$ErrorActionPreference = "Stop"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
chcp 65001 | Out-Null
$lines = @(
  "# RESUME · PA-ASES-NATIVE-CONSTRUCTION",
  "",
  "| 欄位 | 值 |",
  "|---|---|",
  "| 受保護 verdict（最新） | run 47824028026：PASS，74/74 檢查，candidate 9e97688 |",
  "| 演進 | 04e3230（9 案）→ a6a7339（53 案）→ **9e97688（73 案）** |",
  "| trust-root | 802447a（73 案 harness） |",
  "| ruleset | 28907936 active（已恢復） |",
  "| 正式覆蓋 | **73/291**；JQ HOLD，僅 RCV 阻斷 |",
  "| D01–D18 | 12 PROVEN、3 PROVEN_LOCAL、4 PARTIAL（Chat/Work 私裝等） |",
  "| 下一步 | 擴充 CTRL01／SRC06 gate 類 harness；Chat/Work 私裝；最終 B7 收件 |",
  "",
  "證據：evidence\QUALIFICATION-B5-V2-FORMAL.json、evidence\qualification-v2\、evidence\JQ-BOUND.json"
)
Set-Content -Encoding UTF8 (Join-Path $base "RESUME.md") ($lines -join "`n")
Write-Output "resume updated"
