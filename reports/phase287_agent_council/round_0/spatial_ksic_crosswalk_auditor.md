# 역할

Agent H(공간·KSIC crosswalk 감사). Round 0 독립성을 유지하기 위해 다른 Phase287 agent memo와 cross-review는 읽지 않았다. target cell의 수치·오차·성능은 보고하지 않고, 행정구역·통계표 schema·KSIC 차수·비밀보호·geocoding 메타데이터만 감사했다.

## 확인한 사실

- 법정동은 토지·주소의 법적 구역, 행정동은 주민서비스 조직 구역이다. 양자는 1:1을 보장하지 않으며 시점에 따라 분동·합동·경계변경이 있다. 주소의 `sigungu_cd+bjdong_cd`를 행정동으로 문자열 매칭하면 안 된다.
- 포항 남구·북구는 특별시·광역시의 자치구가 아니라 포항시 내 `자치구가 아닌 구`(일반구)다. 안양·안산·천안·전주의 각 2개 구도 같은 행정 유형이므로, 자치구와 혼합하는 설계보다 행정적 비교가능성이 높다.
- 2025Q2 SGIS 공식 시군구 경계/코드를 도시별로 묶으면 현재 정확히 2개 일반구인 도시는 포항, 안양, 안산, 천안, 전주다. 수원·성남·고양·용인·청주·창원·부천은 2개가 아니어서 같은 2-part design에서 outcome-blind 제외된다. 상세 코드와 status는 `data/processed/phase287_city_eligibility_registry.csv`에 고정했다.
- 포항 2024 사업체조사 공식 로컬 ZIP은 시 전체·남구·북구를 별도 workbook으로 공표하고, 표 10의 schema에 `산업중분류`, `사업체수`, `종사자수`, `매출액`, 단위(백만원)이 있다. 이는 포항의 구×중분류×연 매출 schema 존재만 확인한 것이며 수치는 본 메모에 사용하지 않았다.
- KOSIS 2015 경제총조사 `DT_1KI1510_10`은 시군구×산업 중/소/세분류 항목을 가지지만, 로컬에서 확인한 포항·고양 extract의 지역키는 부모 `시` 단위였다. 다른 표 `DT_1KI1511_10`은 2015 읍면동×산업 **대분류**이므로 최신 일반구×중분류 매출 actual과 동일하지 않다.
- KSIC 10차의 로컬 공식 registry 적용기간은 2017-07-01~2024-06-30, 11차는 2024-07-01 이후다. 10→11 공식 연계표는 세세분류 수준에 one-to-many·many-to-one·scope-change를 포함하고, 중분류 20, 63, 65는 단순 2자리 identity map이 아니다. 따라서 서로 다른 차수의 중분류 셀을 직접 비교하면 안 된다.
- SGIS 공식 파일 설명은 소지역 통계의 5 미만 값을 `N/A`로 치환한다고 명시한다. `N/A`, 빈칸, 미공표, 통합셀을 0으로 대체하거나 잔차로 나누어 actual을 만드는 것은 금지해야 한다.
- 로컬 공장주소 crosswalk은 원천 레코드 기준 `matched_official_name` 413,188건, `unresolved` 2,095건(99.4955% / 0.5045%)이다. 반면 BuildingHUB 예제 crosswalk 3행은 전부 `sample_only_requires_official_code_table`이고, 공식 코드 lookup 256행은 코드사전일 뿐 실제 수집 레코드 귀속 coverage가 아니다. 주소 coverage와 사업체 매출귀속의 개념 타당성은 별개 gate다.

## 확인하지 못한 사실

- 안양·안산·천안·전주에서 포항 표 10과 동일한 모집단·사업체 귀속·매출 정의·KSIC 차수·비밀보호 규칙을 가진 일반구 별도 표의 존재.
- 포항 2024 표 10의 빈 셀/누락 코드가 관측 0, 비밀보호, 비해당 중 무엇인지를 규정한 공식 table note.
- 사업체조사 건설업 매출이 사업체 소재지에 일괄 귀속되는지, 공사 수행지 특례가 있는지에 대한 원 조사표·집계지침.
- BuildingHUB Phase287 전체 재수집 레코드의 `sigunguCd+bjdongCd` 유효률, 공식 2025Q2 경계 위치와의 일치율, 주소 미해결율, 구 재집계 coverage.

## 현재 실험설계의 가장 큰 위험 3개

1. **통계단위 위조**: 부모 시, 일반구, 자치구, 법정동, 행정동을 모두 `시군구/동`으로 취급하면 분모·경계·조사단위가 달라진다.
2. **KSIC·suppression 가짜 정밀성**: 9·10·11차를 2자리 코드로만 합치거나, 미공표/통합셀을 0 또는 추정 분할하면 존재하지 않는 actual이 생긴다.
3. **주소 성공=경제귀속 성공 오인**: 건축허가·공장·시설 주소를 구에 붙이는 것은 공간 코딩일 뿐, 사업체 매출 소재지·공사 수행지·서비스권역의 동일성을 입증하지 않는다.

