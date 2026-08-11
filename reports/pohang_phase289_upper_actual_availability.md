# Phase289 상위 actual 가용성 및 통합 registry

## 결론

Checkpoint 1의 값 비열람 metadata 통합 결과는 **`LIMITED — registry와 사전등록 준비만 가능, 수치 outer 평가는 아직 NO-GO`**다. 공식 상위 actual 후보는 존재하지만, 현재 확인된 strict clean confirmatory outer block은 전 축 합계 **0개**다. 원인은 자료 행 부족이 아니라 prior exposure, historical as-of 부재, same-universe parent·suppression·KSIC·가산성 미완료다.

이 문서는 Round 0 A~I·L 메모와 10개 교차검토를 합성했다. 신규 target 값, outer actual 값, prediction 또는 성능 metric은 열거나 계산하지 않았다. 기계 판독 registry는 `data/processed/phase289_upper_actual_registry.csv`이며 정확히 Goal의 25개 열만 사용한다.

## Registry 계약

열 순서는 다음과 같이 고정했다.

```text
axis, source_id, institution, dataset_name, target_variable,
actual_or_proxy, geography_parent, geography_child, industry_parent,
industry_child, period_parent, period_child, reference_start, reference_end,
release_date, revision_date, historical_vintage, ksic_revision, coverage,
suppression_rule, available_at_prediction_time, raw_path, sha256,
use_decision, limitation
```

`actual_or_proxy`의 `OFFICIAL_ACTUAL_OWN_ESTIMAND`는 그 변수가 자기 정의에서 actual이라는 뜻이지 fine GVA/매출 actual이라는 뜻이 아니다. 사업체·종사자는 자체 actual이면서 GVA/매출에는 proxy다. compiled GRDP/GRVA도 공식 estimand actual이나 직접 census 관측과 동일하지 않으며 편제지표 순환성 감사를 요구한다.

raw가 아직 없거나 canonical digest가 없으면 `RAW_NOT_CAPTURED`, `SHA256_NOT_CAPTURED`, `SHA256_NOT_CAPTURED_FOR_RAW_DIRECTORY`를 보존했다. 존재하지 않는 source에는 `NOT_APPLICABLE_NO_SOURCE`를 썼다. 이 token을 빈 문자열이나 임의 64자리 hash로 대체하면 안 된다.

## Source별 판정

| source_id | 축·construct | 확인된 물리 자료 | clean outer | 현재 사용 판정 |
| --- | --- | --- | ---: | --- |
| `S_KOSIS_MMS_KSIC10_2020_2022` | 시도→시군구, 10인 이상 제조업 출하액 | 공식 bulk archive 가용성만 확인; Phase289 raw 미확보 | 0 confirmed | `GO_PREREGISTRATION_ONLY` |
| `S_KOSIS_PROVINCIAL_SIGUNGU_NOMINAL_GRDP_2020_2022` | 시도→시군구, 명목 GVA | schema metadata만 로컬 확인; 실행 raw 미확보 | 0 | `LIMITED_RETROSPECTIVE_ONLY` |
| `S_POHANG_EMD_BUSINESS_EMPLOYMENT_2023` | 포항→29 EMD, 사업체·종사자 | raw ZIP과 SHA 있음 | 0 | `DISCOVERY_ONLY` |
| `S_POHANG_GENERAL_GU_SALES_2024` | 포항→남·북구, 매출 | raw ZIP과 SHA 있음 | 0 | `DISCOVERY_ONLY` |
| `I_POHANG_MMS_VALUE_ADDED_2020_2024` | 제조업→중분류, 조사 부가가치 | raw chunk directory와 processed derivative 있음 | 0 | `LIMITED_RETROSPECTIVE_ONLY` |
| `T_MODS_SIDO_QUARTERLY_REAL_GRDP_2015_2025` | 연→분기, 실질 GRDP | official current XLSX와 SHA 있음 | 0 | `LIMITED_RETROSPECTIVE_ONLY` |
| `J_SI_SIGUNGU_REAL_GRVA_2019_2023` | 공간×산업, 실질 GRVA | current API bundle과 SHA 있음 | 0 | `BLOCKED_PENDING_ADDITIVITY` |
| `J_IT_MODS_SIDO_ACTIVITY_QUARTERLY_REAL_GRDP_2015_2025` | 산업×시간 same-cell panel | temporal XLSX 재사용 | 0 | `LIMITED_RETROSPECTIVE_ONLY` |
| `J_ST_NO_OFFICIAL_SIGUNGU_INDUSTRY_QUARTERLY_ACTUAL` | 공간×시간 | 공식 동일정의 source 미확인 | 0 | `BLOCKED_NOT_AVAILABLE` |
| `J_SIT_NO_FINE_OR_UPPER_3AXIS_OFFICIAL_ACTUAL` | 공간×산업×시간 | 공식 동일정의 source 미확인 | 0 | `BLOCKED_NOT_AVAILABLE` |

