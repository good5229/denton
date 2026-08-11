# 역할

Phase289 `data_provenance_vintage_guard`의 독립 Round 0 검토다. 현재 브랜치는 `codex/pohang-phase289-upper-actual-analog-validation`, 기준 HEAD는 `89e42f376c400ae3fe586978beef1f0f71d8411f`이다. Goal 원문, `/Users/bellhundred/git-repo/AGENTS.md`, Phase289 이전 권위 보고서와 로컬 source manifest만 읽었다. 다른 Phase289 agent memo는 열지 않았다. 이번 검토에서는 outer actual의 값이나 신규 성능 수치를 계산·노출하지 않았다.

## 확인한 사실

1. 상위 actual 후보는 존재하지만, `공식 통계`라는 사실만으로 `historical as-of vintage`가 확보되는 것은 아니다. Phase289에는 최소한 `reference_period`, `first_release_date`, `revision_date`, `retrieved_at`, `available_from`, `vintage_type`을 서로 다른 필드로 보존해야 한다.
2. 전국 시군구×광역업종×연간 GVA 후보 `data/raw/expanded_sigungu_grva_real.json`은 16개 지방통계표를 2026년 7월에 한 번 수집한 current API response bundle이다. 과거 연도의 당시 공표본 또는 수정 전 값 archive가 아니다. 수집 규격은 `data/processed/expanded_sigungu_grva_specs.csv`에 있으나, 최초 공표일과 개별 revision lineage는 없다.
3. 포항 제조업 중분류 actual의 원천 KOSIS `101/DT_1FS1101`은 raw JSON chunk가 보존돼 있지만 response header와 원 request manifest가 없다. Phase7은 2021~2024를 `development_contaminated`, Phase9는 `R2_official_api_body_header_missing` 및 `N_release_evidence_blocked`로 이미 판정했다. 응답의 `LST_CHN_DE`는 관측·표의 마지막 변경일 증거일 뿐 최초 공표일이 아니다.
4. 시도×광역활동×분기 actual 후보는 통계청 실험적통계의 단일 최신 XLSX다. `data/raw/sido_quarterly/2026년_1분기_실질_지역내총생산(잠정).xlsx`는 2026Q1 공표 시점에 과거 전 기간을 함께 담은 current revised snapshot이다. 파일명·원문에는 `잠정`이 표시돼 있지만, 과거 각 분기의 최초값과 해당 XLSX 값 사이 revision chain은 저장돼 있지 않다.
5. 2025Q1~2026Q1 공식 PDF는 reference period별 `first_release` 디렉터리, 게시일, retrieval time, PDF SHA가 보존돼 있다. 그러나 선행 Phase209 감사대로 PDF의 이용 가능한 지표와 XLSX의 분기 수준액은 동일한 criterion table이 아니다. PDF archive를 XLSX 수준값의 최초 공표 vintage로 간주하면 안 된다.
6. Phase20의 `partial_stats_phase20_gva_quarterly_grdp_release_ledger.csv`는 공식 시도 GRDP가 아니라 개발 proxy에 대한 ledger다. `latest_local_project_benchmark`, `development_proxy_not_official_direct_grdp`, `official_province_grdp_release=N`이므로 Phase289 official actual registry로 승격할 수 없다.
7. 포항 2023 사업체조사와 2024 사업체조사 ZIP은 원문 파일과 SHA가 보존돼 있다. 다만 다운로드 timestamp만 있고 게시일·수정일·교체 이력 sidecar는 없다. 2023 EMD actual은 Phase42/43/278/285에, 2024 일반구 매출 actual은 Phase42/43/279/285에 이미 노출됐다.
8. Phase19/20/209/211/232/269는 신규 confirmatory evidence가 아니라 prior exposure다. 구체적으로 Phase19는 전국 시군구 연간 GVA의 2020~2023 actual을 모델 평가에, Phase209·211은 시도 분기 XLSX actual을, Phase232는 경북 분기 actual을, Phase269는 포항 제조업 2020~2024 actual을 이미 열었다. Phase20의 direct official quarterly actual 부재 기록 자체도 prior discovery다.
9. 저장소에 존재하는 단일 최신 파일의 과거 reference period는 예측시점 가용성을 증명하지 않는다. `retrieved_at > target period`인 current snapshot은 criterion으로는 회고 평가에 쓸 수 있어도, 그 안의 lag·feature 값을 과거 fold 입력으로 쓸 때는 별도 historical archive가 필요하다.
10. Fine target인 읍면동×소분류×월 GVA/매출 actual은 여전히 없다. 상위 actual의 출처 품질이 좋아져도 fine-resolution accuracy claim으로 전환되지 않는다.

