# 역할

Agent D — regional_accounts_methodologist. 이 메모는 다른 Phase287 agent memo를 보지 않은 Round 0 독립 감사다. 대상은 `일반구 × KSIC 중분류 × 연간 사업체 매출액`의 2-part 지역비중이며, target cell의 actual 값은 열람·기록하지 않았다. 판단 범위는 생산경계, 통계단위, 공간귀속, regionalisation 방식, 조성자료(composition) 제약 및 개념적 veto다.

판정 기준은 다음과 같다.

- **bottom-up**: 원하는 변수를 지역의 사업체/지역 KAU(local KAU)에서 직접 관측해 합산한다.
- **pseudo-bottom-up**: 다지역 기업의 기업·KAU 자료를, 해당 기업의 지역 사업체와 연결된 지표로 먼저 지역 사업체에 배분한 뒤 합산한다.
- **top-down**: 상위지역 총계를 지역지표 비율로 배분한다. 지역 사업체가 지표 생성의 통계단위가 아니면 pseudo-bottom-up이 아니다.
- **production-boundary gate**: target과 indicator가 같은 경제적 거래, 산업, 통계단위, 공간귀속, 기준기간을 측정해야 “직접지표”다. 일부만 맞으면 구조/시간 proxy이고, 합계제약이나 Denton 보정은 이 불일치를 고치지 못한다.

## 확인한 사실

1. **현재 후보의 regionalisation 성격**

   - 시×산업 총계에 건축인허가 연면적 비중 또는 하수량 비중을 곱해 남·북구를 나누는 방식은 **top-down**이다. permit record나 처리시설 record가 target인 사업체 매출의 지역 KAU 관측치가 아니므로 pseudo-bottom-up으로 부를 수 없다.
   - Eurostat는 pure bottom-up을 우선하고, 다지역 기업에는 pseudo-bottom-up을 권하며, 신뢰할 지역 KAU 정보가 없을 때에만 top-down을 쓰되 지표 적합성을 중점 심사하도록 한다.
   - IMF Chapter 6의 Denton/benchmarking은 같은 target의 저빈도 benchmark와 관련 고빈도 indicator를 시간적으로 일치시키는 절차다. 공간비중 정규화나 Denton 제약 충족은 indicator의 산업·공간·생산경계 타당성 증거가 아니다.

2. **매출과 GVA는 같은 target이 아니다**

   - 사업체 매출/turnover는 산출 관련 변수지만 GVA가 아니다. GVA는 output에서 intermediate consumption을 뺀 개념이다. 따라서 매출비중에 대한 독립검증이 성공하더라도 “GVA 정확도”로 확장할 수 없고, 물리량 proxy만으로는 “매출 정확도”도 주장할 수 없다.
   - 전국사업체조사 공식 품질문서는 통계단위를 사업체로 두고 소재지·사업종류·종사자수·매출액을 기본항목으로 제시한다. 이는 사업체 소재지 매출 target과 직접 연결되는 공식 bottom-up 후보지만, 공개 공표범위와 제한접근 집계범위는 별도 확인이 필요하다.

3. **F41 건축인허가 후보의 개념 판정 — methodology veto**

   - 건축HUB는 건축인허가·대지·동·층·면적 등 행정 record를 제공한다. 공개 설명에는 시공자 사업체, 당해연도 매출, 공정률·기성액, 현장사무소 존속기간이 target과 연결되는 자료라고 명시돼 있지 않다.
   - Eurostat regional accounts에서 건설은 예외적으로 장기간 현장을 별도 local KAU로 볼 수 있지만, 공사기간이 1년 미만이면 생산을 모기업 local unit의 거주지에 배분한다. 또한 건축현장은 본사 소재지와 다른 지역에 있을 수 있고, 하도급·컨소시엄·건축/토목의 생산과정이 다르다.
   - 따라서 permit/start/completion floor area는 **수행지의 건축활동에 관한 구조·시간 proxy**이지 사업체 소재지 F41 매출의 직접지표가 아니다. 시공자-사업체-현장 연결, 현장기간, 당해연도 기성/매출, 건축·토목 및 주계약/하도급 구분 없이 이를 매출 또는 GVA 정확도로 해석하는 데 **veto**한다. 완전 재수집은 입력 품질을 회복할 뿐 이 veto를 해소하지 않는다.

