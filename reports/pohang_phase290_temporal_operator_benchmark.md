# 포항 Phase290 temporal operator benchmark — Loop 2

## 권위와 범위

Route `T_GRDP_CROSSREGION_EXPOST_LV`만 Delta Lock 2 hash gate 뒤 실행했다. 최신수정 동일 physical family의
ex-post allocation benchmark이며 pseudo-real-time, independent-family, transfer 또는 fine accuracy가 아니다.
Target region은 indicator 합계에서 명시적으로 제외했다. Outer는 `T_LV_2019`~`T_LV_2025`,
inner는 prior-only 최소 2개다. 후보/grid/fold/promotion threshold는 결과 후 바꾸지 않았다.
Loop2는 사전등록된 metric/control/reporting bugfix에만 한정했으며 feature와 threshold를 바꾸지 않았다.

## 결과

- baseline T0 reconciled WMAPE: `0.0250484700687`
- best by reconciled WMAPE: `T0` / `0.0250484700687`
- best macro WMAPE: `0.026660629679`
- raw WMAPE: `0.0250484700687`
- outer wins: `0/7`
- primary 7-outer-year paired bootstrap P(candidate better): `0`
- worst degradation pp: `0`
- annual residual max abs: `5.82076609135e-11`
- grade/decision: `BASELINE` / `RETAIN_BASELINE`
- aliases detected before metric selection: `{}`
- controls: `9/9` PASS,
  candidate eligible controls `0`

Annual closure는 accuracy가 아니다. Raw preliminary와 reconciled output을 분리 저장했으며 최대 claim은
`LATEST_REVISED_WITHIN_FAMILY_ALLOCATION_BENCHMARK / GRADE_B_WITHIN_FAMILY_MAX`다.
