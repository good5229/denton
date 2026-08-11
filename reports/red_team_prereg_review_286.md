# Phase286 F37 사전등록 red-team 검토

검토일: 2026-08-11
검토 대상: 독립검증 실행 전 F37 fallback 사전등록·ingestion·mapping gate
최종 verdict: **APPROVE_AUDIT_ONLY_FAIL_CLOSED / REJECT_INDEPENDENT_VALIDATION**

## 1. 판정 요약

Phase286은 성능 실험으로 승인하지 않는다. 현재 독립 F37 매출 actual은 0개이고, 2024 포항 actual은 사전등록 전에 이미 노출됐으며, 14개 포항 처리시설 모두 공식 남구·북구 service-area fraction이 비어 있다. 따라서 P1 유입량 share와 P2 방류량 share를 계산할 근거가 없다.

다만 현재 ingestion은 다음을 fail-closed로 기록하고 있어 **데이터부재 증거를 완결하는 audit-only 실행**은 승인한다.

- 2015~2024 공식 원파일 10개와 해시를 보존함
- 포항 124 facility-year, 14개 canonical facility를 정규화함
- 시설 소재지를 서비스권역으로 사용하지 않음
- 모든 service fraction을 공란으로 보존함
- 모든 mapping row를 `FAIL`로 기록함
- `candidate_share_computed=false`
- `independent_holdout_count=0`
- `decision=data_unavailable_for_candidate_mapping`
- `wired_to_final_cube=false`

승인은 experiment_worker가 `predictions/metrics/decision`을 **수치 없이 data-unavailable로 봉인하는 범위에만** 적용된다. 후보값, 발견오차, 개선폭, 순위, bootstrap 또는 final cube 연결을 생성하는 순간 승인은 무효다.

## 2. 직접 확인한 권위 증거

### council·사전등록

- [실험위원회 결정](pohang_experiment_council_decision.md)은 F41을 가용성 FAIL로 판정하고 Goal의 단 한 번 fallback 규칙에 따라 F37 감사로 전환했다.
- [F37 사전등록](pohang_phase286_f37_preregistration.md)은 mode를 `data_availability_audit_with_discovery_only_if_mapping_passes`로 고정하고 final cube를 `wired_to_final_cube=false`로 선언한다.
- 사전등록은 2024 F37 actual 남구 매출비중 `0.4917386643`, Phase279 예측 `0.7595363085`, AE `26.77976442%p`가 이미 알려진 discovery outcome임을 숨기지 않는다.
- independent holdout은 0이며, 사전등록의 현재 판정 상한은 `data_unavailable_for_independent_validation`이다.

### agent 근거

- `official_data_scout`는 2015~2024 유입·방류량이 공식 activity actual이지만 F37 매출에는 proxy이고, 시설 소재지와 서비스권역이 다를 수 있음을 명시했다.
- `methodology_auditor`는 두 구가 두 독립표본이 아니라 하나의 composition이며, 독립 actual이 없으면 모델링을 중단해야 한다고 했다.
- `comparison_city_scout`는 F41에서 exact 비교도시 actual이 0임을 확인했고, partial-match 자료를 outcome처럼 쓰는 정의누수를 경고했다. 같은 원칙은 F37에도 적용된다.
- `codebase_mapper`는 evaluation-only phase가 Phase45·277·282를 수정하지 않고 `wired_to_final_cube=false`를 유지해야 한다고 했다.
- `construction_domain_reviewer`의 수행지 원칙과 동일하게, F37에서도 시설 주소가 아니라 실제 서비스 발생 권역이 공간귀속 기준이어야 한다.

### ingestion·manifest·mapping

