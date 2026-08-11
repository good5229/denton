# 검토 대상

`reports/phase289_agent_memos/B_resolution_contract.md`에 대한 `hierarchical_model_methodologist`의 Round 1 역방향 교차검토다. 검토 범위는 isomorphic coarse-resolution validation의 정의, 평균 5% 계약, 독립 block과 bootstrap, metric, candidate budget, zero·suppression, reconciliation 전후 분해다. 새 outer actual을 열거나 새 성능을 계산하지 않았다.

## 동의하는 점

B는 다음 핵심 경계를 정확히 세웠다.

- fine actual이 없으므로 읍면동×소분류×월 5% 정확도 주장을 금지한다.
- GVA·매출·사업체·종사자·시설 activity를 같은 criterion으로 섞지 않는다.
- parent 합계보존과 child shape 예측성능을 분리한다.
- composition을 parent block 단위로 split·bootstrap하고 child 행을 독립 표본으로 세지 않는다.
- actual-parent allocation-only와 forecast-parent end-to-end를 분리한다.
- Phase279 discovery actual, current revised vintage, target-derived weight의 재사용을 차단한다.
- 5% 절대수준만으로 채택하지 않고 상대개선·fold·downside·negative control을 함께 요구한다.

따라서 B의 큰 방향은 **승인 가능**하다. 다만 현재 문구를 그대로 preregistration에 옮기면 Goal의 primary metric과 B의 5% metric이 충돌하고, “독립 parent block” 수가 과대계상되며, 분기·중분류 analog가 월·소분류에 완전 동형이라는 인상을 줄 수 있다. 또한 candidate 탐색 budget과 zero/reconciliation 연산이 구현 가능한 수준으로 고정되지 않았다. 아래 수정은 outer actual 공개 전에 필수다.

## 반박 또는 누락

**1. 동형성은 이진 PASS가 아니라 축별 차이표와 등급이 필요하다.**

- `시도→시군구`와 `시→읍면동`은 같은 지역분할 방향이지만 child 수, 규모 불균형, 생활권 통근, local-unit 밀도, 경계 변경 빈도가 다르다. 같은 parent-relative 변환만 썼다고 완전 동형이 아니다.
- `연→분기`는 `연→월`의 시간합 제약을 재현하지만 4-way와 12-way branching, 월내 공표 ragged edge, intra-quarter 계절성은 검증하지 않는다. T-A는 `partial temporal isomorphism`으로 표기하고, 월 prediction을 분기 합산해 actual과 비교하는 T-B가 가능할 때만 월 연산자와 한 단계 더 가깝다고 써야 한다.
- `제조업 전체→16개 중분류`는 `중분류→소분류`와 계층 방향은 같지만 fine 단계의 zero·suppression·희소성·KSIC revision·branching ratio가 훨씬 크다. I-A PASS는 산업연산의 구조적 후보이지 소분류 transfer grade A의 충분조건이 아니다.
- 각 analog row에 `construct_match`, `operator_direction_match`, `feature_family_match`, `normalization_match`, `branching_ratio_gap`, `sparsity_gap`, `vintage_match`, `boundary_revision_risk`를 기록하고, 하나라도 핵심 불일치면 `partial_isomorphism` 또는 `non_isomorphic`로 내려야 한다.

**2. Goal PASS primary와 5% 절대목표 metric을 분리해야 한다.**

B는 `macro_parent_wmape_pct`를 주 primary label로 선언했지만 Phase289 Goal의 축별 PASS는 `overall WMAPE 상대개선`을 primary로 하고 macro metric은 비악화 guard로 둔다. 이를 바꾸면 사전 Goal 계약과 충돌한다. 다음처럼 고쳐야 한다.

- **채택 primary:** pooled overall child-value WMAPE와 그 baseline 대비 상대개선.
- **5% 절대목표:** macro parent-block WMAPE와 pooled overall WMAPE가 모두 5.00% 이하인지 보는 별도 co-gate.
- **공정성 guard:** macro-region/industry/period WMAPE 비악화, worst group, p90, 신규 APE>20% cell.

**3. 5%는 축 사이에 직접 비교 가능한 공통 난도가 아니다.**

