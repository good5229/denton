# Phase290 J adversarial red-team — Loop 1

## 1. 최종 판정

**`BLOCKED` — baseline 유지 결론은 지지하지만 Phase290 Loop 1 package의 승인·종료는 차단한다.**

차단 사유는 후보 성능이 나빠서가 아니다. 현재 결과는 T0 유지와 candidate 미승격을 충분히 지지한다. 그러나 frozen metric contract와 다른 size-bin 계산, negative-control veto의 상수화, bootstrap estimand/cluster 미표기, baseline에 대한 Grade B 오용, runner가 red-team 문서를 미리 생성·hash하는 순환 구조가 있다. 이는 Sol Lock이 허용한 명백한 code/metric/reporting bugfix이므로 **Loop 2가 필요하다**.

판정 구분은 다음과 같다.

| 대상 | 판정 | 이유 |
|---|---|---|
| one-route target access | `APPROVE_WITH_LIMITS` | Delta Lock 2의 정확한 route만 열렸고 target-region 제외를 독립 재현함 |
| prior/latest/ex-post claim boundary | `APPROVE_WITH_LIMITS` | 보고서가 제한을 대체로 정직하게 표시함 |
| T0 baseline retention | `APPROVE` | 모든 candidate가 frozen promotion co-gate를 통과하지 못함 |
| candidate promotion | `VETO` | T4도 pooled/raw 악화, outer 1/7, macro <0.5%; T1–T3은 명백히 악화 |
| cross-panel/Grade A/5%/fine/pseudo-real-time | `VETO` | child-sum parent, same latest workbook family=1, prior exposure |
| negative-control gate | `BLOCKED` | 9/9 PASS가 full co-gate 실행 결과가 아니며 veto가 literal `false` |
| Loop 1 전체 closure | `BLOCKED` | metric/control/report contract bugfix와 독립 재검증 필요 |

이는 route 자체를 영구 폐기하는 `VETO_LEAKAGE_OR_CONSTRUCT`는 아니다. 현재 route는 처음부터 latest-revised same-family ex-post allocation benchmark로 제한 승인됐다. 다만 이 제한 benchmark를 완료된 검증 package로 승인할 수는 없다.

## 2. 검토 범위와 직접 재실행

Phase290 Goal 1,061행, Sol Lock 1, Delta Review 1, Sol Delta Lock 2, schema key closure, candidate/fold/authorization registry, 통합 runner, runner-independent verifier, 4 wrapper, test, 모든 Loop 1 CSV·보고서·execution manifest를 직접 읽었다. Delta Lock 2가 허용한 `T_GRDP_CROSSREGION_EXPOST_LV` 범위에서 quarterly target과 prediction을 독립 재계산했다. Spatial·industry의 차단 target은 열지 않았다.

재실행 결과:

- `.venv/bin/pytest -q tests/test_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`: **26 passed**.
- runner/verifier/wrapper/test `py_compile`: **PASS**.
- integrated Loop 1 runner: **PASS**, parsed value rows 10,472, prediction rows 33,320, metric rows 40.
- runner-independent verifier: **PASS**.
- wrapper 4개: spatial/industry `NOT_ESTIMABLE_SCHEMA`, temporal `EXECUTED_LIMITED_LATEST_REVISED_WITHIN_FAMILY`, transfer `NO_GO_UNTIL_TWO_ELIGIBLE_C0_C1_PHYSICAL_FAMILIES`로 모두 fail-closed PASS.

독립 calculation은 runner helper를 import하지 않고 source CSV와 prediction CSV에서 수행했다.

- target actual과 source actual 최대 차이: `0`.
- annual parent와 target four-quarter sum 최대 차이: `2.91e-11`.
- 기록된 indicator share와 target region을 제외한 16-region same-activity share 최대 차이: `5.00e-13`.
- T0 reconciled annual closure 최대 차이: 약 `1.00e-7`; 출력 반올림에 따른 수준이며 stored annual residual은 `5.82e-11` 이하.
- 각 후보 prediction row: `6,664`; 후보 5개 합계 `33,320`.

Verifier PASS는 hash·row identity·pooled WMAPE·annual closure·protection을 재현한다. 그러나 macro, size bins, bootstrap, control veto와 grade를 독립 재계산하지 않으므로 아래 red-team 반박을 해소하지 않는다.

## 3. Exposure·vintage·parent·indicator construct 공격

### Prior-exposed/latest-revised claim

