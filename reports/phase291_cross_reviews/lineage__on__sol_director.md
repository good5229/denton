# Phase291 Round 1 — lineage guard on Sol director proposal

## 검토 대상과 독립성

검토 문서는 `reports/phase291_agent_memos/lineage_guard.md`와 `reports/phase291_agent_memos/sol_director_proposal.md` 두 개뿐이다. 다른 Phase291 memo, cross-review, registry, status, target actual, model, prediction, metric은 열거나 계산하지 않았다. 판정 범위는 Sol Checkpoint A proposal이 Phase290 권위, 보호 상태, prior exposure, numeric-access 금지와 no-pivot 계약을 보존하는지 여부다.

총평은 **`CONDITIONAL / APPROVE_FOR_SCHEMA_ACQUISITION_ONLY`**다. Proposal은 Phase290 baseline·final cube를 immutable로 유지하고 S-GB37을 numeric route가 아닌 schema-acquisition 우선 대상으로 제한한다. Candidate 0을 기본값으로 두고 모든 gate 뒤에도 C1 하나만 허용한 점도 lineage와 양립한다. 다만 exact protected-path receipt와 target-access zero-action manifest가 아직 후속 조건이므로 numeric authorization은 계속 금지된다.

## 동의

| 쟁점 | 판정 | lineage 판단 |
|---|---|---|
| Phase290 authority | **SUPPORTED** | Terminal baseline, prior outputs와 final cube를 재튜닝·교체하지 않고 Phase291을 별도 additive-axis recovery로 둔다. |
| 보호 경로 | **CONDITIONAL** | Proposal은 protected path·prior output·nationwide staged 11 변경과 혼합을 hard blocker로 둔다. 다만 exact full path/current hash manifest는 아직 발행 전이다. |
| prior exposure | **SUPPORTED** | S-GB37과 S0B를 latest/current, same-family retrospective evidence로 제한하고 first-release·pseudo-real-time·independent confirmation 주장을 금지한다. |
| numeric access | **CONDITIONAL** | Checkpoint B 이전 target actual/model/prediction/metric 접근을 금지하고 denylist·zero-action log를 요구한다. 현재 receipt가 없으므로 금지 상태만 지지한다. |
| candidate budget | **SUPPORTED** | 기본 candidate 0, 모든 선행 gate 뒤 C1 하나, 실패 slot 재사용과 rescue candidate 금지는 no-pivot를 보존한다. |
| route 우선순위 | **SUPPORTED** | S-GB37을 성능 우위가 아닌 schema relevance 때문에 먼저 조사하고 현 상태를 `numeric_authorized=false`로 둔다. |
| fold·claim ceiling | **SUPPORTED** | Current 짧은 outer span에서 promotion을 차단하고 single physical family를 retrospective axis development ceiling 아래 둔다. |

## 강한 반박

첫째, proposal의 HEAD·branch·cached 11 receipt 재현은 index 격리를 지지하지만 Phase290 보호 상태 전체의 대체물이 아니다. Final cube, P0/P1, protected map, accounting authority 각각의 exact path와 full SHA, expected/current status가 Checkpoint B 전에 독립 재발행되지 않으면 `PROTECTED_UNCHANGED`를 선언할 수 없다.

둘째, “S-GB37 hard fail 뒤 S-JN36 → S-CB33 → I-JN36”은 탐색 순서이지 자동 실행 권한이 아니다. 각 이동은 이전 route의 value-blind kill receipt를 동결한 뒤 별도 Sol checkpoint를 요구한다. 같은 checkpoint 안에서 여러 source를 열어 usable route를 고르거나, 성능·eligible block 결과를 비교해 다음 route를 선택하면 금지된 pivot이다.

셋째, access denylist와 zero-action expectation을 문서에 쓰는 것만으로 numeric non-access가 입증되지는 않는다. Metadata/key/symbol allowlist와 target path denylist가 disjoint인지, denied open이 hard exception인지, byte/action count가 zero인지 machine receipt가 필요하다. 이 receipt 전 schema acquisition도 target-bearing raw file을 열어서는 안 된다.

넷째, proposal은 S0A 실패 시 S0B를 한 번 검사하도록 허용한다. 이는 feature/provenance만으로 사전 정의된 downgrade일 때만 no-pivot와 양립한다. S0A의 fit·metric이나 actual child distribution을 본 뒤 S0B로 이동하거나, S0B 실패 후 feature·lag·period를 바꾸면 rescue pivot이다.

## 필수 수정

