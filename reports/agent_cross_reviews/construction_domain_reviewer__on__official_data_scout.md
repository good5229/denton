# 교차검토 결론

official_data_scout는 `actual`과 `proxy`, 공사 대지위치와 업체·시설 소재지, current snapshot과 historical vintage를 대체로 정확히 구분했다. 특히 포항 2020~2023 남·북구×F41 매출 actual을 “미존재”가 아니라 “현재 공개·로컬 증거에서 미확인”으로 판정한 점, BuildingHUB를 current snapshot으로 명시한 점, F37 처리량을 매출 actual로 부르지 않은 점은 유지해야 한다.

그러나 Goal 5.2의 반박 기준과 Checkpoint 8.4를 엄격히 적용하면, 이 메모와 source registry는 **F41 데이터 가용성 PASS를 증명하지 못한다. 현재 판정은 FAIL에 가깝고, 최대 `LIMITED/availability_pending`이다.** 이유는 다음과 같다.

1. 독립 포항 actual은 2024 한 해뿐이고 이미 discovery에 사용됐다.
2. 비교도시는 공식 게시목록과 표 제목만 확인됐으며 원파일·F41 셀·결측·2권역 산출 가능성이 검증되지 않았다.
3. BuildingHUB에 historical as-of vintage가 없다. Goal 8.3은 현재 snapshot을 과거 vintage로 보는 것을 독립검증으로 인정하지 않고, 8.4는 과거 vintage가 전혀 없으면 FAIL로 규정한다.
4. BuildingHUB는 KSIC 41 전체가 아니라 주로 411 건물건설 관련 activity proxy다. 412 토목건설과 공사금액·기성액은 빠진다.
5. Phase279 outcome은 사업체 소재지 매출이고 BuildingHUB 입력은 공사 수행지 activity다. 둘의 공간 estimand가 다르다.
6. 연면적 신호의 대형공사 집중도와 이상치가 source registry에 빠져 있어, “귀속 가능”만으로 사용 가능성을 판단할 수 없다.

따라서 council은 F41 모델링을 시작하기 전에 아래 보완요건을 모두 해결해야 한다. historical vintage가 끝내 확보되지 않으면, retrospective 진단은 가능하더라도 이번 Goal의 독립 holdout으로 세지 말고 F37 전환 조건을 검토해야 한다.

# 동의하는 판단

- `pohang_business_2024_gu_middle_sales`를 2024 한 해의 공식 매출 actual로, 2023 사업체수·종사자수를 매출 proxy로 구분한 것은 타당하다.
- 2020~2022 남·북구×중분류 매출을 `required_sales_actual_not_found`가 아니라 `not_found_in_audited_public_and_local_sources`로 기록한 것은 증거수준에 맞다.
- KOSIS 2020 경제총조사의 표 존재와 포항 비자치구 분리키·F41 비결측 여부를 분리한 것은 타당하다.
- MDIS를 즉시 사용 가능한 공개 target으로 보지 않고 신청·심사·반출 제한 자료로 분류한 것은 타당하다.
- BuildingHUB와 포항시 사용승인 시공정보를 `construction_activity_proxy`로 두고, current snapshot과 사용승인 완료건 편향을 명시한 것은 타당하다.
- F37 시설 소재지와 서비스권역, 처리량과 매출을 구분한 것은 올바른 공간·경제 개념이다.

# 근거 없이 앞서간 부분

## “동일 정의 비교도시 후보가 존재한다”는 표현

경주·아산·춘천·강릉의 공식 페이지와 표 10 제목을 확인한 것은 **catalog availability** 증거일 뿐, 동일 정의의 F41 holdout actual이 존재한다는 증거는 아직 아니다. registry 자체도 모두 `verified_catalog_file_not_downloaded`이고 다음이 미확인이다.

