# Phase288 Adversarial Red-Team

감사일: 2026-08-11
역할: `K adversarial_red_team`
감사 branch: `codex/pohang-phase288-no-actual-proxy-evidence`
단일 verdict: **`approve_with_limits`**
승인 범위: **Route C metadata-only package 및 `baseline_only_with_uncertainty_metadata` 종료 후보에 한정**
delta 재감사: **current-status 정합성·raw 12개 전수 inventory 두 지적 해소 확인**

## 범위와 비열람 경계

개정 Goal 2,060행, 상위 `AGENTS.md`, Sol 판정, claim·goal status·current status·estimand·source·F41·F37·validation·uncertainty·confidence 보고서, implementation runner·verifier·test, execution manifest, source ledger와 Phase288 CSV를 읽었다. A~I 독립 memo 9개와 고정 cross-review 6개의 존재 및 source/slot 관련 반박도 확인했다.

다음 값은 열거나 파싱하지 않았다.

- target actual 또는 hidden outcome
- Phase279 cell·prediction·metric·result 값
- final cube cell 값
- 보호 baseline의 share 값

Phase279 directory와 final cube는 파일 bytes의 SHA-256만 계산했다. runner·verifier도 해당 보호 경로에 대해 file/directory hash만 계산하며 parquet/CSV cell parser를 호출하지 않는 것을 코드 검색으로 확인했다.

이 판정은 “매출 정확도가 확인됐다”는 판정이 아니다. Route C가 값 없는 provenance·gap metadata 경계 안에서 fail-closed로 동작하는지만 승인한다.

## 독립 재실행

초기 감사에서 다음 명령을 직접 재실행했다.

```text
.venv/bin/python -m pytest -q tests/test_phase288_pohang_no_actual_proxy_evidence.py
.venv/bin/python scripts/run_phase288_pohang_no_actual_proxy_evidence.py
.venv/bin/python scripts/verify_phase288_pohang_no_actual_proxy_evidence.py
```

초기 결과:

```text
34 passed
Phase288 Route-C metadata runner: PASS
Phase288 Route-C verification: PASS
source_rows=8
sidecar_rows=8
numeric_output_rows=0
independent_actual_rows=0
accuracy_metric_rows=0
protected_paths=26
staged_11_unchanged=true
final_cube_modified=false
```

두 수정 후 delta 감사에서는 다른 output을 다시 쓰지 않고 35개 test와 verifier를 read-only로 직접 재실행해 모두 PASS를 확인했다. 수정된 runner가 생성한 manifest의 `raw_inventory` 전체를 독립 해시 결과와 대조했다.

```text
35 passed
Phase288 Route-C verification: PASS
raw_inventory observed=12 manifest=12 exact_match=true
primary=8 auxiliary=4 total=12
```

여기서 `PASS`는 software·provenance·계약 검사를 뜻한다. V3~V8 empirical validation, shadow proxy, target accuracy 또는 운영 채택을 뜻하지 않는다.

### Lock·input·protected hash 독립 재계산

| lock | 독립 계산 SHA-256 | 동결값 일치 |
| --- | --- | --- |
| Sol `LOCK_BEGIN`~`LOCK_END` | `84a81a3fafcdbe6a66bf9432aa5a843366c8435d785ceda75d87800e82a02392` | 일치 |
| C0 claim contract | `9444b13321b8e5a15fcccc9bb7611fd913ef173bfaec4ead00d98e13ca95cc18` | 일치 |
| C1 source ledger | `6672f154304699afac62b82b70e37d3bbefe6019a00fd948508f45a8d0a66b26` | 일치 |
| C2 Phase287 BuildingHUB manifest | `9778e6b14a89f76c2aafb4048107d1f3819e417e51f39af21f3728fc5b3f88be` | 일치 |
| C3 Phase287 coverage audit | `992285291309461f1b783d4ad4a7d7e54a9ef6ed13d3ac064872388b33a13abd` | 일치 |
| C4 Phase286 F37 mapping audit | `af37d26c9b5e7477b0305d60b5a8435ce94b6a4fa964e310067d38160b0bbaf0` | 일치 |
| P0 final cube bytes | `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63` | 일치 |
| P1 Phase279 directory aggregate, 3 files | `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3` | 일치 |

