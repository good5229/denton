# 검토 대상

`L reproducibility_accounting_git_guard`가 `A goal_lineage_guard` Round 0 memo를 재현성·회계·Git 관점에서 역방향 교차검토했다.

- 검토 대상: `reports/phase289_agent_memos/A_goal_lineage_guard.md`
- 대상 SHA-256: `66fcf2ec1f611c4355fd085ff7d3e813e65e6a32cd6f039957c55c51ae8ea970`
- L Round 0 영수증 SHA-256: `66129d50fadef88531a10ee09de540796e61634d89fd185bba815e44c13f6c45`
- branch/HEAD: `codex/pohang-phase289-upper-actual-analog-validation` / `89e42f376c400ae3fe586978beef1f0f71d8411f`
- 검토 범위: protection receipt, prior exposure, hash authority, staged 11, Phase283 accounting, Phase289 write/commit scope

A가 기록한 진입 시점 사실과 L이 독립 재실행한 Checkpoint 0 결과를 대조했다. 모델이나 Phase289 outer actual은 실행·열람하지 않았다.

## 동의하는 점

1. **권위 순서**: 수기 보고서 표보다 최신 보호 manifest와 현재 byte에서 기계 산출한 hash를 우선해야 한다. Phase288 reproducibility 보고서의 Phase52 verifier hash 전사 오기를 A가 지적하고 manifest/current byte값 `1d75225bbd50...c7023`을 채택한 것은 타당하다.
2. **보호 anchor**: final cube `372abf8a...9f63`, Phase279 aggregate `b4650034...21c3`, 보호 26 canonical map `f2045e9c...15d7`, staged 11 restricted patch `be602f7e...e9b4`를 별도 invariant로 보호해야 한다.
3. **staged 11 계약**: Phase289가 stage되면 index 전체 path/count/hash는 달라질 수 있으므로 기존 11개의 exact path·index blob·path-restricted cached patch를 보호 invariant로 삼아야 한다.
4. **prior exposure**: 2015, 2023, 2024 포항 actual과 2020~2024 제조업 패널은 이전 후보·window·gate 선택에 노출됐으므로 새 untouched confirmatory outer로 자동 승격할 수 없다.
5. **성능과 회계의 분리**: Phase283 합계보존과 reconciliation-only gain은 child accuracy 증거가 아니다. Phase44/278/279 share MAE, 기존 WAPE, Phase289 WMAPE를 합산해 5% 달성으로 표현하면 안 된다.
6. **scope**: Phase289 exact pathspec, ignored `data/processed/phase289_*` exact force-add, broad add/reset/clean 금지, Phase279/final cube read-only 계약은 올바르다.

## 반박 또는 누락