## 사용 가능한 데이터

다음 inventory는 값을 열지 않고 path·manifest·SHA와 prior-exposure 상태만 감사한 결과다. Unicode XLSX 경로는 저장소의 실제 NFC/NFD 표현을 그대로 inventory builder가 읽어야 한다.

| source family | 역할 | reference period | local path | SHA-256 / manifest | vintage 판정 | prior exposure |
| --- | --- | --- | --- | --- | --- | --- |
| KOSIS 지방통계표 16개 시군구 GVA | 공간축 official child actual | 2019~2023, 표별 가용연도 상이 | `data/raw/expanded_sigungu_grva_real.json` | `9e1bbfd7c2329135aa14083074ac49ba680f65f77b3aab9fbc5db8a05475060a` | `current_api_snapshot_no_historical_release_archive` | Phase12·19 및 후속 전국 GVA 실험에 노출 |
| 시군구 GVA 수집 규격 | 원천표·item·기간 inventory | 위와 같음 | `data/processed/expanded_sigungu_grva_specs.csv` | `21f302ff6f929201a6b05a53f129a75f549e9889c55398c26fb8f06d951f893b` | release/revision 필드 없음 | 수집 설계 노출 |
| KOSIS 광업·제조업조사 | 산업축 official annual actual 및 사업체·종사자 feature | 2020~2024 | `data/processed/expanded_manufacturing_sigungu_ksic.csv` | `f19c4920d0b2b17f62e7e432a59aee24781bc506320b3965f1f863c6f2840d41` | `current_local_processed`; 최초공표 증거 차단 | Phase7·9·269 및 다수 제조업 실험에 노출 |
| KOSIS 광업·제조업조사 raw chunks | 위 processed 파일의 원문 body | 2020~2024 | `data/raw/expanded_manufacturing_sigungu_by_code/{KSIC}_{T01|T02|T06}.json` | per-file SHA inventory는 Phase9 보고서에 존재; directory 단일 SHA는 없음 | response body 보존, header/request/release archive 없음 | Phase9에서 raw body와 수정일을 감사 |
| 통계청 실험적 시도 분기 GRDP XLSX | 시간축·산업×시간 official upper actual | 2015Q1~2026Q1 수록 | `data/raw/sido_quarterly/2026년_1분기_실질_지역내총생산(잠정).xlsx` | `5b129a6b4fad128a48cb8a0a98ad27d6278573ca908405d5908fb32b41bc29c7` | `latest_release_current_revised_history`; first-release level vintages 없음 | Phase209·211·232에서 actual 열람·평가 |
| 시도 분기 GRDP 정규화본 | 위 XLSX derived copy | 2015Q1~2026Q1 | `data/processed/phase211_gyeonggi_2024_2025_grdp_extension/phase211_sido_quarterly_xlsx_long.csv` | `2c1bc950186ba8451cf2cd460d0f9865784ed536e5a49315e80484fbde822a0e` | raw SHA·변환 코드와 함께만 사용 | Phase211·232 노출 |
| MODS 분기 GRDP PDF first-release archive | 게시일·성장률·방법론 증거 | 2025Q1~2026Q1 | `data/raw/official_quarterly_grdp/{period}_first_release/` | 각 `attachment_metadata.json`·`checksum.sha256`; PDF SHA 5개 보존 | true first-release PDF archive, 단 XLSX level-vintage 대체 불가 | Phase209 이후 노출 |
| 포항 사업체조사 2023 ZIP | EMD×중분류 사업체·종사자 actual | 2023 | `data/raw/phase42_pohang/pohang_business_survey_2023.zip` | `af893092877bd87247492eb13f3803f5453f5a2eb8ad0517f0d33652c30e3129` | downloaded current file; official 게시·revision sidecar 없음 | Phase42·43·278·285 노출 |
| 포항 사업체조사 2024 ZIP | 일반구×중분류 사업체·종사자·매출 actual | 2024 | `data/raw/phase42_pohang/pohang_business_survey_2024.zip` | `5d95e158863e2b15648efe29c019ebf24b0a483623d158c5345215b3bf62c5a5` | downloaded current file; official 게시·revision sidecar 없음 | Phase42·43·279·285 discovery 노출 |
| Phase20 high-frequency indicator registry | temporal feature 후보 inventory | source별 상이 | `data/processed/partial_stats_phase20_gva_quarterly_indicator_registry.csv` | `bccfa34550dbd0cc944a5115a394cf90b96c33f419fd55ba13c25350739aed6f` | 전부 `latest_local_snapshot`; release date는 `documented_or_proxy_lag` | Phase20 후보선택에 노출 |

