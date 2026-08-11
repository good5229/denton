# 검토 대상

- 고정 pair: G(`nested_validation_statistician`) → E(`temporal_operator_methodologist`)
- 대상 문서: `reports/phase290_agent_memos/E_temporal_vintage.md`
- 대조 기준: `reports/phase290_agent_memos/C_F_G_spatial_construct_validation.md`
- 범위: actual·성능값을 열거나 계산하지 않고, 시간축 operator 실험의 nested validation, vintage, alias, 의존성, bootstrap, negative control, promotion gate만 검토한다.

## 동의하는 점

1. **latest-vintage structural과 pseudo-real-time의 분리**는 필수이며 E의 구분은 타당하다. 현재 최신 개정 단일 vintage 자료는 Mode S의 retrospective structural 개발 증거일 뿐, 당시 이용 가능 정보만 사용한 Mode P 증거가 아니다.
2. Phase20의 T1/T2/T3/T5/T6가 동일 `estimated_gva`를 복제하는 alias라는 지적과, 진짜 Chow–Lin/Fernández/Litterman 구현·단위시험 전 후보 지위를 `BLOCKED`로 두어야 한다는 결론에 동의한다.
3. 동일 공식 분기 GRDP workbook의 지역·산업 slice는 서로 다른 관측 단위일 수 있어도 **서로 독립인 panel family가 아니다**. 따라서 leave-province/activity는 의존성 stress test이지 독립 panel-family replication이 아니다.
4. outer는 forward-year block, inner는 각 outer-train 안의 forward-origin이어야 하고, scaler·결측치·변수선택·hyperparameter·fallback·reconciliation 선택이 모두 inner 안에 중첩되어야 한다.
5. 연쇄가격 실질계열의 산업 합계 비가산성, raw operator와 reconciliation 이후 결과의 분리, 연간 제약 잔차의 별도 보고가 필요하다는 점에 동의한다.
6. T3 Fernández를 구현 전 단일 사전선택으로 잠그는 것은 outcome을 본 뒤 drift specification을 고르는 자유도를 줄이는 합리적인 제한이다.

## 핵심 반박 및 누락

### 1. outer/inner block의 “개수”보다 fold feasibility가 먼저다

`outer block ≥3`을 단순히 서로 다른 연도 세 개로 해석하면 안 된다. 각 outer origin에는 사전고정된 최소 outer-train 길이와 inner forward-origin 수가 있어야 한다. 예를 들어 inner origin을 최소 2개 요구한다면, 이를 충족하지 못하는 최초 outer fold에서 adaptive 후보를 평가할 수 없다. 이 fold를 결과를 본 뒤 삭제하거나, 후보별로 서로 다른 fold 집합을 사용하면 비교가 편향된다.

- 실행 전에 연도별 `outer_train`, `outer_test`, 가능한 `inner_train/validation`, 제외 사유를 담은 fold-feasibility 표를 동결해야 한다.
- tuning이 필요한 모든 후보는 동일한 공통 eligible fold universe에서 비교해야 한다.
- 고정 T0만 더 이른 fold에서 계산할 수 있다면 그 결과는 baseline-only 진단 receipt로 분리하고 후보 간 승패·promotion 분모에는 넣지 않는다.
- leave-province/activity/panel 결과를 부족한 forward outer block의 대체물로 세어서는 안 된다.

KEPCO 2021–2024처럼 최초 outer-train이 사실상 1년뿐인 짧은 패널은 3개 outer test year가 겉으로 생기더라도 안정적인 nested selection을 지지하지 않는다. E의 `고정 baseline 진단만 가능` 결론을 명시적 fold-feasibility gate로 승격해야 한다.

### 2. latest-vintage structural mode는 시간순서만으로 실시간 검증이 되지 않는다

Mode S에서 `train year < test year`를 지켜도 모든 연도의 target과 feature가 최신 개정치라면 이는 최신 정보 집합을 과거 시간축에 투영한 구조 실험이다. target revision과 feature revision이 동일 workbook·작성 체계에서 상관될 수 있으므로 다음을 분리해야 한다.

- `target_vintage_id`, `feature_vintage_id`, `available_from`, physical source hash를 서로 다른 필드로 기록한다.
- `latest-revised`를 fold마다 명시하고 pseudo-real-time, clean confirmation, 외부전이로 해석하지 않는다.
- cutoff 당시 snapshot이 없는 자료는 Mode P 후보선택·5% claim에 사용할 수 없다.
- 공식 자료라는 이유만으로 최신 개정 단일 workbook 실험을 cross-panel GO로 승격할 수 없다.

### 3. shared-workbook dependence 때문에 panel-family evidence는 1개다

17개 시도 × 산업 × 연도 행 수는 유효 표본 수나 panel-family 수와 같지 않다. 공통 workbook, 공통 revision shock, 공통 작성 방법이 상위 의존 단위다. 그러므로:

- physical source/workbook을 최상위 cluster ID로 고정한다.
- 동일 workbook 안의 province/activity는 parent-block/downside 분석 단위로 사용할 수 있지만 독립 family win으로 세지 않는다.
- panel-family bootstrap은 family가 하나뿐이면 식별되지 않는다. 이때 가능한 것은 동일 family 안의 paired year/parent-block bootstrap과 exact fold wins뿐이며, 결과 표지는 `within-family retrospective development`로 제한한다.
- 한 workbook의 slice를 둘 이상 family로 재명명하거나 province 수를 family replication처럼 사용하는 것은 금지한다.

### 4. alias는 구현명뿐 아니라 예측 결과 기준으로 제거해야 한다

E의 identity hash 제안은 필요하지만 충분하지 않다. 서로 다른 구현 경로도 fallback이나 영(0) hyperparameter 때문에 fold별로 같은 예측을 만들 수 있다.

- canonical key 순서와 고정 float 정규화를 사용한 raw prediction hash를 만든다.
- hash 일치뿐 아니라 사전고정 tolerance의 `allclose`를 보조 alias 판정으로 사용한다.
- alias는 inner selection, metric, candidate/fit budget, outer/family win을 계산하기 **전에** 하나로 합친다.
- `alpha=0`인 T4가 T0와 같다면 독립 후보가 아니다.
- raw는 다른데 reconciliation 후 hash만 같다면 이는 `reconciliation collapse`이며 별도 operator 승리로 세지 않는다.
- 후보별·fold별 alias rate와 fallback 경로를 receipt에 남긴다.

진짜 T1/T2/T3 구현은 이름이나 class 분리만으로 통과하지 않는다. synthetic recovery, 연간제약 보존, 경계조건, 결측·상수 indicator, solver failure와 fallback을 검증하는 unit test와 코드 hash가 필요하다.

### 5. 후보 budget과 blocked 후보 처리 규칙이 더 엄격해야 한다

T0–T5는 축당 최대 6개와 맞지만, 구현·시험 hash가 잠기지 않은 후보는 실행 registry에서 `BLOCKED`로 유지해야 한다. 결과를 본 뒤 blocked 후보를 빼고 새 후보를 보충하면 후보 budget을 우회한다.

- 실제 실행 후보, blocked 후보, alias merge 대표, hyperparameter grid, 최대 fit 수를 outer/inner별로 사전고정한다.
- blocked/실패 후보는 동일 round에서 대체하지 않는다.
- 구현 완료 후 후보를 여는 행위는 새로운 preregistration round이며 기존 outer 결과에 소급 적용하지 않는다.
- early stopping과 solver fallback도 fit budget 및 model identity에 포함한다.

### 6. E의 promotion 문구에는 전체 co-gate가 빠져 있다

`worst block ≤2%p`, raw nondegradation, shuffle/+1 placebo만으로는 승격할 수 없다. 아래 gate를 **모두** 동일 preregistration에 명시해야 한다.

1. pooled WMAPE와 macro parent-block WMAPE를 primary co-gate로 사용한다.
2. pooled 상대 개선 ≥1%.
3. macro는 비열화 또는 사전정의된 ≥0.5% 개선 기준을 충족한다.
4. outer fold의 엄격한 과반에서 승리한다. 짝수일 때 정확히 1/2은 과반이 아니다.
5. panel family의 엄격한 과반에서 승리한다. family가 한 개뿐인 공식 GRDP workbook 실험은 cross-panel transfer 승격을 충족할 수 없다.
6. 최악 parent block 열화 ≤2%p.
7. 새 `>20%` 고오차 cell 수가 사전설정 허용치를 넘지 않는다.
8. small-cell과 large-cell downside를 각각 통과한다. small-cell threshold는 outer-train에서만 정하거나 전역 사전고정한다.
9. raw operator가 비열화한다. post-reconciliation만 좋아진 후보는 operator 개선으로 승격하지 않는다.
10. 올바른 cluster 단위의 paired bootstrap에서 `P(improvement) ≥ 0.80`.
11. 모든 veto와 negative-control gate를 통과한다.

`5%`는 성능 목표가 아니라 제한적인 upper analog일 뿐이다. 이를 언급하려면 eligible forward outer block이 최소 5개이고 pooled+macro·downside·bootstrap·negative-control gate를 모두 통과해야 한다. 단일 latest-revised workbook만으로는 panel-family 과반이나 transfer grade를 만들 수 없으므로, 충족하더라도 `within-family retrospective upper analog` 이상으로 해석해서는 안 된다.

### 7. bootstrap의 상위 cluster와 해석을 고정해야 한다

분기 행을 독립 bootstrap하는 것은 금지한다는 E의 방향은 옳다. 다만 실제 계층은 `physical source/panel family → parent block/year block`이어야 한다.

- family가 둘 이상이면 family를 먼저 resample하고 그 안에서 parent/year block을 paired resample한다.
- family가 하나면 panel-level confidence를 주장할 수 없다. 동일 family 내부 block bootstrap과 exact outer-fold 승패만 제시한다.
- `P ≥ 0.80`은 prior-exposed development promotion heuristic이지 확인적 p-value가 아니다.
- candidate 다중비교를 outer 결과로 다시 최적화하면 안 된다. 선택 primary와 tie-break는 inner에서 동결하고 outer는 한 번만 연다.