actual parent를 쓴 block WMAPE는 share L1 distance이고, child 수가 많을수록 같은 child당 share MAE에서도 커진다. `block WMAPE=n_g×share MAE`라는 B의 식은 맞지만, 바로 그 이유로 2-child 구 과제와 16-child 산업 과제, 200-child fine 과제의 5%는 같은 난도가 아니다. 다음을 함께 고정해야 한다.

- child cardinality와 active child count 분포.
- `share_mae_pp`와 `total_variation_pct=50×L1 share distance`.
- 5%는 각 등록 analog 내부에서만 판정하며 축 간 우열이나 fine 5%로 환산하지 않는다는 문구.
- child universe가 suppression 또는 crosswalk로 달라지면 동일 5% 계약으로 비교하지 않는다는 규칙.

**4. 최소 5 block은 “강한 5% 문구” 등급이지 Goal 진입 gate를 대체하면 안 된다.**

B의 최소 5개 정보적으로 독립적인 block 요구는 보수적으로 타당하지만 Goal은 3개를 numeric 진입 최소로 정한다. 따라서 다음 2단계로 명시해야 한다.

- 3~4 independent outer clusters: Goal metric 계산과 제한적 candidate 판정은 가능하되 `5pct_point_estimate_limited_support`.
- 5개 이상 independent outer clusters와 bootstrap 조건 충족: `upper_analog_5pct_supported` 문구 가능.

여기서 “5 parent blocks”가 아니라 **5 outer split units 또는 5 독립 cluster**여야 한다. 같은 year의 여러 region×industry parent는 공통 경기충격·공통 official revision을 공유하므로 독립 5개로 세면 안 된다.

## 필요한 추가 증거

**독립 block 정의**

| 축 | outer split unit | composition metric unit | bootstrap primary cluster | 보조 stress cluster |
| --- | --- | --- | --- | --- |
| 공간 | province×target-year 전체 | province×industry×year의 sigungu vector | province×year | province, industry |
| 산업 | target-year 또는 leave-one-region | region×industry-parent×year의 child-industry vector | year; wider panel이면 region×year | region, child industry |
| 시간 | target year 전체 | region×industry×year의 4-quarter vector | year | region, industry |
| joint | preregistered joint outer unit | available joint parent cube | joint outer unit | region/year/industry margin |

- 같은 composition의 child 행을 split하거나 bootstrap하지 않는다.
- 시간축에서 region×industry×year 수백 개를 독립 block처럼 재표집하면 공통 target-year shock를 무시해 `P(model better)`가 과도하게 커진다. year cluster bootstrap이 primary여야 한다.
- 공간축도 같은 province-year 안 산업을 독립 outer 승리로 세지 않는다. fold win은 outer split unit별로 계산하고, parent composition별 승리는 secondary다.
- 독립 outer cluster가 3개뿐이면 `B=2,000` bootstrap 복제는 정보량을 늘리지 않는다. paired block bootstrap과 함께 fold sign table, leave-one-cluster-out delta, 최소/최대 delta를 의무 보고한다.

**metric 명세**

- pooled WMAPE는 Goal의 exact `%` 식과 `*_wmape_pct` 단위를 쓴다.
- macro parent WMAPE는 먼저 parent composition별 WMAPE를 구한 뒤 동일가중 평균한다. parent에 child가 많다는 이유로 parent가 여러 번 가중되지 않아야 한다.
- share MAE는 `100×mean_child(abs(actual_share-predicted_share))`를 parent별 계산 후 parent 동일가중 평균한다.
- Aitchison distance는 zero 처리 후 parent composition 한 개가 한 관측이다. zero sensitivity에서 후보 순위가 바뀌면 `unstable`로 하고 PASS 근거에서 제외한다.
- candidate-vs-baseline bootstrap은 paired loss difference를 같은 cluster에서 계산한다. `P(candidate better)=mean(delta>0)`와 5% 수준확률을 별도로 보고하며 하나로 대체하지 않는다.
- `P(M<=5%)`는 작은 cluster 수에서 확정적 보장처럼 표현하지 않는다. 3~4 clusters에서는 point-estimate label만, 5 이상에서도 bootstrap percentile interval·leave-one-out 범위를 함께 제시한다.
- macro-region/industry/period는 primary WMAPE를 집단별로 계산한 뒤 동일가중한다. cell APE 평균을 macro WMAPE라고 부르면 안 된다.

