# Phase290 Round 0 — B upper-panel architect / A goal-lineage guard 독립 감사

## 감사 범위와 결론

이 메모는 Phase44/45·278·279·285·287·288·289의 저장소 계보와 Phase289 upper-actual registry, prior-exposure ledger, resolution mapping을 바탕으로 한 **패널 구조·목표 계보 감사**다. 다른 Phase290 memo는 열지 않았고, raw ZIP을 해제하거나 target value를 읽지 않았으며, Phase290 actual·예측·성능 수치를 만들지 않았다.

**최종 판정: `LIMITED`**. Phase290이 prior-exposed/latest-revised 자료를 clean confirmation이 아닌 retrospective development benchmark로 재분류하는 것은 타당하다. 다만 현재 어떤 패널도 그대로 수치 실행에 들어갈 unconditional `GO`는 아니다. 축별 schema closure와 parent-child universe, suppression, boundary/KSIC, vintage 계약을 먼저 hash-lock해야 한다. 이 계약을 통과한 패널만 route-local preregistration으로 넘기고, 실패 패널은 다른 축을 연쇄 차단하지 않는다.

## 현재 사실

### 목표와 계보

| Phase | 확정된 역할 | Phase290에서의 보존 규칙 |
| --- | --- | --- |
| 44 | 2015 경제총조사 사업체·종사자·매출을 이용한 업종 배분 민감도 및 고정 기준선. 중분류와 소분류 선택은 이미 outcome에 노출됨 | 새 candidate 선택 자료가 아니라 고정 benchmark/parity 자료로만 사용. 매출·고용을 GVA actual로 해석 금지 |
| 45 | Phase44 산업 배분, 공간·시간 배분과 회계 정합을 통합한 운영 cube | final cube와 accounting output 불변. 회계 정합은 정확도 증거가 아님 |
| 278 | 2023 포항 읍면동×중분류 사업체수/종사자수 own-variable actual에 대한 full nested CV | GVA·매출 성능이 아닌 spatial operator의 cross-construct development evidence로만 사용 |
| 279 | 2024 포항 남·북구×중분류 매출 own-estimand full nested CV | prior-exposed discovery benchmark. 고정 외부 진단에는 쓸 수 있으나 재선택·clean confirmation 불가 |
| 285 | source/family gate에서 기존 기준선 유지; 신규 family가 adoption gate를 넘지 못함 | baseline-retained 결정과 family-level 비교 규칙 보존 |
| 287 | BuildingHUB pagination을 복구했으나 F41/F37 독립 outcome route는 차단됨. current snapshot, limited PK semantics, numeric performance 0 | 건축·시설 proxy를 upper actual로 승격 금지. pagination integrity와 coverage만 계승 |
| 288 | 독립 actual/proxy 부재로 header-only, baseline-only-with-uncertainty metadata | confidence를 accuracy로 해석하거나 proxy scenario를 actual로 만드는 경로 금지 |
| 289 | clean upper actual 기준에서는 모든 축·joint route `NONE`, `blocked_by_missing_upper_actual`; value/parser/decompress 0 | 이 결론과 baseline/final cube 보호를 유지. Phase290은 confirmatory 판정을 뒤집는 것이 아니라 development-only 질문을 새로 여는 것 |

Phase289의 보호 기준은 Phase45 final cube SHA-256 `372abf8a…f63`, Phase279 directory digest `b4650034…21c3`이다. Phase290은 이 보호 객체를 수정하거나 후보를 연결할 권한이 없다.

### construct와 증거 등급

- `survey value added`, `compiled regional GVA/GRVA`, `sales`, `business count`, `employment`, `building/facility proxy`는 서로 다른 construct다. 같은 표 또는 같은 공간비중이라는 이유만으로 합동 actual로 묶을 수 없다.
- 시군구 실질 GRVA와 시도 분기 실질 GRDP는 compiled regional-accounts actual이지만, current revised/latest workbook이며 과거 as-of release chain이 아니다.
- 포항 광업·제조업조사 부가가치는 10인 이상 조사 모집단의 own-estimand actual이지만 같은 모집단의 명시적 parent, suppression closure, 2024 KSIC revision이 아직 잠기지 않았다.
- 포항 읍면동 사업체수/종사자수와 일반구 매출은 각각 자기 변수에 대해서는 actual이다. 그러나 fine GVA actual의 대용물이 아니다.
- Phase287 BuildingHUB와 Phase288 KECO/하수 GIS 계열은 source coverage 또는 proxy metadata일 뿐, 본 감사의 upper actual panel이 아니다.

### raw/processed inventory와 prior exposure

