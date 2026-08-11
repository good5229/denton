# 검토 대상

이 문서는 고정 pair `A goal_lineage_guard → L reproducibility_accounting_git_guard`의 **독립 대리 교차검토**다. 원래 A 작성자가 아닌 대리 검토자가 Phase289 Goal 전체와 `A_goal_lineage_guard.md`, `L_reproducibility_round0.md`만 읽고, A의 계보·보호선 관점에서 L의 Round 0 주장을 반박했다. 다른 Phase289 memo나 결과 파일은 근거로 사용하지 않았다.

검토 대상은 L이 제시한 Checkpoint 0 실행 영수증, 보호 26-path canonical map, 기존 전국 staged 11개, Phase283 회계감사, 명시적 pathspec Git 계약, 그리고 L이 스스로 공개한 strict-blind 독립성 훼손이다. 이 검토는 L의 명령을 재실행하거나 해시를 새로 계산한 독립 감사가 아니라 두 memo 사이의 계약 일치성 검토다.

## 동의하는 점

1. L이 Checkpoint 0의 Goal §7 명령을 모두 열거하고 각 명령의 PASS 또는 fail-closed 상태를 분리한 점은 A의 미해결 조건을 실질적으로 보완한다. 특히 Phase287 `NOT_ESTIMABLE`, Phase288 numeric metric 0행, `final_cube_modified=false`를 0 오차로 오해하지 않은 해석은 계보 계약과 일치한다.
2. 보호 26 map `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7`, final cube `372abf8a…9f63`, Phase279 directory `b4650034…21c3`, 기존 staged 11 restricted patch `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`를 서로 다른 보호 단위로 취급한 것은 타당하다. Phase289 파일이 나중에 stage돼도 기존 11개만 path-restricted한 receipt가 불변이어야 한다는 A의 정의와도 맞는다.
3. Phase283의 `27/27`, duplicate/nonfinite/negative 0, 최대 reconciliation error `4.656612873077393e-10`을 회계 무결성으로만 해석하고 예측 정확도로 승격하지 않은 점에 동의한다. submission WAPE `3.039491%`도 Phase289 upper analog나 fine target의 5% 증거가 아니라고 명시했다.
4. pre/post-reconciliation prediction 보존, row-level metric 독립 재계산, parent-block bootstrap, fold 교집·cutoff 검사, negative control 분리를 차기 verifier 요건으로 둔 것은 Goal §17~19·§23과 정합적이다.
5. 보호·Git 판정을 `PASS_AT_ENTRY`로 제한하고 구현·실험·commit 후 재감사를 요구한 점은 맞다. 현재 영수증만으로 Phase289 종료 시점 보호를 미리 PASS 처리해서는 안 된다.

## 반박 또는 누락

