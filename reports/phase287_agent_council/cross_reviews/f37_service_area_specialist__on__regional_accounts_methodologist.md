## 상대 memo에서 가장 강한 주장

D의 가장 강한 주장은 **F37 service-area mapping이 완전해져도 사업체 소재지 매출의 producer-location mapping이 되지는 않는다**는 veto다. F37 domain에서 이 주장은 타당하다. 다음 다섯 층은 서로 바꿔 쓸 수 없다.

| 층 | 관측대상 | 공식 polygon/flow가 증명할 수 있는 것 | 증명하지 못하는 것 |
| --- | --- | --- | --- |
| service area | 하수 발생·수요지 | 계획상 어느 구역이 어느 시설 계통에 연결되는지 | 실제 연간 유량, 생산자 소재지, 매출 귀속 |
| facility | 물리적 처리장 | 시설 위치·용량·가동 및 facility ID | 운영 사업체/local unit의 소재지·산업·매출 |
| physical activity | 유입·처리·방류 flow | 계측 coverage와 회계가 완전할 때 발생지→시설의 물리량 | 거래가격, 운영수입, 보조금, 비시장산출, F37 매출 |
| operator local unit | 생산 활동을 수행하는 사업체/local unit | 별도 공식 unit bridge가 있을 때만 시설 운영자와 생산지 연결 | service polygon이나 시설주소만으로는 식별 불가 |
| establishment sales target | 사업체 소재지 기준 연간 매출 | 동일 사업체 ID·연도·KSIC·매출의 공식 monetary bridge가 있을 때 직접 연결 | 물리량의 크기만으로 매출 또는 GVA를 식별 불가 |

따라서 service polygon은 **발생지 구조**, 유량계는 **물리적 activity**, 시설 소재지는 **처리 장소**를 각각 개선한다. 어느 것도 단독으로 `facility_id ↔ operator establishment/local unit ↔ producer gu ↔ F37 annual sales` bridge를 만들지 않는다. F의 service-fraction route는 서비스권역 오류를 막는 필요조건일 수 있지만, D의 producer-location gate를 통과시키는 충분조건은 아니다.

## 가장 약한 증거

D의 veto 방향은 맞지만, 이를 한국 F37 target에 적용하는 직접 증거는 아직 약하다.

- Eurostat의 local KAU·producer residence 원칙은 강한 방법론 근거지만 한국 전국사업체조사의 사업체 매출 배분 규칙, 지방공기업/민간위탁 하수처리의 local-unit 판정, 운영수입 귀속을 직접 규정하는 한국 공식 계약은 아니다.
- D memo는 `operator local unit ↔ facility ↔ local-unit 매출/산출`이 필요하다고 정확히 지적하지만, 현재 공식 공개 시설 파일의 `운영주체`, `위탁업체명`이 어느 사업체 ID·어느 구 소재 local unit을 뜻하는지, 매출이 시설별인지 본사/기업 전체인지 확인하지 못했다.
- 처리시설이 독립 사업체인지, 포항시의 비시장 생산 unit인지, 민간 위탁업체의 현지 사업체인지, 또는 한 operator가 여러 시설을 묶어 운영하는지의 공식 분류가 없다. 따라서 현 단계 veto는 “현재 evidence로 direct indicator라 부를 수 없음”에는 충분하지만 “모든 가능한 공식 bridge에서도 불가능”을 증명하지는 않는다.
- D가 요구한 `facility_year_district_fraction`은 service-origin bridge를 설명하지만 producer-location 매출 bridge의 필수열은 아니다. 생산자 매출을 직접 관측할 수 있다면 service fraction은 보조 진단일 뿐이며, 이를 같은 hard gate 안에서 혼합하면 두 공간개념이 다시 섞일 수 있다.

## 누락된 공식 source

즉시 필요한 것은 추가 polygon보다 먼저 **한국 제도에 맞는 production-unit ledger**다. 기관 요청 시 최소 다음 공식 source와 열이 필요하다.

