# 역할

Phase288 Round 0의 `uncertainty_and_sensitivity_analyst`로서 독립 actual이 영구적으로 0인 조건에서 사용할 수 있는 bounded uncertainty framework를 제안한다. 이 문서는 결과를 계산하거나 후보를 채택하는 보고서가 아니라, Sol이 한 route를 고정한 뒤 implementation owner가 그대로 구현할 수 있는 사전 명세다. Phase288의 다른 agent memo는 읽지 않았다.

작업 시점의 branch는 `codex/pohang-phase288-no-actual-proxy-evidence`다. 연결된 issue와 backlog entry는 제공되지 않았다. 상위 `AGENTS.md`가 안내한 `docs/index.md`와 `docs/rules/docs.md`는 이 worktree에 존재하지 않았고, 확인 가능한 `docs/` 파일은 별도 주제의 data contract와 dev-wiki log뿐이었다. 부모 작업이 이 memo 한 파일만 쓰도록 제한했으므로 별도 log 파일은 수정하지 않고 이 단락을 최소 변경 기록으로 남긴다.

이 framework의 산출물은 세 층을 반드시 분리한다.

- **evidence**: source의 공식성, construct bridge, 공간귀속, coverage, vintage, 독립성에 관한 관찰과 문서화다.
- **uncertainty/sensitivity**: 사전에 허용한 입력·귀속·시점·집계 선택을 바꿀 때 shadow share가 얼마나 달라지는지다.
- **accuracy**: target actual과의 오차다. 독립 actual이 0이므로 이 층은 `NOT_ESTIMABLE`이며, evidence score나 scenario 폭으로 대신 계산하지 않는다.

따라서 아래 envelope는 신뢰구간, 예측구간, 보정구간 또는 coverage probability가 있는 확률구간이 아니다. confidence grade도 정확도 등급이 아니다.

## 현재 사실

- target은 `일반구 소재지 × KSIC 중분류 × 연간 매출비중`이고 independent actual은 0개다. 새로운 confirmatory test와 성능 metric은 구성할 수 없다.
- 보호된 운영축은 시 산업 중분류 구조 8.4941%p, 읍면동×중분류 공간구조 2.8744%p, 남구·북구 중분류 매출구조 8.8019%p, 다해상도 회계 최대오차 4.657e-10 이하로 Goal에 동결돼 있다. 이 숫자는 본 memo에서 재검산하지 않았고 수정 대상도 아니다.
- Phase279의 2024 actual은 `historical_discovery_and_failure_analysis_only`이며 scenario, weight, threshold, lag, source 선택에 사용할 수 없다.
- Goal이 동결한 Phase287 상태는 BuildingHUB 73,008행 완전 재수집, `LIMITED_PK_SEMANTICS`, `LIMITED_EFFECTIVE_DATE`, independent holdout 0, prediction 0행, numeric metric 0개, final cube unchanged다. 이 행 수는 본 agent가 원자료에서 재검산한 값이 아니라 Goal 명세의 현재 사실이다.
- BuildingHUB는 오직 `current_snapshot_retrospective_reconstruction`이다. event year가 과거여도 historical as-of vintage가 되지 않는다. 따라서 미관측 revision history는 수치 envelope 밖에 남는 구조적 불확실성이다.
- 남구·북구 share는 2-part composition으로 자유도는 하나다. 남구 share를 (p_y\)로 쓰면 북구 share는 반드시 (1-p_y\)이고, 두 구를 독립 관측치 2개로 세지 않는다.
- F37은 공식 처리구역 도형, 시설×구 공식 service fraction, 또는 관로·유량계 기반 발생지 귀속표 중 하나가 없으면 수치 scenario를 만들 수 없다. 시설주소·용량·인구·면적 임의가중은 uncertainty choice가 아니라 금지된 construct mismatch다.
- final cube와 Phase279 숫자는 이 framework의 입력 비교축일 뿐 변경 대상이 아니다. 허용되는 결과는 별도 shadow/sidecar와 diagnostics뿐이다.

## 확인된 증거

