# 포항 Phase290 Sol Delta Lock 2 — route-level numeric adjudication

## 권위와 비열람 범위

Phase290 Goal, Sol Lock 1, Delta Review 1, schema key closure/manifest, K reproducibility review를
대조했다. Actual numeric value, outer prediction, metric은 열거나 계산하지 않았다. 후보·grid·fold·
promotion threshold는 변경하지 않는다. 이 문서와 numeric route authorization CSV 및 amended
preregistration manifest가 모두 hash-lock된 뒤에만 명시적으로 허가된 route의 target values를
열 수 있다.

## 판정 요약

- **AUTHORIZED:** `T_GRDP_CROSSREGION_EXPOST_LV`
- **BLOCKED:** `S_GRVA_VISIBLE5_LOPO_SHAPE`, 모든 MMS S/I, transfer, joint
- Numeric claim ceiling: temporal `LATEST_REVISED_WITHIN_FAMILY_ALLOCATION_BENCHMARK`, 최대
  `LIMITED_DEVELOPMENT_CANDIDATE / GRADE_B_WITHIN_FAMILY_MAX`.
- 항상 금지: pseudo-real-time, historical as-of, independent-family, cross-panel transfer,
  retrospective transfer candidate, clean confirmation, fine/official/upper-analog 5%, shadow/final cube.

## A. Spatial GRVA adjudication

Schema closure는 exact key hash
`11c8e9bedbe090364201f2d6315ced50ed904894416ee1db29f4de03ca18e88a`, mapping hash
`f9ce8eb0e7f33cc8589e4876963378a098e812bc0c8579a6f2d625e13ba523c4`, key-stable
5-region outer/4 inner 구조를 닫았다. 그러나 다음 blocker가 남는다.

1. `-` token 237개 때문에 full official child universe가 아니다. 숨은 질량, mass coverage,
   explicit-parent allocation을 복원할 수 없다.
2. Chain-volume series의 official additivity/aggregation contract가 닫히지 않았다. Explicit key가
   존재해도 published parent를 visible children의 additive denominator로 사용할 수 없다.
3. Frozen outer는 leave-one-region이다. Candidate allowlist의 lagged share를 held-out region에서
   사용하면 그 region의 outer target ancestry가 feature로 되돌아온다. 이를 purge하면 S0의
   panel-fixed/lagged baseline과 S1/S2/S4/S5에 필요한 executable target-independent feature/
   fallback formula가 현재 lock에 없다.
4. Equal-share 등 새 baseline으로 바꾸는 것은 candidate/fold contract 변경이므로 Delta 2에서
   허용할 수 없다.

따라서 `S_GRVA_VISIBLE5_LOPO_SHAPE`는 **numeric BLOCKED**다. 향후 별도 Delta에서 chain-volume
contract와 fixed visible-support hash, target-independent LOPO feature/fallback formula가 기존
candidate identity 안에서 닫히더라도 최대 claim은 `VISIBLE_CONDITIONAL_SHAPE_DIAGNOSTIC`,
Grade C이며 FULL·5%·transfer candidate는 금지한다.

## B. MMS spatial/industry adjudication

- Spatial/national key hash:
  `f2b12e5b460312bec61514420282dbdf894c14919e716466cc30147b12364684`
- Pohang industry key hash:
  `6587956bd8110a44ba6d0518885daf041cac9a7188e15aba0d2c18a0771e8ecf`
- Official L2=29 및 2024 identity는 key 수준에서 닫혔다.

그러나 explicit same-universe `C/T06` parent가 없고 `X` suppression이 존재한다. Visible child
sum을 official manufacturing parent로 부르거나 suppressed child를 0/residual로 복원할 수 없다.
Legacy16은 계속 descriptive-only다. 따라서 `S_MMS_SUCCESSOR_VISIBLE`,
`I_MMS_POHANG_VISIBLE`, `I_MMS_NATIONAL_VISIBLE`은 모두 **numeric BLOCKED**다. Region 수나
industry key 수는 physical family 수를 늘리지 않는다.

## C. Temporal adjudication

Schema closure는 다음을 확인했다.

- expanded key hash:
  `83f81df56fe86c8ca3b79543f11f7cf43444e92fd9d512822f45654fcce7bd83`
