# Phase293 submission lineage·claim guard 및 붙임 2 문안 제안

## 독립성·작업 범위

- branch: `codex/pohang-phase293-official-attachment2-finalization`
- baseline HEAD: `b0395f4`
- policy: `EXISTING_BASELINE_ONLY`
- 신규 데이터 수집·모델 적합·성능 계산·수치 재계산: `0`
- 원고 본파일·PDF·figure 수정: `0`

Phase293 Goal, Phase292/291 최종 권위 문서, 동결 final-cube/status 및 submission/Phase291/292 manifest만 읽었다. 다른 Phase293 memo는 열지 않았다. 아래 수치는 권위 artifact에 이미 기록된 값을 전재한 것이며 새 계산 결과가 아니다.

## 독립 판정

붙임 2는 **“공식통계를 대체하는 예측 AI”가 아니라 “공식 총량을 정책 해상도로 일관되게 연결하고, 직접 actual이 없는 셀은 구조적 추정으로 표시하는 행정 의사결정 보조체계”**로 제시해야 한다. 경쟁력의 중심은 다음 세 가지다.

1. 하나의 수치를 지역·산업·시점의 여러 해상도로 일관되게 연결하는 행정 활용성.
2. actual이 있는 구성요소 검증과 합계 정합성, 직접 actual이 없는 세부 추정의 엄격한 구분.
3. 개선 근거가 부족한 후보를 배제하고 기존 baseline으로 복귀하는 fail-closed 안전장치.

Phase291은 spatial schema만 회복했고 feature cutoff에서 numeric route를 닫았다. Phase292도 numeric row 0으로 `EXISTING_BASELINE_ONLY` 전환을 확정했다. 따라서 Phase291/292를 성능 향상 근거로 쓰지 않고, 오히려 과장 방지·baseline 복귀 안전장치의 계보 근거로만 사용한다.

## 대표수치 잠금 — 최대 5개

붙임 2 본문 전체에 아래 다섯 개만 대표수치로 사용한다.

| 순번 | 대표수치 | 허용 문맥 | 근거 ceiling |
|---:|---|---|---|
| 1 | `27개 집계 조합` | 지역·산업·시점 각 3단계를 연결한 제공 해상도 | Cube 구조 설명만 허용; 27개 독립 검증축이라는 뜻이 아님 |
| 2 | `523,872행` | 구축된 다해상도 분석 cube 규모 | 데이터 규모; 정확도·신선도 주장이 아님 |
| 3 | `최대 회계오차 4.657e-10 이하` | 상·하위 합계 정합성 검증 | Accounting closure만 의미; 예측 정확도가 아님 |
| 4 | `산업구조 MAE 8.4941%p` | official actual이 있는 시 산업 중분류 구성요소 검증 | Fine cube 전체 정확도나 최신 운영 성능으로 일반화 금지 |
| 5 | `공간구조 MAE 2.8744%p` | official/부분 actual이 있는 읍면동×중분류 공간 구성요소 검증 | 읍면동×소분류×월 직접 정확도가 아님 |

`238,032행`, 남·북구 매출구조 `8.8019%p`, 소분류 fallback `4.9754%p`, Phase217 WAPE와 Phase291 schema block 수는 evidence ledger에는 남기되 붙임 2 대표수치에서는 제외한다. 숫자를 추가하려면 위 다섯 개 중 하나를 삭제해야 한다.

## 공식 ①~⑥ 권장 문안

아래는 `attachment2_idea_plan_content.md`에 옮길 수 있는 독립 제안이다. 공식 항목명과 순서를 바꾸지 않는다.

### ① 아이디어 명칭

**지역·산업·시점별 정책 사각지대를 메우는 포항 산업활력 내비게이터**

### ② 분석 목적

포항의 산업지원·일자리·공약점검은 읍면동과 세부산업의 변화를 빠르게 살펴야 하지만, 공식 경제통계는 시 전체·연간 중심이고 공표까지 시간이 걸린다. 이 간극 때문에 담당자는 여러 자료를 따로 대조하고 현장조사와 지원사업의 우선순위를 경험에 의존해 정하기 쉽다. 본 아이디어는 공식 총량을 훼손하지 않으면서 지역·산업·시점별 구조를 한 화면에 연결해, 이상 신호를 자동 결정이 아닌 **우선 확인 대상**으로 제시하는 정책 보조체계를 제안한다.

