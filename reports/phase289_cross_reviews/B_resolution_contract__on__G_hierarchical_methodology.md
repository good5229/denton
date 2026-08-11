# 검토 대상

- 대상: `reports/phase289_agent_memos/G_hierarchical_methodology.md`
- 대상 SHA-256: `613183dec0dfa19d49f42cfe3d97edc1b6700f1d5efcad891108ec786f9a81ac`
- 검토자 관점: Phase289 `resolution_contract_methodologist`
- 검토 범위: 상위 actual과 세부 target 사이의 동형성, 실제 독립 모델 identity, candidate budget, parent-block metric·bootstrap, 평균 5% 문구, reconciliation과 predictive validation의 분리, fine-resolution transfer claim
- 비검토 범위: source 자체의 최종 가용성, 모델 실행 결과, Sol route 선택

G는 Phase20의 temporal method label이 동일 prediction 복사라는 사실을 찾아내고, 후보별 source function·parameter·feature·prediction hash를 요구했다. 이는 중요한 선행 수정이다. 다만 hash가 다르다는 사실만으로 독립 방법 구현이 증명되지는 않고, hash가 같다는 사실만으로 항상 alias인 것도 아니다. 또한 후보 family를 하나의 slot으로 묶은 현재 budget과 5% 정의는 B의 해상도·주장 계약을 아직 충족하지 못한다.

## 동의하는 점

1. **부모총량과 child composition 분리:** parent block 안 share를 하나의 구성자료 표본으로 두고 child 행을 split하지 않는 제안에 동의한다. 이는 공간·업종·시간 연산자를 같은 동형 틀에서 비교할 수 있게 한다.
2. **강한 baseline의 offset residual:** `baseline + pooled log-ratio residual + shrinkage`를 기본 구조로 두고 gamma=0을 정식 결과로 인정한 점은 Phase19·269·278·279의 실패 증거와 일관된다.
3. **Phase20 method alias 기각:** 이름만 Denton·Chow-Lin·Fernández·Litterman으로 바꾼 동일 prediction은 독립 후보 성능 증거가 아니다. 실제 적합식, parameter receipt와 prediction provenance를 새로 요구해야 한다.
4. **실제 temporal method의 역할 구분:** proportional Denton을 movement-preserving baseline, Chow-Lin을 indicator regression, Fernández/Litterman을 다른 residual covariance 계열로 구분한 설명은 방법론적으로 타당하다.
5. **actual/proxy·construct 분리:** Phase278의 사업체·종사자 평균 share를 GVA/매출 actual로 쓰지 않고, Phase279 2024 매출을 새 confirmatory fold로 재사용하지 않으며, GVA·매출·시장가격 GRDP를 개념조정 없이 섞지 않는 데 동의한다.
6. **pre/post 비교의 기본 골격:** baseline과 candidate에 같은 reconciliation operator를 적용하고 `B_pre`, `B_post`, `C_pre`, `C_post` 네 손실을 보존하는 제안은 reconciliation-only gain을 분리하는 데 필요하다.
7. **actual-parent와 forecast-parent 분리:** actual parent를 쓰는 allocation-only counterfactual과 parent forecast까지 포함한 end-to-end 결과를 섞지 않는 데 동의한다.
8. **parent-block bootstrap:** 같은 block의 baseline과 candidate를 paired resampling하고 row bootstrap을 금지한 점, 2,000회 재표집이 작은 실제 표본 수를 늘리지 않는다고 명시한 점에 동의한다.
9. **fine claim 제한:** upper-resolution actual metric만 만들고 그 결과를 읍면동×소분류×월 5% 정확도로 전이하지 않는 원칙은 Phase288 계약을 유지한다.
10. **검색 중단:** gamma=0 반복, 사전 budget 소진 또는 신규 직접 feature 부재 시 같은 family의 tuning을 늘리지 않는 것은 연구자 자유도를 제한한다.

## 반박 또는 누락

