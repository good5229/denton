# 포항 Phase291 최종 handoff — blocked closure complete

## 결론

- terminal state: **`BLOCKED_FEATURE_CUTOFF`**
- Sol route verdict: `BLOCK_ALL_NUMERIC_ROUTES`
- temporal authority: **`T0_BASELINE_RETAINED`**
- spatial: `SCHEMA_RECOVERED_NUMERIC_NOT_RUN`
- industry: `NOT_SELECTED_BY_SOL`
- baseline parity / challenger / metric: `NOT_RUN / NOT_RUN / NOT_COMPUTED`
- schema red-team: `APPROVE_SCHEMA_ONLY`
- final red-team verdict: **`APPROVE_WITH_LIMITS_BLOCKED_CLOSURE`**
- final cube modified: `false`

Phase291은 Phase290에서 막혔던 spatial schema의 한 부분을 실제 current-price parent-child source로 복구했다. 그러나 cutoff-safe baseline feature를 확보하지 못해 baseline parity와 C1을 실행하지 않았다. 따라서 성능 개선, 후보 승격 또는 final cube 변경은 없으며 Phase290 temporal T0 baseline이 그대로 권위다.

Final red-team은 fail-closed materialization과 blocked closure의 재현성을 승인했다. 이는 성능 실험 승인이 아니며 schema, feature, fold, candidate 또는 metric 계약을 다시 열지 않는다. Terminal state는 `BLOCKED_FEATURE_CUTOFF`이고 Phase290 temporal T0 baseline을 유지한다.

## Phase291에서 개선된 바

1. KOSIS `216/DT_GRDP202037_02/A3`, 백만원, current-price 명목 GRVA를 spatial source로 직접 획득하고 raw bytes와 request receipt를 잠갔다.
2. Table-local explicit 경상북도 parent와 23개 official children, 17개 activity의 exact key universe를 확인했다.
3. Dash를 numeric zero와 분리하고 해당 parent-year-activity block 전체를 제외했다. Parent residual 복원이나 sibling interpolation은 하지 않았다.
4. 2020–2022에서 geography mapping, complete children과 raw accounting closure를 통과한 48개 block과 3개 schema outer를 확보했다.
5. 2023 군위 boundary uncertainty를 모든 activity에 일관되게 전파해 제외했다.
6. Candidate·fold·metric·size·bootstrap·claim ceiling을 fail-closed route lock으로 고정하고, feature가 없을 때 numeric output을 header-only 0-row로 만드는 runner와 독립 verifier를 구현했다.
7. Protected 26, final cube P0, Phase279 P1과 기존 nationwide staged 11을 before/after 동일하게 유지했다.

## 개선되지 않은 바

- Historical population, establishment와 employee share의 exact bytes, sibling completeness와 `release_date/available_from`가 닫히지 않았다. S0A는 실행 불가다.
- S0B는 same-family/latest-revised 한계와 available-from 미확정이 남았다. 가장 넓게 보아도 lag가 가능한 schema outer는 2021–2022 두 개뿐이라 baseline-parity 최소 outer 3에 미달한다.
- Baseline parity, C1 fit, prediction, pooled/macro metric, outer win, size-bin, raw/reconciled comparison, bootstrap과 numeric negative controls는 실행되지 않았다.
- Promotion에 필요한 outer 5 이상을 확보하지 못했다. 현재 3 outer는 feature가 해결돼도 parity/descriptive ceiling뿐이다.
- Industry source acquisition, explicit activity parent-child closure, item-level unit, suppression과 KSIC bridge는 수행하지 않았다.
- First-release/pseudo-real-time, independent physical family와 fine EMD transfer는 확보되지 않았다.

## Goal §21 최종 질문 — 13개 묶음 답변

첨부 Goal §21에는 18개의 개별 문장이 있다. 누락을 피하면서 요청된 13개 답변 형식을 맞추기 위해 관련 항목을 아래처럼 묶어 모두 답한다.

### 1. Phase290 spatial/industry schema blocker를 어떻게 해소했는가?

Spatial에 한해 chain-volume extract를 재사용하지 않고 current-price KOSIS table을 새로 획득했다. Exact item/unit, explicit parent, child/activity key product, lexical status, closure와 boundary를 table-local contract로 검증했다. Industry blocker는 해소하지 않았고 route를 선택하지 않았다.

