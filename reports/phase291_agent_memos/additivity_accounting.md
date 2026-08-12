# Phase291 Round 0 — additivity accounting 독립 감사

## 결론

판정은 **`CONDITIONALLY_SUPPORTED: S1 current-price spatial allocation`**이다. 로컬 KOSIS
시군구 GRVA metadata에는 동일 표 안에 시도 parent와 시군구 child, 경제활동, 백만원 단위,
`지역내총부가가치(명목)` 또는 `지역내총부가가치(당해년가격)` 항목이 함께 있는 표가 실제로
존재한다. 따라서 Phase290에서 사용한 실질 연쇄가격 component 합 대신 current-price level을
선택하면 회계상 가산성 문제는 원칙적으로 해소할 수 있다.

그러나 이 메모는 numeric GO가 아니다. 17개 시도 시군구 DB가 하나의 표준화된 물리 자료가
아니고, 로컬 snapshot에서도 일부 표는 명목/실질 item identity가 metadata상 모호하다. 또한
suppression·dash·other/unclassified, parent와 child의 동일 모집단, 행정경계, 실제 closure를
아직 확인하지 않았다. 그러므로 Sol route lock 전 판정은 다음과 같다.

| 단위·표현 | 판정 | Phase291 사용 |
|---|---|---|
| 명목, 당해년가격, current prices의 화폐 level | `CURRENT_PRICE_ADDITIVE` | 동일 item·unit·기간·모집단, complete children일 때 허용 |
| 전년가격 level | `PREVIOUS_YEAR_PRICE_LIMITED` | 같은 기준가격 연도의 횡단면 합에는 조건부 허용; 시계열 level로 연결하거나 서로 다른 기준가격 연도를 합치지 않음 |
| 실질, 기준년 연쇄가격, chain-linked volume level | `CHAIN_LINKED_NONADDITIVE` | component를 합해 parent로 만드는 용도 금지 |
| 생산지수, 2020=100, 비율·증감률 | `INDEX_NONADDITIVE` | parent-child 화폐 level actual 금지; 사전승인 feature로만 검토 |
| item 또는 unit이 generic/blank이고 별도 codebook으로 해소되지 않음 | `UNKNOWN_UNIT_FAIL` | 해당 table/block fail-closed |

Parent는 우선 `explicit_official_parent`만 사용한다. 완전한 current-price child universe가
독립적으로 입증되는 경우에만 그 합을 `derived_complete_parent / EXPOST_ALLOCATION_ONLY`로
허용한다. Raw prediction과 reconciled prediction을 별도 저장하며, reconciliation closure는
accuracy나 predictive improvement가 아니다.

## 직접 확인한 저장소·데이터 근거

아래는 target value나 metric을 읽지 않고 metadata, schema, table/item label만 확인한 결과다.

1. `data/raw/kosis_203_DT_2020Y22GRDP2_metadata.json`은 표명이 “대구광역시 경제활동별
   지역내총부가가치 및 요소소득”, 단위가 `백만원`, 기간이 2020–2022다. 지역 dimension에는
   대구광역시와 8개 시군구가 함께 있고, 경제활동에는 `U10 총부가가치(기초가격)`와 16개
   broad activity가 있다. Item `T03`은 한글 `지역내총부가가치(명목)`, 영문 `Gross Value
   Added(at current prices)`이고 `T11`은 `Gross Value Added(at chained 2015 year prices)`다.
   이 구분은 S1의 current-price item을 직접 식별하고 chain-linked item을 배제할 수 있게 한다.
2. `data/raw/kosis_216_DT_GRDP202037_02_metadata.json`은 경상북도 시군구 GRVA 표이며 기간
   2020–2023, 단위 `백만원`, item `A3 지역내총부가가치(명목)`과 `A9
   지역내총부가가치(실질)`을 구분한다. 포항을 포함하는 경상북도 source에서 current-price
   후보가 로컬에 있다는 직접 증거다.
