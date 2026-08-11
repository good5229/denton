# 역할

이 메모는 `estimand_construct_validity_methodologist`의 Round 0 독립 자문이다. 다른 Phase288 agent 메모를 보지 않고, Goal에 동결된 제약과 공식 방법론만으로 다음을 구분한다.

- **target actual**: 일반구 소재지×KSIC 중분류×연간 매출이라는 목표 정의에 정확히 맞는 관측값
- **activity actual**: 허가, 착공, 기성, 유입량, 처리량처럼 그 활동 자체에 대해서는 관측된 행정·물리 값
- **direct indicator**: 목표와 가까운 생산·서비스의 금액 또는 물량이지만 목표 매출 자체는 아닌 관측변수
- **proxy**: activity actual 또는 direct indicator에 공간·산업·시점 변환을 적용해 목표 share를 간접 표현한 값

`actual`은 자료의 절대적 속성이 아니라 **어느 estimand에 대한 actual인지**에 달려 있다. 예를 들어 계측 유입량은 하수 유입활동의 activity actual이지만, 사업체 소재지 매출의 actual은 아니며 그 용도로 쓰이는 순간 proxy다. 이 메모는 정확도를 평가하거나 운영 수치를 바꾸지 않는다.

## 현재 사실

### 동결된 목표 estimand

일반구 $g \in \{남구, 북구\}$, KSIC 중분류 $k$, 연도 $t$에 대해 목표 수준값과 share를 다음처럼 정의한다.

\[
Y^{T}_{gkt}=\sum_{e}\mathbf{1}(L_{e,t}=g)\mathbf{1}(K_{e,t}=k)R^{T}_{e,t},
\qquad
\theta^{T}_{gkt}=\frac{Y^{T}_{gkt}}{Y^{T}_{남구,kt}+Y^{T}_{북구,kt}}
\]

- $e$: 목표 통계가 채택한 사업체 또는 local KAU
- $L_{e,t}$: 해당 연도의 **생산 사업체 소재지**. 본사, 고객, 공사 발주자, 시설 이용자 주소와 자동으로 같지 않다.
- $K_{e,t}$: 해당 연도·분류판의 주된 산업활동 KSIC 중분류
- $R^{T}_{e,t}$: 목표 통계의 연간 매출 정의와 회계 인식 규칙에 따른 매출
- 분모가 0이거나 포항 두 일반구의 coverage가 완전하지 않으면 share를 만들지 않는다.

이 정의에서 매출은 계약총액, 건축연면적, 유입·방류량, 처리용량, 생산액, GVA와 동일하지 않다. 목표 통계의 사업체/기업체 단위, 다사업체 기업의 매출 배분, 건설 진행기준 인식, 공공서비스 보조금·내부거래 포함 여부는 원 메타데이터로 확정해야 한다.

Goal에 따라 동일 정의의 독립 target actual은 0개이고 영구 제공 불가로 동결되어 있다. 따라서 θ의 추정 정확도, MAE/WAPE, 개선 여부, confirmatory performance는 식별·계산할 수 없다. Phase279 actual은 historical discovery/failure analysis 전용이며 이번 후보의 선택·검증에 사용할 수 없다.

### 산업과 공간개념

- KSIC 제11차 공식 분류표에서 F41은 `종합 건설업`이고 411 `건물 건설업`, 412 `토목 건설업`으로 나뉜다. F42 `전문직별 공사업`은 별도 중분류다. 2015~2024를 다룰 때는 제11차 명칭을 과거에 소급하지 말고 각 연도에 적용된 KSIC 판과 공식 crosswalk를 써야 한다.
- F41 **수행지 활동**은 특정 공사 현장에서 발생한 건축·토목 생산과 행정 event의 위치다. 계약자 사업체 소재지와 다를 수 있다. 국제 지역계정 지침은 타 지역 계약자의 주요 장기 공사를 별도 local KAU로 다룰 수 있다고 하지만, 단기 공사는 모 local unit 소재지에 귀속한다. 이 규칙이 한국의 목표 매출 통계에도 적용된다고 가정할 수 없다.
- KSIC 제11차 공식 분류표에서 F37은 `하수, 폐수 및 분뇨 처리업`(370)이다.
- F37에는 최소 다섯 공간이 존재한다: (1) 폐수 발생자·고객 소재지, (2) 공식 처리·서비스권역, (3) 처리시설 소재지, (4) F37 생산 사업체/local unit 소재지, (5) 청구·본부 소재지. target은 (4)이고, service-area activity는 주로 (1)~(2), 계측 처리량은 (3)에 가깝다. (5)는 목표의 대체물이 아니다.
- UN SEEA-Water는 폐수의 물리 흐름에서 F37에 해당하는 sewerage 산업이 폐수를 **사용/수취**하지만, 화폐 흐름에서는 수집·처리 서비스를 **공급**한다고 구분한다. 따라서 발생지 물량 share를 생산자 소재지 매출 share로 뒤집는 것은 별도의 화폐·생산단위 bridge 없이는 성립하지 않는다.
- Goal에 기록된 현재 상태는 F37 공식 service fraction 14/14 FAIL이다. 시설주소, 용량, 인구·면적 임의가중은 대체할 수 없다.