P1은 정렬한 `relative_path + NUL + file_sha256` 문자열을 LF로 연결한 뒤 해시했으며 cell 값은 읽지 않았다. Sol 문서 mtime은 implementation 파일과 출력보다 앞서고, runner·manifest는 Sol lock hash를 요구한다. 따라서 현재 파일계보는 사전 lock과 일관된다. 다만 Phase288 전체가 아직 uncommitted이므로 이 순서는 외부적으로 불변인 preregistration timestamp까지 증명하지는 않는다.

## 공격별 판정

| 공격 | 판정 | 재검산 결과 |
| --- | --- | --- |
| proxy를 target actual로 오인 | 방어됨 | sidecar 전 행이 `NOT_ESTIMABLE_NO_INDEPENDENT_ACTUAL`; prediction·actual·error·accuracy 값 열 없음 |
| 수행지·service area·사업체 소재지 혼동 | 방어됨 | F41/F37 모두 `UNMAPPED_GATE_FAILED`; Route C numeric mapping 0행; 주소 shortcut 0행 |
| post-hoc source 선택 | 제한적으로 방어됨 | C0~C4/P0/P1과 source 8개가 Sol block에 hash-lock됐고 결과보다 파일시각이 앞선다. 다만 pre-run Git commit/tag는 없어 외부 불변 timestamp는 아니다. |
| post-hoc scenario/slot 교체 | 방어됨 | S0~S4만 존재하며 S4는 공식 수행지×연도×F41 당해 직접시공 기성으로 동결, 현재 `NA_GATE_FAILED`; 허가건수·계약액으로 대체하지 않음 |
| current snapshot의 historical 승격 | 방어됨 | `current_snapshot_retrospective_reconstruction`, `LIMITED_PK_SEMANTICS`, `LIMITED_EFFECTIVE_DATE`가 manifest·report·sidecar에 보존됨 |
| same-family independence inflation | 방어됨 | BuildingHUB event는 한 family, K-eco fields도 한 family; production numeric family와 independent proxy 모두 0 |
| `NOT_EXECUTABLE`을 0 또는 PASS로 치환 | 대체로 방어됨 | V3~V8은 명시적 `NOT_EXECUTABLE`; numeric diagnostics 0행. 빈 행은 manifest의 `ROUTE_C_NO_NUMERIC_PROXY`로 설명됨 |
| V9 synthetic를 empirical evidence로 승격 | 방어됨 | V9는 `EXECUTABLE_FAIL_CLOSED_FIXTURE_ONLY`; 보고서가 software contract만 증명한다고 명시 |
| closure/accounting을 accuracy evidence로 승격 | 방어됨, 표시상 주의 | 보고서는 명확히 금지한다. 다만 manifest의 `all_scenario_shares_sum_to_one=true`, `nonfinite_predictions=0`, `negative_shares=0`은 0행에서의 공허한 invariant이므로 empirical 결과로 인용하면 안 됨 |
| 임의 evidence score로 route 정당화 | 제한적으로 방어됨 | Sol의 59점은 calibration 없는 readiness 요약이지만 Route C 선택은 A/B spatial hard-gate FAIL에 의해 결정됐다. confidence 결과는 점수를 재사용하지 않고 `NOT_GRADED_METADATA_ONLY`임 |
| 빈 numeric 파일을 0 outcome으로 해석 | 방어됨, 소비자 주의 | 다섯 numeric-shaped CSV가 header-only이고 manifest에 empty reason이 있다. 소비자가 manifest를 무시하면 0 변화로 오인할 수 있으므로 단독 배포 금지 |
| sidecar numeric leakage | 방어됨 | 16개 허용 metadata 열과 8개 source 행뿐이며 baseline/proxy share, activity, prediction, error, interval, rank, distance, evidence score 없음 |
| final cube 연결 | 방어됨 | P0 hash 일치, working-tree·index diff 경로 없음, `baseline_link_status=IDENTITY_REFERENCE_ONLY_NO_VALUE_READ` |
| 금지된 긍정 주장 | 방어됨 | 광범위 문맥검색에서 발견된 문구는 금지목록·테스트 fixture·부정/경고 문장뿐이며 positive result claim은 발견하지 못함 |
| stale current-status가 Sol lock과 충돌 | **해소** | 90%, Route C `VALIDATION_ONLY`, implementation metadata-only 완료, S4 공식 당해 직접시공 기성 `NA_GATE_FAILED` 표시를 직접 대조함 |
| auxiliary raw가 manifest에서 누락 | **해소** | manifest·runner·verifier·test가 primary 8 + auxiliary 4 = exact 12-file closed inventory와 SHA를 검증함 |