현재 temporal benchmark, Delta Lock, transfer/joint 보고서는 route를 `LATEST_REVISED_WITHIN_FAMILY_ALLOCATION_BENCHMARK`로 표시하며 pseudo-real-time, independent family, transfer, fine accuracy를 명시적으로 금지한다. 이 부분은 PASS다.

다만 `pohang_phase290_goal_status.md`는 여전히 checkpoint 8% 상태이고 Loop 1 결과를 반영하지 않는다. final handoff도 5행뿐이다. 최종 package가 claim boundary를 보존하려면 status/handoff에 다음을 다시 명시해야 한다.

- target과 indicator 모두 latest-revised current workbook,
- prior-exposed development evidence,
- historical as-of/nowcast/forecast 아님,
- independent confirmation 아님,
- final/fine cube 성능 아님.

### Ex-post child-sum parent

연간 parent `A[r,a,y]`는 독립 annual actual이 아니라 같은 test-year target quarter 4개의 합이다. 이는 authorized allocation-only task에서는 허용되지만 다음을 뜻한다.

- annual closure는 설계상 보장되며 predictive accuracy가 아니다.
- 연간 total forecast error는 측정하지 않는다.
- quarterly target의 총량을 사전에 알고 shape만 평가한다.
- `upper actual parent forecast`, real-time 또는 end-to-end evidence가 아니다.

현재 Delta/temporal report는 이 제한을 대체로 지킨다. Sol decision의 짧은 표만 따로 읽으면 드러나지 않으므로 `parent_mode=EXPOST_SUM_FOUR_TARGET_QUARTERS`를 표에 추가해야 한다.

### Same-family indicator common-mode

Indicator는 target region만 제외했지만 같은 activity·same year·same latest-revised workbook의 다른 16개 region actual 합이다. 독립 계산으로 target exclusion 자체는 PASS했다. 그러나 이는 external high-frequency source가 아니다.

- national/common seasonal shock와 동일 편제·revision shock를 공유한다.
- target-year contemporaneous actual을 사용한다.
- region slice를 늘려도 physical family 수는 1이다.
- target 포함 canary WMAPE가 `0.0207013`으로 T0의 `0.0250485`보다 좋아져, exclusion 실패가 성능을 인위적으로 높인다는 점도 확인된다.

따라서 이 route의 ceiling은 within-family ex-post structural allocation뿐이다. 이를 `cross-region feature`라고 부를 수는 있어도 `external indicator`, zero-retune cross-panel, transfer evidence로 부르면 veto다.

## 4. Nested fold·target exclusion·candidate identity 공격

### Inner/outer leakage

Frozen outer는 2019–2025 forward expanding이며 inner validation은 각 outer보다 앞선 2017…`t-1`이다. T2는 region×activity의 prior-year block만, T4는 모든 region/activity의 prior-year block만 fit한다. T4 alpha와 T2 rho selection에서 outer target year가 inner objective에 들어가는 경로는 발견하지 못했다.

Test-year 다른-region indicator는 contemporaneous actual이지만 Delta Lock 2가 명시적으로 허가한 ex-post inference input이다. 따라서 이것을 숨은 outer-label leakage라고 재분류하지는 않는다. 다만 claim ceiling을 강제해야 한다.

Prediction CSV의 `feature_excludes_target_region=true`만 신뢰하지 않고 source에서 다시 계산했으며 exclusion은 수치적으로 일치했다. 이 항목은 PASS다.

### T2/T3 genuine identity

Delta Review 이후 test에는 design span 밖 residual, rho `-0.9/0/0.9`, Fernández random-walk covariance, rank-deficient design, independent oracle가 추가됐다. T2/T3 raw/reconciled prediction hash도 서로 다르다.

- T2 raw/reconciled: `577895…` / `a5bb14…`.
- T3 raw/reconciled: `4ed565…` / `c9499e…`.
- alias set: `{}`.

따라서 Phase20식 label alias는 재발하지 않았고 T2/T3는 genuine distinct implementations로 인정한다. 다만 두 candidate 모두 성능상 D다.

### T4 selection

T4 alpha는 frozen 8-grid에서 prior-only inner fold로 선택됐다. 선택값은 2019–2021/2024–2025에 `1`, 2022–2023에 `1000`이며 outer result 후 후보/grid 교체 증거는 없다. Alpha 0은 grid에 없고 T0 identity는 synthetic test로만 보존된다. T4는 T0 alias가 아니다.