### Estimand/proxy contract

| 항목 | target | F41 후보 | F37 후보 |
|---|---|---|---|
| 경제개념 | 생산 사업체 소재지의 KSIC 중분류별 연간 매출 | 공사 수행지의 건축·토목 행정 event, 물량, 계약·기성 활동 | 폐수 발생·수집·이송·처리라는 물리활동과 F37 서비스 생산 |
| 공간기준 | 목표 통계가 인정한 사업체/local KAU 소재지 | 공사 수행지; 장기 주요 현장이 별도 local KAU인지 여부는 추가 규칙 | 발생지/서비스권역, 시설점, 운영 사업체 소재지를 각각 분리 |
| 시간기준 | 목표 회계규칙의 연간 매출 | 허가·착공·사용승인 시점, 계약·변경 시점, 공사기간별 기성·검수 | 연간 유입·처리·방류 또는 청구기간; 시설·관로 변경 유효기간 |
| 산업범위 | 해당 연도 KSIC 중분류 전체 | 411 건물+412 토목인 F41; F42, 자체건설, 개발업, 발주자 활동 분리 | 370 전체; 자체처리, F36, F38, 산업체 부수활동과 분리 |
| 누락범위 | 비공개 target actual; 목표 메타데이터의 미확인 항목 | 토목·수선·소규모·민간공사, 비허가 활동, 하도급 역할, 현장 밖 생산, 취소·변경 | 비관거·개인/산업 자체처리, 역외유입, 우수·침입수, 관로손실, 시설 간 이송, 처리구역 변경 |
| 자체 construct에서의 지위 | 관측되면 target actual | 개별 공식 event·계측·지급액은 activity actual; 당해연도 기성·검수액은 output에 가까운 direct indicator | 계측 유입·처리·방류량은 activity actual; 공식 발생량·service fraction은 발생지 직접지표; 청구액은 서비스 매출에 가까운 direct indicator |
| target에 대한 지위 | 현재 관측 0개 | 모두 proxy. 장기 현장 local KAU와 사업체 매출 연결이 확인돼야 개념 거리가 줄어듦 | 모두 proxy. service fraction만으로는 소비자/발생지에서 생산자 소재지로 건너갈 수 없어 construct mismatch 가능성이 큼 |
| 가격·회계 bridge | 불필요하나 목표 매출 정의는 필요 | 면적/건수→산출액, 계약액→당해연도 산출·매출, 원·하도급 거래의 중복 제거 필요 | 물량→요금·서비스 매출, 보조금·정액요금·산업요율·내부거래·청구주체 연결 필요 |
| 사용 허용 | 기준 정의; actual 부재로 성능평가 불가 | hard gate 통과 시 `F41 worksite-activity shadow`; target sales 명칭 금지 | 공식 공간귀속 후에도 우선 `wastewater service-area activity shadow`; producer/billing bridge 전에는 target sales 명칭 금지 |

## 확인된 증거

### 측정·인과 bridge diagram