1. **모델 identity가 hash receipt 수준에 머문다.** 서로 다른 wrapper·파일·parameter JSON이 같은 내부 solver와 같은 식을 호출해도 hash는 달라질 수 있다. 반대로 constant indicator, gamma=0 또는 degenerate annual benchmark에서는 독립 구현이 정당하게 같은 prediction을 낼 수 있다. 따라서 `prediction hash 동일 → alias`와 `hash 상이 → 독립`은 모두 충분조건이 아니다. 후보 identity에는 수학적 objective, stochastic/error covariance, aggregation matrix, indicator design matrix, parameter estimation path, fallback 조건과 executable call graph가 포함돼야 한다.
2. **의도된 gamma=0과 alias를 구분하지 않았다.** 안전정책이 gamma=0을 고르면 candidate output은 baseline과 같아야 한다. 이는 alias failure가 아니라 `baseline_retained_by_shrinkage`다. 반면 후보의 full-strength output이 모든 비퇴화 fixture에서도 baseline과 같다면 alias다. full-strength identity와 selected-policy identity를 별도 hash로 저장해야 한다.
3. **시간축 candidate budget이 family label로 축소됐다.** T1 Chow-Lin, T2 Fernández, T2 Litterman은 서로 다른 세 후보이지 “Fernández/Litterman family” 한 후보가 아니다. T3 Denton+CLR Ridge까지 실행하면 challenger가 네 개가 된다. Goal의 축별 `통계 2 + residual/ML 1 + 안전 1` 한도 안에서 Fernández 또는 Litterman 중 하나를 outer 공개 전 선택하거나, 나머지 하나를 비선택 sensitivity로 고정해야 한다.
4. **baseline도 복수일 수 있다.** 공간 S0의 `현행/last-share·indicator`, 산업 I0의 직전연도 GVA share와 별도 종사자 share는 각각 둘 이상의 baseline처럼 읽힌다. primary baseline은 축별 하나로 고정하고 다른 baseline은 secondary comparator로 명시해야 한다. “가장 약한 baseline 대비 개선”을 채택 기준으로 삼아서는 안 된다.
5. **fit budget과 score budget이 닫히지 않는다.** S1 4회+S2 12회 뒤 gamma 5개를 평가하면 총 16회인지 최대 80회인지 불분명하다. Chow-Lin rho 6, covariance 6, T3 Ridge 4 뒤 gamma 및 indicator 조합이 곱해질 수도 있다. 각 축에 `unique fitted models`, `inner score evaluations`, `policy variants`, `joint order variants`의 상한을 따로 세고 모든 Cartesian product를 manifest에 펼쳐야 한다.
6. **joint budget도 잠재적으로 9개 이상이다.** full/adaptive/conservative 3정책×결합순서 3개, 여기에 WLS covariance 방식이 더해질 수 있다. outer 결과를 보고 순서를 고르지 않는다고 했지만 train-only 선택 자체의 budget과 최종 route identity가 명확하지 않다. Sol이 joint route 최대 1개를 lock하기 전 exact registry가 필요하다.
7. **공간 outer unit과 bootstrap unit이 일치하지 않는다.** split은 `province×target-year`, bootstrap은 `province×industry×year parent block`으로 정의돼 있다. 같은 province-year 안 산업 composition은 공통 feature·경제충격으로 상관돼 있을 수 있다. parent loss 계산 단위와 독립 resampling cluster를 분리해야 한다. primary inference cluster는 outer `province×year`, 그 안의 `province×industry×year` parent loss vector는 함께 이동하는 계층 bootstrap이 더 보수적이다.
8. **산업·시간도 정보량 단위를 더 명확히 해야 한다.** 포항 제조업 2020~2024에서 G가 실질적인 model-selection outer로 2023·2024 두 개만 인정했으므로 Goal의 최소 3개 outer block gate에서 numeric candidate selection은 현재 NO-GO다. bootstrap 2,000회나 16개 산업 child는 독립 outer year를 대체하지 못한다. 시간축도 quarter 네 행이 아니라 outer year vector가 정보량 단위다.
9. **5%가 overall diagnostic에만 묶여 있다.** pooled overall WMAPE는 대형 region·industry·year가 지배한다. 사용자의 “평균 5% 이내”를 정직하게 판정하려면 동일가중 `macro_parent_block_wmape_pct`가 primary이고 pooled WMAPE가 동시 보조 gate여야 한다. G의 `5%-H`는 overall WMAPE 하나만 요구하므로 큰 parent의 성공이 작은 parent 실패를 가릴 수 있다.
10. **5% 문구의 최소 증거와 불확실성 gate가 없다.** 최소 3 blocks는 실험 진입에 필요한 하한일 뿐 5% 일반화 문구에 부족하다. B 계약처럼 최소 5개 독립 confirmatory outer blocks, `P(macro_parent_WMAPE<=5%)>=0.80`, `P(candidate better than baseline)>=0.80`, macro·pooled point estimate 모두 5.00% 이하를 요구해야 한다. 3~4 blocks에서 5% 이하면 `POINT_ESTIMATE_ONLY`로 제한해야 한다.
11. **절대 5%와 상대 채택 gate의 관계가 불완전하다.** “5%는 diagnostic이고 상대개선 우선”만으로는 사용자의 목표 달성 여부가 모호하다. 후보 채택과 5% 목표 달성을 두 개 상태로 분리해야 한다. 예를 들어 5.8%지만 baseline 7%를 이기면 upper analog 후보는 될 수 있으나 `5PCT_TARGET_NOT_MET`; 4.8%지만 baseline 4.7%보다 나쁘면 `UNDER_5_POINT_ESTIMATE_BUT_NOT_ADOPTED`다.
12. **zero replacement가 너무 빠르게 허용된다.** `epsilon=1e-8, 1e-6` 두 sensitivity를 고정해도 structural zero, sampling zero, disclosure suppression을 구분하지 못하면 log-ratio target 자체가 부적절하다. 임의 작은 양수로 바꾼 뒤 CLR Ridge를 학습하면 rare/suppressed child에 큰 인공 residual을 만든다. zero provenance가 확인된 positive support에서만 CLR을 쓰고, structural zero는 active-set/two-part model, suppression은 block exclusion 또는 BLOCKED로 처리해야 한다.
13. **`axis_pre_joint_reconciliation` 명칭이 모호하다.** `closure(b*exp(r_hat))`는 이미 composition closure와 parent-total coherence를 강제한 결과다. 이후 WLS/MinT 이전이라는 뜻은 맞지만 “pre reconciliation”이라고 쓰면 raw unconstrained model output으로 오인된다. 최소 세 층을 `latent_residual_raw`, `axis_closed_parent_coherent`, `multi_margin_post_reconciliation`으로 이름 붙여야 한다.
14. **`raw coherent-with-parent prediction`은 자기모순처럼 읽힌다.** raw child level이 parent에 이미 coherent한 이유는 closure/parent scaling을 거쳤기 때문이다. predictive gain은 latent raw가 아니라 held-out child actual에 대해 `axis_closed` baseline과 candidate를 비교하고, joint reconciliation의 추가 효과는 별도 비교해야 한다.
15. **reconciliation-only 기각 규칙의 “대부분”이 정의되지 않았다.** R-H1의 “post 개선 중 대부분이 raw child prediction에서 온다”는 사후 재량을 남긴다. `candidate_pre < baseline_pre`를 필수로 하고, pre에서 이기지 못하고 post에서만 이기면 수치 비중과 무관하게 `RECONCILIATION_ONLY_GAIN`으로 기각하는 편이 재현 가능하다.
16. **MinT covariance의 독립 identity와 leakage gate가 더 필요하다.** train residual만 쓴다고 했지만 covariance estimator, shrinkage target, rank-deficiency fallback과 nonnegative projection이 서로 다른 joint candidate가 될 수 있다. outer actual에 따라 covariance/fallback을 고르면 누수다. estimator와 fallback 순서를 outer 이전에 고정해야 한다.
17. **fine transfer grade의 construct별 경계가 부족하다.** 포항 제조업 GVA analog PASS는 산업 GVA operator 근거일 뿐 매출 operator 근거가 아니다. 시도×산업×분기 GRDP가 시장가격이면 fine basic-price GVA 또는 매출에 자동 전이할 수 없다. 각 결과에 `target_construct`, `statistical_unit`, `price_basis`, `transfer_scope`를 붙여야 한다.
18. **부분축 성과에서 fine shadow로 가는 금지선이 더 명시돼야 한다.** 한 축 또는 allocation-only만 PASS해도 `partial_axis_improvement_only`다. 최소 2축 PASS와 available joint PASS라는 Goal 채택 조건을 충족하지 못하면 fine shadow 생성과 final cube 교체는 금지해야 한다.

