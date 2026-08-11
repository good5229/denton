# 역할

Agent G (alternative-route scout)로서 F41/F37을 반복하지 않고, 허용된 KSIC 중분류 70·14·30·61·71 안에서 포항 남구·북구 × 중분류 × 연간 **사업체 소재지 매출비중**을 위한 직접 활동지표 경로를 outcome-blind로 선별했다. 이 메모는 target outcome 셀의 값·오차·성능을 열거나 보고하지 않는다. `PASS`는 원문 schema, historical vintage, 공간귀속, 그리고 독립 actual이 모두 확인된 경우에만 부여한다.

## 확인한 사실

다음은 **사실**이다.

| 허용 sector | 공식 source에서 확인한 후보 지표 | 공간 단서 | historical vintage | independent actual availability | Round 0 결론 |
| --- | --- | --- | --- | --- | --- |
| 30 자동차 및 트레일러 제조업 | KICOX FactoryOn 공장등록/필지: 공장관리번호, 주소, 주생산품, 공장·용지면적 | 주소·법정동코드로 공장 소재지는 재현 가능 | 공개 명세는 시간범위를 제시하지 않고 실시간 등록 정보라고 설명 | PASS 아님 | 현재 snapshot·검색조건 제약으로 연도별 직접 생산/출하 지표가 아님 |
| 70 연구개발업 | NTIS 국가R&D 과제·수행기관 R&D 현황: 과제 및 수행기관 메타정보, 연구비 관련 서비스 | 수행기관 소재지와 과제 수행지의 동일성은 확인되지 않음 | 과제연도 자체는 후보이나 API/다운로드는 회원·소속기관/신청 절차가 있음 | PASS 아님 | 국가R&D 기술분류·기관 정보는 KSIC 70 사업체 매출 및 수행지 귀속을 보장하지 않음 |
| 71 전문서비스업 | 조달청 나라장터 입찰공고: 용역 공고, 기초금액, 공고·참가가능지역 등 | 공고/발주·입찰의 지역은 용역 실제 수행지 또는 공급자 사업체 소재지가 아님 | 포털 metadata상 장기 시간범위는 있으나 입찰공고(계약·검수 아님) | PASS 아님 | KSIC 71 식별과 실제 수행지 금액·전수 coverage가 없어 대안 route로 승격 불가 |

추가 **사실**: 저장소의 Phase279 입력은 포항 단일 시점의 구별 매출 share를 계산에 사용한 산출물이며, 독립 city-year holdout 또는 새로운 official actual registry를 제공하지 않는다. 따라서 기존 파일의 존재는 H1 `outcome` PASS 근거가 아니다.

추가 **추론**: 14 의복 제조업과 61 우편·통신업은 이 짧은 source audit에서 산업·공간·시점을 동시에 직접 측정하는 공식 지표를 찾지 못했다. 14는 공장등록만으로 생산·출하를 대체할 수 없고, 61의 가입자·트래픽·기지국은 서비스 제공 사업체의 매출 소재지와 개념적으로 다르다. 이들은 proposal로 올리지 않았다.

### source ledger

아래 ledger는 조회한 공식 원문/metadata만 기록한다. `not retrieved`는 원문파일을 내려받지 않았으므로 local hash가 없다는 뜻이며, 가용성 PASS가 아니다. accessed_at은 KST이다.

