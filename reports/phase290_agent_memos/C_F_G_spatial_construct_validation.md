# Phase290 C·F·G Round 0 — 공간 연산자·construct·nested validation 독립 검토

역할: `C spatial_operator_methodologist` + `F construct_validity_reviewer` + `G nested_validation_statistician`

검토 경계: Phase290 Goal 원문 1,061행과 상위 `AGENTS.md`만 권위 입력으로 사용했다. 다른 Phase290 agent memo, Phase290 actual cell, prediction, metric, model output은 열거나 계산하지 않았다. 본 memo는 실험 후보를 선택하지 않고 Sol Lock 1 전에 공간·산업 construct 동형성, 조성자료 모형, nested fold, cross-panel transfer와 승격·중단 계약을 제안한다.

## 현재 사실

1. Phase289의 확정 상태는 `blocked_by_missing_upper_actual`이고 clean independent cluster, upper accuracy metric, shadow cube, final-cube write가 모두 0/false다. 이는 모델 성능 실패가 아니라 Phase289의 clean·vintage-locked·schema-resolved confirmatory gate 미충족이다.
2. Phase290은 prior-exposed 및 latest-revised upper actual을 `retrospective development benchmark`로 쓸 수 있지만, 이를 clean confirmation이나 historical real-time 성과로 승격할 수 없다.
3. Fine target은 읍면동×KSIC 소분류×월 GVA/매출이며 직접 actual이 없다. Phase290 성공은 상위 해상도의 개발용 전이 후보를 동결할 수 있다는 뜻일 뿐 fine accuracy 증명이 아니다.
4. Goal이 고정한 기준선은 Phase44/45 시 산업 중분류 share MAE `8.4941%p`, Phase278 읍면동×중분류 share MAE `2.8744%p`, Phase279 남·북구 중분류 매출 share MAE `8.8019%p`, 소분류 fallback `4.9754%p`, 시간축 비례형 Denton/indicator다. 서로 다른 construct·metric·해상도의 수치를 하나의 평균 오차로 합칠 수 없다.
5. 공간 배분의 동형 핵심은 부모 총량 `T_gkt`를 자식 구성 `p(c|g,k,t)`로 나누는 것이다. 상위 analog와 fine task가 공유해야 할 것은 단위 이름이 아니라 parent-relative feature, share/log-ratio 표현, fold-local 정규화, held-out child prediction, parent closure 절차이다.
6. 우선 검토 panel의 construct는 다르다. 시군구 GRVA는 지역계정 compiled GVA, S-MMS는 일정 규모 이상 사업체 universe의 survey value added, 포항 일반구 자료는 매출, 포항 EMD 자료는 사업체·종사자 자체 변수다. 동일 오차값으로 raw pooling하면 안 된다.
7. 조성 share는 부모 내에서 합이 1이므로 child 행이 독립 표본이 아니다. 특히 남·북구 2-part composition은 city×industry×year당 독립 정보가 1자유도뿐이다.
8. Suppressed child는 0이 아니며 parent residual로 복원해서도 안 된다. Complete block과 incomplete block, 공개 child mass coverage, excluded mass를 분리해야 한다.
9. Phase290의 핵심 평가는 same-panel CV 단독이 아니라 nested blocked selection과 leave-one-panel-family-out transfer다. Prior exposure는 nested CV로 사라지지 않으며 단지 현재 선택 절차의 내부 편향을 줄일 뿐이다.
10. 기존 final cube, Phase279, Phase289 bounded state는 불변이다. 본 Round 0은 코드·data·result를 수정하거나 성능 수치를 만들 권한이 없다.

## 가정

다음은 실험 승인 전 데이터 registry·schema audit으로 반증 가능해야 할 가정이다.

