# 工程契約（B3–B7）

1. **範圍**：只建 `openspec/changes/build-private-ase-stack` 所定產品；不擴張到其他產品、其他 repo 或公開服務。
2. **唯一 Writer**：同一時間只有一個 OpenSpec Writer；`tasks.md` 是唯一可勾的產品狀態。
3. **宿主角色**：施工＝Codex Local（已實測）；獨立驗收＝`trust-root` 受保護 qualification＋平台 attestation；Work＝LIMITED（與 Codex Local 同身分，不可作獨立審查域）；Chat＝LIMITED（無網路、容器內 root、無附件下載、release 未驗）。
4. **變更控制**：改信任根走 CR＋ADR，且只能由 Owner 停用 ruleset 後推送；改 expected／分母一律禁止。
5. **資源**：額外 NT$0；不安裝／更新；最多 3 個活動子代理；同根因最多兩種修補策略。
6. **停止條件**：缺受保護 verdict、缺 freeze、缺授權、或出現未解的產品安全事故 → HOLD，保留現狀與回復步驟。
7. **證據**：每個切片要有 RED、同 Oracle GREEN、原始輸出與 digest；自報狀態不算證據。
