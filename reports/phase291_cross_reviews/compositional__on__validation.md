# 상대 제안 요약

검토 대상은 `compositional_operator.md`와 `nested_validation_statistician.md` 두 memo뿐이다. Target actual, numeric model, prediction, metric은 열거나 계산하지 않았다.

Validation 제안은 baseline parity 뒤 baseline+최대 2 challenger를 value-blind COMMON outer에서 nested 평가하고, outer cluster를 primary evidence/bootstrap 단위로 삼는다. Outer-train size bins, raw/reconciled 분리, pooled·macro·downside·control 12-gate를 함께 요구한다. 이 골격은 C1 offset-softmax Ridge를 공정하게 비교할 수 있다.

다만 C1의 frozen spec은 **후보 1개, lambda 3개, deterministic seed 1개, epsilon/feature/pooling mode 비탐색**이다. Validation memo의 generic “최대 2 candidate×12 config×3 seed”, epsilon·clipping까지 config 포함, seed averaging, `actual magnitude 또는 baseline share` bin 선택지는 C1에 그대로 적용하면 별도 rescue search가 된다. 최종 범위는 **validation skeleton supported, C1-specific amendment required**다.

## supported

| 쟁점 | 판정 | 이유 |
|---|---|---|
| Parent-block fold integrity | `SUPPORTED` | 같은 parent의 모든 child를 항상 같은 fold에 두므로 simplex vector를 train/test로 쪼개지 않는다. Child row를 독립 observation으로 세지 않는 C1 계약과 일치한다. |
| Nested selection | `SUPPORTED` | Outer test와 inner config selection을 분리하고 scale·feature selection을 outer-train 안에 가둔 설계는 C1 lambda 선택에 필요하다. |
| Value-blind common folds | `SUPPORTED` | Baseline과 enabled C1의 key/release/solver intersection을 target value 전에 고정하면 model별 유리한 fold 선택을 막는다. |
| Primary bootstrap unit | `SUPPORTED` | Outer-cluster paired gain을 primary로 두고 child-cell flat bootstrap을 금지한 것은 compositional dependence와 pseudo-replication을 반영한다. |
| Secondary bootstrap | `SUPPORTED` | Parent blocks를 outer 안에서 계층 resample하고 primary를 대체하지 않는 구조는 small-block sensitivity 진단으로 적절하다. |
| Raw non-worse | `SUPPORTED` | Raw C1이 baseline보다 악화하면 reconciliation 결과와 무관하게 기각하는 hard gate가 맞다. |
| Pooled·macro co-gate | `SUPPORTED` | Large child가 지배하는 pooled 개선만으로 승격하지 않고 parent-block macro와 함께 보는 것이 block-weighted C1 검증에 필요하다. |
| Outer>=5 promotion ceiling | `SUPPORTED` | Goal의 route 실행 최소 outer 3과 promotion evidence를 구분해 3–4 outer를 parity-only로 제한한 것은 보수적이고 공정하다. |
| Alias 병합 | `SUPPORTED` | Raw prediction equality를 metric 전에 병합하고 남는 budget을 재사용하지 않는 것은 link-equivalent 후보의 중복 승리를 막는다. |

## conditionally_supported

