# Phase287 공식 데이터 schema·접근 문의 사양

## 문서 상태

```text
document_type=REQUEST_SPECIFICATION
send_status=DRAFT_NOT_SENT
request_stage=STAGE_1_SCHEMA_ONLY
request_cell_values=false
request_performance_values=false
fixed_city_universe=true
minimum_independent_city_years=2
```

이 문서는 공식기관에 보낼 문의의 사양이다. 실제 문의를 발송했거나 회신을 받았다는 기록이 아니다. 1차 문의에서는 데이터 cell 값이나 target 총액을 요구하지 않고, exact schema·접근경로·비밀보호 규칙·값 비노출 가용성 count만 요청한다.

## 수신 기관과 문의 목적

### 1차 수신 권고

- 국가데이터처/통계청 MDIS·RDC 담당부서
- 전국사업체조사 및 경제총조사 담당 통계부서
- 필요시 MDIS 원격접근·주문형 서비스 또는 출력심사 담당부서

### 2차 확인 기관

- 포항시·안양시·안산시·천안시·전주시 통계 담당부서

2차 문의는 국가 통계기관의 보유·공표 범위와 중복되지 않는 지방자치단체 별도 공표표, 조사표, codebook 또는 위탁집계 가능성의 schema를 확인하기 위한 것이다.

### 목적

Phase287의 독립 backtest를 시작하기 전에 `일반구 × KSIC 중분류 × 기준연도 연간 매출액` outcome contract가 공식 source에서 존재하고, privacy review 후 최소 두 독립 city-year에 이용 가능한지를 값 비열람 상태에서 확인한다. 공개표, 인가용 MDIS, RDC, 주문형 집계, 지자체 파일의 차이를 구분해 회신받는다.

## 문의 서두 초안

> 본 문의는 통계 수치의 제공을 요청하는 것이 아니라 연구 가능성 판단을 위한 1차 schema·접근 확인입니다. 아래 고정 도시·연도 후보에 대해 실제 매출액이나 다른 cell 값은 보내지 말아 주십시오. 대신 보유 여부, 변수명·정의, 제공 가능한 공간·산업 수준, 비밀보호 규칙, release/revision 정보와 값 비노출 가용성 집계만 회신해 주시기 바랍니다. exact schema가 확인된 뒤 별도의 정식 이용신청과 출력심사를 진행하겠습니다.

## 고정 도시 universe

모든 도시에는 동일한 질문과 판정 규칙을 적용한다. 회신 결과를 보고 도시를 추가·삭제하지 않는다.

| city_code | city | general_gu_code 1 | general gu 1 | general_gu_code 2 | general gu 2 |
| --- | --- | --- | --- | --- | --- |
| `47110` | 포항시 | `47111` | 남구 | `47113` | 북구 |
| `41170` | 안양시 | `41171` | 만안구 | `41173` | 동안구 |
| `41270` | 안산시 | `41271` | 상록구 | `41273` | 단원구 |
| `44130` | 천안시 | `44131` | 동남구 | `44133` | 서북구 |
| `52110` | 전주시 | `52111` | 완산구 | `52113` | 덕진구 |

위 코드는 2025Q2 행정구역 metadata 기준의 문의 key다. 기관에는 각 기준연도에 실제 적용된 historical code, 명칭, 경계 효력기간과 코드변경표를 함께 확인해 달라고 요청한다. 현재 코드로 과거 관측을 강제 재분류하지 않는다.

## 확인이 필요한 exact schema

기관이 보유·제공하는 실제 변수명과 아래 canonical field의 대응표를 요청한다.

