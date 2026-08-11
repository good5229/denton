# 역할

`D temporal_actual_scout` Round 0 독립 메모다. Phase289 외부 평가 actual의 성능값을 새로 계산하지 않고, 시간축 유사검증에 필요한 공식 actual의 스키마·이용 가능성·공표시점·수정 빈티지·이전 노출 여부만 감사했다. 지정 콘텍스트는 Phase289 Goal 전문, 상위 `AGENTS.md`, Phase288 권위 계약·handoff·Sol·red-team·재현성 감사와 Phase45·278·279·285 보고서다. 다른 Phase289 agent memo는 열지 않았다.

## 확인한 사실

1. 현재 로컬의 가장 강한 시간축 criterion은 국가데이터처(구 통계청) `2026년 1/4분기 실질 지역내총생산(GRDP)` 파일에서 파생된 시도·권역·전국×광역산업×분기 **수준 actual**이다. 로컬 long table은 16,560행, 23개 지역 라벨, 16개 활동 라벨, 2015Q1~2026Q1 45개 분기, `(region, activity, period)` 중복 0건이다. 23개 지역은 17개 시도에 권역·전국 집계가 추가된 구조다.
2. 해당 공식 표는 실질·연쇄가중 GRDP다. 공식 보도자료가 연쇄가중 실질계열의 산업 구성항목과 총량 간의 비가산성을 명시하므로, `산업 child의 합=시장가격 GRDP`를 성능 검사로 쓰면 안 된다. 반면 각 `region×activity×year` 안에서 직접 관측된 4개 분기의 수준·비중은 시간 shape criterion으로 쓸 수 있다.
3. 16개 활동에는 `지역내총생산(시장가격)`과 `서비스업` 상위 집계, 서비스 세부 광역 항목이 함께 있다. 중복 계산을 피하려면 주 평가 universe는 총량과 `서비스업` 집계를 제외한 14개 비중복 광역 활동으로 동결해야 한다. 광업·제조업은 통합 광역분류이며 제조업 중분류 actual은 아니다.
4. raw XLSX는 `data/raw/sido_quarterly/2026년_1분기_실질_지역내총생산(잠정).xlsx`(파일명은 macOS Unicode 분해형으로 보존), SHA-256 `5b129a6b4fad128a48cb8a0a98ad27d6278573ca908405d5908fb32b41bc29c7`이다. 파일 속성의 최종 수정시각은 2026-06-16, 공식 게시일은 2026-06-29, 로컬 파일시스템 유입시각은 2026-07-28이다. 정확한 XLSX download URL·HTTP receipt·수정 이력은 현재 manifest에 없다.
5. XLSX에 과거 2015Q1부터의 수준이 함께 있지만 이는 **2026Q1 공표 시점의 최신 스냅샷**이지 각 과거 예측원점에 보였던 historical as-of vintage가 아니다. 과거 값의 revision sequence·revision date가 복원되지 않았다.
6. `data/raw/official_quarterly_grdp/` 아래에는 2025Q1~2026Q1 다섯 개 공식 최초공표 PDF·page metadata·checksum이 별도 보존돼 있다. `partial_stats_phase22_gva_official_release_ledger.csv` 및 `...official_vintage_registry.csv`는 reference period, posted/retrieved date, file/page hash를 갖춘다. 다만 이 트랙에서 추출된 직접 criterion은 실질 전년동기 성장률·기여도이고, 최초공표 수준 패널은 아니다. 하나의 완결 연도와 다음 연도 1분기만 있어 Phase289의 `최소 3개 outer year` 조건을 단독으로 만족하지 못한다.
7. 같은 XLSX 수준 actual은 Phase211(경기), Phase232·233(경북), `nationwide/sido_long_window_quarterly_validation.md`와 전국 runner에서 17개 시도·14개 비중복 광역업종·2016~2025 구간을 이미 사후 백테스트했다. 따라서 새 Phase289 평가자가 이 패널을 처음 여는 독립 confirmatory actual이라고 부를 수 없다. 이전 보고의 성능 숫자는 이 메모에 전사하지 않았다.
8. 분기 광공업생산지수·서비스업생산지수는 시도·광역업종 시간 feature로 로컬에 있지만, 현재 registry는 `current snapshot; no archived vintage`로 판정한다. 이들은 GVA actual이 아니라 생산 activity proxy다. KEPCO 전력, BuildingHUB event, 공장정보도 현 시간·공간·업종 coverage로는 17개 시도·14개 활동·복수 outer year의 공통 feature 패널을 만들지 못한다.
9. BOK ECOS의 전국×업종×분기 GDP는 직접 시간 actual이지만 지역이 전국 하나라 포항·시도 내 지역 특이성을 검증하지 못한다. 주 criterion 대체가 아니라 국가수준 보조 analog이다.
10. 시군구×산업×분기 GVA/GRDP actual과 시군구×산업×월 actual은 확인되지 않았다. Phase22의 시군구 분기 파생 테이블은 development estimate이며 actual criterion이 아니다.