| 쟁점 | 판정 | 조건 |
|---|---|---|
| Candidate budget | `CONDITIONALLY_SUPPORTED` | Goal 상한 2는 일반적으로 맞지만 C1 검증 registry는 baseline+`C1_OFFSET_SOFTMAX_RIDGE_V1`만 enable해야 한다. 사용하지 않는 candidate2가 COMMON을 축소하거나 blocked slot을 대체해서는 안 된다. |
| Inner objective | `CONDITIONALLY_SUPPORTED` | Inner pooled WMAPE 우선+macro non-worse co-gate는 가능하다. 단 세 lambda에 동일 eligible blocks와 frozen raw metric을 써야 하며 true-zero APE/MAPE는 selection에 넣지 않는다. |
| Size bins | `CONDITIONALLY_SUPPORTED` | Outer-train-only threshold와 candidate-independent bins는 타당하다. 그러나 `actual child magnitude`와 `baseline share` 중 하나를 route lock 전에 고정하고, level bin과 share bin을 혼합하지 않아야 한다. |
| Primary bootstrap P | `CONDITIONALLY_SUPPORTED` | Outer-cluster paired resampling은 올바른 단위지만 outer exchangeability가 미입증이고 n=5도 작다. `P(candidate better)`는 frozen outer에 대한 heuristic robustness로만 쓰고 population probability/clean confirmation으로 해석하지 않는다. |
| Subfamily gate | `CONDITIONALLY_SUPPORTED` | 최소 2 region/year subfamily 개선은 broad concentration 방지에 유용하다. Subfamily key를 outer 전에 고정하고 동일 outer를 중복 subfamily win으로 세지 않아야 한다. |
| Accounting closure | `CONDITIONALLY_SUPPORTED` | C1 softmax 합 1은 operator invariant/code check다. Cross-hierarchy reconciliation closure도 accounting gate로 유지할 수 있지만 predictive improvement로 세면 안 된다. |
| Raw/reconciled comparison | `CONDITIONALLY_SUPPORTED` | C1의 softmax normalization은 raw operator 내부다. 그 뒤 별도 official hierarchy map만 reconciled로 정의하고, baseline/C1에 동일 map을 적용해야 한다. |
| 12 promotion gates | `CONDITIONALLY_SUPPORTED` | Goal thresholds를 모두 요구하는 것은 공정하다. 다만 APE eligibility, material tolerance, empty bin, tie, zero denominator를 route lock 전에 기계적으로 정의해야 한다. |

## unsupported

1. **C1에서 epsilon을 config로 탐색하는 설계는 unsupported다.** C1은 zero type과 source resolution로 epsilon/replacement를 key·metadata 단계에서 고정하며 grid로 세지 않는다. Inner WMAPE로 epsilon을 고르면 zero handling rescue tuning이다.
2. **C1에서 feature subset·clipping을 12-config budget에 넣는 generic 설계는 unsupported다.** C1은 frozen feature set, no clipping, pooling mode key-only lock, lambda `{0.1,1,10}` 세 설정만 허용한다.
3. **Seed averaging은 C1 spec과 맞지 않는다.** Convex Ridge/softmax implementation은 deterministic seed 1개여야 한다. 최대 3 seed 평균은 별도 ensemble operator이며 candidate hash·fit budget을 바꾼다.
4. **`actual magnitude 또는 baseline share`라는 size-bin 선택지는 미결정이다.** Parent 규모가 다른 composition에서 currency level quantile과 share quantile은 다른 질문이다. 결과 전 하나를 primary로 고정하거나 둘을 별도 diagnostic axis로 사전등록해야 한다.
5. **APE>20% gate의 zero 계약이 없다.** C1은 true target zero를 cross-entropy에서 허용하지만 APE는 denominator 0에서 정의되지 않는다. `eligible APE`가 positive target 중 어떤 floor/rounding rule을 쓰는지 고정하지 않으면 new-bad-cell count가 임의적이다.
6. **Reconciliation 정의가 C1에 비해 넓다.** Raw C1은 이미 simplex closure를 만족한다. 동일 parent sum만 다시 맞추는 projection이 C1 raw를 material하게 바꾸면 operator/implementation 오류이지 정상 reconciliation gain이 아니다.
7. **COMMON이 모든 registry candidate의 교집합이라는 일반식은 C1 단독 평가에 과도하다.** Enabled가 아닌 candidate2 또는 solver-failed challenger 때문에 C1의 공통 fold가 줄어들어서는 안 된다. 비교 pair별 enabled-set hash가 필요하다.

## veto

다음은 C1 검증의 즉시 veto다.

