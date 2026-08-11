# Cross-review

이 문서는 A `goal_state_and_lineage_auditor`를 L `reproducibility_accounting_git_guard` 관점에서 사전 교차검토한 것이다. 현재 확인은 Round 1의 pre-implementation guard일 뿐이며, 구현·검증·red-team·커밋이 끝난 뒤 L이 독립적으로 작성할 최종 `reports/reproducibility_git_audit_288.md`를 대체하지 않는다.

현재 read-only 재확인에서 branch는 `codex/pohang-phase288-no-actual-proxy-evidence`, baseline HEAD는 `08854dd76287310c44e81388860a8d69a549fff3`다. 기존 staged 경로는 정확히 11개이고, 이 11개만 포함한 현재 cached patch SHA-256은 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`다. Phase287 BuildingHUB verifier는 보호 26경로 불변과 `staged_11_unchanged=true`를, 독립검증 verifier는 outcome·prediction·numeric metric이 없는 fail-closed 상태와 final-cube 비변경을 다시 확인했다. 이 영수증은 현재 시점의 계보·보호 증거이지 Phase288 최종 감사가 아니다.

## 사실과 추론이 섞인 부분

- A가 기록한 보호 26경로의 manifest 대조와 기존 staged 11개는 현재 verifier·Git index로 재현된 사실이다. 그러나 이 상태가 구현 후에도 유지된다는 것은 아직 증명되지 않았으며 최종 L audit에서 전후 비교해야 한다.
- A가 보존한 `be602f7e...be9b4`는 현재 index 전체가 기존 11개만 담을 때의 cached patch hash다. Phase288 파일을 stage하면 index 전체 hash와 staged 전체 개수는 당연히 바뀐다. 보호 invariant는 기존 11개 exact path에 한정한 cached diff/blob hash가 유지되는지로 정의해야 한다.
- A가 선행 Phase288 actual-contact 파일을 찾지 못했다고 한 것은 검색한 저장소와 attachment 범위의 사실이다. 저장소 밖 문서시스템까지 부재한다고 일반화할 수 없다.
- A는 Phase287의 request/handoff/status 원문에 superseded metadata를 직접 붙이도록 권고했지만 현 no-actual claim contract는 해당 원문 SHA를 유지하고 Phase288 sidecar로 archive 상태를 부여한다고 동결했다. 직접 수정 권고는 보호계보와 양립하지 않으므로 철회해야 한다.
- Phase287 verifier PASS는 Phase287 수집·fail-closed 상태를 재현할 뿐 Phase288 source ledger, scenario, validation, confidence, manifest 또는 claim scan의 완결성을 증명하지 않는다.

## 누락된 공식자료

- 구현 전 단계이므로 Phase288 execution manifest에 입력·출력 SHA-256, 환경·Python/package version, 실행 명령, 시간대·retrieved_at, source/release/revision/reference period, encoding, random seed, Sol model·reasoning effort와 source/scenario hash-lock이 아직 최종화되지 않았다.
- 텍스트 claim contract에는 archive 상태가 있지만 최종 machine-readable manifest·sidecar에서 `archived_not_actionable_due_to_permanent_unavailability`, replacement path, `external_contact_allowed=false`를 검증하는 영수증이 아직 필요하다.
- source ledger의 URL/DOI, 기관, source type, local raw path, raw SHA, 라이선스·재배포 상태 및 historical-vintage label은 A의 lineage memo만으로 검증되지 않는다. 최종 L은 각 raw 파일과 ledger 행을 직접 대조해야 한다.
- 공식 공간귀속 자료가 없다는 route 판정과 Git·재현성 PASS는 별개다. 공간자료가 결여된 route는 manifest가 완전하더라도 evidence hard gate를 통과한 것으로 기록할 수 없다.
- 구현 후 생성될 모든 report/CSV/JSON/script/test의 path와 SHA를 닫힌 output manifest로 기록하고, 누락·추가 파일을 final handoff와 대조해야 한다.

## 공간·시점·산업 정의 오류

- lineage manifest는 수행지, 시설 서비스권역, 시설주소, 사업체 소재지를 별도 geography type으로 보존해야 한다. 공간코드가 존재한다는 사실을 target 소재지 bridge PASS로 바꾸면 안 된다.
- BuildingHUB는 `current_snapshot_retrospective_reconstruction` 및 `LIMITED_EFFECTIVE_DATE` label을 manifest·CSV·report 전반에서 유지해야 한다. retrieval date, event reference date, release date, revision date와 historical vintage를 한 필드로 합치면 안 된다.
- F41 건축활동을 F41 전체 사업체 매출로, F37 시설소재지를 F37 서비스권역 활동으로 승격할 수 없다. 산업 mapping과 construct grade는 raw provenance와 분리해 근거문을 남겨야 한다.
- Phase279 자료는 보호·계보 확인 외에 source, scenario, lag, threshold 또는 confidence 선택에 열지 않는다. final L audit도 신규 성능비교를 재실행하거나 성능값을 판정 근거로 삼지 않는다.
- archive sidecar는 현재 Phase288의 행동계약만 바꾸고 Phase287 당시 기록을 소급해 거짓으로 만들지 않는다. 원문은 historical provenance, sidecar는 현재 actionability라는 시간축을 분리한다.

## 실행 불가능한 제안

- Phase287 request/handoff/status 원문을 직접 수정하면서 동시에 그 원문 SHA와 보호집합을 불변으로 유지할 수 없다. 현 claim contract처럼 별도 Phase288 sidecar와 append-only log에서 supersession을 선언해야 한다.
- Phase288 파일을 stage한 상태에서 `git diff --cached --binary` 전체 hash가 계속 `be602f7e...be9b4`이고 staged 전체가 11개라고 요구할 수 없다. 기존 11개 exact path만 pathspec으로 추출한 cached patch hash를 전후 비교하고, Phase288 staged set은 별도 집합으로 감사해야 한다.
- untracked 새 파일에 대한 `git diff --check -- <path>`는 실제 내용을 검사하지 않는다. stage 전에는 `git diff --no-index --check -- /dev/null <path>`의 exit 1을 정상 content-difference로 해석하고 whitespace 출력이 없는지 확인하거나 별도 formatter/checker를 사용해야 한다.
- dirty worktree 전체를 clean하게 만드는 것은 현재 scope 밖이며 사용자 소유 변경을 훼손할 수 있다. 최종 audit은 clean status가 아니라 명시적 Phase288 pathset, 보호 pathset, 기존 staged pathset의 분리를 증명해야 한다.
- broad `git add .`, `git add -A`, pathspec 없는 commit 또는 reset으로 기존 staged 11개와 Phase288를 안전하게 분리할 수 없다. commit마다 exact Phase288 pathspec을 사용해야 한다.

## 과대주장 가능성

- 보호 SHA PASS는 파일 불변성과 회계 경계를 증명할 뿐 proxy accuracy, construct alignment, 공간귀속 또는 source 독립성을 증명하지 않는다.
- `27/27`, sum-to-one, nonfinite 0 및 synthetic recovery는 accounting/software 진단이다. target actual 정확도나 operational adoption의 증거로 표현하지 않는다.
- claim scan이 금지된 단어를 발견하지 못했다는 사실만으로 보고서 의미상 과대주장이 없다고 단정할 수 없다. `성능`, `검증`, `confidence`, `actual` 주변 문장을 L과 red-team이 문맥 검토해야 한다.
- centralized archive sidecar가 존재한다고 Phase287 원문 자체에 metadata가 추가됐다고 쓰면 안 된다. 정확한 주장은 “원문 SHA를 보존하고 Phase288 계약에서 현재 actionability를 폐기했다”다.
- Git commit 성공이나 remote push 성공은 requirement completion 증거의 일부일 뿐이다. required artifact 존재, verifier coverage, raw/processed hash, protected paths 및 bounded end state를 별도로 증명해야 한다.

## 수정된 권고안

1. 구현 직전 pre-snapshot에 branch, baseline HEAD, Goal·claim-contract SHA, 보호 26경로 hash, 기존 staged 11 exact path와 각 index blob/cached diff hash, worktree status를 기록한다. 전체 index hash는 참고값으로만 두고 기존 11 path-restricted hash를 보호 invariant로 사용한다.
2. Phase287 원문은 수정하지 않는다. claim contract와 final execution manifest/sidecar에 `archive_state=archived_not_actionable_due_to_permanent_unavailability`, replacement, `external_contact_allowed=false`를 machine-readable하게 넣고 append-only log로 연결한다.
3. Phase288 execution manifest에는 모든 input/raw/output SHA-256, source provenance, environment, encoding, exact commands, seed, scenario/source-set lock, current-snapshot·vintage label, Sol model/runtime, independent actual·accuracy metric·final-cube 불변식을 기록한다.
4. 구현 후 최종 L은 Phase288 runner/verifier/tests, 전체 포항 회귀 verifier, Phase283 accounting audit, poster verifier, protected SHA 검사와 forbidden-claim/column scan을 실제 현재 산출물에 대해 다시 실행한다. 각 PASS가 무엇을 검증하고 무엇을 검증하지 않는지 함께 기록한다.
5. stage·commit은 Phase288 exact pathspec만 사용한다. stage 전후 기존 11개 path-restricted cached patch hash와 index blob을 비교하고, commit 후 기존 11개가 여전히 staged이며 같은 path-restricted hash인지 확인한다. Phase288 commit에 `nationwide/` 또는 다른 unrelated path가 포함되면 중단한다.
6. 각 scoped commit의 tree, 포함 path, verifier 영수증을 기록하고 push 후 remote branch commit을 local과 대조한다. 이 Round 1 문서는 최종 L 승인으로 인용하지 말고, 구현 후 별도 `reports/reproducibility_git_audit_288.md`에서 전 요구사항을 다시 증명한다.
