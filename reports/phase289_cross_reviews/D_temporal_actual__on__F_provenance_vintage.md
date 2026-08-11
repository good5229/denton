# 검토 대상

`D temporal_actual_scout`가 `reports/phase289_agent_memos/F_provenance_vintage.md`를 시간축 actual 관점에서 교차검토한다. 검토 범위는 국가데이터처 시도×광역활동×분기 실질 GRDP의 criterion 직접성, release calendar, revision lineage, latest-revised/strict-as-of 분리, 이전 노출과 시간 feature 사용가능성이다. 외부 actual 성능을 새로 계산하거나 숫자를 재공개하지 않았다.

## 동의하는 점

1. F가 `reference_period`, first release, revision, retrieval, available-from을 별개의 시각으로 분리한 것은 올바르다. 파일 mtime·birthtime, KOSIS `LST_CHN_DE`, 로컬 수집일을 최초공표일로 대체하면 안 된다.
2. 2026Q1 XLSX를 `latest_release_current_revised_history`, 2025Q1~2026Q1 PDF를 true first-release archive로 분리하되 두 자료의 변수가 다르다고 지적한 것에 동의한다. PDF의 실질 성장률·기여도는 XLSX 실질 수준액의 first-release vintage가 아니다.
3. official actual이라도 최신 수정본의 과거 행을 해당 예측원점의 입력으로 사용할 수 없다는 F의 판정이 맞다. criterion-only 회고 평가와 origin-time feature 자격은 다른 gate다.
4. Phase20 개발 quarterly benchmark를 official actual로 승격하지 않고, Phase22 시군구 quarterly allocation도 criterion에서 제외해야 한다.
5. `RETROSPECTIVE_LATEST_REVISED_OPERATOR_VALIDATION`과 `STRICT_HISTORICAL_AS_OF_VALIDATION`을 분리하는 제안에 동의한다. 현 자료로는 전자만 제한적으로 실행 가능하고, 후자는 기본적으로 BLOCKED다.
6. raw XLSX–sheet/extraction–derived CSV–runner–manifest를 하나의 hash lineage로 잠그고 price basis·unit·provisional status를 보존해야 한다.
7. same-release 전국/target-containing aggregate, target-derived weight, current-revised lag를 feature로 쓰는 것을 누수 위험으로 본 것에 동의한다.

## 반박 또는 누락

1. **prior exposure 범위가 더 넓다.** F는 Phase209·211·232를 주로 언급했지만, `nationwide/sido_long_window_quarterly_validation.md`와 전국 분기 GRDP runner·report가 17개 시도·14개 비중복 광역활동·2016~2025를 이미 평가했다. Phase233도 경북 운영시점별 결과를 노출했다. 따라서 `Phase209·211·232 노출 block을 제외한 나머지`를 pristine outer로 잠그는 H-F4는 시간 XLSX에서 실행 가능하지 않다. 워크북 전체가 `prior_dataset_exposure=true`이며 새 지역·업종·연도 첫 노출을 주장할 수 없다.
2. **`outer criterion은 hash-lock 후에만 연다`는 이미 노출된 패널에 문자 그대로 적용할 수 없다.** Phase289 implementation owner의 행값 재열람은 lock 후로 미룰 수 있지만, dataset first-touch와 이전 보고서의 outcome exposure는 되돌릴 수 없다. Manifest는 `criterion_first_touched_after_lock=false`, `phase289_value_access_after_lock=true`, `prior_outcome_reports_exist=true`를 별도 보존해야 한다. 전자를 PASS로 바꾸면 안 된다.
3. **2025Q1 이후 revision sensitivity도 동일 변수 쌍이 있을 때만 가능하다.** F의 변수 불일치 경고는 맞지만, `2025Q1 이후에만 revision sensitivity`라는 표현은 그 기간이면 자동으로 가능하다는 인상을 준다. PDF 성장률은 후속 공표본의 같은 성장률 변수와만, XLSX 수준액은 과거 공표 XLSX의 같은 수준액·price basis·classification·seasonal treatment와만 pair해야 한다. 현재 수준 revision triangle은 없다.
4. **same-quarter 전국 aggregate는 target-region contribution 제거만으로 pre-release feature가 되지 않는다.** leave-target-region-out aggregate도 다른 시도의 official GRDP actual이 같은 공표일에 출현하면 예측 cutoff 전에 알 수 없다. 이는 유용한 leakage negative control은 될 수 있어도 strict pre-release candidate feature로는 금지해야 한다. 공표일이 더 빠른 별도 공식 지표만 사용 가능하다.
5. **release calendar 만으로 historical feature value를 복원할 수 없다.** `documented_or_proxy_lag`, 평균 공표시차, 현재 도달 스냅샷은 row-level `available_from` 증거가 아니다. 각 fold에서 실제 당시 값이 아카이브되지 않았다면 평가는 latest-vintage structural track으로 남아야 한다.
6. **시간축은 연쇄가중 비가산성과 중복 산업 행을 provenance 계약에 추가해야 한다.** XLSX의 `지역내총생산(시장가격)`, `서비스업`, 서비스 세부항목을 함께 독립 셀로 세면 중복이다. 주 평가는 17개 시도×14개 비중복 활동으로 고정하고, 산업 합계를 시장가격 GRDP와 일치시키지 말아야 한다. 각 `region×activity×year`의 quarter shape를 직접 평가하고 annual sum은 accounting-only로 분리해야 한다.
7. **실시간 예측과 사후 연간-parent 분배를 분리해야 한다.** target year의 official annual parent를 사용하면 이는 연간 actual 공표 후의 allocation counterfactual이지 그 해의 pre-release nowcast가 아니다. Parent release date와 실험 track을 분리하지 않으면 시간 연산자 성능과 parent forecast 성능이 섞인다.

