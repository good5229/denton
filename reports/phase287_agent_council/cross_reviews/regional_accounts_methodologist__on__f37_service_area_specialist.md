# D regional accounts → F F37 service-area 교차검토

검토자는 target actual과 성능값을 열람하지 않았다. 판정 대상은 `사업체 소재지 × KSIC F37 × 연간 매출`에 대한 생산경계·통계단위·공간귀속의 타당성이다.

## 상대 memo에서 가장 강한 주장

- F는 시설주소, 처리 서비스권역, 하수 발생지, 관로/유량계 flow를 명확히 분리했다. 시설소재지 100% 귀속과 capacity-only fraction을 금지하고, 동태적 관로변경·통폐합·역외유입을 year-specific mapping에 포함시킨 것은 강한 provenance gate다.
- 연도별 raw header에서 `처리량`, `유입하수량`, `방류량`과 단위의 차이를 확인하고 서로 자동 동치화하지 않았다. current file/hash가 과거 당시-가용 vintage를 뜻하지 않는다는 판정도 타당하다.
- 공개 증거로 service fraction을 만들지 않고 즉시 계산을 no-go로 둔 결론은 fail-closed 원칙에 부합한다. GIS/처리인구 route보다 관로·유량계 원장을 우선하는 것도 “실제 발생 flow”를 추정하려는 목적에는 합리적이다.

## 가장 약한 증거

- 제안한 두 route는 **발생지→시설 service fraction**을 정교하게 만들지만 target은 **생산자 사업체 소재지 매출**이다. mapping gate가 전부 PASS해도 소비/발생지 비중이 producer local-unit 매출비중으로 바뀌지는 않는다. 현재 설계에는 이보다 선행해야 할 production-unit H0 gate가 없다.
- 시설 실제 유입량에는 가정·사업체 하수, 침입수/누수, 외부반입, 산업폐수, 계절·강우 효과가 섞일 수 있다. 처리인구·발생량·계측량이 F37 사업체 매출의 청구기준, 보조금, 위탁운영비 또는 비시장 산출과 어떤 회계관계를 갖는지 공식 evidence가 없다.
- 독립 구×F37 매출 actual이 존재하면 empirical proxy 적합성을 평가할 수는 있지만, 좋은 결과만으로 production boundary 일치나 direct indicator 지위를 증명할 수는 없다.
- Eurostat manual을 인용했지만, 생산 거래의 기본 귀속이 소비자/service region이 아니라 producer local unit의 residence라는 적용이 hard gate에 반영되지 않았다.

## 누락된 공식 source

- Eurostat, *Manual on regional accounts methods*의 residence/local producer 원칙과 utilities 사례를 production-unit H0의 근거로 직접 연결해야 한다. DOI: https://doi.org/10.2785/33649
- 국가데이터처/통계청의 제한접근 전국사업체조사·경제총조사·SBR에서 `operator_enterprise_id_hash`, `operator_establishment_id_hash`, 사업체 소재 일반구, KSIC code/revision, annual sales, observation/imputation/coverage/suppression flag가 필요하다.
- 포항시·운영기관의 `facility_id ↔ operator enterprise/local unit` 공식 연계표, 위탁계약 effective dates, operator 사업체 주소, 본부/사업소/처리장 조직관계가 필요하다.
- producer-side 회계자료로 `facility/local_unit operating revenue`, 사용료 청구수입, 위탁운영비, 보조금, 비시장 산출 여부, 내부거래 처리, 기준기간이 필요하다. service polygon과 flow ledger만으로 대체할 수 없다.
- 공식 하수도통계/운영 원장의 각 유량 개념에 대해 생활·산업·침입수·외부반입 포함규칙, 계측/추정 여부 및 단위 dictionary가 필요하다.

## 개념 불일치