```mermaid
flowchart LR
    T["비공개 target actual: 사업체 소재지 × KSIC × 연간 매출"]

    A0["F41 공식 원천: 허가·착공·승인·계약·기성"]
    A1["공사 수행지 activity actual"]
    A2["연도별·공정별 output-like indicator"]
    A3["F41 생산 범위: 411/412, 원·하도급·공동도급 분리"]
    A4["생산 사업체/local KAU 귀속"]
    AP["F41 target-share proxy"]

    B0["F37 공식 원천: service area·유량계·청구"]
    B1["발생지/서비스권역 activity actual"]
    B2["시설별 수집·처리 activity actual"]
    B3["F37 생산 사업체/local unit 귀속"]
    B4["요금·보조금·청구의 연간 매출 bridge"]
    BP["F37 target-share proxy"]

    A0 -->|"A1 event 정의·변경·취소 이력"| A1
    A1 -->|"A2 기간·lag·기성 배분"| A2
    A2 -->|"A3 산업·계약역할·중복 제거"| A3
    A3 -->|"A4 현장 local KAU 또는 모 사업체 규칙"| A4
    A4 -->|"A5 매출 인식·기업→사업체 배분"| AP
    AP -.->|"actual 부재: 동일성/정확도 검증 불가"| T

    B0 -->|"B1 공식 도형/fraction·유효기간"| B1
    B1 -->|"B2 역외유입·침입수·시설간 이송"| B2
    B2 -->|"B3 운영자·시설·본부 분리"| B3
    B3 -->|"B4 물량→화폐·청구주체"| B4
    B4 --> BP
    BP -.->|"actual 부재: 동일성/정확도 검증 불가"| T
```

각 실선 화살표는 자동 변환이 아니라 검증해야 할 가정이다.

| 화살표 | 필요한 가정 | 최소 증거 | 증거가 없을 때 허용 해석 |
|---|---|---|---|
| A1 | event 유형, 원본/변경/취소, 수행지와 기준일이 정확히 식별됨 | 공식 필드 정의, 불변 project/event key, 상태 이력, 경계 유효일 | 행정 event count/area만 보고 |
| A2 | event가 실제 당해연도 생산으로 전환되고 장기사업이 연도별로 배분됨 | 공사기간, 월·연 기성/검수, 착공·중단·완료일, historical release | 허가/착공/승인별 별도 시나리오; 합산 금지 |
| A3 | 관측금액·물량 중 F41 몫이 식별되고 F42·발주자·자체건설과 중복되지 않음 | 원·하도급/공동도급 역할, contractor KSIC, 건축/토목, public/private | `construction-site demand/activity`로만 명명 |
| A4 | 수행지가 목표 통계의 생산 사업체 소재지로 인정됨 | 사업체/local KAU ID, 현장 존속기간, 별도 현장단위 여부, 모 local unit | 수행지와 사업체 소재지 사이의 spatial-transfer risk만 보고 |
| A5 | 산출·기성 금액과 목표 매출의 인식시점·평가가격·사업체 배분이 대응 | 목표 매출 메타데이터, 사업체별 매출/산출 또는 공식 배분표 | target-share proxy로 승격 금지 |
| B1 | 공식 service area가 연도별 발생지를 완전하게 포괄하고 중복을 공식 fraction으로 해소 | 시설별 도형 또는 구별 fraction, 관로/경계판, 변경 이력 | 시설주소·인구·면적 가중 금지 |
| B2 | 발생량과 시설 유입·처리의 차이가 계량됨 | origin→facility 유량행렬, 역외유입, 침입수, 우수, 이송·재처리 ledger | 발생지와 시설 처리활동을 별도 지표로 유지 |
| B3 | 시설의 생산을 F37 사업체/local unit에 귀속할 수 있음 | 운영자·사업체 ID, 사업체 주소, 시설-사업체 관계, 본부/부수단위 규칙 | `facility treatment activity`로만 명명 |
| B4 | 물리량이 당해연도 서비스 매출로 단조·안정적으로 연결됨 | 요율, 정액·종량 구분, 고객군, 청구·수납, 보조금·위탁비, 회계기간 | 물량 shadow만 허용; 매출 proxy 명칭 금지 |

### 국제 공식 방법론이 지지하는 경계