## 제안 route 최대 2개

1. **Route H1 — 동일 조사표 일반구 city holdout**: 현재 정확히 2개 일반구인 안양·안산·천안·전주 중, 포항 표 10과 동일한 공식 연도별 표가 있는 도시만 outcome-blind 후보로 유지한다.
2. **Route H2 — 동일 차수 native KSIC의 포항 시간 holdout**: 과거 포항 남·북구 표가 현재 표와 동일 조사·공간·산업 정의임이 문서로 확인되면 연도를 사전 고정해 사용한다. 차수가 다르면 공식 crosswalk로 완전 집계 가능한 공통 중분류만 남긴다.

## 각 route의 hard gate

- **H1**: (a) 공식 2025Q2 기준 일반구=2, (b) 각 구가 통계표의 독립 지역행, (c) 동일 조사단위·매출귀속·단위·연도, (d) 동일 native KSIC 차수 또는 가역 공식 aggregate map, (e) suppression/missing 플래그와 분모가 구별로 완전, (f) outcome을 열기 전 city/split/hash lock. 하나라도 실패하면 그 도시는 FAIL.
- **H2**: (a) 적용시점의 남구·북구 경계와 코드, (b) 과거·현재 표의 조사표/집계지침 동등성, (c) KSIC 차수별 native cell 고정, (d) one-to-many/scope-change는 더 넓은 공통 aggregate로만 변환, (e) suppressed/aggregate cell 임의분할 금지, (f) 주소 자료는 유효 공식 코드 coverage≥99%, 구 unknown<1%, legal→admin temporal crosswalk 100%, 사업체/수행지 정의 일치가 문서로 통과해야 한다.

## 필요한 공식 데이터와 정확한 열

- 행정구역: `BASE_DATE`, `SIGUNGU_CD`, `SIGUNGU_NM`, parent city code/name, 행정유형(`자치구가 아닌 구`), `effective_from`, `effective_to`, geometry, CRS.
- 사업체조사/경제총조사: `reference_year`, `release_date`, `survey_unit`, `establishment_location_rule`, `sales_attribution_rule`, `general_gu_code`, `general_gu_name`, `KSIC_revision`, `KSIC_division_code`, `KSIC_division_name`, `sales`, `unit`, `suppression_flag`, `missing_reason`, `aggregate_cell_flag`, `population_scope`.
- KSIC: `source_revision`, `source_code`, `target_revision`, `target_code`, `mapping_type`, `effective_from`, `effective_to`, `scope_change_note`, `deterministic_fine_mapping`, 공통 aggregate code.
- geocoding/site attribution: immutable record PK, raw address, road/parcel address type, `sigungu_cd`, `bjdong_cd`, coordinates, CRS, geocoder/source version, match method, match score, boundary vintage, within-polygon flag, `failure_category`, manual-review flag, site-vs-establishment attribution rule.
- `failure_category` enum은 최소 `missing_address|invalid_admin_code|road_parcel_conflict|ambiguous_name|outside_boundary|boundary_vintage_mismatch|legal_admin_crosswalk_missing|multi_site|geocoder_failure|unresolved_other`를 가진다.

## 적용 가능한 학술·공식 레퍼런스

공식 source ledger (`historical_vintage_available`: yes/no/partial):

