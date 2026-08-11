# 포항 Phase290 final handoff — post-Loop 2

## Handoff 결론

- terminal state: `retrospective_baseline_retained`
- execution qualifier: `partial_axis_completion`
- red-team: `APPROVE_WITH_LIMITS`
- authorized numeric route: `T_GRDP_CROSSREGION_EXPOST_LV`
- temporal decision: `T0 BASELINE / RETAIN_BASELINE`
- best challenger: `T4 Grade C / RESEARCH_REFERENCE_ONLY`
- candidate promotion: `NONE`
- spatial/industry: `NOT_ESTIMABLE_SCHEMA`
- transfer: `BLOCKED_INDEPENDENT_FAMILY_COUNT`
- joint: `BLOCKED_UPSTREAM_AND_NEW_LOCK`
- final cube modified: `false`

Phase290에서 허가된 latest-revised within-family ex-post temporal allocation benchmark는 재현
가능하게 완료됐다. T4는 작은 block에서 제한된 개선이 있었지만 pooled/raw·outer majority·primary
bootstrap을 실패했다. 따라서 T0 baseline을 유지한다. Stale `T0 Grade B`는
`BASELINE / NOT_APPLICABLE`로 정정한다.

## Goal 31 — 13개 질문에 대한 최종 답변

### 1. Phase289에서 막힌 이유 중 무엇을 development-only 정책으로 해결했는가?

Prior exposure와 single latest revision 때문에 clean confirmation이 불가능했던 자료를
`retrospective development only`로 사용할 수 있게 했다. 이 정책은 증거등급을 낮춰 한 temporal
route의 구조 비교를 허용했을 뿐 missing fine actual, independent family, historical vintage,
suppression·parent 문제를 해결하지 않았다.

### 2. 어떤 upper actual panel을 어떤 exposure·vintage 등급으로 사용했는가?

수치 실행은 시도 분기 실질 GRDP 한 workbook만 사용했다. 등급은
`AGGREGATE_METRIC_EXPOSED / LATEST_REVISED / SAME_PHYSICAL_FAMILY_ONE`이다. Annual parent는 네
분기 target 합의 ex-post allocation parent이고 indicator는 target region을 제외한 같은 source의
cross-region activity composition이다. GRVA와 MMS는 schema key만 감사했고 target numeric은
열지 않았다.

### 3. 공간·산업·시간 각 축의 기준선이 공통 engine에서 재현됐는가?

- Spatial: 아니오. chain-volume/additivity, 237 dash와 target-independent LOPO feature가 미해결.
- Industry: 아니오. explicit C/T06 parent 부재와 X suppression으로 차단.
- Temporal: 예. T0 proportional Denton이 7개 common forward outer에서 재현됐다.

따라서 baseline parity 완료는 temporal 한 축에만 해당한다.

### 4. 어떤 후보가 nested outer block에서 기준선을 개선했는가?

승격 가능한 후보는 없었다. T1–T3은 T0보다 명백히 악화됐다. T4는 2019 한 outer에서만 이겨
`1/7`; pooled WMAPE는 T0 `0.0250484700687`보다 나쁜 `0.0251679141512`였다. Macro는
`0.4375061%` 개선했으나 frozen `0.5%` gate에 못 미쳤다.

### 5. 개선이 다른 panel family로 전이됐는가?

아니오. Eligible physical family는 1개뿐이고 cross-panel transfer 행은 0이다. 같은 workbook의
17 regions/14 activities를 독립 family로 세지 않았다.

### 6. 대규모 셀과 small-cell 결과는 어떻게 다른가?

T4는 near-zero와 small에서 WMAPE/absolute MAE/share MAE를 소폭 개선했고 new eligible
APE>20% cell은 0이었다. 그러나 large WMAPE는 T0 `0.0253939191066`에서 T4
`0.0255657283002`, large absolute MAE는 `166.37564624`에서 `167.501304139`로 악화됐다.
큰 값의 열위가 pooled 결과를 악화시켰다.

### 7. Reconciliation 전에도 후보가 개선됐는가?

아니오. T4 raw와 reconciled WMAPE는 모두 `0.0251679141512`로 T0보다 나쁘다. T1–T3은
reconciliation 후 개선됐지만 여전히 T0보다 나쁘고 raw non-worse gate를 통과하지 못했다.
Annual closure는 accuracy로 세지 않았다.