[삽입 그림: FIG-01]

### ③ 핵심 내용

가. 지역·산업·시점 각 3단계를 교차한 **27개 집계 조합**으로 같은 산업활력 정보를 정책 질문에 맞춰 조회한다.

나. **523,872행**의 다해상도 cube에서 세부 합계가 공식 상위 총계와 맞도록 관리하며, 최대 회계오차를 **4.657e-10 이하**로 검증했다.

다. actual이 있는 구성요소, 회계적으로 맞춘 값, actual이 없는 구조적 추정을 화면에서 구분한다. 새 방법의 개선 근거가 부족하면 검증된 baseline으로 복귀한다.

[삽입 그림: FIG-02]

### ④ 분석 방법

1. 지역내총생산·부가가치 등 공식 상위 통계와 사업체·종사자·인구 및 보조 신호를 수집한다.
2. 행정구역, 산업분류와 기준시점을 표준화하고 출처·공표시점·개정 이력을 관리한다.
3. 산업구조, 공간구조, 월별 흐름을 단계적으로 배분하되 연간 공식 총량을 유지한다.
4. 세부 합계와 상위 총계의 정합성을 확인하고 actual이 있는 부분만 구성요소별로 검증한다. 기존 검증에서 산업구조 MAE는 **8.4941%p**, 공간구조 MAE는 **2.8744%p**였다.
5. 근거가 부족한 후보는 배제하고 baseline을 유지한 뒤 정책 조회용 다해상도 cube를 생성한다.

위 두 MAE는 각 구성요소 검증값이며 읍면동×소분류×월 전체의 직접 정확도가 아니다.

[삽입 그림: FIG-03]

### ⑤ 필요 데이터

○ 현재 활용 가능: 공식 지역내총생산·부가가치, 사업체·종사자 구조, 인구·행정구역·산업분류, 산업생산·전력·항만·인허가 등 보조자료, 기존 포항 다해상도 cube.

○ 정책 도입 시 연계: 포항시 사업체·지원사업·산업단지 자료, 공식통계 잠정·확정 발표값, 부서별 정책 대상·성과자료.

○ 향후 보강: 시군구·읍면동×산업 직접 활동지표, 공표시점과 revision이 보존된 historical data, 법적 활용이 가능한 세부지역 매출·생산·고용 집계. 내부 행정자료 연계와 공공데이터 정기 수집 후 공식통계 발표 때 자동 보정한다.

### ⑥ 활용방안(계획)

**As-Is:** 공식통계 발표 뒤 시 전체·연간 수치를 확인하고, 부서별 자료와 경험으로 현장조사·지원사업 우선순위를 정한다.

**To-Be:** 담당자가 지도와 산업·시점 필터로 변화 신호와 근거 등급을 함께 확인하고, 공식통계 발표 시 추정값과 검증 이력을 갱신한다.

1. 산업·일자리 담당부서가 월례회의 전에 둔화 가능성이 큰 지역·산업을 골라 현장 확인 대상을 정한다.
2. 기업지원 담당부서가 지원사업 검토 시 산업·지역별 변화와 기존 지원 이력을 함께 보아 추가 확인 순서를 정한다.
3. 정책기획 부서가 공약·시정현안 KPI의 상·하위 합계와 변화 방향을 점검한다.

모든 신호는 자동 처분·지원 결정을 내리는 값이 아니라 담당자의 확인을 돕는 보조지표이며, 직접 actual이 없는 세부 셀은 구조적 추정으로 표시한다.

[삽입 그림: FIG-04]

## 근거 등급과 claim ceiling

| 등급 | 의미 | 제출 문안에서의 사용 |
|---|---|---|
| `A_COMPONENT_VALIDATED` | actual이 존재하는 상위·부분 해상도에서 직접 검증 | 검증 범위와 metric을 함께 명시 |
| `B_ACCOUNTING_COHERENT` | 상위 공식 총량과 하위 합계가 일치 | 합계 정합성만 주장; accuracy 표현 금지 |
| `C_STRUCTURAL_ESTIMATE` | 직접 actual이 없는 세부 cell | “구조적 추정”, “확인 대상”으로 표시 |
| `D_POLICY_PROPOSAL` | 향후 행정 연계·활용 아이디어 | 구축·연계 계획으로만 서술; 현재 운영 중 표현 금지 |
| `BLOCKED_NO_EVIDENCE` | feature cutoff·independent validation 등 미충족 | 제출 성능 근거로 사용 금지 |

