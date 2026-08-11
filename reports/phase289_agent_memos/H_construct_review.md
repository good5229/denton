# 역할

`economic_construct_reviewer`의 Phase289 Round 0 독립 메모다. 검토 대상은 GVA·매출·종사자·사업체·생산·출하·전력·시설량 사이의 측정 관계, 상위 actual에서 세부 target으로 전이할 때의 한계, 업종별 선택 feature와 공통 feature, negative control과 veto다. 이 메모는 모델을 선택하거나 outer actual을 열지 않으며 새로운 성능 수치를 계산하지 않는다.

판정 단위는 항상 `target variable × 통계단위 × 공간귀속 × 산업분류 × 기준시점 × 가격·회계기준`의 결합이다. 공식자료라는 이유만으로 GVA actual과 동일해지지 않으며, 어떤 자료가 자체 construct의 actual이어도 다른 target에는 proxy일 수 있다.

검토한 저장소 기준은 Phase44/45·269·278·279·285·287·288 보고서와 Phase288 estimand/source 계약이다. 현재 branch는 `codex/pohang-phase289-upper-actual-analog-validation`, 기준 HEAD는 `89e42f376c400ae3fe586978beef1f0f71d8411f`다. 별도 issue/backlog는 제공되지 않았고 상위 agent가 `docs/dev-wiki/log.md`에 Phase289 기록을 남겼다. 저장소에는 `docs/index.md`가 없어 불러오지 못했다.

## 확인한 사실

**목표 construct.** 최종 목표는 읍면동×KSIC 소분류×월간 GVA/매출이다. GVA와 매출도 서로 다른 estimand다. GVA는 산출에서 중간소비를 뺀 생산기여분이고, 매출·출하액은 중간투입, 상품구성, 가격, 재고·거래시점을 포함하는 gross-flow에 가깝다. 따라서 동일한 업체라도 `매출 share = GVA share`가 아니며, 매출을 criterion으로 통과한 연산자를 GVA 정확도로 승격할 수 없다.

**변수 간 construct 관계.** 각 변수의 역할과 필수 bridge는 다음과 같다.

| 변수 | 직접 측정하는 것 | GVA/매출과 가까워지기 위한 bridge | 주요 실패 메커니즘 | 기본 역할 |
| --- | --- | --- | --- | --- |
| GVA | 산출−중간소비, 노동·자본이 생산에 기여한 가치 | 동일 가격기준, 동일 생산단위·지역·KSIC·기간 | 기초가격/시장가격, 명목/실질, GRDP/조사 부가가치, 본사·사업체 귀속 차이 | 동일 정의일 때 criterion actual |
| 매출 | 재화·서비스 판매의 gross monetary flow | 중간소비율, 거래마진, 재고·내부거래, 회계 인식, 가격 bridge | 저마진 대량거래와 고마진 서비스, 수직통합 정도, 기업→사업체 배분 | 매출 target의 actual 또는 GVA의 금액형 proxy |
| 출하액 | 제조품의 판매·이전·출고에 가까운 gross flow | 생산시점·재고변화, 자가소비·사업체 간 이전, 중간소비율 | 생산과 출하 lag, 재고 방출, 원재료 가격, 내부거래 | 제조업 output-like 선택 feature |
| 생산량·생산지수 | 물리 산출량 또는 기준년 대비 volume movement | 품목→KSIC, 가격·품질, 중간투입·수율, 지역 사업체 coverage | 가격효과 누락, 품목 mix, 품질변화, 전국/시도 지수를 읍면동에 투영 | 제조업·일부 서비스의 시간 feature |
| 종사자 | 노동투입의 인원 stock | 근로시간, 임금·숙련, 노동생산성, 사업체 단위와 지역귀속 | 자본집약도·자동화, 파트타임, 본사/현장, 생산성 이질성 | 공통 scale feature, 노동집약 업종의 강한 선택 feature |
| 사업체수 | 생산단위의 extensive margin | 종사자·매출 규모분포, 생멸·휴폐업, 기업/사업체 단위 | 1인점포와 대형공장의 동일 가중, 본사·지점, 등록만 있고 무활동 | 공통 coverage/scale feature, 단독 allocation 금지 |
| 전력사용·판매량 | 에너지 input 또는 고객군 판매 | 업종별 계량, 자가발전, 연료대체, 에너지효율, 비생산 부하 | 자본집약·공정별 intensity, 기후·건물 부하, 효율개선, 요금분류≠KSIC | 에너지집약 업종의 선택 feature·interaction |
| 공장·시설 수 | 등록 생산거점 stock | 가동 여부, 규모·생산품, 유효시점, 중복·폐업, 운영자 KSIC | snapshot, 작은 시설과 대형 시설 동일 가중, 부수활동 | 산업 specialization/coverage feature |
| 면적·용량 | 물리적 potential/capacity stock | 가동률, 생산성, 품목, 가격, 증설·폐쇄 유효일 | 유휴설비, 병목공정, 용량과 throughput 불일치 | stock·capacity 선택 feature; flow 대체 금지 |
| 항만·물류량 | 항만을 통과한 화물 flow | 수입/수출/환적, 원료/완제품, 소유 사업체, 품목→KSIC | 원료 수입 증가를 GVA 증가로 오인, 타지역 화물, 재고 | 특정 운송·소재 업종의 routing feature |
| 허가·착공·준공 | 수행지 행정 event와 면적 | 실제 공정·당해 기성, 취소·변경, F41/F42, 시공자·사업체 소재지 | 수행지≠생산자 소재지, 허가≠생산, 계약총액≠당기 매출 | 건설 timing/activity feature |
| 처리량·시설용량 | 발생지·서비스권역·시설의 물리 flow/stock | origin→facility, 운영 local unit, 요율·보조금·청구 | 시설주소≠서비스 발생지≠사업체 소재지, 용량≠처리량≠매출 | 환경서비스 activity feature |