1. 포항시/시설 운영기관의 시설 운영·위탁·소유 변경대장: `facility_id`, `contract_id`, `asset_owner_type`, `operator_legal_entity_id_hash`, `operator_establishment_id_hash`, `operator_establishment_address_code`, `operation_scope`, `contract_start_date`, `contract_end_date`, `facility_specific_contract_flag`, `joint_facility_contract_id`, `change_effective_date`.
2. 통계청 또는 승인된 제한접근 사업체자료의 unit bridge: `reference_year`, `enterprise_id_hash`, `establishment_id_hash`, `establishment_admin_district_code`, `ksic_revision`, `ksic_code`, `primary_activity_flag`, `establishment_type`, `annual_sales_amount`, `sales_definition_code`, `observation_source`, `imputation_flag`, `confidentiality_flag`, `release_date`, `revision_date`.
3. 지방공기업/일반회계 및 민간위탁의 시설별 monetary ledger: `reference_year`, `facility_id`, `operator_establishment_id_hash`, `operating_revenue`, `service_fee_revenue`, `subsidy_amount`, `nonmarket_output_flag`, `vat_treatment`, `intra_entity_transfer`, `allocation_method`, `currency_unit`, `provisional_final_flag`.
4. 보조적인 service/activity evidence: 공식 처리구역 GIS의 `facility_id`, `polygon_version`, `valid_from`, `valid_to`, `geometry`, 그리고 유량계 원장의 `meter_id`, `source_area_id`, `facility_id`, `period_start`, `period_end`, `volume`, `unit`, `quality_flag`, `estimated_flag`, `interdistrict_or_external_flag`.

모든 bridge는 동일한 hash-고정 reference year와 유효기간을 가져야 한다. 업체명 문자열·현재 주소 geocoding·시설 소재지로 사업체 ID를 추정하는 것은 공식 source가 아니다.

## 개념 불일치

D의 producer-location veto를 F37에 적용하면, 실험 후보는 다음처럼 재분류되어야 한다.

- `service_area_weighted_inflow`: 발생지/수요지 기준의 물리량 구조 proxy. 공식 polygon과 발생지 flow가 있어도 producer-location 매출의 direct indicator가 아니다.
- `facility_location_weighted_flow`: 처리장 수행지 기준 물리량이며 시설주소 shortcut이므로 금지한다. 처리장이 있는 구에 100% 귀속해도 operator local unit이나 매출 귀속을 증명하지 않는다.
- `capacity_fraction`: 설계 stock이며 실제 activity도, 발생지 fraction도, producer revenue도 아니다. 금지한다.
- `operator_local_unit_revenue`: 동일 연도·KSIC·사업체 ID로 target 계약과 일치할 때만 bottom-up 또는 pseudo-bottom-up bridge 후보가 된다.
- `facility-linked operating revenue`: 시설별 회계가 공식적으로 local unit 매출에 포함되는 규칙과 중복제거가 확인될 때만 후보가 된다. 위탁비용, 보조금, 비시장 산출과 사업체 매출은 자동 동치가 아니다.

핵심 수정은 “service fraction을 확보하면 F37 spatial attribution이 해결된다”를 “service-origin attribution만 해결된다”로 낮추는 것이다. target이 사업체 소재지 매출이면 primary bridge는 operator local unit이고, polygon/flow는 mechanism audit 또는 별도 구조 proxy다.

## 누수 또는 사후선택 위험

- target을 본 뒤 service-origin, 시설 소재지, operator 본사, operator local unit 가운데 가장 가까운 공간귀속을 고르면 정의 사후선택이다.
- 유입량·처리량·방류량·처리인구·시설용량·위탁비용 중 결과가 좋은 것을 고르거나 혼합하면 candidate-family 누수다. 특히 2015–2016 `처리량`을 후년 `방류량`과 동일시하면 정의 변화까지 숨긴다.
- 현재 operator 주소나 현재 시설-운영자 계약을 과거 연도에 소급하면 current-vintage leakage다. 통폐합·증설·관로전환·운영계약 변경의 effective date가 필요하다.
- 사업체 매출 microdata로 facility↔operator 문자열 연결을 튜닝하거나, suppressed cell을 facility flow 합에 맞춰 복원하면 outcome leakage다.
- 한 operator가 여러 시설을 운영하거나 한 시설에 여러 계약자가 있을 때 이를 1:1로 강제하면 중복/누락이 생긴다. 시설별 물리량 합=1과 사업체 매출 합=1은 서로 다른 회계이며, 하나의 closure가 다른 하나를 검증하지 않는다.

