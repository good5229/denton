# 포항 Phase288 No-Actual Claim Contract

상태: `ACTIVE_FROZEN_CONTRACT`
동결일: 2026-08-11
적용 범위: Phase288의 모든 agent memo, source ledger, 코드, CSV, 보고서, 그림, manifest, verifier 및 최종 응답

## 1. 영구 제약

```text
target=일반구 소재지 × KSIC 중분류 × 연간 매출비중
independent_actual_rows=0
future_public_restricted_or_written_actual=permanently_unavailable
confirmatory_accuracy_test=impossible
new_accuracy_metrics=prohibited
target_pseudo_actual=prohibited
Phase279_numeric_change=false
final_cube_numeric_change=false
```

독립 actual은 확보 대상이 아니다. MDIS/RDC 재문의, actual 회신 대기, availability count 반복 확인, 미공개 actual을 전제로 한 preregistration과 holdout 설계는 종료된 경로다.

## 2. 이전 문의 문서의 보존 상태

`reports/phase287_official_data_request_spec.md`와 이를 실행하도록 제안한 Phase287 handoff는 삭제하거나 수정하지 않는다. Phase287 provenance를 보존하기 위해 원문 SHA를 유지하고 Phase288에서 다음 sidecar 상태만 부여한다.

```text
status=archived_not_actionable_due_to_permanent_unavailability
reason=user-confirmed permanent unavailability of the required target actual
replacement=reports/pohang_phase288_no_actual_claim_contract.md
external_contact_allowed=false
```

## 3. Estimand 분리

| 구분 | 경제개념 | 공간기준 | Phase288 허용 역할 |
| --- | --- | --- | --- |
| target | 사업체의 연간 매출 | 사업체 소재 일반구 | 정의·과거 discovery 축 전용 |
| target actual | 동일 target의 관측값 | 사업체 소재 일반구 | 0행, 생성·대체 금지 |
| F41 활동 actual | 허가·착공·사용승인·계약·기성 등 관측 활동 | 주로 공사 수행지 | construct가 명시된 shadow source |
| F41 proxy | 활동 actual의 조합·lag·stock/flow 변환 | 공사 수행지 | scenario·sensitivity 전용 |
| F37 활동 actual | 유입·방류·처리량·처리인구 등 | 발생지·서비스권역·처리시설 | 공식 mapping 통과 시 shadow source |
| F37 proxy | 서비스 fraction·flow 조합 | 서비스권역 | scenario·sensitivity 전용 |
| baseline | 기존 Denton/indicator·Phase279 숫자 | 기존 운영 정의 | 변경 없이 유지 |

## 4. 허용 주장

- 공식 활동자료의 coverage와 공간귀속률을 개선했다.
- 복수 proxy 간 방향·순위·변화·구조적 일치 또는 불일치가 관찰됐다.
- 특정 proxy가 상위축 총량 또는 사전등록 event와 구조적으로 일관됐다.
- spatial permutation, year shuffle, t+1 placebo에서 proxy coherence가 어떻게 변했다.
- 귀속·lag·대형사업·결측·source-removal 가정에 결과가 민감했다.
- baseline 회계가 유지됐다.
- shadow scenario와 evidence uncertainty envelope를 산출했다.
- actual 부재로 남구·북구 매출 정확도는 평가할 수 없다.
- confidence grade는 evidence quality이지 accuracy가 아니다.

## 5. 금지 주장과 금지 컬럼

다음 문구를 긍정적 결과 주장으로 사용하지 않는다.

- 정확도 개선, MAE 개선, WAPE 개선
- 실제 매출을 더 잘 예측
- 독립검증 통과, 통계적 유의성 확인
- proxy 일치 또는 회계합 일치가 actual 정확도를 증명
- proxy가 공식 매출통계를 대체
- confidence A/B가 정확도 높음을 의미
- current snapshot이 historical vintage
- 수행지·시설주소·서비스권역이 사업체 소재지와 동일

금지 컬럼명:

```text
actual_accuracy
validated_mae
confirmed_improvement
```

## 6. Route와 종료상태

허용 route는 F41 Route A, F37 Route B, baseline uncertainty Route C뿐이다. C30·M70·M71이나 다른 업종으로 중간 pivot하지 않는다.

허용 종료상태:

- `proxy_framework_qualified_for_shadow_use`
- `baseline_only_with_uncertainty_metadata`
- `route_rejected_by_construct_mismatch`
- `blocked_by_missing_spatial_attribution`
- `blocked_by_missing_historical_vintage`
- `data_collection_feasibility_only`

accuracy improvement 또는 operational adoption을 뜻하는 종료상태는 금지한다.

## 7. Evidence grade 계약

evidence score는 construct alignment, official source quality, spatial attribution, temporal/vintage transparency, coverage, cross-proxy convergence, controls, sensitivity의 문서화 수준을 평가한다. target 오차·정확도·유의성을 평가하지 않는다.

공식 공간귀속 부재, 중대한 construct mismatch, current snapshot의 historical 사용, 중대 coverage 결함, negative control과 구분되지 않음 중 하나라도 존재하면 hard veto다. 점수와 관계없이 D/E 또는 해당 blocked/rejected 상태로 제한한다.

## 8. 코드·Verifier 불변식

```text
independent_actual_rows == 0
accuracy_metric_rows == 0
final_cube_modified == false
Phase279_modified == false
all_scenario_shares_sum_to_one == true
nonfinite_shadow_values == 0
negative_shadow_values == 0
current_snapshot_label_preserved == true
confidence_is_accuracy == false
protected_SHA_unchanged == true
```

위 불변식 중 하나라도 실패하면 결과 생성과 Git 마감을 중단한다.