4. **F37 하수 후보의 개념 판정 — methodology veto**

   - 공식 공개 파일은 처리시설의 소재지, 용량, 실제 유입량·방류량 등 시설 운영 물리량을 제공한다. 시설 소재지는 처리시설 위치이고, service polygon/fraction은 하수 발생·수요의 공간이다.
   - Eurostat regional accounts의 일반 원칙은 생산 거래를 생산단위의 거주지에 귀속한다. 같은 manual의 water supply 사례도 소비자 지역이 아니라 local producer·ancillary unit·head office 귀속을 요구한다. 그러므로 F37의 공식 service area가 확보되어도 그것은 소비/발생지 귀속을 개선할 뿐, 생산자 사업체 소재지 매출 귀속을 자동으로 제공하지 않는다.
   - 시설 처리량은 **시설 운영의 직접 물리활동 지표**, service fraction은 **수요/발생지 구조지표**지만, 둘 다 사업체 소재지 매출의 직접지표는 아니다. operator/local-unit 매출과 시설의 공식 연결 없이 F37 매출 또는 GVA 정확도로 주장하는 데 **veto**한다. 시설주소 100% 귀속에도 별도로 veto한다.

5. **남·북구 2-part composition의 통계적 한계 — methodology veto**

   - 각 산업×연도×도시에서 `(남구 share, 북구 share)`는 합계 1인 하나의 composition이며 자유도는 1이다. 한쪽 오차는 다른 쪽 오차의 부호만 반대이고 절대값은 같다.
   - 두 구 cell을 독립 관측치 2개처럼 세어 표본수, 유의성 또는 개선 cell 수를 부풀리는 데 **veto**한다. 2-part MAE를 양쪽 cell에 반복 보고할 수는 있어도 effective sample size는 독립 composition 수다.
   - 모델은 한쪽 share의 logit 또는 `log(남구/북구)` 같은 1개 log-ratio 좌표를 우선하고 inverse transform으로 합계 1을 보장해야 한다. 0 share 처리 규칙은 outcome 이전에 고정해야 한다. primary loss는 composition당 한 번 계산하고, uncertainty/holdout은 구 cell이 아니라 독립 city-year(필요시 sector cluster)를 단위로 삼아야 한다.

## 확인하지 못한 사실

- 제한접근 전국사업체조사/경제총조사/SBR에서 **동일 vintage의 일반구×KSIC 중분류×연간 사업체 매출**을 독립 city-year에 대해 실제 제공하는지, 그리고 비밀보호 뒤에도 필요한 모집단을 유지하는지 확인하지 못했다. KOSIS의 2022년 답변과 2025년 답변은 접근경로·제공 상세도 설명이 달라 최신 MDIS/RAS/SDC 계약을 서면 확인해야 한다.
- 전국사업체조사 등록기반 매출이 다사업체 기업의 총매출을 각 사업체에 어떤 규칙으로 배분·대체하는지, 사업체별 직접 응답인지, 행정자료 추정인지, imputation flag와 variance가 이용자 파일에 포함되는지 확인하지 못했다.
- BuildingHUB에서 시공자 식별자, 시공자 사업체 소재지, 현장사무소 존속기간, 주계약/하도급, 당해연도 계약·기성액을 공식적으로 연계할 수 있는지 확인하지 못했다.
- F37에서 operator enterprise/local-unit와 시설, service polygon, 실제 구별 유입, 매출·보조금·비시장 산출을 같은 reference year로 연결하는 공식 자료를 확인하지 못했다.
- 현재 snapshot으로 복원한 event history가 각 과거 예측시점에 실제 이용 가능했던 release vintage와 같은지 확인하지 못했다.