## 필수 반증시험

1. **Unit-linkage coverage test:** outcome 값을 열기 전에 공식 `facility_id ↔ operator_establishment_id_hash ↔ reference_year` bridge를 고정한다. active facility-year 중 미연결·다중연결·유효기간 충돌이 하나라도 있거나 coverage가 사전 임계치 미만이면 producer bridge를 기각한다.
2. **Producer/service disagreement test:** 공식 bridge만으로 `(producer gu, facility gu, service-origin gu)` 전이표를 만든다. 비대각 질량 또는 연도별 전환이 사전 허용치를 넘으면 service fraction을 producer-location fraction으로 쓰는 가설을 기각한다. 이 검사는 target 매출 없이 수행 가능하다.
3. **Monetary reconciliation test:** 시설별 운영수입/서비스수수료/보조금/비시장산출을 operator local-unit 회계와 분리해 합산하고, 동일 unit·기간의 공식 사업체 매출과 사전 허용오차 내 reconcile되는지 확인한다. 시설별 배분규칙이 없거나 기업 전체 매출만 있으면 pseudo-bottom-up claim을 기각한다.
4. **KSIC and local-unit test:** 각 operator establishment가 해당 연도 KSIC F37의 primary local unit인지 확인한다. 본사·ancillary unit·타산업 복합사업체·지방정부 비시장 unit을 구분할 수 없으면 direct F37 indicator claim을 기각한다.
5. **Physical-flow sufficiency negative control:** true service polygon/flow-meter mapping과 임의 spatial permutation을 비교하기 전에, 둘 모두 producer local-unit 위치를 전혀 바꾸지 않는다는 것을 확인한다. polygon 개선만으로 producer share가 바뀐다면 생산자와 발생지를 혼동한 구현이므로 즉시 FAIL이다.
6. **Vintage/change test:** 운영계약, 시설 통폐합, 관로 및 polygon 변경을 effective date로 재생한다. current snapshot과 historical replay의 연결이 다르거나 과거 snapshot hash가 없으면 해당 연도 confirmatory 사용을 금지한다.

## 수정 후 go/no-go

**현재 수정 후 판정: no-go for F37 numeric candidate; conditional for bridge recovery.** D의 producer-location veto를 유지한다.

- **go 가능한 조사:** outcome-blind하게 공식 시설↔operator establishment/local unit↔연도 bridge와 시설별 monetary ledger를 요청·해시·검증하는 작업, 그리고 별도로 polygon/flow-meter가 service-origin과 physical activity만을 증명하도록 metadata를 복구하는 작업.
- **conditional 재심:** 모든 unit-linkage, KSIC, reference-period, monetary-reconciliation, confidentiality 및 historical-vintage gate가 PASS하고 독립 benchmark가 확보된 경우에만 `operator_local_unit_revenue` route를 재심한다. 그 경우에도 service fraction은 producer 매출 배분변수가 아니라 보조 mechanism/negative-control evidence다.
- **no-go:** 공식 polygon 또는 flow-meter만 확보한 상태에서 F37 사업체 소재지 매출 share를 계산·평가하는 것, 시설주소/용량/처리인구/물리량만으로 operator 매출을 배분하는 것, operator 명칭·현재 주소로 과거 사업체를 추정 연결하는 것, 또는 service-origin 결과를 매출/GVA 정확도로 주장하는 것.

즉시 재개조건은 polygon 단독이 아니라 공식 `facility_id × operator_establishment_id × reference_year` bridge와 일치하는 monetary/KSIC 계약이다. 이것이 없으면 수정 후 결론도 fail-closed다.
