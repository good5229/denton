# 역할

Phase288 Round 0의 F41 건설 도메인 검토자다. 독립 actual과 다른 Phase288 agent memo를 보지 않고, `일반구 소재지 × KSIC 중분류 F41 × 연간 매출비중` target과 건설 수행지 활동자료의 산업·공간·시간 개념을 분리한다. 검토 범위는 F41/F42, 건축/토목, 인허가 이벤트, 계약·기성·지급, 공공/민간, 원·하도급, 공사기간 및 대형사업 집중도다. 이 문서는 정확도 또는 final cube 변경 근거가 아니다.

## 현재 사실

- Target은 **사업체 소재지의 F41 연간 매출비중**이다. 건축HUB의 대지와 공사실적의 공사지역은 **공사 수행지**다. 외지 본사, 포항 지점, 현장사무소, 공동도급사와 하도급사가 섞이므로 두 공간개념은 동일하지 않다.
- KSIC F41 종합건설은 `411 건물 건설업`과 `412 토목 건설업`을 함께 포함한다. F42 전문직별 공사업은 기반조성·시설물 축조, 설비, 전기·통신, 마감 등 전문공정을 포함한다. 같은 현장의 연면적은 F41과 F42를 가르는 산업 식별자가 아니며 `F42 = 1 - F41`도 성립하지 않는다.
- 건축HUB는 건축행정 자료다. 건축물의 허가·착공신고·사용승인을 관측해도 도로·항만·철도·관로·산업설비 등 F41의 토목 모집단과 F42 전문공정 금액을 관측하지 못한다. 대수선·용도변경·증축·신축도 경제적 내용이 다르므로 별도 행위코드가 필요하다.
- Phase287 완전 재수집은 73,008행(남구 42,910, 북구 30,098), unique PK 73,008, cross-partition duplicate 0으로 보고됐다. 그러나 공식 PK의 실체 의미가 확인되지 않아 `LIMITED_PK_SEMANTICS`, 법정동 universe의 유효일도 `LIMITED_EFFECTIVE_DATE`다. 결과는 `current_snapshot_retrospective_reconstruction`이며 historical as-of 자료가 아니다.
- Phase287 기본개요 실제 schema에는 `mgmPmsrgstPk`, `sigunguCd`, `bjdongCd`, `platPlc`, `archPmsDay`, `realStcnsDay`, `useAprDay`, `totArea`, `mainPurpsCd/Nm`, `archGbCd/Nm`, `crtnDay` 등이 있다. 취소 상태·취소일, 변경차수·변경일, 변경 전 값, 유효시작/종료일, 계약·기성·지급, 공공/민간, 건축/토목 공종, 원·하도급, 시공자 KSIC는 없다.
- **이벤트 의미**는 다음처럼 고정한다.

| 사건 | 행정·경제 의미 | F41 연간 활동에 대한 한계 |
| --- | --- | --- |
| 허가 | 건축 또는 대수선을 할 수 있는 행정 권원/계획 파이프라인 | 계약·착공·시공을 보장하지 않는 선행 flow |
| 착공신고 | 건축주가 공사 착수를 위해 신고한 행정 사건 | 실제 연중 시공금액이나 실물 공정률이 아님 |
| 사용승인 | 공사 완료 후 사용을 위한 승인 | 완료 후행 flow이며 중단·장기공사를 약하게 포착 |
| 취소 | 미착수 계획 또는 완료 불가능 공사의 권원 소멸 | 원래 허가면적을 계속 active stock으로 두면 과대계상 |
| 변경 | 허가·신고의 면적, 용도, 일정 등 유효 내용 교체 | 최신값의 과거 소급 및 원본+변경 합산은 누수·중복 |
- 계약액은 장래 여러 기간에 걸친 약정 stock에 가깝고, 당해 계약액은 신규수주 flow다. 당해 기성액은 완성·대금수취 여부와 무관하게 해당 연도에 시공한 금액이어서 수행지 연간 활동에 가장 가깝다. 지급액은 선급·기성 지급시차·유보금·정산의 영향을 받는 현금 flow이므로 기성과 같지 않다. 검사·검수도 행정적 수락 사건이지 자동으로 당해 생산액이 아니다.
- 통계청 건설업조사 정의에서는 기성액을 실제 시공업체에 귀속하고, 원도급사가 하도급한 금액은 원도급 기성에서 제외해 하도급사 기성에 포함한다. 따라서 원도급 계약총액과 하도급 기성을 단순 합산하면 공사 활동을 이중계상한다. 반대로 이 `직접 시공 기성`은 원도급사의 회계상 총매출과도 같다고 가정할 수 없다.
- 공공조달 계약은 공공 부문 일부만 포착한다. 나라장터 계약정보는 변경·삭제이력을 제공하지만 민간공사 모집단이 아니며, 나라장터 밖 자체계약이나 시스템 외 처리도 존재할 수 있다. 발주기관·계약상대자 주소는 공사지 주소의 대체값이 아니다.
- 대형 프로젝트는 오류값이 아니라 실제 건설생산의 핵심일 수 있다. 따라서 raw 금액이 primary이고, top-1/top-3 제거와 95/99% winsorization은 의존성 진단일 뿐 채택값이 아니다. 결과가 보기 좋아진다는 이유로 cap을 선택하면 경제적 estimand가 바뀐다.

