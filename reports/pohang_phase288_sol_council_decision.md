# 포항 Phase288 Sol Council 중간판정

## 1. 판정 신원과 비열람 경계

| 항목 | 고정값 |
| --- | --- |
| 역할 | `M sol_council_adjudicator` |
| 모델 | `gpt-5.6-sol` |
| reasoning effort | `max` |
| 실행일 | `2026-08-11` |
| 판정 시점 branch | `codex/pohang-phase288-no-actual-proxy-evidence` |
| 선택 대상 | Route A / Route B / Route C 중 정확히 1개 |
| 결과 비열람 | target actual, Phase279 결과 파일, final cube cell 값 및 Phase288 numeric result를 열지 않음 |
| 선택 금지 근거 | Phase279 수치, 보호 baseline과의 수치 근접도, final cube 값, 미공개 actual |

판정 입력은 개정 Goal 원문 전체, 상위 `AGENTS.md`, Phase288 상태·claim contract 3개, A~I 독립 memo 9개, 고정 cross-review 6개, 공식 source ledger, Phase287 BuildingHUB manifest·coverage audit, Phase286 F37 mapping audit다. 판정 도중 추가된 `pohang_phase288_estimand_proxy_contract.md`, `pohang_phase288_source_registry.md`, `pohang_phase288_f41_proxy_triangulation.md`, `pohang_phase288_f37_spatial_feasibility.md`도 전부 읽어 기존 structural 판정과 대조했다. 네 문서는 모두 numeric target mapping 미생성을 명시한 pre-implementation synthesis이며, Phase288 runner, verifier, scenario·validation·sensitivity·confidence·sidecar numeric result는 존재하지 않았다. 따라서 이 문서는 결과를 보고 고른 사후판정이 아니라 source·gate·실행계약에 대한 중간 lock이다.

다음 불변식을 판정 전제로 둔다.

```text
independent_actual_rows=0
accuracy_metric_rows=0
Phase279_modified=false
final_cube_modified=false
baseline_numeric_proximity_used_for_selection=false
external_actual_contact_allowed=false
```

## 2. 단일 결론

**Route C — Baseline uncertainty metadata를 선택한다.** 다음 행동은 다섯 허용값 중 **`검증` 하나만 승인**한다. 수집·매핑·민감도·외부 문의는 승인하지 않는다.

- Route A는 공식 BuildingHUB source와 raw 계보가 있지만 event 시점에 유효한 공식 일반구 귀속, historical boundary/vintage, F41 산업 coverage 및 수행지→사업체 소재지 bridge가 없다. 공간 hard gate가 FAIL이므로 점수와 무관하게 numeric 실행을 금지한다.
- Route B는 K-eco 2015~2024 시설 activity 원문이 있지만 14개 시설 모두 공식 남·북구 service fraction이 공란이고 재현 가능한 versioned service polygon·발생지 유량귀속도 없다. 공간 hard gate가 FAIL이므로 numeric 실행을 금지한다.
- Route C는 새로운 proxy·share·range를 만들지 않고 보호 baseline을 byte-identical reference로만 유지한다. 공식 source ledger의 evidence gap과 현재 상태만 metadata로 남기고, 모든 A/B 수치 경로를 빈 산출물로 닫을 수 있다.

이 선택은 Route C가 target 값에 더 가깝다는 관측에 근거하지 않는다. 값은 열지 않았고 근접도 비교도 수행하지 않았다. 선택 근거는 Route C만 fail-closed 공간규칙과 no-value output 계약으로 다섯 hard gate를 모두 만족한다는 점이다.

## 3. Route별 5개 hard gate

`PASS`는 해당 route에 허용된 주장과 산출물 범위에서만 유효하다. 하나라도 `FAIL`이면 그 route의 점수 합계가 높아도 실행할 수 없다.

