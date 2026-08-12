# Phase291 Round 0 — spatial schema resolver

- role: `spatial_schema_resolver`
- branch: `codex/pohang-phase291-additive-axis-recovery`
- inspected HEAD: `4bf102900a6bc6d259d58f25fa0d282b5bc5b8df`
- audit mode: metadata/key/symbol only; target metric, fit, prediction, and reconciliation not run
- independence: no other Phase291 memo was opened

## 결론

**판정: `CONDITIONAL_GO_S1_CURRENT_PRICE_STABLE_CONTRACT`, 아직 numeric GO는 아니다.**

S1(시도 → 해당 KOSIS 표가 직접 열거한 시·군 또는 자치구)의 current-price GVA가 세 경로 중
가장 직접적인 복구 후보이다. 로컬의 16개 시도별 KOSIS metadata는 동일 표 안에 시도 parent와
하위지역 key를 함께 두고, current-price item을 `지역내총부가가치(명목)`,
`지역내총부가가치(당해년가격)` 또는 chain item과 구별되는 current accounting item으로 정의한다.
2020–2022는 이 16개 표 metadata의 공통 기간이다. 따라서 value-blind key 기준으로는
outer ≥3, block ≥30, 각 outer ≥5를 충족할 **잠재력**이 충분하다.

그러나 현재 로컬 actual은 `expanded_sigungu_grva_real`이라는 실질 연쇄가격 추출뿐이다.
Current-price cell을 아직 수집·해시·symbol-audit하지 않았고, 16개 표가 서로 다른 작성기관의
시군구 GRDP 표이므로 release·activity·geography universe가 완전히 동질이라는 보장도 없다.
따라서 Sol은 current-price 재수집 후 아래 complete-universe/crosswalk/symbol gate를 닫기 전에는
수치 실행을 허가하면 안 된다.

S2(전국 → 시도)는 `DT_1C92` metadata상 current-price GVA와 전국+17시도 hierarchy가 있어 schema는
간단하지만 최종 EMD 공간배분과의 동형성이 S1보다 약하다. S3는 별도 새 universe라기보다 S1을
`광역시→자치구`와 `도→시·군`으로 층화한 안전한 축소판이다. S1 full mix가 경계·작성기관
동질성에서 실패하면 S3 stable stratum을 한 번 고려하고, 임의 coarsening은 하지 않는다.

## 직접 확인한 저장소·데이터 근거

### Phase290 권위와 로컬 actual 상태

- Phase290 최종 상태는 spatial `NOT_ESTIMABLE_SCHEMA`, temporal T0 유지,
  `final_cube_modified=false`다. 이를 변경하지 않는다.
- `data/processed/expanded_sigungu_grva_real.csv`는 16개 시도별 표, 연간, 백만원 단위이나 item은
  모두 `실질` 또는 `2020년 기준년 연쇄가격`이다. 현재-price actual 파일은 로컬에서 발견하지
  못했다.
- `data/raw/expanded_sigungu_grva_real.json`의 physical family는 Phase290에서
  `PF_KOSIS_SIGUNGU_GRVA` 하나로 분류됐다. 이것은 독립 family 수가 아니라 compiled lineage
  표지다.
- Phase290 key-only 감사의 exact expanded-key SHA는
  `11c8e9bedbe090364201f2d6315ced50ed904894416ee1db29f4de03ca18e88a`다.
  실질 extract 17,859 key 중 lexical numeric-like 17,622, dash 237, duplicate 0이었다.
- Phase290이 parent key를 2019–2023 모두 확인한 stable region은 경기도·광주광역시·인천광역시·
  전라남도·전북특별자치도 5개다. 이는 current-price closure가 아니라 기존 실질 extract의
  key receipt다.

### Current-price metadata 발견

16개 subregional table metadata 모두 chain/real item과 구별되는 current-price GVA 항목을
보유한다. 대표적인 직접 증거는 다음과 같다.

