# 역할

이 메모는 Phase288 Round 0의 `compositional_data_specialist` 독립 자문이다. 분석대상은 연도·산업·source·scenario마다 남구와 북구의 두 성분으로 이루어진 composition이며, target actual의 정확도 평가나 final cube 변경은 범위 밖이다. 구현 owner가 조성자료의 자유도, 변환, zero, 비교 단위, permutation과 시각화를 동일하게 구현하도록 수식과 검증조건을 동결한다.

표기는 분석 단위 (u=(k,t,m,c)), 구 (g\in\{N,B\}), 비음수 활동량 (x_{ug}), 합 (T_u=x_{uN}+x_{uB}), share (s_{ug}=x_{ug}/T_u)로 둔다. (m)은 source/method family, (c)는 사전등록 scenario다. 유효한 composition은 (T_u>0), 유한값, 비음수라는 조건을 만족해야 한다.

## 현재 사실

- 남구·북구 share에는 (s_{uN}+s_{uB}=1)이라는 closure가 있으므로 자유도는 1이다. 독립 좌표는 남구 share 하나 또는 남/북 log-ratio 하나뿐이다. 두 구 행을 독립 관측 2개로 세면 표본수를 두 배로 부풀린다.
- interior composition((0<s_{uN},s_{uB}<1))의 기본 좌표는

  \[
  z_u=\log\frac{s_{uN}}{s_{uB}}=\log\frac{x_{uN}}{x_{uB}},\qquad
  \operatorname{odds}_u=\exp(z_u)=\frac{s_{uN}}{1-s_{uN}}
  \]

  이다. 대칭적인 orthonormal ilr 좌표는 (q_u=z_u/\sqrt{2})다. `log_ratio_nam_buk`는 (z), `ilr_nam_buk`는 (q)로 이름을 분리한다.
- 두 composition (s_u,s_v)의 Aitchison distance는

  \[
  d_A(s_u,s_v)=\left\|\operatorname{clr}(s_u)-\operatorname{clr}(s_v)\right\|_2
  =\frac{|z_u-z_v|}{\sqrt{2}}.
  \]

  source-pair odds ratio는 (OR_{uv}=\exp(z_u-z_v)), share gap은 (|s_{uN}-s_{vN}|) 하나만 보고한다. 북구 gap은 같은 정보의 중복이다.
- 시간변화는 (Delta z_{kmt}=z_{kmt}-z_{km,t-1})로 정의한다. (Delta z>0)은 남구 대 북구 odds 증가, (Delta z<0)은 감소다. (d_A(s_t,s_{t-1})=|\Delta z|/\sqrt2)는 변화 크기이지 변화 방향이 아니다.
- Goal상 independent target actual은 0개다. 따라서 조성거리, proxy 수렴, 방향 일치, permutation 대비 차이는 모두 structural/evidence diagnostics이며 정확도 metric이 아니다.

## 확인된 증거

### Closure와 evidence의 분리

`normalization` 또는 상위합 reconciliation으로 (s_N+s_B=1)을 만족시키는 것은 산술적 구성조건이다. 다음은 evidence로 세지 않는다.

- 남구와 북구 share의 합이 1인 사실
- 남구 오차와 북구 오차가 크기는 같고 부호가 반대인 사실
- raw share 두 열의 상관이 -1인 사실
- 포항 총량을 남·북구에 배분한 뒤 다시 합쳐 포항 총량이 되는 사실
- Denton 또는 indicator의 회계합이 유지되는 사실

Evidence가 되려면 closure 밖에서 온 사전등록 비교가 필요하다. 예를 들면 서로 다른 method family의 (z) 방향 일치, 독립 원천 간 작은 (d_A), 공식 event의 사전 예상 지역·시점 반응, 정상 spatial mapping이 atomic-unit permutation보다 높은 coherence를 보이는 경우다. 이 역시 target accuracy를 증명하지 않는다.

### Cross-proxy와 방향·순위 지표