| hard gate | Route A — F41 | Route B — F37 | Route C — baseline metadata |
| --- | --- | --- | --- |
| 공식 source 존재 | **PASS** — BuildingHUB, 조달청, 포항시 지급 register, 공식 건설수주 방법론이 존재한다. 단, 선호 S4인 공사지×연도 당해 직접시공 기성 source는 아직 없다. | **PASS** — K-eco 연파일, 하수도 GIS·방법론, 포항시 시설 페이지가 공식 source다. | **PASS** — metadata 주장은 8행 공식 source ledger와 동결 claim contract에만 연결한다. 보호 baseline 자체를 새 공식 근거라고 주장하지 않는다. |
| 공간귀속 규칙 존재 | **FAIL** — source-provided 현행 코드 진단은 가능하지만 event-date code validity·남북 내부경계·PIP가 없고, 수행지에서 target 사업체 소재지로 가는 공식 bridge도 없다. | **FAIL** — official service fraction, versioned polygon+유량 weight, 발생지 유량계 귀속 중 어느 것도 확보되지 않았다. 시설주소 shortcut은 금지다. | **PASS** — `IDENTITY_REFERENCE_ONLY / NO_NEW_ATTRIBUTION`을 고정한다. baseline 값은 읽거나 재배분하지 않고 source metadata는 `source_id`로만 옮기며 A/B는 `UNMAPPED_GATE_FAILED`로 보존한다. |
| reference period 식별 가능 | **PASS** — 허가·실착공·사용승인 event date를 분리할 수 있다. 이는 historical vintage PASS가 아니라 current snapshot 안의 reference date 식별 PASS다. | **PASS** — K-eco 기준연도 2015~2024와 각 release lag를 분리할 수 있다. 초기 `처리량`과 이후 `방류량`은 합치지 않는다. | **PASS** — baseline은 기존 key·period를 변경 없이 참조하고, source metadata는 ledger의 `reference_period`를 그대로 보존한다. `UNKNOWN`은 추정해 채우지 않는다. |
| raw 원문 보존 가능 | **PASS** — Phase287 raw run 2,255개 파일과 manifest·coverage hash, Phase288 공식 metadata raw가 보존돼 있다. | **PASS** — K-eco 공식 연파일 10개와 Phase286 provenance/mapping audit가 보존돼 있다. | **PASS** — raw를 복사·변경하지 않고 ledger path·SHA를 검증한다. protected artifact는 hash-only로 대조한다. |
| target/proxy 구분 가능 | **PASS** — BuildingHUB·계약·기성은 worksite activity이며 사업체 소재지 매출 actual이 아님을 명시할 수 있다. | **PASS** — 발생지·service-area·시설 activity와 생산 사업체 소재지 매출을 분리할 수 있다. | **PASS** — baseline, official activity source, evidence metadata, target actual을 별도 enum으로 고정하고 numeric proxy를 만들지 않는다. |
| route hard-gate 결과 | **FAIL — 실행 금지** | **FAIL — 실행 금지** | **PASS — metadata-only 실행 가능** |

## 4. Goal §6.3의 8축 점수

점수는 evidence readiness의 상대적 요약이며 hard gate를 상쇄하지 않는다. Route C의 점수도 target accuracy나 baseline 우월성을 뜻하지 않는다.

