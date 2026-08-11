# 역할

Phase52·279·285·286의 코드·입력·manifest·verifier·Git 경계를 추적하는 Round 0 `repo_lineage_explorer` 감사다. 이 memo는 target outcome을 새로 열거나 후보 성능을 계산하지 않았다. Phase287의 다른 agent memo는 읽지 않았다.

## 확인한 사실

### 계보와 현재 기준

- 현재 branch/HEAD는 `codex/pohang-phase287-evidence-recovery` / `724fe37`이다. 예상된 Phase286 종료 커밋 `39eff0e`, `724fe37`은 history에서 확인됐다.
- Phase279는 `scripts/run_phase279_pohang_gu_sales_full_nested_cv.py:57-140`에서 `partial_stats_phase43_pohang_gu_sales_cv_detail.csv`를 읽어 70개 중분류의 outer leave-one-industry-out / inner model screen을 수행한다. `sales_share`는 target industry의 최종 평가에만 쓰고(`:69-95`), 결과 파일은 `data/processed/phase279_pohang_gu_sales_full_nested_cv/`이다. Phase279 script와 보고서는 현재 Git 추적 대상이 아니라 untracked local artifact이므로, 새 Phase287 manifest가 이 의존성과 SHA를 별도로 고정하지 않으면 clean checkout 재현성이 없다.
- Phase285의 F41 discovery 진단은 `scripts/run_phase285_pohang_historical_backtest_source_and_family_gate.py:275-320`의 `construction_gu_diagnostic()`이다. Phase52 events를 직접 읽고(`:277`), 포항 필터·연면적·2023 window를 만들고(`:278-306`), 이미 알려진 2024 구 매출 actual을 읽어 (`:280`, `:294-297`) 2023 허가연면적 discovery 수치를 계산한다. manifest에는 F41 `7.169213821799566%p`와 `adopted=false`, `discovery_candidate_only_requires_prior_year_repeats_or_second_holdout`가 남아 있다. 즉 이 값은 현 수집본의 completeness 결함과 사후 single-year selection을 함께 가진 폐기된 discovery 값이다.
- Phase285 verifier는 `scripts/verify_phase285_pohang_historical_backtest_source_and_family_gate.py:14-40`에서 행수·비채택 상태만 검사한다. Phase52 source hash, query coverage, totalCount, unique PK, raw page hash를 검사하지 않는다. 따라서 verifier PASS는 F41 input completeness 증명이 아니다.
- Phase286 F37 ingestion은 source hash·2015--2024 연도·124 facility-year·14 canonical facility를 엄격히 확인한다(`scripts/verify_phase286_pohang_f37_data_ingestion.py:53-105`). 그러나 service fraction 14/14 FAIL, location shortcut false, candidate 없음, holdout 0을 의도적으로 강제한다(`:107-125`). validation verifier도 prediction 0행·numeric metric 0·final cube false를 검증한다(`scripts/verify_phase286_pohang_f37_independent_validation.py:128-213`). Phase286의 fail-closed 결론은 Phase52와 분리된 F37 evidence에 관한 것으로 유지된다.

### 필수 질문 1 — 요청 page size와 실제 반환 page size가 어디서 혼동됐는가?

