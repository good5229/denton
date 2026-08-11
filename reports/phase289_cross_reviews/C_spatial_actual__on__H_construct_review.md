# 검토 대상

H의 `economic_construct_reviewer` 메모를 C의 공식 공간 actual 조사 결과와 대조했다. 검토 범위는 construct bridge, 공통·업종별 feature family, 상위 공간 actual에서 fine target으로의 전이, negative control, veto다. 새 outer actual 수치나 target 값은 열지 않았으며 availability·schema·공표단위·정의만 근거로 삼았다.

C가 확인한 공간 후보는 두 개다. 주 후보 `S-MMS`는 KOSIS `DT_1FS1001_S`의 광업·제조업조사로, 시도→시군구, KSIC10, 2020~2022, 10인 이상 사업체, 출하액을 자체 estimand의 primary actual로 둔다. 예비 후보 `S-GRDP`는 시도→시군구 명목 GVA 계열이다. 일반시의 시군구→일반구 경로는 공식 동일정의 child actual을 확보하지 못해 NO-GO다. 따라서 이 검토의 종합 판정은 `수정 후 LIMITED`다.

## 동의하는 점

- 판정 단위를 `변수 × 통계단위 × 공간귀속 × KSIC × 기준시점 × 가격·회계기준`으로 묶고, 공식자료라도 다른 construct의 actual로 승격하지 않는 원칙에 동의한다.
- Phase278의 읍면동 종사자 비중은 GVA·매출 actual이 아니며, 시도→시군구 상위 PASS도 읍면동×소분류×월 정확도나 5% 달성을 식별하지 못한다.
- 기업·사업체·공장·시설·공사현장·서비스권역을 구분하고, 생산자 소재지와 수행지·소비지·시설점을 공식 bridge 없이 바꾸지 않는 veto에 동의한다.
- 동일 KSIC revision, reference/release/revision vintage, 당시 이용 가능성, prior exposure, parent reconciliation과 child-share 성능의 분리는 모두 hard gate여야 한다.
- 공통 backbone과 사전고정 업종 family mask, partial pooling, 근거가 약한 correction의 0 수축은 자유로운 업종별 사후선택보다 방어 가능한 하나의 후보 구조다.
- 사업체수·종사자수·시설수·전력·용량으로 GVA나 매출 pseudo-actual을 만들 수 없고, 같은 survey family의 여러 열을 독립 triangulation으로 세어서는 안 된다.

## 반박 또는 누락