**기존 실험이 주는 construct 증거.** Phase44는 2015 포항 매출구조에서 종사자 기반 비중이 사업체수보다 유용할 수 있음을 보였지만, Phase269의 2020~2024 제조업 GVA rolling에서는 목표연도 종사자 혼합의 선택값이 모두 baseline이었다. Phase285에서도 구 단위 사업체·종사자 직접혼합은 전체 산업에서 Phase279를 대체하지 못했고, F37·M70 같은 일부 산업만 개선 방향이 달랐다. 이는 종사자·사업체가 보편적 target 대체변수가 아니라 업종·시점별 관계가 달라지는 feature라는 증거다.

Phase201은 제조업 생산지수의 적절한 역할이 제조업 전체의 시간경로이며 중분류 횡단면 구성은 아니라는 경계를 확인했다. Phase205의 항만 품목 라우팅도 항만 물동량이 특정 소재산업의 보조 신호일 수 있으나 제조업 중분류 GVA를 직접 대체하지 못함을 보였다. Phase260의 전력×공장구조와 Phase275의 C23 구성항목 강건성 결과는 전력·시설 신호가 측정정의와 업종 routing에 매우 민감함을 보여준다. 이 사실들은 새 outer actual을 열어 계산한 결과가 아니라 기존 보고서의 계보 해석이다.

**공간 construct.** Phase278의 `actual_share`는 읍면동별 종사자 구성이고 GVA/매출 구성 자체가 아니다. Phase279의 criterion은 남·북구 매출구조지만 2024 한 해 discovery에 이미 노출됐다. Phase288은 F41 수행지, F37 시설·서비스권역, 사업체 소재지가 서로 다른 지리임을 확정했다. 상위 공간 GVA actual로 배분 연산자를 검증하더라도 하위 읍면동 feature가 동일한 통계단위·귀속규칙을 가지지 않으면 동형성은 제한된다.

**해상도 전이 한계.** 상위 actual 검증은 다음 이유로 fine accuracy를 식별하지 못한다.