| 축 | 배점 | Route A 점수·근거문 | Route B 점수·근거문 | Route C 점수·근거문 |
| --- | ---: | --- | --- | --- |
| target과의 개념적 근접성 | 20 | **8** — 건축 수행지 event는 F41 관련 activity지만 사업체 소재지 매출, 토목, F42, 원·하도급, 당해 기성을 직접 측정하지 않는다. | **4** — 시설 유량은 F37 물리 activity지만 발생·서비스 geography와 생산자 소재지·화폐 흐름의 방향이 다르다. | **14** — 기존 target-shaped baseline을 바꾸지 않아 새 construct substitution은 피하지만, target actual 부재로 적합성을 새로 확인하지 못한다. |
| 공식 공간귀속 가능성 | 20 | **7** — 공식 대지 코드가 current snapshot 진단에는 유용하지만 event-time 경계와 target 소재지 bridge가 없어 historical/target 귀속은 불가하다. | **0** — 14/14 공식 fraction 공란이고 재현 가능한 polygon·origin-flow가 없다. | **10** — 새 귀속을 하지 않는 identity/no-value rule은 재현 가능하지만 기존 baseline 공간축을 독립적으로 재검증하는 것은 아니다. |
| 기간·coverage | 15 | **6** — event date와 73,008-row retrieval universe는 있으나 현실 F41 모집단, 토목·민간·기성·취소변경 coverage가 없다. | **8** — 2015~2024 시설연도 coverage는 있으나 열 semantics, service origin, lineage, F37 산업 coverage가 불완전하다. | **10** — 기존 period를 보존하고 gap을 명시하지만 신규 empirical coverage는 추가하지 않는다. |
| historical vintage 또는 시점 투명성 | 15 | **9** — `current_snapshot_retrospective_reconstruction` 한계를 투명하게 기록했지만 historical as-of archive는 없다. | **9** — 기준연도·등록 lag는 기록됐지만 당시 공개본과 시설·처리구역 lineage는 없다. | **15** — current/annual/unknown label을 그대로 보존하고 historical 승격이나 시점 변환을 전혀 하지 않는다. |
| 독립 proxy 2개 이상 확보 | 10 | **0** — 허가·실착공·사용승인은 같은 BuildingHUB family이며 수행지 금액 source는 gate 미통과다. | **0** — 유입·처리·방류는 같은 시설·계측 lineage이고 공간 mapping도 없다. | **0** — Route C는 의도적으로 numeric proxy를 사용하지 않는다. |
| 상위축 검증 가능성 | 10 | **2** — 동일 API additivity와 전국 semantic benchmark만 가능하며 독립 포항 criterion은 없다. | **1** — 시설 합계·방법론 정의는 있으나 일반구 share나 producer construct의 독립 상위축 검증이 아니다. | **0** — 보호 hash·회계 불변은 별도 guard이며 상위축 proxy validation으로 점수화하지 않는다. |
| 재현성·라이선스 | 5 | **5** — 공식 API·raw·manifest·SHA가 있고 BuildingHUB/조달 source의 이용조건이 기록돼 있다. | **5** — 공식 연파일·raw·SHA가 보존돼 있다. GIS 재배포 불명은 사용 제외로 fail-closed 처리한다. | **5** — 고정 input SHA, raw reference, output allowlist와 protected hash-only 검증을 적용할 수 있다. |
| 구현비용 대비 정보가치 | 5 | **3** — 수집 진단 가치는 있으나 핵심 bridge 부재로 numeric 산출의 정보가치 상한이 낮다. | **1** — 공간 package 전에는 추가 계산이 무의미하다. | **5** — 낮은 비용으로 잘못된 수치 생성·route drift를 차단하고 재개조건을 기계적으로 남긴다. |
| **합계** | **100** | **40** | **28** | **59** |

Route A의 40점과 Route B의 28점은 각 공간 hard gate FAIL을 상쇄하지 않는다. Route C의 59점은 performance grade가 아니라 metadata 경로의 실행준비도다.

## 5. 선택 Route C 구현 동결 계약

### 5.1 Source set와 접근 모드

implementation owner는 아래 source set만 사용한다. `READ_METADATA_ONLY`는 행·필드·상태·hash를 읽을 수 있다는 뜻이고, `HASH_ONLY_DO_NOT_PARSE_VALUES`는 파일 bytes의 digest만 계산하며 cell 값을 읽거나 선택에 쓰지 않는다는 뜻이다.

| source lock ID | 경로 | SHA-256 | 접근 모드·역할 |
| --- | --- | --- | --- |
| C0 | `reports/pohang_phase288_no_actual_claim_contract.md` | `9444b13321b8e5a15fcccc9bb7611fd913ef173bfaec4ead00d98e13ca95cc18` | `READ_METADATA_ONLY`; claim·invariant authority |
| C1 | `data/processed/phase288_source_ledger.csv` | `6672f154304699afac62b82b70e37d3bbefe6019a00fd948508f45a8d0a66b26` | `READ_METADATA_ONLY`; 8개 공식 source metadata |
| C2 | `data/processed/phase287_buildinghub/execution_manifest.json` | `9778e6b14a89f76c2aafb4048107d1f3819e417e51f39af21f3728fc5b3f88be` | `READ_METADATA_ONLY`; current snapshot·raw·protected hash receipt |
| C3 | `data/processed/phase287_buildinghub_coverage_audit.csv` | `992285291309461f1b783d4ad4a7d7e54a9ef6ed13d3ac064872388b33a13abd` | `READ_METADATA_ONLY`; retrieval diagnostic only |
| C4 | `data/processed/phase286_pohang_f37/mapping_audit.csv` | `af37d26c9b5e7477b0305d60b5a8435ce94b6a4fa964e310067d38160b0bbaf0` | `READ_METADATA_ONLY`; 14/14 gate status only |
| P0 | `data/processed/partial_stats_phase45_pohang_final_multiresolution_cube.parquet` | `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63` | `HASH_ONLY_DO_NOT_PARSE_VALUES`; final cube invariant |
| P1 | `data/processed/phase279_pohang_gu_sales_full_nested_cv` | aggregate `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3` | `HASH_ONLY_DO_NOT_PARSE_VALUES`; Phase279 invariant |

