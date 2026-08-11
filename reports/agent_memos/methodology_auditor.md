# 결론

현재 F41 설계와 Phase285 결과는 **외부검증이 아니다**. 2024 포항 F41 남구 매출비중을 확인한 상태에서 건축활동의 날짜축·집계기간·측정변수를 비교했고, 같은 2024 actual로 `t-1 건축허가 연면적`의 7.169%p 오차를 확인했다. 이는 타당한 가설발견(discovery)이지만 확인검증(confirmation)은 아니다. Phase279도 목표산업을 outer fold에서 제외한 2024년 산업 간 nested leave-one-industry-out이므로 target-industry leakage는 막지만, 시간 또는 도시가 분리된 외부검증은 아니다.

다음 실험은 계속할 가치가 있다. 다만 확인 단계에서는 **F41의 단 하나의 고정 후보**, 즉 `목표연도 t의 F41 매출비중 <- t-1 건축허가 연면적의 수행지 기준 남구비중`만 허용해야 한다. 포항 2024를 다시 평가하거나 착공·사용승인·다년 window·건수·blend 중 holdout에서 잘 맞는 것을 고르면 독립검증은 다시 무효가 된다. 비교도시의 숫자 outcome을 보기 전에 도시, 연도, KSIC 정의, 기준선 학습범위, 후보식, 결측·귀속·대형사업 처리와 판정 gate를 해시와 함께 동결해야 한다.

2개 구는 두 개의 독립 표본이 아니라 자유도 1인 하나의 composition이다. 남구 actual이 `s`, 예측이 `p`이면 북구 오차는 같은 크기이고, 두 구 평균 절대오차도 `|p-s|`와 같다. 따라서 구별 행을 두 개 표본처럼 세거나 구 단위 bootstrap을 해서는 안 된다. 1차 지표는 city-year별 남구 share absolute error(%p), 동치인 total-variation distance, 그리고 Phase279 대비 paired loss 차이로 두는 것이 맞다. bootstrap은 city-year를 유지한 채 **도시 cluster**를 재표집해야 한다. 평가도시가 하나이거나 독립 city-year가 2개뿐이면 신뢰구간·유의성 주장은 사실상 불가능하며, 수치가 좋아도 규칙 기반 제한후보가 상한이다.

# 확인한 증거

