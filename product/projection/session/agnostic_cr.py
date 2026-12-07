import pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
for name in ("CR-TRUST-ROOT-B6.md","ACTION-REQUIRED-trust-root-b6.md"):
    p = ws/name
    t = p.read_text(encoding="utf-8")
    t = t.replace("（`session-2026-12-07-flat-v11` 或後續）", "（`session-2026-12-07-flat-*` 的 head；權威值見 dispatch payload 與 manifest）")
    t = t.replace("`session-2026-12-07-flat-v11` 或後續；權威值見 `RESULT-MANIFEST.candidate_sha`", "`session-2026-12-07-flat-*` head；權威值見 `RESULT-MANIFEST.candidate_sha`")
    t = t.replace("flat 分支 head（`session-2026-12-07-flat-v11` 或後續；以下以 `<CAND>` 表示）", "flat 分支 head（`session-2026-12-07-flat-*`；以下以 `<CAND>` 表示）")
    p.write_text(t, encoding="utf-8")
print("agnostic")
