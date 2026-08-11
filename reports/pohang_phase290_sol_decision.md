# 포항 Phase290 Sol final decision — post-Loop 2

## 최종 판정

**Terminal state: `retrospective_baseline_retained`.**

이 상태를 권고한다. Spatial·industry는 schema 때문에 미평가됐지만, Sol Delta Lock 2가 유일하게
허가한 temporal route는 frozen Loop 1과 허용된 Loop 2를 모두 마쳤고 어떤 challenger도
promotion gate를 통과하지 못했다. `partial_axis_completion`은 실행 범위 설명으로 병기하지만,
Phase290 종료 결론은 “가능했던 실험에서 baseline 유지”이므로 terminal state는
`retrospective_baseline_retained`다.

Red-team 최종 `APPROVE_WITH_LIMITS`를 채택한다. 승인 상한은
`LATEST_REVISED_WITHIN_FAMILY_EXPOST_ALLOCATION_BENCHMARK + RETAIN_BASELINE`이다. 이는 accuracy
PASS, transfer, pseudo-real-time, 5% 달성 또는 운영 채택이 아니다.

## 필수 Sol 표

| axis | baseline | best candidate | pooled metric | macro metric | outer wins | panel wins | worst degradation | bootstrap P | grade | decision |
|---|---|---|---|---|---|---|---|---|---|---|
| spatial | Phase278-compatible baseline — 미실행 | NONE | NA | NA | NA | NA | NA | NA | U | `NOT_ESTIMABLE_SCHEMA` |
| industry | I0/Phase44·45 또는 lagged-share baseline — 미실행 | NONE | NA | NA | NA | NA | NA | NA | U | `NOT_ESTIMABLE_SCHEMA` |
| temporal | T0 proportional Denton | T4 Denton+Ridge residual — research reference | T0 `0.0250484700687`; T4 `0.0251679141512` (`-0.4768518%`) | T0 `0.026660629679`; T4 `0.0265439877878` (`+0.4375061%`, 0.5% 미달) | T4 `1/7` | transfer `0`; physical family `1` | T4 `0.903783418812%p` | primary outer-year `0.0409`; secondary parent-block macro `0.9754` | T0 `BASELINE / NOT_APPLICABLE`; T4 `C` | `RETAIN_BASELINE` |

T0에 붙어 있던 stale `Grade B`는 삭제한다. Grade B는 challenger promotion 체계이지 baseline
자체의 등급이 아니다. T0는 `BASELINE / NOT_APPLICABLE`, decision은 `RETAIN_BASELINE`이다.

## T4 challenger adjudication

T4는 가장 가까운 challenger지만 개발 후보로 승격되지 않는다.

- pooled relative improvement: `-0.0047685180846` — baseline보다 악화
- macro improvement: `+0.00437506137458` — 양수지만 frozen `0.5%` 문턱 미달
- outer wins: `1/7` — strict majority 실패
- primary bootstrap: outer-year pooled WMAPE gain, mean `-0.000116357051408`,
  95% CI `[-0.00025069794285, 0.0000130888150114]`, P(better) `0.0409`
- secondary bootstrap: 1,666 parent-block macro gain, mean `+0.00011664189113`,
  95% CI `[0.000000393550151503, 0.000230930645021]`, P(better) `0.9754`
- raw non-worse: `false`; raw와 reconciled WMAPE 모두 `0.0251679141512`
- worst degradation: `0.903783418812%p`; new eligible APE>20% cell: `0`

Primary와 secondary bootstrap은 모순이 아니다. Primary는 일곱 outer year를 동일가중한 pooled
gain이고, secondary는 크기가 다른 parent block을 동일가중한 macro gain이다. 많은 작은 block의
미세 개선이 secondary를 높였지만, year robustness와 규모가 반영된 primary는 T4 열위다. Frozen
promotion은 pooled·outer majority·primary·raw gate를 함께 요구하므로 secondary 결과로 이를
덮어쓰지 않는다.

## Large/small 및 raw/reconciled