동일 (k,t,c)의 source (a,b)에 대해 반드시 composition 단위로 다음을 산출한다.

\[
D_{ab,ktc}=\frac{|z_{aktc}-z_{bktc}|}{\sqrt2},\quad
G_{ab,ktc}=|s_{aN,ktc}-s_{bN,ktc}|,\quad
LOR_{ab,ktc}=z_{aktc}-z_{bktc}.
\]

시간방향 함수는 primary 분석에서

\[
\operatorname{sgn}_{\tau}(d)=
\begin{cases}
-1&d<-\tau\\
0&|d|\le\tau\\
+1&d>\tau
\end{cases},\qquad \tau=10^{-12}
\]

로 고정한다. source-pair direction agreement는 양쪽이 모두 non-tie인 전이만 분모로 삼아

\[
A^{dir}_{ab}=\frac{\sum_u I[\operatorname{sgn}_{\tau}(\Delta z_{au})=\operatorname{sgn}_{\tau}(\Delta z_{bu})\ne0]}{\sum_u I[\operatorname{sgn}_{\tau}(\Delta z_{au})\ne0,\operatorname{sgn}_{\tau}(\Delta z_{bu})\ne0]}
\]

로 계산한다. joint tie, one-sided tie, finite 비교 수를 별도 열로 보고하며 tie를 agreement로 가산하지 않는다. 보고단위의 최소 양자 (q_m)가 알려진 경우에만 resolution sensitivity로 (\tau_{mu}=\max\{10^{-12},\log(1+q_m/\min(x_{uN},x_{uB}))\})를 추가하며 primary 결과를 대체하지 않는다.

두 구 내부의 `rank`는 단지 (z)의 부호와 같아 별도 증거가 아니다. Rank agreement는 최소 5개의 유효한 독립 composition 단위에 대해 source별 (z_u) 순위를 비교한 Spearman rho와 Kendall tau-b로만 계산한다. 분석표에는 `n_compositions`, `n_independent_method_families`, tie 수를 함께 둔다. 연도별 반복은 iid가 아니므로 개별 연도를 임의 shuffle한 p-value를 만들지 않는다.

### Zero와 epsilon 계약

zero는 계산 전에 `none`, `sampling_or_rounded`, `structural`, `unknown`, `both_zero`로 분류하고 원 활동량을 보존한다.

1. (x_N=x_B=0): (T=0)이므로 composition, odds, log-ratio, distance를 모두 `NA`로 둔다. `(0.5,0.5)`로 만들지 않는다.
2. 한 성분이 0이고 structural 또는 unknown: share (0/1)은 보존하되 (z=\mp\infty)와 `boundary_composition=true`를 기록한다. finite rank, mean, Aitchison distance, direction test에서 제외하며 epsilon으로 숨기지 않는다.
3. 한 성분이 0이고 source가 최소 보고단위 또는 검출한계 (q_m>0) 때문에 생긴 `sampling_or_rounded` zero임을 문서화한 경우에만 진단용 replacement를 허용한다. 활동량 scale에서

   \[
   x^{(\lambda)}_{ug}=x_{ug}+\lambda,\quad
   s^{(\lambda)}_{ug}=\frac{x_{ug}+\lambda}{T_u+2\lambda},\quad
   z^{(\lambda)}_u=\log\frac{x_{uN}+\lambda}{x_{uB}+\lambda}
   \]

   를 쓰며 primary (\lambda=q_m/2), sensitivity (\lambda\in\{q_m/4,q_m/2,q_m\})로 고정한다. `epsilon_basis`, (q_m), (\lambda), 원 zero flag를 출력한다. (q_m)를 모르면 replacement하지 않는다.
4. 양쪽이 양수면 epsilon을 더하지 않는다. source마다 임의의 `1e-6`을 share에 더하는 방식은 단위·총량 의존성을 숨기므로 금지한다.

