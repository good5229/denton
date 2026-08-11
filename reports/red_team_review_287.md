# Phase287 독립 Adversarial Red-Team Review

## 판정

`overall_verdict: blocked_by_missing_evidence`

- **데이터 품질 fix:** BuildingHUB의 현재 스냅샷 페이지네이션 수집은 절차적으로 제한 승인할 수 있다. 독립 재계산에서도 동결 universe 257/257, 원시 행 73,008, 비결측 PK 73,008, 전역 유일 PK 73,008, 파티션 간 PK 중복 0, raw/manifest 불일치 0이었다.
- **performance:** 승인할 수 없다. 독립 outcome이 한 건도 가용하지 않고, route/prereg/holdout이 잠기지 않았으며, BuildingHUB worksite 면적과 F41 establishment 매출 사이의 producer-location/기간/업종 bridge가 없다. `final_cube=false`를 유지해야 한다.
- 위 절차적 제한 승인은 수집기가 **현재 조회 시점의 API 응답을 빠짐없이 순회했다는 관측 증거**에만 적용된다. 공식 PK cardinality, 역사시점 entity universe, 원자적 snapshot, 성과 개선, 최종 cube를 승인하지 않는다.

## 가장 강한 반대설명

Phase52 누락을 고친 뒤 나타날 수 있는 어떤 남·북 차이도 모델 정확도 개선이 아니라 **현재 시점 permit/worksite ledger의 선택·개정 효과와 소수 초대형 관측 PK의 면적 지배**일 수 있다. 독립 raw 감사에서 북구 `totArea` 합계 중 상위 1개 관측 PK가 45.3%, 상위 10개가 92.0%, 상위 100개가 94.1%를 차지했다. 도시 전체 상위 PK를 0/1/10/100개 제외했을 때 남구 면적 비중은 각각 88.15%/93.15%/98.69%/98.42%로 움직였다. 이는 Target을 보지 않은 현재 자료만으로도 남·북 feature가 project concentration에 매우 민감함을 보인다.

더 근본적으로 BuildingHUB는 건축 **worksite** 기록이고 요청 outcome은 F41 **establishment/producer location** 매출이다. F41/F42, 건축/토목, 공공/민간, 원도급/하도급, 현장/사업체 귀속과 earned-period를 잇는 공식 bridge가 없다. 따라서 페이지 누락을 완전히 고쳤더라도 그 결과가 F41 매출을 설명한다는 해석은 식별되지 않는다. current-vintage 재조회, 분류 개정, suppression, 행정구역 변화, 초대형 사업 하나가 모두 “개선”처럼 보일 수 있다. 독립 outcome 자체가 없으므로 이 반대설명을 기각할 증거가 현재 없다.

## 검토 범위와 비노출 준수

- 첨부 Goal 원문 1,738행 전체, Phase287 Round0 10개, cross-review 12개, delta A/B/J, Sol Round2 및 final decision을 전부 검토했다.
- BuildingHUB collector/test/verifier/report/manifests, outcome availability audit/request spec/registries, preregistration skeleton, fail-closed runner/verifier/report/decision/manifests를 검토했다.
- 이 review는 Target actual 파일, Phase279 성능 산출물, 후보 성능값을 열지 않았다. 후보 평가나 Target을 사용하는 명령도 실행하지 않았다. fail-closed verifier의 출력은 상태와 행 개수만 확인했다.
- 원시 BuildingHUB 페이지는 수집 무결성·PK·면적 분포 감사에만 읽었다. 이는 outcome/performance 값이 아니다.

## 필수 10문항

