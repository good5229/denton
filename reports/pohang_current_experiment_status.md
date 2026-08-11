# 포항 산업활력 추정 실험 현황 — Phase287

갱신일: 2026-08-11  
현재 브랜치: `codex/pohang-phase287-evidence-recovery`  
기준 HEAD: `724fe37ac4369781d4fd6511bb9a658e200a9931`  
현재 Checkpoint: `완료`
현재 진척률: `100%`
현재 판정: **데이터 품질 복구 완료 / 예측성능은 독립 정답 부재로 평가 불가**  
최종 bounded end state: `data_quality_fix_only`  
성능 판정: `NOT_ESTIMABLE / blocked_by_missing_outcome`  
final cube 연결: `false`

> 한 줄 결론: Phase52 BuildingHUB 누락은 23,276행에서 73,008행으로 복구했지만, 동일 정의의 독립 일반구×KSIC 중분류×연간 매출 actual이 0개이므로 후보 예측·수치 metric·운영 반영은 실행하지 않았다.

## 1. 실험 목적

Phase287의 목적은 기존 모델의 숫자를 즉시 조정하는 것이 아니다. 먼저 Phase52 BuildingHUB 수집 누락을 완전히 복구하고, 포항 남구·북구 × KSIC 중분류 × 연간 매출비중을 평가할 수 있는 독립 정답자료와 공식 공간귀속 근거가 실제로 존재하는지 outcome-blind하게 확인한다.

그 뒤 모든 hard gate를 통과한 경로가 있을 때만 후보·기간·가중치·비교도시·평가지표를 사전등록하고 한 번 평가한다. 근거가 부족하면 수치 성능을 만들지 않고 `blocked` 또는 `data_quality_fix_only`로 종료한다.

이번 단계의 세부 목표는 다음과 같다.

1. Phase52 pagination 오류 수정 및 포항 BuildingHUB 전수 재수집
2. 독립적인 일반구×KSIC 중분류×연간 매출 actual 탐색
3. F41 건설업과 F37 하수도업의 공간·산업·시점 개념 불일치 검증
4. 대체 고오차 업종의 공식 직접지표 탐색
5. 단일 경로 사전등록 후 일회성 독립평가 또는 fail-closed 종료
6. 기존 Phase279 및 final cube를 채택 gate 전까지 불변으로 보호

## 2. 이전 단계에서 확정된 기준

Phase286은 성능 개선 실험의 성공이 아니라, F41과 F37을 현재 증거로 독립검증할 수 없다는 사실을 확정한 단계다.

| 항목 | 확정 결과 |
| --- | --- |
| F41 데이터 가용성 | `FAIL`, 8/100 |
| F37 시설 공간매핑 | 14개 시설 모두 `FAIL` |
| 독립 holdout | 0개 |
| predictions | 0행 |
| numeric metrics | 0개 |
| red-team | `blocked_by_missing_evidence` |
| final cube 연결 | `false` |

고정 운영 기준선은 다음과 같다.

| 평가축 | 기준선 | Phase287 역할 |
| --- | ---: | --- |
| 시 산업 중분류 구조 | Phase44/45 MAE `8.4941%p` | 운영 앵커 |
| 읍면동×중분류 공간구조 | Phase278 MAE `2.8744%p` | 운영 공간비중 |
| 남구·북구 중분류 매출구조 | Phase279 MAE `8.8019%p` | 독립검증 시 비교 기준 |
| 다해상도 회계 최대오차 | `4.657e-10` 이하 | 무결성 상한 |

2026-08-11에 Phase286 수집·검증, 성능 파이프라인, 제출지표, Phase283 회계 27/27, 포스터, `git diff --check`를 재실행해 모두 PASS했다. 따라서 Phase287의 변경 효과는 이 기준에서 분리해 판단할 수 있다.

## 3. Phase52에서 발견된 치명적 입력 결함

기존 수집기는 API에 `numOfRows=1000`을 요청했지만 실제 응답은 page당 100행이었다. 그런데 page 수를 `ceil(totalCount / 1000)`으로 계산해 대부분의 데이터를 수집하지 않았다.

