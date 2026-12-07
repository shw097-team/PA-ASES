# R9 · 已執行案例語義審核

未放寬任何 expected；以下說明其實際判定基礎與路由。

## CTRL01:AC10
- 觀測基礎：oracle inside subject is refused by readiness (ORACLE_WRITABLE_BY_SUBJECT)
- 判定路由：product policy + trust-root branch separation
- 結論：supported; OS-level maker separation is enforced by the protected ref, not OS ACLs

## CTRL01:AC14
- 觀測基礎：vN->vN+1 revise/import/execute with v1 preserved and affected cases recorded
- 判定路由：harness execution + protected raw adjudication
- 結論：jointly supported; independent qualification of the revised bundle is the protected run of this candidate

## CTRL01:AC15
- 觀測基礎：clean install from dist runs (import pa_ases from dest/src)
- 判定路由：harness
- 結論：supported; scaffolding removal is evidenced by AC-008 (stdlib only) and BX05

## CTRL01:AC16
- 觀測基礎：installed candidate serves and accepts an upload
- 判定路由：harness
- 結論：supported

## CTRL01:AC17
- 觀測基礎：Chinese guide with no code reading + synthetic create/export
- 判定路由：harness
- 結論：supported

## CTRL01:G08
- 觀測基礎：PoC1 aggregate incl. time/risk/idem/recon/kill/paper
- 判定路由：harness aggregate
- 結論：supported; live trading excluded by scope

## CTRL01:G09
- 觀測基礎：PoC2 semantic aggregate incl. identity/policy/provenance/migration
- 判定路由：harness aggregate
- 結論：supported
