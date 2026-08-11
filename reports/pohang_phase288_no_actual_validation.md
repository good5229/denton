# 포항 Phase288 No-Actual Validation 결과

실행일: 2026-08-11
선택 경로: `C_BASELINE_UNCERTAINTY_METADATA`
승인 행동: `VALIDATION_ONLY`
Sol 계약 SHA-256: `84a81a3fafcdbe6a66bf9432aa5a843366c8435d785ceda75d87800e82a02392`
production numeric rows: `0`

## 1. 검증 목적

이 검증은 target actual을 대신하는 평가가 아니다. Route C가 공식 source·construct gap·spatial/vintage limitation을 metadata로 보존하면서 numeric proxy, share, prediction, error, interval 또는 confidence score를 생성하지 않는지를 확인한다.

```text
independent_actual_rows=0
accuracy_metric_rows=0
numeric_output_data_rows=0
Phase279_modified=false
final_cube_modified=false
confidence_is_accuracy=false
```

## 2. V1 — Metadata completeness

| 검사 | 결과 | 허용 해석 |
| --- | ---: | --- |
| source ledger | 8행, 20열 | F41 4개·F37 4개 공식 source metadata |
| mandatory provenance fields | 17개 필수열 완전 | URL/DOI, 기간, release/revision/retrieval, raw path·SHA 포함 |
| ledger-linked raw SHA | 8/8 일치 | 참조한 원문 bytes 무결성 |
| auxiliary raw SHA | 4/4 일치 | GIS script·지급 PDF·기본계획 안내 보조 원문 |
| closed raw inventory | 12/12 일치 | manifest의 primary 8 + auxiliary 4 pathset |
| BuildingHUB legal partitions | 257 | 동결 current API universe |
| BuildingHUB metadata raw/unique receipt | 73,008 / 73,008 | 수집·관측 PK 무결성 영수증 |
| Phase287 protected paths | 26/26 일치 | 기존 운영·계보 artifact 불변 |
| 기존 staged 변경 | 11개, cached patch 불변 | 전국 변경과 Phase288 분리 |
| F37 mapping audit | 14/14 FAIL | numeric service mapping 금지 근거 |

V1은 source/API universe의 metadata completeness를 검증한다. 현실 F41/F37 경제활동 coverage나 target 적합성을 PASS로 만들지 않는다.

## 3. V2 — Construct alignment rubric

숫자 grade 대신 source가 측정하는 역할을 enum과 limitation 문장으로 보존했다.

| source family | construct role | target까지의 핵심 gap |
| --- | --- | --- |
| `BUILDINGHUB_ARCHPMS_CURRENT` | 관련 건축 수행지 행정활동 | 토목·기성·시공자 산업·사업체 소재지 없음 |
| `PPS_CONTRACT_CURRENT_REGISTER` | 공공 계약 register | 실제 수행지·민간·당해 기성 없음 |
| `POHANG_PAYMENT_CURRENT_REGISTER` | 시 발주 지급 register | 전체 모집단·structured 수행지·historical lineage 없음 |
| `KOSIS_CONSTRUCTION_ORDERS_METHOD` | 상위축 semantic benchmark | 남·북구 수행지·매출 아님 |
| `KECO_PUBLIC_SEWER_FACILITY_ANNUAL` | 시설 물리 activity | 서비스 발생지·operator 매출 bridge 없음 |
| `HASUDO_CURRENT_GIS` | current service-area metadata | 재현 가능한 포항 versioned package 없음 |
| `POHANG_SEWER_FACILITY_SUMMARY` | 시설 인프라 summary | 실제 flow·service fraction·lineage 없음 |
| `SEWER_STATISTICS_METHOD` | 통계 정의 | 포항 공간귀속 원자료 없음 |

모든 sidecar 행은 `UNMAPPED_GATE_FAILED`, `NOT_ESTIMABLE_NO_INDEPENDENT_ACTUAL`, `IDENTITY_REFERENCE_ONLY_NO_VALUE_READ`를 유지한다.

## 4. V3 — Cross-proxy convergence

상태: `NOT_EXECUTABLE_NO_NUMERIC_PROXY`

- production numeric proxy family: 0
- independent numeric proxy: 0
- source pair·rank·direction·Aitchison distance: 미산출
- proxy median·IQR·source-removal: 미산출

BuildingHUB 허가·실착공·사용승인은 같은 source family이며 독립 proxy로 세지 않는다. K-eco 유입·처리·방류도 같은 facility-year lineage다.

## 5. V4 — Discriminant·negative control

상태: `NOT_EXECUTABLE_NO_INTENDED_PROXY_OR_CONTROL`

Route C에는 intended numeric proxy가 없고 F41/F42 공식 연결 series, F37 정상 service mapping 또는 독립 control criterion도 없다. spatial shuffle·년도 shuffle·t+1 series를 만들어 PASS로 대체하지 않는다.

## 6. V5 — Higher-level aggregate

상태: `NOT_EXECUTABLE_NO_PROXY_AGGREGATE`

Phase283 회계, 구 합계, 동일 API additivity와 보호 hash는 software·accounting guard다. 상위축 proxy validation이나 남·북구 target evidence로 점수화하지 않는다.

## 7. V6 — Event validation

