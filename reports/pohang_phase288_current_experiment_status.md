# 포항 산업활력 추정 실험 현황 — Phase288

갱신일: 2026-08-11
현재 브랜치: `codex/pohang-phase288-no-actual-proxy-evidence`
기준 HEAD: `08854dd76287310c44e81388860a8d69a549fff3`
현재 Checkpoint: `Handoff·scoped Git 완료`
현재 진척률: `100%`
현재 공식 판정: **Route C metadata-only 검증 PASS — numeric proxy와 운영 수치는 생성하지 않음**
현재 선택상태: `baseline_only_with_uncertainty_metadata`
final cube 연결: `false`

> 한 줄 결론: Phase287에서 BuildingHUB pagination 결함을 23,276행에서 73,008행으로 복구했지만 이는 수집 품질 개선이다. Phase288에서는 독립 남·북구×KSIC 중분류×연간 매출 actual이 영구적으로 0행이라는 조건을 받아들여, F41·F37 활동자료가 shadow evidence로도 적격한지를 검증하고 있으며 아직 예측값·정확도·운영 숫자는 변경하지 않았다.

## 1. 이번 실험의 목적

Phase288의 목적은 새로운 MAE나 WAPE를 만드는 것이 아니다. 독립 target actual을 구할 수 없는 상태에서 공식 활동자료와 기존 기준선이 어느 범위까지 근거로 사용될 수 있는지를 명확히 판정하는 것이다.

검토 경로는 세 개로 고정했다.

| Route | 대상 | 허용 목적 | 현재 예비판정 |
| --- | --- | --- | --- |
| A | F41 종합건설 관련 수행지 활동 | 건축허가·착공·사용승인·계약·기성의 shadow activity 검증 | `data_collection_feasibility_only` 상한 |
| B | F37 하수처리 활동 | 시설 유입·방류·처리량을 공식 서비스권역으로 귀속 | `blocked_by_missing_spatial_attribution` |
| C | 기존 baseline | 숫자는 유지하고 근거·한계·민감도 metadata만 부착 | Sol 선택·구현 완료 |

최종 종료상태도 다음 여섯 개로 제한한다.

- `proxy_framework_qualified_for_shadow_use`
- `baseline_only_with_uncertainty_metadata`
- `route_rejected_by_construct_mismatch`
- `blocked_by_missing_spatial_attribution`
- `blocked_by_missing_historical_vintage`
- `data_collection_feasibility_only`

정확도 향상이나 운영 채택을 암시하는 종료상태는 사용하지 않는다.

## 2. Phase287에서 넘어온 확정 사실

Phase287에서 해결된 것은 BuildingHUB 수집 결함이다. API 요청 page size는 1,000이었지만 실제 응답은 100행이었고, 기존 수집기는 잘못된 분모로 page 수를 계산했다.

| 항목 | 기존 | 복구 후 | 의미 |
| --- | ---: | ---: | --- |
| 포항 수신행 | 23,276 | 73,008 | current retrieval pagination 복구 |
| 남구 수신행 | 10,494 | 42,910 | 법정동 partition 기준 회수 |
| 북구 수신행 | 12,782 | 30,098 | 법정동 partition 기준 회수 |
| 법정동 partition | 미검증 | 257 | 동결한 current universe 내 완전조회 |
| collection page + probe | 불완전 | 862 + 5 | raw page·support probe 기록 |
| global unique PK | 미검증 | 73,008 | 관측 PK 중복 0 |
| cross-partition duplicate | 미검증 | 0 | partition 간 중복 0 |

검증기는 `LIMITED_PK_SEMANTICS`로 통과했다. 이는 현재 조회 universe에서 raw-row pagination과 관측 PK 무결성이 양호하다는 뜻이지, 국토부가 정의한 역사적 전체 개체 수나 historical snapshot completeness를 증명한다는 뜻은 아니다.

따라서 기존 불완전 자료로 얻은 F41 후보 성능수치와 top-project 민감도는 성능 증거에서 폐기한다. 재수집 자료로 다시 계산하더라도 이미 target을 본 포항 2024 discovery이므로 독립 성능검증으로 승격할 수 없다.

## 3. Phase288 현재 진행상황