후보 search budget 자체는 늘어나지 않았다. 그러나 manifest의 `official_model_fit_count=686`은 literal fit call 수가 아니라 `config × inner-origin + final refit` 식의 configuration-evaluation count다. T2는 각 region×activity마다 별도 beta를 다시 fit하므로 실제 linear solve 호출은 훨씬 많다. 이 숫자는 `fit_budget_evaluations`로 이름을 바꾸거나 candidate별 local fit count를 별도 기록해야 한다.

## 5. Metric 단위·raw/reconciled·size-bin 공격

### WMAPE 단위

`0.0250484700687`은 fraction이며 **2.50484700687%**다. `0.025%`가 아니다. Macro `0.026660629679`도 **2.6660629679%**다. 현재 보고서는 숫자만 보여 단위가 불명확하다.

필수 수정:

- `raw_wmape_fraction`, `reconciled_wmape_fraction`, `macro_parent_wmape_fraction`처럼 schema에 단위를 넣는다.
- 사람이 읽는 표에는 fraction과 percent를 함께 쓴다.
- candidate grade의 `pooled_improvement=-0.0047685`는 상대개선 fraction, 즉 `-0.47685%`임을 명시한다.
- `worst_degradation_pp`와 `share_mae_pp`만 percentage point 단위임을 분리한다.

현재 5% 문구를 만들지는 않았고 `0.025`를 `0.025%`로 오독한 직접 문구도 없다. 그러나 baseline이 수치상 5% 아래라는 이유만으로 upper-analog 5%를 주장할 수 없다. 상대개선 candidate, transfer/control, parent-mode gate가 없기 때문이다.

### 독립 WMAPE 재현

| candidate | raw WMAPE | reconciled WMAPE | T0 대비 판정 |
|---|---:|---:|---|
| T0 | 0.0250484701 | 0.0250484701 | baseline |
| T1 | 15.0081798588 | 0.6407406342 | 명백한 악화; reconciliation 의존 |
| T2 | 0.0610682907 | 0.0356505667 | raw·reconciled 모두 악화 |
| T3 | 0.0979704492 | 0.0403494850 | raw·reconciled 모두 악화 |
| T4 | 0.0251679142 | 0.0251679142 | pooled/raw 상대 `-0.47685%` 악화 |

T1–T3는 reconciliation 후 크게 좋아지지만 T0를 이기지 못한다. T4는 raw=reconciled이며 reconciliation-only 환상이 아니라 실제 pooled shape 악화다. 따라서 raw/reconciled gate는 candidate promotion을 올바르게 막았다.

### Frozen size-bin contract 위반

Sol Lock 1은 outer-train positive actual의 `q10/q25/q75`를 각 outer test에 적용하도록 고정했다. 구현은 `_metric_summary()`에서 모든 outer test actual을 한꺼번에 본 뒤 `q10/q33/q67`을 사용한다. 이는 두 겹의 위반이다.

1. threshold가 outer test actual을 사용한다.
2. frozen q25/q75 대신 q33/q67을 사용한다.

또한 `new_ape_gt20_count`는 outer-train q10 초과가 아니라 모든 positive actual을 eligible로 둔다. Grade의 `qualifies` 식은 near/small absolute/share non-worse gate를 계산하지도 않는다.

동결 계약대로 outer별 prior-year q10/q25/q75를 독립 적용한 T0/T4 결과는 다음과 같다.

| bin | T0 WMAPE | T4 WMAPE | T0 abs MAE | T4 abs MAE | 판정 |
|---|---:|---:|---:|---:|---|
| near | 0.0397277 | 0.0395880 | 7.326 | 7.300 | T4 소폭 개선 |
| small | 0.0338389 | 0.0334905 | 13.229 | 13.093 | T4 소폭 개선 |
| medium | 0.0224358 | 0.0224323 | 22.058 | 22.055 | 거의 동일 |
| large | 0.0253939 | 0.0255657 | 166.376 | 167.501 | **T4 악화** |

올바른 eligibility에서 T4의 신규 APE>20% cell은 0이다. 즉 size-bin bug를 고쳐도 T4의 small/near downside gate는 통과할 가능성이 높지만, large value error가 악화되어 pooled WMAPE가 나빠진다. Candidate 미승격 결론은 변하지 않지만 contract 위반이므로 metric rows와 grade를 Loop 2에서 다시 생성해야 한다.

## 6. Bootstrap P=0.9855 역설 공격

