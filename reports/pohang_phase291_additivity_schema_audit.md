# 포항 Phase291 Checkpoint 1 가산성·스키마 감사

- 고정 route 순서: `S_GB37 → S_JN36 → S_CB33`
- 실제 시도 route: `S_GB37`
- 중단 사유: `S_GB37_SCHEMA_GATE_PASS_STOP_BEFORE_FALLBACK`
- Sol lock 전 schema 후보: `S_GB37`
- 모델·예측·성능 metric: `0 / 0 / 0`
- actual 접근 범위: parent-child accounting closure 감사에만 제한

## Route gate

| route | raw rows | lexical status | eligible blocks | eligible outer | coverage | hard fail |
| --- | ---: | --- | ---: | --- | --- | --- |
| S_GB37 | 1632 | `{"DASH_MISSING": 4, "NUMERIC_OBSERVED": 1628}` | 48 | `[2020, 2021, 2022]` | PASS | `NONE` |

## 해석 제한

이 결과는 current/latest provider snapshot의 schema·기호·closure·coverage 판정이다. First-release vintage, feature cutoff, 모델 성능 또는 최종 포항 EMD 개선을 주장하지 않는다.
Reconciliation, residual 복원, suppression의 0 대체는 수행하지 않았다.