- Child/industry cell을 fold, win, bootstrap, effective sample 또는 seed replication으로 센다.
- Outer target을 사용해 lambda, epsilon, zero replacement, feature, clipping, pooling mode, size threshold 또는 reconciliation map을 정한다.
- C1의 3 lambda 외 config나 seed ensemble을 추가하고도 같은 candidate ID를 유지한다.
- Candidate2의 실패/성능을 본 뒤 COMMON을 재정의하거나 남는 slot을 다른 log-ratio/CLR/XGBoost 후보로 채운다.
- Size-bin basis를 outer 결과 후 actual level과 baseline share 사이에서 바꾸거나 candidate별 threshold를 쓴다.
- Target zero/near-zero를 arbitrary epsilon으로 APE eligible로 만들거나 undefined APE를 PASS로 센다.
- Softmax normalization을 reconciliation 개선으로 세거나, post-reconciliation만 좋아진 C1을 승격한다.
- Same physical family의 region/year/activity slices를 independent family/panel win으로 센다.
- Outer 3–4 또는 nonexchangeable outer bootstrap의 10,000 resample 수를 independent evidence 크기로 해석한다.
- Alias C1/baseline 또는 link-equivalent candidate를 별도 candidate win으로 유지한다.

## 필수 수정

1. C1 registry를 `enabled_candidates=[C1_OFFSET_SOFTMAX_RIDGE_V1]`, `lambda=[0.1,1,10]`, `seed=deterministic_1`, `feature_set=frozen`, `clipping=NONE`, `epsilon_mode=METADATA_LOCKED_NOT_TUNED`, `pooling_mode=KEY_ONLY_LOCKED`로 고정한다. Config count는 3이다.
2. `COMMON_C1 = feasible(baseline) ∩ feasible(C1)`을 value-blind hash로 materialize한다. Disabled candidate2와 controls는 intersection에 넣지 않는다. Baseline-only extra folds는 parity receipt만 남긴다.
3. Fold/fit/bootstrap receipt에서 `n_samples=n_parent_blocks`, `child_rows_not_independent=true`, `all_children_same_fold=true`, `block_loss_weight=1`을 assert한다.
4. Primary size-bin basis를 route lock 전에 하나로 고정한다. Composition fairness에는 outer-train baseline share quantile을 우선 권고하며, currency-level bins가 필요하면 별도 diagnostic으로 명명한다. Zero/tie/empty-bin 처리와 key hash를 저장한다.
5. APE eligibility를 `target>frozen_positive_floor` 등 exact predicate로 고정한다. True zero는 APE count에서 제외하되 absolute/share error와 near-zero bin에는 반드시 남긴다. Floor를 result로 튜닝하지 않는다.
6. Raw를 `offset-softmax output`, reconciled를 `post-operator external hierarchy map`으로 명시한다. Parent-only projection이 raw를 tolerance 밖에서 바꾸면 `IMPLEMENTATION_FAIL`; reconciliation collapse/hash equality를 별도 기록한다.
7. Primary bootstrap 결과에 `OUTER_CLUSTER_HEURISTIC_WITHIN_FAMILY`, outer count, distinct resample support, exchangeability limitation을 표시한다. Secondary parent-block 결과가 primary veto를 뒤집지 못하게 한다.
8. Promotion gate의 large material tolerance, macro non-worse tolerance, tie, worst-block denominator, subfamily key를 target 전에 hash-lock한다. Empty required bin 또는 undefined gate는 PASS가 아니라 promotion unavailable이다.

## 최종 판정

**`APPROVE_WITH_C1_SPECIFIC_AMENDMENT / NO_NUMERIC_AUTHORIZATION`**.

Validation의 common-fold, outer-cluster primary bootstrap, raw non-worse, pooled·macro·downside co-gate는 C1을 공정하게 검증할 수 있다. 그러나 generic 2×12×3 search를 C1에 적용하면 compositional memo의 한 후보·3 lambda·1 deterministic seed 계약을 위반한다. Size-bin basis와 APE zero eligibility도 아직 미폐쇄다.

따라서 위 8개 수정이 hash-lock되기 전에는 C1 numeric fit을 허용하지 않는다. 수정 후에도 승격은 outer>=5와 12 gate 전부를 통과한 single-family retrospective development claim에만 한정되며, reconciliation closure나 bootstrap 반복 수가 claim ceiling을 높이지 않는다.
