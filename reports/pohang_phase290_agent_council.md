# 포항 Phase290 Sol Lock 1 — Agent council 종합

## Council 입력과 독립성 한계

Sol은 Phase290 Goal, Round 0 독립 memo 4개, Round 1 교차검토 6개, current
claim/status, registry CSV 3개를 읽었다. Actual value·prediction·metric은 열지 않았다.
Round 0의 C/F/G 결합 memo는 유용한 공동 초안이지만 construct와 validation의 독립 승인
증거는 아니다. 따라서 공간 attribution과 construct는 별도 veto로 분해한다.

## 합의된 사실

1. Phase289의 `blocked_by_missing_upper_actual`은 유지된다. Phase290은 prior-exposed 또는
   latest-revised upper actual을 development-only로 재분류할 뿐 clean confirmation을 만들지
   않는다.
2. Fine 읍면동×소분류×월 actual은 없고 final cube는 불변이다.
3. Same physical workbook/table slice는 family=1이다. Parent block 수와 source-family 수를
   혼동하지 않는다.
4. Official parent와 complete child universe가 모두 닫히지 않으면 full allocation이 아니다.
   공개 support는 `VISIBLE_SUBCOMPOSITION_ONLY`이며 suppression을 복원하지 않는다.
5. Current/latest snapshot과 historical as-of/first release를 분리한다. Reference chronology는
   release chronology가 아니다.
6. 모든 preprocessing, universe selection, bridge, feature selection, hyperparameter, fallback,
   small-cell threshold는 outer test를 보지 않고 inner/outer-train 안에서 적합한다.
7. Candidate와 baseline은 같은 eligible block/fold universe에서 비교한다. Raw operator와
   reconciliation 결과를 분리하고 prediction alias를 metric 전에 병합한다.
8. Cross-estimand C2/C3 panel은 feature/shrinkage 진단만 제공하며 transfer candidate family
   승리에 산입하지 않는다.
9. 한 panel-local failure는 독립 route에 전파하지 않지만 dependent joint에는 전파한다.
10. Sol Lock 전 actual 재파싱, model fit, metric, outer 열람은 금지한다.

## 쟁점과 Sol 결정

| 쟁점 | Council 관찰 | Sol 결정 |
|---|---|---|
| family=1 numeric | 일부 G 검토는 transfer gate를 numeric 전반에 적용; B 역검토는 within-family 개발을 분리 | family=1은 transfer/strong grade를 막지만 complete gate 후 within-family retrospective numeric은 조건부 허용 |
| visible composition | parent가 있어도 suppression/other가 있으면 softmax closure가 숨은 질량을 재배분 | FULL·VISIBLE_CONDITIONAL·COUNTERFACTUAL_CHILD_SUM·UNUSABLE를 분리; visible은 full promotion 금지 |
| spatial homology | parent-relative share만 같아도 workplace/residence·HQ/establishment 차이가 남음 | attribution veto와 construct/provenance veto를 별도 PASS해야 G fold universe에 진입 |
| industry LOYO | 미래 year row의 lag가 outer target을 ancestor로 참조할 수 있음 | nonchronological lag-descendant purge; common fold hash; adaptive common outer가 3 미만이면 numeric comparison 중단 |
| legacy16 | 5개년 관측·양수 actual로 사후 선택 | `DESCRIPTIVE_REPRODUCTION_ONLY`; candidate/grid/fold/promotion/control calibration 입력 0건 |
| 2024 KSIC | name/code 안정만으로 continuity를 보장할 수 없음 | official correspondence의 적용연도·edge로 identity/many-to-one만 사전잠금; one-to-many는 제외 |
| target-year T01/T02 | same-release companion feature | `POSTPUBLICATION_ALLOCATION_ONLY`; pre-release/forecast feature 금지 |
| temporal candidates | Phase20의 여러 이름이 동일 prediction; genuine T1/T2/T3 없음 | Phase20 label 제외; T1 additive·T2 Chow–Lin·T3 Fernández 구현/unit test 필요; T3는 Fernández 단독 |
| T5 | independent multilevel forecasts 부재 | `BLOCKED_INPUT_DEPENDENCY`; 결과 후 대체 후보 추가 금지 |
| XGBoost | 신규 dependency와 24-config budget이 작은 fold 수에 과도 | S3/I3 모두 `BLOCKED_DEPENDENCY_FIT_BUDGET`; 같은 round 대체 금지 |
| release evidence | provider historical-period file이 first-release로 오인될 수 있음 | official release/archive evidence 없으면 `UNKNOWN_BLOCKING`; retrieval/mtime 대체 금지 |
| bootstrap | row/child bootstrap은 독립성 과장 | physical family→outer assignment/parent block paired hierarchy; family=1에서는 transfer probability 금지 |
| APE gate | zero/near-zero와 `APE>20%`가 충돌 | positive observable이면서 outer-train q10 초과 cell만 APE gate; 그 외 absolute/share downside |

