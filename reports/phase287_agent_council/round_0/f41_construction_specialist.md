# 역할

Agent E — F41 건설 전문 검토자. Round 0에서 target outcome 값을 열지 않고 F41 후보의 산업·시간·공간 개념, coverage, 사전 탐색예산과 중단 gate를 독립 심사한다.

## 확인한 사실

- [사실] KSIC F41과 F42는 같은 건설현장에 참여할 수 있으나 서로 다른 중분류다. 통계청 건설업조사 분류표는 F41을 `411 건물건설업`과 `412 토목건설업`으로, F42를 기반조성·시설물 축조, 설비, 전기·통신, 마감, 유지관리, 장비운영 등 전문공사업으로 열거한다.
- [사실] 따라서 건축물 한 건의 허가 연면적을 `F41 share`로 쓰고 그 여집합을 `F42 share`로 두는 것은 산업분류상 식별식이 아니다. 동일 현장의 원도급·하도급 및 전문공정 금액이 별도로 있어야 한다.
- [사실] 기존 Phase75 코드는 동일 건축 이벤트를 도시 단위로 합산한다(`scripts/run_phase75_construction_middle_split.py:42-66`), 면적·건수 포화계수 여섯 개를 탐색한다(`:69-109`), 이후 `share_42 = 1 - share_41`로 강제한다(`:121-130`). 이는 F41/F42 엄격 분리 기준을 충족하지 않는다.
- [사실] Phase52 수집기는 `numOfRows=1000`을 요청하고(`scripts/run_partial_statistics_phase52_building_permit_events.py:148`), `ceil(total/1000)`으로 페이지 수를 고정한다(`:149-155`). 실제 응답 100행을 반영하지 않아 불완전 수집이 발생했다.
- [사실] 기존 manifest 합계는 포항 남구 42,910건 중 10,494건(24.46%), 북구 30,098건 중 12,782건(42.47%)이다. 구별 누락률이 달라 공간비중의 방향성 편향을 배제할 수 없다.
- [사실] 수집 코드는 허가일·실제착공일·사용승인일과 연면적을 가져온다(`scripts/run_partial_statistics_phase52_building_permit_events.py:169-178`). 해당 행 생성에는 취소일, 변경차수, 변경 전 값, 상태 이력, 계약액, 기성액, 공정률이 없다.
- [사실] 같은 코드는 취소·변경 이력 검증, PK 중복 설명, `received_unique_rows == totalCount` gate 없이 수신 행을 합산한다(`:140-184`). 현재 Phase52는 완전 모집단도 event history도 아니다.
- [사실] 허가는 행정상 건축 가능 상태/파이프라인 신호이지 계약 또는 당해연도 생산이 아니다. 착공은 공사 개시 신호지만 생산금액이 아니다. 사용승인은 공사 완료 후 사용 가능 여부를 확인하는 후행 사건이며 완료 표본만 남기는 생존편향이 있다.
- [사실] 취소는 미착공 파이프라인을 제거할 수 있고, 착공 후 중단과는 경제적 의미가 다르다. 변경은 면적·용도·사업기간·금액을 바꿀 수 있으므로 최신 snapshot 값만 과거 연도에 소급하면 미래정보 누수와 이중계상이 생긴다.
- [사실] 통계청 공식 정의에서 수주/계약액은 발주자와 체결한 총 계약액(직영공사는 총공사비)이고, 기성액은 완공·대금 수취 여부와 무관하게 실제 시공한 공사실적을 금액 평가한 것이다. 그러므로 당해 활동에는 계약액보다 기간 기성액이 가깝다.
- [사실] 공정률은 누적 물리진척도일 수 있어 계약액과 곱한 값이 자동으로 기성액/매출이 되지 않는다. 변경계약, 물가조정, 선급금, 지급시점, 하도급 중복을 처리한 공식 earned amount가 필요하다.
- [사실] 통계청은 기성을 건축(주거·비주거)과 토목(일반토목·전기기계·플랜트·조경)으로 구분한다. BuildingHUB 건축인허가만으로 F41의 `412 토목건설업`을 관측할 수 없다.
- [사실] 포항시 현재시공중 자료의 공식 metadata는 관내 주요 건축현장 123행, 대지위치·착공처리일·착공예정일·주용도·시공자·연간 갱신을 제시한다. 사용승인 자료는 완료건 1,826행과 일부 데이터 미존재를 명시한다. 둘 다 토목 전수·공사금액 전수를 보장하지 않는다.
- [사실] Phase285는 과거 F41 값을 `discovery_candidate_only`로만 두었다(`reports/partial_statistics_estimation_phase285_pohang_historical_backtest_source_and_family_gate.md:73-80`). Phase52 불완전성이 확인된 지금 그 발견 수치는 confirmatory 성능증거도 route 선택 근거도 아니다.
- [사실] Phase285 source screen의 모든 건축 이벤트 후보는 `retrospective_single_year_source_screen_not_adoptable`이다(`data/processed/phase285_pohang_historical_backtest_source_and_family_gate/phase285_construction_gu_source_screen.csv:2-37`). 해당 수치를 승격하지 않는다.
- [사실] target은 사업체 소재지 기준 구×F41 매출이다. BuildingHUB와 공사대장은 공사 수행지 기준이다. 외지 본사/지점의 원도급과 타지역 전문업체 하도급 때문에 수행지 활동비중과 사업체 소재지 매출비중은 동일하지 않다.
- [사실] 조달 계약은 공공 수요를 포착하지만 민간공사를 제외한다. 기존 저장소도 BuildingHUB, CALS, LH, 조달청의 상호 누락을 명시한다(`reports/partial_statistics_estimation_phase247_construction_public_activity_synthesis.md:82-113`).

