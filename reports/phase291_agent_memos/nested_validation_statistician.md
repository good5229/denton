# Phase291 Round 0 — nested validation statistician

- role: `nested_validation_statistician`
- branch: `codex/pohang-phase291-additive-axis-recovery`
- audit mode: value-blind validation contract only
- independence: no other Phase291 memo or cross-review was opened
- target model/metric/prediction runs: `0`

## 결론

**`CONDITIONAL_GO_FOR_HASH_LOCKED_NESTED_DESIGN_ONLY`.** Schema·additivity·feature cutoff와 baseline
parity가 먼저 PASS한 축 하나에 한해, baseline + challenger 최대 2개를 common feasible outer
fold에서 평가할 수 있다. Candidate당 hyperparameter/feature/clipping 조합은 최대 12개, 각 조합의
random seed는 최대 3개이며 seed 결과를 독립 표본이나 추가 candidate로 세지 않는다.

Primary 독립 단위는 child cell이 아니라 사전 동결한 **outer cluster**다. Spatial은 Goal 순서대로
`leave-one-province-year-out`을 먼저 검토하고, 불가능하면 `leave-one-parent-region-out`, 마지막으로
`forward-year × parent-region block`을 쓴다. Industry fallback은 `forward-year × region block`,
`leave-one-region-year-out`, `leave-one-broad-activity-family-out diagnostic` 순서다. 성능을 본 뒤
split을 바꾸면 전체 결과를 veto한다.

Physical family가 1이면 region/year/activity가 많아도 independent-family replication은 1이다.
Bootstrap은 그 한 family 내부의 outer-cluster 불확실성만 묘사하며 clean confirmation, transfer,
production 또는 population-general inference를 만들지 못한다. Family가 하나인 상태에서 family
bootstrap, panel-win 다수, child-cell 유효표본수 또는 seed 반복으로 확신을 부풀리는 것을 금지한다.

## 직접 확인한 저장소·데이터 근거

- Phase290은 physical family 1개의 latest-revised temporal route만 실행했고, primary outer-year
  bootstrap과 secondary parent-block bootstrap이 다른 결론을 줄 수 있음을 실제로 보여 줬다.
  최종 판정은 primary를 우선하고 baseline을 유지했다. Phase291도 이 우선순위를 바꾸지 않는다.
- Phase290 preregistration은 spatial leave-one-province/region-group, industry chronological or
  region/family blocks, outer-train-only inner selection, descendant purge와 common candidate folds를
  이미 요구했다. Phase291은 current-price additive route에 맞게 cluster identity를 새로 hash-lock하되
  원칙은 보존한다.
- Phase278은 같은 parent의 EMD child를 분리하지 않고 산업을 outer로 hold out했지만, time cutoff와
  physical-family transfer를 검증하는 설계는 아니었다. Phase291 baseline parity의 참고 구현일 뿐
  Phase291 outer claim의 근거가 아니다.
- Goal은 route eligibility 최소치를 outer cluster ≥3, eligible parent block ≥30, outer마다 ≥5로
  정했다. 이는 실행 최소치다. Primary bootstrap promotion까지 안정적으로 주장하려면 outer가 3–4개인
  설계는 너무 약하므로, 본 계약은 3–4개 outer에서 benchmark 실행은 허용하되 candidate promotion은
  차단하고 `BASELINE_PARITY_ONLY` 상한을 권고한다. Promotion 평가에는 사전 동결 outer ≥5를 요구한다.

## 외부 공식·학술 근거

