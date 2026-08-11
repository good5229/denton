# Cross-review

검토 쌍은 G `proxy_triangulation_validation_methodologist`와 H `uncertainty_and_sensitivity_analyst`다. G의 V1~V9 증거 배터리와 H의 최대 5개 anchor·민감도 budget을 동일 실행계약으로 맞추고, 현재 source 조건에서 실행 가능한 진단과 `NOT_EXECUTABLE` 항목을 분리했다. target actual을 대신하는 수치나 성능 판정은 만들지 않는다.

## 사실과 추론이 섞인 부분

- G가 BuildingHUB 허가·착공·사용승인 series를 만들 수 있다고 한 것은 event date와 면적 필드가 존재한다는 범위에서 사실이다. 이들 사이의 방향 일치를 독립 cross-proxy convergence로 해석하면 추론이다. 세 series는 같은 row·면적·mapping·revision lineage를 공유하는 한 source family다.
- H의 S1~S4 anchor envelope가 source disagreement를 보여줄 수 있다는 설명은 독립 source가 실제로 gate를 통과할 때만 성립한다. 현재 ledger상 수행지 계약/기성 source가 없으므로 동일 BuildingHUB family의 event-stage spread는 `within_source_method_spread`이고 cross-source uncertainty가 아니다.
- G의 정상 spatial mapping 대 permutation 비교는 코드 경로의 반증 가능성을 확인할 수 있다. 독립 event/geometry/criterion이 없는 상태에서 정상 mapping이 경제적으로 더 타당하다고 판정하는 것은 추론이다.
- H의 bounded grid는 사전 고정된 admissible level 전체를 보존하는 계산 예산이다. grid range가 넓거나 좁다는 사실을 target error 범위 또는 확률적 uncertainty로 해석할 수 없다.
- G의 V2 등급과 H의 evidence confidence는 rubric 기반 evidence metadata다. reviewer agreement나 높은 점수를 실제 결과의 품질 보증으로 확장할 수 없다.
- H가 보호 baseline을 S0 비교축으로 둔 것은 Goal 계약과 일치하지만, baseline과의 작은 차이를 scenario 선택 근거로 삼으면 금지된 간접 tuning이 된다.

## 누락된 공식자료

- V3의 독립 cross-source convergence에는 같은 BuildingHUB 원장과 독립인 수행지 기준 계약·기성·검수·준공 source 및 upstream lineage가 필요하다.
- V4의 업종 discriminant test에는 F41/F42와 비건설 업종을 공식적으로 구분하는 series 또는 연결 가능한 KSIC·원/하도급 분류가 필요하다.
- V5에는 geography·산업·가격기준·reference period·release/revision이 명시된 독립 상위축 series가 필요하다. 동일 API의 구 합과 시 합은 additivity뿐이다.
- V6에는 proxy 결과를 보기 전에 고정할 공식 event registry가 필요하다. event ID, 위치, 발표·착공·준공일, 상태, 예상 방향과 허용 window가 있어야 한다.
- V7의 full spatial falsification에는 event-date에 유효한 남·북구/법정동 경계, official crosswalk, 수행지 geometry, 계약상대자 주소를 서로 다른 role로 보존한 자료가 필요하다.
- V8에는 독립 상위축 movement 또는 독립 event response criterion과 historical release/revision vintage가 필요하다. current snapshot의 과거 event date만으로는 leakage contrast를 판정할 수 없다.
- H의 duration spreading에는 안정적인 project key와 공식 시작·종료·중단·변경기간이 필요하고, missingness bound에는 미귀속 activity mass 또는 공식 상한이 필요하다.
- source-removal과 독립성 평가는 `source_family_id`, 공통 upstream register ID 및 gate 통과 여부가 manifest에 있어야 한다.

## 공간·시점·산업 정의 오류

