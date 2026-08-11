# 역할

Phase289 `hierarchical_model_methodologist`의 독립 Round 0 검토다. 지역·업종·시간 배분을 서로 다른 문제로 보되, 모두 **부모 총량과 자식 구성비의 분리**, **강한 기준선에 대한 잔차 보정**, **부모 단위 구성자료 평가**, **회계정합과 예측정확도의 분리**라는 한 계약으로 묶는다. 이 메모는 다른 Phase289 agent memo를 열지 않고 작성했으며, 새 outer actual을 열거나 새 성능을 계산하지 않았다. 모델 실행·채택 권한은 없고, Sol이 선택할 수 있는 사전등록 가능한 최소 후보와 반증 규칙만 제안한다.

## 확인한 사실

- 최종 target은 `읍면동 × KSIC 소분류 × 월` GVA/매출이지만 이 해상도의 직접 actual은 없다. Phase289에서 만들 수 있는 숫자는 공식 upper-resolution child actual에 대한 analog metric뿐이며 fine-resolution 정확도가 아니다.
- Phase44/45의 산업 기준은 2015 포항 매출구조에 대한 상위산업 제외 검증이다. 중분류 MAE 8.4941%p와 소분류 fallback MAE 4.9754%p는 각각 그 제한된 구조 과제의 결과이고, 현재 세부 큐브 GVA 정확도로 해석할 수 없다.
- Phase278의 `actual_share`는 2023 읍면동별 사업체 share와 종사자 share의 단순 평균이다. 이는 공간분포 proxy criterion이며 GVA/매출 actual이 아니다. 외부 산업을 제외한 nested CV는 수행했지만 외부 region-year block은 없고 단일 연도다. 따라서 Phase278 MAE 2.8744%p는 현행 공간 baseline의 운영 영수증이지 시군구 GVA 공간배분의 confirmatory metric이 아니다.
- Phase279는 2024 남·북구 중분류 매출 share 한 해에서 leave-one-industry-out을 사용했다. MAE 8.8019%p는 실제 매출 criterion이지만 연도 fold가 하나이고 이미 discovery에 노출됐다. Phase289 confirmatory outer actual로 재사용하면 안 된다.
- Phase269의 포항 제조업 16개 중분류 2020~2024 연간 부가가치 panel은 산업배분 analog에 맞는다. 다만 2021~2024의 직전연도 share baseline WAPE 변동이 크고, 종사자 혼합의 최종 선택 강도는 모두 0이었다. 새 후보는 강한 직전연도 share를 offset으로 삼고 downside를 별도로 제한해야 한다.
- Phase19는 부모오차·share오차·interaction의 signed exact identity와 absolute-loss Shapley 분해를 이미 구현했다. 동적 share 후보가 기준선을 이기지 못해 `PB0 + PS0`를 유지했다. Phase289는 이 실패를 초기값으로 보고 동일 계열의 무제한 재탐색을 금지해야 한다.
- Phase20 코드의 `T1_historical_seasonal`, `T2_indicator_proportional`, `T3_proportional_denton`, `T5_chow_lin`, `T6_fernandez_litterman`은 각각 독립 방법을 적합한 결과가 아니라 같은 기존 `estimated_gva`를 다른 method label로 복사한 산출이다. 그러므로 Phase20의 method 명칭이나 annual exactness는 Denton·Chow-Lin·Fernández·Litterman 성능 증거가 아니다.
- Phase209/232에는 공식 시도×광역산업×분기 actual과 기존 시간배분 결과가 있다. Phase232의 전국 동업종 분기 factor 방식은 경북 전체 GRDP 총량에서는 강한 prior-discovery baseline이지만 일부 업종의 WAPE는 5%를 넘는다. 목표분기 actual은 검증에만 사용했다는 설계는 계승할 수 있으나, 같은 공개 결과를 새 confirmatory 성과로 재포장할 수 없다.
- 부모합 일치와 연간합 일치는 제약식의 결과다. 모델 비교의 primary metric은 실제 child shape이며, aggregation error는 무결성 gate다.
- 사용자가 바라는 평균 5% 이내는 official upper-resolution actual의 등록된 primary WMAPE에만 보조 목표로 둘 수 있다. 절대 5%를 달성해도 기준선 대비 1% 상대개선, fold 과반 승리, downside gate를 통과하지 못하면 개선으로 채택하지 않는다.

