# 검토 대상

`reports/phase289_agent_memos/D_temporal_actual_scout.md`의 시간축 제안을 Agent F의 provenance·vintage 관점에서 역검토했다. 검토 범위는 official quarterly criterion, current/latest와 first-release 구분, Phase209·211·232·233 및 전국 장기검증의 prior exposure, feature cutoff, 최소 outer year 성립 여부다. 신규 outer actual 값이나 Phase289 성능 수치는 계산·노출하지 않았다.

## 동의하는 점

1. 국가데이터처 2026Q1 실질 GRDP XLSX의 시도×광역활동×분기 수준값은 Phase289 시간축에서 가장 직접적인 official upper-resolution criterion이다.
2. 2015Q1~2026Q1 history는 2026Q1 공표 시점의 latest/revised snapshot이지 과거 reference quarter별 historical as-of archive가 아니다.
3. `data/raw/official_quarterly_grdp/`의 2025Q1~2026Q1 PDF packages는 게시일·retrieval·SHA가 보존된 first-release archive지만, PDF에서 확인한 성장률·기여도와 XLSX의 수준값을 같은 변수의 first-release/revised pair로 취급할 수 없다.
4. 최신수정치 재분석과 strict real-time validation을 분리하고, 전자를 `registered reanalysis of a prior-exposed latest-vintage upper-resolution actual panel`로 제한하자는 D의 claim boundary는 타당하다.
5. annual reconciliation error와 quarter shape accuracy를 분리하고, 연쇄가중 산업값의 비가산성을 고려해 중복 집계 활동을 제외해야 한다.
6. 시군구×산업×분기와 읍면동×소분류×월 official actual은 없으므로, 시도×광역활동×분기 결과를 fine target 정확도로 확대할 수 없다.

## 반박 또는 누락

1. D의 `최소 3개 outer year = PASS for latest-vintage reanalysis`는 criterion reference-year 수만 센 판정이다. Goal의 공표시점 계약까지 적용하면 outer eligibility는 `criterion coverage ∩ parent availability ∩ 모든 feature available_from ∩ 최소 train history`로 계산해야 한다. 현재 feature registry가 `current snapshot; no archived vintage`이므로 strict track의 eligible outer year는 PASS로 선언할 수 없다.
2. 한 XLSX에 2015~2025 완전연도가 있어도 독립 vintage가 여러 개 생기는 것은 아니다. 이는 여러 reference-year block이 든 **단일 2026Q1 vintage**다. latest-revised retrospective track에서 chronological fold를 만들 수는 있지만, fold 수를 historical vintage 수 또는 실시간 재현 횟수로 표현하면 안 된다.
3. T1-L의 prediction cutoff가 불명확하다. `연간 parent → 같은 해 4개 분기`가 annual benchmark publication 이후의 분해 과제라면 cutoff는 해당 annual parent가 공표된 날짜여야 한다. 그 시점에는 child quarter actual도 이미 공표됐을 수 있으므로 이는 forecast가 아니라 hidden-child reconstruction이다. 반대로 분기 중 nowcast라면 same-year annual parent 자체가 아직 없다. 두 estimand를 한 fold로 섞으면 안 된다.
4. 동일 XLSX의 4개 quarter 합으로 annual parent를 만들면 criterion-derived constraint다. operator-only counterfactual에는 허용될 수 있으나 `official independently available annual parent`가 아니며, operational cutoff도 증명하지 않는다. 공식 연간 지역소득의 exact table·release·revision을 별도 parent로 잠그거나 `derived_from_heldout_child_sum`으로 명시해야 한다.
5. D가 후보 feature로 둔 목표연도 전국×업종 움직임은 target 시도를 포함한 부분합이고 동일 XLSX/동일 공표계열에서 파생될 수 있다. target-region contribution과 동시공표 정보를 제거하지 않으면 leave-one-region-out 평가에서도 target leakage가 남는다.
6. 생산·서비스 지수의 `current snapshot`을 final-vintage structural feature로 쓰는 것은 가능하지만 `available_at_prediction_time=true`가 아니다. current snapshot 값을 fold t에 넣고 단지 날짜순 split을 했다는 이유로 rolling-origin 또는 공표시점 누수 0을 주장할 수 없다.
7. prior exposure가 D의 기술보다 더 강하다. Phase211·232·233뿐 아니라 `nationwide/sido_long_window_quarterly_validation.md`가 동일 long table의 17개 시도×비중복 활동×2016~2025를 이미 사용했고, target-containing 전국 분기 움직임과 직전연도 anchor 계열의 연도·업종 취약성도 공개했다. 이 정보는 baseline, feature family, 취약 업종, outer year 선택에 모두 영향을 줄 수 있다.
8. D는 Sol이 비례형 Denton, 직전연도 계절 share, 최근 3개년 평균 중 하나를 고르게 했다. 하지만 동일 actual에서 선행 정책 성능이 이미 공개돼 있으므로 결과를 본 사후 baseline 선택 위험이 있다. primary baseline은 Goal의 권위 기본값인 proportional Denton으로 규칙 기반 고정하고, 나머지는 secondary comparator로만 두는 편이 안전하다.
9. `14개 비중복 활동`의 exact allowlist, 분류 revision, 기간별 정의 안정성, 기타산업·순생산물세의 처리 규칙이 memo에 문자열 수준으로 잠기지 않았다. total·서비스 상위집계를 제외한다는 설명만으로는 구현 시 universe drift를 막기 어렵다.
10. 2026Q1 XLSX의 공식 download URL·HTTP receipt·revision history가 없다는 사실은 적었지만, raw→long 변환의 sheet name, parser version/script SHA, 단위 변환, Unicode exact path까지 하나의 lineage hash-lock으로 요구하지 않았다.

