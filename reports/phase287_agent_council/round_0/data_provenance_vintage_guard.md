# 역할

Agent J(data_provenance_vintage_guard)로서 Phase287의 원자료 계보, 공표시점, historical vintage, 원문 보존과 재현성 gate만 독립 감사했다. 다른 Round 0 memo, cross-review, target actual 파일, target 값 및 성능 출력은 읽거나 hash하지 않았다.

Ledger enum은 다음과 같이 고정한다.

- `agent`: `J`
- `source_type`: `official_api_metadata | official_file_release | official_portal_metadata | official_access_service | official_spatial_api | local_code | local_manifest | goal_authority | preregistration | scholarly_article`
- `historical_vintage_available`: `yes | no | partial | unknown | not_applicable`
- 날짜 필드: 확인된 ISO-8601 날짜/시각 또는 `unknown | not_applicable`; `accessed_at`은 이 ledger 작성 시 확인시각이며 원자료 최초 수집시각을 뜻하지 않는다.
- `local_file`: 저장소 기준 상대경로 또는 검증 가능한 절대경로. 비어 있으면 `sha256`도 비운다.
- `sha256`: 비어 있지 않을 때 현재 파일의 소문자 64자리 SHA-256이다.

## 확인한 사실

- Phase52 BuildingHUB 수집은 월간 갱신되는 current API snapshot이다. 공식 페이지의 등록일은 2024-09-11, 현재 수정일은 2026-07-10이다. 기존 local manifest는 `sigungu_cd,bjdong_cd,total_count,pages,received_rows`만 가지며 retrieval timestamp, endpoint/query, raw page path/hash, response schema/version, HTTP metadata, license, encoding을 보존하지 않는다.
- Phase52 raw JSON 파일은 남아 있으나 380개 파일을 manifest와 byte hash로 연결하는 완전한 raw-page ledger가 없다. 따라서 event date가 과거여도 당시 이용 가능했던 historical release라는 증거가 아니다.
- Phase286 F37은 2015-2024 각 연도말 기준 공식 파일 10개를 원문 byte 그대로 보존하고, reference date·portal registration date·retrieval date·encoding·license·SHA-256을 별도 source audit에 기록했다. 현재 hash를 재계산해 10개 모두 일치함을 확인했다.
- Phase286 연파일은 historical release가 존재한다는 점에서는 Phase52보다 강하지만, release lag가 길고 연도별 schema/encoding이 변한다. 2015-2023은 CP949, 2024는 UTF-8-SIG이며 열 수가 변하므로 logical-field mapping과 schema drift audit가 필수다.
- 하수처리시설 `소재지`는 시설 위치이며 남구·북구 서비스권역이 아니다. 공식 처리구역 또는 facility×year×gu service fraction 없이는 F37 공간귀속을 만들 수 없다.
- Phase279의 lineage script는 Phase43의 구별 사업체·종사자·매출 share input을 읽는다. 그 target-bearing input과 Phase279 성능 산출물은 이번 감사에서 열거나 hash하지 않았고 ledger에도 local file/hash로 등록하지 않았다.
- Phase285의 local source-feasibility artifact와 생성 script는 존재하고 hash 가능하지만, 그 자체는 공식 원자료나 historical release가 아니라 source discovery/lineage 자료다.
- KOSIS OpenAPI는 통계자료와 분류·항목·단위 메타정보 및 목록의 최종갱신일을 제공하지만, 공식 안내상 삭제된 과거 메타정보는 현재 API에서 확인되지 않을 수 있다. current KOSIS response를 과거 시점 vintage로 사용할 수 없다.
- MDIS 조사목록은 조사 존재를 확인하는 catalog이며, 구×KSIC 중분류×연도 매출을 공개 actual로 보장하지 않는다. restricted/인가용 산출물은 신청·승인·비밀보호·반출 심사와 추출시점 metadata가 필요하다.
- SGIS 행정구역경계 API는 기준연도와 `adm_cd,adm_nm,geometry`를 제공한다. 경계연도와 통계 reference year를 명시적으로 맞추지 않은 공간 결합은 재현 불가다.

## 확인하지 못한 사실

- Phase52 최초 수집의 정확한 retrieval timestamp, 당시 API 수정일, page별 HTTP response hash/content type/encoding, 호출 query와 retry/resume log.
- Phase52 raw 380개 전체가 어떤 manifest row/page에 대응하는지와 각 partition의 unique PK 완전성.
- BuildingHUB가 임의 과거 기준일의 snapshot 또는 수정 전 record를 재현하는 공식 vintage endpoint를 제공하는지 여부.
- 공개 KOSIS/포항 통계표에서 outcome 계약과 정확히 일치하는 일반구×KSIC 중분류×연도 매출 schema 및 historical release archive의 존재.
- MDIS 제한자료에서 일반구 식별자와 매출·산업분류가 동시에 제공되는지, 비밀보호 후 holdout cell이 남는지, 주문형 결과의 revision policy가 무엇인지.
- 포항 하수처리구역 도형과 facility×year×남구/북구 service fraction의 공개 원문.
- 공식 포항 사업체조사 파일별 reference/release/revision date, 원문 hash, license, encoding. outcome-blind 원칙 때문에 target 파일은 열지 않았다.

## 현재 실험설계의 가장 큰 위험 3개

1. **pseudo-vintage**: 현재 BuildingHUB snapshot의 과거 event date를 과거 release로 오인하면 미래 수정·말소·PK 변경이 과거 feature에 유입된다.
2. **source/space concept mismatch**: 시설 소재지, 공사 수행지, 사업체 소재지 매출, 처리 서비스권역을 동일 공간개념으로 취급하면 공식 자료라도 claim은 성립하지 않는다.
3. **unreproducible release state**: reference/release/retrieval/revision을 한 날짜로 합치거나 raw byte·schema·encoding·license를 보존하지 않으면 같은 URL 재호출로 다른 결과가 나와 독립검증을 재현할 수 없다.