| ID | 가정 | 반증 조건 |
| --- | --- | --- |
| A1 | 각 평가 block에서 official parent와 공개 child universe가 같은 construct·unit·coverage·period를 갖는다. | child 합을 부모로 간주해야 하거나 unit/coverage가 다름 |
| A2 | suppression·other/unclassified·boundary·KSIC 처리 후 사전 정의된 comparable block이 3개 이상 남는다. | 3개 미만이거나 outcome을 본 후 stable subset을 정의해야 함 |
| A3 | fine에서 사용할 feature family를 analog parent/child 단위에서 같은 정의로 생성할 수 있다. | analog에만 존재하는 target-derived 또는 co-released feature가 필수 |
| A4 | 공간 효과는 parent-relative share/log-ratio correction으로 표현 가능하며 absolute level 전이가 필요하지 않다. | 후보가 held-out parent/region에서 outcome-derived random effect나 level calibration 없이 작동하지 못함 |
| A5 | panel family는 physical source, 모집단, construct, 컴파일 절차를 반영한다. | 같은 workbook/table의 slice를 서로 다른 독립 panel로 셀 |
| A6 | inner fold에서 선택한 shrinkage·threshold·hyperparameter를 outer target을 보지 않고 적용할 수 있다. | outer 결과로 grid, fallback, size threshold, feature family를 바꿈 |
| A7 | 최소 2개 panel family에서 같은 operator object를 평가할 수 있다. | construct가 달라 level/share model 자체를 직접 재사용해야만 transfer가 가능 |
| A8 | block bootstrap의 최상위 재표집 단위가 독립 생성 과정에 가까운 parent/panel cluster다. | child cell이나 같은 composition 내 행을 독립 재표집해야 결과가 성립 |

`transfer_distance`는 하나의 가중합 점수로 축약하지 않고 최소 다음 벡터로 보존해야 한다.

```text
(geography_distance,
 industry_distance,
 time_distance,
 construct_distance,
 vintage_distance,
 suppression_distance)
```

Construct distance는 사전에 정성 등급을 붙인다.

- `C0`: 같은 estimand·unit·coverage. 성능 transfer 승격에 사용 가능.
- `C1`: 같은 경제 flow 계열이지만 survey/compiled·coverage 차이가 있음. 구조 transfer 제한 증거.
- `C2`: 매출↔GVA, 고용↔GVA처럼 cross-estimand. Feature/shrinkage 진단만 허용.
- `C3`: 수행지 activity, 시설 activity 등 위치·생성과정이 다름. 성능 transfer 합산 금지.

## 권장 실험

### 1. 공통 예측 객체

각 parent block `b=(panel, construct, parent_geo, parent_industry, period)`의 child actual `y_bj` 및 parent `T_b`에 대해 조성 `p_bj=y_bj/T_b`를 평가한다. Allocation-only와 end-to-end를 섞지 않는다.

- `allocation_only`: official actual parent `T_b` + predicted child share.
- `end_to_end`: forecast parent + predicted child share. Parent error를 별도 분해.
- `raw`: model의 조정 전 output.
- `reconciled`: 사전 동결된 비음수·closure rule 적용 후 output.

Baseline과 candidate에 동일 parent, comparable child universe, suppression mask를 적용한다. Candidate의 post-reconciliation만 좋고 raw operator가 기준선을 이기지 못하면 operator improvement로 승격하지 않는다.

### 2. 공간 후보 및 compositional 표현

축별 최대 6개(기준선 포함)를 유지하되 모든 identity·grid를 Sol Lock 1에서 고정한다.

| ID | 권장 구현 | 주요 제약 |
| --- | --- | --- |
| S0 | Phase278-compatible 또는 panel-specific official/lagged share baseline | 외부 panel에 Phase278 숫자를 복사하지 말고 같은 engine으로 재생성 |
| S1 | 직전 share + empirical-Bayes shrinkage | shrinkage 강도는 inner fold에서만 선택; held-out group은 global fallback |
| S2 | baseline-offset Ridge/ElasticNet log-ratio residual | alpha grid 최대 8; 전처리 train-only |
| S3 | pooled XGBoost log-ratio residual | config 최대 24; sample-weight·depth·early-stop rule 사전등록 |
| S4 | region·industry·panel partial-pooling model | held-out level에 actual-derived BLUP 금지; new-level population prediction 사용 |
| S5 | baseline-offset compositional softmax | config 최대 12; share closure·nonnegative를 구조적으로 보장 |

Baseline-offset softmax를 예로 들면, train-only 방식으로 정의된 기준선 `p0_bj`에 대해

```text
p_hat_bj = softmax_j(log(p0_bj) + delta_theta(x_bj))
```

를 사용한다. `p0=0`인 child에 임의 양수를 넣지 않는다. Zero의 원인을 structural zero, observed zero, suppressed/missing으로 분리한 후, smoothing이 필요하면 그 규칙과 pseudocount를 outer actual과 독립적으로 사전등록한다. Suppressed/missing은 smoothing 대상이 아니다.