- 시군구 실질 GRVA: `data/raw/expanded_sigungu_grva_real.json` → `data/processed/expanded_sigungu_grva_real.csv`. current-revised compiled actual, Phase19 계열에 value/candidate/metric/selection 노출.
- 시도 분기 실질 GRDP: `data/raw/sido_quarterly/2026년_1분기_실질_지역내총생산(잠정).xlsx` → `data/processed/phase211_gyeonggi_2024_2025_grdp_extension/phase211_sido_quarterly_xlsx_long.csv`. 한 개 latest workbook이며 Phase209/211/232/233 및 nationwide 흐름에 노출.
- 포항 제조업 중분류 부가가치: `data/raw/expanded_manufacturing_sigungu_by_code/` → `data/processed/expanded_manufacturing_sigungu_ksic.csv`. Phase5–9/109/269–275/285에 노출.
- 포항 2023 읍면동 사업체/종사자: `data/raw/phase42_pohang/pohang_business_survey_2023.zip`. Phase42/43/278/285에 노출.
- 포항 2024 일반구 매출: `data/raw/phase42_pohang/pohang_business_survey_2024.zip`. Phase279/285에 노출.
- S-MMS 후보: `data/raw/phase289_upper_actual/S_KOSIS_MMS_KSIC10_2020_2022/provider_original/`의 연도별 provider ZIP 3개. Phase289 receipt상 3/3 byte hash는 닫혔지만 exact-source historical access, first release, schema, suppression, boundary와 parent는 미확정이고 target value는 열지 않았다. overlapping successor `DT_1FS1101`은 이미 노출됨.
- 시도별 명목 시군구 GRDP family는 현재 `data/raw/kosis_216_DT_GRDP202037_02_metadata.json` metadata만 있고 actual raw capture가 없다.

## panel inventory 요약

| Panel / source ID | 축·construct | parent → child 후보 | exposure / vintage | 현 gate | 판정과 허용 mode |
| --- | --- | --- | --- | --- | --- |
| `S_KOSIS_MMS_KSIC10_2020_2022` | 공간 / survey VA | 시도 → 시군구, KSIC 고정 | exact-source access 미확정; successor 노출; first release 불명 | item/unit, 명시 parent, child universe, suppression/other, 경계, KSIC, feature cutoff 미해결 | **NO-GO now**. schema closure 뒤 `LATEST_VINTAGE_STRUCTURAL` 또는 archived release가 입증될 때만 별도 검토 |
| `S_KOSIS_PROVINCIAL_SIGUNGU_NOMINAL_GRDP_2020_2022` | 공간 / nominal compiled GVA | 시도 → 시군구·자치구 | prior-exposed, current revised; raw actual 미수집 | 작성기관별 방법·표 차이, 일반구 부재, suppression와 boundary 미고정 | **NO-GO now**. actual raw와 공통 stable universe 확보 뒤 retrospective only |
| `J_SI_SIGUNGU_REAL_GRVA_2019_2023` | 공간 / real compiled GRVA | 시도 또는 관측 child 합 → 시군구 | Phase19 노출, current revised | visible composition closure, 도/광역시 경계 차이, suppression, chain-volume construct | **LIMITED**. 활동별 `ALLOCATION_ONLY_ACTUAL_PARENT`; 산업 간 가산 금지 |
| `S_POHANG_EMD_BUSINESS_EMPLOYMENT_2023` | 공간 / 사업체수·종사자수 own-variable | 포항 → 29 읍면동, 중분류 고정 | Phase42/43/278/285 노출, current snapshot | suppression, KSIC revision, 법정/행정동 및 사업체 소재지 계약 | **LIMITED**. own-variable cross-construct operator 진단만 |
| `S_POHANG_GENERAL_GU_SALES_2024` | 공간 / 매출 own-estimand | 포항 → 남·북구, 중분류 고정 | Phase279/285 노출, current snapshot | 2-child composition, suppression/KSIC release 미확정 | **LIMITED**. locked transfer diagnostic only; 선택·confirmation 금지 |
| Phase44 2015 경제총조사 | 산업 / 매출·고용 | 상위 산업 → 중·소분류 | Phase44/45/285에 전면 노출 | 단일연도, GVA construct 불일치 | **LIMITED**. 고정 baseline parity only |
| `I_POHANG_MMS_VALUE_ADDED_2020_2024` | 산업 / survey VA | 광업·제조업 또는 visible child sum → 16개 공통 중분류 | 전면 노출, current revised | official same-universe parent 없음, `X` suppression, complete-case selection, 2024 KSIC | **LIMITED conditional**. fixed common universe와 complete visible block일 때 `ALLOCATION_ONLY_ACTUAL_PARENT` |
| `T_MODS_SIDO_QUARTERLY_REAL_GRDP_2015_2025` | 시간 / real compiled GRDP | 연간 활동 → 분기 활동 | 전면 노출, single latest workbook | first-release archive 없음, chain volume, annual-parent provenance, suppression 미문서화 | **LIMITED conditional**. `LATEST_VINTAGE_STRUCTURAL`; as-of claim 금지 |
| `J_IT` | 산업×시간 / 같은 시도 분기 GRDP 물리 source | 연간×활동 → 분기×활동 | temporal panel과 동일 노출·vintage | 독립 panel 아님; 축별 gate와 composition closure 필요 | **LIMITED after axes**. 동일-source joint diagnostic만, cross-panel evidence로 count 금지 |
| `J_ST`, 3축 official actual | 공간×시간 또는 3축 | — | local official actual 없음 | parent/child actual 부재 | **NO-GO** |
| Phase287/288 proxy families | proxy / current snapshot | 불명확 | outcome 없음 | producer location, entity semantics, vintage 불충족 | **NO-GO as actual** |