### 8. negative control 세트가 불완전하다

E가 언급한 target shuffle과 `t+1`/latest leakage placebo 외에 최소 다음을 같은 nested engine과 동일 fit budget으로 실행해야 한다.

- temporal-order 또는 season-order permutation,
- industry-label permutation,
- irrelevant-industry indicator,
- baseline reconstruction check,
- noise-feature injection,
- feature-family removal,
- 미래 정보 feature의 명시적 placebo.

negative control은 후보 pool에 들어가거나 승격 후보가 될 수 없다. target shuffle/noise가 정상 후보와 구별되지 않거나 baseline reconstruction이 보고 개선을 설명하면 reject한다. 미래정보 placebo가 강한 것은 예상 가능한 leakage 진단일 뿐, 유효 후보의 증거가 아니다.

### 9. KEPCO를 GVA의 두 번째 transfer family로 세면 construct가 바뀐다

전력사용량 outcome은 GVA temporal disaggregation과 동일 estimand가 아니다. KEPCO 패널은 cross-estimand/C2 진단으로만 사용할 수 있으며, 공식 GRDP와 합쳐 `두 panel family에서 이긴 GVA operator`라고 주장할 수 없다. 특히 전력 outcome을 설명하면서 동일 전력 series를 predictor로 사용하면 identity leakage이므로 해당 구성은 무효다.

cross-panel transfer에서 target family의 actual로부터 산출한 random effect, scaler, level/intercept를 가져와서는 안 된다. 이식 가능한 것은 사전고정된 shrinkage 강도, feature ranking, operator 구조 같은 규칙이며 target-family level adaptation은 별도 adaptation claim으로 분리해야 한다.

## 실행 전 필수 수정

성능 실행 전에 Sol/lock과 manifest에 다음을 동결해야 한다.

1. outer/inner fold-feasibility 표와 최소 train/inner-origin 조건.
2. panel-family ID, physical source/workbook ID, parent-block ID의 계층 계약.
3. Mode S/Mode P별 target·feature vintage ID, hash, availability cutoff.
4. 최대 6개 후보 registry, `READY/BLOCKED` 상태, hyperparameter/fit budget, 실패·대체 금지 규칙.
5. raw prediction canonical hash, `allclose` tolerance, alias 대표와 reconciliation-collapse 처리.
6. fold-local preprocessing·selection·fallback·reconciliation의 nesting 계약.
7. pooled/macro, outer/family majority, downside, small/large-cell, raw, bootstrap, negative-control의 전체 promotion/veto gate.
8. physical source를 최상위로 하는 paired hierarchical bootstrap과 family=1일 때의 제한 표지.
9. negative control 목록, 예상 방향, 실패 시 중단 규칙.
10. `latest-vintage structural`, `within-family retrospective`, `cross-estimand diagnostic`, `pseudo-real-time` claim label의 상호배타적 정의.

## Falsification 및 중단 기준

- 동일 raw prediction인데 서로 다른 후보 승리로 계상되면 즉시 중단한다.
- outer eligible fold 또는 metric/gate가 결과 확인 뒤 바뀌면 해당 round를 무효화한다.
- inner tuning 정보가 outer test year, 최신 revision metadata, target-family actual에서 유입되면 중단한다.
- 단일 workbook slice가 여러 panel family로 집계되면 transfer·bootstrap 결론을 철회한다.
- target shuffle, temporal/industry permutation, noise feature가 정상 후보와 구별되지 않으면 leakage/파이프라인 오류를 조사할 때까지 중단한다.
- raw가 악화하고 reconciliation 후에만 좋아지면 operator promotion을 거부한다.
- panel-family 과반, macro, downside 또는 bootstrap gate 중 하나라도 실패하면 5% 및 cross-panel 승격을 금지한다.
- 연간 합계/제약 잔차, 비유한값, 예측 key 보존 중 하나라도 실패하면 metric을 열지 않는다.

## 판정

**LIMITED GO — preregistration·구현·단위시험 수정에만 한정. 성능/model 실행은 NO-GO.**

E 메모의 vintage 분리, alias 폭로, forward nesting 방향은 타당하다. 그러나 현재 서술만으로는 짧은 패널의 fold feasibility, 단일 shared workbook의 유효 family 수, full promotion co-gate, 계층 bootstrap, negative-control 세트가 충분히 잠기지 않았다. 위 수정이 lock/manifest에 반영되고 candidate/alias/fit budget이 hash로 고정되기 전에는 actual 파싱이나 성능 평가를 시작해서는 안 된다. 진짜 temporal operator 구현과 synthetic unit test는 결과를 열지 않는 범위에서 진행할 수 있으나, 구현 완료 후보를 기존 round에 소급 투입해서는 안 된다.

이 교차검토에서는 Phase290 actual·성능을 계산하지 않았고 코드·data를 수정하지 않았다.
