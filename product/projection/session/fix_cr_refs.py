import pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
cr = (ws/"CR-TRUST-ROOT-B6.md").read_text(encoding="utf-8")
cr = cr.replace("| 對應產品候選 | `d3462b8de369a52a2303e08bb022cb99517bbb4a`（`session-2026-12-07-flat-v7`） |",
                "| 對應產品候選 | dispatch 時以 flat 分支 head 指定（`session-2026-12-07-flat-v9` 或後續）；權威值見 `RESULT-MANIFEST.candidate_sha` |")
(ws/"CR-TRUST-ROOT-B6.md").write_text(cr, encoding="utf-8")
act = (ws/"ACTION-REQUIRED-trust-root-b6.md").read_text(encoding="utf-8")
act = act.replace("- 驗收候選：`d3462b8de369a52a2303e08bb022cb99517bbb4a`",
                  "- 驗收候選：flat 分支 head（`session-2026-12-07-flat-v9` 或後續；以下以 `<CAND>` 表示）")
act = act.replace("`candidate_sha=d3462b8de369a52a2303e08bb022cb99517bbb4a`, `scope=product-thin`。",
                  "`candidate_sha=<CAND>`, `scope=product-thin`。")
(ws/"ACTION-REQUIRED-trust-root-b6.md").write_text(act, encoding="utf-8")
cal = (ws/"CANDIDATE-150-CALIBRATION.json").read_text(encoding="utf-8")
cal = cal.replace('"commit": "d3462b8de369a52a2303e08bb022cb99517bbb4a"',
                  '"commit": "session-2026-12-07-flat-v9 head (see run manifest)"')
(ws/"CANDIDATE-150-CALIBRATION.json").write_text(cal, encoding="utf-8")
print("updated")