- 집계 안에서 양·음의 오차가 상쇄되어 상위 WMAPE가 낮아질 수 있다.
- 상위 지역에서 안정적인 평균 생산성이 읍면동의 대형사업장·본사·산단 집중을 숨길 수 있다.
- 대·중분류에서 하나의 계수가 유효해도 소분류별 중간투입률·자본집약도·가격·계절성이 다르다.
- 연→분기에서 안정적인 지표가 월별 재고, 휴일, 정비, 기상, 공표 lag를 설명하지 못할 수 있다.
- 상위와 하위의 영(0), 비밀보호, 소수 사업체, heavy-tail 정도가 다르며 조성자료의 support도 달라진다.
- 상위 actual의 지역귀속이 생산 사업체 기준이어도 하위 feature가 시설·공사·소비지 기준이면 단위가 바뀐다.
- 동일 feature family와 normalization을 사용했다는 사실은 필요한 조건이지 충분조건이 아니다. 관계의 부호·강도·단조성·잔차분산이 해상도별로 안정적이어야 한다.

따라서 Phase289에서 허용 가능한 최상 주장은 `upper-resolution validated transfer candidate`이고, 읍면동×소분류×월 성능 또는 5% 달성 주장은 금지된다.

## 사용 가능한 데이터

| 자료 | 자체 construct | H 관점 허용 역할 | construct 제한 |
| --- | --- | --- | --- |
| `expanded_manufacturing_sigungu_ksic.csv` | 시군구 제조업 중분류별 사업체·종사자·부가가치 등 연간 조사값 | 제조업 전체→중분류 GVA 산업배분 analog의 criterion·feature | 10인 이상 범위, 비밀보호, 조사 GVA와 지역계정 GVA 총량·가격기준 차이 |
| 포항 제조업 2020~2024 패널 | 포항시×제조업 중분류 연간 GVA·종사자 | prior/discovery anchor, rolling 설계·construct 검사 | 여러 이전 실험에 노출; 새 untouched confirmatory actual 아님 |
| `expanded_sigungu_grva_real.json` | 시군구×경제활동 연간 실질 GRVA | 시도→시군구 공간 GVA analog criterion 후보 | 실질 연쇄계열 additivity·활동분류·시군구 coverage와 개편 확인 필요 |
| `phase211_sido_quarterly_xlsx_long.csv` | 시도×광범위 경제활동 분기 실질 GRDP | 연→분기 시간 analog criterion 후보 | broad activity이고 소분류 월 target과 거리가 있음; 최신 revised file의 as-of 사용 금지 |
| 2023 포항 29 읍면동×74 중분류 사업체·종사자 | 사업체·노동 규모의 공간구성 | 하위에서 실제 사용 가능한 feature family와 공간 normalization 설계 | GVA/매출 actual이 아니며 단일연도; Phase278에 노출 |
| 2024 포항 남·북구×중분류 사업체·종사자·매출 | 구 단위 매출·규모 구성 | discovery·prior construct 진단 | Phase279·285에 노출; 새 confirmatory 성과로 재사용 금지 |
| KOSIS 광업·제조업조사 | 10인 이상 제조 사업체의 구조·성과 | 제조업 중분류 criterion·금액/노동 feature | 소규모 누락과 비밀보호, 조사 단위·GRDP 차이 |
| FactoryOn·포항 제조업공장현황 | 현재 공장 위치·업종·종업원·면적 등 등록 stock | 제조업 spatial specialization·capacity moderator | current snapshot, 유효시점·폐업·가동률·생산액 불완전 |
| 월간 생산지수 | 시도·산업의 volume index | 제조업·일부 서비스의 temporal shape | 업종·지역 해상도 mismatch, 가격·GVA율 미포함 |
| 시군구 전력판매량 | 용도별 월간 energy input | temporal activity 및 에너지집약 업종 interaction | 용도분류≠KSIC, 자가발전·효율·비생산부하, 업종별 직접계량 부족 |
| 항만·물류량 | 품목별 월간 physical flow | 포항 운수업 및 사전매핑된 소재업 진단 | 원료/완제품·수출입·타지역·재고 bridge 필요 |
| BuildingHUB·나라장터·포항 지급 | 건설 수행지 event·공공 계약/지급 activity | F41 timing/coverage 진단 | 수행지→사업체 소재지, 당기 기성, 산업·역할, 민간 coverage 부족 |
| K-eco 하수처리시설 | 시설별 연간 처리 activity와 capacity | F37 물리 activity 진단 | 공식 구별 service fraction·origin flow·operator/매출 bridge 없음 |
| LOCALDATA 인허가 | 영업장 등록·상태 event/stock | 숙박·음식·보건·개인서비스 등의 establishment dynamics | 매출·GVA·실제 영업량이 아니며 current-state revision에 주의 |

