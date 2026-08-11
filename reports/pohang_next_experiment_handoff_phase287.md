# 포항 Phase287 다음 실험 Handoff

갱신일: 2026-08-11  
현재 브랜치: `codex/pohang-phase287-evidence-recovery`  
Phase287 bounded 종료상태: `data_quality_fix_only`  
성능 상태: `NOT_ESTIMABLE / blocked_by_missing_outcome`  
BuildingHUB 상태: `LIMITED_PK_SEMANTICS / LIMITED_EFFECTIVE_DATE`  
final cube 연결: `false`

## 1. 이번 단계에서 확정된 결과

Phase52 BuildingHUB pagination 결함은 수정됐다. 기존 수집기는 `numOfRows=1000`을 요청했지만 실제 응답이 page당 100행인 상황에서 전체 page 수를 잘못 계산했다. 그 결과 포항 73,008행 중 23,276행만 수집됐고 남구와 북구의 회수율도 각각 24.456%, 42.468%로 달랐다.

Phase287은 실제 반환행을 기준으로 끝 page까지 순차 수집하는 collector와 fail-closed verifier를 구현했다. 성공 run `phase287_buildinghub_20260811T141817`에서 다음을 확인했다.

| 항목 | 결과 |
| --- | ---: |
| 지원 법정동 partition | 257 |
| collection page | 862 |
| support probe | 5 |
| 전체 manifest row | 867 |
| 포항 raw rows | 73,008 |
| stable `totalCount` 합 | 73,008 |
| observed unique PK | 73,008 |
| 남구 | 42,910 |
| 북구 | 30,098 |
| missing PK | 0 |
| exact/cross-page duplicate | 0 |
| conflicting same-PK | 0 |
| partition re-probe | 전부 stable |
| pagination 단위테스트 | 15/15 PASS |

이 결과는 현재 동결된 법정동 조회 universe의 수집 품질 복구를 증명한다. 그러나 공식 `totalCount`와 `mgmPmsrgstPk`의 개체 의미, 폐지·변경 법정동의 유효기간, atomic snapshot 또는 historical as-of vintage는 증명하지 않는다.

## 2. 성능이 개선됐는가

아직 판단할 수 없다.

- 독립 일반구×KSIC 중분류×연간 매출 actual PASS: 0개
- 독립 holdout: 0개
- Phase287 prediction: 0행
- numeric performance metric: 0개
- candidate search: 실행하지 않음
- Phase279 교체: 없음
- final cube 연결: 없음

따라서 Phase287에서 개선된 것은 예측 MAE가 아니라 입력 회수율, pagination 검증, provenance, 과대주장 방지 및 fail-closed 절차다. 기존 Phase285의 F41 `7.169%p`와 top-project·LOO 결과는 불완전 자료와 이미 노출된 2024 actual에서 나온 discovery이므로 성능 증거로 재사용하지 않는다.

## 3. 현재 운영 기준선

| 평가축 | 고정 기준선 | 상태 |
| --- | ---: | --- |
| 시 산업 중분류 구조 | Phase44/45 MAE `8.4941%p` | 유지 |
| 읍면동×중분류 공간구조 | Phase278 MAE `2.8744%p` | 유지 |
| 남구·북구 중분류 매출구조 | Phase279 MAE `8.8019%p` | 유지 |
| 다해상도 회계 최대오차 | `4.657e-10` 이하 | 유지 |

Phase287은 위 운영 산출물과 보호 26개 경로를 변경하지 않았다.

## 4. 성능 route가 닫힌 이유

모든 성능 route에서 첫 hard gate인 H1이 실패했다.

| route | 1차 blocker | 추가 제한 |
| --- | --- | --- |
| F41 BuildingHUB stage | 독립 매출 outcome 없음 | 수행지 활동≠사업체 소재지 매출, 토목·기성·historical vintage 부재 |
| F41 당해 기성액 | 독립 매출 outcome 없음 | 공식 구별 기성·contractor establishment bridge 부재 |
| F37 producer bridge | 독립 매출 outcome 없음 | 시설×연도×구 service fraction 및 operator monetary bridge 부재 |
| C30 공장 출하 | 독립 매출 outcome 없음 | immutable annual production·shipment 및 사업체 귀속 미확인 |