P1 directory aggregate는 Phase287 계약과 동일하게 각 파일의 `relative_path + NUL + file_sha256`을 경로순으로 이어 붙인 bytes의 SHA-256으로 재계산한다. 그 밖의 target actual, Phase279 cell/result, final cube value, hidden outcome, proxy result는 입력 allowlist 밖이다. source set 확장은 새 Council 판정 없이는 금지한다.

### 5.2 Mapping·reference-period 규칙

1. numeric geography mapping은 **0건**이다. Route C는 point-in-polygon, code prefix, 시설주소, 인구·면적·용량 weight, text parsing 또는 crosswalk를 실행하지 않는다.
2. 보호 baseline은 `IDENTITY_REFERENCE_ONLY`다. 기존 artifact를 수정·재배분·복사하지 않고 path와 hash만 sidecar에서 참조한다.
3. metadata grain은 `selected_route × source_id` 한 행이다. ledger의 8개 `source_id`를 그대로 사용하며 source 간 join은 하지 않는다.
4. `reference_period`, `release_date`, `revision_date`, `retrieved_at`, `historical_vintage_status`는 원문 문자열을 보존한다. `UNKNOWN`을 추정값으로 대체하지 않는다.
5. Route A/B source는 각각 `UNMAPPED_GATE_FAILED`와 현재 `use_decision`을 함께 보존한다. FAIL source를 Route C baseline에 blend하거나 weight로 연결하지 않는다.

### 5.3 최대 5개 scenario slot과 S4 충돌 해소

| slot | 단일 동결 정의 | Route C 실행상태 |
| --- | --- | --- |
| S0 | `protected_baseline_reference_only` | `REFERENCE_ONLY_NO_VALUE_READ_NO_ROW_EMISSION`; proxy envelope에서 제외 |
| S1 | `BuildingHUB archPmsDay × totArea` 허가연면적 | `NOT_EXECUTABLE_ROUTE_NOT_SELECTED` |
| S2 | `BuildingHUB realStcnsDay × totArea` 실제착공연면적 | `NOT_EXECUTABLE_ROUTE_NOT_SELECTED` |
| S3 | `BuildingHUB useAprDay × totArea` 사용승인연면적 | `NOT_EXECUTABLE_ROUTE_NOT_SELECTED` |
| S4 | `공사지 × 기준연도 × F41 시공자별 공식 당해 직접시공 기성액` | `NA_GATE_FAILED_AND_ROUTE_NOT_SELECTED` |

S4 충돌은 다음처럼 해소한다. **S4는 허가 건수도, 계약총액도, 기성·검수 혼합도 아니다. 공식 당해 직접시공 기성액 하나로 고정한다.** 당해 수행지 활동에 더 가까운 공식 flow라는 D/B↔D 검토를 따른다. 현재 이 source·공사지 key·F41/F42·원하도급·coverage·version ledger가 없으므로 S4는 빈 slot으로 남긴다. 실패한 S4를 허가 건수나 계약금액으로 교체하지 않는다.

### 5.4 동일 source family 처리

