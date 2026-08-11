# 포항 F41→F37 실험위원회 결정

작성일: 2026-08-11
기준 Git HEAD: `c49329b4ac904f1c182aa911654bebbcc2782d3a`
다음 실험 번호: Phase286
결정: **F41 data-availability FAIL, Goal의 단 한 번 fallback 규칙에 따라 F37 가용성 감사로 전환**

## 1. 위원회 구성과 독립성

Round 1은 methodology, official-data, construction-domain, comparison-city, codebase 다섯 관점을 서로의 memo를 읽지 않고 작성했다. 동시 실행 제한 때문에 methodology thread가 codebase mapper 역할을 후속 수행했다. 이 두 memo 사이의 교차검토는 자가검토가 되지 않도록 서로 다른 comparison-city·construction thread가 독립 대리 reviewer로 수행했고 그 사실을 파일 본문에 기록했다.

Round 2는 지정된 양방향 쌍 3개, 총 6개 별도 교차검토를 완료했다. 위원회 결정은 다수결이 아니라 가장 보수적인 방법론·데이터 veto를 해소했는지로 판정했다.

## 2. 각 agent의 권고

| agent | 핵심 권고 | 위원회 반영 |
| --- | --- | --- |
| methodology_auditor | Phase285의 F41 결과는 18개 사양을 같은 2024 actual에서 고른 discovery이므로 외부검증이 아님. 2구는 1자유도 composition이며 후보는 P1 하나만 동결. | 전면 채택. 그러나 입력 under-pagination 발견 후 Phase285 수치는 discovery 증거에서도 폐기. |
| official_data_scout | 포항 구×중분류 매출 actual은 2024만 확정. BuildingHUB는 current snapshot. F37 유입·방류량은 2015~2024 공식 파일이 있지만 서비스권역 귀속 미확정. | 전면 채택. actual/proxy와 파일 존재/실험 사용가능을 분리. |
| construction_domain_reviewer | 개념상 최선은 수행지 기성액, BuildingHUB 한정 단일 신호는 t-1 착공 연면적. 건축/토목 미분리 시 F41 전체 주장 금지. F42는 strict null이 아닌 spillover control. | 개념 가드레일 채택. 다만 공개 기성액·토목·historical vintage 부재로 즉시 구현불가. |
| comparison_city_scout | 동일 정의의 일반구×F41 매출 actual 비교도시는 0개 확인. KOSIS 2015는 partial-match 재개 경로. | 현재 비교도시 경로 FAIL 채택. 3~4구 도시는 Phase279 2구 binary baseline과 차원도 다름. |
| codebase_mapper | Phase286 evaluation-only로 격리, Phase45·277·282 미변경, `wired_to_final_cube=false`. Phase279 권위 경로는 재현 가능하지만 frozen 계수 artifact가 없음. | 전면 채택. 최종 큐브와 registry를 수정하지 않음. |

## 3. 합의된 사실

1. 포항 2024 F41 actual은 discovery에 이미 사용되었고 독립 holdout이 아니다.
2. 포항 2020~2023 남·북구×F41 매출 actual은 현재 공식 공개·로컬 증거에서 확인되지 않았다.
3. 비교도시의 exact same-definition actual은 0개다. catalog title만 비슷한 자료를 holdout으로 승격할 수 없다.
4. BuildingHUB 데이터는 이벤트 발생일을 담은 current snapshot이지 예측시점별 historical vintage가 아니다.
5. 건축 허가·착공·승인은 수행지 activity proxy이고, Phase279 outcome은 사업체 소재지 매출이므로 spatial estimand가 다르다.
6. BuildingHUB는 F41의 토목과 기성액을 포괄하지 않아 F41 전체 직접지표라고 부를 수 없다.
7. Phase52 수집기는 API가 100행만 반환했는데 `ceil(total/1000)`으로 page 수를 계산했다. 포항 73,008건 중 23,276건만 받았고 남·북구 수집률도 다르다.
8. 따라서 Phase285의 2023 허가 816건, 남구 비중 0.201497, F41 7.169%p 오차, top-1/LOO 수치는 불완전 모집단 기반이며 성능 증거로 사용할 수 없다.
9. Phase279는 2구 scalar/binary share 모형이다. 수원·고양·용인 3~4구에 재학습 없이 그대로 적용할 수 없다.
10. F37 시설 유입·방류량은 공식 활동 actual이지 매출 actual이 아니다. 2015~2024 파일 연속성은 proxy history이지 outcome holdout 수가 아니다.

## 4. 합의되지 않은 쟁점과 결정

| 쟁점 | 의견 | 위원회 결정 |
| --- | --- | --- |
| F41을 `LIMITED_PENDING`으로 남겨 즉시 재수집할지 | 재수집 후 retrospective discovery는 가능하다는 의견 | Goal 8.4의 independent actual·vintage 조건을 모두 충족하지 못하므로 이번 bounded experiment의 F41 gate는 FAIL. pagination 수정은 재개조건으로 이관. |
| t-1 착공을 경제이론상 새 후보로 쓸지 | 개념적으로 허가보다 직접적 | 포항 2024에서 결과가 이미 노출됐고 독립 actual이 없으므로 이번 실험의 confirmation으로 선택하지 않음. |
| 다구 비교도시를 2권역으로 묶을지 | 지리 규칙을 미리 고정하면 가능 | 정의 동등성·actual 부재·vintage 문제를 해결하지 못하며 Phase279 기준선을 변경하는 새 모형 개발이므로 이번 범위에서 기각. |
| F42의 역할 | strict negative control vs. 과잉확장 control | strict null은 기각. `shadow_spillover_control`로만 사용. |