- 대구 `203/DT_2020Y22GRDP2`: parent 대구광역시 + 8 children,
  `T03 지역내총부가가치(명목)`, `T11 지역내총부가가치(실질)`.
- 경북 `216/DT_GRDP202037_02`: parent 경상북도 + 23 children,
  `A3 지역내총부가가치(명목)`, `A9 지역내총부가가치(실질)`.
- 제주 `218/DT_2020GRDP39_02`: parent 제주특별자치도 + 2 children,
  `T03 지역내총부가가치(당해년가격)`, `T11 ...연쇄가격`.
- 서울 `201/DT_201012_D040031`: parent 서울시 + 25 자치구,
  `T003 지역내 총부가가치(산출액-중간소비)`와 별도 `T008 ...연쇄가격`. 서울의 T003은 명칭에
  `명목`이 생략돼 있으므로 provider 설명/주석으로 price basis를 한 번 더 확정해야 한다.
- 인천·경기는 item 대신 `항목별=명목|실질` dimension으로 price basis를 구분한다.
- 전국 표 `101/DT_1C92`는 전국 + 17시도와 `지역내총부가가치(명목)`을 제공해 S2 후보 key를
  갖는다.

최신 2020-base table을 우선했을 때 subregional metadata의 직접 child는 총 230개이며,
공통 연도는 2020·2021·2022다. 이는 key-level feasibility일 뿐 eligible actual block 수가 아니다.

### 237 dash의 관측 위치와 원인 판정

실질 extract의 dash 237개는 8개 표에만 있고 활동은 광업 183개, 전기·가스·증기·공기조절
공급업 54개뿐이다. 지역별로 경기도 106, 서울 69, 부산 32, 강원 10, 대전 8, 광주 5,
경북 4, 경남 3이며 2019–2023에 분포한다. 이 집중은 영세/비존재 산업 또는 비공표 처리의
가능성을 시사하지만 **원인을 입증하지 않는다**. KOSIS table comment 또는 작성기관 symbol
legend가 없으므로 dash를 suppression, structural zero, not applicable, missing 중 어느 하나로
단정할 수 없다. 숫자 0 변환과 parent residual 복원은 모두 금지한다.

### 일반구·자치구·시군구

- 서울 metadata는 dimension 자체를 `자치구별`이라고 하며 25개 자치구를 parent 서울시의 직접
  child로 열거한다. 다른 광역시의 구도 해당 표가 직접 child로 열거한 경우에만 사용한다.
- 도 table들은 대체로 시·군을 직접 열거한다. 예컨대 경기 metadata는 31개 시·군이며 수원·
  성남 등의 일반구를 별도 child로 열거하지 않는다.
- 일반구는 자치구와 동일한 자치단체 child가 아니다. 일반구 row가 다른 source에 나타나면
  시 row와 동시에 넣지 않는다. 동일 estimand·period에서 해당 시의 모든 일반구가 완전할 때만
  `LOSSLESS_ROLLUP_GENERAL_GU_TO_CITY`로 시에 합치며, 하나라도 누락되면 그 parent block을 죽인다.
- `-구`, `-시`, `-군` suffix만으로 법적 유형을 결정하지 않는다. KOSIS source hierarchy와
  reference-year 행정코드 snapshot을 함께 요구한다.

## 외부 공식·학술 근거

### 공식 근거

