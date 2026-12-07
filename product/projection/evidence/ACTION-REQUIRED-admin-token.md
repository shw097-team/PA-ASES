# ACTION-REQUIRED：管理憑證需 Administration write

## 目前狀態

- 已核准的快轉目標：`tr-product-subject` @ `9467d4c`（9 案受保護 harness）。
- 20 案擴充：`tr-product-subject-b4` @ `760766b`（本地 harness 20/20 PASS，尚未申請核准）。
- 公開候選：`session-2026-12-07-product` @ `facdfde`。
- `trust-root` 仍為 `3f6795b`；ruleset `28907936` 仍 active，未做任何變更。

## 阻斷（實測）

以 `C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt` 呼叫
`PUT /repos/shw097-team/PA-ASES/rulesets/28907936` 回 **403 Resource not accessible
by personal access token**；`GET` 同一端點成功。即該 fine-grained PAT 只有
Administration **read**，沒有 **write**。

## 最小解除（擇一）

### A. 更新既有 PAT（建議）

1. GitHub → Settings → Developer settings → Fine-grained tokens → 找到用於 PA-ASES 的 token。
2. Repository access：保持僅 `PA-ASES`。
3. Permissions → Repository permissions → **Administration: Read and write**。
4. Save；若 token 有到期/重簽，將新值覆寫到同一路徑
   `C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt`。

### B. 改用具 `admin:repo` 的 classic PAT

建立 classic token（repo + admin:repo_hook + workflow），覆寫同一路徑。

### C. 由 Owner 在 UI 操作（需協調兩次）

Settings → Rulesets → `PA-ASES trust root` → Disable；告知我推送；我再請你 Enable。
（保護會在這段期間關閉，不建議。）

## 解除後我會執行

1. `PUT ruleset=enforcement:disabled`，讀回確認。
2. `git push origin 9467d4c:trust-root`（已核准）。
3. `PUT ruleset=enforcement:active`，讀回確認。
4. `repository_dispatch`：`scope=product-thin`、`candidate_sha=facdfde…`。
5. 讀回 `RESULT-MANIFEST.json.product_subject` 與 attestation；B3 正式 verdict 成立後，
   再申請把 trust-root 進到 `760766b`（20 案）以推進 B4。