| 지역 | API 전체행 | 기존 수신행 | 기존 수집률 |
| --- | ---: | ---: | ---: |
| 포항 전체 | 73,008 | 23,276 | 31.881% |
| 남구 | 42,910 | 10,494 | 24.456% |
| 북구 | 30,098 | 12,782 | 42.468% |

남구와 북구의 누락률이 다르므로 기존 건축활동 공간비중에는 방향성 편향이 생길 수 있다. 이에 따라 Phase285에서 보고된 F41 `7.169%p`와 관련 top-project·LOO 수치는 성능 증거에서 폐기한다.

완전 재수집 후 기존 값과 비교하더라도 이는 `discovery_data_quality_audit_only`다. 2024 actual이 이미 노출됐으므로 독립 성능 개선 근거로 사용할 수 없다.

### 복구 결과

| 항목 | 기존 Phase52 | Phase287 복구 | 판정 |
| --- | ---: | ---: | --- |
| 포항 수신행 | 23,276 | 73,008 | 전수 pagination 복구 |
| 남구 수신행 | 10,494 | 42,910 | 법정동 partition 기준 회수 |
| 북구 수신행 | 12,782 | 30,098 | 법정동 partition 기준 회수 |
| 지원 법정동 partition | 미검증 | 257 | 전 partition 재조회 안정 |
| manifest row | 불완전 | 867 | collection page 862 + support probe 5 |
| missing PK | 미검증 | 0 | 관측 PK 무결성 PASS |
| exact/cross-page duplicate | 미검증 | 0 | PASS |
| same-PK conflict | 미검증 | 0 | PASS |
| 단위테스트 | 결함 미탐지 | 15/15 PASS | pagination·retry·resume·schema 포함 |

`raw rows = stable totalCount = observed unique PK = 73,008`은 현재 동결된 257개 법정동 조회 universe에서 강한 수집 무결성 증거다. 다만 국토부/BuildingHUB가 `totalCount`와 `mgmPmsrgstPk`의 공식 개체 cardinality 관계, 폐지·변경 법정동 규칙, 스냅샷 시점을 문서화하지 않았으므로 terminal status는 `LIMITED_PK_SEMANTICS`이며 historical completeness PASS로 승격하지 않는다.

## 4. 현재 진행상황

### Checkpoint 진행표

| Checkpoint | 누적 목표 | 상태 | 현재 근거 |
| --- | ---: | --- | --- |
| 저장소·Git·기존 결과 재현 | 8% | 완료 | 기준선·회계·포스터·diff-check PASS |
| Agent Round 0 독립 상황감사 | 15% | 완료 | A~J memo 10개 및 registry·preregistration skeleton 완료 |
| Phase52 코드 수정·단위테스트 | 27% | 완료 | 15개 deterministic test·py_compile·diff-check PASS |
| Phase52 완전 재수집·coverage 감사 | 40% | 완료 | 257 partitions·867 pages·73,008행, verifier PASS, terminal LIMITED |
| 독립 actual·공간귀속 source registry | 55% | 완료 | H1 PASS=0, outcome audit·schema-only request spec 완료 |
| cross-review·Sol 단일 route lock | 67% | 완료 | `no-performance-route`, `data_quality_fix_only` |
| outcome-blind 사전등록 | 75% | 완료 | skeleton NOT_LOCKED, H1 FAIL 시 수치평가 금지 |
| 선택 경로 평가 또는 fail-closed | 88% | 완료 | holdout 0·prediction 0·numeric metric 0, verifier PASS |
| red-team·회계·재현성 감사 | 96% | 완료 | 재현성·회계·Git PASS, red-team `blocked_by_missing_evidence` |
| 최종 handoff·scoped Git | 100% | 완료 | 5개 scoped commit 및 원격 branch push, 기존 staged 11 보존 |

### 독립 전문가 검토 현황

