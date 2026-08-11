# 포항 산업활력 직접지표 실험 인계서 — Phase286 이후

갱신일: 2026-08-11
현재 종료상태: **Goal 종료 C — F41·F37 모두 독립검증 불가**
최종 red-team: `blocked_by_missing_evidence`
운영 반영: `wired_to_final_cube=false`

## 1. 현재 실험 목적

포항시 산업활력 추정의 고오차 업종을 대상으로 사업체수·종사자수보다 경제활동에 더 직접적인 공식 지표가 남구·북구 매출비중을 개선하는지, 과거 actual을 이용한 독립 backtest로 검증하는 것이 목적이다. 이번 bounded experiment의 기본 대상은 F41 종합건설이었고, F41 독립검증이 구조적으로 불가능할 때만 F37 하수·폐수·분뇨처리로 한 번 전환하도록 사전 제한했다.

정확도 개선을 주장하려면 후보를 발견한 actual과 다른 최소 2개 독립 city-year 평가단위, Phase279와 같은 모집단·정의, 사전 동결된 후보, 최대악화·고오차 셀·negative control·회계 gate, red-team 승인이 모두 필요하다. 이 조건이 없으면 운영 큐브에 연결하지 않는다.

## 2. 고정 기준선과 운영 상태

| 평가축 | 권위 기준선 | 현재 역할 |
| --- | ---: | --- |
| 시 산업 중분류 구조 | Phase44/45 MAE `8.4941%p` | 운영 앵커 |
| 읍면동×중분류 공간구조 | Phase278 MAE `2.8744%p` | 운영 공간비중 |
| 남구·북구 중분류 매출구조 | Phase279 MAE `8.8019%p` | 검증축 |
| 다해상도 회계 최대오차 | `4.657e-10` 이하 | 무결성 gate, 정확도 근거 아님 |

Phase273 제조업 결합신호와 Phase275/276 C23 시멘트 신호는 제한후보이며 최종 큐브 연결은 0건이다. Phase286도 후보값 자체를 만들지 않았으므로 registry·release bundle·final cube를 변경하지 않았다.

## 3. F41에서 수행한 일과 결론

### 3.1 발견 배경

- Phase279 F41 남구비중 AE: `22.712%p`
- 2023 건축허가 연면적을 이용한 2024 발견값 AE: 기존 보고 `7.169%p`
- F42 Phase279 AE: `0.415%p`

2024 F41 actual을 본 뒤 후보 source와 사양을 탐색했으므로 `7.169%p`는 처음부터 discovery evidence일 뿐 holdout 성과가 아니었다.

### 3.2 새로 발견한 치명적 입력 결함

Phase52 BuildingHUB 수집기는 `numOfRows=1000`을 요청했지만 실제 API 응답은 page당 100행이었다. 코드는 page 수를 `ceil(total_count/1000)`으로 계산해 대부분의 page를 받지 않았다.

| 지역 | API total_count | 수신행 | coverage |
| --- | ---: | ---: | ---: |
| 포항 전체 | 73,008 | 23,276 | 31.88% |
| 남구 | 42,910 | 10,494 | 24.46% |
| 북구 | 30,098 | 12,782 | 42.47% |

남·북구 누락률도 달라 공간비중이 편향될 수 있다. 따라서 Phase285의 허가 816건, 남구 share, `7.169%p`, top-project/LOO 수치를 성능 증거에서 폐기했다. 기존 Phase52 verifier는 `received_rows == total_count`를 강제하지 않아 불완전 수집을 잡지 못했다.

### 3.3 독립검증 gate 결과

- 포항 남·북구×중분류 매출 actual: 2024 한 해만 확정, 이미 discovery에 사용됨.
- 동일 정의 일반구×F41 매출 actual 비교도시: 확인 0곳.
- KOSIS 2015 경제총조사 표는 partial-match 재개 경로이나 일반구 F41 셀, 비밀보호, KSIC9→10/11, 모집단·매출정의 동등성이 미확정.
- BuildingHUB: 수행지 주소는 있으나 current snapshot이고 historical vintage가 없음.
- F41은 건축과 토목을 함께 포함하지만 BuildingHUB는 토목·당해연도 기성액을 포괄하지 않음.
- outcome은 사업체 소재지 매출이고 proxy는 공사 수행지 활동이라 estimand가 다름.
- Phase279는 포항 2개 구의 binary share 모형이어서 수원·고양·용인처럼 3~4개 구인 도시에는 그대로 이식할 수 없음.

