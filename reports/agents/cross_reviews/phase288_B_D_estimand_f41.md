# Cross-review

이 검토는 B의 estimand·construct 논리와 D의 F41 도메인 제안을 상호 대조한다. 두 메모는 공사 수행지 활동과 사업체 소재지 매출을 분리하고, F41/F42·건축/토목·계약/기성·현재 snapshot/과거 vintage를 구분해야 한다는 점에서 일치한다. 쟁점은 개념적으로 가장 가까운 `공사지×연도×시공자별 당해 직접시공 기성`을 현재 확보된 실행 경로로 볼 수 있는지다. 결론은 **아니다**. 공식 개념은 식별됐지만 그 개념을 포항 일반구 단위로 구성할 연결자료는 아직 확보되지 않았다.

## 사실과 추론이 섞인 부분

- D가 인용한 건설업조사의 당해 기성 정의와 원·하도급 처리 원칙은 공식 통계의 측정 개념이다. 그러나 동일한 항목이 포항의 민간·공공, 건축·토목, 원·하도급 전체에 대해 공사지·시공자 식별자와 함께 실제 제공된다는 결론은 아니다. D도 이를 불확실한 가정으로 남겼으므로 `A1_F41_WORKSITE_EARNED_FLOW`는 확보된 source가 아니라 후보 data contract다.
- D의 “당해 기성이 수행지 연간 활동에 가장 가깝다”는 판단은 계약총액·지급액·검수사건과 비교한 construct 순위로는 타당하다. 다만 당해 기성이 사업체 소재지의 F41 매출에 가장 가깝다는 뜻은 아니다. 원도급자의 회계상 매출, 직접시공 기성, 하도급자의 생산, 현장 local KAU 귀속은 서로 다른 정의다.
- B가 국제 지역계정 방법론을 근거로 장기 주요 현장의 local KAU 가능성을 제시한 것은 유용한 경계 조건이다. 이를 한국의 목표 통계가 실제 적용하는 소재지 규칙으로 간주하면 추론이 사실로 바뀐다. 한국 편제 메타데이터와 사업체 단위 연결 전에는 참고 원칙일 뿐이다.
- D가 BuildingHUB의 허가·착공·사용승인 면적을 project existence·시점 확인에 쓸 수 있다고 한 부분은 조건부다. 현재 snapshot에 취소·변경 version이 없으므로 행의 존재가 과거 특정 시점의 유효 프로젝트 존재를 입증하지 않는다. 관측된 행정 날짜와 면적을 `current_snapshot_retrospective_reconstruction`으로 기술하는 범위만 사실에 가깝다.
- B의 MTMM·negative-control 설계는 검증 논리이지 현재 실행 가능성이 확인된 절차가 아니다. 특히 독립 금액자료, 수행지와 계약상대자 주소를 모두 가진 연결자료, contractor KSIC가 없으면 같은 trait-다른 method 비교와 주소 swap은 실행할 수 없다.
- D의 누적기성 연말 차분 E2는 공식 누적값, 동일 contract version, 정정·변경 ledger가 모두 있을 때만 성립하는 계산 규칙이다. 현재 자료에 적용 가능한 관측 사실이 아니다.

## 누락된 공식자료

- 목표 통계의 조사단위, 생산 사업체 소재지, 건설현장 local KAU 인정, 기업→사업체 매출 배분, 매출 인식 기준을 설명하는 공식 메타데이터가 필요하다.
- 포항 공사지 기준의 연도별 당해 직접시공 기성과 함께 stable `project_id`·`contract_id`·version·effective date·취소/정정 사유를 제공하는 공식 원천이 없다.
- 공사지 좌표 또는 유효시점 법정주소, 연도별 일반구 경계·crosswalk, 경계상·다중위치 공사의 공식 귀속 규칙이 필요하다.
- 시공자 stable ID, 해당 시점 사업체/local unit 소재지, 유효시점 KSIC 또는 공식 등록업종, F41/F42 crosswalk, 원·하도급·공동도급 역할과 지분이 필요하다.
- 건축/토목, 민간/공공, 신축/수선, 원도급/하도급별 공식 모집단과 관측 coverage가 없어 관측 부분을 F41 전체로 확대할 수 없다.
- BuildingHUB PK의 entity/version 의미, 변경 전후 행, 취소·삭제 이력, release/revision/effective timestamp 및 historical extract가 필요하다.
- 같은 공사의 BuildingHUB event, 조달 계약, 기성·검수, 시공자 단위를 잇는 공식 연결키가 없다. 키가 없으면 cross-source 수렴과 source-removal은 동일 대상을 비교한다고 보장할 수 없다.

## 공간·시점·산업 정의 오류

- **공간:** 공사 수행지, 계약상대자 본사, 포항 지점, 현장사무소, 발주기관 주소는 교환 가능한 위치가 아니다. 수행지 share를 사업체 소재지 share로 옮기려면 `worksite_gu × establishment_gu × year × industry × amount`의 공식 bridge가 필요하다.
- **시점:** 허가일·착공신고일·사용승인일·계약일·기성기간·지급일은 서로 다른 흐름이다. 계약총액의 계약연도 일괄 배치, 공사기간 균등배분, 현재 상태를 과거 cohort에 소급하는 처리는 모두 금지해야 한다.
- **vintage:** 현재 응답에 과거 event date가 있다는 사실은 그 자료가 당시 공개된 as-of snapshot이라는 뜻이 아니다. 사후 변경·취소가 반영된 정도를 모르는 상태에서는 역사적 예측자료나 변경 이력으로 호칭할 수 없다.
- **산업:** 건축물 연면적은 F41 시공자의 생산량이 아니며, F41 안의 411·412와 별도 중분류 F42를 분리하지 않는다. 토목 누락, 발주자 자체건설, 개발업, 전문공정 투입을 0 또는 F41로 묵시 처리하면 산업범위가 바뀐다.
- **거래 범위:** 원도급 계약액과 하도급 직접시공 기성, 공동도급 지분, 변경계약을 합산하면 동일 공사 또는 gross 거래를 중복 계산할 수 있다. 반대로 원도급에서 제외된 직접시공분을 누락하면 모집단 coverage가 달라진다.
- **조성 단위:** 남구·북구 두 값을 독립 관측 두 개로 취급할 수 없다. 한 연도·한 산업의 2-part composition 하나로 다뤄야 한다.