사용 가능한 feature는 모두 `criterion`, `direct indicator`, `scale proxy`, `capacity stock`, `activity flow`, `metadata/coverage` 중 하나로 명시해야 한다. 한 변수가 어떤 analog에서 criterion이어도 다른 analog에서는 feature일 수 있으므로 전역적으로 `actual`이라고 라벨링하면 안 된다.

## 사용 불가능한 데이터

- 읍면동×KSIC 소분류×월간 GVA 또는 매출의 직접 actual은 없다.
- 읍면동×소분류의 annual/quarterly GVA·매출 actual도 확인되지 않았다.
- F41의 `공사지×기간×시공자×당기 직접시공 기성×유효시점 KSIC×사업체 소재지`를 잇는 공식 자료는 없다.
- F37의 versioned service polygon/origin-flow와 운영 local unit·청구·매출을 잇는 공식 자료는 없다.
- 포항 공장등록의 historical as-of snapshot, 가동률, 공장별 생산·출하·중간투입은 현재 확보되지 않았다.
- 시군구/읍면동×KSIC 중·소분류별 산업용 전력은 확보되지 않았고 용도별 전력을 KSIC 전력로 간주할 수 없다.
- 항만 품목량을 포항 생산 사업체와 소분류에 독점적으로 연결하는 공식 ownership·origin/destination 자료가 없다.
- 현재 snapshot을 과거 fold의 feature로 소급하거나 최신 revision을 당시 이용 가능값으로 사용할 수 없다.
- 상위 부모합에 강제 일치한 값을 child actual 또는 성능증거로 사용할 수 없다.
- 사업체수·종사자수·시설수·용량·인구를 매출/GVA pseudo-actual로 변환해 criterion을 만들 수 없다.
- 이미 Phase44/45·269·278·279·285에서 선택·평가에 노출된 actual을 새 untouched confirmatory outer actual로 부를 수 없다.

## 권장 실험

**1. target별 실험을 분리한다.** GVA analog와 매출 analog를 한 score로 합치지 않는다. Phase289의 primary route는 동일 정의의 공식 GVA child actual을 criterion으로 두고, 매출 actual 실험이 존재하면 별도 secondary construct로 보고한다. 생산·출하·종사자·사업체·전력·시설은 모두 feature이며 criterion으로 승격하지 않는다.

**2. 공통 backbone과 업종 선택 feature를 분리한다.** 모든 축에서 공통 backbone은 아래로 제한한다.

- cutoff 이전 lagged criterion share·growth·rolling stability(상위 analog에서만 사용 가능)
- 사업체 share, 종사자 share, 사업체당 종사자, 가능하면 근로시간·임금
- parent 내부 share·rank·z-score·LQ 같은 동일 normalization
- 지역·산업·시기 group indicator와 규모·비밀보호·coverage flag
- 가격·임금·공통 경기지표와 명시적 reference/release/revision metadata
- baseline log-ratio residual, train-only preprocessing, parent reconciliation

업종 선택 feature는 사전 고정된 family gate를 통과할 때만 추가한다.

