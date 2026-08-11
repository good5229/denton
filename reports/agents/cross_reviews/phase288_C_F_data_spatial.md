# Cross-review

검토 쌍은 C `official_data_and_web_evidence_scout`와 F `spatial_attribution_and_gis_auditor`다. C가 고정한 공식 source ledger와 F가 요구한 공간·시점 귀속 계약을 서로 대조했다. 이 검토는 source의 존재와 mapping 가능성을 구분하며, target actual을 사용하지 않는다.

## 사실과 추론이 섞인 부분

- C가 확인한 사실은 BuildingHUB에 `sigunguCd`, `bjdongCd`, `platPlc`와 세 event date가 있고 source가 국토교통부 공식 API라는 점이다. 이를 곧바로 “과거 event 시점의 공식 수행지 귀속 가능”으로 넓히면 추론이 된다. 현재 코드가 event 당시 코드인지 정정 후 현행 코드인지에 관한 semantics와 code validity가 없다.
- F가 확인한 사실은 현재 로컬 경계 자산이 남·북구 source geometry를 포항시 하나로 union해 구별 PIP에 쓸 수 없고, 법정동 universe의 유효기간이 비어 있다는 점이다. 따라서 PIP·historical-boundary 귀속은 실행할 수 없다. 다만 좌표가 없다는 사실만으로 BuildingHUB의 source-provided 일반구 코드를 전부 무효라고 단정할 수는 없다. 그 코드는 `current_snapshot`의 code-partition provenance 진단에는 쓸 수 있지만, `official_time_valid_code`나 historical PIP로 부를 수 없다.
- F의 `abolished_or_unknown` 항목이 수집기에 포함됐다는 관찰은 사실이지만, 이를 곧바로 잘못된 commission으로 판정하거나 해당 항목을 제거하자는 것은 공식 유효기간을 확보하기 전의 추론이다. unknown을 조용히 제외하는 것도 universe 누락을 만들 수 있으므로 원행은 보존하고 temporal status만 실패 또는 미확인으로 둬야 한다.
- C가 포항시 공사대금지급 live register에서 확인한 표시 건수와 지급유형은 retrieval 시점 화면의 사실이다. 이를 특정 기간의 완전 모집단, 수행지별 기성, 민간 포함 F41 활동으로 해석하는 것은 근거가 없다.
- C가 확인한 하수도 GIS layer와 시설 detail은 current interactive service의 존재를 보여준다. 이것이 포항 전체를 포괄하는 공식 처리구역, 기준연도별 polygon 또는 남·북구 service fraction이라는 추론은 공식 페이지의 부분 coverage·계획구역·비법적효력 경고와 충돌한다.

## 누락된 공식자료

- source ledger에는 경계·crosswalk source 자체가 등록돼 있지 않다. F가 인용한 SGIS 원천도 implementation input으로 쓸 경우 `source_id`, boundary version/effective period, license, local raw path, SHA-256을 가진 별도 ledger row가 필요하다.
- BuildingHUB ledger row의 local raw는 API metadata HTML이다. 실제 event dataset은 Phase287 manifest·raw page SHA·retrieval snapshot과 별도 연결돼야 raw 원문 보존 gate를 증명할 수 있다.
- 2015~2024 event date에 유효한 일반구·법정동 코드의 `valid_from/valid_to`, 변경고시, 공식 temporal crosswalk 및 남·북구 내부경계 vector가 없다.
- BuildingHUB record와 공식 지번 point/parcel을 잇는 versioned key, 좌표·CRS·정밀도, 주소 정정·변경 이력이 없다.
- 조달청 계약과 포항시 지급자료에는 공사 수행지의 구조화 주소/geometry, 계약·변경·지급·준공 공통키, 건축/토목 및 F41/F42 구분이 없다. 발주기관·업체 주소와 계약명 텍스트는 대체할 수 없다.
- F37에는 시설별 공식 처리구역 원본, polygon 기준연도·고시 버전, 시설×구 공식 fraction 또는 관로·유량계 발생지 귀속표, 역외유입, 시설 통폐합·처리구역 변경 crosswalk가 없다.
- ledger의 필수 provenance 필드는 채워졌지만 license/redistribution을 표현하는 전용 열이 없다. 특히 interactive GIS와 포항시 live page는 geometry 재배포 가능 여부가 미확인이다. `UNKNOWN` release/revision과 모집단 분모도 결측으로 명시돼야 한다.
- 사업체 local-unit 소재지와 수행지·서비스 발생지를 잇는 공식 집계 bridge는 어느 source에도 없다. 공간귀속이 가능해져도 target 공간개념과 같아지는 것은 아니다.

## 공간·시점·산업 정의 오류

- BuildingHUB의 수행 필지와 target의 사업체 local-unit 소재지는 다른 공간객체다. source code로 남·북구가 나뉘어도 수행지 활동을 사업체 소재지 F41 매출로 승격할 수 없다.
- `current_snapshot_retrospective_reconstruction`에 과거 event date가 있다는 사실은 historical as-of vintage를 만들지 않는다. 현재 경계나 현재 정정된 행정코드를 과거 event에 소급하면 temporal mismatch다.
- 법정동, 행정동, 일반구, 부모 시를 이름·prefix로 연결하거나 포항시 union geometry를 남·북구 PIP에 쓰면 공간단위 오류다.
- F37 시설 point·시설주소는 처리 서비스 발생지 polygon이 아니다. 공식 service fraction 없이 시설 소재 구에 전량 귀속하거나 면적·인구·용량으로 나누는 것은 hard gate 우회다.
- BuildingHUB 건축행정정보는 KSIC F41 전체를 직접 분류하지 않는다. 토목 누락, F42 혼입 가능성, 원·하도급·민간/공공 범위 및 금액 인식시점 차이가 남는다.
- 조달 계약금액은 commitment이고 지급 register의 지급액은 지급유형별 flow다. 둘을 기성·준공 또는 연간 매출로 동일시하거나 다년도 계약을 계약연도에 전액 배치하면 시점·경제개념 오류다.
- K-eco 초기연도 `처리량`과 이후 `방류량`은 원 semantics를 보존해야 하며 서로 이름만 바꿔 연결하면 안 된다.

