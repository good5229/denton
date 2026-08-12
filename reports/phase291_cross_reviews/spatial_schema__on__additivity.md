# Phase291 Round 1 — spatial schema가 additivity accounting을 검토

## 상대 제안 요약

Additivity accounting 메모는 명목·당해년가격의 화폐 level을
`CURRENT_PRICE_ADDITIVE` 후보로, 연쇄가격 실질 level을
`CHAIN_LINKED_NONADDITIVE`로 구분한다. 공간 route는 S1 시도→시군구를 먼저 검토하고,
혼합 universe가 실패하면 S3의 사전 고정된 동질 stratum으로 축소하며, S2 전국→시도는
동형성과 source 차이 때문에 세 번째에 둔다. 공식 parent row를 우선하고, 공식 parent가 없을
때는 complete child universe가 독립적으로 입증된 경우에만 derived parent를 제한적으로
허용한다. 또한 raw share·raw prediction과 reconciled prediction을 분리하고 closure를 예측
정확도로 해석하지 않는 계약을 제안한다.

본 검토는 이 방향을 대체로 지지하지만, `current-price`라는 회계 속성이 개별 KOSIS 지방작성
표의 parent-child 폐쇄성까지 자동으로 보장한다는 해석은 허용하지 않는다. 공간 스키마에서
price basis는 필요조건 하나일 뿐이고, table-local item, unit, child universe, symbol,
행정경계 vintage, 작성기관별 귀속·revision identity가 모두 닫혀야 한다.

## supported

1. **Current-price 화폐 level을 우선하는 회계 구분은 지지한다.** 명목 또는 당해년가격으로
   명시된 GVA는 S1의 가산성 감사 대상이 될 수 있고, 연쇄가격 실질 component 합은 parent
   구성에 쓰면 안 된다. 이는 현재 로컬 actual이 실질 연쇄가격 추출뿐이라는 blocker와도
   일치한다.
2. **S1을 S2보다 먼저 두는 판단은 지지한다.** 시도→해당 표가 직접 열거한 시·군·자치구는
   최종 공간배분 문제와 구조가 더 가깝다. 전국→시도 S2는 중앙 지역소득 source와 지방작성
   시군구 source의 attribution·release가 다를 수 있어 S1의 대체 증거가 아니다.
3. **Explicit official parent 우선 원칙을 지지한다.** 같은 table, item, unit, year, activity에
   parent row가 존재하면 observed parent actual로 보존해야 하며, child 합으로 덮어써서는 안
   된다.
4. **Raw와 reconciled 산출물의 분리를 지지한다.** Raw child share와 raw child level을 먼저
   보존하고, 완전 support에 적용한 reconciliation은 별도 lineage·hash·status를 가져야 한다.
   Reconciled closure는 회계 일관성이지 예측력의 증거가 아니다.
5. **Suppression·dash·blank를 0 또는 residual로 복원하지 않는 계약을 지지한다.** 기호 의미가
   공식 legend로 확인되지 않은 block은 제외되어야 한다.
6. **S3를 결과와 무관하게 사전 고정해야 한다는 원칙을 지지한다.** 광역시→자치구와 도→시·군은
   법적·통계적 child 유형이 다르므로 schema 단계에서 별도 estimand로 잠그는 것이 타당하다.

## conditionally_supported

1. **`CURRENT_PRICE_ADDITIVE` 판정은 table/block 단위로만 조건부 지지한다.** 공식 metadata가
   current-price item과 화폐 unit을 확정한 뒤에도, explicit parent와 exact expected child set이
   동일 모집단인지, symbol-free인지, parent-child residual이 사전 고정된 반올림 허용범위에
   드는지를 확인해야 한다. 이 전 상태명은 `CURRENT_PRICE_ADDITIVE_SCHEMA_CANDIDATE`가
   적절하다.
