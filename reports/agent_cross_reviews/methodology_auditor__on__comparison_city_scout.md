# 판정

**`blocked_by_missing_evidence`에 동의하되, 제안된 수원→고양→용인 역할배정은 현재 상태로는 승인하지 않는다.** 상대 메모가 “동일 정의 actual을 가진 비교도시는 아직 0개”라고 판정한 부분은 타당하다. 그러나 `comparison_city_feasibility.csv`의 점수와 provisional role은 미검증 항목에 높은 값을 부여했고, 무엇보다 Phase279의 2구 binary-share 모형을 3·4구 도시에 그대로 비교할 수 없다는 구현 제약을 누락했다.

따라서 현 단계에서 허용되는 작업은 KOSIS 2015과 BuildingHUB의 **데이터 가용성 감사**뿐이다. 독립검증 모델링, 후보 선택, provisional holdout 개봉은 금지한다. 아래 수정요구가 충족되지 않으면 비교도시 F41 경로는 `FAIL`로 확정하고 Goal 규칙에 따라 F37 fallback으로 전환해야 한다.

# 근거 없이 가정한 부분

1. **점수가 재현되지 않는다.** 점수 규칙은 actual 35, KSIC 15, 건축 coverage 15, 수행지 10, 경계 10, 접근성 10, 하위지역 5라고 설명하지만 CSV에는 요소별 숫자점수가 없고 총점만 있다. 수원·고양·용인은 `actual_year_count=0`, KSIC `unknown`, 건축 coverage `not audited`, 수행지 귀속률 `unknown`인데도 53·50·48점을 받았다. unknown을 부분점수로 인정했다면 그 규칙과 근거가 없다.
2. **경계안정성 “high”가 미입증이다.** 수원·고양·용인 행은 공식 일반구/동 경계 crosswalk를 제시하지 않으면서 high로 평가한다. “현재 구 체계가 오래됐다”는 사실은 2014 건축 주소를 2015 outcome 경계로 정확히 재귀속할 수 있다는 증거가 아니다.
3. **전국 표준데이터 존재를 도시별 coverage로 대체했다.** `nationwide standard source exists`는 해당 도시·2014년의 허가키, 연면적, 주소, 취소·변경 이력이 완전하다는 증거가 아니다. building coverage와 location quality는 실제 감사 전 0 또는 unknown으로 점수화해야 한다.
4. **접근성을 과대평가했다.** 수원 e-book, 고양 페이지, 용인 KOSIS tree가 열린다는 사실은 구×F41 매출표가 기계 접근 가능하다는 뜻이 아니다. exact outcome이 없는 현재 접근성 점수는 자료목록 접근성과 분석용 actual 접근성을 분리해야 한다.

필수 수정: feasibility CSV에 7개 요소별 `*_score`, 근거 문서/파일, 확인시각, reviewer, unknown 처리규칙을 추가하고 unknown은 0점으로 재산정한다. gate 통과 전에는 city-name role 대신 `eligible_rank_pending`만 허용한다.

# 실제 접근 불가 또는 미확인 자료

- 모든 비교도시의 `actual_year_count`가 0이다. `DT_1KI1510_10`의 일반구 코드, F41 `T30` 셀, 단위, 비밀보호 상태는 아직 열지 않아 미확인이다. 따라서 “가능성이 생긴다” 이상을 주장할 수 없다.
- KOSIS의 “schema-only 쿼리”가 실제로 값 없이 일반구×F41 셀 존재와 `x` masking을 반환할 수 있다는 구현 근거가 없다. 일반 API 응답이 값과 suppression flag를 함께 반환한다면 scout와 실험자가 outcome을 보지 않도록 별도 data-custodian 단계가 필요하다.
- 2015 outcome을 쓸 경우 후보 입력은 원칙상 2014 허가자료다. 후보도시별 2014 BuildingHUB coverage와 historical snapshot/vintage가 확인되지 않았다. 현재 snapshot의 과거 event date만 있으면 revision leakage를 제거할 수 없다.
- 포항 2024 사업체조사와 2015 경제총조사의 사업장/기업체 단위, 본사·사업장 매출귀속, 조사대상, 비밀보호, KSIC 적용차수 동등성이 확인되지 않았다.