- F41 매출 셀이 실제 수치인지, 비밀보호·공란인지
- 읍면동별 F41 매출이 제공되는지, 시 전체 합계만 제공되는지
- KSIC 차수와 조사모집단이 포항 2024와 같은지
- 행정경계·읍면동 개편을 거친 2권역 합산이 가능한지
- 건축HUB 수행지 coverage와 같은 기준연도인지

따라서 본문 3번의 “동일 표 정의의 비교도시 후보는 존재”는 `동일하거나 유사한 제목의 공식 표를 공개하는 후보 페이지가 존재`로 낮춰 써야 한다. 실제 접근 가능성과 실험 적합성은 원파일·schema·셀 검증 뒤에만 확정할 수 있다.

## “사업 수행지 기준 남·북구 집계가 가능하다”는 표현

포항시 구 단위에서는 API 요청 시군구코드 47111/47113으로 1차 집계가 가능하다는 판단은 대체로 맞다. 다만 로컬 Phase52의 `legal_dong_name`과 `bjdong_cd`는 이벤트가 반환한 대지위치를 재검증한 필드가 아니라 요청 universe에서 부여한 값이다. 다음을 확인하지 않은 상태에서는 **공사 수행지 귀속이 검증됐다**고 말할 수 없다.

- 기본개요 PK를 대지위치 API와 재결합했을 때 시군구·법정동이 일치하는지
- 변경허가·말소·취소·분할·합병 PK가 중복 활동으로 남는지
- 구 경계에 걸친 사업과 다수 대지 프로젝트를 어떻게 배분하는지
- 대형공사 레코드의 `totArea`가 프로젝트 연면적, 변경 후 누계, 단지 전체면적 중 무엇인지

따라서 `구 코드 기반 1차 귀속 가능; 대지위치·변경이력 검증 pending`이 정확한 상태다.

# 실제 접근 불가능하거나 아직 미검증인 자료

- 포항 2020~2023 남·북구×F41 매출 actual: 현재 미확인이다. 정보공개청구나 별도 보존표가 없으면 시간 holdout 경로는 불가능하다.
- KOSIS 2020 경제총조사: 포항 남·북구가 독립 region key인지, F41 매출이 공개되는지 확인되지 않았다. 포항시 전체만 있으면 Goal 8.2 outcome을 만들 수 없다.
- MDIS: 신청 가능성이 있다는 사실은 이번 bounded experiment 안에서 접근 가능하다는 뜻이 아니다. 승인·반출 완료 전에는 data availability를 올려 잡으면 안 된다.
- 비교도시 4곳: 원파일을 받지 않았으므로 F41 셀과 읍면동 grain은 미검증이다. “즉시 사용할 holdout”은 아니다.
- historical BuildingHUB vintage: 현재 확인된 것은 2026년 조회 current snapshot뿐이다. 과거 이벤트 날짜가 있다는 사실은 당시 관측가능 자료가 보존됐다는 뜻이 아니다.

# 경제적 인과와 F41/F42 범위 반박

## 가장 직접적인 F41 변수 누락

F41 지역 경제활동에 가장 직접적인 변수는 **공사 수행지 기준 당해연도 기성액**이다. 통계청도 기성액을 실제 시공실적의 금액평가로 정의한다. 건축허가·착공·사용승인 연면적은 모두 보조 proxy이며, 매출·GVA에 대한 직접 actual이 아니다.

BuildingHUB만 사용한다면 단일 날짜의 연면적보다 착공부터 사용승인까지 공사기간에 활동을 분산한 `active-construction stock`이 경제개념상 더 가깝다. 다만 Phase285에서 2024 outcome을 보고 t-1 허가가 발견됐으므로, 독립 confirmation에서는 후보를 추가 탐색하지 말고 discovery 후보를 동결해야 한다.

## 건축과 토목의 미분리

KSIC 41은 411 건물 건설업과 412 토목 건설업을 모두 포함한다. BuildingHUB 건축 인허가는 도로, 교량·터널·철도, 항만·수로·댐, 환경설비 등 412 activity를 포괄하지 않는다. 포항은 항만·산업설비·대형 제조시설 비중 때문에 이 누락이 일반 도시보다 결과를 더 크게 흔들 수 있다.