1. SNA 2008은 establishment/local KAU를 한 장소에서 하나의 주된 생산활동을 하는 단위로 정의하고, 건설현장을 가능한 개별 workplace의 예로 든다. 이는 생산단위 소재지가 목표라는 원칙을 지지하지만 모든 행정상 공사 수행지가 자동으로 establishment라는 뜻은 아니다.
2. Eurostat 지역계정 매뉴얼은 장기 주요 공사를 별도 local KAU로 처리할 수 있고, 1년 미만 현장은 모 local unit 소재지에 귀속하도록 설명한다. 또한 원도급자 산출은 하도급자 산출을 중간소비로 사용하므로 양쪽 계약·기성액을 단순 합하면 gross 거래와 생산 범위를 혼동할 수 있다.
3. 동일 매뉴얼은 지역화에서 local KAU 직접자료가 없고 기업자료를 지역 indicator로 나누면 pseudo-bottom-up, 상위값을 지역 indicator로 배분하면 top-down이라고 구분한다. 회계합이 맞아도 indicator-target bridge가 검증되는 것은 아니다.
4. SEEA-Water는 폐수의 물리적 공급·사용 방향과 하수 수집·처리 서비스의 화폐 공급 방향이 반대임을 명시한다. F37 service-area 물량의 수렴은 발생·처리 활동의 construct validity를 뒷받침할 수 있지만 생산자 사업체 매출의 공간귀속을 입증하지 않는다.
5. OECD/JRC는 composite indicator의 이론적 틀, 변수선택, 결측, 가중, 불확실성·민감도와 투명한 해석을 함께 요구한다. 서로 다른 proxy를 평균내는 행위 자체는 검증이 아니다.

### 누락·이중계상·공간전이 위험

| 경로 | 누락 | 이중계상 | 공간전이 |
|---|---|---|---|
| target 작성체계 | 다사업체 기업의 지역별 매출 미분할, 주된 산업 오분류, 비관측 사업체 | 기업 총매출과 사업체 배분값 동시 사용, 이전·분할 사업체 중복 | 본사 청구와 생산 사업체, 사업체 이전, 경계·KSIC 판 변경 |
| F41 | 토목·수선·민간·소규모·비허가 공사, 중단·취소, 현장 밖 제작, 공사기간 일부 | 허가-착공-승인 단계 합산, 변경허가 반복, 계약·변경계약, 원·하도급, 공동도급, 다년 계약총액 반복 | 수행지↔계약자 사업체, 발주기관 주소, 계약상대자 본사, 타 지역 인력·장비, 남·북구 경계 현장 |
| F37 | 비관거·정화조·민간/산업 자체처리, 미계측 유량, 우수·침입수, 역외유입, 우회방류, 시설·관로 변경 | 유입·처리·방류를 합산, 시설간 이송·재처리, 통폐합 전후 시설, 설계용량과 실제량 혼합 | 발생지↔서비스권역↔시설점↔운영 사업체/본부, 경계 횡단 관로와 시설간 이송 |

## 불확실한 가정

- 목표 통계의 `사업체 소재지`, 매출 회계기준, 다사업체 기업 배분, 본사·보조단위 처리, 건설현장 local KAU 인정 규칙은 Goal만으로 완전히 확정되지 않았다.
- F41 허가·착공·사용승인 면적이 F41 생산에 단조적으로 연결된다는 보장은 없다. 발주자 자체활동, 개발업, F42 하도급, 공사 중단, 가격·생산성·공사종류 차이가 관계를 바꾼다.
- 공공 계약액은 민간공사를 누락하고, 최초 계약액은 당해연도 산출·기성·매출이 아니다. 기성·검수액도 지급지연, 선급금, 유보금, 부가세와 목표 매출 인식 차이를 가질 수 있다.
- Eurostat의 1년 현장 기준은 유용한 국제 benchmark지만 한국 목표 통계의 실제 편제규칙이라는 증거는 아직 없다.
- F37 유입·처리량과 매출 사이에는 고객군별 요율, 정액요금, 보조금, 위탁운영, 내부거래, 체납·수납시차가 있다. 물량 비율이 매출 비율과 같다는 가정은 지지되지 않는다.
- 공식 service fraction이 향후 확보되더라도 그것은 발생자/고객 geography를 개선할 뿐 생산자 사업체 geography를 자동으로 확정하지 않는다.
- BuildingHUB는 Goal상 `current_snapshot_retrospective_reconstruction`이다. 현행 snapshot의 과거 event가 당시 이용 가능했던 historical vintage와 같다는 가정은 금지된다.
- 남구·북구 share는 2-part composition이다. 두 구를 독립표본 두 개로 세거나 원 share 상관을 반복관측 증거로 쓰면 pseudo-replication이 발생한다.