### Checkpoint 진행표

| Checkpoint | 누적 목표 | 상태 | 현재 근거 |
| --- | ---: | --- | --- |
| Goal·claim contract·Git audit | 8% | 완료 | no-actual 계약, branch, 기준선 재현, staged 11 고정 |
| Agent Round 0 | 18% | 완료 | A~I 독립 memo 9개, 공통 heading·scoped check PASS |
| 고정 pair cross-review | 28% | 완료 | 고정 6 pair, 실행가능성·과대주장 상호반박 |
| Source·evidence registry 확정 | 40% | 완료 | 공식 source 8행, primary raw 8개·auxiliary raw 4개 |
| Sol route lock | 48% | 완료 | Route C, `VALIDATION_ONLY`, lock hash 동결 |
| Data ingestion·spatial mapping | 65% | 완료 | metadata-only; numeric mapping 0행, F37 14/14 FAIL 유지 |
| No-actual validation V1~V9 | 80% | 완료 | V1/V2/V9 실행, V3~V8 `NOT_EXECUTABLE` |
| Uncertainty·confidence | 90% | 완료 | numeric range 0, `NOT_GRADED_METADATA_ONLY` |
| Red-team·재현성·회계 | 97% | 완료 | red-team `approve_with_limits`, 재현성 감사 `PASS_PRE_COMMIT` |
| Handoff·scoped Git | 100% | 완료 | 5개 payload commit·remote push·post-push receipt |

Route C runner·verifier와 35개 단위테스트를 구현했다. proxy registry와 sidecar는 각각 8행이며 spatial/scenario/validation/sensitivity/confidence numeric-shaped 파일은 모두 0행이다. 수치 scenario·candidate share는 의도적으로 생성하지 않았다.

### 완료된 독립 검토

| 역할 | 파일 | 핵심 결론 |
| --- | --- | --- |
| A 계보·보호경계 | `phase288_A_goal_state_and_lineage.md` | Phase287 보호 26경로와 staged 11 불변, actual-contact 경로 폐기 필요 |
| B estimand·construct | `phase288_B_estimand_construct_validity.md` | 수행지 활동과 사업체 소재지 매출은 다른 estimand |
| C 공식자료 registry | `phase288_C_official_data_registry.md` | F41 4개·F37 4개 source 등록, target actual 없음 |
| D F41 도메인 | `phase288_D_f41_domain_review.md` | 당해 수행지 기성 흐름이 이상적이나 현재는 data-collection feasibility만 가능 |
| E F37 도메인 | `phase288_E_f37_service_area_review.md` | 공식 서비스권역·발생지 유량귀속 부재로 즉시 veto |
| F 공간귀속 | `phase288_F_spatial_attribution_audit.md` | F41 historical boundary, F37 service fraction 모두 hard limitation |
| G no-actual 검증 | `phase288_G_proxy_validation_design.md` | V1~V9와 실행·중단 규칙 사전설계 |
| H 불확실성 | `phase288_H_uncertainty_sensitivity.md` | 최대 5 scenario, deterministic envelope, best 선택 금지 |
| I 조성자료 | `phase288_I_compositional_review.md` | 남·북구 share는 1자유도, 구 행을 독립표본으로 세면 안 됨 |

9개 memo는 모두 공통 heading 9개를 갖추고 whitespace 검사를 통과했다. 공식 source ledger는 8행×20열이며 raw 공식자료 12개를 별도 보존했다.

## 4. F41 종합건설 Route A 현황

### 확보한 자료

| 자료 | 확보 내용 | 사용할 수 있는 역할 | 핵심 한계 |
| --- | --- | --- | --- |
| BuildingHUB | 허가·실착공·사용승인일, 연면적, 수행지 법정동 코드 | current-snapshot 건축 event shadow | 매출·기성 아님, 토목·유지보수·취소/변경·사업체 소재지 bridge 부족 |
| 나라장터 계약정보 | 계약금액·기간·변경·삭제 | 공공계약 존재·정의 audit | 구조화 수행지 key 부족, 민간 누락, 계약액은 당해 기성 아님 |
| 포항시 지급 register | 기성·준공 지급 유형과 금액·일자 | 구조화 linkage 탐색 | 시 발주 공사만 포함, 수행지·민간·역사 lineage 부족 |
| KOSIS 건설수주 | 상위지역·산업 총량 | 상위축 semantic benchmark | 남·북구 배분 또는 사업체 소재지 매출 actual이 아님 |