3. 로컬 2020계열 시군구 GRVA metadata 14개를 item-label 기준으로 감사했다. 12개 표는
   `명목` 또는 `당해년가격` item을 명시했다. 인천 `DT_2020Y23GRDP2`와 경기
   `DT_GRDP008_2020`은 item label이 표 전체를 가리키는 generic label이고, 가격 basis를
   itemInfo만으로 확정할 수 없어 `UNKNOWN_UNIT_FAIL` 대상이다. 울산·경기·경북 일부 표는
   geography dimension 명칭도 다른 방식으로 편제되어 resolver의 별도 mapping이 필요하다.
4. 대구, 광주, 대전, 강원, 충북, 충남, 전북, 전남, 경남, 제주 metadata에서 provider parent
   지역이 child 목록의 첫 행에 함께 존재한다. 이는 `explicit_official_parent` 후보의 존재
   증거이지, 값 수준 closure 또는 모집단 동일성의 증거는 아니다.
5. `data/raw/annual_grva_real.json`과 `data/raw/rolling_annual_grva_real.json`의 schema/sample
   metadata는 `지역내총부가가치(실질)` 및 `at chained 2020 year prices`라고 명시한다.
   이 계열은 `CHAIN_LINKED_NONADDITIVE`이며 Phase291 additive parent 구성에 재사용하면 안 된다.
6. `data/raw/kosis_101_DT_1FS1101_metadata.json`은 2020–2024, 시도 level 18개와 시군구
   level 265개, 산업 1–5 level, item `T06 부가가치`를 제공한다. 그러나 table-level unit은
   blank이고 10명 이상 사업체 조사라는 별도 estimand다. 따라서 T06이 화폐 부가가치라는
   명칭만으로 `CURRENT_PRICE_ADDITIVE`를 부여할 수 없고, item별 단위·공식 C parent·suppression
   계약 전에는 `UNKNOWN_UNIT_FAIL`이다.
7. `data/processed/partial_stats_phase23_gva_nominal_level_track.parquet`은 46,928행이며 schema에
   `annual_benchmark_gva`, `estimated_quarterly_gva`, `track_status`, `official_actual_claim`이
   있다. 이는 과거 프로젝트 파생물이지 공식 current-price parent-child source가 아니다.
   이번 감사에서는 schema/row count만 확인했고 값·모델·metric은 열지 않았다.
8. Phase290 권위는 spatial을 chain-volume/additivity와 dash 문제로
   `NOT_ESTIMABLE_SCHEMA`, industry를 explicit C/T06 parent와 X suppression 문제로 같은 상태에
   두었다. Temporal T0 유지와 final cube 불변은 Phase291에서도 그대로다.

저장소 직접근거와 추론을 분리하면, “current-price item이 있다”는 직접 확인 사실이고 “그
item의 모든 공개 child 합이 공식 parent와 닫힌다”는 아직 확인되지 않은 가정이다.

## 외부 공식·학술 근거

접근일은 모두 **2026-08-12**다.