## 실행 불가능한 제안

- 현 GPKG로 남·북구 PIP, 경계거리, code-vs-geometry agreement를 계산하는 것은 내부경계가 제거돼 실행 불가능하다.
- 모든 BuildingHUB row에 대해 `official_time_valid_code` 판정을 내리는 것은 code effective date가 없어 불가능하다. 현재 가능한 것은 source-provided code와 query partition의 일치 여부를 current-snapshot 진단으로 보존하는 것뿐이다.
- `abolished_or_unknown`을 일괄 제거해 universe를 “수정”하는 것은 공식 유효기간 없이 실행해서는 안 된다. retained-but-unresolved와 excluded-out-of-period를 구분해야 한다.
- 조달청 기관/업체 주소 또는 포항시 계약명 text parsing으로 수행지를 확정하는 mapping은 실행 금지다.
- current interactive 하수도 map을 캡처·digitizing해 historical polygon으로 만들거나, 시설주소·용량·수혜인구로 service fraction을 만드는 것은 실행 금지다.
- 미귀속률·다중귀속률·경계오차율을 자료 부재 상태에서 0으로 채우는 것은 불가능하며 `NOT_ESTIMABLE`로 남겨야 한다.
- F가 제안한 상세 audit schema는 필요한 계약으로 타당하지만, geometry·boundary vintage·crosswalk가 없는 source에 임의의 PASS 값을 채워 완성된 attribution table처럼 제시할 수 없다.

## 과대주장 가능성

- BuildingHUB 수집 completeness와 observed PK uniqueness를 공간 completeness, historical coverage 또는 공식 공사 모집단 coverage로 부를 위험이 있다.
- source-provided 구 코드의 높은 채움률을 official historical spatial attribution PASS로 오인할 위험이 있다.
- official source라는 이유만으로 source 안의 모든 필드·파생 mapping이 공식 또는 target-aligned라고 주장할 위험이 있다.
- 허가·착공·사용승인 세 event를 서로 독립적인 source로 세거나 공통 mapping의 일치를 복수 evidence로 부풀릴 위험이 있다.
- 조달 계약과 시 지급자료의 public-only coverage를 민간 포함 F41 전체로 확대할 위험이 있다.
- 하수도 GIS가 공식기관 사이트라는 사실을 polygon completeness·법적효력·historical vintage의 증거로 바꾸어 말할 위험이 있다.
- 모든 공간귀속 문제가 해결되더라도 수행지 또는 서비스 발생지와 사업체 소재지 사이 construct bridge는 별도다. 공간 gate PASS를 target 적합성으로 해석할 수 없다.

## 수정된 권고안

1. `phase288_source_ledger.csv`의 현재 판정을 유지한다. BuildingHUB만 `USE_FOR_BUILDING_EVENT_SHADOW_ONLY`, 조달계약은 수행지 key 전까지 구 배분 제외, 포항 지급자료는 linkage discovery-only, F37 GIS는 polygon vintage와 이용조건 확보 전 mapping 제외다.
2. BuildingHUB는 두 층으로 분리한다. 수집층에서는 Phase287 raw·manifest SHA와 API metadata를 연결해 `current_snapshot_retrospective_reconstruction`을 보존한다. 공간층에서는 `source_code_current_snapshot` 진단만 허용하고 event-date code validity, PIP, boundary error는 `NOT_ESTIMABLE`로 둔다.
3. `abolished_or_unknown` record는 raw와 denominator에서 지우지 않는다. 공식 유효기간이 확보될 때까지 `code_status_on_event=unknown`과 temporal limitation을 기록하고, 제외 여부를 결과를 보기 전에 공식 rule로만 결정한다.
4. Route A의 수치 shadow 실행 여부는 source existence와 spatial hard gate를 분리해 Sol이 판정해야 한다. 현재 근거는 data-collection/structural diagnostic에는 충분할 수 있지만 historical worksite attribution 또는 establishment-location bridge를 입증하지 않는다.
5. Route B는 공식 처리구역 polygon+vintage, 공식 시설×구 fraction, 관로·유량계 발생지 표 중 하나가 raw로 확보될 때까지 `blocked_by_missing_spatial_attribution`을 유지하고 수치 scenario를 만들지 않는다.
6. 다음 evidence-acquisition 우선순위는 경계·코드 temporal source와 BuildingHUB event raw lineage 등록, 그다음 구조화 수행지×계약/지급 연결키, 마지막으로 F37 official service-origin mapping이다. 각 source는 ledger 필수 provenance와 license 상태를 함께 갖춰야 한다.
7. 어떤 경로를 택해도 미귀속·다중귀속·boundary ambiguity·vintage mismatch를 분모에서 제거하지 않고, 계산 불가를 0으로 대체하지 않으며, final cube에는 연결하지 않는다.
