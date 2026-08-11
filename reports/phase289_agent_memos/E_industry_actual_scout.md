# 역할

Phase289의 `industry_actual_scout`로서 산업 배분 연산자를 검증할 공식 상위 해상도 actual을 독립 감사했다. 다른 Phase289 agent memo는 열지 않았으며, 이번 Round 0에서는 outer actual 성능을 계산하거나 새 수치 metric을 만들지 않았다. 감사 범위는 다음과 같다.

- 대분류 또는 제조업 부모 총량에서 중분류 child로 배분하는 동형 유사과제
- 포항 광업·제조업조사 2020~2024 연간 패널과 전국 시군구 지역내총부가가치 패널
- KSIC 8·9·10·11차 연계, 비밀보호, 공표·개정시점, prior exposure
- GVA·매출·종사자·사업체·공장 수의 서로 다른 경제개념
- 최소 outer block과 strict confirmatory eligibility

판정 기준은 Phase289 Goal의 `official parent and child actual`, 최소 3개 outer block, KSIC crosswalk, prediction-cutoff 준수, 결과 열람 전 사전동결이다. 세부 target인 읍면동×소분류×월 actual의 정확도는 이 메모의 평가 대상이 아니다.

## 확인한 사실

1. 로컬 산업축의 가장 직접적인 source는 KOSIS 광업·제조업조사 표 `101/DT_1FS1101`, `시도(시군구)/산업분류별 주요지표(10명 이상)`이다. 공식 웹 표명에도 10명 이상 모집단이 명시돼 있다. 로컬 processed derivative는 2020~2024, 사업체수·종사자수·부가가치, 광업·제조업의 중·소·세분류를 포함한다.
2. 공식 API response body 933개가 로컬에 보존돼 있고 `ORG_ID`, `TBL_ID`, 지역·산업 코드, 기준연도, 값, `LST_CHN_DE`가 있다. 다만 원 요청 manifest·response header가 없고 `LST_CHN_DE`는 최초 공표일이 아니라 표 수정일이다. Phase9의 권위 판정은 `R2_official_api_body_header_missing`, `blocked_release_evidence`다.
3. 포항시 중분류 제조업 행은 기준연도별로 21~23개가 조회되지만, 비밀보호 `X`가 존재한다. 5개 연도에 부가가치와 종사자가 모두 존재하고 양수인 공통 child universe는 16개다. `X`를 0으로 바꾸거나 숨은 값을 복원하면 안 된다.
4. Phase269가 사용한 16개 child의 부모는 공식 별도 제조업 총계행이 아니라 관측 가능한 child 부가가치의 합으로 구성됐다. 현재 로컬 `expanded_manufacturing_sigungu_ksic.csv`에는 `C00` 또는 별도 제조업 부모행이 없다. 따라서 Phase289 산업축 hard gate의 “부모와 child actual을 모두 확인”은 현재 로컬 bundle만으로 완결되지 않는다.
5. 10인 이상 광업·제조업조사 부가가치는 해당 조사 모집단의 직접 관측 actual이지만 전체 사업체 모집단의 제조업 GRDP와 동일하지 않다. 특히 소규모 사업체 제외와 비밀보호가 있어, 이 child 합을 지역계정 제조업 GVA 부모에 강제로 맞추면 모집단과 작성방법을 혼합하게 된다.
6. 전국 시군구 GRVA raw bundle은 16개 시도 작성기관의 KOSIS 표를 모은 현재 수정 snapshot이다. 표별로 2019~2023 중 일부 연도를 포함하며, child는 총부가가치 외 16개 광범위 경제활동이다. Phase19 derivative에는 16개 시도, 최대 223개 시군구 코드, 2020~2023 평가연도 구조가 있다.
7. 전국 시군구 GRVA는 지역계정 GVA를 직접 측정하므로 target construct는 강하다. 그러나 child가 KSIC 중분류가 아니라 지역계정 광범위 경제활동이고, 로컬 raw item은 대부분 `2020년 기준 연쇄가격` 또는 `실질`이다. 연쇄가격 계열은 산업 component의 가산성이 자동 보장되지 않으므로 공식 부모와 child의 합 차이를 먼저 감사해야 한다. 가산성이 확인되지 않으면 composition parent로 쓰지 말고 경상가격 additive table을 별도로 수집해야 한다.
8. 로컬 공식 crosswalk는 8→9 원표, 9→10 관계, 10→11 관계를 보유한다. 관계는 one-to-one뿐 아니라 one-to-many, many-to-one, scope/name change를 포함하며 official mapping weight는 없다. `data/processed/ksic8_9_official_crosswalk.csv`는 과거 구조작업의 빈 legacy artifact이고, 실제 복구본은 `ksic8_9_official_crosswalk_phase5.csv`다. 두 파일명을 혼동하면 안 된다.
9. KSIC 10차의 로컬 적용계약은 2017-07-01~2024-06-30, 11차는 2024-07-01 이후다. Phase146은 2021~2023 결과를 10차로 한정했고, 2024는 10↔11 연계 검증 없이 같은 결론으로 확장하지 않았다. `DT_1FS1101` raw의 `KSIC10_current_table_inferred`는 공식 표 metadata가 아니라 추론값이므로 2024 분류차수는 별도 확인이 필요하다.
10. 2020~2024 `DT_1FS1101` actual은 이미 Phase5~9, Phase109, Phase269~275 등 여러 실험에서 개발자료로 접근됐다. Phase7은 2021~2024를 `development_contaminated`, Phase9은 2024 archive를 target local presence 이후 생성된 `development_shadow_forecast`로 판정했다. Phase289에서 새 fold 이름만 붙여 이를 미열람 confirmatory outer actual로 바꿀 수 없다.
11. 전국 시군구 GRVA 2020~2023 actual도 Phase19에서 전 지역·산업 rolling 평가와 정책선택에 사용됐다. 현재 raw snapshot의 과거 값은 2025~2026 수정일을 포함하므로 역사적 as-of vintage도 아니다.
12. 따라서 두 기존 패널 모두 retrospective block 수는 충분할 수 있으나 strict clean confirmatory outer block은 0이다. 이는 데이터 행 부족이 아니라 prior exposure와 historical-vintage 부재 문제다.