## 가정

다음은 사실이 아니라 Phase290 설계를 가능하게 하는 명시적 가정이며, 하나라도 깨지면 해당 route만 중단한다.

1. prior exposure는 clean confirmation을 영구적으로 금지하지만, 모든 selection을 outer-train 안에 다시 넣는 nested blocked CV와 완전한 exposure label이 있으면 retrospective development 질문은 허용된다.
2. official parent가 없는 경우 child 합은 **end-to-end forecast parent가 아니라 allocation-only accounting parent**로만 쓸 수 있다. 이때 complete child universe와 suppression-free visible composition이 필수다.
3. 실질 연쇄가격 계열은 산업 간 합산하지 않고 동일 활동의 지역 또는 시간 composition만 평가하면 construct 손상을 제한할 수 있다. 공식 문서가 이를 부정하면 route를 닫는다.
4. 행정경계와 KSIC가 기간 전체에서 lossless identity 또는 사전등록된 many-to-one aggregation으로 고정되는 subset이 존재할 수 있다. split/merge를 임의 비례배분하지 않는다.
5. `X`, 비공개, 누락, 기타/미분류는 0이 아니다. parent residual로 복원하지 않고 block coarsening 또는 exclusion이 가능하다고 가정한다.

## 필요한 데이터 계약

각 panel은 값 접근·모델 실행 전에 아래 계약을 한 행짜리 registry와 machine-readable manifest로 고정해야 한다.

1. **Identity/provenance**: source ID, 공식 기관·표 ID, raw/processed 절대 경로, byte SHA-256, retrieval/release/revision date, prior-exposure phase와 exposure 종류.
2. **Estimand/construct**: item, unit, price basis, nominal/real, survey VA/compiled GVA/sales/employment 등 정확한 의미; 허용 claim label.
3. **Parent-child universe**: parent key, child key 전체 목록, 포함/제외/기타/미분류 규칙, official parent 여부, child-sum parent이면 `ALLOCATION_ONLY_ACTUAL_PARENT` 표기, closure tolerance.
4. **Suppression/zero**: true/structural/rounded zero와 suppressed/missing을 분리하는 symbol map; threshold와 complementary suppression; residual reconstruction 금지; 완전 관측 block 판정식.
5. **Geography**: 기준일자별 공식 코드, 자치구/일반구 구분, 법정동/행정동 구분, boundary version, merge-only crosswalk와 coverage receipt. producer/establishment/worksite/service-origin location을 혼합하지 않는다.
6. **KSIC**: revision, level, code universe, 기간 간 lossless 또는 many-to-one mapping; one-to-many가 필요한 cell은 제외. 산업명 fuzzy match 금지.
7. **Vintage/features**: `FIRST_RELEASE_ARCHIVE`, `HISTORICAL_AS_OF`, `LATEST_REVISED`, `CURRENT_SNAPSHOT_RETROSPECTIVE` 중 하나; feature availability cutoff와 동일 release의 companion fields 누출 여부.
8. **Validation unit**: 독립 outer block의 정의와 수, train/validation/test chronology, candidate identity budget, fixed baseline, metric denominator와 zero-denominator rule.
9. **Independence**: 같은 물리 source의 파생 panel은 한 family로 묶고 transfer family 수를 중복 계산하지 않는다.

## 권장 실험

### 0. schema-closure dry run — 수치 모델 전 필수