- Checkpoint A completion 조건에 exact Phase290 protected-path inventory를 붙인다. 각 row는 path, protection class, expected SHA-256, current SHA-256, Git status, allowed mutation과 verifier timestamp를 가져야 한다.
- Numeric-access contract를 machine-verifiable manifest로 만든다. Metadata/key/symbol allowlist, target/model/prediction/metric denylist, resolved real path, access action/byte count와 denied-open exception을 기록하고 zero-action을 assert한다.
- Route state machine을 `S_GB37_SCHEMA_PENDING → S_GB37_SCHEMA_PASS_OR_KILL → CHECKPOINT_REQUIRED`로 닫는다. 다음 route ID는 순서만 예약하며 자동 authorization은 부여하지 않는다.
- S0A→S0B downgrade는 release ledger, complete geography join, strict-lag DAG 같은 value-blind reason code로만 허용한다. Actual/model/metric 기반 reason code가 나타나면 Phase291을 중단한다.
- `candidate_count=0`에서 `candidate_count=1`로의 전이는 schema, additivity, suppression, crosswalk, feature cutoff, fold feasibility, baseline parity, protection과 access receipt의 모든 dependency hash가 PASS일 때만 허용한다.
- C1 failure, alias 또는 promotion failure 뒤 candidate slot, route subset, feature, fold, tolerance, zero/pooling mode를 재개방하지 않는 `budget_consumed=true` receipt를 요구한다.
- Phase291 write allowlist와 frozen nationwide cached 11 pathset을 exact disjoint assert하고, 기존 unrelated working-tree 변경은 before/after hash가 같아야 한다.

## 반증시험

1. **Authority replay:** Proposal이 참조한 Phase290 terminal authority, baseline, final cube와 protection receipts를 exact path/hash로 재검산한다. 하나라도 mismatch면 즉시 중단한다.
2. **Index guard:** Cached pathset이 frozen nationwide 11과 exact equality이고 binary patch hash도 같아야 한다. Phase291 path가 cached이면 FAIL이다.
3. **Write isolation:** Proposal 실행 전후 allowed Phase291 files 외 working-tree path hash와 status가 변하지 않아야 한다.
4. **Access canary:** Target actual/model/prediction/metric path 요청은 hard exception이며 access action과 byte count가 zero여야 한다. Symlink·resolved path 우회도 같은 deny 결과여야 한다.
5. **Prior-exposure canary:** Current/latest snapshot을 first-release, historical-as-of, pseudo-real-time 또는 independent family로 등록하면 verifier가 거부해야 한다.
6. **No-pivot state test:** S-GB37 kill 뒤 다음 route는 `CHECKPOINT_REQUIRED`여야 하며 자동 schema/numeric authorization이 없어야 한다. Kill receipt 전에 다음 source를 여는 것도 FAIL이다.
7. **Baseline downgrade test:** S0A→S0B 전이는 allowlisted value-blind blocker로만 가능해야 한다. Fit·prediction·metric 또는 target-derived statistic이 transition input에 있으면 FAIL이다.
8. **Candidate transition test:** 어떤 선행 dependency가 UNKNOWN/FAIL인데 `candidate_count=1`이 되거나 C1 실패 뒤 새 candidate가 생기면 FAIL이다.
9. **Claim test:** Single-family/latest-current route가 retrospective ceiling을 넘어 final cube replacement, transfer, clean confirmation 또는 production claim을 생성하면 veto다.

## 판정

- **SUPPORTED:** Phase290 authority 불변, S-GB37 schema-first/numeric-off 구분, prior-exposure ceiling, candidate 0/1, C1 외 rescue 금지, 짧은 outer에서 promotion 차단.
- **CONDITIONAL:** Exact current protected-path inventory, machine access-deny/zero-action receipt, Phase291 write allowlist, S0A→S0B와 route-transition state machine.
- **UNSUPPORTED:** HEAD·index receipt 또는 metadata discovery만으로 protection과 numeric isolation 전체가 완료됐다고 선언하는 해석.
- **VETO:** Target numeric 선접근, protected/index mutation, current snapshot backdate, Phase290 재튜닝, performance-driven baseline/route/subset 전환, candidate slot 재사용, physical-family inflation.

최종 verdict는 **`CONDITIONAL_APPROVAL_CHECKPOINT_A_ONLY / NUMERIC_NO_GO`**다. Proposal은 lineage 원칙을 충분히 반영했지만 후속 receipt를 자기완결적으로 아직 제공하지 않으므로 schema acquisition의 fail-closed 준비만 승인한다.

## 다음 단계

Sol은 S-GB37 source acquisition 전에 exact protection, index, write-allowlist와 access-deny manifest를 먼저 동결·검증해야 한다. 그 뒤 metadata/key/symbol allowlist 안에서만 schema receipt를 만들고, PASS 또는 kill을 기록한 후 멈춘다. Numeric route나 다음 source로의 이동은 새로운 checkpoint 승인 없이는 열지 않는다.