Aitchison distance는 양의 complete composition에만 사용한다. Zero·incomplete composition은 JS divergence, share MAE, absolute error와 coverage로 분리한다. 2-part composition은 child 두 행을 셀 때도 parent block 1개로 보고 logit/share difference 1개만 독립 정보로 취급한다.

### 3. Construct-stratified panel 실험

| panel 유형 | 평가 가능 주장 | 전이 제약 |
| --- | --- | --- |
| 시군구 GRVA | compiled regional-GVA allocation 구조 | 전국계정 method·workplace basis·revision을 설문 VA, 매출과 혼합 금지 |
| S-MMS survey VA | 조사 모집단 내 survey-VA 공간/산업 share | national-accounts GVA와 동일 여부, 10인 기준·parent·suppression·code gate 필수 |
| 포항 남·북구 매출 | 매출 2-part composition discovery diagnostic | GVA·EMD 성능 승격에 사용 금지; panel family 1개로가 아닌 1 block family |
| 포항 EMD 사업체·종사자 | 자체 변수의 allocation 및 feature 구조 진단 | GVA/매출 actual이 아님; cross-estimand diagnostic |

Metric은 `construct → panel family → outer block`순으로 계산한다. Construct가 다른 값을 합쳐 하나의 pooled WMAPE, bootstrap P, panel win count를 만들지 않는다. Cross-estimand transfer에서는 baseline residual function, shrinkage strength rule, feature-family ranking, uncertainty-to-shrinkage mapping만 이동하고 raw level·intercept·target scale을 이동하지 않는다.

### 4. Nested blocked validation

Outer split은 정보 생성 단위를 끊는 가장 강한 가능 split을 panel별로 선택한다.

1. 공간 panel: leave-one-province-out 또는 leave-one-region-group-out.
2. 장기 panel: leave-one-year-out/rolling blocked year를 추가하되 같은 지역의 인접 연도가 train/test에 동시 들어가는 의존성을 표시한다.
3. 산업 일반화: leave-one-industry-family-out.
4. 평가 패널 전이: leave-one-panel-family-out.

Outer test를 떼어낸 후 outer-train에서만 inner fold를 다시 만든다. Feature selection, missingness policy, scaling, encoding, zero treatment, 하이퍼파라미터, shrinkage, fallback/regret threshold, size-bin threshold를 모두 inner fold에서 선택한다. Panel-global preprocessing 또는 전체기간 quantile을 사용하지 않는다.

Outer 평가는 최소 3 block이며, 강한 transfer grade는 physical-source/construct family가 실질적으로 다른 panel family 2개 이상을 요구한다. 단일 workbook의 지역·연도 slice는 panel-family 수를 늘리지 않는다. Cross-panel target panel에서 random effect, scaler, missingness threshold, intercept를 추정하면 transfer가 아니라 target adaptation이므로 별도 진단으로 낮춘다.

### 5. Panel-level bootstrap·macro·downside·small cell

주 분석의 재표집 단위는 child 행이 아니라 parent block이다. 패널 패밀리가 충분하면 `panel family → parent block`의 2단계 cluster bootstrap을 사용한다. Panel family가 2개뿐이면 bootstrap CI·P를 강한 확률 증거로 해석하지 않고 exact family wins, outer-block delta 분포, leave-one-family-out 감도를 병기한다.

필수 metric은 다음과 같다.

- primary co-gate: construct별 pooled WMAPE + macro parent-block WMAPE.
- composition: share MAE(%p), 양의 complete block의 Aitchison distance 또는 일반 JS divergence.
- distribution: median APE, p90 APE, absolute error.
- downside: worst parent-block WMAPE change, outer-fold win ratio, panel-family win ratio, new `APE>20%` cell count.
- size: zero, near-zero, small, medium, large 별 WMAPE·absolute error·coverage.
- accounting: raw/reconciled child error, parent aggregation error, reconciliation correction magnitude.

Small-cell bin boundary는 outer actual 분포를 보고 정하지 않는다. 고정된 official unit의 absolute threshold 또는 outer-train quantile로만 정하고 test에 적용한다. Actual 또는 baseline이 near-zero인 cell은 MAPE를 primary로 쓰지 않고 absolute error·share error·group coverage를 중심으로 보고한다.

### 6. Cross-panel transfer matrix

다음 키를 갖는 전이 행을 사전등록한다.

```text
(train_panel_family, test_panel_family, axis, construct_distance,
 transferred_object, outer_fold_id, validation_mode)
```