2. **S1 → S3 → S2 순서는 조건부 지지한다.** S1 full mixed-provider universe의 schema gate를
   먼저 수행하되, S3의 stratum과 전환 조건은 S1 결과를 보기 전에 고정해야 한다. S1이 실패한
   뒤 usable table이나 더 유리한 child 유형을 골라 S3를 정의하면 안 된다. S2는 동일 release와
   attribution을 입증한 schema calibration/control 역할로 제한한다.
3. **Derived parent는 매우 제한적으로 조건부 지지한다.** Official parent가 없는 경우 exact
   official child universe, unique mapping, symbol-free cells, other/extra-regio 처리, 동일
   population이 모두 입증된 block에서만 `DERIVED_COMPLETE_PARENT_EXPOST_ONLY`로 허용한다.
   Derived parent를 explicit parent와 같은 검증 대상으로 섞거나 baseline actual로 승격하지
   않는다.
4. **2020–2022를 첫 공통 구간으로 삼는 제안은 조건부 지지한다.** Metadata상 공통 support는
   설계 후보일 뿐 actual eligibility가 아니다. 각 reference year의 table-local code와 행정코드
   valid interval, item/activity identity, retrieval snapshot을 함께 잠가야 한다.
5. **산업 fallback I1 → I3 → I2는 공간 route가 사전 kill criterion으로 종료된 뒤에만 조건부
   지지한다.** 이는 공간과 산업 universe를 결과 후 교환하는 자유도를 만들면 안 되며, 별도
   authorization이 필요하다.

## unsupported

1. **Current-price item의 존재가 “회계상 가산성 문제를 원칙적으로 해소한다”는 넓은 표현은
   그대로는 지지하지 않는다.** 가격 basis는 chain-link 비가산성만 제거한다. 지방작성 표의
   지역귀속, 세금·보조금, extra-regio, activity total, revision 모집단 차이는 별도 closure
   blocker로 남는다.
2. **로컬 14개 또는 16개 표에 대한 포괄적 item 승인 주장은 지지하지 않는다.** Spatial memo의
   증거상 인천·경기는 item 대신 별도 dimension으로 명목·실질을 구분할 수 있으므로 즉시
   `UNKNOWN_UNIT_FAIL`이라고 단정할 수도 없고, 반대로 generic label만으로 승인할 수도 없다.
   Provider별 `(table_id, item/dimension code, selected member, unit, note receipt)` matrix가
   필요하다. 서울 T003도 주석으로 price basis를 확정하기 전에는 같은 상태다.
3. **Explicit parent row의 존재만으로 `explicit_official_parent` 자격이 완성된다는 해석은
   지지하지 않는다.** 현 단계에서는 `explicit_parent_key_present`일 뿐이다. Expected children,
   population, activity, boundary, symbol, closure가 모두 통과해야 complete official parent
   block이 된다.
4. **잠재 block 산술을 eligible block 근거로 사용하는 것은 지지하지 않는다.** Metadata의
   지역·활동·연도 곱은 dash, 누락, 경계, item 불일치, closure 실패를 제거하기 전 상한일 뿐이다.
5. **`crosswalk_weight=1`이 complete universe를 증명한다는 해석은 지지하지 않는다.** Direct
   mapping의 무가중성은 공간 대응 방식만 말하며 누락 child, 일반구 이중계상, 유효기간 중첩,
   population 동일성을 증명하지 않는다.

## veto

다음 해석 또는 구현은 공간 스키마 관점에서 veto한다.

1. 실질·연쇄가격·지수·증감률을 합산하여 parent current-price level을 구성하는 것.
2. 인천·경기 generic item을 별도 dimension member와 공식 metadata receipt 없이 승인하거나,
   generic이라는 이유만으로 조사 없이 영구 제외하는 것. 둘 다 provider-specific resolver를
   생략한다.
3. Explicit parent가 있는데 child 합으로 이를 대체하는 것, 또는 incomplete child 합을 derived
   parent로 명명하는 것.