### 현재 판단

- 가장 직접적인 이상형은 `수행지 기준 당해연도 기성액`이다.
- 현재 완전 수집된 BuildingHUB는 건축 event 물량을 보여주지만 F41 사업체 소재지 매출을 직접 측정하지 않는다.
- 허가·착공·승인 시나리오는 같은 source row에서 파생되므로 독립 proxy 여러 개로 세지 않는다.
- current snapshot에서 과거 event date를 읽는 것은 `current_snapshot_retrospective_reconstruction`이며 historical vintage가 아니다.
- 건축/토목, 민간/공공, 원도급/하도급, 변경·취소, 장기공사 기성을 연결하지 못하면 F41 전체 또는 매출 정확도 주장은 금지한다.

따라서 현재 Route A는 진단용 data collection과 synthetic pipeline 검증까지만 검토할 수 있다. `proxy_framework_qualified_for_shadow_use`로 승격하려면 Sol hard gate와 no-actual validation을 추가로 통과해야 한다.

## 5. F37 하수처리 Route B 현황

### 확보한 자료

- 한국환경공단 2015~2024 공식 공공하수처리시설 CSV
- 포항 124 facility-year, canonical facility 14개
- 시설별 유입·방류·처리량 및 처리인구 계열
- 국가하수도정보시스템 current GIS의 처리구역 layer 존재 메타데이터
- 포항시 시설·용량·수혜인구 summary

### 실패한 hard gate

| Gate | 결과 | 이유 |
| --- | --- | --- |
| 시설×남·북구 공식 service fraction | `FAIL` | 14/14 시설 모두 fraction 공란 |
| 재현 가능한 포항 전역 처리구역 polygon | `FAIL` | 시설 ID·유효기간과 결합 가능한 공개 export 미확보 |
| 관망·유량계 기반 발생지 귀속 | `FAIL` | meter·관로 edge·상하류·구별 유량 분할 없음 |
| 역외·경계횡단 유입 귀속 | `FAIL` | 원 발생지 일반구·시군 미제공 |
| 시설 신설·통폐합 historical crosswalk | `FAIL` | 명칭 출현 외 공식 승계·분기·통합표 없음 |

시설 소재지, 시설용량, 수혜인구, 임의 인구·면적 가중은 service area를 대체할 수 없다. 서비스권역을 복원하더라도 이는 하수 발생지 activity이며, 운영 사업체 소재지 F37 매출과는 별도 bridge가 필요하다.

현재 Route B 판정은 `blocked_by_missing_spatial_attribution`이다. 현 자료로 남·북구 numeric share를 만들지 않는다.

## 6. No-actual 검증 설계

독립 target actual이 없으므로 검증은 accuracy 평가가 아니라 오류를 드러내고 근거 수준을 제한하는 절차다.

| ID | 검증 | 현재 실행가능성 |
| --- | --- | --- |
| V1 | 수집 완전성·schema·PK·coverage | Route A BuildingHUB에서 가능 |
| V2 | construct alignment | 가능, 단 target과의 차이를 명시해야 함 |
| V3 | cross-proxy convergence | 같은 source 내부 일치만 가능, 독립수렴 PASS 불가 |
| V4 | negative/discriminant control | F41/F42 공식 mapping 부재 시 `NOT_EXECUTABLE` |
| V5 | 상위축 총량 정합 | 내부 additivity 또는 상위축 정의 비교만 가능 |
| V6 | 독립 event validation | 사전등록 공식 event list 없으면 `NOT_EXECUTABLE` |
| V7 | spatial falsification | 제한적 permutation·주소 shortcut 대조 가능 |
| V8 | `t-2`~`t+1` temporal placebo | historical vintage 부재로 제한 또는 불가 |
| V9 | synthetic recovery | production 코드와 독립 fixture로 가능 |

사전 시나리오는 최대 다섯 개다.