| # | 문항 | 독립 판정과 근거 | 귀결 |
|---:|---|---|---|
| 1 | **holdout 비노출** | 이 review와 기록된 실행에서는 `target_outcome_opened=false`, holdout 0, prediction 0, numeric metric 0이다. 그러나 이는 manifest/self-attestation과 현재 파일 상태의 증거이며, 동일 workspace의 Target-bearing artifact 전체에 대한 append-only 접근 로그나 독립 custodian 증명은 없다. 아직 holdout 배정 자체도 없다. | 현재 실행의 비노출은 지켰지만 향후 holdout firewall은 입증되지 않았다. Target 접근 전 custodian·ACL·접근 로그·동결 hash가 필요하다. |
| 2 | **outcome-blind city** | “현재 정확히 2개 일반구인 도시”라는 행정 기준으로 5개 도시 universe를 값과 무관하게 고정한 점은 타당하다. 반면 discovery/holdout split, city-year 순서, availability/suppression 발생 시 대체 규칙은 `PENDING`이다. 요청 회신의 가용성 패턴을 본 뒤 split을 정하면 outcome 값이 없어도 선택 편향이 가능하다. | 요청 전 deterministic split seed/알고리즘, 불가 도시 처리, stop rule을 잠가야 한다. 현재는 부분 충족이다. |
| 3 | **unique-PK coverage** | 독립 raw 재계산은 동결 universe 257/257, 법정동 페이지 862개와 support probe 5개, raw/nonempty/global-unique PK 각 73,008, 파티션 간 PK 중복 0, query-vs-item 행정코드 mismatch 0을 확인했다. 그러나 `mgmPmsrgstPk`의 공식 entity/cardinality 정의와 유효시점 universe는 미확립이다. | 관측된 현재 응답 집합의 PK 완결성은 강하게 지지된다. 공식 entity completeness나 역사적 completeness로 승격하면 안 된다. |
| 4 | **current-vintage 오해** | 실행물은 `current_retrieval_with_consistency_checks`, `current_snapshot_retrospective_reconstruction`, `atomic_snapshot=false`, `historical_vintage=false`로 올바르게 제한한다. legal-dong effective date도 `LIMITED_EFFECTIVE_DATE`다. | 문서상 오해 방지 guard는 통과했지만, 현재 수집을 2015–2025 당시 정보 집합으로 사용하는 것은 금지된다. |
| 5 | **worksite/establishment mismatch** | BuildingHUB worksite 허가면적에서 establishment-location F41 매출로 가는 공식 mapping이 없다. council/decision 문서도 이 bridge를 확보하지 못했다. | 현 route의 성능·인과 해석은 불허한다. 독립 official bridge가 없으면 BuildingHUB는 data-quality 참고자료일 뿐이다. |
| 6 | **suppression / missing / large project** | outcome source는 아직 0 PASS이고 suppression contract도 회신 전이다. suppressed/missing cell을 0으로 채우지 않는 원칙은 맞다. BuildingHUB raw에는 `totArea` 양수 64,950, 0값 8,058, blank/unparseable/nonfinite/negative 0이었지만 0의 업무적 의미는 별도 분류되지 않았다. 대형 관측 PK 집중은 위와 같이 극단적이며 기존 impact report에는 top-k/drop-one 민감도가 없다. | suppression ledger, explicit missing/structural-zero 구분, top-1/top-10/drop-one/winsorized 민감도, legacy-vs-complete 분포 변화가 없으면 feature 승인 불가다. suppressed 값을 역산하거나 대체 추정해서는 안 된다. |
| 7 | **multiple testing** | 현재는 후보 0, metric 0, pivot 0이므로 실제 다중검정은 발생하지 않았다. prereg skeleton의 family/window/weight 상한은 아직 `SKELETON_NOT_CONFIRMATORY`·`NOT_LOCKED`이고, source/city/route availability 탐색도 선택 자유도를 만든다. | 현재 zero-search guard는 통과한다. 향후 route·split·metric·window·weight·correction·stop rule을 outcome 접근 전에 잠그지 않으면 성능 평가 불가다. |
| 8 | **negative control** | H1 source가 0이어서 placebo geography/time/sector, permutation, leave-one-city/project 검정은 실행되지 않았다. 이는 올바른 fail-closed이지 negative-control 통과가 아니다. | negative-control evidence 없음. 사전 지정 control이 가능할 정도의 outcome과 표본이 확보되기 전에는 메커니즘 또는 성능 주장 불가다. |
| 9 | **degraded cells 숨김** | 평가 cell 자체가 0이므로 숨겨진 degraded cell이나 최대 하락폭을 산출할 수 없다. fail-closed report의 `NOT_ESTIMABLE`은 정직하지만 안전성 통과를 뜻하지 않는다. | 향후 모든 city×period×metric cell, missing/suppressed cell, worst degradation과 >20pp 하락을 함께 공개해야 한다. aggregate 개선만으로 승인하지 않는다. |
| 10 | **unauthorized cube** | BuildingHUB 및 independent-validation manifest/decision은 `final_cube=false`, performance authorization false이며 관련 verifier가 이를 확인했다. predictions는 header-only, metrics는 numeric blank인 status-only 1행이다. | 현재 unauthorized cube 흔적은 없다. outcome/route/prereg/holdout hard gate 전에는 wiring, candidate ranking, numeric metric 생성 모두 계속 금지한다. |

## BuildingHUB 절차 감사

### 확인된 강점

- 동결 universe 원본 hash와 run 내 frozen copy의 byte가 일치했다.
- 기대·manifest·coverage partition set이 모두 257개로 정확히 일치했고 missing/extra가 없었다.
- 862개 법정동 page raw를 다시 파싱해 manifest의 page/total/items/schema/PK-set/raw hash를 대조했으며 불일치가 0이었다. 별도 5개 row는 city/general-gu/legal support probe다. 따라서 “867 legal pages”가 아니라 “862 legal collection pages + 5 probe rows”로 표기해야 한다.
- 원시 73,008행 모두 PK가 있었고, 파티션 내부·파티션 간 중복 없이 전역 유일 73,008이었다. query와 item의 `sigunguCd`/`bjdongCd` mismatch도 0이었다.
- `totArea`는 구문 수준에서 blank/unparseable/nonfinite/negative가 0이었다.

### 남은 사각지대