## 사용 가능한 데이터

| source | 관측 해상도·기간 | actual/proxy 판정 | Phase289에서 허용할 역할 | 핵심 제약 |
| --- | --- | --- | --- | --- |
| `data/raw/expanded_manufacturing_sigungu_by_code/*.json` 및 `data/processed/expanded_manufacturing_sigungu_ksic.csv` | 전국 시군구×광업·제조업 KSIC 중·소·세분류×연, 2020~2024 | 부가가치·종사자·사업체는 해당 10인 이상 조사 모집단의 official actual | 제조업 전체→중분류의 가장 동형적인 retrospective development analog | 부모 총계행 로컬 부재, suppression, 최초 공표일 부재, 분류차수 추론, 전 기간 prior exposure |
| 같은 source의 포항 subset | 포항시×제조업 중분류 공통 16개×연, 2020~2024 | 부가가치는 survey-universe actual; 종사자·사업체는 GVA 후보 feature | 포항 anchor, rolling 2021~2023의 schema-only feasibility | 2024 KSIC 확인 전 격리, clean confirmatory fold 0, 한 도시뿐 |
| `data/raw/expanded_sigungu_grva_real.json` | 시도 내 시군구×총부가가치 및 16개 광범위 경제활동×연, 표별 2019~2023 일부 | official 지역계정 GVA actual | total GVA→broad industry composition의 보조 유사과제, 지역 간 partial pooling feasibility | 중분류가 아님, current revised snapshot, 연쇄가격 비가산성, Phase19 prior exposure |
| `data/raw/9차개정 연계표.xls`; `ksic8_9_official_crosswalk_phase5.csv` | KSIC 8→9 | official classification relation | 2017 이전 historical source를 공통 aggregate로 묶는 감사 | one-to-many에 공식 weight 없음; 빈 legacy artifact와 구분 필요 |
| `ksic9_10_official_crosswalk.csv` | KSIC 9→10 | official classification relation | 2015~2017 과거 actual 후보의 stable middle aggregate 정의 | one-to-many·many-to-one을 임의 단일코드로 축약 금지 |
| `ksic10_11_official_crosswalk.csv`; 공식 XLSX raw | KSIC 10→11 | official classification relation | 2024 이후 동일 industry universe 확인 | scope change와 비결정적 relation 존재, mapping weight 없음 |
| 포항시 제조업공장현황·FactoryOn current files | 공장주소·업종·생산품 snapshot | 행정 activity/proxy, GVA actual 아님 | 산업별 공장 존재·전문화 feature의 현행 snapshot 진단 | historical vintage·생산액·부가가치 없음, 공장과 조사 사업체 universe 불일치 |
| 생산지수·전력·항만 자료 | 주로 시도·전국 산업 또는 포항 총량×월·분기 | activity/index proxy | 공표시점이 증명된 경우에만 lagged/aggregate feature | city×middle GVA actual 아님; 같은 시점 target과 공동 공표된 값은 ex-ante feature 아님 |

