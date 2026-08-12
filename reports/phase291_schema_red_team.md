# Phase291 Checkpoint1 delta red-team: schema review

## Verdict

**APPROVE_SCHEMA_ONLY**

`S_GB37`의 current/latest current-price spatial parent-child schema는 raw byte receipt, 물리 key product, lexical status, complete-block closure 및 고정 fallback stop 관점에서 재현된다. 승인은 accounting schema에만 적용된다. Feature baseline, model fit, prediction, performance metric, promotion 및 industry additivity는 승인하지 않는다.

## 검토 범위와 독립 계산 원칙

다음 구현·증거를 읽고, runner의 `audit_route` 결과를 그대로 재사용하지 않는 별도 표준 라이브러리 계산으로 raw JSON과 metadata HTML을 다시 파싱했다.

- `scripts/run_phase291_schema_acquisition.py`
- `tests/test_phase291_schema_acquisition.py`
- `data/raw/phase291_schema_acquisition/S_GB37/`의 raw body와 receipt
- Checkpoint1이 생성한 6개 processed registry
- `data/processed/phase291_schema_acquisition_manifest.json`
- `reports/pohang_phase291_additivity_schema_audit.md`
- `reports/pohang_phase291_agent_council_round0.md`
- `reports/pohang_phase291_cross_reviews.md`
- 후속 veto 확인을 위한 `reports/pohang_phase291_sol_route_lock.md` 및 route-lock registries

독립 계산은 key·status·closure 확인에 필요한 actual 값만 메모리에서 읽었고 actual level, 예측 또는 성능 값을 출력·보존하지 않았다. runner는 processed data를 다시 쓰므로 재실행하지 않았고, read-only targeted tests와 독립 계산만 수행했다.

## Raw byte와 receipt 검증

| artifact | 현재 SHA-256 | receipt/manifest 대조 |
|---|---|---|
| `data/raw/phase291_schema_acquisition/S_GB37/current_price_response.json` | `cc077d3a58633e484edca10a5b0f7471f8400006d8d73c91d93d460c537c6f63` | data receipt와 일치 |
| `data/raw/phase291_schema_acquisition/S_GB37/metadata_statHtmlContent.html` | `76f10d7f166c76aff5d6835dbc3e211a087c06826c2616bc5f061ff3b0a28e86` | metadata receipt와 일치 |
| `data/raw/phase291_schema_acquisition/S_GB37/data_receipt.json` | `0947c538ae9cb191d344d29462f4f57275f696842b007d3812a7949fedf30218` | route-lock upstream receipt와 일치 |
| `data/raw/phase291_schema_acquisition/S_GB37/metadata_receipt.json` | `3e6817883dfad7077a66ed5a8f3b83d825069ce58d0ab164f6158cd092803f19` | route-lock upstream receipt와 일치 |

- 두 raw body의 byte hash를 독립 계산해 receipt와 일치함을 확인했다.
- endpoint와 redacted parameter를 canonical JSON으로 다시 hash한 request semantic SHA도 두 receipt 모두 일치했다.
- data receipt의 `apiKey`는 `<REDACTED>`이고 `api_key_persisted=false`다.
- metadata에서 item `A3=지역내총부가가치(명목)`, unit `백만원`, explicit parent `경상북도`가 유일하게 확인된다.
- 이 receipt는 retrieval 당시의 current/latest snapshot을 증명할 뿐 first-release vintage를 증명하지 않는다.

## 독립 schema accounting

### Key product와 universe

- raw rows는 `1632`이며 독립 key `(reference_year, geography, activity)`도 `1632`개로 모두 유일하다. duplicate는 없다.
- Cartesian product는 `4 years × (1 explicit parent + 23 children) × 17 activities = 1632`로 닫힌다.
- raw geography/activity key set은 metadata dimension key set과 정확히 같다.
- parent는 metadata상 explicit official parent이며 derived parent를 만들지 않았다.
- 각 parent-year-activity block은 explicit parent와 `23`개 child를 모두 포함한다. missing, unexpected 및 duplicate child key는 없다.

### Lexical status와 dash 위치