Epsilon sensitivity는 다른 scenario의 우열을 선택하는 장치가 아니다. replacement grid 전체에서 방향 또는 source 순위가 바뀌면 `zero_sensitive=true`이고 해당 비교를 robust convergence로 세지 않는다.

### Permutation과 반복측정 단위

- 공간 permutation의 최소 단위는 share 행이 아니라 stable한 원자 공간 cluster다: F41은 동일 project/permit lineage, F37은 동일 facility/service-area lineage다. 한 cluster의 모든 연도·event·파생 source에는 같은 permutation label을 적용해 lineage를 쪼개지 않는다.
- permutation은 source·연도·사전 정의 coverage stratum 안에서 남/북 label 수를 보존해 원자 cluster label을 재배정하고, raw aggregation부터 closure·log-ratio·metric까지 pipeline 전체를 다시 실행한다. 최종 남/북 label 전체 swap은 (|z|)와 (d_A)를 보존하므로 유효한 spatial falsification이 아니다.
- 서로 같은 행정 계보에서 파생된 permit/start/completion 또는 같은 계측계에서 파생된 inflow/treatment/outflow는 별도 독립 proxy로 세지 않는다. permutation도 그 method family에 공동 적용한다.
- 가능한 고유 permutation이 999개 미만이면 전수열거하고, 아니면 seed를 manifest에 고정해 (B=9999)회 수행한다. 큰 값이 더 강한 statistic (Q)의 null-tail diagnostic은 (p_{perm}=(1+\sum_{b=1}^B I[Q_b\ge Q_{obs}])/(B+1)), effect는 (Q_{obs}-\operatorname{median}(Q_b))와 null percentile로 보고한다. 이를 통계적 유의성이나 accuracy로 호칭하지 않는다.
- 시간 placebo는 한 source의 전체 (z_t) series를 sector/method-family 단위로 이동하며, `t-2,t-1,t,t+1`을 사전등록해 같은 유효연도 교집합에서 비교한다. 개별 연도 행 shuffle, 두 구 행 bootstrap, 두 구별 t-test, region-row cluster-robust SE는 모두 금지한다.

## 불확실한 가정

- 현재 proxy의 zero가 실제 활동 부재인지, suppression·rounding·coverage 누락인지 확인되지 않았다. source metadata 없이 epsilon을 선택할 수 없다.
- 서로 다른 이름의 지표가 독립 method family인지 확인되지 않았다. 공통 project registry, 동일 계측기, 동일 면적 필드를 공유하면 수렴이 기계적으로 높을 수 있다.
- 2015~2024의 연도별 composition은 산업·source 내부에서 자기상관과 공통 revision을 가질 수 있다. 유효 표본수는 연도 수와 같다고 자동 간주할 수 없다.
- 남·북구 atomic cluster의 exchangeability는 지리, 규모, 토지이용에 의해 깨질 수 있다. unrestricted permutation은 현실적인 null이 아닐 수 있어 coverage/size strata를 원자료에서 사전 확정해야 한다.
- scenario min/max/IQR은 사전등록 가정 집합의 범위일 뿐 확률분포, confidence interval 또는 target coverage probability가 아니다.

## 치명적 위험

1. 남구·북구를 각각 한 관측으로 적재해 (n=2)로 분석하거나, 여러 조성에 대해 region-long 2행을 독립 반복으로 세는 pseudo-replication.
2. closure 때문에 생기는 완전 음의 상관이나 상위합 일치를 proxy evidence로 보고하는 오류.
3. 한쪽 zero에 임의 epsilon을 넣어 무한 log-ratio를 유한하게 만든 뒤 source agreement가 개선됐다고 선택하는 오류.
4. 같은 원천의 파생 지표를 독립 proxy로 세거나 같은 project의 event를 permutation에서 분리하는 method/lineage pseudo-replication.
5. (s_N)와 (s_B)의 gap·검정·그래프를 두 결과로 중복 보고해 evidence count를 부풀리는 오류.
6. 최종 남/북 label swap처럼 metric을 보존하는 permutation을 falsification이라고 부르는 오류.
7. scenario envelope나 Aitchison distance를 uncertainty-calibrated interval 또는 actual accuracy로 해석하는 오류.
8. raw share에서 Pearson correlation, Euclidean distance, arithmetic mean을 사용하고 compositional dependence를 무시하는 오류.