| 역할 | 상태 | 현재 판정 |
| --- | --- | --- |
| A. 저장소·계보 감사 | 완료 | Phase52 완전 재수집은 data-quality repair로 GO, 성능평가는 NO-GO |
| B. BuildingHUB 수집 감사 | 완료 | 실제 page size 기반 전수회수와 PK/totalCount hard gate 조건부 GO |
| C. 공식 outcome 탐색 | 완료 | 공개 KOSIS `FAIL_GEOGRAPHY`, 경제총조사 `LIMITED_SUPPRESSION`, MDIS/RDC `UNKNOWN_REQUIRES_CONTACT` |
| D. 지역계정 방법론 | 완료 | 수행지 activity를 사업체 소재지 매출로 직접 해석하는 것에 veto |
| E. F41 건설 전문감사 | 완료 | 현 성능 route NO-GO, 공식 기성·토목·귀속 bridge 확보 시에만 재개 |
| F. F37 서비스권역 감사 | 완료 | 즉시 share 산출 NO-GO, 공식 처리구역·유량계 원장 확보 시에만 재개 |
| G. 대체 업종 경로 탐색 | 완료 | C30·M70·M71 모두 independent actual/historical vintage/귀속 gate 미충족 |
| H. 공간·KSIC 교차검증 | 완료 | 두 일반구 후보 5개 확인, 비교도시 동일 매출표는 미확인 |
| I. 검증 사전등록 감사 | 완료 | `NOT_LOCKED / SKELETON_NOT_CONFIRMATORY`, 수치평가 미승인 |
| J. 데이터 provenance·vintage 감사 | 완료 | source ledger 33행, 로컬 원문 20개 SHA 일치 |
| L. 최종 adversarial red-team | 완료 | BuildingHUB fix만 제한 승인, performance·final cube 불승인 |
| M. 재현성·회계·Git 감사 | 완료 | pagination·전체 pytest·회계·보호경계 PASS, 성능은 NOT_ESTIMABLE |

## 5. 현재까지 확보한 공식자료 및 가용성 판정

### 독립 actual

- 공개 KOSIS 사업체수·종사자수 표는 매출 actual이 아니며, 일반구×KSIC 중분류×연간 매출이라는 target geography를 충족하지 못한다.
- 경제총조사는 저빈도 benchmark 가능성이 있으나 일반구 분리, KSIC 중분류, 매출 필드의 동시 제공과 비밀보호 마스킹 여부가 미확정이다.
- MDIS/RDC는 제한접근 경로가 있으나 요청 집계표의 생성·반출 가능성이 확인되지 않았다.
- 포항·안양·안산·천안·전주의 두 일반구 구조는 metadata 후보로 고정했지만 아직 discovery/holdout으로 선정하지 않았다.
- 현재 독립 actual availability `PASS`는 0개다.

### F41 건설업 직접지표

- 가장 직접적인 후보는 공사 수행지 기준 당해연도 기성액이다.
- BuildingHUB 인허가·착공·사용승인 연면적은 수행지 건축활동 proxy이며 사업체 소재지 매출 actual이 아니다.
- 건축과 토목, 민간과 공공, 원도급과 하도급, 공사기간별 기성을 함께 설명하지 못하면 F41 전체 성능 주장을 할 수 없다.
- current snapshot은 과거 시점에 관측 가능했던 historical vintage가 아니다.

### F37 하수도업 직접지표

- 2015~2024 한국환경공단 공식 CSV와 포항 124 facility-year, 14개 canonical facility는 확보돼 있다.
- 그러나 시설별 남구·북구 공식 service fraction이 없고 시설 소재지는 실제 하수 발생권역이 아니다.
- 2015~2016 `처리량`을 명시적 방류량으로 바꿔 해석할 수 없다.
- 공식 처리구역 GIS·연도별 처리인구/발생량 또는 관로·유량계 원장이 없으면 후보 share를 계산하지 않는다.

### 대체 업종

- C30 공장등록 자료는 공장 소재 단서이지만 연도별 생산·출하액과 immutable historical vintage가 확인되지 않았다.
- M70 NTIS 연구비는 수행기관 주소와 실제 수행지가 다를 수 있고 국가R&D 분류가 KSIC 70과 동일하지 않다.
- M71 입찰공고 금액은 계약·검수·실제 수행지·공급자 KSIC 매출을 뜻하지 않는다.
- 따라서 현재 대체 route도 모두 NO-GO이며 proposal 또는 성능식을 만들지 않았다.