- G는 placebo lag를 `{-2,-1,0,+1}`로, H는 activity timing sensitivity를 `{0,1,2}`로 쓴다. 이는 같은 parameter가 아니다. manifest에서 `criterion_proxy_offset`과 `event_to_activity_delay`를 별도 열·부호 규약으로 고정하지 않으면 t+1 placebo가 정상 lag scenario로 섞인다.
- H의 S4는 계약금액 또는 기성·검수금액이고 G의 S4는 허가 건수다. 같은 scenario ID에 다른 estimand를 배치하면 preregistration이 깨진다. current source set을 기준으로 Sol이 하나를 고정해야 하며, gate 실패 slot을 다른 후보로 사후 대체할 수 없다.
- 허가, 실제착공, 사용승인은 서로 다른 행정·물리 단계다. 동일 `totArea`를 각 event year에 놓은 series의 차이는 timing/stage sensitivity이며 F41 매출의 독립 측정이 아니다.
- BuildingHUB 건축물량과 F41 사업체 소재지 매출 사이에는 토목, F42, 민간/공공, 원·하도급, 본사·현장, 매출인식 bridge가 빠져 있다. V1·V7·V9 통과로 이 산업·공간 차이가 해소되지 않는다.
- H의 envelope에서 S0는 proxy source 집합의 member가 아니라 보호 baseline 비교축이다. S0를 proxy median·min·max·IQR 계산에 넣으면 서로 다른 estimand를 섞는다.
- 두 구는 하나의 2-part composition이다. 남·북 cell을 두 표본으로 세거나 동일 row/event를 반복 표본으로 쓰면 안 된다. log-ratio smoothing은 진단에만 쓰고 원 share를 바꾸지 않는다.
- current snapshot revision uncertainty와 historical boundary uncertainty는 관측 가능한 scenario spread 바깥의 open structural uncertainty다. t+1이 문제없거나 grid가 안정적이어도 historical vintage가 되지 않는다.

## 실행 불가능한 제안

- 현재 독립 source family가 하나뿐이면 V3의 독립 cross-source convergence, cross-source rank agreement 및 source-removal robustness는 `NOT_EXECUTABLE_INSUFFICIENT_INDEPENDENT_SOURCES`다. 동일 family event 제거는 method-removal 진단으로만 표기한다.
- F42·비건설 공식 control이 없으므로 V4의 industry discriminant PASS는 선언할 수 없다. 법정동 permutation, year shuffle, future series 생성은 독립 criterion이 없으면 `PIPELINE_DIAGNOSTIC_ONLY`다.
- 독립 상위축 source가 없으면 V5는 `INTERNAL_ADDITIVITY_ONLY`; 이를 higher-level evidence로 점수화할 수 없다.
- 사전 공식 event list가 없으면 V6는 `NOT_EXECUTABLE_NO_INDEPENDENT_EVENT_REGISTRY`다. BuildingHUB에서 큰 row를 골라 event를 역생성하면 안 된다.
- historical boundary/geometry와 독립 localization criterion이 없으면 V7은 제한된 deterministic/permutation software 진단만 가능하고 spatial evidence PASS를 줄 수 없다.
- 독립 criterion이 없으면 V8의 t-2~t+1 우열과 `future_dominance_flag`는 판정 불가다. 고정 lag series 생성만으로 placebo를 통과했다고 쓸 수 없다.
- stable project ID·기간이 없으면 top-project 제거의 “project” semantics와 duration spreading은 각각 제한 또는 `NA_REQUIRED_FIELD`다. 관측 PK를 검증 없이 project entity로 승격하지 않는다.
- missing activity mass의 값이나 상한이 없으면 H의 exact endpoint bound를 계산할 수 없다. 50:50·인구·면적·관측평균 대치는 금지다.
- admissible level이 없는 상태에서 local budget 상한이나 global Cartesian 상한까지 빈 조합을 실행해 표의 행 수를 늘리는 것은 evidence가 아니다. unavailable level은 `NA`로 보존하고 실제 실행 configuration 수와 이론 상한을 구분해야 한다.

## 과대주장 가능성

