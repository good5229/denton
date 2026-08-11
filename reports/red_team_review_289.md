# 포항 Phase289 적대적 레드팀 검토

## 판정

`verdict: approve_with_limits`

승인 범위는 **`blocked_by_missing_upper_actual`인 header-only evidence closure**에만
한정한다. 이 판정은 공간·산업·시간·결합 연산자의 성능, baseline 개선, 5% 달성,
전이 가능 후보 또는 fine-resolution shadow를 승인하지 않는다.

현재 Phase289에는 hard-gate eligible route가 0개이고 clean independent cluster도
0개다. prediction·metric·candidate ranking·negative-control 결과·preregistration은
생성되지 않았다. 따라서 이 패키지가 증명하는 것은 성능이 아니라, 부적격 actual을
열어 수치를 만들지 않고 기존 baseline과 final cube를 보존했다는 fail-closed 종료다.

## 감사 경계

- branch: `codex/pohang-phase289-upper-actual-analog-validation`
- baseline HEAD: `89e42f376c400ae3fe586978beef1f0f71d8411f`
- 읽은 권위 입력: Phase289 Goal 전체, Sol Round 2와 §13 delta final,
  E1 evidence delta, 해상도 대체 계약, upper-actual availability,
  prior-exposure·vintage matrix, A/F lineage·vintage memo, 통합 runner/verifier/tests,
  execution manifest, 7개 header-only CSV, 5개 blocked 결과 보고서와 5개 thin wrapper
- 열지 않은 입력: 세 provider ZIP의 archive content, actual cell value, prior prediction
  detail, target-derived share/residual, Phase279 cell, final cube cell
- raw 검사는 파일 bytes의 SHA-256 재계산만 수행했다. Phase283 runner는 기존 final
  cube의 내용을 파싱하므로 K의 비열람 경계에서는 실행하지 않았고, P0/P1과 보호
  26-path를 byte-hash receipt로 검증했다.

## 공격 결과

### 1. 상위 actual과 fine target의 construct 과장

**현재 산출물은 방어됨.** 다섯 blocked 보고서는 모두 `route=NONE`,
`NOT_ESTIMABLE`, clean cluster 0, metric 미생성을 명시한다. Survey VA를 국민계정
GVA로, shipment를 매출로, 시도→시군구를 포항 읍면동→소분류→월 성능으로
확장하지 않는다. transfer grade `E`도 성능 열위가 아니라 evidence 차단 등급으로
정의돼 있다.

### 2. Reconciliation을 accuracy로 포장

**현재 산출물은 방어됨.** Phase289 actual·prediction 행이 0이므로 reconciliation
전후 loss나 improvement 자체가 없다. 보고서는 Phase283 회계 closure, parent 합,
archive hash를 predictive accuracy로 해석하는 것을 명시적으로 금지한다. 기존
Phase283 accounting receipt는 기존 cube 보호 증거일 뿐 Phase289 성능 증거가 아니다.

### 3. prior actual 재사용·연구자 과적합·사후 pivot

**차단됨.** E1은 exact historical access가 `UNKNOWN`이고 successor 2020~2022
value/candidate/metric/selection 노출이 모두 `YES`라서 confirmatory eligibility를
`NO`로 닫았다. Sol은 다른 S-MMS item/year/table, GRDP, latest-revised temporal,
industry replay, joint view로의 pivot을 금지했다. runner도 selected route 4개를 모두
`NONE`, `no_pivot=true`로 고정한다.

단, current-batch `target_value_read_success=0`은 access log와 receipt에 기록된
작업만을 증명한다. OS 수준의 모든 과거 actor 접근 부재를 증명하지 않으므로 이를
“역사적으로 미열람”으로 표현해서는 안 된다. 패키지가 exact historical access를
`UNKNOWN`으로 유지한 것은 적절하다.

### 4. 대형 셀 WMAPE가 macro·small-cell을 은폐

**수치 평가에 진입하지 않아 해당 없음.** pooled WMAPE, macro WMAPE, APE,
p90, worst block, 신규 20% 초과 셀, bootstrap을 모두 생성하지 않았다. 따라서
대형 셀 집중 여부나 small-cell 성능을 좋거나 나쁘다고 말할 근거가 없다.
Header-only 결과를 이 진단들의 PASS로 해석하면 veto다.