## 6. 이번 단계에서 개선된 점

현재까지 예측 MAE 개선은 입증되지 않았다. 대신 실험의 데이터 품질과 과대주장 방지 수준이 다음과 같이 개선됐다.

1. BuildingHUB 회수량을 23,276행에서 73,008행으로 49,732행 늘려 기존 대비 약 3.14배로 복구했다.
2. 31.881%만 회수된 자료가 verifier를 통과하던 원인을 실제 page size 100과 요청 page size 1,000의 불일치로 특정하고 재발 방지 테스트를 추가했다.
3. 남구 24.456%, 북구 42.468%라는 비대칭 누락을 확인해 기존 F41 공간비중과 7.169%p 발견값을 성능 증거에서 폐기했다.
4. 257개 partition·862개 collection page·5개 support probe의 raw byte, hash, retry/resume, schema, 재조회 안정성을 기록해 수집 재현성을 확보했다.
5. `raw row completeness`, `totalCount 안정성`, `observed unique PK integrity`, `official entity semantics`를 서로 다른 판정으로 분리했다.
6. 매출 actual, 물리 activity actual, 매출 proxy를 분리하고 수행지·시설 소재지·서비스권역·사업체 소재지의 공간개념을 구분했다.
7. 남구와 북구를 독립 표본 2개로 세는 pseudo-replication을 금지했다. 두 구의 share는 실질적으로 1 자유도다.
8. 독립 actual이 없을 때 prediction과 numeric metric을 만들지 않는 fail-closed runner/verifier를 구현했다.
9. 기존 운영 파이프라인, 27개 해상도 회계, poster, 보호 26개 경로, 기존 staged 11개가 불변임을 재현성 감사로 확인했다.
10. red-team 지적에 따라 verifier가 raw JSON을 직접 다시 파싱해 universe set, response metadata, schema, PK set, 행정코드, partition 간 중복과 `totArea` 유효성을 재계산하도록 보강했다. 결과는 73,008행·73,008 unique PK·cross-partition 중복 0·양수 면적 64,950·0 면적 8,058·결측 0으로 PASS했다.

중요하게도 위 개선은 **입력 품질·검증 절차의 개선**이다. Phase279 대비 MAE, 최대 셀 오차, holdout 승률 또는 통계적 유의성 개선을 뜻하지 않는다.

## 7. 현재 제약사항과 한계

### 정답자료 제약

- 포항 일반구×중분류 매출 actual은 2024 한 시점만 확인됐고 이미 discovery에 사용됐다.
- 동일 정의의 독립 비교도시 actual이 현재 0개다.
- actual이 1개만 확보돼도 채택 상한은 제한후보다. 통계적 유의성 주장은 불가능하다.

### 시점·vintage 제약

- BuildingHUB는 current snapshot이며 historical as-of archive가 아니다.
- 현재 내려받은 과거 연도 파일도 당시 공개본인지, 이후 소급수정된 현재 첨부본인지 분리해야 한다.
- 2024 outcome을 본 뒤 선택한 변수·기간·가중치는 confirmatory 후보가 될 수 없다.

### 공간·산업 정의 제약

- 사업체 소재지 매출과 공사 수행지 활동은 estimand가 다르다.
- 시설주소와 하수 서비스권역도 다르다.
- 비교도시의 행정구 수와 경계 변경, KSIC 9·10·11차 revision을 고정하지 않으면 같은 metric을 비교할 수 없다.

### 통계적 제약

- 남구·북구 share는 합이 1인 2-part composition이므로 city-year당 독립 정보는 1개다.
- 구 cell 단위 bootstrap·유의성·개선건수 계산은 금지한다.
- holdout이 0개인 현재는 개선폭, 유의성, 최대악화, bootstrap을 계산할 수 없다.

### Git·재현성 제약