동일 XLSX를 쓰는 T와 J-IT는 source_id가 다르더라도 독립 evidence 두 건이 아니다. 이는 같은 물리 source의 축별 사용 view다. S-MMS 출하액과 조사 부가가치도 같은 survey lineage이므로 독립 triangulation으로 세지 않는다.

## 축별 hard gate

### 공간축

- `S-MMS`는 동일 표·산업·연도의 시도 parent와 시군구 child를 제공하는 가장 직접적인 공간 schema다. 그러나 Phase289 raw/SHA, suppression 규칙, local-unit geography codebook, boundary/code crosswalk, same-survey 동시항목 cutoff, prior exposure가 아직 닫히지 않았다.
- 출하액은 shipment estimand의 official actual이다. GVA·매출 actual로 승격하지 않는다. GVA route를 택하면 조사 부가가치 또는 명목 GRDP를 별도 criterion으로 preregister해야 한다.
- `S-GRDP`는 GVA construct에 가깝지만 시도별 compiled estimate이며 current revised snapshot이다. 작성기관의 allocation key와 후보 feature가 겹치면 독립 예측이 아니라 편제공식 재현일 수 있다.
- 포항의 남·북구는 일반구다. 광역시 자치구 GRDP 존재를 포항 일반구 actual로 전용할 수 없다. 현재 시군구→일반구 route는 NO-GO다.
- boundary gate는 기준연도 KOSIS parent/child code, 자치구/일반구 유형, MOIS/KOSTAT crosswalk, child coverage·중복 0을 동결해야 한다. suppression을 0으로 채우거나 parent residual로 복원하면 즉시 veto다.

### 산업축

- 포항 `DT_1FS1101` 부가가치는 10인 이상 조사 모집단의 actual이나 전 기간이 Phase5~9·109·269~275에 노출됐다. clean outer는 0이다.
- 로컬 derivative에는 same-universe official 제조업 parent row가 없다. 관측 child 합은 allocation counterfactual parent일 뿐 official parent hard gate를 충족하지 않는다.
- `X` suppression, 전체 fixed child universe, 기타·미분류 mass, parent closure가 값 비열람 규칙으로 닫혀야 한다. prior discovery의 양수 complete-case 16개를 confirmatory universe로 재사용할 수 없다.
- 2024는 해당 KOSIS 표의 공식 KSIC revision과 10↔11 lossless common aggregate가 확인되기 전 primary에서 제외한다. one-to-many를 임의 weight로 나누지 않는다.
- target-year 사업체·종사자가 GVA와 co-release라면 ex-ante feature가 아니다. prediction cutoff 전에 공개된 historical byte 또는 lag만 허용한다.

### 시간축