## 사용 가능한 데이터

| 역할 | source/reference | 공간·산업·시점 | 판정 |
| --- | --- | --- | --- |
| 시간 shape 수준 actual | 국가데이터처 2026Q1 실질 GRDP 최신 XLSX | 17 시도(+집계)×16 활동×2015Q1~2026Q1 | `actual`, 완전연도 2015~2025. latest/revised retrospective snapshot만 허용 |
| 공표시점이 보존된 성장 criterion | 국가데이터처 분기 GRDP 최초공표 PDF 5개 | 시도·광역업종×2025Q1~2026Q1 | `actual growth/contribution`, release/vintage PASS, 3 outer year FAIL |
| 연간 parent 보조 | 공식 연간 지역소득/연간 GRDP 또는 분기 수준의 동일-빈티지 연간합 | 시도×광역산업×연 | registry에 별도 source·revision 등록 후 사용. 분기합은 독립 parent actual이 아님 |
| 광역 생산 feature | `mining_manufacturing_production_index.csv`, `service_production_index.csv` | 시도×광역/라우팅 업종×분기 | `proxy`; final-vintage 소극적 재분석 또는 공표시점 복원 후만 후보 feature |
| 업종 선택 feature | 항만 물동량, 전력판매량, 고용·근로시간, 건축 event | 불균일한 지역·업종·월 | 공통 모형의 즉시 입력이 아니며, 사전 지정 업종의 제한 feature로만 가능 |
| 국가수준 보조 actual | BOK ECOS 전국 실질 분기 GDP | 전국×광역업종×분기 | `actual`, 시간 방법 보조 검증용. 지역축 동형성은 낮음 |

## 사용 불가능한 데이터

- 포항시 또는 시군구×KSIC 중분류×분기 GVA/매출 actual: 미확인.
- 읍면동×소분류×월 GVA/매출 actual: 없음.
- 2015~2024 각 과거 예측원점에 저장된 시도×산업×분기 **수준** vintage: 미복원.
- 3개 이상 완전 outer year를 갖는 최초공표 분기 GRDP 수준/shape 패널: 없음.
- 시도×제조업 중분류×분기 GVA actual: 공식 분기 GRDP 표의 분류 해상도를 넘어서므로 불가.
- 단순 분기지수·전력·항만·고용 계열을 GVA actual로 사용: 개념이 다르므로 불가.
- Phase22 시군구 분기 allocation cube를 criterion으로 사용: model-derived estimate이므로 금지.
- 연간합을 강제한 후 `annual aggregation error=0`을 예측 성능으로 사용: reconciliation tautology이므로 금지.

## 권장 실험

**1순위—T1-L, latest-vintage retrospective structural reanalysis(제한적).**

- parent/child: `시도×광역활동×연` 연간 부모 → 같은 세포의 4개 분기 child.
- universe: 17개 시도, 14개 비중복 광역 활동, 완전한 2015~2025. 2026은 미완전으로 제외.
- baseline: 비례형 Denton/직전연도 계절 share/최근 3개년 평균 계절 share 중 Sol이 결과 열기 전 하나를 권위 baseline으로 동결.
- candidate: 동결된 광역 생산·서비스 feature를 쓰는 `Denton + global pooled log-ratio residual + parent reconciliation + 사전 adaptive shrinkage` 하나만. current snapshot을 쓰면 `final-vintage retrospective structural fit`으로만 보고.
- split: outer year `t`, train `year<t`; inner 선택도 train 내 과거 연도만. 지역×업종×연 parent block 단위 bootstrap. 단, 전 패널 이전 노출 때문에 `confirmatory`가 아닌 `registered reanalysis`로 표시.
- criterion: 분기 WMAPE와 quarter-share MAE를 primary로 두고, 업종·지역 macro, 연도 fold win, p90, worst parent block, 신규 20% APE 초과 셀을 동시 보고. 연간 합일치는 accounting-only.
- 동형성: 연→분기는 연→월의 한 단계 상위 시간 대체이며 동일한 parent-relative share·log-ratio·reconciliation을 쓸 수 있다. 다만 시도·광역업종·실질 GRDP에서 포항·소분류·명목 GVA/매출로의 전이는 제한적이다.

**2순위—T1-V, first-release strict as-of 관찰 패널(현재 수집·대기만).**

