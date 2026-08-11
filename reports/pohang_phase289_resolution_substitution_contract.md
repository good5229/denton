# Phase289 해상도 대체 검증 계약

## 0. 문서 상태와 사용 제한

- `contract_status`: `PRE_SOL_INPUT`
- `outer_actual_values_opened`: `false`
- `performance_metrics_computed`: `false`
- `sol_route_selected`: `false`
- `training_authorized`: `false`
- 기계판독 매핑: `data/processed/phase289_resolution_mapping.csv`

이 문서는 Sol이 실제값을 열기 전에 사용할 **해상도 대체 검증 계약**이다. 지역·시간·업종의 세부 목표를 직접 검증할 수 없을 때, 어떤 상위 해상도 actual을 어떤 제한 아래 유사과제로 사용할 수 있는지를 고정한다. 이 문서는 실제값 조회, 성능 계산, 모델 학습 또는 최종 세부 포항 큐브 교체를 승인하지 않는다.

## 1. 결정 근거와 충돌 해소

본 계약은 Phase289 Round0의 A–I·L 메모와 고정 pair 교차검토를 종합한다. 결론을 만들 때 다음 우선순위를 적용한다.

1. Goal 원문의 채택 metric과 5% 문구를 보존한다.
2. actual의 독립성·공식성보다도 먼저 **동일 추정대상인지**를 확인한다.
3. 집계 일치 검사와 예측 검증을 분리한다.
4. 노출된 actual은 재현·개발 증거로만 사용하고 확인적 증거로 승격하지 않는다.
5. 표본 지지도가 부족하면 점추정치를 주장 강도로 보완하지 않는다.

쟁점별 고정 결정은 다음과 같다.

| 쟁점 | 계약상 결정 |
|---|---|
| primary metric | `pooled_child_value_wmape_pct`; macro는 대체 primary가 아니라 절대 5% co-gate |
| 5% 목표 | macro parent-block WMAPE와 pooled WMAPE가 각각 5.00% 이하여야 함 |
| outer cluster 3–4개 | 수치 산출은 가능하나 `5pct_point_estimate_limited_support`; 지원된 5% 달성 주장 금지 |
| outer cluster 5개 이상 | 확률·상대·안전 gate까지 모두 통과할 때만 `5pct_supported` 문구 후보 |
| 시계열 actual | 2026Q1 최신개정 workbook은 latest-revised 구조 재분석만 가능; 당시 시점(as-of) 예측 주장 금지 |
| 업종 MMS actual | 기존 2020–2024 패널은 prior-exposed 개발 증거; 확인적 outer block은 0 |
| 제조업 부모 | 10인 이상 조사 자식 합을 전체 사업체 지역계정 부모와 동일시하지 않음 |
| 모델 수 | outer별 고유 fit 16개 이하; joint 단계의 신규 fit은 0 |
| reconcile 효과 | 모델 고유 개선과 사후 조정 개선을 4-loss로 분리 |

L 재현성 메모의 기계적 확인은 기술 증거로 사용하되, Round0 독립성 오염이 보고되었으므로 별도 독립표로 세지 않는다. 과거에 노출된 legacy actual도 같은 이유로 확인적 성능 증거가 아니다.

## 2. 목표 해상도와 대체 원리

최종 세부 목표는 개념적으로 다음 축의 곱이다.

`target = time(T) × space(S) × industry(I) × measure(M)`

상위 유사과제는 축 하나 이상을 상위 해상도로 치환하되, 나머지 구성요소와 분해 연산자가 최대한 같아야 한다. 예를 들어 시도→시군구 제조업 출하액 배분은 공간축 유사과제이지, 포항시→일반구 전업종 매출 검증 그 자체가 아니다.

각 행의 등급은 다음 8개 필수 차원과 2개 보조 차원으로 판정한다.

- 필수: `construct_match`, `operator_match`, `feature_family_match`, `normalization_match`
- 필수 gap: `branching_gap`, `sparsity_gap`, `vintage_gap`, `boundary_gap`
- 보조 gap: `statistical_unit_gap`, `price_basis_gap`

