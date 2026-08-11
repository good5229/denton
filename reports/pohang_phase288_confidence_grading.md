# 포항 Phase288 Evidence Confidence 판정

선택 경로: `Route C — Baseline uncertainty metadata`
numeric evidence score: `미산출`
evidence grade: `NOT_GRADED_METADATA_ONLY`
accuracy grade: `해당 없음`

## 1. Confidence의 의미

Phase288 confidence는 target accuracy의 등급이 아니다. 원래 rubric은 construct alignment, official source quality, spatial attribution, temporal/vintage transparency, coverage, cross-proxy convergence, control/placebo와 sensitivity transparency를 평가한다.

Route C는 numeric proxy와 검증가능한 독립 source가 0개이므로 100점 rubric을 계산하지 않는다. 미실행 항목에 0을 넣어 총점을 만드는 것도 금지한다.

## 2. Sol route readiness 점수와의 구분

Sol의 Route A 40점, Route B 28점, Route C 59점은 route 선택을 위한 **evidence readiness 요약**이다. 다음을 뜻하지 않는다.

- Route C의 confidence가 59점이라는 의미
- baseline이 target에 59% 맞는다는 의미
- A/B보다 baseline 수치가 target에 가깝다는 의미
- shadow proxy가 C등급이라는 의미

Sol 점수는 hard gate를 상쇄하지 않는다.

## 3. Hard veto 판정

| Veto | Route A F41 | Route B F37 | 영향 |
| --- | --- | --- | --- |
| 공식 공간귀속 없음 | FAIL — event-time 경계·target 소재지 bridge 없음 | FAIL — service fraction·polygon·origin flow 없음 | numeric route 실행 금지 |
| 중대한 construct mismatch | 미해소 — 수행지 activity vs 사업체 매출 | 미해소 — 발생/시설 activity vs 생산자 매출 | target proxy 승격 금지 |
| current snapshot historical 사용 | 사용하지 않음, 제한 유지 | current GIS를 historical로 사용하지 않음 | hard-veto 회피가 confidence 상향은 아님 |
| source coverage 중대 결함 | 토목·민간·기성·원하도급 미상 | 서비스권역·역외유입·operator bridge 미상 | score 산출 금지 |
| negative control 구분 | `NOT_EXECUTABLE` | `NOT_EXECUTABLE` | PASS로 대체 금지 |

Route A/B에는 hard veto가 있으므로 A/B numeric confidence A~C를 부여할 수 없다.

## 4. Evidence axis별 현재 상태

| 축 | 현재 evidence | 상태 |
| --- | --- | --- |
| construct alignment | target과 F41/F37 activity의 차이를 문서화 | `DOCUMENTED_GAP_NOT_VALIDATED` |
| official source quality | 공식 source 8개, raw·SHA 보존 | `PASS_METADATA_PROVENANCE` |
| spatial attribution | A/B 모두 numeric mapping 불가 | `FAIL_HARD_GATE` |
| temporal/vintage transparency | current/annual/unknown label 보존 | `PASS_TRANSPARENCY_NOT_HISTORICAL` |
| coverage/completeness | API/file universe 일부 감사, 현실 모집단 분모 미상 | `LIMITED_NOT_ESTIMABLE` |
| cross-proxy convergence | independent numeric proxy 0 | `NOT_EXECUTABLE` |
| placebo/control behavior | intended proxy·control·criterion 부재 | `NOT_EXECUTABLE` |
| sensitivity robustness | production scenario 0 | `NOT_EXECUTABLE` |

## 5. Grade 미산출 규칙

다음 조건 때문에 A~E 점수등급을 생성하지 않는다.

1. production numeric proxy가 0개다.
2. independent numeric proxy family가 0개다.
3. 공식 공간귀속 hard gate가 A/B 모두 실패했다.
4. V3~V8을 evidence test로 실행할 전제가 없다.
5. scenario·sensitivity row가 0개다.
6. actual이 없으므로 calibration이나 empirical coverage를 평가하지 못한다.

`NOT_GRADED_METADATA_ONLY`는 E보다 좋거나 나쁜 점수등급이 아니다. 평가대상이 만들어지지 않았다는 실행상태다.

## 6. Route C가 제공하는 근거

Route C에서 제공 가능한 것은 다음뿐이다.

- source provenance와 raw SHA
- source가 측정하는 활동·공간·기간·산업
- spatial/construct/vintage hard gate
- 실행가능·불가능 validation 상태
- source family와 독립성 제한
- baseline artifact의 hash-only 불변성
- 신규 직접변수와 연구 재개조건

baseline 값을 읽거나 sidecar에 복사하지 않는다. source metadata를 baseline weight나 보정계수로 연결하지 않는다.

## 7. Sidecar 표시 계약

metadata-only sidecar는 source별로 다음 상태를 명시한다.

```text
selected_route=C_BASELINE_UNCERTAINTY_METADATA
accuracy_status=NOT_ESTIMABLE_NO_INDEPENDENT_ACTUAL
baseline_link_status=IDENTITY_REFERENCE_ONLY_NO_VALUE_READ
spatial_gate=UNMAPPED_GATE_FAILED
```

sidecar에는 numeric evidence score, A~E grade, baseline share, shadow share, interval, rank, error 또는 성능 column을 넣지 않는다.

## 8. Confidence 상향 재개조건

향후 별도 proxy evidence 연구에서만 다음 조건을 모두 충족할 때 rubric을 다시 계산할 수 있다.

- 공식 일반구 공간귀속 PASS
- target과의 construct bridge 문서화
- independent proxy family 2개 이상
- historical vintage 또는 revision bias의 투명한 통제
- 현실 모집단 coverage 분모
- 사전등록 negative control·event·상위축 criterion
- 전체 sensitivity와 source-removal 결과
- red-team `approve_with_limits` 이상

actual이 없는 한 위 조건을 충족해도 등급은 evidence quality이며 target accuracy가 아니다.

## 9. 최종 판정

```text
numeric_evidence_score_created=false
confidence_grade=NOT_GRADED_METADATA_ONLY
confidence_is_accuracy=false
hard_veto_route_A=true
hard_veto_route_B=true
independent_numeric_proxies=0
baseline_value_read=false
final_cube_modified=false
```

현재 confidence 결과는 “평가할 numeric proxy가 없고, hard gate 실패를 metadata로 투명하게 보존했다”는 판정이다.