- KOSIS의 해당 표는 공식 URL 형식
  `https://kosis.kr/statHtml/statHtml.do?orgId=<org>&tblId=<table>`로 확인할 수 있다. 대표 경로는
  [대구 시군구 GRVA](https://kosis.kr/statHtml/statHtml.do?orgId=203&tblId=DT_2020Y22GRDP2),
  [경기 시군 GRVA](https://kosis.kr/statHtml/statHtml.do?orgId=210&tblId=DT_GRDP008_2020),
  [경북 시군 GRVA](https://kosis.kr/statHtml/statHtml.do?orgId=216&tblId=DT_GRDP202037_02)다.
  현재 web renderer가 표 cell을 직접 반환하지 않아 item/code 증거는 저장된 provider metadata와
  HTML receipt에 의존했다.
- 국가데이터처의 [2025 지역소득 정기통계품질진단](https://sri.kostat.go.kr/boardDownload.es?bid=67&list_no=442731&seq=1)은 중앙 지역소득의 공식 작성·공표 범위를 시도로 설명하고,
  표 수치가 반올림과 기초자료 수정 때문에 합계 또는 과거 공표와 달라질 수 있다고 명시한다.
  따라서 16개 지방작성 시군구 표를 중앙 시도계정과 자동 동일 source/closure로 간주할 수 없다.
- 행정안전부는 행정구역 변경이 법과 조례에 따라 이뤄지고 시행일별 변경내역·말소코드 포함
  파일을 제공한다. 2026-02-01에는 화성시 일반구 4개 신설도 공지했다
  ([행정안전부 변경 공지](https://www.mois.go.kr/frt/bbs/type001/commonSelectBoardArticle.do?bbsId=BBSMSTR_000000000052&nttId=122595),
  [행정동·법정동 변경조회](https://jumin.mois.go.kr/admdLgdnChngPopup.do)). 이는 current code를
  과거 연도에 소급 적용하면 안 된다는 직접 근거다.

### 학술·방법론 근거

- OECD [Annual National Accounts FAQ](https://www.oecd.org/en/data/insights/data-explainers/2024/03/annual-national-accounts-frequently-asked-questions.html)는 current prices가 해당 기간의 실제
  가격으로 거래를 기록하는 반면 chain-linked volume은 component additivity를 잃는다고 설명한다.
  따라서 Phase290 실질 extract를 공간 child 합계에 쓰지 않고 current-price level을 새로 고르는
  것은 직접 지지된다.
- Eurostat [Regional accounts methodology](https://ec.europa.eu/eurostat/web/national-accounts/methodology/european-accounts/regional-accounts)는 regional accounts가 national accounts의 지역 분해이며
  행정·산업 분류와 revision policy가 핵심임을 설명한다. 이것은 geography vintage와 activity
  identity를 같이 lock해야 한다는 원칙을 지지하지만, 한국 시군구 표의 실제 closure를 증명하지는
  않는다.

위 자료가 직접 지지하는 것은 price-basis 구분, 경계시점 관리, revision/공표범위다. “S1이 실제로
완전 가산된다”는 결론은 아직 저장소 metadata에서 도출한 조건부 추론이다.

## 적용 가능한 가정

1. 동일 KOSIS table 안의 첫 geography row가 provider가 표시한 parent이고 나머지가 그 표의
   직접 statistical children이라는 key-level 가정은 schema 후보 생성에 사용할 수 있다.
2. 명시적으로 `명목` 또는 `당해년가격`으로 표시된 GVA level은 additivity audit 대상으로 삼을
   수 있다. Additivity PASS 자체는 actual closure check 후에만 부여한다.
3. 2020–2022 common metadata support로 최소 outer 3개를 사전 설계할 수 있다. Outer를 year로
   잡으면 잠재 parent-region×activity block은 16×최대 17 per year로 30을 넘고 각 outer 5도
   넘는다. 이는 dash/누락 제거 전 상한이다.
4. 같은 시도 table 안 직접 child mapping은 `crosswalk_weight=1`로 둘 수 있다. 공간 겹침에
   근거한 fractional weight는 사용하지 않는다.
5. Stable subset은 full universe를 대신하는 별도 estimand로 사전 등록할 수 있다. 다만 성능을
   본 뒤 subset을 고르면 안 되며 claim은 그 subset에만 한정한다.

## 확인되지 않은 가정

1. 16개 지방작성 table의 current-price GVA가 동일 valuation, activity boundary, revision vintage와
   지역귀속 원칙을 쓴다는 가정.
2. 각 table parent가 모든 열거 child의 완전한 합이며 반올림 허용오차 밖 residual이 없다는 가정.
3. Current-price download에서 dash/X/blank가 없거나 official broad aggregate로 안전하게 제거될
   수 있다는 가정.
4. 서울 T003과 일부 label이 생략된 item이 명목/current-price라는 가정. Provider comment 확인이
   필요하다.
5. Table-local geography code가 reference-year 행정표준코드와 일대일이라는 가정.
6. 명칭이 같은 일반구와 자치구를 suffix만으로 구분할 수 있다는 가정.
7. 2020 기준개편 전후 table을 단순 연결해도 되는 가정. Phase291 primary는 2020-base common
   2020–2022만 먼저 잠가 이 가정을 피해야 한다.
8. 실질 extract에서 본 237 dash의 의미가 current-price에서도 같다는 가정.

## hard blocker

현재 hard blocker는 다음 여섯 개다.

1. `BLOCKED_CURRENT_PRICE_ACTUAL_NOT_COLLECTED`: 로컬 actual은 chain-linked real뿐이다.
2. `BLOCKED_SYMBOL_SEMANTICS`: 237 dash의 provider meaning이 확인되지 않았고 current-price symbol
   profile도 없다.
3. `BLOCKED_COMPLETE_UNIVERSE`: 각 parent-year-activity에서 official child list 100%와 explicit
   parent closure가 확인되지 않았다.
4. `BLOCKED_GEOGRAPHY_VINTAGE`: reference-year별 행정코드 valid_from/to와 table-local code bridge가
   없다.
5. `BLOCKED_CROSS_TABLE_HARMONIZATION`: 16개 작성기관 table의 item/activity/revision identity가
   semantic hash로 잠기지 않았다.
6. `BLOCKED_FEATURE_ANALOG`: target-independent S0A feature가 같은 stable geography에 존재하는지
   이 memo 역할에서는 확인하지 않았다. Schema가 PASS해도 feature agent가 veto할 수 있다.

## 권장 route와 이유

### 1순위: S1 current-price stable contract

Current 2020-base table에서 2020–2022를 우선하고, 다음 순서로 fail-closed 구축한다.

1. 16개 table의 exact current-price GVA item ID, unit, activity key, geography key, period,
   retrieval/revision receipt를 수집한다.
2. 각 table의 parent row와 direct child rows를 같은 item/unit/year/activity로 요청한다.
3. Reference-year 행정코드 snapshot과 결합해 자치구/시/군만 direct child로 인정한다.
4. Dash/X/blank/other가 하나라도 있는 block은 제외한다. 0으로 바꾸거나 residual을 복원하지 않는다.
5. Parent와 child sum closure를 rounding tolerance 안에서 검사하고, PASS block만
   `complete_universe_flag=true`로 만든다.
6. Outer는 먼저 year 2020/2021/2022로 고정하고 각 year에 eligible block ≥5, 전체 ≥30을
   요구한다. 더 긴 기간은 target 결과를 보기 전에 schema-only로 확장해야 한다.
7. Full 16-region universe와 stable subset 결과를 섞지 않는다. Full이 실패하면 미리 정의한
   homogeneous stratum만 S3로 내려간다.

### Geography crosswalk 필수 설계

| field | 형식·enum | 계약 |
|---|---|---|
| `parent_region_code` | string | reference-year canonical 시도 code; table-local code 별도 보존 |
| `child_region_code` | string | canonical direct child code; 이름을 key로 사용 금지 |
| `valid_from` | ISO date | 해당 mapping 효력 시작일; reference year 시작보다 늦으면 block 분할/제외 |
| `valid_to` | ISO date or blank | inclusive 종료일; blank는 open-ended, current snapshot 소급 금지 |
| `crosswalk_weight` | decimal | direct 또는 lossless rollup은 정확히 `1`; fractional areal/population weight 금지 |
| `mapping_type` | enum | `DIRECT_OFFICIAL_CHILD`, `LOSSLESS_ROLLUP_GENERAL_GU_TO_CITY`, `EXCLUDED_BOUNDARY_CHANGE`, `UNRESOLVED` |
| `mapping_reason` | enum+receipt | `KOSIS_TABLE_HIERARCHY`, `MOIS_EFFECTIVE_CODE`, `COMPLETE_GENERAL_GU_ROLLUP`, `BOUNDARY_CHANGE`, `TYPE_UNRESOLVED`; URL/hash 동반 |
| `complete_universe_flag` | boolean | 같은 parent-year-activity의 expected child set exact, symbol-free, unique, closure PASS일 때만 true |

Uniqueness constraint는 `(parent_region_code, child_region_code, valid_from)`이고 유효기간 중첩은
0건이어야 한다. 각 child는 한 reference date에 parent 하나만 가져야 한다. 일반구 rollup은 그
시의 모든 일반구가 같은 period/estimand로 완전할 때만 허용하며, 시 row와 일반구 row를 동시에
세지 않는다.

### S2와 S3의 위치

- **S2:** `DT_1C92` 전국→17시도 current GVA는 explicit hierarchy 후보지만, 지방 table parent와
  central regional-income child가 같은 release인지 먼저 확인한다. 최종 EMD analog가 약하므로 S1
  구조 실패 때 곧바로 선택할 route가 아니라 schema calibration/control 후보다.
- **S3:** S1 혼합 universe가 실패하면 `광역시→자치구` 또는 `도→시·군` 중 하나를 사전 선택한다.
  두 stratum을 한 model에 섞거나 결과 후 더 잘 나온 쪽을 선택하지 않는다. 2020–2022, 전체
  eligible block ≥30, 각 outer ≥5가 남는 stratum만 numeric candidate다.

## kill criterion

다음 중 하나면 S route를 numeric 실행 전에 죽인다.

1. current-price/당해년가격 GVA item 또는 백만원 level이 공식 metadata에서 확정되지 않음.
2. explicit parent가 없고 complete additive children으로 derived parent도 만들 수 없음.
3. eligible block에 dash/X/blank/unknown other가 하나라도 남음.
4. child sum과 official parent가 사전 rounding tolerance 밖이며 원인이 table note로 설명되지 않음.
5. crosswalk unresolved/중복/유효기간 중첩 row가 1개 이상이거나 fractional mapping이 필요함.
6. 일반구와 그 상위 시, 또는 시도와 그 parent row를 child universe에서 이중 계산함.
7. stable contract에서 outer <3, eligible parent block <30, 또는 어느 outer든 block <5.
8. 2020-base와 2015-base, 서로 다른 activity nomenclature를 lossless official bridge 없이 연결함.
9. 237 dash를 0, residual, 비례배분으로 복원하거나 dash meaning을 근거 없이 suppression으로 단정함.
10. schema PASS 뒤에도 target-independent feature family가 없어 baseline parity contract를 못 만듦.

## 다음 agent가 반박해야 할 핵심 주장

**“16개 시도별 KOSIS table의 2020–2022 current-price GVA를 같은 contract로 재수집하면, 최소 한
homogeneous stratum에서 explicit parent + complete direct children을 가진 30개 이상의
suppression-free spatial block이 남아 S1/S3 baseline parity가 가능하다.”**

반박자는 특히 (a) 지방작성 table 간 current-price/accounting identity, (b) 서울 T003 price basis,
(c) dash의 공식 의미, (d) 일반구와 자치구의 법적·통계적 universe 차이, (e) 2020–2022 경계
변경과 code validity, (f) parent closure가 반올림 외 residual을 갖는지에 대해 증거를 제시해야 한다.
이 주장 중 하나라도 깨지면 본 memo의 conditional GO는 numeric GO가 아니라 schema-only 발견으로
남는다.