## 치명적 위험

1. **Construct substitution**: 수행지 자산형성 또는 고객 발생량을 사업체 소재지 매출이라고 부르는 순간 target이 바뀐다.
2. **F37 방향 역전**: 서비스권역을 생산자 소재지로 간주하면 소비/발생 geography를 생산 geography로 뒤집는다. 공식 service fraction이 있어도 producer/billing bridge가 없으면 해소되지 않는다.
3. **F41 산업 혼합**: F41·F42, 원·하도급, 자체건설을 분리하지 않은 금액·면적은 F41 중분류 construct가 아니다.
4. **Gross-flow double count**: 원도급 계약액과 하도급 계약액, 유입·처리·방류량, 변경 전후 금액을 더하면 동일 생산·물질흐름을 여러 번 센다.
5. **Temporal leakage/revision**: current snapshot을 과거 as-of 자료로 사용하거나 t+1이 가장 강한 결과를 사후 합리화하면 historical evidence가 아니다.
6. **Method dependence**: 허가·착공·사용승인이 같은 BuildingHUB 행정계보에서 파생됐거나, 유입·처리·방류가 같은 유량계·회계식에서 파생됐다면 source 수를 세 개로 세도 독립 triangulation이 아니다.
7. **Tautological validation**: 두 구 share 합이 1, 상위합 일치, Denton 회계합 일치는 산술 제약이다. 목표 정확도 또는 construct validity의 증거가 아니다.
8. **Post-hoc validation**: target을 보지 못하더라도 결과가 예쁜 lag, source, 경계, 대형사업 처리, control을 사후 선택하면 evidence grade가 부풀려진다.
9. **False negative control**: F42, F36, 시설용량, 강수량은 관련 rival/nuisance construct일 수 있다. 이들의 상관이 0이어야 한다고 요구하는 것은 부적절하며, 반대로 높은 상관을 F41/F37 타당성으로 읽는 것도 부적절하다.

## 추천 경로

### 1. 주장 단위를 먼저 동결한다

- **Route A 1차 estimand**: `연도×일반구별 F41-related worksite construction activity share`.
- **Route B 1차 estimand**: `연도×일반구별 wastewater generation/service-area activity share`와 `facility treatment activity share`를 서로 분리.
- 둘 다 `establishment-location sales share`로 명명하지 않는다. A4~A5 또는 B3~B4의 producer·매출 bridge가 공식 증거로 통과할 때만 target proxy 후보로 검토한다.
- 분석 단위는 sector-year당 남/북 한 개의 composition이다. $z_{kt}=\log[(s_{남,kt}+\epsilon)/(s_{북,kt}+\epsilon)]$ 또는 odds로 표현하고, ε 규칙은 사전등록한다. 두 구를 표본 2개로 세지 않는다.

### 2. Construct validity를 단계별로 판정한다

1. **내용타당도**: F41은 411/412, 건축/토목, 공공/민간, 장단기, 원·하도급의 coverage를 표로 만든다. F37은 발생·수집·이송·처리·방류·청구와 자체처리의 coverage를 만든다.
2. **단위타당도**: project/event/facility/producer establishment/customer area 중 무엇이 관측단위인지 고정한다.
3. **공간타당도**: 수행지 또는 service polygon overlay의 귀속·미귀속·다중귀속률과 경계판을 보고한다. 그 다음 별도 producer-unit bridge를 감사한다.
4. **시간타당도**: reference date, event date, service period, release/revision/retrieval date를 분리하고, permit→start→progress→completion 및 generation→inflow→treatment→billing lag를 사전등록한다.
5. **산업타당도**: KSIC 판, 주된 활동, 계약자 역할, F41/F42 또는 F37/부수 자체처리 구분이 없는 행은 산업-specific proxy에서 제외하거나 unknown으로 둔다.
6. **화폐타당도**: 물량·계약총액을 매출로 변환하지 않는다. 당해연도 기성·청구액도 목표 매출 정의와 대조 후 direct indicator 등급을 부여한다.

### 3. Convergent validity는 MTMM으로 제한적으로 설계한다

Campbell-Fiske의 multitrait-multimethod 논리에 따라 `같은 trait-다른 method`의 수렴이 `다른 trait-같은 method`의 유사성보다 강한지 본다. 단, target actual 셀은 구조적으로 비어 있다.

