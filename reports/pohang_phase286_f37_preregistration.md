# 포항 Phase286 F37 fallback 사전등록

- 동결시각: `2026-08-11T10:02:04+09:00`
- Git HEAD: `c49329b4ac904f1c182aa911654bebbcc2782d3a`
- lane: `F37`
- mode: `data_availability_audit_with_discovery_only_if_mapping_passes`
- final cube: `wired_to_final_cube=false`
- 선행 결정: `reports/pohang_experiment_council_decision.md`

## 1. 실험 질문

공식 공공하수처리시설의 실제 유입량·방류량을 시설 소재지가 아닌 공식 하수처리구역/서비스권역에 따라 남구·북구에 배분한 비중이 Phase279의 F37 사업체소재지 매출비중 기준선보다 구조적으로 직접적인 spatial proxy인가?

이 질문은 성능 채택 실험이 아니다. 동일 정의의 독립 F37 매출 actual은 현재 0개이고 2024 포항 actual은 이미 Phase279에서 열려 있다. 따라서 권역 매핑이 성공해 2024 비교를 계산해도 discovery이며, 독립검증·채택·일반화 주장을 하지 않는다.

## 2. 고정 baseline과 알려진 discovery outcome

| 항목 | 고정값 |
| --- | ---: |
| 포항 2024 F37 actual 남구 매출비중 | `0.4917386643122911` |
| Phase279 F37 예측 남구비중 | `0.7595363085149740` |
| Phase279 F37 AE | `26.779764420268293%p` |
| F37 남구 사업체/종사자/매출 | `11 / 180 / 31,190` |
| F37 북구 사업체/종사자/매출 | `17 / 93 / 32,238` |

위 actual은 사전등록 이전에 이미 권위 산출물에 존재했으므로 holdout이 아니다. 후보 사양을 이 수치에 맞춰 변경하지 않는다.

## 3. 원자료·actual·proxy 분류

1. 한국환경공단 `공공하수처리시설 현황` 2015~2024 연도별 CSV
   - 분류: 공식 시설 activity actual, F37 매출에 대해서는 proxy
   - 필수 열: 연도, 시설명, 소재지, 시설용량, 유입하수량, 방류량, 가동개시일, 운영주체, 위탁업체
2. 기후에너지환경부 `하수도통계` 2015~2024
   - 분류: 공식 교차검증 source
3. 포항시 하수처리장 현황과 공식 하수처리구역/관로권역
   - 분류: 남·북구 서비스 귀속 mapping source
4. 포항 2024 사업체조사 F37 구별 매출
   - 분류: discovery sales actual

## 4. 동결한 후보

후보 수는 최대 2개로 제한한다.

### P1 — primary

`service_area_weighted_inflow_share`

```text
south_inflow = Σ_facility inflow_facility × official_service_fraction_to_south
north_inflow = Σ_facility inflow_facility × official_service_fraction_to_north
candidate_south_share = south_inflow / (south_inflow + north_inflow)
```

### P2 — secondary sensitivity

`service_area_weighted_discharge_share`

P1과 같은 공식 권역 분배율을 방류량에 적용한다. P1과 P2 사이에서 2024 actual에 잘 맞는 것을 골라 승자로 선언하지 않는다. P1이 주 결과, P2는 방향 민감도다. blend, 시설용량, 수질, 에너지, 위탁비용은 이번 탐색 예산에서 제외한다.

## 5. 공간 귀속 규칙

1. 시설 소재지를 서비스 권역 대체로 사용하지 않는다.
2. 공식 하수처리구역, 관로 유입권역, 시설별 처리인구/하수배출량 중 하나로 시설별 남·북구 fraction을 산출해야 한다.
3. 여러 구를 공동 서비스하는 시설을 소재지 구에 100% 배분하지 않는다.
4. 권역 도형만 있고 하수 발생 가중치가 없으면, 권역 내 공식 처리인구 또는 주거·비주거 하수발생량 기준을 사전 명세해야 한다. 임의 면적비중은 금지한다.
5. 권역이 없거나 시설별 남·북구 fraction을 근거 있게 산출할 수 없으면 mapping gate를 FAIL하고 candidate share를 산출하지 않는다.

## 6. 데이터 가용성 gate

P1/P2를 계산하려면 다음을 모두 만족해야 한다.

