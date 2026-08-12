# 포항 Phase291 Sol Checkpoint A route lock

## 최종 판정

**`BLOCK_ALL_NUMERIC_ROUTES`**.

이 판정은 S_GB37의 current-price 공간 schema를 부정하지 않는다. 독립 집계에서 2020–2022의 eligible block은 48개, outer는 3개, outer별 16개로 baseline-parity 실행의 schema 최소치는 통과했다. 그러나 S0A external feature는 하나도 cutoff-ready가 아니고, S0B는 latest-revised same-family lag를 가장 관대하게 허용해도 2021–2022 두 outer만 구성할 수 있어 hard minimum 3을 통과하지 못한다. Baseline이 성립하지 않으므로 C1도 열 수 없다. Industry fallback은 아직 source acquisition과 동일 gate를 거치지 않았으므로 실행을 승인하지 않는다.

Checkpoint A 이후 허용되는 것은 feature/vintage receipt 보강 또는 별도 Sol checkpoint뿐이다. Target actual의 추가 개방, baseline fit, prediction, metric 계산은 금지한다.

## 독립 검증 영수증

- `phase291_parent_child_contract.csv`: 68 block 중 eligible 48, 2020/2021/2022 각 16, 2023 eligible 0.
- Symbol exclusion: `suppressed_or_unknown_count>0`인 4개 block이 제외됐다. Dash는 zero, imputation 또는 parent residual로 복원되지 않았다.
- Boundary exclusion: 2023의 17개 activity block 전부가 `UNRESOLVED_GUNWI_TRANSFER_EFFECTIVE_2023`로 제외됐다.
- Raw provider bytes SHA-256은 data receipt와 일치했다: current-price response `cc077d3a58633e484edca10a5b0f7471f8400006d8d73c91d93d460c537c6f63`, metadata response `76f10d7f166c76aff5d6835dbc3e211a087c06826c2616bc5f061ff3b0a28e86`. 두 receipt 모두 `api_key_persisted=false`다.
- Schema manifest에 기록된 6 registry와 report hash를 독립 재계산했고 mismatch는 0이었다.
- `scripts/run_phase291_schema_acquisition.py`와 test를 `py_compile`했다. `.venv/bin/python -m pytest -q tests/test_phase291_schema_acquisition.py` 결과는 `8 passed`다. System Python에는 pytest가 설치되지 않아 해당 호출은 실패했으나 repository venv 검증은 통과했다.
- Acquisition package는 schema/accounting closure만 계산했고 model, prediction, performance metric flag는 모두 false다. 본 adjudication에서도 target model·prediction·metric을 실행하지 않았다.

## Source·unit·universe lock

| field | locked value |
|---|---|
| route | `S_GB37` |
| provider/table/item | KOSIS `216/DT_GRDP202037_02/A3` |
| physical family | `PF_GB_GRDP_CURRENT_SNAPSHOT` |
| unit / price basis | `백만원 / CURRENT_PRICE` |
| vintage | `LATEST_CURRENT_SNAPSHOT`; first-release·historical-as-of·pseudo-real-time 아님 |
| parent | table-local explicit 경상북도 key `15216A12A1100A37` |
| children | table-local official direct children 23개, exact geography key hash `a19b02329cad93463937ab5c5a3834b59b378484c160f3990b487679002d88be` |
| activities | explicit total + official broad activities 17개, exact activity key hash `ce137a6b58028351ba046e0d02f58d576dcc8443df251d9da02530eb182941cb` |
| eligible years | 2020, 2021, 2022 |
| excluded year | 2023 전체: unresolved 군위 boundary effect |
| excluded symbols | dash가 포함된 block 4개; 0 대체·residual 복원 금지 |
| additivity | current-price complete block에만 region-additive; time-additive 아님 |

Raw closure tolerance는 acquisition contract의 display-precision envelope를 그대로 보존한다. Sol lock 이후 tolerance 확대, visible subset 선택, derived-parent 대체 또는 reconciliation으로 raw closure를 맞추는 행위는 금지한다.

## Crosswalk lock