## 현재 실험설계의 가장 큰 위험 3개

1. **생산경계·공간단위 바꿔치기**: 수행지 permit 또는 발생지 service area를 생산자 사업체 소재지 매출로 바꾸어 해석하면, 높은 상관이나 낮은 오차가 나와도 경제적 메커니즘은 확인되지 않는다.
2. **closure가 만든 가짜 증거**: 두 share를 독립 cell로 평가하고 합계 1 보정을 정확성으로 해석하면 pseudo-replication, singular covariance, 개선건수 중복이 발생한다.
3. **회계 정합성과 측정 타당성의 혼동**: top-down/Denton/reconciliation은 총합을 보존하지만 잘못된 indicator, suppression bias, current-vintage leakage, 다지역 기업 귀속오류를 교정하지 못한다.

## 제안 route 최대 2개

### Route D1 — 공식 사업체 매출 bottom-up benchmark

전국사업체조사·경제총조사·SBR의 제한접근 자료를 이용해 사업체 소재 일반구×KSIC 중분류×연도 매출을 직접 합산한다. 이는 proxy 후보가 아니라 target benchmark 확보 route다. 공개표 숫자가 아니라 schema·접근승인·집계계약을 먼저 고정한다.

### Route D2 — unit-linked pseudo-bottom-up 생산단위 bridge

다지역 기업에 한해 enterprise/KAU 총매출을 공식 local-unit 연결자료로 사업체에 배분한다. F41은 `시공자 사업체 ↔ 현장 ↔ 당해연도 기성/매출 ↔ 현장기간`이 있어야 하며, F37은 `operator local unit ↔ 시설 ↔ local-unit 매출/산출`이 있어야 한다. permit 면적 또는 service fraction만으로는 이 route가 성립하지 않는다. 현 target에서 F37 service-area 배분 자체는 route에서 제외한다.

## 각 route의 hard gate

### Route D1

- H1 통계단위: 매출이 enterprise 본사 총액이 아니라 사업체/local unit 관측 또는 공식 배분액이어야 한다.
- H2 공간: 기준연도 행정구역코드로 일반구를 식별하고 주소변경·경계변경 규칙이 있어야 한다.
- H3 산업: KSIC revision·주산업 판정·중분류 crosswalk가 전 연도와 baseline에 동일해야 한다.
- H4 측정: 매출 정의, 단위, 기준기간, 부가세/내부거래 처리, 직접응답/행정대체/imputation을 구분해야 한다.
- H5 비밀보호: suppression을 0으로 보거나 보간하지 않고, 두 구 합 및 공표 가능한 상위총계와 재현 가능하게 대조해야 한다.
- H6 독립성: outcome을 열기 전에 도시·연도·모집단·split을 동결하고 독립 city-year 최소 요건을 충족해야 한다.
- H7 vintage: release/revision date와 당시 이용 가능 snapshot을 보존해야 한다.

**현재 상태: conditional/UNKNOWN.** D1 계약과 접근성이 확인되기 전 numeric performance는 금지한다.

### Route D2

- H1 unit linkage: 공식 비식별 enterprise_id, establishment_id, project/facility_id 연결과 coverage가 있어야 한다.
- H2 production boundary: 배분변수는 동일 산업·동일 회계기간의 매출/산출 구성요소여야 하며 permit 면적·시설 처리량 단독은 FAIL이다.
- H3 spatial attribution: F41은 1년 이상 현장 local KAU와 단기공사 모기업 local unit을 구분하고, F37은 소비 service area가 아니라 producer local unit을 귀속해야 한다.
- H4 completeness: 다지역 대기업, 하도급/컨소시엄, 건축·토목, head office/ancillary unit, 비시장·보조금 활동의 coverage를 보고해야 한다.
- H5 independent benchmark: D1과 독립 holdout이 존재하고 route·weight·window는 actual 개봉 전에 동결되어야 한다.
- H6 falsification: spatial permutation, future-placebo, 대형현장 제거, randomized mapping을 통과해야 한다.