| source_id | agent | source_type | title | institution_or_authors | year | url_or_doi | accessed_at | reference_period | release_date | revision_date | historical_vintage_available | geography | industry_definition | claim_supported | limitations | local_file | sha256 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G-01 | G | official OpenAPI metadata | 공장등록필지정보조회서비스 | 한국산업단지공단 | 2023 (metadata 수정) | https://www.data.go.kr/data/15087615/openapi.do | 2026-08-11 | metadata에 시간범위 미기재; 실시간 등록 설명 | 2021-09-08 | 2023-12-07 | **No evidence** | 주소·법정동 코드 기반 공장 소재 | 주생산품 텍스트; KSIC 중분류 보장 아님 | 주소·면적·공장관리번호 제공 및 current-snapshot 한계 | 회사명 필수 검색, 요청 키 필요, 연도별 snapshot/생산·출하액 부재 | not retrieved | N/A |
| G-02 | G | official OpenAPI metadata/policy | NTIS OpenAPI 및 공개·개방 정책 | NTIS / 과학기술정보통신부 계열 | 2021– | https://www.ntis.go.kr/rndopen/api/mng/apiMain.do ; https://www.ntis.go.kr/ThRnDOpenSharePolicy.do | 2026-08-11 | 과제·수행기관 서비스별 | not stated | not stated | **Unverified** | 기관/과제 metadata의 지역 필드 존재 여부는 schema 추출 필요 | 국가R&D 기술분류, KSIC 70과 별도 | 과제검색·수행기관 R&D현황 서비스가 존재함 | 신청자 소속기관 등록·로그인 요구; 수행지·KSIC·재현 가능한 historical export 미검증 | not retrieved | N/A |
| G-03 | G | official OpenAPI metadata | 나라장터 입찰공고정보서비스 | 조달청 | 2026 (metadata 수정) | https://www.data.go.kr/data/15129394/openapi.do | 2026-08-11 | 1995-10–2025-01 (portal metadata) | 2024-07-02 | 2026-06-29 | **Unverified** for immutable annual extract | nationwide | 업무구분(물품/용역/공사 등), KSIC 71 아님 | 입찰공고·기초금액·참가가능지역 서비스 존재 | 입찰은 계약·검수·실제 수행지·공급자 매출이 아니며 key/API schema 추출 전 | not retrieved | N/A |
| G-04 | G | official statistical table reference | 경제총조사, table `DT_1KI1510_10` | 통계청 KOSIS | 2015 | https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1KI1510_10 | 2026-08-11 (local registry/URL only; target cells not opened) | 2015 | unverified | unverified | **Unverified** for all candidate city×general-gu×sector cells | local administrative units subject to table schema | KSIC revision in table must be verified | an official historical sales-table lead exists | city/gu coverage, T30 availability, suppression, definition equivalence and release vintage not schema-verified in this audit | `data/raw/phase42_pohang_2015_all_ksic.json` (pre-existing; not opened for outcome cells) | not computed |

## 확인하지 못한 사실

다음은 모두 **미확인**이며, 하나라도 미확인인 상태에서는 PASS가 아니다.

1. 70·14·30·61·71 각각에 대해 포항 및 사전 분리 비교도시의 `연도 × 일반구 코드 × KSIC 중분류 × 매출액` official actual이 비밀보호 없이 최소 2 city-year 존재하는지. KOSIS table lead는 있지만 target cells, 정의, coverage를 열지 않았다.
2. 30에서 `연도별` 공장별 생산액 또는 출하액, KSIC 중분류, 공장 소재 일반구, release/revision date를 함께 제공하는 official immutable vintage가 있는지.
3. 70에서 NTIS 수행기관 주소가 실제 R&D 수행지이며, 과제의 과학기술분류/수행기관 유형을 KSIC 70 사업체로 손실 없이 연결할 수 있는지.
4. 71에서 나라장터가 계약·검수액, 공급자 사업체 일반구, 실제 용역 수행 일반구, KSIC 71을 동시에 담은 전수 historical extract를 제공하는지.
5. 14의 생산·출하·종사자와 61의 우편물량/가입자/트래픽/기지국이 사업체 소재지 매출과 같은 모집단·공간개념인지. 현재 이는 **unverified**가 아니라 개념불일치 위험이다.

## 현재 실험설계의 가장 큰 위험 3개

1. **독립 actual 부재를 proxy 가용성으로 오인할 위험.** 단일 포항 snapshot 또는 이미 알려진 cell은 H1 independent outcome이 아니다. actual schema를 outcome-blind로 확인하고 city/year split을 lock하기 전에는 candidate formula를 만들지 않는다.
2. **주소·발주지역을 매출 귀속으로 바꾸는 위험.** 공장 소재지는 C30 생산거점일 수 있어도 연도별 생산/출하액이 아니며, NTIS 기관주소·나라장터 공고지역은 각각 수행지·공급자 사업체 소재지와 다르다. 임의 geocoding 또는 주소 100% 귀속은 H6 FAIL이다.
3. **current/revised feed를 historical vintage로 부르는 위험.** 실시간 공장등록 또는 재발행된 API 응답은 과거의 관측가능 정보집합을 재현하지 않는다. reference period, retrieval/release/revision date, immutable raw hash가 없으면 H5/H10 FAIL이다.

## 제안 route 최대 2개

**제안 0개 (no-route).** 아래 두 개는 유망해 보이는 source family를 반증하기 위해 적은 *screened, gate-failed route*이지 registry proposal 또는 실행 후보가 아니다. 세 번째 sector는 71로 screen했으나 같은 이유로 proposal화하지 않았다.