### 5. 거짓 5% 주장

**발견되지 않음.** `five_percent_claim_created=false`, `metric_created=false`,
`numeric_result_rows=0`이 manifest와 보고서에 일치한다. 5%는 상위와 fine 모두
`NOT_ESTIMABLE`이다. “0행이므로 오차 0%” 또는 “검증 실패가 없으므로 5% 이내”와
같은 해석은 명시적으로 금지한다.

### 6. Header-only 출력을 성능 결과처럼 제시

**현재 산출물은 방어됨.** 7개 CSV는 각각 LF 기준 정확히 1줄이며 계약 header만
있고 data row는 0이다. result value·actual·prediction·metric·error·accuracy 계열
컬럼도 없다. 파일명이 `*_predictions.csv`인 것은 Goal의 필수 산출물명과 호환하기
위한 placeholder일 뿐, 보고서와 manifest가 이를 `BLOCKED_NOT_ESTIMABLE`로 설명한다.

### 7. 보호 경로와 Git drift

**현재 작업트리에서 PASS.** 보호 26-path map
`f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7`,
P0 final cube
`372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63`,
P1 Phase279
`b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3`,
기존 nationwide staged 11의 path-restricted binary patch
`be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`
가 재현됐다.

### 8. verifier 공통모드·사각지대

현재 bytes의 결론을 뒤집는 오류는 발견하지 않았지만 다음 제한이 있다.

1. verifier와 tests가 runner 모듈을 import해 상수·schema·hash·검사 함수를 공유한다.
   따라서 서로 독립적인 구현 두 개가 아니라 동일 계약의 이중 실행이다. K는 이를
   보완해 shell의 행 수·header 출력, raw `shasum`, 정적 call-graph 읽기와 금지
   artifact 검색을 별도로 수행했다.
2. `staged_11_receipt()`는 현재 index pathset이 정확히 기존 11개와 같아야 한다고
   요구한다. 이는 Sol §11의 “Phase289가 stage된 뒤 index 전체 path 수는 달라질 수
   있으나 기존 11의 restricted patch/blob은 불변이어야 한다”는 규칙보다 강하고,
   Phase289 파일을 stage한 순간 verifier가 실패한다. 최종 Git 감사는 verifier를
   stage 전과 commit 후에 실행하고, mixed-index 구간에서는 L이 기존 11의 exact
   path-restricted patch/blob과 Phase289 allowlist를 별도로 검사해야 한다. 장기적으로는
   함수가 추가 Phase289 staged path를 허용하되 기존 11 receipt만 고정하도록 수정하는
   것이 맞다.
3. 금지 report claim 검사는 몇 개의 exact 문구만 탐지하고, 금지 artifact glob도
   `data/processed` 최상위에 집중돼 있다. 현재 5개 보고서를 전부 읽고 repo-wide
   Phase289 이름을 검색한 결과 위반은 없었지만, 이 검사는 미래의 우회 표현이나
   하위 디렉터리 산출물을 일반적으로 증명하지 않는다.
4. execution manifest는 입력 evidence와 output hash를 잠그지만 runner, verifier,
   tests, wrapper 자체의 hash를 `input_hashes`에 넣지 않는다. 재현성 보고서가 아래
   code hash를 독립 receipt로 고정해야 한다.
5. `upper_validation_claim_only=true`는 “claim scope가 upper로 제한됨”이라는 의도와
   “upper validation claim이 생성됨”이라는 해석이 모두 가능하다. 같은 manifest의
   `upper_performance_claim_created=false`가 현재 오해를 막지만, 후속 schema에서는
   `claim_scope=UPPER_ONLY_IF_ANY`처럼 enum으로 바꾸는 편이 안전하다.

## 독립 실행 영수증

| 검사 | 결과 |
|---|---|
| Phase289 pytest | `19 passed` |
| integrated blocked runner | PASS; 7 CSV, data 0, metric 0, route NONE |
| independent verifier | PASS; raw hash 3/3, access log 26, protected 26 |
| registry wrapper | PASS; eligible route 0 |
| spatial/industry/temporal/joint wrappers | 각각 PASS; route NONE, rows 0 |
| Phase287 BuildingHUB verifier | PASS; `LIMITED_PK_SEMANTICS`, 보호 26·staged 11 불변 |
| Phase287 independent validator | PASS; `NOT_ESTIMABLE`, prediction 0, numeric metric 0 |
| Phase288 Route-C verifier | PASS; independent actual 0, accuracy metric 0, final cube 불변 |
| Phase283 | 내용 파싱 금지 때문에 미실행; P0/P1·보호 26 byte receipt로 불변 확인 |
| `git diff --check` / cached check | PASS |

