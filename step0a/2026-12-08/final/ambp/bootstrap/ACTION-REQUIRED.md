# ACTION-REQUIRED

**目前：無阻斷。** 主用 = `2026.12.05-local.4`；`AMBP_APPROVED / APPROVED_TARGET`；B1 `B1_PASS_CODEX_LOCAL_CONSTRUCTION`；B2 `FROZEN`；`BOOTSTRAP_READY`；**`CONSTRUCTION_AUTHORIZED`（B3 尚未動工）**；`PRODUCT_HOLD`。

## 交給新 session 的唯一入口

1. 讀 `BOOTSTRAP-START.md`（唯一恢復入口）與 `governance/manifest.json`（唯一清冊）。
2. 依 `openspec/changes/build-private-ase-stack/tasks.md` 的 S01–S12 施工；B3 只跑薄 subset（SRC06:T-E2E/T-NEG/T-RAW、SRC04:P0-01/04/24/31/32/48）。
3. 每切片先由 Bootstrap Protected Qualification（trust-root）驗收，產品 `fde-assure` 建成後才接手。
4. 候選 qualification：Maker 以 `repository_dispatch` 觸發即可，不需 Owner 每輪介入。

## 已知限制（非阻斷）

- Rekor inclusion proof 索引與條目不一致（平台缺陷，已記錄）。
- 更新 `trust-root` 需 Owner 暫時停用 ruleset。
- Chat 為 LIMITED 部署面。