**현재 상태: F41은 BuildingHUB 단독으로 FAIL, F37은 시설/service-area 자료 단독으로 FAIL.** 공식 unit-linked monetary bridge가 새로 확보될 때만 재심한다.

## 필요한 공식 데이터와 정확한 열

아래는 기관에 요청할 납품 계약의 정확한 열 이름이다. 원기관 열명과 다르면 1:1 mapping dictionary를 함께 받아야 한다.

- **공통 bottom-up outcome**: `reference_year`, `establishment_id_hash`, `enterprise_id_hash`, `establishment_type`, `establishment_admin_district_code`, `address_reference_date`, `ksic_revision`, `ksic_5digit_code`, `primary_activity_flag`, `annual_sales_amount`, `sales_unit`, `sales_definition_code`, `sales_period_start`, `sales_period_end`, `vat_treatment`, `intra_enterprise_transaction_treatment`, `observation_source`, `survey_weight`, `coverage_flag`, `imputation_flag`, `imputation_method`, `confidentiality_flag`, `provisional_final_flag`, `release_date`, `revision_date`.
- **F41 bridge**: `project_id`, `permit_pk`, `site_admin_district_code`, `contractor_enterprise_id_hash`, `contractor_establishment_id_hash`, `contractor_ksic_code`, `contractor_role`, `building_civil_flag`, `permit_date`, `start_date`, `completion_date`, `cancel_change_status`, `cancel_change_date`, `site_office_start_date`, `site_office_end_date`, `contract_total_amount`, `current_year_progress_amount`, `current_year_work_done_amount`, `reference_year`, `source_release_date`, `source_revision_date`.
- **F37 bridge**: `facility_id`, `operator_enterprise_id_hash`, `operator_establishment_id_hash`, `operator_ksic_code`, `producer_admin_district_code`, `facility_admin_district_code`, `service_area_polygon_version`, `service_area_district_code`, `facility_year_district_fraction`, `fraction_basis`, `annual_actual_inflow`, `annual_discharge`, `interdistrict_inflow`, `interdistrict_outflow`, `local_unit_operating_revenue`, `subsidy_amount`, `market_nonmarket_flag`, `reference_year`, `source_release_date`, `source_revision_date`.

## 적용 가능한 학술·공식 레퍼런스

### 적용 요약

- Eurostat regional accounts manual은 local KAU, residence, 건설현장 예외, bottom-up/pseudo-bottom-up/top-down 우선순위를 직접 적용할 수 있다. 다만 EU의 ESA/NACE 규칙을 한국 KSIC와 자동 동일시해서는 안 된다.
- IMF QNA Chapter 6은 benchmarking이 indicator 움직임을 보존하면서 benchmark 총계에 맞추는 도구임을 보여준다. 이 실험에는 “제약 충족이 개념 일치를 증명하지 않는다”는 한계가 핵심이며, 공간배분 자체의 권위 규칙은 아니다.
- Aitchison은 합계 1 share를 simplex의 상대정보로 취급해야 한다는 근거다. 2-part에서는 독립 좌표가 하나뿐이라는 설계로 적용한다.
- Rao & Molina는 소지역 간접추정에 model uncertainty와 precision 평가가 필요하다는 근거다. 작은 지역 표본을 늘려 보이거나 정의가 다른 proxy를 정당화하는 근거로 쓸 수 없다.

### Source ledger

모든 URL은 직접 확인했으며 `accessed_at`은 KST(UTC+09:00)다. 웹 원문을 별도 저장하지 않아 `local_file`은 `none`, `sha256`은 `not_computed`다.