- official 시도×광역활동×분기 실질 GRDP 수준은 존재한다. 다만 2015~2025 history 전체가 하나의 2026Q1 latest/revised vintage이며, 여러 historical vintage가 아니다.
- 같은 workbook universe가 Phase209·211·232·233 및 전국 장기검증에 노출됐다. latest-revised 구조 재분석만 가능하고 pristine confirmatory 또는 real-time rolling-origin 주장은 금지한다.
- first-release PDF의 성장률·기여도와 XLSX 수준액은 다른 measure다. 같은 변수의 revision pair로 join할 수 없다.
- 14개 비중복 광역활동만 primary universe로 동결한다. 시장가격 총량과 서비스업 상위집계를 세부 활동과 함께 독립 cell로 세지 않으며, 실질 연쇄 component 합을 총 GRDP에 강제하지 않는다.
- proportional Denton을 primary baseline으로 고정하고, target 시도를 포함하거나 criterion과 동시공표된 전국 aggregate는 strict feature가 아니라 negative control이다.

### Pairwise와 3축

- 공간×산업은 시군구 GRVA current bundle에서 schema상 가능하지만, 실질 연쇄 가산성·compiled-source 순환성·prior exposure 때문에 현재 numeric BLOCKED다. 명목 additive table을 확보하면 별도 route로 재판정한다.
- 산업×시간은 시도×광역활동×분기 official cell이 있으므로 latest-revised retrospective stress test는 가능하다. 이는 broad activity별 quarter shape이지 중분류→소분류 산업배분 PASS가 아니다.
- 공간×시간의 시군구×산업×분기 actual, 그리고 공간×산업×시간의 동일정의 3축 actual은 확인되지 않았다. model-derived Phase22 cube나 reconciled prediction을 actual로 사용할 수 없다.
- pairwise 결과를 더해 full 3축 성능으로 만들 수 없다. 같은 physical source의 여러 view도 독립 evidence 수를 늘리지 않는다.

## Clean outer count와 prior exposure

| 축 | retrospective reference blocks | strict clean confirmatory blocks | 근거 |
| --- | ---: | ---: | --- |
| 공간 S-MMS | schema상 2020~2022 3개 연도 | 0 confirmed | raw 미확보·prior exposure audit·suppression/code gate 미완료 |
| 공간 S-GRDP | 2020~2022 공통 후보 | 0 | Phase19 source-family exposure; current revised |
| 포항 EMD/일반구 | 각 1개 연도 | 0 | Phase278/279/285 discovery exposure |
| 산업 I | 2020~2024 reference coverage | 0 | Phase5~9·109·269~275 exposure; official parent/vintage 미완료 |
| 시간 T | 2015~2025 reference coverage | 0 | whole workbook prior exposure; single latest vintage |
| pairwise/joint | 일부 retrospective cell 존재 | 0 | prior exposure·비가산성 또는 source 부재 |

`reference year 수`, `parent composition 수`, `child row 수`, bootstrap 2,000회는 clean outer 수가 아니다. confirmatory outer는 최소 block 단위 exposure ledger, historical predictor availability, chronological train 가능성, preregistration 전 value access 0을 모두 만족해야 한다. 현 registry에는 이를 입증한 행이 없다.

## Current/latest와 historical as-of

| 상태 | 의미 | 현재 해당 source |
| --- | --- | --- |
| `PARTIAL_YEAR_ARCHIVE_FIRST_RELEASE_UNPROVEN` | 연도 파일은 있으나 최초공표·revision chain이 증명되지 않음 | S-MMS 후보 |
| `CURRENT_REVISED_NO_HISTORICAL_AS_OF` | 현재 API/file의 과거 값만 있고 당시 byte 없음 | S-GRDP, 산업 I, J-SI |
| `CURRENT_FILE_RELEASE_HISTORY_UNKNOWN` | 원문은 있으나 공식 게시·교체 sidecar 없음 | 포항 2023/2024 사업체조사 |
| `LATEST_REVISED_SINGLE_VINTAGE` | 긴 reference history가 단일 최신 공표본에 들어 있음 | T, J-IT |

latest/revised actual은 retrospective criterion으로 사용할 수 있다. 그러나 그 파일의 lag·동시항목이나 current indicator를 과거 prediction-time feature로 쓰면 안 된다. strict track에서는 각 predictor의 실제 `available_from <= cutoff`와 historical byte를 입증해야 한다. 현재 strict historical-as-of track은 모든 축에서 BLOCKED다.

## 5% claim 상태

현재 허용되는 5% 성능 주장은 **없다**.

