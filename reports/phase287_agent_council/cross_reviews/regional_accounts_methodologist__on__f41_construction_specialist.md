# D regional accounts → E F41 construction 교차검토

검토자는 target actual과 성능값을 열람하지 않았다. 판정 대상은 `사업체 소재지 × KSIC F41 × 연간 매출`에 대한 생산경계·통계단위·공간귀속의 타당성이다.

## 상대 memo에서 가장 강한 주장

- E는 F41과 F42를 같은 현장에 참여하는 별도 중분류로 분리하고, F42를 F41의 여집합으로 만드는 기존 방식을 명시적으로 기각했다. 이는 산업분류와 원·하도급 중복을 동시에 다루는 올바른 veto다.
- permit·start·completion이 계약·당해연도 생산금액과 같지 않으며, 기간 기성액이 계약액이나 임의 공정률보다 당해 활동에 더 가까운 지표라고 구분했다. 또한 BuildingHUB 완전 재수집을 데이터품질 회복으로만 인정하고 performance evidence로 자동 승격하지 않았다.
- `worksite_gu × contractor_establishment_gu × KSIC × period × amount` bridge, 민간/공공·건축/토목·원/하도급 coverage, historical event version을 공통 hard gate로 요구했다. 현재 performance route를 FAIL로 둔 결론은 D의 생산경계 심사와 일치한다.

## 가장 약한 증거

- `R1-F41-worksite-earned-amount`가 stage/area보다 낫다는 것은 개념적으로 타당하지만, **수행지 기성액이 사업체 소재지 매출의 구성요소라는 공식 회계 bridge**는 아직 없다. 시공자 ID가 있어도 한 사업체가 여러 지역 공사를 수행하고, 현장별 기성·공동도급·하도급 금액과 사업체 연간 매출의 인식시점·범위가 다를 수 있다.
- E는 수행지→사업체 소재지 bridge를 요구하지만 Eurostat의 건설현장 지역 KAU 예외를 충분히 operationalise하지 않았다. 1년 이상 존속하고 현장사무소가 관리하는 장기 현장은 별도 지역 KAU가 될 수 있고, 단기 현장은 모기업 local unit에 귀속될 수 있다. 모든 공사를 contractor establishment 주소로 되돌리거나 모든 장기공사를 수행지에 두는 단일 규칙은 둘 다 부정확할 수 있다.
- `active floor-area-days`는 물량·가격·공종·생산성·토목을 누락한 구조 proxy다. 완전한 event history가 생겨도 F41 매출 또는 GVA의 direct indicator가 되지 않는다.
- coverage gate에 필요한 공식 분모와 허용 결측/귀속률 문턱이 동결되지 않았다. 특히 BuildingHUB는 건축 인허가 체계라 F41의 토목 부분을 직접 포괄하지 않으며, 토목 분모가 없으면 “누락률 보고” 자체가 불가능하다.

## 누락된 공식 source

- Eurostat, *Manual on regional accounts methods*, construction/local KAU 절(특히 장기 현장 별도 local KAU와 단기공사 parent local unit 귀속)의 정확한 문단을 attribution rule에 직접 연결해야 한다. DOI: https://doi.org/10.2785/33649
- 국가데이터처/통계청의 제한접근 전국사업체조사·경제총조사·SBR에서 `establishment_id_hash`, `enterprise_id_hash`, 사업체 유형, 소재 일반구, KSIC revision/code, 연간 매출, imputation/coverage/suppression flag를 받아야 한다. 이 자료가 target benchmark이자 contractor bridge의 종착점이다.
- 국토교통부·포항시 또는 공사실적 보유기관의 공공+민간, 건축+토목 공사지 원장에 `project_id`, 원/하도급자 사업체 ID, 공동도급 지분, 현장사무소 시작/종료일, 당기·누적 기성액, 변경계약 이력이 필요하다. 현재 제시한 공식 source는 이 전체 계약을 충족한다고 확인되지 않았다.
- 동일 기준연도의 공식 건축/토목 및 공공/민간 모집단 총액·건수 분모가 필요하다. 이를 확보하지 못하면 확대추정도 coverage 주장도 금지해야 한다.

## 개념 불일치