Provider archive는 열거나 list/decompress하지 않고 bytes만 재해시했다.

| provider file | SHA-256 | receipt |
|---|---|---|
| `101_DT_1FS1001_S_Y_2020.zip` | `b99e815c968c589ad380a30018d4ed9c47e0481886e2759b64e0fbe4c7022c23` | match |
| `101_DT_1FS1001_S_Y_2021.zip` | `e9a19805f58b8b339ded2d8cef1025295911a8c97964e9e1a630820ec6cb73a2` | match |
| `101_DT_1FS1001_S_Y_2022.zip` | `b7a2ef8b536b53df9a2ae3a51671bac15ea10ac5cca8b8f333ea3561372c542b` | match |

Code receipt:

| path | SHA-256 |
|---|---|
| `scripts/run_phase289_multiresolution_analog_validation.py` | `9630a1d3c35c833330bc5840c09b1da59aadc5ae3d0f620faa588e425f8ce40d` |
| `scripts/verify_phase289_multiresolution_analog_validation.py` | `93551dd0cd710d3a134d6d334c59c3b2a8b9a58a9425056e3afdff80121c0970` |
| `tests/test_phase289_multiresolution_analog_validation.py` | `fa79231317a91f999650d326e1e651c094e183a02322f6acbf65a695ef1d7e1d` |
| `scripts/build_phase289_upper_actual_registry.py` | `4b0c63c8e7e608e96b32c7f5f500ae03dbf4c84b638d65222799d4f9e8acd7d0` |
| spatial wrapper | `eb8caa837f0c3aa8127e189403ac32650f00bd7b0d39a36a5380bc85ed4109c7` |
| industry wrapper | `62c8bac29456938285865d148b4f90221ca8a582702dd67992028ec81b5415fb` |
| temporal wrapper | `c7835e39ecd48ff7b804cbde5f1607c973cefb906abcacdff1fca8c80531e108` |
| joint wrapper | `09270aab8571f669bde87939912990fc247d77c1d1d5d22b8c4be0e8d407aec6` |

## 최종 보고 질문에 대한 레드팀 답변

| 질문 | 답변 |
|---|---|
| 각 연산자는 어떤 상위 actual로 검증됐는가? | **없다.** 후보 source의 metadata/provenance만 감사했고 eligible route가 0이라 actual 성능 검증을 열지 않았다. |
| 상위 검증과 fine 적용은 동형적인가? | 판정 불가. resolution mapping은 사전 구조 위험만 기록하며 parent/child, suppression, boundary, vintage, feature cutoff가 미해결이다. |
| 공간 연산자는 baseline보다 개선됐는가? | `NOT_ESTIMABLE`; Phase278 유지. |
| 시간 연산자는 Denton보다 개선됐는가? | `NOT_ESTIMABLE`; 비례형 Denton/indicator baseline 유지. |
| 산업 연산자는 직전구조·종사자 share보다 개선됐는가? | `NOT_ESTIMABLE`; Phase44/45 anchor와 기존 fallback 유지. |
| 결합 개선이 유지됐는가? | 축별 PASS 0, joint route 0이므로 평가하지 않았다. |
| 개선이 대규모 셀에 집중됐는가? | 개선·셀 오차를 계산하지 않아 알 수 없다. |
| macro와 small-cell 성능은? | 모두 미계산이다. 0행은 0% 오차가 아니다. |
| reconciliation 전후 차이는? | 미계산이다. 기존 accounting PASS를 accuracy로 전환하지 않는다. |
| parent와 allocation 중 병목은? | 수치 병목 판정 전 단계다. 현재 병목은 eligible upper actual·계보·vintage·schema·feature cutoff의 증거 부재다. |
| negative control과 future placebo는 통과했는가? | 실행하지 않았다. hard gate 이전 차단이므로 PASS도 FAIL도 아니다. |
| historical vintage·공표시점 누수가 없는가? | clean route에서는 증명되지 않았다. exact history UNKNOWN과 successor exposure 때문에 route를 차단한 것이 올바른 대응이다. |
| 상위 결과를 fine 정확도로 과장했는가? | 현재 5개 blocked 보고서와 manifest에서는 발견되지 않았다. |
| fine shadow 생성 근거가 있는가? | 없다. grade A/B가 없고 shadow 생성은 금지된다. |
| 기존 final cube를 유지해야 하는가? | 그렇다. P0와 Phase279를 그대로 유지한다. |
| 다음 직접 feature/source 우선순위는? | 새 Goal에서 prior-unexposed direct upper actual을 source bytes, same-universe parent/child, suppression·other, boundary/KSIC, first-release/revision history와 fold-cutoff predictor bytes까지 한 묶음으로 확보하는 것이 최우선이다. 축 우선순위보다 이 eligibility bundle이 먼저다. |