1. **출하액의 전역적 feature 강등은 잘못이다.** H는 권장 실험에서 생산·출하를 모두 feature로만 두지만, 출하액은 제조업 출하 spatial analog에서는 공식 direct actual이다. `DT_1FS1001_S`의 출하액은 GVA·매출 actual이 아니나, 자체 estimand인 `10인 이상 제조 사업체의 연간 출하액` criterion으로는 사용할 수 있다. 올바른 규칙은 “GVA route에서는 proxy, shipment route에서는 actual”이며 두 route의 score·주장을 합치지 않는 것이다.
2. **실질 GRVA를 공간 primary로 삼는 것은 불안정하다.** H가 든 `expanded_sigungu_grva_real.json`은 실질 연쇄계열이어서 child level 합과 parent reconciliation의 가산성이 보장되지 않는다. 공간 share·합계보존 실험은 같은 도 표 안의 명목 GVA를 우선해야 한다. 실질계열은 제공기관이 해당 수준의 가산성을 명시하지 않는 한 growth 진단용으로만 제한한다.
3. **실험 actual이 아직 하나로 고정되지 않았다.** `expanded_manufacturing_sigungu_ksic.csv`에는 exact KOSIS table ID, 원문 SHA, KSIC revision, 기준연도, item, suppression symbol, download/release/revision date가 결여되어 있다. `DT_1FS1001_S`(KSIC10, 2020~2022)와 현행 `DT_1FS1101`(KSIC11)을 한 panel에 암묵적으로 섞으면 안 된다.
4. **lagged criterion backbone은 fine-feature 동형성을 깨뜨린다.** 상위 analog에서만 존재하는 lagged GVA·출하 actual share를 primary 후보에 넣으면, 그러한 actual이 없는 fine target에 같은 연산자를 운반할 수 없다. fine에서 실제 cutoff 당시 존재하는 feature만 쓴 모델을 primary로 두고, lagged-actual 모델은 upper-oracle 진단으로 별도 보고해야 한다.
5. **동일 조사·동일 연도의 항목은 availability leakage가 될 수 있다.** MMS의 사업체수·종사자수·출하액·부가가치가 한 번에 공표된다면, 같은 연도 출하 outcome과 함께 나온 사업체·종사자를 실시간 feature로 쓰면 안 된다. lagged vintage 또는 outcome보다 먼저 독립 공표된 원천만 허용해야 한다.
6. **공간 hierarchy gate가 부족하다.** KOSIS parent-child hierarchy, 기준연도 경계, child count, 코드 중복, coverage, MOIS/KOSTAT crosswalk를 fold별로 동결해야 한다. 광역시의 자치구와 일반시의 일반구는 동일 child 단위가 아니며, 현재 확인 결과 일반구 route는 대체 analog가 아니다.
7. **MMS support 제약이 transfer claim에 충분히 반영되지 않았다.** 10인 미만 사업체가 제외되는 MMS의 관계는 소규모 사업체가 많은 fine target으로 일반화되지 않는다. S-MMS PASS는 제조업·10인 이상·사업체 소재지 범위의 공간 operator 후보일 뿐, 전산업 공통 backbone의 검증이 아니다.
8. **주소 shortcut veto는 더 정밀해야 한다.** 조사 사업체 주소가 공식 criterion의 공간귀속이면 그것은 shortcut이 아니라 target geography다. veto 대상은 시설·공사·서비스 발생지 또는 본사 주소를 생산 local unit 주소로 임의 전환하는 경우다.
9. **비밀보호 셀 처리가 빠졌다.** suppression을 0으로 채우거나 parent 잔차로 숨은 child를 복원하면 pseudo-actual이 된다. 공개 child coverage와 평가 가능 support를 분리하고, 은폐 셀이 있는 block은 사전규칙에 따라 제외·부분평가해야 한다.
10. **행 단위 표본수가 과대계상될 위험이 있다.** 같은 parent의 child들은 합계 제약으로 종속된다. split, bootstrap, 유의성은 child 행이 아니라 최소 `parent region × year` outer block을 기준으로 해야 한다.

## 필요한 추가 증거

- Sol이 primary route를 `S-MMS shipment` 또는 `S-GRDP nominal GVA` 중 하나로 사전등록하고, 다른 route는 독립 secondary construct로 고정해야 한다.
- 원문 registry에는 provider, table ID, exact item, unit, population/threshold, statistical unit, spatial attribution, KSIC revision, reference year, first-known release, revision, retrieval date, raw SHA를 넣어야 한다.
- 최소 3개의 미노출 outer block 또는 그에 상응하는 독립 holdout이 A의 lineage audit로 증명되어야 한다. 증명하지 못하면 결과는 development-only다.
- 각 fold에 대해 parent code, child code 목록, boundary vintage, 포함·제외 지역, child 수, 중복 0건, 공개값 coverage, parent-child 합계 오차를 freeze해야 한다.
- suppression 기호의 공식 의미와 평가 제외 규칙, 합계에 포함되는 비공개 셀의 처리법을 제공기관 문서로 닫아야 한다.
- primary 모델의 모든 feature가 fine task에도 같은 통계단위·공간귀속·시점에서 존재한다는 feature-isomorphism matrix가 필요하다. 없는 feature는 primary transfer claim에서 제거해야 한다.
- 명목 GVA를 쓸 경우 시도 parent와 시군구 child가 같은 도 작성기관·표·가격기준인지, MMS를 쓸 경우 10인 이상 기준과 조사 사업체 소재지 귀속이 전 기간 동일한지 확인해야 한다.

## 반증 시험