## 필요한 추가 증거

1. 후보별 `method_identity_registry`: 수학적 objective, covariance/error process, solver, source function, call graph, feature/design matrix schema, parameter fit 범위, fallback, source SHA, parameter SHA, full-strength prediction SHA, selected-policy prediction SHA.
2. Phase20 alias를 재사용하지 않았음을 보이는 실행 영수증: 각 temporal method가 독립 함수로 적합되고 비퇴화 synthetic fixture에서 이론적으로 다른 parameter·prediction을 생성하는지 확인.
3. exact candidate ledger: axis, candidate ID, family, primary/secondary baseline 여부, fit grid 수, score evaluation 수, gamma 수, joint order 수, selection tier와 동률규칙. family label 아래 숨은 후보가 없어야 한다.
4. fold registry: parent loss block, outer holdout unit, bootstrap cluster, inner unit, train/validation/test key 수, 서로 겹치는 key 0, discovery-exposed period 표식.
5. metric manifest: macro parent-block WMAPE와 pooled WMAPE의 공식·단위·denominator·zero rule·rounding, share MAE(%p), median/p90 APE, group macro와 worst degradation. Phase45·278·279 기존 MAE를 5% WMAPE로 변환하지 않았다는 확인.
6. 5% claim manifest: 최소 독립 block 수, point estimate와 paired cluster-bootstrap probability, exact label state, 기존 상대개선/downside gate와의 교차표.
7. zero provenance table: structural, observed zero, sampling zero, suppression, missing을 구분하고 CLR eligible 여부와 block exclusion reason을 기록.
8. reconciliation receipt: aggregation matrix, train-only covariance estimator, shrinkage·fallback, nonnegative rule, tolerance, baseline/candidate 공통 적용 여부, correction L1, 세 단계 prediction hash.
9. allocation-only와 end-to-end의 parent source receipt: official actual parent를 사용했는지 prediction-time parent forecast를 사용했는지, 각 parent의 release/vintage와 construct.
10. transfer-scope table: analog geography/industry/time, actual construct, fine operator와 동일한 feature·normalization·model 여부, 허용 grade와 명시적 금지 claim.
11. 포항 제조업 I-A는 2023·2024 두 outer year밖에 없다는 G의 계산을 재현한 key-level evidence. 최소 3 outer block을 만들 수 없다면 실행 파일은 header-only 0행이어야 한다.
12. 시도×산업×분기 자료가 prior discovery인지 confirmatory인지, 최초공표 historical vintage가 존재하는지와 공개된 Phase209/232 period를 새 평가에서 어떻게 격리하는지에 대한 exposure ledger.