`transferred_object` 허용값은 `baseline_residual_function`, `share_correction_strength`, `feature_family_ranking`, `uncertainty_to_shrinkage_mapping`이다. Cross-estimand는 diagnostic grade만 받고, `C0/C1` 패널에서 같은 전이 객체가 기준선을 안정적으로 이긴 경우에만 transfer promotion에 산입한다.

### 7. Candidate budget·identity

- 축별 model identity: baseline 1 + statistical 2 + nonlinear/ML 1 + partial-pooling 1 + compositional 1, 최대 6.
- alpha 최대 8, XGBoost 최대 24, softmax/partial-pooling 최대 12, shrinkage/threshold 최대 11.
- 모든 grid는 outer 결과 열람 전 hash-lock. Outer 당 총 fit 수, inner fold 수, early-stop call 수를 manifest에 기록.
- `model_spec_hash`, `fit_data_hash`, `feature_hash`, `prediction_hash_raw`, `prediction_hash_reconciled`를 보존.
- raw prediction hash가 같은 후보는 alias로 병합. Reconciliation 후만 같아진 경우에는 raw difference를 유지하되 독립 성능 후보 수를 부풀리지 않음.
- 결과가 나쁘다는 이유로 model, feature, threshold, panel, window를 추가하지 않음. Loop 2는 명백한 bugfix 또는 사전등록 ablation만 허용.

## 금지할 해석

1. Prior-exposed/latest-revised 패널의 nested CV를 `독립 확증`, `clean holdout`, `historical real-time performance`로 부르지 않는다.
2. Upper analog의 WMAPE·share MAE를 읍면동×소분류×월 fine accuracy 또는 공식 5% 달성으로 표현하지 않는다.
3. GRVA, survey VA, 매출, 고용, 사업체, 생산, 시설 activity의 raw error를 하나의 pooled metric·bootstrap·panel win으로 합치지 않는다.
4. 종사자·사업체 자체 변수의 allocation 성공을 GVA/매출 allocation accuracy로 승격하지 않는다.
5. S-MMS survey VA를 national-accounts GVA와 동의어로 쓰지 않고, 모집단·규모 기준·unit·suppression 차이를 버리지 않는다.
6. 매출 공간 구성의 성공을 GVA 공간 구성으로 직접 전이하지 않는다.
7. 두 child를 2개 독립 표본으로 셀 때처럼 p-value/CI를 계산하지 않는다.
8. Suppressed/missing child를 0 또는 parent residual로 복원하지 않고, 사후 complete-case subset으로 좋은 block만 선택하지 않는다.
9. Stable geography/KSIC subset 결과를 전체 지역·산업 universe에 확대하지 않는다.
10. Parent 합일치, Phase283 accounting PASS, candidate의 reconciliation-only gain을 prediction accuracy improvement로 세지 않는다.
11. Pooled WMAPE 하나가 좋다고 macro·small-cell·worst-block 악화를 무시하지 않는다.
12. Bootstrap 반복 수를 독립 cluster 수로 세지 않고, panel family 2개의 bootstrap `P>=0.80`을 확증적 유의성으로 표현하지 않는다.
13. Outer 결과를 본 후 잘되는 연도·지역·산업만 남기거나 grid·fallback·size threshold를 바꾸지 않는다.
14. Development candidate를 final cube 운영 채택, production readiness, fine shadow accuracy로 표현하지 않는다.

## 필요한 데이터 계약

### Panel registry

각 `panel_id` 행에 다음이 필요하다.

```text
source_family, axis, construct, statistical_unit, coverage_threshold,
geography_parent, geography_child, geography_attribution,
industry_parent, industry_child, ksic_revision,
time_parent, time_child, unit,
parent_source_id, parent_available, child_universe_complete,
suppression_rule_resolved, other_unclassified_policy,
boundary_mapping_status, ksic_mapping_status,
vintage_class, prior_exposure_class, validation_mode,
transfer_distance_vector, use_decision, exclusion_reason,
raw_path, sha256, encoding, schema_hash
```

`parent_available=true`는 child actual 합으로 parent를 만들 수 있다는 뜻이 아니라, 같은 source·unit·coverage·period의 official parent row/series가 있다는 뜻으로 정의한다.

### Block/universe contract

```text
panel_id, block_id, parent_key, child_key, reference_period,
construct, unit, parent_value_available, child_status,
suppression_status, public_child_mass_coverage,
boundary_stable, ksic_bridge_status, include_reason, exclude_reason
```