- 같은 BuildingHUB family의 세 event가 서로 비슷하다는 사실을 “복수 독립 proxy 수렴”으로 부르는 source inflation 위험이 있다.
- scenario median, IQR, min/max 또는 global range를 권고 share, 신뢰구간, 예측구간, empirical coverage로 부르는 위험이 있다.
- V1 수집 completeness, V7 permutation 구조, V9 synthetic recovery 또는 합계 1을 target 적합성 증거로 바꾸어 말할 위험이 있다.
- 9,999 permutation과 큰 global grid가 작은 source-family 수나 누락된 criterion을 보상하는 것처럼 보일 위험이 있다. 반복 계산은 독립 evidence 수를 늘리지 않는다.
- local/global sensitivity 중 폭이 작은 configuration을 선택하거나 대형사업 제거 후 안정된 결과를 채택하면 hidden model search가 된다.
- S4 gate 실패 뒤 허가 건수·계약·기성 중 결과가 좋아 보이는 후보로 교체하면 scenario budget은 지켰더라도 post-hoc selection이다.
- evidence score의 sensitivity 항목을 작은 폭에 맞춰 사후 부여하거나 hard veto를 총점으로 상쇄할 위험이 있다.
- `NOT_EXECUTABLE`을 0 또는 PASS로 코딩하면 source 부재와 양호한 결과가 구분되지 않는다.
- t+1 placebo가 치명적 신호를 보이지 않는다는 이유로 current snapshot을 historical as-of로 승격할 위험이 있다.

## 수정된 권고안

1. Sol은 route lock과 동시에 named slot을 최대 5개로 hash-lock한다. Route A를 승인한다면 S0는 baseline comparison only, S1 허가연면적, S2 실제착공연면적, S3 사용승인연면적으로 고정하고, S4는 `permit-count`와 `worksite contract/performance` 중 하나만 선택한다. 현재 ledger에서 후자가 spatial gate를 통과하지 못하면 S4를 `NA_GATE_FAILED`로 남기며 교체하지 않는다.
2. scenario와 diagnostic configuration을 분리한다. S0~S4만 scenario이고 attribution·lag/window·large-project·missingness·source-removal 조합은 adoption 후보가 아닌 sensitivity row다. 실제 실행 budget, 이론 상한, unavailable level을 manifest에 각각 기록한다.
3. V1은 수집·필드·날짜 completeness까지만 실행하고 현실세계 coverage·revision trace·historical spatial coverage는 `NOT_ESTIMABLE`로 분리한다. V2는 source 결과를 보지 않은 rubric 근거문과 construct veto를 기록한다.
4. V3은 동일 BuildingHUB family에서 `WITHIN_SOURCE_METHOD_DIAGNOSTIC`만 허용한다. 독립 source count가 충족되기 전에는 cross-source convergence, proxy IQR 및 leave-one-source-out robustness를 evidence로 점수화하지 않는다.
5. V4~V8은 항목별 prerequisite matrix를 먼저 출력한다. 현재 prerequisite가 없는 검사는 명시적 `NOT_EXECUTABLE_*`, 코드 경로만 시험할 수 있는 것은 `PIPELINE_DIAGNOSTIC_ONLY`, 동일 source 재집계는 `INTERNAL_ADDITIVITY_ONLY`로 둔다. 미실행 항목을 대체 test로 메우지 않는다.
6. V9는 고정 seed와 production 함수와 독립된 hand-calculated fixture로 반드시 실행한다. composition closure, zero denominator, cancellation/revision fixture, lag bin, 미귀속·다중귀속, large-item 처리, source removal, deterministic permutation을 exact assertion으로 검증하되 포항 empirical evidence로 점수화하지 않는다.
7. 시점 parameter를 `event_to_activity_delay={0,1,2}`, `window={1,3}`, `criterion_proxy_offset={-2,-1,0,+1}`로 분리한다. t+1은 placebo 전용이며 anchor 또는 “best lag” 선택에 쓰지 않는다.
8. 동일 family anchor만 남으면 envelope 명칭을 `within_source_method_range`로 제한하고 source-family count와 common-year denominator를 함께 적는다. revision/vintage, 산업범위, 사업체 소재지 bridge는 `OPEN_STRUCTURAL_UNCERTAINTY_NOT_IN_ENVELOPE`로 별도 유지한다.
9. 모든 실패·NA와 source family를 보존하고, 결과가 불리하거나 폭이 넓다는 이유로 source·lag·cap·event를 제거하지 않는다. 어떤 진단도 baseline/final cube 변경, 새 weight 선택 또는 정확도 주장에 사용하지 않는다.