각 panel에 대해 header/schema와 공식 metadata만으로 계약을 검사한다. 결과는 `ELIGIBLE_DEVELOPMENT`, `ELIGIBLE_DIAGNOSTIC_ONLY`, `BLOCKED_SCHEMA`, `BLOCKED_UNIVERSE`, `BLOCKED_SUPPRESSION`, `BLOCKED_MAPPING`, `BLOCKED_VINTAGE` 중 하나로 제한한다. S-MMS의 실패를 다른 패널에 전파하지 않는다.

### 1. 공간 operator development

- 1순위: `J_SI_SIGUNGU_REAL_GRVA_2019_2023`의 stable geography×activity subset. 활동별로 child composition을 만들고, 산업 합산은 하지 않는다.
- 2순위 transfer diagnostic: Phase278 읍면동 사업체/종사자 own-variable panel. 후보 선택에는 쓰지 않고 1순위에서 잠긴 operator를 적용한다.
- 3순위 locked diagnostic: Phase279 일반구 매출. 2-child 구조의 제한을 명시하고 재튜닝하지 않는다.
- S-MMS와 명목 시군구 GRDP metadata-only family는 schema closure 전 제외한다.

### 2. 산업 operator development

- 포항 제조업조사에서 KSIC10 공통 중분류 universe를 source rule로 재구성한다. 과거 성능을 보고 고른 16개 complete-case 목록을 그대로 정답 universe로 간주하지 않는다.
- official parent가 없으면 suppression 없는 complete block의 visible child sum을 allocation-only parent로 사용한다. 이는 end-to-end forecasting 평가가 아니다.
- Phase44/45는 frozen baseline parity, Phase278/279는 construct가 다른 transfer diagnostic으로만 사용한다. 서로 다른 단위의 loss를 하나의 pooled metric으로 평균하지 않는다.

### 3. 시간 operator development

- 시도 분기 실질 GRDP를 `LATEST_VINTAGE_STRUCTURAL`로만 평가한다. annual activity parent와 quarterly child의 동일 price basis·release·coverage를 먼저 증명한다.
- outer block은 시간순으로 차단하고, 모든 tuning을 outer-train 안에서 수행한다. same-workbook future revisions와 contemporaneous child-derived indicators는 feature에서 제외한다.
- first-release archive가 확보된 subset만 별도 `PSEUDO_REALTIME` 실험으로 승격한다. latest workbook 결과를 pseudo-real-time으로 소급 표기하지 않는다.

### 4. cross-panel transfer와 joint

- 축별 operator를 panel A의 outer-train에서 잠근 뒤 construct가 다른 panel B에는 zero-retuning으로 적용한다.
- 적어도 두 개의 독립 panel family가 없으면 strong transfer claim을 만들지 않는다. 동일 분기 GRDP source의 temporal과 industry×temporal view는 한 family다.
- joint `J_IT`는 두 단일축 gate가 모두 통과한 뒤에만 실행하며, joint 이득을 단일축 성능 개선으로 소급 해석하지 않는다. `J_ST`와 3축 route는 actual이 생기기 전 열지 않는다.

## 금지할 해석

- Phase289의 clean-confirmation 차단이 해소됐다는 해석.
- retrospective/latest-revised 결과를 2025 또는 향후 실제 forecast 정확도로 해석.
- sales, business count, employment, building/facility proxy를 fine GVA actual로 호칭.
- accounting reconciliation 또는 child 합 일치를 예측 정확도 개선으로 호칭.
- suppressed/missing/other를 0 또는 parent residual로 복원.
- latest workbook을 historical as-of 또는 first release로 호칭.
- 동일 source의 파생 view를 독립 transfer panel 두 개로 계산.
- current boundary를 과거에 역투영하거나 one-to-many KSIC를 비례배분.
- Phase290 결과로 Phase45 final cube, Phase279 artifact, shadow/final recommendation을 수정.
- outer block이 적은 결과, post-selection subset, pooled row 수를 근거로 5% 달성 또는 confirmation을 주장.

## 예상 실패모드

1. parent와 child의 조사 모집단 또는 지역 작성기관이 달라 수치상 닫혀 보여도 same-universe가 아닌 경우.
2. suppressed child를 제외한 visible mass가 panel마다 달라 operator가 disclosure pattern을 학습하는 경우.
3. current revised target와 당시 이용 불가능했던 feature를 결합해 미래정보 누출이 생기는 경우.
4. 산업 코드명 매칭으로 KSIC revision의 split/merge를 숨기는 경우.
5. 일반구·자치구, 법정동·행정동, 사업체 소재지·공사현장·서비스권역을 혼동하는 경우.
6. Phase278/279처럼 이미 선택에 쓰인 panel을 다시 test로 사용해 selection bias를 confirmation으로 오인하는 경우.
7. 같은 KOSIS workbook의 재표현을 독립 panel로 중복 계산하는 경우.
8. 연쇄가격 산업 합이 비가산적인데 회계 parent를 강제로 만들어 reconciliation-only gain이 생기는 경우.
9. outer block이 아니라 행 수를 표본수로 세어 uncertainty를 과소평가하는 경우.
10. schema gate 실패를 우회해 proxy 또는 pseudo-actual로 target을 만드는 경우.