## Numeric leakage 감사

### CSV header·row 독립 검사

| 파일 | field 수 | data row 수 | 판정 |
| --- | ---: | ---: | --- |
| `phase288_source_ledger.csv` | 20 | 8 | 공식 source metadata |
| `phase288_proxy_registry.csv` | 25 | 8 | source metadata projection |
| `phase288_pohang_proxy_evidence_sidecar.csv` | 16 | 8 | Route C evidence-gap metadata |
| `phase288_spatial_attribution_audit.csv` | 10 | 0 | mapping outcome 없음 |
| `phase288_proxy_scenarios.csv` | 11 | 0 | scenario outcome 없음 |
| `phase288_proxy_validation_diagnostics.csv` | 6 | 0 | empirical diagnostic 없음 |
| `phase288_sensitivity_results.csv` | 7 | 0 | sensitivity outcome 없음 |
| `phase288_confidence_scores.csv` | 6 | 0 | score·grade outcome 없음 |

7개 output CSV의 SHA-256을 manifest와 별도 계산해 모두 일치시켰다. sidecar·registry에서 numeric-result 의미를 갖는 `baseline_share`, `proxy_share`, `prediction`, `error`, `mae`, `wape`, `interval`, `median`, `min`, `max`, `iqr`, `rank`, `distance` 열이 없음을 확인했다.

metadata 안의 날짜, source 수, 문서 설명에 포함된 시설용량·페이지 행수 같은 숫자는 source provenance 문장이지 target cell 또는 proxy output이 아니다. 그러나 이를 별도 분석 input으로 재사용하는 것은 현재 Route C 승인 범위 밖이다.

다섯 빈 numeric CSV의 row count 0은 다음 중 어느 것도 뜻하지 않는다.

- 관측 activity가 0
- 남·북구 share가 0 또는 50:50
- 변화가 0
- 오차가 0
- 불확실성이 0
- validation PASS

## 공간·construct·vintage 판정

### F41

BuildingHUB는 허가·실착공·사용승인 시점과 연면적을 가진 **공사 수행지 건축행정 activity**다. 사업체 소재지 KSIC F41 연간 매출이 아니다. event-date historical boundary, 수행지→사업체 소재지 bridge, 건축/토목·F41/F42·원하도급·민간/공공·당해 기성·취소변경 lineage가 없다. 현재 numeric route에는 공식 spatial/construct hard veto가 유지된다.

### F37

K-eco 자료는 시설별 물리적 유입·처리·방류 activity다. 시설주소는 하수 발생지나 service area가 아니다. 14개 시설 모두 공식 남·북구 service fraction이 없고, versioned polygon·origin-flow·cross-boundary·통폐합 crosswalk도 없다. Route B의 `blocked_by_missing_spatial_attribution`을 해제할 근거가 없다.

### Route C

Route C는 PIP, code-prefix 배분, 시설주소, 인구·면적·용량 가중, baseline 값 복사 또는 source blending을 실행하지 않았다. 그러므로 새로운 공간귀속의 정확성을 주장할 수 없지만, 잘못된 공간귀속을 생성하지 않았다는 metadata-only 계약은 지켰다.