핵심 로컬 SHA-256은 다음과 같다.

- `expanded_manufacturing_sigungu_ksic.csv`: `f19c4920d0b2b17f62e7e432a59aee24781bc506320b3965f1f863c6f2840d41`
- `expanded_sigungu_grva_real.json`: `9e1bbfd7c2329135aa14083074ac49ba680f65f77b3aab9fbc5db8a05475060a`
- KSIC 8→9 raw: `8d24032e78a37b84a1df799676af9b0d2f83260cd324ae202a1f13b1f5fe1c58`
- KSIC 9→10 processed: `fd1a9733768afd2618e3fbf0d4c1d8139b7298573a58d6468c9d3af10eb6c791`
- KSIC 10→11 raw: `a4e3485c7404bfae5d7f208b61123a3b8399cd151b789c038da7aaa6ce7ec0f3`
- KSIC 10→11 processed: `f6c9f76c847ca19093f80c3b5133499f19ab3b3ab21149ce5132330f069e2b7d`

## 사용 불가능한 데이터

- 포항 읍면동×KSIC 소분류×월 GVA 또는 매출 actual은 없다.
- `DT_1FS1101`의 종사자·사업체수를 GVA 또는 매출 actual로 부를 수 없다.
- 공장 수, 공장주소, 생산품명, 산업단지 입주 여부는 GVA actual이 아니다.
- 현재 공장 snapshot을 2020~2023 historical feature처럼 사용할 수 없다.
- 10인 이상 광업·제조업조사 child 합을 전체 지역계정 제조업 GVA와 같은 모집단의 부모 actual로 사용할 수 없다.
- `X` suppression을 0, 평균, 잔차 또는 neighboring-industry 비중으로 복원할 수 없다.
- 연쇄가격 지역계정 component가 비가산이면 공식 총부가가치와의 차이를 reconciliation error 또는 모델오차로 사용할 수 없다.
- `DT_1FS1101` 2020~2024와 시군구 GRVA 2020~2023은 이미 개발에 노출됐으므로 새 confirmatory outer actual로 사용할 수 없다.
- target-year 종사자와 부가가치가 같은 조사·공표 bundle에서 나왔다면 target-year 종사자는 ex-ante 예측 feature가 아니다. 공표 후 정밀화 과제라면 별도 estimand와 cutoff로만 허용된다.
- 2024 산업코드를 공식 차수 확인 없이 KSIC 10 또는 11로 고정할 수 없다.
- 2025 actual을 곧 확보한다는 전제는 사용자 제약과 맞지 않으므로 현 Phase의 해법이 아니다.

## 권장 실험

우선순위는 “모델 실행”보다 “오염되지 않은 과거 actual universe 봉인”이다.