- `collect()`은 `scripts/run_partial_statistics_phase52_building_permit_events.py:148`에서 `numOfRows=1000`을 요청한다. 첫 payload의 `totalCount`를 읽은 뒤(`:149-151`) `pages = max(1, (total + 999) // 1000)`으로 **요청값 1000**에 따라 페이지 수를 고정한다(`:152`), 그 범위까지만 `pageNo=2..pages`를 요청한다(`:153-155`).
- raw 응답 `ap_basis_47111_11000_1_02bac9f0da691f81d2.json`은 request `numOfRows=1000`, body `pageNo=1`, `numOfRows=100`, `totalCount=11874`, item 100개를 보인다. page 12도 응답 `numOfRows=100`, item 100개다. 올바른 최소 page 수는 119인데 collector는 12 page만 요청했다. 즉 API가 effective page size 100을 response body에 명시했는데, code가 이를 읽지 않고 request size를 page size로 간주했다.
- 2026-08-11 로컬 manifest의 포항 남구는 `42,910 / 10,494 = 24.46%`, 북구는 `30,098 / 12,782 = 42.47%`, 포항 합은 `73,008 / 23,276 = 31.88%`다. 310 법정동 중 211개 partition이 `total_count != received_rows`다. `verify_partial_statistics_phase52_building_permit_events.py:32-45`는 city/법정동 수·행수·월 event 존재만 확인하므로 이 불일치를 통과시킨다.

### 필수 질문 2 — totalCount, pageNo, items count, unique PK가 현재 어떻게 처리되는가?

| 항목 | 현재 처리 | 감사 판정 |
| --- | --- | --- |
| `totalCount` | `response_body()` (`run_phase52:86-89`)에서 body를 꺼내 `collect():151`의 partition별 `total`로만 사용한다. manifest에는 `total_count`가 저장된다(`:181`). | 수집 완료 조건과 비교하지 않음. |
| request/response `pageNo` | request parameter는 cache key와 요청에 들어가며(`:42-45`, `:148-155`), raw response body에도 값이 있다. code는 response `pageNo`를 읽거나 request와 비교하지 않는다. | page mismatch/재응답 page 검출 없음. |
| actual `items` count | `response_items()`가 dict/list를 list로 바꾸고(`:92-101`), `got += 1`로 raw row 수만 누적한다(`:156-181`). raw response의 effective `numOfRows`, per-page count, first/last PK는 manifest에 기록하지 않는다. | requested/actual size 혼동의 직접 원인이고 조기 empty page 판단 없음. |
| PK | item의 `mgmPmsrgstPk`를 `permit_register_pk`로 보존한다(`:169`). `mgmBldrgstPk`도 저장하지만(`:170`), 기존 포항 23,276행에서는 모두 공란이었다. | `mgmPmsrgstPk`의 공식 uniqueness 의미를 metadata로 확인하지 않았고, `set` dedup·중복 사유·unique count가 없다. 기존 **partial** row에서는 permit PK 23,276개가 모두 non-empty/unique였지만 coverage 증명은 아니다. |
| response/API 오류 | `request_page()`는 예외를 `error` payload로 cache하고 재시도 없이 반환한다(`:48-83`); `response_body()`는 header `resultCode`를 무시한다. 현재 포항 cached 281 pages는 HTTP 200/resultCode 00이지만, 이는 다음 전수수집의 retry/resume gate를 대체하지 않는다. | retry count, elapsed time, schema version, response hash, request/retrieval timestamp가 manifest에 없다. |
| partition | `target_legal_dongs()`는 파일 기반 법정동 universe에서 5개 `sigungu`만 고른다(`:133-137`); collector는 법정동 partition만 호출한다. | 포항 전체 query, 구 query, 법정동 union의 교차검증·overlap·미귀속 주소 검증이 없다. |

### 필수 질문 3 — 이전 결과를 재현하고 폐기값을 추적할 수 있는가?

- 부분 수집본은 ignored `data/` 아래 raw cache, events, monthly, manifest, status로 남아 있고, manifest의 total/received 및 Phase285 manifest의 F41 discovery 수치는 현 worktree에서 재확인 가능하다. 이 범위에서는 폐기 근거를 재구성할 수 있다.
- 다만 Phase52 status JSON은 `target_legal_dongs`, raw row count, monthly row count만 기록하고 API response hash·retrieval timestamp·페이지별 PK range·complete coverage 여부를 갖지 않는다(`run_phase52:229-239`). 기존 cache filename은 query hash와 pageNo만 포함하므로 실행 run/vintage를 분리할 수 없다(`:42-45`). ignored raw/processed data와 untracked Phase285 code/report도 Git commit alone으로 복원되지 않는다.
- 따라서 **부분 수집 발견값을 영향감사용으로 추적하는 것은 가능하지만**, 동일 source snapshot의 complete rerun이라고 증명하거나 이를 historic prediction vintage로 부르는 것은 불가능하다. Phase287은 별도 raw run directory와 immutable manifest를 만들어 기존 Phase52 paths를 덮어쓰지 않아야 한다.