공식 first-release PDF 5개의 보존 메타는 다음과 같다. 이는 raw level actual inventory가 아니라 공표일 provenance 영수증이다.

| reference | posted_at | retrieved_at | PDF SHA-256 |
| --- | --- | --- | --- |
| 2025Q1 | 2025-06-26 | 2026-07-19T00:56:10+09:00 | `1313b9fc447299612095c6bc5a427ed5b9a9fb8e78536253455ebf689295af53` |
| 2025Q2 | 2025-09-26 | 2026-07-19T00:56:10+09:00 | `497b4177999c9987ac440387d9e0bae97de665349bc74e2bb715886502110b33` |
| 2025Q3 | 2025-12-26 | 2026-07-19T00:56:10+09:00 | `4e71db371fedae96ef5594b5e3fbb095e458d1295741db9c3b1e1f84f10ed2ea` |
| 2025Q4 | 2026-03-30 | 2026-07-19T00:56:10+09:00 | `342016934fcddb89de4ba3ecc6ec2f593b42d91df85fcc5ab197bf631db39511` |
| 2026Q1 | 2026-06-29 | 2026-07-19T00:56:10+09:00 | `3960566f831f28d8fcb9371da9c3dde0e2b52617f08b787e07825499d8b1cfd1` |

## 사용 불가능한 데이터

- 2015~2024 시도 분기 GRDP **수준값**의 reference-quarter별 최초공표 파일과 revision chain은 없다.
- `DT_1FS1101`의 연도별 최초 공개일, 당시 response header, 당시 값, 정정 전후 값은 없다. `LST_CHN_DE`를 first release date로 사용할 수 없다.
- 16개 지방 시군구 GVA 표의 통일된 release calendar와 역사적 as-of response archive는 없다. 현재 API 결과를 과거 fold 당시 값으로 소급해 사용할 수 없다.
- 포항 사업체조사 2023·2024 ZIP의 공식 게시일, 교체 이력, 이전 revision 파일은 로컬 manifest에 없다.
- Phase20 indicator 4종은 exact release date와 revision policy가 없고 모두 최신 local snapshot이다. 이 상태로는 엄격한 `available_at_prediction_time`을 통과하지 못한다.
- Phase19/209/211/232/269에서 한 번도 열리지 않은 pristine holdout이라고 주장할 수 있는 동일 패널은 없다. 같은 파일의 다른 행을 새 outer fold로 잠글 수는 있으나 `prior_dataset_exposure=true`를 유지해야 한다.
- 2024 포항 일반구 매출은 discovery와 모델 비교에 반복 사용됐으므로 새 confirmatory target으로 재사용할 수 없다.
- Phase20의 개발 quarterly GVA benchmark는 official actual이 아니며 Phase289 criterion으로 사용할 수 없다.
- 읍면동×소분류×월 GVA/매출 actual, 또는 이를 합법적으로 대체하는 정답패널은 없다.