## 반증 시험

1. **Alias discrimination fixture:** 비상수 quarterly indicator, 서로 다른 AR residual과 두 annual benchmark를 가진 synthetic series에서 Denton, Chow-Lin, Fernández, Litterman full-strength 함수가 각 objective를 만족하고 parameter/prediction이 구별되는지 검사한다. 예상 밖 동일 prediction이면 alias 또는 fallback 원인을 fail-closed로 요구한다.
2. **Gamma-zero identity test:** full-strength candidate는 baseline과 달라도 selected gamma=0 output은 정확히 baseline과 같아야 하며 상태가 `baseline_retained_by_shrinkage`인지 검사한다. 이를 alias로 오분류하면 실패다.
3. **Candidate-count test:** registry를 펼친 뒤 baseline·통계·residual/ML·안전정책 slot과 총 inner score budget을 기계적으로 세어 Goal 상한을 넘으면 실행을 거부한다. Fernández와 Litterman을 한 ID로 세면 실패다.
4. **Fold-integrity test:** 같은 parent composition의 child가 여러 split에 나타나지 않고, 같은 province-year 안 산업 parent가 primary bootstrap draw에서 함께 이동하는지 검사한다.
5. **Small-N bootstrap test:** outer blocks 2개인 포항 제조업 fixture에서 2,000 bootstrap draws가 생성되더라도 `P(model better)`와 5% 일반화 claim을 출력하지 않고 `INSUFFICIENT_OUTER_BLOCKS`를 내야 한다.
6. **Macro-versus-pooled dominance test:** 한 대형 parent는 매우 정확하고 여러 작은 parent는 크게 틀린 fixture에서 pooled WMAPE<5%, macro parent WMAPE>5%가 되게 한다. 이때 5% 목표는 FAIL이어야 한다.
7. **Two-part metric identity test:** actual parent를 쓴 남·북구 composition에서 block allocation WMAPE가 양쪽 share absolute error 합×100이고 한쪽 share 절대오차의 두 배인지 검사한다. share MAE(%p)와 WMAPE(%)를 같은 숫자로 저장하면 실패다.
8. **Zero taxonomy test:** structural zero, disclosure suppression과 genuine positive tiny cell을 섞은 fixture에서 structural zero는 active-set, suppression은 BLOCKED/excluded, positive-only composition만 CLR 대상이 되는지 검사한다. 고정 epsilon으로 모두 통과시키면 실패다.
9. **Reconciliation-only test:** baseline과 candidate의 axis-closed child prediction을 같게 두고 candidate에만 유리한 post projection을 적용해 본다. 공통 reconciliation 규칙을 위반하거나 post gain을 model gain으로 채택하면 실패다.
10. **Three-layer receipt test:** `latent_residual_raw`, `axis_closed_parent_coherent`, `multi_margin_post_reconciliation`의 행수·키·SHA와 correction magnitude가 각각 보존되는지 검사한다.
11. **Actual-parent separation test:** 동일 share candidate에 actual parent와 deliberately biased forecast parent를 각각 곱한다. allocation-only PASS가 end-to-end PASS로 자동 복사되면 실패다.
12. **Future-vintage placebo:** outer cutoff 이후 release된 indicator를 넣은 candidate가 좋아져도 eligibility=false이고 selection에 참여하지 않아야 한다.
13. **Construct transfer test:** GVA analog PASS receipt를 매출 operator 또는 fine sales claim에 연결하면 claim verifier가 실패해야 한다.
14. **Fine-claim scanner:** `fine_accuracy_metric_created=false`, `fine_actual_available=false`, `upper_validation_claim_only=true`가 아니거나 “읍면동×소분류×월 평균오차 5%” 문구가 나타나면 fail-closed로 종료한다.