### 8. Latest-vintage와 pseudo-real-time subset 결과가 다른가?

비교 불가다. Latest-vintage route만 실행했고 pseudo-real-time/first-release matching level
route는 없었다. 따라서 observed 결과는 오직 latest-revised within-family ex-post allocation
benchmark다.

### 9. Negative control이 모두 정상적으로 실패했는가?

예. 9/9 control이 기대 관계 또는 rejection path를 통과했고 veto는 0이었다. Shuffle,
permutation, noise, feature removal은 baseline보다 악화됐으며 t+1 access는 거부됐다. Target-region
inclusion canary는 production hash와 달랐고 baseline reconstruction은 exact equality였다.

### 10. Prior exposure 때문에 허용하지 않는 주장은 무엇인가?

Independent confirmation, clean holdout, real-time/pseudo-real-time/first-release performance,
fine 읍면동×소분류×월 accuracy, official/upper/fine 5%, independent-family transfer, production
readiness, shadow/final cube 교체를 허용하지 않는다.

### 11. 개발용 후보를 동결할 근거가 있는가?

Promotion candidate를 동결할 근거는 없다. T4는 challenger 가운데 가장 가깝지만 Grade C
research reference일 뿐이다. Candidate/grid/fold를 보존해 다음 actual에서 zero-retuning 비교할
수는 있으나 Phase290 성과로 승격하지 않는다.

### 12. 기존 final cube를 유지해야 하는가?

예. Fine actual도, 다축 transfer candidate도, joint PASS도 없다. Final cube P0, Phase279 P1,
Phase44/45·Phase278 baseline을 그대로 유지한다. Manifest는 `final_cube_modified=false`,
`phase279_modified=false`, `shadow_cube_created=false`다.

### 13. 다음 actual이 생기면 어떤 frozen 후보를 가장 먼저 검증해야 하는가?

T0 proportional Denton을 baseline으로 먼저 재현한다. Challenger 비교가 허용되면 frozen T4를
첫 research-reference challenger로 T0에 zero-retuning 비교한다. 이 순서는 “T4 우선 승격”이
아니며 T0가 권위 baseline이다. 다음 actual은 independent physical family와 first-release/
historical-as-of provenance를 우선한다.

## T4와 bootstrap 해석

- Primary outer-year paired bootstrap: P(better) `0.0409`, mean gain 음수. Year robustness 실패.
- Secondary 1,666 parent-block macro bootstrap: P(better) `0.9754`, mean gain 양수.
- Secondary는 작은 parent block의 다수 미세 개선을 반영하며 primary를 대체하지 않는다.
- T4 grade는 `C`, decision은 `RESEARCH_REFERENCE_ONLY`; promotion은 veto다.

## Loop 2 closure

Loop 2는 red-team이 지적한 size-bin/APE, near-small gate, primary/secondary bootstrap 명칭,
mechanical controls, baseline grade, fit-count와 review role separation을 고쳤다. Candidate registry,
fold registry, T4 alpha, T2 rho, outer years, feature, threshold는 결과에 맞춰 바뀌지 않았다.

Red-team 최종 verdict `APPROVE_WITH_LIMITS`를 수용한다. 두 번의 loop를 소진했으며 추가 구제
튜닝은 중단한다.

## 재현·보호 영수증

- Phase290 dedicated tests: `28 passed`
- independent verifier: PASS
- runner: PASS; prediction rows `33,320`; metric rows `40`
- numeric axes: temporal 1; spatial/industry 0
- controls: `9/9 PASS`
- candidate/fold hashes: Lock과 동일
- preregistration semantic SHA:
  `597b36dd79cf66318e85b2bbdb7089f8924d489fb5b9f394a85c0d4ccbeb80a8`
- protected map:
  `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7`
- final cube P0:
  `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63`
- Phase279 P1:
  `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3`

## 인계 문장

Phase290은 **latest-revised single-family temporal allocation benchmark에서 frozen challenger를
평가했으나 promotion 없이 T0 proportional baseline을 유지**하고 종료한다. 다음 작업은 Phase290
후보를 다시 튜닝하는 것이 아니라, independent first-release actual에서 T0와 frozen T4를 동일
계약으로 재검증하는 것이다.
