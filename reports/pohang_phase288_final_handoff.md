# 포항 산업활력 Phase288 최종 Handoff

작성 기준일: 2026-08-11
브랜치: `codex/pohang-phase288-no-actual-proxy-evidence`
기준 HEAD: `08854dd76287310c44e81388860a8d69a549fff3`
선택 경로: `Route C — Baseline uncertainty metadata`
승인 행동: `VALIDATION_ONLY`
bounded end state: `baseline_only_with_uncertainty_metadata`
red-team: `approve_with_limits`
final cube: `unchanged`

## 1. 최종 결론

독립적인 일반구×KSIC 중분류×연간 매출 actual은 영구적으로 0행이다. Phase288은 이를 proxy나 synthetic 값으로 대체하지 않았다.

F41 Route A는 공식 BuildingHUB·조달·포항시 지급·상위축 자료가 있으나 event-time 공간귀속, 역사 경계·vintage, 당해 기성, F41/F42·건축/토목·원하도급 coverage와 수행지→사업체 소재지 bridge가 없어 spatial hard gate를 통과하지 못했다.

F37 Route B는 2015~2024 시설 activity history가 있으나 14개 시설 모두 공식 남·북구 service fraction이 없고 재현 가능한 versioned polygon·발생지 유량귀속도 없어 spatial hard gate를 통과하지 못했다.

따라서 Sol은 Route A 40점, Route B 28점, Route C 59점으로 판정하고 Route C만 선택했다. 점수는 evidence readiness이며 target accuracy 또는 baseline 우월성의 수치가 아니다.

Route C는 baseline 값을 읽거나 복사하지 않고 hash-only reference로 보존했다. 공식 source registry 8행과 metadata sidecar 8행만 제공하며 spatial/scenario/validation/sensitivity/confidence numeric-shaped 파일은 모두 header-only·0행이다.

## 2. 무엇이 개선됐는가

새로운 target 성능은 평가하지 않았다. 개선된 것은 evidence 관리와 fail-closed 검증이다.

1. actual 영구 부재를 코드·manifest·보고서의 invariant로 고정했다.
2. target, F41 수행지 activity, F37 발생·시설 activity와 baseline을 서로 다른 estimand로 분리했다.
3. F41 4개·F37 4개 공식 source를 8행 ledger로 정리했다.
4. 대표 raw 8개와 보조 raw 4개, 총 12개 exact path·SHA inventory를 만들었다.
5. F37 14/14 mapping failure를 numeric share 생성 차단조건으로 구현했다.
6. BuildingHUB의 73,008행·73,008 observed unique PK를 current API universe의 metadata receipt로만 사용했다.
7. 같은 BuildingHUB/K-eco 파생 field를 독립 source로 부풀리지 않았다.
8. V1·V2·V9만 허용 범위에서 실행하고 V3~V8은 전제 부재를 명시적으로 보존했다.
9. 두 구를 한 개의 2-part composition·1자유도로 다루는 synthetic contract를 구현했다.
10. spatial·claim·composition·sensitivity·provenance·hash mutation을 포함한 35개 test를 추가했다.
11. Phase279, final cube, 보호 26경로와 기존 staged 11을 byte-level로 보존했다.
12. source gap과 연구 재개조건을 8행 sidecar로 제공하되 baseline 값을 노출하거나 변경하지 않았다.

## 3. Final output 요약

| 출력 | 행수 | 의미 |
| --- | ---: | --- |
| source ledger | 8 | 공식 source provenance |
| proxy registry | 8 | metadata-only projection |
| evidence sidecar | 8 | source별 construct·spatial·vintage gap |
| spatial attribution audit | 0 | numeric mapping 없음 |
| proxy scenarios | 0 | active scenario 없음 |
| validation diagnostics | 0 | numeric diagnostic 없음 |
| sensitivity results | 0 | production sensitivity 없음 |
| confidence scores | 0 | numeric grade 없음 |
| independent actual | 0 | 영구 부재 계약 |
| accuracy metric | 0 | 생성 금지 |

0행 numeric-shaped 파일은 관측값 0이나 변화 없음이 아니라 `ROUTE_C_NO_NUMERIC_PROXY` 상태다.

