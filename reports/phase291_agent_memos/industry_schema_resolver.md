# Phase291 Round 0 — industry schema resolver

> 독립성·접근 범위: Phase291 Goal, 저장소 `AGENTS.md`, Phase290 최종 권위 문서·registry·ledger·schema manifest와 로컬 raw의 파일명/키 메타데이터만 확인했다. 다른 Phase291 agent memo는 열지 않았다. target 수치, actual 합계·비율, model, prediction, metric은 읽거나 계산하지 않았다. 아래 건수는 Phase290이 이미 봉인한 **키·문자열 분류 영수증**이며 성능 결과가 아니다. 외부 자료는 2026-08-12에 확인했다.

## 결론

판정은 **`CONDITIONAL_I1_SCHEMA_SCOUT / CURRENT_LOCAL_NUMERIC_NO-GO`**다.

| 순위 | route | 현재 판정 | 이유 |
|---|---|---|---|
| 1 | I1 지역 총 GVA → 공식 broad activities current-price GVA | `METADATA_ACQUISITION_ONLY` | 국민계정 current-price GVA라면 동일 construct 안에서 명시적 총 GVA와 broad activity child의 가산 계약을 만들 가능성이 가장 높다. 그러나 현재 로컬에는 포항 및 비교지역을 함께 덮는, table-specific metadata까지 닫힌 current-price panel이 없다. |
| 2 | I2 제조업 총계 → 제조업 중분류 current-price VA | `BLOCKED_PARENT_AND_SUPPRESSION` | 현재 MMS에는 explicit `C`/`T06` same-universe parent가 없고 `X`가 존재한다. `derived_complete_parent`의 전제인 완전 child도 성립하지 않는다. |
| 3 | I3 대분류 → 중분류 suppression-free official aggregate | `BLOCKED_OFFICIAL_COARSENING_CONTRACT` | 공급자가 사전에 고정한 broad parent/mapping이 없다. 관측 가능한 셀만 보고 사후로 묶는 것은 suppression-safe aggregate가 아니다. |

따라서 spatial route의 hard gate 실패 후 한 번만 허용되는 industry fallback에서는 **I1의 공식 table·metadata 획득과 schema-only inventory까지만 우선 진행**할 수 있다. 현재 자료로 I2/I3 숫자 실행을 허용하거나 `outer>=3`, `eligible block>=30`을 충족했다고 쓰면 안 된다.

## 직접 확인한 저장소·데이터 근거

**확인된 사실**

- Phase290 최종 권위는 spatial/industry를 모두 `NOT_ESTIMABLE_SCHEMA`로 닫았고 industry benchmark는 explicit same-universe parent 부재와 `X` suppression을 직접 원인으로 기록한다 (`reports/pohang_phase290_final_handoff.md`, `reports/pohang_phase290_industry_operator_benchmark.md`).
- `data/processed/phase290_schema_key_manifest.csv`의 MMS 두 route summary는 모두 `parent_key_status=MISSING_EXPLICIT_C_T06`, `complete_block_count=0`, `numeric_gate=BLOCKED_SOL_DELTA_REQUIRED`다. 여기서 0은 **현재 계약상 eligible complete block이 한 건도 승인되지 않았음**을 뜻하며, 숨은 값을 복원해 완전성을 추정해도 된다는 뜻이 아니다.
- 포항 route `I_MMS_POHANG_2020_2024`의 키 영수증은 111 unique key, numeric-like 83, `X` 28, dash 0, potential common outer 2다. 따라서 parent/suppression 문제를 별도로 해결하더라도 Phase291 최소 `outer cluster>=3`을 현재 포항-only 구조는 통과하지 못한다.
- 전국 route `I_MMS_NATIONAL_2020_2024`의 키 영수증은 23,183 unique key, numeric-like 15,735, `X` 7,448, dash 0, potential common outer 29다. 이 29는 eligible region-year outer 수가 아니라 **공식 L2 child/key support 차원의 잠재 count**다. explicit parent와 완전 block이 0인 상태에서 이를 `outer>=3` 또는 `block>=30` 통과로 재해석할 수 없다.
- Phase290 closure는 공식 metadata의 L2 universe 29개와 2020–2023 bridge, 2024 L2 code/name identity를 기록했고 L2 many-to-one을 발견하지 않았다. 이는 **해당 5개년 L2 키 identity 영수증**이지 KSIC 10↔11의 모든 세분류가 lossless라는 공식 concordance 증명이 아니다.
- 로컬 MMS 원천은 `data/raw/expanded_manufacturing_sigungu_by_code/`이며 `C10_T06.json` 같은 중분류별 파일은 있으나 Phase290 key audit에서 section-wide explicit `C_T06` parent row/file은 닫히지 않았다. `legacy16`은 actual을 보고 사후 선택된 descriptive universe이므로 complete official child universe나 fold/promotion 입력으로 사용할 수 없다.
- `data/processed/phase290_schema_expansion_industry.csv`와 upper-panel registry는 suppression을 `PARTIAL_X_MISSING_NOT_ZERO`, 이용 범위를 `VISIBLE_SUBCOMPOSITION_ONLY`, vintage를 `LATEST_REVISED`, exposure를 `VALUE_EXPOSED`로 기록한다. MMS 포항·전국은 같은 `PF_KOSIS_MMS_SUCCESSOR` physical family다.
- 로컬의 `expanded_sigungu_grva_real.json` 및 `annual_grva_real.json`은 실질/연쇄 계열이다. current-price additive I1의 대체물이 아니다. 파일명·registry 탐색에서 포항과 다수 비교지역의 broad activities를 함께 제공하면서 명시적 total GVA와 current-price/unit/item hierarchy까지 닫힌 로컬 panel은 확인하지 못했다.

