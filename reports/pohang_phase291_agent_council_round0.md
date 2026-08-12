# 포항 Phase291 Round0 agent council 종합

## 범위와 독립성

이 문서는 Phase291 Round0의 10개 독립 역할 메모를 종합한 council 기록이다. 각 역할의 원래 판정은 합의 여부와 무관하게 보존했으며, 이후 이루어진 schema acquisition은 Round0 결론을 소급 변경하는 근거가 아니라 당시의 조건부 가정 가운데 무엇이 새로 닫혔는지를 표시하는 별도 증거로만 사용했다. 모델 적합, 예측, 성능 산출 또는 target 기반 후보 선택은 이 문서의 범위가 아니다.

허용된 schema accounting 결과는 `1632/1628/dash4/eligible48/outer3`뿐이다. 이 값은 선택된 spatial source의 물리 스키마, 결측 기호, 완전 블록 및 outer breadth를 나타낼 뿐 성능이나 개선 효과를 뜻하지 않는다.

## Round0 10개 역할의 독립 결론

| 역할 | 독립 결론 | council 해석 |
|---|---|---|
| lineage guard | Phase290의 권위·보호·접근 receipt는 재현 가능하되 Phase291은 schema audit까지만 허용된다. Checkpoint B 전 target·모델·성능 접근은 NO-GO다. | 보호 inventory, 접근 거부 로그, 쓰기 allowlist와 candidate transition receipt가 선행되어야 한다. |
| official panel scout | spatial은 `S_GB37 → S_JN36 → S_CB33` 순서의 schema acquisition을 우선하고, industry는 단일 공식 fallback을 조사한다. | source 탐색 순서는 사전 고정해야 하며 한 source가 gate를 통과하면 자동 fallback을 중단한다. |
| spatial schema resolver | current-price spatial parent-child 구조는 조건부 후보이나 Round0 당시 실제 값 상태, 완전 child universe, 결측 기호, 경계 및 feature availability가 닫히지 않았다. | metadata discovery는 numeric eligibility가 아니다. explicit parent와 complete child coverage가 확인되어야 한다. |
| additivity accounting | current-price monetary construct만 additive 후보가 될 수 있다. chain-volume은 합산 대상이 아니며 explicit parent 우선, derived-complete parent는 제한적 fallback이다. | raw와 reconciled를 분리하고, derived parent를 독립 관측치처럼 해석하지 않는다. |
| suppression universe auditor | `0`, dash, blank, `X`, residual/other를 하나의 결측 상태로 합치면 안 된다. suppressed 값을 residual로 복원하는 경로는 veto다. | complete child universe와 기호별 status enum이 accounting closure의 전제다. |
| industry schema resolver | canonical industry route는 모두 조건부이며, explicit parent 부재, 단위 미확인, suppression 및 분류 bridge가 current numeric hard blocker다. | broad coarsening도 공식 계보와 complete universe를 확보하지 못하면 후보가 아니다. |
| feature cutoff auditor | exact release/available-from ledger가 없으므로 현재 feature numeric GO는 없다. population 계열을 먼저 조사하되 사업체·종사자 feature와 lag는 출처별 cutoff 확인이 필요하다. | 과거 snapshot 또는 갱신일을 당시 이용 가능일로 backdate해서는 안 된다. |
| compositional operator methodologist | 실제 권고 family는 baseline-offset compositional Ridge 하나로 제한한다. zero 처리, partial pooling, alias 판정, source-family ceiling을 사전 고정한다. | baseline-relative 표현은 구현 동치성 확인용이지 별도 후보 확장 근거가 아니다. |
| nested validation statistician | common folds, nested inner selection, outer-cluster primary uncertainty, raw non-worse gate와 고정 candidate budget이 필요하다. | generic grid는 compositional 후보 전용의 더 좁은 deterministic 계약으로 수정되어야 한다. |
| Sol director proposal | Round0 판정은 `PROVISIONAL_S_GB37_FIRST / NUMERIC_NOT_AUTHORIZED`다. 모든 gate 전 candidate는 비활성이고, schema acquisition은 고정 state machine을 따른다. | 획득 성공은 Checkpoint B 또는 성능 실험 승인과 동의어가 아니다. |

## 합의된 사항