현재 확인된 것은 Goal의 no-actual 계약과 방법론적 제약이며, 새로운 포항 수치 증거는 생성하지 않았다. 아래는 결과를 보기 전에 hash-lock할 재현 명세다.

**1. 기본 계산 단위와 2-part share**

source (j\), year (y\), item/project (i\), district (g\in\{N,S\}\), 사전 고정 configuration (c\)에 대해 비음수 활동량을 (v_{ij}\), 유효 event/status 지시자를 (q_{ij}\), 공간귀속 비율을 (a^{(c)}_{ig}\), 시간 kernel을 (k^{(c)}_{ijy}\)로 둔다. 공식적으로 귀속되지 않은 비율은 억지 배분하지 않으며 (a_{iN}+a_{iS}\leq1\)이다.

\[
M^{(j,c)}_{gy}=\sum_i v_{ij}q_{ij}a^{(c)}_{ig}k^{(c)}_{ijy},\qquad
p^{(j,c)}_{Ny}=\frac{M^{(j,c)}_{Ny}}{M^{(j,c)}_{Ny}+M^{(j,c)}_{Sy}},\qquad
p^{(j,c)}_{Sy}=1-p^{(j,c)}_{Ny}.
\]

분모가 0이면 share는 0.5로 대체하지 않고 `NA_NO_ACTIVITY`다. 원 share에는 smoothing을 하지 않는다. log-ratio 진단에서만 ε=10^-6을 manifest에 고정하고 \(\tilde p=\min(1-\varepsilon,\max(\varepsilon,p))\)를 사용한다. 두 composition (p,q\)의 차이는 다음 두 값을 함께 보고한다.

\[
\Delta_{pp}(p,q)=100(p-q),\qquad
d_A(p,q)=\frac{1}{\sqrt2}\left|\log\frac{\tilde p}{1-\tilde p}-\log\frac{\tilde q}{1-\tilde q}\right|.
\]

남·북을 각각 넣어 평균을 내는 metric은 만들지 않는다. share 합은 허용오차 (10^{-12}\) 안에서 1이어야 하며, 그 합계 제약은 회계 무결성일 뿐 target 적합성 증거가 아니다.

**2. 최대 5개 anchor scenario**

Sol은 결과를 보기 전에 다음 slot을 route lock과 함께 고정한다. 한 Phase에서 Route A와 B를 섞지 않으며 전체 named scenario 수는 baseline을 포함해 최대 5개다.

| slot | Route A가 선택된 경우 | Route B가 선택된 경우 | envelope 역할 |
|---|---|---|---|
| S0 | 보호된 Denton/indicator baseline | 보호된 Denton/indicator baseline | 비교축만; proxy envelope에서 제외 |
| S1 | 허가 연면적 | 공식 귀속 유입량 | shadow anchor |
| S2 | 착공 연면적 | 공식 귀속 방류량 | shadow anchor |
| S3 | 사용승인 연면적 | 공식 귀속 처리인구 | shadow anchor |
| S4 | 수행지 기준 계약금액 **또는** 기성·검수금액 중 Sol이 미리 고정한 하나 | 공식 귀속 하수발생량 | shadow anchor |

한 slot의 hard gate가 실패하면 `NA_GATE_FAILED`로 남기고 다른 source, weight, blend로 메우지 않는다. S4의 두 F41 후보 중 출력이 더 좋아 보이는 것을 고르는 행위는 금지한다. BuildingHUB 기반 S1~S3에는 모든 행과 표에 `current_snapshot_retrospective_reconstruction` label을 붙인다.

year (y\)에서 gate를 통과한 proxy anchor 집합을 (J_y\subseteq\{S1,S2,S3,S4\}\)라 하면 다음을 모두 보고한다: 각 개별 (p_{jy}\), Type-7 규칙의 median·Q1·Q3, \(\min_jp_{jy}\), \(\max_jp_{jy}\), IQR, full range, S0와 각 anchor의 \(\Delta_{pp}\) 및 (d_A\). median은 대표 요약일 뿐 채택 share가 아니다. “가장 좁은” 연도·source subset을 골라 envelope를 줄이지 않는다.