## 필요한 추가 증거

1. **XLSX 공식 유입 영수:** exact official page/download URL, HTTP retrieval timestamp, content length/type, raw SHA, 공식 게시일, workbook internal modified time을 별도 field로 보존한다. 현재 filesystem 유입시각만으로는 부족하다.
2. **공식 revision policy·methodology:** 신규 분기 공표 때 과거 분기를 얼마나 재추계하는지, 연간 지역소득·기준년·제11차 KSIC·연쇄가중 개편이 분기 계열에 어떻게 반영되는지의 공식 문서가 필요하다. 없으면 `revision_policy=UNKNOWN`으로 남긴다.
3. **동일-변수 revision pair:** 이전 공식 XLSX가 존재하는지 단 한 번만 확인하고, 존재하면 같은 region·activity·period·unit·price basis로 키를 맞춘다. 없으면 수준 revision sensitivity를 `NOT_ESTIMABLE_NO_PAIRED_LEVEL_VINTAGE`로 닫는다.
4. **feature observation-level release ledger:** 광공업생산지수, 서비스업생산지수 및 Sol이 고른 제한 feature의 reference period, 최초공표일, 당시 값 SHA, revision date, fold cutoff 통과 여부가 필요하다. 값 archive가 없으면 `strict_eligible=false`다.
5. **완전한 prior-exposure matrix:** Phase209·211·232·233에 더해 전국 분기 GRDP 보고, 장기 2016~2025 보고, 관련 runner/output을 source×region×activity×period 수준으로 표시한다. 시간 XLSX는 전 실험 universe에 `prior_dataset_exposure=true`를 기본값으로 부여한다.
6. **annual parent release contract:** actual parent 사용 시 source, price basis, reference year, release date, revision date와 `post-annual-allocation-counterfactual` 상태를 적는다. 연간 parent를 분기 actual의 합으로 만들면 `derived_from_criterion_not_independent_parent`를 명시한다.
7. **raw-to-derived semantic receipt:** sheet=`실질금액`, unit, period parser, region normalization, 16개 activity inventory, 14개 주 평가 선정·제외 규칙, 2026 미완전년 제외를 hash-lock 전에 문서화한다.

## 반증 시험

