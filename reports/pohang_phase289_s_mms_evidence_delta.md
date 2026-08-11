# 포항 Phase289 S-MMS E1 Evidence Delta

작성일: 2026-08-11

branch: `codex/pohang-phase289-upper-actual-analog-validation`

기준 HEAD: `89e42f376c400ae3fe586978beef1f0f71d8411f`

batch: `E1_S_MMS_SURVEY_VA_METADATA_PROVENANCE_SEAL`

최종 판정: **`E1 FAIL — STOP / NO PIVOT / NEXT SOL DELTA-ONLY`**

이 문서는 Sol Round 2 §8이 허용한 단 한 번의 metadata/provenance batch를 합산한 delta-only 입력이다. provider archive는 열거나 압축해제하지 않았고 target value, share, suppression mask, prediction, error 또는 metric을 만들지 않았다. Phase289 preregistration hash, model fit, outer unseal, WMAPE·5%·bootstrap과 shadow/final cube write는 실행하지 않았다.

## 1. Before / after metadata

### Upper actual registry — `S_KOSIS_MMS_KSIC10_2020_2022` 한 행

| field | before | after |
|---|---|---|
| target construct | shipment primary, survey VA secondary | `survey VA` primary fixed; shipment route not selected |
| raw path | proposed, not captured | `data/raw/phase289_upper_actual/S_KOSIS_MMS_KSIC10_2020_2022/provider_original` |
| raw inventory | not captured | provider filenames 3개, closed inventory 3/3 |
| raw hash | not captured | aggregate `4d5f5050814b06b0722911a4e067cba08db9b0327c90c8d3a097d5e5949ad5e8`; per-file 3/3 receipt match |
| current-batch value access | not acquired | `target_value_read_success=0`, parser/decompress 0 |
| source/schema | codebook 동결 필요 | survey VA·10인 이상·KSIC10은 부분 확인; exact item/unit, parent, suppression, other, code mapping은 unresolved |
| use decision | `GO_PREREGISTRATION_ONLY` | `E1_FAIL_STOP_NO_PIVOT_NEXT_SOL_DELTA_ONLY` |

Registry는 10행×25열을 유지했다. 목표 source 행 이외 9개 행의 canonical SHA-256은 전후 모두 `daa9df8aa5239adc6d673653055f38b65d1dbd8664f1b948ea59e2016b0bb67a`로 같았다.

### Prior exposure ledger — `R12` 한 행

| field | before | after |
|---|---|---|
| raw | `NOT_ACQUIRED` | closed provider inventory 3/3 acquired and byte hash verified |
| current E1 value read | `false` | `false` 유지; `target_value_read_success=0` |
| exact `DT_1FS1001_S` historical access | unresolved | `UNKNOWN` — PASS로 간주하지 않음 |
| successor `DT_1FS1101` overlap | unresolved | overlapping 2020–2022 block의 value/candidate/metric/selection 모두 `YES` |
| exposure booleans | false/false/false/false | successor overlap을 반영해 true/true/true/true; current batch false는 exposure history에서 별도 보존 |
| prior exposure status | schema-only unopened | `EXACT_SOURCE_HISTORICAL_ACCESS_UNKNOWN_SUCCESSOR_OVERLAP_EXPOSED_SELECTION` |
| confirmatory eligibility | `CONDITIONAL` | **`NO`** |

Ledger는 12행×49열을 유지했다. `R12` 이외 11개 행의 canonical SHA-256은 전후 모두 `89a5b1942e4eb44059cdee6c1e01b77b9395aaaee85776dd7c1e0604563a4953`로 같았다.

## 2. F / C / A evidence 합산

### F — raw provenance·vintage custodian