- 독립 lexical parser 결과는 `NUMERIC_OBSERVED=1628`, `DASH_MISSING=4`, modifier 없음이다.
- dash는 매 year 동일한 table-local cell인 `울릉군 × 광업`에만 위치한다: `2020`, `2021`, `2022`, `2023`.
- 네 block은 통째로 ineligible이며 `0` 대체, residual recovery 또는 closure 계산을 하지 않았다.
- blank, ellipsis, `X`, nonfinite/parse-error 또는 provider literal zero는 이 raw body에서 관측되지 않았다.

### Closure와 boundary

- closure tolerance는 코드와 registry 모두 `0.5 × 23 + 1e-9 = 11.500000001 백만원`으로 일치한다.
- numeric complete block은 모두 이 더 엄격한 envelope 안에서 closure를 통과했고 closure hard fail은 없다.
- `2023`은 `UNRESOLVED_GUNWI_TRANSFER_EFFECTIVE_2023` boundary로 모든 `17` activity block이 제외된다. 이 exclusion은 보수적이고 일관되지만, 해당 year를 되살리려면 별도의 official boundary/crosswalk receipt가 필요하다.
- boundary year와 dash block의 중복 제외를 반영하면 eligible block은 `48`이다. 각 eligible outer에는 `16`개 block이 있고 eligible outer는 `3`개다.
- 따라서 schema feasibility gate인 outer `3`, total parent blocks `30`, per-outer blocks `5`를 모두 충족한다. promotion minimum outer `5`는 충족하지 않는다.

## 6개 registry와 manifest 대조

| registry | SHA-256 | manifest row/schema receipt |
|---|---|---|
| `data/processed/phase291_upper_panel_registry.csv` | `42d2101087e8f14b8d0e3087b0bd6bab941f94d89f4568788d49670d3f9080fe` | 일치 |
| `data/processed/phase291_additivity_registry.csv` | `7408f44810e60d9ed3ac3623d8ab8fab2eeacd2085cb0c4cb78526f17ab7ac6d` | 일치 |
| `data/processed/phase291_parent_child_contract.csv` | `113ac7b29c52e668ab02ee6f7e2e3dd97e3e7a674f7ed874497f9b3ae3e452c8` | 일치 |
| `data/processed/phase291_geography_crosswalk.csv` | `9a0eb19789b56c11d29661b6850e3bdaadc3d7482d7aca51a5eecf13f145b96d` | 일치 |
| `data/processed/phase291_industry_crosswalk.csv` | `5aad77b14b5b86f310e5aca9769e5d23e8ca75e27ce9aecc11efd0f8bbf0ff84` | 일치 |
| `data/processed/phase291_feature_availability.csv` | `aea1fb9accb7cf2c9c762f1aac959e4289c110e387f0923c0f315e39d0fba2dd` | 일치 |

- 현재 manifest SHA-256은 `3fe8896cad688367acc3000bf96eb3103406e752a48e251bfef5b37a9534fb05`다.
- 6개 output의 현재 byte hash, row count와 column list가 manifest receipt에 모두 일치한다.
- audit report SHA-256 `3f74061ccf6b0d4795fab4f5659cb4b44cf79a179dfefbfa99ac3538a698bdb4`가 manifest와 route-lock upstream receipt에 일치한다.
- script SHA-256 `4fa05e04c32a35c9bfff93f75dcefaeb83a971d42f96d468f387f9d4ba4545e0`와 test SHA-256 `a67864fe7545283d767c6c7b7761c5d0d15b8965c86cfe81c61ea31bd27d3862`도 route-lock upstream receipt와 일치한다.

## Feature, fallback, model/metric gate

- static identity fields는 schema key로만 PASS이며 baseline feature로 충분하지 않다.
- historical population, establishment, employee share와 lagged child share는 모두 `BLOCKED`다. release/available-from, exact historical bytes 또는 sibling completeness가 닫히지 않았다.
- candidate registry의 baseline과 challenger는 모두 disabled이고 fold registry의 numeric common outer는 없다.
- manifest는 fixed order `S_GB37 → S_JN36 → S_CB33`, attempted route `S_GB37`, stop reason `S_GB37_SCHEMA_GATE_PASS_STOP_BEFORE_FALLBACK`을 기록한다. 첫 pass 이후 fallback이 실제로 멈췄다.
- manifest의 `numeric_model_opened`, `prediction_created`, `performance_metric_computed`는 모두 `false`다. Phase291 파일 inventory에도 model, prediction 또는 metric output artifact는 없다.
- audit report의 claim은 current/latest snapshot schema·symbol·closure·coverage로 제한되고 council synthesis의 `SCHEMA_ROUTE_APPROVED_WITH_LIMITS / NUMERIC_PERFORMANCE_NO-GO`와 일치한다.