| 업종군 | 우선 선택 feature | 금지 shortcut / 필요한 bridge |
| --- | --- | --- |
| 제조업 C | 중분류 생산·출하, 공장 종업원·면적·생산품, 업종별 전력, 특정 품목 물동량 | 공장 수·전력·항만량 단독 비중; 가동률·품목→KSIC·원료/완제품 구분 필요 |
| 전기·가스 E35 | 판매량, 고객군 수, 발전·공급량, 요금수입, 기온 | 산업용 전력 소비를 공급업 GVA로 동일시 금지 |
| 수도·하수·폐기물 E36~39 | 급수·처리·수집 flow, 공식 service fraction, 요금·위탁비·운영비 | 시설주소·용량 share; 발생지·시설·운영자·청구주체 bridge 필요 |
| 건설 F41~42 | 당기 기성·검수·지급, 착공·공정, contractor 역할, 수행지 | 허가면적·계약총액·발주기관주소 단독; 당기성과·산업·사업체 소재지 필요 |
| 도소매·숙박·음식 I/G | 공식 소매·카드/결제·객실·가동률·인허가 영업 stock | 소비지 결제를 사업체 GVA로 동일시 금지; 플랫폼·법인본사·현금 coverage 필요 |
| 운수·창고 H | 여객·화물·ton-km·항만처리·창고면적·운항 | 항만 통과량을 지역 생산으로 동일시 금지; mode·origin/destination·사업자 귀속 필요 |
| 정보통신 J·금융 K | 가입자·트래픽·거래·수수료·보험료·방송매출 | 네트워크 시설·본사 종사자 단독; 서비스권역·본사/지점·수수료율 필요 |
| 부동산 L68 | 임대재고·임대료·관리수입·중개건수·거래 stock/value | 실거래 총액을 부동산 GVA로 직접 대체 금지 |
| 전문·R&D M70~71 | R&D 지출·연구인력·조달 용역의 당기 수행액·특허/과제 activity | 사업체수·계약총액 단독; 수행기관·기간·민간 coverage 필요 |
| 공공·교육·보건 O/P/Q | 인건비·운영비·서비스량·이용자·병상·학생·진료량 | 매출 중심 모델 일괄 적용 금지; 비시장 산출의 cost-based valuation 필요 |
| 농림어업 A | 경지·어장, 품목별 생산량·생산액, 수확·어획, 가격 | 사업체 등록수 단독; 자가영업·계절·자연조건 coverage 필요 |
| 예술·개인서비스 R/S | 관객·이용건수·회원·인허가 active stock·공식 수입 | 시설수/등록수 단독; 규모와 휴폐업, 공공보조금·비시장 구성 필요 |

**3. 후보는 하나의 보수적 family-gated hybrid로 제한한다.** 강한 lagged/Denton/indicator baseline에 공통 log-ratio residual을 얹고, 업종별 선택 feature는 사전등록한 mask와 interaction으로만 허용한다. 계수는 global partial pooling으로 추정하고, 근거가 약하거나 sign/stability gate를 못 넘으면 correction strength를 0으로 수축한다. outer 결과를 보고 산업별 feature를 켜고 끄면 안 된다.

**4. 축별 construct check를 predictive check보다 먼저 둔다.** 공간은 criterion과 feature의 지역귀속이 모두 생산 사업체/local unit인지, 산업은 동일 KSIC revision과 부모/자식 합계 정의인지, 시간은 stock/flow와 공표시점이 일치하는지 확인한다. 하나라도 다르면 numeric model보다 `NON_ISOMORPHIC` 판정을 우선한다.

**5. negative control을 feature family마다 짝지운다.** 공통 control은 target shuffle, parent 내 uniform share, KSIC/region label permutation, train-only preprocessing 확인이다. 선택 feature에는 다음 paired control을 둔다.

- 종사자/사업체: 같은 parent 안에서 다른 산업의 share 치환
- 생산지수: 무관 산업 지수와 계절순서 permutation
- 전력: 비생산 용도 또는 에너지비집약 산업의 전력 placebo
- 항만: 사전 무관 품목 또는 타항만 trend control
- 시설·공장: 면적/용량 무작위 치환과 current snapshot year permutation
- 건설: t+1 허가·준공 placebo와 발주기관주소 shortcut
- F37: 시설주소 100% 귀속·용량 share를 명시적 rejected control로 실행

control이 candidate와 유사한 개선·순위·부호 안정성을 보이면 feature family를 기각한다. reconciliation-only 결과와 actual child-share 결과를 반드시 분리한다.