## 4. 최종 질문 1 — actual 영구 부재 계약이 반영됐는가?

**예.** Claim contract, Sol lock, runner, verifier, manifest와 sidecar에 다음을 기계적으로 고정했다.

```text
independent_actual_rows=0
accuracy_metric_rows=0
target_pseudo_actual_created=false
external_actual_contact_allowed=false
Phase279_modified=false
final_cube_modified=false
```

Phase287의 schema-only 문의 문서는 원문 SHA를 유지하면서 Phase288 sidecar에서 `archived_not_actionable_due_to_permanent_unavailability`로 폐기했다.

## 5. 최종 질문 2 — F41과 F37이 측정하는 estimand는 무엇인가?

- F41 BuildingHUB는 공사 수행지의 건축허가·실착공·사용승인 행정 event와 연면적을 측정한다.
- 조달·포항시 register는 각각 일부 공공계약과 시 발주 지급 event를 측정한다.
- F37 K-eco는 처리시설의 물리적 유입·처리·방류 activity를 측정한다.
- 하수도 GIS·시설 페이지는 current 처리구역 또는 시설 인프라 metadata를 제공한다.

어느 것도 사업체 소재 일반구의 연간 매출 target actual이 아니다.

## 6. 최종 질문 3 — target과 proxy 사이 bridge는 무엇인가?

### F41

```text
permit/worksite activity
  -> building/civil and F41/F42 scope
  -> contractor role and annual earned amount
  -> establishment/local-unit geography
  -> annual establishment sales
```

산업범위, 당해 기성, 계약/version, 시공자 role과 사업체 소재지 bridge가 빠져 있다.

### F37

```text
sewage origin/service area
  -> sewer network and cross-boundary flow
  -> treatment facility activity
  -> operator/local unit and KSIC F37
  -> billing and annual sales
```

service fraction·발생지 flow·시설 lineage와 operator/청구 bridge가 빠져 있다.

## 7. 최종 질문 4 — 공식 공간귀속을 확보했는가?

**Target용 공식 공간귀속은 확보하지 못했다.**

- F41의 current 수행지 code는 존재하지만 event-date historical boundary와 수행지→사업체 소재지 연결이 없다.
- F37은 14/14 시설에서 공식 service fraction이 없고 versioned polygon·origin-flow도 없다.
- 시설주소·사업명 text·기관주소·업체주소·인구·면적·용량 shortcut을 사용하지 않았다.

## 8. 최종 질문 5 — 복수 proxy가 수렴하는가?

**판정 불가다.** Production numeric proxy가 0개이고 independent numeric family도 0개다. 허가·실착공·사용승인은 한 BuildingHUB family이며 유입·처리·방류도 한 K-eco facility lineage다. 같은 family의 파생값을 독립 triangulation으로 세지 않았다.

## 9. 최종 질문 6 — negative control과 구별되는가?

`NOT_EXECUTABLE_NO_INTENDED_PROXY_OR_CONTROL`이다. F41/F42 공식 mapping, F37 정상 service mapping과 독립 intended series가 없으므로 control PASS를 선언하지 않았다. Synthetic spatial·year·future fixture는 software contract일 뿐 empirical evidence가 아니다.

## 10. 최종 질문 7 — t+1 또는 current snapshot revision 신호는?

Production t-2~t+1 series와 독립 criterion이 없어 `NOT_EXECUTABLE`이다. Synthetic test에서는 future offset과 정상 activity delay를 분리했다.

BuildingHUB는 계속 다음 상태다.

```text
current_snapshot_retrospective_reconstruction
LIMITED_PK_SEMANTICS
LIMITED_EFFECTIVE_DATE
```

과거 event date가 존재해도 historical as-of predictor로 승격하지 않는다.

## 11. 최종 질문 8 — 대형사업·mapping 가정에 얼마나 민감한가?

수치화하지 못했다. Stable official project/version entity, 기성금액, 미관측 activity mass와 정상 spatial mapping이 없기 때문이다.