- [ingestion runner](../scripts/run_phase286_pohang_f37_data_ingestion.py)는 10개 원파일의 SHA-256을 고정값과 비교하고, hash 불일치·포항 0행·필수열 부재·facility-year 중복을 hard fail한다.
- 2015~2024 원파일은 10개 모두 해시가 일치했고, 포항 처리시설은 124 facility-year·14 facility로 정규화됐다.
- 2015·2016은 명시적 `방류량` 열이 없어 `처리량`을 별도 필드로 보존하며 P2 방류량으로 대체하지 않는다.
- 대부분 연도의 유량 단위는 raw header에서 명시되지 않았고 2018만 톤/일이 명시됐다. 현재는 계산을 하지 않으므로 이 불확실성이 결과값으로 전파되지 않았다.
- [mapping audit](../data/processed/phase286_pohang_f37/mapping_audit.csv)의 14행 모두 `service_fraction_south`, `service_fraction_north`, `fraction_sum`이 공란이고 `mapping_gate=FAIL`, `candidate_share_computed=false`, `forbidden_facility_location_shortcut_applied=false`다.
- [execution manifest](../data/processed/phase286_pohang_f37/execution_manifest.json)는 `candidate_outputs_created=false`, `holdout_ids=[]`, `independent_holdout_count=0`, `mapping.official_service_fraction_available=false`를 명시한다.
- preregistration, council, ingestion, verifier, Phase279 actual artifact, 세 output의 현재 SHA-256은 manifest 값과 일치했다.
- ingestion verifier 실행 결과는 `service_area_gate=FAIL location_shortcut=false candidate_share=none final_cube=false`로 PASS했다. 이는 후보 성능 PASS가 아니라 **fail-closed contract PASS**다.

## 3. 데이터·결과 누수 공격

### 2024 actual은 이미 노출됨

2024 F37 actual과 Phase279 오차는 이미 Phase279·Phase285·사전등록에 명시돼 있다. 그러므로 다음 행위는 모두 결과누수다.

- service-area fraction 후보를 여러 개 만든 뒤 2024 actual에 잘 맞는 fraction을 선택
- 시설 소재지, 처리인구, 면적, 인구, 시설용량 중 2024 오차가 가장 작은 귀속기준을 선택
- P1/P2/blend 가운데 2024에서 가장 잘 맞는 것을 채택
- 2015~2024 activity 시계열 중 2024 매출과 가까운 연도·window를 선택
- 2024 비교값을 독립검증, backtest, holdout, out-of-sample이라고 표기

사전등록이 P1을 primary, P2를 sensitivity로 고정한 것은 후보 탐색을 제한하지만, **service fraction이 없으므로 현재는 둘 다 계산할 수 없다.** 사전 후보명 존재를 candidate availability로 오해하면 안 된다.

### proxy history는 outcome history가 아님

2015~2024의 10개 연파일은 시설 activity의 annual vintage다. 10개 F37 매출 actual 또는 10개 독립 holdout이 아니다. 다음 count는 고정돼야 한다.

```text
proxy/activity years = 10
independent F37 sales-actual years = 0
known discovery sales-actual years = 1 (2024)
```

facility-year 124행을 표본 수 124로 세거나, 10개 연도를 10개 performance observations로 세는 것도 금지한다.

### 서비스권역 검색 결과의 과잉주장

mapping audit는 포항시 시설 페이지와 하수도정비기본계획 관련 공고를 근거로 공식 남·북구 fraction을 확보하지 못했다고 기록한다. 그러나 HTML/공고의 로컬 snapshot·해시와 전체 검색로그가 mapping CSV에 포함된 것은 아니다. 따라서 허용되는 문구는 다음과 같다.

- `감사한 공식 공개·로컬 경로에서 시설별 남·북구 서비스 fraction을 확보하지 못했다.`

다음 문구는 증거를 초과한다.

- `공식 서비스권역 자료는 존재하지 않는다.`
- `어떤 기관에도 남·북구 분배자료가 없다.`

Goal 종료를 위한 데이터부재 보고에는 검색기관·질의·접근장애·필요한 미공개 열과 재개조건을 별도로 남겨야 한다.

## 4. service-area fraction 부재 판정

현재 mapping gate는 명백히 FAIL이다.

- 14/14 facility에서 south/north fraction 공란
- fraction sum 검증 불가
- 구별 처리인구·하수발생량·관로 유입량 없음
- 포항 본처리장 등 공동 서비스 가능 시설의 권역배분 근거 없음
- `연일부조`, 일부 청하 시설은 facility-location district 자체도 `unknown` 이력 포함

따라서 service-area-weighted numerator와 denominator를 만들 수 없다. P1/P2의 수학식이 사전등록돼 있어도 입력 fraction이 없으므로 `candidate_south_share`는 undefined다. 0, 0.5, 시설소재지 indicator, 인구비중 같은 대체값을 채우면 안 된다.

서비스 fraction이 추후 확보되더라도 다음을 먼저 만족해야 한다.

