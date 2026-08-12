# Phase291 Round 1 — Sol director on lineage guard

## 검토 대상과 독립성

Lineage guard의 Phase290 authority·protection·prior-exposure·index 격리 주장을 Sol Checkpoint A 관점에서 검토했다. Round0 memo와 완료된 cross-review는 proposal의 route/fold/feature 계약을 대조하는 데 사용했지만 target actual, model, prediction, metric은 열거나 계산하지 않았다.

현재 Git 상태는 read-only로 독립 확인했다. HEAD와 branch는 lineage memo와 일치하고, cached path는 기존 nationwide 11개이며 cached binary patch SHA-256도 lineage receipt와 일치했다. Index는 변경하지 않았다. 반면 Phase290 protected pathset 전체의 현시점 재해시와 Phase291 numeric-access zero-action receipt는 이번 Checkpoint A 입력에 완전한 machine-readable 묶음으로 제시되지 않았다.

## 동의

| lineage 주장 | 판정 | Sol 판단 |
|---|---|---|
| Phase290 terminal baseline과 final cube를 immutable authority로 둠 | **SUPPORTED** | Phase291은 신규 additive-axis recovery이며 과거 baseline 재튜닝이나 final cube 교체를 승인하지 않는다. |
| Sol route lock 전 target numeric 접근 금지 | **SUPPORTED** | Schema acquisition 대기 상태에서는 proposal과 value-blind gate만 허용된다. |
| Spatial-first, hard fail 뒤 industry fallback 한 번 | **SUPPORTED** | Round0 council 방향과 일치한다. 다만 현재 checkpoint는 S-GB37 acquisition만 우선하며 후속 route는 별도 승인이다. |
| Chain-linked 합산, suppression 복원, current snapshot backdate 금지 | **SUPPORTED** | Additivity, suppression, feature-cutoff review 모두 같은 veto를 독립적으로 지지한다. |
| Physical family와 prior exposure가 claim ceiling을 제한 | **SUPPORTED** | Latest/current snapshot 내부 반복은 independent confirmation 또는 pseudo-real-time 증거가 아니다. |
| 기존 nationwide staged 11 격리 | **SUPPORTED** | 현재 cached path count와 binary patch SHA가 memo의 receipt와 일치한다. Phase291 commit에 섞어서는 안 된다. |
| 보호 hash·tests가 계속 유효함 | **CONDITIONAL** | Lineage memo의 checkpoint receipt는 유용하지만, Sol lock 시점의 full-path rehash, verifier output, access log와 index allowlist를 새 manifest로 재발행해야 한다. |

## 강한 반박

첫째, lineage memo가 과거 metric과 test 결과를 열거한 사실은 authority receipt로는 허용되지만 Checkpoint A numeric authorization을 만들지 않는다. “재현됐다”와 “새 route가 실행 가능하다”는 별개의 상태다. Schema acquisition이 끝나기 전에 과거 test PASS를 근거로 S-GB37 target path를 열면 veto다.

둘째, 보호 hash 네 종류를 축약 표기하는 것만으로 current workspace protection은 완결되지 않는다. Exact path, byte SHA-256, expected Git status, allowed owner, read/write policy와 검증 시각이 필요하다. 특히 working tree에는 Phase291과 무관한 수정·untracked paths가 존재하므로 “Phase291이 격리됐다”는 주장은 explicit allowlist와 before/after receipt 없이는 조건부다.

셋째, lineage guard의 “정확히 한 route만 Sol이 hash-lock”은 Checkpoint A에 적용하면 시기상조다. 지금 lock할 것은 S-GB37의 acquisition priority와 fail-closed schema contract다. Actual source/status/feature ledger가 닫힌 뒤 Checkpoint B에서만 numeric route와 fold registry를 lock할 수 있다.

넷째, protected path가 불변이어도 current snapshot backdate, feature cutoff 우회 또는 target child read가 발생할 수 있다. 따라서 file protection과 numeric-access prevention은 별도 gate다. Target actual deny test와 zero-action access log 없이는 `NO_TARGET_ACCESS`를 추정해서는 안 된다.

## 필수 수정