## Red-team finding

### R1 — industry additivity 문구의 해석 범위

`phase291_additivity_registry.csv`는 `additive_across_industry=CONDITIONAL_COMPLETE_BLOCK_ONLY`를 기록하지만, 이번 독립 계산과 parent-child contract가 직접 검증한 것은 **각 activity 안에서 explicit province parent와 23 regional children의 합계 폐쇄**다. activity total과 broad industry children 간의 별도 parent-child closure는 이 runner가 계산하지 않았다.

이는 spatial schema 승인 자체를 뒤집지는 않으므로 `VETO_SCHEMA` 사유는 아니다. 다만 해당 필드를 industry numeric authorization 또는 industry additivity 완료로 읽는 것은 veto한다. Sol lock은 이번 pass를 `additive_across_region within each activity only`로 좁혀야 하며, industry route는 별도 explicit activity hierarchy와 closure receipt 전까지 BLOCKED여야 한다.

### R2 — tolerance와 boundary의 향후 변경

현재 tolerance는 child 수에만 비례한 보수적 envelope이고 모든 numeric block이 이를 통과한다. false-positive 증거는 없다. 다만 model/metric을 본 뒤 tolerance를 완화하거나 boundary year를 다시 넣으면 사후 선택이 된다. 상수와 boundary exclusion은 다음 numeric checkpoint 전에 immutable lock으로 남겨야 한다.

## 후속 Sol lock의 필수 veto

1. `S_GB37` 승인은 latest/current retrospective **spatial schema only**로 고정하고 first-release, pseudo-real-time, clean confirmation, fine geography accuracy 또는 production claim을 veto한다.
2. feature ledger가 닫히기 전 baseline, C1, common folds, model fit, prediction 및 metric 실행을 veto한다.
3. `2023`은 official boundary bridge가 별도 receipt로 승인될 때까지 제외한다. post-result reincorporation을 veto한다.
4. dash가 있는 `울릉군 × 광업` block은 whole-block exclusion을 유지하고 zero fill, residual recovery, sibling interpolation을 veto한다.
5. closure tolerance, expected `23` children, `17` activities, symbol policy와 route order를 numeric 결과 전에 hash-lock한다. 결과 기반 완화·coarsening·fallback을 veto한다.
6. `additive_across_industry`를 이번 pass의 증거로 사용하지 않는다. industry는 explicit activity parent-child universe, item-level unit, suppression semantics와 별도 closure를 요구한다.
7. outer `3`은 schema/descriptive feasibility ceiling으로만 사용한다. promotion outer `5` 미충족 상태에서 candidate promotion을 veto한다.
8. raw/reconciled를 분리하고 reconciliation-only gain, derived parent의 독립 actual 취급 및 exact alias의 개선 주장을 veto한다.
9. `S_JN36` 또는 `S_CB33` 재개, industry pivot 또는 새로운 feature family는 새 checkpoint와 사전 고정된 사유 없이는 veto한다.

## 검증 실행

- `.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_phase291_schema_acquisition.py`: **PASS, 8 passed**.
- system Python에는 pytest가 설치되어 있지 않아 동일 명령은 실행되지 않았고, 저장소의 격리된 `.venv`로 재실행해 통과했다.
- 독립 stdlib parser로 raw/metadata byte hash, request semantic hash, Cartesian key product, lexical status, dash 위치, complete block, closure, boundary와 eligibility를 재계산했다.
- runner는 output을 다시 쓰므로 code/data 수정 금지에 따라 재실행하지 않았다.
- 최종 판정은 schema 증거에만 적용되며 performance 승인으로 확장되지 않는다.