F37, C30, M70, M71 등으로 사후 pivot하거나 더 큰 grid를 탐색하는 것은 재개조건이 아니다.

## 5. 최종 선택한 다음 아이디어

다음 단일 실험은 **통계청 MDIS/RDC에 일반구×KSIC 중분류×연간 매출 outcome의 schema·제공 가능성·비밀보호 조건을 값 비열람 방식으로 공식 확인하는 것**이다.

이 아이디어를 선택한 이유는 다음과 같다.

1. 모든 성능 route의 공통 최초 blocker가 H1 독립 outcome 부재다.
2. indicator를 더 수집하거나 모델을 더 복잡하게 만들어도 outcome이 없으면 독립 성능을 검증할 수 없다.
3. 공개 KOSIS 부재와 제한접근 자료 존재 가능성은 구분해야 한다.
4. 값 자체를 요청하기 전에 schema와 이용가능 cell 수만 확인하면 outcome-blind 원칙을 유지할 수 있다.
5. H1이 FAIL이면 추가 모델링을 중단할 수 있어 비용과 사후선택 위험이 가장 작다.

공식 문의 명세는 `reports/phase287_official_data_request_spec.md`에 작성돼 있다. 현재 상태는 `DRAFT_NOT_SENT`다. 외부 기관 발송은 저장소 작업 범위를 넘어서는 외부행동이므로 사용자 승인 또는 실제 담당자의 발송이 필요하다.

## 6. 공식 문의의 고정 요구사항

### 고정 도시 universe

- 포항시
- 안양시
- 안산시
- 천안시
- 전주시

도시는 outcome 값이나 기존 오차를 보지 않고 정확히 두 일반구라는 행정구조를 중심으로 고정했다. 실제 적격성은 동일 통계표·모집단·KSIC revision·경계·suppression을 모두 확인한 뒤 판정한다.

### 필수 열

```text
reference_year
establishment_location_general_gu_code
general_gu_type
ksic_revision
ksic_division_code
annual_sales_amount
sales_unit_and_definition
population_and_establishment_unit
suppression_or_confidentiality_flag
provisional_final_flag
release_date
revision_date
```

가능하면 사업체수와 종사자수도 같이 요청하되, 이 둘을 매출 actual의 대체값으로 사용하지 않는다.

### 값 비열람 availability 질문

- 고정 5개 도시에서 동일 정의의 양쪽 일반구 cell이 존재하는 city-year 수
- KSIC 중분류별 suppression 전후 이용가능 여부
- Phase279와 동일 모집단으로 재집계할 수 있는지
- 주문형 집계 또는 RDC 반출 가능 여부
- 비밀보호 cell의 잔차복원·0 대체·보간 금지 규칙
- 원자료의 release/revision 및 historical vintage 제공 여부

## 7. 재개 hard gate

다음 조건을 전부 서면으로 확인해야 성능 실험을 재개한다.

1. `H1 outcome`: 최소 2개 독립 city-year 또는 사전 분리 discovery/holdout 도시 확보 가능
2. `H2 blindness`: 값 개봉 전 route·split·candidate·metric을 동결할 수 있음
3. `H3 geography`: 동일 일반구 정의와 역사적 경계를 재현할 수 있음
4. `H4 industry`: 동일 KSIC 중분류 revision 또는 손실 없는 공식 crosswalk 가능
5. `H5 temporal`: reference period, release, revision, vintage가 명시됨
6. `H6 attribution`: 사업체 소재지 기준 outcome임이 명확함
7. `H7 coverage`: suppression·결측·모집단 coverage를 보고할 수 있음
8. `H8 baseline`: 동일 outcome 모집단에서 Phase279를 재현할 수 있음
9. `H9 controls`: permutation·t+1 placebo·control sector를 실행할 수 있음
10. `H10 reproducibility`: 원문·schema·hash·access log·실행환경을 보존할 수 있음