필수 수정: 접근 가능성을 `verified_file`, `verified_api`, `metadata_only`, `blocked`로 분리하고, raw response를 한 번에 세 도시 모두 내려받아 hash한 뒤 holdout 값은 preregistration 전 분석 테이블로 노출하지 않는 절차를 제시해야 한다.

# Holdout 오염 위험

상대 메모는 outcome-blind 역할배정 원칙을 올바르게 제시했지만 다음 세 오염경로가 남는다.

1. **도시 교체 누수:** 고양의 exact cell이나 masking을 확인한 뒤 용인으로 바꾸면, 성능값을 보지 않았더라도 outcome observability에 따른 선택이 된다. 이는 소규모·희소 F41을 배제하는 표본선택 편향을 만든다. primary/backup 전환은 다운로드 실패, 정의 mismatch, 필수 구 누락 같은 사전 정의된 source failure만 허용하고 mask가 sector size와 연관됨을 한계로 보고해야 한다.
2. **추가 discovery 누수:** 추천 행동 3은 수원 actual에서 “후보 하나를 선택”하라고 한다. Phase285에서 이미 포항 2024를 이용해 `t-1 허가연면적`을 발견했다. 수원에서 다시 허가/착공/승인·건수/연면적·window를 고르면 두 번째 source screen이다. 확인 목적이라면 후보를 지금 하나로 동결하고 수원도 holdout으로 써야 한다. 수원을 재선택용 discovery로 쓰면 고양 한 도시만 남으므로 최종 판정 상한은 제한후보다.
3. **raw outcome 조기노출:** KOSIS 셀 존재를 검사하는 사람이 수치까지 보게 되면 role hash가 먼저 있어도 실험규칙 수정 가능성이 남는다. outcome 파일을 내려받는 역할과 후보/도시 선정 역할을 분리하거나, 스크립트가 값은 봉인하고 schema·mask count·hash만 반환해야 한다.

필수 수정: `P1=t-1 permit floor-area share`를 확인후보 한 개로 동결하고, 후보 변경이 필요하면 수원은 discovery로 명시적으로 소진하며 고양 결과만으로는 제한후보를 넘지 못한다고 preregistration에 적는다.

# 경제적 인과가 약한 proxy

메모는 share 변환이 토목 누락, 원·하도급, 대형공사, 본사/현장 귀속을 제거하지 못한다고 올바르게 지적했다. 그러나 계속 조건은 이 약한 연결을 veto할 구체적 검사를 요구하지 않는다.

- 건축허가 연면적은 건축공사 활동 proxy이지 토목을 포함한 KSIC 41 전체 매출 actual이 아니다.
- 2014 허가가 2015 매출로 이어진다는 lag는 공사기간·착공취소·대형 프로젝트에 따라 달라진다.
- 구별 permit share가 공사 수행지 기준이어도 사업체조사 매출이 사업장 소재지 기준이면 같은 공간개념이 아니다.

필수 수정: construction reviewer가 허용한 window와 범위를 그대로 사용하고, 2015 F41 중 토목 비중을 분리하지 못하면 “F41 전체 직접지표” 주장을 금지한다. 상위 1·5개 사업 집중도, leave-one-largest-project-out, 취소·변경 처리, 수행지 귀속률을 actual 개봉 전 gate로 둬야 한다.

# 구현 불가능 또는 불명확한 설계

가장 큰 누락은 **2구 Phase279와 3·4구 비교도시의 차원 불일치**다.

- Phase279 입력은 포항 남구 share 한 행/산업이며 북구는 `1-south`로 결정되는 binary composition이다. `predict()`는 scalar logit을 반환한다.
- 수원은 4구, 고양·용인은 3구다. 이들 각 구를 독립 binary share로 예측하면 합이 1이 되지 않고, 4/3구 MAE는 포항 2구 MAE 8.8019%p와 같은 metric/population이 아니다.
- “share가 도시수준 차이를 제거한다”는 설명만으로 이 차원을 해결할 수 없다.