Type-7 quantile은 정렬값 (x_{(1)}\le\cdots\le x_{(n)}\), (h=1+(n-1)q\), (k=\lfloor h\rfloor\), γ=(h-k\)에 대해 (Q(q)=(1-\gamma)x_{(k)}+\gamma x_{(k+1)}\)로 고정한다. (n<2\)이면 IQR과 source disagreement는 `NA_INSUFFICIENT_PROXIES`다.

**3. proxy disagreement**

평균이나 사후 weight로 불일치를 지우지 않고 다음 continuous diagnostics를 source pair 전부에 출력한다.

\[
D^{abs}_y=\max_{j<k}|p_{jy}-p_{ky}|,\qquad
D^A_y=\max_{j<k}d_A(p_{jy},p_{ky}).
\]

두 연속 year가 있을 때 각 source의 방향 (r_{jy}=\operatorname{sign}(p_{jy}-p_{j,y-1})\)과 pairwise direction agreement (1[r_{jy}=r_{ky}]\)를 보고하되, 0 변화는 별도 `FLAT` 범주로 둔다. direction agreement, rank agreement, source-pair gap은 accuracy로 번역하지 않는다. 동일 upstream 원장을 가공만 달리한 지표는 독립 source 수를 늘리지 않고 같은 `source_family_id`로 묶는다.

**4. attribution sensitivity**

허용 수준은 최대 3개다: A0=`reference year에 유효한 공식 경계의 strict point-in-polygon`, A1=`공식 historical crosswalk`, A2=`공식 polygon overlap에 따른 fractional allocation`. 존재하고 재현 가능한 규칙만 사용한다. current boundary를 historical boundary로 간주하거나 주소 shortcut을 sensitivity level로 넣지 않는다. 각 item에 `boundary_version`, `crosswalk_version`, `assigned`, `unassigned`, `multiassigned`를 기록하며, 세 규칙의 결과 차이를 Δpp와 (d_A\)로 보고한다.

district가 미정이지만 활동량 (U\)가 알려진 경우 관측 귀속량 (O_N,O_S\)에 대한 정확한 worst-case share bound는 다음과 같다.

\[
p_N^{low}=\frac{O_N}{O_N+O_S+U},\qquad
p_N^{high}=\frac{O_N+U}{O_N+O_S+U}.
\]

미귀속 item의 활동량 자체에 공식 상한이 없으면 숫자를 임의 대치하지 않고 missingness sensitivity를 `NOT_ESTIMABLE_UNBOUNDED_MASS`로 종료하며, 정보성 있는 numeric range를 발행하지 않는다.

**5. lag/window sensitivity**

event year (t\)가 activity year (y\)에 기여하는 deterministic kernel은 lag \(\ell\in\{0,1,2\}\), window (w\in\{1,3\}\)만 허용한다.

\[
k_{ity}^{(\ell,w)}=\frac1w\,1[y-\ell-w+1\le t_i\le y-\ell].
\]

이는 event-to-activity timing 가정의 민감도이며 release lag나 historical vintage를 복원하지 않는다. local 기준은 ℓ=0,w=1이고 나머지를 한 번에 하나씩 바꾼다. (t+1\)은 별도 leakage/placebo diagnostic이며 anchor나 민감도 최솟값 선택에 사용하지 않는다.

**6. large-project sensitivity**

F41의 유효 project ID가 있을 때만 city-year-source 전체에서 (v_i\) 내림차순, 동률은 stable project ID 오름차순으로 순위를 고정한다. 다음 6개 변환을 모두 진단하고 일부만 골라 보고하지 않는다: raw, top 1 removed, top 3 removed, citywide 95% winsorized, citywide 99% winsorized, documented project-duration spreading. Quantile은 위 Type-7 규칙을 쓴다. 기간분산은 시작일과 종료일이 공식적으로 있을 때 각 year와 겹치는 일수/총 project 일수로만 배분한다. project ID 또는 기간이 없으면 해당 변환은 `NA_REQUIRED_FIELD`다.

CR1, CR3, HHI와 각 변환의 Δpp·(d_A\)를 함께 보고한다. 제거·winsorization·기간분산은 채택안을 만드는 단계가 아니라 단일 대형사업 의존도를 드러내는 stress test다. 지역별로 따로 cap을 계산해 두 구의 분포를 인위적으로 같게 만들지 않는다.

