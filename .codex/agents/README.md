# 角色契約（非自動載入）

本目錄的 `docs-researcher.toml`、`reviewer.toml` 是角色契約與未來版本相容輸入，不是本機自動 discovery 的證明。

2026-12-09 實測（Codex app 26.1201.5006.0／CLI 0.174.0-alpha.17）：

- `AGENTS.md` 由 workspace 根實際載入（model-visible prompt 可見）。
- 專案層 `.codex/config.toml` 未被載入（故意無效 TOML 不報錯）。
- `.codex/agents/*.toml` 未被專案級 loader 讀取（無效 TOML 不報錯、內容不入 prompt）。
- `multi_agent_v2` feature = false；目前使用原生固定 `spawn_agent` 角色提示。

因此 Main 以派工提示、互斥 write scope 與新上下文 Reviewer 作合法原生替代；不得宣稱角色 TOML 已自動 discovery。