**수정 요구:** B의 preregistration 표에 `outer_split_unit`, `composition_unit`, `bootstrap_cluster`, `fold_win_unit`, `independent_cluster_count`, `child_cardinality`, `metric_unit_pct_or_pp`를 필수 필드로 추가한다.

## 반증 시험

**candidate budget**

B에는 `candidate≤5`, 위험표의 “축별 후보 최대 2개”, 여러 log-ratio·partial-pooling·temporal 방법이 혼재해 실제 탐색량이 불명확하다. Goal의 상한과 일치하도록 다음을 명시해야 한다.

| 축 | baseline | statistical candidates | residual/ML | safety policy | 최대 inner 적합 수/outer fold |
| --- | --- | --- | --- | --- | ---: |
| 공간 | S0 1개 | pooled CLR Ridge, partial-pooling Ridge 최대 2개 | 기본 0개 | baseline shrinkage 1개 | 16 |
| 산업 | I0 직전 GVA share 1개; 종사자 share는 comparator | pooled CLR Ridge, partial-pooling Ridge 최대 2개 | 기본 0개 | baseline shrinkage 1개 | 16 |
| 시간 | T0 proportional Denton 1개 | Chow-Lin 1개, Fernández/Litterman 사전고정 covariance family 1개 | Denton+CLR Ridge 최대 1개 | baseline shrinkage 1개 | 16 |
| joint | J0 1개 | 축별 PASS 조합만 | 신규 적합 0개 | adaptive/conservative 최대 2개 | 0 |

- Ridge penalty grid는 4개 이하, Chow-Lin rho는 6개 이하, Fernández/Litterman covariance 설정은 합계 6개 이하로 한다.
- 안전정책 `gamma∈{0,.25,.5,.75,1}`은 새 학습모델이 아니라 inner prediction 조합이다. 동률이면 gamma가 작은 쪽, 최종적으로 baseline을 선택한다.
- Sol 승인 없이 XGBoost를 추가하지 않는다. 추가 시에도 residual slot 하나와 최대 8개 configuration 안에서만 허용한다.
- outer actual을 본 뒤 candidate family·grid·gamma·fallback을 추가하지 않는다. best gamma=0이 outer 다수이면 동일 feature family 탐색을 중단한다.

**zero와 suppression**

B가 zero provenance를 모르면 log-ratio를 BLOCKED로 둔 것은 맞지만, `zero-aware two-part model 또는 검증 가능한 multiplicative replacement`는 구현 계약으로 부족하다. 다음 순서를 고정해야 한다.

1. official metadata로 `true_zero`, `not_applicable_structural_zero`, `suppressed`, `missing`, `rounded_zero`를 분리한다.
2. suppressed/missing child를 0으로 두거나 parent 잔차로 역산하지 않는다.
3. published child 합이 official parent와 닫히지 않으면 coverage mass를 계산한다. 공식 `other/suppressed aggregate` bucket으로 완전폐쇄할 수 있을 때만 그 coarsened universe를 사전등록해 사용한다. 임의 배분이 필요하면 해당 parent block은 numeric composition 평가에서 제외한다.
4. true/structural zero가 있으나 composition은 완전 관측이면 value WMAPE·share MAE는 계산할 수 있다. log-ratio/Aitchison만 고정 two-part 또는 replacement 규칙을 적용한다.
5. replacement는 outer actual의 최소 양수값으로 정하지 않는다. `epsilon∈{1e-8,1e-6}` 같은 사전고정 share sensitivity를 baseline과 candidate에 동일 적용하고, 결론이 바뀌면 Aitchison 근거를 제한한다.
6. `active_child_count`, `zero_count_by_type`, `suppressed_mass_unknown`, `coverage_mass`, `coarsening_rule`, `replacement_epsilon`을 parent block별 저장한다.