1. **strict-blind 독립성은 이미 실패했다.** L은 다른 Phase289 memo의 일부 검색 행이 출력에 노출됐다고 직접 인정했다. “의도적으로 열지 않았고 결론에 사용하지 않았다”는 자기진술은 Goal §6의 “다른 agent의 결론을 보지 않고” 조건을 복구하지 못한다. 따라서 L 메모는 `Round 0 independent memo`가 아니라 `contaminated-but-usable reproducibility witness`로 재분류해야 한다. Cross-review를 수행해도 과거 노출이 소급 제거되지 않으며, Sol은 L을 독립 표 또는 독립 합의 수에 포함하면 안 된다.
2. **Checkpoint 0 기계적 PASS와 council 독립 PASS가 혼합돼 있다.** 명령 실행 receipt가 타당할 수 있다는 사실은 L의 독립성을 입증하지 않는다. L의 최종 `LIMITED` 표현은 방향은 맞지만, 표의 `Checkpoint 0 baseline reproduction = PASS`와 별개로 `Round 0 independence = FAIL/CONTAMINATED` 행이 있어야 한다. A의 `LIMITED / 진행 중`은 명령 묶음의 별도 영수증이 채워지면 기계적으로 해소될 수 있으나 독립성 결함은 해소되지 않는다.
3. **해시 영수증이 보고서 요약에 머문다.** L은 일부 anchor를 생략형(`9778e6b1...88be`, `372abf8a...9f63`, `6aa34897...00b`)으로만 적고, 보호 26의 명시적 sorted path→SHA 목록, staged 11의 sorted path→mode→index blob 목록, 실행 전·후 시각·명령·exit code를 제공하지 않았다. A가 지적한 수기 해시 전사 오류 이력이 있으므로 요약 문자열이나 black-box verifier PASS만으로 최종 계보 receipt를 대신할 수 없다.
4. **보호 26의 독립 재산출 경로가 불충분하다.** “Phase287 manifest에서 추출한 canonical map”과 “Phase288 verifier가 26/26 확인”은 runner·manifest·verifier가 같은 잘못된 경로 집합을 공유하는 common-mode error를 배제하지 못한다. Goal §24의 보호 경로 전후 SHA 비교를 충족하려면 권위 manifest의 명시적 26-path inventory와 현재 bytes에서 직접 계산한 path별 SHA를 함께 보존하고, aggregate 생성 규칙(정렬·구분자·상대경로 기준)을 고정해야 한다.
5. **staged 11 보호도 aggregate 하나만으로는 부족하다.** restricted patch SHA는 강한 영수증이지만, 누락·추가·rename·mode 변경의 원인을 감사하려면 exact 11 pathset, index blob ID, mode, path-restricted binary diff hash가 모두 필요하다. 이후 Phase289 파일을 stage한 상태에서 “index가 정확히 11개”라는 entry 주장 자체는 더 이상 적용되지 않으므로, 전체 index 개수가 아니라 보호 11의 부분집합 불변성과 Phase289 allowlist 외 신규 staged path 0을 별도로 검사해야 한다.
6. **Phase283 tolerance가 Goal보다 느슨하게 바뀌었다.** L의 Hard gate는 기존 cube 중단 조건을 `error >=1e-6`으로 적었다. 이는 권위 상한 `4.657e-10` 및 Goal의 축별 `<=4.657e-10 또는 해당 단위 tolerance`보다 약 2,000배 느슨하다. 기존 cube에는 관측된 권위 상한 `<=4.657e-10`을 그대로 적용해야 하며, 새 단위의 tolerance는 사전등록된 수치·단위·절대/상대 기준이 있을 때만 대체할 수 있다.
7. **Phase283 생성시각 복원은 재현성 영수증이 부족하다.** L은 runner 재실행 뒤 “재실행 전 영수증으로 생성시각을 복원했다”고 했지만, 어떤 파일의 어떤 필드를 어떤 명령으로 되돌렸는지, pre-run bytes·post-run bytes·restored bytes의 full SHA와 diff가 무엇인지 적지 않았다. 사용자가 가진 기존 변경을 보호해야 하는 tree에서 수동 metadata 복원은 그 자체로 write event다. 향후에는 임시 복제/격리 출력에서 실행하거나, restore allowlist·preimage·postimage를 기계적으로 기록해야 한다.
8. **Phase283은 기존 cube만 증명한다.** 현재 27개 해상도의 회계 PASS는 Phase289 prediction의 key uniqueness, nonnegative, reconciliation, pre/post 보존을 보장하지 않는다. L도 post-run 검사를 제안했지만, 현재 `PASS for existing cube`를 새 axis/joint runner 구현 허가나 성능증거로 인용하지 못하도록 execution manifest에 scope를 명시해야 한다.
9. **Git 완료 gate의 changed-path 증거가 아직 없다.** `git commit --only -- <paths>` 권고만으로는 충분하지 않다. 각 scoped commit의 parent/commit SHA, `git diff-tree --no-commit-id --name-status -r`, 보호 11 pre/post receipt, 보호 26 pre/post receipt를 연결한 commit ledger가 필요하다. 기존 staged 11을 보존한 채 `--only`를 썼는지도 실제 index/commit 비교로 확인해야 한다.