### 필수 질문 4 — 어떤 파일을 수정하면 Phase267/268 staged 변경과 충돌하는가?

- 현재 staged 변경은 정확히 11개이며 모두 `nationwide/` 8개와 Phase267/268 보고서 3개다: `nationwide/active_goal_2015_2025_collection_and_validation_status.md`, `nationwide/active_goal_requirement_audit_2015_2025.md`, `nationwide/collect_phase267_mof_port_cargo_nationwide.py`, `nationwide/data_sources_and_release_cycles.md`, `nationwide/run_active_goal_requirement_audit_2015_2025.py`, `nationwide/run_phase268_port_cargo_transport_gate.py`, `nationwide/run_source_coverage_audit_2015_2025.py`, `nationwide/source_coverage_audit_2015_2025.md`, `reports/partial_statistics_estimation_phase257_pps_api_smoke.md`, `reports/partial_statistics_estimation_phase267_mof_port_cargo_nationwide.md`, `reports/partial_statistics_estimation_phase268_port_cargo_transport_gate.md`.
- Phase52/279/285/286 paths와 staged 11개는 직접 경로 중첩이 없다. 하지만 `git add .`, `git add -A`, broad commit은 staged nationwide scope를 포함하므로 금지다. Phase287은 명시 pathspec과 `git commit --only <Phase287 paths>`를 사용해야 한다.
- 별도 unstaged 변경 7개는 `docs/dev-wiki/log.md`, `reports/partial_statistics_estimation_phase45_gva.md`, poster 생성/검증 scripts 4개, `scripts/run_partial_statistics_phase45_gva.py`다. Phase52 implementation은 이 파일을 수정하지 않아야 한다. 특히 Phase286의 11 protected hashes(Phase45 code 2, Phase277 code 1, Phase282 code 1, final cube/accounting/status 3, Phase277 artifacts 2, Phase282 artifacts 2)는 현재 manifest 값과 일치하지만 Git clean base와는 다를 수 있으므로, Phase287 시작 시 fresh SHA를 보존하고 이후 동일성을 검사해야 한다.

## 확인하지 못한 사실

- `mgmPmsrgstPk`가 API 공식 문서상 모든 row에 대해 안정적인 event primary key인지, 취소·변경·폐쇄 record와 어떤 1:N 관계인지 확인하지 못했다. 현재 partial cache의 unique성은 관찰일 뿐 PK semantics의 증명은 아니다.
- API가 법정동 partition 외에 포항 전체 또는 general-gu query를 지원하고, 그 경우 totalCount/Pk semantics가 legal-dong union과 동등한지 확인하지 못했다.
- raw Phase52 cache의 original retrieval timestamp, API source modified date, response schema version은 남아 있지 않아 historical vintage 또는 원래 실행 시점을 확정하지 못했다.
- Phase279/285의 untracked local source·outputs가 어떤 commit/외부 artifact store에 완전 보존됐는지 확인하지 못했다.

## 현재 실험설계의 가장 큰 위험 3개