## 권장 실험

1. 모델 실행 전에 `phase289_upper_actual_registry.csv`를 먼저 만들고 모든 source row에 Goal의 25개 필드를 채운다. 여기에 별도 실행 manifest에서 `retrieved_at`, `available_from`, `vintage_type`, `prior_exposure_phase`, `criterion_opened_after_lock`을 추가한다.
2. 평가 트랙을 둘로 분리한다.
   - `RETROSPECTIVE_LATEST_REVISED_OPERATOR_VALIDATION`: 현재 수정치 기준으로 allocation operator만 평가한다. 실시간 과거예측 또는 vintage-robust 성능이라고 부르지 않는다.
   - `STRICT_HISTORICAL_AS_OF_VALIDATION`: 최초공표 또는 당시 archive가 있고 feature `available_from <= cutoff`가 증명되는 fold만 포함한다. 현재 자료로는 대부분 BLOCKED다.
3. 공간축은 전국 시군구 연간 GVA를 criterion-only로 봉인하고, parent·lag actual과 모든 feature는 fold `t`보다 앞선 reference period만 사용한다. 최초공표일이 없는 경우 결과는 latest-revised retrospective track에만 귀속한다.
4. 산업축은 `DT_1FS1101`의 same-year 종사자·사업체와 same-year GVA가 같은 공식 release family에서 함께 공개될 수 있음을 감안한다. 예측형 평가는 `t-1` 이하 feature만 허용한다. same-year feature를 쓰는 실험은 `post-release refinement`로 별도 명명하고, 이미 공개된 GVA를 맞히는 예측성과로 해석하지 않는다.
5. 시간축은 official XLSX child actual을 criterion-only로 봉인한다. XLSX의 전국/타지역 same-quarter 값이나 target region을 포함한 전국 aggregate를 feature로 사용할 경우 동일 release·aggregation leakage를 검사한다. target region contribution을 제거할 수 없거나 feature가 criterion과 동시 공표면 금지한다.
6. Phase209·211·232에 보고된 지역·기간·활동 조합은 discovery set으로 고정한다. 남은 조합을 outer로 쓰더라도 동일 workbook exposure를 manifest에 적고, Sol은 이를 confirmatory first-touch가 아닌 `registered validation after prior dataset exposure`로 평가해야 한다.
7. raw와 derived를 함께 잠근다. raw file SHA, 변환 script SHA/commit, derived SHA, row/key schema, extraction sheet, unit, price basis, provisional status를 하나의 lineage record로 연결한다.
8. 최초공표와 최신수정치를 둘 다 확보한 2025Q1 이후에만 revision sensitivity를 계산한다. 변수 정의가 다른 PDF growth series와 XLSX level series를 억지로 짝짓지 않는다.
9. actual 봉인 전에 implementation owner가 읽을 수 있는 path allowlist와 hash를 preregistration manifest에 기록한다. Sol route lock 전에는 derived actual 값·행별 metric을 읽지 않는다.
10. 5% 목표는 official upper actual의 사전등록 metric에만 적용한다. 현재 빈티지 한계로 strict-as-of 5%를 달성했다고 주장할 수 없고 fine target 5%로 전이할 수도 없다.

## 반증 가능한 가설