## 실행 불가능한 제안

- 현재 확보 자료만으로 `A1_F41_WORKSITE_EARNED_FLOW`의 numerator를 구성할 수 없다. BuildingHUB에는 기성액·시공자 KSIC·계약 역할·version ledger가 없고, 조달 계약은 당해 기성이 아니며 민간 모집단과 구조화된 실제 수행지를 완전하게 제공하지 않는다.
- E2 누적기성 차분은 contract version reconciliation과 연말 기준 snapshot이 없으므로 실행할 수 없다. 단순 차분은 변경계약과 사후 정정을 당해 flow로 오인할 수 있다.
- project-level top share, HHI, top-1/top-3 제거, winsorization은 stable project ID와 금액 모집단을 확보하기 전에는 정의되지 않는다. BuildingHUB 면적을 기성 프로젝트 금액 대신 사용해 이 진단을 실행해서는 안 된다.
- 허가·착공·사용승인 사이의 수렴은 동일 BuildingHUB 행정계보의 단계 비교다. 이를 독립 proxy 둘 이상으로 세는 것은 불가능하며, target과의 수렴을 검증하지도 못한다.
- F42 rival control은 contractor industry mapping이 없으면 F41과 분리할 수 없다. 비건설 업종 대조도 사전 고정된 독립 상위축과 공통 경기·규모 처리규칙 없이는 형식적인 control에 그친다.
- 따라서 현재 단계에서 F41 scenario share, source weight, best lag, target proxy 또는 uncertainty band를 산출하는 제안은 실행 범위를 넘는다. 가능한 것은 source registry, schema gap, event-semantics audit와 재개조건 보존이다.

## 과대주장 가능성

- “직접 활동지표” 또는 “공식 기성”이라는 표현이 곧 target과 직접 연결된다고 오해될 수 있다. 반드시 `공사지 기준 직접시공 활동의 공식 측정개념`이라고 한정하고, 사업체 소재지 매출과는 별개라고 병기해야 한다.
- BuildingHUB 완전 재수집은 수집 completeness를 개선하지만 산업범위, 취소·변경 계보, historical vintage, target bridge를 해결하지 않는다.
- 허가·착공·사용승인 방향 일치, 상위 건설활동과의 동행, spatial permutation 구별은 worksite event 구조의 정합성만 지지한다. 사업체 소재지 F41 매출을 더 잘 나타낸다는 결론은 나오지 않는다.
- 공공 계약·기성의 높은 coverage가 확인되더라도 민간·토목·하도급 coverage를 별도 측정하지 않으면 F41 전체로 일반화할 수 없다.
- 대형사업 제거 후 안정성은 원자료 정의의 견고성을 뜻하지 않는다. 실제 집중도를 삭제하는 가정에 대한 민감도가 낮거나 높다는 진단만 허용된다.
- BuildingHUB event 세 종류와 같은 계약의 계약·검수·지급을 여러 independent source로 세면 evidence grade가 부풀려진다. 독립성은 기관 수가 아니라 측정계보와 생성 메커니즘으로 판정해야 한다.

## 수정된 권고안

- **현재 hard-gate 판정:** `A1_F41_WORKSITE_EARNED_FLOW`는 공식 측정개념과 target/proxy 구분은 명확하지만, 요구되는 공식 당해 기성 source set, 산업 매핑, version ledger, coverage 분모와 공사지→사업체 bridge가 확보되지 않았다. 따라서 numeric mapping·검증·민감도 실행을 승인하지 않고 `data_collection_feasibility_only`로 제한한다.
- BuildingHUB는 별도의 `building-permit-site administrative event` 자료로만 등록한다. 허가·착공·사용승인 날짜와 면적의 schema·coverage·현재 snapshot 한계를 감사할 수 있으나, 이를 F41 전체 또는 기성 family의 대체 numerator로 쓰지 않는다.
- Route A 재개 gate를 다음처럼 동결한다: (1) 공사지와 reference period가 있는 공식 당해 직접시공 기성, (2) stable project/contract/version과 취소·변경 ledger, (3) contractor별 유효시점 F41/F42 및 계약 역할, (4) 건축/토목·민간/공공·원하도급 coverage, (5) raw 원문·release/revision·retrieval 계보. 하나라도 없으면 A1 scenario를 만들지 않는다.
- 위 gate가 모두 통과해도 1차 estimand는 `F41 사업자의 공사지 기준 당해 직접시공 활동 share`로 고정한다. 사업체 소재지 매출로 연결하는 별도 local-unit·회계 bridge가 없으면 target-sales proxy로 승격하지 않는다.
- 후속 수집 행동은 여러 대체 source를 탐색하는 것이 아니라 위 필드를 한 lineage에서 제공하는 공식 공사지×연도×시공자 기성 원천의 **존재·접근·coverage feasibility를 한 번 판정**하는 것으로 제한한다. 구조적 미제공이면 반복 검색을 중단하고 Route C의 baseline 유지·evidence-gap metadata로 종료한다.
- 현재 허용 end state는 F41 경로 단독으로는 `data_collection_feasibility_only`이며, 운영 baseline과 final cube 수치는 그대로 둔다.