## 사용 가능한 데이터

- **공간 analog:** 전국/시도별 시군구×광역산업×연간 GVA panel이 공식 child actual과 parent actual을 함께 제공한다면 `시도 → 시군구` 구성비를 직접 평가할 수 있다. 모델 feature는 최종 읍면동 적용과 동형인 parent-relative 사업체·종사자·인구·공장·시설·전력 계열로 제한해야 한다. 기존 Phase19의 전국 시군구 annual backtest는 baseline·분해 설계의 prior evidence로만 쓴다.
- **산업 analog:** 포항 제조업 전체→16개 제조업 중분류, 2020~2024 연간 부가가치·종사자 panel은 `대/총계 → 중분류` 직접 actual 과제다. 더 넓은 시군구×산업 연간 GVA panel이 동일 KSIC·가격 기준으로 정리되면 global partial pooling의 학습 support로 사용할 수 있다.
- **시간 analog:** 통계청 실험적 분기 지역계정의 시도×광역활동×분기 actual과 대응 연간 합계는 `연 → 분기` 직접 criterion이다. Phase209/232에서 위치와 개념 경계를 확인했지만, Phase289 registry에서 release/revision/historical-vintage와 discovery 노출 범위를 다시 고정해야 한다.
- **pairwise analog:** 시군구×산업×연간 actual은 공간×산업 결합에, 시도×산업×분기 actual은 산업×시간 결합에 사용할 수 있다. 동일한 3축 child actual이 없으면 pairwise까지만 평가한다.
- **재사용 가능한 구현 개념:** Phase19의 signed/Shapley 분해, Phase269의 rolling prior-year selection과 신규 20% 초과 셀 gate, Phase278/279의 nested leave-one-group-out 골격, Phase283의 회계 tolerance를 재사용할 수 있다. 기존 prediction 값이나 method label을 새 후보 성능으로 재사용해서는 안 된다.

## 사용 불가능한 데이터

- 읍면동×소분류×월 GVA/매출 actual, 이를 간접 조합한 pseudo-actual, 부모합으로 강제 정합된 값을 fine criterion으로 사용할 수 없다.
- Phase278의 사업체·종사자 평균 share를 GVA/매출 actual로, Phase279의 한 해 매출을 독립 confirmatory year panel로, 2015 소분류 매출구조를 현재 GVA actual로 사용할 수 없다.
- 최신 current snapshot의 공장·시설·BuildingHUB·LOCALDATA를 과거 prediction cutoff의 historical feature로 소급 사용할 수 없다. as-of vintage가 없으면 구조적 static feature 또는 sensitivity로만 허용한다.
- Phase20에서 이름만 다른 temporal method 파일은 방법 비교에 사용할 수 없다. 독립 적합식, parameter receipt, 서로 다른 prediction hash가 없는 후보는 alias로 기각한다.
- target year parent/child actual에서 계산한 weight, outer 전체기간 scaler/imputer/zero threshold, outer actual을 본 뒤 고른 산업별 fallback은 사용할 수 없다.
- official GRDP 시장가격과 project GVA 합계를 개념조정 없이 같은 target으로 취급할 수 없다. 순생산물세 등 공식 보조 actual을 붙인 회계 bridge는 construct audit에는 유용하지만 순수 예측 성능이 아니다.

## 권장 실험

**공통 추정 단위와 log-ratio residual**

- 모든 축의 기본 관측 단위를 parent block `g`와 그 안의 child composition `s_g=(s_g1,…,s_gD)`로 둔다. baseline share를 `b_g`라 하고, zero replacement를 거친 centered log-ratio에서 `r_g = clr(s_g) - clr(b_g)`를 target residual로 사용한다.
- feature는 child/parent share, child/parent mean, parent 내 z-score·rank, LQ, lagged growth처럼 최종 세부 적용에서도 만들 수 있는 parent-relative 값만 사용한다. 학습은 global pooled로 하고 outer에서 처음 보는 region/industry는 global fixed effect로 예측한다.
- residual prediction `r_hat`은 `closure(b_g * exp(r_hat))`로 share로 복원한다. 이 변환은 구성비 link이고 joint reconciliation과 구분한다. 구조적 zero는 별도 active-set flag로 처리하고, Aitchison 계산용 deterministic multiplicative replacement는 `epsilon=1e-8`과 `1e-6` 두 고정 sensitivity만 허용한다.
- 보정 후보는 반드시 baseline offset을 포함한다. baseline을 버리고 level을 처음부터 맞추는 고분산 모델보다 `baseline + pooled residual + shrinkage`가 작은 panel과 unseen group 전이에 더 적합하다.