`isomorphism_grade`는 성능 등급이 아니라 **대체 가능성의 사전 구조 등급**이다.

| 등급 | 의미 | 허용 범위 |
|---|---|---|
| `B_PARTIAL_HIGH` | 추정대상과 방향이 가깝고 gap이 통제 가능 | 해당 construct·해당 축의 방법 선택 근거 |
| `C_PARTIAL_LIMITED` | 핵심 일부가 맞지만 일반화 gap 또는 노출 제약 존재 | 제한적 구조 재분석·민감도 근거 |
| `D_NON_ISOMORPHIC` | 중요 construct/operator/statistical-unit 불일치 | 실패 진단·부정 증거만 |
| `E_EVIDENCE_BLOCKED` | actual·vintage·부모·완전성 중 필수 증거 부재 | 수치 검증 금지 |

사전 계약 단계에서는 `A`를 부여하지 않는다. 어떤 상위 유사과제의 통과도 세부 포항 성능 통과를 의미하지 않으며, GVA 통과는 매출·출하액 통과를 의미하지 않는다.

## 3. 축별 상위 유사과제

### 3.1 공간축

1. `S_MMS_SHIPMENT_KSIC10`: KOSIS `DT_1FS1001_S`, 시도→시군구, KSIC10 제조업, 10인 이상 사업체, 출하액.
2. `S_MMS_SURVEY_VA_KSIC10`: 같은 조사틀의 조사 부가가치.
3. `S_GRDP_NOMINAL_GVA`: 시도→시군구·자치구, 명목 지역내총부가가치, 17개 광역 활동.

MMS는 각자 출하액 또는 조사 부가가치라는 **자기 추정대상**의 direct actual이다. 출하액을 매출로, 조사 부가가치를 국민계정 GVA로 바꾸어 해석하지 않는다. 10인 미만 사업체가 제외된 support shift, 비공개 셀, 조사 단위·코드북, 경계 crosswalk를 통과해야 한다.

S-GRDP는 명목 GVA 유사과제로만 쓴다. 분산작성과 상위 배분키 재사용으로 인한 순환성 위험이 있으므로 독립성 점검이 필수다. 포항시→일반구 GRDP actual이 아니며, 일반구 세분화 주장을 허용하지 않는다.

### 3.2 시간축

1. `T_GRDP_LATEST_REVISED`: 공식 2026Q1 최신개정 분기 GRDP workbook, 17개 시도, 상호 중복 없는 14개 활동, 2015–2025 연도.
2. `T_GRDP_STRICT_ASOF`: 같은 변수의 당시 최초공표 level과 당시 이용 가능 feature archive를 요구하는 엄격한 as-of 경로.

첫 경로는 하나의 최신개정 vintage이므로 latest-revised allocation 구조 재분석만 허용한다. 둘째 경로는 필요한 historical vintage가 확인될 때까지 `BLOCKED_NO_NUMERIC`이다. 첫 경로 성능으로 실시간 예측·nowcast·first-release 정확도를 주장하지 않는다.

분기 chain-linked 계열은 업종 합이 시장 GRDP와 가법적이라고 가정하지 않는다. 연간 부모를 held-out 분기에서 합성하면 이는 allocation counterfactual이고, 공식 연간 부모를 쓰면 그 release provenance를 별도로 고정한다.

### 3.3 업종축

1. `I_MMS_SURVEY_VA`: 시도 또는 시군구의 제조업 부모→KSIC 제조 세부업종, 조사 부가가치.
2. `I_MMS_SHIPMENT`: 같은 방향의 출하액.
3. `I_GRDP_NOMINAL_BROAD`: 지역 명목 GVA의 상위 활동→광역 활동 세분화.

MMS 2020–2024 패널은 prior-exposed이므로 개발·재현 용도에 한정한다. 자식 합으로 만든 부모는 독립 official parent가 아닌 counterfactual이다. 10인 이상 조사 universe와 전체 사업체 지역계정 universe를 hard reconciliation하지 않는다. target-year 사업체 수·종사자 수가 같은 release에서 나왔다면 ex-ante feature가 아니다.

