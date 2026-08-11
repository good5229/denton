# 검토 대상

`reports/phase289_agent_memos/C_spatial_actual_scout.md`가 제안한 두 공간 analog를 H economic construct 관점에서 역검토한다.

- `S-MMS`: KOSIS 광업제조업조사, 시도→시군구, KSIC 10차 광업·제조업, 2020~2022, 출하액 primary·조사 부가가치 secondary
- `S-GRDP`: 시도별 시군구 지역계정, 시도→시군구/자치구, 17개 경제활동, 2020~2022, 명목 GVA

검토 질문은 actual의 공식성 자체가 아니라 `무엇의 actual인가`, final GVA/매출 공간 연산자와 어떤 bridge가 필요한가, local-unit geography가 동일한가, 제조업 10인 이상 모집단과 suppression이 결과를 어떻게 제한하는가다. outer actual 값이나 신규 성능 수치는 계산하지 않았다.

## 동의하는 점

1. C가 reconciliation과 predictive child-share validation을 분리한 것은 옳다. 같은 표에서 parent와 child 합이 맞는 것은 회계조건이지 spatial accuracy가 아니다.
2. `S-MMS`는 하나의 조사표 안에서 parent/child, KSIC, 연도, 항목 정의를 공유하므로 표 내부 construct 일관성이 강하다. 출하액과 조사 부가가치는 각각 자체 estimand의 official direct survey actual이다.
3. 출하액을 전 사업체 매출로, 조사 부가가치를 국민계정/지역계정 GVA로 부르지 않은 구분에 동의한다.
4. `S-GRDP` 명목 GVA는 final GVA target과 경제개념상 `S-MMS` 출하액보다 가깝다. 다만 시도별 분산 작성, current revised snapshot, broad 17-activity라는 제한을 별도로 둔 것도 타당하다.
5. 도 소속 일반구 GRDP가 없으므로 포항시→남·북구 direct validation으로 표현할 수 없다는 NO-GO에 동의한다. 광역시 자치구와 포항 일반구는 제도·작성단위가 다르다.
6. 사업체·종사자, 공장·시설, 전력을 criterion actual이 아니라 feature로 제한하고, 동시점 target 표에서 파생한 weight의 누수를 경고한 점에 동의한다.
7. suppression을 0으로 채우거나 parent residual로 복원하지 않고 block 단위로 처리해야 한다는 원칙에 동의한다.
8. `S-MMS`를 최대 `manufacturing establishment-location` analog로 제한하고 fine target accuracy와 5% 주장을 금지한 결론에 동의한다.

## 반박 또는 누락