## 필요한 추가 증거

1. 2026Q1 XLSX의 공식 page URL, attachment/download URL, posted_at, retrieved_at, raw SHA, 잠정/final 상태를 담은 source sidecar.
2. raw XLSX `실질금액` sheet에서 long CSV로 가는 변환 script path·commit/SHA, sheet/header 규칙, 단위 변환, derived SHA와 key uniqueness receipt.
3. exact 14-activity allowlist와 각 활동의 공식 정의·KSIC revision·기간 중 definition break 여부.
4. official annual parent 후보의 table ID, price basis, reference year, first release/revision date. 분기합을 parent로 쓸 경우 별도 `criterion_derived_parent=true` 표시.
5. 후보 feature별 `reference_period`, `first_release_date`, `revision_date`, `retrieved_at`, `available_from`, raw path/SHA를 period 단위로 연결한 ledger. `documented_or_proxy_lag` 같은 포괄 문자열은 부족하다.
6. target region을 제외한 전국/peer aggregate를 실제로 만들 수 있는지와, 만들 때 official aggregate와 달라지는 derived lineage를 검증한 receipt.
7. Phase209·211·232·233·nationwide 장기검증별로 사용한 region×activity×period, baseline/candidate family, 공개 metric 여부를 적은 prior-exposure matrix.
8. 각 track별 eligible outer-year 계산표. 최소한 `criterion_available`, `parent_available`, `all_features_available_by_cutoff`, `prior_exposure`, `eligible_reason`이 필요하다.
9. first-release PDF growth/contribution과 latest XLSX level을 절대 paired revision으로 join하지 않는 schema/test.

## 반증 시험

