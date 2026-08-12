# Phase291 Round 0 — compositional operator methodologist

> 독립성·접근 범위: Phase291 Goal과 Phase290의 candidate/preregistration 권위 계약만 읽었다. 다른 Phase291 memo·cross-review는 열지 않았다. target actual, model fit, prediction, metric은 열거나 계산하지 않았다. 아래 임계값과 식은 **실행 전 설계 계약**이며 성능 결과가 아니다.

## 결론

권고는 baseline 외 **한 family, `C1_OFFSET_SOFTMAX_RIDGE_V1`만 조건부 승인**하는 것이다. Goal의 family A “pooled log-ratio residual”과 family B “baseline-offset compositional”은 동일 score `f`를 쓰면 inverse map이

\[
p_{bi}=\frac{a^{base}_{bi}\exp(f_{bi})}{\sum_j a^{base}_{bj}\exp(f_{bj})}
\]

로 같아진다. 이는 두 family가 **inverse-link equivalent**라는 뜻이지, 서로 다른 fitting loss가 만든 `f`까지 자동으로 같다는 뜻은 아니다. Full fit spec hash가 같거나 out-of-fold raw prediction이 같을 때만 **exact operator alias**로 병합한다. zero가 있는 target에 `log(s+epsilon)` response를 강제하는 family A보다, block-weighted compositional loss를 직접 쓰는 family B가 zero semantics를 덜 왜곡하므로 B만 권고한다. XGBoost, 별도 CLR/ALR model, unpooled child model은 실행하지 않는다.

`C1`은 route Sol lock, baseline parity, complete parent-child schema, target-independent feature gate를 모두 통과한 **spatial 또는 industry 한 축**에서만 실행한다. 두 축을 동시에 실행해 후보 둘로 세지 않는다. 현재 문서는 numeric authorization이 아니며 baseline-only가 기본값이다.

## 직접 확인한 저장소·데이터 근거

**Goal과 Phase290에서 확인된 사실**

- Phase291은 baseline 외 candidate를 최대 2개로 제한하지만, candidate family A에서도 Ridge/ElasticNet/XGBoost 중 최대 하나만 고르도록 한다. candidate당 설정 12개, seed 3개가 절대 상한이고, inner blocked selection과 2-loop stop을 요구한다.
- Phase290 registry의 spatial `S2/S4/S5`, industry `I2/I4/I5`는 각각 ridge log-ratio, partial-pooling, offset softmax를 별도 slot으로 두었지만 실제 official spatial/industry numeric fit은 0이었다. Phase291은 이 미실행 slot들을 성능 증거 또는 별도 독립 신호로 상속할 수 없다.
- Phase290의 alias rule은 canonical raw prediction hash 또는 all-close equality를 metric 전에 병합하도록 한다. raw는 candidate share vector, reconciled는 fixed-support accounting projection으로 분리한다.
- Phase291 schema gate는 outer cluster 3개 이상, eligible parent block 30개 이상, outer별 parent block 5개 이상, eligible block 내 child universe 100%, unresolved crosswalk 0을 요구한다. 이는 sample-size의 최소 바닥이지 child row를 독립 표본으로 세도 된다는 허가가 아니다.
- Spatial baseline은 `S0A` parent-relative indicator, 불가능하면 `S0B` lagged share다. Industry baseline은 `I0A` employment/business share, 불가능하면 `I0B` lagged structure다. baseline parity가 실패하면 candidate를 실행할 수 없다.
- Goal은 `X`, dash, suppression을 0으로 대체하지 못하게 하고 raw non-worse, pooled/macro co-gate, large/small/near-zero 분리, reconciliation-only gain 거부를 요구한다.

**이 사실에서의 방법론적 추론**

- 한 parent block의 K개 child share는 합이 1인 한 관측벡터다. K개 행을 K개의 독립 sample로 세면 공간의 두 구 또는 산업의 여러 중분류를 pseudo-replication한다. 모든 fold, loss weight, bootstrap count의 기본 단위는 parent-year/family block이어야 한다.
- normalized log-ratio residual과 offset softmax는 score learner가 같을 때 inverse link가 같다. Loss가 다르면 fitted score는 달라질 수 있지만, 비슷한 link를 복수 loss로 탐색하는 것도 multiple-selection risk를 늘리므로 Phase291에서는 하나만 선택한다.
- softmax closure는 operator 정의의 일부다. 이를 “reconciliation이 candidate를 구했다”고 부를 수 없지만, 그 뒤의 행정구역·산업계층 projection은 별도 reconciliation이므로 raw와 분리해야 한다.