## 필요한 추가 증거

- `Round 0 independence_status=CONTAMINATED`, 노출 시각·명령·노출된 파일/행 범위·노출 전에 이미 작성된 L 내용·노출 후 작성된 내용을 기록한 incident receipt. 내용을 기억하지 않았다는 진술 대신 오염 범위를 재현 가능한 사실로 남겨야 한다.
- 보호 26에 대해 권위 inventory의 26개 exact relative path, 각 current full SHA-256, aggregate 직렬화 규칙, pre-run/post-run/post-commit full aggregate를 담은 machine-readable receipt.
- staged 11에 대해 exact sorted path, mode, pre/post index blob ID, full restricted binary patch SHA, 그리고 Phase289 allowlist 밖 신규 staged path 수를 담은 machine-readable receipt.
- Checkpoint 0 각 명령의 정확한 argv, cwd, 시작·종료시각, exit code, stdout/stderr digest, 실행 전 HEAD/branch, 실행 직후 dirty·staged 상태. 보고서 표의 PASS 문구만으로는 독립 재실행을 입증하지 못한다.
- Phase283 metadata write에 대한 touched-path 목록과 각 파일의 pre-run→runner-output→restore full SHA, field-level diff, 복원 명령. 복원이 결정적 CSV·report·manifest의 내용까지 건드리지 않았다는 증거가 필요하다.
- 기존 cube에는 `max_abs_reconciliation_error <= 4.657e-10`을 적용하고, Phase289의 다른 단위에는 사전등록된 `tolerance_value`, `tolerance_unit`, `absolute_or_relative`, `justification`을 적용하는 verifier assertion.
- 각 scoped commit별 parent SHA, commit SHA, exact changed pathset/status, allowlist membership, protected 26 및 staged 11 pre/post receipt를 묶은 commit ledger.
- L 이외의 깨끗한 실행 주체가 같은 Checkpoint 0 명령을 재실행해 얻은 영수증. 이는 L의 strict-blind 지위를 복구하지는 않지만, 오염된 council 의견과 기계적 재현성 증거를 분리한다.

## 반증 시험