| 우선순위 | 경로 | 사전등록 전 해야 할 일 | 허용 판정 |
| ---: | --- | --- | --- |
| 1 | `I2: 제조업 부모→중분류` | KOSIS `DT_1FS1101`에서 로컬에 없는 과거 연도 제공 여부를 값 미열람 상태로 확인하고 raw file을 먼저 hash-seal한다. 같은 표의 공식 제조업 부모 총계, 최초 공표·개정 metadata, KSIC 차수를 함께 수집한다. | 최소 3개 미노출 평가연도와 deterministic common-middle aggregate가 확보될 때만 confirmatory GO |
| 2 | `I2 retrospective development` | 새 historical raw가 없으면 포항 2020~2023의 공통 16개를 사용하되 baseline은 직전연도 GVA share 하나, 후보는 Sol이 승인한 global pooled log-ratio residual 하나, safety policy 하나로 동결한다. 2024는 KSIC 확인 전 제외한다. | prior-exposed exploratory result만 허용; PASS·운영 승격 금지 |
| 3 | 전국 `DT_1FS1101` partial pooling | region-year를 parent block으로 하고 포항을 모델선택에서 제외한다. suppression-free common child universe와 지역별 child coverage를 target 값 비열람 규칙으로 정의한다. | 외부지역 구조 안정성 진단; 기존 exposure 때문에 confirmatory 아님 |
| 4 | 시군구 GRVA total→broad industry | 경상가격 additive official table을 새로 수집하거나, 현재 실질 table의 official parent-child additivity를 먼저 감사한다. lagged-share만 사용하고 current revised prior-year 값을 historical vintage로 가장하지 않는다. | coarse construct stress test; 중분류 전이 grade는 최대 C |

권장 split의 최소 형태는 다음과 같다.

- exact industry analog: train은 target year 이전, outer는 연도 block, bootstrap은 `region×year parent block`이다.
- 포항 existing panel을 강제로 쓸 경우 2020은 lag base, 2021~2023은 세 개 retrospective outer block이다. 이들은 clean confirmatory block이 아니라 prior-exposed development block이다.
- 전국 panel을 쓰더라도 같은 actual을 본 이전 Phase의 후보·threshold를 재활용하지 말고 prior-exposure manifest에 명시한다.
- target variable은 `value_added` 하나로 고정한다. 매출과 종사자 결과를 같은 score에 섞지 않는다.
- suppression-free 완전사례만 쓰면 “관측 가능한 제조업 subset composition”으로 estimand를 축소해 명시한다. 전체 제조업 구조로 표현하지 않는다.
- 부모 총량은 같은 survey·같은 10인 이상 모집단의 공식 parent row를 우선한다. child 합으로 대체할 경우 parent independent-check 부재를 limitation으로 남긴다.
- feature는 `t-1` 이전 GVA share, cutoff 전에 공표된 사업체·종사자 share, 고정 지역·산업 효과로 제한한다. target-year co-released 종사자와 current factory snapshot은 제외한다.
- primary metric은 parent-block WMAPE와 share MAE, secondary는 industry macro WMAPE와 log-ratio distance다. reconciliation 전 prediction과 후 prediction을 둘 다 보존한다.
- 과거 actual을 새로 확보할 수 없다면 Phase289 산업축은 수치 실험보다 `baseline retained / insufficient clean outer evidence`로 닫는 편이 타당하다.

## 반증 가능한 가설

1. `H-I1`: 동일 10인 이상 제조업 모집단에서, 사전등록된 global pooled log-ratio residual은 직전연도 GVA share baseline보다 미노출 year-block WMAPE를 1% 이상 상대개선한다. 최소 3개 outer year 중 과반 개선, industry macro 비악화, 최악 셀 악화 2%p 이하, 신규 20% APE 초과 셀 0을 동시에 만족하지 않으면 반증된다.
2. `H-I2`: target-year 종사자 share를 사용하지 않고도 lagged 사업체·종사자와 지역·산업 partial pooling이 개선된다. 후보가 co-released target-year 종사자를 제거하면 성능이 사라지면 ex-ante 산업 연산자 가설은 반증된다.
3. `H-I3`: 제조업 부모의 공식 same-universe total과 observed child 합의 coverage gap이 사전등록 tolerance 안이다. suppression residual 또는 모집단 차이가 material하면 composition hard gate가 반증된다.
4. `H-I4`: KSIC common-middle aggregate에서 2024 포함 여부가 결과 방향을 바꾸지 않는다. 공식 분류차수 확인 또는 10↔11 deterministic aggregate 후 결과가 달라지면 2024 직접연결 가설은 반증된다.
5. `H-I5`: total GVA→광범위 산업의 보조 analog에서 동일 log-ratio 구조가 region-size block과 leave-one-region-out 모두에서 baseline을 개선한다. 경상가격 additive panel에서 재현되지 않거나 연쇄가격 비가산성을 제거한 뒤 개선이 사라지면 보조 전이 가설은 반증된다.
6. `H-I6`: KSIC label permutation, 무관 산업 feature, target shuffle가 정상 후보를 이기지 않는다. control이 유사한 개선을 보이면 후보를 기각한다.

