# 포항 Phase290 주장·증거등급 계약

## 목적

Phase290은 Phase289의 `blocked_by_missing_upper_actual`을 소급 변경하지 않는다. 이미
노출되었거나 최신 수정본만 남은 상위 actual을 독립 확증자료가 아니라
`retrospective development benchmark`로 사용해 다음 actual이 생겼을 때 검증할
연산자를 동결하는 개발 실험이다.

## 허용 정책

```text
allow_prior_exposed_upper_actual_for_development=true
allow_latest_revised_actual_for_structural_backtest=true
allow_retrospective_metric_creation=true
allow_nested_model_selection=true
allow_cross_panel_transfer_test=true
allow_development_shadow_candidate=conditional
```

## 금지 정책

```text
allow_prior_exposed_actual_as_clean_confirmation=false
allow_fine_accuracy_claim=false
allow_five_percent_fine_claim=false
allow_pseudo_actual=false
allow_suppression_residual_reconstruction=false
allow_current_snapshot_as_historical_vintage=false
allow_final_cube_modification=false
allow_outcome_driven_candidate_expansion=false
```

## 허용 명칭

- `retrospective development benchmark`
- `upper-resolution operator benchmark`
- `cross-panel transfer evidence`
- `retrospective transfer candidate`
- `latest-vintage structural backtest`
- `pseudo-real-time vintage-feasible subset`

## 금지 명칭

- 독립 확증 완료
- fine accuracy 검증
- 읍면동×소분류×월 정확도 개선
- 공식 5% 이내 달성
- final cube 운영 채택 완료

## Metric 해석

1. 패널별 actual은 자기 construct의 development criterion일 뿐 fine target actual이 아니다.
2. GVA·survey VA·매출·고용·시설 activity의 metric을 하나의 pooled score로 합치지 않는다.
3. Reconciliation 합계일치와 raw operator predictive gain을 분리한다.
4. Header-only 또는 제외행 0건을 0% error로 해석하지 않는다.
5. Latest-revised 결과는 real-time 또는 pseudo-real-time 성과가 아니다.
6. Prior-exposed nested CV는 selection procedure의 회고적 안정성을 점검하지만 독립성을
   새로 만들지 않는다.
7. 공식적으로 같은 모집단의 부모합계가 확인되지 않은 관측 하위 셀 합은
   `VISIBLE_SUBCOMPOSITION_ONLY`이다. 이는 전체 universe의 actual parent가 아니며,
   suppression·기타/미분류·모집단 밖 사업체의 잔차를 복원하거나 0으로 둘 수 없다.
8. 한 패널의 gate 실패는 독립 패널의 개발 경로를 자동으로 막지 않는다. 다만 그 패널을
   입력으로 요구하는 pairwise·joint 후손 경로에는 실패를 강제 전파한다.

## 후보 승격 문구

축별 promotion gate를 통과하면 최대 문구는
`retrospective transfer candidate for future validation`이다. Fine cube 적용이나 운영
final cube 교체는 별도 Goal과 새로운 direct actual 없이는 허용하지 않는다.

## 5% 문구 계약

`upper analog <=5%`는 같은 construct의 한 평가 universe에서 다음을 모두 만족할 때만
사용한다.

- pooled WMAPE <= 5%
- macro parent-block WMAPE <= 5%
- outer block >= 5
- relative-improvement gate PASS
- downside·bootstrap·negative-control gate PASS

이를 fine cube 5% 정확도로 표현하는 것은 항상 금지한다.

## Final cube 보호

- `fine_actual_available=false`
- `fine_accuracy_metric_created=false`
- `final_cube_modified=false`
- Phase278·Phase44/45·Denton baseline 유지가 기본값
- 개발 후보는 별도 candidate registry에만 기록