| screened ID | sector | 지표 family | 왜 잠정적으로 직접적일 수 있었는가 | 현재 탈락 이유 |
| --- | --- | --- | --- | --- |
| G-S30 | 30 | 연도별 공장 단위 생산/출하액 + KSIC + 소재 일반구 | 생산지표는 제조업 사업체 활동과 가장 가까운 후보 | 확인된 FactoryOn은 실시간 등록/주소·면적 계열이며 historical production/shipments와 independent actual PASS가 없다 |
| G-S70 | 70 | NTIS 연도별 연구비 + 실제 수행지 + 수행기관 KSIC | R&D 수행액은 R&D업의 활동 후보일 수 있음 | 기관주소≠수행지, 국가R&D 분류≠KSIC 70, reproducible extract와 independent actual PASS가 없다 |

## 각 route의 hard gate

H1–H10은 Phase287 contract의 outcome, blindness, geography, industry, temporal, attribution, coverage, baseline, controls, reproducibility 순서다. `FAIL`은 performance route에서 제거한다; `UNVERIFIED`도 PASS가 아니므로 이번 Round 0에서는 go를 허용하지 않는다.

| gate | G-S30 (C30) | G-S70 (M70) | 근거/판정 |
| --- | --- | --- | --- |
| H1 outcome | FAIL | FAIL | sector×general-gu×year independent actual availability PASS가 확인되지 않음 |
| H2 blindness | CONDITIONAL | CONDITIONAL | actual schema가 PASS되기 전 route·split·formula를 lock할 수는 있으나 현재 H1 FAIL |
| H3 geography | CONDITIONAL | FAIL | C30 공장 주소는 위치 단서이나 연도별 full coverage 미확인; NTIS 기관주소가 수행지가 아님 |
| H4 industry | CONDITIONAL | FAIL | C30은 공식 KSIC field가 있는 historical source가 추가로 필요; NTIS 기술분류는 KSIC 70이 아님 |
| H5 temporal | FAIL | UNVERIFIED | FactoryOn은 historical snapshot 증거 없음; NTIS annual/as-of extract가 immutable인지 미확인 |
| H6 attribution | CONDITIONAL | FAIL | 공장 소재지→생산귀속은 생산/출하 열이 있을 때만 검증 가능; 기관주소 귀속 금지 |
| H7 coverage | FAIL | UNVERIFIED | 회사명 검색·current registry라 C30 대형사업/결측 coverage 산정 불가; NTIS scope 확인 필요 |
| H8 baseline | UNVERIFIED | UNVERIFIED | 동일 모집단에서 Phase279 baseline 재현·정의 bridge 미완료 |
| H9 controls | UNVERIFIED | UNVERIFIED | PASS data가 생긴 뒤에만 pre-registered permutation/placebo 가능 |
| H10 reproducibility | FAIL | FAIL | immutable raw annual files/hash/manifest가 없음; NTIS는 access workflow도 남음 |
| **실행 판정** | **NO-GO** | **NO-GO** | H1을 포함한 하나 이상의 execution hard gate FAIL |

71의 나라장터 family는 H1 FAIL, H4 FAIL, H6 FAIL, H8–H10 UNVERIFIED이다. 공고기초금액을 KSIC 71 매출 또는 실제 용역 수행지 금액으로 변환하지 않는다. 14·61은 direct-indicator source를 확인하지 못해 hard-gate table에 올리지 않았다.

## 필요한 공식 데이터와 정확한 열

아래는 새 route를 **검토조차** 재개하기 위한 official-data request/schema다. 값은 이 메모에서 요구·열람하지 않는다.