1. **Cutoff intersection test:** preregistered cutoff를 적용한 뒤 feature row를 하나라도 제거해야 하면 기존 `available_at_prediction_time` 판정은 기각한다. strict track은 eligible 완전 outer year가 3개 미만이면 수치실험을 실행하지 않는다.
2. **Latest-vs-as-of test:** paired historical archive가 확보된 기간만 동일 동결 모델을 두 vintage에서 재실행한다. prediction hash·선택정책·fold winner가 달라지면 latest-revised 결과의 실시간 전이를 기각한다.
3. **Target-containing aggregate test:** 전국 same-activity feature를 `(a) 공식 전국값`, `(b) target 시도 제거 peer aggregate`, `(c) 1개 release lag`로 사전등록 ablation한다. (a)의 우위가 (b)/(c)에서 사라지면 leakage-dependent candidate로 기각한다.
4. **Parent provenance test:** official annual parent와 held-out child 합 derived parent를 분리 실행한다. 두 parent에서 candidate 순위가 달라지면 operator 성과가 parent construction에 의존한다고 보고 transfer grade를 낮춘다.
5. **Prior-exposure exclusion test:** 선행 보고에서 직접 사용·공개된 region×activity×period block을 discovery로 제외한다. 남은 등록 block이 3개 outer year를 만들지 못하거나 우위가 유지되지 않으면 confirmatory 성격을 기각한다.
6. **Baseline lock test:** proportional Denton을 primary로 고정한 manifest hash가 actual open 이전과 이후 동일해야 한다. 선행 성능을 근거로 primary comparator를 바꾸면 experiment를 중단한다.
7. **Revision-variable identity test:** first-release PDF와 latest XLSX join key에 `measure_type`과 `value_basis`가 다르면 verifier가 paired revision 계산을 거부해야 한다.

## gate 변경 제안

D의 시간축 gate를 아래처럼 두 층으로 바꿔야 한다.

| gate | latest-revised registered reuse | strict historical as-of |
| --- | --- | --- |
| official quarterly level criterion | PASS | PASS only where same-variable first-release level exists |
| 최소 3개 outer reference year | CONDITIONAL PASS after exact universe freeze | FAIL until cutoff-intersection table proves 3 years |
| 독립 historical vintage 3개 이상 | FAIL; 단일 2026Q1 snapshot | FAIL |
| feature available at prediction time | NOT APPLICABLE to structural final-vintage fit; never label PASS | FAIL with current snapshot features |
| new confirmatory outer actual | FAIL, prior-exposed whole workbook | FAIL |
| parent availability | CONDITIONAL; official annual source or derived-parent label required | FAIL until release ledger exists |
| national aggregate leakage | CONDITIONAL; target-region removal required | CONDITIONAL; target-region removal plus release lag required |
| 실행 허용 | one frozen structural reanalysis only | numeric experiment blocked |

Sol route는 `T1-L latest-vintage structural registered reuse` 최대 1회로만 승인할 수 있다. 다음을 preregistration에 고정해야 한다.

- claim: `retrospective latest-revised upper-resolution operator reanalysis`, not rolling-origin real-time validation;
- primary baseline: proportional Denton, other seasonal baselines secondary only;
- exact 14-activity allowlist;
- exact parent provenance and cutoff estimand;
- candidate feature는 target-region-excluded 또는 criterion과 독립된 source만;
- strict `available_at_prediction_time` metric은 생성하지 않고 `NOT_ESTIMABLE_NO_HISTORICAL_VINTAGE`로 둔다;
- outer-year 과반 승리는 reference-year block win이지 vintage replication이 아님;
- 5% 기준은 이 latest-revised official upper actual task에만 해당하며 fine target·실시간 성능에 적용하지 않음.

## 결론

D의 **LIMITED** 판정에는 동의하지만, `최소 3개 outer year PASS`와 `rolling-origin` 표현은 그대로 승인할 수 없다. current XLSX는 충분한 reference-year coverage를 가진 official criterion이지만 단일 latest vintage이며, feature cutoff·parent publication·target-containing aggregate·prior exposure가 해소되지 않았다.

따라서 권고는 `LIMITED_PROCEED_LATEST_REVISED_REGISTERED_REUSE_ONLY`다. Sol은 strict historical as-of 시간축을 **BLOCKED**로 두고, latest-revised 구조 재분석만 한 번 허용해야 한다. 추가 provenance evidence가 없어도 이 제한경로는 실행할 수 있으나, historical vintage PASS, 공표시점 누수 0, 독립 confirmatory PASS 또는 fine-resolution accuracy 개선을 주장해서는 안 된다.