T4는 pooled WMAPE가 나쁘고 outer pooled WMAPE 승리가 1/7인데 `bootstrap P(candidate better)=0.9855`다. 이는 부호 반전 bug가 아니라 **서로 다른 estimand**를 같은 이름으로 보고한 결과다.

Runner는 1,666개 region×activity×year parent block 각각의 WMAPE 차이 `T0-T4`를 동일가중 resample한다. 따라서 bootstrap mean은 macro parent-block improvement와 동일하다.

- parent-block mean gain: `+0.000116641891`.
- macro relative improvement: `+0.437506%`; frozen `+0.5%` threshold 미달.
- exact runner-order bootstrap 95% interval: `[0.00000686, 0.00022451]`.
- `P(macro block mean gain>0)=0.9855`.
- pooled relative improvement: `-0.476852%`.
- outer-year pooled WMAPE gains: `[+0.0001790, -0.00000063, -0.00045133, -0.00011393, -0.00008940, -0.00017242, -0.00016580]`.
- outer-year wins: `1/7`; year-level paired bootstrap heuristic `P>0`는 약 `0.0385`.

즉 작은 parent blocks 다수에서 평균적으로 조금 좋아지고, value-weight가 큰 blocks/years에서 손해를 보아 pooled가 악화한다. 더구나 같은 activity-year의 region predictions는 서로의 actual로 indicator를 구성하므로 1,666 blocks가 독립이 아니다. Same workbook family도 하나뿐이다.

필수 수정:

- column을 `bootstrap_p_macro_parent_block_mean_gain`으로 명명한다.
- top cluster를 outer year로 하는 paired result와 parent-block result를 둘 다 보고한다.
- region/activity/year dependence를 사전고정 hierarchical 또는 multiway cluster로 처리한다.
- physical family=1이므로 어떤 bootstrap P도 transfer/independent confirmation으로 해석하지 않는다.
- pooled/macro/outer majority co-gate 중 하나라도 실패하면 bootstrap P만으로 긍정 문구를 만들지 않는다.

현재 grade logic은 다른 gate 때문에 T4를 승격하지 않았으므로 bootstrap 역설이 false promotion을 만들지는 않았다. 그러나 `P(candidate better)`라는 일반 명칭은 오해를 유발하므로 수정 전 승인할 수 없다.

## 7. Negative-control 의미성 공격

CSV의 9개 control은 smoke diagnostics로는 일부 유용하다.

- baseline reconstruction은 T0 hash/metric을 정확히 재현한다.
- target shuffle, quarter permutation, deterministic noise, equal-quarter feature removal은 T0보다 나쁘다.
- target-included canary가 T0보다 좋아져 exclusion guard의 필요성을 보여준다.
- alias set은 비어 있고 raw/reconciled metric은 별도 저장됐다.

그러나 `9/9 PASS`와 `control_gate=true`는 frozen falsification contract를 충족하지 않는다.

1. `control_specs`의 veto가 9개 모두 literal `False`이며 결과에서 계산되지 않는다.
2. shuffle/permutation/noise가 full promotion co-gate를 통과하는지 outer/macro/downside/bootstrap으로 평가하지 않는다.
3. `t_plus_1_rejection`은 future access를 실제 시도해 실패시킨 것이 아니라 `future_access_rejected` 상수 hash를 기록한다.
4. `noise_feature`는 candidate training/inner selection에 noise feature를 넣는 대신 T0 prediction에 noise를 사후 곱한다.
5. `feature_removal`은 각 candidate를 feature 제거 후 재fit하지 않고 equal-quarter baseline 한 개를 점수화한다.
6. `reconciliation_ablation`은 T2 raw WMAPE 하나를 대표로 기록하며 candidate별 ablation gate가 아니다.
7. Control rows는 nested engine의 같은 candidate budget/outer folds로 생성되지 않는다.

따라서 status는 `PASS`가 아니라 `SMOKE_DIAGNOSTIC_EXPECTED_DIRECTION`과 `NOT_FULL_GATE_EVALUATED`로 나눠야 한다. Full negative-control suite가 구현될 때까지 `control_gate`는 PASS가 아닌 `UNRESOLVED`다. 이 결함 하나만으로도 Loop 1 closure는 BLOCKED다.

## 8. Candidate promotion·baseline Grade B·decision 공격

Candidate promotion은 전부 veto한다.