- spatial-first는 source availability와 accounting closure를 먼저 확인하는 순서로 지지된다.
- current-price monetary parent-child와 chain-volume construct를 분리하며 chain-volume 합산은 금지한다.
- catalog 또는 metadata의 존재를 numeric eligibility로 승격하지 않는다.
- explicit parent, complete child universe, symbol semantics, 단위, 시점, 경계와 closure가 하나의 schema contract에 묶여야 한다.
- suppression, dash, blank 또는 unknown residual을 `0`으로 대체하거나 child residual로 복원하지 않는다.
- raw와 reconciled 결과를 분리하고, reconciliation만으로 후보를 승격하지 않는다.
- feature는 observation date가 아니라 release/available-from cutoff를 기준으로 허용한다.
- baseline과 후보는 같은 eligible rows와 folds에서 비교하고, tuning과 uncertainty의 cluster 단위를 parent panel에 맞춘다.
- compositional 후보 family는 하나로 제한하며 exact alias는 별도 승격 후보로 세지 않는다.
- schema acquisition 단계에서는 candidate 활성화, model fit, prediction, metric, promotion을 수행하지 않는다.

## 미해결 충돌과 council 정리

| 쟁점 | 충돌 | council 정리 |
|---|---|---|
| spatial route와 source 순서 | construct route의 일반 fallback 순서와 실제 provider source 획득 순서가 같은 개념처럼 쓰였다. | construct route family와 physical source acquisition sequence를 별도 필드로 고정한다. 이번 획득은 source 순서만 실행했다. |
| current-price 범위 | compiled catalog 수준의 광범위한 current-price 주장과 table-specific item 확인 요구가 충돌했다. | 선택된 table의 item-level receipt만 권위로 인정한다. 다른 table로 일반화하지 않는다. |
| industry route order | canonical `I1 → I2 → I3`와 현재 hard fail을 고려한 triage `I1 → I3 → I2` 제안이 충돌했다. | Sol amendment 없이 route를 바꾸지 않는다. industry numeric route는 계속 닫아 둔다. |
| industry 단위 | 상위 registry의 monetary 표기와 table-level unit 부재가 충돌했다. | item-level unit receipt가 없으면 unknown-unit hard fail을 유지한다. |
| physical lineage | family-level 설명과 table-specific physical file lineage가 혼재했다. | exact source path, provider identity, byte hash, item code와 boundary receipt를 모두 요구한다. |
| compositional budget | generic multi-candidate grid와 실제 단일-family deterministic 설계가 충돌했다. | 단일 C1 family, frozen Ridge grid, single deterministic seed로 좁힌다. rescue tuning은 금지한다. |
| size와 APE eligibility | size bin 기준과 zero denominator predicate가 역할별로 완전히 일치하지 않았다. | actual level과 baseline share 중 어느 것을 쓸지, APE 제외 규칙을 Sol lock에서 명시하기 전 metric은 승인하지 않는다. |
| zero와 pooling | epsilon, zero status, pooling threshold의 구체 계약이 미완이다. | data-derived epsilon, adaptive pooling, post-result threshold 변경을 금지하고 사전 상수를 receipt로 남긴다. |
| feature route | 동일 family 내에서도 release evidence의 강도가 다르다. | source별 S0A/S0B를 분리하고 exact available-from ledger가 없는 feature는 차단한다. |

## Schema acquisition 이전과 이후

### 이전

- 권위 상태는 `PROVISIONAL_S_GB37_FIRST / NUMERIC_NOT_AUTHORIZED`였다.
- `S_GB37`은 metadata 수준의 첫 acquisition candidate였으나 raw current-price item, symbol semantics, parent-child closure, complete block 및 outer feasibility가 실물 receipt로 닫히지 않았다.
- candidate는 비활성이었고 모델·예측·metric·promotion 경로는 열리지 않았다.
- fallback은 고정 순서만 선언되었고 어느 source도 선택되지 않았다.

### 이후