- provider original archive 3개를 `Content-Disposition` filename 그대로 보존했다.
- exact response-body byte SHA가 final-placement rehash와 모두 일치했다.
- inventory는 expected=3, observed=3, missing=0, unexpected=0, closed=true다.
- 현재 E1 batch에서 archive decompression, archive content listing, tabular/value/schema parser와 normalized target artifact 생성은 모두 0이다.
- generation date는 2020·2021 file `2023-02-01`, 2022 file `2024-01-31`로 보존했지만 first release로 승격하지 않았다. first-release는 `UNPROVEN`, revision은 `UNKNOWN`, historical as-of는 `PARTIAL_ARCHIVED_YEAR_FILES_NOT_FIRST_RELEASE_PROVEN`이다.

### C — source/schema/codebook

- value-free official evidence로 확인된 범위는 개별 사업체, 종사자 10인 이상 모집단, 사업체 소재지 귀속의 부분 근거, 연간 survey, 시도/시군구 공표 범위, KSIC10, survey-VA 정의다.
- schema manifest는 15행×47열이고 `(batch_id, source_id, manifest_row_id)` duplicate가 0이다.
- exact `DT_1FS1001_S` item code·unit, table industry level/code universe, same-universe explicit parent, confidentiality symbol·threshold·whole-block rule, other/unclassified semantics가 확인되지 않았다.
- 2020~2022 KOSIS region code와 official boundary의 complete·unique mapping, 자치구/일반구 유형과 code validity가 확인되지 않았다.
- 따라서 schema rows의 해당 상태는 `UNKNOWN_FAIL_CLOSED`이며 child 합을 parent로 쓰거나 hidden mass를 residual로 복원할 수 없다.

### A — lineage/prior exposure

- A의 structured E1 결과는 `PRIOR_OVERLAP=FAIL`이다.
- exact `DT_1FS1001_S`의 과거 value access는 `UNKNOWN`으로 남았다.
- successor `DT_1FS1101`의 동일 2020–2022 source/block overlap은 value·candidate·metric·selection이 모두 `YES`다. R09가 Phase5~9·109·269~275·285 노출을 구체적으로 보존한다.
- 현재 archive byte seal의 value-read 0은 정상이나 과거 노출 또는 successor collision을 소거하지 않는다.
- 보조 metadata-only exact-token scan은 exact-source 관련 path 17개, successor 관련 path 89개를 식별했다. 이 scan은 path 존재만 반환했고 prior prediction detail/value file을 출력하거나 파싱하지 않았다.

## 3. Access-control / blindness audit

| check | observed | 판정 |
|---|---:|---|
| access-log rows | 26 | sequence 1~26, unique·연속 |
| `target_value_read_success` 합 | 0 | PASS for current batch |
| `value_parser_ran` 합 | 0 | PASS |
| provider archive `schema_parser_ran` 합 | 0 | PASS |
| `archive_decompressed` 합 | 0 | PASS |
| receipt target value read attempts/success | 0 / 0 | PASS |
| normalized target artifacts | 0 | PASS |
| out-of-scope source pivot | false | PASS |
| exact historical access | `UNKNOWN` | **FAIL for confirmatory blindness** |
| successor source/block exposure | value/candidate/metric/selection `YES` | **FAIL** |

Access log는 F collection·receipt-validation 행을 append-only sequence로 보존하고 raw hash action도 기록한다. C와 I의 value-free metadata review는 archive parser/decompression을 실행하지 않았다. 그러나 이 current-batch receipt는 exact source의 모든 과거 actor/process 접근을 소급 증명하지 못하므로 Sol PASS 기준 2의 “`UNKNOWN`은 PASS가 아니다”를 충족하지 않는다.

Value-path deny 범위는 세 provider archive, 향후 target-bearing normalized derivative, share/residual/prediction/metric artifact다. E1에서는 normalized derivative를 만들지 않았고 implementation owner J는 참여하지 않았다. 이 FAIL 뒤 outer value allowlist는 계속 빈 집합이다.

## 4. Sol §8.5 PASS 기준 1–9 판정