## 금지 주장과 안전 대체문장

| 금지 주장 | 금지 근거 | 안전한 대체 |
|---|---|---|
| 읍면동×소분류×월 실제 정확도는 특정 수치다 | 해당 fine actual 부재 | 직접 actual이 없는 세부 셀은 공식 총량과 일치하는 구조적 추정으로 제공한다. |
| 전체 523,872행의 평균 정확도를 검증했다 | 행 수는 cube 규모이지 검증 sample이 아님 | Actual이 있는 산업·공간 구성요소를 각각 검증했다. |
| 회계오차가 사실상 0이므로 예측이 정확하다 | Closure와 accuracy 혼동 | 상·하위 합계 정합성을 검증했으며 정확도는 actual이 있는 구성요소에서 별도로 평가했다. |
| AI가 Denton·공식통계보다 우수하다 | Phase291/292 challenger fit·metric 0 | 개선 근거가 부족한 후보는 적용하지 않고 기존 baseline을 유지한다. |
| 독립 외부검증·pseudo-real-time을 완료했다 | Latest/current·prior-exposed, independent family 미충족 | 현재 결과는 기존 자료 기반의 구성요소 검증과 구조적 추정이다. |
| Phase292에서 성능이 개선됐다 | Phase292 numeric row 0 | Phase292는 신규 실험 없이 기존 baseline과 cube를 동결했다. |
| 조기경보가 위기를 예측한다 | 미래 예측 성능 미검증 | 변화 신호를 우선 확인 대상으로 제시한다. |
| 시스템이 지원 대상을 자동 선정한다 | 정책 proposal이며 자동결정 근거 없음 | 담당자의 현장 확인과 지원 검토를 돕는 보조지표다. |
| 포항시가 현재 운영 중이다 | 아직 공모전 아이디어·도입 계획 | 도입 시 부서별 자료와 연계해 활용할 수 있다. |

## 편집 지침

- 대표수치는 위 다섯 개 외 추가하지 않는다. Table/figure caption도 같은 제한에 포함한다.
- Phase 번호, SHA, 실패 실험 목록과 hyperparameter는 제출 본문에서 뺀다.
- “예측”, “정확”, “실시간”, “검증 완료”, “AI”는 claim ledger의 허용 문맥 없이는 쓰지 않는다.
- Figure에서는 `공식 actual 검증`, `합계 정합`, `구조적 추정`, `정책 활용안`을 색 또는 label로 구분한다.
- 대시보드 mockup에는 “추정”, “확인 필요”, “공식값 갱신일” badge를 둔다.
- 붙임 2 외 제출서류의 개인정보·체크박스·날짜·서명은 사용자 승인 없이 채우지 않는다.

## 권위 근거

- Phase292: `reports/pohang_phase292_sol_council_decision.md`, `reports/pohang_phase292_final_handoff.md`, `reports/pohang_phase292_goal_status.md`, `data/processed/phase292_execution_manifest.json`.
- Phase291: `reports/pohang_phase291_final_handoff.md`, `reports/pohang_phase291_goal_status.md`, `data/processed/phase291_execution_manifest.json`.
- Frozen cube/status: `data/processed/partial_stats_phase45_pohang_final_multiresolution_cube.parquet`, `data/processed/partial_stats_phase45_pohang_status.json`.
- Submission authority: `data/processed/contest_submission_manifest.json`.
- Phase217 caution: `data/processed/phase217_public_safe_candidate_rerank_audit/execution_manifest.json`, `reports/partial_statistics_estimation_phase217_public_safe_candidate_rerank_audit.md`.

## 최종 권고

**`APPROVE_DRAFT_WITH_CLAIM_LEDGER`**. 위 ①~⑥ 문안은 공식 구조, `EXISTING_BASELINE_ONLY`, 대표수치 5개, fine-actual limitation과 행정 활용성을 함께 만족한다. 원고·PDF 편집자는 `claim_ledger.csv`에서 `ALLOW` 또는 `ALLOW_WITH_QUALIFIER`인 행만 사용하고, `BLOCK` 행은 문안·도식·caption·alt text 모두에서 배제해야 한다.