- Cawley and Talbot의 [JMLR 2010 논문](https://www.jmlr.org/papers/v11/cawley10a.html)은 finite
  validation criterion을 반복 최적화할 때 model-selection overfitting과 편향된 성능평가가 생길 수
  있음을 보인다. Outer test와 inner selection의 완전 분리, 제한 candidate/config budget, 결과 후
  feature·threshold 변경 금지는 이 위험에 대한 직접 대응이다.
- Wickramasuriya, Athanasopoulos and Hyndman의 [JASA 2019 논문](https://doi.org/10.1080/01621459.2018.1448825)은 계층 예측의 coherence를 다루는 reconciliation 방법론이다. 이는
  reconciliation이 aggregation constraint를 만족시키는 별도 단계임을 지지하지만, reconciled
  prediction이 raw prediction보다 정확하다는 보장은 아니다. 그래서 raw non-worse를 hard gate로 둔다.

이 논문들은 현재 한국 panel의 교환가능성이나 family independence를 증명하지 않는다. Cluster와
claim ceiling은 Phase291 source lineage에서 별도로 결정해야 한다.

## 적용 가능한 가정

### Fold identity와 우선순위

하나의 observation key는 `(physical_family, parent_region, year, parent_activity, child_id)`다.
같은 `(parent_region, year, parent_activity)`의 모든 child는 언제나 같은 fold에 둔다.

**Spatial outer priority**

1. `S_OUTER_PROVINCE_YEAR`: province-year 하나의 모든 activity/child를 test로 hold out한다.
   동일 province의 다른 year가 train에 남으므로 claim은 within-family crossed-block generalization이다.
2. `S_OUTER_PARENT_REGION`: parent region의 모든 year/activity/child를 hold out한다. Region zero-retune
   claim에 더 적합하나 eligible outer/inner 수가 먼저 충족돼야 한다.
3. `S_OUTER_FORWARD_YEAR_REGION`: test year t의 selected parent-region group 전체를 hold out하고
   strictly prior released blocks만 train에 둔다. Historical available-from이 완전할 때만 쓴다.

**Industry fallback outer priority**

1. `I_OUTER_FORWARD_YEAR_REGION`: test region-year의 모든 lower industry child를 hold out하고
   strictly prior released region-year blocks만 train에 둔다.
2. `I_OUTER_REGION_YEAR`: nonchronological latest-snapshot diagnostic. Historical forecast로 표현하지
   않고 outer t와 descendant t+1을 purge한다.
3. `I_OUTER_BROAD_FAMILY`: broad activity family 전체를 hold out하는 transfer diagnostic. Primary
   year/region robustness나 independent physical family를 대체하지 않는다.

Sol은 schema key와 release ledger만 보고 첫 feasible design 하나를 선택해 fold registry SHA를
잠근다. Outer ≥3, total eligible parent blocks ≥30, each outer ≥5, inner fold ≥2를 모두 요구한다.

### Inner selection

- Inner folds는 outer-train 내부에서 동일 cluster 원칙으로 만든다. Outer test의 child, parent,
  threshold, scale, imputation, feature selection을 읽지 않는다.
- Config selection objective는 inner pooled WMAPE를 우선하되 macro parent-block WMAPE가 baseline보다
  악화되지 않는 config만 eligible로 하는 사전 co-gate다. Tie는 더 단순한 config, 그다음 registry
  lexical order로 결정한다.
- Feature subset, regularization, clipping, shrinkage, epsilon은 모두 config에 포함한다. Candidate당
  config row는 최대 12개다.
- Seed는 config당 최대 3개다. Seed prediction 평균을 하나의 model prediction으로 만들거나 사전
  선택한 deterministic seed aggregation을 사용한다. Seed별 best 선택과 seed wins 보고는 금지한다.
- Candidate는 baseline 외 최대 2개다. Alias prediction은 한 candidate로 병합하고 남는 budget을
  결과 후 새 candidate에 재사용하지 않는다.

### Common feasible folds

`COMMON = intersection(baseline feasible, candidate1 feasible, candidate2 feasible)`를 target value를
열기 전에 key/release/solver status만으로 만든다. 모든 공식 model comparison, pooled/macro summary,
win count와 bootstrap은 COMMON만 사용한다. Candidate 하나가 schema/solver 이유로 광범위하게
실패하면 그 candidate를 사전 철회하고 registry에 BLOCKED로 남기며, 성능을 본 뒤 불리한 fold만
버리지 않는다. Baseline-only extra folds는 parity 진단일 뿐 promotion 분모가 아니다.

## 확인되지 않은 가정

1. Province-year 또는 region-year outer cluster들이 한 physical family 안에서 bootstrap 가능한 정도로
   exchangeable하다는 가정.
2. Outer ≥5가 primary bootstrap probability를 안정적으로 추정하기에 충분하다는 가정. 이는 최소
   운영 규칙이지 통계적 power 보장이 아니다.
3. Parent blocks 간 error dependence가 outer cluster로 완전히 포착된다는 가정.
4. Inner pooled+macro selection rule이 Phase291의 실제 size imbalance에 적절하다는 가정.
5. Reconciliation map이 candidate와 baseline에 동일하고 target child를 사용하지 않는다는 가정.
6. S1 여러 지방작성 table이 하나의 physical family 안에서 같은 sampling population을 대표한다는
   가정. Provider/revision lineage가 다르면 family registry를 다시 정의해야 한다.

## hard blocker

- `BLOCKED_BASELINE_PARITY`: deterministic repeat, exact reconstruction, share closure, prediction hash,
  independent metric 중 하나라도 실패.
- `BLOCKED_FOLD_FEASIBILITY`: outer <3, total blocks <30, any outer blocks <5, inner folds <2.
- `BLOCKED_COMMON_FOLDS`: baseline과 모든 enabled candidate의 value-blind common fold가 없다.
- `BLOCKED_CLUSTER_IDENTITY`: 같은 parent의 children이 train/test에 나뉘거나 geography/year alias가
  outer를 중복시킴.
- `BLOCKED_PRIMARY_BOOTSTRAP`: promotion을 시도하면서 outer <5 또는 primary resample unit이 child/
  parent cell임.
- `BLOCKED_PHYSICAL_FAMILY_INFLATION`: 같은 source의 region/activity/year slice를 independent family로
  셈.
- `BLOCKED_BUDGET`: candidate >2, config >12, seed >3, 또는 결과 후 budget 재개방.
- `BLOCKED_RAW_GATE`: reconciliation 후만 개선되거나 raw WMAPE가 baseline보다 악화.
- `BLOCKED_CONTROL_OR_ALIAS`: negative control expectation 위반 또는 미신고 prediction alias.

## 권장 route와 이유

### Baseline parity gate

Candidate fit 전에 baseline만 두 번 실행해 다음을 모두 만족시킨다.

1. 동일 input/fold/seed에서 byte-canonical prediction hash가 동일.
2. Parent 안 raw/reconciled share 합이 각각 계약 tolerance 내 1.
3. Baseline reconstruction control이 reference implementation과 cell-wise exact 또는 사전 rounding
   tolerance 내 equality.
4. Runner와 독립 verifier의 pooled/macro/share metric이 동일.
5. Fold registry, feature availability, size threshold와 prediction key가 exact join.

하나라도 실패하면 candidate를 실행하지 않고 `BLOCKED_BASELINE_PARITY`다.

### Size-bin 계약

각 outer의 training actual child magnitude 또는 training baseline share에서 q10/q25/q75를 한 번
계산해 manifest에 저장한다. 권장 bin은 `near_zero <= q10`, `small (q10,q25]`, `medium (q25,q75]`,
`large > q75`다. Outer target은 이 frozen threshold로만 분류한다. Global full-data quantile,
target-outer quantile, model별 threshold는 금지한다.

각 bin에 WMAPE, absolute MAE, share MAE, eligible cell/block count를 보고한다. Large-bin gate는 Sol이
target 전 numeric tolerance를 잠가야 하며, 권장은 candidate WMAPE와 absolute MAE 모두 baseline
대비 strict non-worse(부동소수 tolerance만 허용)다. Tolerance가 미잠금이면 promotion 불가다.

### Raw/reconciled 계약

- `raw`: candidate operator가 reconciliation 전에 낸 child level/share.
- `reconciled`: 동일한 사전 고정 map으로 official parent constraint를 적용한 결과.
- 두 버전의 metric과 prediction hash를 모두 저장한다.
- Raw pooled WMAPE가 baseline raw보다 악화하면 즉시 기각한다.
- Reconciliation closure는 accounting result이며 accuracy improvement로 세지 않는다.
- Reconciliation map, covariance, shrinkage를 target outer로 fit하면 leakage veto다.

### Win과 bootstrap 단위

- **Outer win:** 한 frozen outer cluster의 pooled WMAPE가 baseline보다 strict lower일 때 1승. Tie는
  win이 아니다. Child, activity, parent-block win을 outer win으로 합산하지 않는다.
- **Outer majority:** `floor(number_of_common_outers/2)+1` 이상.
- **Panel/family win:** physical family=1이면 `NA / family_count=1`; region table을 여러 panel win으로
  세지 않는다.
- **Primary bootstrap:** outer-cluster별 paired gain `baseline pooled WMAPE - candidate pooled WMAPE`를
  동일가중 resample한다. Resample 10,000회, registry seed 하나를 고정하고 P(gain>0), mean, percentile
  95% CI를 보고한다. Outer <5면 descriptive only, promotion gate FAIL.
- **Secondary bootstrap:** parent-block paired macro gain을 outer cluster 안에서 계층적으로 resample한다.
  이것은 small block sensitivity이며 primary를 대체하지 않는다. Flat child-cell bootstrap은 금지한다.

### 12 promotion gates

Candidate는 아래를 **모두** 만족해야 한다.

1. pooled WMAPE relative improvement ≥1.0%.
2. macro parent-block WMAPE improvement ≥0.5%, 또는 macro non-worse + 명확한 pooled improvement.
3. outer cluster 과반수 win.
4. 최소 2개 사전 정의 region/year subfamily에서 improvement.
5. worst parent-block degradation ≤2.0%p.
6. new eligible APE>20% cell count =0.
7. large-bin WMAPE와 absolute MAE material non-worse.
8. raw operator WMAPE baseline 대비 non-worse.
9. primary paired bootstrap P(candidate better) ≥0.80.
10. negative-control, leakage, alias audit PASS.
11. accounting closure tolerance 유지.
12. red-team veto 0.

Family=1이면 통과해도 `RETROSPECTIVE_AXIS_DEVELOPMENT_CANDIDATE`뿐이며 independent confirmation,
cross-family transfer, fine accuracy, production, final-cube replacement은 금지한다.

### 9 negative controls

1. `baseline_reconstruction`: exact prediction equality와 hash equality.
2. `target_shuffle`: outer-train 내부 target만 cluster-safe shuffle; intended candidate보다 좋아지거나
   promotion co-gate를 통과하면 veto.
3. `child_or_industry_permutation`: parent 안 label permutation; intended relation을 이기면 veto.
4. `t_plus_1_access_deny`: forbidden read가 exception + zero access-log action으로 끝나야 함.
5. `key_feature_removal`: predeclared key family 제거; 결과와 hash가 달라야 하며 제거판이 promotion
   co-gate를 통과하면 selected specification을 재검토하고 current candidate를 veto.
6. `random_noise_feature`: outer-train seed-fixed noise; 선택되거나 material gain을 만들면 veto.
7. `parent_id_shuffle`: outer-train parent ID permutation; intended candidate를 이기면 veto.
8. `model_alias_prediction_hash`: spec/fit-data/prediction hash 비교; 동일 prediction은 alias 하나로 병합.
9. `raw_vs_reconciled_direction`: post-only gain이면 promotion veto; closure와 accuracy를 분리.

Control은 candidate 수·outer wins·bootstrap sample에 포함하지 않는다.

## kill criterion

1. Target 결과를 본 뒤 outer priority, fold key, size bin, bootstrap unit 또는 threshold를 변경.
2. 같은 parent의 child를 train/test에 분산하거나 child cell을 independent fold/win/bootstrap unit으로 셈.
3. Common feasible fold 대신 model마다 유리한 fold를 사용.
4. Candidate >2, config >12, seed >3 또는 alias를 별도 model로 유지.
5. Baseline parity 전에 candidate를 실행.
6. Inner selection에서 outer target, outer-derived scale/bin/imputation/feature를 사용.
7. Physical family=1의 region/year/activity를 independent family 또는 panel replication으로 표현.
8. Primary outer bootstrap을 secondary parent/child bootstrap으로 대체.
9. Reconciled improvement로 raw degradation을 숨김.
10. 9개 control 중 하나가 미실행·상수 PASS·기대관계 위반.
11. Outer 3–4개만으로 promotion probability를 확정적으로 표현.
12. 12 promotion gate 중 하나라도 실패했는데 후보를 동결·승격.

## 다음 agent가 반박해야 할 핵심 주장

**“Physical family가 하나인 Phase291에서 유효한 primary evidence unit은 사전 동결 outer cluster뿐이며,
child·parent block·seed·region slice를 독립 반복으로 세어서는 안 된다. 최소 route gate outer 3개는
baseline parity에는 충분할 수 있어도 promotion bootstrap에는 부족하므로 outer ≥5와 12개 co-gate를
요구해야 한다.”**

반박자는 더 작은 resampling unit의 독립성, 3–4 outer에서 P≥0.80의 안정성, 또는 family=1을 넘어선
일반화 가능성을 source lineage와 dependence 구조로 입증해야 한다. 단순 row 수, child 수, bootstrap
반복 10,000회 또는 seed 반복 수는 반증이 아니다.
