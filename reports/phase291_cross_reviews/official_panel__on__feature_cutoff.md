# Phase291 Round 1 — official panel scout가 feature cutoff를 검토

## 상대 제안 요약

Feature cutoff 메모는 공간 후보의 feature를 세 층으로 나눈다. Reference-year 공식 코드에서
만드는 `region_type_code`, 사전 고정 `industry_family_code`, outer-train 내부 계산만 쓰는
`parent_internal_rank_train`은 현재 PASS다. 주민등록 인구 share, 사업체·종사자 share,
`lagged_share_1`은 source 개념은 있으나 exact historical bytes, release/available-from ledger,
geography·industry crosswalk가 닫히지 않아 LIMITED다. Phase278의 포항 전용 2023/2025/2026
snapshot과 learned weight를 과거 전국 시군구 패널로 전달하는 것은 FAIL이다.

Official panel scout의 세 후보 S-GB37, S-JN36, S-CB33은 모두 latest/current retrospective
snapshot이고 exact first-release가 확인되지 않았다. 따라서 feature가 동일 reference year와
geography에 “존재”하는지와, 해당 outer cutoff 전에 “이용 가능했는지”는 별도 판정해야 한다.
현재 자료로 세 후보 모두에 공통되는 사업체·종사자·인구·lag share의 provider release cutoff를
완전히 닫을 수는 없다.

## supported

1. **Reference year와 release vintage를 분리하는 계약을 지지한다.** 경북 2020–2023, 전남
   2005–2023, 충북 2000–2023이라는 target metadata period는 feature의 당시 가용성을 증명하지
   않는다. KOSIS renewal·retrieval 시점도 historical `available_from`의 대용이 아니다.
2. **세 후보 모두를 `LATEST_CURRENT_SNAPSHOT_RETROSPECTIVE`로 제한하는 현재 판정과 feature
   cutoff 메모는 일치한다.** First-release 또는 historical-as-of claim은 exact archived bytes와
   공식 release receipt가 생기기 전에는 금지해야 한다.
3. **주민등록 인구를 가장 먼저 잠글 feature 후보로 두는 순서를 지지한다.** 공식 월별 공표
   체계가 있고 시군구 geography와 직접 결합할 가능성이 사업체·산업 세부표보다 높다. 다만
   현재는 PASS가 아니라 LIMITED다.
4. **사업체·종사자 share를 complete sibling universe에서만 계산하는 계약을 지지한다.** 각 target
   parent의 선언 child 전부가 같은 reference period, vintage, cutoff, 산업분류를 통과해야 하며
   일부 누락을 0 또는 imputation으로 채우면 안 된다.
5. **Phase278 포항 snapshot의 직접 재사용 금지를 지지한다.** 포항 전용 EMD/공장/LOCALDATA
   proxy는 S-GB37의 23개 시군, S-JN36의 22개 시군, S-CB33의 12개 시군에 공통으로 생성되는
   공식 child feature가 아니고 reference cutoff도 맞지 않는다.
6. **`region_type_code`와 `industry_family_code`의 정적 사용은 지지한다.** 단, 각각 target
   reference-year 유효 행정코드와 table의 공식 activity mapping에서 만들어야 한다.

## conditionally_supported

1. **Historical population share는 세 후보 모두에서 조건부 지지한다.** 경북·전남·충북의 시군
   단위가 주민등록 통계에 존재할 가능성과 공식 월별 공표 규칙은 확인됐지만, 후보별 exact child
   code set, reference-month 선택, boundary snapshot, source bytes/hash가 아직 없다. 이 네 항목과
   `available_from <= cutoff_ts`가 닫힌 outer에서만 사용할 수 있다.
2. **사업체·종사자 share는 제한된 reference year에만 조건부 지지한다.** 로컬 metadata의
   `101/DT_1KI3017`은 시군구×산업 사업체수·종사자수를 선언하는 2020 경제총조사 snapshot
   후보이므로 세 target의 2020 geography/activity bridge를 검사할 수 있다. 그러나 이것은
   2021–2023 연례 feature의 존재나 전남·충북 장기 구간의 시계열을 증명하지 않는다.