1. **`S-MMS 출하액 primary`는 프로젝트 target이 동결되기 전에는 정당화되지 않는다.** final target이 GVA라면 조사 부가가치 또는 `S-GRDP` 명목 GVA가 construct상 우선이고, 출하액은 gross output/sales-like secondary다. final target이 매출이라도 출하액은 회계상 매출과 동일하지 않다. 생산품 출고, 사업체 간 이전, 재고 timing, 위탁생산과 가격·중간투입 구조가 다르다. availability와 해상도가 좋다는 이유로 출하액을 primary로 놓으면 공간 연산자의 평가대상이 바뀐다.
2. **출하액과 조사 부가가치를 primary/secondary로 나누는 것만으로는 부족하다.** 둘은 같은 조사단위·등록부·응답과 상당한 lineage를 공유하므로 독립 triangulation 두 개가 아니다. 둘 다 통과해도 `same-survey dual-construct robustness`이지 독립 증거 두 건으로 세면 안 된다.
3. **S-MMS의 `사업체 소재지`가 final local-unit geography와 동형이라는 주장은 codebook 확인 전 조건부다.** 통계단위가 사업체인지 기업체인지, 보조단위·본사·다지역 사업체·공장단위가 어떻게 처리되는지, 지역은 실제 생산사업장 주소인지 등록주소인지 확인해야 한다. 제조 공장은 일반적으로 생산거점에 가깝지만 자동으로 final 사업체조사의 local unit과 같지는 않다.
4. **10인 이상 모집단은 단순 coverage limitation이 아니라 공간 share의 선택 메커니즘이다.** 소규모 사업체 비중은 업종·지역별로 다르고, 소규모가 밀집한 시군구를 구조적으로 과소대표할 수 있다. 특히 final 읍면동·소분류는 소수·소규모·영(0) 셀이 더 많다. 10인 이상에서 잘 작동한 공간 계수를 전 사업체 fine target으로 옮기는 것은 support shift다.
5. **제조업만의 PASS를 전산업 공간 연산자로 전이할 수 없다는 제한을 더 강하게 해야 한다.** 제조업은 공장·면적·전력·생산품과 사업체 소재지가 상대적으로 결합되지만, 건설은 수행지, 환경서비스는 service area/시설, 운수는 network, 정보통신·금융은 본사/지점, 공공·교육·보건은 비시장 산출이라는 다른 공간 메커니즘을 가진다. `S-MMS PASS`의 기본 transfer grade 상한은 제조업 공간축 B가 아니라 `manufacturing-only C`여야 하며 다른 construct actual의 독립 PASS가 있어야 전산업으로 확장할 수 있다.
6. **S-GRDP를 `actual`이라고만 부르면 추계 순환성 위험을 가린다.** 시군구 GRDP는 공식 compiled estimate이며 모든 child GVA가 직접 관측된 것은 아니다. 작성기관이 사업체수·종사자·급여·생산·전력·시설 같은 지역 배분지표로 상위 값을 내려보냈다면, 동일 feature를 쓰는 candidate가 criterion의 편제공식을 재현해 좋아 보일 수 있다. 이것은 실제 지역 GVA에 대한 독립검증이 아니라 official allocation method replication일 수 있다.
7. **S-GRDP의 표 내부 parent/child 일치가 동일 관측근거를 뜻하지 않는다.** parent는 지역계정 상위 추계이고 child는 행정자료·조사·allocation key의 조합일 수 있다. 산업별로 bottom-up 비중과 top-down 배분 비중이 다를 수 있으므로 17개 활동을 하나의 construct quality로 취급하면 안 된다.
8. **`current revised actual`은 무조건 누수나 FAIL은 아니다.** 최종 수정값을 criterion으로 삼는 retrospective structural validation은 가능하다. 다만 결과는 `latest-revised-final-estimate analog`로 제한하고, 최초공표 nowcast 성능을 주장하지 않아야 한다. 진짜 누수는 feature에 당시 미공표 revision을 쓰거나 cutoff 이후 criterion-derived 정보를 넣는 것이다. C의 vintage gate는 outcome vintage와 predictor vintage를 분리해 표현할 필요가 있다.
9. **suppression block 제외는 결과선택 편향을 만들 수 있다.** suppressed block이 작은 지역·산업에 집중되면 complete-case universe는 대형 제조업·대도시 위주가 된다. 실제 값을 본 뒤 관측 가능한 block만 제외하는 것이 아니라, suppression symbol/rule과 최소 관측 child 조건으로 universe를 사전동결하고 제외율·규모·지역·산업 분포를 보고해야 한다.
10. **parent total과 visible child sum의 차이는 단순 accounting gap만이 아니다.** 비밀보호, 기타/미분류, 지역외 단위, 산업분류 차이, 사업체 이동이 섞일 수 있다. visible children을 parent total에 강제 reconciliation하면 숨겨진 mass를 관측 child에 배분해 오차를 왜곡한다. complete observable composition이 아닌 block은 primary metric에서 제외하거나 explicit residual child를 실제값 없이 만들지 말아야 한다.
11. **Phase278형 feature family가 S-MMS에 실제 동형인지 불충분하다.** 읍면동 최종 모델의 사업체·종사자·인구·공장 feature를 시군구로 집계할 수 있다는 것과, 같은 reference period·단위·coverage·vintage를 가진다는 것은 다르다. 특히 S-MMS target과 같은 표의 contemporaneous 사업체·종사자는 operational cutoff 이전 독립 feature가 아닐 수 있다.
12. **`S-MMS`와 `S-GRDP`의 우선순위를 단일 서열로 두면 안 된다.** S-MMS는 공간·산업 세분성과 생산거점 지리에서 강하지만 target construct와 모집단이 좁다. S-GRDP는 GVA와 전산업 coverage에서 강하지만 compiled-estimate circularity와 broad activity가 약점이다. 둘은 primary/backup이 아니라 서로 다른 construct 질문이며, 하나의 결과를 본 뒤 다른 것으로 pivot해서는 안 된다.

## 필요한 추가 증거

