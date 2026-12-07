$ErrorActionPreference = "Stop"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
chcp 65001 | Out-Null
$lines = @(
  "# RESUME · PA-ASES-NATIVE-CONSTRUCTION",
  "",
  "| 欄位 | 值 |",
  "|---|---|",
  "| 受保護 verdict（最新） | run 47828031463：PASS，79/79 檢查，candidate dff28599 |",
  "| 演進 | 04e3230（9）→ a6a7339（53）→ 9e97688（73）→ dff28599（78） |",
  "| trust-root | 2eb1f2d（78 案 harness） |",
  "| ruleset | 28907936 active（已恢復） |",
  "| 正式覆蓋 | **78/291**；JQ HOLD，僅 RCV 阻斷 |",
  "| D01–D18 | 14 PROVEN、3 PROVEN_LOCAL、1 PARTIAL（D10 PoC1/2） |",
  "| 私裝 | Chat Blueprint Compiler、Chat FDE Stack、Work FDE Stack 均已掛載並觸發 |",
  "| 下一步 | CTRL01／SRC06 gate 批次擴充；最終交付與 CLOSED 判定 |",
  "",
  "證據：evidence\QUALIFICATION-B4-78-FORMAL.json、evidence\qualification-78\、evidence\CHAT-WORK-INSTALL.json"
)
Set-Content -Encoding UTF8 (Join-Path $base "RESUME.md") ($lines -join "`n")
Write-Output "resume updated"