1. **거짓 완전성 PASS:** 기존 verifier는 31.88% 포항 coverage를 PASS로 표시한다. Phase287이 raw/unique equality를 verifier hard gate로 만들지 않으면 같은 결함이 재발한다.
2. **행·PK·상태 의미의 혼합:** 허가 register PK의 중복/변경/취소 semantics가 불명확한 상태에서 `received_unique_rows == totalCount`만 기계적으로 통과시키면, API `totalCount`의 정의와 다른 entity count를 비교할 수 있다.
3. **계보/개념 과장:** 완전 reingestion은 current snapshot의 data-quality discovery일 뿐 historical vintage도 사업체 소재지 F41 sales actual도 아니다. Phase285 F41 숫자를 재계산해도 confirmatory improvement 또는 Phase279/final cube 변경 근거가 될 수 없다.

## 제안 route 최대 2개

### R-A: Phase287 전용 BuildingHUB complete reingestion + 영향감사

새 `scripts/run_phase287_buildinghub_complete_reingestion.py`에 pagination helper를 분리하고, 기존 Phase52 files는 읽기 전용 legacy evidence로 남긴다. page를 `pageNo=1,2,...`로 순차 요청하고 **각 실제 response**의 item count, response pageNo, response totalCount, first/last permit PK, unique PK count, SHA-256, retry/elapsed를 raw-page manifest에 기록한다. 종료는 request size 기반 ceiling이 아니라 `received_unique == totalCount`일 때만 허용한다. 이후 포항 전체/남구/북구/법정동 union 관계와 legacy 대비 분포 변화를 audit한다.

### R-B: F41 lineage quarantine 및 Phase285 discovery refresh gate

R-A PASS artifact의 immutable input hash와 coverage audit을 명시적으로 요구하는 별도 Phase287 F41 lineage adapter를 만든다. 그 adapter만 Phase285의 construction diagnostic과 연결할 수 있으며, output은 old `7.169%p`와 complete-current-snapshot 값의 영향감사 표로 제한한다. independent outcome/preregistration hard gate 전에는 candidate selection, Phase279 comparison, final-cube wiring을 금지한다.

## 각 route의 hard gate

| route | go hard gate | no-go / limited condition |
| --- | --- | --- |
| R-A | 모든 query partition에서 API totalCount, raw row count, unique `mgmPmsrgstPk` count 기록; `unique == totalCount`; request/response pageNo 일치; completion 전 empty page 없음; unexplained duplicate 0; schema mismatch 0; nonfinite area는 explicit missing bucket; raw response SHA/metadata 보존; 포항 전체·남구·북구·법정동 union cross-check; 7개 mock test PASS. | PK semantics 또는 API totalCount가 불일치하면 PASS가 아니라 `LIMITED`와 공식 문의 대상이다. API 장애는 request/response/retry evidence가 있어야 `blocked_by_api_or_source_failure`다. |
| R-B | R-A `PASS`의 manifest SHA, input event SHA, legacy-vs-complete impact audit, current-snapshot label, outcome-blind independent actual availability, F41/F42/건축-토목/수행지-사업체 개념 gate를 모두 명시적으로 확인. | independent actual 0, historical vintage 0, conceptual mapping fail, 또는 R-A LIMITED이면 numeric performance/adoption을 만들지 않고 discovery-only quarantine을 유지한다. |

## 필요한 공식 데이터와 정확한 열

| 목적 | 공식 source | 반드시 보존/확인할 열 또는 metadata |
| --- | --- | --- |
| complete pagination | 국토교통부 건축HUB `getApBasisOulnInfo`, <https://www.data.go.kr/data/15136267/openapi.do> | request: `sigunguCd`, `bjdongCd`, `pageNo`, requested `numOfRows`; response: `totalCount`, response `pageNo`, response `numOfRows`, `items.item`; header `resultCode`, `resultMsg`; capture: retrieval timestamp, HTTP status/content type, response SHA-256, retry count, elapsed seconds. |
| row identity/status | 같은 API 및 공식 field dictionary | `mgmPmsrgstPk`, `mgmBldrgstPk`, `archPmsDay`, `realStcnsDay`, `useAprDay`, `crtnDay`, `totArea`, `platArea`, `mainPurpsCdNm`; permit change/cancel/closure state 및 PK cardinality 정의. |
| partition reconciliation | 건축HUB의 city/gu/legal-dong query specification 또는 공식 code universe | 포항 전체, `47111` 남구, `47113` 북구, each `bjdongCd` universe; query scope definition, code effective date, unknown/unassigned address count, overlap semantics. |
| R-B의 안전한 F41 평가 재개 | 동일 정의의 일반구×KSIC F41 annual sales actual 및 construction activity release/vintage | `reference_year`, `release_date`, `general_gu`, `KSIC revision`, `division_code=41`, sales value/share, suppression flag; activity side `worksite address`, building/civil flag, contract/progress/cancellation/change fields, event/reference date, snapshot/vintage. |