## Hard gate

| gate | 현재 상태 | 통과조건 |
| --- | --- | --- |
| official child actual | 조건부 PASS | `DT_1FS1101`의 부가가치를 10인 이상 survey-universe actual로 한정하고 suppression을 보존 |
| official parent actual | FAIL | 같은 table·같은 모집단의 제조업 parent row 또는 독립적으로 검증된 additive parent 확보 |
| 최소 3개 retrospective block | PASS 가능 | 2020 lag base와 2021~2023 outer year; 단 development-only |
| 최소 3개 clean confirmatory block | FAIL | 값 미열람 hash-sealed historical years 또는 동등한 새로운 official block 3개 확보 |
| KSIC revision | 조건부 FAIL | 2024 공식 차수 확인, 9→10→11 common aggregate 완전성, one-to-many 임의축약 0 |
| release/vintage | FAIL | 최초 공표일·revision·available-from 근거와 fold별 cutoff audit 확보 |
| suppression/coverage | 조건부 FAIL | `X` 복원 0, complete child universe 사전고정, 공식 parent와 미관측 residual 처리계약 |
| construct alignment | 조건부 PASS | GVA는 GVA끼리, 10인 이상 조사 모집단은 같은 모집단끼리 비교; 매출·종사자와 분리 |
| prior exposure | FAIL for confirmatory | Phase5~9·109·269~275·19 노출을 manifest에 기록하고 기존 패널은 promotion 근거에서 제외 |
| 전국 GRVA additive composition | FAIL pending audit | 경상가격 parent/child 또는 공식 additivity 검증 확보 |

현재 산업축은 `availability registry와 preregistration 설계`까지는 진행할 수 있다. 그러나 기존 로컬 actual만으로 Phase289의 독립 confirmatory PASS를 선언하거나 fine shadow 연결 근거로 사용할 수 없다. Sol이 숫자 실행을 승인하더라도 결과 label은 `prior_exposed_retrospective_development_analog`여야 한다.

## 누수·개념 위험

- **Outcome reuse:** 같은 2020~2024 부가가치를 Phase269 등에서 후보 선택·평가에 사용했다. 새 모델명이나 fold를 붙여 독립성이 회복되지 않는다.
- **Release leakage:** target-year 종사자·사업체·부가가치가 같은 연간 조사 release라면 current-year employee share는 예측시점에 없었다. 공표 후 refinement와 사전예측을 분리해야 한다.
- **Revision leakage:** 현재 snapshot의 과거 GVA·사업체·종사자를 당시 공개값처럼 쓰면 안 된다. `LST_CHN_DE`는 최초 공표일의 대체물이 아니다.
- **Target-derived parent:** outer child actual을 합산해 parent를 만들고 그 parent로 candidate를 scale하는 것은 allocation-operator counterfactual에는 허용될 수 있지만 실제 forecast 성능은 아니다. 공식 parent가 없다는 사실을 숨기면 안 된다.
- **Suppression leakage:** total에서 관측 child를 빼 suppressed child를 복원하거나 전체 지역의 pattern으로 impute하면 official confidentiality와 outcome boundary를 동시에 침해한다.
- **Survivorship bias:** 5년 완전·양수 16개만 고르면 안정·대형 업종 중심 평가가 된다. 결과는 전체 제조업 중분류가 아니라 complete-case subset에만 해당한다.
- **Construct mismatch:** 매출은 gross turnover, GVA는 output에서 intermediate consumption을 뺀 부가가치, 종사자는 labor input, 사업체·공장은 unit count다. 이들을 scale만 맞춰 같은 target으로 취급할 수 없다.
- **Universe mismatch:** 광업·제조업조사 10인 이상 establishment universe, 사업체조사 전체 사업체, FactoryOn 등록공장, 지역계정 production boundary는 서로 다르다.
- **Price-basis mismatch:** 실질 연쇄가격 GRVA와 nominal survey value added 또는 매출을 같은 share parent로 결합하면 가격·가산성 차이가 섞인다.
- **KSIC drift:** 2024를 10차로 고정하거나 10→11 one-to-many를 동일 코드라고 간주하면 target definition이 바뀐다.
- **Macro dominance:** 포항 1차 금속처럼 큰 child가 overall WMAPE를 지배할 수 있다. industry-macro와 small-cell downside gate가 필수다.
- **Reconciliation camouflage:** child 합을 parent에 강제한 뒤 aggregation error 0을 accuracy improvement로 보고하면 안 된다.
- **Cross-source double counting:** 사업체·종사자·부가가치는 같은 KOSIS 조사 lineage다. 세 개의 독립 evidence family로 세지 않는다.

