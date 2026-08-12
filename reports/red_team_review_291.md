# Phase291 final adversarial red-team review

## Verdict

**APPROVE_WITH_LIMITS_BLOCKED_CLOSURE**

Phase291 final implementation은 Sol의 `BLOCK_ALL_NUMERIC_ROUTES`를 실제 산출물 수준에서 fail-closed로 집행했다. Spatial route는 `BLOCKED_FEATURE_CUTOFF`, industry는 `NOT_SELECTED_BY_SOL`, numeric controls는 `NOT_EXECUTED_NUMERIC_BLOCKED`다. Model, prediction, metric, size metric, bootstrap 및 negative-control row는 모두 `0`이고 header-only contract를 지킨다.

이 verdict는 성능 실험 승인이 아니다. Schema recovery의 제한 승인과 numeric closure의 정당한 중단만 승인한다. 성능 개선, 목표 개선률 달성, candidate promotion, clean confirmation, pseudo-real-time, production readiness, fine EMD accuracy 및 final cube replacement는 모두 veto다.

## 독립성 및 접근 범위

- `reports/phase291_schema_red_team.md`, `reports/pohang_phase291_sol_route_lock.md`, final runner, independent verifier, 두 test module, five header-only outputs, four blocked reports와 execution manifest를 직접 읽었다.
- 이번 final review에서는 provider raw body를 열거나 JSON/HTML로 parse하지 않았다. Raw artifact는 byte hash만 계산해 receipt와 대조했다.
- final runner는 execution manifest의 생성 시각과 outputs를 다시 쓰므로 code/data 불변 지시에 따라 재실행하지 않았다. 대신 runner와 verifier source를 비교하고, independent verifier·targeted/full tests·별도 stdlib receipt audit을 수행했다.
- Actual level, prediction 또는 성능 metric은 계산하지 않았다.

## Schema red-team과 Sol authority

Checkpoint1 schema red-team의 verdict `APPROVE_SCHEMA_ONLY`는 final closure와 일치한다. Schema는 latest/current retrospective spatial accounting 증거일 뿐 numeric candidate 실행 권한이 아니다.

Sol route-lock 검증 결과:

- route-lock byte SHA-256: `c2c403c609d96d8cbbf4a678e587e057a56dd7393d7c7b76bba6be58cfaf4c0f`
- semantic SHA-256 재계산: `595b0ae76f32ba7751ba11a6b1e7282c6fbe0ee94c3cfa7e0f8e9d5c38b98e2e`, manifest 값과 일치
- terminal authority: `BLOCK_ALL_NUMERIC_ROUTES`
- numeric target/model/prediction/performance authorizations: 모두 `false`
- selected numeric route: 없음
- spatial blocker: `BLOCKED_FEATURE_CUTOFF`
- industry fallback authorization: `false`
- candidate registry: 모든 baseline/challenger disabled
- fold registry: 모든 numeric common outer ineligible

Schema red-team이 지적한 `additive_across_industry` 과대해석 위험은 Sol lock에서 공간 benchmark를 “각 activity 안의 region-additive complete block”으로 제한하고 industry를 별도 acquisition 대상으로 남김으로써 numeric 경로에서는 봉쇄됐다. Registry 문구 자체는 향후 industry 증거로 재사용해서는 안 된다.

## Raw receipt: hash-only witness

| raw artifact | 현재 SHA-256 | receipt 대조 |
|---|---|---|
| `data/raw/phase291_schema_acquisition/S_GB37/current_price_response.json` | `cc077d3a58633e484edca10a5b0f7471f8400006d8d73c91d93d460c537c6f63` | 일치 |
| `data/raw/phase291_schema_acquisition/S_GB37/metadata_statHtmlContent.html` | `76f10d7f166c76aff5d6835dbc3e211a087c06826c2616bc5f061ff3b0a28e86` | 일치 |

Execution manifest와 final runner는 raw access를 `HASH_ONLY_NO_PARSE`로 기록한다. Final runner source는 acquisition collector를 import하지 않고 `parse_data`를 호출하지 않는다. Independent verifier도 raw path의 byte hash만 확인한다. 이번 review 역시 동일한 제한을 지켰다.

## Runner, verifier와 code receipts

| artifact | 현재 SHA-256 | execution manifest 대조 |
|---|---|---|
| `scripts/run_phase291_schema_acquisition.py` | `4fa05e04c32a35c9bfff93f75dcefaeb83a971d42f96d468f387f9d4ba4545e0` | 일치 |
| `tests/test_phase291_schema_acquisition.py` | `a67864fe7545283d767c6c7b7761c5d0d15b8965c86cfe81c61ea31bd27d3862` | 일치 |
| `scripts/run_phase291_pohang_additive_axis_recovery.py` | `b62d5f55019f38b05b7394845368d8ddd47fc11652f31ffe21af9fb6bf0b980b` | 일치 |
| `scripts/verify_phase291_pohang_additive_axis_recovery.py` | `05da52e1c9d22269f596c130161e33681bc8dfd4e8a62299c1b253a0b3a1796e` | 일치 |
| `tests/test_phase291_pohang_additive_axis_recovery.py` | `d2ff77fd6ad05a831a1474d709195ca401cd072e6e992edacb2da616cd3dcaf8` | 일치 |