- Geography는 2020–2022의 table-local direct identity mapping만 허용한다. Mapping weight는 1이며 unresolved row는 0이어야 한다.
- 2023은 current key를 소급하거나 군위군을 임의 재배치하지 않는다. Official effective-date와 annual attribution bridge가 별도 checkpoint에서 검증되기 전까지 영구적으로 이 lock의 common fold 밖이다.
- Industry code는 table-local broad-activity identity만 허용한다. External KSIC transfer나 lower-level expansion을 이 spatial benchmark에 넣지 않는다.
- Parent, child, activity, year, item, unit, physical source hash 중 하나라도 registry와 다르면 hard failure다.

## Feature·available-from lock

| feature | current status | lock decision |
|---|---|---|
| `region_type_code` | static schema PASS | 진단/identity만 허용; 단독 S0A가 아님 |
| `industry_family_code` | official activity PASS | 진단/identity만 허용; parent 안 child allocation signal이 아님 |
| `historical_population_share` | exact bytes·cutoff 미확보 | S0A BLOCKED |
| `historical_establishment_share` | release ledger·complete crosswalk 미확보 | S0A BLOCKED |
| `historical_employee_share` | release ledger·complete crosswalk 미확보 | S0A BLOCKED |
| `lagged_child_share_1` | same target family, first-release/available-from 미확보 | S0B BLOCKED |

`release_date`와 `available_from`이 비어 있는 external feature는 outer cutoff 이전 이용 가능하다고 간주하지 않는다. Retrieval time과 KOSIS renewal date는 대체할 수 없다. Current/latest target snapshot의 t-1 row를 retrospective structural lag로 한정해 허용한다고 가정해도, 2020에는 2019 predecessor가 없고 2023은 boundary exclusion이므로 S0B potential outer는 2021–2022 두 개뿐이다. 이는 outer minimum 3에 미달한다. Descendant purge와 first-release ledger를 완화해 세 번째 outer를 합성하지 않는다.

## Baseline·candidate lock

- `S0A_EXTERNAL_PARENT_RELATIVE`: BLOCKED. Cutoff-safe population/business/employment sibling share가 없다.
- `S0B_LAGGED_CHILD_SHARE_1`: BLOCKED. Available-from가 UNKNOWN이고 가장 넓은 latest-revised 범위도 outer 2개뿐이다.
- Enabled baseline: 0. Baseline parity execution: 금지.
- Allowed challenger 수: 최대 1. Canonical challenger는 `C1_OFFSET_SOFTMAX_RIDGE_V1`뿐이다.
- Enabled challenger 수: 0. C1은 baseline dependency와 common-fold gate 실패로 `BLOCKED_DEPENDENT_BASELINE`이다.
- C1 후보 정의는 보존하되 실행하지 않는다: block-weighted compositional cross-entropy, L2 Ridge, deterministic seed, fixed lambda grid `{0.1,1,10}`, child-intercept pooling mode 사전 고정, native softmax share를 raw로 저장, 이후 hierarchy projection만 reconciled로 분리한다.
- Prediction alias는 metric 전에 canonical raw hash/equality로 병합한다. Alias나 failed candidate가 남긴 budget을 새 model, feature, grid 또는 seed에 재사용하지 않는다.

## Fold lock

Primary outer identity는 `S_OUTER_PROVINCE_YEAR`이며 같은 year의 모든 activity와 child를 한 cluster에 둔다. Parent-year-activity composition의 child를 train/test로 나누지 않는다. Fold registry에는 2020–2023을 모두 기록하되 numeric common-fold eligibility는 모두 false다.

- Schema outer: 2020, 2021, 2022.
- S0A common outer: 0.
- S0B potential outer under latest-revised concession: 2021, 2022.
- S0B valid common outer: 0, because available-from remains UNKNOWN; even the potential count 2 is below minimum 3.
- 2023: boundary unresolved, schema outer 아님.
- Inner fold minimum은 outer-train cluster 2개다. Baseline/common outer gate가 먼저 실패하므로 inner registry나 selection을 생성하지 않는다.

## Metric·size·bootstrap lock

이 section은 후속 authorization이 생길 경우의 불변 계약이며 현재 계산 명령이 아니다.