## Candidate council lock

- 각 axis는 baseline 포함 정확히 최대 6 registry slot을 유지한다.
- `READY`는 **Sol이 dependency-free implementation을 승인했다**는 뜻이며 numeric 실행 허가가
  아니다. `numeric_gate`가 별도로 PASS해야 한다.
- 공간: S0, S1, S2(Ridge만), S4(ridge fixed-effect partial pooling), S5(softmax)는 READY.
  S3 XGBoost는 BLOCKED.
- 산업: I0 lagged-VA baseline, I1 employee-share post-publication baseline, I2(Ridge만), I4,
  I5는 READY. I3 XGBoost는 BLOCKED. I0의 frozen fallback은 별도 baseline-only receipt이며
  promotion candidate identity에 합치지 않는다.
- 시간: T0 proportional Denton, T1 additive Denton, T2 Chow–Lin, T3 Fernández, T4 Denton+
  Ridge correction은 READY_FOR_IMPLEMENTATION scope다. T1/T2/T3/T4는 genuine implementation과
  synthetic/constraint tests 전 numeric gate가 BLOCKED다. T5는 BLOCKED.
- Blocked/failed/alias candidate를 같은 round에서 새 후보로 채우지 않는다.

## Fold council lock

1. Spatial/industry는 schema-only expansion이 남아 있으므로 fold algorithm과 eligibility를
   잠그되 expanded block hash가 생성될 때까지 numeric gate를 열지 않는다.
2. Spatial primary는 physical-source family 안의 leave-one-province/region-group과 crossed
   time dependency를 사용한다. Lagged feature ancestor와 target-family label을 purge한다.
3. Industry nonchronological Y-S는 outer year `t`와 이를 lag로 쓰는 `t+1` train row를
   purge한다. 이 track은 latest-snapshot structural LOYO이지 forecast가 아니다.
4. Industry Y-C forward track은 minimum inner origins=2와 common eligible outer>=3을 요구한다.
   현재 reference-year template에서는 adaptive comparison이 불충분한 것으로 잠그며 schema
   expansion으로 완화하지 않는다.
5. Temporal latest-vintage track은 outer 2019–2025, train 2015..t-1, inner validation
   2017..t-1의 expanding origins로 고정한다. 이는 release-as-of가 아니라 latest snapshot
   within-family 구조시험이다.
6. Fixed baseline extra fold는 candidate promotion denominator에 넣지 않는다.

## Feature와 leakage council lock

- Feature allowlist 밖의 source/column은 실행 전 manifest 변경과 새 lock 없이는 금지한다.
- `target_derived=true`, outer cutoff 이후 available, target-family actual-fitted scaler/intercept/
  random effect, current snapshot을 historical로 backdate한 feature는 차단한다.
- Nonchronological tracks에서도 outer target을 ancestor로 쓰는 lag/rolling descendant row를
  purge한다. Purge 후 후보 공통 fold hash를 다시 만들며 candidate-specific fold는 금지한다.
- Latest-vintage structural mode의 feature는 latest snapshot일 수 있으나 결과 label도 latest
  snapshot structural이다. Historical claim은 불가하다.
