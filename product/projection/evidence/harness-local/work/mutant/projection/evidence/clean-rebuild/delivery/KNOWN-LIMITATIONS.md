# 已知限制（首版）

1. **正式產品資格**：本版只在 Codex Local 做本地驗收（`TEST_ENV_ONLY`）。正式 verdict 需 `trust-root` 受保護 qualification 具備產品 subject 接縫；目前該接縫尚未由 Owner 核准建立 → 產品資格 `HOLD`。
2. **Chat / Work 私裝**：需 Owner 在對應 APP 的私人安裝介面操作；本輪只完成 Codex Local 端可自動化部分。
3. **真 browser 操作**：P0-31 的 UI 由本機 HTTP 服務提供；沙箱內 socket 被拒時僅能以同一 handler 驗證，真 browser 需在宿主執行。
4. **PoC1 / PoC2（Quant / Semantic）**：設計保留，狀態 `NOT_EXECUTED`；不得視為已合格。
5. **自舉 B5/B6**：僅完成「由 vN 重建 vN+1 發行包」；完整 BX01–10 與乾淨環境重裝尚未執行。
6. **併行（AC08）**：需兩個重疊執行的 disjoint worktree；本輪未取得受保護的 native 併行證據。
