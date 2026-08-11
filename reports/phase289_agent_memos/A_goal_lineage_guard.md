# 역할

`A goal_lineage_guard`로서 Phase44/45·278·279·285·287·288의 데이터·판정 계보, 보호 artifact, 과거 actual 노출, 현재 Git/index 경계를 독립 감사했다. 다른 Phase289 agent memo는 읽지 않았다. 이 메모는 모델·feature·route를 선택하지 않으며, Phase289가 상위 해상도 actual을 이용한 새 유사검증으로 진행할 수 있는 보호선과 금지선을 정한다.

감사 기준은 2026-08-11 현재 branch `codex/pohang-phase289-upper-actual-analog-validation`, HEAD `89e42f376c400ae3fe586978beef1f0f71d8411f`이다. GitHub Issue와 backlog 항목은 제공되지 않았고 저장소 `docs/index.md`는 존재하지 않는다. 따라서 상위 `AGENTS.md`, Goal §1·§7, `docs/dev-wiki/log.md`의 기존 Phase288 기록, 최신 Phase288 handoff와 보호 manifest를 권위 순서로 사용했다.

## 확인한 사실

**기준선 계보**

| 단계 | 직접 확인한 현재 권위값 | 계보·운영상 의미 |
| --- | --- | --- |
| Phase44/45 산업축 | 중분류 share MAE `8.4940657392%p`, 소분류 fallback MAE `4.9754256943%p` | 2015 포항 구조에서 목표 상위산업을 제외해 선택한 산업구조 앵커다. 소분류 값은 현재 읍면동×소분류×월 정확도가 아니다. |
| Phase278 공간축 | MAE `2.8744088298%p`, Phase43 대비 `0.0722657557%p` 개선, 46/74 중분류 개선 | 2023 읍면동×중분류 사업체·종사자 분포를 이용한 leave-one-industry-out 공간배분 기준선이다. |
| Phase279 구 진단축 | MAE `8.8019455368%p`, Phase43 대비 `0.0072886811%p` 개선, 40/70 업종 개선 | 2024 남·북구×중분류 매출 actual을 외부 목표산업 평가에 사용한 진단축이다. 최종 cube의 독립 fine actual이 아니다. |
| Phase285 | 공간 후보 `2.8705874111%p`는 materiality gate 미달, 구 direct proxy `9.5882093010%p`는 악화 | Phase278·279 유지가 확정됐다. F41 허가연면적은 2024 구 매출을 본 discovery candidate일 뿐 채택되지 않았다. |
| Phase287 | BuildingHUB `73,008` raw/observed unique PK, `LIMITED_PK_SEMANTICS`; independent holdout·prediction·numeric metric 모두 0 | pagination 결함만 복구했다. current snapshot은 historical vintage가 아니며 종료상태는 `data_quality_fix_only`다. |
| Phase288 | Route C, `baseline_only_with_uncertainty_metadata`; actual·accuracy metric·numeric proxy 모두 0행 | F41/F37 수치 route를 닫고 Phase279와 final cube를 변경하지 않았다. Phase289는 이 route를 재시도하는 단계가 아니다. |

Phase45 status는 29개 읍면동, 74개 중분류, 228개 소분류, 36개월, base `238,032`행, multiresolution `523,872`행을 기록한다. 회계 최대오차 `2.328e-10` 또는 Phase283의 다해상도 상한 `4.657e-10`은 합계 무결성이지 예측 정확도가 아니다.

사용자가 원하는 평균 5% 이내라는 목표는 현재 권위 metric과 곧바로 비교할 수 없다. Phase44/278/279 수치는 share MAE `%p`, 일부 과거 제조업 실험은 WAPE, Phase289 기본 primary는 upper-actual WMAPE다. 서로 다른 단위·분모·해상도를 평균내어 5% 달성으로 선언해서는 안 된다. 5%는 직접 관측된 각 상위 analog task에서 사전등록할 수 있는 aspirational threshold일 뿐, 읍면동×소분류×월 정확도 보증이 될 수 없다.

**현재 Git/index 상태**