## 확인하지 못한 사실

- [미확인] 완전 재수집 후 포항 전체·남구·북구에서 취소/변경을 포함한 unique PK와 `totalCount`가 일치하는지 확인하지 못했다.
- [미확인] BuildingHUB가 과거 시점별 변경 전 record와 삭제·취소 record를 보존하는지, 아니면 현재 원장 snapshot만 제공하는지 공식 schema/원문 이력으로 확정하지 못했다.
- [미확인] 포항 민간·공공·건축·토목 전체에 대해 공사지별 계약액과 기간 기성액을 함께 제공하는 공개 공식 자료는 확인하지 못했다.
- [미확인] 각 공사의 원도급자·하도급자 사업체 소재지와 KSIC 41/42를 잇는 공식 bridge 및 수행지→사업체 소재지 금액행렬은 확인하지 못했다.
- [미확인] 공개 공사자료의 모집단이 포항 F41 사업체조사 매출 모집단에서 차지하는 coverage율, 결측률, 대형사업 concentration은 확인하지 못했다.
- [미확인] 독립 구×F41×연도 매출 actual이 최소 2개 city-year 또는 사전 분리 holdout으로 확보됐는지 이 memo에서는 확인하지 않았다.

## 현재 실험설계의 가장 큰 위험 3개

1. **산업 식별 오류**: 건축물 단계/면적 하나로 F41을 정하고 F42를 여집합 처리하면 F41의 토목과 F42의 전문공정·유지보수를 동시에 오분류한다.
2. **시간·coverage 오류**: 불완전 current snapshot에서 허가·착공·승인을 생산 흐름처럼 사용하면 취소·변경·미착공·진행 중 사업, 토목, 민간/공공 누락과 미래정보 누수가 섞인다.
3. **공간귀속 오류**: 수행지 활동을 사업체 소재지 매출로 직접 대체하면 본사·지점·외지 원도급·하도급 이동을 무시한다. 구별 수집률 차이까지 결합되면 오차 방향도 알 수 없다.

## 제안 route 최대 2개

### R1-F41-building-stage-stock

- target_sector: F41만 평가하고 F42는 별도 route 없이 Phase279 baseline을 동결한다.
- direct_indicator: 공식 event-history 기반 건축 수행지 활동. 토목은 별도 coverage로 보고하며 0으로 간주하지 않는다.
- candidate_formula_family: (B1) 당해 실제착공 연면적, (B2) 당해 사용승인 연면적, (B3) start~completion의 연도별 active floor-area-days, (B4) 취소·변경 이력 반영 active floor-area-days.
- search_budget: family 최대 4개, window는 역년 1개, 학습 weight 0개, 총 후보 최대 4개. B4 필수열이 없으면 탈락시키며 대체보간하지 않는다.
- negative_controls: 구 label permutation, 허가예정일 placebo, top-1 사업 제거, top-k concentration, 토목 누락률 보고.
- spatial_concept: 공사 수행지 proxy이므로 사업체 소재지 target과의 공식 bridge 없이는 performance route가 아니다.

### R1-F41-worksite-earned-amount