- **target**은 사업체 소재지 연간 매출이고, BuildingHUB는 공사 수행지의 행정 상태·물량이다. 전자는 producer local unit의 회계 결과, 후자는 asset/site의 물리·행정 event다.
- **기성액**은 permit 면적보다 production flow에 가깝지만 여전히 worksite-based amount다. target의 사업체 소재지로 바꾸려면 원도급·하도급 중복제거와 장기 현장 local KAU 규칙을 포함한 공식 금액행렬이 필요하다.
- **F41 전체**에는 건물건설과 토목건설이 포함된다. 건축 인허가만으로 F41 전체를 대표하면 산업 coverage가 다르고, F42 전문공정은 같은 현장 물량에 섞인다.
- **매출과 GVA**는 다르다. 설령 매출비중 예측이 검증돼도 intermediate consumption을 별도 측정하지 않으면 GVA 정확도로 주장할 수 없다.

## 누수 또는 사후선택 위험

- current snapshot의 취소·변경·사용승인 정보를 과거 cutoff에 소급하면 미래정보 누수다. event별 `effective_at`과 당시 release snapshot/hash가 없으면 historical validation에 사용할 수 없다.
- 기존 discovery에서 관찰한 후보 성능이나 순위를 근거로 stage family, window, top-k 제거, 대형사업 문턱 또는 earned-amount 우선순위를 조정하면 사후선택이다. 우선순위는 생산경계와 source quality만으로 고정해야 한다.
- 공공/민간, 건축/토목, 원/하도급 중 성능이 좋은 subset을 outcome 개봉 후 선택하거나 unexplained missing을 0으로 처리하면 selection/coverage leakage다.
- 두 구 share를 독립 cell 두 개로 세면 2-part composition의 동일 오차를 중복 계산한다. 평가 단위는 city×year×sector의 한 composition이어야 한다.

## 필수 반증시험

1. **공간단위 시험**: outcome을 열기 전에 모든 관측 공사금액을 `worksite_gu × contractor_establishment_gu × duration_class(<1y/≥1y) × main/subcontract × KSIC` 행렬로 작성한다. 교차구 금액이나 장기 현장 금액이 무시할 수 없으면 단순 수행지 또는 단순 본점귀속을 반증한다.
2. **회계 bridge 시험**: contractor establishment별 당해 공사 기성액 합을 같은 사업체의 공식 연간 매출과 reconcile하고, 타지역 공사·비건설 매출·공동도급·하도급 중복·시점차 residual을 별도 열로 보고한다. 사전 허용 coverage/잔차 gate를 넘으면 performance route를 중단한다.
3. **산업 coverage 시험**: 공식 분모로 건축/토목, 공공/민간, F41/F42, 원/하도급의 관측률을 산출한다. 토목 또는 민간 분모가 없거나 큰 gap이 설명되지 않으면 F41 전체 후보를 반증한다.
4. **vintage 시험**: cutoff 당시 이용 가능 event만으로 만든 후보와 current snapshot 복원 후보를 비교한다. 취소·변경·후행승인 제거가 route/candidate 선택을 바꾸면 retrospective 후보를 기각한다.
5. **negative controls**: spatial permutation, future-event placebo, 계약총액 placebo, top-1/top-k 제거를 사전등록한다. true mapping이 permutation보다 안정적으로 우수하지 않거나 개선이 대형 현장 하나에 의존하면 반증한다.
6. **composition 시험**: 1개 log-ratio 또는 한쪽 share로 primary loss를 계산하고 두 구 cell을 독립 표본으로 쓰지 않는다.

## 수정 후 go/no-go

**수정 후 판정: no-go for current performance; conditional only for evidence recovery.**

- BuildingHUB 완전 재수집과 versioned event audit에는 go.
- `R1-F41-building-stage-stock`은 완전수집 후에도 구조·시간 진단까지만 허용하며, 공식 수행지↔생산자 사업체 금액 bridge와 토목 분모 없이는 performance route로 no-go다.
- `R1-F41-worksite-earned-amount`는 공식 공공+민간·건축+토목 원장, 장기현장 local KAU 규칙, contractor establishment bridge, 독립 사업체 매출 benchmark가 모두 PASS할 때만 conditional reopen이다.
- 매출 또는 GVA 정확도 주장, Phase279/final cube 연결은 위 gate와 독립검증 전까지 veto한다.