## 제안 route 최대 2개

1. **Route P — historical-vintage-first**: 각 city-year prediction cutoff 이전에 실제 공표된 독립 outcome 및 indicator release만 사용한다. KOSIS/MDIS/지자체 원문은 release 단위로 동결하고, 공간경계도 동일 reference year의 공식 vintage를 쓴다.
2. **Route Q — fail-closed current-snapshot discovery**: historical release가 없는 BuildingHUB/current API는 pagination 결함·coverage·schema 영향감사에만 사용한다. confirmatory 성능 또는 과거 실시간 예측 claim을 만들지 않고 공식 자료 요청 사양을 남긴다.

## 각 route의 hard gate

- **Route P**: (a) target 값 열기 전 outcome schema·KSIC revision·geography·release cutoff 동결, (b) 최소 요구 holdout city-year별 원문 release/hash 확보, (c) indicator도 cutoff 이전 vintage 증명, (d) official boundary/service mapping 확보, (e) suppression/revision 정책 기록, (f) manifest의 모든 input hash와 preregistration hash 검증. 하나라도 실패하면 실행 금지.
- **Route Q**: (a) actual 반환 page size 기반 pagination, (b) partition별 `received_unique_rows == totalCount`, duplicate PK 0, 빈 page/5xx/retry/resume 검증, (c) raw response byte와 query/headers/retrieval timestamp/hash/schema/license/encoding 보존, (d) current snapshot 라벨과 confirmatory 사용금지. 하나라도 실패하면 completeness 주장 금지.

## 필요한 공식 데이터와 정확한 열

- **Outcome release**: `reference_year`, `release_date`, `revision_date`, `city_code`, `general_gu_code`, `general_gu_name`, `KSIC_revision`, `KSIC_division_code`, `KSIC_division_name`, `population_scope`, `sales_amount`, `sales_unit`, `suppression_flag`, `provisional_final_flag`, `source_table_id`, `extract_id`.
- **BuildingHUB raw/manifest**: `endpoint`, canonicalized `query`, `sigunguCd`, `bjdongCd`, `pageNo`, requested `numOfRows`, actual returned row count, `totalCount`, stable PK fields, response timestamp, HTTP status/content type, raw path, byte count, SHA-256, schema field list/version, portal modified date, license, encoding.
- **F37 official mapping**: `facility_id`, `reference_year`, `service_area_id`, official service-area polygon/version, `general_gu_code`, `served_population` 또는 `generated_volume`, `service_fraction`, numerator/denominator unit, effective date, release/revision date, legal/administrative source id.
- **Spatial boundary**: `boundary_reference_year`, `adm_cd`, `adm_nm`, geometry CRS, geometry/version hash, effective date, release/revision date, code crosswalk from source geography to boundary geography.
- **Reproducibility manifest**: `run_id`, Git commit, execution datetime, Python/library versions, random seed, exact command, input path/hash, source URL, retrieval/reference/release/revision dates, schema hash, encoding, license, preregistration hash, agent memo hashes.

## 적용 가능한 학술·공식 레퍼런스

- 국토교통부·공공데이터포털, 건축HUB 건축인허가정보 서비스: https://www.data.go.kr/data/15136267/openapi.do
- 한국환경공단·공공데이터포털, 공공하수처리시설 현황: https://www.data.go.kr/data/3073222/fileData.do
- KOSIS 공유서비스 및 통계설명 API: https://kosis.kr/openapi/introduce/introduce_01List.do
- 국가데이터처 MDIS 조사목록/인가용 서비스: https://www.data.go.kr/data/15089859/fileData.do
- SGIS 행정구역경계 API 정의서: https://sgis.kostat.go.kr/developer/upload/doc/SGIS_OpenAPI_%EC%A0%95%EC%9D%98%EC%84%9C.pdf
- Croushore & Stark (2003), real-time data vintage: https://doi.org/10.1162/003465303322369759
- W3C PROV-O, source fact·entity·activity·agent 계보 표준: https://www.w3.org/TR/prov-o/

## 반증 가능한 가설

- H1: Phase52 current snapshot은 모든 prediction cutoff 이전의 동일 byte release로 재구성 가능하다. **반증**: cutoff별 원문 hash 또는 공식 archive 중 하나라도 없으면 기각.
- H2: Phase52 완전 재수집은 각 partition에서 stable PK 기준 unique rows가 API `totalCount`와 일치한다. **반증**: 어떤 partition이든 불일치·중복·조기 빈 page가 있으면 기각.
- H3: F37 시설 위치만으로 남·북구 서비스 fraction을 공식 재현할 수 있다. **반증**: 공식 service polygon/served population/generated volume이 시설 위치와 다른 귀속을 보이거나 자료가 없으면 기각.
- H4: 독립 outcome은 cutoff 이전 release, 동일 KSIC revision, 동일 일반구 정의, suppression 처리까지 재현 가능하다. **반증**: 한 holdout이라도 release archive·분류·공간·비밀보호 gate를 충족하지 못하면 기각.

## 권고: go / conditional / no-go

**conditional**. Phase286 연파일의 byte provenance는 재현 가능하지만, Phase52는 current snapshot이며 기존 수집 manifest가 raw-page provenance와 completeness를 증명하지 못한다. historical-vintage-first Route P는 outcome·indicator·boundary의 cutoff 이전 원문 release가 모두 확보된 경우에만 go다. 그 전에는 Route Q로 데이터 품질 복구와 공식 자료 요청만 수행하고 confirmatory 평가 및 final cube 연결은 no-go다.