위원회 점수는 `8/100`, F41 availability `FAIL`이었다. F41 성능 모델링은 중단했고 Goal 규칙에 따라 F37로 한 번만 전환했다.

## 4. F37에서 수행한 일과 결론

### 4.1 공식 자료 적재

한국환경공단 공공하수처리시설 현황의 2015~2024 공식 CSV 10개를 원문 바이트·원파일명으로 보존했다. source audit에는 기준연도, 등록일, UUID/attachment ID, 공식 download URL, MIME, encoding, byte size, SHA-256을 기록했다.

- 전국 연파일: 10개
- 포항 정규화: 124 facility-year
- canonical facility crosswalk: 14개
- 2015~2016: 명시적 `방류량`이 아니라 `처리량`
- 유량 단위: 2018 raw header는 명시, 대부분 연도는 원헤더에서 미명시

### 4.2 사전등록 후보

- P1: 공식 시설별 남·북구 서비스 fraction으로 가중한 유입하수량 share
- P2: 같은 fraction으로 가중한 방류량 share, 방향 민감도 전용

시설 소재지, 시설용량, 인구·면적 임의가중, blend는 금지했다. 2024 F37 actual은 이미 노출된 discovery라 후보 선택·검증에 다시 쓰지 않았다.

### 4.3 mapping 실패

감사한 포항시·공식 공개자료에서는 14개 시설 각각의 남구·북구 서비스 fraction을 확보하지 못했다. 시설 주소는 처리장이 있는 곳일 뿐 하수가 발생한 서비스권역이 아니며, 대형 본처리장은 구 경계를 넘는 관로를 받을 수 있다.

- 14/14 facility: `mapping_gate=FAIL`
- south/north fraction: 전부 공란
- facility-location shortcut: false
- candidate share: 미생성
- 독립 F37 매출 holdout: 0

따라서 predictions는 header-only 0행, metrics는 숫자값 없는 `not_estimable` 1행, decision은 `data_unavailable_for_candidate_mapping` 및 `data_unavailable_for_independent_validation`로 봉인했다.

## 5. 이번 실험에서 개선된 바

예측 MAE는 개선됐다고 말할 수 없다. 대신 연구·운영 품질은 다음과 같이 개선됐다.

1. Phase285 F41의 겉보기 개선을 만든 불완전·차등 pagination을 찾아 잘못된 성능 주장을 폐기했다.
2. actual, activity actual, 매출 proxy를 데이터 계보에서 분리했다.
3. discovery 2024 actual과 독립 holdout 0개를 명시해 winner's curse와 재사용 누수를 차단했다.
4. 시설 소재지=서비스권역이라는 위험한 shortcut을 코드·verifier로 금지했다.
5. 빈 predictions, non-estimable metrics, data-unavailable decision이라는 fail-closed 계약을 재현 가능하게 구현했다.
6. Phase45·277·282 보호 파일의 전후 SHA를 비교해 후보가 운영 큐브에 연결되지 않았음을 검증했다.
7. 10개 공식 원파일의 provenance·hash·encoding·semantic 한계를 재실험 가능한 형태로 보존했다.
8. 비교도시의 구 개수와 Phase279 binary 구조 불일치를 밝혀 도시 선택 전에 평가 벡터를 다시 정의해야 함을 확정했다.

## 6. 현재 제약사항과 한계

### outcome(actual)

- 2024 외 포항 구×중분류 매출 actual이 확인되지 않았다.
- 비교도시도 동일 표·동일 정의·일반구 grain의 F41/F37 매출 actual을 확인하지 못했다.
- 공개자료 부재가 비밀보호인지 미공개 표설계인지 현재 증거로 확정할 수 없다.

### vintage와 누수