**이 근거에서의 추론**

- I2 전국 raw의 행 수가 크다는 사실은 coverage feasibility의 필요조건 일부일 뿐 충분조건이 아니다. Phase291 gate의 분모는 raw row가 아니라 `explicit parent 또는 허용된 derived parent + 100% complete children + suppression 0 + other/unclassified resolved`인 parent block이다.
- Phase290의 L2 identity는 I2의 classification risk를 줄이지만 parent와 confidentiality risk를 해소하지 않는다. 반대로 I1은 KSIC 세분류보다 broad national-accounts activity hierarchy를 쓸 수 있어 mapping risk가 작을 가능성이 있으나, 각 지방정부 표가 같은 item 구조라는 보장은 없다.

## 외부 공식·학술 근거

**공식 근거**

- KOSIS 광업제조업조사 대시보드는 조사대상을 종사자 10인 이상 광업·제조업 사업체로, 조사 부가가치를 생산액에서 주요 중간투입비를 차감한 값으로 설명한다. 국가데이터처 품질보고서는 이 조사 부가가치와 국민계정 생산 부가가치의 추계 방식이 달라 직접 비교에 한계가 있다고 명시한다. 따라서 MMS parent와 지역계정 GVA child, 또는 그 반대의 혼합은 금지해야 한다: [KOSIS 경제상황판](https://kosis.kr/visual/economyBoard/economyDash.do?lang=ko), [광업제조업조사 정기통계품질진단](https://kostat.go.kr/boardDownload.es?bid=67&list_no=379756&seq=1).
- 국가데이터처 Q&A는 부가가치를 사업체 단위 **산업편**에서 산출하며 품목편에는 투입비·부가가치를 조사하지 않는다고 설명한다. 즉 item/product와 industry parent-child universe를 섞을 수 없다: [광업제조업조사 산업편·품목편 설명](https://sri.kostat.go.kr/board.es?act=view&bid=3232&list_no=161906&mid=a10502090200).
- KOSIS 공식 경로와 mass-download 기록은 `시도(시군구)/산업분류별 주요지표(10인 이상)` 표의 존재를 확인해 주지만, 이 표의 중분류 파일 존재 자체가 `C/T06` 총계 행의 존재를 보장하지 않는다: [KOSIS 질의답변의 공식 표 경로](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=20765), [KOSIS 대용량 통계표 목록](https://kosis.kr/statisticsList/mass/mass_list.jsp?org_id=101&process=statHtml&tbl_id=DT_1FS1001_S&vw_cd=MT_ZTITLE).
- KSIC 제11차 개정 자료에서 제조업 대분류 C의 중분류 수는 25개로 제10차와 동일하지만, 하위 분류에는 이동·분할·통합이 있다. 그러므로 L2 code/name identity를 확인한 기간에는 stable L2 subset을 검토할 수 있어도, 이를 세분류 전반의 lossless crosswalk로 확장하면 안 된다: [한국표준산업분류 제11차 개정 분류 구조·변경 내역](https://www.kostat.go.kr/boardDownload.es?bid=108&list_no=422598&seq=2).
- KOSIS에는 `경제활동별 … 지역내총생산(당해년가격)` 표가 실제로 존재한다. 다만 KOSIS 답변에 따르면 시군구 생산계정은 시도별로 작성되고, 세부 항목명·메타데이터가 표준화되지 않아 산출액·중간소비·당해년가격/명목/연쇄표현을 table별로 확인해야 한다. 이는 I1의 **존재 가능성** 근거이지 전국 공통 panel 완성 근거가 아니다: [여수시 경제활동별 당해년가격 GRDP 표 예시](https://stat.kosis.kr/nsieu/view/tree.do?hOrg=732&id=732_001_732_001_150%2AMT_OTITLE&task=branchView), [지역소득 시군구 표준화 관련 KOSIS 답변](https://kosis.kr/civilComplaint/qnaDetail.do%3Bjsessionid%3DUmfEe-kHLzUOW95Nw-mCIQwaj0myYCeRjCKEYebv.esvwas1_S11?boardIdx=24926).
- OECD는 산업별 value added가 basic prices로 보고되어 product taxes less subsidies를 제외하므로 산업별 분해가 가능하다고 설명한다. 따라서 I1 parent는 `총부가가치(기초가격)`와 activity children을 맞춰야 하며 시장가격 GRDP 또는 순생산물세를 같은 child 합계에 섞어서는 안 된다: [OECD Annual National Accounts FAQ](https://www.oecd.org/en/data/insights/data-explainers/2024/03/annual-national-accounts-frequently-asked-questions.html).
- SNA 2008은 chain-linked volume series가 일반적으로 비가산임을 명시한다. Phase291이 current-price level을 요구하는 이유와 일치하며, 로컬 실질 GRVA의 child sum을 I1 parent로 만드는 것을 배제한다: [System of National Accounts 2008, Chapter 15](https://www.elibrary.imf.org/abstract/book/9789211615227/ch015.xml).

**학술 근거와 적용 한계**

- Balk and Reich (2008)는 chained index에 기반한 volume 값의 비가산성이 구조적 문제임을 논한다. 이 연구는 current-price table의 실제 closure를 대신 검증하지는 않지만, chain-volume coarsening을 additive parent로 취급하지 말아야 한다는 독립적 근거다: [“Additivity of national accounts reconsidered,” DOI 10.3233/JEM-2008-0303](https://journals.sagepub.com/doi/abs/10.3233/JEM-2008-0303).
- Fischetti and Salazar-González (2003)는 민감 셀뿐 아니라 역산 방지를 위한 complementary suppression이 필요함을 설명한다. 따라서 `X`를 0으로 놓거나 공개 total에서 visible children을 빼 residual로 복원하는 것은 단순 결측치 대치가 아니라 비밀보호 장치를 우회할 수 있다: [“Partial cell suppression,” DOI 10.1023/A:1021927424942](https://doi.org/10.1023/A:1021927424942).

## 적용 가능한 가정

다음은 **새 공식 metadata와 key inventory로 직접 검증하는 조건부 가정**으로만 적용 가능하다.

1. 동일 provider table의 동일 지역·연도에서 parent가 `총부가가치(기초가격, 당해년가격)`이고 children이 중복 없는 공식 경제활동 전체라면, product taxes를 제외한 current-price GVA parent-child closure를 시험할 수 있다.
2. `derived_complete_parent = sum(official children)`은 다음이 모두 참일 때만 허용한다: 동일 geography/year/price basis/unit/revision/classification, child universe 100%, duplicate 0, suppression·dash·ellipsis·missing 0, other/unclassified의 포함관계 명시, official exclusions 명시, closure identity 독립 검증. 결과 label은 오직 `EXPOST_ALLOCATION_ONLY`다.
3. KSIC 2020–2024 L2 code/name identity는 현재 MMS L2 stable-subset inventory의 출발점으로 사용할 수 있다. 세분류 또는 다른 revision period에는 공식 concordance를 새로 요구한다.
4. I3 broad coarsening은 provider가 **사전에 고정한** broad aggregate parent 또는 고정 many-to-one mapping을 게시했고, 그 broad block 자체가 suppression-free인 경우에만 가능하다. 모든 분류·연도·지역에 동일 mapping을 적용해야 한다.
5. `X`, `-`, `…`, 공란, “기타/미분류”는 서로 다른 상태로 보존한다. 공식 metadata가 별도 의미를 부여하기 전에는 어느 것도 0, residual 또는 observed child로 간주하지 않는다.

## 확인되지 않은 가정

- 포항을 포함한 적어도 3개 독립 outer region-year cluster에 대해 동일 I1 표 구조와 시계열이 존재하는지 확인되지 않았다.
- I1의 official total GVA가 모든 broad activity child의 정확한 합인지, 순생산물세·귀속 항목·기타/미분류가 어디에 들어가는지 확인되지 않았다.
- 시도별 시군구 지역계정의 항목명, 산업 경계, unit, revision, release vintage가 lossless harmonization 가능한지 확인되지 않았다.
- MMS `C/T06` explicit parent가 다른 KOSIS 표·API dimension에는 존재하는지 확인되지 않았다. **현재 로컬/Phase290 audit에서 absent**라는 사실과 “공급자 전체에 영구 부재”는 다르다.
- MMS에서 apparent 29/29 key support인 region-year가 있더라도 모든 값이 공개 numeric이고 같은 parent universe를 완성하는지는 확인되지 않았다. 현재 승인된 complete block은 0이다.
- suppression-free broad aggregate가 confidentiality를 지키면서 최소 30 eligible parent blocks와 outer별 최소 5 blocks를 남기는지 확인되지 않았다.
- 사업체·종사자·lagged share·상위산업지표가 선택 route의 broad activity hierarchy와 최종 소분류 배분에 동형적으로 매핑되는지 확인되지 않았다.

## hard blocker

| blocker | I1 | I2 | I3 | 해제에 필요한 최소 증거 |
|---|---|---|---|---|
| additive current-price unit | 미획득 | MMS VA는 current monetary survey measure이나 국민계정 GVA와 다른 construct | 미획득 | provider item/unit/price-basis metadata와 동일 table의 parent-child 정의 |
| explicit parent | 미확인 | `MISSING_EXPLICIT_C_T06` | 미확인 | explicit official parent key 또는 아래 완전 child 계약 |
| complete child universe | 미확인 | `X` 존재, eligible complete block 0 | 공식 broad mapping 없음 | official universe hash, suppression 0, unknown other 0, duplicate 0 |
| KSIC/activity mapping | table별 미확인 | L2 identity만 확인 | broad mapping 없음 | official revision concordance 또는 고정 stable subset/many-to-one receipt |
| coverage | 미확인 | 포항 potential outer 2; 전국 eligible block 0 | 미확인 | outer>=3, eligible block>=30, 각 outer>=5, complete rate 100% |
| confidentiality | 미확인 | `X` 28/7,448 키 영수증 | broad aggregate 안전성 미확인 | suppression symbol contract; residual recovery 0건 |

현재 decisive blocker는 I1의 경우 **closed local panel 부재**, I2의 경우 **parent 부재 + suppression**, I3의 경우 **official coarsening contract 부재**다. 어느 route도 현 상태에서 numeric 실행으로 넘어갈 수 없다.

## 권장 route와 이유

권장 순서는 Goal의 I1→I2→I3를 유지하되 다음과 같이 좁힌다.

1. **I1 metadata acquisition/scout**: 포항 및 비교 시군구의 공식 `경제활동별 지역내총생산/총부가가치(당해년가격)` 표를 inventory한다. source/table ID, provider, release/revision date, parent item, child item, unit, price basis, KSIC/activity revision, other/unclassified, product taxes, suppression symbol을 value access 전에 registry로 고정한다.
2. **Schema-only block audit**: key만으로 region-year parent/children universe를 만들고 explicit parent 여부, duplicate, suppression token, child-set hash, crosswalk unresolved를 판정한다. 이 단계에서는 actual을 합산하지 않는다.
3. **Coverage gate**: `outer>=3`, `eligible block>=30`, outer별 `>=5`, complete universe `100%`, unresolved crosswalk `0`을 모두 만족하는지 확인한다. 하나라도 실패하면 I1을 종료한다.
4. **Sol lock 이후에만 closure audit**: 승인된 exact blocks에 한해 current-price parent와 child sum closure를 확인한다. explicit parent가 없을 때만 조건을 모두 충족한 sum에 `derived_complete_parent`를 붙이고, route 전체를 `EXPOST_ALLOCATION_ONLY`로 제한한다.
5. **I2는 대기**: 별도 official `C/T06` total table이 발견되고 suppression-free complete blocks가 30개 이상 닫히기 전에는 재개하지 않는다. MMS와 regional accounts GVA를 cross-construct로 결합하지 않는다.
6. **I3는 최후 fallback**: official broad mapping/aggregate가 이미 게시된 경우에만 검토한다. visible child pattern을 본 뒤 adaptive grouping하거나 legacy16을 broad group으로 재명명하는 것은 금지한다.

I1을 우선하는 이유는 (a) current-price national-accounts GVA가 산업별 가산의 적절한 construct이고, (b) broad activity는 fine KSIC보다 suppression 위험을 낮출 가능성이 있으며, (c) explicit total GVA가 제공될 가능성이 있기 때문이다. 이는 아직 **가능성에 대한 schema hypothesis**이며 feasibility 또는 성능 개선 주장이 아니다.

## kill criterion

다음 중 하나라도 발생하면 해당 route를 즉시 `NO-GO`로 닫고 숫자 실행을 하지 않는다.

- exact price basis가 current price가 아니거나 `UNKNOWN_UNIT`, chain-linked/constant-price/index 계열이다.
- parent와 child가 다른 construct, provider table, geography, year, revision, unit 또는 population universe다.
- explicit parent가 없고 child 한 건이라도 `X`, dash, ellipsis, missing, unknown other/unclassified다.
- 공개 parent residual로 suppressed child를 복원하거나 suppression을 0으로 대체해야만 closure가 가능하다.
- official child-set hash가 region/year별로 변하지만 lossless official crosswalk가 없다.
- 사후 observed/visible pattern 또는 legacy16을 이용해 broad group을 정의한다.
- `outer cluster<3`, `eligible parent block<30`, 어느 outer든 eligible block<5, complete rate<100%, unresolved crosswalk>0 중 하나다.
- derived parent를 parent forecast, independent actual, end-to-end accuracy 또는 5% 달성의 근거로 표현하려 한다.
- 동일 MMS physical family의 지역 확대를 independent-family transfer로 세거나, MMS survey VA와 regional-accounts GVA를 한 parent-child cube에서 혼합한다.

현재 상태에 이 기준을 적용하면 I2-Pohang은 outer 2와 parent/suppression으로 즉시 kill, I2-national은 eligible complete block 0으로 kill, I3는 official mapping 부재로 kill이다. I1은 acquisition 전이므로 `SCOUT_ONLY`, numeric gate는 닫힌다.

## 다음 agent가 반박해야 할 핵심 주장

1. **I1 우선 주장**: 시군구별 current-price broad-activity GVA가 실제로 포항+비교지역에서 동일 parent-child universe로 30개 이상 닫히는가? table별 비표준 metadata 때문에 이 가정이 깨지는지 반박해야 한다.
2. **I2 차단 주장**: 현 local audit에서 놓친 explicit `C/T06` parent dimension/table이 공식 KOSIS에 있는가? 있다면 exact table ID, item code, unit, population universe, release/revision과 child universe identity를 제시해야 한다.
3. **derived parent 제한 주장**: suppressed child가 하나라도 있는 block에서 privacy를 침해하지 않고, residual recovery 없이 complete parent를 만들 수 있는 공식 aggregate가 있는가? 단순 visible sum은 반증이 아니다.
4. **broad coarsening 주장**: I3 broad groups가 actual visibility를 보기 전에 공급자에 의해 고정됐고 모든 region/year에 동일하며 suppression-free라는 증거가 있는가?
5. **KSIC 동질성 주장**: Phase290 L2 identity가 공식 KSIC revision concordance와 일치하며, 선택 route의 실제 item hierarchy에서도 many-to-one loss가 0인가? finer-level stability를 L2에서 추론해서는 안 된다.
6. **coverage 주장**: `potential_common_outer_count`를 eligible outer로 세지 않고, exact block registry로 `outer>=3`, `block>=30`, outer별 `>=5`, universe 100%를 재현할 수 있는가?
7. **construct 주장**: MMS survey VA와 regional accounts GVA의 정의 차이가 route 선택·feature 동형성·transfer ceiling에 어떤 영향을 주는가? 두 family를 혼합하지 않고도 최종 산업 배분 construct와 연결되는가?

이 일곱 주장 중 하나라도 증거로 닫히지 않으면 최종 판정은 `CURRENT_LOCAL_NUMERIC_NO-GO`를 유지해야 한다.