`UNKNOWN`은 PASS가 아니다. H1이 FAIL 또는 UNKNOWN이면 target 값을 요청하거나 열지 않고 다시 fail-closed한다.

## 8. H1이 PASS했을 때의 다음 실험 순서

1. 기관 회신 원문과 첨부 schema를 immutable raw로 보존하고 SHA-256을 기록한다.
2. 값 비열람 availability count만으로 적격 city-year를 판정한다.
3. 새 Sol review에서 performance route 하나만 선택한다.
4. candidate family 1개, window, weight, split, baseline, primary metric, controls와 stop rule을 고정한다.
5. code commit, preregistration, source schema 및 mapping hash를 동결한다.
6. discovery/selection을 실행하고 선택 결과를 다시 hash-lock한다.
7. holdout actual을 한 번만 개봉한다.
8. Phase279 동일 모집단 기준으로 paired 평가한다.
9. negative controls와 회계 검증을 실행한다.
10. 채택·제한후보·기각 중 하나로 판정하고 실패 후 pivot하지 않는다.

남구·북구 share는 합이 1인 2-part composition이므로 city-year당 독립 정보는 1개다. 두 구 cell을 독립 관측치 두 개로 세거나 구 단위 bootstrap을 사용하지 않는다.

## 9. 채택 최소조건

- 독립 city-year 최소 2개 또는 사전 분리 discovery/holdout 도시
- Phase279와 동일 outcome 모집단에서 primary metric 개선
- holdout이 정확히 2개이면 2/2 개선
- 최대 셀 악화 `2%p` 이하
- 신규 `20%p` 초과 셀 0개
- 귀속률·결측률·suppression·대형사업 민감도 보고
- spatial permutation 통과
- t+1 또는 미래시점 placebo 통과
- 사전등록 control sector 비악화
- 회계 최대오차 `4.657e-10` 이하
- red-team `approve`

하나라도 실패하면 final cube에 연결하지 않는다.

## 10. BuildingHUB의 별도 후속 문의

성능 실험과 별개로 국토부/BuildingHUB에 다음을 공식 문의하면 수집 claim을 강화할 수 있다.

- `totalCount`의 개체 cardinality 정의
- `mgmPmsrgstPk`의 안정성·변경·폐쇄·말소 관계
- 변경 전후 PK linkage
- 폐지·신설 법정동 query 규칙과 effective date
- atomic snapshot 또는 historical archive 제공 여부

이 회신은 `LIMITED_PK_SEMANTICS / LIMITED_EFFECTIVE_DATE`를 해소할 수 있지만 독립 매출 outcome을 대신하지 않는다. 따라서 다음 성능 실험의 우선순위는 MDIS/RDC outcome 문의가 먼저다.

## 11. 다음 실행용 프롬프트

아래 프롬프트는 공식 회신을 파일로 확보한 뒤 사용한다. 회신 전에는 실행하지 않는다.