## 확인된 증거

- 국토교통부 건축HUB 공식 metadata는 기본개요를 포함한 건축인허가 속성정보를 제공하고, 월간 갱신이며, 기존 체계에서 PK가 변경됐다고 명시한다. 공식 페이지의 공간·시간범위는 공란이다. 따라서 현재 응답의 과거 날짜가 historical vintage 또는 이력행임을 뜻하지 않는다.
- 건축법 제11조는 허가 후 일정 기간 내 미착수 또는 완료 불가능 시 허가취소를 규정한다. 제16조는 허가·신고사항 변경 전에 변경허가/신고를 요구한다. 제21조는 공사 착수를 위한 착공신고와 변경신고를 규정하고, 제22조는 공사 완료 후 사용승인을 규정한다. 세 날짜는 서로 대체 가능한 생산일자가 아니다.
- 통계청 『건설업조사 통계정보보고서』는 기업체/사업체와 본사 소재지/공사지역을 구분하고, 공사지역을 읍면동까지 별도로 기록한다. 같은 문서는 계약년월, 실제 착공·준공년월, 원·하도급, 총공사금액, 당해 계약액, 당해 기성액을 서로 다른 항목으로 둔다.
- 같은 공식 보고서는 당해 기성을 `공사의 완성 및 대금 수취 여부와 관계없이 조사기준년도에 시공한 금액`으로 정의하고, 공사지역×공사종류×원·하도급 실적을 별도 공표한다. 이는 연면적 사건보다 연간 수행지 활동에 가까운 공식 monetary concept이 존재함을 보여주지만, 일반구 사업체 소재지 매출과의 동일성을 보여주지는 않는다.
- 공식 KSIC/건설업조사 분류표는 F41 안에 건물(411)과 토목(412)을 두고, F42를 별도 중분류로 둔다. 건축HUB 하나로 F41 전체를 대표하거나 F42를 여집합 처리할 근거가 없다.
- 조달청 나라장터 계약정보서비스는 공사 계약의 상세·변경·삭제이력을 제공한다고 명시한다. 계약과정통합공개서비스는 기관이 나라장터에서 전 과정을 처리하지 않은 사례가 있을 수 있음을 명시한다. 따라서 조달자료의 `public` coverage도 자동 100%가 아니다.

## 불확실한 가정

- Phase287 PK 하나가 하나의 최초 허가, 최신 유효허가, 건축물, 또는 변경버전 중 무엇을 뜻하는지 공식 data contract가 없다.
- `archGbCd/Nm`이 신축·증축·개축·이전·대수선을 완전하고 시계열 일관되게 구분하는지, 취소·삭제행이 응답에서 사라지는지 확인되지 않았다.
- 착공신고일이 실질적 물리 착공일과 얼마나 일치하는지, 사용승인일까지 중단기간을 제외한 active duration을 복원할 수 있는지 확인되지 않았다.
- 공사지 기준 당해 기성자료가 포항의 민간·공공, 건축·토목, 원·하도급 전체에 존재하는지와 일반구 귀속률은 확인되지 않았다.
- 시공자 등록업종을 KSIC F41/F42로 연도별 연결하는 공식 crosswalk, 공동도급 지분 및 하도급 chain의 completeness가 확인되지 않았다.
- 공사 수행지 활동에서 사업체 소재지 매출로 이동하는 `worksite_gu × establishment_gu × KSIC × year × amount` 공식 행렬은 확인되지 않았다.
- 대형사업 집중도가 경제구조인지, 단일계약 분할/중복/변경 누적인지 판별할 stable project ID와 version history가 확인되지 않았다.

## 치명적 위험