따라서 source registry의 `candidate_lane=F41`, `recommended_use=F41 ... proxy`는 너무 넓다. `F41_411_building_component` 또는 `building-related activity proxy; civil coverage absent`로 좁혀야 한다. 토목 자료 없이 허용되는 주장은 다음뿐이다.

- 건축활동 관련 proxy가 사업체소재지 F41 매출 share와 어느 정도 동행했는지
- F41 전체가 아니라 411 건물건설 관련 제한후보

금지할 주장은 다음과 같다.

- F41 전체 건설생산·매출·GVA를 직접 측정했다
- 포항 종합건설 전반의 공간 정확도가 개선됐다
- 다른 도시·연도에도 건축허가 연면적이 F41 전체를 대표한다

## 수행지와 outcome의 estimand 불일치

registry는 2024 포항 actual의 `location_basis`를 사업체 소재지로, BuildingHUB를 공사 대지위치로 올바르게 적었다. 그러나 이 차이를 단순 limitation으로만 두면 안 된다. 이것은 실험 질문 자체를 바꿀 수 있는 핵심 문제다.

- 지역 건설생산/GVA를 추정하려면 공사 수행지 기준 기성·공사액이 올바른 outcome이다.
- Phase279의 사업체조사 매출을 맞추려면 사업체 소재지 매출이 outcome이고 수행지 activity는 간접 proxy다.

두 estimand를 혼합한 낮은 오차는 우연한 공간상관일 수 있다. Goal 8.4의 “수행지 대신 업체 소재지만 존재” FAIL 조항을 outcome에도 적용하는지 council이 명시적으로 해석해야 한다. 엄격히 적용하면 현재 F41 경로는 수행지 actual 부재로 FAIL이다. 느슨하게 적용해 사업체조사 매출 outcome을 허용하더라도 결과 문구는 `사업체 소재지 매출 share 예측`으로 제한해야 한다.

## F42 negative control 누락

스카우트 메모는 F42를 질문으로 남겼지만 역할을 정하지 않았다. F42는 같은 건축현장에서 기반조성, 설비, 전기·통신, 마감이 발생하므로 strict null negative control이 아니다. 토목 누락을 검증하는 negative control도 아니다.

F42는 **과잉확장·spillover-harm control**로만 사용해야 한다.

- F42의 Phase279 예측은 고정한다.
- F41 후보를 F42에 자동 적용하지 않는다.
- 같은 신호를 그림자 적용해 오차가 커지는지를 보고 F41 전용 라우팅의 필요성을 확인한다.
- F41 후보가 F42 배분이나 F41+F42 총량을 바꾸면 즉시 중단한다.

Phase285에서 2023 허가연면적을 F42에 직접 쓰면 오차가 0.415%p에서 40.151%p로 악화됐다. 이는 F42가 무관하다는 증거가 아니라, 동일 share의 일괄적용이 부적절하다는 증거다.

# 대형공사와 결측 검토 누락

스카우트는 연도별 이벤트 건수와 날짜 비결측률을 보고했지만, 실제 후보가 연면적 share이므로 **건수 coverage보다 면적 가중 coverage와 집중도**가 중요하다. Phase52 포항 원자료에서 확인된 사실은 다음과 같다.

- `total_floor_area <= 0`: 2,807/23,276행, 12.06%
- Phase285 discovery인 2023 허가연면적: top-1 32.6%, top-5 55.0%
- 2023 착공연면적: top-1 81.6%
- 2024 사용승인연면적: top-1 91.5%
- 남구 동촌동 공장 한 건 약 3,805,821㎡가 2023 착공 남구 share를 95.4%까지 끌어올림
- 북구 흥해읍 교육연구시설에는 약 122,798,939㎡ 레코드가 있어 단위·변경허가·원장 의미 검증이 필수

