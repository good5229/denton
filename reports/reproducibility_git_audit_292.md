# Phase292 Reproducibility and Git Audit

## Verdict

`PASS_PRE_COMMIT_SUBMISSION_TRANSITION_ONLY`.

## 재실행 영수증

- Phase292 py_compile: PASS
- Phase292 runner: PASS, actual/source/fit/prediction/metric/bootstrap/control 모두 0
- Phase292 independent verifier: PASS
- Phase292 targeted pytest: 5 passed
- submission metric verifier: PASS, 53 rows, WAPE 3.039491%, final worse 0, >20% cells 8
- poster verifier: PASS, A1 594×841mm, 865 shapes, layout overlap 0
- `git diff --check`와 cached check: PASS
- 전체 pytest·Phase283는 token signal UNKNOWN soft-stop 때문에 재실행하지 않았으며 Phase291 final audit의 297 passed·27/27 receipt만 인용한다.

## 보호 상태

Phase45 final cube SHA `372abf8a…9f63`, protected26 map `f2045e9c…15d7`, Phase279 `b4650034…21c3`, 기존 nationwide staged11 patch `be602f7e…e9b4`를 보존했다. unrelated dirty/untracked는 수정하지 않았다.

이 판정은 blocked submission closure의 재현성 PASS이며 accuracy/performance PASS가 아니다. scoped commit·push receipt는 Git 완료 후 저장소 이력으로 확인한다.