| canonical field | 필요한 내용 |
| --- | --- |
| `reference_year` | 조사 기준연도 또는 회계연도 |
| `reference_period_start`, `reference_period_end` | 매출 집계기간 |
| `city_code`, `city_name` | 부모 ordinary city 식별자 |
| `general_gu_code`, `general_gu_name` | 자치구가 아닌 구의 기준연도 식별자 |
| `general_gu_type` | 일반구·자치구·부모 시를 구분하는 행정유형 |
| `boundary_valid_from`, `boundary_valid_to` | 통계 지역경계의 효력기간 |
| `ksic_revision` | 적용 KSIC 차수와 시행기간 |
| `ksic_division_code`, `ksic_division_name` | KSIC 중분류 코드와 명칭 |
| `annual_sales_amount` | 연간 매출액 또는 영업수입 필드명 |
| `sales_unit` | 원, 천원, 백만원 등 공식 단위 |
| `sales_definition` | VAT 포함 여부, 영업수입 범위, 내부거래·중복처리 |
| `establishment_count` | 같은 모집단·지역·산업 cell의 사업체수 |
| `employee_count` | 같은 모집단·지역·산업 cell의 종사자수 |
| `survey_unit` | 사업체·기업체·local unit 등 조사단위 |
| `population_definition` | 포함·제외 업종, 종사자 기준, 휴폐업, 본점·지점 처리 |
| `establishment_location_rule` | 사업체 소재지의 공간 귀속 규칙 |
| `sales_attribution_rule` | 건설 수행지, 서비스 제공지, 본점 일괄귀속 등 특례 |
| `suppression_flag` | 공개, 비밀보호, 결측, 비해당, 통합셀을 구분하는 code |
| `missing_reason` | blank와 관측 0을 구분하는 사유 code |
| `aggregate_cell_flag` | 여러 지역·산업을 합친 셀 여부 |
| `provisional_final_flag` | 잠정치·확정치 구분 |
| `release_date` | 해당 release의 최초 공표일 |
| `revision_date` | 파일·표·cell schema의 수정일 |
| `historical_vintage_id` | 당시 공표본을 재현할 수 있는 release/vintage 식별자 |
| `source_id`, `source_row_key` | 원 조사·표·행의 불변 식별자 |

같은 이름의 `sales`가 있어도 조사 모집단, 사업체 귀속, 단위 또는 VAT 처리가 다르면 동일 outcome으로 보지 않으므로 각 정의의 공식 문서·codebook도 요청한다.

## 1차 schema-only 회신 범위

1차 회신에는 actual cell을 포함하지 않도록 명시한다. 다음만 요청한다.

- 조사명, 조사주기, 기준연도 목록, 공식 source/table ID
- 공개 KOSIS·공공용 MDIS·인가용 MDIS·RDC·주문형 집계별 제공 가능 field와 공간·KSIC 수준
- 실제 변수명, 자료형, 길이, 허용 code, primary key, unique key와 관계
- 모집단·사업체 소재지·매출 귀속·단위·VAT·잠정/확정 정의
- KSIC revision과 공식 연계표, 행정구역 코드·경계의 기준연도별 version
- suppression, rounding, noise, top/bottom coding, minimum-cell, dominance rule과 반출심사 방식
- release date, revision date, historical vintage 제공 여부와 정정 이력
- 사용료, 신청서, 연구계획 심사, 이용 장소·환경, 반출 형식과 예상 처리절차
- 아래의 value-blind availability count

기관 시스템상 schema preview에 예시 수치가 자동 포함된다면 예시 row를 제외하고 data dictionary와 code list만 제공해 달라고 요청한다.

## 값 비노출 availability count

각 고정 도시와 모든 제공 가능 기준연도에 동일 질의를 적용하되, 매출액·사업체수·종사자수 값 자체는 회신하지 않도록 요청한다. 회신용 count schema는 다음과 같다.

```text
source_id
reference_year
city_code
city_name
historical_general_gu_count
general_gu_objects_present_count
ksic_revision
ksic_division_key_count
pairwise_published_division_count
pairwise_suppressed_division_count
pairwise_missing_division_count
pairwise_aggregate_only_division_count
same_population_definition_flag
same_sales_definition_flag
same_vintage_flag
eligible_for_privacy_review_flag
eligible_for_export_review_flag
availability_status
```

`pairwise_*`는 같은 KSIC 중분류에서 두 일반구 상태를 함께 판정한 개수다. 개별 cell 값, 도시 총매출, 구별 합계, 중분류별 금액 또는 순위는 포함하지 않는다. count는 고정 5개 도시 전체에 일괄 제공받고, 가장 많이 공개된 도시를 골라내는 ranking에 사용하지 않는다.

권고 `availability_status` enum:

```text
PAIR_COMPLETE
PAIR_PARTIAL_SUPPRESSED
PAIR_PARTIAL_MISSING
AGGREGATE_ONLY
GEOGRAPHY_UNAVAILABLE
INDUSTRY_UNAVAILABLE
DEFINITION_MISMATCH
ACCESS_REVIEW_REQUIRED
NOT_COLLECTED
UNKNOWN
```

## 비밀보호·반출 규칙 확인

다음 질문에는 공식 규정 또는 담당부서의 서면 답변을 요청한다.