### 2. 사용한 unit은 가산 가능한가? 공식 근거는 무엇인가?

선택 item은 `A3 지역내총부가가치(명목)`, unit은 `백만원`, price basis는 current price다. OECD/Eurostat national-accounts guidance와 KOSIS item metadata를 근거로 chain-linked 비가산 문제를 피했다. 단, 승인은 **각 activity 안에서 region children을 합하는 current-price spatial closure**에만 적용된다. Industry activity total→children additivity나 time additivity를 증명하지 않는다.

### 3. Parent는 explicit official인가, derived complete parent인가?

Table-local `경상북도` 행인 **explicit official parent**다. Derived parent를 만들거나 official parent를 child sum으로 덮어쓰지 않았다.

### 4. Suppression·other·unclassified를 어떻게 처리했는가?

Raw status는 numeric과 dash를 분리했다. Dash 4개는 모두 `울릉군 × 광업`이며 해당 block 전체를 ineligible 처리했다. Zero 대체, residual recovery와 imputation은 없었다. Broad activity `문화 및 기타서비스업`은 official activity member로 보존했으며 unknown residual로 재분류하지 않았다.

### 5. Eligible block과 제외 block의 수·비율은 얼마인가?

총 parent-year-activity block 68개 중 48개가 eligible로 **70.588%**, 20개가 제외돼 **29.412%**다. 2020–2022는 각 16개 eligible이다. 2023의 17개는 boundary 미해결로 모두 제외됐고, 그 안에 dash 1개가 중복된다. 나머지 2020–2022 dash block 3개가 추가 제외돼 unique excluded block은 20개다. Raw cell status 기준 dash 관측은 4개다.

### 6. Geography·KSIC crosswalk는 complete·unique한가?

선택 spatial route의 2020–2022 geography는 table-local direct identity, weight 1, duplicate/unresolved 0으로 complete·unique하다. 2023은 unresolved라 제외했다. Activity는 같은 table의 broad-activity identity만 잠갔다. External KSIC bridge와 industry parent-child hierarchy는 검증하지 않았으므로 industry 관점에서는 complete를 주장하지 않는다.

### 7. Feature는 fine 적용과 동형적이며 fold cutoff 전에 이용 가능한가?

아니다. Static region/activity identity는 schema field일 뿐 allocation baseline이 아니다. Historical population/business/employment share는 exact bytes, complete siblings와 available-from가 없어 S0A에 사용할 수 없다. Lagged child share도 same target family이고 available-from가 미확정이다. 따라서 fine 적용 동형성과 cutoff availability가 함께 닫힌 feature는 0개다.

### 8. Baseline parity가 exact하게 재현됐는가?

아니다. Enabled baseline과 numeric common outer가 모두 0이므로 parity를 실행하지 않았다. S0B를 latest-revised structural baseline으로 최대한 허용해도 2021–2022 두 potential outer뿐이라 최소 3에 못 미친다.

### 9. Candidate는 pooled와 macro에서 모두 개선됐는가?

판정 불가다. `C1_OFFSET_SOFTMAX_RIDGE_V1`은 유일한 사전등록 challenger지만 `BLOCKED_DEPENDENT_BASELINE`이고 실행되지 않았다. Pooled·macro metric row는 0이다.

### 10. Outer 과반수, large·small·near-zero, raw/reconciled 결과는 어떠한가?

모두 `NOT_APPLICABLE_NOT_RUN`이다. Outer win, size-bin metric과 raw/reconciled metric row는 0이다. Reconciliation-only gain이나 raw improvement 주장은 생성하지 않았다.

### 11. Primary/secondary bootstrap과 negative control 결과는 무엇인가?

Bootstrap과 numeric negative control은 실행되지 않았다. 계약상 primary는 outer-cluster paired resampling, secondary는 outer 안 parent-block hierarchical resampling이며 secondary가 primary를 대체할 수 없다. 현재 outer 3은 promotion minimum 5보다 적어 feature가 해결돼도 bootstrap promotion decision은 불가하다. Numeric control을 실행하지 않았으므로 “기대대로 실패했다”는 주장도 하지 않는다.

### 12. Same-family 한계, fine/production 금지와 보호 산출물은 어떻게 처리했는가?