- H-F1: latest-revised actual로 통과한 후보도 strict historical as-of archive로 재평가하면 성능 우위가 유지되지 않는다. 최초공표본이 확보되면 동일 동결 설정의 fold별 winner와 downside gate를 비교해 반증한다.
- H-F2: same-quarter national/upper aggregate feature의 우위는 target region의 기여분 또는 동시공표 정보를 제거하면 사라진다. leave-target-region-out aggregate와 publication-lagged feature를 negative control로 비교한다.
- H-F3: KOSIS `LST_CHN_DE`를 release date로 오인한 fold는 실제 공표일 archive를 적용하면 하나 이상 availability violation이 발생한다. 공식 release evidence를 수집해 row-level cutoff audit으로 검증한다.
- H-F4: Phase209·211·232·269 prior-exposure block을 discovery로 제외해도 candidate의 상대적 우위가 유지된다. 제외 전후 결과가 달라지면 연구자 과적합 또는 dataset exposure 의존으로 판정한다.
- H-F5: current revised lag actual 대신 당시 공개 vintage를 사용하면 feature 값과 선택 정책이 달라진다. paired-vintage archive가 생기면 prediction hash와 selected hyperparameter hash를 비교한다.

## Hard gate

아래 중 하나라도 충족하지 못하면 해당 source는 `STRICT_HISTORICAL_AS_OF_VALIDATION`에 사용할 수 없다.

1. official page/table ID, reference period, target definition, 단위, price basis, provisional/final 상태가 명시돼 있다.
2. raw exact path와 SHA-256, retrieval timestamp, 변환 코드·derived SHA가 연결돼 있다.
3. first release date와 revision date가 구분돼 있다. 모르면 `UNKNOWN`으로 보존하며 추정하지 않는다.
4. fold별 모든 feature에 `available_from <= prediction_cutoff`가 증명된다.
5. current snapshot을 historical as-of로 승격하지 않는다.
6. same-release criterion, target-containing aggregate, target-derived weight가 feature에 들어가지 않는다.
7. outer criterion은 preregistration hash-lock 후에만 열린다.
8. Phase19/20/209/211/232/269 및 Phase42/43/278/279/285 exposure가 source·region·industry·period 수준으로 기록된다.
9. first-release와 revised actual을 구분할 수 없으면 revised-only 결과로 제한한다.
10. official actual과 development proxy를 동일 registry row 또는 metric에 혼합하지 않는다.

현재 판정은 다음과 같다.

| source family | official actual | raw/hash | historical as-of | strict fold availability | Round 0 gate |
| --- | --- | --- | --- | --- | --- |
| 전국 시군구 연간 GVA | PASS | PASS | FAIL | FAIL | LIMITED: latest-revised retrospective only |
| 시도 분기 GRDP XLSX | PASS | PASS | FAIL for historical level vintages | FAIL until feature release audit | LIMITED: latest-revised retrospective only |
| 포항 제조업 중분류 annual | PASS | CONDITIONAL, processed+raw chunks | FAIL | FAIL | LIMITED: prior-exposed retrospective only |
| 포항 2023 EMD 사업체·종사자 | PASS for stated variables | PASS | FAIL | not a multi-year fold | NO-GO as new confirmatory panel |
| 포항 2024 일반구 매출 | PASS for stated variable | PASS | FAIL | single year, discovery exposed | NO-GO as new confirmatory panel |
| Phase20 quarterly benchmark | FAIL, proxy | PASS | FAIL | FAIL | NO-GO as criterion |

## 누수·개념 위험