1. `S-MMS` 공식 조사표·품질보고서에서 통계단위, 지역귀속, 본사·보조단위·다사업체 기업 처리, 출하액·생산액·주요생산비·부가가치 산식, 10인 기준, 조사모집단 갱신, 비밀보호 기호·규칙을 원문 인용으로 고정해야 한다.
2. 시도 parent가 동일 표의 시군구 child와 정확히 같은 10인 이상 사업체 universe인지, 전국/시도/시군구의 기타·미분류·역외 단위가 있는지 schema-only audit가 필요하다.
3. 연도×시도×산업별 suppression pattern을 actual 값과 분리해 먼저 열고, complete observable composition의 정의와 사전 제외규칙을 hash-lock해야 한다. suppressed value를 유추·복원하지 않는다.
4. 10인 미만을 포함하는 전국사업체조사 사업체·종사자 구조와 `S-MMS` 10인 이상 구조의 coverage overlap을 target을 보지 않는 metadata/분모 수준에서 감사해야 한다. 비교 가능하지 않으면 `10plus_manufacturing_only` claim을 유지한다.
5. `S-GRDP` 14개 시도의 작성지침과 산업별 지역화 source/indicator matrix가 필요하다. 각 활동이 direct bottom-up, pseudo-bottom-up, top-down 중 무엇인지와 candidate feature가 편제에 사용됐는지 표시해야 한다.
6. S-GRDP에 사업체수·종사자·급여·전력·공장·인구가 allocation key로 사용된 산업은 동일 feature candidate의 독립 validation에서 제외하거나 `method-replication diagnostic`으로 별도 보고해야 한다.
7. S-MMS 출하액→매출, 조사 부가가치→국민계정 GVA의 정의 bridge를 표로 고정해야 한다. 차이가 해소되지 않으면 두 outcome의 transfer claim을 각각 별도로 제한한다.
8. actual을 열기 전에 operational prediction cutoff를 정의해야 한다. 연간 부모 총량이 공표된 후 정밀배분인지, 목표연도 중 nowcast인지에 따라 contemporaneous 사업체·종사자 사용 가능성이 달라진다.
9. feature별 `source family, statistical unit, geography basis, coverage threshold, reference period, release date, revision date, available_from` metadata가 필요하다. 같은 MMS 파일의 target-year 보조항목은 criterion-derived companion field로 라벨링해야 한다.
10. final 읍면동 적용에서 상위 train support를 벗어나는 zero rate, 사업체 규모집중, top-1 employer share, 지역당 child 수, feature range를 outcome-blind하게 비교하는 transportability 표가 필요하다.

## 반증 시험

1. **Construct swap test:** 동일 사전등록 prediction으로 S-MMS 출하액 share와 조사 부가가치 share를 각각 평가한다. 한 outcome에서만 PASS하거나 산업별 개선 부호가 크게 다르면 `generic spatial operator`가 아니라 해당 construct 전용 후보로 제한한다.
2. **Compiled-source circularity test:** S-GRDP 작성지침의 공식 allocation key와 겹치는 feature를 제거한 ablation을 사전등록한다. 겹침 feature를 제거하면 개선이 사라지면 경제적 독립 예측이 아니라 편제공식 재현으로 판정한다.
3. **Coverage stress test:** 10인 이상 사업체 비중 또는 small-establishment intensity를 target 비열람 기준으로 block stratification하고 macro metric을 비교한다. 저coverage block에서 일관된 악화가 나타나면 전 사업체·읍면동 transfer를 기각한다.
4. **Suppression placebo:** 공개 suppression pattern을 유지하되 관측 child label을 parent 내 permutation한다. candidate가 정상 결과와 유사하게 개선하면 suppression/size pattern을 학습한 것이므로 기각한다.
5. **Geography-unit test:** 공장/사업체 소재지 feature와 인구·소비지·시설 feature를 분리한다. 제조 출하/GVA에서 무관 geography family가 동일하거나 더 좋은 결과를 내면 local-unit construct 주장을 기각한다.
6. **Large-plant dominance test:** 사전등록한 region-size·industry-size block과 macro-region/macro-industry metric을 병행한다. 전체 개선이 대형 소재 제조업에만 있고 small-region macro가 악화하면 transfer grade를 C로 제한한다.
7. **Same-family control:** MMS 동시점 사업체·종사자와 독립적으로 먼저 공표된 외부 사업체·고용 source를 분리 비교한다. 같은 파일의 동시점 companion field만 개선하면 operational leakage 또는 same-survey coupling으로 기각한다.
8. **Revision robustness:** S-GRDP revised criterion과 가능한 고정 release snapshot을 별도 평가하되 모델은 동일하게 유지한다. 결과 방향이 revision에 따라 뒤집히면 latest-revised retrospective 외 주장을 금지한다.
9. **Visible-mass test:** parent와 공개 child 합이 정확히 대응하는 complete block만 primary로 사용하고 partial block 결과는 별도 diagnostic으로 둔다. partial block 포함 여부에 민감하면 primary universe를 확장하지 않는다.
10. **Cross-family transfer falsifier:** S-MMS에서 PASS한 spatial correction을 S-GRDP 제조업과 비제조 activity에 고정 적용한다. 제조업 GVA에서도 실패하면 shipment-only, 비제조에서 실패하면 manufacturing-only로 제한한다.

## gate 변경 제안