**6. fine 적용 전 transportability 진단을 별도 보고한다.** 각 선택 feature에 대해 `same construct`, `same unit`, `same geography basis`, `same KSIC mapping`, `same temporal meaning`, `same availability`, `support overlap`, `expected sign`, `known nonlinearity`를 기록한다. 한 항목이라도 핵심 불일치면 grade 상한을 C로 두고 fine shadow 연결을 금지한다.

## 반증 가능한 가설

| ID | 가설 | 반증 조건 |
| --- | --- | --- |
| H-C1 | 공통 사업체·종사자 backbone은 lagged-share baseline의 잔차를 여러 업종군에서 안정적으로 설명한다. | outer block 과반에서 부호/개선이 불안정하거나 macro·small-cell downside gate를 실패하고 correction strength가 반복해 0으로 선택됨 |
| H-C2 | 업종별 direct activity family는 일반 scale proxy보다 해당 업종의 GVA child share에 추가 정보를 준다. | paired unrelated-industry/control feature가 동등하거나 더 좋고, direct family를 제거해도 성능·순위가 변하지 않음 |
| H-C3 | 생산·출하 feature는 제조업 산업축에, 생산지수는 시간축에 더 강하게 대응한다. | 산업축에서 aggregate production index가 child mix를 안정적으로 개선하거나 시간축에서 산업별 direct production이 baseline을 전혀 넘지 못함 |
| H-C4 | 전력은 단독 대체비중이 아니라 에너지집약도·시설구조 interaction일 때만 유효하다. | 업종 intensity에 무관하게 같은 계수가 안정적이거나 unrelated electricity placebo가 동일 성능을 냄 |
| H-C5 | 시설량·용량은 가동률/flow와 결합할 때만 GVA/매출 잔차를 설명한다. | capacity-only가 multiple outer block에서 flow 결합보다 안정적이고 negative control과 명확히 구분됨 |
| H-C6 | 업종 family gate와 adaptive shrinkage는 전체 개선을 유지하면서 이질적 업종의 downside를 제한한다. | full common model보다 fold wins·macro·worst degradation 중 하나라도 지속적으로 나쁘거나 선택 correction이 대부분 0임 |
| H-C7 | 상위 analog에서 얻은 잔차 관계는 fine feature support 안에서 방향과 순위가 유지된다. | 하위 적용 단위에서 feature 범위·zero rate·집중도가 상위 train support 밖이거나 주요 계수 sign이 fold/해상도마다 뒤집힘 |
| H-C8 | 상위 PASS는 동일 연산자의 구조적 전이 후보를 지지하되 fine accuracy는 식별하지 않는다. | 이는 정확도 가설이 아니라 claim contract다. fine actual 없이 fine error metric이 생성되는 순간 계약 위반으로 반증된다. |

## Hard gate

1. **Criterion 일치:** GVA 실험은 공식 GVA child actual, 매출 실험은 공식 매출 child actual만 criterion으로 쓴다. 종사자·사업체·생산·전력·시설로 pseudo-actual을 만들면 즉시 NO-GO다.
2. **통계단위 일치:** 기업·사업체·local KAU·공장·시설·공사현장·서비스권역을 구분한다. 공식 bridge 없이 서로 변환하면 NON_ISOMORPHIC다.
3. **공간귀속 일치:** 생산자 소재지, 수행지, 소비지, 시설점, 서비스 발생지를 분리한다. 주소 shortcut은 veto다.
4. **시간 의미 일치:** stock, flow, event, 계약, 당기 생산·매출, 누적값을 구분하고 reference/release/revision date가 있어야 한다.
5. **산업범위 일치:** KSIC revision과 parent-child crosswalk가 완전하거나 명시적으로 bounded여야 한다. many-to-many 잔여를 임의 분배하면 veto다.
6. **가격·회계 일치:** 명목/실질, 기초/시장가격, 조사 부가가치/지역계정 GVA, 연쇄계열 합계 가능성을 확인한다.
7. **Feature availability:** 모든 outer fold에서 당시 이용 가능한 vintage만 쓴다. current snapshot의 소급은 veto다.
8. **독립성·노출:** Phase44/45·269·278·279·285에서 노출된 포항 actual은 discovery/prior로 표시한다. 새 confirmatory outer라고 재명명하면 veto다.
9. **Negative control superiority:** candidate가 paired control과 명확히 구분되지 않으면 해당 family는 기각한다.
10. **Downside와 macro:** Goal의 전체·fold-win·macro·worst/new-20%·bootstrap gate를 모두 통과해야 하며 평균만 개선하면 안 된다.
11. **Reconciliation 분리:** 부모합 보존은 회계조건이다. reconciliation 전후 child-share 오차를 별도 평가하지 않으면 PASS 불가다.
12. **전이 claim:** 축별·pairwise upper PASS를 fine accuracy 또는 5% 달성으로 표현하면 red-team veto다.