- `reports/pohang_next_experiment_handoff.md:137-162`는 Phase279가 2024년 산업 간 full nested 검증이며, F41의 Phase279 오차 22.712%p와 2023 허가연면적 후보 오차 7.169%p가 같은 2024 actual에서 발견됐다고 명시한다. `:229-232`는 남·북구 매출 actual이 2024 한 해뿐이라고 명시한다.
- `scripts/run_phase279_pohang_gu_sales_full_nested_cv.py:63-95`는 각 outer 산업을 제외한 다른 산업으로 48개 사양(share blend 21개, logit-ridge 27개)을 내부 선택한다. 이는 F41 target actual을 선택에 쓰지 않는 장점이 있지만, 같은 도시·같은 연도의 다른 산업 outcome을 사용하는 내부 산업 holdout이다.
- Phase279 상세 산출물에서 F41 actual 남구 매출비중은 0.129805, Phase279 예측은 0.356927, 절대오차는 22.712%p다. F42 actual은 0.603003, Phase279 예측은 0.607149, 오차는 0.415%p다. 따라서 F42는 후보 적용 대상이 아니라 scope creep을 확인하는 negative control이어야 한다.
- `scripts/run_phase285_pohang_historical_backtest_source_and_family_gate.py:275-306`은 날짜 3종(`permit/start/approval`) × 시작연도 3종(2023/2021/2020) × 측정값 2종(건수/연면적), 즉 F41에 대해 **18개 후보 사양**을 동일 2024 actual에 대조한다. 실제 `phase285_construction_gu_source_screen.csv`에서도 18개 F41 사양 중 2023 허가연면적 7.169%p가 최소오차다. 그러므로 7.169%p에는 winner's curse가 포함돼 있다.
- 같은 화면에서 다른 후보 대부분은 나빴다. 예를 들어 2023 허가건수 오차는 24.642%p, 2023 착공건수는 23.523%p, 2020~2023 연면적 후보들은 대체로 74~82%p였다. “건축자료 일반”이 강한 것이 아니라, 현재는 사후 선택된 하나의 사양만 강하다.
- 2023 허가연면적 816건의 남구비중은 0.201497이다. 원자료를 재집계하면 최대 한 건이 연면적의 32.6%, 상위 5건이 55.0%를 차지한다. 최대 한 건을 제외한 leave-one-project-out에서 후보오차는 최대 약 16.92%p로 Phase279보다 여전히 낮았지만, 결과가 소수 대형사업에 민감하므로 이 검사를 정식 gate로 사전등록해야 한다.
- `scripts/run_phase285_pohang_historical_backtest_source_and_family_gate.py:397-405`의 manifest 입력 해시는 공간입력과 Phase279 입력만 포함한다. 건축 이벤트 원자료, actual 원자료, 공표일·vintage와 매핑파일 해시는 포함하지 않는다.
- `scripts/verify_phase285_pohang_historical_backtest_source_and_family_gate.py:23-34`는 건축 화면 36행과 미채택 상태를 확인할 뿐, holdout 분리, release-date cutoff, 과거 snapshot, 수행지 귀속률, 후보 수 동결, 원자료 해시를 검증하지 않는다. 따라서 현재 verifier PASS는 독립검증을 증명하지 않는다.
- `reports/partial_statistics_estimation_phase285_pohang_historical_backtest_source_and_family_gate.md:80`은 올바르게 discovery-only라고 적지만, `:110`은 동일 2024 actual에 대한 후속 집계를 “외부검증”이라고 표현한다. 해당 표현은 방법론적으로 모순이며, 2024 포항은 앞으로도 discovery 전용으로 고정해야 한다.
- Phase278의 2.8744%p는 29개 읍면동×74개 산업의 다른 문제이고, F41 남·북구 연간 매출비중의 확인표본 수를 늘려주지 않는다. Phase278의 nested CV 성과를 F41 외부근거로 합산하면 안 된다.

# 실험을 계속할 조건

1. **엄격한 평가단위 확보**: 동일 정의의 F41 남·북구(또는 사전 지정 하위지역) 매출 actual이 최소 2개 독립 city-year에 있어야 한다. 정확한 외부 일반화 주장을 하려면 권고 기준은 2개 이상 도시 또는 총 4개 이상 city-year다. Goal의 최소치인 2개 city-year만 있으면 두 평가 모두 개선해야 하며 통계적 유의성을 주장하지 않는다. 독립 holdout이 하나면 제한후보까지만 허용한다.
2. **후보 하나만 동결**: 확인 후보는 `t-1 permit floor area south share` 한 개다. 착공, 사용승인, 건수, 비주거 분리, 누적 window, alpha blend는 이번 holdout에서 부차적으로도 선택하지 않는다. 꼭 계산한다면 exploratory 열로 봉인하고 다음 untouched holdout 전까지 승자를 바꾸지 않는다. F42는 후보가 아니라 negative control 한 개다.
3. **비교도시 outcome-blind 선정**: 도시 점수는 actual 연도 수, 정의·KSIC 일치, 하위지역 수, 건축자료 수행지 coverage, 경계 안정성, 접근성만 사용한다. F41 share, Phase279 오차, 후보오차, 남북 균형도는 점수에 사용하지 않는다. 수치 actual을 열기 전에 `comparison_city_feasibility.csv`, assigned role, 제외사유와 파일 hash를 확정한다. feasibility 확인 중 F41 숫자를 본 도시는 discovery로 강등한다.
4. **기준선의 두 버전 구분**: 1차 외부비교는 discovery 도시만으로 학습·동결한 Phase279 함수/계수를 holdout 도시에 적용한다. holdout 도시의 다른 산업 매출 actual로 Phase279를 재학습한 결과는 target-F41-out 내부 비교로만 별도 보고한다. 후자를 “도시 외부검증”이라고 부르지 않는다. 두 기준선 모두 후보와 정확히 같은 city-year·KSIC·비밀보호 처리 모집단에서 평가한다.
5. **2개 구용 지표**: city-year별 `AE_pp = 100*|predicted_south_share-actual_south_share|`를 1차 지표로 쓴다. 북구를 별도 독립 셀로 세지 않는다. 두 share의 WAPE는 `2*AE`로 정보가 중복되므로 보조지표로만 둔다. city-year별 Phase279 대비 `delta_loss = candidate_AE - baseline_AE`, 최대 악화, 10%p·20%p 초과 여부를 함께 보고한다. APE는 actual share가 작을 때 발산하므로 1차 지표로 쓰지 않는다.
6. **재표집 단위**: 여러 도시·연도가 있으면 도시를 cluster bootstrap하고 선택된 도시의 모든 연도를 함께 유지한다. 한 도시의 여러 연도만 있으면 연도 block 또는 leave-one-year-out 민감도를 쓰되, 독립도시 일반화로 해석하지 않는다. 1~2 city-year에는 bootstrap CI를 제시하지 말고 모든 셀의 정확한 paired 결과와 최악 시나리오를 제시한다.
7. **귀속·대형사업 사전 gate**: 수행지 구 귀속률을 레코드 수와 연면적 가중치로 모두 보고한다. 권고 최소치는 연면적 95%이며, 미귀속 면적을 전부 남구/북구에 배정한 양극단에서도 후보 우위가 유지돼야 한다. 동일 허가 중복·변경·취소 규칙, 0/결측 연면적 처리와 상위 1·5개 사업 집중도를 고정한다. leave-one-largest-project-out 또는 사전 정한 winsorization에서 우위가 사라지면 운영 채택하지 않는다.
8. **채택 gate**: 평균 paired delta가 음수이고, 복수 holdout의 과반(정확히 2개면 2/2)에서 개선하며, 어느 city-year도 Phase279보다 2%p 넘게 악화하지 않고, 신규 20%p 초과 셀이 0이어야 한다. share 합 1, 음수·비유한값·중복 0, 원자료와 매핑 hash 재현, red-team approve가 모두 필요하다.