`child_status` 값은 `OBSERVED`, `OBSERVED_ZERO`, `SUPPRESSED`, `MISSING`, `OUT_OF_UNIVERSE`, `OTHER_UNCLASSIFIED`를 분리한다. Whole-block 평가 제외와 public mass coverage를 보고하되, excluded block을 0 error로 세지 않는다.

### Fold registry

```text
axis, panel_id, panel_family, outer_fold_id, outer_block_type,
outer_train_blocks_hash, outer_test_blocks_hash,
inner_fold_id, inner_train_blocks_hash, inner_valid_blocks_hash,
feature_cutoff, preprocessing_fit_scope,
model_selection_scope, random_seed, split_hash
```

Train/inner/outer block 교집은 0이어야 하며 같은 physical source/panel family의 의존 구조를 split registry에 쓴다.

### Feature contract

```text
feature_name, source_id, construct_role, reference_period,
release_date, revision_date, available_from, vintage_class,
transform, parent_relative_definition, missing_policy,
scaler_fit_fold, encoder_fit_fold, target_derived_flag, feature_hash
```

`target_derived_flag=true`, outer cutoff 후 `available_from`, current snapshot을 historical vintage로 쓴 feature는 즉시 제외한다. Latest-vintage structural mode에서도 target-derived feature는 허용하지 않는다.

### Candidate·prediction·metric contract

```text
candidate_id, model_family, baseline_offset, feature_set_id,
hyperparameter_grid_hash, fit_budget, model_spec_hash,
fit_data_hash, feature_hash, alias_of

panel_id, panel_family, construct, outer_fold_id, block_id, child_key,
actual_status, size_bin, baseline_prediction_raw,
candidate_prediction_raw, baseline_prediction_reconciled,
candidate_prediction_reconciled, parent_value,
reconciliation_correction, prediction_hash_raw,
prediction_hash_reconciled, validation_mode, claim_limit

metric_name, construct, panel_family, outer_fold_id, block_id,
baseline_value, candidate_value, delta, unit, coverage,
bootstrap_unit, ci_low, ci_high, p_candidate_better
```

Suppressed target value는 prediction/metric 테이블에 복원하지 않는다. Metric output은 raw/reconciled, allocation-only/end-to-end, latest-vintage/pseudo-real-time을 별도 row로 보존한다.

## 예상 실패모드

1. **Construct pooling bias:** 서로 다른 estimand의 규모가 큰 panel이 pooled WMAPE와 model selection을 지배한다.
2. **Same-source pseudo replication:** 같은 workbook/table의 연도·지역 slice를 독립 panel family로 세어 transfer grade가 부풀려진다.
3. **Outer leakage:** 전체 panel scaler, imputer, size quantile, zero replacement, early stopping이 outer target을 사용한다.
4. **Held-out-level leakage:** partial pooling이 held-out region/panel의 actual로 random effect를 추정하고 전이로 오인한다.
5. **Suppression reconstruction:** suppressed child를 0 또는 parent residual로 채워 complete block을 만든다.
6. **Boundary survivorship:** 결과를 본 후 성능이 좋은 stable region/KSIC subset만 남긴다.
7. **Reference-part denominator instability:** ALR의 기준 child가 fold별로 0/억제되거나 작은 child라 log-ratio가 폭발한다.
8. **Closure illusion:** reconciliation으로 합은 맞지만 raw child shape은 기준선보다 나쁘다.
9. **Alpha-zero prevalence:** inner fold에서 대부분 alpha=0/baseline fallback이 선택되어 feature family에 신호가 없다.
10. **Alias inflation:** 다른 model 이름이 같은 raw prediction을 생성하여 선택 다양성이 과장된다.
11. **Large-cell capture:** pooled WMAPE는 개선되지만 macro, small-cell, p90, worst block은 악화된다.
12. **Weak bootstrap:** 독립 panel family/parent block이 적은데 행 bootstrap으로 매우 좁은 CI와 높은 P를 만든다.
13. **Cross-estimand sign reversal:** 고용/매출에서 좋았던 correction이 GVA/설문 VA에서 반대 방향으로 작동한다.
14. **Latest-vintage leakage language:** latest-revised structural backtest를 pseudo-real-time으로 표현한다.
15. **Candidate-budget creep:** outer result 후 새 feature, threshold, panel, shrinkage, XGBoost grid를 추가한다.