3. **Annual business/employment를 추가하는 S0A는 조건부 지지한다.** 각 reference year별 공식
   table member, release timestamp, archived bytes, 조사 universe, target child crosswalk가 모두
   있어야 한다. 세 후보 중 한 곳에서만 닫힌 feature를 공통 candidate인 것처럼 다른 provider로
   전파하면 안 된다.
4. **`lagged_share_1`은 후보별 latest-revised retrospective baseline으로만 조건부 지지한다.**
   Target table의 t-1 child current-price values가 t의 cutoff 전에 공개됐다는 공식 receipt,
   동일 item/activity/boundary bridge, descendant purge가 필요하다. 세 target source 자체의
   first-release ledger가 미확인인 현재는 enabled할 수 없다.
5. **S-GB37은 2020–2022 또는 2020–2023 중 boundary-safe segment가 확정될 때 조건부 지지한다.**
   군위 이동과 같은 경계 변화가 target과 feature source에서 동일하게 처리됐다는 year-specific
   code receipt가 필요하다.
6. **S-JN36과 S-CB33의 장기 span은 feature coverage 관점에서 조건부 지지한다.** Target schema가
   2005/2000부터 존재해도 주민등록·사업체·종사자의 동일 definition, archived release, lossless
   boundary bridge가 모든 outer에 존재한다는 뜻은 아니다. 사전 고정된 공통 eligible segment만
   별도 estimand로 허용한다.

## unsupported

1. **사업체·종사자 feature가 세 후보의 모든 reference year와 geography에 이미 존재한다는 주장은
   지지하지 않는다.** 확인된 `DT_1KI3017`은 2020 census snapshot 후보이고,
   `DT_2KI2010_11`은 현재 metadata renewal만 확인됐다. 경북 2021–2023, 전남 2005–2023,
   충북 2000–2023을 덮는 연례 vintage ledger는 없다.
2. **Target metadata의 child 이름과 feature table의 시군구 이름이 같으면 crosswalk가 닫힌다는
   해석은 지지하지 않는다.** Target은 provider-local 23/22/12 child universe이고 feature는
   전국 조사 geography다. Reference-year canonical code, valid_from/to, 일반구 처리, 조사범위가
   일치해야 한다.
3. **공식 보도자료의 대표 release date를 모든 세부 KOSIS member의 `available_from`으로 쓰는 것은
   지지하지 않는다.** 보도자료와 세부표 공개시점이 같다는 receipt가 없으면 UNKNOWN이다.
4. **한 번의 2020 경제총조사 snapshot을 2020–2022 또는 장기 panel 전체의 시변 feature처럼 쓰는
   것은 지지하지 않는다.** 고정 구조 proxy로 사전 정의하는 별도 설계는 가능하지만, annual
   feature나 t-1 feature로 표기할 수 없다.
5. **현재 조회 가능한 revised target의 t-1 share를 과거 outer의 당시-known lag로 간주하는 것은
   지지하지 않는다.** Archived first-release가 없으면 `LATEST_REVISED_WITHIN_TARGET_FAMILY`라는
   evidence ceiling을 유지해야 한다.
6. **Potential target block 수를 feature-eligible block 수로 해석하는 것은 지지하지 않는다.**
   Feature sibling completeness와 cutoff를 적용한 뒤의 공통 block은 아직 산출되지 않았다.

## veto

다음은 세 공식 패널 후보 모두에서 veto한다.

1. Phase278의 2023 EMD 사업체·종사자, 2025 공장, 2026 인구 또는 선택 19개 LOCALDATA 업종을
   S-GB37/S-JN36/S-CB33의 historical feature로 소급하는 것.
2. KOSIS renewal date, retrieval date, filesystem mtime 또는 current snapshot 존재일을 historical
   `available_from`으로 대체하는 것.
3. Target outer보다 늦게 공개된 feature, target year 이후 reference row, t+1 descendant를 train·
   inner data에 남기는 것.
4. 23/22/12개 target sibling 중 feature가 없는 child를 0, 평균, residual 또는 비례배분으로
   채워 parent-relative share를 만드는 것.
5. 현재 행정코드를 경북·전남·충북의 과거 연도에 소급하거나, 청주·청원 및 군위 등 경계
   변화를 손실 없는 공식 bridge 없이 연결하는 것.