- branch는 Phase288 closure commit에서 분기했으며 현재 HEAD는 `89e42f3…`이다.
- index에는 기존 전국 Phase267/268 관련 정확히 11개 path만 staged돼 있다.
- 이 11개만 선택한 cached binary patch SHA-256은 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`이며 Phase288 receipt와 현재 재계산값이 일치한다.
- 각 index blob도 Phase288 receipt와 일치한다. Phase289가 stage된 뒤 index 전체 hash·path 수는 달라질 수 있으나 이 11개 path-restricted patch와 blob은 변하면 안 된다.
- Phase45와 poster script의 기존 tracked dirty 변경, Phase269~285의 기존 untracked 파일이 존재한다. 이들은 Phase289 소유가 아니며 reset·checkout·clean·덮어쓰기·커밋 대상이 아니다.
- Phase278·279·285 보고서·실행산출물 중 일부는 현재 Git에 추적되지 않더라도 보호 manifest의 현재 hash가 권위 receipt다. `git clean`은 이 계보를 파괴할 수 있으므로 금지한다.

**보호 receipt**

| 보호 단위 | 현재 권위 SHA-256/aggregate | 판정 |
| --- | --- | --- |
| Phase287/288 보호 26-path canonical map | `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7` | Phase288 verifier가 현재 26/26 불변을 재확인 |
| final multiresolution cube | `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63` | hash-only 보호, 값 parse 금지 |
| Phase279 directory, 3 files | `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3` | 정렬 relative path+NUL+file hash aggregate, 값 parse 없이 보호 |
| Phase45 status | `6aa2c1a7b0a458884173d416c7a970151f439f5d83fe9eb31d384161e2e412fd` | 불변 |
| Phase278 report / manifest | `48e8bcfe…cec0b30` / `77df4a8c…6973d242` | Phase289 baseline input으로 hash-lock 필요 |
| Phase285 report / directory aggregate | `42befc19…0dab3ad` / `6aa34897…5e000b` | reject 판정과 source-family history 보호 |
| Phase287 BuildingHUB manifest | `9778e6b1…b3f88be` | current snapshot·PK·보호 receipt 권위 |
| Phase287 independent-validation manifest | `4c3248fd…00ea8c` | target actual 미열람·numeric evaluation 미승인 |
| Phase288 claim contract | `9444b133…95cc18` | fine actual·pseudo-actual·accuracy claim 금지선 |
| Phase288 execution manifest | `7cc6d7c4…45b1aa` | Route C, raw 12, protection receipt 권위 |
| staged 11 restricted patch | `be602f7e…e9b4` | Phase289 전 과정에서 보존 |

Phase288 reproducibility 보고서 178행은 `scripts/verify_partial_statistics_phase52_building_permit_events.py` 해시를 `1d75225bb8…`로 적었지만, Phase287·288 manifest와 현재 파일의 독립 재계산은 모두 `1d75225bbd50ff2b81d6dbe923f308b6ceaec9db2731d0530f50dd0c2eec7023`이다. 최신 보호 manifest가 권위라는 Goal §1 규칙에 따라 후자를 동결값으로 사용해야 한다. 이는 보호 실패가 아니라 보고서의 수기 전사 오기이며, Phase289 manifest는 사람이 옮긴 표가 아니라 파일에서 직접 산출한 hash를 저장해야 한다.

## 사용 가능한 데이터

| 자료 | Phase289에서 허용할 역할 | confirmatory 상태 |
| --- | --- | --- |
| 포항 제조업 중분류 16개, 2020~2024 GVA·종사자 | 산업 연산자 설계·과거 rolling 재현·discovery/validation | 여러 Phase269~285 실험에 이미 노출돼 새 untouched outer test가 아님 |
| 2023 포항 29개 읍면동×74개 중분류 사업체수·종사자 | Phase278 baseline 재현, feature/criterion construct 비교 | Phase278 선택·평가에 사용돼 새 confirmatory outer actual이 아님; 매출/GVA도 아님 |
| 2024 포항 남·북구×약 70개 중분류 사업체·종사자·매출 | Phase279 재현과 discovery 기록 | Phase279 평가와 Phase285 proxy/F41 screen에 노출돼 confirmatory 재사용 금지 |
| 2015 포항 산업 매출구조 | Phase44/45 산업 baseline 재현 | weight 및 fallback 선택에 노출됨; 새 outer test 금지 |
| Phase287 BuildingHUB 73,008-row current snapshot | feature coverage·schema·현재 수집 integrity | actual이 아니며 historical as-of feature로 사용 금지 |
| Phase288 공식 F41/F37 raw 12개·ledger 8행 | source provenance·construct gap·vintage limitation | target actual이 아니고 Phase289 F41/F37 numeric route 근거로 승격 금지 |
| Phase44/45·278·279·285 prediction/detail·manifest | 기존 baseline을 동일 fold에서 재현하고 lineage를 비교 | 후보 선택 전에 baseline lock 용도로만 사용; outer actual leakage를 유발하는 target-derived 열은 feature 금지 |
| 새 공식 광역시도/시군구×산업×연·분기 actual | 상위 동형 analog의 child criterion 후보 | source·vintage·crosswalk·최소 outer block gate를 통과하고 과거 discovery에 미노출인 block만 confirmatory 가능 |

Phase287·288에서 actual을 열지 않았다는 사실은 그 이전에 이미 노출된 2015·2023·2024 actual을 다시 깨끗하게 만들지 않는다. 반대로 Phase287/288 raw feature source 자체는 outcome exposure가 없으므로, historical vintage와 construct gate를 새로 통과할 경우 feature-side evidence로는 검토할 수 있다.

## 사용 불가능한 데이터

- 존재하지 않는 읍면동×KSIC 소분류×월 GVA/매출 actual, 이를 보간·배분·reconciliation해 만든 pseudo-actual, 또는 proxy 합성 정답은 사용할 수 없다.
- 2015 포항 산업 매출구조, 2023 읍면동 사업체·종사자 구조, 2024 남·북구 매출, 2020~2024 제조업 GVA 패널을 **새 confirmatory outer actual**이라고 부를 수 없다. 이들은 prior exposure registry에 `discovery_or_prior_validation`으로 표시해야 한다.
- 특히 2024 남·북구 매출은 Phase279 전 업종 평가, Phase285 direct-proxy·F41 discovery에 이미 반복 사용됐다. 이를 다른 feature/window/업종 gate 선택 후 같은 데이터에서 다시 평가하면 confirmatory가 아니라 재탐색이다.
- current BuildingHUB snapshot의 과거 event date, current FactoryOn·공장현황 snapshot, current 행정경계를 historical as-of predictor로 사용할 수 없다.
- final cube cell, Phase279 결과 cell, 목표 actual에서 파생한 weight·fallback·scaler·imputer·threshold는 Phase289 feature 또는 route 선택 input으로 사용할 수 없다.
- F41 수행지 activity, F37 시설 activity, 사업체 소재지 매출, GVA, 종사자, 생산량을 동일 estimand로 합칠 수 없다.
- 단순 합계 일치, Phase283 회계 PASS, reconciliation-only gain, negative-control과 비슷한 improvement는 성능 actual로 사용할 수 없다.
- metric 단위가 다른 Phase44/278/279 MAE `%p`와 제조업 WAPE/Phase289 WMAPE를 평균내어 “평균 5%”를 만들 수 없다.

## 권장 실험

1. 모델 학습 전에 현재 baseline/protection receipt를 `phase289_preregistration_manifest.json`에 다시 계산해 동결한다. 최소 동결 대상은 보호 26-path map, final cube, Phase279 aggregate, Phase278·285 report/manifest, Phase287 BuildingHUB/independent manifests, Phase288 claim/estimand/Sol/execution manifests, staged 11 path·blob·restricted patch다.
2. upper-actual registry에 `prior_exposure_status`, `prior_phase`, `prior_role`, `confirmatory_eligible` 또는 동등 필드를 추가한다. Goal의 필수 schema를 유지하면서 이 sidecar를 두어도 된다.
3. 축별 universe를 세 층으로 분리한다: `historical_discovery`, `inner_validation`, `untouched_confirmatory_outer`. 과거 포항 2015·2023·2024와 제조업 2020~2024는 앞 두 층에만 둔다.
4. confirmatory outer는 과거 Phase44~288에서 후보·window·gate 선택에 쓰지 않은 새 지역×연도×산업 block이어야 한다. 새 block이 없으면 해당 축은 `BLOCKED` 또는 discovery-only로 남기고 numeric PASS를 만들지 않는다.
5. 같은 공식 actual table에서 산업만 leave-one-out한 경우에도 사전 연구가 전체 table을 본 이력이 있으면 완전한 독립 confirmatory로 세지 않는다. 필요한 경우 leave-one-region, release-after-freeze year, 또는 사전 미열람 도시를 outer unit으로 사용한다.
6. 각 upper analog의 기존 baseline을 동형 조건으로 재현한 다음 후보를 비교한다. 기존 metric 숫자를 새 fold의 baseline으로 복사하지 않는다.
7. 사용자의 5% 목표는 `upper analog WMAPE <= 5%`처럼 직접 actual이 있는 각 사전등록 task에서만 secondary aspirational gate로 둘 수 있다. Goal의 필수 상대개선·fold win·worst-degradation·negative-control gate를 대체해서는 안 된다.
8. Phase289 구현 write scope는 새 `reports/pohang_phase289_*`, `reports/phase289_agent_memos/`, `reports/phase289_cross_reviews/`, `data/processed/phase289_*`, 명시된 Phase289 scripts/tests, 필요한 최소 log entry로 제한한다. Phase44~288 파일과 legacy raw는 read-only다.
9. commit은 Phase289 exact pathspec만 사용한다. ignored `data/`는 정확한 Phase289 path만 `git add -f --`하고, 매 commit 전후 staged 11 restricted patch와 blob을 재검산한다.
10. Sol route lock과 preregistration hash가 생기기 전에는 모델을 학습하거나 actual prediction table을 생성하지 않는다. 이 메모의 판정은 registry·계보·보호 작업에만 적용된다.

## 반증 가능한 가설

- **A-H1:** Phase289 시작 직후와 각 실행·commit 이후 보호 26-path map, final cube, Phase279 aggregate, staged 11 restricted patch가 모두 동결값과 일치한다. 하나라도 다르면 계보 보호 가설은 기각된다.
- **A-H2:** 모든 confirmatory outer block은 Phase44~288의 target·candidate·feature·window·gate 선택 이력과 disjoint하다. 한 block이라도 과거 결과를 보고 선택됐으면 confirmatory 독립성은 기각된다.
- **A-H3:** 2024 남·북구 매출을 이용한 모든 Phase289 결과는 discovery/prior-validation으로만 표시된다. 이를 confirmatory PASS나 새 성능개선으로 표시하면 claim 계약은 기각된다.
- **A-H4:** Phase289 산출물은 final cube와 Phase279에 write하지 않으며 Phase288 `independent_actual_rows=0`, `accuracy_metric_rows=0`, `final_cube_modified=false` 사실을 소급 변경하지 않는다.
- **A-H5:** 새 upper actual을 사용한 후보가 사전등록된 동형 baseline과 동일 outer fold에서 Goal의 PASS gate와 별도 5% aspirational gate를 통과한다. 통과하지 못하면 baseline 유지이며 5% 목표는 미달로 보고한다.
- **A-H6:** reconciliation 전후 합계오차 개선을 제거해도 child-share/child-level 성능 개선이 남는다. 남지 않으면 연산자 성능 가설은 기각된다.
- **A-H7:** Phase289 commit의 changed pathset은 preregistered Phase289 allowlist의 부분집합이고 기존 staged 11·unrelated dirty/untracked path는 포함하지 않는다. 한 건이라도 포함되면 Git 완료 gate는 실패한다.

## Hard gate

| gate | 현재 판정 | 진행 조건 또는 stop 조건 |
| --- | --- | --- |
| Checkpoint 0 기준선 재현 | `LIMITED / 진행 중` | Goal §7의 모든 verifier·Phase283·poster·diff 검사를 현재 tree에서 PASS하고 영수증을 남겨야 한다. 본 감사에서는 Phase288 verifier PASS와 보호 26/staged 11 불변을 확인했으나 전체 명령 묶음은 L 역할의 독립 영수증이 필요하다. |
| 보호 baseline | `PASS` | P0 `372abf…`, P1 `b46500…`, 보호 26 map `f2045e…`, staged patch `be602f…` 유지. drift 즉시 NO-GO. |
| prior-exposure registry | `FAIL_NOT_YET_FROZEN` | Sol/preregistration 전에 2015·2020~2024·2023·2024 actual 노출 이력을 machine-readable하게 동결해야 한다. |
| untouched confirmatory actual | `UNKNOWN` | 각 축 최소 outer block과 historical vintage를 source scout가 입증해야 한다. 기존 포항 패널만으로는 충족하지 않는다. |
| Phase288 claim 경계 | `PASS` | fine actual·pseudo-actual·fine accuracy claim 금지, final cube 불변을 유지한다. |
| Sol/preregistration | `FAIL_NOT_YET_CREATED` | candidate·feature·split·metric·stop rule·5%의 지위가 hash-lock되기 전 training 금지. |
| Git scope | `PASS_AT_ENTRY` | 기존 staged 11 exact path/blob/patch 보존, broad add/reset/clean 금지, Phase289 allowlist만 commit. |

현재 hard-gate 결과는 **evidence registry와 council 진행에는 LIMITED**, **모델 학습·numeric 성능판정·shadow/final 연결에는 NO-GO**다.

## 누수·개념 위험

1. **actual 재사용 누수:** 2024 구 매출은 이미 Phase279와 Phase285 F41 screen에 사용됐다. 산업·feature 이름만 바꿔 재사용해도 독립 검증이 아니다.
2. **연구자 노출:** 보고서에 셀별 고오차 업종과 후보 성능이 공개돼 있다. 이 정보를 보고 특정 산업·지역을 outer로 선택하면 target-independent split이 아니다.
3. **시간 vintage 누수:** current snapshot에 과거 reference date가 있어도 그 시점에 이용 가능했던 historical vintage가 아니다. `available_from <= cutoff`를 fold별로 증명해야 한다.
4. **target-derived feature:** Phase279 share, Phase278 actual residual, 전체기간 scaling, outer year parent/child actual 파생 weight를 feature에 넣으면 안 된다.
5. **construct 전환:** 매출·GVA·종사자·사업체·생산·시설 activity는 서로 다른 target이다. 한 target에서 5%를 달성해 다른 target 정확도로 전이할 수 없다.
6. **해상도 비동형:** 상위 지역·산업·시간 task가 fine operator와 feature family·normalization·residual 구조를 공유하지 않으면 structural transfer claim도 불가하다.
7. **reconciliation 착시:** child 합을 parent와 맞춘 것은 회계조건이다. reconciliation 전후 predictive error를 분리하지 않으면 improvement가 과장된다.
8. **metric 착시:** `%p share MAE`, APE, WAPE, WMAPE, macro metric은 상호교환 불가다. “평균 5%”의 metric·단위·weight를 사전등록해야 한다.
9. **small-cell 은폐:** aggregate WMAPE가 대규모 지역·산업에 지배될 수 있다. macro, p90, worst group, 신규 20% APE cell을 함께 적용해야 한다.
10. **Git 손실:** Phase278~285의 일부 권위 파일은 untracked 상태다. `clean`, broad checkout/reset 또는 broad stage는 계보를 삭제·혼합할 수 있다.
11. **수기 hash 전사:** Phase288 reproducibility 문서에서 확인된 한 글자 오기처럼 보고서 표만 믿으면 잘못된 drift 판정을 할 수 있다. manifest는 현재 bytes에서 기계 산출해야 한다.
12. **Phase288 범위 소급변경:** Phase289 upper analog actual이 확보돼도 Phase288 F41/F37 target actual이 생긴 것이 아니다. Phase288 bounded state를 재해석하면 안 된다.

## 참고한 공식자료·논문

이 독립 memo는 신규 웹 탐색이나 다른 Phase289 memo에 의존하지 않고 다음 저장소 권위자료를 직접 확인했다.

- Phase289 Goal 원문, 특히 §1 권위 컨텍스트, §5 A 역할, §6 Round 0 형식, §7 Checkpoint 0, §19 누수 금지, §23 테스트, §24 Git 보호.
- 상위 `/Users/bellhundred/git-repo/AGENTS.md`와 `docs/dev-wiki/log.md`의 Phase287·288 기록.
- `reports/partial_statistics_estimation_phase44_gva.md`, `reports/partial_statistics_estimation_phase45_gva.md`와 Phase44/45 status JSON.
- Phase278·279·285 보고서와 각 execution manifest.
- Phase287 BuildingHUB execution manifest, independent-validation manifest·decision.
- Phase288 final handoff, no-actual claim contract, estimand/proxy contract, Sol decision, red-team, reproducibility audit, execution manifest.
- `reports/pohang_next_experiment_handoff.md`의 baseline·actual 패널·prior discovery 기록.

방법론 참고문헌은 Goal이 지정한 Tashman (2000)의 out-of-sample 평가, IMF Quarterly National Accounts Manual의 temporal disaggregation/vintage 원칙, Eurostat regional accounts methods, Aitchison compositional analysis, Rao & Molina small area estimation, Hyndman 계열 hierarchical reconciliation 원칙을 Phase289 methodologist가 원문 검증해야 한다. Agent A는 이들 문헌을 이용해 route를 승인하지 않았다.

## GO / LIMITED / NO-GO

**최종 판정: `LIMITED`.**

- **GO 범위:** Checkpoint 0 전체 재현, upper-actual registry, prior-exposure ledger, resolution contract, council cross-review, 보호·Git receipt 작성.
- **LIMITED 이유:** 현재 권위 baseline과 보호선은 재현되지만, untouched confirmatory upper actual과 vintage, prior-exposure machine lock, Sol route, preregistration hash가 아직 없다.
- **NO-GO 범위:** 지금 단계의 모델 학습, candidate prediction, numeric 성능 PASS, 평균 5% 달성 주장, fine shadow cube, Phase279/final cube 변경.

Phase289는 새로 확보한 미노출 상위 actual block을 사전등록한 동형 task에서 평가할 때만 성능 실험으로 전환할 수 있다. 그런 block이 없으면 기존 actual의 discovery/validation 재현까지만 허용하고 해당 축을 `BLOCKED`로 남겨야 한다.