1. 제공 verifier는 raw JSON에서 page metadata, item code, PK set, 전역 cross-partition overlap, `totArea`를 직접 재계산하지 않는다. 이 review의 일회성 독립 재계산은 현 artifact를 지지하지만, 그 invariant를 versioned verifier에 편입해야 지속 가능한 증거가 된다.
2. 선택한 첫/중간/끝 page 재조회 결과는 `STABLE_SELECTED_PAGES` 문자열만 남고 reprobe raw/attempt hash가 보존되지 않았다(`reprobe` 명칭 raw 파일 0). 사후 검증자는 당시 equality를 독립 재현할 수 없다.
3. city/general-gu 상위 shape가 `NOT_SUPPORTED_CROSSCHECK`라서 API 상위 합계와의 독립 reconciliation이 없다. 관측 파티션 합은 맞지만 API가 정의한 전체 entity universe라는 보증은 아니다.
4. 공식 PK 의미, snapshot token/as-of timestamp, legal-dong 유효기간이 없다. 현재 조회 결과를 역사적 feature로 해석할 수 없다.
5. 기존 impact report는 partition별 수량을 보여줄 뿐, Goal이 요구한 legacy-vs-complete 연도/상태/용도/면적 분포, 남구 비중 변화, top-project 변화, missing/대형사업 집중도를 고정하지 않았다. 특히 위 top-k 결과 때문에 이 누락은 실질적이다.

## Outcome, preregistration, fail-closed 감사

- outcome registry와 availability audit에는 `PASS_PUBLIC` 또는 `PASS_RESTRICTED_ACCESS`가 0이다. 동일 정의의 비교도시×연도 outcome이 없고 H1이 성립하지 않는다.
- 공식 요청서는 disclosure/suppression/coverage를 값과 분리해 묻는 구조는 적절하지만 `DRAFT_NOT_SENT`다. 회신도 계약도 없다.
- city universe는 고정됐지만 split이 없고 preregistration은 `SKELETON_NOT_CONFIRMATORY`, `NOT_LOCKED`다. skeleton을 confirmatory protocol로 간주하면 안 된다.
- fail-closed runner는 holdout 0, prediction 0, numeric metric 0, `NOT_ESTIMABLE`, `final_cube=false`를 산출했다. 이 산출은 적절하다.
- 다만 independent-validation manifest는 runner/verifier/test, red-team/repro 근거, 명령·library version을 충분히 hash하지 않고 일부 상태를 파일 존재로만 판정한다. runner도 BuildingHUB verifier를 직접 호출하지 않고 PASS 문구를 기록한다. 이번 review가 verifier를 별도로 실행했지만 reproducibility chain은 보강해야 한다.

## 재개를 위한 최소 조건

1. official data request를 값 비노출 채널로 보내고, 5개 도시의 동일 정의 F41 outcome coverage/disclosure/suppression 계약을 먼저 받는다.
2. 그 회신을 보기 전에 city split, unavailable-city 처리, route priority/stop rule, metric/window/weight, multiplicity correction, negative controls, degraded-cell 공개 규칙을 hash-lock한다.
3. worksite-to-establishment, F41/F42, 건축/토목, 공공/민간, 귀속지, earned-period를 잇는 공식 mapping을 확보한다. 없으면 BuildingHUB 성능 route를 폐기한다.
4. BuildingHUB verifier에 exact universe set, raw-to-manifest semantic recomputation, cross-partition PK, query-item code, area finite/missing category, top-k sensitivity를 넣고 reprobe raw/hash를 보존한다.
5. legacy-vs-complete impact audit를 완성하되 Target/Phase279/candidate performance를 열지 않는다.
6. 위 hard gate가 모두 통과된 뒤에만 독립 custodian 아래 단 한 번의 locked evaluation을 허용한다. 그 전의 상태는 계속 `no-performance-route`다.

## 검증 실행 기록

| 검사 | 결과 |
|---|---|
| `env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -p no:cacheprovider -q tests/test_phase287_buildinghub_pagination.py` | PASS — 15 passed in 0.60s |
| `env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py` | PASS — terminal `LIMITED_PK_SEMANTICS`, manifest rows 867, coverage rows 263, protected paths 26, staged 11 unchanged |
| `env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/verify_phase287_pohang_independent_validation.py` | PASS — `NOT_ESTIMABLE`, holdouts 0, predictions 0, numeric metrics 0, final cube false |
| 독립 read-only raw/partition/PK/area 재계산 | PASS for observed artifact — universe 257/257, legal pages 862 + probes 5, raw/nonempty/global-unique PK 73,008, cross-partition PK 0, raw/manifest mismatch 0 |
| scoped Git diff-check 및 review whitespace/conflict-marker scan | PASS — tracked/staged scoped `git diff --check` 각 exit 0; untracked review의 no-index check는 whitespace 진단 0건(새 파일 차이로 예상된 exit 1); `rg` trailing-whitespace/conflict-marker match 0건 |

## 최종 결론

현재 산출물은 “페이지네이션 누락을 고친 현재 BuildingHUB 수집”으로만 보존할 가치가 있다. 이는 독립 outcome, 식별 가능한 mapping, 잠긴 preregistration, negative controls, cell-level degradation audit를 대신하지 않는다. 가장 유리한 현재 증거에서도 초대형 관측 PK 집중과 current-vintage/worksite mismatch라는 대안 설명을 제거할 수 없으므로 최종 판정은 `blocked_by_missing_evidence`다.