## Veto와 필수 제한

다음 주장은 모두 veto한다.

- upper 또는 fine WMAPE·MAE와 평균 5% 달성
- baseline 대비 성능 개선 또는 spatial/industry/temporal/joint PASS
- Grade A/B, transferable candidate, fine shadow, uncertainty calibration,
  production readiness 또는 final cube 교체
- raw hash 3/3, access-log 0, 회계 closure를 predictive accuracy로 해석
- prior-exposed latest-revised panel을 clean confirmatory result로 승격

최종 handoff와 reproducibility 감사가 아래를 충족해야 이 제한 승인이 유지된다.

1. bounded state를 `blocked_by_missing_upper_actual`로 고정하고 “평균 5%는 달성되지
   않은 것이 아니라 공식 metric을 만들 자격이 없어 `NOT_ESTIMABLE`”이라고 기록한다.
2. baseline·Phase279·final cube를 유지하고 shadow/prereg/model/metric artifact를
   만들지 않는다.
3. L은 위 code hash, 보호 26, P0/P1, 기존 staged 11 restricted patch/blob을 독립
   재검산한다.
4. Phase289 staging/commit 구간에는 exact-11 verifier 사각지대를 명시하고, 기존
   staged 11과 Phase289 path allowlist를 별도 path-scoped receipt로 검사한다.
5. 새 actual을 찾아 이 Phase289 안에서 pivot하지 않는다. 재개는 완전히 새롭고
   미노출인 direct upper actual eligibility bundle을 명시한 별도 Goal에서만 한다.

## 최종 결론

Phase289는 예측 정확도를 개선하지 않았다. 대신 prior-exposed·vintage 미확정 자료로
성능 수치를 만들지 않는 통제, 7개 0행 산출물, baseline/final-cube 보존을 구현했다.
따라서 **blocked evidence closure로만 제한 승인**하며, 성능 개선 또는 5% 목표
달성으로 해석되는 순간 이 승인은 자동 철회되고 레드팀 기각으로 전환된다.

## Post-fix delta review — J 보완 후

검토일: `2026-08-11`

이 절은 위 최초 레드팀 finding을 삭제하거나 소급 수정하지 않는다. 최초 코드에서
발견한 exact-11 mixed-index 문제와 code-hash 부재는 당시 bytes에 대한 유효한
이력이고, 아래는 J 보완 이후 현재 bytes에 대한 delta 판정이다. 위 `Code receipt`의
이전 runner/verifier/test hash도 historical receipt이며, 현재 권위 hash는 이 절의
표다.

### 수정 확인

1. **exact-11 문제 해결:** `staged_11_receipt()`는 더 이상 전체 index가 정확히
   11개라고 가정하지 않는다. 기존 nationwide 11개는 반드시 존재하는 frozen
   subset으로 유지하고, 그 11개의 restricted binary patch hash와 index blob을
   고정한다. 추가 staged path는 Phase289 exact path 또는 좁은 Phase289 prefix
   allowlist에 속할 때만 허용하며, 무관 경로는 fail-closed로 거부한다.
2. **mixed-index 회귀검사 추가:** 정상 Phase289 extra 허용, frozen path 누락 거부,
   무관 extra 거부, staged blob 누락 거부를 각각 독립 test로 확인한다. 실제 index에
   frozen 11과 Phase289-owned `reports/red_team_review_289.md`,
   `scripts/run_phase289_multiresolution_analog_validation.py` 두 extra가 함께 있는
   상태에서도 verifier가 PASS했다.
