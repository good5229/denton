# 포항 F41 직접지표 독립검증 Goal 상태

갱신시각: 2026-08-11 Phase286 Goal 종료 및 scoped push 완료

## Goal objective

전문 subagent의 독립 자문·교차검토·red-team을 거쳐 F41 종합건설 건축활동 직접지표를 독립 holdout으로 검증하고 채택·제한후보·기각·검증불가 중 하나로 판정한다. F41 독립검증 자료가 구조적으로 없을 때만 F37 하수처리 후보로 한 번 전환한다.

## Verifiable stopping condition

다음 중 하나를 증거로 완료한다.

- F41: 독립 평가연도 2개 이상 또는 outcome-blind discovery/holdout 도시 분리 후 Phase279 동일 모집단 비교와 최종 판정
- F41 불가: 자료부재가 입증된 뒤 F37 독립검증 또는 검증불가 판정
- 두 lane 모두 불가: 공식 actual·비교도시·vintage·공간귀속 감사, 재개조건과 요청 데이터 사양, 기존 운영모형 유지 판정

모든 경우 source registry, 사전등록, 셀별 결과 또는 검증불가 증거, red-team review, 재현성 감사, 회계감사, 재실행 명령이 필요하다.

## 현재 checkpoint

Checkpoint 6 — 완료

## 진척률

100%

## 완료된 증거

- Goal 원문 전체를 읽고 bounded scope와 F41→F37 단일 fallback 규칙을 확인함.
- 권위 보고서 7개와 manifest/status 5개를 현재 작업트리에서 확인함.
- 상위 `AGENTS.md`를 읽었고 저장소 내부 `docs/index.md` 부재를 확인함. 변경 기록은 `docs/dev-wiki/log.md`에 생성함.
- 시작 Git: branch `main`, HEAD `c49329b4ac904f1c182aa911654bebbcc2782d3a`; 전국 Phase267/268 staged 변경 존재.
- Phase285 run/verify, 포항 성능 파이프라인, 제출지표, Phase283 27개 회계감사, 포스터 검증, `git diff --check` 모두 PASS.
- Round 1 독립 memo 5개와 source registry·comparison-city feasibility 표를 완료함.
- 포항 남·북구×중분류 매출 actual은 2024 한 해만 확정되어 discovery로 잠김.
- 동일 정의의 일반구×F41 매출 actual을 가진 비교도시는 현재 0개로 확인됨. KOSIS 2015 경제총조사는 정의·KSIC·일반구 코드를 더 확인해야 하는 partial-match 재개 경로임.
- BuildingHUB은 수행지 구 집계가 가능하지만 historical vintage가 아닌 current snapshot임.
- 지정 교차검토 6개를 별도 파일로 완료함.
- Phase52 BuildingHUB 수집기의 under-pagination을 독립 재현함: 포항 `total_count=73,008`, `received_rows=23,276`(31.88%), 남구 24.46%, 북구 42.47%.
- 불완전·차등 수집을 입력으로 쓴 Phase285 F41 7.169%p 발견값을 성능 증거에서 폐기함. P1 가설 자체만 재수집 후 다시 discovery 할 수 있음.
- `reports/pohang_experiment_council_decision.md`를 완성하고 F41 가용성 8/100, FAIL로 판정함.
- Goal의 단일 fallback 조건이 충족되어 F37 시설별 유입·방류량 경로로 전환함. 이후 다른 업종으로는 확장하지 않음.
- `reports/pohang_phase286_f37_preregistration.md`를 동결함. P1은 공식 서비스권역 가중 유입량 share, P2는 동일 권역 방류량 민감도로 제한함.
- 독립 actual 0개 또는 시설별 공식 남·북구 서비스 fraction이 없으면 candidate를 임의 산출하지 않고 데이터부재 판정을 내리도록 사전등록함.
- 한국환경공단 공식 2015~2024 원파일 10개를 원문 바이트·첨부파일명으로 보존하고 SHA256·등록일·UUID·attachment ID를 기록함.
- 포항 124 facility-year와 14개 canonical facility crosswalk를 정규화하고 로컬 재실행·검증을 PASS함.
- 포항시 공식 시설·기본계획 자료에서 시설별 남·북구 서비스 fraction을 확인하지 못해 mapping gate를 FAIL로 닫음.
- 시설 소재지를 서비스권역으로 대체하지 않았고 P1/P2 후보 share를 생성하지 않았으며 final cube도 미연결로 유지함.
- 사전등록 red-team이 `APPROVE_AUDIT_ONLY_FAIL_CLOSED`로 빈 결과·비추정 지표·데이터부재 결정만 생성하도록 승인하고 독립검증·후보계산·큐브연결은 기각함.
- Phase286 validation runner/verifier를 구현·재실행해 predictions 0행, numeric metrics 0개, holdout 0개, `not_estimable`을 PASS함.
- Phase45·277·282 보호 산출물의 실행 전후 SHA가 모두 동일하고 `wired_to_final_cube=false`임을 기계적으로 확인함.
- Goal 형식의 19개 절을 갖춘 Phase286 최종 실험 보고서를 생성함.
- 최종 red-team이 `blocked_by_missing_evidence`로 판정하고 Main agent의 성능 채택 override를 금지함. 단, audit-only 데이터부재 종료 증거는 충분하다고 확인함.
- LF 줄끝 고정 후 전체 지정 명령을 2026-08-11 10:51:13~10:51:20 KST에 재실행해 Phase286, 성능 파이프라인, 제출지표, Phase283 27/27 회계, 포스터, diff-check를 모두 PASS함.
- reproducibility_git_guard가 semantic hash·schema·encoding·guarded SHA·기존 전국 staged 11개 보존을 감사하고 PASS함.
- Phase286 33개 경로만 `39eff0e`로 scoped commit하고 `codex/pohang-phase286-fail-closed-audit` 브랜치에 push함.
- commit 후 기존 전국 Phase267/268 staged 11개가 정확히 보존되고 다른 unstaged·untracked 작업도 미변경임을 재확인함.