1. **Checkpoint 0 판정은 이제 outdated다.** A는 `LIMITED / 진행 중`으로 남겼지만 L이 Goal §7의 필수 명령 전체와 cached diff check를 재실행했다. BuildingHUB, Phase287 fail-closed, Phase288 Route C, performance, submission, Phase283, poster, worktree/index diff check가 모두 PASS했다. 따라서 Checkpoint 0은 `PASS` 또는 후속 변경 전제의 `PASS_AT_CHECKPOINT` 로 갱신해야 한다.
2. **canonical map의 trust root가 완전히 정의되지 않았다.** `f2045e9c...15d7`은 Phase287 manifest `protection.post.protected_paths`의 canonical JSON hash이다. Phase288 verifier가 current byte와 exact match하므로 현재 값은 유효하지만, Phase289 manifest는 정렬·separator·encoding·directory digest 알고리즘과 최상위 immutable root를 명시해야 한다. 단순히 변경된 manifest가 제시하는 새 보호 map을 다시 hash하는 것은 순환 신뢰다.
3. **현재 local hash만으로는 fresh-clone 재현성이 부족하다.** `git ls-files` 대조에서 Phase287/288 execution manifest는 tracked이지만 Phase278·285 보고서는 untracked, Phase278·285 processed directory는 `.gitignore`의 `data/` 규칙 대상이다. A가 제시한 Phase278/285 hash lock은 local tamper detection에는 유용하지만, 내구적 artifact ID/위치·retrieval 절차·재생성 명령 없이 fresh clone 재현을 증명하지 못한다. 사용자 소유 untracked 파일을 무단 commit하라는 뜻은 아니며, 내구적 receipt가 없으면 해당 artifact를 confirmatory input 권위에서 제외해야 한다.
4. **prior exposure는 binary label만으로 부족하다.** `discovery_or_prior_validation`으로 단일 분류하면 actual cell 열람, aggregate metric만 노출, feature selection, candidate selection, split 설계, report-only 참조를 구분할 수 없다. exposure unit이 table 전체인지 region×year×industry block인지, 어느 prior phase의 어느 artifact/hash에서 노출됐는지를 machine-readable하게 남겨야 confirmatory eligibility를 재감사할 수 있다.
5. **Phase283 관측 오차와 허용 tolerance를 분리해야 한다.** 현재 관측 최대 오차는 `4.656612873077393e-10`이지만 Phase283 runner의 assertion은 `<1e-6`이다. `4.657e-10`을 단위가 다른 Phase289 output의 일반 tolerance로 수기 복사하면 너무 엄격하거나 의미가 없을 수 있다. preregistration에 absolute/relative tolerance, 적용 단위, zero-parent policy를 분리해야 한다.
6. **Phase283 runner의 변이 부작용이 누락됐다.** 현 runner는 재실행할 때 audit report와 manifest의 `created_at`을 변경시킨다. L 재실행에서 deterministic CSV는 불변이었지만 시간 metadata를 pre-run receipt로 복원해야 기존 tree hash가 복귀했다. Checkpoint runner를 반복 실행하면 관측자 행위 때문에 scope drift가 발생하므로, Phase289에서는 verify-only 모드·temporary output·semantic hash 분리 중 하나가 필요하다.
7. **staged 11 불변만으로 commit scope를 증명할 수 없다.** 각 commit의 `git diff-tree`/`git show --name-only` pathset이 Phase289 allowlist의 부분집합인지, parent commit에 대한 blob delta에 nationwide 11·legacy file이 없는지도 확인해야 한다. 잘못된 broad commit 후 index가 비어버리면 restricted-patch 불변 검사만으로는 이미 commit된 오염을 복구할 수 없다.
8. **Phase289 보호집합은 기존 26을 넘어서야 한다.** A가 baseline input으로 권장한 Phase278 report/manifest, Phase288 claim/estimand/Sol contract, preregistration hash, source registry·crosswalk·outer-universe는 보호 26에 모두 포함되지 않는다. Sol lock 직전의 Phase289 expanded protection map을 별도로 만들어야 한다.
9. **코드·환경·semantic output receipt가 추가로 필요하다.** branch/HEAD만으로는 dirty/untracked code와 local library drift를 식별하지 못한다. runner/verifier/test SHA, Python/library version, random seed, locale/timezone, CLI, input/output schema·row count·semantic hash, volatile timestamp field 제외 규칙을 execution manifest에 동결해야 한다.

## 필요한 추가 증거

1. `phase289_preregistration_manifest.json`에 다음 컬럼을 갖는 expanded protection inventory를 넣어야 한다: `path`, `path_kind`, `tracked_status`, `git_blob_or_commit`, `file_count`, `size_bytes`, `digest_algorithm`, `sha256`, `authority_source`, `expected_mutability`, `use_role`.
2. directory digest는 sorted POSIX relative path, NUL separator, per-file SHA-256 결합 등 exact serialization을 문서화하고 verifier가 독립 구현으로 재계산해야 한다.
3. untracked/ignored Phase278·285 artifact에 대해 immutable artifact locator, retrieval recipe, exact hash를 남기거나; 없으면 권위 input으로 쓰지 않고 tracked code·input에서 재생성할 수 있음을 증명해야 한다.
4. prior-exposure ledger에 `source_id`, `block_key`, `actual_hash`, `prior_phase`, `prior_artifact`, `prior_artifact_hash`, `exposure_type`, `selection_role`, `first_opened_at`, `confirmatory_eligible`, `reason`을 동결해야 한다.
5. Checkpoint 0 receipt에 exact command, exit code, verifier SHA, stdout summary, semantic output pre/post hash, 파일 변이 여부를 보존해야 한다. L Round 0 memo가 현재 최소 증거다.
6. Phase283에 대해 observed baseline residual, configured `atol`, configured `rtol`, parent scale, zero-parent/all-zero fallback, pre/post prediction 보존 규칙을 별도로 사전등록해야 한다.
7. 다섯 scoped commit 각각에 대해 parent SHA, commit SHA, exact changed pathset, allowlist comparison, staged 11 pre/post receipt, local/tracking/remote tip 일치 영수증을 최종 Git audit에 남겨야 한다.