1. **Construct mismatch:** 수행지 직접시공 기성도 사업체 소재지 매출은 아니다. 공식 bridge 없이 proxy share를 target share로 호칭하면 즉시 기각해야 한다.
2. **산업 혼합:** 건축연면적에는 F41 원도급과 F42 전문공정이 함께 투입되고, F41 토목은 빠진다. contractor별 KSIC/등록업종 없이 F41 numerator를 만들 수 없다.
3. **상태 누수:** current snapshot의 취소·변경·사용승인 정보를 과거 연도에 소급하면 당시 이용 불가능한 미래 상태가 들어간다. 완전수집은 vintage 복원이 아니다.
4. **Stock/flow 오류:** 계약총액이나 허가면적을 계약/허가연도에 전액 배치하거나, 시작~완료에 균등분할하면 실제 공정곡선과 가격변경을 무시한다. 공식 기간 기성이 없으면 duration spreading은 주 분석이 될 수 없다.
5. **Coverage 오류:** 건축HUB는 토목과 금액을, 조달자료는 민간을, 원도급 계약자료는 전문 하도급 직접시공을 놓친다. 누락 strata를 0으로 두거나 관측부문 share로 전체를 확대하면 방향을 알 수 없는 편향이다.
6. **이중계상:** 원도급 계약액·원도급 누적기성·하도급 기성·지급을 섞어 더하면 같은 공사가 여러 번 들어간다. 변경계약도 원계약에 추가 flow가 아니라 대체 version일 수 있다.
7. **대형사업 임의 제거:** 실제 지역 생산을 outlier로 간주해 winsorize하면 concentration 자체를 삭제한다. cap 후에만 안정적인 후보는 견고한 후보가 아니라 cap 가정 의존 후보다.

## 추천 경로

단 하나의 bounded Route A family만 제안한다.

**`A1_F41_WORKSITE_EARNED_FLOW` — 공사지×연도×시공자별 공식 당해 직접시공 기성 family**

- estimand는 `포항 남·북구 수행지에서 해당 연도에 F41 사업자가 직접 시공한 공식 금액 share`다. 이는 target이 아니라 별도 **worksite shadow activity**다.
- E1은 source가 직접 제공한 당해 기성액만 사용한다. E2는 공식 누적기성액의 연말 차분이며, 계약변경·정정·기준일 reconciliation이 완전할 때만 audit fallback으로 허용한다. 둘 사이 weight 학습, 평균, outcome 기반 선택은 금지한다.
- 건축/토목, 공공/민간, 원/하도급·자기공사, F41/F42를 원자료에서 독립 strata로 보존한다. F41은 contractor의 유효시점 KSIC/공식 등록업종으로만 판정한다. F42는 F41의 여집합으로 만들지 않는다.
- BuildingHUB의 허가·착공·사용승인 면적은 기성 numerator가 아니라 project existence·시점·건축 coverage를 확인하는 보조 triangulation/event-validation에만 쓴다. 토목 누락을 0으로 간주하지 않는다.
- 계약액, 지급액, 검수액은 각각 commitment/cash/acceptance 보조열로만 유지하고 기성 대체값으로 섞지 않는다. 계약액×공정률이나 계약액의 공사기간 균등분할은 금지한다.
- 대형사업은 raw를 primary로 유지한다. 고정 진단은 `top-1 제거`, `top-3 제거`, `95% winsorized`, `99% winsorized` 네 가지뿐이며, 어떤 진단도 primary를 대체하지 않는다. project-level top share와 HHI를 함께 공개한다.
- **결과 이전 취소·수정 규칙:** proxy share나 다른 결과를 산출하기 전에 stable project/contract/permit ID별 version ledger와 cutoff를 동결한다. (a) 착공 전 취소는 active project와 미기성 계약잔액에서 0 처리한다. (b) 착공 후 취소·중단은 취소 유효일 전까지 공식 확정된 당해 기성만 유지하고 이후 잔액은 배분하지 않는다. (c) 변경은 유효일 이후 최신 유효 version이 이전 version을 대체하며 원본과 변경분을 별도 프로젝트처럼 더하지 않는다. (d) 과거 기간의 공식 정정 기성은 revision ledger에 음·양 조정으로 남기되 retrieval 당시 최신값을 과거 as-of 값이라고 부르지 않는다. (e) BuildingHUB에 versioned 취소·변경이 없으면 허가/active-stock 재구성은 탈락시키고, 누락 상태를 `unknown`으로 남긴다. (f) 현재 사용승인 여부로 과거 착공 cohort를 선별하지 않는다.
- 현재 판정은 **conditional data-collection feasibility only**다. 아래 자료와 gate가 충족되기 전에는 scenario share도 만들지 않는다. 충족되더라도 Route A 산출물은 shadow/uncertainty framework이며 baseline과 final cube는 유지한다.

## 필요한 신규 데이터