1. **Blindness falsification:** incident receipt에서 다른 memo의 결론·추천·gate·숫자 중 하나라도 L 작성 전에 노출됐거나 노출 순서를 확정할 수 없으면 `strict_blind_round0=false`로 고정한다. 재작성으로 true로 되돌리지 않는다.
2. **Protected-map independent rebuild:** manifest에 저장된 aggregate를 읽어 비교하지 말고, 동결된 26-path inventory의 현재 bytes를 직접 해시해 canonical aggregate를 재구성한다. path별 mismatch, missing, extra 중 하나라도 있으면 보호 gate FAIL이다.
3. **Staged-11 subset test:** 전체 index에 Phase289 파일이 추가된 뒤에도 동결된 11 path 각각의 mode/blob가 같고, 그 11개만 추출한 binary patch SHA가 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`인지 확인한다. 하나라도 다르면 즉시 NO-GO다.
4. **Phase283 strict-boundary test:** 기존 cube의 error가 `4.657e-10`보다 크고 `1e-6`보다 작은 합성 fixture를 넣는다. 기존 L 기준은 잘못 PASS시키지만 수정 verifier는 반드시 FAIL해야 한다.
5. **Accounting-not-accuracy test:** child 값을 parent 내부에서 permutation한 뒤 reconciliation 합계는 그대로 맞게 만든다. accounting verifier는 PASS할 수 있어도 predictive metric·negative control은 FAIL해야 하며, 이 결과를 improvement로 산입하면 claim gate FAIL이다.
6. **Restore round-trip test:** 격리된 복제에서 Phase283 runner를 실행한 후 기록된 preimage로 metadata를 복원한다. 허용한 timestamp 필드 외 byte diff가 하나라도 남거나 pre-run deterministic artifact SHA로 정확히 돌아오지 않으면 복원 절차를 금지한다.
7. **Scoped-commit test:** staged 11과 임의의 unrelated staged fixture가 있는 상태에서 exact Phase289 pathspec commit을 수행하고 commit tree에 allowlist 외 path가 0인지, 보호 fixture의 index blob가 보존되는지 확인한다. 하나라도 깨지면 Git 완료 gate FAIL이다.

## gate 변경 제안

| gate | L의 현재 표현 | 수정 제안 |
| --- | --- | --- |
| Checkpoint 0 commands | `PASS` | `PASS_MECHANICAL_PENDING_FULL_RECEIPT`; full argv/exit/output digest와 별도 재실행 receipt가 확보되면 `PASS_MECHANICAL` |
| Round 0 independence | 최종 `LIMITED`에만 서술 | 독립 행 신설: `FAIL_CONTAMINATED`; L은 independent vote/합의 수에서 제외, 내용은 non-independent technical evidence로만 사용 |
| Protected 26 | `PASS_AT_ENTRY` | full 26 path-level preimage와 현재 direct rehash가 일치할 때만 `PASS_AT_ENTRY`; aggregate-only면 `LIMITED` |
| Existing staged 11 | `PASS_AT_ENTRY` | exact path/mode/blob + restricted patch가 모두 일치해야 PASS; 이후에는 “전체 index=11”이 아닌 “보호 11 subset 불변 + allowlist 밖 신규 stage 0”로 정의 |
| Existing-cube accounting | failure at `>=1e-6` | 기존 권위 cube는 `max_error <=4.657e-10`; 단위별 대체 tolerance는 preregistration에 수치와 근거가 있을 때만 허용 |
| Phase283 scope | `PASS for existing cube` | `PASS_EXISTING_CUBE_ACCOUNTING_ONLY`; Phase289 axis/joint 및 accuracy에는 전이 금지 |
| Phase283 metadata restore | 별도 gate 없음 | `RESTORE_RECEIPT_REQUIRED`; touched paths와 3단계 full SHA가 없으면 baseline reproducibility를 `LIMITED`로 유지 |
| Scoped Git | `PASS_AT_ENTRY` | entry, pre-run, post-run, pre-commit, post-commit 각 checkpoint receipt와 commit changed-path allowlist가 모두 PASS해야 최종 PASS |
| 모델 실행 | `NO-GO YET` | 유지. 여기에 prior-exposure registry, untouched outer actual, Sol route lock, prereg hash-lock까지 명시적으로 모두 필요 |

## 결론

대리 교차검토 결론은 **`LIMITED / 수정 후 진행`**이다. L의 Checkpoint 0 실행 내용은 A가 요구한 기계적 기준선 재현을 보완하며, 현재 cube의 회계·보호 26·staged 11이 진입 시점에 유지됐다는 강한 기술 증거다. 그러나 full path-level receipt와 실행 영수증이 아직 보고서에 없고, Phase283 기준을 `1e-6`으로 완화한 부분은 Goal과 충돌하므로 그대로 승인할 수 없다.

더 중요한 결론은 L이 strict-blind Round 0 독립성을 스스로 상실했다는 점이다. 이 결함은 cross-review나 재작성으로 복구되지 않는다. Sol은 L을 독립 council 표에서 제외하고 `contaminated-but-usable reproducibility witness`로만 사용해야 한다. 별도 깨끗한 실행 receipt가 기계적 재현성을 보강할 수는 있지만 L의 독립성을 소급 복원하지는 못한다.

따라서 upper-actual registry·cross-review·Sol 준비는 계속할 수 있지만, 모델 학습·outer actual 평가·5% 달성 주장·shadow/final 연결은 계속 `NO-GO`다. 위 추가 증거와 수정 gate가 hash-lock되기 전에는 protected/Git/accounting을 최종 PASS로 승격해서도 안 된다.
