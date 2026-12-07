import pathlib, shutil
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
wprod = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\product")
for name in ("ACCEPTANCE-REPORT.md","CLOSURE-REPORT.md","KNOWN-LIMITATIONS.md"):
    shutil.copy2(base/"product"/"delivery"/name, wprod/"delivery"/name)
resume = base/"RESUME.md"
resume.write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 受保護 verdict（最新） | run **47834842228**：PASS，product_subject **88/88**，candidate `dff28599` |
| trust-root | `e15c284`（86 案 harness＋驗收器強化）；ruleset `28907936` active |
| 演進 | 9 → 53 → 73 → 78 → **86**（+ observed 凍結重判） |
| 正式覆蓋 | **86/291**；剩餘 205（CTRL01 52、SRC04 54、SRC05 48、SRC06 50、AMBP 1） |
| B5 候選分支 | `tr-product-subject-b4` @ e15c284（已升格為 trust-root） |
| 下一批（已開發、未升格） | 本機工作樹 100 案（+SRC04 Q01/Q05/Q10/Q11/Q12、semantic S03/S05/S06/S09/S10、T14/T26、SRC05 AC-012/T22）＋產品修補（consume 拒空 exact set）；14 案本機全 PASS |
| D01–D18 | 14 PROVEN、3 PROVEN_LOCAL、1 PARTIAL（D10） |
| 私裝 | Chat BP Compiler、Chat FDE Stack、Work FDE Stack 均已掛載並觸發 |
| 下一步 | 把下一批推上候選分支→集中 CR 升格；續補剩餘案例；B7 最終收件→CLOSED |

證據：evidence\\QUALIFICATION-B5-FORMAL-86.json、evidence\\RESULT-MANIFEST-B5.json、evidence\\qualification-b5\\、evidence\\VERIFIER-B5-HARDENING.json、evidence\\CHAT-WORK-INSTALL.json
""", encoding="utf-8")
print("resume written", resume.stat().st_size)