S_GB37은 `PF_GB_GRDP_CURRENT_SNAPSHOT` 한 physical family이고 latest/current retrospective snapshot이다. Independent confirmation, pseudo-real-time, transfer, fine EMD accuracy와 production claim을 금지했다. Final cube P0는 `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63`, Phase279 P1은 `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3`, protected map은 `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7`로 before/after 불변이다. Final cube는 수정하지 않았다.

### 13. 다음 independent actual에서 zero-retuning 검증할 frozen 후보가 생겼는가?

아니다. C1 spec은 budget과 alias/zero/pooling 규칙이 잠겼지만 실행 가능한 baseline·common folds가 없으므로 **frozen validation candidate가 아니라 disabled preregistration slot**이다. 다음 actual에서 바로 fit해서는 안 되며, 먼저 새 evidence checkpoint에서 S0A 또는 feasible S0B를 닫아야 한다.

## Terminal artifacts와 검증

| artifact | receipt |
|---|---|
| Sol route lock | `BLOCK_ALL_NUMERIC_ROUTES`; semantic SHA `595b0ae76f32ba7751ba11a6b1e7282c6fbe0ee94c3cfa7e0f8e9d5c38b98e2e` |
| execution manifest | SHA-256 `cd08c8deb3ba2810a3bc5aa8f75ff81e74733f8939ad7cbccae20d256c15fac1` |
| schema red-team | `APPROVE_SCHEMA_ONLY`; SHA-256 `c0c00d5824e2498d89bd4a916f5e21eb0274289232e0414576759d3b9bf56f66` |
| final red-team | `APPROVE_WITH_LIMITS_BLOCKED_CLOSURE`; SHA-256 `70cc2180dedbece0712fcd22f46511795b9d78d3c520dd17288b8afa847b28b1` |
| predictions / metrics / size / bootstrap / controls | exact headers, 각각 0 rows |
| independent verifier | `PASS: all numeric rows 0; protected P0/P1 unchanged` |
| targeted tests | `19 passed` |

Final runner는 raw actual을 parse하지 않고 hash-only로 확인했다. Execution manifest에는 model fit, prediction, metric, size, bootstrap, negative control count가 모두 0이며 baseline/challenger 실행, performance claim, shadow cube와 final cube modification flag가 모두 false다.

## 다음 evidence batch

우선순위는 **S0A external feature cutoff closure**다.

1. 2020–2022 각 outer에 대해 23개 child 전체가 있는 historical 주민등록 인구 raw bytes를 획득하고 source hash, reference period, official release timestamp, `available_from`, geography vintage와 sibling completeness를 잠근다.
2. 같은 방식으로 사업체·종사자 source를 획득하되 target current-price GRVA와 독립 physical family인지, final EMD에서도 같은 parent-relative transform을 zero-retuning으로 생성할 수 있는지 검증한다.
3. S0A가 닫히면 새 Sol checkpoint에서 baseline parity만 먼저 승인한다. Outer 3이므로 challenger promotion은 계속 금지한다.
4. S0B를 검토하려면 2019 predecessor 또는 2023 official boundary bridge를 결과와 무관하게 새 source receipt로 제시하고, latest-revised ceiling·available-from·descendant purge를 잠가 outer 3 이상을 확보해야 한다. 기존 lock에 사후로 행을 붙이지 않는다.
5. Promotion을 목표로 한다면 같은 item/unit/universe와 lossless boundary 아래 outer 5 이상을 별도 입증해야 한다. Outer 3 parity 결과를 promotion 근거로 확장하지 않는다.
6. Industry는 자동 fallback이 아니다. I_JN36의 explicit activity hierarchy, item-level unit, symbol status, closure, KSIC bridge, feature cutoff를 독립 acquisition한 후 새 checkpoint에서만 선택 가능하다.

## 최종 red-team 반영

Schema red-team finding R1은 spatial closure를 `activity별 region additivity`로 좁혀 반영했고 industry additivity 주장을 금지했다. R2에 따라 closure tolerance와 2023 boundary exclusion을 immutable로 유지했다. Final red-team의 F1–F4에 따라 성능 증거·candidate promotion·industry 실패·negative-control PASS를 주장하지 않는다. F5의 stale checkpoint finding은 goal status를 terminal blocked closure로 갱신해 해소했다. 최종 verdict는 **`APPROVE_WITH_LIMITS_BLOCKED_CLOSURE`**이며, blocked closure의 재현성 승인이지 accuracy PASS 또는 numeric authorization이 아니다.
