# 포항 Phase290 Sol Lock 1 — 사전등록

## Lock verdict

`GO_FOR_CONTRACT_SCHEMA_IMPLEMENTATION_AND_SYNTHETIC_TESTS_ONLY`. Actual 재파싱, model fit,
metric, outer 결과 열람은 금지한다. Spatial/industry expanded keys는 actual 미열람 원칙 때문에
`PENDING_SCHEMA_EXPANSION`; 그 hash가 새 manifest에 잠기기 전 numeric은 자동 BLOCKED다.
Temporal도 parent·external indicator provenance·구현시험 전 numeric BLOCKED다.

## 고정 panel/mode

- Spatial: `S_GRVA_REAL_2019_2023`, `S_MMS_SUCCESSOR_2020_2024`는 schema/construct/
  suppression/boundary/fold gate 후 conditional. EMD/구 매출은 diagnostic only.
- Industry: `I_MMS_POHANG_2020_2024`, `I_MMS_NATIONAL_2020_2024`는 explicit parent,
  official universe, suppression, 2024 official KSIC bridge, common folds 후 conditional.
  `legacy16=DESCRIPTIVE_REPRODUCTION_ONLY`이며 selection/promotion 입력은 0건이다.
- Temporal: `T_SIDO_GRDP_2015_2025`는 `LATEST_REVISED_WITHIN_FAMILY_STRUCTURAL`만 조건부.
  Historical/first-release/pseudo-real-time outcome claim은 금지한다.
- Composition mode enum: `FULL_OFFICIAL`, `VISIBLE_CONDITIONAL`,
  `COUNTERFACTUAL_CHILD_SUM`, `UNUSABLE`. Visible은 full allocation/5%/transfer promotion 제외.
- Physical workbook/table slice는 family=1이다.

## 후보·grid·fit budget

Machine source는 `data/processed/phase290_candidate_registry.csv`다. Axis당 6 slot을 넘지
않는다. `READY`는 dependency-free 구현 승인이지 numeric 승인 아니다.

- Ridge/L2 grid: `0.0001|0.001|0.01|0.1|1|10|100|1000` (8).
- Empirical-Bayes shrinkage grid: `0|0.1|0.2|0.3|0.4|0.5|0.6|0.7|0.8|0.9|1` (11).
- Chow–Lin rho grid: `-0.9|-0.75|-0.6|-0.45|-0.3|0|0.3|0.45|0.6|0.75|0.9` (11).
- Config budget per outer: `grid_count * eligible_inner_folds + 1 final_outer_refit`.
- S3/I3 XGBoost는 새 dependency와 24-config budget 때문에 BLOCKED. 대체 금지.
- T3는 Fernández 단독. Litterman 추가 금지. T5는 independent multilevel forecast 부재로
  BLOCKED. T1/T2/T3/T4는 genuine implementation·synthetic recovery·constraint·solver/fallback
  tests 전 numeric BLOCKED.

## Feature allowlist

- Spatial: `baseline_share`, `lagged_share_1`, `lagged_employee_share_1`,
  `lagged_establishment_share_1`, `parent_log_size`, `parent_internal_rank_train`,
  `region_type_code`, `industry_family_code`.
- Industry: `lagged_T06_share_1`, `target_year_T02_share`, `lagged_T01_share_1`,
  `industry_family_code`, `year_trend_train`. `target_year_T02_share`는
  `POSTPUBLICATION_ALLOCATION_ONLY`다.
- Temporal: `external_high_frequency_indicator`, `quarter_index`, `activity_family_code`.
  External indicator는 exact source/hash/release 또는 explicit latest-snapshot label이 필요하며
  target quarterly actual의 descendant이면 금지한다.
- Allowlist 밖 feature, target-derived feature, target-family fitted scaler/intercept/random effect,
  current snapshot의 historical backdate는 금지한다.
- Outer target을 lag/rolling ancestor로 쓰는 모든 train/inner descendant row를 purge한다.

## Outer/inner fold

Machine source는 `phase290_fold_registry.csv`다.

- Spatial: leave-one-province/region-group outer; outer-train 안 동일 group inner; crossed time와
  lag purge. Expanded schema key hash 전 BLOCKED.
- Industry Y-S: nonchronological latest-snapshot LOYO. Outer `t`와 descendant `t+1`을 train에서
  purge. Common candidate folds만 사용. 현재 adaptive feasible outer<3으로 BLOCKED.
- Industry Y-C: forward rolling, minimum inner origins=2, common outer>=3. 현재 BLOCKED.
- Industry F/R: source-defined family 또는 region outer; schema expansion과 source-only
  zero-retune receipt 후 conditional. Same MMS source family=1.
- Temporal: outer test 2019..2025; train 2015..t-1; inner validation 2017..t-1 expanding,
  minimum 2 inner origins. Latest snapshot structural label 유지.