- 고정 source sequence의 첫 route인 `S_GB37`만 획득·감사되었고 schema gate를 통과하여 이후 fallback은 시도하지 않았다.
- accounting은 `1632` raw rows, `1628` numeric observed, `dash4`, `eligible48`, `outer3`으로 닫혔다.
- 이 변화로 선택된 source에 한해 current-price item 존재, dash 결측의 명시적 분리, complete eligible block과 최소 outer feasibility의 물리 증거가 생겼다.
- schema coverage가 닫혔다는 사실은 feature cutoff, baseline parity, fold semantic lock, compositional fit, performance, promotion 또는 transfer를 닫지 않는다.
- `outer3`은 제한된 retrospective parity/descriptive audit의 schema feasibility만 지지하며 promotion outer-breadth gate는 여전히 충족하지 못한다.
- industry, first-release/pseudo-real-time, independent-family transfer와 포항 세부 업종 예측으로의 일반화에는 아무런 자동 승인이 생기지 않았다.

Schema acquisition의 비수치 권위 문서는 `reports/pohang_phase291_additivity_schema_audit.md`이며 SHA-256은 `3f74061ccf6b0d4795fab4f5659cb4b44cf79a179dfefbfa99ac3538a698bdb4`다.

## Council 판정과 claim ceiling

Council의 종합 판정은 **SCHEMA_ROUTE_APPROVED_WITH_LIMITS / NUMERIC_PERFORMANCE_NO-GO**다.

현재 허용되는 주장은 다음으로 제한된다.

- 선택된 `S_GB37` physical source에서 current-price parent-child schema와 accounting closure가 확인되었다.
- 확인 범위는 latest/current retrospective schema audit이며 당시 공개본을 재현한 first-release 또는 pseudo-real-time panel이 아니다.
- 향후 모든 pre-fit gate가 닫히고 사전 고정된 validation을 통과하더라도 최대 표현은 `RETROSPECTIVE_AXIS_DEVELOPMENT_CANDIDATE`다.
- derived-complete parent를 쓰는 경우에는 추가로 `EXPOST_ALLOCATION_ONLY` ceiling을 적용한다.

금지되는 주장은 다음과 같다.

- 성능 향상, 포항 세부 지역·업종 정확도 향상, production readiness 또는 기존 final cube 대체
- first-release, clean vintage, pseudo-real-time 또는 독립 source-family transfer 성공
- schema coverage만으로 feature availability, leakage 방지, model validity 또는 promotion gate가 통과했다는 주장
- selected spatial table의 결론을 미검증 industry 또는 다른 provider table에 일반화하는 주장

## Round0 source memo paths와 SHA-256

| source memo | SHA-256 |
|---|---|
| `reports/phase291_agent_memos/additivity_accounting.md` | `23d394a7ea528e79abcee8a7b073d77d3b22ecfe5e164f069b1d59885d3e31eb` |
| `reports/phase291_agent_memos/compositional_operator.md` | `f23a7555d028867934bc1c931c9b3f7c25f6f330558d16a852c0dcc26fc12db0` |
| `reports/phase291_agent_memos/feature_cutoff_auditor.md` | `ccf8cf4e316736643f24a37318a282fd41b83ca32b7b7c28985c3f377dd29852` |
| `reports/phase291_agent_memos/industry_schema_resolver.md` | `2548c1ed47af98c1ae607ad54b76f4066b51f0702da073057e4ee27ceb90918c` |
| `reports/phase291_agent_memos/lineage_guard.md` | `3d1f402b73626a4e253d02e9932d0555959ddcec49d847520927b1bae5482825` |
| `reports/phase291_agent_memos/nested_validation_statistician.md` | `ae670d15b104187032080bb28d1e3682465462fd70b44acf1489d5dd31b474fd` |
| `reports/phase291_agent_memos/official_panel_scout.md` | `2539b96ca513e6b9ce02d8fdbdd4eae6450fae368df1d926a3f2caee8a4278d6` |
| `reports/phase291_agent_memos/sol_director_proposal.md` | `efa4ea449357c006c8dc371cd78c124fa06178c1958264666d79b7a8f0ab1e91` |
| `reports/phase291_agent_memos/spatial_schema_resolver.md` | `5fa7e123a6ab9bac82224be295e6306efa3c4568f86bcabac551c19206d53b04` |
| `reports/phase291_agent_memos/suppression_universe_auditor.md` | `d82fbd43446c610c3e9d04485ec6c52f6fad10335a23eba77cdd9d8d10835581` |