1. OECD, [Annual National Accounts: Frequently Asked Questions](https://www.oecd.org/en/data/insights/data-explainers/2024/03/annual-national-accounts-frequently-asked-questions.html).
   공식 설명은 current prices가 각 기간의 실제 가격으로 거래를 기록한 nominal value이고,
   chain-linked estimates는 component additivity를 잃는다고 명시한다. **직접 지지:**
   `CURRENT_PRICE_ADDITIVE`와 `CHAIN_LINKED_NONADDITIVE`의 구분. **현재 실험에 대한 추론:**
   로컬 KOSIS T03/A3가 동일 모집단·동일 unit이라면 가산형 allocation level 후보가 된다.
2. Eurostat, [Annual national accounts metadata](https://ec.europa.eu/eurostat/cache/metadata/en/nama10_esms.htm).
   EU current-price aggregate는 공통통화로 환산한 Member State aggregate를 보통 합산해 만들지만,
   EU chain-linked volume은 Member State chained series의 합이 아니라 previous-year prices에서
   편제 후 chain-link한다고 설명한다. **직접 지지:** current-price geographic aggregation과
   chain-volume component sum 금지. **추론:** S2도 current-price일 때만 후보이며 같은 workbook
   여부와 환산/모집단 계약이 추가로 필요하다.
3. Eurostat, [Quarterly national accounts metadata](https://ec.europa.eu/eurostat/cache/metadata/en/ei_qna_esms.htm).
   previous-year-price 자료는 volume compilation에 쓰이지만 가격기준이 매년 바뀌어 homogeneous
   time series가 아니고, chain-linking은 reference year와 다음 해를 제외하면 additivity를
   잃는다고 설명한다. **직접 지지:** `PREVIOUS_YEAR_PRICE_LIMITED`와
   `CHAIN_LINKED_NONADDITIVE`. **추론:** 전년가격은 한 year의 동일 가격기준 횡단면 검증 외에는
   Phase291 primary panel로 삼지 않는다.
4. Eurostat, [Regional accounts methodology](https://ec.europa.eu/eurostat/web/national-accounts/methodology/european-accounts/regional-accounts).
   Regional accounts는 national accounts의 지역 분해이며 GVA를 region과 제한된 industry
   breakdown으로 제공하고, boundary/classification 변경과 revision을 관리한다. **직접 지지:**
   geography와 industry가 회계계정의 명시적 dimension이라는 점. **추론:** KOSIS 시도→시군구도
   표 이름만으로 동일 estimand라고 간주하지 않고 provider-specific boundary와 compilation
   contract를 검증해야 한다.
5. IMF, [Quarterly National Accounts Manual 2017, Chapter 6](https://www.imf.org/external/pubs/ft/qna/pdf/2017/QNAManual2017text.pdf).
   Benchmarking은 고빈도 indicator를 저빈도 benchmark와 일치시키면서 단기 움직임을 보존하고,
   reconciliation은 복수 aggregation constraint의 일관성을 복원한다. 또한 최종 정확도는
   benchmark와 indicator 품질에 달린다고 설명한다. **직접 지지:** accounting consistency와
   accuracy의 분리. **추론:** closure residual 0이나 reconciliation 후 WMAPE 개선만으로 후보를
   승격하지 않고 raw non-worse gate를 둔다.
6. KOSIS/국가데이터처, [시도 데이터 변수·항목명 표준화 관련 공식 답변](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=24926).
   공식 답변은 17개 시도 계정은 국가데이터처, 시군구 생산계정은 광역지자체가 작성한다고
   밝힌다. 해당 페이지에는 시군구 DB의 item name과 명목/실질 표기가 시도별로 다르다는 문제가
   제시되어 있다. **직접 지지:** provider/table별 schema가 이질적이라는 점. **추론:** 하나의
   regex나 공통 item code로 17개 표를 자동 승인하지 않고 표별 unit contract를 만든다.
7. Aitchison, [The Statistical Analysis of Compositional Data](https://doi.org/10.1111/j.2517-6161.1982.tb01195.x),
   JRSS B 44(2), 1982. Proportions of a whole의 표본공간이 simplex라고 설명한다. **직접 지지:**
   child share를 unconstrained 독립 response처럼 다루지 않아야 한다. **추론:** 후보는 baseline
   offset log-ratio/softmax처럼 parent 내 정규화를 명시해야 하지만, 이것은 parent completeness를
   대신하지 않는다.
8. Cawley & Talbot, [On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation](https://jmlr.org/papers/v11/cawley10a.html),
   JMLR 11, 2010. 유한 표본의 model-selection criterion variance가 selection overfitting을
   일으킬 수 있음을 보인다. **직접 지지:** 후보와 hyperparameter budget 제한. **추론:** S1의
   table별 이질성을 결과 후 subset 선택으로 해결하지 않고 schema stage에서 고정한다.

## 적용 가능한 가정

1. `명목`, `당해년가격`, `at current prices`로 공식 item metadata에 명시된 화폐 level은,
   동일 표·동일 period·동일 industry·동일 population의 region 합에서 가산 가능하다고 가정할 수
   있다. 단, provider parent/child closure와 suppression-free 여부를 값 접근 전에 계약해야 한다.
2. 시도 parent가 같은 table dimension에 명시되고 모든 하위 행정구역이 complete하면 이를
   `explicit_official_parent`로 취급할 수 있다. Parent 값이 없고 complete children만 있으면 합은
   `derived_complete_parent / EXPOST_ALLOCATION_ONLY`다.
3. Current-price child share는 inflation을 제거한 성장률이 아니라 해당 year nominal value의
   공간·산업 composition이다. Phase291의 목적이 growth가 아니라 allocation operator 비교이므로
   이 estimand는 적합할 수 있다.
4. `U10 총부가가치(기초가격)`은 T03/A3 item 아래 activity total로 명확히 제공되는 table에서만
   industry explicit parent 후보가 될 수 있다. Code/name이 generic이면 이 가정을 적용하지 않는다.
5. Raw accounting은 `raw_child_level = official_parent × raw_share`로 계산하되 raw share를
   먼저 저장한다. Reconciled accounting은 고정된 complete support에서만 simplex projection 또는
   비례 정규화를 적용하고 별도 hash/metric을 둔다.

## 확인되지 않은 가정

1. 시도 parent와 시군구 child가 headquarters/establishment attribution, extra-regio, taxes/subsidies,
   사업장 귀속에서 완전히 같은 모집단이라는 가정.
2. 각 table의 모든 시군구와 16개 economic activity가 공개되어 있고 dash가 structural zero인지,
   비밀보호·미작성·해당없음인지 구분된다는 가정.
3. `U10` 또는 합계가 component T03/A3와 정확히 닫히며 rounding 외 closure error가 없다는 가정.
4. 2020계열 전후 boundary와 산업분류가 stable하거나 official lossless many-to-one으로 연결된다는
   가정.
5. 인천·경기 generic item의 가격 basis와 하위 subitem 구조를 codebook으로 무손실 해소할 수
   있다는 가정.
6. MMS T06의 item별 단위, official C parent, other/unclassified 포함관계와 X 없는 coarsening을
   확보할 수 있다는 가정.
7. 사업체·종사자 feature가 current-price GVA target에서 파생되지 않고 outer cutoff 전에 사용할
   수 있다는 가정. Additivity만 통과해도 feature cutoff가 실패하면 candidate numeric은 금지다.

## hard blocker

다음 중 하나면 해당 block 또는 route를 즉시 막는다.

- price basis/item/unit 중 하나라도 generic·blank이고 공식 codebook으로 해소되지 않음:
  `UNKNOWN_UNIT_FAIL`.
- 실질/기준년 연쇄가격 component sum을 parent로 사용함: `BLOCKED_NONADDITIVE_UNIT`.
- suppression, dash, other/unclassified가 남거나 이를 0·parent residual로 복원함:
  `BLOCKED_SUPPRESSION` 또는 `BLOCKED_PARENT_CHILD_SCHEMA`.
- explicit parent가 없고 child completeness 100%도 아님: `BLOCKED_PARENT_CHILD_SCHEMA`.
- parent/child가 동일 item·unit·period·population이 아님: `BLOCKED_PARENT_CHILD_SCHEMA`.
- geography/KSIC mapping이 unresolved이거나 one-to-many loss를 숨김:
  `BLOCKED_GEOGRAPHY_OR_KSIC`.
- eligible outer cluster 3 미만, eligible parent block 30 미만, outer당 5 block 미만:
  numeric NO-GO.
- baseline parity 전에 candidate/metric을 실행하거나 결과를 보고 table/coarsening을 선택함:
  red-team veto.

## 권장 route와 이유

우선순위는 **S1 → S3 → S2; 공간 hard fail 시 I1 → I3 → I2**다.

| 후보 | 회계 판정 | 권고 | 이유 |
|---|---|---|---|
| S1 시도→시군구 current-price GRVA | `CURRENT_PRICE_ADDITIVE` 후보 | **1순위, 조건부** | 로컬에 explicit parent+children, T03/A3 current-price item, 백만원, activity dimension이 함께 존재; 포항 포함 경북 표도 있음 |
| S2 전국/권역→시도 current-price GVA/GRDP | `CURRENT_PRICE_ADDITIVE` 후보 | 3순위 | 전국→시도는 가산 가능성이 높지만 최종 EMD spatial allocation보다 scale/attribution 동형성이 약하고 로컬 primary raw는 실질 chain 계열 위주 |
| S3 시도→자치구·시군 동일 estimand | S1의 stable metropolitan/subset 구현 | 2순위 | complete·unique geography와 최소 block을 만족하는 표만 사전 고정하면 이질성을 줄일 수 있음; 사후 subset 선택 금지 |
| I1 지역 총 GVA→broad activities current-price GVA | `CURRENT_PRICE_ADDITIVE` 후보 | 산업 fallback 1순위 | GRVA table의 U10+16 activity와 current-price item을 이용할 수 있어 MMS보다 unit/estimand가 명확; complete activity closure 필요 |
| I2 제조업 총계→중분류 current-price VA | 현재 `UNKNOWN_UNIT_FAIL` | 산업 3순위 | MMS T06은 10명 이상 조사 VA이며 table unit blank, C parent·X·other 계약 미해결 |
| I3 대분류→suppression-free official aggregate | 조건부 `CURRENT_PRICE_ADDITIVE` | 산업 2순위 | 공식 coarsening과 unit이 확보되면 가능하나 결과 후 broad group 재구성 금지; complete support만 허용 |

S1 실행 전 minimum contract는 `(table_id, item_id, unit_code, price_basis,
parent_region_code, complete child codes, activity_code, year, suppression map,
boundary vintage)`의 hash-lock이다. Table별로 `CURRENT_PRICE_ADDITIVE`를 승인하고 generic table은
제외 사유와 함께 fail-closed한다. Baseline은 feature homology가 확인되면 S0A, 아니면 S0B lagged
share로 낮춘다. Candidate 전에 explicit parent raw closure와 baseline reconstruction equality부터
검증한다.

## kill criterion

1. S1/S3에서 사전 고정 가능한 complete current-price block이 30개 또는 outer cluster가 3개
   미만이면 공간 route를 종료하고 산업으로 한 번만 전환한다.
2. 경북/포항 포함을 이유로 incomplete block을 유지하거나, usable table만 결과를 보고 선택해야
   한다면 즉시 kill한다.
3. S1의 current-price item이 실제로는 chain-linked/growth/index이거나 parent/child unit이 다르면
   `BLOCKED_NONADDITIVE_UNIT`으로 종료한다.
4. 공간 실패 후 I1/I3도 explicit/derived-complete parent, 100% complete support, item-unit
   contract를 충족하지 못하면 `BLOCKED_ALL_NUMERIC_ROUTES`다. I2의 X를 복원해 구제하지 않는다.
5. Baseline raw prediction이 exact reconstruction/hash parity를 통과하지 못하면 candidate를
   실행하지 않고 `BASELINE_PARITY_ONLY` 또는 blocker 상태로 끝낸다.
6. Reconciliation 후에만 candidate가 좋아지거나 raw가 악화하면 baseline을 유지한다.

## 다음 agent가 반박해야 할 핵심 주장

**“KOSIS 시군구 GRVA의 명목/당해년가격 item은 chain-volume blocker를 제거하므로, table별
item-unit·모집단·suppression·boundary 계약을 사전 고정할 수 있다면 S1이 Phase291의 유일한
우선 numeric route가 되어야 한다.”**

Spatial schema resolver는 특히 다음 반증을 시도해야 한다: (a) 시도 parent가 실제 child와 다른
attribution/universe인지, (b) 일반구·자치구·시군 목록에 빠진 지역 또는 이중계상이 있는지,
(c) dash가 current-price에서도 남는지, (d) 2020계열 boundary mapping이 lossless인지. 이 중 하나가
구조적으로 실패하면 additivity 자체가 아니라 parent-child eligibility가 S1을 veto하며, 그때만
I1 current-price broad-activity fallback을 검토해야 한다.