- 작업트리에 기존 전국 Phase267/268 staged 파일 11개와 다른 포항 변경이 함께 있다.
- Phase287은 명시적 pathspec만 stage·commit해야 하며 `git add .`을 사용하지 않는다.
- legacy Phase52 raw/output, Phase279, Phase45/277/282 보호 산출물은 덮어쓰지 않는다.

재현성 감사에서 pagination test 15/15, 전체 pytest 188개, Phase287 두 verifier, 기존 성능 파이프라인 verifier, 제출지표 verifier, Phase283 회계 27/27, 포스터 verifier, `git diff --check`가 모두 PASS했다. 회계 최대오차는 `4.657e-10` 이하를 유지했다. 이 PASS는 코드·회계·보호경계의 재현성 판정이며 Phase287 예측성능 PASS가 아니다.

## 8. Phase52 검증 결과와 남은 제한

새 수집기는 요청한 `numOfRows`로 page 수를 계산하지 않는다. 다음 기술 검증은 모두 통과했다.

1. 실제 반환행을 기준으로 마지막 page까지 순차 수집
2. early empty, non-progress, repeat-only page fail-fast
3. missing·duplicate·conflicting PK 0건
4. schema 제거·형변환·필수열 결측 실패, additive schema 분리
5. 5xx·timeout 재시도, 중단 후 resume, raw response hash 기록
6. 257개 지원 법정동 partition의 stable total과 관측 PK reconciliation
7. 선택 page 전부 re-probe stable
8. 요청 1,000/실제 100, duplicate, retry, early empty, schema drift, resume, partition overlap 등 15개 deterministic test PASS

남은 제한은 다음 두 가지다.

- `LIMITED_PK_SEMANTICS`: `totalCount`와 permit PK가 공식적으로 어떤 개체·변경이력을 세는지 미확정
- `LIMITED_EFFECTIVE_DATE`: 257개 법정동 universe가 과거 각 연도에 유효했던 전체 경계를 포괄하는지 미확정

따라서 산출물의 허용 의미는 `current_retrieval_with_consistency_checks`와 `current_snapshot_retrospective_reconstruction`이다. historical backtest predictor, atomic snapshot, historical vintage 또는 F41 매출 actual로 승격하지 않는다.

## 9. 고정된 실험 규칙

1. 2024 포항 F41/F37 actual은 discovery로만 사용한다.
2. Phase52 완전 재수집 전 기존 F41 발견값은 성능 증거로 사용하지 않는다.
3. current snapshot을 historical vintage로 부르지 않는다.
4. 수행지·시설 활동을 사업체 소재지 매출과 동일시하지 않는다.
5. hard gate를 모두 통과한 단 하나의 route만 평가한다.
6. 평가 실패 후 다른 업종·도시·기간·가중치로 pivot하지 않는다.
7. 독립 actual이 0이면 predictions는 0행, metrics는 status-only로 남긴다.
8. 채택 gate 전까지 Phase279와 final cube를 수정하지 않는다.
9. 합계 일치·Denton 정합성은 회계 무결성일 뿐 예측 정확도 증거가 아니다.
10. 모든 target 값은 route·split·formula·stop rule의 hash 동결 이후에만 연다.

## 10. 남은 작업과 다음 실험 재개조건

### 현재 Phase287 마감 상태

- 최종 fail-closed runner/verifier와 전체 회귀검증 재실행 완료
- 다음 실험 handoff와 재개 프롬프트 작성 완료
- Phase287 path만 scoped commit하고 기존 staged 11개 보존 완료
- `codex/pohang-phase287-evidence-recovery` 브랜치 push 완료
- Goal 내부 잔여 작업 없음

### 다음 성능 실험을 열기 위한 P0 조건

첫 단일 외부행동은 작성 완료된 schema-only MDIS/RDC 문의서를 실제 기관 문의로 전환하는 것이다. 현재 문서는 `DRAFT_NOT_SENT`이며 임의로 발송하지 않았다.

문의 결과가 다음 조건을 서면으로 충족할 때만 새 성능 실험을 시작한다.