4. Dash/X/blank/unknown other를 0, parent residual, 비례배분으로 복원하는 것.
5. Current geography snapshot을 2020–2022에 소급하거나, 일반구와 그 상위 시를 동시에 child로
   포함하거나, 자치구·일반구를 이름 suffix만으로 분류하는 것.
6. Raw 결과를 저장하지 않고 reconciled 결과만 제시하거나, reconciliation으로 생긴 closure를
   accuracy·성능 개선으로 주장하는 것.
7. S1 결과를 본 뒤 S3 stratum, provider table, activity, 허용오차 또는 S2 전환 여부를 선택하는
   것.
8. Target에서 파생됐거나 outer cutoff 이후 이용 가능한 사업체·종사자 feature를 사용하는 것.

## 필수 수정

1. Additivity 상태명을 두 단계로 분리한다. Metadata 단계는
   `CURRENT_PRICE_ADDITIVE_SCHEMA_CANDIDATE`, block gate 통과 후에만
   `CURRENT_PRICE_ADDITIVE_COMPLETE_BLOCK`을 부여한다.
2. 16개 provider별 item resolution matrix를 만든다. 최소 필드는 `org_id`, `table_id`,
   `item_dimension_id`, `selected_member_id`, `selected_member_label`, `price_basis`, `unit`,
   `official_note_hash`, `resolution_status`다. 인천·경기는 명목/실질 dimension member를 명시하고,
   서울 T003은 공식 주석이 없으면 fail-closed한다.
3. Parent 상태를 `explicit_parent_key_present`, `explicit_parent_value_present`,
   `complete_official_parent_block`, `derived_complete_parent_expost_only`로 구분한다. Derived와
   explicit block은 같은 claim으로 합치지 않는다.
4. S1/S3 전환을 사전 등록한다. Full S1의 provider·child-type universe, S3의 단 하나의 고정
   stratum, 전환 kill condition을 semantic hash로 잠그고 결과 후 subset 선택을 막는다.
5. Block key와 closure gate에 최소한 `(physical_source_hash, retrieval_or_release_vintage,
   table_id, item_member, unit, parent_code, exact_child_set_hash, activity_code, reference_year,
   boundary_snapshot_hash, population_contract_hash)`를 포함한다.
6. Machine gate는 expected child set exact equality, key uniqueness, symbol count 0,
   other/extra-regio disposition resolved, mapping overlap 0, fractional mapping 0, explicit-parent
   residual within preregistered rounding tolerance를 모두 요구한다.
7. Raw 계약에는 official parent, raw share, raw child prediction, raw sum, raw residual을 둔다.
   Reconciled 계약에는 method/version, input hash, reconciled share·level, residual을 별도로 두고 두
   계열의 lineage와 claim을 섞지 않는다.
8. Feature registry에 source family, physical hash, geography vintage, reference period,
   `available_from`, target-derived 여부, crosswalk mapping type을 기록한다. 하나라도 unresolved면
   `BLOCKED_FEATURE_ANALOG`를 유지한다.
9. 2020–2022는 common metadata segment로만 표기하고, current-price actual 수집·symbol audit·
   boundary validation 전에는 eligible outer 또는 block 수를 확정하지 않는다.

## 최종 판정

**`conditionally_supported`**.

Additivity accounting의 핵심 방향—current-price S1 우선, S3의 사전 고정 축소, S2 후순위,
explicit parent 우선, derived parent 제한, raw/reconciled 분리—은 공간 스키마와 양립한다. 다만
현재 증거는 가격 basis와 parent/child key의 존재를 확인한 단계다. 특히 인천·경기의 generic
item은 즉시 승인도 즉시 영구 veto도 아닌 provider-specific dimension resolution 대상이며,
서울 T003도 공식 price-basis receipt가 필요하다. 따라서 numeric authorization 전 판정은
`S1_CURRENT_PRICE_SCHEMA_CANDIDATE / BLOCKED_PENDING_ACTUAL_SYMBOL_CLOSURE_BOUNDARY_FEATURE_GATES`로
유지해야 한다.