## 참고한 공식자료·논문

- [KOSIS 광업·제조업조사 `시도(시군구)/산업분류별 주요지표(10명 이상)`, 101/DT_1FS1101](https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1FS1101&conn_path=I3) — 공식 표명, 지역·산업·연간 grain, 10명 이상 모집단 확인.
- [KOSIS 경상북도 경제활동별 지역내총부가가치 및 요소소득, 216/DT_GRDP202037_02](https://kosis.kr/statHtml/statHtml.do?orgId=216&tblId=DT_GRDP202037_02&conn_path=I3) — 시군구 지역계정 GVA의 공식 source family.
- [통계청 한국표준분류 포털](https://kssc.mods.go.kr:8443/) — KSIC 차수별 분류와 공식 연계표 source. 로컬 raw는 `data/raw/9차개정 연계표.xls`와 `data/raw/structural_phase2/data_go_kr/downloads/ksic11_10_official_crosswalk.xlsx`로 보존돼 있다.
- [공공데이터포털 경상북도 포항시 제조업공장현황](https://www.data.go.kr/data/15100100/fileData.do) — 연간 current factory-location snapshot이며 GVA actual이 아니라는 construct 확인.
- [공공데이터포털 FactoryOn 공장등록생산정보 표준데이터](https://www.data.go.kr/data/15100060/standard.do) — 공장·생산품 administrative source; historical magnitude actual로 사용 불가.
- Aitchison, J. (1982), *The Statistical Analysis of Compositional Data* — parent 내부 산업 share를 독립 cell이 아닌 composition으로 평가해야 하는 근거.
- 직접 읽은 권위 계보: `reports/partial_statistics_estimation_phase7.md`, `reports/partial_statistics_estimation_phase8.md`, `reports/partial_statistics_estimation_phase9.md`, `reports/partial_statistics_estimation_phase19_gva.md`, `reports/partial_statistics_estimation_phase269_pohang_manufacturing_rolling_employee_blend.md`, `reports/partial_statistics_estimation_phase285_pohang_historical_backtest_source_and_family_gate.md`, Phase288 claim·estimand·Sol·red-team·repro·handoff 문서.

## GO / LIMITED / NO-GO

**LIMITED**

- **GO:** upper-actual registry 작성, source/hash/KSIC/suppression/construct 계약, 로컬에 없는 과거 `DT_1FS1101` 연도의 값 미열람 availability 확인과 선(先) hash-seal, 동일 모집단 official parent 수집, 사전등록 설계.
- **LIMITED:** 기존 포항 2020~2023 또는 전국 2020~2024 패널을 사용한 숫자 실험은 `prior-exposed retrospective development analog`로만 허용한다. 결과가 gate를 만족해도 독립 confirmatory PASS, 운영 승격, fine-resolution 정확도 개선으로 표현할 수 없다.
- **NO-GO:** 2024 KSIC 차수 미확인 상태의 직접 결합, suppression 복원, current snapshot의 historical-vintage 사용, 10인 이상 survey child를 전체 GRDP parent와 결합, target-year co-released 종사자 feature, 기존 actual을 새 confirmatory holdout으로 재명명하는 행위.

따라서 Sol에 권고할 산업축 route는 “새로운 미노출 과거 actual 3개 block과 same-universe parent를 먼저 봉인할 수 있으면 I2 진행, 그렇지 않으면 기존 직전연도 구조 baseline 유지”다. 현재 자료만으로는 strict confirmatory 산업축 성능개선과 Grade A/B 전이를 승인할 수 없다.