| # | PASS 기준 | E1 관측 | 판정 |
|---:|---|---|---|
| 1 | provider archive 3개, HTTP receipt, closed inventory, SHA 일치 | 3/3 bytes·HTTP metadata·per-file SHA·closed inventory 확보 | **PASS** |
| 2 | current read 0, complete access log, prior value/candidate/metric/selection collision 0, UNKNOWN 0 | current batch read/parser/decompress 0이나 exact historical access UNKNOWN, successor overlap 4종 YES | **FAIL** |
| 3 | survey-VA, 10인 universe, province→sigungu, 사업체 소재지, KSIC10 official codebook 명시 | construct·threshold·KSIC10은 부분 확인; exact item/unit·geography code field와 explicit codebook linkage 미완료 | **FAIL** |
| 4 | same-source/unit/coverage/period explicit parent와 complete child universe | explicit same-universe parent와 exact child universe 미확인 | **FAIL** |
| 5 | suppression/other 규칙과 whole-block fail-closed 정책 확정 | official protection만 확인; exact symbol·threshold·other·whole-block rule UNKNOWN | **FAIL** |
| 6 | reference-year boundary와 KOSIS↔official mapping complete·unique | region code rows·parent/type·2020~2022 complete mapping 미확인 | **FAIL** |
| 7 | first-release/revision 및 fixed feature historical cutoff byte | first release UNPROVEN, revision UNKNOWN, strict feature cutoff byte 미확보 | **FAIL** |
| 8 | clean outer 최소 3 independent province×year cluster | exact history UNKNOWN·successor collision로 clean cluster 0 | **FAIL** |
| 9 | lineage·registry/ledger·access/verifier·보호 receipt 일치 | L이 raw 3/3·26행 access log·registry/ledger 단일행 delta·schema·보호 26·P0/P1·staged 11을 read-only 재검산 | **PASS** |

기준 1과 9는 PASS했고, 2~8이 FAIL이다. 하나의 FAIL만으로도 batch는 종료되므로 criterion 9의 L witness는 E1 결론을 뒤집지 않는다. L은 archive를 열거나 압축 해제하지 않고 provider bytes만 SHA-256으로 재해시했으며, `git diff --check`와 cached check도 PASS했다.

## 5. Exact FAIL reasons

1. exact `DT_1FS1001_S` historical value-access 상태가 `UNKNOWN`이다.
2. overlapping 2020–2022 successor `DT_1FS1101`가 value·candidate·metric·selection에 이미 노출됐다.
3. exact item code·unit 및 table-specific parent/child code universe가 없다.
4. 같은 source·unit·coverage·period의 explicit official parent와 complete child universe가 증명되지 않았다.
5. confidentiality symbol·threshold·whole-block suppression 정책과 other/unclassified mass 의미가 미확정이다.
6. 2020~2022 KOSIS↔official region/boundary mapping, parent code와 autonomous/general-gu 유형이 complete·unique하지 않다.
7. provider generation date는 first release가 아니며 revision ledger와 historical as-of predictor byte가 없다.
8. fixed Phase278-compatible feature의 fold-cutoff availability가 증명되지 않았다.
9. strict clean independent `province×year` cluster는 최소 3개가 아니라 0개다.

현재 batch value-read 0과 raw hash 3/3은 위 실패를 상쇄하지 않는다. 특히 byte seal은 integrity receipt이지 historical blindness 또는 confirmatory eligibility 증거가 아니다.

## 6. Stop / no-pivot와 다음 입력

Sol §8.6의 one-batch stop rule을 적용한다.

- S-MMS shipment, S-GRDP, 다른 연도·table, latest-revised 시간, 기존 industry replay 또는 joint view로 pivot하지 않는다.
- 새 source 검색, archive decompress, target value open, normalized target table, suppression reconstruction, candidate·feature/window 교체와 model tuning을 하지 않는다.
- Phase289 preregistration hash, baseline/candidate fit, prediction, WMAPE·5%·bootstrap 및 shadow/final cube를 만들지 않는다.
- 다음 행동은 Sol이 이 delta-only 문서만 읽고 bounded 상태를 갱신하는 것이다. 이 문서는 자동으로 대체 route를 선택하지 않는다.

## 7. Claim ceiling

허용 주장은 다음으로 제한한다.