## gate 변경 제안

1. **Identity gate 강화:** hash 네 종류만으로 끝내지 말고 수학적 specification+execution graph+비퇴화 discrimination fixture를 요구한다. full-strength 동일은 alias FAIL, gamma=0 동일은 baseline-retention PASS로 구분한다.
2. **Budget gate 명시:** 모든 method와 policy variant를 한 행씩 펼친 exact registry를 hash-lock한다. 시간축에서 Chow-Lin, Fernández, Litterman은 각각 별도 후보다. primary baseline은 축별 하나이며 secondary comparator는 selection winner가 될 수 있는지 사전 명시한다.
3. **Search-accounting gate 추가:** `unique fit count`, `inner scoring count`, `gamma policy count`, `joint order/covariance variant count`를 별도 상한으로 동결하고 숨은 Cartesian product를 금지한다.
4. **Block gate 수정:** loss는 parent composition별 계산하되 resampling은 가장 거친 독립 outer cluster를 primary로 한다. 공간은 `province×year` cluster 안 산업 parent vector, 산업·시간은 outer year 또는 독립 region-year vector를 보존한다.
5. **Minimum-support gate 강화:** numeric selection은 최소 3 독립 outer blocks, 5% 일반화 claim은 최소 5 blocks다. 3~4 blocks는 point-estimate limited, 2 이하는 header-only 0행이다.
6. **5% 이중 gate 추가:** `macro_parent_block_wmape_pct<=5.00`와 `pooled_wmape_pct<=5.00`, `P(M<=5%)>=0.80`, `P(candidate better)>=0.80`를 동시에 요구한다. 5% 달성 상태와 상대개선 채택 상태를 별도 필드로 저장한다.
7. **Composition gate 강화:** zero provenance가 모호하면 CLR residual과 Aitchison metric을 실행하지 않는다. structural zero two-part rule과 suppression block 처리 규칙을 outer 공개 전에 고정한다.
8. **Prediction-stage gate 재명명:** `latent_residual_raw` → `axis_closed_parent_coherent` → `multi_margin_post_reconciliation` 세 단계를 사용한다. aggregation error는 마지막 두 단계의 무결성이고 predictive metric은 held-out child actual에 대한 별도 손실이다.
9. **Pre-gain gate 명시:** candidate가 axis-closed pre-joint 단계에서 같은 baseline을 이기지 못하고 post에서만 이기면 `RECONCILIATION_ONLY_GAIN`으로 기각한다. “대부분” 같은 비정량 문구는 제거한다.
10. **Covariance gate 추가:** MinT/WLS covariance estimator·shrinkage target·rank fallback·nonnegative projection을 train-only로 동결하고 각 변형을 candidate budget에 포함한다.
11. **Construct-specific transfer gate:** GVA/매출, basic/market price, local-unit/worksite, 명목/실질별 grade를 분리한다. 다른 construct로의 전이는 accuracy가 아니라 construct sensitivity다.
12. **Fine application gate 재확인:** 최소 2축 PASS, 나머지 비악화/BLOCKED, available joint PASS, negative control·accounting·red-team PASS 전에는 shadow를 만들지 않는다. final cube 교체는 Phase289 범위 밖이다.