1. 시설×연도별 fraction의 공식 기준일과 source hash
2. south+north=1, 음수·비유한값 0
3. 공동처리·역외유입·위탁처리·관로변경·신설통폐합 반영
4. 권역 도형만 있을 때 공식 처리인구 또는 하수발생량 가중치
5. 2024 actual을 보지 않고 고정한 mapping rule

## 5. facility-location shortcut 금지

시설 소재지는 처리시설이 놓인 주소일 뿐 하수가 발생한 서비스권역이 아니다. 특히 대형 본처리장은 소재지와 다른 구의 관로를 받을 수 있다. 그러므로 다음 구현은 즉시 veto한다.

```text
service_fraction_south = 1 if facility_location_district == "남구" else 0
service_fraction_north = 1 - service_fraction_south
```

동일하게 `admin_area`, 운영주체 주소, 위탁업체 주소, 방류수역, 시설명에 포함된 읍면동을 service fraction 대체로 쓰는 것도 금지한다.

현재 runner는 `facility_location_only_not_service_area=true`를 보존하고, location은 audit field로만 유지한다. verifier도 location shortcut 미적용과 빈 fraction을 강제하므로 현 상태는 안전하다.

## 6. P1/P2 계산 금지

mapping gate FAIL과 independent holdout 0이 동시에 확인됐으므로 experiment_worker는 아래를 계산하면 안 된다.

- P1 `service_area_weighted_inflow_share`
- P2 `service_area_weighted_discharge_share`
- 시설소재지 기반 pseudo-P1/P2
- P1/P2 blend 또는 capacity fallback
- 2024 candidate AE·delta loss·improvement
- 2015~2024 연도별 candidate share 추이
- bootstrap, confidence interval, ranking

2015·2016은 명시적 방류량 열조차 없으므로 `treated_volume`을 P2로 자동 대체하는 것도 금지한다. 대부분 연도에서 유량 단위가 header에 명시되지 않아 연도간 수준 비교 역시 별도 정의 검증 전에는 금지한다.

## 7. 독립 holdout=0의 의미

`independent_holdout_count=0`은 표본이 작다는 뜻이 아니라 **정확도 평가가 정의되지 않는다**는 뜻이다.

- Phase279 baseline과 candidate의 paired loss 없음
- performance metric 없음
- 채택·limited candidate 판정 불가
- 개선·악화 표현 불가
- bootstrap·유의성·일반화 주장 불가

따라서 Phase286의 종료판정은 후보 성능 기각이 아니라 `data_unavailable_for_candidate_mapping` 및 `data_unavailable_for_independent_validation`이다. P1/P2가 나쁘다고 판정하는 것도, 좋다고 판정하는 것도 현재 증거로는 불가능하다.

## 8. experiment_worker에 승인하는 정확한 실행 범위

### 승인

experiment_worker는 ingestion manifest만 읽어 다음 fail-closed 산출물을 만들 수 있다.

1. `predictions.csv`
   - header only
   - data row 0
   - candidate·actual·baseline 숫자 없음
2. `metrics.csv`
   - 권장안: `metric_id=F37_independent_validation`, `status=not_estimable`, `value` 공란인 상태행 1개
   - 또는 header only 0행
   - AE, delta, WAPE, CI 숫자 없음
3. `decision.json`
   - `decision=data_unavailable_for_candidate_mapping`
   - `secondary_decision=data_unavailable_for_independent_validation`
   - `mapping_gate=FAIL`
   - `independent_holdout_count=0`
   - `candidate_share_computed=false`
   - `candidate_prediction_rows=0`
   - `metric_numeric_value_count=0`
   - `facility_location_shortcut_applied=false`
   - `wired_to_final_cube=false`
   - source/mapping/preregistration hash 참조
4. 최종 보고서
   - data availability audit 결과만 기술
   - 2024 actual은 known discovery로만 표시
   - 개선 수치·후보 순위 없음
   - 필요한 재개 데이터 사양과 검색한 공식 경로 기록

validation runner는 가능하면 `execution_manifest.json`의 FAIL 상태와 holdout 0을 확인한 즉시 종료분기로 들어가야 한다. normalized 유입·방류 수치나 Phase279 actual 파일을 읽을 필요가 없다.

### 불승인

- predictions에 discovery 2024 또는 proxy-year 행 생성
- metrics에 baseline AE `26.779...`를 validation metric으로 반복 기록
- candidate share를 NaN 대신 0·0.5·location share로 대체
- decision을 `reject_candidate` 또는 `limited_candidate`로 기록
- P1/P2 중 하나를 primary winner로 승격
- Phase277 registry, Phase282 release bundle, Phase45 cube 수정