```text
포항 산업활력 Phase287의 data_quality_fix_only 결론과 기존 Phase279 운영 기준선을 보존하라.

먼저 새로 확보한 통계청/MDIS/RDC 공식 회신, schema, disclosure rule, availability count를 값 비열람 상태에서 감사하고 모든 원문과 첨부파일의 SHA-256, 수신일, release/revision date를 기록하라. 고정 도시 universe는 포항·안양·안산·천안·전주이며 outcome 숫자, 기존 오차 또는 suppression 패턴을 보고 도시 역할을 변경하지 말라.

일반구 소재지×KSIC 중분류×연간 매출이 Phase279와 동일 모집단으로 최소 2개 독립 city-year에서 제공 가능하고 H1~H10을 모두 PASS한 경우에만 performance route 하나를 선택하라. 실제 target 값을 열기 전에 route, discovery/holdout split, candidate family 1개, window, weight, baseline, primary metric, maximum degradation, missing/suppression rule, spatial/KSIC mapping, negative controls, stop rule, code commit과 모든 source hash를 preregistration에 동결하라.

그 뒤 holdout을 한 번만 열어 Phase279와 paired 평가하고 spatial permutation, t+1 placebo, control sector, 대형사업 민감도와 다해상도 회계를 검증하라. 정확히 2개 holdout이면 2/2 개선, 최대 셀 악화 2%p 이하, 신규 20%p 초과 셀 0개, 회계오차 4.657e-10 이하, red-team approve를 모두 충족해야 채택할 수 있다. 실패 후 다른 도시·업종·window·weight로 pivot하지 말고 기각하라.

H1~H10 중 하나라도 FAIL 또는 UNKNOWN이면 target 값을 열지 말고 predictions 0행, numeric metrics 0개로 fail-closed하라. Phase279와 final cube는 명시적 채택 gate 전까지 변경하지 말라. 결과, 회신 원문, preregistration, manifest, verifier, red-team, 재현성 감사와 scoped Git 상태를 마크다운으로 보고하라.
```

## 12. 재실행 명령

```bash
.venv/bin/python -m pytest -q tests/test_phase287_buildinghub_pagination.py
.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py
.venv/bin/python scripts/run_phase287_pohang_independent_validation.py
.venv/bin/python scripts/verify_phase287_pohang_independent_validation.py
.venv/bin/python scripts/verify_pohang_performance_pipeline.py
.venv/bin/python scripts/verify_pohang_submission_metrics.py
.venv/bin/python scripts/run_phase283_pohang_multiresolution_accounting_audit.py
.venv/bin/python scripts/verify_pohang_poster.py
.venv/bin/python -m pytest -q
git diff --check
git diff --cached --check
```

BuildingHUB 재수집은 API source 상태를 변경할 수 있으므로 기존 성공 run 검증에는 verifier를 사용한다. 새 live run은 별도 run ID로 만들고 기존 raw를 덮어쓰지 않는다.

## 13. 재개 시 먼저 읽을 파일

- `reports/pohang_current_experiment_status.md`
- `reports/pohang_phase287_goal_status.md`
- `reports/phase287_agent_council/final_route_decision.md`
- `reports/phase287_outcome_availability_audit.md`
- `reports/phase287_official_data_request_spec.md`
- `reports/phase287_preregistration.md`
- `reports/partial_statistics_estimation_phase287_pohang_independent_validation.md`
- `reports/red_team_review_287.md`
- `reports/reproducibility_git_audit_287.md`
- `reports/phase287_buildinghub_complete_reingestion.md`
- `data/processed/phase287_outcome_source_registry.csv`
- `data/processed/phase287_city_eligibility_registry.csv`
- `data/processed/phase287_source_ledger.csv`

## 14. 금지사항

- 2024 포항 actual을 다시 보며 candidate·window·weight·threshold 조정
- outcome 또는 suppression 값을 본 뒤 도시·연도 split 변경
- H1 실패 후 다른 업종·route로 pivot
- current BuildingHUB snapshot을 historical vintage로 표현
- 수행지·시설 위치·서비스권역 activity를 사업체 소재지 매출과 동일시
- 비밀보호 cell의 잔차복원·0 대체·보간
- 남·북구를 독립 표본 두 개로 계산
- 재현성 PASS를 성능 PASS로 표현
- 독립평가 전 Phase279 교체 또는 final cube 연결
- `git add .` 또는 기존 전국 staged 11개 변경

## 15. Handoff 결론

Phase287은 BuildingHUB 수집 결함을 재현 가능하게 수정했으며, 성능평가를 강행하지 않은 것이 올바른 결과다. 다음 성능 개선의 병목은 모델이 아니라 독립 outcome이다.

따라서 다음 단일 아이디어는 MDIS/RDC schema-only 공식 문의다. 회신으로 H1이 PASS하면 위 사전등록 절차에 따라 한 번 평가하고, PASS하지 않으면 추가 모델 탐색 없이 다시 종료한다.