| source_id | agent | source_type | title | institution_or_authors | year | url_or_doi | accessed_at | reference_period | release_date | revision_date | historical_vintage_available | geography | industry_definition | claim_supported | limitations | local_file | sha256 |
|---|---|---|---|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| D-S01 | D | official manual | Manual on regional accounts methods, 2013 edition | Eurostat | 2013 | https://ec.europa.eu/eurostat/documents/3859598/5937641/KS-GQ-13-001-EN.PDF.pdf/7114fba9-1a3f-43df-b028-e97232b6bac5?t=1414783024000 ; DOI 10.2785/33649 | 2026-08-11T12:29:28+09:00 | conceptual | 2014-01-24 | none stated | N/A | EU regions | NACE Rev.2 | local KAU, residence, regionalisation methods, construction and utilities allocation | ESA/NACE guidance; Korean target에 직접 법적 적용되지 않음 | none | not_computed |
| D-S02 | D | official manual | Quarterly National Accounts Manual 2017, Ch.6 Benchmarking and Reconciliation | IMF | 2017 | https://www.elibrary.imf.org/display/book/9781475589870/ch006.xml | 2026-08-11T12:29:28+09:00 | quarterly/annual conceptual | 2018-11-06 print publication | none stated | N/A | national | national accounts aggregates | Denton preserves indicator movement under annual constraints; indicator quality remains prerequisite | temporal benchmarking, not spatial attribution | none | not_computed |
| D-S03 | D | official standard | System of National Accounts 2008 | UN, EC, IMF, OECD, World Bank | 2009 | https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf | 2026-08-11T12:29:28+09:00 | conceptual | 2009 | none stated | N/A | international | ISIC/production accounts | GVA and production-account boundary | not a Korean microdata access guide | none | not_computed |
| D-S04 | D | official metadata report | 전국사업체조사 통계정보보고서 | 통계청 | 2023 | https://sri.kostat.go.kr/boardDownload.es?bid=12030&list_no=434429&seq=1 | 2026-08-11T12:29:28+09:00 | annual establishments | 2023-12 | report page currently reflects later survey context | document snapshot only | Korea, address-based establishments | KSIC; 19 industries excluding stated sections | statistical unit, location, sales item, registration-based break, confidentiality | exact restricted microdata allocation/imputation fields unverified | none | not_computed |
| D-S05 | D | official Q&A | 전국사업체조사 세세분류 매출액 | KOSIS/통계청 | 2025 | https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=24361 | 2026-08-11T12:29:28+09:00 | current availability statement | 2025-08-20 | none stated | no | Korea | KSIC publication detail | public vs RAS/SDC availability limitation | Q&A, not a signed data contract; 일반구×중분류 제공을 확인하지 않음 | none | not_computed |
| D-S10 | D | official Q&A | 국내 원예 시장 매출액 자료 | KOSIS/통계청 | 2022 | https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=18751 | 2026-08-11T12:29:28+09:00 | availability statement at answer date | 2022-09-22 | none stated | no | Korea | KSIC publication/microdata detail | 당시 MDIS의 시군구×산업세세분류 직접 집계 안내 | 2025 답변과 접근범위 설명이 달라 최신 계약 확인 필요 | none | not_computed |
| D-S06 | D | official API metadata | 국토교통부_건축HUB_건축인허가정보 서비스 | 국토교통부 | 2026 | https://www.data.go.kr/data/15136267/openapi.do | 2026-08-11T12:29:28+09:00 | current API snapshot | 2024-09-11 | 2026-07-10 | not established | Korea, permit/site records | building permit attributes, not KSIC sales | available permit/building/site attributes and PK change | contractor sales, progress amount, historical release vintage not established | none | not_computed |
| D-S07 | D | official file metadata | 한국환경공단_공공하수처리시설 현황 | 한국환경공단 | 2024 | https://www.data.go.kr/data/3073222/fileData.do | 2026-08-11T12:29:28+09:00 | 2024 facility status | annual file labelled 2024-12-31 | page current at access | periodic files listed; original-vintage equivalence unverified | Korea, facility location | sewerage facility operations | location, capacity, inflow/discharge are facility physical measures | no service-origin fraction or producer local-unit sales linkage shown | none | not_computed |
| D-S08 | D | peer-reviewed article | The Statistical Analysis of Compositional Data | J. Aitchison | 1982 | https://doi.org/10.1111/j.2517-6161.1982.tb01195.x | 2026-08-11T12:29:28+09:00 | conceptual | 1982-01 | none | N/A | general | N/A | simplex and transformed analysis for proportions of a whole | zero handling and this experiment's loss must still be preregistered | none | not_computed |
| D-S09 | D | academic monograph | Small Area Estimation, 2nd ed. | J.N.K. Rao; Isabel Molina | 2015 | https://doi.org/10.1002/9781118735855 | 2026-08-11T12:29:28+09:00 | conceptual | 2015-08-14 | none | N/A | small areas/domains | general | indirect/model-based SAE and precision assessment | does not cure target/proxy definition mismatch | none | not_computed |