- Zero-retune transfer artifact는 source-only fit hash, feature order/transform/scaler, unknown
  level fallback까지 target actual 접근 전에 고정한다.

## Metric·reconciliation council lock

- Primary co-gate는 construct·composition mode별 pooled WMAPE와 macro parent-block WMAPE다.
- Secondary는 share MAE(%p), median/p90 eligible APE, absolute error, JS 또는 positive-complete
  Aitchison, size-bin downside, worst block, aggregation residual이다.
- FULL allocation과 VISIBLE_CONDITIONAL shape metric을 합치지 않는다.
- Spatial/industry raw share는 동일한 Euclidean simplex projection을 reconciliation으로 쓴다.
  Visible mode에서는 고정 visible support 안에서만 sum=1이며 official parent allocation으로
  호칭하지 않는다.
- Temporal은 preliminary/unbenchmarked path, benchmarked child, annual aggregation residual을
  각각 저장한다. Constraint 만족은 accuracy가 아니다.

## Promotion council lock

Within-family candidate flag와 cross-panel transfer candidate를 분리한다.

- Within-family: pooled 상대개선 >=1%; macro 상대개선 >=0.5%; common outer strict majority;
  worst degradation <=2.0%p; new eligible APE>20% cell 0; small/near absolute+share downside
  non-worse; raw pooled+macro non-worse; paired block P>=0.80 heuristic; veto/control 0.
- Transfer: 위 모두 + C0/C1의 서로 다른 physical family >=2 및 strict family majority. Family가
  2개면 2/2가 필요하다.
- Upper analog 5%: pooled와 macro 모두 <=5%, eligible outer>=5, 위 전체 gate PASS. 단일
  latest family라면 `within-family retrospective upper analog`가 상한이다. Fine/official 5%는
  항상 금지다.
- Grade A/B는 transfer family 조건을 충족할 때만 가능하다. C2/C3 diagnostic과 legacy16은
  분모에서 제외한다.

## Negative-control council lock

모든 후보와 동일 fold/fit-budget engine에서 target shuffle, spatial/industry/temporal
permutation, future `t+1` access rejection, baseline reconstruction, random-noise feature,
feature-family removal, companion-feature misuse, reconciliation-only ablation을 실행한다.
Control은 후보가 아니다. Baseline reconstruction hash 불일치, future access 허용,
shuffle/permutation/noise arm의 full promotion co-gate 통과는 해당 axis veto다.

## Dependency DAG 결정

```text
eligible spatial panels -> AXIS_S
eligible MMS industry panels -> AXIS_I
eligible quarterly temporal panel -> AXIS_T

AXIS_S + AXIS_I -> J2_SI
AXIS_I + AXIS_T -> J2_IT
AXIS_S + AXIS_T -> J2_ST
AXIS_S + AXIS_I + AXIS_T -> J3
```

Panel/block/mode/candidate failure는 그 node를 소비하는 descendant에만 전파한다. Joint는
residual fill, suppression 복원 또는 다른 panel 대체로 upstream failure를 우회하지 않는다.
Joint는 axis PASS 후 별도 preregistration 없이는 실행하지 않는다.

## Sol Lock 1 verdict

`GO_FOR_CONTRACT_SCHEMA_IMPLEMENTATION_AND_SYNTHETIC_TESTS_ONLY`

- Numeric actual/model/metric: `NO_GO_CURRENT`
- Spatial: `CONDITIONAL_SCHEMA_CONSTRUCT_FOLD_GATE`
- Industry: `CONDITIONAL_SCHEMA_KSIC_SUPPRESSION_COMMON_FOLD_GATE`
- Temporal: `CONDITIONAL_LATEST_VINTAGE_WITHIN_FAMILY_PARENT_FEATURE_IMPLEMENTATION_GATE`
- Cross-panel transfer: `NO_GO_UNTIL_TWO_ELIGIBLE_C0_C1_PHYSICAL_FAMILIES`
- Joint: `BLOCKED_UPSTREAM_AND_REQUIRES_NEW_LOCK`
- Shadow/final cube: `NO_GO`
