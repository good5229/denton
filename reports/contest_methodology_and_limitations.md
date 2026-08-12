# Contest Methodology and Limitations

## 방법

공식 상위 총량을 Denton·배분 제약으로 유지하고 활동자료로 시간·공간·산업 하위 셀을 구성한다. 하위 합을 상위 공식값과 재집계해 회계 정합성과 사후 오차를 분리한다. 제출 대표값은 Phase217 공개-safe registry의 2023 중분류 사후 집계검증 WAPE 3.04%다.

## 제한

- 월×읍면동×소분류 직접 official actual이 없다.
- 회계 closure는 예측 정확도 근거가 아니다.
- 3.04%는 actual을 포함한 사후 검증이며 pseudo-real-time 성능이 아니다.
- Phase292는 token latch로 numeric experiment를 실행하지 않았다.
- 고오차 산업은 자동 정책결정이 아니라 현장확인·직접자료 결합 대상이다.

## 재현

`.venv/bin/python scripts/verify_pohang_submission_metrics.py`와 `.venv/bin/python scripts/verify_pohang_poster.py`로 제출 metric·문구·규격을 확인한다. Phase292는 전환 runner와 독립 verifier로 0행·불변 계약을 확인한다.