- `F41_BUILDINGHUB_ARCHPMS`의 허가·실착공·사용승인·허가건수는 모두 `source_family_id=BUILDINGHUB_ARCHPMS_CURRENT` 하나다. 독립 source 수는 1이 아니라 Route C production에서는 0이다.
- K-eco 유입·처리·방류·처리단계 flow는 `source_family_id=KECO_PUBLIC_SEWER_FACILITY_ANNUAL` 하나다.
- 조달 계약, 포항시 지급, KOSIS는 ledger상 별도 source지만 수행지·construct gate를 통과하기 전 independent proxy count에 넣지 않는다.
- same-family method spread를 cross-source convergence, triangulation, source-removal robustness 또는 confidence 상향 근거로 세지 않는다.
- Route C에서는 `n_numeric_proxy_families=0`, `n_independent_numeric_proxies=0`으로 고정한다.

### 5.5 V1~V9 실행상태

| validation | 동결 상태 | 허용 범위 |
| --- | --- | --- |
| V1 completeness | `EXECUTABLE_METADATA_ONLY` | source ledger 8행·필수열, local raw path 존재, SHA 일치, C2/C3 count receipt와 protected hash를 검증한다. 현실 경제활동 coverage를 PASS로 만들지 않는다. |
| V2 construct alignment | `EXECUTABLE_RUBRIC_ONLY` | source가 측정하는 활동·공간·시간·산업과 target gap 문장을 고정한다. target 적합성 수치나 accuracy row는 만들지 않는다. |
| V3 cross-proxy convergence | `NOT_EXECUTABLE_NO_NUMERIC_PROXY` | independent numeric source가 0이므로 pair·rank·direction·IQR을 만들지 않는다. |
| V4 discriminant/control | `NOT_EXECUTABLE_NO_INTENDED_PROXY_OR_CONTROL` | placebo·control series를 만들지 않는다. |
| V5 higher-level aggregate | `NOT_EXECUTABLE_NO_PROXY_AGGREGATE` | protected hash·회계 guard를 V5 evidence로 점수화하지 않는다. |
| V6 event validation | `NOT_EXECUTABLE_NO_PROXY_AND_NO_INDEPENDENT_EVENT_REGISTRY` | event 반응·방향·lag를 만들지 않는다. |
| V7 spatial falsification | `NOT_EXECUTABLE_NO_NUMERIC_MAPPING` | permutation·주소 swap·boundary perturbation을 production evidence로 실행하지 않는다. |
| V8 temporal placebo | `NOT_EXECUTABLE_NO_PROXY_SERIES_OR_INDEPENDENT_CRITERION` | `t-2`~`t+1` series와 future dominance를 만들지 않는다. |
| V9 synthetic recovery | `EXECUTABLE_FAIL_CLOSED_FIXTURE_ONLY` | production 함수와 독립된 fixture로 empty-table contract, forbidden-value rejection, hash mismatch stop, deterministic manifest만 검사한다. 포항 empirical row는 생성하지 않는다. |

`NOT_EXECUTABLE`은 0점·PASS·양호 결과가 아니다. 상태와 prerequisite gap을 그대로 출력한다.

### 5.6 Zero·epsilon·composition 계약

Route C production에는 activity 또는 share composition 행이 0개이므로 `production_epsilon=NONE`이다. 빈 숫자표는 `(0,0)` activity가 아니며 50:50으로 변환하지 않는다. H memo의 고정 `1e-6` 제안은 production에서 채택하지 않고 I↔G cross-review의 source-resolution 기반 규칙을 우선한다.

V9 fixture에 한해서 다음을 검사한다.

- 양쪽 0은 composition `NA`다.
- structural/unknown one-sided zero는 boundary share와 infinite raw log-ratio만 보존하고 finite distance·rank·direction에서 제외한다.
- 공식 최소 보고단위 `q_m`이 있는 rounded zero만 activity scale에서 `lambda∈{q_m/4,q_m/2,q_m}`를 허용하며 primary는 `q_m/2`다. `q_m`이 없으면 epsilon은 금지다.
- 분석 key는 `sector × year × method_family × scenario` 한 행이고 남·북 두 cell은 하나의 2-part composition, 자유도 1이다.
- 유효 fixture share는 `abs(share_nam+share_buk-1)<=1e-12`; interior에서만 `z=log(share_nam/share_buk)`, `ilr=z/sqrt(2)`, `d_A=abs(delta_z)/sqrt(2)`를 계산한다.
- 방향 일치의 joint tie와 one-sided tie는 모두 primary 분모에서 제외한다.