1. 일반구×KSIC 중분류에서 매출액, 사업체수, 종사인원이 함께 있을 때 적용되는 최소 사업체 수, dominance, rounding, noise 또는 기타 disclosure rule은 무엇인가?
2. suppression은 각 measure별인가, 행 전체인가, 상위·하위 집계와 연동되는가?
3. `0`, blank, `N/A`, `-`, omitted row, 통합셀과 비밀보호 셀을 구분하는 code는 무엇인가?
4. 두 일반구 중 한쪽만 suppression될 때 다른 쪽과 부모 시 합계로 잔차를 유도할 가능성을 막는 complementary suppression이 적용되는가?
5. RDC 분석환경 안에서만 이용 가능한 field와 privacy review 후 반출 가능한 집계 field는 각각 무엇인가?
6. count-only availability report 자체에도 공개제한이 적용되는가?
7. 서로 다른 연도 또는 도시의 출력을 결합할 때 추가 반출제한이 있는가?

본 연구는 suppressed cell을 0으로 대체하지 않고, 부모 시 합계에서 한 구를 빼는 잔차복원, 상·하위 산업 잔차, 인접연도 보간, rounding 역산 또는 complementary suppression 우회를 하지 않는다고 명시한다.

## 제공 형식·provenance 요구

### 1차 회신

- schema/data dictionary: UTF-8 CSV 또는 XLSX
- codebook·조사표·집계지침·비밀보호 규정: PDF 또는 원문 링크
- availability count: UTF-8 CSV, delimiter와 newline 규칙 명시
- API가 있다면 endpoint, parameter, response schema와 오류 code

### 향후 정식 승인 후 자료가 제공되는 경우

- 데이터: UTF-8 CSV 또는 Parquet 중 기관이 공식 지원하는 비손실 형식
- 별도 manifest: filename, byte size, encoding, delimiter, compression, schema version, row-key 정의, 기준연도, release date, revision date
- 각 전달 파일의 기관 계산 SHA-256과 계산 방식
- 원본 파일명과 immutable release/vintage ID
- 수정본 제공 시 이전·새 hash와 수정사유를 포함한 append-only revision log

암호화 압축 또는 RDC 반출 시스템이 hash를 변경한다면 암호화 전·후 hash와 어느 byte stream에 대한 hash인지 명시하도록 요청한다. 실제 cell 파일은 1차 schema 문의에서 요청하지 않는다.

## 기관에 보낼 질문 목록

1. 전국사업체조사 또는 경제총조사에서 기준연도별 `자치구가 아닌 구` 식별자를 보유하는가?
2. 고정 5개 도시의 두 일반구가 부모 시와 별개의 통계 지역 object로 존재하는가?
3. 그 geography와 KSIC 중분류, 연간 매출, 사업체수, 종사자수를 같은 조사 모집단에서 결합할 수 있는가?
4. 매출액은 사업체 소재지 기준인가? 본점·지점, 건설업 수행지, 이동 서비스 또는 복수 사업장에 적용되는 예외는 무엇인가?
5. 적용 가능한 기준연도와 KSIC revision은 무엇이며 historical boundary/code와 공식 KSIC crosswalk을 제공하는가?
6. 공개 KOSIS, 공공용 MDIS, 인가용 MDIS, RDC, 주문형 집계 중 어느 경로에서 각 field를 이용할 수 있는가?
7. RDC 내부 이용 가능과 외부 반출 가능 schema가 다른가? privacy-reviewed export에서 일반구와 KSIC 중분류를 함께 유지할 수 있는가?
8. suppression·complementary suppression·rounding·noise·dominance 규칙과 상태 code는 무엇인가?
9. 고정 5개 도시 전체에 대해 actual 없이 지정한 availability count schema를 제공할 수 있는가?
10. 동일 정의와 동일 vintage로 최소 두 독립 city-year가 privacy review와 export review의 대상이 될 수 있는가?
11. 최소 두 city-year가 가능하다면 서로 다른 도시를 discovery와 holdout으로 분리할 수 있는가? 불가능하면 동일 도시의 서로 다른 연도에 대해 역사 경계·모집단·KSIC 동등성을 보장할 수 있는가?
12. 잠정·확정, 최초 release, revision, 정정 이력과 historical vintage를 재현할 수 있는 식별자를 제공하는가?
13. 기관이 제공하지 않는 cell을 부모 시·상위산업 합계에서 잔차로 복원하는 것이 금지되는지 공식 확인할 수 있는가?
14. 정식 이용신청 전에 제공 가능한 schema 문서, 이용조건, 처리기간, 비용과 담당 창구는 무엇인가?