**7. missingness sensitivity**

M0=`관측·유효량만`, M1=`구 미정이나 활동량이 알려진 mass의 남구 0% 귀속`, M2=`같은 mass의 남구 100% 귀속`의 세 수준으로 위 exact bound를 만든다. 취소·변경은 결측이 아니므로 최종 유효 event chain을 재현해 처리하고, 취소 event를 되살리는 “낙관/비관” scenario는 만들지 않는다. 0 면적은 원 source가 구조적 0인지 미보고인지 구분돼야 하며, 구분 불가 시 0으로 확정하지 않는다. amount/area가 통째로 빠져 총 missing mass가 알려지지 않으면 임의 median, 구별 인구, 관측 평균을 쓰지 않는다.

**8. source-removal analysis**

route에서 gate를 통과한 source가 최대 4개이므로 source-set 수준은 `all`과 각 source를 한 번씩 뺀 leave-one-source-out, 최대 5개다. source (j\)의 영향은 다음으로 기록한다.

\[
L^{med}_{jy}=|\operatorname{median}(J_y)-\operatorname{median}(J_y\setminus j)|,
\]

\[
L^{edge}_{jy}=\max\{|\min(J_y)-\min(J_y\setminus j)|,|\max(J_y)-\max(J_y\setminus j)|\}.
\]

source family 전체를 뺀 결과도 함께 보고한다. 두 source만 있을 때 leave-one-out은 단일 source가 되므로 robustness로 점수화하지 않고 `FRAGILE_TWO_SOURCE`로 표시한다. 가장 영향이 작거나 큰 source를 사후 제거해 새로운 anchor를 만들 수 없다.

**9. bounded local/global sensitivity budget**

named scenario는 S0~S4뿐이다. 아래 perturbation은 `diagnostic_configuration`이며 point estimate 후보도, scenario 추가분도 아니다.

- local budget: anchor당 reference 1회 + attribution 대안 최대 2회 + lag 대안 2회 + window 대안 1회 + large-project 대안 5회 + missingness endpoint 2회 = 최대 13회다. gate를 통과한 anchor가 4개면 year당 최대 52회이고, route-level source removal은 최대 5회다. 총 local budget은 year당 최대 57회다.
- global budget: admissible level의 full Cartesian product를 사용한다. Route A 상한은 attribution 3 × lag 3 × window 2 × large-project 6 × missingness 3 × source-set 5 = year당 1,620 configurations다. Route B에서 project 변환은 단일 `not_applicable` 수준이므로 상한은 270이다. 실행 전 level 목록과 정렬 순서의 SHA-256을 manifest에 기록하고, unavailable level은 `NA`로 남겨 level을 대체하지 않는다.

global output은 configuration별 “승자”가 아니라 전체 range와 factor effect만이다. admissible grid를 \(\Omega_y\)라 할 때

\[
R_y=\max_{x\in\Omega_y}p_N(x)-\min_{x\in\Omega_y}p_N(x),
\]