- BuildingHUB는 current snapshot이며 과거 예측 시점의 frozen vintage가 아니다.
- F37 연파일도 2026년에 회수한 현재 공개 첨부본이다. 기준연도·등록일은 있으나 revision 계보가 완전하지 않다.
- 2024 actual은 F41·F37 모두 이미 열렸으므로 이후 규칙 개발에는 discovery로만 쓸 수 있다.

### 공간·산업 estimand

- 사업체 소재지 매출과 공사 수행지/하수 발생지 activity는 공간개념이 다르다.
- F41 건축자료는 토목·기성액을 충분히 포괄하지 않는다.
- F37 시설 소재지와 실제 서비스권역은 다르며 공식 분배율이 없다.
- 여러 구 도시를 포항식 남구 share 하나로 줄이면 정보손실과 사후 집계 위험이 생긴다.

### 표본과 통계

- 포항 남·북구는 두 독립표본이 아니라 합이 1인 composition 1자유도다.
- 독립 city-year 0개에서는 AE·개선폭·bootstrap·유의성·일반화를 정의할 수 없다.
- 독립 actual 1개가 생겨도 판정 상한은 제한후보다. 운영 채택에는 최소 2개 독립 평가단위가 필요하다.

## 7. 재개 우선순위

### P0 — F41 원수집 결함 수정과 completeness 감사

1. Phase52 page size를 응답의 실제 page당 행수로 계산하거나 다음 page가 빌 때까지 수집한다.
2. `received_rows == total_count`를 법정동·구·도시별 hard gate로 추가한다.
3. 중복 key, 취소·변경, 주소귀속, 연면적 결측, 연도 coverage를 다시 감사한다.
4. 완전 재수집 후에도 2024 포항 F41은 discovery로만 사용한다.

이 작업은 잘못된 입력을 고치는 필수 선행조건이지 독립검증 자체는 아니다.

### P1 — outcome-blind actual 확보

1. KOSIS 2015 경제총조사 `DT_1KI1510_10` 계열에서 일반구×산업×매출 셀이 실제 존재하는지 schema만 먼저 확인한다.
2. 값을 열기 전에 모집단, 매출정의, 비밀보호, 일반구 코드, KSIC 판본 변환을 동결한다.
3. 정확히 2구인 비교도시를 우선 찾는다. 3개 이상 구라면 outcome을 보기 전에 K-part vector와 total variation metric 또는 고정 2-super-region 집계를 사전등록한다.
4. discovery 도시와 holdout 도시 역할은 F41 값·오차를 보기 전에 definition/coverage만으로 정한다.

### P2 — F41 더 직접적인 지표 요청

공개자료에서 가장 직접적인 변수는 공사 수행지 기준 당해연도 기성액이다. 공식 기관에 다음 최소 스키마를 요청한다.

```text
project_id, reference_year, site_legal_dong_code, site_address,
ksic_scope(building/civil), contract_value, current_year_work_done,
permit_date, start_date, completion_date, cancellation/change_flag,
release_date, revision_date
```

사업체소재지 매출과 수행지 기성의 estimand 차이는 별도로 해석하며 F41 전체 대표성을 주장하지 않는다.

### P3 — F37 서비스권역 자료 요청

포항시 하수도 부서 또는 시설 운영기관에 다음을 요청한다.

```text
facility_id, reference_year, service_legal_dong_code 또는 service_polygon,
south_service_fraction, north_service_fraction,
population_or_sewage_generation_weight,
interdistrict_inflow, out_of_city_inflow,
network_change_date, facility_merge_split_crosswalk,
inflow_unit, discharge_unit, discharge_semantics,
release_date, revision_date
```

시설별 fraction 합은 1이어야 하고 공동처리·역외유입·관로변경을 반영해야 한다.

### P4 — 독립검증 재개

P1 outcome actual과 P2/P3 mapping·proxy가 확보된 뒤에만 새 phase를 만든다. 실제 target 값을 열기 전에 후보, window, 가중치, 결측처리, 경계변환, 탐색 budget, negative control, 최대악화 gate를 해시와 함께 동결한다.

## 8. 다음 실험의 채택 gate

다음 조건을 모두 만족해야 운영 채택을 검토한다.