- target_sector: 등록/KSIC가 F41인 원도급의 당해 기성액만 사용한다. F42 하도급 기성은 별도 집계하고 F41의 여집합으로 만들지 않는다.
- direct_indicator: 공사지×연도(또는 월) 공식 기성액; 건축/토목, 공공/민간을 분리한 뒤 coverage가 확인될 때만 합산한다.
- candidate_formula_family: (W1) 공식 기간 기성액 한 개, (W2) 공식 누적기성액 차분 한 개. 계약액×임의 공정률은 후보에서 제외한다.
- search_budget: 후보 최대 2개, window 1개, weight grid 없음. W1이 있으면 W1 우선; W2는 변경계약·누적값 정합 gate를 통과할 때만 허용한다.
- negative_controls: 계약일 총액 placebo, 수행지 label permutation, 공공만/민간만 coverage 진단, top-1 및 top-k 제거.
- spatial_concept: 수행지 기성 자체도 사업체 소재지 매출이 아니므로 contractor-establishment bridge가 없으면 성능평가를 금지한다.

## 각 route의 hard gate

- **공통 H1 outcome**: outcome 값 개봉 전 독립 actual/holdout, split, baseline, formula, stop rule을 hash로 동결한다. 독립 actual 0이면 numeric metric 0개다.
- **공통 H2 F41/F42**: 계약/사업자별 공식 KSIC 또는 등록업종으로 F41/F42를 분리한다. complement allocation 금지.
- **공통 H3 attribution**: `worksite_gu × contractor_establishment_gu × KSIC × period × amount` 공식 bridge 또는 독립적으로 검증된 귀속률이 있어야 한다.
- **공통 H4 vintage**: reference period, release/revision date, historical snapshot hash가 있어야 한다. current snapshot을 historical vintage로 부르지 않는다.
- **공통 H5 coverage**: 공공/민간, 건축/토목, 원/하도급, 대형사업별 모집단과 포착률·결측률을 보고하고 unexplained coverage gap이 없어야 한다.
- **공통 H6 reproducibility**: 원문, page response hash, PK semantics, source ledger, manifest, 재실행 명령이 보존되어야 한다.
- **R1-stage H7**: 포항 전체·구·법정동 partition에서 unique PK가 API total과 일치하고 조기 빈 page, 설명 없는 중복, schema mismatch가 0이어야 한다.
- **R1-stage H8**: permit/start/completion/cancel/change가 PK별 versioned history로 재구성되고, target cutoff 이후 알려진 상태를 사용하지 않아야 한다.
- **R1-stage H9**: F41 중 411 건축 coverage와 412 토목 누락률을 공식 분모로 보고한다. 토목 분모 미확보면 FAIL이다.
- **R1-earned H7**: 기간 기성액은 계약액·지급액과 구분되고 변경·취소·공동도급·원하도급 중복을 조정해야 한다.
- **R1-earned H8**: 공공조달만으로 민간을 대표하지 않는다. 공공+민간 전수 또는 공식 sector별 coverage/확대근거가 없으면 FAIL이다.
- **R1-earned H9**: Phase279와 같은 사업체 소재지·KSIC·연도 모집단으로 baseline을 재현할 수 있어야 한다.
- 현재 판정: 두 route 모두 H1/H3/H5가 미입증이고, stage route는 H7~H9, earned route는 H7~H9도 미입증이므로 performance route **FAIL**이다.

## 필요한 공식 데이터와 정확한 열

- BuildingHUB/event history: `mgmPmsrgstPk`, version/effective timestamp, `sigunguCd`, `bjdongCd`, `platPlc`, permit date, actual start date, use-approval/completion date, cancel flag/date/reason, change sequence/date, pre/post-change `totArea`, purpose code, deletion/closure status, created/modified timestamp.
- Pagination ledger: endpoint/query, requested rows, response page number, total count, actual item count, first/last PK, unique PK count, response hash, retry count, elapsed seconds, retrieval/release/revision timestamp.
- 공사실적: project/contract ID, worksite legal address/code, contractor and subcontractor stable ID, contractor establishment address/code, KSIC/registered trade, original/changed/cancelled contract amount and dates, period/cumulative workdone amount, progress basis/rate/as-of date, payment amount/date, original/subcontract/self-work flag, consortium share.
- Coverage: project universe count/value, observed count/value, public/private/PPP/foreign owner, building/civil/plant/landscape, new/repair/maintenance, missing/suppression flags, sampling weight if any.
- Outcome/bridge: reference year, general-gu code, KSIC revision/division, establishments, employees, sales, suppression flag, population scope, provisional/final flag, release/revision date, and secure `contractor establishment gu ↔ worksite gu` value matrix.
- 공식 요청 우선순위: 포항시·국토교통부에 versioned permit ledger와 민간 포함 공사대장/기성열, 국가데이터처에 사업체 소재지 매출의 복수연도 구×F41 actual 및 suppression metadata를 요청한다.