이 fixture 규칙은 production share 생성을 승인하지 않는다.

### 5.7 Snapshot·vintage label

- BuildingHUB exact label: `current_snapshot_retrospective_reconstruction`.
- BuildingHUB limitations: `LIMITED_PK_SEMANTICS`, `LIMITED_EFFECTIVE_DATE`.
- K-eco exact ledger label: `annual_reference_files_with_release_lag`.
- 하수도 GIS exact ledger label: `current_snapshot_only`.
- `UNKNOWN` release/revision은 `UNKNOWN`으로 유지한다.
- current source의 과거 event date, current boundary, `crtnDay`, 포털 수정일을 historical as-of vintage로 승격하지 않는다.

### 5.8 Sensitivity budget

```text
named_slots=5
active_numeric_scenarios=0
production_local_sensitivity_configurations=0
production_global_sensitivity_configurations=0
production_source_removal_runs=0
baseline_to_scenario_gap_rows=0
metadata_validation_runs=1
V9_fail_closed_fixture_runs=1
```

H memo의 Route A/B 이론상 local/global grid는 실행하지 않는다. metadata 검증 1회와 V9 fixture 1회는 production sensitivity 또는 독립 evidence 수로 세지 않는다.

### 5.9 빈/metadata-only output 계약

허용 data output은 다음으로 제한한다.

1. `data/processed/phase288_proxy_registry.csv`: source ledger 8행을 허용 열로 투영한 metadata-only table.
2. `data/processed/phase288_pohang_proxy_evidence_sidecar.csv`: `selected_route × source_id` 8행의 metadata-only table. 허용 열은 `schema_version, selected_route, source_id, source_family_id, source_route, use_decision, reference_period, historical_vintage_status, geography, spatial_gate, construct_role, raw_sha256, local_raw_path, limitation, accuracy_status, baseline_link_status`뿐이다.
3. `data/processed/phase288_execution_manifest.json`: input/output SHA, lock hash, row counts, V1~V9 상태, invariant·stop receipt만 담는다.
4. 다음 numeric-shaped 파일은 schema header만 있고 **data row 0개**여야 한다: `data/processed/phase288_spatial_attribution_audit.csv`, `data/processed/phase288_proxy_scenarios.csv`, `data/processed/phase288_proxy_validation_diagnostics.csv`, `data/processed/phase288_sensitivity_results.csv`, `data/processed/phase288_confidence_scores.csv`.

metadata table에는 baseline share·proxy share·activity amount·prediction·error·rank·distance·interval·scenario median/min/max/IQR을 넣지 않는다. 허용 numeric 값은 source/file/row count, byte size, gate count, exact invariant zero, Boolean 및 hash 검증 결과뿐이다. confidence score는 산출하지 않고 `evidence_grade=NOT_GRADED_METADATA_ONLY`로 둔다.

빈 numeric-shaped 파일의 0행은 “관측값 0”이나 “변화 없음”이 아니라 `ROUTE_C_NO_NUMERIC_PROXY`라는 실행상태다. manifest에 각 빈 파일의 `data_rows=0`과 `empty_reason`을 기록한다.

금지 output column은 claim contract의 `actual_accuracy`, `validated_mae`, `confirmed_improvement` 세 이름과 의미상 동등한 변형이다. final cube 및 Phase279 artifact에는 어떤 write도 허용하지 않는다.

### 5.10 Stop rule

다음 중 하나라도 발생하면 metadata 파일 발행·Git 마감을 즉시 중단하고 기존 보호 파일을 그대로 둔다.