따라서 registry에 최소한 아래 품질열 또는 mapping audit가 필요하다.

- `nonpositive_floor_area_rate`
- `top1_floor_area_share`, `top5_floor_area_share`
- raw / 사전고정 P99 sensitivity / top-1 leave-one-project-out share
- 날짜역전과 동일 PK 변경이력
- 미귀속 연면적 비율과 worst-case share 범위

권장 robust gate는 top-1이 연간 활동량의 30%를 초과하면 지배 플래그, top-1 제외 시 남구 share가 5%p 넘게 바뀌거나 baseline 대비 우열이 뒤집히면 채택 금지·최대 제한후보다. 원 대형공사를 임의 삭제하거나 winsorized 값을 주 추정치로 바꾸면 실제 경제집중을 제거할 수 있으므로, raw를 보존하고 강건성 판정에만 사용해야 한다.

# vintage 반박

스카우트는 current snapshot 문제를 정확히 적었지만, 후속 권고는 그 심각성을 충분히 반영하지 않는다. `retrospective structural validation`이라고 정직하게 이름 붙이는 것만으로 Goal의 독립 holdout 요건이 충족되지는 않는다.

특히 포항 2023 허가 이벤트 816건 중 392건은 로컬 `created_at`이 2023-12-31 뒤다. `created_at` 의미는 아직 미확인이지만, 적어도 2023년 말 당시 snapshot과 동일하다는 증거가 없다. 2026년 snapshot에는 착공·승인·변경·말소 결과가 소급 반영됐을 수 있다.

독립 holdout으로 인정하려면 다음 중 하나가 필요하다.

1. target cutoff 이전에 저장된 원파일·API 응답과 해시
2. 기관이 보존한 historical snapshot 또는 변경이력으로 as-of 상태 재구축
3. current snapshot을 쓰더라도 미래상태 열·변경을 완전히 제거할 수 있음을 정의서와 코드로 입증

없다면 비교도시를 새로 추가해도 동일한 revision leakage가 반복된다. 이 경우 F41 결과는 구조 진단일 뿐 Goal 종료 A의 독립검증 증거가 아니다.

# holdout 오염 가능성

- 스카우트가 경주를 1순위, 강릉을 2순위로 제안했으나 사전 점수표와 2권역 규칙이 아직 없다. 산업·항만 유사성만으로 도시를 정하면 판단자의 암묵적 outcome 기대가 개입할 수 있다. comparison_city_scout의 outcome-blind 점수표가 먼저여야 한다.
- 읍면동을 남·북 2권역으로 묶는 규칙은 지도·행정경계·도심축 같은 target-independent 기준으로 동결해야 한다. F41 매출이나 건축 share를 본 뒤 경계를 바꾸면 직접 leakage다.
- 원파일 availability audit에서 actual 값까지 노출될 수 있다. schema·비결측 확인자는 도시선정·후보선정에 참여하지 않거나, 값이 가려진 availability manifest만 전달해야 한다.
- Phase285에서 이미 2023 허가연면적이 선택됐으므로 비교도시 holdout에서 허가/착공/승인·건수/면적·용도별 신호를 다시 경쟁시키면 holdout이 discovery로 전락한다.

# 수정이 필요한 source registry 판정

| source_id | 현재 판정의 문제 | 권장 판정 |
| --- | --- | --- |
| `pohang_business_2024_gu_middle_sales` | 매출 actual은 맞지만 수행지 건설생산 actual은 아님 | `verified_establishment_location_sales_actual; discovery_only` |
| `kosis_economic_census_2020_sigungu_small_sales` | 포항 남·북구 키와 F41 비결측 미확인 | `catalog_verified; target_spatial_key_pending; not usable` |
| `gyeongju/asan/chuncheon_business_2024...` | 원파일·F41 셀·2권역 미검증 | `catalog_only; holdout eligibility pending` |
| `buildinghub_pohang_current_snapshot` | F41 전체로 보이지만 토목·금액·기성 미포함 | `411-related building activity proxy; current snapshot; independent holdout ineligible until vintage proof` |
| `pohang_approved_construction_snapshot` | 승인 완료건만 있어 survivor/right-censor bias | `approval-stage corroboration only; not a permit/start cohort` |