- `project_id`, `contract_id`, `contract_version`, `effective_from/to`, `revision_reason`, `cancel_date/status`, `original/changed_amount`, `period_earned_amount`, `cumulative_earned_amount`, `payment_amount/date`, `inspection_date/status`.
- 공사지의 법정주소·좌표·일반구 코드와 경계 유효일, 실제 착공·준공·중단일, 건축/토목/플랜트/조경 공종, 신축/유지보수 구분.
- 발주자 공공/민간/공기업/기타 구분, 원도급/하도급/자기공사, 원도급자·하도급자 stable ID, 공동도급사별 지분.
- 시공자별 사업체 stable ID, 사업체 소재지, 유효시점 KSIC F41/F42, 등록업종 crosswalk. 기업 본사와 지점·현장사무소를 구분해야 한다.
- 민간·공공, 건축·토목, 원·하도급별 공식 모집단 건수/금액과 관측 coverage, 결측·비공개·나라장터 외 처리 표지.
- BuildingHUB `mgmPmsrgstPk`의 공식 entity/version 의미, 취소·변경·삭제 이력, 변경 전후 면적·용도·행위코드, release/revision/effective timestamps, historical extracts.
- target과 shadow의 공간차이를 계량할 수 있는 공식 `worksite_gu × establishment_gu × KSIC × year × amount` linkage. 이것 없이는 수행지 shadow를 사업체 소재지 매출로 변환하지 않는다.

## 즉시 중단 조건

- 공사지 주소 대신 발주기관·계약기관·계약상대자 주소만 존재한다.
- contractor별 F41/F42 또는 건축/토목 분리가 불가능하다.
- 민간 또는 토목의 공식 분모/coverage가 없는데 전체 F41로 확대하려 한다.
- 당해 기성 대신 계약총액, 공정률×계약액, 지급액 또는 임의 duration spreading만 가능하다.
- 원·하도급 및 공동도급 지분을 분리하지 못해 이중계상을 차단할 수 없다.
- 취소·변경 version/effective date가 없어 current snapshot을 historical vintage로 써야 한다.
- BuildingHUB current row를 원본 행정 event history로 간주하거나, 사용승인된 사업만 과거 cohort에 남긴다.
- winsorization/top-k 제거 결과를 보고 primary 정의나 threshold를 선택하려 한다.
- 수행지 shadow를 사업체 소재지 매출, target actual, 정확도 개선 또는 공식통계 대체로 표현하려 한다.
- source 원문, retrieval/release/revision date, schema, license와 hash를 보존할 수 없다.

## 참고문헌·공식자료

- 국토교통부·공공데이터포털, 「국토교통부_건축HUB_건축인허가정보 서비스」, 수정일 2026-07-10, 검색일 2026-08-11. https://www.data.go.kr/data/15136267/openapi.do
- 국가법령정보센터, 「건축법」 제11조(건축허가·취소), 제16조(허가와 신고사항의 변경), 제21조(착공신고), 제22조(사용승인), 시행 2026-02-27, 검색일 2026-08-11. https://www.law.go.kr/법령/건축법
- 통계청, 『건설업조사 통계정보보고서』(2020), 기업체·사업체·본사/공사지, 계약·기성·원하도급 정의 및 KSIC 41/42 분류. https://mods.go.kr/boardDownload.es?bid=12030&list_no=351178&seq=9
- 통계청, 「한국표준산업분류 제11차 개정분류 2차 조정안 분류체계 및 변경 내역」, F41/F42 분류 확인. https://kostat.go.kr/boardDownload.es?bid=108&list_no=422598&seq=3
- 조달청·공공데이터포털, 「조달청_나라장터 계약정보서비스」, 계약상세·변경·삭제이력, 수정일 2026-05-15, 검색일 2026-08-11. https://www.data.go.kr/data/15129427/openapi.do
- 조달청·공공데이터포털, 「조달청_나라장터 계약과정통합공개서비스」, 나라장터 전 과정 미처리 가능성, 검색일 2026-08-11. https://www.data.go.kr/data/15129459/openapi.do
- Eurostat, *Manual on regional accounts methods*, DOI: 10.2785/33649. 수행지 활동과 resident/local-unit 귀속을 구분하는 방법론 참고자료다.
- 로컬 1차 증거: `data/processed/phase287_buildinghub/execution_manifest.json`, `reports/phase287_buildinghub_complete_reingestion.md`, `scripts/run_phase287_buildinghub_complete_reingestion.py`, `scripts/run_partial_statistics_phase52_building_permit_events.py` (모두 2026-08-11 확인). Phase288 agent memo는 열지 않았다.
