# Slice 退出稽核（R24 修正版）

- 基準：run 47958454241、trust-root `fb7c1a6c18c3…`、226/291、tasks.md 勾選 0
- 修正：prefix inheritance, AC shorthand, BX range expansion, strip full-width colon tail
- 結果：12 切片、退出觀測達成 9、EXIT_READY 0、未映射 0

| Task | Slice | 退出觀測 | 已執/總 | 剩餘 | 判定 |
|---|---|---|---|---|---|
| 1.1 | S01 | 達成 | 12/21 | 9 | HOLD |
| 1.2 | S02 | 達成 | 7/11 | 4 | HOLD |
| 1.3 | S03 | 達成 | 8/9 | 1 | HOLD |
| 1.4 | S04 | 未達成 | 23/35 | 12 | HOLD |
| 1.5 | S05 | 未達成 | 16/24 | 8 | HOLD |
| 1.6 | S06 | 達成 | 127/140 | 13 | HOLD |
| 1.7 | S07 | 達成 | 1/2 | 1 | HOLD |
| 1.8 | S08 | 達成 | 4/5 | 1 | HOLD |
| 1.9 | S09 | 達成 | 33/49 | 16 | HOLD |
| 1.10 | S10 | 達成 | 10/16 | 6 | HOLD |
| 1.11 | S11 | 達成 | 15/23 | 8 | HOLD |
| 1.12 | S12 | 未達成 | 6/12 | 6 | HOLD |

## 未達退出觀測的三個切片

- S04：`CTRL01:AC03`=EVIDENCE_AVAILABLE、`CTRL01:AC04`=HOST_REQUIRED
- S05：`CTRL01:AC07`=EXECUTED_ELSEWHERE、`CTRL01:AC13`=EXECUTED
- S12：`CTRL01:BX01`=EXECUTED_ELSEWHERE、`CTRL01:BX02`=EXECUTED_ELSEWHERE、`CTRL01:BX03`=EXECUTED_ELSEWHERE、`CTRL01:BX04`=EXECUTED、`CTRL01:BX05`=EXECUTED、`CTRL01:BX06`=EXECUTED、`CTRL01:BX07`=PARTIAL_EVIDENCE、`CTRL01:BX08`=EXECUTED_ELSEWHERE、`CTRL01:BX09`=EXECUTED_ELSEWHERE、`CTRL01:BX10`=EXECUTED

## 判讀

- 舊版稽核把 `SRC04:T01/T02/T03` 的後兩項誤判為 UNMAPPED，導致「0/12」被過度解讀。修正後 9/12 的退出觀測其實已達。
- 但 EXIT_READY 仍為 0：每個切片都還有未裁決的適用案例，依規則不得以退出觀測代替逐案資格。
- 因此 main 的 9/12 勾選仍不成立，但理由應改為「適用案例未裁定」，不是「退出觀測未執行」。