KSIC 개정과 one-to-many crosswalk가 있으면 lossless common super-aggregate만 허용한다. 크기·proxy 기반 임의 가중 crosswalk는 금지한다.

### 3.4 결합축

결합축은 축별 통과를 단순 곱하지 않는다. `JOINT_SI`의 MMS 출하액·조사 부가가치만 구조적으로 검토 가능하고, `JOINT_IT`, `JOINT_ST`, `JOINT_3D`는 독립 joint actual·동일 vintage·완전한 부모/자식 체계가 없으면 수치 검증하지 않는다.

joint 단계에서는 축별 사전등록 연산자의 결합만 허용하며 신규 모델 fit은 `0`이다. 결합 actual과 사전등록 joint outer unit이 없는 경우 axis 결과로 joint PASS를 추론하지 않는다.

전체 route와 금지 주장은 CSV의 13개 행에 고정한다.

## 4. 집계 검사와 예측 검증의 분리

다음 두 검증을 명시적으로 다른 결과로 기록한다.

### 4.1 Aggregation/accounting check

- 목적: 부모–자식 합, crosswalk, 단위, 경계, 비음수, 반올림, suppression 처리의 기계적 일관성 확인
- 허용 입력: 같은 파일 안의 합계와 자식, 또는 공식적으로 정의된 동일 universe 부모
- 결과 문구: `ACCOUNTING_COHERENT` 또는 `ACCOUNTING_FAILURE`
- 금지: 이를 predictive accuracy, generalization 또는 5% 달성으로 해석

### 4.2 Predictive validation

- 목적: outer에서 전혀 사용하지 않은 actual 자식 구성에 대한 예측오차 평가
- 필수: 독립 outer cluster, inner-only 선택·튜닝, 고정된 feature availability, baseline과 candidate의 동일 평가 집합
- 결과 문구: 지원도에 따른 `INSUFFICIENT_NO_NUMERIC`, `LIMITED_POINT_ESTIMATE`, `SUPPORTED_CLAIM_ELIGIBLE`
- 금지: 자식 합으로 만든 부모를 독립 정답으로 중복 계산하거나 composition 행을 독립 fold win으로 세기

회계 오차가 0에 가까워도 예측오차가 작다는 뜻이 아니다. 반대로 actual의 반올림·비공개로 닫히지 않는 구성은 모델 실패와 데이터 완전성 실패를 분리한다.

## 5. 정확한 분할·composition·bootstrap·fold-win 단위

| 축 | outer split unit | composition unit | primary bootstrap cluster | fold-win unit |
|---|---|---|---|---|
| 공간 | `province×year` | `province×industry×year → sigungu vector` | `province×year` | `province×year` |
| 시간 | `target_year` | `region×activity×year → quarter vector` | `target_year` | `target_year` |
| 업종 | `target_year` | `region×industry_parent×year → child_industry vector` | `target_year`; `region×year`은 넓은 stress | `target_year` |
| 결합 | 사전등록된 `joint_outer_cluster` | 해당 joint child cube | 같은 `joint_outer_cluster` | 같은 `joint_outer_cluster` |

부모 composition 수, 자식 행 수, 시군구 수, 분기 수, 세부업종 수는 독립 cluster 수를 늘리지 않는다. 같은 연도·같은 release shock을 공유하는 행을 독립 bootstrap 표본으로 취급하지 않는다.

## 6. metric과 5% 주장 계약

### 6.1 Primary와 co-gate

Goal 채택 primary는 다음 pooled WMAPE다.

`pooled_child_value_wmape_pct = 100 × Σ|actual_child - predicted_child| / Σ|actual_child|`

부모 block별 WMAPE의 동일가중 평균을 `macro_parent_block_wmape_pct`로 별도 계산한다. 절대 5% 목표는 아래 두 조건의 **동시 통과**다.

- `pooled_child_value_wmape_pct <= 5.00`
- `macro_parent_block_wmape_pct <= 5.00`

분모가 0인 불완전 block은 조용히 제외하지 않고 zero 계약에 따라 별도 상태로 기록한다.

### 6.2 상대·안전 co-gate