- top-k·winsorization·duration spreading production run: 0
- attribution·lag·window configuration: 0
- source-removal run: 0
- open structural uncertainty: true

35개 test는 top-k와 source-removal의 deterministic software 규칙을 검사하지만 포항 empirical sensitivity를 제공하지 않는다.

## 12. 최종 질문 9 — 상위축 actual과 어느 수준에서 일관적인가?

상위축 검증은 실행하지 않았다. 동일 API additivity, Phase283 회계 27/27와 보호 hash는 회계·software guard일 뿐 proxy의 남·북구 target 근거가 아니다. 전국 건설수주 방법론과 하수도통계는 semantic reference로만 사용했다.

## 13. 최종 질문 10 — confidence grade는 무엇에 기반하는가?

Numeric grade를 만들지 않았다.

```text
confidence_grade=NOT_GRADED_METADATA_ONLY
confidence_is_accuracy=false
numeric_evidence_score_created=false
```

공식 source quality와 vintage label은 문서화됐지만 공간 hard gate, 독립 proxy, controls와 sensitivity가 충족되지 않아 A~E 점수등급을 부여하지 않았다. Sol의 59점은 Route C readiness이지 confidence grade가 아니다.

## 14. 최종 질문 11 — baseline을 바꾸지 않고 제공할 정보는?

8행 metadata sidecar가 다음을 제공한다.

- source ID와 family
- source route와 use decision
- reference period와 historical vintage status
- geography와 spatial gate
- construct role
- raw path와 SHA
- limitation
- `NOT_ESTIMABLE_NO_INDEPENDENT_ACTUAL`
- `IDENTITY_REFERENCE_ONLY_NO_VALUE_READ`

baseline share, shadow share, point estimate, interval과 error는 포함하지 않는다.

## 15. 최종 질문 12 — shadow proxy를 유지할 가치가 있는가?

현재는 **numeric shadow를 유지할 근거가 없다.** BuildingHUB와 K-eco source 자체는 향후 자료연결 가능성을 위한 provenance registry로 유지할 가치가 있다. 허용 범위는 metadata·schema·coverage 진단이며 dashboard나 final cube의 병행 수치가 아니다.

## 16. 최종 질문 13 — 실제 모델 연구 재개에 필요한 변수는?

### F41

- 공사 수행지 기준 당해연도 직접시공 기성액
- stable project/contract/version과 취소·변경·정정
- 건축/토목·민간/공공·신축/수선 구분
- 원도급·하도급·공동도급 역할과 지분
- contractor의 유효시점 KSIC F41/F42와 local-unit 소재지
- historical release/revision metadata와 event-time 경계

### F37

- 시설별 versioned 처리구역 polygon
- 공식 남·북구 service fraction 또는 발생지별 유량계
- 역외·경계횡단 유입
- 시설 신설·폐지·분기·통합·처리구역 변경 crosswalk
- operator/local-unit·KSIC F37·청구/매출 bridge

새 알고리즘이나 간접 proxy만 추가되는 것은 target accuracy 연구 재개조건이 아니다.

## 17. 최종 질문 14 — bounded end state는?

`baseline_only_with_uncertainty_metadata`

근거는 다음과 같다.

- Route A/B spatial hard gate FAIL
- numeric proxy·scenario·sensitivity·confidence row 0
- official source provenance와 evidence gap은 재현 가능
- baseline·Phase279·final cube 불변
- red-team은 Route C metadata-only 범위에서 `approve_with_limits`

## 18. 검증 명령과 영수증

```bash
.venv/bin/python -m pytest -q tests/test_phase288_pohang_no_actual_proxy_evidence.py
.venv/bin/python scripts/run_phase288_pohang_no_actual_proxy_evidence.py
.venv/bin/python scripts/verify_phase288_pohang_no_actual_proxy_evidence.py
.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py
.venv/bin/python scripts/verify_phase287_pohang_independent_validation.py
.venv/bin/python scripts/verify_pohang_performance_pipeline.py
.venv/bin/python scripts/verify_pohang_submission_metrics.py
.venv/bin/python scripts/run_phase283_pohang_multiresolution_accounting_audit.py
.venv/bin/python scripts/verify_pohang_poster.py
```