- S0: 보호된 기존 baseline
- S1: 허가일×연면적
- S2: 실착공일×연면적
- S3: 사용승인일×연면적
- S4: 수행지×기준연도×F41 시공자별 공식 당해 직접시공 기성액 — `NA_GATE_FAILED_AND_ROUTE_NOT_SELECTED`

S1~S3는 BuildingHUB 한 source family지만 Route C에서 모두 `NOT_EXECUTABLE_ROUTE_NOT_SELECTED`다. S4는 허가건수나 계약총액으로 대체하지 않는다. production scenario와 envelope는 0행이며, 빈 결과는 변화 없음이 아니라 hard gate 실패를 뜻한다.

## 7. 통계·조성자료 계약

남구와 북구 share의 합은 1이므로 city-year×업종 조성은 1자유도다.

권장 좌표는 다음과 같다.

```text
z = log(share_namgu / share_bukgu)
ilr = z / sqrt(2)
Aitchison distance = abs(delta_z) / sqrt(2)
```

분석단위는 두 개의 구 행이 아니라 하나의 조성 벡터다. 구별 행을 표본 두 개로 세거나, 구 cell bootstrap을 하거나, 동일 BuildingHUB 파생열을 독립 source처럼 세면 pseudo-replication이다.

zero가 있으면 원자료가 구조적 0인지 sampling 0인지 먼저 분류한다. epsilon은 사전등록된 규칙과 민감도 범위에서만 사용하며 결론이 뒤집히면 `zero_sensitive=true`로 보고한다.

## 8. 현재까지 개선된 점

현재 Phase288에서 예측 MAE가 개선됐다는 증거는 없다. 개선된 것은 실험의 근거관리와 실패 차단 능력이다.

1. 독립 actual을 계속 찾거나 pseudo-actual로 대체하는 경로를 종료했다.
2. target 매출, 활동 actual, proxy, baseline의 경제개념과 공간기준을 분리했다.
3. F41/F37 공식 source 8개를 reference period·vintage·공간귀속·용도와 함께 등록했다.
4. 신규 raw 공식자료 12개를 로컬에 보존하고 ledger SHA를 고정했다.
5. F37의 14/14 service fraction 부재를 명시적 hard veto로 바꿨다.
6. F41의 같은-source 허가·착공·승인 일치를 독립 triangulation으로 과대평가하지 않도록 했다.
7. V1~V9, 최대 5 scenario, stop rule을 구현 전에 설계했다.
8. uncertainty envelope, evidence grade, accuracy를 서로 다른 개념으로 고정했다.
9. 남·북구 2-part composition을 1자유도로 취급하고 pseudo-replication을 금지했다.
10. Phase279·final cube·보호 26경로와 기존 staged 11을 변경하지 않는 Git 경계를 유지했다.

## 9. 현재 제약사항과 한계

### 정답자료

- independent target actual은 영구적으로 0행이다.
- accuracy, MAE, WAPE, 최대 actual 오차, 유의성, holdout 승률을 새로 계산할 수 없다.
- 2024 포항 actual은 과거 discovery·실패분석에만 사용하며 route·scenario 선택에 사용하지 않는다.

### Construct

- 공사 수행지 건축활동과 건설업 사업체 소재지 매출은 다르다.
- 하수 발생지·서비스권역 activity와 운영 사업체 소재지 매출도 다르다.
- proxy 수렴, 회계합 일치, 상위축 방향 일치는 target 정확도를 증명하지 않는다.

### 공간·시점

- BuildingHUB는 current snapshot이며 경계 effective date와 historical as-of archive가 불완전하다.
- F37 공식 service polygon/fraction과 발생지 유량귀속이 없다.
- 시설주소나 현재 법정동 코드를 역사적 공간귀속으로 강제 사용하지 않는다.

### Source coverage

- BuildingHUB는 토목·유지보수·비허가·기성·원하도급을 충분히 포괄하지 않는다.
- 나라장터·포항시 지급자료는 공공부문 중심이며 민간 건설활동을 대표하지 않는다.
- F37 처리량은 물리활동이며 금액·매출이 아니다.

### 통계

- 두 구는 독립 표본 두 개가 아니라 하나의 조성이다.
- same-source 파생 proxy의 일치는 source independence를 늘리지 않는다.
- deterministic sensitivity envelope는 확률적 confidence interval이 아니다.