- **수정치 누수:** 2026 snapshot의 과거 값을 2020~2024 fold 입력으로 사용하면 당시 알 수 없던 revision을 소급 사용한다.
- **동시공표 누수:** 제조업 same-year 종사자·사업체와 GVA, 시도 분기 XLSX의 national/region values가 같은 release에서 공개되면 criterion 공개 전 예측 feature가 아니다.
- **부분합 누수:** 전국 aggregate가 target 시도를 포함하거나 시도 parent가 target child 합으로 구성되면 candidate는 target을 간접 포함한다.
- **prior-exposure 누수:** Phase19/209/211/232/269와 Phase278/279의 실제값·성과를 본 뒤 region/year/feature를 선택하면 새 confirmatory route가 아니다.
- **발표일 대체 오류:** 파일 birth/mtime, retrieval date, `LST_CHN_DE`, 보고서 작성일을 official first release date로 대체할 수 없다.
- **first-release 변수 불일치:** PDF의 성장률 표와 XLSX의 수준값은 서로 다른 변수다. 하나의 first-release/revised pair로 계산하면 안 된다.
- **개념 혼합:** GVA 기초가격·GRDP 시장가격·매출·사업체·종사자는 서로 다른 estimand다. provenance가 같아도 target equivalence가 생기지 않는다.
- **경계·분류 수정:** 지방통계표의 current region names와 `KSIC10_assumed_current_table`은 역사 행정구역·KSIC revision을 자동 복원하지 않는다.
- **derived-only 위험:** `phase211_sido_quarterly_xlsx_long.csv`나 `expanded_manufacturing_sigungu_ksic.csv`만 잠그면 raw sheet/item 선택 변경을 탐지하지 못한다.
- **회계조건 오인:** annual sum 또는 parent reconciliation이 맞는 것은 actual child shape accuracy와 무관하다.

## 참고한 공식자료·논문

- KOSIS OpenAPI `statisticsParameterData.do`; 지방통계표 16개 ID와 `101/DT_1FS1101`은 `scripts/collect_expanded_kosis.py` 및 `expanded_sigungu_grva_specs.csv`로 확인했다.
- 통계청 실험적통계 분기 GRDP 공식 게시물은 local `attachment_metadata.json`의 MODS URL, 게시일, 원문 SHA를 사용했다. 2025Q1~2026Q1 first-release PDF archive만 확인했으며, 이를 과거 XLSX level vintage로 확대 해석하지 않았다.
- 포항시 사업체조사 공식 다운로드 URL은 `scripts/collect_phase42_pohang_sources.py`의 `BUSINESS_SURVEY_URLS`와 `partial_stats_phase42_pohang_source_manifest.csv`를 대조했다.
- 내부 권위·계보: `reports/pohang_phase288_final_handoff.md`, `reports/pohang_phase288_no_actual_claim_contract.md`, `reports/pohang_phase288_estimand_proxy_contract.md`, `reports/reproducibility_git_audit_288.md`, `reports/partial_statistics_estimation_phase19_gva.md`, `reports/partial_statistics_estimation_phase20_gva.md`, `reports/partial_statistics_estimation_phase209_gyeonggi_sigungu_gva_expansion.md`, `reports/partial_statistics_estimation_phase211_gyeonggi_2024_2025_grdp_extension.md`, `reports/partial_statistics_estimation_phase232_gyeongbuk_quarterly_grdp_aggregation_validation.md`, `reports/partial_statistics_estimation_phase269_pohang_manufacturing_rolling_employee_blend.md`.
- 논문 수치나 외부 비공식 자료는 이번 provenance memo의 근거로 사용하지 않았다.

## GO / LIMITED / NO-GO

**LIMITED.** 상위 official actual과 exact local raw/hash는 존재하므로 Phase289의 `RETROSPECTIVE_LATEST_REVISED_OPERATOR_VALIDATION` registry·preregistration 준비는 진행할 수 있다. 그러나 strict historical as-of release/revision archive와 fold별 feature availability가 부족하고, 핵심 패널은 이전 Phase에서 이미 열렸다. 따라서 현 상태에서 실시간 과거빈티지 성능, pristine confirmatory 성능, 최초공표 actual 기준 성능을 주장하는 것은 **NO-GO**다.

Sol에 권고하는 경로는 `COLLECT_ONE_ADDITIONAL_EVIDENCE_BATCH`다. 범위는 새 actual 값 검색이 아니라 (a) official first-release/revision metadata, (b) feature release calendar, (c) raw-to-derived hash lineage, (d) prior-exposure matrix의 네 항목으로 제한한다. 이 증거가 확보되지 않으면 최신 수정치 기반 상위 유사검증으로 claim을 제한하고, `historical_vintage=false`, `prior_dataset_exposure=true`, `fine_actual_available=false`를 끝까지 유지한다.
