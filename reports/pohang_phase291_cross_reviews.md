# 포항 Phase291 fixed-pair cross-review 종합

## 범위와 판정 원칙

이 문서는 Phase291 Round1의 고정 pair 양방향 검토를 한곳에 보존한다. 한 방향의 동의가 반대 방향의 누락을 상쇄하지 않으며, 두 방향에서 공통으로 요구한 수정이 닫히기 전에는 numeric authorization으로 승격하지 않는다. schema acquisition 이후의 정보는 이미 제기된 반박 가운데 무엇이 선택 source에서만 닫혔는지를 표시하는 데만 사용한다.

허용된 schema accounting 결과는 `1632/1628/dash4/eligible48/outer3`뿐이다. 성능 metric, 개선률 또는 후보 순위는 포함하지 않는다.

## 고정 pair 양방향 판정표

| pair | 정방향 판정 | 역방향 판정 | 합성 판정 | 필수 수정 | 유지할 veto |
|---|---|---|---|---|---|
| additivity ↔ spatial schema | `CONDITIONALLY_SUPPORTED` | `CONDITIONALLY_SUPPORTED` | 선택 source schema에 한해 제한 승인 | table-specific item matrix, explicit/absent/derived parent state, boundary receipt, complete child universe, symbol status, raw/reconciled 분리 | chain-volume 합산, suppression residual 복원, current 자료의 과거 이용 가능성 backdate, 결과를 본 뒤 source fallback |
| feature cutoff ↔ official panel | `CONDITIONAL` | `CONDITIONAL` | route priority만 승인, feature numeric NO-GO | source별 release/available-from ledger, exact child crosswalk, route-specific cutoff class, target exclusion receipt | 과거 snapshot 재사용, 갱신일을 공개일로 간주, missing feature imputation, target 또는 미래 정보 접근 |
| suppression ↔ industry schema | `APPROVE_WITH_REQUIRED_CORRECTIONS / CURRENT_NUMERIC_VETO` | `APPROVE_WITH_REQUIRED_CORRECTIONS / INDUSTRY_NUMERIC_VETO_CURRENT` | schema investigation만 승인 | symbol status enum, ERS와 unknown other 구분, exact parent별 universe, 공식 coarsening provenance, coverage key | metadata를 complete universe로 간주, `X`/dash/blank 복원, adaptive coarsening, potential block을 eligible로 계산 |
| additivity ↔ industry schema | `APPROVE_WITH_ACCOUNTING_CORRECTIONS / CURRENT_NUMERIC_NO_GO` | `APPROVE_WITH_REQUIRED_ACCOUNTING_AMENDMENT / CURRENT_INDUSTRY_NUMERIC_VETO` | industry numeric route 차단 | local metadata status, item-level unit, explicit/derived provenance, broad-value provenance, raw/reconciled 계약 | construct 간 합산, derived parent의 독립 관측치 취급, 결과 기반 route 재정렬 |
| compositional method ↔ validation | `APPROVE_WITH_C1_SPECIFIC_AMENDMENT / NO_NUMERIC_AUTHORIZATION` | `CONDITIONAL` | C1 전용 prereg amendment 후에만 검증 가능 | 단일 C1 family, frozen Ridge grid, deterministic seed, fixed zero/pooling, baseline∩C1 common rows, parent-block samples, size/APE 규칙, raw/reconciled와 exact alias 판정 | epsilon·feature rescue, child-row bootstrap, seed ensemble, reconciliation-only promotion, alias 후보의 별도 승격 |
| lineage guard ↔ Sol director | `CONDITIONAL_APPROVAL_CHECKPOINT_A_ONLY / NUMERIC_NO-GO` | `CONDITIONAL` | Checkpoint A schema work만 승인 | exact protected inventory, zero-action access receipt, write allowlist, deterministic route state machine, candidate state transition receipt | target pre-access, protected/index 변경, automatic fallback, performance 기반 baseline·route pivot, source-family inflation |