**방법 계열의 역할 비교**

| 계열 | 적합 역할 | 핵심 가정 | Phase289 사용 규칙 |
| --- | --- | --- | --- |
| Proportional Denton PFD | 연간 total을 분기에 배분하는 강한 기계적 baseline | 지표의 비율 움직임을 최대한 보존 | 시간축 T0 고정 baseline. indicator가 양수이고 동형일 때 우선 |
| Chow-Lin | 고빈도 indicator 회귀 + AR(1) residual GLS | indicator-target 관계와 AR(1) 오차가 안정적 | T1. 계수·rho는 inner years에서만 적합, target year indicator vintage만 사용 |
| Fernández | I(1)/random-walk residual 기반 분배 | level이 비정상이고 잔차 변화가 더 안정적 | T2 covariance family의 고정 submodel |
| Litterman | random-walk + Markov/ARIMA(1,1,0) residual | 차분잔차에 추가 persistence | T2의 사전등록 sensitivity. 짧은 panel에서 추가 AR parameter가 불안정하면 Fernández로 fallback |
| log-ratio residual Ridge | 강한 share baseline의 체계적 구성오차 보정 | 공통 feature slope가 여러 parent에 전이 | 공간 S1, 산업 I1, 시간 T3의 최소 pooled 후보 |
| partial pooling Ridge/mixed effect | region·industry heterogeneity를 shrinkage | group 편차가 존재하되 완전 독립은 아님 | S2/I2. 최소 train group 수와 unseen-group fallback을 gate로 둠 |
| MinT/WLS reconciliation | 여러 예측 margin의 coherence 회복 | train residual covariance가 안정적으로 추정됨 | joint에만 사용. 작은 표본에서는 diagonal WLS/shrinkage covariance, full sample covariance 금지 |

**축별 최소 후보와 최대 탐색 budget**

| 축 | 최소 실행 | 허용 최대 후보 | inner hyperparameter budget(outer fold당) | 안전정책 |
| --- | --- | --- | --- | --- |
| 공간 S | S0 현행/last-share·indicator baseline + S1 pooled CLR Ridge | baseline 1, 통계 2(S1, S2 partial pooling), ML 0, 안전 1 | S1 `lambda ∈ {0.1,1,10,100}` 4회; S2 global/group penalty 조합 최대 12회; 총 적합 16회 이하 | inner-only `gamma ∈ {0,.25,.5,.75,1}`로 candidate를 S0에 수축 |
| 산업 I | I0 직전연도 GVA share(종사자 share는 별도 baseline) + I1 pooled CLR Ridge | baseline 1, 통계 2(I1, I2 partial pooling), ML 0, 안전 1 | 공간축과 같은 16회 이하. feature family는 공통 feature 한 세트로 고정 | 동일 gamma grid; industry별 사후 선택 금지 |
| 시간 T | T0 proportional Denton + T1 Chow-Lin | baseline 1, 통계 2(T1, T2 Fernández/Litterman family), residual 1(T3 Denton+CLR Ridge), 안전 1 | Chow-Lin rho grid 최대 6, T2 covariance 설정 최대 6, T3 Ridge 4, 총 적합 16회 이하 | 최선 challenger를 T0에 gamma grid로 수축. gamma=0도 정식 결과 |
| joint J | J0 baseline operators + 축별 PASS 후보 조합 | full-strength 1, adaptive 1, conservative 1; 결합순서 최대 3 | 새로운 모델 적합 금지. train residual로 고정한 diagonal/shrinkage WLS만 | 모든 margin downside를 만족하는 가장 작은 correction 선택 |