### Git·재현성

- 기존 전국 Phase267/268 변경 11개가 별도로 staged돼 있다.
- staged patch SHA는 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`로 보존 중이다.
- `data/`가 gitignore 대상이므로 Phase288 ledger·raw를 커밋할 때는 정확한 pathspec과 `git add -f`가 필요하다.
- `git add .`, 기존 staged 변경 unstage, 보호 산출물 재생성은 금지한다.

## 10. 마감 결과와 후속 재개조건

### P0 — Scoped Git 마감 완료

Phase288 전용 파일을 다섯 개 payload commit으로 분리해 remote branch에 push했다. 기존 전국 staged 11개와 unrelated dirty 파일은 그대로 보존했다.

### P1 — Post-commit/push 재검증 완료

첫 push의 local·remote tip, 보호 26경로, 기존 staged 11개, final cube 불변, 금지 claim·column을 다시 확인하고 handoff에 Git 영수증을 추가했다.

### P2 — 후속 실험 재개 조건 관리

F41 공식 당해 수행지 기성·사업체 bridge 또는 F37 공식 서비스권역·발생지 유량귀속이 새로 확보될 때만 해당 route를 재개한다. 그 전에는 baseline 숫자와 final cube를 변경하지 않는다.

## 11. 다음 실행의 성공·중단 조건

### 성공으로 인정할 수 있는 결과

- 공식 source의 완전성·정의·공간귀속·시점 상태가 재현 가능하다.
- proxy가 측정하는 construct와 target까지의 bridge gap이 명시된다.
- 독립 source가 실제로 존재하면 cross-source 수렴·불일치를 숨김없이 보고한다.
- negative control·placebo·permutation·synthetic recovery가 사전규칙대로 실행된다.
- sensitivity 결과를 best scenario 선택 없이 전체 envelope로 보고한다.
- evidence grade를 accuracy grade로 해석하지 않는다.
- baseline과 final cube 숫자를 변경하지 않는다.

### 즉시 중단 조건

- target actual 또는 Phase279 discovery 값을 source·lag·scenario 선택에 사용한다.
- 수행지·시설주소·서비스권역을 사업체 소재지와 동일시한다.
- current snapshot을 historical vintage라고 부른다.
- same-source 파생열을 독립 proxy로 계산한다.
- F37 공식 service fraction 없이 numeric mapping을 만든다.
- 불일치하는 proxy를 평균·blend로 숨긴다.
- 두 구 행을 독립 표본으로 사용한다.
- `actual_accuracy`, `validated_mae`, `confirmed_improvement` 컬럼이나 동등한 주장을 만든다.
- Phase279, final cube, 보호 26경로 또는 기존 staged 11이 변경된다.

## 12. 현재 결론

현재까지 확인된 결과는 다음과 같다.

```text
independent_actual_rows=0
accuracy_metric_rows=0
Phase279_modified=false
final_cube_modified=false
F41_current_status=data_collection_feasibility_only
F37_current_status=blocked_by_missing_spatial_attribution
safe_default=baseline_only_with_uncertainty_metadata
round_0=complete
cross_review=complete_fixed_6_pairs
sol_route_lock=complete_route_C_validation_only
implementation=complete_metadata_only
commit_push=complete
```

Phase288의 현재 가치는 예측 성능 향상을 입증한 데 있지 않다. 정답이 없는 상황에서 무엇을 검증할 수 있고 무엇을 절대 주장할 수 없는지, 그리고 F41/F37 proxy가 실패하거나 제한되는 이유를 재현 가능한 계약과 자료계보로 고정한 데 있다.

## 13. Git 마감 영수증

- payload commit: `423d047`, `4d6bd22`, `3292314`, `5bfe400`, `b556756`
- 첫 push payload tip: `b55675689f3af600bc7fb4357e5255dcb3a0ed7b`
- remote branch: `origin/codex/pohang-phase288-no-actual-proxy-evidence`
- 기존 staged 11 patch SHA: `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`
- Phase288 commit의 `nationwide/` 혼입: `0`
- post-push 상태·감사 문서는 별도 closure commit으로 보존한다.