1. **level-vintage 재현 시험:** 둘 이상의 공식 XLSX vintage가 있으면 공통 키의 수준 값과 SHA를 비교해 revision 발생·크기를 기록한다. 단일 스냅샷뿐이면 strict level-vintage gate는 그대로 FAIL이다.
2. **growth-to-growth revision 시험:** 각 first-release PDF의 특정 reference-quarter 성장률을 이후 공식 PDF가 재게시한 같은 변수와 비교한다. 변수·price basis·classification이 다르면 pair에서 제외한다. 이 시험은 XLSX 수준 revision을 증명하지 않는다.
3. **fold availability fail-closed 시험:** 모든 feature row에 `available_from<=prediction_cutoff`를 적용하고, 미상·proxy lag·current snapshot row를 strict track에서 제거한다. 유효 feature가 사라지면 후보를 대체하지 말고 strict track을 BLOCKED로 종료한다.
4. **same-release aggregate 누수 시험:** target 시도를 포함한 전국 actual, leave-target-out 전국 actual, publication-lagged 독립 indicator를 별도 negative control로 둔다. 첫 두 계열은 동일공표이면 성능과 관계없이 production 후보에서 제외한다.
5. **reconciliation-only 분리 시험:** annual parent 강제 전·후 quarter-share error를 별도 계산하고, annual sum 일치를 accuracy gain에서 제외한다. 개선이 reconciliation 후에만 생기면 후보를 기각한다.
6. **연쇄가중·중복 행 시험:** 14개 비중복 activity만 주 지표에 쓰고, `서비스업`·시장가격 총량은 보조 margin으로만 둔다. 실질 산업합과 시장가격 총량의 불일치를 부정확성으로 판정하면 verifier 실패다.
7. **prior-exposure 반증 시험:** 관련 보고·runner의 시간 actual 키 범위를 스캔한다. 남은 시도·activity·완전연도 block이 없으면 H-F4를 `NOT_EXECUTABLE_ALL_BLOCKS_PRIOR_EXPOSED`로 닫고 pristine confirmatory 표현을 금지한다.

## gate 변경 제안

| 현 F 항목 | 변경 제안 | 이유 |
| --- | --- | --- |
| outer criterion은 lock 후에만 열림 | `phase289_value_access_after_lock=true` 및 `criterion_first_touched_after_lock=false` 동시 기록 | 기존 outcome exposure는 되돌릴 수 없음 |
| 남은 조합을 outer로 사용 가능 | 시간 XLSX 전체를 `prior_dataset_exposure=true`; `pristine_confirmatory=false` | 전국 장기검증이 전 universe를 노출 |
| 2025Q1 이후 revision sensitivity | `same_variable_paired_vintage=true`인 계열에만 허용 | PDF growth과 XLSX level 혼합 차단 |
| leave-target-region-out aggregate 반증 | negative control로만 허용; same-release이면 candidate 금지 | 다른 지역 값도 cutoff 후 공표 |
| strict historical as-of source gate | 시간축은 현재 `NO-GO/BLOCKED` 고정 | first-release level·feature value archive 부재 |
| latest-revised retrospective source gate | `LIMITED: registered reanalysis after prior exposure` | direct official child actual은 있으나 confirmatory·realtime 주장 불가 |
| 추가 evidence loop | 1회, 메타데이터 7항만; 동일-변수 archive 미발견 시 즉시 종료 | 없는 과거 actual/vintage를 무한 검색하지 않음 |
| annual/industry reconciliation | time-share primary와 accounting-only 분리, 14개 비중복 activity 고정 | 연쇄가중 비가산성·중복 집계 차단 |

Sol에는 F의 `COLLECT_ONE_ADDITIONAL_EVIDENCE_BATCH`를 그대로 무제한 승인하지 말고, 위 `필요한 추가 증거` 7항으로 범위를 고정하도록 권고한다. 증거 batch의 목적은 strict route를 지정한 결론으로 승격하는 것이 아니라, `UNKNOWN/FAIL`을 재현 가능하게 확정하고 latest-revised route의 claim을 제한하는 것이다.

## 결론

F의 최종 `LIMITED` 판정과 latest-revised/strict-as-of 이중 트랙은 유지할 수 있다. 다만 시간축에 대해서는 다음 수정이 필수다.

- 전국 장기검증까지 prior exposure matrix에 포함하여 전 XLSX universe를 이미 노출된 panel로 표시한다.
- `criterion opened after lock`을 지금 만들 수 있는 사실로 가장하지 않고, Phase289 값 재열람 시점과 역사적 first-touch를 분리한다.
- PDF growth↔XLSX level을 revision pair로 쓰지 않고, 동일 변수·단위·가격·분류의 복수 vintage가 없으면 level revision sensitivity를 NOT ESTIMABLE로 닫는다.
- same-release aggregate는 target contribution 제거 여부와 관계없이 strict feature에서 제외한다.
- strict real-time temporal validation은 현재 NO-GO, latest-revised upper-resolution registered reanalysis만 LIMITED다.

이 수정을 반영해도 허용 주장은 `이전에 노출된 최신 수정본 상위 패널에서 동결 시간 연산자를 재분석했다`까지다. pristine confirmatory 성능, historical as-of 성능, 포항 월간 GVA/매출 정확도로의 확장은 그대로 금지한다.