- `lambda`, rho, covariance family, gamma의 선택 규칙은 outer actual을 열기 전에 preregistration manifest에 순서까지 기록한다. 동률이면 더 단순한 모델, 더 큰 shrinkage, 마지막으로 baseline을 선택한다.
- XGBoost 같은 ML residual은 이번 최소 경로에서 제외한다. 공식 panel과 independent outer block 수가 충분하다고 registry가 확인하고 Sol이 명시 승인할 때만 축별 residual slot 1개로 추가하며, depth·learning-rate 조합은 최대 8개로 제한한다.
- partial pooling은 random intercept를 outer group ID에서 직접 학습하지 않는다. region holdout에서는 region random effect를 0(전역 평균)으로, industry holdout에서는 industry random effect를 0으로 두어 실제 전이 상황을 모사한다.

**검증 split**

- 공간은 primary outer를 `province×target-year` block으로 두고, 내부에서 leave-one-industry-out으로 lambda/gamma를 고른다. 보조 진단은 leave-one-province-out, leave-one-industry-out, region-size tercile이다. 같은 parent의 child 행을 split하지 않는다.
- 산업은 expanding rolling-year outer를 우선하고, wider panel이 있으면 leave-one-region-out과 leave-one-middle-industry-out을 별도 stress test로 둔다. 포항 2020~2024만 쓰면 2021·2022는 warm-up/diagnostic이고, 최소 2개 과거 평가연도가 생기는 2023·2024만 model-selection 가능한 outer로 본다. 이 경우 독립 fold 수가 부족하므로 confirmatory grade를 제한한다.
- 시간은 outer target year `t`마다 `period < t`만 train, train 안 마지막 이용 가능 year를 inner validation으로 둔 expanding rolling-origin을 쓴다. 최소 3개 outer year, 최근 outer year 개선을 요구한다. quarter 행을 독립 fold로 세지 않는다.
- joint는 축별 outer block의 교집합만 사용하고 축별 모델·gamma를 재선택하지 않는다. 결합순서 3개는 preregistered sensitivity이며 outer 결과로 최선 순서를 채택하지 않는다. 운영 순서는 train-only 평균 regret가 가장 낮은 하나로 outer 이전에 고정한다.

**지표 계약**

- Primary는 child value WMAPE(%)다. `sum(abs(y-yhat))/sum(abs(y))*100`으로 고정하고, 단위가 0~1인 비율로 저장되는 기존 파일과 섞이지 않도록 `*_pct` suffix를 강제한다.
- 구성비 primary-secondary는 parent별 `share_MAE_pp = mean_j(abs(s_j-shat_j))*100`을 먼저 계산한 뒤 parent block을 동일 가중 평균한다. child row 수가 많은 parent가 지배하지 않게 한다.
- Aitchison distance는 parent composition 전체를 한 표본으로 계산한다. zero sensitivity 두 값에서 결론 방향이 다르면 Aitchison 근거는 `unstable`이다. zero 발생 여부와 positive-part CLR 오차를 분리한 2-part 진단도 함께 낸다.
- macro-region, macro-industry, macro-period WMAPE는 각 group의 WMAPE를 동일 가중 평균한다. micro overall과 함께 보고하고 어느 하나도 숨기지 않는다.
- 공통 secondary는 median APE, p90 APE, worst parent-group degradation, 신규 APE>20% 셀 수, Spearman child rank다. 시간은 turning-point direction과 seasonal rank correlation을 추가한다.
- 절대 `WMAPE <= 5%`는 upper-resolution analog 달성 여부를 보여주는 diagnostic column이다. 채택 gate는 기존처럼 상대개선과 downside를 우선하며, 5%를 fine target에 전이하지 않는다.

**reconciliation 전후와 오차 기여도 분해**