## 추천 경로

구현 owner는 각 `sector × year × method_family × scenario`를 정확히 한 행으로 저장하고 `activity_nam`, `activity_buk`, `total`, `share_nam`, `share_buk`, `log_ratio_nam_buk`, `ilr_nam_buk`, zero provenance를 둔다. region-long 산출물이 필요하면 표시용 view로만 만들고 inferential row count에는 사용하지 않는다.

시각화는 다음 네 종류로 제한한다.

- **주 그림:** 연도별 (z=\log(N/B)) 궤적. y=0은 50:50, 양수는 남구 우세, 음수는 북구 우세다. source/method family를 선으로, scenario를 얇은 범위로 표시하고 boundary zero는 유한 좌표로 잘라내지 말고 상·하향 화살표와 zero 유형으로 표시한다.
- **stakeholder 보조 그림:** 연도별 100% stacked bar 또는 1-simplex line에서 남구 share 한 좌표만 표시한다. 남·북 두 panel을 만들지 않는다.
- **scenario 그림:** 연도·산업별 사전등록 scenario의 남구 share min–IQR–median–max와 baseline tick을 표시한다. 제목에 `deterministic scenario envelope; not a confidence interval`을 명시한다.
- **triangulation 그림:** source-pair median (D_{ab}) heatmap과 (Delta z) 방향 tile. 같은 method family는 경계선으로 묶고 독립 source 수에 포함하지 않는다.

구현 및 verifier의 exact tests는 다음과 같다.

1. 모든 유효행에서 `abs(share_nam + share_buk - 1) <= 1e-12`, share는 [0,1], 비유한 activity는 0건이어야 한다. (T=0) 행은 share가 둘 다 `NA`여야 한다.
2. 자유도 test: 분석행 key는 `(sector, year, method_family, scenario)`로 unique이고 `n_effective == count(valid unique compositions)`여야 한다. region-long 행 수 또는 `2*n_compositions`를 n으로 쓰면 FAIL이다.
3. scale invariance: 임의 (c>0)에 대해 ((x_N,x_B))와 ((cx_N,cx_B))의 share, (z), ilr이 `1e-12` 내 동일해야 한다.
4. swap test: N/B를 바꾸면 `share_nam' == share_buk`, `z' == -z`, `ilr' == -ilr`이고 모든 Aitchison distance는 동일해야 한다.
5. known-value test: `(8,2)`와 `(2,8)`의 거리는 `abs(log(16))/sqrt(2)`와 `1e-12` 내 같아야 한다. 같은 composition 또는 비례 활동량 사이 거리는 0이어야 한다.
6. odds round-trip: interior row에서 `exp(z) == share_nam/share_buk` 및 `logistic(z) == share_nam`이 `1e-12` 내 같아야 한다.
7. zero test: `(0,0)`은 composition `NA`; structural `(0,5)`는 share `(0,1)`, raw (z=-\infty), finite metric 제외; unknown zero는 epsilon 금지; rounded zero이면서 (q=1)인 `(0,9)`의 primary replacement는 `(0.5/10, 9.5/10)`과 `log(0.5/9.5)`여야 한다.
8. epsilon sensitivity test: 허용 (\lambda)는 정확히 `{q/4,q/2,q}`이고 metadata 없는 q, 음수 q, 양수 원자료에 epsilon을 적용하면 FAIL이다. grid에서 방향/순위 반전 시 `zero_sensitive=true`여야 한다.
9. direction test fixture에서 `Δz=(+,0,-)`의 tie가 분모에서 빠지는지, 두 구를 바꿀 때 양 source의 방향부호가 함께 반전되지만 agreement는 불변인지 확인한다.
10. rank test는 z 한 좌표만 입력하고 `n_compositions>=5`일 때만 산출한다. N/B 두 행을 함께 입력하거나 같은 lineage의 파생열을 독립 method로 세면 FAIL이다.
11. permutation test는 stable cluster의 모든 연도·event에 동일 permuted label을 적용하고 strata별 label count를 보존해야 한다. 최종 composition-row label swap만 수행하는 구현은 FAIL이다. 전수열거 또는 `B=9999`, seed, statistic, valid permutations를 manifest에 기록한다.
12. 시각화/CSV test는 scenario envelope를 `ci`, `confidence_interval`, `prediction_interval`로 명명하지 않고, `actual_accuracy`, `validated_mae`, `confirmed_improvement` 컬럼을 만들지 않아야 한다. 사전등록 scenario 수는 5개 이하여야 한다.