- T1–T3: pooled, macro, raw, outer, worst degradation에서 명백한 실패.
- T4: pooled 상대개선 `-0.47685%`, macro 상대개선 `+0.43751%`로 0.5% 미달, outer 1/7, raw 악화. Worst degradation `0.9038%p`와 new>20=0, parent-block bootstrap만 통과한다.
- Physical family는 1개라 Grade A/transfer는 구조적으로 불가능하다.

`T4 = Grade C / RESEARCH_REFERENCE_ONLY`는 허용 가능하지만, next-actual priority 후보로 승격해서는 안 된다. Frozen first priority는 계속 T0 baseline이다.

T0에 `Grade B`를 부여한 것은 수정해야 한다. Goal의 Grade B는 “한 축의 복수 outer block PASS, transfer 제한인 candidate” 등급이다. Baseline은 자기 자신 대비 outer win 0/7, relative improvement 0이며 promotion candidate가 아니다. `RETAIN_BASELINE` 결정은 맞지만 grade는 다음 중 하나여야 한다.

- `BASELINE_REFERENCE`, 또는
- `N/A_NOT_A_CHALLENGER_GRADE`.

Delta Lock의 `GRADE_B_WITHIN_FAMILY_MAX`는 claim ceiling이지 baseline에 Grade B를 자동 부여하는 규칙이 아니다. Sol decision 표와 final handoff에서 이를 정정해야 한다.

최종 성능 결론은 다음처럼 표현해야 한다.

> Latest-revised, same-workbook, ex-post quarterly allocation benchmark에서 T0 proportional cross-region share baseline이 모든 frozen challenger보다 낮은 pooled WMAPE를 보였다. 개발 candidate는 승격하지 않고 T0를 유지한다.

`retrospective transfer candidate identified`, `5% achieved`, `accuracy improved`는 금지한다.

## 9. Required outputs·manifest·protection 공격

Goal이 요구한 report/CSV 경로는 모두 존재한다. Spatial·industry prediction, transfer, joint는 header-only 0-row receipt이고 temporal만 33,320 rows다. Protected26, P0, P1, staged11은 runner/verifier에서 불변으로 확인됐다.

그러나 package completeness에는 다음 결함이 있다.

- `pohang_phase290_goal_status.md`가 8%/Checkpoint 0에서 멈춰 Loop 1 상태와 모순된다.
- `pohang_phase290_final_handoff.md`는 5행으로 exposure, parent, indicator, metric 단위, blocked axes, red-team blocker를 충분히 전달하지 않는다.
- `reproducibility_git_audit_290.md`는 한 문단 hash 목록이며 실행 명령·독립 재계산·Git scope·known limitations가 없다.
- 기존 `red_team_review_290.md` draft는 8행 조건부 승인으로, 본 Goal의 공격 항목을 검토하지 않았다.

더 근본적으로 runner가 red-team과 reproducibility report의 내용을 미리 생성하고 그 hash를 execution manifest에 넣는다. Independent J가 red-team 문서를 고치면 manifest hash가 stale해지고 verifier가 실패하며, runner를 다시 돌리면 red-team 문서가 draft로 덮인다. 이는 독립 review를 runner output으로 취급한 순환 구조다.

필수 구조 수정:

1. runner가 `red_team_review_290.md`와 최종 reproducibility audit를 생성하지 않게 한다.
2. runner manifest는 pre-red-team numeric artifacts까지만 hash-lock한다.
3. J/K가 독립 문서를 작성한 뒤 post-review finalization manifest 또는 별도 signed receipt가 그 hash를 추가한다.
4. 최종 verifier는 numeric manifest와 post-review receipt를 모두 확인하되 review 내용을 runner가 재생성하지 않는다.

본 red-team 교정으로 기존 execution manifest의 red-team output hash는 의도적으로 stale해진다. 다른 code/data를 수정하지 말라는 역할 경계 때문에 이 보고서에서 manifest를 고치지 않는다. Final closure 전에 implementation/repro owner가 위 비순환 구조로 재봉인해야 한다.

## 10. Loop 2 허용 범위와 중단 기준

현재 `loop2_required=false`는 철회해야 한다. 발견 사항은 Sol Lock이 명시적으로 허용한 code/metric/reporting bugfix이며 outcome-driven 후보 확장이 아니다.

Loop 2에서 허용하는 수정:

1. q10/q25/q75 outer-train size bins와 eligible APE를 frozen 정의대로 재계산.
2. near/small absolute/share non-worse를 grade co-gate에 실제 포함.
3. bootstrap unit·estimand column을 분리하고 outer-year/hierarchical sensitivity 추가.
4. negative controls를 동일 nested outer/inner engine에서 실행하고 veto를 결과로 계산.
5. WMAPE fraction/percent, relative-improvement fraction, percentage-point 단위 명시.
6. T0 grade를 baseline reference로 정정.
7. fit-count 명칭/실제 local fits receipt 정정.
8. runner-generated red-team/repro circularity 제거와 post-review manifest 재봉인.
9. stale goal status, Sol decision, reproducibility audit, final handoff 갱신.

Loop 2에서 금지하는 수정:

- 후보 T0–T4 추가·교체,
- T4 alpha 또는 T2 rho grid 확장,
- outer/inner fold·support·threshold 완화,
- T4가 이기는 year/block만 사후 선택,
- 새 source 또는 independent-family처럼 보이는 slice 추가,
- T4 macro/bootstrap 결과를 근거로 promotion 기준 완화,
- spatial/industry/transfer/joint numeric unlock.

Loop 2 재실행 후에도 다음 중 하나면 즉시 중단하고 baseline retained로 종료한다.

- T4 pooled/raw 상대개선 <1%,
- macro 상대개선 <0.5%,
- outer strict majority 실패,
- full negative-control gate unresolved/fail,
- 같은 physical family를 transfer evidence로 사용,
- review/manifest 독립성 미해결.

현재 저장된 predictions만으로도 T4는 첫 세 promotion 조건을 이미 실패한다. 따라서 Loop 2 목적은 후보를 구제하는 것이 아니라 **계약대로 metric/control/report를 교정하고 T0 baseline retention을 재봉인하는 것**이다.

## 11. Red-team 결론

Phase290이 실제로 개선한 것은 clean confirmation이나 fine accuracy가 아니다. Prior-exposed/latest-revised upper actual을 거짓 확증 없이 제한적 개발 benchmark로 실행하고, spatial/industry는 schema gate에서 멈추며, temporal challenger가 baseline을 이기지 못했다는 사실을 확인한 것이다.

현재 지지되는 결론:

- `partial_axis_completion` 또는 `retrospective_baseline_retained`.
- Temporal T0 baseline 유지.
- Spatial/industry/transfer/joint 미평가·차단 유지.
- Final cube/P0/P1 불변.
- New development candidate 없음.

현재 지지되지 않는 결론:

- Grade B candidate 확보,
- retrospective transfer candidate,
- independent-family evidence,
- pseudo-real-time 성과,
- upper/fine/official 5%,
- 세부 지역·산업·월 accuracy 개선,
- shadow/final cube 변경,
- Loop 2 불필요.

따라서 최종 verdict는 **`BLOCKED_PENDING_LOCKED_LOOP2_METRIC_CONTROL_AND_REVIEW_FINALIZATION`**이다.

## 12. Post-Loop2 append-only red-team delta — 최종 단일 판정

### 12.1 판정의 지위와 재검증 범위

이 절은 위 1–11절의 Loop 1 공격 기록을 보존한 채 추가한 append-only delta다. 위의
`BLOCKED_PENDING_LOCKED_LOOP2_METRIC_CONTROL_AND_REVIEW_FINALIZATION`은 Loop 2 실행 전의
중간 판정이며, **이 절 마지막의 verdict가 Phase290 red-team의 유일한 최종 판정으로 이를
대체한다.** 후보·grid·fold·threshold를 결과에 맞춰 바꾸는 재탐색은 하지 않았다.

다음을 현재 tree에서 다시 실행하고 독립 계산했다.

- `python -m py_compile`로 runner, verifier, 4 wrappers, test 모듈 7개를 검사: PASS.
- Phase290 전용 pytest: **28 passed**.
- 공식 runner 재실행: PASS. 실행 전후 이 red-team 보고서 SHA-256은 모두
  `11e7ccae7bae5367a12625681d145f0f71d3862c574e5567235ba8602aa41e61`로 같았다. 즉 runner가
  독립 review를 덮어쓰지 않았다.
- 독립 verifier: `Phase290 Sol Delta Lock 2 Loop2 independent verification: PASS`.
- spatial/industry/temporal/transfer wrappers: 각각
  `NOT_ESTIMABLE_SCHEMA`, `NOT_ESTIMABLE_SCHEMA`,
  `EXECUTED_LIMITED_LATEST_REVISED_WITHIN_FAMILY`,
  `NO_GO_UNTIL_TWO_ELIGIBLE_C0_C1_PHYSICAL_FAMILIES` 상태로 PASS.