## 누수·개념 위험

- target actual을 feature 선택, 업종별 fallback, 가중치, clipping, scaling, imputation에 사용하는 researcher leakage
- 2024 남·북구 매출이나 포항 제조업 패널처럼 과거 선택에 노출된 actual을 새 confirmatory 결과로 재사용하는 반복검증
- 최신 수정된 분기 GRDP·생산지수·공장 snapshot을 과거 예측시점의 vintage로 사용하는 release/revision leakage
- 목표연도 parent actual 또는 child total에서 파생한 share·생산성·residual을 feature로 넣는 target-derived leakage
- 매출·출하액·GVA를 모두 금액이라는 이유로 병합하는 construct leakage
- 수행지·시설주소·소비지·본사주소를 생산 사업체 소재지로 바꾸는 spatial leakage
- 사업체수·종사자수 같은 동일 survey family의 파생열을 독립 triangulation으로 세는 family inflation
- 시도 생산지수나 전국 계절성을 읍면동·소분류 고유 신호라고 해석하는 ecological fallacy
- 가격상승·원재료비 증가·재고 방출을 실질생산 또는 GVA 증가로 오인하는 nominal/volume leakage
- 대형 1차금속 업종이 전체 WMAPE를 지배해 중소 업종의 실패를 가리는 size dominance
- 공장·시설 current stock이 안정적이라서 과거에도 같았다고 가정하는 survivorship/revision bias
- official status가 construct alignment를 보증한다고 오인하는 authority bias
- 조성자료의 두 child를 독립 관측으로 세거나 행 bootstrap을 하는 pseudo-replication
- 상위 집계에서 오차상쇄된 낮은 지표를 하위 셀의 정확도 상한으로 표현하는 aggregation fallacy

Round 0 독립성 한계도 기록한다. construct 관련 로컬 근거를 찾는 broad `rg` 명령에서 다른 Phase289 A 메모의 검색 일치 3개 행이 우연히 출력됐다. 해당 파일과 전체 결론은 열지 않았고 그 문구는 이 메모의 근거에서 제외했다. 이후 모든 검색에서 `reports/phase289_agent_memos`를 제외했다. 이 사고는 outer actual·성능 수치 누수가 아니지만 council 독립성 감사에 남겨야 한다.

## 참고한 공식자료·논문