## 필요한 신규 데이터

- source별 최소 보고단위·검출한계·반올림·suppression 규칙과 zero reason code. 이것이 없으면 zero replacement는 금지된다.
- stable project/permit/facility/service-area lineage ID, version/effective date, 동일 원천에서 파생된 변수의 계보. 독립 method family 판정과 cluster permutation에 필요하다.
- 법정동 또는 더 작은 atomic spatial unit의 유효시점 경계·귀속, cluster별 원 activity, 미귀속·다중귀속 flag. 최종 구 share만 있으면 유효 spatial permutation을 만들 수 없다.
- source별 activity numerator와 total coverage, revision history, historical vintage status. zero와 missing/coverage failure를 분리해야 한다.
- event/placebo별 사전 예상 지역·방향·lag와 exchangeability strata. 결과를 본 뒤 permutation 또는 방향 기준을 정하지 않기 위한 입력이다.
- target actual이 아닌 상위축 official activity series와 독립 수집계통 표지. 상위합·동일 raw total의 재사용을 독립 triangulation으로 오인하지 않기 위해 필요하다.

## 즉시 중단 조건

- 남·북구 share 두 개를 독립표본으로 세거나 두 구별 p-value·correlation을 산출하려는 경우.
- (T=0)을 50:50으로 대체하거나 zero 유형과 source resolution 없이 epsilon을 넣는 경우.
- final share밖에 없어 atomic cluster permutation을 재현할 수 없는데 spatial falsification을 통과했다고 주장하는 경우.
- 같은 원천·lineage 파생변수를 독립 proxy로 세어 source count 또는 evidence grade를 올리는 경우.
- sum-to-one, 상위합 일치, Denton reconciliation을 construct convergence 또는 accuracy evidence로 사용하는 경우.
- scenario 결과를 보고 epsilon, lag, source, winsorization, distance threshold를 선택하는 경우.
- Aitchison distance·direction·rank·permutation 결과를 남구·북구 target 매출의 정확도, 유의성 또는 개선으로 표현하는 경우.
- final cube 숫자 또는 Phase279 수치를 composition 분석 결과로 수정하려는 경우.

## 참고문헌·공식자료

- Aitchison, J. (1982), “The Statistical Analysis of Compositional Data,” *Journal of the Royal Statistical Society: Series B*, DOI: `10.1111/j.2517-6161.1982.tb01195.x`. Closure, log-ratio, simplex 거리와 spurious correlation 위험의 근거다.
- OECD/JRC (2008), *Handbook on Constructing Composite Indicators: Methodology and User Guide*, DOI: `10.1787/9789264043466-en`. 지표 결합, 결측, 불확실성·민감도 및 해석 투명성의 참고 기준이다.
- IMF (2017), *Quarterly National Accounts Manual*, Chapter 6: Benchmarking and Reconciliation, DOI: `10.5089/9781475589870.069`. 합계 제약과 indicator evidence를 분리하는 참고 기준이다.
- Phase288 no-actual Goal attachment(2026-08-11 확인). independent actual 0, final cube 불변, composition·sensitivity·permutation·claim contract의 로컬 통제문서다.