- 최종 `git diff --check` 및 staged patch check: PASS. stage/commit/push는 수행하지 않았다.

### 12.2 동결·scope·role separation

Loop 2 후 candidate registry SHA-256은
`08ca4db0b1fd5d5f9423f41fbf016bd07cc7e0dc029bab053fcedf3cd5735fba`, fold registry는
`e94ae74dc2d6d1c822a58e4f05841abb68c41b419ff56f24e7019738c156fd52`로 Lock receipt와
일치한다. Preregistration semantic hash도
`597b36dd79cf66318e85b2bbdb7089f8924d489fb5b9f394a85c0d4ccbeb80a8`로 유지됐다.
Manifest의 `candidate_grid_fold_changed=false`이며 후보는 T0–T4, outer는 2019–2025 일곱
블록 그대로다. 따라서 이번 변경은 사전 허용된 metric/control/reporting 구현 오류 교정 범위다.

Runner manifest는 red-team, reproducibility audit, Sol decision, final handoff 네 외부 post-review
artifact를 생성하거나 hash하지 않는다고 명시하고, 실제 `output_hashes`에도 네 경로가 없다.
Runner 재실행 전후 본 보고서 hash가 같아 이 역할 분리는 동작한다. 다만 역할 분리 때문에
`pohang_phase290_sol_decision.md`의 T0 `Grade B`와 “Loop2는 bug가 발견될 때만 가능”이라는
Loop 1 문장은 자동 갱신되지 않았다. Numeric package의 판정을 뒤집는 결함은 아니지만,
post-review finalizer는 commit 전에 이를 `BASELINE / RETAIN_BASELINE`과 “허용된 Loop 2 완료”로
수동 정정해야 한다. 독립 report를 다시 runner 소유로 돌리는 방식의 수정은 금지한다.

### 12.3 outer-train bin·APE·near/small gate

각 outer year의 q10/q25/q75는 그 year보다 앞선 outer-train positive actual만으로 적합된다.
2019 threshold를 원자료에서 독립 재계산한 test와 모든 prediction row의 threshold/bin identity가
통과했다. `ape_eligible`도 모든 33,320 prediction row에서 정확히
`actual > outer_train_q10`과 일치했다.

T0와 T4의 수정된 pooled cell audit는 다음과 같다.

| candidate | bin | n | WMAPE | absolute MAE | share MAE(pp) |
|---|---:|---:|---:|---:|---:|
| T0 | near-zero | 590 | 0.0397276946072 | 7.32563221690 | 0.935009046768 |
| T4 | near-zero | 590 | 0.0395879591473 | 7.29986554212 | 0.932111734712 |
| T0 | small | 912 | 0.0338389173663 | 13.2294843661 | 0.852350577578 |
| T4 | small | 912 | 0.0334904654989 | 13.0932554648 | 0.840646718799 |

따라서 T4의 `near_small_absolute_nonworse=true`와 `near_small_share_nonworse=true`는 재현된다.
수정된 eligible support에서 T4의 `new_ape_gt20_count=0`도 재현된다. 이 두 co-gate는 이제
grade 계산식에 실제 포함된다. 그러나 이것은 작은 cell에서의 국소 비악화일 뿐 pooled·연도별
promotion 조건을 대체하지 않는다.

### 12.4 두 bootstrap 결과와 겉보기 역설

T4의 일곱 outer-year pooled WMAPE absolute gain(`T0 - T4`, 양수일 때 T4 우세)은 다음과
같았다.

`[+0.000178999783566, -0.000000630061664, -0.000451328255780,
-0.000113925829701, -0.0000893959430444, -0.000172419111601,
-0.000165799941601]`

즉 T4는 **1/7 outer year에서만 승리**했다. seed 290, 10,000회로 일곱 year를 paired
resample한 primary 분포는 mean `-0.000116357051404`, 95% interval
`[-0.000250697942858, +0.0000130888150315]`,
`P(candidate better)=0.0409`로 산출물과 정확히 일치했다. 여기서 `P`는 고전적 귀무가설
p-value가 아니라 bootstrap draw 중 gain이 양수인 비율이다.

