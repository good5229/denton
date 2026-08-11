# 포항 Phase287 증거복구 및 독립검증 최종 보고서

## 1. 목표와 bounded 종료상태

Phase52 수집 결함을 수정하고 독립 outcome 가용성을 outcome-blind하게 판정했다. 최종 bounded 상태는 `data_quality_fix_only`, performance 상태는 `blocked_by_missing_outcome`이다.

## 2. Phase286에서 상속한 사실과 폐기 증거

F41 gate FAIL 8/100, F37 mapping 14/14 FAIL, holdout 0, prediction 0행, numeric metric 0을 상속했다. Legacy Phase52의 불균등 누락으로 산출된 F41 발견값과 top-project/LOO는 confirmatory evidence가 아니다.

## 3. Agent 구성과 독립 자문

Agent A~J Round 0 독립 memo 10개를 완료했다. 각 역할은 사실·미확인·제안·반증조건을 분리했고 target cell을 열지 않았다.

## 4. Cross-review와 minority opinion

지정 6개 쌍의 양방향 cross-review 12건과 Phase52 delta A/B/J 검토를 완료했다. raw-row 완전성과 PK entity 의미, 서비스권역과 producer location 등 minority opinion을 보존했다.

## 5. Sol route 판정

Sol은 H1 PASS 0개를 이유로 `no-performance-route`를 결정했다. 실행 search budget은 0이며 Phase52 data-quality repair 외 route는 선택하지 않았다.

## 6. Phase52 pagination 수정

요청 page size와 실제 반환행을 분리하고 stable totalCount까지 sequential pagination한다. duplicate, non-progress, early-empty, retry, resume mutation, schema drift, partition support와 보호경계를 deterministic tests로 검증했다.

## 7. 완전 재수집 coverage와 이전 편향 영향

Run `phase287_buildinghub_20260811T141817`은 257 legal-dong partitions의 collection page 862개와 support probe 5개, 총 manifest row 867개를 보존했고 73,008 raw rows를 회수했다. 남구 42,910, 북구 30,098이며 raw=stable=observed-unique, missing/duplicate/conflict 0이다. Legacy는 23,276/73,008행(31.881%)만 회수했고 남구 24.456%, 북구 42.468%로 누락률이 달랐으므로 기존 F41 공간비중은 방향성 편향 가능성이 있다. Red-team의 outcome-blind 면적 진단에서 북구 상위 1/10/100 PK가 북구 `totArea`의 45.3%/92.0%/94.1%를 차지해 대형사업 민감도도 확인됐다. 공식 PK 의미와 effective dates가 미확정이므로 `LIMITED_PK_SEMANTICS`다.

## 8. 독립 actual source registry

Metadata source 11개를 감사했으나 `PASS_PUBLIC=0`, `PASS_RESTRICTED_ACCESS=0`, H1 PASS=0이다. 공개 부재와 restricted-access 미확인을 구분했다.

## 9. 공식 공간귀속·vintage·KSIC 감사

현재 snapshot은 historical vintage가 아니다. worksite, facility, service-origin, factory-site와 establishment-location을 동일시하지 않았고 KSIC 10↔11 비가역 셀과 suppression을 임의 복원하지 않았다.

## 10. Outcome-blind 후보선정과 사전등록

Registry에는 5개 route record가 있으나 performance route는 모두 hard-gate FAIL이고 soft score는 공란이다. preregistration은 `SKELETON_NOT_CONFIRMATORY`, `NOT_LOCKED`다.

## 11. 독립평가 또는 검증불가 결과

독립 holdout 0, predictions 0행, numeric metrics 0이다. 성능평가는 실행하지 않았으며 status-only metric만 생성했다.

## 12. 기준선 대비 전체·세부 성능

Candidate evaluation이 없으므로 Phase279 대비 전체·도시·연도·업종 성능은 `NOT_ESTIMABLE`이다. 고정 운영 기준선은 변경하지 않는다.

## 13. Maximum degradation 및 신규 고오차 셀

Actual과 candidate prediction을 만들지 않았으므로 maximum degradation, 신규 10%p·20%p 초과 셀, improved/degraded count는 모두 계산하지 않았다.

## 14. Negative controls와 placebo

성능용 spatial permutation, t+1 placebo, control sector, randomized mapping과 large-project exclusion은 유효 route와 outcome이 없어 실행하지 않았다. Red-team의 top-k 면적 진단은 input concentration audit일 뿐 성능 negative-control 통과가 아니다. 설계 가능성은 gate PASS를 대신하지 않는다.

## 15. 회계·재현성·Git 감사

BuildingHUB verifier PASS, protected paths와 staged 11개 불변이다. Phase287 최종 재현성 감사 상태는 `PASS`이며 final cube를 수정하지 않았다.

## 16. Red-team 판정

Phase287 red-team 최종 판정은 `blocked_by_missing_evidence`다. 현재 BuildingHUB pagination fix는 절차적으로 제한 승인했지만 독립 outcome·공식 mapping·historical vintage가 없으므로 performance와 final cube는 승인하지 않았다.

## 17. 채택 / 제한후보 / 기각 / 검증불가

예측 후보는 `검증불가`다. bounded Goal은 수집결함 수정이 완료되어 `data_quality_fix_only`, performance는 `blocked_by_missing_outcome`이다.

## 18. Final cube 연결 여부

`wired_to_final_cube=false`. Phase279, Phase285, Phase45/277/282와 운영 cube는 불변이다.

## 19. 허용 가능한 정확도 주장

허용되는 주장은 frozen current legal-dong universe의 raw-row pagination과 관측 PK integrity를 재현했다는 것뿐이다. 매출/GVA 정확도 개선, historical backtest, causal 또는 entity-complete 주장은 금지한다.

## 20. 공식 데이터 요청 사양과 재개조건

MDIS/RDC schema-only 초안은 `DRAFT_NOT_SENT`다. 동일 모집단 일반구×KSIC 중분류×연간 매출, suppression, release/revision과 최소 2 independent city-years가 서면 확인된 뒤 새 Sol·preregistration을 거쳐야 한다.

## 21. 생성 파일과 재실행 명령

`scripts/run_phase287_buildinghub_complete_reingestion.py`, verifier, pagination tests, source registries, decision artifacts와 본 fail-closed runner/verifier를 생성했다. 재실행은 아래 명령을 사용한다.

```bash
.venv/bin/python -m pytest -q tests/test_phase287_buildinghub_pagination.py
.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py
.venv/bin/python scripts/run_phase287_pohang_independent_validation.py
.venv/bin/python scripts/verify_phase287_pohang_independent_validation.py
```