## 적용 가능한 학술·공식 레퍼런스

- 국토교통부 건축HUB 건축인허가정보 서비스: <https://www.data.go.kr/data/15136267/openapi.do> — endpoint, fields, pagination/PK semantics를 공식 metadata로 재확인해야 한다.
- 건축서비스산업 정보체계 Open API: <https://www.hub.go.kr/portal/psg/idx-intro-openApi.do> — BuildingHUB API의 request/response specification 확인 시작점.
- Phase287 Goal attachment, Checkpoint 1 §11.1--11.6 — requested/actual page size 분리, coverage hard gate, 7 mock test, raw preservation, impact audit의 현재 승인된 contract.
- Phase279 source: `scripts/run_phase279_pohang_gu_sales_full_nested_cv.py:57-140` — nested leave-industry-out baseline definition.
- Phase286 fail-closed contracts: `scripts/verify_phase286_pohang_f37_data_ingestion.py:107-163`, `scripts/verify_phase286_pohang_f37_independent_validation.py:128-213` — missing mapping/holdout에서는 numeric candidate를 만들지 않는 reference implementation.

## 반증 가능한 가설

1. **H1 (pagination):** BuildingHUB는 requested `numOfRows=1000`과 무관하게 effective 100-row pages를 반환한다. 반증: Phase287 raw responses가 official metadata상 1000 effective rows를 일관되게 반환하거나, legal-dong partition별 unique count가 legacy expected page count와 totalCount에 이미 일치한다.
2. **H2 (bias):** legacy truncation은 남구와 북구의 coverage 차이 때문에 2023 permit floor-area south share를 변화시킨다. 반증: complete certified union과 legacy partial union이 동일한 south share 및 year/purpose/area distribution을 tolerance 내에서 보인다. 이 검정은 discovery 영향감사이며 accuracy claim이 아니다.
3. **H3 (lineage):** complete current snapshot만으로는 Phase279보다 F41 sales prediction이 개선됐다고 주장할 수 없다. 반증에 필요한 것은 좋은 수치가 아니라, outcome-blind 사전등록 후 최소 독립 city-year 2개(또는 사전분리 도시 holdout), business-location sales와 개념 정합한 activity/mapping, 모든 safety gate다.

## 권고: go / conditional / no-go

R-A는 즉시 **go (data-quality repair only)** 할 수 있다. 단, implementation owner는 새 Phase287 module/test/manifest path만 write하고 legacy Phase52 raw/output, Phase279, Phase285 report, Phase45/277/282 protected outputs, 그리고 staged Phase267/268 11개를 수정·stage하지 않아야 한다. R-B는 R-A PASS 이후에도 독립 actual·vintage·conceptual attribution gate가 충족되기 전까지 **no-go for performance evaluation** 이다.

## 감사 실행 기록

- 직접 실행: `.venv/bin/python scripts/verify_partial_statistics_phase52_building_permit_events.py` → `PASS`였으나 위 coverage equality를 검사하지 않는 legacy verifier임을 확인.
- 직접 실행: `git diff --check` → PASS.
- 이 memo 작성 시 API를 다시 호출하거나 코드·데이터·기존 보고서를 수정하지 않았다.
