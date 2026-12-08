# 交付契約

1. **交付物**：正文 ZIP、證據型附錄 ZIP、`governance/manifest.json`、root `ACTIVE-TARGET.json`、`BOOTSTRAP-START.md`。
2. **一致性**：兩 ZIP 解到同一空目錄即為完整快照；`manifest.files` 的 bytes／sha256 必須與解包結果逐一相等；ZIP 內不得有絕對路徑、`..`、重複 member 或 symlink。
3. **可讀回**：交付前必須實際解包並跑 `openspec validate --strict`、比對 spec／design／tasks digest、重算 payload digest。
4. **可恢復**：保留前一版 revision 與其 ZIP；`ACTIVE-TARGET.json` 只指向唯一主用版本；回退只需改回 pointer，不覆寫歷史。
5. **不可交付的狀態**：`PRODUCT_HOLD`、`product_claim = null`、B3–B7 未完成時，不得標示產品可用或已發布。
6. **憑證**：交付包不得含任何 token、私鑰、個人資料或私料；只可含 digest 與非秘密定位。