## 외부 공식·학술 근거

- Aitchison은 proportions가 Euclidean 독립좌표가 아니라 simplex 위의 composition이며 비율/로그비율 구조로 다뤄야 함을 정식화했다. 이는 child별 독립 회귀와 독립 표본 계수를 피해야 할 근거다: [Aitchison (1982), “The Statistical Analysis of Compositional Data”](https://rss.onlinelibrary.wiley.com/doi/abs/10.1111/j.2517-6161.1982.tb01195.x).
- Martín-Fernández, Barceló-Vidal, Pawlowsky-Glahn은 rounded zero와 missing을 구별하고, zero replacement가 non-zero part의 비율을 보존해야 함을 다룬다. 그러나 이 방법은 confidentiality suppression을 numeric zero로 바꿀 권한을 주지 않는다: [Martín-Fernández et al. (2003), DOI 10.1023/A:1023866030544](https://doi.org/10.1023/A:1023866030544).
- Cawley와 Talbot은 finite validation에서 model-selection criterion 자체가 과적합될 수 있음을 보였다. 후보 하나, 작은 grid, nested selection, rescue tuning 금지는 단순 계산 절약이 아니라 selection-bias 통제다: [Cawley & Talbot (2010), JMLR](https://www.jmlr.org/papers/v11/cawley10a.html).
- Multilevel/partial pooling은 반복 관측과 group-level variation을 구분하는 도구이지 부족한 독립 group 수를 늘리는 도구가 아니다: [Goldstein et al. (2000), “Principles of multilevel modelling”](https://academic.oup.com/ije/article-pdf/29/1/158/18525668/290158.pdf).

## 적용 가능한 가정

**공통 operator contract**

`C1_OFFSET_SOFTMAX_RIDGE_V1`의 raw prediction은 다음으로 고정한다.

\[
\eta_{bi}=\log(a^{base}_{bi})+x_{bi}^{\top}\beta+u_i,\qquad
p^{raw}_{bi}=\operatorname{softmax}_i(\eta_b).
\]

- `b`는 parent block, `i`는 고정 official child, `a_base`는 아래 zero contract를 적용한 baseline composition이다.
- objective는 각 parent block 총 weight가 1인 cross-entropy와 L2 penalty다. child가 많다고 그 block의 weight가 커지지 않는다.
- continuous feature의 중심·scale은 outer-train 안에서만 적합한다. held-out parent·region·year의 actual, child total, target-specific intercept는 feature가 아니다.
- `beta`는 모든 child에 공통인 pooled slope다. `u_i`는 조건부 ridge-shrunk child intercept이고 `sum_i u_i=0`으로 식별한다. child-specific slope는 금지한다.
- grid는 표준화 feature 기준 `lambda ∈ {0.1, 1, 10}` 세 설정, `penalty(u)=10*lambda`로 고정한다. seed는 deterministic 1개다. epsilon, feature set, pooling mode는 grid가 아니다.
- selection은 outer fold 내부의 사전등록 blocked inner fold에서만 한다. inner 동률이면 더 큰 lambda를 선택한다. outer 결과를 본 재선택은 없다.

**Spatial 적용**

- sample count는 province-year 또는 chosen official parent-year block 수다. 두 구/child를 두 sample로 세지 않는다.
- K=2이면 independent log contrast는 하나뿐이므로 `u_i=0`, common `beta`만 사용한다. 두 child identity dummy·random slope는 허용하지 않는다.
- 각 inner-train에서 `N_blocks >= max(20, 10*(q+1))`를 추가 gate로 둔다. `q`는 intercept를 제외한 자유 pooled feature 수다. Goal의 전체 `eligible blocks>=30`, outer별 5, outer>=3도 별도로 모두 충족해야 한다.
- S0A feature가 실제 upper analog에서 construct-isomorphic하지 않으면 S0B로 downgrade하며, candidate가 사용할 추가 feature가 없으면 baseline-only로 종료한다.

**Industry 적용**

- sample count는 region-year×official-parent block 수다. K개 industry row는 하나의 composition이며 block weight를 `1/K`로 나눠 합계 1로 만든다.
- partial pooling `u_i`는 모든 inner-train에서 각 official child가 최소 10개 complete block과 최소 3개 outer grouping level에 등장할 때만 켠다. 미달이면 key-only rule로 `u_i=0`인 fully pooled mode를 lock한다. actual/metric을 보고 mode를 바꾸지 않는다.
- official child universe와 순서가 모든 eligible block에서 같아야 한다. held-out에 처음 나타난 child, postselected legacy subset, family별 다른 support가 있으면 실행하지 않는다.
- I0A가 post-publication feature라면 결과 ceiling은 `EXPOST_ALLOCATION_ONLY`; I0B라 해도 latest-revised single source-family이면 retrospective development를 넘지 않는다.

## 확인되지 않은 가정

- 어느 spatial/industry route가 Sol lock과 complete-schema gate를 통과할지 아직 정해지지 않았다.
- eligible outer-train/inner-train의 독립 parent-block 수가 위 parameter-to-block gate를 충족하는지 확인되지 않았다.
- baseline shares에 exact numeric zero가 있는지, 있다면 structural zero·rounded zero·true sampling zero 중 무엇인지 확인되지 않았다.
- provider가 publication resolution 또는 zero semantics를 제공해 multiplicative replacement를 정당화하는지 확인되지 않았다.
- feature의 available-from가 outer cutoff 이전이며 final EMD의 parent-relative transform과 동형적인지 확인되지 않았다.
- child intercept partial pooling을 안정적으로 지원할 group breadth가 있는지, 동일 physical family를 여러 독립 family로 오인하지 않고 충족하는지 확인되지 않았다.
- `C1`이 baseline과 다른 raw prediction을 내는지 확인되지 않았다. 이는 실행 전 보장할 수 없으며 alias test 대상이다.

## hard blocker

**Zero·suppression 계약**

| 상태 | 처리 | epsilon |
|---|---|---|
| `X`, dash, ellipsis, missing, unknown other/unclassified | parent block 전체 metric/fit 부적격; 0 대체·residual 복원 금지 | 사용 금지 |
| official structural zero | 해당 child가 모든 block에서 support 밖이라는 공식 계약이 있고 사전 고정 subcomposition이면 제거; 그 외 route kill | 0 |
| provider가 확인한 rounded zero | non-zero ratios를 보존하는 multiplicative replacement만 허용 | `delta_b=min(0.5*r/P_b, 1/(2K))`, source resolution `r`과 해당 baseline composition의 양수 parent `P_b`로 사전 고정 |
| 공개 numeric true zero, target share | cross-entropy는 그대로 0 contribution을 허용; response log transform 없음 | 0 |
| baseline zero인데 target support 가능 | provider-confirmed rounded zero이면 위 replacement; zero type 미확인이면 candidate kill | 임의 상수 금지 |
| near-zero positive | 바꾸지 않고 size-bin에서 별도 평가 | 0 |

여러 baseline zero를 대체할 때 각 zero에 `delta_b`를 부여하고 non-zero components를 `1-m*delta_b`로 비례 축소해 non-zero ratios와 합 1을 보존한다. `delta_b`는 fold·candidate·결과에 따라 튜닝하지 않으며 source unit이 없거나 `m*delta_b>=1`이면 kill한다. suppression에는 이 규칙을 절대 적용하지 않는다.

다음도 hard blocker다: baseline parity 실패, candidate-independent common fold 부재, child universe 변화, inner-train sample gate 실패, target-independent feature 0개, crosswalk unresolved, parent block을 child row로 부풀린 fit count, held-out target random effect, single-family를 independent transfer로 표현하는 설계.

## 권장 route와 이유

1. Sol이 spatial 또는 industry **한 route**를 lock하고 baseline parity를 먼저 닫는다.
2. key·token만으로 zero type, K, eligible block, group breadth, feature dimension `q`, pooling mode를 결정하고 hash-lock한다. 이때 actual value/metric은 보지 않는다.
3. `C1_OFFSET_SOFTMAX_RIDGE_V1` 한 family와 3개 lambda만 nested inner validation한다. 별도 pooled log-ratio Ridge, ElasticNet, XGBoost, CLR/ALR를 추가하지 않는다.
4. raw output은 softmax-composed share와 parent allocation을 저장한다. softmax normalization은 operator 내부 closure다. 이후 행정·산업 cross-hierarchy projection만 `reconciled`로 별도 저장한다.
5. canonical key-sorted raw/reconciled float vector hash를 baseline과 candidate 각각 저장한다. raw hash 또는 strict tolerance equality가 같으면 `RAW_ALIAS_BASELINE`; A/B가 link만 공유하면 `LINK_EQUIVALENT_NOT_ALIAS`, full fit spec 또는 raw prediction까지 같으면 `EXACT_OPERATOR_ALIAS`; reconciled만 같으면 `RECONCILIATION_COLLAPSE`다.
6. raw metric을 먼저 판정하고 raw non-worse 실패 시 reconciled 결과와 무관하게 기각한다. reconciled improvement는 독립 개선으로 세지 않는다.

이 family를 택하는 이유는 simplex closure를 구조적으로 보장하고, genuine target zero에 arbitrary response epsilon이 필요 없으며, Ridge와 3-setting grid가 작은 block sample에서 XGBoost·복수 transform보다 selection variance를 제한하기 때문이다. 산업의 child intercept도 하나의 ridge family 안에서 key-only 조건부 partial pooling으로 제한한다.

**Claim ceiling**: source physical family가 하나면 `RETROSPECTIVE_WITHIN_FAMILY_DEVELOPMENT_ONLY`; latest revised이면 `LATEST_VINTAGE_STRUCTURAL`; derived parent면 `EXPOST_ALLOCATION_ONLY`. partial pooling이나 지역 수 증가는 이 ceiling을 올리지 않는다.

## kill criterion

다음 중 하나면 `C1`을 즉시 중단하고 blocked slot을 다른 후보로 채우지 않는다.

- baseline parity, schema, completeness, additivity, feature cutoff, common-fold gate 중 하나라도 실패한다.
- suppression/unknown zero를 epsilon으로 대체하거나 public parent residual로 복원해야 한다.
- epsilon을 여러 값으로 시험하거나 size/metric 결과를 본 뒤 바꾼다.
- spatial child rows 또는 industry rows를 독립 sample/outer/bootstrap unit으로 센다.
- 어느 inner-train에서 spatial parameter gate 또는 industry partial-pooling support gate가 실패하는데 model complexity를 유지한다.
- lambda 3개 외 설정, seed 추가, feature 추가·제거, candidate A/CLR/XGBoost 추가로 rescue한다.
- raw candidate가 baseline보다 악화되거나, 개선이 reconciliation 뒤에만 나타난다.
- large/near-zero/small, macro, worst-block, majority outer, primary block bootstrap, accounting/control 중 Goal promotion gate 하나라도 실패한다.
- raw prediction이 baseline 또는 다른 candidate와 alias인데 별도 win·fit·candidate로 센다.
- 같은 physical source family 안의 region/industry를 independent transfer family로 센다.
- Sol lock 뒤 child support, epsilon, pooling mode, feature, fold, threshold, claim label이 바뀐다.

실패 후 허용되는 조치는 verifier·명칭·hash receipt 수정뿐이다. candidate/feature/threshold rescue tuning은 두 loop 안에서도 금지한다.

## 다음 agent가 반박해야 할 핵심 주장

1. family A와 B의 inverse-link equivalence에도 불구하고 서로 다른 loss가 materially 다른 out-of-fold raw prediction을 만드는가? 그렇다면 두 번째 loss를 탐색할 selection cost가 기대 이득보다 작은지 반박해야 한다.
2. cross-entropy offset model이 log-ratio response model보다 zero semantics를 덜 왜곡한다는 판단이 틀렸는가? target true zero와 baseline zero를 구분해 반박해야 한다.
3. block weight 1과 parent-block sample count가 pseudo-replication을 충분히 막는가? child별 residual dependence를 고려한 더 엄격한 loss/SE/bootstrap 계약이 필요한가?
4. spatial K=2에서 child random effect를 금지하고 하나의 contrast만 쓰는 것이 지나친 제한인가? 독립 group 수를 늘리지 않으면서 식별 가능한 대안을 제시해야 한다.
5. industry `u_i`의 10 complete blocks·3 grouping levels gate와 fixed `10*lambda` shrinkage가 합리적인가? 이 수치를 actual/metric 비노출 상태에서 더 보수적으로 고정해야 하는가?
6. source-resolution 기반 multiplicative replacement가 publication zero에는 타당하지만 economic structural zero에는 부당하다는 구분이 충분한가? provider metadata로 zero type을 실제 닫을 수 있는가?
7. softmax normalization을 raw operator 내부로, 이후 hierarchy projection을 reconciliation으로 나눈 경계가 accounting verifier와 정확히 일치하는가?
8. baseline+`C1` 한 candidate로 제한하는 것이 Goal의 최대 2개보다 보수적이지만, selection bias와 Phase290 rescue 반복을 막는 데 필요한가?
9. single-family/latest-revised/derived-parent claim ceiling이 pooling으로도 상승하지 않는다는 판정을 유지해야 하는가?

이 반박이 schema-only evidence로 해결되지 않으면 숫자 실행은 baseline-only 또는 `BLOCKED_BY_SCHEMA/FEATURE_CUTOFF`로 끝내야 한다.