| source_id | agent | source_type | title | institution_or_authors | year | url_or_doi | accessed_at | reference_period | release_date | revision_date | historical_vintage_available | geography | industry_definition | claim_supported | limitations | local_file | sha256 |
|---|---|---|---|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| S-H-01 | H | 법령 | 지방자치법 | 대한민국 | 2026 | https://www.law.go.kr/법령/지방자치법 | 2026-08-11 | current | current | current | yes | 지방자치단체/행정구 | n/a | 자치구와 자치구가 아닌 구를 구별해야 함 | 통계표의 실제 지역행 제공은 별도 확인 필요 |  |  |
| S-H-02 | H | 공식 경계/코드 | 국가데이터처_SGIS 행정구역 통계 및 경계 | 국가데이터처 | 2025 | https://www.data.go.kr/data/15129688/fileData.do | 2026-08-11 | 2024 statistics; 2025Q2 boundary | 2025-06-30 | 2025Q2 | partial | 시도·시군구·읍면동 | 소지역 통계; 5 미만 N/A | 현재 시군구 코드·경계·exact general-gu count | 시점 불일치 주의; 통계 값은 본 감사 미사용 | data/raw/structural_phase2/data_go_kr/downloads/korea_sigungu_boundary.csv | 3f517984bfdf4bbe43ee2a8849cff010d70ac5a826f880e6976b9a1f2b30611b |
| S-H-03 | H | 공식 통계표 | 2015 경제총조사 시군구×KSIC | 통계청(KOSIS) | 2015 | https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1KI1510_10 | 2026-08-11 | 2015 | 2015 census release |  | yes | 시군구(로컬 확인 extract는 부모 시) | KSIC9, 중/소/세분류 | 역사 매출 schema의 부분 일치 | 일반구 행·포항 2024 표와의 정의 동등성 미확인 | data/raw/phase42_pohang_2015_all_ksic.json |  |
| S-H-04 | H | 공식 통계표 | 2015 경제총조사 읍면동×산업대분류 | 통계청(KOSIS) | 2015 | https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1KI1511_10 | 2026-08-11 | 2015 | 2015 census release |  | yes | 읍면동 | KSIC9 대분류 | 읍면동 공간표의 해상도 한계 | 중분류 구 actual이 아님; legal/admin distinction 추가 필요 | data/raw/emd_economic_census_2015/ |  |
| S-H-05 | H | 공식 분류/연계표 | KSIC 10차–11차 연계표 | 통계청 한국표준분류 | 2024 | https://kssc.mods.go.kr:8443/ | 2026-08-11 | 10차 2017-07-01~2024-06-30; 11차 2024-07-01~ |  | 2024-07-01 | yes | n/a | KSIC 10→11 | 중분류 비결정적 연계 존재 | one-to-many/scope-change에 임의 가중치 부여 금지 | data/raw/structural_phase2/data_go_kr/downloads/ksic11_10_official_crosswalk.xlsx | a4e3485c7404bfae5d7f208b61123a3b8399cd151b789c038da7aaa6ce7ec0f3 |
| S-H-06 | H | 지자체 공식 통계 | 2024년 기준 포항시 사업체조사 결과 | 포항시 | 2026 | https://pohang.go.kr/portal/board/post/list.do?bcIdx=581&mid=0403010000 | 2026-08-11 | 2024 | 2026-03-11 |  | no | 포항시·남구·북구 | KSIC11 중분류 표 10 | 구×중분류×매출 schema 존재 | 비밀보호·누락·건설업 귀속 지침은 별도 확인 필요 | data/raw/phase42_pohang/pohang_business_survey_2024.zip | 5d95e158863e2b15648efe29c019ebf24b0a483623d158c5345215b3bf62c5a5 |
| S-H-07 | H | 공식 사업장 스냅샷 | 전국공장등록 현황 | 한국산업단지공단/공공데이터포털 | 2020 | https://www.data.go.kr/data/15106170/fileData.do | 2026-08-11 | 2020-02-29 snapshot |  |  | partial | 사업장 주소·시군구 | KSIC field present | 주소 crosswalk coverage/failure 분류 예시 | 공장 소재지는 전산업 매출귀속이 아님 | data/processed/factory_address_crosswalk.csv |  |

## 반증 가능한 가설

- H-GEO-1: 공식 2025Q2 시군구 layer에서 포항·안양·안산·천안·전주 중 하나라도 해당 부모 시 아래 일반구 수가 2가 아니면 registry 적격성 가설은 기각된다.
- H-TABLE-1: 비교도시 공식 표에 두 일반구 지역행, KSIC 중분류, 매출, suppression flag 중 하나가 없으면 H1은 기각된다.
- H-KSIC-1: 10→11 전환 후 각 중분류가 단일 target division으로 보존된다는 가설은 source division 20·63·65의 복수 target 출현으로 반증된다. 이 셀은 공통 aggregate로만 비교한다.
- H-GEO-2: 실제 BuildingHUB 전체 레코드에서 공식 코드 유효률<99% 또는 unknown gu≥1%이면 주소 기반 route는 기각된다.
- H-ATTR-1: 원 집계지침이 건설업 매출을 공사 수행지가 아닌 사업체 소재지에 귀속하고 BuildingHUB가 수행지만 표현한다면, 두 공간을 동일 actual/proxy로 보는 가설은 기각된다.

## 권고: go / conditional / no-go

**conditional**. 포항은 현재 표 schema와 일반구 2개가 확인됐지만, 비교도시는 행정 자격만 통과했고 동일 통계표 gate를 통과하지 못했다. 주소 기반 route도 실제 전체 레코드 coverage와 사업체 소재지/수행지 정의 일치 증거가 없다. hard gate 통과 전에는 도시 holdout 선정·KSIC 임의 crosswalk·suppressed cell 복원·성능평가를 시작하지 말아야 한다.