## Pair별 반박의 핵심

### Additivity와 spatial schema

양방향 모두 current-price라는 라벨만으로 additivity를 증명할 수 없다고 봤다. 검증 단위는 compiled family가 아니라 선택된 physical table의 item code와 parent-child universe다. explicit parent가 없을 때 complete-child derived parent는 accounting용으로만 허용할 수 있으며 독립 actual처럼 평가해서는 안 된다. 획득 이후 `S_GB37`에서 `1632/1628/dash4/eligible48/outer3` accounting이 닫혔지만 이 승인은 해당 source의 retrospective schema에만 적용된다.

### Feature cutoff와 official panel

official source라는 사실은 historical availability를 보장하지 않는다. 각 feature에는 observation period, publication event, available-from, revision/vintage와 child crosswalk가 필요하다. spatial schema가 확보되어도 feature ledger가 없으면 C1 design matrix를 만들 수 없다. target과 동시 또는 미래 정보, 최신 snapshot의 과거 대입은 계속 veto다.

### Suppression과 industry schema

양방향 검토는 explicit parent, complete child universe, symbol semantics와 official coarsening을 하나의 gate로 묶었다. `X`, dash, blank, suppressed, not-applicable과 실제 `0`을 구분하지 못하면 block closure는 실패다. broad coarsening은 공식 bridge와 parent universe가 있을 때만 사전 정의된 schema route가 될 수 있고, 결측을 줄이기 위한 사후 재분류로 쓰면 안 된다.

### Additivity와 industry schema

industry route는 current-price monetary construct, item-level unit, explicit parent와 child universe가 동시에 확인되어야 한다. registry의 상위 단위 표기는 물리 table의 빈 unit을 대신하지 못한다. explicit parent가 없는 derived closure와 broad official value는 provenance를 분리해야 하며, 서로 다른 construct를 이어 붙여 parent를 만들 수 없다. 현재 industry numeric veto는 유지된다.

### Compositional method와 validation

검증 계약은 generic candidate search가 아니라 C1 offset-softmax Ridge의 고정 구현을 대상으로 해야 한다. baseline과 C1은 동일한 eligible rows와 folds를 사용하고, inner tuning과 outer uncertainty 모두 panel dependence를 보존해야 한다. zero replacement, pooling mode, size bins, APE eligibility, alias identity를 실행 전에 잠근다. exact alias는 안정성 점검이지 추가 후보나 개선 주장이 아니다.

### Lineage guard와 Sol director

Sol의 source priority와 candidate ceiling은 lineage receipt가 있을 때만 유효하다. schema route의 pass/fail은 target·metric과 독립적으로 기록하고, 첫 route가 pass하면 fallback을 멈춘다. protected artifacts, staged unrelated state와 access-denial receipt를 보존해야 하며 candidate 비활성 상태가 pre-fit gates 전까지 유지되어야 한다.

## Schema acquisition으로 닫힌 것과 남은 것

고정 sequence의 첫 source인 `S_GB37`은 schema gate를 통과했고 fallback은 중단되었다. `1632` raw rows, `1628` numeric observed, `dash4`, `eligible48`, `outer3` receipt로 spatial pair가 요구한 물리 table의 status와 closure 일부가 닫혔다.

다음 항목은 닫히지 않았다.

- feature release/available-from ledger와 leakage-safe design matrix
- size bin과 APE eligibility의 단일 권위 정의
- zero replacement, pooling 및 deterministic C1 prereg lock
- baseline parity와 common-fold execution receipt
- promotion outer-breadth, first-release/pseudo-real-time, independent-family transfer
- industry의 item-level unit, explicit parent, suppression universe와 official bridge
- model, prediction, metric 및 candidate promotion authorization

따라서 cross-review의 최종 합성 판정은 **SPATIAL_SCHEMA_CONDITIONAL_PASS / FEATURE_AND_INDUSTRY_BLOCKED / PERFORMANCE_NO-GO**다.

