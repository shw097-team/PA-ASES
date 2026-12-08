# PA-ASES_AMBP 新版 · 新 Session 參照入口

日期：2026-12-08（Asia/Taipei）

## 一句話

新 Session 直接讀 **`PA-ASES_AMBP\ACTIVE-TARGET.json` → `revisions\2026.12.08-local.5-step0a`**。這是本次修補後唯一主用 AMBP；舊 `2026.12.05-local.4` 已移入 `revisions\_archive`，不再作現行規格。

## 1. 新 Session 必讀順序

1. `R\控制包 ＋ 薄 PROMPT\ACTIVE-CONTROL-PACK.md`（r3）
2. `R\控制包 ＋ 薄 PROMPT\ACTIVE-2026.12.08-STEP0A.json`
3. `R\控制包 ＋ 薄 PROMPT\START-HERE-2026-12-08.md`
4. `R\PA-ASES_AMBP\ACTIVE-TARGET.json` → `2026.12.08-local.5-step0a`
5. `R\PA-ASES_AMBP\revisions\2026.12.08-local.5-step0a\BOOTSTRAP-START.md`、`MASTER-BLUEPRINT.md`
6. `...\openspec\changes\build-private-ase-stack\design.md`、`blueprint\03-architecture-contracts.md`、`blueprint\04-implementation-verification.md`
7. `...\governance\manifest.json`、`approval.json`、`target-snapshot.json`
8. `M\STEP0A-REPAIR-2026-12-08\delivery\W0-HANDOFF.md`

## 2. 現行主用 AMBP

| 項目 | 值 |
|---|---|
| revision | `2026.12.08-local.5-step0a` |
| root pointer | `PA-ASES_AMBP\ACTIVE-TARGET.json` |
| canonical spec | `7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c` |
| 分母 | 27 REQ／156 scenarios／291 cases／291 bindings／12 slices |
| manifest | 158／158 members；payload hash 已重算；OpenSpec strict PASS |
| 舊版 | `revisions\_archive\2026.12.05-local.4` |
| 全量備份 | `_backups\PA-ASES_AMBP_pre-2026.12.08-step0a-2001` |

## 3. A01–A08 的實際位置

A01–A08 已套入新 revision：

- `revisions\2026.12.08-local.5-step0a\openspec\changes\build-private-ase-stack\design.md`
- `...\blueprint\03-architecture-contracts.md`
- `...\blueprint\04-implementation-verification.md`

候選來源 `PA-ASES_AMBP\candidates\2026.12.08-STEP0A-r1` 只作 audit／diff，不再是新 Session 的規格入口。

## 4. 使用規則

1. 不讀 root 舊 `_archive\root-pre-local.5-2026.12.08` 作現行規格。
2. 不讀 `revisions\_archive\2026.12.05-local.4` 作現行規格。
3. 不改 canonical spec；A01–A08 是設計／契約細化，原 291 與 expected 不變。
4. 後續修補走原 CR/ADR 與唯一 OpenSpec Writer；不覆寫 ACTIVE-TARGET。
5. W0 先讀回確認，再啟動 W1–W5；產品仍 `PRODUCT_HOLD`。

## 5. 公開鏡像

- `https://github.com/shw097-team/PA-ASES/tree/step0a/repair-2026-12-08/step0a/2026-12-08`
- 公開鏡像是參照；本地 `ACTIVE-TARGET` 與新 revision 才是施工權威。