- Baseline-only extra folds는 candidate 승패·promotion 분모에서 제외한다.

## Raw·reconciliation

- Spatial/industry raw는 candidate share/vector다. Reconciled는 fixed support에서 Euclidean
  simplex projection 후 parent를 곱한다. FULL만 official parent allocation이다.
  VISIBLE_CONDITIONAL은 visible sum 기준 conditional shape이며 숨은 mass를 재배분하지 않는다.
- T0 raw는 preliminary indicator/BI path, reconciled는 proportional Denton. T1은 additive
  preliminary/constrained path. T2/T3은 unconstrained regression expectation/constrained BLUP.
  T4는 residual-corrected preliminary/Denton-constrained path. Annual residual을 별도 저장한다.
- Baseline/candidate에 동일 support, parent, reconciliation을 적용한다. Post-only improvement는
  operator win이 아니다.

## Metric·small cell

- Pooled WMAPE: eligible 동일 mode에서 `sum(abs(error))/sum(abs(actual))`.
- Macro parent WMAPE: eligible parent-block WMAPE의 동일가중 평균.
- Share MAE(%p), absolute error, JS divergence; Aitchison은 positive FULL composition만.
- Size bins는 outer-train positive actual quantile로 고정: zero=`0`; near-zero=`(0,q10]`;
  small=`(q10,q25]`; medium=`(q25,q75]`; large=`>q75`. Test로 threshold를 재적합하지 않는다.
- Median/p90 APE와 new `APE>20%`는 positive observable이면서 outer-train q10 초과 cell만.
  Zero/near-zero는 absolute/share downside로 대체한다.
- Construct·composition mode·allocation/end-to-end·latest/pseudo·raw/reconciled를 풀링하지 않는다.

## Promotion gate

Within-family flag는 모두 충족해야 한다: pooled 상대개선 `>=1%`; macro 상대개선 `>=0.5%`;
common outer strict majority; worst parent degradation `<=2.0%p`; new eligible `APE>20%` cell `0`;
near/small absolute와 share error non-worse; raw pooled와 macro non-worse; correct paired-block
bootstrap `P>=0.80` heuristic; schema/leakage/suppression/construct/control veto `0`.

Transfer candidate는 위 조건에 더해 C0/C1의 서로 다른 physical family `>=2`와 strict family
majority가 필요하다(2 family면 2/2). Upper analog 5%는 pooled와 macro `<=5%`, eligible outer
`>=5`, 모든 gate PASS일 때만 `within-family retrospective upper analog`로 표현한다. Fine/official
5%, clean confirmation, final cube 채택은 항상 금지다.

## Alias identity

Canonical key-sorted IEEE-754 float64 little-endian vector SHA-256을 raw/reconciled에 저장한다.
Nonfinite는 hash 전 veto다. Raw exact hash가 같거나 `rtol=1e-10`, `atol=1e-12` all-close이면
lowest candidate ID를 대표로 metric 전에 병합한다. T4 alpha=0은 T0 alias다. Raw는 다르고
reconciled만 같으면 `RECONCILIATION_COLLAPSE`; 독립 win으로 세지 않는다.

## Controls·stop

고정 controls: target shuffle, spatial/industry/temporal label permutation, future `t+1` access
rejection, baseline reconstruction, random-noise feature, feature-family removal,
target-year companion misuse, reconciliation-only ablation. Baseline reconstruction raw hash가
다르거나 forbidden future/companion access가 성공하거나 shuffle/permutation/noise가 full
promotion co-gate를 통과하면 axis veto다.

즉시 stop: schema expansion hash 없음; explicit/full 또는 fixed visible support 없음;
suppression residual/0 복원; 2024 official bridge 없음; common outer<3; adaptive inner origins<2;
candidate-specific folds; target ancestry purge 실패; blocked 후보 대체; alias 중복 승리;
raw degradation/post-only gain; downside/control 실패; 결과 후 grid/feature/panel/threshold 변경;
Loop 2가 bugfix 또는 사전등록 ablation을 벗어남.

## Dependency와 joint

`S+I->J2_SI`, `I+T->J2_IT`, `S+T->J2_ST`, `S+I+T->J3`. Upstream panel/block/mode/
candidate fail은 dependent joint cell에 전파한다. 독립 route에는 전파하지 않는다. Joint는
axis PASS 뒤 새 preregistration 전까지 전부 BLOCKED이며 residual fill로 우회하지 않는다.

## Lock 변경 정책

Loop 1은 이 registry 그대로 실행한다. Loop 2는 명백한 code/schema/metric bugfix 또는 여기에
명시된 ablation만 허용한다. Candidate, grid, feature, fold, support, threshold 추가·완화는 새
Goal/새 Sol Lock 없이는 금지한다.