# 실험을 계속할 최소 조건

1. 비교도시 원파일에서 F41 매출 셀·읍면동 grain·비밀보호 상태를 값 비노출 방식으로 검증한다.
2. outcome-blind 도시점수와 두 권역 경계를 동결하고, 그 뒤에만 actual을 연다.
3. BuildingHUB historical vintage 또는 변경이력을 확보한다. 없으면 F41 independent holdout이 아니라 retrospective 진단으로만 유지하고 Goal 8.4 FAIL/F37 전환을 검토한다.
4. BuildingHUB를 411 관련 proxy로 한정하고, 412 토목 coverage 자료를 별도 확보하거나 결과의 상한을 제한후보로 둔다.
5. 연면적 가중 수행지 귀속률 95% 이상, 미귀속 worst-case 판정 유지, top-1 지배 gate를 통과한다.
6. F42는 Phase279에 고정하고 과잉확장 control로만 사용한다.
7. 사업체소재지 매출과 수행지 건설생산 중 최종 estimand를 사전등록에 명시한다.

# 즉시 중단할 조건

- current snapshot을 단지 “retrospective”라고 부르는 것만으로 independent holdout에 포함한다.
- 비교도시 actual이나 후보오차를 본 뒤 도시·2권역 경계·날짜 window를 정한다.
- 건축HUB 연면적을 토목까지 포함한 F41 전체의 직접 activity 또는 actual로 표현한다.
- 대형공사 top-1 영향도와 `totArea` 의미를 검증하지 않고 단순 면적 share를 사용한다.
- 사업체 소재지 actual과 수행지 proxy의 정의 차이를 숨긴 채 “지역 건설생산 정확도 개선”을 주장한다.
- F41 신호를 F42에 자동 적용하거나 F42 악화를 무시한다.

# council에 권고하는 판정

- **현재 F41 data availability: FAIL 또는 `LIMITED_PENDING`, PASS 아님.** Goal 8.4 문언을 엄격히 적용하면 historical vintage 부재와 독립 actual 미확인 때문에 FAIL이다.
- KOSIS region-key audit와 비교도시 원파일 schema audit는 계속할 가치가 있다. 다만 이 감사만으로 vintage 문제가 해결되지는 않는다.
- historical BuildingHUB vintage를 확보하지 못하면 F41 모델링으로 넘어가지 말고 F37 fallback data gate를 실행하는 것이 Goal 계약에 가장 부합한다.
- 예외적으로 council이 current snapshot 기반 비교도시 구조검증을 허용하더라도 판정 상한은 `building-related retrospective limited candidate`이며, 운영 채택과 F41 전체 정확도 주장은 금지해야 한다.

# 남은 불확실성

- `created_at`이 최초 생성일인지 마지막 갱신일인지 미확인이다. 이 의미가 확인돼도 API 응답 전체의 당시 as-of 상태가 재현된다는 보장은 별도 증거가 필요하다.
- 포항 2024 사업체조사 F41 매출이 일반 사업체 소재지 집계인지, 건설업 특례로 공사 수행지 실적을 재배분했는지 원 조사표·집계지침 확인이 필요하다.
- 비교도시 표 10이 실제로 읍면동×F41 매출을 제공하는지, 단순 표 제목만 그런지는 원파일 확인 전까지 unknown이다.
- 대형 공장·교육연구시설의 초대형 `totArea`가 오류인지 실제 프로젝트 규모인지 확정되지 않았다. 어느 경우든 영향도·원장 의미 감사 없이는 사용 불가다.