## 중단 기준

다음 중 하나라도 해당하면 해당 panel·축·후보를 중단한다.

1. Parent·child가 같은 construct·unit·coverage·period임을 증명할 수 없거나 child-derived parent만 존재한다.
2. Suppression/other/unclassified 규칙이 미해결이고 complete block을 만들려면 0 대체·residual 복원이 필요하다.
3. Stable geography/KSIC mapping이 lossless 또는 사전등록 many-to-one subset으로 닫히지 않는다.
4. 가용 가능 outer block이 3개 미만이다. 수치는 진단로만 남기고 promotion은 `U/limited`.
5. 서로 다른 physical/construct panel family가 2개 미만이다. Cross-panel transfer grade A를 금지한다.
6. Outer target이 feature/preprocessing/hyperparameter/fallback/threshold 선택에 한 번이라도 사용됐다.
7. Target shuffle, spatial permutation, industry label permutation, baseline-only reconstruction, noise feature control이 사전 정의된 수준에서 기준선을 체계적으로 이긴다.
8. Raw operator가 기준선을 악화하고 post-reconciliation에서만 개선된다.
9. Worst parent-block 악화가 `2.0%p`를 넘거나 신규 `APE>20%` cell 증가가 사전 허용범위를 넘는다.
10. Alias 병합 후 독립 candidate identity가 사전등록 최소 비교조차 수에 미달한다. 새 후보를 보충하지 않고 남은 registry로 종료한다.
11. 최대 2 loop를 소진했거나 Loop 2 수정이 bugfix/사전 ablation 범위를 넘는다.
12. 대부분 outer fold에서 alpha=0/baseline fallback이 선택되거나 모든 동결 후보가 상대개선 `1%` 미만이면 기준선을 유지하고 tuning 확장을 중단한다.
13. Construct distance `C2/C3` 결과만으로 transfer promotion을 해야 하는 상태다. Diagnostic으로만 보고한다.

## 참고 공식문서·논문

다음은 Phase290 Goal이 지정한 1차 방법론 근거다. 이 memo는 해당 문헌이 현재 repository panel의 적합성을 직접 증명한다고 간주하지 않는다. Sol Lock 1 전에 원문 URL/DOI·edition·적용 범위를 출처 ledger에 고정해야 한다.

1. Eurostat, *Manual on Regional Accounts Methods* (2013), DOI `10.2785/33649` — 지역계정의 공간 귀속·compile 개념을 survey/business-location construct와 분리하는 근거.
2. Rao & Molina, *Small Area Estimation*, 2nd ed. (2015) — 도메인 간 partial pooling, small-area 편향·분산, new-domain prediction의 제약.
3. Aitchison (1982), “The Statistical Analysis of Compositional Data,” DOI `10.1111/j.2517-6161.1982.tb01195.x` — simplex, log-ratio, child 의존성 처리.
4. Hyndman et al. (2011), “Optimal Combination Forecasts for Hierarchical Time Series” — 계층 정합성과 base prediction 성능을 분리할 필요.
5. Wickramasuriya, Athanasopoulos & Hyndman (2019), “Optimal Forecast Reconciliation for Hierarchical and Grouped Time Series Through Trace Minimization” — reconciliation을 base forecast 정확도와 혼동하지 않는 근거.
6. Tashman (2000), “Out-of-sample Tests of Forecasting Accuracy” — rolling/blocked out-of-sample 평가와 forecast origin 구조.
7. Varma & Simon (2006), “Bias in Error Estimation When Using Cross-validation for Model Selection,” DOI `10.1186/1471-2105-7-91` — 모델 선택과 오차 평가를 같은 fold에서 하면 생기는 냙관 편향, nested CV 필요성.
8. Cawley & Talbot (2010), “On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation,” *JMLR* 11:2079–2107 — hyperparameter/feature search budget 제한과 outer 성과 미열람 계약.
9. IMF, *Quarterly National Accounts Manual — 2017 Edition*, Chapter 6 — benchmarking/reconciliation 합계조건과 시간 형상 오차의 분리. 시간축 교차 진단에 적용하되 공간 construct 동형성을 직접 증명하지는 않음.

## falsification·promotion gate

### Falsification suite