## 중단 기준

해당 route는 아래 중 하나라도 발생하면 값 접근·모델·metric 전에 중단한다.

- 공식 item/unit/construct가 하나로 고정되지 않음.
- same-universe parent 또는 complete allocation-only child universe를 증명하지 못함.
- suppression symbol/other/unclassified 규칙이 불명확하거나 residual reconstruction이 필요함.
- geography/KSIC가 identity 또는 lossless many-to-one으로 고정되지 않음.
- raw/processed hash, release/revision, prior exposure가 registry와 일치하지 않음.
- `PSEUDO_REALTIME`인데 first-release/as-of target 또는 feature cutoff byte를 증명하지 못함.
- 독립 outer block이 development 최소조건에 미달하거나 test가 candidate 선택에 재사용됨.
- negative/nonfinite/duplicate/zero-denominator 처리 규칙을 사전 고정하지 못함.
- candidate가 fixed identity budget을 넘거나 baseline/metric을 결과 확인 후 변경함.
- 보호된 Phase45/279 artifact 또는 final/shadow 연결에 diff가 생김.

모든 공간·산업·시간 route가 위 조건에서 닫히면 Phase290은 `NO-GO / baseline retained`로 종료한다. 한 route만 통과하면 그 route만 `LIMITED`로 진행하고 joint로 확대하지 않는다.

## 참고한 공식문서·논문

- 국가데이터처 KOSIS, 광업·제조업조사 `DT_1FS1001_S` 및 `DT_1FS1101`, 지역소득 시군구 GRDP/GRVA table family. 본 감사에서는 저장소 registry에 기록된 table identity와 metadata만 사용했으며 공식 schema 미확정 사항은 통과로 간주하지 않았다.
- 국가데이터처/지역소득 작성기관, 시도 분기 실질 지역내총생산 잠정 workbook. latest revised structural benchmark와 historical as-of release를 구분하는 근거로 사용했다.
- Eurostat, *Manual on Regional Accounts Methods* (2013), DOI: 10.2785/33649 — regional accounts의 지역 귀속, 방법 차이와 comparability 제약.
- IMF, *Quarterly National Accounts Manual — 2017 Edition*, Chapter 6 — benchmarking과 reconciliation을 forecasting gain과 구분하는 원칙.
- Rao & Molina, *Small Area Estimation*, 2nd ed. (2015) — upper-to-lower estimation과 domain/universe 명세.
- Aitchison (1982), “The Statistical Analysis of Compositional Data,” DOI: 10.1111/j.2517-6161.1982.tb01195.x — share vector 비교의 compositional geometry.
- Tashman (2000), “Out-of-sample Tests of Forecasting Accuracy” — 시간 차단 평가.
- Varma & Simon (2006), “Bias in Error Estimation When Using Cross-validation for Model Selection” — nested CV 필요성.
- Cawley & Talbot (2010), “On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation” — selection/evaluation 분리.
- Hyndman et al. (2011), “Optimal Combination Forecasts for Hierarchical Time Series”; Wickramasuriya, Athanasopoulos & Hyndman (2019), “Optimal Forecast Reconciliation through Trace Minimization” — reconciliation의 역할과 독립적인 base forecast 평가 필요성.

## GO / LIMITED / NO-GO 판정

- **GO**: 없음. 현재 계약만으로 즉시 numeric development를 승인할 panel은 없다.
- **LIMITED**: 시군구 실질 GRVA, 포항 제조업 survey VA, 시도 분기 실질 GRDP를 각각 route-local schema closure 후 retrospective development로 검토. Phase278/279/44는 locked transfer/baseline diagnostic으로만 사용.
- **NO-GO**: S-MMS는 schema/parent/suppression/boundary/KSIC closure 전, 명목 시군구 GRDP family는 actual raw capture 전, Phase287/288 proxy는 actual로, `J_ST`와 3축은 official actual 전 모두 중단.

따라서 다음 행동은 numeric backtest가 아니라 **세 개 LIMITED 후보의 데이터 계약 작성 → 독립 verifier로 closure 확인 → 통과 route만 preregistration** 순서다. Phase289의 `blocked_by_missing_upper_actual`, 기존 기준선, final cube는 그대로 유지한다.