## 결론

판정은 **`APPROVE_WITH_REQUIRED_REVISIONS`**다.

G의 핵심 방법론인 strong baseline offset, pooled compositional residual, adaptive shrinkage, parent-block validation, actual-parent/end-to-end 분리와 common reconciliation 비교는 Phase289의 제한 경로로 채택할 가치가 있다. 특히 Phase20 label alias를 찾아낸 점은 구현 전 반드시 보존해야 할 강점이다.

그러나 현재 memo 그대로는 Sol route lock에 사용하기에 네 가지 필수 결함이 남는다.

1. Fernández와 Litterman 같은 실제 후보가 family 한 칸에 숨고 gamma·joint order까지 포함한 탐색 budget이 닫히지 않는다.
2. `province×year` outer dependence와 `province×industry×year` bootstrap을 구분하지 않아 유효 표본 수를 과대평가할 수 있다.
3. overall WMAPE≤5%만으로는 사용자의 평균 5% 목표를 지지할 수 없으며 macro parent-block·pooled·최소 5 blocks·bootstrap 조건이 필요하다.
4. closure를 거친 prediction을 `pre/raw`로 부르고 zero를 고정 epsilon으로 대체하면 reconciliation-only gain과 구성자료 왜곡을 숨길 수 있다.

따라서 G 경로는 **upper actual registry와 preregistration 설계까지 LIMITED 승인**하되, 위 identity·budget·block·5%·zero·stage-name gate가 manifest에 반영되기 전에는 outer model 실행을 승인하지 않는다. 포항 제조업 I-A도 현재 G가 인정한 outer year가 2개뿐이면 numeric selection은 NO-GO다. 어떠한 상위 PASS도 읍면동×소분류×월 5% 정확도, GVA에서 매출로의 교차-construct 정확도 또는 final cube 교체를 뜻하지 않는다.