반면 seed 291, 5,000회의 1,666 parent-block macro resample은 mean
`+0.000116641891099`, interval
`[+0.000000393550064, +0.000230930645040]`,
`P(candidate better)=0.9754`다. 이는 오류나 부호 반전이 아니다. Primary는 **outer year를
동일 가중한 pooled WMAPE gain**이고 secondary는 **region×activity×year parent block의 macro
gain**이라 estimand와 재표본화 단위가 다르다. 작은 parent block의 다수 미세 개선은 macro
확률을 높일 수 있지만, 큰 값의 가중과 year robustness를 반영한 primary에서는 T4가 열위다.
사전등록 promotion은 primary/outer-majority/pooled gate를 요구하므로 secondary `0.9754`로
primary `0.0409`를 덮어쓰거나 candidate를 승격하는 해석은 veto한다.

### 12.5 control 실행·기계적 veto·등급

Negative-control CSV는 9/9가 `executed=true`, `candidate_eligible=false`이고 각 행에
`expected_relation`, `observed_relation`, `mechanical_veto_rule`, evidence hash가 있다. 다음을
코드와 산출물에서 확인했다.

- baseline reconstruction은 T0와 exact equality를 검사한다.
- target shuffle, quarter permutation, noise injection, feature removal은 전체 common-fold에서
  실제 점수를 계산하며 모두 baseline보다 악화됐다.
- t+1 rejection은 모든 outer train row가 test year보다 과거인지 실제 access assertion으로
  검사한다.
- target-region inclusion canary는 production prediction hash와 달랐다.
- T2 raw/reconciled ablation과 duplicate prediction alias collapse가 실제 hash/metric으로
  검사됐다.

모든 기계적 veto는 false여서 `control_gate=true`다. 다만 이 통과는 “모델 성능 우수”의
증거가 아니라 명백한 leakage/identity/negative-control 실패가 없다는 필요조건일 뿐이다.

T0는 challenger grade 체계 밖의 **`BASELINE / RETAIN_BASELINE`**으로 정정됐다. T4는 near/small
gate와 `new_ape_gt20_count=0`은 통과하지만 pooled relative improvement
`-0.0047685180846`, macro improvement `+0.00437506137458`(<0.5%), outer wins `1/7`, primary
bootstrap `0.0409`, `raw_nonworse=false`이므로 promotion gate를 다중 실패한다. 따라서
`Grade C / RESEARCH_REFERENCE_ONLY`이며 새 개발 candidate가 아니다.

### 12.6 최종 승인 범위·유지되는 veto

승인하는 것은 다음 두 문장뿐이다.

1. Prior-exposed latest-revised 동일 workbook 안에서, known annual child-sum parent와 다른 지역의
   동 family quarterly composition을 사용한 **ex-post within-family allocation benchmark가
   재현 가능하게 실행됐다.**
2. Frozen common-fold 비교에서 모든 challenger가 promotion gate를 통과하지 못했으므로
   **T0 proportional baseline을 유지한다(`RETAIN_BASELINE`).**

다음 주장은 계속 veto한다.

- 세부 지역·업종·월/분기 fine accuracy 개선 또는 operational nowcast 성능,
- independent-family confirmation이나 cross-panel transfer,
- pseudo-real-time/first-release 성능,
- official upper·fine·overall 5% 목표 달성,
- T4 또는 다른 challenger의 promotion,
- spatial/industry/transfer/joint numeric PASS,
- final cube, shadow, P0/P1 산출물 변경.

Physical family는 여전히 1개이고 spatial/industry는 schema-blocked, transfer는 C0/C1 두 독립
family가 없어 NO-GO다. Ex-post child-sum parent와 latest-revised exposure도 그대로이므로 이
승인은 예측 정확도 개선 승인이 아니다.

### 12.7 최종 단일 verdict

Loop 2는 위 1–11절에서 요구한 outer-train bin/APE, near/small co-gate, primary outer-year
bootstrap, mechanical controls, baseline grade, fit-count 명칭, review role separation을 후보·grid·
fold 변경 없이 교정했다. T4의 상충하는 primary/secondary 결과도 서로 다른 estimand로 명시되어
baseline retention 결정과 일치한다.

따라서 Phase290 red-team의 최종 단일 verdict는 **`APPROVE_WITH_LIMITS`**다. 승인 한계는
**`LATEST_REVISED_WITHIN_FAMILY_EXPOST_ALLOCATION_BENCHMARK + RETAIN_BASELINE`**으로 고정한다.
이는 accuracy PASS나 5% 달성이 아니며, fine/transfer/pseudo-real-time/candidate-promotion은 계속
veto다. Commit 전 post-review finalizer가 외부 Sol decision의 stale T0 Grade B 문구를
`BASELINE`으로 고치는 것은 필수 문서 일관성 gate다.