## 독립성 최소조건

H1 PASS 검토의 최소 단위는 값 비열람 상태에서 고정할 수 있는 **두 개 이상의 독립 city-year**다.

- 우선순위는 서로 다른 도시의 discovery city-year와 holdout city-year다.
- 같은 도시의 서로 다른 연도를 사용할 경우, 경계·통계단위·모집단·KSIC·매출 정의의 동등성과 각 당시 release vintage가 모두 확인되어야 한다.
- 같은 census 기준연도의 두 도시는 spatial independence만 제공하고 time holdout을 제공하지 않는다는 한계를 기록한다.
- 동일 city-year를 discovery와 holdout 양쪽에 사용하지 않는다.
- actual availability나 값의 크기를 본 뒤 split을 바꾸지 않는다.

최소조건은 `두 일반구 × 같은 중분류의 pairwise 공개 가능성`, 동일 모집단·정의·vintage, privacy-reviewed 이용 및 필요한 export 가능성을 모두 포함한다. 단순히 자료가 두 개 존재한다는 뜻이 아니다.

## 회신 후 재개 조건

다음 조건이 모두 충족될 때만 별도 hard-gate review와 정식 이용신청을 재개한다.

1. exact field 대응표와 공식 codebook이 제공된다.
2. 고정 5개 도시 전체에 동일한 schema-only 질의가 적용된다.
3. 두 일반구가 기준연도별 독립 지역 object이고 역사 경계를 고정할 수 있다.
4. KSIC 중분류 연간 매출, 사업체수, 종사자수가 같은 모집단·단위·귀속 규칙에 속한다.
5. pairwise suppression 상태와 missing reason을 값 없이 판정할 수 있다.
6. release, revision, provisional/final, historical vintage와 파일 provenance를 잠글 수 있다.
7. 최소 두 독립 city-year가 이용 가능하고 필요한 privacy/export review 대상임이 서면 확인된다.
8. 잔차복원이나 suppression 우회 없이 outcome을 구성할 수 있다.

재개하더라도 즉시 actual을 열지 않는다. 먼저 single route, city-year split, native/common KSIC, required key universe, missingness rule, source/hash, metrics, controls와 stop rule을 새 preregistration에 outcome-blind하게 잠근다.

## 중단 조건

다음 중 하나면 H1을 PASS로 바꾸지 않고 문의단계를 종료한다.

- 일반구 식별자가 없고 부모 시 또는 자치구만 제공됨
- KSIC 중분류가 없고 대분류 또는 임의 재배분만 가능함
- 연간 매출 field가 없거나 사업체 소재지 매출과 다른 지표만 존재함
- 모집단·사업체 단위·매출 귀속·단위가 비교 source와 동등하지 않음
- 두 구 중 한쪽의 suppression을 잔차·0 대체·보간으로 복원해야 함
- official release/revision/vintage 또는 역사 경계를 고정할 수 없음
- 최소 두 독립 city-year가 이용·반출 가능하지 않음
- RDC 접근은 가능하지만 exact 집계의 출력심사 통과 여부를 확인할 수 없음
- actual cell 또는 성능을 먼저 보아야만 도시·연도·업종을 선택할 수 있음

이 경우 상태는 근거에 따라 `FAIL_GEOGRAPHY`, `FAIL_INDUSTRY`, `LIMITED_DEFINITION`, `LIMITED_SUPPRESSION` 또는 `UNKNOWN_REQUIRES_CONTACT`로 유지한다. 성능 route, candidate 생성, metric 계산과 route pivot은 계속 금지한다.

## 발송 전 체크리스트

- [ ] 수신 기관·담당부서와 공식 문의 채널 확인
- [ ] 제목에 `schema-only / cell 값 미요청` 명시
- [ ] 고정 5개 도시 표와 exact field 목록 첨부
- [ ] actual·합계·순위·성능값을 요청하지 않았는지 검토
- [ ] availability count가 값이 아닌 상태 count인지 검토
- [ ] disclosure·residual reconstruction 금지 문구 포함
- [ ] 회신 파일 형식·encoding·schema·hash 요구 포함
- [ ] 최소 두 독립 city-year와 재개·중단 조건 포함
- [ ] 발송 시각, 수신자, 문의 ticket ID를 별도 append-only log에 기록

현재 모든 항목은 **미발송 초안** 상태다.