## 남은 blocker

- KOSIS 2015 경제총조사의 포항·비교도시 일반구 분리키, F41 비결측, 2024 사업체조사와의 정의 동등성 미확정
- F37 시설별 2015~2024 유입·방류량 원파일·포항 행은 확인했지만, 시설별 공식 서비스권역→남·북구 fraction이 공개되어 있지 않아 후보 산출 불가
- 2015~2016은 명시적 `방류량`이 아니라 `처리량`이며, 대부분 연도 원열에 유량 단위가 명시되지 않아 시계열 직접 비교에 추가 한계가 있음
- Phase52 pagination 수정·완전 재수집은 F41 성능재평가의 필수 선행조건이지만, 독립 actual·historical vintage 부재 자체를 해결하지는 못함
- 현재 Git index는 전국 Phase267/268 staged 변경을 포함하므로 포항 commit과 분리 필요

## 활성 subagent

- Round 1 완료: methodology_auditor, official_data_scout, construction_domain_reviewer, comparison_city_scout, codebase_mapper.
- Round 2 교차검토 완료. Round 3 council 결정은 experiment_director가 작성.

## 결정 로그

| 시각 | 결정 | 근거 |
| --- | --- | --- |
| 시작 | F41을 기본 lane으로 유지 | Goal의 사전 지정 기본 경로 |
| 시작 | 2024 포항 F41 7.169%p를 discovery evidence로만 취급 | 동일 actual을 이용한 source screen 결과 |
| Checkpoint 0 | 기존 운영모형과 정확도 경계를 재현한 뒤에만 신규 후보를 평가 | 모든 지정 검증 PASS |
| Checkpoint 0 | 기존 `.codex/config.toml`은 없으며 agent 설정을 새로 쓰지 않고 현재 subagent 도구 사용 | 설정 덮어쓰기 방지 |
| Round 1 | F41 확인 후보는 `t-1 건축허가 연면적 남구비중` 1개로 동결 | Phase285의 18개 source screen에서 이미 선택된 discovery 가설이므로 추가 탐색 금지 |
| Round 1 | 독립 평가단위를 city-year의 남구 share AE로 정의 | 남·북구는 2개 독립 표본이 아닌 1자유도 composition |
| Round 1 | Phase286은 evaluation-only로 격리하고 Phase45·277·282를 건드리지 않음 | Phase279는 현재도 final cube allocator가 아닌 validation axis |
| Round 2 | Phase52 입력 불완전성으로 Phase285 F41 7.169%p를 성능 증거에서 폐기 | 요청 1,000행과 달리 API가 100행만 반환했으나 page 수를 `ceil(total/1000)`으로 계산 |
| Round 2 | 현 F41 gate를 PASS로 승인하지 않음 | exact 독립 actual 0개, historical vintage 부재, 비교도시 3~4구와 Phase279 2구 차원 불일치, 수집 불완전성 |
| Council | F41 8/100 FAIL, F37로 단 1회 전환 | 독립 actual·vintage·collection completeness 세 veto 모두 실패 |
| Council | F37 시설 소재지 100% 귀속 금지 | 시설 소재지≠공식 하수 서비스권역; 권역 분배가 없으면 candidate를 산출하지 않음 |
| Data mapping | F37 mapping gate FAIL, 후보 share 미생성 | 공식 시설별 남·북구 서비스 fraction 부재; 시설 소재지 shortcut 금지 |
| Prereg red-team | audit-only fail-closed만 승인 | 독립검증·후보 계산·cube 연결은 기각 |
| Phase286 validation | `not_estimable`, prediction 0행, numeric metric 0 | mapping FAIL과 holdout 0을 성능 수치로 대체하지 않음 |
| Final red-team | `blocked_by_missing_evidence` | 성능 증거 없음; data-unavailable 종료 계약만 충분 |
| Reproducibility | PASS | semantic hash 안정, Phase45·277·282 SHA 불변, 전국 staged 11개 보존 |
| Git | `39eff0e` push 완료 | Phase286 33개만 commit; 기존 전국 staged 11개 보존 |

## 다음 단일 작업

Goal 종료 C. 다음 재개는 `reports/pohang_next_experiment_handoff_updated.md`의 P0 Phase52 완전 재수집부터 시작한다.