- Phase22의 5개 first-release package를 별도 고정하고, 최초공표 growth criterion에 맞는 prediction archive만 대조한다.
- 현재는 outer-year gate를 못 넘으므로 성능 실험을 실행하지 않고, 추가 공표를 순차 아카이브하는 prospective audit 용도로만 유지한다. Phase289 완료를 위해 미래 actual을 기다리지는 않는다.

**보조/negative-control 제안.**

- BOK 전국 분기 GDP는 전국수준 temporal operator 재현 검사에만 사용한다.
- 광공업생산지수 등 월 actual을 연→월로 숨긴 후 복원하는 실험은 방법 software control은 되지만 GVA 성능 증거는 아니다.
- `t+1` feature, 계절순서 permutation, 무관산업 feature, target shuffle와 reconciliation-only gain 분리를 사전등록한다.

## 반증 가능한 가설

- **H-T-directness:** 17개 시도×14개 비중복 광역활동×완전연도의 4개 분기에 공식 실질 GRDP 수준이 모두 있다. 키 중복·결측·미완전년이 발견되면 기각.
- **H-T-shape:** 동결된 후보가 baseline 대비 quarter WMAPE를 상대 1% 이상 개선하고 outer year 과반에서 이기며, 최근 완전 outer year 개선·worst block 악화 2%p 이하·신규 20% APE 초과 셀 0·공표시점 누수 0을 동시 만족한다. 하나라도 실패하면 현행 baseline 유지.
- **H-T-not-reconciliation:** 연간 부모합 강제 전에도 candidate의 quarter-share 오차가 baseline보다 낮다. 개선이 합계 강제 후에만 발생하면 기각.
- **H-T-vintage:** 각 fold feature의 `available_from<=prediction_cutoff`과 수정 빈티지가 연결된다. current snapshot 값만 있으면 엄격 as-of 가설은 기각하고 retrospective claim으로 강등.
- **H-T-transfer:** 지역·업종 macro 지표가 비악화하고 negative control이 후보와 비슷한 개선을 내지 않는다. macro 악화 또는 placebo 유사 개선이 있으면 세부 target 전이를 기각.
- **H-T-confirmatory:** 평가 actual은 사전등록 전 성능 탐색에 쓰이지 않았다. 현 패널은 전 구간이 이전 전국 보고에 노출됐으므로 이 가설은 현재 **기각**된다.

## Hard gate

| gate | 판정 | 근거·조치 |
| --- | --- | --- |
| 공식 quarter child actual | PASS | 공식 시도×광역산업×분기 실질 GRDP 수준 존재 |
| 최소 3개 outer year | PASS for latest-vintage reanalysis | 2015~2025 완전연도. 2026 제외 |
| annual reconciliation과 shape accuracy 분리 | PASS with design constraint | `region×activity×year` 내 quarter criterion을 직접 평가; 연간합은 accounting-only |
| 공통 feature coverage | LIMITED | 생산/서비스 지수는 가능하나 나머지 업종 feature는 불균일 |
| historical as-of feature vintage | FAIL | 핵심 생산/서비스 feature가 current snapshot; archived vintage 없음 |
| historical as-of criterion level vintage | FAIL | 2015~2024 수준은 2026Q1 latest snapshot; first-release level history 없음 |
| 새 confirmatory outer actual | FAIL | 같은 2016~2025 전국 region×activity 패널이 이전 장기검증에 노출 |
| 가격·산업·공간 동형성 | LIMITED | 시간 연산자는 동형, 실질 시도 광역업종 → 명목 포항 소분류의 construct 간격 존재 |
| 업종 비중복·연쇄가산성 처리 | PASS only if preregistered | 총량·서비스 집계 제외, 14개 활동별 time-share 평가 |

**판정:** latest-vintage 구조 재분석은 hard gate를 제한적으로 통과할 수 있지만, strict real-time·confirmatory 시간축 실험은 historical vintage와 새 outer actual 부재로 통과하지 못한다. Sol이 시간축을 실행한다면 claim과 manifest에 `registered reanalysis of a prior-exposed latest-vintage upper-resolution actual panel`을 고정해야 한다.

## 누수·개념 위험