## Validation·confidence 공격

- V1은 source ledger 8행, mandatory provenance, raw hash 및 제한된 API/file-universe receipt만 검사한다. 현실 경제활동 모집단 coverage PASS가 아니다.
- V2는 construct gap을 enum·문장으로 보존한 rubric이다. target alignment의 empirical grade가 아니다.
- V3~V8은 전제가 없어 `NOT_EXECUTABLE`이다. 0점·PASS·양호한 placebo로 바꾸지 않았다.
- V9을 포함한 35개 test는 composition·spatial·scenario·raw inventory·hash·fail-closed software fixture다. 포항 empirical recovery가 아니다.
- production scenario·sensitivity·confidence row는 모두 0이다.
- Sol의 Route C 59점은 confidence score가 아니며, output confidence는 `NOT_GRADED_METADATA_ONLY`다.

Verifier가 runner module을 import해 동일 상수·helper 일부를 공유하므로 완전히 독립된 이중구현은 아니다. 이번 red-team은 이를 보완하기 위해 lock/input/protected/raw/output hash, CSV header·row와 금지문맥을 별도로 계산했다. 그래도 향후 두 파일이 함께 잘못 변경되는 common-mode risk는 남으므로 L 감사에서 독립 shell/hash receipt를 보존해야 한다.

## 보호·final-cube 감사

- final cube P0 SHA-256은 동결값과 일치한다.
- Phase279 P1 directory aggregate는 3개 파일에서 동결값과 일치한다.
- P0/P1은 worktree와 index의 변경경로에 없다.
- Phase287 manifest가 정한 protected path 26개는 pre/post/current receipt가 일치한다.
- 기존 staged 11개는 exact path set, cached patch SHA `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`와 index blob receipt가 유지됐다.
- final cube 또는 Phase279 값을 sidecar로 복사하거나 numeric 연결한 열은 없다.

### Raw provenance delta — 해소

ledger가 직접 참조한 primary raw 8개와 비입력 보조 raw 4개를 합한 exact 12-file pathset을 직접 재계산했다. manifest의 `raw_inventory`는 `primary_count=8`, `auxiliary_count=4`, `total_count=12`를 기록하고, `all_files` 12개 path·SHA가 현 directory와 exact match했다. runner는 directory에 추가·누락 file이 있으면 fail-closed하고 verifier와 신규 35번째 test가 이 계약을 자동 재검사한다. red-team은 이와 별도로 shell SHA와 manifest JSON을 독립 대조했다.

| raw 구분 | file 수 | manifest SHA 전수 일치 | 판정 |
| --- | ---: | --- | --- |
| ledger-linked primary | 8 | 8/8 | PASS |
| auxiliary support raw | 4 | 4/4 | PASS |
| closed directory total | 12 | 12/12 | PASS |

## 치명적 blocker와 veto

### Numeric·shadow route에 대한 치명적 veto

1. independent target actual은 0행이다.
2. F41은 수행지→사업체 소재지, 산업·역할·당해 기성·historical vintage bridge가 없다.
3. F37은 공식 service fraction·versioned polygon·origin-flow attribution이 없다.
4. independent numeric proxy family가 0개이고 V3~V8이 실행 불가다.

따라서 accuracy, shadow share, uncertainty range, evidence A~C grade, baseline 교체와 final-cube 연결은 모두 veto한다.

### Delta blocker 해소 및 남은 scope limit