| bin | T0 WMAPE | T4 WMAPE | T0 absolute MAE | T4 absolute MAE | 해석 |
|---|---:|---:|---:|---:|---|
| near-zero | `0.0397276946072` | `0.0395879591473` | `7.32563221690` | `7.29986554212` | T4 소폭 개선 |
| small | `0.0338389173663` | `0.0334904654989` | `13.2294843661` | `13.0932554648` | T4 소폭 개선 |
| large | `0.0253939191066` | `0.0255657283002` | `166.37564624` | `167.501304139` | T4 악화; pooled 열위와 일치 |

T0와 T4는 raw=reconciled이므로 reconciliation-only 환상이 아니다. T1–T3은 reconciliation으로
크게 개선됐지만 reconciled 결과도 T0를 이기지 못했고 raw gate도 실패했다. Annual residual 최대
`5.82076609135e-11`은 accounting closure일 뿐 accuracy 개선이 아니다.

## Controls와 alias

Negative controls `9/9`가 기계적 veto 없이 PASS했다: baseline reconstruction, target shuffle,
quarter permutation, t+1 rejection, target-region exclusion canary, noise feature, feature removal,
reconciliation ablation, alias collapse. Control은 후보가 아니며 이 PASS는 명백한 leakage/identity
실패가 없다는 필요조건일 뿐 성능 우수 증거가 아니다. Metric 전 alias는 `{}`였다.

## Evidence와 claim boundary

- 실행 route는 `T_GRDP_CROSSREGION_EXPOST_LV` 하나다.
- Parent는 target의 네 분기 합으로 만든 ex-post allocation parent다.
- Indicator는 target region을 제외한 같은 workbook·activity의 contemporaneous cross-region
  quarterly composition이다.
- Physical family는 1이고 latest-revised·prior-exposed다.
- Pseudo-real-time/first-release 결과는 생성되지 않았다. Latest와 pseudo-real-time을 비교할
  수 없으며 latest 결과를 real-time으로 소급하지 않는다.
- Spatial·industry는 `NOT_ESTIMABLE_SCHEMA`; transfer는 independent C0/C1 family 부족;
  joint는 upstream 차단으로 미실행이다.
- Clean confirmation, fine accuracy, official/upper/fine 5%, independent-family transfer, shadow,
  final cube 변경은 모두 금지한다.

## Loop 2와 stop

Loop 2는 outer-train size bins/APE, near-small co-gate, primary outer-year bootstrap, mechanical
controls, baseline grade, fit-count 명칭과 review role separation만 고쳤다. Candidate T0–T4,
candidate registry SHA `08ca4db0…`, fold registry SHA `e94ae74d…`, outer 2019–2025, feature와
promotion threshold는 바뀌지 않았다.

최대 2 loop를 소진했고 T4가 pooled/raw, outer majority, primary bootstrap을 실패했으므로
Phase290 내 추가 tuning·후보·grid·fold·threshold·panel 확장은 중단한다.

## 다음 actual 검증 순서

1. **T0 proportional Denton을 필수 baseline으로 먼저 재현한다.** T0는 promotion candidate가
   아니라 비교 기준이다.
2. Challenger 중에서는 frozen T4를 **`Grade C / RESEARCH_REFERENCE_ONLY`**로 한 번,
   zero-retuning으로 T0와 비교할 수 있다. T4를 “첫 승격 후보” 또는 운영 후보라고 부르지 않는다.
3. 다음 actual은 가능한 한 first-release/historical-as-of이며 independent physical family여야 한다.
   같은 latest workbook slice 추가는 transfer 증거를 늘리지 않는다.
4. 새 actual 전에 T4 alpha/grid/feature를 바꾸거나 T4가 이긴 2019/block만 선택하지 않는다.

## Sol verdict

`RETAIN_BASELINE / NO_CANDIDATE_PROMOTION / FINAL_CUBE_UNCHANGED`

Phase290은 baseline보다 안정적으로 우수한 transfer candidate를 찾지 못했다. 실패가 아니라 frozen
challenger를 정직하게 기각하고 다음 clean actual에서 비교할 기준을 보존한 종료다.