- 2015~2024 연도별 공식 파일 존재, 해시·기준일·공표일 기록
- 포항 시설 필터 및 시설명 신설·통폐합 crosswalk
- 연도·시설별 유입하수량·방류량 비결측, 0, 단위 감사
- 공식 서비스권역→남·북구 fraction 존재
- 각 시설 fraction의 합 1, 음수·비유한값 0
- 2024 외의 동일 정의 F37 구별 매출 actual 존재 여부 별도 기록

다음 중 하나라도 해당하면 F37 independent validation은 `data_unavailable`이다.

- 독립 F37 매출 actual 0개
- 서비스권역 fraction 부재
- 핵심 유량열의 구조적 공란
- 시설 통폐합 또는 단위 변경을 연도간 매핑할 수 없음

## 7. 평가 단위·지표

- 단위: `city-year-sector` composition 1개. 남구·북구를 독립 2표본으로 세지 않음.
- 주 지표: `AE_pp = 100 * abs(candidate_south_share - actual_south_share)`
- 보조: Phase279 대비 `delta_loss_pp`, 최대 악화, 10%p·20%p 초과, share 합, 0/공란/음수, 권역귀속률
- 독립 평가 0개: AE 비교는 discovery table에만 저장, holdout metric은 `not_estimable`
- bootstrap: 독립 도시 3개 미만에서 금지. 이번 실험에서는 실행하지 않음.

## 8. 판정 규칙

| 조건 | 판정 상한 |
| --- | --- |
| 독립 actual 2개 이상 + mapping gate PASS + 성능 gate PASS | 채택 검토 가능 |
| 독립 actual 1개 | 수치가 좋아도 `limited_candidate` |
| 독립 actual 0개 | `data_unavailable_for_independent_validation` |
| mapping gate FAIL | `data_unavailable_for_candidate_mapping` |
| 2024 discovery에서 baseline보다 악화 | 발견 수치로만 기록하고 기각; 사양 변경 금지 |

현재 알려진 상태에서 결정 상한은 `data_unavailable_for_independent_validation`이다. 성능이 아니라 missing evidence로 종료할 수 있는 사전등록된 결론이다.

## 9. 안전·회계·운영 가드

- 연도·시설·후보 key 중복 0
- 남구 share + 북구 share = 1, tolerance `1e-12`
- 음수·비유한값 0
- 분배후 시설 유량합 = 원 시설 유량합, tolerance `1e-9`
- candidate가 승격되지 않아도 Phase283 27개 회계감사 결과 불변
- Phase45·277·282 및 final cube SHA 불변
- `decision.json` 항상 `wired_to_final_cube=false`

## 10. 실행·manifest 계약

Phase286은 다음 4개 스크립으로 evaluation-only를 구현한다.

- `scripts/run_phase286_pohang_f37_data_ingestion.py`
- `scripts/verify_phase286_pohang_f37_data_ingestion.py`
- `scripts/run_phase286_pohang_f37_independent_validation.py`
- `scripts/verify_phase286_pohang_f37_independent_validation.py`

manifest는 최소한 다음을 포함한다.

- preregistration path/hash/time, Git HEAD, dirty-worktree 주의
- raw·mapping·actual·baseline·script SHA-256
- source URL, agency, reference/release/revision/retrieval dates, license, vintage
- row count, columns, encoding, 시설-year coverage·missingness
- candidate IDs, discovery/holdout IDs, independent holdout count
- stable semantic output hash와 실행시각 metadata 분리
- decision, limitations, `wired_to_final_cube=false`

## 11. 즉시 중단 조건

- 시설 소재지 share를 P1/P2로 사용
- 2015~2024 proxy history를 10개 매출 holdout으로 표현
- 2024 discovery를 independent validation으로 표현
- 권역 fraction이 없는데 임의 인구·면적 가중치를 추가
- 유입/방류/blend/용량 중 2024 actual에 잘 맞는 것을 사후 선택
- F37 신호를 F41·F42·다른 업종이나 final cube에 연결

## 12. 사전 예상 종료상태

현재 증거에서 가장 가능성이 높은 결론은 Goal 종료 C이다.

- F41: exact holdout·historical vintage·collection completeness 실패
- F37: 2015~2024 proxy file은 있으나 독립 F37 매출 actual과 공식 구별 서비스 fraction이 현재 미확인

그러나 결론은 실제 source·mapping audit을 실행하고 verifier가 결정 contract를 통과한 후에만 확정한다.