1. **해소 — current status:** 90%, cross-review 6 pair 완료, Route C `VALIDATION_ONLY`, metadata-only implementation 완료로 정합화됐다. S4는 공식 당해 직접시공 기성으로 고정되고 `NA_GATE_FAILED_AND_ROUTE_NOT_SELECTED`로 표시됐으며 허가건수·계약총액으로 대체되지 않았다.
2. **해소 — raw 12:** manifest·runner·verifier·test에 primary 8 + auxiliary 4 closed inventory가 추가됐고 12/12 path·SHA exact match를 독립 확인했다.
3. **남은 도구 한계:** verifier의 긍정주장 scan은 `pohang_phase288_*.md` 일부를 대상으로 하고 claim·Sol을 제외하며, verifier가 runner contract를 import한다. 수동 문맥감사와 독립 shell/hash 재계산으로 보완했으며 positive claim이나 hash drift를 찾지 못했다.
4. **남은 마감 절차:** `reports/reproducibility_git_audit_288.md`는 수정 전 provisional 판정을 담고 있어 delta 결과로 갱신되어야 하고, final handoff·scoped commit·push는 아직 마감 전이다. 이는 Route C metadata package의 red-team blocker는 아니지만 Phase 전체 100% 완료 영수증은 아니다.

## 최종 verdict

**`approve_with_limits`**

Route C implementation은 다음 bounded end state 후보를 지지하는 데 필요한 metadata-only 계약을 지켰다.

```text
bounded_end_state=baseline_only_with_uncertainty_metadata
numeric_candidate_selected=false
shadow_proxy_rows=0
scenario_share_rows=0
sensitivity_result_rows=0
confidence_score_rows=0
Phase279_modified=false
final_cube_modified=false
```

승인은 source provenance·construct/spatial/vintage gap·검증 실행가능성·보호 hash metadata의 발행에만 적용한다. `proxy_framework_qualified_for_shadow_use`, accuracy PASS, 성능개선, operational adoption 또는 final-cube 연결은 승인하지 않는다.

현재 metadata package 자체를 `blocked_by_missing_evidence` 또는 `reject`로 판정하지 않은 이유는, 근거가 없는 numeric 경로를 실제로 차단하고 0행·NOT_ESTIMABLE·NOT_EXECUTABLE 상태를 보존했으며 이번 두 delta blocker도 해소했기 때문이다. 반대로 무제한 `approve`가 아닌 이유는 승인 대상이 본질적으로 metadata-only이고, independent actual·numeric proxy·V3~V8·empirical confidence가 없어 accuracy·shadow·adoption으로 확장할 수 없기 때문이다. 도구 common-mode와 미완료 Git·handoff는 final process audit에서 계속 제한한다.

## 허용 주장과 금지 주장

### 허용 주장

- 공식 source 8개의 primary raw·URL·기간·vintage·limitation metadata와 SHA를 재현했다.
- BuildingHUB current API universe의 73,008 raw/observed PK receipt와 F37 14/14 spatial gate FAIL을 보존했다.
- Route A/B의 construct·spatial·vintage bridge가 불충분해 numeric mapping을 실행하지 않았다.
- Route C sidecar 8행은 evidence-gap metadata이며 target prediction이 아니다.
- Phase279와 final cube bytes는 동결 hash와 일치한다.
- raw 12개 closed inventory와 V9를 포함한 software fixture 35개가 통과했다.
- actual 부재로 남·북구 매출 정확도는 평가할 수 없다.

### 금지 주장

- 남·북구 매출 정확도·MAE·WAPE가 개선됐다.
- 실제 매출을 더 잘 예측하거나 독립검증을 통과했다.
- 통계적 유의성, calibration 또는 empirical confidence가 확인됐다.
- source agreement, closure, accounting 또는 synthetic PASS가 target accuracy를 증명한다.
- 빈 numeric 파일이 0 outcome·무변화·무불확실성을 뜻한다.
- 수행지·시설주소·service area가 사업체 소재지 매출과 동일하다.
- current snapshot이 historical as-of vintage다.
- Sol 59점 또는 `NOT_GRADED_METADATA_ONLY`가 accuracy grade다.
- F41/F37 proxy가 공식 매출통계를 대체하거나 final cube에 연결될 수 있다.

## 다음 단일 행동

**L reproducibility/accounting guard가 이번 두 delta 해소, 35/35 test·verifier PASS, raw 12/12·P0/P1·protected 26·staged 11 재검산을 provisional 보고서에 반영해 `PASS_PRE_COMMIT`으로 갱신한다.**