## 반증 가능한 가설

1. **H-F41-boundary**: 공식 unit linkage 후, `사업체 소재지 기준`과 `현장 소재지 기준` F41 연간 활동비중이 모든 preregistered discovery/holdout에서 실질적으로 동일하다. 현장-본사 교차구 비중, 1년 이상 현장, 하도급/컨소시엄 또는 건축·토목 분리 후 차이가 사전 허용한계보다 크면 기각한다.
2. **H-F37-boundary**: operator local-unit 매출의 구 비중과 service-origin/시설처리량 비중이 독립 city-year에서 안정적으로 일치한다. 생산자 소재지와 소비/발생지가 다른 공식 사례, 역외유입·관로변경·시설통폐합 후 불안정, 또는 placebo와 구별되지 않으면 기각한다.
3. **H-indicator**: target과 개념적으로 연결된 indicator라면 true spatial mapping이 spatial permutation/randomized mapping보다 일관되게 우수하고 future(t+1) placebo가 현재시점 indicator를 이기지 않는다. 그렇지 않으면 구조 proxy 적합성도 기각한다.
4. **H-composition**: 한 개 log-ratio로 평가한 결론과 두 구 cell을 별도 집계한 결론이 표본수·유의성·개선건수 면에서 달라지지 않는다. 달라지면 기존 cell-level inference가 pseudo-replication 영향을 받은 것이다.
5. **H-GVA-claim**: 매출/물리량 proxy에서 얻은 지역비중이 output과 intermediate consumption을 각각 지역화해 산출한 공식 GVA 비중과 독립자료에서 일치한다. 검증 자료가 없거나 차이가 허용한계를 넘으면 GVA 정확도 주장을 금지한다.

## 권고: go / conditional / no-go

**최종 권고: conditional.**

- **go**: Route D1의 공식 사업체/local-unit 매출 집계 계약을 outcome-blind하게 확보·동결하는 조사에는 go.
- **conditional**: Route D2는 공식 unit linkage와 monetary bridge가 모든 hard gate를 통과할 때만 재심.
- **no-go / veto**: 현재 자료만으로 (a) BuildingHUB 수행지 면적을 사업체 소재지 F41 매출/GVA 정확도로 주장, (b) F37 시설주소 또는 service fraction/처리량을 사업체 소재지 매출/GVA 정확도로 주장, (c) 남·북구 두 cell을 독립 표본으로 간주, (d) 합계 1·Denton·회계 정합성을 conceptual validity로 간주하는 것은 모두 no-go다.

따라서 독립 official outcome과 생산단위 연결자료가 없으면 numeric performance route를 열지 말고 `blocked_by_missing_outcome` 또는 `blocked_by_missing_spatial_attribution`으로 fail-closed해야 한다. 현재 운영 baseline과 final cube에는 연결하지 않는다.