5% 이하라는 절대 조건만으로 candidate를 채택하지 않는다. 같은 outer 예측에 대해 모두 요구한다.

- `relative_improvement_pct >= 1.00`
- 독립 fold의 절반 초과에서 baseline 대비 승리
- macro WMAPE non-worse
- 최악 block 열화 `<= 2.00 percentage points`
- 새로 발생한 `APE > 20%` block 수 `0`
- paired cluster bootstrap에서 `P(candidate better than baseline) >= 0.80`

5% 지원 문구에는 추가로 `P(macro WMAPE <= 5%) >= 0.80`을 요구한다. pooled와 macro의 point estimate만 5% 이하인 경우는 지원된 5% 주장에 충분하지 않다.

Sol 결과에는 `adoption_status`와 `absolute_5pct_status`를 별도 필드로 저장한다. 예를 들어 5.8%이지만 baseline을 통과 기준만큼 이기면 전자는 PASS일 수 있어도 후자는 `5PCT_TARGET_NOT_MET`이다. 4.8%이지만 baseline보다 나쁘면 후자는 point-estimate 조건을 만족해도 전자는 `CANDIDATE_NOT_ADOPTED`다.

### 6.3 표본 지지도 문구

| 독립 outer cluster | 허용 출력 | 금지 문구 |
|---:|---|---|
| 0–2 | `INSUFFICIENT_NO_NUMERIC`; 식별자·스키마·차단사유만 | 수치 성능과 5% 관련 모든 주장 |
| 3–4 | 수치와 `5pct_point_estimate_limited_support` | `5pct_supported`, 일반화, 배포 준비 |
| 5 이상 | 모든 절대·상대·확률·안전 gate 통과 시 `5pct_supported` 후보 | 세부 포항 직접 검증 또는 다른 construct 전이 |

prior-exposed outer는 개수가 충분해도 `REANALYSIS_ONLY`이며 지원된 확인적 주장으로 승격하지 않는다.

## 7. 후보 identity와 계산 예산

축별 outer마다 다음 family 예산을 적용한다.

- baseline: `1`
- statistical disaggregation: 최대 `2`
- residual/ML: 최대 `1`
- safety/shrinkage: 최대 `1`
- outer별 실제 고유 fit 총수: `<=16`
- joint 신규 fit: `0`

Fernández와 Litterman은 서로 다른 실제 fit으로 센다. 이름, hash 또는 hyperparameter 표기만 다른 동일 call graph는 별도 후보로 세지 않는다. 각 독립 identity는 아래를 모두 고정해야 한다.

1. objective와 loss
2. covariance/regularization
3. design matrix와 feature availability 시점
4. 실행 call graph
5. fit·fallback 조건
6. synthetic discrimination test 결과

`gamma=0`에서 baseline과 같아지는 shrinkage는 alias가 아니라 `baseline_retained_by_shrinkage` 상태다. 그러나 candidate 성공으로 세지 않는다. outer를 본 뒤 Fernández/Litterman 또는 feature family를 교체하는 것은 예산 위반이자 누수다.

## 8. 0·비공개·결측 계약

모든 셀은 값 사용 전에 다음 중 하나로 분류한다.

- `true_zero`
- `structural_zero`
- `rounded_zero`
- `suppressed`
- `missing`
- `positive_observed`

`suppressed`와 `missing`은 0으로 바꾸거나 residual로 채우지 않는다. 부모가 보이더라도 자식 일부가 비공개면 다음 중 사전등록한 한 방식만 허용한다.

1. 공식 `other` bucket이 있는 완전 구성 사용
2. 공개 자식만으로 정의된 공통 상위 aggregate로 coarsen
3. 해당 composition을 predictive metric에서 제외하고 데이터 완전성 실패로 보고

WMAPE와 share MAE는 complete composition에서 true zero를 포함할 수 있다. CLR/Aitchison 계열은 strictly positive support에서만 primary로 허용한다. 고정 epsilon은 sensitivity만 가능하고, outer 최소값을 보고 정한 epsilon은 금지한다. epsilon 선택에 따라 결론이 바뀌면 `ZERO_SENSITIVITY_UNSTABLE`로 판정한다.