# 즉시 중단할 조건

- holdout F41 actual 또는 후보오차를 본 뒤 도시·연도·window·측정값·blend·대형사업 처리 중 하나라도 바꾸면 현재 confirmation을 즉시 중단하고 해당 holdout을 discovery로 강등한다.
- 동일 정의의 독립 F41 매출 actual이 없거나, 비교도시 actual의 KSIC·매출 정의·하위지역 귀속이 Phase279 모집단과 맞지 않으면 F41 모델링을 중단하고 Goal 규칙에 따라 F37 가용성 gate로 전환한다.
- 과거 예측시점에 이용 가능했음을 입증할 release date/vintage가 없고 현재 snapshot에서 취소·변경을 소급 반영했다면 실시간·pseudo-holdout 주장을 중단한다. 최종 수정자료 기반 구조연구로만 낮춰 표현한다.
- 확인 holdout의 후보 AE가 Phase279 이상이면 기각한다. 복수 holdout 중 하나라도 2%p 초과 악화하거나 신규 20%p 초과 셀이 생겨도 기각한다.
- 수행지 귀속률이 unknown이거나, 미귀속·중복·대형사업 한 건의 합리적 민감도에서 후보와 기준선 순위가 뒤집히면 채택 절차를 중단한다.
- 남·북구 행을 독립 표본으로 bootstrap하거나 동일 city-year를 두 관측치로 세어 표본 수를 부풀리면 분석을 무효화하고 다시 계산한다.
- 확인 holdout에서 둘 이상의 후보를 비교하면서 multiplicity 보정 또는 추가 untouched holdout을 남기지 않았다면 이번 holdout으로 채택하지 않는다.

# 가장 큰 누수 위험

가장 큰 위험은 **source-screen leakage와 비교도시 선택 누수의 결합**이다. Phase285에서 이미 18개 F41 사양을 포항 2024 actual에 대조했고 그중 최소오차 사양이 현재 후보가 됐다. 이 후보 자체는 다음 holdout에서 한 번 검증할 수 있지만, 비교도시의 F41 actual이나 후보오차를 살펴본 뒤 “포항과 닮은 도시”, “자료가 깨끗한 도시”, “건설구조가 특이하지 않은 도시”라는 사유를 사후 부여하면 두 번째 winner's curse가 생긴다.

