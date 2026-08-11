# 포항 Phase290 회고적 다해상도 연산자 벤치마크 — 최종 상태

- goal_id: `pohang_phase290_retrospective_multiresolution_operator_benchmark`
- phase_number: `290`
- branch: `codex/pohang-phase290-retrospective-operator-benchmark`
- baseline_head: `a5bd70f940b7585db24d31979ff721ddf674d1f0`
- current_checkpoint: `Sol final adjudication complete`
- progress_pct: `100%`
- terminal_state: `retrospective_baseline_retained`
- execution_qualifier: `partial_axis_completion`
- red_team_verdict: `APPROVE_WITH_LIMITS`
- evidence_ceiling: `LATEST_REVISED_WITHIN_FAMILY_EXPOST_ALLOCATION_BENCHMARK`
- candidate_promotion: `NONE`
- final_cube_modified: `false`

## 최종 축별 상태

| axis | baseline | best candidate | pooled metric | macro metric | outer wins | panel wins | worst degradation | bootstrap P | grade | decision |
|---|---|---|---|---|---|---|---|---|---|---|
| spatial | Phase278-compatible baseline — 미실행 | NONE | NA | NA | NA | NA | NA | NA | U | `NOT_ESTIMABLE_SCHEMA` |
| industry | I0/Phase44·45 또는 lagged-share baseline — 미실행 | NONE | NA | NA | NA | NA | NA | NA | U | `NOT_ESTIMABLE_SCHEMA` |
| temporal | T0 proportional Denton | T4 Denton+Ridge residual — research reference | T0 `0.0250484700687`; T4 `0.0251679141512` | T0 `0.026660629679`; T4 `0.0265439877878` | T4 `1/7` | transfer `0`; physical family `1` | T4 `0.903783418812%p` | primary `0.0409`; secondary `0.9754` | T0 `BASELINE / NOT_APPLICABLE`; T4 `C` | `RETAIN_BASELINE` |

Stale `T0 Grade B`는 최종 evidence contract와 맞지 않아 `BASELINE / NOT_APPLICABLE`로
정정했다. T4는 가장 가까운 challenger지만 pooled/raw, outer majority, primary bootstrap과
promotion gate를 통과하지 못해 `Grade C / RESEARCH_REFERENCE_ONLY`다.

## Route와 범위

- 유일한 numeric route: `T_GRDP_CROSSREGION_EXPOST_LV`
- temporal panel: 17 regions × 14 activities × 11 years; common forward outer 7개
- parent: target의 네 분기 합으로 만든 annual ex-post allocation parent
- indicator: target region을 제외한 같은 physical family의 contemporaneous cross-region activity
- vintage: single latest-revised workbook; first-release/historical-as-of/pseudo-real-time 없음
- spatial: chain-volume/additivity, 237 dash와 target-independent feature가 미해결
- industry: explicit C/T06 parent 부재와 `X` suppression 때문에 차단
- transfer: independent physical family count가 1이라 차단
- joint: upstream spatial/industry 차단과 신규 lock 부재로 차단

따라서 latest와 pseudo-real-time 결과 비교, independent-family transfer, full/5%/fine accuracy,
clean confirmation 또는 production readiness를 주장하지 않는다.

## Temporal 최종 증거

- T0 pooled/raw/reconciled WMAPE: `0.0250484700687`
- T4 pooled/raw/reconciled WMAPE: `0.0251679141512`; pooled improvement `-0.4768518%`
- T0 macro WMAPE: `0.026660629679`
- T4 macro WMAPE: `0.0265439877878`; macro improvement `+0.4375061%`, frozen 0.5% gate 미달
- outer wins: `1/7`
- primary outer-year paired bootstrap: mean gain `-0.000116357051408`,
  95% CI `[-0.00025069794285, 0.0000130888150114]`, P(better) `0.0409`
- secondary parent-block macro bootstrap: mean gain `+0.00011664189113`,
  95% CI `[0.000000393550151503, 0.000230930645021]`, P(better) `0.9754`
- worst degradation: `0.903783418812%p`; new eligible APE>20% cells: `0`
- controls: `9/9 PASS`, veto `0`; metric전 alias `{}`

Secondary bootstrap은 작은 parent block의 다수 미세 개선을 보여 주는 보조 진단이다. 규모가
반영된 pooled 결과와 outer-year robustness를 나타내는 primary bootstrap을 대체하지 않는다.