## 적용 가능한 학술·공식 레퍼런스

- 국가데이터처, 『건설업조사 통계정보보고서』: KSIC 41/42 세부 분류와 계약액·기성액 정의. https://kostat.go.kr/boardDownload.es?bid=12030&list_no=351178&seq=8
- 국가데이터처, 『건설경기동향조사 통계정보보고서』: 건축/토목, 공공/민간, 공사지, 수주·기성 정의. https://kostat.go.kr/boardDownload.es?bid=12030&list_no=351177&seq=8
- 국토교통부, 건축HUB 건축인허가정보 서비스 metadata(수정일 2026-07-10, 월간 갱신). https://www.data.go.kr/data/15136267/openapi.do
- 포항시, 현재시공중/사용승인시공건 metadata. https://www.data.go.kr/data/15080839/fileData.do ; https://www.data.go.kr/data/15048893/fileData.do
- 법제처, 건축법 제16조·제21조·제22조: 변경, 착공신고, 사용승인의 법적 단계. https://www.law.go.kr/법령/건축법
- Eurostat, *Manual on regional accounts methods*, DOI 10.2785/33649: 지역귀속과 top-down/bottom-up 방법 구분에 적용한다.
- Aitchison, *The Statistical Analysis of Compositional Data*, DOI 10.1111/j.2517-6161.1982.tb01195.x: 두 구 비중의 합 1 제약과 log-ratio 진단에 적용한다.
- source ledger 최소 필드: `source_id, agent, source_type, title, institution_or_authors, year, url_or_doi, accessed_at, reference_period, release_date, revision_date, historical_vintage_available, geography, industry_definition, claim_supported, limitations, local_file, sha256`.
- 현재 로컬 BuildingHUB row는 `data/research/pohang_source_registry.csv:10`에 source_id, URL, snapshot 한계, local SHA256이 있으나 Phase52 완전재수집 원문 ledger가 아니다. 나머지 웹 source는 local_file/SHA256 미확보이므로 route lock 전 원문 저장·hash가 필요하다.

## 반증 가능한 가설

- H-F41-separation: 독립 holdout에서 F41 전용 후보가 Phase279보다 개선되면서 F42 baseline을 바꾸지 않는다. F42까지 같은 방향으로 강제해야만 개선되면 반증된다.
- H-stage: 완전·versioned 자료의 start/active/completion 후보가 모든 holdout fold에서 baseline 대비 primary MAE를 낮추고 maximum degradation/top-1 제거 gate를 통과한다. 한 fold 실패 또는 대형 1건 제거 후 부호 반전이면 반증된다.
- H-earned: 공공+민간, 건축+토목의 기간 기성액 후보가 계약일 총액 placebo보다 안정적으로 holdout 오차를 낮춘다. 개선이 공공만·건축만 또는 특정 대형사업에만 의존하면 반증된다.
- H-attribution: 공식 수행지→사업체소재지 bridge 적용 후 결과가 단순 수행지 share보다 안정적이다. bridge 전후 순위가 크게 바뀌거나 외지 업체 금액이 집중되면 수행지 shortcut이 반증된다.
- H-vintage: cutoff 당시 이용 가능 자료만 재현한 결과가 current snapshot 복원 결과와 실질적으로 같다. 취소·변경·후행승인 제거로 후보 선택이 바뀌면 current snapshot의 historical 사용은 반증된다.

## 권고: go / conditional / no-go

**no-go (현 증거의 performance route), conditional reopen (공식 데이터 gate 충족 시).** Phase52 완전 재수집은 데이터품질·영향감사로 진행할 가치가 있으나, 이전 발견값을 재검증 성능으로 승격해서는 안 된다. F41/F42 분리, 취소·변경 historical vintage, 토목과 민간 coverage, 수행지→사업체 소재지 bridge, 독립 outcome을 모두 확보하기 전에는 숫자 성능을 만들거나 Phase279/final cube를 변경하지 않는다. 우선순위는 R1-F41-worksite-earned-amount이며, 그 열이 공식적으로 확보되지 않으면 R1-stage는 제한적 구조 진단으로만 종료한다.