## 공통 필수 수정

- Sol lock에 physical source path·provider·item·unit·boundary·byte hash를 포함한 table-specific authority를 기록한다.
- symbol semantics를 actual zero와 suppressed/unknown/not-applicable 상태로 분리하고 complete-child coverage key를 고정한다.
- raw, derived-complete, reconciled를 별도 provenance와 output state로 유지한다.
- feature마다 publication event와 available-from을 기록하고 cutoff class를 route별로 고정한다.
- C1 후보 family, grid, seed, zero, pooling, common-fold, sample/cluster unit과 alias rule을 하나의 prereg amendment로 잠근다.
- protected inventory, access-deny log, candidate transition 및 route stop receipt를 execution manifest에 포함한다.

## 공통 veto

- schema receipt 전에 target, model, prediction 또는 metric을 여는 행위
- chain-volume 또는 서로 다른 construct의 additive 합산
- suppression·dash·blank·unknown residual의 `0` 대체나 algebraic recovery
- 최신 snapshot, 수정본, 갱신일을 과거 availability로 backdate
- 결과를 본 뒤 source order, coarsening, epsilon, pooling, grid, feature 또는 baseline을 변경
- derived/reconciled 값만으로 raw non-worse gate를 우회하거나 exact alias를 성능 개선으로 홍보
- selected spatial source의 schema pass를 industry, fine geography, transfer 또는 production claim으로 확대

## Cross-review source paths와 SHA-256

| cross-review source | SHA-256 |
|---|---|
| `reports/phase291_cross_reviews/additivity__on__industry_schema.md` | `55e364c6b42a1472a73f37ae456e7c5ef52a648a4e43637a154c7479bfd7619a` |
| `reports/phase291_cross_reviews/additivity__on__spatial_schema.md` | `bfab303130959bcb1e463943a127fbe566b1d28734cb0ac695202adbdb1c5663` |
| `reports/phase291_cross_reviews/compositional__on__validation.md` | `792a3e23277c6892c0f3fc3b17fa5e8baf8547b5f28321131ef603c3890f619d` |
| `reports/phase291_cross_reviews/feature_cutoff__on__official_panel.md` | `3dd93e4be99df164a1e07bbb4bf6043dcfc92010ddc030df5130ed2274e3ef94` |
| `reports/phase291_cross_reviews/industry_schema__on__additivity.md` | `901a3abb9c28437977f94aebabacefed7183fa8371dd43ef20ffcd4ee489fbee` |
| `reports/phase291_cross_reviews/industry_schema__on__suppression.md` | `b925c78360554895c4663722da3525541cdf5a20935fdd6bb280a6e7484916ee` |
| `reports/phase291_cross_reviews/lineage__on__sol_director.md` | `b4f85c1908f767369eef7b23d0d0b6c315fc00be387630c7d692fefc0caef0ad` |
| `reports/phase291_cross_reviews/official_panel__on__feature_cutoff.md` | `f3a63e0d4924c0dd318555a939a959d207275726c95341a5142515a1da3e91be` |
| `reports/phase291_cross_reviews/sol_director__on__lineage.md` | `7dbc8617189a5e81a2a895702e879a24ce16ea721c3082f872de43fe84600249` |
| `reports/phase291_cross_reviews/spatial_schema__on__additivity.md` | `cac2ada33bd00165fc55f277683955c10c28622f195076c9aeca0571089d2be8` |
| `reports/phase291_cross_reviews/suppression__on__industry_schema.md` | `9488b2fdff4a1339b33c1fc7a15421b76b6ebee000ea7fe0c98e5a28378b82c9` |
| `reports/phase291_cross_reviews/validation__on__compositional.md` | `70d2a33ff27f6903aaf4c7cdab56cace8ff58de956b7b52c0fe348dcf2b6c5bf` |