| trait | 행정 event/면적 | 독립 금액자료 | 물리 계측 | 공간·생산단위 자료 | 검증 가능한 범위 |
|---|---|---|---|---|---|
| F41 수행지 생산 진행 | 허가·착공·승인(서로 다른 stage) | 계약보다 당해연도 기성·검수 우선 | 공정률이 있으면 별도 method | 수행지·장기현장 local KAU | worksite activity의 방향·lag·event localization |
| F41 사업체 매출 | 해당 없음 | 사업체별 목표 매출 필요(부재) | 해당 없음 | 사업체/local KAU와 현장 관계 | **target convergence 불가능** |
| F37 발생/서비스권역 활동 | 시설·관로 행정이력 | 고객군 청구량/서비스량 | 발생량·유입량 | 공식 service polygon/fraction | source-side/service-area activity |
| F37 생산자 서비스·매출 | 위탁·운영 계약 | 생산 사업체별 청구·매출 필요 | 시설 처리량 | 시설→운영 local unit→본부 관계 | producer service output까지만; **target convergence 불가능** |

- 같은 시스템의 permit/start/completion, 같은 유량계에서 산출된 inflow/treatment/outflow는 독립 source로 세지 않는다.
- 수준은 구 규모·인구에 지배될 수 있으므로 log-ratio의 방향, 1차 차분, 사전 lag, event localization을 함께 본다.
- 상위 포항시·경북·전국 actual과의 일치는 total/activity 방향의 구조검사일 뿐 남·북구 target share 검증이 아니다.
- proxy 불일치는 평균이나 가중치 최적화로 숨기지 않고 source-pair disagreement와 scenario envelope로 남긴다.

### 4. Discriminant validity와 negative control을 사전등록한다

| 대상 | 대조·placebo | 기대되는 판별 패턴 | hard veto 또는 해석 제한 |
|---|---|---|---|
| F41 공간 mapping | 남/북 label permutation, 법정동 random reassignment | 정상 mapping이 독립 원천의 공식 event 위치와 cross-proxy localization을 더 잘 보존 | 차이가 없으면 spatial attribution veto |
| F41 위치개념 | 수행지 대신 발주기관·계약상대자/본사 주소 사용 | 서로 다른 공간 construct로 명확히 분리 | 주소 swap 결과가 동일하거나 수행지 필드가 불명확하면 수행지 주장 veto |
| F41 시간 | year shuffle, t+1 future proxy, 사전 t-2~t+1 lag | 허가·착공·기성의 단계순서와 사전 lag가 보존 | t+1이 반복적으로 가장 강하면 leakage/revision 의심; historical 승격 veto |
| F41 산업 | F42를 `rival trait control`로 병행 | 양의 동행은 가능하나 contractor role·KSIC로 F41 몫을 구분해야 함 | F41/F42를 구별할 수 없으면 F41-specific 해석 veto. F42에 0상관을 요구하지 않음 |
| F41 무관업종 | 사전에 고른 비건설 업종의 독립 상위축 지표 | 공통 경기·규모를 통제한 뒤 F41 stage/event 관계가 더 명확 | 결과를 본 뒤 업종을 고르면 test 무효; target 정확도 주장은 여전히 금지 |
| F37 공간 mapping | 시설주소 share를 명시적 shortcut control로 사용, service polygon permutation | 공식 발생지 mapping이 시설주소보다 관로·발생 event를 더 잘 설명 | 시설주소와 구별되지 않으면 service-area mapping veto; 어느 쪽도 target producer 위치는 아님 |
| F37 시간 | year shuffle, t+1 flow, 시설 통폐합·처리구역 변경 placebo | 변화가 공식 network/event 시점과 사전 lag로 국지화 | future가 우세하거나 변경 이력과 역행하면 vintage/semantics veto |
| F37 동학 | 설계용량 share를 stock placebo로 병행 | 실제 flow는 연도별 충격에 반응하고 capacity는 상대적으로 고정 | flow가 capacity 복사본이면 동적 활동지표로 제한. 용량은 완전 무관 control이 아님 |
| F37 rival/nuisance | F36 수도, 인구, 산업구조, 강수·침입수 | 관련성은 허용하되 F37 고유의 처리·청구 경로가 추가 설명을 제공 | 이 변수들을 pure negative로 부르지 않음; nuisance 하나가 결과를 지배하면 evidence grade 제한 |