- Checkpoint A lineage manifest에 exact protected path, expected SHA-256, current SHA-256, Git status, protection class, allowed mutation을 모두 기록한다. 축약 hash나 report 문장만으로 PASS하지 않는다.
- Existing cached 11은 exact pathset과 binary patch SHA를 동결하고 Phase291 allowlist와 disjoint임을 machine assert한다. Cached/unstaged/untracked를 섞어 하나의 “dirty tree” 상태로 축약하지 않는다.
- Phase291 write allowlist는 이번 단계의 proposal/cross-review와 향후 별도 승인 artifact로 최소화한다. Before/after status diff에서 allowlist 밖 변경이 생기면 즉시 중단한다.
- Target actual/model/prediction/metric path denylist, allowed metadata/key/symbol paths, command/access ledger와 zero-action expectation을 manifest한다. Denied open은 hard exception이어야 하며 target byte read count가 0이어야 한다.
- `S-GB37_SCHEMA_ACQUISITION`과 `S-GB37_NUMERIC_ROUTE`를 별도 상태로 둔다. 전자는 Checkpoint A에서 우선 승인할 수 있지만 후자는 schema·feature·fold·baseline parity receipt 전 `UNAUTHORIZED`다.
- Prior-exposed/latest-current/derived-parent/physical-family labels을 route manifest 필수 enum으로 두고 claim ceiling을 machine assert한다.
- Numeric lock 전에 candidate count를 0으로 고정한다. Gate 통과 뒤에도 candidate는 C1 하나뿐이며 failure 뒤 slot 재사용을 금지한다.

## 반증시험

1. **Authority test:** expected HEAD, branch와 Phase290 terminal-state artifact hash가 exact match해야 한다.
2. **Protected-path test:** final cube, prior output, protected map과 accounting authority의 exact path-bytes hash를 독립 재계산해 모두 match해야 한다.
3. **Index segregation test:** cached pathset이 frozen nationwide 11과 exact equality이고 cached binary patch SHA가 frozen receipt와 같아야 한다. Phase291 path가 cached이면 FAIL이다.
4. **Workspace allowlist test:** Checkpoint 전후 status delta에서 Sol 허용 파일 밖의 신규 mutation이 없어야 한다. 기존 unrelated dirt는 unchanged receipt로만 보존한다.
5. **Access-deny test:** target actual/model/prediction/metric path open 요청은 hard failure와 zero byte/action log를 남겨야 한다. Metadata-only allowlist와 path overlap은 없어야 한다.
6. **Vintage test:** current/latest source를 historical first-release 또는 pseudo-real-time으로 요청하면 verifier가 거부해야 한다.
7. **Route-state test:** schema-acquisition PASS가 numeric authorization을 자동 생성하지 않아야 한다. 모든 dependency receipt 없이는 `numeric_authorized=false`, `candidate_count=0`이어야 한다.
8. **Family/claim test:** 동일 upstream hash의 region/year/activity slice를 여러 physical family로 등록하거나 claim ceiling을 올리면 FAIL이다.
9. **Failure propagation test:** protection, access, schema, feature, fold 또는 baseline parity 하나의 FAIL이 candidate와 dependent promotion 상태를 모두 BLOCKED로 전파해야 한다.

## 판정

Lineage guard 최종 판정은 **`CONDITIONAL`**이다.

- **SUPPORTED:** Phase290 baseline/final cube 불변, Sol lock 전 numeric 금지, spatial-first 범위, prior-exposure ceiling, chain/suppression/backdate veto, nationwide staged 11 격리 원칙.
- **CONDITIONAL:** 보호 hash·verifier·access log의 현재성, exact full pathset과 Phase291 write allowlist, S-GB37 acquisition에서 numeric lock으로 넘어가는 dependency DAG.
- **UNSUPPORTED:** 과거 PASS receipt나 metadata schema discovery만으로 현재 S-GB37 numeric route가 격리·승인됐다고 보는 해석.
- **VETO:** protected path/index 변경, target denylist read, current snapshot backdate, staged 11 혼합, route lock 전 fit/metric, physical-family inflation 또는 prior-exposed 결과의 clean confirmation 주장.

따라서 lineage는 Checkpoint A proposal을 지지하지만 numeric GO를 지지하지 않는다. Exact current protection/access receipts가 추가되고 schema acquisition이 별도 gate를 통과해야만 다음 checkpoint로 이동할 수 있다.

## 다음 단계

Sol은 먼저 보호 path/index/access manifest를 현재 시점으로 재발행하고 `S-GB37_SCHEMA_ACQUISITION`의 metadata·symbol·boundary·feature receipt만 수집한다. 그 결과와 무관하게 target numeric 경로는 닫아 둔다. 모든 hard gate가 통과하면 별도 Checkpoint B에서 source/fold/baseline/C1 semantic hash를 검토하고, 하나라도 실패하면 candidate count 0으로 종료한다.