suppressed block을 단순 제외하면 대형·안정 산업만 남아 5%가 쉬워지는 selection bias가 생긴다. 포함/제외 block 수와 actual mass coverage를 반드시 보고하고, coverage threshold도 outer 공개 전에 고정해야 한다.

## gate 변경 제안

B의 reconciliation 표는 방향은 맞지만 `metric(after)-metric(before)`만으로는 baseline과 candidate의 model gain, reconciliation gain, interaction을 분리하지 못한다. 네 손실을 고정해야 한다.

```text
L_B_pre  = loss(baseline before joint reconciliation)
L_B_post = loss(baseline after  joint reconciliation)
L_C_pre  = loss(candidate before joint reconciliation)
L_C_post = loss(candidate after  joint reconciliation)

model_gain_pre  = L_B_pre  - L_C_pre
model_gain_post = L_B_post - L_C_post
recon_gain_B    = L_B_pre  - L_B_post
recon_gain_C    = L_C_pre  - L_C_post
interaction     = model_gain_post - model_gain_pre
```

- baseline과 candidate에는 같은 margin universe, 같은 WLS/MinT weight matrix, 같은 nonnegative rule을 적용한다.
- weight matrix·covariance shrinkage는 train residual에서만 고정한다. outer actual로 MinT covariance를 추정하면 누수다.
- parent별 inverse log-ratio closure는 composition link이고 joint multi-margin reconciliation과 분리해 기록한다. closure 전 raw CLR score를 value prediction처럼 평가하지 않는다.
- actual parent를 곱한 allocation-only prediction은 이미 해당 parent margin에 정확히 닫힌다. 그 0 aggregation error는 reconciliation gain이 아니다.
- raw negative count/value, clipping amount, closure L1 correction, joint reconciliation L1 correction을 모두 저장한다. clipping 후 정규화만 보존하면 큰 잘못을 숨길 수 있다.
- forced margin cell은 predictive WMAPE 평균에서 제외하고 `constraint_satisfied`로만 보고한다.
- signed parent/share/interaction은 Phase19 exact identity로, absolute loss는 Shapley 또는 preregistered one-axis counterfactual로 분해한다. 순서 하나의 단순 차감만으로 축 기여도를 단정하지 않는다.

**주장 문구 수정 요구**

- `upper analog 5% supported`는 analog의 해상도·construct·기간·independent cluster 수와 함께만 쓴다.
- 3~4 clusters 또는 suppression coverage 제한이 있으면 `point estimate only`를 붙인다.
- 연→분기 PASS는 intra-quarter 월 shape를 검증하지 않았음을, 제조업→중분류 PASS는 서비스업·소분류 sparsity를 검증하지 않았음을 같은 문단에 둔다.
- accounting PASS, allocation-only PASS, end-to-end PASS, pairwise joint PASS를 서로 다른 status field로 저장한다.
- 어떤 조건에서도 fine-resolution 평균 5%, fine cell WMAPE 검증, final cube 개선으로 바꾸지 않는다.

## 결론

**CONDITIONAL ACCEPT — B의 해상도 계약은 유지하되 위 수정 전 preregistration hash-lock은 보류한다.**

Sol에는 다음 우선순위를 권고한다.

1. Goal의 pooled overall WMAPE를 채택 primary로 유지하고 B의 macro-parent 5%를 별도 absolute co-gate로 분리한다.
2. parent block 수가 아니라 outer split cluster 수를 독립 support로 세고, 시간축은 year-cluster bootstrap을 primary로 둔다.
3. 공간·시간·산업 analog를 완전 동형으로 부르지 말고 branching·sparsity·frequency gap을 기록한 `partial isomorphism` 등급을 허용한다.
4. 축별 inner 적합을 16회 이하로 동결하고 joint에서 새 모델을 적합하지 않는다.
5. suppression closure와 zero replacement를 parent-block metadata 및 고정 sensitivity로 구현한다.
6. baseline/candidate의 동일 reconciliation에 대해 네 손실과 interaction을 저장한다.

이 여섯 항목이 Phase289 preregistration과 verifier에 반영되면 B는 `GO_FOR_PREREGISTRATION`; 반영되지 않으면 `LIMITED_METHOD_CONTRACT_NOT_HASHABLE`이다.