Negative control은 오류 가능성을 드러내는 falsification 도구이지 target 정확도를 계산하는 대체 outcome이 아니다. permutation의 우월성, placebo 통과, event 반응이 모두 좋아도 target actual과 동일하다는 결론은 나오지 않는다.

### 5. Route 선택 권고

- **우선순위 1 — Route A conditional shadow**: 공사 수행지 activity를 명시한 shadow는 수집 가치가 있다. 그러나 contractor KSIC/role, 변경·취소, 공사기간, 당해연도 기성, 장기현장 local KAU 또는 모 사업체 연결 중 핵심 bridge가 없으면 `F41 establishment-location sales proxy`로 승격하지 않는다.
- **우선순위 2 — Route C**: Route A의 A3~A5가 실패하면 baseline 숫자를 유지하고 construct-gap, coverage, attribution, vintage metadata만 sidecar로 제공한다.
- **Route B 제한/거절**: 공식 service polygon/fraction이 확보되기 전에는 즉시 FAIL이다. 확보 후에도 이는 발생지 활동 shadow의 GO일 뿐 생산자 소재지 매출 proxy의 GO가 아니다. B3~B4의 운영 사업체·청구 bridge가 없으면 `route_rejected_by_construct_mismatch` 또는 service-area diagnostic 전용으로 판정한다.

## 필요한 신규 데이터

### 모든 경로 공통

1. 목표 통계의 값이 아닌 **메타데이터**: 조사단위, 사업체 소재지 규칙, 매출 정의·평가가격·회계기간, 본사/보조단위, 기업→사업체 배분, KSIC·행정경계 판.
2. 연도별 일반구·법정동 경계와 official crosswalk, 유효시작/종료일, 경계선 객체 처리규칙.
3. 모든 원천의 reference/release/revision/retrieval date와 historical as-of snapshot 또는 revision ledger.

### F41 필수

- 불변 project·permit·contract ID와 original/change/cancel 관계
- 실제 수행지 좌표/주소, 건축·토목, 공공·민간, 신축·증축·수선 등 project type
- 원도급·하도급·공동도급 역할, contractor 사업체 ID, 해당 연도 KSIC, permanent local unit 주소
- 착공·중단·재개·준공일, 공사기간, 연도별 기성·검수·지급액과 계약변경
- 현장이 별도 local KAU로 등록되는지, 모 사업체로 귀속되는지에 대한 공식 통계규칙
- BuildingHUB의 과거 release/revision 원본; current snapshot과 구별

### F37 필수

- 연도별 공식 처리구역 polygon 또는 시설×남/북구 service fraction
- 발생지/유량계→시설 origin-destination 표, 역외유입·침입수·우수·시설간 이송·우회 흐름
- 유입·처리·방류 필드 정의, 단위, 계측 위치, 보정·결측 규칙
- 시설 통폐합·증설·폐쇄, 관로·처리구역 변경 crosswalk와 유효일
- 시설 운영자 사업체/local unit ID·주소, 본부/시설/위탁운영 관계와 KSIC
- 고객군별 부과량·요율·청구·수납·보조금·위탁비 및 회계기간; 생산 사업체별 귀속 규칙

동일 target actual이 새 제도로 공개되거나 법적으로 사용할 수 있는 동일 정의 행정 원천이 생기기 전에는 accuracy 연구를 재개하지 않는다. 신규 proxy 또는 ML 알고리즘은 재개조건이 아니다.

## 즉시 중단 조건