- OECD, [Value added by activity](https://www.oecd.org/en/data/indicators/value-added-by-activity.html): value added를 output minus intermediate consumption으로 정의한다.
- United Nations Statistics Division, [System of National Accounts 2008](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf): production, output, intermediate consumption, GVA와 통계단위의 기준.
- United Nations Statistics Division, [ISIC Revision 4](https://unstats.un.org/unsd/classifications/business-trade/desc/ISIC_Rev_4_publication/ISIC_Rev_4_publication.pdf): 주된 활동은 원칙적으로 value added를 기준으로 정하며 실제로는 output·employment 등 대체기준을 쓰되 생산과정·투입·산출을 함께 고려한다.
- KOSIS, [시도(시군구)/산업분류별 광업·제조업 주요지표(10명 이상)](https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1FS1001_S&conn_path=I3): 포항 제조업 annual actual 후보의 공식 표와 10인 이상 범위.
- 공공데이터포털, [경상북도 포항시 제조업공장현황](https://www.data.go.kr/data/15100100/fileData.do) 및 [FactoryOn 공장등록생산정보](https://www.data.go.kr/data/15100060/standard.do): 공장 위치·등록 stock·산업 specialization feature 후보.
- 국토교통부, [건축HUB 건축인허가정보 API](https://www.data.go.kr/data/15136267/openapi.do): 건설 수행지 행정 event이며 당기 기성·사업체 소재지 매출이 아니다.
- 조달청, [나라장터 계약정보서비스](https://www.data.go.kr/data/15129427/openapi.do): 공공계약 register이며 민간 coverage와 당기 기성·수행지 bridge가 부족하다.
- 한국환경공단, [공공하수처리시설 운영자료](https://www.data.go.kr/data/3073222/fileData.do): 시설 activity actual이지만 발생지·서비스권역·운영자 매출 bridge는 별도다.
- 포항시, [사업체조사·통계연보 공개 게시판](https://pohang.go.kr/portal/board/post/list.do?bcIdx=581&mid=0403010000): 사업체·종사자·일부 매출 구조의 공식 지역자료.
- 저장소 근거: `reports/partial_statistics_estimation_phase44_gva.md`, `reports/partial_statistics_estimation_phase45_gva.md`, `reports/partial_statistics_estimation_phase269_pohang_manufacturing_rolling_employee_blend.md`, `reports/partial_statistics_estimation_phase278_pohang_spatial_full_nested_cv.md`, `reports/partial_statistics_estimation_phase279_pohang_gu_sales_full_nested_cv.md`, `reports/partial_statistics_estimation_phase285_pohang_historical_backtest_source_and_family_gate.md`, `reports/partial_statistics_estimation_phase287_pohang_independent_validation.md`, `reports/pohang_phase288_estimand_proxy_contract.md`, `reports/pohang_phase288_source_registry.md`, `reports/pohang_phase288_final_handoff.md`.

## GO / LIMITED / NO-GO

**종합 판정: `LIMITED`.** 상위 official actual을 criterion으로 한 isomorphic coarse-resolution validation은 진행할 수 있다. 다만 다음 범위로 제한한다.

- **GO — 시간축 상위 GVA analog:** 공식 시도×광범위 산업×분기 GVA를 criterion으로 하고 당시 이용 가능한 생산·전력 등 flow indicator만 사용한다. 이는 연→분기 temporal operator 검증이며 월 소분류 정확도는 아니다.
- **LIMITED — 산업축 제조업 analog:** 포항 및 더 넓은 시군구 제조업의 대/전체→중분류 GVA 배분은 construct가 비교적 가깝다. 그러나 10인 이상 범위, 조사 GVA/GRDP 차이, suppression, prior exposure를 manifest에 고정하고 업종 선택 feature를 사전등록해야 한다.
- **LIMITED — 공간축 GVA analog:** 시도→시군구 GVA child actual을 예측하는 것은 가능하지만, 하위 읍면동에서 실제 사용할 feature의 통계단위·공간귀속·historical availability가 같아야 한다. 현재 Phase278 종사자 criterion 자체를 GVA actual로 재해석하면 NO-GO다.
- **LIMITED — pairwise 결합:** 같은 criterion 정의와 vintage를 가진 공간×산업 또는 산업×시간 actual이 있을 때만 허용한다. 매출·GVA·종사자 criterion을 한 joint score로 혼합하지 않는다.
- **NO-GO — fine accuracy/adoption:** 읍면동×소분류×월 direct actual, 공식 F41/F37 bridge, 모든 축의 동형성이 없으므로 fine 5% 정확도 주장, final cube 교체, 사업체·종사자·시설 pseudo-actual 생성은 금지한다.

Sol에는 `공통 backbone + 사전고정 industry-family mask + adaptive shrinkage` 한 후보만 검토하도록 권고한다. 이 후보가 official upper actual의 모든 PASS gate와 paired negative control을 통과해도 결론은 구조적 전이 후보이며, fine shadow 연결은 축별·joint grade A/B와 red-team 승인 전까지 허용하지 않는다.