## 9. final cube 미연결 검토

현재 evidence는 final cube 미연결과 일치한다.

- manifest와 semantic payload 모두 `wired_to_final_cube=false`
- candidate output 자체가 없음
- Phase286 디렉터리에는 source audit, normalized facility-year, mapping audit, execution manifest만 존재
- ingestion verifier는 filename에 prediction/candidate_share/final_cube가 포함된 output이 없음을 검사함
- Phase45·277·282 관련 guarded artifact의 현재 SHA-256이 manifest와 일치함
- runner에는 해당 최종 산출물을 쓰는 명시적 경로가 없음

단, guarded hash는 runner 실행 중 현재 파일을 읽어 manifest에 기록한 값이므로 그 자체만으로 과거 pre-run 상태까지 증명하지는 않는다. experiment_worker는 이 hash bundle을 input precondition으로 읽고 실행 전후 동일성을 다시 검사해야 한다. 하나라도 달라지면 decision 파일 외 산출물을 폐기하고 중단한다.

## 10. verifier 보완 요구

ingestion verifier는 현 fail-closed mapping을 잘 강제하지만 다음은 experiment-worker verifier에서 추가해야 한다.

- preregistration·council·baseline artifact SHA가 manifest와 일치
- predictions row count 0
- candidate prediction row count 0
- metrics numeric value count 0
- `independent_holdout_count=0`
- decision이 data-unavailable 두 상태 중 하나이며 reject/adopt/limited가 아님
- facility-location shortcut 코드·결과 없음
- normalized file의 service fraction은 계속 공란
- P1/P2 식이 실행되지 않았음
- Phase45·277·282 guarded hash pre/post 동일
- `wired_to_final_cube=false`

현 verifier의 PASS를 “서비스권역 매핑 성공”이나 “F37 예측 성능 PASS”라고 표현하면 안 된다. 정확한 표현은 `ingestion provenance and fail-closed mapping contract PASS`다.

## 11. 즉시 veto 조건

- 공식 service fraction 없이 후보 share 또는 구별 유량을 계산함
- 시설 소재지·행정구역·시설명으로 service fraction을 대체함
- 2024 actual을 holdout 또는 external validation으로 사용함
- 2015~2024 activity를 10개 sales holdout으로 셈
- 처리량을 매출/GVA actual이라고 부름
- P1/P2/용량/blend 중 결과가 좋은 경로를 선택함
- 독립 holdout 0인데 metric·bootstrap·성능결론을 생성함
- `reject`, `limited_candidate`, `adopt` 중 하나로 성능판정함
- F37 신호를 다른 산업 또는 final cube에 연결함
- Phase45·277·282 hash가 변함

## 12. verdict

### 승인

**APPROVE_AUDIT_ONLY_FAIL_CLOSED**

승인 범위는 다음 한 문장으로 제한한다.

> Experiment worker may only convert the verified mapping failure and zero-holdout state into empty predictions, non-estimable metrics, and a `data_unavailable` decision; it may not compute P1/P2 or any performance number.

### 기각

**REJECT_INDEPENDENT_VALIDATION / REJECT_CANDIDATE_COMPUTATION / REJECT_CUBE_WIRING**

현재 Phase286에서 검증 가능한 것은 공식 시설자료의 존재와 서비스 fraction의 공개·로컬 감사 실패뿐이다. F37 후보의 정확도, 우월성, 안정성은 검증되지 않았고 평가 자체가 정의되지 않는다.

## 13. 재개 조건

다음 중 하나가 아니라 모두 필요하다.

1. 시설×연도별 남·북구 공식 service fraction 또는 이를 계산할 공식 처리구역·처리인구·하수발생량
2. 시설 신설·통폐합·관로변경·공동처리·역외유입 crosswalk
3. 유입·방류 단위와 2015·2016 discharge semantics의 공식 정의
4. 2024 discovery와 분리된 동일 정의 구×F37 매출 actual 최소 1개
5. 실제 수치를 열기 전에 동결·해시된 새 mapping/validation preregistration

독립 actual이 1개만 생기면 판정 상한은 limited candidate이고, 운영 채택을 검토하려면 최소 2개 독립 평가단위와 모든 안전 gate가 필요하다.
