import json, hashlib, pathlib, shutil, datetime
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
evdir = base/"evidence"
proj = base/"product"/"projection"
pairs = [(ws/"work"/"b5-verifier-hardening.json", "VERIFIER-B5-HARDENING.json"),
         (ws/"work"/"CR-TRUST-ROOT-B5.md", "CR-TRUST-ROOT-B5.md"),
         (ws/"work"/"b5-workflow-observed-assert.patch", "b5-workflow-observed-assert.patch")]
for src, name in pairs:
    shutil.copy2(src, evdir/name)
    shutil.copy2(src, proj/"evidence"/name)
man = json.loads((proj/"MANIFEST.json").read_text(encoding="utf-8"))
have = {f["path"] for f in man["files"]}
for src, name in pairs:
    rel = "evidence/" + name
    if rel in have: continue
    data = (proj/rel).read_bytes()
    man["files"].append({"path": rel, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
man["created_at"] = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
(proj/"MANIFEST.json").write_text(json.dumps(man, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
resume = base/"RESUME.md"
resume.write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 受保護 verdict（最新） | run 47828031463：PASS，79/79 檢查，candidate dff28599（78 案 exact-set） |
| 演進 | 04e3230（9）→ a6a7339（53）→ 9e97688（73）→ dff28599（78） |
| trust-root | 2eb1f2d（78 案 harness）：目前生效 |
| B5 候選 | tr-product-subject-b4 @ e15c284（86 案 harness＋驗收器強化；已推、未升格） |
| ruleset | 28907936 active（已恢復） |
| 正式覆蓋 | 78/291 受保護；86/291 待升格；其餘 205 案未實作 |
| D01–D18 | 14 PROVEN、3 PROVEN_LOCAL、1 PARTIAL（D10 PoC1/2） |
| 私裝 | Chat BP Compiler、Chat FDE Stack、Work FDE Stack 均已掛載並觸發 |
| 下一步 | 核准 CR-TRUST-ROOT-B5 快轉 → dispatch 86 案 protected run → CTRL01/SRC04/SRC05/SRC06/AMBP 分批擴充 |

證據：evidence\\QUALIFICATION-B4-78-FORMAL.json、evidence\\qualification-78\\、evidence\\CHAT-WORK-INSTALL.json、evidence\\VERIFIER-B5-HARDENING.json、evidence\\CR-TRUST-ROOT-B5.md
""", encoding="utf-8")
print("manifest entries", len(man["files"]))
