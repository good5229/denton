# Agent H → Agent C Round 1 교차검토

## 상대 memo에서 가장 강한 주장

Agent C의 가장 강한 주장은 **공개 KOSIS 전국사업체조사에서 일반구×KSIC 중분류×매출의 동시 교차가 확인되지 않았으며, MDIS/RDC도 제도 존재와 해당 출력의 승인 가능성은 별개**라는 판정이다. 사업체수·종사자수 표, 제조업 출하액, 시도 단위 서비스업 매출을 target actual로 오인하지 않은 것도 타당하다. 이 증거는 공개 source 부재와 제한접근 미확인을 분리하고, 현재 성능평가를 no-go로 두는 데 충분히 강하다.

## 가장 약한 증거

1. **비교도시 명부가 전국·동일 vintage 기준이 아니다.** C는 포항·안산·안양·전주를 개별 시 웹페이지로 확인했지만 정확히 2개 일반구인 천안을 누락했다. H의 동일 2025Q2 SGIS 전국 layer 기준은 포항·안양·안산·천안·전주 5개를 식별한다. 개별 페이지 탐색은 후보 누락·선택 가능성을 남긴다.
2. **`시군구 metadata` 주장은 일반구 행을 보장하지 않는다.** H가 확인한 KOSIS 2015 `DT_1KI1510_10` 포항·고양 로컬 extract의 지역키는 일반구가 아닌 부모 `시`였다. 표 제목의 `시군구`만으로 O1 geography를 conditional PASS하면 안 된다.
3. **현재 행정구역과 2015/2020 통계단위를 연결하는 증거가 없다.** 현재 시 페이지의 2개 구는 과거 기준연도의 경계·코드·집계구역 안정성을 입증하지 않는다.

## 누락된 공식 source

- **동일 vintage 전국 행정구역 layer**: SGIS `국가데이터처_SGIS 행정구역 통계 및 경계` 2025Q2의 `BASE_DATE`, `SIGUNGU_CD`, `SIGUNGU_NM`, geometry, CRS. 이 source로 현재 exact-two-general-gu 전수명부를 고정해야 한다.
- **기준연도별 행정구역 변동·코드 이력**: 2015/2020/2024 각 통계표와 동일 as-of date의 일반구 코드, `effective_from`, `effective_to`, parent city, geometry가 필요하다. 현재 page로 대체할 수 없다.
- **통계표 지역객체 codebook/API dimension**: O1은 일반구 코드가 실제 조회 object인지를 보여 주는 공식 region dimension 전체 목록과 적용 연도가 필요하다.
- **KSIC 9→10→11 공식 연계표와 적용시점**: 포항 2024 표와 2015 경제총조사를 비교하려면 연결 판정이 아니라 차수별 적용일·mapping type·common aggregate 정의가 필요하다. H의 10→11 공식 연계표에서 중분류 20·63·65는 단순 identity map이 아니다.
- **표별 disclosure-control codebook**: mask symbol, omitted row, zero, not-applicable, 통합셀, rounding/noise를 구별하는 공식 설명서가 필요하다. SGIS의 `5 미만 N/A`는 SGIS 소지역 통계 규칙이지 포항 표 10·KOSIS·MDIS에 일괄 전용할 수 있는 규칙이 아니다.

## 개념 불일치

- **일반구 ≠ 자치구 ≠ 부모 시**: 포항 남·북구는 자치구가 아닌 구다. 특별시·광역시 자치구 또는 부모 ordinary city 행을 `시군구`라는 같은 문자열로 합치면 모집단·행정 권한·경계가 다르다.
- **법정/행정구 ≠ 법정동/행정동**: C가 필요 열에 쓴 `법정/행정구 구분`은 불명확하다. 요구해야 할 것은 `자치구가 아닌 구` 여부이며, 동 하위 변환이 필요하면 법정동↔행정동 temporal crosswalk을 별도로 요구해야 한다.
- **현재 구 구성 ≠ 과거 통계단위**: 2025Q2에 exact-two인 것은 2015 경제총조사 셀이 현재 구 경계와 같다는 뜻이 아니다. historical holdout은 해당 연도 경계를 native unit으로 사용하거나 공식 가역 overlay를 거쳐야 한다.
- **KSIC 코드 동일성 ≠ 분류범위 동일성**: 2자리 코드 문자열이 같아도 scope change가 있을 수 있다. one-to-many/many-to-one 셀은 임의 가중분할이 아니라 공통 상위 aggregate로만 비교해야 한다.
- **non-suppressed cell count ≠ 2-part outcome coverage**: 도시-연도 단순 non-suppressed 개수가 있어도, 같은 KSIC 중분류가 두 구에서 모두 공개되지 않으면 남/북구형 share의 분자·분모를 만들 수 없다.