| 시험 | 기대 결과 | 기각 조건 |
| --- | --- | --- |
| target shuffle | 기준선 대비 개선 소실 | 후보와 비슷한 개선 |
| spatial label permutation | rank·share·log-ratio 성능 악화 | 정상 label과 유사 |
| industry label permutation | industry interaction 효과 소실 | 정상 산업과 유사 |
| baseline-only reconstruction | S0 prediction/hash와 일치 | 성능 개선 또는 hash 불일치 |
| random-noise feature | 선택 비율 낮음, outer 개선 없음 | 체계적 선택·개선 |
| future feature/t+1 placebo | pseudo-real-time에서 선택 금지, 사용 시 현저한 차이를 leakage 증거로 표시 | 정상 candidate로 혼합 |
| row bootstrap placebo | block bootstrap보다 과도하게 좁은 CI임을 진단 | row bootstrap만으로 promotion |
| reconciliation-only ablation | raw 개선과 post gain을 분리 | post-only gain을 operator PASS로 표현 |
| leave-one-panel-family-out | target-family adaptation 없이 적용 | target actual/scaler/random effect 사용 |

### Promotion gate

축별 `retrospective_transfer_candidate`는 같은 construct 또는 `C0/C1` 개발 panel 내에서 다음을 모두 만족해야 한다.

1. pooled WMAPE 상대개선 `>=1%`.
2. macro parent-block WMAPE 비악화, 권장 상대개선 `>=0.5%`.
3. outer block 과반수 개선, 최소 3 block.
4. 실질적으로 다른 panel family 최소 2개 중 과반수 개선. 2 family에서 1/2는 과반수가 아니므로 승격 불가.
5. worst parent-block 악화 `<=2.0%p`.
6. 신규 `APE>20%` cell 증가 0 또는 Sol Lock 1의 사전 허용범위 이내.
7. parent/panel-level bootstrap `P(candidate better)>=0.80`. 독립 cluster가 적으면 이 gate를 완화하지 말고 evidence grade를 낮춤.
8. leakage·schema·suppression·construct·negative-control veto 0.
9. raw operator가 기준선 대비 비악화. Reconciled-only improvement는 기각.
10. small-cell WMAPE·absolute error, p90, macro region/industry에서 사전등록 downside gate 통과.

Grade A는 위 gate와 cross-panel transfer를 2개 이상 panel family에서 통과한 개발용 후보다. Grade B는 복수 outer block은 통과했으나 family transfer가 제한된 후보다. `C2/C3` diagnostic은 Grade A/B의 panel-family 요건에 단독 산입하지 않는다.

`upper analog 5%`는 construct별 pooled WMAPE·macro parent-block WMAPE가 모두 `<=5%`, outer block `>=5`, 상대개선·downside·bootstrap·control gate가 모두 PASS인 retrospective upper-resolution task에서만 제한적으로 사용한다. `fine 5%`, `공식 5% 달성`, `독립 확증`은 계속 금지다.

Shadow의 최소 계약(축별 A 2개 이상, 나머지 축 B 이상, pairwise joint PASS, red-team 제한 승인)을 만족하지 못하면 candidate registry만 남기고 shadow cube를 만들지 않는다. 어떤 경우에도 Phase290에서 final cube를 바꾸지 않는다.

## GO/LIMITED/NO-GO

**현재 판정: `LIMITED_GO_FOR_PANEL_CONTRACT_AND_SOL_LOCK_PREPARATION`.**

- **GO:** construct-stratified upper-panel inventory, transfer-distance vector, suppression/boundary/KSIC stable-subset contract, candidate·feature·fold·metric registry, nested blocked split, panel-level bootstrap 계약, negative-control 계약을 작성하고 hash-lock 검토를 준비할 수 있다.
- **LIMITED:** prior-exposed/latest-revised panel의 결과는 development-only이며, cross-estimand panel은 diagnostic으로만 쓴다. Outer block 3개 미만, panel family 2개 미만, unresolved suppression/parent/mapping은 panel/axis grade를 U·limited로 낮춘다.
- **NO-GO:** Sol Lock 1 전 Phase290 actual 재파싱, 성능 계산, model fit, candidate 선택, outer 열람, threshold 수정, pseudo-actual, fine accuracy/5% 주장, shadow/final cube 연결.

수치 실험 전 최소 요건은 panel-specific parent/child/construct/suppression 계약, fold-local preprocessing, candidate budget, primary co-gate, downside/small-cell rule, cross-panel transfer object, falsification suite가 하나의 Sol Lock 1 hash에 동결되는 것이다.