- fine 읍면동×소분류×월 GVA/매출 actual이 없으므로 fine WMAPE·MAE 또는 평균 5% 주장은 항상 NO-GO다.
- 상위 analog에서도 clean confirmatory outer가 0이고 outer value가 봉인된 상태이므로 5% point estimate를 생성하지 않는다.
- 이후 수치평가가 허용되더라도 채택 primary는 Goal의 pooled child-value WMAPE 상대개선이고, 5%는 `macro parent-block WMAPE <= 5.00`와 `pooled WMAPE <= 5.00`의 별도 절대 co-gate다.
- 3~4개 독립 outer cluster는 `5pct_point_estimate_limited_support`까지만, 5개 이상과 `P(M<=5%)>=0.80`, `P(candidate better)>=0.80`을 만족해야 `upper_analog_5pct_supported`를 쓸 수 있다.
- 5% 이하이나 baseline보다 나쁘면 채택하지 않고, baseline을 개선했으나 5%를 넘으면 `improved_but_5pct_not_met`로 분리한다. 축·construct 사이의 5%를 평균내지 않는다.

## Sol 입력 요약

Sol에는 다음 상태만 전달한다.

1. **수치실험 현재 NO-GO.** registry 작성은 완료했지만 Sol route lock, block-level exposure ledger, exact raw/SHA, suppression·code·parent·vintage gate와 canonical preregistration hash가 없다.
2. **공간 후보는 construct별로 분리.** `S-MMS-shipment`, `S-MMS-survey-VA`, `S-GRDP-nominal-GVA`를 서로 다른 criterion으로 등록하고 actual을 본 뒤 primary를 바꾸지 않는다. S-MMS 단독 transfer 상한은 `manufacturing-only`다.
3. **산업 기존 panel은 retrospective development-only.** strict promotion은 clean outer 0과 same-universe official parent 부재로 막힌다. 새 historical source가 있어도 value 무열람·chronological train·historical feature vintage·suppression closure가 모두 필요하다.
4. **시간은 최대 한 번의 latest-revised registered reuse.** primary baseline은 proportional Denton이며 strict real-time track은 `NOT_ESTIMABLE_NO_HISTORICAL_VINTAGE`로 닫는다.
5. **joint route는 지금 선택하지 않음.** J-SI는 additivity audit 전 BLOCKED, J-IT는 prior-exposed broad-activity quarter-shape stress test뿐, J-ST/J-SIT는 source 부재다.
6. **실행 전 one-shot lock.** 축별 primary baseline 1개, candidate 최대 1개, fine-available feature만, parent-cluster split/bootstrap, negative controls, zero/suppression, pre/post reconciliation, stopping rule을 outer 값 개봉 전에 동결한다.
7. **claim 상한 유지.** 어떤 상위 PASS도 최대 `criterion-specific upper-resolution transfer candidate`다. 최소 2축 PASS와 available joint PASS가 없으면 fine shadow를 만들지 않고 final cube는 변경하지 않는다.

## 검증 결과

값 비열람 verifier를 실행한 결과는 `PASS`다.

- CSV 10행, exact 25개 열, 고정 순서, 필수값 누락 0;
- `axis`, `actual_or_proxy`, `historical_vintage`, `available_at_prediction_time`, `use_decision` enum 위반 0;
- duplicate `source_id` 0;
- 실제 파일 64자리 lowercase SHA 5행을 독립 재계산해 5/5 일치;
- 미확정 hash는 승인된 `SHA256_NOT_*` status token으로만 보존;
- 중복 physical hash group은 T/J-IT 한 그룹뿐이며 보고서와 limitation에 shared-source view로 명시;
- `NOT_AVAILABLE` 행은 `NOT_APPLICABLE_NO_SOURCE`와 `BLOCKED_NOT_AVAILABLE`을 함께 사용;
- trailing whitespace, malformed CSV, missing final newline, scoped diff 오류 0.

이 계약을 통과한 뒤에도 registry PASS는 모델 실행 승인이나 actual 성능 PASS가 아니다.