- **시설 소재지**는 처리 자산의 위치, **service area**는 소비·발생지, **producer establishment**는 F37 서비스를 생산·회계기록하는 local unit이다. 셋은 일치할 수도 있으나 동일하다고 가정할 수 없다.
- Route 1/2가 산출하는 fraction은 “어느 구에서 유입이 발생했는가”에 답한다. target은 “어느 구에 소재한 F37 사업체가 매출을 기록했는가”이므로 질문 자체가 다르다.
- 처리량은 시설 운영의 직접 물리활동 지표지만 매출의 직접지표가 아니다. tariff, 계약, 보조금, 위탁방식, 비시장 생산 때문에 동일 flow도 매출·GVA 관계가 달라질 수 있다.
- 매출을 검증해도 GVA로 확장할 수 없다. output과 intermediate consumption을 생산자 local unit별로 측정하지 않으면 GVA 정확도 주장은 금지해야 한다.

## 누수 또는 사후선택 위험

- target을 본 뒤 GIS 면적, 처리인구, 생활/산업 발생량, 시설유입량을 혼합하거나 Route 1/2를 선택하면 사후선택이다. route 우선순위와 fraction basis는 metadata·계측 coverage만으로 사전 고정해야 한다.
- 현재 계획도나 최신 관로망을 과거 연도에 적용하면 신설·통폐합·우회 이후 정보를 소급하는 vintage leakage다. `effective_from/to`와 당시 release/hash가 없으면 해당 연도 mapping을 열지 않는다.
- target과 가까운 사업체수·종사자수·매출 분포를 service-area overlay 가중치로 사용하면 outcome-derived leakage다. 공식 유량/처리인구 외 사후 보정은 금지한다.
- 남·북구 share 두 개를 독립 관측치로 세면 동일 composition의 오차를 중복 계산한다.

## 필수 반증시험

1. **production-unit H0**: `facility_id × year`를 `operator enterprise/local unit × establishment_gu × KSIC × operating revenue/output`에 공식 연결한다. service area가 두 구에 걸쳐도 producer 매출이 한 local unit에 중앙 기록되는 사례가 있으면 service fraction을 매출 귀속으로 쓰는 주장을 반증한다.
2. **service-versus-producer 시험**: outcome 개봉 전 `source_gu → facility → operator_establishment_gu` 3단계 행렬을 작성하고 service-origin share와 producer-location share를 별도로 산출한다. 두 공간개념이 다른데 이를 하나로 합치면 route를 중단한다.
3. **flow composition 시험**: 생활·사업체/산업·침입수·외부반입·우회 component를 분리하고 시설 총 유입과 reconcile한다. 분해 불가 component나 결측이 사전 허용범위를 넘으면 F37 매출 proxy를 반증한다.
4. **동태·vintage 시험**: 통폐합·증설·관로전환 전후로 year-specific mapping을 재현한다. 최신 network를 과거에 적용했을 때와 결론이 달라지면 current mapping의 historical 사용을 기각한다.
5. **negative controls**: facility-address allocation, capacity fraction, 인구-only fraction, spatial permutation/randomized flow, future-network placebo를 사전등록한다. 정식 mapping이 단순 control보다 안정적으로 우수하지 않으면 proxy 적합성을 기각한다.
6. **composition 시험**: primary loss는 한쪽 share 또는 1개 log-ratio로 composition당 한 번 계산하며, city-year를 독립 holdout 단위로 둔다.

## 수정 후 go/no-go

**수정 후 판정: no-go for F37 performance; conditional only for evidence recovery.**

- F가 제안한 GIS/유량계 route는 service-area evidence recovery와 하수 발생·시설부하 연구에는 conditional go다.
- 그러나 현 target인 사업체 소재지 F37 매출에는 새 **H0 producer-location gate**가 먼저 필요하다. `facility ↔ operator local unit ↔ 사업체 소재지 매출/산출`의 공식 연결이 없으면 service fraction이 완성돼도 performance route는 no-go다.
- H0, 독립 official outcome, historical mapping, flow reconciliation을 모두 통과한 경우에만 service-origin 지표를 “구조 proxy”로 제한 평가할 수 있다. direct sales indicator 또는 GVA 정확도로의 해석은 veto한다.
- 위 gate 전에는 후보 share·numeric metric·Phase279/final cube 연결을 금지하고 `blocked_by_missing_spatial_attribution` 또는 `blocked_by_missing_outcome`으로 종료한다.