- mapping hash:
  `5bac836d7333fcceb96732eeb7a4793cf54e8ea6f17cedfc7ea288a149f4d502`
- key universe: 17 regions × 14 nonoverlapping activities × 2015–2025 × 4 quarters
- complete blocks 2618, incomplete 0, duplicates 0
- frozen outer: `T_LV_2019` … `T_LV_2025`; minimum inner origins 2
- physical source hash:
  `5b129a6b4fad128a48cb8a0a98ad27d6278573ca908405d5908fb32b41bc29c7`

### Authorized estimand and formulas

For target region `r`, activity `a`, year `y`, quarter `q`, parsed quarterly actual `Y`:

```text
A[r,a,y] = sum(q=1..4) Y[r,a,y,q]
N[r,a,y,q] = sum(s in regions and s != r) Y[s,a,y,q]
I[r,a,y,q] = N[r,a,y,q] / sum(k=1..4) N[r,a,y,k]
```

- `A`는 독립 annual actual이 아니라 **ex-post child-sum allocation parent**다.
- `I`는 target region actual을 제외한 same-activity cross-region quarterly shape다.
- `I`는 target block에는 external이지만 같은 physical workbook/family의 contemporaneous latest-
  revised actual이다. External source, independent family, publication-time feature가 아니다.
- 어느 required quarter라도 missing/nonfinite, denominator `<=0`, region exclusion 실패, key/hash
  mismatch면 그 block을 fill하지 않고 route를 fail한다.

### Authorized candidates and folds

- Candidate allowlist: frozen `T0|T1|T2|T3|T4`; T3=Fernández only. T5 remains BLOCKED.
- Candidate registry SHA:
  `08ca4db0b1fd5d5f9423f41fbf016bd07cc7e0dc029bab053fcedf3cd5735fba`.
- Fold registry SHA:
  `e94ae74dc2d6d1c822a58e4f05841abb68c41b419ff56f24e7019738c156fd52`.
- Outer/inner keys and grids are exactly those registries; candidate-specific folds or replacements are
  forbidden.
- Fit uses only years preceding outer `y`. Test-year cross-region `I` is an ex-post allocation input,
  never training target or selection input. Target region `r` must be excluded before any aggregation.

### Authorized metrics and controls

Metrics remain frozen: raw/preliminary and reconciled quarterly pooled WMAPE; macro region-activity-year
WMAPE; share MAE; positive-complete Aitchison or JS; median/p90 eligible APE; size-bin absolute/share
downside; worst block; annual constraint residual reported separately. Exact annual closure is not accuracy.

Controls remain frozen and add no candidates: baseline reconstruction; target shuffle; temporal/quarter
permutation; `t+1` access rejection; target-region inclusion canary; random-noise feature; feature removal;
reconciliation-only ablation; alias/reconciliation-collapse. Target-region inclusion, future access,
baseline hash mismatch, nonfinite output, key loss, or a negative control clearing the full promotion co-gate
vetoes the route.

### Promotion ceiling

The original numeric thresholds are unchanged. Passing them may yield only
`LIMITED_DEVELOPMENT_CANDIDATE / GRADE_B_WITHIN_FAMILY_MAX`. It cannot yield
`retrospective_transfer_candidate`, Grade A, independent-family evidence, pseudo-real-time evidence, or
any 5% claim because the parent is child-derived and target/indicator share one latest-revised physical
family.

## Route authorization table

Machine authority is `data/processed/phase290_numeric_route_authorization.csv`. Only a row with
`numeric_authorized=true`, matching route contract hash, matching source/schema/candidate/fold hash and
the amended manifest semantic hash may call the target parser. All unspecified routes default BLOCKED.

## Dependency propagation

Industry remains blocked; spatial remains blocked. Consequently J2-SI, J2-IT, J2-ST and J3 are all
BLOCKED even if the temporal route executes. Temporal results cannot be substituted for an upstream
industry/spatial PASS. Transfer remains blocked because eligible independent C0/C1 physical families are
fewer than two.

## Final verdict

`LIMITED_NUMERIC_AUTHORIZATION_ONE_ROUTE`

Exact authorized route ID: **`T_GRDP_CROSSREGION_EXPOST_LV`**. Target values may be opened only after
this report, route CSV, manifest amendment and append-only log hashes all verify. No other Phase290 route
is numerically authorized.