## Large/small 및 reconciliation

| bin | T0 WMAPE | T4 WMAPE | T0 absolute MAE | T4 absolute MAE | 상태 |
|---|---:|---:|---:|---:|---|
| near-zero | `0.0397276946072` | `0.0395879591473` | `7.32563221690` | `7.29986554212` | T4 소폭 개선 |
| small | `0.0338389173663` | `0.0334904654989` | `13.2294843661` | `13.0932554648` | T4 소폭 개선 |
| large | `0.0253939191066` | `0.0255657283002` | `166.37564624` | `167.501304139` | T4 악화 |

T0와 T4는 raw=reconciled다. T1–T3은 reconciliation 뒤에도 T0보다 나쁘고 raw gate도
실패했다. Annual residual 최대 `5.82076609135e-11`은 accounting closure이지 accuracy PASS가
아니다.

## Checkpoint 종료표

| checkpoint | 누적 진척률 | 최종 상태 |
|---|---:|---|
| 저장소·기준선·보호상태 재현 | 8% | 완료 |
| upper panel inventory·exposure 재분류 | 18% | 완료 |
| Agent Round 0·cross-review | 28% | 완료 |
| schema·suppression·boundary route gate | 38% | 완료 — S/I fail-closed |
| 후보·fold·metric hash-lock | 46% | 완료 |
| 기준선 공통 engine 재현 | 56% | temporal 완료; S/I 미평가 |
| 축별 nested benchmark | 72% | authorized temporal route 완료 |
| cross-panel transfer·robustness | 84% | robustness 완료; transfer 차단 |
| optional pairwise joint | 89% | upstream 차단으로 미실행 |
| red-team·회계·재현성 | 96% | `APPROVE_WITH_LIMITS` |
| Sol 최종판정·handoff | 100% | `retrospective_baseline_retained` |

## Loop 2 stop

Loop 2는 size bins/APE, near-small gate, primary/secondary bootstrap 명칭, mechanical controls,
baseline grade, fit-count 및 review-role separation만 교정했다. Candidate T0–T4, grid, feature,
outer 2019–2025, fold와 promotion threshold는 바뀌지 않았다. 두 번의 허용 loop를 소진했고
T4가 핵심 gate를 실패했으므로 Phase290 내 추가 tuning·후보·threshold·panel 확장을 중단한다.

## 재현성과 보호 영수증

- Phase290 dedicated tests: `28 passed`
- independent verifier: `PASS`
- runner: `PASS`; parsed target rows `10,472`; predictions `33,320`; metric rows `40`
- official fit attempts: `95,249`; legacy16 runs: `0`
- candidate registry SHA-256:
  `08ca4db0b1fd5d5f9423f41fbf016bd07cc7e0dc029bab053fcedf3cd5735fba`
- fold registry SHA-256:
  `e94ae74dc2d6d1c822a58e4f05841abb68c41b419ff56f24e7019738c156fd52`
- preregistration semantic SHA-256:
  `597b36dd79cf66318e85b2bbdb7089f8924d489fb5b9f394a85c0d4ccbeb80a8`
- protected map SHA-256:
  `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7`
- final cube P0 SHA-256:
  `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63`
- Phase279 P1 SHA-256:
  `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3`
- final cube, Phase279, shadow cube, 5% claim, performance claim: 모두 `false`/변경 없음

## 다음 actual

T0 proportional Denton을 권위 baseline으로 먼저 재현한다. 비교가 허용되면 frozen T4를 첫
`RESEARCH_REFERENCE_ONLY` challenger로 zero-retuning 비교한다. 이는 T4 promotion이 아니다.
다음 actual은 independent physical family와 first-release/historical-as-of provenance를 우선하며,
새 actual을 보기 전에 candidate/grid/feature/fold/threshold를 바꾸지 않는다.

## 종료 판정

`RETAIN_BASELINE / NO_CANDIDATE_PROMOTION / FINAL_CUBE_UNCHANGED`

Spatial·industry가 미평가된 점은 `partial_axis_completion`으로 명시한다. 그러나 유일하게 허가된
temporal route를 frozen contract로 완료하고 후보가 promotion gate를 통과하지 못했으므로 최종
terminal state는 **`retrospective_baseline_retained`**를 권고한다.