| C의 현재 gate/결정 | H의 변경 요구 |
| --- | --- |
| `S-MMS` 출하액 primary, 조사 부가가치 secondary | Goal의 primary target이 GVA면 조사 부가가치 또는 S-GRDP GVA를 primary로 하고 출하액은 sales-like secondary로 동결. 매출 target이면 출하액을 `shipment_not_sales`로 제한. 결과를 본 뒤 primary 교체 금지 |
| `S-MMS GO_FOR_PREREGISTRATION_ONLY` | `CONDITIONAL_GO_FOR_10PLUS_MANUFACTURING_ESTABLISHMENT_LOCATION_ONLY`. 통계단위·지역귀속·suppression·same-family cutoff·prior exposure gate를 모두 닫기 전 numeric NO-GO |
| `S-GRDP LIMITED_BACKUP` | `CONDITIONAL_GVA_ANALOG_WITH_COMPILATION_CIRCULARITY_AUDIT`. 공식 compiled estimate임을 actual_or_proxy에 명시하고 산업별 작성방법·candidate feature overlap을 hard gate로 추가 |
| historical vintage S-GRDP first-release FAIL | outcome은 `LATEST_REVISED_RETROSPECTIVE_CRITERION`으로 허용 가능. predictor as-of 위반은 veto. 최초공표/nowcast claim은 NO-GO |
| suppression coverage conditional | `COMPLETE_OBSERVABLE_COMPOSITION_REQUIRED`. suppression·기타·미분류로 child mass가 닫히지 않는 parent-industry-year는 primary metric에서 사전 제외; 0대체·잔차복원 금지 |
| official parent·child actual PASS | `PASS_FOR_OWN_ESTIMAND_ONLY`. S-MMS shipment/VA와 S-GRDP compiled GVA를 별도 criterion family로 관리하고 독립 actual count를 부풀리지 않음 |
| 동일 산업·연도 PASS | 동일 통계단위·가격·coverage·지역귀속·compilation method까지 확장. 표 header 일치만으로 construct PASS 금지 |
| manufacturing transfer 제한 | S-MMS 단독 PASS의 transfer grade 상한 `C_manufacturing_only`; S-GRDP 제조업·비제조 또는 다른 독립 construct task의 PASS 전에는 전산업 spatial operator 연결 금지 |
| Phase278 feature family 재사용 | feature별 external source와 operational `available_from`이 target보다 앞서며 final fine 적용과 동일 단위/정규화임을 입증. MMS target-year companion field는 기본 제외 |
| source accounting gap 보고 | visible child composition closure가 없으면 reconciliation 실행 금지. source gap 자체를 별도 metric으로 보고하되 accuracy에 포함하지 않음 |

Sol route lock에는 `S-MMS-shipment`, `S-MMS-survey-VA`, `S-GRDP-nominal-GVA`를 하나의 후보 3개가 아니라 **서로 다른 criterion construct**로 등록하길 권고한다. 모델 후보 budget은 그대로 유지하되 primary estimand 하나를 actual unseal 전에 선택하고 나머지는 사전등록한 robustness/transfer falsifier로만 사용해야 한다.

## 결론

**C의 availability 판단은 수용하지만 `S-MMS 최우선 / S-GRDP backup`이라는 단일 서열은 수정이 필요하다.**

- S-MMS는 시도→시군구, 제조업 사업체 소재지, 동일 조사표라는 점에서 공간 동형성이 가장 강하다. 그러나 10인 이상 제조업의 출하 또는 조사 부가가치 actual일 뿐 전 사업체 매출·지역계정 GVA·전산업 target이 아니다.
- S-GRDP는 GVA construct와 전산업 범위에서 더 가깝지만 공식 compiled estimate이며, 동일 사업체·종사자·시설 지표를 사용한 편제 순환성을 제거하지 않으면 독립 predictive validation이 아니다.
- 출하액을 primary로 고정하려면 목표 주장을 `10인 이상 제조업 shipment spatial allocation`으로 제한해야 한다. GVA 공간 연산자를 검증하려면 GVA criterion을 primary로 동결해야 한다.
- suppression과 10인 기준은 단순 결측이 아니라 small-region/industry 선택편향이므로 complete-block·coverage-stratified gate를 통과해야 한다.
- 모든 gate를 통과해도 허용 상태는 최대 `upper-resolution manufacturing spatial transfer candidate`이며, 읍면동×소분류×월 GVA/매출 정확도 또는 전산업 공간 연산자 채택을 지지하지 않는다.

최종 권고는 `LIMITED_WITH_CONSTRUCT_RELOCK`이다. Sol이 primary estimand, compilation circularity audit, complete observable composition, local-unit codebook, 10인 이상 transfer 상한을 preregistration에 반영할 때만 공간축 수치 실험으로 진행한다.