Verifier는 runner module을 import하지 않고 자체 expected schemas, route authority, protection, index 및 hashes를 검사한다. 다만 runner와 verifier가 같은 저장소 상수와 authority manifest를 읽는 common-mode 위험은 남으므로 이 review에서 headers, hashes, semantic hash, protected map과 staged patch를 별도 구현으로 재계산했다.

## Header-only numeric outputs

| output | rows | header | SHA-256 receipt |
|---|---:|---|---|
| `data/processed/phase291_predictions.csv` | `0` | exact | `a35a16f0ded65ebbe83a4e637a1a71d5790e252f0f6562d62b7892ff37466e4b` |
| `data/processed/phase291_metrics.csv` | `0` | exact | `b9811ed86c4f35a0b44c54af831639fb54d0658e1421096866109729ecb446a2` |
| `data/processed/phase291_size_bin_metrics.csv` | `0` | exact | `103cc4694968eac12e78973255a1409bcc4ed603c6e1cb76319f9973a2cd9bf4` |
| `data/processed/phase291_bootstrap_results.csv` | `0` | exact | `e1005f4b38d87ae292305862cb73151fda9d558f3debe39c4a294d5b2cb173a9` |
| `data/processed/phase291_negative_controls.csv` | `0` | exact | `ccd6a541f0eb64b5c99249e65c5bd0bf635c459c3993fcb6c73f457bd4d5d06d` |

각 CSV는 BOM-safe header를 exact schema와 비교했고 data row가 없음을 독립 확인했다. 따라서 metric column이 존재한다는 사실을 metric execution으로 오해할 수 없다.

## Blocked report receipts

| report | status | SHA-256 receipt |
|---|---|---|
| `reports/pohang_phase291_baseline_parity.md` | `BLOCKED_FEATURE_CUTOFF` | `7a8228ecd38e2650bfb66f3f02c70e6ab8afe62c834d46317656ab8f249806bf` |
| `reports/pohang_phase291_spatial_axis_benchmark.md` | `BLOCKED_FEATURE_CUTOFF` | `d16eb50728cba002afe55ab8be2ef86bb7ce8ff43f7a8982940745f8195a7946` |
| `reports/pohang_phase291_industry_axis_benchmark.md` | `NOT_SELECTED_BY_SOL` | `171dab61b2883a9f57f277f2b49717efb6b5d244d869317c0b1507aa93647303` |
| `reports/pohang_phase291_negative_controls.md` | `NOT_EXECUTED_NUMERIC_BLOCKED` | `055cbfde3bed7e0f4394d9557d0742102aff85da5779b3e29d7ec87e07566121` |

네 report 모두 model/prediction/performance row `0`, final cube unchanged와 forbidden-claim 문구를 포함하고 execution manifest의 status/hash와 일치한다. Negative controls는 실패나 성공 결과가 아니라 **미실행**이다. 따라서 control pass를 주장하거나 control evidence를 promotion gate에 대입할 수 없다.

## Execution manifest accounting

`data/processed/phase291_execution_manifest.json`의 현재 SHA-256은 `cd08c8deb3ba2810a3bc5aa8f75ff81e74733f8939ad7cbccae20d256c15fac1`이다.

독립 검증 결과:

- `terminal_status=BLOCK_ALL_NUMERIC_ROUTES`
- `spatial_status=BLOCKED_FEATURE_CUTOFF`
- `industry_status=NOT_SELECTED_BY_SOL`
- `negative_controls_status=NOT_EXECUTED_NUMERIC_BLOCKED`
- model fit, prediction, metric, size metric, bootstrap, negative-control counts: 모두 `0`
- baseline parity와 challenger execution: 모두 `false`
- performance claim, final cube modification, Phase279 modification, shadow cube creation: 모두 `false`
- five output receipts와 four report receipts: 현재 bytes·schema·row count와 모두 일치
- five code/test receipts: 현재 bytes와 모두 일치

Manifest는 blocked execution을 완결되게 기록한다. 단, 이 manifest는 “실험을 실행해 성능이 나쁘게 나온 것”이 아니라 “필수 feature/cutoff evidence 부족으로 실험을 열지 않은 것”을 증명한다.

## Protected, P0, P1와 Git index

- protected inventory: `26` paths, canonical map SHA-256 `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7`, 현재 content map과 일치
- P0 final cube SHA-256: `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63`, 일치
- P1 Phase279 directory SHA-256: `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3`, 일치
- Git index: 기존 frozen nationwide `11` paths만 staged
- staged11 restricted binary patch SHA-256: `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`, 일치
- Phase291 final runner 전후 protection/index receipts가 동일하며 독립 현재 계산과도 일치

Phase291 파일과 nationwide staged11을 같은 commit에 섞는 것은 계속 금지한다.

## Adversarial findings와 limits

### F1 — 성능 증거는 존재하지 않는다