그다음 위험은 holdout 도시의 다른 산업 매출 actual로 Phase279를 재학습한 뒤 이를 완전한 도시 외부검증이라고 부르는 것이다. F41 target은 제외되더라도 holdout 도시 outcome 분포를 사용한 target-industry pseudo-holdout일 뿐이다. 마지막으로 current building snapshot에 포함된 사후 취소·변경·사용승인 정보를 과거 예측시점에 사용 가능했던 것처럼 처리하는 revision leakage가 있다.

# 다른 agent에게 묻고 싶은 질문

- `comparison_city_scout`: F41 수치 actual을 전혀 열지 않고도 최소 두 도시를 definition match와 자료 coverage만으로 discovery/holdout에 배정할 수 있는가? 이미 숫자를 본 도시는 어느 곳인가?
- `official_data_scout`: 포항 또는 비교도시의 구×F41 매출 actual이 연도별 동일 정의로 몇 개 존재하며, 공표일·수정일·KSIC 개정·비밀보호 방식은 무엇인가? “파일 존재”와 “동일 outcome 사용 가능”을 구분해 달라.
- `construction_domain_reviewer`: t-1 허가연면적이 건축 외 토목을 포함하는 F41 전체 매출을 대표한다고 볼 수 있는 범위는 어디까지인가? 대형사업 한 건 집중도와 수행지 귀속률의 veto 기준을 제안해 달라.
- `codebase_mapper`: 비교도시에서 Phase279를 엄격히 동결 적용할 함수 경로와, holdout 도시 타산업 actual을 사용한 보조 pseudo-holdout 경로를 분리할 수 있는가? construction input hash와 cutoff 테스트가 현재 누락된 것이 맞는가?
- `red_team_reviewer`: preregistration 이후 실제 파일 접근 로그나 Git hash로 “actual을 처음 연 시점”을 검증할 수 있는가?

# 추천 다음 행동 3개

1. **지금 즉시 후보와 탐색예산을 동결한다.** F41 primary를 `t-1 permit floor area share` 하나로 고정하고, 포항 2024와 기존 18개 화면은 discovery registry에 봉인한다. F42는 negative control, 나머지 P2~P5는 후속 연구목록으로 이동한다.
2. **outcome-blind 데이터 gate를 먼저 끝낸다.** 비교도시 점수표와 source registry를 actual 값 없이 확정하고, 동일 정의 F41 actual·건축 수행지·vintage·귀속률이 충족되는 holdout을 지정한다. 충족하지 못하면 F41을 억지로 실행하지 않고 F37로 전환한다.
3. **한 번만 평가하고 안전성으로 판정한다.** strict frozen Phase279와 frozen F41 후보를 동일 city-year에서 paired 비교하고, 도시-cluster/leave-one-city·leave-one-project·미귀속 양극단 민감도, 최대악화와 신규 20%p 셀, 회계·hash 검증을 수행한다. 결과가 좋아도 holdout 1개면 제한후보, gate 하나라도 실패하면 기각한다.

# 불확실성

- 포항 2020~2023 또는 비교도시의 동일 정의 구×F41 매출 actual 존재 여부는 이 방법론 감사 범위의 로컬 증거만으로는 **unknown**이다. `official_data_scout`의 공식 원자료 확인이 필요하다.
- 건축 이벤트 파일이 실제 어느 retrieval date의 어떤 revision인지, 과거 시점 snapshot을 보존하는지는 manifest에 없어 **unknown**이다.
- 비교도시에서 Phase279 입력인 사업체수·종사자수와 F41 매출 actual을 같은 모집단·KSIC로 만들 수 있는지는 **unknown**이다.
- 2023 포항 허가연면적의 높은 대형사업 집중은 확인됐지만, 동일 허가의 변경·중복 레코드 여부와 공사금액·토목 coverage는 현재 verifier로 확인되지 않아 **unknown**이다.
- 최소 2개 holdout은 Goal의 운영상 최소조건이지 충분한 통계적 검정력 기준이 아니다. 효과의 도시 일반화와 불확실성 구간을 주장하려면 더 많은 독립 도시 또는 city-year가 필요하며, 실제 확보 가능한 표본 수가 확인되기 전 적정 bootstrap 반복수나 유의수준을 정하는 것은 의미가 없다.