1. C0~C4 input SHA 또는 ledger raw SHA가 불일치한다.
2. P0/P1 protected hash가 바뀌거나 Phase279/final cube path가 diff에 들어간다.
3. target actual·Phase279 cell/result·final cube value를 parse하거나 source·scenario 선택에 사용한다.
4. numeric scenario, mapping, proxy, share, prediction, error, interval 또는 confidence-score data row가 1개라도 생성된다.
5. S4를 허가 건수·계약금액·기성/검수 blend로 교체하거나 S0~S4 외 named slot을 만든다.
6. same-family 파생열을 독립 source로 세거나 `NOT_EXECUTABLE`을 0/PASS로 변환한다.
7. BuildingHUB exact current-snapshot label 또는 F37 spatial FAIL 상태가 누락·승격된다.
8. metadata output 열·grain·row count가 §5.9 allowlist와 다르다.
9. 외부 actual 문의·availability 확인·회신 대기 또는 다른 업종 pivot이 제안·실행된다.
10. independent actual 0, accuracy metric 0, final cube 불변, Phase279 불변 중 하나라도 검증되지 않는다.

### 5.11 Canonical hash lock

아래 `LOCK_BEGIN`부터 `LOCK_END`와 그 직후 LF까지의 UTF-8 bytes를 SHA-256한 값이 implementation manifest의 `sol_contract_sha256`과 정확히 같아야 한다. implementation owner는 이 block의 field를 결과에 맞춰 바꾸지 않는다.