허용 가능한 수정은 둘 중 하나다.

1. 정확히 2개 일반구인 도시만 다시 outcome-blind로 탐색한다.
2. 각 비교도시를 사전에 2개 super-region으로 고정 집계한다. 집계는 outcome·허가면적이 아니라 공식 권역 또는 지리규칙으로 정하고, discovery/holdout 모두 동일 규칙을 쓴다.

다항 compositional/softmax baseline을 새로 만들 수도 있지만 이는 Phase279 기준선 재현이 아니라 별도 모델개발이므로 이번 bounded validation 안에서 8.8019%p와 직접 비교하면 안 된다.

또한 한 해(2015)의 도시 간 검증은 동일 연도 충격과 조사설계에 묶여 있다. 수원 discovery/고양 holdout 하나만으로 bootstrap이나 일반화 주장을 할 수 없으며 셀별 exact error와 제한후보 판정만 가능하다.

# 누락된 negative control

F42 전문직별 공사업 negative control이 실험계획과 feasibility gate에서 빠졌다. Goal은 F41 후보를 F42에 자동 적용하지 않고 과잉확장을 확인하도록 요구한다.

필수 수정:

- KOSIS source gate에서 각 도시의 F42 매출 cell과 동일 분모 보존 가능성도 함께 확인한다.
- F42가 masked/누락이면 negative control 부재를 명시하고 채택 상한을 제한후보로 둔다.
- 후보를 F42 운영모형으로 대체하지 말고, 동일 건축 proxy를 진단적으로 적용했을 때 Phase279 또는 고정 baseline 대비 악화하는지 보고한다.
- 추가로 current-building snapshot이 단순 도시규모를 반영하는지 확인하기 위해 사전 지정한 비건설 placebo 업종을 둘 수 있지만, 이는 F42를 대체하지 않는다.

# 필수 수정요구와 재판정 조건

다음이 모두 충족되기 전 F41 비교도시 validation을 시작하지 않는다.

1. 수원·고양·용인의 모든 일반구에 대해 2015 F41 및 F42 actual cell, 단위, suppression과 분모 보존을 공식 원자료로 확인한다.
2. 포항 2024와 2015 경제총조사의 outcome 정의·사업장 귀속·KSIC crosswalk를 문서화하고 `exact/partial/mismatch`를 확정한다. partial이면 결과 상한은 제한후보다.
3. Phase279 binary-share와 비교 가능한 정확히 2구 도시를 쓰거나, outcome-blind 2-super-region 규칙을 preregistration에 고정한다.
4. 2014 건축자료의 도시별 coverage, retrieval vintage, 고유키, 주소 귀속, 취소·변경·중복, 대형사업 집중도를 actual 개봉 전에 감사한다.
5. 후보는 P1 한 개로 동결하고, 도시 role·backup 전환조건·metric·기각 gate를 raw actual 접근 전에 hash한다.
6. F42 negative control을 동일 source/mapping으로 실행 가능하게 한다.
7. feasibility 점수를 검증된 증거만으로 재산정하고 요소별 점수를 CSV에 남긴다.

이 중 1~4가 실패하면 comparison-city lane은 `FAIL`이며 F37로 전환한다. 하나의 independent holdout만 남거나 outcome 정의가 partial이면 좋은 수치가 나와도 `limited_candidate`가 상한이다.

# 상대 메모에서 유지할 부분

- 포항 2024를 discovery로 잠그고 재사용하지 않는 원칙.
- 현재 동일 정의 비교도시 actual은 0개라는 판정.
- 창원 KoDATA를 official equivalent actual로 인정하지 않은 판단.
- actual 값을 보고 도시를 교체하지 않는 규칙.
- share 변환이 도시 구조 차이를 충분히 제거하지 못한다는 한계.
- holdout 하나면 제한후보가 상한이라는 판정.

이 항목들은 council preregistration에 유지해도 된다. 다만 provisional 도시명·점수·역할은 위 수정 전 확정사실로 사용하면 안 된다.