Numeric outputs가 모두 header-only이고 baseline/challenger/control이 미실행이므로 개선률, 승률, downside, size-bin 또는 bootstrap에 관한 Phase291 결과는 없다. Schema feasibility를 성능 개선으로 변환하는 해석은 veto다.

### F2 — candidate promotion은 구조적으로 금지된다

Cutoff-safe enabled baseline과 numeric common folds가 없다. C1은 baseline dependency 때문에 disabled다. 현재 spatial panel은 schema/descriptive ceiling만 지원하며 promotion breadth도 충족하지 않는다. Failed/blocked slot의 budget을 새 feature, grid, seed 또는 model family에 재사용하면 사후 rescue가 된다.

### F3 — industry는 실패한 후보가 아니라 미선택 route다

Industry acquisition, unit, official parent-child universe, suppression semantics, feature cutoff와 별도 Sol approval이 없다. Spatial blocker를 근거로 자동 pivot하거나 industry report의 `NOT_SELECTED_BY_SOL`을 industry 성능 실패로 표현해서는 안 된다.

### F4 — negative controls는 미실행이다

Controls가 없기 때문에 leakage·mechanical allocation·alias 위험이 반증된 것이 아니다. Numeric route가 향후 열리면 preregistered controls를 실제 실행하고 veto 결과를 받아야 한다.

### F5 — goal status 문서는 아직 초기 checkpoint 상태다

`reports/pohang_phase291_goal_status.md`는 초기 Checkpoint와 Round0 진행 상태를 여전히 표시한다. 이는 execution manifest의 blocked terminal materialization과 문서 시점이 다르다. Numeric evidence를 훼손하지는 않아 `VETO` 사유는 아니지만, final handoff 전 terminal status, completed schema/council/Sol/red-team과 blocked closure를 append/update해야 한다. 이 red-team 문서가 stale goal status를 대신하는 단일 권위로 오해되어서는 안 된다.

## 명시적 veto

다음을 승인하지 않는다.

- Phase291 성능 개선 또는 목표 개선률 달성 주장
- baseline parity, C1 benchmark, size/downside/bootstrap/control을 실행한 것처럼 서술
- C1 또는 다른 candidate promotion과 final cube 반영
- current/latest snapshot을 first-release, clean confirmation 또는 pseudo-real-time evidence로 해석
- schema pass를 포항 fine EMD accuracy, industry recovery, cross-family transfer 또는 production readiness로 일반화
- dash zero-fill, residual recovery, boundary year 사후 복원, tolerance/period/fold/feature/grid의 결과 기반 변경
- spatial feature block 후 industry로 자동 pivot
- reconciliation-only gain, derived parent 또는 alias를 독립 개선 후보로 계산
- protected/P0/P1 변경 또는 frozen nationwide staged11과 Phase291 commit 혼합

## 다음 evidence batch

다음 checkpoint는 결과를 보지 않은 상태에서 아래 중 하나를 명시적으로 선택하고 hash-lock해야 한다.

### Spatial S0A route

- eligible outer 전체에 대한 exact historical population·establishment·employee source bytes와 source-family identity
- official release date와 `available_from`, revision/vintage class 및 outer cutoff join receipt
- geography-year sibling completeness와 official boundary/crosswalk receipt
- target-derived 여부와 descendant/target exclusion 검사

### Spatial S0B route

- 필요한 predecessor period의 immutable source bytes와 first-release 또는 명시적인 latest-revised ceiling
- lag row의 `available_from`, descendant purge 및 common-fold feasibility
- boundary year를 포함하려면 official effective-date/annual attribution bridge를 새 checkpoint에서 먼저 승인
- 과거 또는 boundary period를 성능 결과 후 붙이는 rescue 금지

### Industry route

- 별도 current-price source acquisition과 item-level unit receipt
- explicit official activity parent-child universe, suppression symbol semantics와 complete-block closure
- official classification bridge, geography crosswalk와 cutoff-safe feature ledger
- 새 Sol route selection; spatial failure만으로 자동 승인하지 않음

어느 route든 baseline이 enable되고 value-blind common folds가 닫힌 뒤 첫 numeric action은 baseline parity뿐이다. Challenger와 controls는 별도 authorization 이후 실행하며, promotion은 broader outer evidence, raw non-worse, macro/downside/large-cell, bootstrap, controls, alias/leakage 및 accounting gates를 모두 통과해야 한다.

## Verification log

- Targeted: `.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_phase291_schema_acquisition.py tests/test_phase291_pohang_additive_axis_recovery.py` → **19 passed**.
- Full suite: `.venv/bin/python -m pytest -q -p no:cacheprovider` → **297 passed**.
- Independent verifier: `.venv/bin/python scripts/verify_phase291_pohang_additive_axis_recovery.py` → **PASS**.
- Independent stdlib audit: execution/route semantic hashes, raw byte hashes only, five headers/zero rows, four report receipts, five code receipts, protected26, P0, P1와 staged11 patch를 재계산 → **PASS**.
- Final runner는 data/report/manifest writer이므로 code/data 불변 조건에 따라 재실행하지 않았다.

최종 결론은 **blocked closure의 재현성 승인**이다. 성능 승인 또는 후보 승격은 아니다.