> S-MMS provider archive 3개의 metadata/provenance byte seal과 current-batch value-read 0을 확인했으나, exact-source historical access UNKNOWN과 successor exposure collision 및 parent·suppression·boundary·vintage 미해결로 E1 strict eligibility는 FAIL했다. 검증된 축별 성능 후보는 없다.

금지 주장은 upper WMAPE point estimate, 평균 5%, baseline 개선, transfer grade A/B, joint PASS, fine shadow, 읍면동×소분류×월 정확도와 Phase279/final cube 교체다.

## 8. Current hashes·불변성 영수증

### Provider raw

| provider file | bytes | SHA-256 | receipt match |
|---|---:|---|---|
| `101_DT_1FS1001_S_Y_2020.zip` | 172,927 | `b99e815c968c589ad380a30018d4ed9c47e0481886e2759b64e0fbe4c7022c23` | yes |
| `101_DT_1FS1001_S_Y_2021.zip` | 174,621 | `e9a19805f58b8b339ded2d8cef1025295911a8c97964e9e1a630820ec6cb73a2` | yes |
| `101_DT_1FS1001_S_Y_2022.zip` | 175,126 | `b7a2ef8b536b53df9a2ae3a51671bac15ea10ac5cca8b8f333ea3561372c542b` | yes |

Closed raw aggregate는 filename byte-order로 정렬한 `provider_filename + NUL + file_sha256 + LF` bytes의 SHA-256이며 `4d5f5050814b06b0722911a4e067cba08db9b0327c90c8d3a097d5e5949ad5e8`이다.

### Metadata·delta artifacts

| path | current SHA-256 | 상태 |
|---|---|---|
| `reports/pohang_phase289_sol_council_decision.md` | `e179865817fdb0514f6cfc8e83a053d8a07044d934f39114cf2025382dcd946b` | read-only |
| `data/processed/phase289_s_mms_provenance_receipt.json` | `59c004b3565a8e5565a18de26edf31c4cd7f368674c72552ddb49c09f6e4d327` | unchanged |
| `data/processed/phase289_s_mms_access_log.jsonl` | `a71ae6e830771e53a1cd5642b92a604c306fc097083b6fd9457d90fd4f461a20` | unchanged |
| `data/processed/phase289_s_mms_schema_key_manifest.csv` | `6a67e68b390efca454545ef0980294a06aa93c1c80ecf4ce4edd513c12e9baea` | unchanged; 15×47, forbidden result columns 0 |
| `data/processed/phase289_upper_actual_registry.csv` | `bee060dc51b70f0aba4cdf3b5035aa0964ab81c3632dc995ac902ad8af7cb914` | S-MMS row-only delta; 10×25 |
| `data/processed/phase289_prior_exposure_ledger.csv` | `ed30666a86de142106230edd506e5815558a1cc096949ade401dfae1bfeaf514` | R12 row-only delta; 12×49 |
| `reports/partial_statistics_estimation_phase269_pohang_manufacturing_rolling_employee_blend.md` | `1ca3c18a01786de47dfe73184277da7c381648f67d4fc6a015df3aa55e157e94` | successor exposure evidence, read-only |

Phase288 receipt상 보호 26, staged nationwide 11, final cube 불변이 PASS이며 A도 staged restricted patch `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4` 불변을 재확인했다. 본 lane은 receipt/log/schema/raw, Phase279, P0/P1을 수정하지 않았다.

## 9. 최종 상태

```text
batch=E1_S_MMS_SURVEY_VA_METADATA_PROVENANCE_SEAL
decision=FAIL
current_batch_target_value_read_success=0
archive_decompressed=0
value_parser_runs=0
exact_source_historical_access=UNKNOWN
successor_overlap_value=YES
successor_overlap_candidate=YES
successor_overlap_metric=YES
successor_overlap_selection=YES
confirmatory_eligibility=NO
selected_axis_routes=NONE
selected_joint_route=NONE
preregistration_created=false
model_trained=false
metric_created=false
no_pivot=true
next_review_input=SOL_DELTA_ONLY
```