suppression으로 안정적인 대형 셀만 남는 선택편향을 막기 위해 포함·제외 composition 수와 actual mass coverage를 함께 보고한다. 최소 coverage threshold는 actual을 열기 전에 Sol이 고정해야 하며, 미달이면 성능 수치를 계산하지 않고 `INSUFFICIENT_DISCLOSURE_COVERAGE`로 차단한다.

## 9. reconciliation 3단계와 4-loss 분해

모든 baseline과 candidate는 동일한 부모, 동일한 비음수 규칙, 동일한 reconciliation operator와 weight를 사용한다. 예측 산출물을 다음 세 단계로 저장한다.

1. `latent_residual_raw`
2. `axis_closed_parent_coherent`
3. `multi_margin_post_reconciliation`

동일 outer actual에 대해 다음 네 loss를 기록한다.

- `L_B_pre`: baseline의 reconciliation 전 loss
- `L_B_post`: baseline의 reconciliation 후 loss
- `L_C_pre`: candidate의 reconciliation 전 loss
- `L_C_post`: candidate의 reconciliation 후 loss

파생량은 다음과 같이 고정한다.

- `model_gain_pre = L_B_pre - L_C_pre`
- `model_gain_post = L_B_post - L_C_post`
- `recon_gain_B = L_B_pre - L_B_post`
- `recon_gain_C = L_C_pre - L_C_post`
- `interaction = model_gain_post - model_gain_pre`

candidate가 pre 단계에서 baseline을 이기지 못하고 post에서만 이기면 `RECONCILIATION_ONLY_GAIN`으로 reject한다. 모델 개선 주장에는 `model_gain_pre > 0`과 relative gate를 함께 요구한다. reconciliation 자체의 개선은 별도 결과이며 predictive model gain으로 합치지 않는다.

## 10. 전이 가능한 주장과 금지 주장

상위 유사과제가 모든 gate를 통과했을 때 허용되는 최대 문구는 다음과 같다.

> 사전등록된 상위 유사과제의 동일 construct·동일 분해 방향에서, 지정된 feature/normalization 체계가 baseline보다 개선되었으며 해당 상위해상도 표본의 절대 co-gate를 충족했다.

다음 주장은 항상 금지한다.

- 포항시 세부 지역·세부 업종·세부 시점 actual에서 5% 이하가 직접 확인되었다.
- 공간축 또는 시간축 하나의 PASS가 joint cube PASS를 뜻한다.
- 출하액 성능이 매출 또는 GVA 성능을 보장한다.
- 조사 부가가치가 국민계정 GVA와 동형이다.
- 최신개정 분기 GRDP 결과가 당시 시점 first-release nowcast 성능이다.
- 회계 closure가 predictive generalization이다.
- 자식 수가 많은 composition이 독립 표본 수를 늘린다.
- prior-exposed actual의 재분석이 확인적 외부검증이다.

최종 fine shadow로의 전이는 Goal의 별도 규칙, 즉 최소 2개 축 PASS, 이용 가능한 joint PASS, control/accounting/red-team을 충족한 뒤에도 **제한적 방법 전이**로만 기술한다. 최종 큐브 교체는 Phase289 범위 밖이다.

## 11. hard gate 레지스트리