- Primary metric: raw pooled WMAPE. Co-gate: macro parent-block WMAPE.
- Outer win: frozen outer cluster에서 candidate pooled WMAPE가 baseline보다 strict lower일 때만 1. Child, activity, seed, parent block은 outer win이 아니다.
- Raw를 먼저 판정한다. Reconciled-only gain 또는 raw degradation은 즉시 실패다. Softmax closure는 native raw operator이며 reconciliation gain으로 중복 계산하지 않는다.
- Size bins는 각 outer-train actual magnitude 또는 baseline share의 frozen q10/q25/q75로 `near_zero/small/medium/large`를 정의한다. Global/outer-target/model별 threshold는 금지한다.
- 각 bin에 WMAPE, absolute MAE, share MAE와 eligible cell/block count를 보고한다. Large-bin WMAPE와 absolute MAE는 baseline 대비 strict non-worse여야 한다.
- Primary bootstrap은 outer-cluster paired gain의 fixed-seed equal-weight resampling이다. Secondary는 outer 안 parent-block hierarchical resampling이며 primary를 대체하지 않는다. Flat child bootstrap은 금지한다.
- Outer 3–4개는 baseline parity/descriptive benchmark 상한이다. Promotion과 primary bootstrap decision에는 outer 5개 이상이 필요하다. 현재 route는 이 조건을 만족할 수 없다.

## Promotion·claim lock

현재 `promotion_allowed=false`다. 향후 baseline과 C1이 실행되더라도 pooled·macro, outer majority, preregistered subfamily, worst-block, new large-error cell, large-bin, raw non-worse, primary bootstrap, controls/alias/leakage, accounting closure, red-team의 모든 gate를 통과해야 한다. 하나라도 실패하면 baseline을 유지한다.

S_GB37은 single latest/current physical family다. 가능한 claim ceiling은 `RETROSPECTIVE_AXIS_DEVELOPMENT_CANDIDATE` 이하이며 clean confirmation, pseudo-real-time, cross-family transfer, production readiness, fine EMD accuracy 또는 final cube replacement를 주장하지 않는다. 현재는 이 ceiling에도 도달하지 않았고 상태는 `SCHEMA_RECOVERED_FEATURE_BLOCKED`다.

## Stop·no-pivot lock

1. 이 checkpoint에서는 모든 numeric route를 중단한다.
2. S0A를 열려면 exact historical source bytes/hash, geography-year siblings 100%, official release/available-from와 outer join을 별도 checkpoint에서 먼저 잠근다.
3. S0B는 현 S_GB37 period에서 outer minimum을 충족하지 못하므로 2023 bridge 또는 2019 source를 결과 후 붙여 구제하지 않는다. 새 bytes와 official boundary/release contract는 새 checkpoint 대상이다.
4. Industry fallback은 공간 feature failure receipt가 있다고 해서 자동 실행되지 않는다. `I_JN36` source/unit/universe/suppression/crosswalk/features를 독립 acquisition하고 별도 Sol 승인받기 전에는 금지한다.
5. S_JN36/S_CB33 또는 industry로 이동할 때 현재 target/model/metric을 비교 선택 근거로 사용하지 않는다.
6. Candidate, feature, period, fold, tolerance, zero/pooling mode, metric, size threshold 또는 bootstrap unit을 결과에 맞춰 바꾸지 않는다.
7. Phase290 baseline/final cube/protected paths와 frozen nationwide staged 11은 변경·혼합하지 않는다.

## 정확한 후속 실행 조건

`EXECUTE_SPATIAL_ROUTE`로 전환하려면 다음 checkpoint에서 최소 하나의 baseline이 완전히 닫혀야 한다. S0A는 모든 common outer에 cutoff-safe external share가 필요하다. S0B는 predecessor, same-family/latest-revised label, descendant purge 및 outer 3 이상을 동시에 만족해야 한다. 그 뒤에도 첫 numeric 실행은 baseline parity뿐이며 C1 실행은 별도 parity PASS 뒤다.

`EXECUTE_INDUSTRY_FALLBACK`은 spatial failure만으로 충분하지 않다. Industry source acquisition과 동일한 hard gate가 모두 PASS해야 한다. 그 전 최종 상태는 `BLOCK_ALL_NUMERIC_ROUTES`다.