## 반증 시험

| 시험 | 기대 결과 | 실패 의미 |
| --- | --- | --- |
| 보호 26 중 임시 복사본 1 byte mutation을 fixture에 주입 | verifier fail, 원본 tree 미변경 | protection verifier common-mode 위험 |
| staged 11 중 fixture blob/path 추가·누락·변경 | restricted receipt fail | Git index guard 불충분 |
| 수기 보고서에 잘못된 hash, manifest/current byte에 일치 hash | manifest/current byte 우선, 불일치 출처 명시 | hash authority 순서 불명 |
| Phase283 fixture에 duplicate, NaN, negative, parent-sum mismatch를 각각 주입 | 모두 별도 fail | 회계·데이터 계약 미검증 |
| 동일 semantic input을 두 번 실행하되 timestamp만 변경 | semantic hash/prediction 일치, volatile metadata만 불일치 | 실행 재현성 불가 |
| outer block 하나를 prior-exposure ledger의 exposed block과 일치시킴 | confirmatory eligibility fail | prior exposure gate 우회 |
| 가상 commit pathset에 Phase289 allowlist 밖 path 1개 추가 | commit scope verifier fail | scoped Git guard 미작동 |
| fresh-clone inventory에서 untracked/ignored input locator 제거 | 실험 `BLOCKED_MISSING_IMMUTABLE_INPUT` | local-only result를 reproducible로 오판 |

원본 보호 path와 현재 staged 11을 직접 변경하는 시험은 금지하고, 모든 mutation test는 temporary directory·fixture에서만 수행해야 한다.

## gate 변경 제안

| gate | A 판정 | L 교차검토 제안 |
| --- | --- | --- |
| Checkpoint 0 | `LIMITED / 진행 중` | **`PASS_AT_CHECKPOINT`** — L의 전체 명령 재실행 PASS. 후속 변경 후는 재감사 필요 |
| 기존 보호 26 | `PASS` | **`PASS_AT_ENTRY`** — current byte exact match는 PASS, Phase289 expanded map은 아직 미생성 |
| Hash authority/fresh clone | 명시 gate 없음 | **`LIMITED_LOCAL_RECEIPT_ONLY`** — untracked/ignored Phase278·285 durable provenance 필요 |
| prior exposure | `FAIL_NOT_YET_FROZEN` | **유지** — block·exposure-type 단위 ledger 필요 |
| untouched confirmatory actual | `UNKNOWN` | **유지** — upper registry·vintage·prior disjointness 증거 필요 |
| Phase283 accounting | 별도 gate 미세분 | **`PASS_EXISTING_CUBE_ONLY`** — Phase289 output에는 preregistered atol/rtol·zero policy 신규 gate 필요 |
| staged 11 | `PASS_AT_ENTRY` | **유지 + commit-tree gate 추가** |
| Sol/preregistration | `FAIL_NOT_YET_CREATED` | **유지** — expanded protection/exposure receipt를 hash-lock에 포함 |
| 모델·numeric evaluation | `NO-GO` | **유지** |

즉 council·registry·preregistration 준비는 계속할 수 있지만, `PASS_AT_CHECKPOINT`를 최종 재현성 PASS로 오해하면 안 된다. 최종 PASS는 implementation, prediction, red-team, scoped commits, remote push 후에만 가능하다.

## 결론

A의 계보·prior exposure·claim·Git 경계는 대체로 타당하며 Phase289를 즉시 모델 실험으로 보내지 않은 판정에 동의한다. 다만 다음 네 가지는 Sol/preregistration 전 반드시 보완해야 한다.

1. Checkpoint 0을 L 영수증에 따라 `PASS_AT_CHECKPOINT`로 갱신한다.
2. 보호 26을 trust root가 명시된 Phase289 expanded protection inventory로 확장한다.
3. untracked/ignored authority input의 durable provenance와 block-level prior-exposure ledger를 동결한다.
4. staged 11 receipt에 각 commit tree pathset·remote tip 검증을 추가하고, Phase283 timestamp mutation을 semantic reproducibility에서 분리한다.

이 보완 전 판정은 **`LIMITED_GO_FOR_REGISTRY_AND_PREREG_PREPARATION`**이며, model training·outer actual opening·numeric PASS·fine shadow/final cube 연결은 **`NO-GO`**다.