현재 핵심 영수증:

- Phase288 tests: `35 passed`
- Route C runner: PASS
- Route C verifier: PASS
- source/sidecar: `8 / 8행`
- numeric output rows: `0`
- protected paths: `26 unchanged`
- staged nationwide paths: `11 unchanged`
- BuildingHUB metadata receipt: `73,008 raw / 73,008 observed unique PK`
- F37 mapping: `14/14 FAIL`, shortcut 0
- raw inventory: `primary 8 + auxiliary 4 = 12`
- Phase279/final cube: hash unchanged

전체 회귀·회계·pytest의 최종 영수증은 `reports/reproducibility_git_audit_288.md`가 권위 기록이다.

## 19. 필수 산출물

### 보고서 13개

- `pohang_phase288_goal_status.md`
- `pohang_phase288_no_actual_claim_contract.md`
- `pohang_phase288_estimand_proxy_contract.md`
- `pohang_phase288_source_registry.md`
- `pohang_phase288_f41_proxy_triangulation.md`
- `pohang_phase288_f37_spatial_feasibility.md`
- `pohang_phase288_no_actual_validation.md`
- `pohang_phase288_uncertainty_sensitivity.md`
- `pohang_phase288_confidence_grading.md`
- `pohang_phase288_sol_council_decision.md`
- `red_team_review_288.md`
- `reproducibility_git_audit_288.md`
- `pohang_phase288_final_handoff.md`

### 데이터 9개

- `phase288_source_ledger.csv`
- `phase288_proxy_registry.csv`
- `phase288_spatial_attribution_audit.csv`
- `phase288_proxy_scenarios.csv`
- `phase288_proxy_validation_diagnostics.csv`
- `phase288_sensitivity_results.csv`
- `phase288_confidence_scores.csv`
- `phase288_pohang_proxy_evidence_sidecar.csv`
- `phase288_execution_manifest.json`

### 코드 3개

- `scripts/run_phase288_pohang_no_actual_proxy_evidence.py`
- `scripts/verify_phase288_pohang_no_actual_proxy_evidence.py`
- `tests/test_phase288_pohang_no_actual_proxy_evidence.py`

## 20. Git 보호와 마감 상태

- 기존 전국 staged 11개 cached patch SHA: `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`
- Phase287 보호 26경로: 불변
- unrelated dirty/untracked 파일: scope 밖, 미수정·미커밋
- ignored `data/` 파일: exact `git add -f` pathspec만 허용
- broad `git add .`, reset, legacy raw overwrite: 미사용

Phase288 payload는 다음 다섯 개 scoped commit으로 분리해 push했다.

| 순서 | commit | 역할 |
| ---: | --- | --- |
| 1 | `423d047880451f80522b294d4cda442a5cb483ee` | goal·claim·council |
| 2 | `4d6bd2291de29899a2b7293df284aacf1933c5a8` | official source·route feasibility |
| 3 | `3292314dff451a51bb9dd00ec84a0f20e30d75fe` | Sol lock·Route C metadata |
| 4 | `5bfe4001067e614c206534599d00516f778d01bc` | validation·sensitivity·verifier |
| 5 | `b55675689f3af600bc7fb4357e5255dcb3a0ed7b` | red-team·repro·handoff |

첫 push에서 local·tracking·`ls-remote` tip은 모두 `b55675689f3af600bc7fb4357e5255dcb3a0ed7b`로 일치했다. remote branch는 `origin/codex/pohang-phase288-no-actual-proxy-evidence`다. 이 영수증과 100% 상태 갱신은 별도 closure commit으로 보존한다.

## 21. 다음 단일 행동

Phase288 내부의 필수 행동은 모두 종료됐다. 추가 source 검색, numeric mapping, 다른 업종 pivot 또는 외부 actual 문의를 수행하지 않는다.

별도 proxy evidence 연구는 §16의 공식 직접변수가 새로 확보될 때만 연다. target accuracy 연구는 동일 target 정의의 실제 관측 또는 법적으로 사용할 수 있는 직접 구별 금액 benchmark가 생기기 전에는 재개하지 않는다.