- target actual 0개 상태에서 MAE/WAPE, 성능 향상, 독립검증, 통계적 유의성 또는 `validated`를 산출·표기하려는 경우
- proxy를 pseudo-actual로 만들거나 Phase279 actual을 source/lag/threshold 선택에 사용하는 경우
- F41에서 수행지, contractor 사업체, 발주기관 주소를 구분하지 못하거나 F41/F42·원하도급·변경계약을 분리하지 못하는 경우
- F37에서 공식 polygon/fraction/발생지 유량 귀속 없이 시설주소, 용량, 인구·면적 가중, 100% 단일귀속을 사용하는 경우
- F37 service-area share를 producer establishment sales share라고 부르면서 운영 사업체·청구 bridge가 없는 경우
- current snapshot을 historical vintage/as-of predictor로 표기하거나 release/revision date를 복원할 수 없는 자료로 confirmatory temporal test를 하는 경우
- 미귀속·다중귀속·coverage·경계판을 보고하지 않거나, 분모 coverage가 다른 source share를 직접 비교하는 경우
- 동일 행정계보의 파생변수를 독립 proxy로 세거나, 결과를 본 뒤 lag·source·control·대형사업 처리규칙을 바꾸는 경우
- 정상 mapping이 spatial permutation, 주소 shortcut 또는 t+1 placebo와 구별되지 않는 경우
- 수렴하지 않는 proxy를 근거 없이 평균·blend하거나 confidence grade를 정확도 등급으로 번역하는 경우
- final cube 또는 Phase279 수치를 변경하려는 경우

## 참고문헌·공식자료

- 통계청, `지역별고용조사` 부록 2, 한국표준산업분류 제11차 개정(2024년) 기준. F37=370, F41=411/412, F42 별도 분류 확인. [공식 PDF](https://kostat.go.kr/boardDownload.es?bid=211&list_no=438142&seq=1) (검색일 2026-08-11).
- United Nations et al. (2009), *System of National Accounts 2008*, 특히 paras. 5.12~5.19의 KAU·local unit·establishment 정의와 건설현장 예시. [UNSD 공식 PDF](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf) (검색일 2026-08-11).
- Eurostat (2013), *Manual on regional accounts methods*, 특히 secs. 3.3, 5.3, 5.4. 장기 건설현장 local KAU, 원·하도급, 지역화 방법과 producer/consumer 공간 구분. [공식 PDF](https://ec.europa.eu/eurostat/documents/3859598/5937641/KS-GQ-13-001-EN.PDF.pdf/7114fba9-1a3f-43df-b028-e97232b6bac5), DOI [10.2785/33649](https://doi.org/10.2785/33649) (검색일 2026-08-11).
- United Nations (2012), *System of Environmental-Economic Accounting for Water*, paras. 3.9~3.12. 폐수 물리흐름과 F37 서비스 화폐흐름의 방향 구분. [UNSD 공식 PDF](https://unstats.un.org/unsd/publication/seriesf/Seriesf_100e.pdf) (검색일 2026-08-11).
- OECD/European Union/EC-JRC (2008), *Handbook on Constructing Composite Indicators: Methodology and User Guide*. [OECD 공식 페이지](https://www.oecd.org/en/publications/handbook-on-constructing-composite-indicators-methodology-and-user-guide_9789264043466-en.html), DOI [10.1787/9789264043466-en](https://doi.org/10.1787/9789264043466-en) (검색일 2026-08-11).
- Campbell, D. T. & Fiske, D. W. (1959), “Convergent and discriminant validation by the multitrait-multimethod matrix,” *Psychological Bulletin*, 56(2), 81-105. DOI [10.1037/h0046016](https://doi.org/10.1037/h0046016).
- IMF (2017), *Quarterly National Accounts Manual*, Chapter 6, Benchmarking and Reconciliation. Indicator movement, benchmark 수준과 회계 제약의 역할을 구분. [IMF 공식 장](https://www.elibrary.imf.org/display/book/9781475589870/ch006.xml), DOI [10.5089/9781475589870.069](https://doi.org/10.5089/9781475589870.069) (검색일 2026-08-11).
- Aitchison, J. (1982), “The Statistical Analysis of Compositional Data,” *JRSS B*, 44(2), 139-177. DOI [10.1111/j.2517-6161.1982.tb01195.x](https://doi.org/10.1111/j.2517-6161.1982.tb01195.x).
- ISO (2023), *ISO 19157-1:2023 Geographic information — Data quality — Part 1: General requirements*. [ISO 공식 페이지](https://www.iso.org/standard/78900.html) (검색일 2026-08-11).
- JCGM (2008), *Evaluation of measurement data — Guide to the expression of uncertainty in measurement (JCGM 100:2008)*. [BIPM 공식 페이지](https://www.bipm.org/en/committees/jc/jcgm/publications), DOI [10.59161/JCGM100-2008E](https://doi.org/10.59161/JCGM100-2008E) (검색일 2026-08-11).