```text
LOCK_BEGIN
contract_version=phase288_route_c_lock_v1
decision_date=2026-08-11
model=gpt-5.6-sol
reasoning_effort=max
selected_route=C_BASELINE_UNCERTAINTY_METADATA
next_action=VALIDATION_ONLY
bounded_end_state_candidate=baseline_only_with_uncertainty_metadata
source_C0_sha256=9444b13321b8e5a15fcccc9bb7611fd913ef173bfaec4ead00d98e13ca95cc18
source_C1_sha256=6672f154304699afac62b82b70e37d3bbefe6019a00fd948508f45a8d0a66b26
source_C2_sha256=9778e6b14a89f76c2aafb4048107d1f3819e417e51f39af21f3728fc5b3f88be
source_C3_sha256=992285291309461f1b783d4ad4a7d7e54a9ef6ed13d3ac064872388b33a13abd
source_C4_sha256=af37d26c9b5e7477b0305d60b5a8435ce94b6a4fa964e310067d38160b0bbaf0
protected_final_cube_sha256=372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63
protected_phase279_aggregate_sha256=b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3
protected_directory_hash_algorithm=SORTED_RELATIVE_PATH_NUL_FILE_SHA256_CONCAT_THEN_SHA256
route_A_hard_gates=OFFICIAL_PASS_SPATIAL_FAIL_REFERENCE_PASS_RAW_PASS_DISTINCTION_PASS_OVERALL_FAIL
route_B_hard_gates=OFFICIAL_PASS_SPATIAL_FAIL_REFERENCE_PASS_RAW_PASS_DISTINCTION_PASS_OVERALL_FAIL
route_C_hard_gates=OFFICIAL_PASS_SPATIAL_PASS_REFERENCE_PASS_RAW_PASS_DISTINCTION_PASS_OVERALL_PASS
mapping_rule=IDENTITY_REFERENCE_ONLY_NO_VALUE_READ_NO_NEW_ATTRIBUTION
metadata_grain=SELECTED_ROUTE_X_SOURCE_ID
scenario_S0=PROTECTED_BASELINE_REFERENCE_ONLY_NO_VALUE_READ_NO_ROW_EMISSION
scenario_S1=BUILDINGHUB_PERMIT_AREA_NOT_EXECUTABLE_ROUTE_NOT_SELECTED
scenario_S2=BUILDINGHUB_ACTUAL_START_AREA_NOT_EXECUTABLE_ROUTE_NOT_SELECTED
scenario_S3=BUILDINGHUB_USE_APPROVAL_AREA_NOT_EXECUTABLE_ROUTE_NOT_SELECTED
scenario_S4=OFFICIAL_WORKSITE_YEAR_F41_DIRECT_EARNED_AMOUNT_NA_GATE_FAILED_AND_ROUTE_NOT_SELECTED
same_family_BuildingHUB=PERMIT_START_APPROVAL_COUNT_ONE_FAMILY
same_family_KECO=INFLOW_TREATMENT_DISCHARGE_ONE_FAMILY
n_numeric_proxy_families=0
n_independent_numeric_proxies=0
V1=EXECUTABLE_METADATA_ONLY
V2=EXECUTABLE_RUBRIC_ONLY
V3=NOT_EXECUTABLE_NO_NUMERIC_PROXY
V4=NOT_EXECUTABLE_NO_INTENDED_PROXY_OR_CONTROL
V5=NOT_EXECUTABLE_NO_PROXY_AGGREGATE
V6=NOT_EXECUTABLE_NO_PROXY_AND_NO_INDEPENDENT_EVENT_REGISTRY
V7=NOT_EXECUTABLE_NO_NUMERIC_MAPPING
V8=NOT_EXECUTABLE_NO_PROXY_SERIES_OR_INDEPENDENT_CRITERION
V9=EXECUTABLE_FAIL_CLOSED_FIXTURE_ONLY
production_epsilon=NONE
zero_rule=NO_PRODUCTION_COMPOSITION_ROWS_I_CROSSREVIEW_RULE_FOR_FIXTURE_ONLY
composition_rule=ONE_ROW_PER_SECTOR_YEAR_METHOD_FAMILY_SCENARIO_DOF_ONE_TOL_1E-12
buildinghub_label=current_snapshot_retrospective_reconstruction
buildinghub_limitations=LIMITED_PK_SEMANTICS_AND_LIMITED_EFFECTIVE_DATE
active_numeric_scenarios=0
production_local_sensitivity_configurations=0
production_global_sensitivity_configurations=0
production_source_removal_runs=0
metadata_validation_runs=1
V9_fixture_runs=1
allowed_metadata_outputs=data/processed/phase288_proxy_registry.csv|data/processed/phase288_pohang_proxy_evidence_sidecar.csv|data/processed/phase288_execution_manifest.json
metadata_sidecar_columns=schema_version|selected_route|source_id|source_family_id|source_route|use_decision|reference_period|historical_vintage_status|geography|spatial_gate|construct_role|raw_sha256|local_raw_path|limitation|accuracy_status|baseline_link_status
empty_numeric_outputs=data/processed/phase288_spatial_attribution_audit.csv|data/processed/phase288_proxy_scenarios.csv|data/processed/phase288_proxy_validation_diagnostics.csv|data/processed/phase288_sensitivity_results.csv|data/processed/phase288_confidence_scores.csv
metadata_sidecar_rows=8
numeric_output_data_rows=0
independent_actual_rows=0
accuracy_metric_rows=0
Phase279_modified=false
final_cube_modified=false
external_actual_contact_allowed=false
stop_on=HASH_MISMATCH_OR_PROTECTED_DIFF_OR_VALUE_PARSE_OR_NUMERIC_ROW_OR_SLOT_DRIFT_OR_FAMILY_INFLATION_OR_LABEL_LOSS_OR_OUTPUT_DRIFT_OR_EXTERNAL_CONTACT
LOCK_END
```

`sol_contract_sha256=84a81a3fafcdbe6a66bf9432aa5a843366c8435d785ceda75d87800e82a02392`

## 6. 허용 해석과 불변 경계

Route C 구현이 통과하더라도 허용되는 해석은 “공식 source와 gap, route gate, vintage, 재개조건을 metadata로 보존했고 baseline artifact를 변경하지 않았다”뿐이다. source agreement, sum-to-one, accounting closure, synthetic fixture 또는 낮은 구현비용을 target 성능의 증거로 해석하지 않는다.

```text
selected_numeric_candidate=none
shadow_proxy_rows=0
scenario_share_rows=0
sensitivity_result_rows=0
confidence_score_rows=0
baseline_value_copied=false
baseline_value_modified=false
```

## 7. 단일 bounded end state 후보와 다음 evidence-acquisition action

`bounded_end_state_candidate=baseline_only_with_uncertainty_metadata`

`next_evidence_acquisition_action=검증 — 동결 C0~C4 source set의 local raw 존재·SHA, P0/P1 보호 hash, 8행 metadata-only sidecar 및 모든 numeric-shaped 파일 0행 계약을 한 번의 fail-closed local verifier run으로 확인한다. 외부 actual 문의·회신 대기·availability 확인은 하지 않는다.`