- 축별 share model은 parent별 closure 후 평가한다. 이를 `axis_pre_joint_reconciliation`으로 저장한다. joint cube에서는 각 축 결과를 곱한 raw coherent-with-parent prediction과, 여러 available margin에 WLS/MinT projection한 `post_joint_reconciliation`을 모두 저장한다.
- baseline과 candidate에 **같은** reconciliation operator·weight matrix·nonnegative rule을 적용한다. candidate만 더 강한 constraint를 받으면 모델 비교가 아니다.
- 네 손실을 저장한다: `L(B_pre)`, `L(B_post)`, `L(C_pre)`, `L(C_post)`. 모델효과 전/후는 각각 `L(B_pre)-L(C_pre)`, `L(B_post)-L(C_post)`이고, 각 정책의 reconciliation 효과는 `L(policy_pre)-L(policy_post)`다. `post model gain - pre model gain`은 model×reconciliation interaction으로 별도 보고한다.
- 부모 actual이 있는 allocation counterfactual은 `actual parent + baseline shares`, `actual parent + one candidate axis`, `actual parent + all candidate shares`다. 운영 counterfactual `forecast parent + all candidate shares`와 혼합하지 않는다.
- signed level error는 Phase19 identity를 유지한다: `(P_hat-P)s + P(s_hat-s) + (P_hat-P)(s_hat-s)`. absolute loss는 순서 의존 단순 차감 대신 2-factor Shapley로 parent/share를 나눈다. 3축 joint는 등록된 6개 순열의 Shapley 평균 또는, 계산 budget이 부족하면 one-axis-at-a-time 반사실적과 남은 interaction을 보고한다.
- annual/parent aggregation error는 성능항이 아니라 tolerance gate다. 강제 정합으로 0이 된 margin은 WMAPE 평균에서 제외하고 `constraint_satisfied`로만 기록한다.

**불확실성과 bootstrap**

- paired block bootstrap을 사용한다. 각 draw에서 baseline과 candidate의 같은 parent block을 함께 재표집해 `Delta=baseline WMAPE-candidate WMAPE`를 계산한다. 행 단위 bootstrap은 금지한다.
- 공간 primary unit은 `province×industry×year parent block`, 산업은 `region×industry-parent×year`, 시간은 최소 `outer year`이며 quarter vector 전체를 보존한다. coarser sensitivity로 region cluster와 industry cluster를 각각 재표집한다.
- 고정 seed와 `B=2,000`을 preregister하고 `P(model better)=mean(Delta>0)`를 낸다. independent outer year가 매우 적으면 bootstrap 복제 수가 정보량을 늘리지 않음을 명시하고, fold sign table과 leave-one-block-out 결과를 더 우선한다.
- outer block이 3개뿐이면 과반 승리와 최근 year 개선은 계산할 수 있지만 강한 일반화 주장은 제한한다. 유효 independent block이 3개 미만이면 numeric candidate selection을 하지 않는다.

## 반증 가능한 가설

- **S-H1:** pooled CLR Ridge는 S0보다 outer spatial WMAPE를 상대 1% 이상 낮추고, outer block 과반에서 승리하며, macro-region WMAPE를 악화시키지 않는다. 하나라도 실패하면 S1은 기각한다.
- **S-H2:** partial pooling의 개선은 이미 관측한 region random effect가 아니라 parent-relative feature에 의해 unseen province/industry에도 남는다. leave-one-province/industry에서 gamma가 반복적으로 0이면 partial pooling 전이 가설을 기각한다.
- **I-H1:** 직전연도 GVA share offset의 pooled residual은 종사자 혼합 실패를 반복하지 않고 산업 macro WMAPE와 worst industry-year를 동시에 지킨다. 신규 20% 초과 셀이 하나라도 생기면 기각한다.
- **T-H1:** 실제 독립 적합한 Chow-Lin 또는 Fernández/Litterman은 proportional Denton보다 quarter shape WMAPE를 상대 1% 이상 낮춘다. annual sum exactness만 개선되거나 prediction hash가 baseline과 같으면 기각한다.
- **T-H2:** indicator 효과는 future-vintage placebo나 무관 산업 indicator에서 사라진다. placebo가 정상 candidate와 비슷한 개선을 보이면 indicator construct를 기각한다.
- **R-H1:** candidate의 post-reconciliation 개선 중 대부분이 raw child prediction 개선에서 온다. pre에서는 이기지 못하고 post에서만 이기면 `reconciliation-only gain`으로 기각한다.
- **J-H1:** 축별 PASS 모델을 결합해도 available joint actual의 모든 macro margin이 비악화하고 worst group 악화가 2%p 이하이다. 한 margin이라도 실패하면 full shadow 연결을 금지한다.
- **5%-H:** eligible official upper-resolution task에서 등록된 overall WMAPE가 5% 이하가 될 수 있다. 달성하지 못하면 5% 목표 미달로 명시하되, 상대개선 gate를 통과한 축은 제한적 후보가 될 수 있다. 달성해도 fine-resolution 5% 주장은 하지 않는다.

## Hard gate