1. 일반구 소재지×KSIC 중분류×연간 매출의 동일 모집단·동일 정의 제공 가능
2. 포항·안양·안산·천안·전주의 고정 universe에서 값 비열람 availability count 제공
3. 최소 2개 독립 city-year에서 양쪽 일반구 cell 사용 가능
4. suppression·잔차복원 금지·반출 규칙 확인
5. KSIC revision, 기준연도, release/revision date, provisional/final 상태 제공

P0가 PASS하면 실제 값은 열지 않은 채 route 1개, 후보 1개, split, baseline, metric, control, 즉시 중단조건과 모든 input hash를 먼저 동결한다. 그 뒤 holdout을 한 번만 열어 평가하며 실패 후 업종·도시·기간·가중치 pivot은 허용하지 않는다.

## 11. 목표 종료상태

Phase287은 다음 중 하나로만 종료한다.

| 종료상태 | 의미 |
| --- | --- |
| `validated_and_adoptable` | 독립 actual과 모든 gate를 통과해 운영 채택 가능 |
| `validated_limited_candidate` | 개선은 관찰됐지만 holdout 수 또는 외삽 한계로 제한후보 |
| `validated_rejected` | 독립평가에서 비개선·악화 또는 control 실패 |
| `blocked_by_missing_outcome` | 독립 매출 actual 부재 |
| `blocked_by_missing_spatial_attribution` | 공식 공간귀속 부재 |
| `blocked_by_missing_historical_vintage` | 당시 관측가능 vintage 부재 |
| `blocked_by_api_or_source_failure` | API·원자료 완전성 복구 실패 |
| `data_quality_fix_only` | Phase52 결함은 고쳤지만 성능평가 hard gate는 미충족 |

현재 최종 상태는 질문별로 분리해 확정한다.

- Phase287 bounded Goal: `data_quality_fix_only`
- BuildingHUB 수집: `LIMITED_PK_SEMANTICS / LIMITED_EFFECTIVE_DATE`
- 성능 실험: `NOT_ESTIMABLE / blocked_by_missing_outcome`
- 후보 route: `no-performance-route`
- holdout·prediction·numeric metric: `0 / 0 / 0`
- Phase279·final cube: 변경 없음 / `false`

이는 실패를 숨긴 표현이 아니다. 수집 결함은 실제로 복구됐지만 성능을 판단할 정답자료가 없어 정확도 개선 여부를 모른다는 뜻이다.

## 12. 성능 채택 최소조건

- 동일 target 정의의 독립 city-year 최소 2개 또는 사전 분리된 discovery/holdout 도시
- 동일 모집단 기준에서 Phase279보다 개선
- holdout이 정확히 2개면 2/2 개선
- 최대 셀 악화 `2%p` 이하
- 신규 `20%p` 초과 셀 0개
- 공간귀속률·결측률·coverage·대형사업 민감도 보고
- spatial permutation, t+1 placebo, F42 또는 사전등록 대체 control 통과
- 회계 최대오차 `4.657e-10` 이하 유지
- 최종 red-team `approve`

하나라도 충족하지 못하면 final cube에 연결하지 않는다.

## 13. 현재 결론

현재 모델의 예측 성능이 개선됐다고 말할 수 없다. Phase287의 확정 성과는 기존 건축자료가 31.881%만 수집된 원인을 고치고 73,008행을 회수했으며, 그 복구 결과를 독립 성능처럼 해석하지 않도록 격리한 것이다. F41·F37·대체업종에는 동일한 공식자료·공간귀속·시점·독립 actual gate를 적용했고, H1 독립 outcome PASS가 0개이므로 모든 성능 route를 무점수로 닫았다.

Phase287의 내부 작업은 완료됐다. 다음 단계는 `DRAFT_NOT_SENT`인 MDIS/RDC schema-only 문의를 사용자 또는 담당자가 승인·발송하는 외부 절차다.

다음 성능 개선 실험은 MDIS/RDC의 서면 회신으로 H1이 PASS하고, 실제 값 비열람 상태에서 사전등록이 hash-lock된 뒤에만 재개한다.