- 독립 평가 city-year 최소 2개 또는 사전 분리 discovery/holdout 도시
- Phase279와 동일 모집단·동일 outcome 정의에서 주 후보 개선
- 복수 holdout 과반 개선; 정확히 2개면 2/2 개선
- 최대 셀 악화 `2%p` 이하
- 신규 `20%p` 초과 셀 0
- 수행지/서비스권역 귀속률과 결측률 보고
- 대형사업 제거·공간 permutation·t+1 placebo·F42/대체 control에서 과잉적용 없음
- 회계오차 `4.657e-10` 이하 유지
- red-team approve

한 holdout만 있으면 수치가 좋아도 제한후보가 상한이다. historical vintage, completeness, mapping 중 하나라도 실패하면 즉시 중단한다.

## 9. 다음 실험을 시작할 때 사용할 프롬프트 골격

아래 텍스트를 다음 Goal 입력의 기반으로 사용한다.

```text
/goal 포항 산업활력 직접지표 재개 실험을 수행하라.

먼저 reports/pohang_next_experiment_handoff_updated.md와 Phase286 council,
preregistration, red-team, reproducibility 보고서를 읽고 이전 판정을 존중하라.

1. Phase52 BuildingHUB pagination을 수정하고 도시·구·법정동마다
   received_rows == total_count를 hard gate로 검증하라.
2. 2024 포항 F41/F37 actual은 discovery로만 잠그고 후보 선택·검증에 쓰지 마라.
3. KOSIS/지자체 공식자료에서 2024와 분리된 동일 정의 구×산업 매출 actual을
   값 비노출 schema audit → 역할 동결 → one-time score 순서로 확보하라.
4. F41이면 수행지 당해연도 기성액 또는 완전한 permit/start/active-stock을,
   F37이면 시설별 공식 남·북구 service fraction을 확보한 경우에만 진행하라.
5. 실제 outcome을 열기 전에 도시, 후보 1개(+민감도 1개), window, 가중치,
   KSIC/경계 매핑, 결측처리, negative control, 채택·즉시중단 gate를 사전등록하라.
6. Phase279와 같은 평가 모집단에서 city-year composition 단위로 비교하고,
   독립 2개 미만이면 채택하지 마라.
7. actual/proxy, 기준일/release/revision/retrieval, 사업체소재지/수행지·서비스권역을
   명확히 구분하고 current snapshot을 historical vintage로 소급하지 마라.
8. red-team이 blocked/reject하면 override하지 말고 final cube를 미연결로 유지하라.
9. predictions, metrics, decision, manifest, mapping audit, 19절 보고서,
   red-team, 재현성·회계감사, scoped commit/push까지 완료하라.
```

## 10. 권위 산출물과 재실행 명령

핵심 문서:

- `reports/pohang_experiment_council_decision.md`
- `reports/pohang_phase286_f37_preregistration.md`
- `reports/partial_statistics_estimation_phase286_pohang_f37_independent_validation.md`
- `reports/red_team_review_286.md`
- `reports/reproducibility_git_audit_286.md`

재실행:

```bash
.venv/bin/python scripts/run_phase286_pohang_f37_data_ingestion.py
.venv/bin/python scripts/verify_phase286_pohang_f37_data_ingestion.py
.venv/bin/python scripts/run_phase286_pohang_f37_independent_validation.py
.venv/bin/python scripts/verify_phase286_pohang_f37_independent_validation.py
.venv/bin/python scripts/verify_pohang_performance_pipeline.py
.venv/bin/python scripts/verify_pohang_submission_metrics.py
.venv/bin/python scripts/run_phase283_pohang_multiresolution_accounting_audit.py
.venv/bin/python scripts/verify_pohang_poster.py
git diff --check
```

## 11. 최종 인계 결론

이번 실험으로 예측 성능이 개선됐다는 증거는 없다. 개선된 것은 잘못된 F41 입력·평가 주장을 제거하고, F37의 공간매핑 부재를 수치 대체 없이 봉인하며, 독립검증을 재개할 데이터 계약을 구체화한 것이다. 다음 실험은 새로운 proxy 탐색이 아니라 **완전수집 → outcome-blind actual 확보 → 공식 공간귀속 → 동결된 1회 평가** 순서를 지켜야 한다.