상태: `NOT_EXECUTABLE_NO_PROXY_AND_NO_INDEPENDENT_EVENT_REGISTRY`

proxy 결과 전에 동결한 독립 공식 event registry가 없다. BuildingHUB에서 면적이 큰 행을 고른 뒤 event로 정의하거나, 시설명 출현을 통폐합 event로 단정하지 않는다.

## 8. V7 — Spatial falsification

상태: `NOT_EXECUTABLE_NO_NUMERIC_MAPPING`

production mapping이 0건이므로 label permutation, 법정동 random reassignment, 주소 swap, boundary perturbation 결과를 만들지 않는다. 시설주소 shortcut과 수행지→사업체주소 치환은 verifier가 금지상태로 확인한다.

```text
spatial_attribution_rows=0
facility_address_shortcut_rows=0
district_attribution_rate=NOT_ESTIMABLE
unassigned_rate=NOT_ESTIMABLE
multiassigned_rate=NOT_ESTIMABLE
```

## 9. V8 — Temporal placebo

상태: `NOT_EXECUTABLE_NO_PROXY_SERIES_OR_INDEPENDENT_CRITERION`

`t-2`~`t+1` production series와 future-dominance 판정은 만들지 않는다. Synthetic test에서는 `event_to_activity_delay={0,1,2}`와 `criterion_proxy_offset={-2,-1,0,+1}`가 별도 parameter임을 검사했다.

BuildingHUB label은 계속 `current_snapshot_retrospective_reconstruction`이며 placebo 미실행 또는 형식적 안정성으로 historical vintage가 되지 않는다.

## 10. V9 — Synthetic recovery·fail-closed tests

실제 포항 수치를 사용하지 않는 hand-calculated fixture와 negative fixture로 다음을 검사했다.

| test family | 검사 내용 |
| --- | --- |
| claim contract | actual/metric 0, 금지 column·긍정주장·보호 path write 거부 |
| spatial | 미귀속·다중귀속, boundary version, 주소 shortcut 차단, fraction 합 1 |
| composition | 1자유도, closure, 양쪽 0 `NA`, one-sided boundary, 공식 `q_m` grid |
| scenario | 최대 5 slot, S4 대체 금지 |
| sensitivity | deterministic top-k, source-family removal, future offset 분리 |
| provenance | 필수열·raw SHA, Sol C0~C4와 P0/P1 hash |
| empty output | exact header, 0 data row |
| reproducibility | Phase287 directory digest, stable semantic contract |
| fail-closed | raw hash mutation fixture에서 중단 |

실행 결과: `35 passed`. V9는 코드 경로와 오류 차단을 증명할 뿐 포항 empirical evidence나 target accuracy를 제공하지 않는다.

## 11. 생성 데이터 결과

| 파일 | fields | data rows | 역할 |
| --- | ---: | ---: | --- |
| `phase288_proxy_registry.csv` | 25 | 8 | 공식 source metadata projection |
| `phase288_pohang_proxy_evidence_sidecar.csv` | 16 | 8 | Route C source별 evidence gap |
| `phase288_spatial_attribution_audit.csv` | 10 | 0 | numeric mapping 없음 |
| `phase288_proxy_scenarios.csv` | 11 | 0 | active scenario 없음 |
| `phase288_proxy_validation_diagnostics.csv` | 6 | 0 | numeric diagnostic 없음 |
| `phase288_sensitivity_results.csv` | 7 | 0 | production sensitivity 없음 |
| `phase288_confidence_scores.csv` | 6 | 0 | numeric grade 없음 |

빈 파일은 관측값 0이나 변화 없음이 아니라 `ROUTE_C_NO_NUMERIC_PROXY` 상태다.

## 12. Runner·verifier 결과

```text
Phase288 Route-C metadata runner: PASS
selected_route=C_BASELINE_UNCERTAINTY_METADATA
proxy_registry_rows=8
sidecar_rows=8
numeric_output_rows=0

Phase288 Route-C verification: PASS
source_rows=8
protected_paths=26
staged_11_unchanged=true
final_cube_modified=false
```

Verifier는 output header·행수·raw/input/output SHA, Sol lock, P0/P1 hash, protected 26, staged 11, source projection, current snapshot label, F37 14/14 FAIL과 top-level 결과보고서의 금지된 긍정주장을 독립 재검산한다.

## 13. 해석 한계

- V3~V8의 `NOT_EXECUTABLE`은 양호·0점·PASS가 아니다.
- metadata sidecar 8행은 target prediction 8행이 아니다.
- V1 completeness와 V9 synthetic PASS는 현실 coverage나 target 적합성을 뜻하지 않는다.
- baseline은 bytes hash만 확인했으며 cell 값을 읽거나 sidecar로 복사하지 않았다.
- numeric scenario가 없으므로 uncertainty range와 evidence score도 없다.

## 14. 판정

Route C의 local validation은 계약대로 완료됐다. 현재 제공 가능한 것은 공식 source provenance, construct·공간·vintage gap, 검증 실행가능성, 보호 hash와 재개조건이다.

```text
validation_action_completed=true
numeric_candidate_selected=false
shadow_proxy_rows=0
scenario_share_rows=0
sensitivity_result_rows=0
confidence_score_rows=0
bounded_end_state_candidate=baseline_only_with_uncertainty_metadata
```