3. **unrelated status filtering 보완:** porcelain-v1 `-z`를 status와 path 구조로
   파싱하고, rename/copy의 두 path까지 모두 Phase289-owned일 때만 제외한다.
   Phase289 path의 untracked/modified/staged 전환은 unrelated receipt를 흔들지 않지만,
   poster script나 사용자 note 같은 비소유 경로는 계속 receipt에 남는 테스트가
   통과했다. 광범위 `reports/`, `scripts/`, `data/` prefix는 허용하지 않는다.
4. **8개 code hash 잠금:** runner, verifier, registry wrapper, 축별 wrapper 4개와 test
   파일의 정확히 8개 hash가 execution manifest에 기록된다. verifier는 독립적으로
   8개 exact path universe를 선언하고 현재 bytes를 다시 해시해 manifest와 대조한다.
   K도 외부 `shasum -a 256`으로 같은 digest를 재계산했다.

### Post-fix 실행 결과

| 검사 | 결과 |
|---|---|
| Phase289 pytest | `26 passed in 0.34s` |
| integrated blocked runner | PASS; route `NONE`, data rows 0, metric rows 0 |
| verifier, 기본 11-only index | PASS |
| verifier, frozen 11 + 허용 Phase289 extra mixed index | PASS |
| unrelated Phase289 status transition filter | PASS |
| 무관 staged/status path fail-closed tests | PASS |
| 보호 26, P0/P1, frozen 11 restricted patch/blob | PASS·불변 |

### 현재 code·manifest SHA-256

| path | current SHA-256 |
|---|---|
| `scripts/run_phase289_multiresolution_analog_validation.py` | `6bee2938a400c01c68e009e32b2c85a5879c6b1b8788b464ad3e10cbd5dab9b2` |
| `scripts/verify_phase289_multiresolution_analog_validation.py` | `24ee79a8606f149c1fd408b0d0f42334b31065b49f20ac0028241dc25378bde4` |
| `scripts/build_phase289_upper_actual_registry.py` | `4b0c63c8e7e608e96b32c7f5f500ae03dbf4c84b638d65222799d4f9e8acd7d0` |
| `scripts/run_phase289_spatial_analog_validation.py` | `eb8caa837f0c3aa8127e189403ac32650f00bd7b0d39a36a5380bc85ed4109c7` |
| `scripts/run_phase289_industry_analog_validation.py` | `62c8bac29456938285865d148b4f90221ca8a582702dd67992028ec81b5415fb` |
| `scripts/run_phase289_temporal_analog_validation.py` | `c7835e39ecd48ff7b804cbde5f1607c973cefb906abcacdff1fca8c80531e108` |
| `scripts/run_phase289_joint_coarse_cube_validation.py` | `09270aab8571f669bde87939912990fc247d77c1d1d5d22b8c4be0e8d407aec6` |
| `tests/test_phase289_multiresolution_analog_validation.py` | `7d5bfdb3d9963220a395948583c0ba5172d872c407ab78ee3f818002bc9f2b06` |
| `data/processed/phase289_execution_manifest.json` | `0b588221dbdc10799ff29f76dae9042da3119b3613cb683fe68d3f3324e063a2` |

manifest의 `code_hashes` 8개는 위 외부 재계산값과 8/8 일치하며,
`phase289_owned_path_contract.mixed_index_policy`는
`FROZEN_11_SUBSET_PLUS_PHASE289_OWNED_EXTRAS_ONLY`다.

### Delta verdict

최초 제한 승인 판정은 그대로 유지한다. exact-11 mixed-index와 code-hash 관련
레드팀 release finding은 **해결됐다**. 현재 blocked/header-only evidence closure를
막는 구현·Git blocker는 남아 있지 않다.

다만 이는 성능 blocker가 해소됐다는 뜻이 아니다. eligible upper actual은 여전히
0개이고, 5%·baseline 개선·axis/joint PASS·fine shadow는 계속 `NOT_ESTIMABLE`이며
모두 veto다. verifier/tests가 runner 계약 모듈을 import하는 구조와 exact-phrase claim
scan의 일반적 한계도 남지만, 현재 산출물은 8-code hash lock, 외부 hash 재계산,
mixed-index 실통합 실행과 기존 수동 claim review로 보완됐으므로 blocked closure의
잔여 release blocker로 보지 않는다.