1. **수정 누수:** 2026Q1 workbook의 과거 값과 current production/service index를 2016 예측원점에 있었던 값처럼 쓰는 오류.
2. **이전 노출/연구자 과적합:** 경기·경북·전국 보고에서 같은 actual universe와 취약 업종을 이미 검토한 상태에서 새 후보를 confirmatory로 포장하는 오류.
3. **reconciliation 착각:** same-year annual parent를 강제해 0이 된 annual gap을 quarter accuracy로 해석하는 오류.
4. **연쇄가중 비가산성:** 실질 산업 구성항목을 더해 총 GRDP가 되어야 한다고 강제하거나, 구성항목 합 오차를 모형 오차로 세는 오류.
5. **중복 산업 계산:** `서비스업`과 11개 서비스 세부항목, 또는 시장가격 총량과 구성항목을 동시에 독립 cell로 세는 오류.
6. **GVA·GRDP·매출 혼동:** 시장가격 GRDP에는 순생산물세 등이 포함되며 매출과도 다르다. 업종별 실질 부가가치 time shape 근거 이상으로 해석하지 않는다.
7. **실질·명목 혼동:** 실질 GRDP로 검증한 계절 shape를 명목 GVA/매출 레벨에 즉시 전이하면 가격 효과가 빠진다.
8. **index를 additive flow로 취급:** 생산지수의 월/분기 합을 연간 실물 GVA로 간주하는 오류. 지수는 indicator shape로만 쓴다.
9. **공표일·reference date 혼동:** observation period, posted_at, revision date, retrieval date를 별도 보존하지 않고 목표 분기 값이 당시에 알려졌다고 간주하는 오류.
10. **대형 시도·산업 지배:** 전체 WMAPE만으로 선택하여 소규모 region×activity의 악화를 숨기는 오류.

## 참고한 공식자료·논문

- 국가데이터처, [2026년 1/4분기 실질 지역내총생산(GRDP)](https://mods.go.kr/board.es?act=view&bid=243&list_no=445657&mid=a10301130300), 공식 게시일·최신 보도자료·실험적통계 표시 확인.
- 통계청, [2025년 1/4분기 실질 지역내총생산(잠정) 보도자료](https://www.kostat.go.kr/boardDownload.es?bid=243&list_no=437329&seq=2), GRDP·부가가치·실질·연쇄가중법 정의와 제11차 KSIC 광역분류 확인.
- 국가데이터처, [분기 지역내총생산(GRDP) 개발 사업내역](https://mods.go.kr/board.es?act=view&bid=0062&list_no=431952&mid=a10105030300), 분기화 개발 계보 확인.
- 국가데이터처, [지역소득 통계설명](https://mods.go.kr/statDesc.es?act=view&mid=a10501010000&sttr_cd=S011001), 공식 연간 지역소득의 공표범위·작성체계 확인.
- IMF, [Quarterly National Accounts Manual 2017, Chapter 6: Benchmarking and Reconciliation](https://www.elibrary.imf.org/display/book/9781475589870/ch006.xml), 비례형 Denton의 annual benchmark consistency와 indicator movement preservation 분리, revision policy 필요성.
- IMF, [Quarterly National Accounts Manual 2017, Introduction](https://www.elibrary.imf.org/display/book/9781475589870/ch001.xml), real-time database·revision analysis 권고.
- Eurostat, [Data revision policy](https://ec.europa.eu/eurostat/data/data-revision-policy), current snapshot과 historical vintage 분리의 품질 근거.
- 로컬 원문·registry: `data/raw/sido_quarterly/`, `data/raw/official_quarterly_grdp/`, `data/processed/phase211_gyeonggi_2024_2025_grdp_extension/phase211_sido_quarterly_xlsx_long.csv`, `data/processed/partial_stats_phase22_gva_official_release_ledger.csv`, `data/processed/partial_stats_phase22_gva_official_vintage_registry.csv`.
- 이전 노출 감사: `reports/partial_statistics_estimation_phase211_gyeonggi_2024_2025_grdp_extension.md`, `reports/partial_statistics_estimation_phase232_gyeongbuk_quarterly_grdp_aggregation_validation.md`, `reports/partial_statistics_estimation_phase233_gyeongbuk_operating_quarter_cumulative_validation.md`, `nationwide/nationwide_quarterly_grdp_validation_report.md`, `nationwide/sido_long_window_quarterly_validation.md`.

## GO / LIMITED / NO-GO

**LIMITED**

- **GO는 아님:** 공식 수준 actual은 충분하지만 전 평가 universe가 이전 보고에 노출됐고, 2015~2024 as-of 수준·feature vintage가 없어 엄격한 real-time confirmatory 실험은 불가하다.
- **제한적 진행 가능:** Sol이 승인하고 사전등록에 이전 노출·latest-vintage·실질/광역분류 제약을 고정하면 T1-L을 `upper-resolution latest-vintage registered reanalysis`로 한 번 실행할 수 있다.
- **최대 허용 주장:** 상위 시도×광역업종 실질 GRDP의 최신 수정본에서 동결 시간연산자가 baseline을 개선했는지의 제한적 재분석.
- **금지 주장:** historical real-time 운영성능, 포항 월간 정확도, 소분류×월 GVA/매출 개선, 독립 confirmatory PASS.
- T1-L이 Phase289 성능 gate를 하나라도 넘지 못하면 비례형 Denton/현행 indicator temporal baseline을 유지하고 추가 tuning을 중단한다.