- **Actual gate:** official child value와 같은 정의의 official parent가 있고 actual/proxy가 구분돼야 한다. 공간·산업·시간 각 실행축은 최소 3개의 사전 고정 outer block 또는 동등한 독립 holdout이 필요하다.
- **Construct gate:** GVA, 매출, 사업체·종사자 share, 시장가격 GRDP를 혼합하지 않는다. target과 indicator의 가격기준·산업범위·사업체 범위·지역귀속이 다르면 조정식을 사전 고정하거나 해당 경로를 proxy sensitivity로 내린다.
- **Vintage gate:** 모든 feature의 `available_from <= prediction_cutoff`가 행별로 검증돼야 한다. historical as-of를 복원할 수 없는 current snapshot은 confirmatory feature가 아니다.
- **Identity gate:** 후보별 source function, parameter JSON/hash, feature hash, prediction hash를 남긴다. 서로 다른 이름의 후보 prediction이 허용 tolerance에서 동일하면 alias로 병합하며 독립 비교로 세지 않는다. Phase20 temporal label 재사용은 이 gate를 통과하지 못한다.
- **Split gate:** preprocessing·zero rule·crosswalk·feature selection·hyperparameter·gamma는 train/inner에서만 결정한다. parent의 child vector를 서로 다른 split에 나누지 않는다.
- **Baseline gate:** 공간은 승인된 upper-task baseline, 산업은 직전연도 GVA share와 종사자 share, 시간은 proportional Denton을 반드시 포함한다. 약한 uniform baseline만 이긴 결과는 채택 근거가 아니다.
- **Performance gate:** overall WMAPE 상대개선 ≥1%, outer block 과반 승리, macro 비악화, worst group 악화 ≤2%p, 신규 APE>20% 셀 0, `P(model better)≥0.80`을 모두 요구한다. 축별 Goal의 더 엄격한 조건이 있으면 그 조건을 우선한다.
- **Reconciliation gate:** available margins 최대 회계오차가 4.657e-10 또는 단위상 동등한 사전등록 tolerance 이하여야 한다. pre/post predictions와 correction magnitude를 모두 보존한다.
- **Negative-control gate:** label/season permutation, unrelated feature, future release placebo, target shuffle 중 해당 축 control이 candidate와 유사한 개선을 보이면 기각한다.
- **Search-stop gate:** 사전등록 budget을 소진하거나 best gamma=0이 다수 outer fold에서 선택되면 같은 feature family tuning을 중단한다. 새 direct feature 없이는 grid를 확장하지 않는다.

## 누수·개념 위험

- Phase209/232, Phase269, Phase278/279는 이미 결과가 공개된 discovery evidence다. 동일 period를 새 route 선택과 최종 confirmatory 평가에 동시에 쓰면 연구자 과적합이다. prior 결과는 baseline 강도와 hyperparameter budget 설정에만 쓰고, confirmatory outer universe는 manifest에 노출 상태를 표시해야 한다.
- national same-industry quarterly factor를 만들 때 target region이 national total에 포함된다. 영향이 작아도 leave-one-region-out national factor를 별도 생성하지 않으면 geographic leakage가 될 수 있다. outer region을 제외한 national aggregate 또는 공식 전국지표의 독립성 설명이 필요하다.
- contemporaneous 목표연도 종사자·사업체는 annual refinement에는 쓸 수 있어도 real-time forecast에는 release 이전 사용할 수 없다. 하나의 성능표에 refinement와 nowcast를 섞지 않는다.
- current-price annual GVA와 real chained-volume quarterly GRDP는 additivity와 성장률 의미가 다르다. 명목/실질·기초가격/시장가격 track을 분리하고, chain-linked component 합은 hard margin으로 강제하지 않는다.
- KSIC revision·행정구역 개편은 구성비의 인위적 jump를 만든다. crosswalk로 다대다 배분한 target year는 별도 sensitivity로 두고, 군위군 같은 경계 변경을 growth signal로 학습하지 않는다.
- 구성자료의 작은 actual cell은 APE와 log-ratio를 폭발시킨다. WMAPE만 보면 대규모 제조업이 지배하고 macro만 보면 작은 noisy group이 지배할 수 있으므로 micro·macro·p90·new>20을 동시 보고해야 한다.
- random effect를 outer group의 actual로 추정하면 leave-one-group-out이 아니다. unseen group prediction은 global effect만 사용하고, group-specific posterior는 운영 시점에 실제 이용 가능한 과거만으로 갱신해야 한다.
- nonnegative clipping 후 단순 renormalization은 큰 음수 오차를 숨길 수 있다. raw negative count/value, closure correction L1, post prediction을 모두 남긴다.
- 5% 절대 목표를 보고 후보·fold·metric을 바꾸면 threshold chasing이다. 5%는 사전등록 diagnostic이고 채택정책은 상대개선·downside·독립성이다.