## 누수 또는 사후선택 위험

1. 개별 지자체 웹페이지를 탐색하여 표가 있는 도시만 남기면, 결과값을 보지 않아도 **availability-based city selection**이 된다. 전국 exact-two-general-gu 명부를 먼저 잠그고 모든 도시에 같은 스키마 질의를 적용해야 한다.
2. mask matrix를 열어 공개 셀이 많은 도시·연도·중분류만 후보로 선택하면 **coverage-based post-selection**이다. mask 기준, 필수 셀집합, 최소 pairwise coverage, 탈락 규칙을 mask 패턴 조회 전에 hash-lock해야 한다.
3. 2015 KSIC9→2024 KSIC11 연결에서 맵핑 잘 되는 셀만 남기는 것도 후보 정의를 연결표 확인 후 바꾸면 선택 누수다. 공통 aggregate 규칙과 제외 사유를 수치 개봉 전 고정해야 한다.
4. `최소 두 독립 city-year`만으로는 독립성이 보장되지 않는다. 같은 기준연도 census의 도시 두 개는 city holdout일 수는 있지만 time holdout이 아니며, 같은 도시의 두 연도는 경계·모집단·KSIC 변화를 동반한다.

## 필수 반증시험

1. **전수 exact-two 시험**: 값 조회 전 2025Q2 SGIS 전국 시군구 layer에서 parent ordinary city별 `자치구가 아닌 구`를 계수하고, 포항·안양·안산·천안·전주 5개 명부와 일치하는지 검증한다. 개별 웹페이지는 보조 증거로만 쓴다.
2. **통계표 geography 시험**: 각 기준연도 table/RDC request의 지역 dimension에 부모 시와 두 일반구 코드가 별도 object로 존재하는지 schema-only로 검증한다. parent-city row만 있거나 자치구만 제공하면 FAIL이다.
3. **historical boundary 시험**: 통계표 기준연도의 두 구 코드·경계를 current 2025Q2와 비교하고, 신설·폐지·분할·합침·시도 코드 개편을 플래그한다. native historical unit 또는 공식 가역 overlay가 불가능하면 FAIL이다.
4. **KSIC 가역성 시험**: KSIC9→10→11 공식 fine-code 연계표로 출처/target division 집합을 산출한다. one-to-many·many-to-one·scope-change는 중분류 수준에서 임의 분할하지 않고, 사전 정의한 공통 aggregate로 완전 합산 가능할 때만 PASS한다.
5. **pairwise suppression 시험**: 각 city-year-division에서 두 일반구의 `published|zero|suppressed|missing|not_applicable|aggregate_only`를 각각 판정한다. 두 구 중 하나라도 `suppressed/missing/aggregate_only`면 그 division share는 생성하지 않는다. 잔차 복원·0 대체·임의 보간을 금지한다.
6. **동일 표 정의 시험**: 포항 2024와 비교 source의 `survey_unit`, `establishment_location_rule`, `sales_attribution_rule`, `VAT treatment`, `population_scope`, `reference_period`, `unit`, `preliminary/final` 전부를 일치 또는 사전 승인된 가역 변환으로 증명한다. 하나라도 UNKNOWN이면 confirmatory outcome으로는 FAIL이다.

## 수정 후 go/no-go

**no-go for performance; conditional only for bounded metadata recovery**를 유지한다.

C의 O1은 `시군구 metadata` 존재가 아니라 **사전 고정한 5개 exact-two-general-gu 명부 중 최소 discovery 1개·holdout 1개에서, 동일 기준연도의 두 일반구 코드·동일 KSIC native/common aggregate·pairwise non-suppressed 셀·동일 매출귀속 정의**가 모두 확인될 때만 go 후보가 된다. O2는 기관이 이 exact schema와 disclosure rule을 서면으로 보장할 때만 conditional을 유지한다. 현재 증거로는 일반구 행·historical boundary·KSIC9→11 가역성·pairwise suppression 중 어느 것도 PASS가 아니므로 actual 개봉, 도시 split, 수치 평가는 금지해야 한다.