1. **공간 membership placebo:** year×industry 안에서 child의 parent 소속을 바꾸되 child 수와 규모분포를 보존한다. candidate가 실제 hierarchy보다 뚜렷하게 낫지 않으면 spatial signal을 기각한다.
2. **boundary-vintage placebo:** 기준연도 대신 미래 또는 최신 경계를 의도적으로 적용한다. 성능이 같거나 좋아지면 코드·경계 leakage 또는 불감성을 의심하고 veto한다.
3. **자치구/일반구 label placebo:** 자치구와 일반구를 같은 행정수준으로 취급하는 잘못된 mapping을 control로 둔다. 이 control과 구분되지 않으면 geography construct를 통과하지 못한다.
4. **reconciliation-only control:** uniform, lagged share, parent-total 강제합만 적용한 결과와 candidate를 분리 비교한다. 합계보존만으로 얻은 개선은 child allocation 증거로 세지 않는다.
5. **suppression placebo:** masked cell을 0 또는 parent residual로 복원한 잘못된 control을 명시적으로 실행한다. candidate의 우위가 이 가공에 의존하면 NO-GO다.
6. **feature-availability ablation:** 같은 해 MMS 동시공표 열과 상위 전용 lagged actual을 제거한 `fine-available-only` 모델을 primary로 재평가한다. 개선이 사라지면 transfer claim을 반증한다.
7. **support stress:** 10인 이상 coverage가 낮거나 소형 사업체 비중이 높은 block, small-cell block, 최대집중 산업을 별도 macro로 둔다. 평균 개선과 함께 worst/new-20% downside를 통과해야 한다.
8. **block inference:** child-row random split 대신 leave-one-parent-region 또는 leave-one-parent-year outer split과 block bootstrap을 사용한다. 최소 3 outer block에서 부호·순위·개선이 유지되지 않으면 채택하지 않는다.

## gate 변경 제안

- H의 criterion gate를 `자체 estimand actual`로 수정한다. 출하액은 shipment route에서 actual, GVA/매출 route에서는 proxy다.
- 공간 primary는 `nominal additive level`을 요구한다. 실질 연쇄 GRVA는 제공기관의 가산성 확인 없이는 reconciliation criterion으로 금지한다.
- `EXACT_TABLE_GATE`: table ID·item·KSIC revision·연도·원문 SHA·release/revision 중 하나라도 미고정이면 실행 불가로 한다.
- `BOUNDARY_CODE_GATE`: 기준연도 parent-child 목록, 자치/일반구 유형, crosswalk, 중복 0, 공개 coverage가 고정되지 않으면 NO-GO다.
- `SUPPRESSION_GATE`: masked 값을 0 또는 잔차로 복원하지 않으며, 평가 가능 child support가 사전 최소치를 못 채우면 해당 block을 제외한다.
- `FEATURE_ISOMORPHISM_GATE`: fine에서 이용 불가능한 lagged actual 및 동시공표 outcome-family 열을 primary 모델에서 제거한다. upper-oracle 결과는 별도 등급으로만 보고한다.
- `SUPPORT_GATE`: MMS는 제조업 10인 이상 population으로 claim을 한정하고, 소형사업체 중심 fine target으로의 grade 상한을 C로 둔다.
- `INDEPENDENCE_GATE`: 최소 3 unexposed/equivalent outer block이 증명되지 않으면 confirmatory PASS를 금지한다.
- `INFERENCE_GATE`: split·bootstrap·win count의 독립 단위는 parent-region/year block이다. child 행을 독립 표본으로 세면 veto다.
- `CLAIM_GATE`: 상위 공간 PASS의 최대 문구는 `criterion-specific upper-resolution spatial transfer candidate`다. 전산업, 일반구, 읍면동×소분류×월 정확도 및 5% 달성으로 확장하지 않는다.

## 결론

H의 construct 분리와 보수적 family-gated hybrid 방향은 유지할 가치가 있으나, 현재 형태 그대로는 `LIMITED`다. 가장 큰 수정은 출하액을 전역적으로 feature로 강등하지 말고 자체 shipment estimand의 official actual로 인정하는 것, 실질 연쇄 GRVA 대신 명목 GVA를 additive spatial criterion으로 우선하는 것, 그리고 fine에서 존재하지 않는 lagged actual·동시공표 열을 primary backbone에서 제거하는 것이다.

권고 순서는 `S-MMS shipment`와 `S-GRDP nominal GVA`를 서로 섞지 않은 별도 registry로 고정하고, exact table·boundary·suppression·vintage·feature-isomorphism gate를 닫은 뒤, 최소 3개의 parent-region/year outer block에서 spatial placebo와 block bootstrap을 수행하는 것이다. 이 요건을 충족해도 GO 대상은 상위 해상도의 criterion-specific operator 후보뿐이며 fine accuracy 채택은 계속 NO-GO다.