| 목적 | 필수 기관/자료 | 반드시 필요한 열 | hard gate |
| --- | --- | --- | --- |
| 모든 sector의 independent actual | 통계청/KOSIS 또는 원조사 제공기관의 공개·허가 extract | `reference_year`, `city_code`, `general_gu_code`, `ksic_revision`, `ksic_division_code`, `establishments`, `employees`, `sales`, `suppression_flag`, `population_frame`, `provisional_final_flag`, `release_date`, `revision_date`, `vintage_id` | H1, H3, H4, H5, H10 |
| C30 직접지표 | 한국산업단지공단/산업부의 연도별 공장 생산·출하 micro/aggregate | `reference_year`, `factory_id`, `ksic_code`, `production_value`, `shipment_value`, `employee_count`, `factory_address_code`, `general_gu_code`, `opening_or_closure_date`, `source_release_date`, `revision_date`, `snapshot_id` | H3–H7, H10 |
| M70 직접지표 | NTIS 또는 법정 R&D 관리기관의 과제-level reproducible extract | `reference_year`, `project_id`, `executing_institution_id`, `actual_performance_site_code`, `r_and_d_expenditure`, `institution_ksic_code`, `project_status`, `release_date`, `revision_date`, `vintage_id` | H3–H7, H10 |
| M71 직접지표 | 조달청 계약·검수 및 수행지 자료(공고가 아닌 contract/performance) | `contract_id`, `contract_year`, `supplier_business_id`, `supplier_general_gu_code`, `actual_performance_site_code`, `final_inspection_amount`, `service_classification`, `supplier_ksic_code`, `contract_status`, `release_date`, `revision_date`, `vintage_id` | H3–H7, H10 |
| 14·61 재개 판정 | 제조업 생산/출하 또는 우편·통신 사업체 활동의 official annual extract | 공통 actual 열 + 각각 `shipment_value` 또는 `postal_volume/subscriber_or_traffic`와 **사업체 KSIC·actual service/business location** | H4–H7 |

## 적용 가능한 학술·공식 레퍼런스

공식 원문에 한정한다. 아래는 성능 근거가 아니라 정의·제공범위·재현성 판단의 근거다.

- [한국산업단지공단 공장등록필지정보조회서비스](https://www.data.go.kr/data/15087615/openapi.do): 공장관리번호·주소·면적과 실시간 등록 설명을 제공하지만 시간범위를 명시하지 않는다.
- [NTIS OpenAPI](https://www.ntis.go.kr/rndopen/api/mng/apiMain.do) 및 [NTIS 공개·개방 정책](https://www.ntis.go.kr/ThRnDOpenSharePolicy.do): 전체용 과제/수행기관 service의 존재와 이용·다운로드 조건을 명시한다.
- [조달청 나라장터 입찰공고정보서비스](https://www.data.go.kr/data/15129394/openapi.do): 물품·용역·공사별 입찰공고, 기초금액, 참가가능지역을 제공한다고 명시한다. 이는 계약·검수·수행지 source가 아니다.
- [통계청 KOSIS 경제총조사 table `DT_1KI1510_10`](https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1KI1510_10): historical sales actual의 공식 discovery lead다. 이 audit에서는 cell/value를 열지 않았으며 full schema·suppression·정의동등성은 별도 검증 대상이다.

## 반증 가능한 가설

1. **H-C30:** outcome을 열기 전에 동결한 C30 공장 `shipment_value`의 일반구 share는 같은 reference year의 사업체 소재 C30 매출 share에 대해 Phase279 baseline보다 사전등록 지표에서 개선한다. **반증:** official annual shipment/KSIC/site extract 또는 independent actual 2 city-year를 확보하지 못하면 data-availability 수준에서 기각; 확보 후 holdout에서 비개선이면 performance 수준에서 기각한다.
2. **H-M70:** 실제 수행지와 KSIC 70이 확인된 NTIS R&D expenditure share는 사업체 소재 M70 매출 share의 공간차이를 설명한다. **반증:** 기관주소와 수행지가 다르거나 KSIC bridge가 불가능하면 attribution/industry gate에서 기각; PASS data 후 preregistered holdout에서 비개선이면 기각한다.
3. **H-M71:** actual performance-site final-inspection amount를 KSIC 71 공급자에 연결할 수 있을 때만 그 share를 M71 직접지표로 쓸 수 있다. **반증:** 공개자료가 공고/입찰·발주지역만 제공하면 route는 실행 전 기각이다.

## 권고: go / conditional / no-go

**NO-GO.** 독립 actual availability PASS가 하나도 없고, screened source들은 각각 historical vintage, KSIC bridge, 실제 공간귀속 또는 reproducibility gate를 충족하지 못한다. 따라서 alternative route를 registry proposal로 추가하거나 formula·weight·performance metric을 만들지 않는다.

재개는 (a) 특정 sector에 대해 independent actual이 먼저 schema-only로 PASS, (b) 위 표의 직접지표 열과 official spatial attribution이 immutable annual vintage로 확보, (c) 도시/연도 split·baseline·negative control·stop rule을 outcome 값 전 hash-lock, (d) Sol이 단 하나의 route를 선택할 때에만 가능하다. 그 전에는 기존 Phase279/final cube를 변경하지 않는다.