## 5. F41 data-availability 점수

100점 만점의 가용성 점수를 성능과 무관한 여섯 축으로 계산했다. unknown은 0점 처리했다.

| 축 | 배점 | 확인점수 | 근거 |
| --- | ---: | ---: | --- |
| 독립 exact actual | 30 | 0 | 포항 2024는 discovery, exact 비교도시 0 |
| historical vintage | 20 | 0 | current snapshot만 확인 |
| 수집 완전성 | 15 | 0 | 포항 31.88%, 구별 차등 under-pagination |
| 수행지 귀속 | 15 | 8 | 요청 구코드는 있으나 대지·변경·면적 검증 미완 |
| KSIC/estimand 일치 | 10 | 0 | building activity ≠ F41 전체 사업체소재지 매출 |
| baseline/metric 이식성 | 10 | 0 | 2구 baseline vs. 3~4구 peers |
| **합계** | **100** | **8** | **FAIL** |

PASS 75 이상, LIMITED 50~74, FAIL 49 이하로 사전 판정했다. 임계값을 바꾸어도 exact actual·vintage·collection completeness 세 veto가 모두 실패했으므로 결론은 같다.

## 6. F41 진행/제한/전환 판정

- 판정: **FAIL — F37 fallback으로 전환**
- 성능 모델링: 금지
- 현 Phase52 기반 F41 수치 사용: 금지
- 현 큐브 연결: 금지
- 허용: pagination 수정·재수집 사양, KOSIS/MDIS 요청 사양, exact actual·vintage 재개조건 문서화

Fallback 전환 조건은 충족되었다. 이 Goal에서는 F37 이후 다른 업종으로 추가 전환하지 않는다.

## 7. F37에서 red-team이 반드시 확인할 주장

1. 시설 소재지가 하수 서비스권역을 대체하지 않았는가.
2. 포항 주처리장이 남구에 있지만 북구 하수를 처리하는지 관로·처리구역으로 확인했는가.
3. 2015~2024 연속 proxy file을 10개 outcome holdout으로 잘못 세지 않았는가.
4. F37 매출 actual이 2024 한 해뿐임을 숨기지 않았는가.
5. 유입량·방류량을 매출 actual 또는 GVA actual로 표현하지 않았는가.
6. 위탁운영, 역외 유입, 시설 신설·통폐합, 0/공란을 별도 플래그로 보존했는가.
7. 현 Phase279 F37 baseline을 같은 2024 discovery cell에서만 비교하고 외부검증으로 표현하지 않았는가.
8. F37 신호가 F41 또는 다른 업종·최종 큐브에 확장되지 않았는가.

## 8. F37 최종 사전등록안

다음 별도 파일에 Phase286 F37 사전등록을 동결한다.

- baseline: Phase279 F37 남구 매출비중 예측 `0.7595363085`, 2024 actual `0.4917386643`, AE `26.77976442%p`
- primary candidate: 시설별 연간 실제 유입하수량을 **공식 하수처리구역/서비스 분배율**로 남·북구에 배분한 share
- secondary sensitivity: 동일 권역 규칙을 쓴 방류량 share
- forbidden shortcut: 시설 소재지 구에 유입·방류량 100% 귀속
- outcome: 2024 포항 F37 매출 share는 discovery only
- independent holdout: 현재 0
- data gate: 처리구역 권역별 분배율이 없으면 후보 share를 산출하지 않고 `data_unavailable`
- decision ceiling: 외부 actual 0개이면 `데이터부재로 검증불가`; 추가 actual 1개만 있으면 `limited_candidate` 상한
- final cube: always disconnected in Phase286

## 9. 소수의견과 기각 이유

- **소수의견:** Phase52 pagination을 먼저 고쳐 F41 retrospective discovery를 재계산하자.
  **기각 이유:** 입력 완전성은 회복하지만 exact independent actual과 historical vintage를 만들지 못한다. 이번 Goal의 bounded stopping condition을 연장할 이유가 아니다.
- **소수의견:** 2015 KOSIS partial actual에 다구 compositional 모형을 새로 개발하자.
  **기각 이유:** exact definition·KSIC·일반구 cell이 미확인이고 Phase279와 다른 기준선을 만드는 확장 실험이다.
- **소수의견:** F37 시설 소재지 share를 즉시 2024 actual에 비교하자.
  **기각 이유:** 주 포항처리장과 장량·흥해 등의 서비스권역이 시설소재지 구와 같다는 근거가 없어 공간 오귀속이 거의 확실하다.

## 10. 다음 실행 계약

1. Phase286 F37 사전등록을 작성한다.
2. 한국환경공단 2015~2024 원파일과 포항 공식 처리구역 증거를 수집·해시한다.
3. 권역→남·북구 분배율을 신뢰할 수 없으면 predictions에 임의 후보값을 넣지 않고 검증불가 증거를 남긴다.
4. red-team은 성능 주장보다 actual/proxy·서비스권역·vintage 구분을 우선 반증한다.
5. 모든 판정에서 final cube는 미연결로 유지한다.