## 참고한 공식자료·논문

- 저장소 권위 자료: `reports/partial_statistics_estimation_phase19_gva.md`, `phase20`, `phase44`, `phase45`, `phase209`, `phase232`, `phase269`, `phase278`, `phase279`, `phase285` 보고서와 대응 runner를 직접 대조했다. 특히 Phase19 error identity, Phase20 method alias, Phase269 rolling gate, Phase278/279 split 구조를 확인했다.
- IMF, *Quarterly National Accounts Manual 2017*, Chapter 6 “Benchmarking and Reconciliation”: proportional Denton의 movement-preservation, Chow-Lin의 regression-based disaggregation, annual binding constraint와 indicator construct 차이를 기준으로 삼았다. <https://www.imf.org/external/pubs/ft/qna/pdf/2017/QNAManual2017text.pdf>
- Denton, F. T. (1971), “Adjustment of Monthly or Quarterly Series to Annual Totals: An Approach Based on Quadratic Minimization,” *JASA* 66(333), 99–102. DOI: <https://doi.org/10.1080/01621459.1971.10482227>
- Chow, G. C. and Lin, A.-L. (1971), “Best Linear Unbiased Interpolation, Distribution, and Extrapolation of Time Series by Related Series,” *Review of Economics and Statistics* 53(4), 372–375. DOI: <https://doi.org/10.2307/1928739>
- Fernández, R. B. (1981), “A Methodological Note on the Estimation of Time Series,” *Review of Economics and Statistics* 63(3), 471–476. DOI: <https://doi.org/10.2307/1924371>
- Litterman, R. B. (1983), “A Random Walk, Markov Model for the Distribution of Time Series,” *Journal of Business & Economic Statistics* 1(2), 169–173. DOI: <https://doi.org/10.1080/07350015.1983.10509336>
- Aitchison, J. (1982), “The Statistical Analysis of Compositional Data,” *JRSS B* 44(2), 139–177. DOI: <https://doi.org/10.1111/j.2517-6161.1982.tb01195.x>
- Rao, J. N. K. and Molina, I. (2015), *Small Area Estimation*, 2nd ed. partial pooling은 sparse domain을 완전 독립 적합하지 않고 global information으로 shrink하는 원칙에 한해 참고한다.
- Tashman, L. J. (2000), “Out-of-sample Tests of Forecasting Accuracy: An Analysis and Review,” *International Journal of Forecasting* 16(4), 437–450. DOI: <https://doi.org/10.1016/S0169-2070(00)00065-0>
- Wickramasuriya, S. L., Athanasopoulos, G. and Hyndman, R. J. (2019), “Optimal Forecast Reconciliation for Hierarchical and Grouped Time Series Through Trace Minimization,” *JASA* 114(526), 804–819. DOI: <https://doi.org/10.1080/01621459.2018.1448825>

## GO / LIMITED / NO-GO

**LIMITED — GO for Sol route lock and preregistration only; NO-GO for outer model execution at Round 0.**

방법론상 가장 강한 제한 경로는 `(강한 baseline) + (global pooled CLR residual) + (parent closure) + (inner-only adaptive shrinkage)`다. 시간축은 proportional Denton을 고정 baseline으로 두고 Chow-Lin과 Fernández/Litterman을 실제 독립 구현한 뒤 비교할 가치가 있다. 다만 현재 확인만으로는 upper actual registry의 vintage·독립 outer universe·construct matching이 hash-lock되지 않았고, 기존 Phase20 temporal method는 실제 독립 구현이 아니다. Sol이 축별 최대 한 경로를 선택하고 preregistration manifest가 후보·split·metric·zero/reconciliation·bootstrap 규칙을 고정하기 전에는 학습과 outer actual 공개를 승인하지 않는다.