| gate_id | 통과 조건 | 실패 시 |
|---|---|---|
| `G_ACTUAL` | official actual 식별자·단위·coverage·release URL/파일 고정 | 수치 검증 금지 |
| `G_CONSTRUCT` | criterion construct가 행의 자기 추정대상과 일치 | 다른 construct 전이 금지 |
| `G_PARENT` | 동일 universe의 독립 부모 또는 명시적 counterfactual 구분 | hard reconciliation 금지 |
| `G_FEATURE` | outer 시점 이용 가능성과 변환을 inner에서만 고정 | predictive 주장 금지 |
| `G_BOUNDARY_KSIC` | 경계·KSIC·통계단위 crosswalk 및 완전성 통과 | common aggregate로 축소 또는 차단 |
| `G_VINTAGE` | latest-revised/as-of 상태와 release provenance 고정 | nowcast/as-of 주장 금지 |
| `G_EXPOSURE` | prior exposure ledger와 confirmatory 여부 고정 | `REANALYSIS_ONLY` |
| `G_SUPPORT` | 독립 cluster 수와 지원 문구가 일치 | 표본수별 문구 강등 |
| `G_ZERO_SUPPRESSION` | zero taxonomy·비공개·결측 처리와 최소 actual-mass coverage를 outer 전 사전등록 | 해당 composition 제외 또는 coverage 미달 차단 |
| `G_PREREG` | route·split·metric·candidate·tie-break 고정 후 Sol | 결과 사용 금지 |
| `G_IDENTITY_BUDGET` | 실제 identity와 outer별 fit `<=16`; joint 신규 fit 0 | candidate family reject |
| `G_METRIC` | pooled primary·macro co-gate·relative/safety gate 모두 계산 | 채택 금지 |
| `G_RECON` | 동일 operator와 4-loss 분해; pre 모델 개선 존재 | `RECONCILIATION_ONLY_GAIN` reject |
| `G_CONTROL` | synthetic·permutation·accounting·negative control 통과 | 전이 금지 |
| `G_CLAIM` | 행별 transferable/forbidden claim 준수 | 결과 문구 차단 |

## 12. Sol 입력·출력 계약

Sol은 actual을 열기 전에 다음을 하나씩 결정해야 한다.

1. CSV의 `mapping_id` 중 실행할 단일 primary route
2. criterion construct 하나
3. official 파일·release·vintage와 prior-exposure 상태
4. exact parent/child universe와 zero/suppression 규칙
5. outer·composition·bootstrap·fold-win 단위
6. 최대 16 fit 안의 실제 후보 identity와 tie-break
7. pooled primary, macro absolute co-gate, relative·안전·확률 gate
8. 4-loss와 결과 문구 템플릿

Sol의 최소 산출물은 route decision, provenance manifest, fold registry, candidate identity registry, four-loss table, metric table, `adoption_status`, `absolute_5pct_status`, support label, hard-gate ledger다. `current_decision=BLOCKED_NO_NUMERIC` 또는 `NO_GO`인 행은 actual 값이나 성능을 열지 않고 차단 근거만 남긴다.

## 13. CSV 스키마와 enum

CSV primary key는 `mapping_id`이며 중복을 허용하지 않는다. 주요 enum은 다음과 같다.

- `axis`: `SPATIAL`, `TEMPORAL`, `INDUSTRY`, `JOINT_SI`, `JOINT_IT`, `JOINT_ST`, `JOINT_3D`
- `route_track`: `STRICT_CONFIRMATORY`, `RETROSPECTIVE_LATEST_REVISED`, `PRIOR_EXPOSED_DEVELOPMENT`, `METADATA_ONLY_BLOCKED`
- `construct_match`: `EXACT_OWN_ESTIMAND`, `PARTIAL`, `MISMATCH`, `UNKNOWN`
- `operator_match`: `DIRECTIONAL_MATCH`, `PARTIAL`, `MISMATCH`
- `feature_family_match`: `CONDITIONAL`, `PARTIAL`, `MISMATCH`, `UNKNOWN`
- `normalization_match`: `CONDITIONAL_EXACT`, `PARTIAL`, `MISMATCH`
- `isomorphism_grade`: `B_PARTIAL_HIGH`, `C_PARTIAL_LIMITED`, `D_NON_ISOMORPHIC`, `E_EVIDENCE_BLOCKED`
- `current_decision`: `PREREGISTRATION_ONLY`, `LIMITED_REANALYSIS_ONLY`, `DEVELOPMENT_ONLY`, `BLOCKED_NO_NUMERIC`, `NO_GO`

CSV의 gap 필드는 사전 위험 판정을 파이프로 연결한 기계판독 토큰이다. `transferable_claim`, `forbidden_claim`, `hard_gate`는 자연어 결과를 자동 생성하기 위한 allowlist/denylist이며, 이 문서보다 주장 범위를 넓힐 수 없다.