6. 사업체·종사자 feature의 조사 universe가 target GRVA의 지역귀속과 동일하다고 근거 없이
   주장하거나, 고용노동부 표를 전국사업체조사의 대체물로 섞는 것.
7. Strict predictive와 ex-post allocation cutoff를 결과를 본 뒤 바꾸는 것. Current parent total은
   ex-post mode에서만 constraint/context로 열 수 있고 child target은 계속 격리해야 한다.
8. 같은 target family의 lagged share를 independent feature 또는 외부 transfer evidence로
   표현하는 것.

## 필수 수정

1. 후보×feature×reference year의 coverage ledger를 만든다. 최소 필드는 `panel_id`, `feature_id`,
   `parent_code`, `exact_child_set_hash`, `reference_period`, `release_date`, `available_from`,
   `retrieval_date`, `revision_date`, `vintage_class`, `source_sha256`, `geography_version`,
   `industry_version`, `sibling_complete`, `cutoff_status`다.
2. S-GB37, S-JN36, S-CB33별로 target child set 23/22/12개와 feature child set의 exact equality를
   machine gate로 검사한다. 이름 비교가 아니라 year-valid canonical code와 table-local code
   bridge를 사용한다.
3. Population은 사용할 reference month와 공표 rule을 사전 고정하고 exact historical download
   bytes/hash를 보존한다. 외국인 포함 여부와 target regional-account population의 개념 차이도
   feature metadata에 기록한다.
4. 사업체·종사자는 `DT_1KI3017` 2020 census 후보와 연례 source를 분리한다. Census snapshot을
   고정 구조 proxy로 쓸 경우 모든 outer에서 동일한 의미로 표시하고 annual/t-1 label을 금지한다.
   연례 feature는 해마다 별도 release receipt가 있는 경우에만 연다.
5. Lagged share에는 target table의 t-1 source hash, 최초 공개일 또는 vintage class, t와 t-1의
   item/activity/boundary bridge, t+1 descendant purge receipt를 저장한다. First-release가 없으면
   evidence ceiling을 명시한다.
6. 경북은 최소한 군위 관련 reference-year mapping, 충북은 청주·청원 장기 bridge, 전남은 장기
   시군 변화 여부를 별도 boundary receipt로 닫는다. Lossless하지 않으면 해당 연도를 제외하고
   사전 고정 segment claim만 남긴다.
7. Common-candidate 원칙을 명시한다. Enabled feature 하나가 어느 outer에서 cutoff 또는 sibling
   completeness를 실패하면 그 feature를 해당 비교의 모든 common folds에서 제거하거나 route를
   fail-closed한다. 결과 후 지역별 feature menu를 바꾸지 않는다.
8. Sol은 수치 실행 전에 cutoff mode, 각 outer의 `cutoff_ts`, allowed reference lag, feature
   allowlist, missing rule, epsilon/clipping, fallback 순서를 semantic hash로 잠가야 한다.
9. 현재 registry 상태는 세 후보 모두 `BLOCKED_FEATURE_RELEASE_LEDGER`와
   `BLOCKED_COMPLETE_FEATURE_UNIVERSE`로 유지한다. 주민등록 인구 exact vintage와 crosswalk가
   먼저 닫힌 후보만 `POPULATION_FEATURE_SCHEMA_PASS`로 승격한다.

## 최종 판정

**`conditionally_supported`**.

Feature cutoff 메모의 원칙과 우선순위는 공식 패널 후보에 적합하다. 그러나 현재 직접 확인된 것은
주민등록 인구의 공식 월별 공표체계, 2020 경제총조사형 시군구×산업 metadata, 일부 current
metadata뿐이다. 경북·전남·충북 각각의 target reference years와 23/22/12개 child에 대응하는 exact
historical feature bytes, release/available-from, complete crosswalk는 아직 없다. 따라서 정적 공식
코드와 outer-train-only 변환 외에 사업체·종사자·인구·lag share의 provider cutoff는 아직 닫히지
않았으며, 세 panel 모두 `CONDITIONAL_SCHEMA_DISCOVERY_ONLY / NO_NUMERIC_FEATURE_GO`를 유지해야
한다.