\[
E_{f,y}=\max_{x,x'\in\Omega_y:\,x_{-f}=x'_{-f}}|p_N(x)-p_N(x')|,
\qquad e_{f,y}=E_{f,y}/R_y.
\]

(R_y=0\)이면 (e_{f,y}\)는 0으로 만들지 않고 `NA_ZERO_GLOBAL_RANGE`다. (e_f\)는 최대 elementary effect의 비율이며 합이 1인 variance decomposition 또는 Sobol index가 아니다. factor pair (f,g\)의 interaction stress는 나머지 level을 같게 둔 2×2 contrast의 절댓값 최대치

\[
I_{fg,y}=\max|p(f_1,g_1)-p(f_0,g_1)-p(f_1,g_0)+p(f_0,g_0)|
\]

로 보고한다. 가능한 factor pair를 전부 출력하며, 일부 interaction만 보고해 서사를 고르지 않는다.

**10. uncertainty budget 출력 규약**

각 결과 행은 최소 `route`, `scenario_id`, `diagnostic_configuration_id`, `year`, `source_id`, `source_family_id`, `district`, `share`, `proxy_min`, `proxy_max`, `proxy_median`, `proxy_iqr`, `D_abs`, `D_A`, `baseline_gap_pp`, `attribution_rule`, `boundary_version`, `lag`, `window`, `project_treatment`, `missingness_treatment`, `source_set`, `attributed_mass`, `unassigned_mass`, `snapshot_status`, `evidence_grade`, `accuracy_status`, `selection_forbidden_reason`을 가진다. `accuracy_status`는 항상 `NOT_ESTIMABLE_NO_INDEPENDENT_ACTUAL`이다.

uncertainty budget은 (a) 관측 input completeness, (b) 공간귀속, (c) event timing/window, (d) project concentration, (e) source disagreement, (f) source inclusion, (g) revision/vintage unknown으로 나눠 표기한다. (a)~(f)는 위 diagnostics로 수치화할 수 있을 때만 범위를 내고, (g)는 historical snapshots이 없는 한 `OPEN_STRUCTURAL_UNCERTAINTY_NOT_IN_ENVELOPE`로 남긴다. 서로 의존하는 폭을 제곱합하거나 확률처럼 합산하지 않는다.

모든 configuration, 실패, `NA`를 보존한다. S0와의 작은 gap, 좁은 envelope, 낮은 sensitivity, 높은 evidence grade 중 어느 것도 correctness를 뜻하지 않는다.

## 불확실한 가정

- 수행지의 건설활동이 사업체 소재지 F41 매출 share와 같은 방향으로 움직인다는 bridge는 검증되지 않은 construct 가정이다. 원도급자 소재지, 하도급, 본사 귀속, 민간 토목 누락 때문에 방향도 달라질 수 있다.
- 허가·착공·사용승인·계약/기성은 서로 다른 activity stage다. 서로 수렴해도 공통 upstream cycle이나 동일 행정절차 때문에 독립 증거가 아닐 수 있다.
- 연면적과 금액 사이 단가 차이, 건축과 토목의 범위 차이, F41과 F42 분리, 민간/공공 coverage 차이는 scenario spread에 전부 포함되지 않을 수 있다.
- lag 0~2년과 1/3년 window는 bounded diagnostic set이지 참 timing의 확률분포가 아니다. 이 범위 밖 공사기간은 open uncertainty다.
- current snapshot에 남은 과거 event가 당시 공개본과 같다는 보장이 없다. t+1 placebo가 양호해도 revision/deletion bias는 제거되지 않는다.
- 공식 crosswalk나 polygon overlay 자체에도 positional, temporal, completeness error가 있을 수 있다. 서로 다른 공식 경계 version의 차이만 관측 가능하고 미공개 오류는 측정할 수 없다.
- missing mass bound는 누락량이 알려져 있을 때만 exact하다. 값까지 결측이면 source가 제공한 상한 없이는 실질적인 bound가 없다.
- source 간 agreement는 convergent evidence일 수 있으나 target accuracy의 대용물이 아니다. disagreement가 작아도 공통 bias가 가능하다.
- baseline-to-scenario gap은 두 방법의 차이일 뿐 어느 쪽이 target에 더 가까운지 알려주지 않는다.
- evidence confidence 배점 중 sensitivity robustness는 이 framework의 투명성을 평가할 수 있지만, share error probability나 expected loss로 해석할 수 없다.

## 치명적 위험

- Phase279 actual, protected baseline과의 근접도, 상위축 지표, event list를 이용해 source·lag·window·cap·weight를 고르면 no-actual 계약을 우회한 post-hoc selection이 된다.
- 최대 5개 anchor 밖의 sensitivity configuration을 이름만 바꿔 후보로 승격하거나 가장 유리한 configuration을 제시하면 hidden model search가 된다.
- proxy median이나 envelope midpoint를 “권고 share”로 고정하면 불일치를 평균으로 덮고 근거 없는 운영 수치를 만든다.
- envelope를 confidence/prediction interval로 표현하거나 empirical coverage를 부여하면 실제로 없는 sampling/outcome model을 암시한다.
- current-snapshot BuildingHUB를 historical vintage로 표기하면 revision uncertainty가 사라진 것처럼 보인다.
- 구별로 독립 cap, imputation, normalization을 수행하면 composition을 기계적으로 안정시킬 수 있다.
- unresolved mass를 남·북 50:50, 인구비, 면적비로 배분하면 좁지만 허위인 range가 생긴다.
- 대형사업 제거 후 폭이 줄었다는 이유로 제거본을 채택하면 economic signal을 outlier로 오인한다.
- 동일 upstream source의 permit/start/completion을 독립 proxy 3개로 세면 convergence와 source-removal robustness가 과대평가된다.
- F37 시설주소, 시설용량, 임의 service fraction을 uncertainty level로 허용하면 hard gate를 sensitivity로 우회한다.
- share sum-to-one PASS, 낮은 (d_A\), 상위 총량 방향 일치를 target 적합성으로 바꾸어 말하면 evidence와 accuracy가 혼동된다.
- evidence score의 sensitivity 항목을 실제 수치 폭에 맞춰 사후 점수화하거나 hard veto를 총점으로 상쇄하면 confidence grade가 임의적이 된다.

## 추천 경로

현 Round 0에서 수치 scenario를 즉시 실행하지 말고 **Route C baseline uncertainty metadata를 기본 안전 상태**로 유지한다. Route A는 공식 수행지 귀속, reference period, 원문 보존, event/version semantics, construct 구분의 hard gate를 모두 통과하고 Sol이 S0~S4와 sensitivity level을 출력 확인 전에 hash-lock한 경우에만 별도 shadow framework로 실행한다. Route B는 공식 service-area bridge가 확보되기 전에는 수치화를 veto한다.

실행 순서는 다음처럼 고정한다.

1. source와 `source_family_id`, project/event key, official attribution rule, boundary version, reference/release/revision/retrieval date를 lock한다.
2. route와 최대 5개 anchor slot을 lock하고 실패 slot을 대체하지 않는다.
3. raw anchor share를 계산해 개별값과 disagreement를 전부 보존한다.
4. local budget 57회 상한과 global Cartesian grid 상한 안에서 diagnostics를 실행한다.
5. proxy envelope, attribution/missingness bounds, lag/window, project, source-removal, global effects를 별도 열로 출력한다.
6. revision/vintage처럼 수치화하지 못한 open uncertainty를 envelope 바깥에 명시한다.
7. Sol은 결과 중 best scenario를 선택하지 않고, `shadow with full envelope`, `metadata only`, `blocked/rejected` 중 bounded end state만 판정한다.

사전등록된 모든 anchor와 admissible perturbation을 보고하고, accuracy 관련 열은 `NOT_ESTIMABLE_NO_INDEPENDENT_ACTUAL`로 고정한다. final cube는 그대로 둔다.

## 필요한 신규 데이터

- BuildingHUB의 historical release별 원본, revision/deletion log, event effective date, original/revision/cancellation 연결키, 안정적인 project key.
- F41의 공사 수행지 기준 계약·변경계약·당해연도 기성·검수·준공 금액과 시작/종료일, 건축/토목, 민간/공공, 원도급/하도급 구분.
- source별 published total과 pagination/coverage denominator, 누락 item의 알려진 총 활동량 또는 공식 상한.
- reference year에 유효한 법정동·행정동·일반구 공식 경계와 versioned crosswalk, boundary item 처리 규정, 미귀속·다중귀속 원장.
- F37 시설별 공식 처리구역 polygon 또는 시설×남구·북구 공식 service fraction, 관로·유량계 발생지 귀속표, 역외유입과 처리구역 변경·시설 통폐합 이력.
- source가 서로 독립인지 판정할 upstream lineage와 공통 원장 ID.
- event-duration spreading에 필요한 공식 시작·종료일과 중단·변경기간.
- uncertainty metadata를 재실행할 source SHA-256, local raw path, retrieval timestamp, release/revision date, 라이선스·재배포 조건.

동일 target actual이 새로 생기지 않는 한 이 데이터들은 proxy evidence를 개선할 뿐 accuracy 연구 재개조건은 아니다.

## 즉시 중단 조건

- independent actual 또는 허용되지 않은 Phase279 정보로 scenario, source, lag, threshold, cap, weight를 선택하려는 경우.
- named scenario가 S0 포함 5개를 넘거나 sensitivity configuration을 채택 후보로 승격하는 경우.
- 공식 공간귀속 규칙, reference period, raw 원문, target/proxy 구분 중 하나라도 route hard gate에서 실패하는 경우.
- BuildingHUB output에서 `current_snapshot_retrospective_reconstruction` label이 누락되거나 historical as-of로 승격되는 경우.
- F37에서 공식 service area/service fraction 없이 주소·용량·인구·면적 배분을 시도하는 경우.
- 남·북 share가 1로 닫히지 않거나 두 구를 독립 sample로 세는 경우.
- missing activity mass가 알려지지 않았는데 numeric bound나 imputation을 생성하는 경우.
- gate 통과 독립 source가 2개 미만인데 convergence, IQR, source-removal robustness를 주장하는 경우.
- raw, 필수 perturbation, 실패/NA 중 일부를 결과가 불리하다는 이유로 누락하는 경우.
- envelope, evidence score, placebo/control, 상위축 일치를 accuracy 또는 통계적 coverage로 해석하는 경우.
- Phase279 또는 final cube path가 수정되는 경우.

이 중 route-specific gate 실패는 전체 Goal 실패가 아니라 Route C 또는 해당 bounded blocked/rejected end state로 종료할 근거다.

## 참고문헌·공식자료

- Codex Goal — 포항 산업활력 Phase288 개정판, `pasted-text-1.txt`, retrieved 2026-08-11. 본 memo의 no-actual 계약, scenario cap, 보호축, BuildingHUB status, hard gate의 직접 근거.
- Repository `AGENTS.md`, retrieved 2026-08-11. 작업·기록·검증 규칙의 근거.
- JCGM/BIPM. *Evaluation of measurement data — Guide to the expression of uncertainty in measurement (JCGM 100:2008)*. DOI: [10.59161/JCGM100-2008E](https://doi.org/10.59161/JCGM100-2008E). 입력·mapping·model uncertainty 분리의 방법 참고.
- Saltelli, A. et al. *Global Sensitivity Analysis: The Primer*. DOI: [10.1002/9780470725184](https://doi.org/10.1002/9780470725184). local/global sensitivity와 interaction 진단의 방법 참고.
- Aitchison, J. (1982). *The Statistical Analysis of Compositional Data*. DOI: [10.1111/j.2517-6161.1982.tb01195.x](https://doi.org/10.1111/j.2517-6161.1982.tb01195.x). 2-part composition과 log-ratio 거리의 근거.
- OECD/JRC. *Handbook on Constructing Composite Indicators: Methodology and User Guide*. DOI: [10.1787/9789264043466-en](https://doi.org/10.1787/9789264043466-en). proxy disagreement, 결측, weighting, uncertainty transparency의 방법 참고.
- Campbell, D. T. & Fiske, D. W. (1959). *Convergent and discriminant validation by the multitrait-multimethod matrix*. DOI: [10.1037/h0046016](https://doi.org/10.1037/h0046016). agreement와 construct validity를 target accuracy와 구분하는 근거.
- ISO 19157-1:2023. *Geographic information — Data quality — Part 1: General requirements*. 공간 completeness, logical consistency, positional·temporal quality의 방법 참고.
- Eurostat. *Manual on regional accounts methods*. DOI: [10.2785/33649](https://doi.org/10.2785/33649). 수행지 활동과 사업체 소재지 경제계정의 차이 및 지역귀속 원칙 참고.
- IMF. *Quarterly National Accounts Manual, Chapter 6: Benchmarking and Reconciliation*. DOI: [10.5089/9781475589870.069](https://doi.org/10.5089/9781475589870.069). benchmarking·movement preservation와 outcome evidence의 구분 참고.

위 문헌은 framework의 방법 참고다. 이 memo는 외부 웹에서 새로운 포항 empirical source를 수집하거나 검증하지 않았으며, 나열된 문헌이 어떤 shadow share의 target 적합성을 보증하지 않는다.
