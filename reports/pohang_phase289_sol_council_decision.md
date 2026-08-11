# 포항 Phase289 Sol Council Round 2 결정

## 1. 판정 경계

| 항목 | 고정값 |
|---|---|
| 역할 | `M sol_experiment_director` |
| 판정일 | `2026-08-11` |
| branch | `codex/pohang-phase289-upper-actual-analog-validation` |
| baseline HEAD | `89e42f376c400ae3fe586978beef1f0f71d8411f` |
| 입력 | Phase289 Goal, A–I·L Round 0 memo, 고정 pair 교차검토 10개, 해상도 계약, upper-actual registry, prior-exposure·vintage ledger, Phase288 claim/protection authority |
| outer actual value | 열지 않음 |
| target/final cube/Phase279 cell | 열지 않음 |
| prediction·performance 계산 | 수행하지 않음 |
| model training | 승인하지 않음 |

Phase288의 `baseline_only_with_uncertainty_metadata`, `independent_actual_rows=0`,
`accuracy_metric_rows=0`, `Phase279_modified=false`, `final_cube_modified=false`는
그대로 유지한다. Phase289의 공식 upper actual 후보는 Phase288의 fine actual 부재를
소급 변경하지 않는다.

## 2. 정확히 하나의 결정

**`COLLECT_ONE_ADDITIONAL_EVIDENCE_BATCH`**

현재 hard-gate eligible route는 **0개**다. 따라서 축별 수치실험, outer actual
unseal, 후보 점수화, preregistration hash 생성 및 joint 실행을 승인하지 않는다.

이 상태는 `BLOCKED_BY_MISSING_UPPER_ACTUAL`도, 전체 연구질문에 대한
`BLOCKED_BY_NON_ISOMORPHIC_TASK`도 아직 아니다. 이유는 S-MMS
`101/DT_1FS1001_S`가 자기 estimand의 공식 upper actual을 제공할 가능성이 있고
target value가 아직 열리지 않았지만, Phase289 원문 bytes·SHA·prior-exposure
collision·same-universe parent·suppression·code/vintage가 확인되지 않은 하나의
조건부 source로 남아 있기 때문이다. 이 불확실성은 한 번의 제한된
metadata/provenance batch로 판정 가능하다.

```text
current_decision=COLLECT_ONE_ADDITIONAL_EVIDENCE_BATCH
hard_gate_eligible_routes=0
scored_routes=0
selected_spatial_route=NONE
selected_temporal_route=NONE
selected_industry_route=NONE
selected_joint_route=NONE
outer_actual_values_opened=false
performance_metrics_computed=false
training_authorized=false
final_cube_modified=false
```

## 3. Council 충돌 해소

| 쟁점 | Sol 고정 결정 |
|---|---|
| 채택 primary | Goal 원문의 `pooled_child_value_wmape_pct`를 primary로 유지한다. macro metric은 대체 primary가 아니다. |
| 절대 5% | pooled WMAPE와 macro parent-block WMAPE가 각각 `<=5.00%`여야 하는 절대 co-gate다. 상대개선·하방·control gate를 대체하지 않는다. |
| 독립 support | 0–2 cluster는 수치 금지, 3–4는 `5pct_point_estimate_limited_support`, 5개 이상만 모든 확률·안전 gate 통과 시 `upper_analog_5pct_supported` 후보가 된다. child 행·composition 수·bootstrap 반복 수는 독립 cluster 수가 아니다. |
| strict 대 latest-revised | strict clean confirmatory와 prior-exposed latest-revised retrospective를 별도 track으로 둔다. 후자는 구조 재분석일 수 있으나 confirmatory PASS·historical as-of 성능·지원된 5% 주장으로 승격하지 않는다. |
| S-MMS | target value unopened은 확인됐지만 Phase289 raw/hash가 미확보다. 따라서 `CONDITIONAL`, 미선택, 미점수다. |
| 다른 panel | 시간 workbook, 기존 MMS/GRVA/포항 panel과 그 joint view는 모두 prior-exposed, latest-revised, parent/vintage 결함 또는 source 부재다. clean confirmatory evidence로 세지 않는다. |
| reconciliation | parent 합·annual 합 일치는 accounting gate다. `L_B_pre`, `L_B_post`, `L_C_pre`, `L_C_post`를 분리하고 pre에서 baseline을 이기지 못한 post-only gain은 기각한다. |
| L memo | 기계적 재현성 witness로는 사용하되 Round 0 blind contamination 때문에 독립 council 표 수에는 넣지 않는다. |

## 4. Route screen과 선택

`eligible`은 official child actual만 존재한다는 뜻이 아니라 actual directness,
construct/operator isomorphism, raw lineage, vintage, mapping, same-universe parent,
suppression, independent support, feature cutoff, prior exposure 및 prereg 가능성이 모두
닫혔다는 뜻이다.

| 축 | 최강 route screen | 현재 핵심 상태 | hard-gate eligible | 이번 선택 |
|---|---|---|---|---|
| 공간 | `S_MMS_SURVEY_VA_KSIC10` | official own-estimand 후보·directional match이나 raw/SHA 미확보, first-release 미입증, prior overlap·parent·suppression·지역코드·feature cutoff 미확정 | 아니오 | **없음**; evidence batch의 유일한 심사 대상일 뿐 실험 route가 아님 |
| 공간 대안 | `S_MMS_SHIPMENT_KSIC10`, `S_GRDP_NOMINAL_GVA` | shipment는 sales가 아니며 이번 batch fallback에서 제외; GRDP는 prior-exposed current-revised compiled estimate | 아니오 | 없음 |
| 시간 | `T_GRDP_STRICT_ASOF` | 같은 변수의 historical first-release level과 fold-era feature bytes 없음 | 아니오 | **없음** |
| 시간 retrospective | `T_GRDP_LATEST_REVISED` | official criterion이나 workbook 전체가 prior-exposed single latest vintage | 아니오 | 없음; confirmatory 점수화 금지 |
| 산업 | `I_MMS_SURVEY_VA` | official own-estimand이나 기존 기간 전부 prior-exposed, same-universe official parent 부재, suppression·KSIC·feature vintage 미완료 | 아니오 | **없음** |
| 산업 대안 | `I_GRDP_NOMINAL_BROAD` | broad activity, compiled-source circularity, prior exposure 및 fine industry gap | 아니오 | 없음 |
| joint | `J_SI_MMS_SURVEY_VA` | 독립 joint cube 미봉인, 축별 PASS 0, parent/suppression/mapping 미완료 | 아니오 | **없음** |
| joint 대안 | `J_IT_QUARTERLY_GRDP`, `J_ST_NO_ACTUAL`, `J_3D_NO_ACTUAL` | J-IT는 prior-exposed·broad/chain-linked 비동형, J-ST·J-3D는 source 없음 | 아니오 | 없음 |

축별 최대 한 route 및 joint 최대 한 route 규칙은 `NONE`으로 지켰다. S-MMS를
evidence 대상으로 지정한 것은 route 선택이나 outer unseal 승인이 아니다.

## 5. 점수화 표

점수는 hard gate를 모두 통과한 route에만 부여한다. 현재 그런 route가 없으므로
가중 합계나 순위를 만들지 않았다. `NS`는 `NOT_SCORED_HARD_GATE_INELIGIBLE`이며
0점이 아니다.

| route | actual 직접성 | 동형성 | vintage | mapping | 독립 fold | baseline | leakage | downside | 재현성 | fine transfer | 합계 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `S_MMS_SURVEY_VA_KSIC10` | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS |
| `T_GRDP_STRICT_ASOF` | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS |
| `I_MMS_SURVEY_VA` | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS |
| `J_SI_MMS_SURVEY_VA` | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS |

prior-exposed retrospective route를 점수화해 S-MMS 조건부 route와 경쟁시키지 않는다.
성능 숫자, 과거 prediction detail 또는 protected baseline과의 수치 근접도도 route
선택에 사용하지 않았다.

## 6. Hard-gate 판정

| gate | S-MMS 공간 candidate | 시간 strict | 산업 strict | joint | Sol 판정 |
|---|---|---|---|---|---|
| official child actual for own estimand | 조건부 PASS | PASS | PASS | 미확정/부재 | 자기 estimand 밖 전이 금지 |
| Phase289 raw bytes·SHA·HTTP receipt | **FAIL_NOT_ACQUIRED** | PASS for latest file only | PARTIAL | FAIL | S-MMS evidence batch 필요 |
| clean prior-exposure status | **UNKNOWN/CONDITIONAL** | FAIL, whole workbook exposed | FAIL, panel exposed | FAIL/UNKNOWN | exposed route confirmatory 금지 |
| strict historical vintage·release chain | **UNPROVEN** | FAIL | FAIL | FAIL | latest-revised 결과는 retrospective 한정 |
| same-universe official parent | **UNKNOWN** | parent provenance 미동결 | **FAIL locally** | FAIL/UNKNOWN | child 합을 독립 parent로 세지 않음 |
| complete child universe·suppression rule | **UNKNOWN** | activity allowlist만 조건부 | FAIL/조건부 | FAIL | `X`·missing의 0대체·잔차복원 금지 |
| geography/KSIC/boundary mapping | **UNKNOWN** | broad activity만 조건부 | 2024 KSIC·crosswalk 미완료 | FAIL | lossless mapping 아니면 차단 |
| feature isomorphism·cutoff availability | **UNKNOWN** | FAIL strict feature vintage | FAIL/co-release 위험 | FAIL | current snapshot·co-release 사용 금지 |
| minimum independent clean outer support | **0 confirmed** | 0 clean | 0 clean | 0 | 최소 3 전에는 수치 금지; 5 미만은 지원된 5% 금지 |
| strong baseline lock | 미동결 | proportional Denton만 규칙상 고정 가능 | 직전연도 share 미동결 | 해당 없음 | prereg 전 실행 금지 |
| candidate identity·budget·negative control | 미동결 | 미동결 | 미동결 | 미동결 | outer별 fit `<=16`, joint 신규 fit 0을 이후 lock |
| access control·prereg hash | **미생성** | 미생성 | 미생성 | 미생성 | outer reader 호출 금지 |
| Checkpoint 0 accounting/protection | entry witness 존재 | 동일 | 동일 | 동일 | 기존 cube accounting만 PASS; Phase289 accuracy로 전이 금지 |
| 전체 | **NOT ELIGIBLE** | **NOT ELIGIBLE** | **NOT ELIGIBLE** | **NOT ELIGIBLE** | `PROCEED_AXIS_EXPERIMENTS` 기각 |

## 7. 결정 이유

1. Upper actual의 물리적 존재만으로 실험 준비가 되지 않는다. S-MMS는 현재 유일한
   unopened source 후보지만 실제 provider bytes, exact hash, release/revision,
   predecessor/successor overlap과 source-level access history가 없다.
2. 기존 시간·산업·GRVA panel은 official actual이어도 이전 단계가 값·후보·metric 또는
   selection을 이미 열었다. 새로운 fold 이름, region slice 또는 latest revision은
   confirmatory blindness를 복구하지 않는다.
3. latest-revised retrospective와 strict historical as-of를 섞으면 current revision과
   co-released feature가 과거 cutoff로 역류한다. 해당 track은 별도 제한 연구일 수는
   있어도 이번 clean route 경쟁에 참여하지 않는다.
4. S-MMS survey VA는 national-accounts GVA가 아니고 10인 이상 제조업 establishment
   universe다. 통과하더라도 manufacturing survey-VA 공간 연산자 이상으로 확장할 수
   없다. Shipment는 sales와 동일하지 않아 실패 시 fallback으로 허용하지 않는다.
5. joint route는 축별 PASS도, 독립 joint actual seal도 없다. pairwise view와 같은
   physical source를 더해 증거 수를 늘리지 않는다.

## 8. 단 하나의 bounded evidence batch

### 8.1 Batch ID·scope

`E1_S_MMS_SURVEY_VA_METADATA_PROVENANCE_SEAL`

- source는 KOSIS `101/DT_1FS1001_S` 하나다.
- reference archive는 registry에 이미 식별된 2020·2021·2022 파일로 닫는다.
- 미래 primary construct는 `survey value added` 하나로 선고정하되 값은 열지 않는다.
- 같은 provider file에 shipment가 포함돼도 shipment value·metric을 열거나 대안
  route로 선택하지 않는다.
- S-GRDP, temporal latest-revised, 기존 industry replay, 다른 연도, 다른 table,
  pairwise/joint source는 이 batch 밖이다.
- 모델, prediction, actual-derived share, row error, metric, suppression-value 복원,
  candidate search는 모두 0건이어야 한다.

### 8.2 Exact owners

| owner | 책임 |
|---|---|
| `F data_provenance_vintage_guard` | 독립 custodian. provider 원문을 value parser 없이 byte-stream으로 수집하고 HTTP·release·revision sidecar, SHA와 append-only access log를 생성 |
| `C spatial_actual_scout` | 공식 table/codebook에서 통계단위·10인 기준·사업체 소재지 귀속·parent/child geography·KSIC10·item/unit·suppression rule을 metadata로 확인 |
| `A goal_lineage_guard` | `DT_1FS1001_S`와 predecessor/successor/local derivative의 source×period×region×industry overlap 및 prior value/candidate/metric/selection exposure 감사 |
| `I preregistration_leakage_auditor` | value-path denylist, 허용 metadata field, access-log completeness, clean/unknown 판정과 one-shot eligibility 서명 |
| `L reproducibility_accounting_git_guard` | raw/sidecar/ledger hash와 보호 26·staged 11·P0/P1을 독립 재계산. 기술 witness로만 사용하고 독립 council vote로 세지 않음 |

Implementation owner J는 이 batch에 참여하지 않고 outer value path read 권한을 갖지
않는다.

### 8.3 Exact artifacts

1. `data/raw/phase289_upper_actual/S_KOSIS_MMS_KSIC10_2020_2022/provider_original/`
   — `Content-Disposition`의 provider 원파일명을 그대로 보존한 세 archive bytes.
2. `data/processed/phase289_s_mms_provenance_receipt.json`
   — 요청·응답·file·release/revision·SHA 및 raw inventory.
3. `data/processed/phase289_s_mms_schema_key_manifest.csv`
   — value 없는 table/item/region/industry/time/parent-child schema와 공식 codebook mapping.
4. `data/processed/phase289_s_mms_access_log.jsonl`
   — 성공·실패를 모두 포함한 append-only `list/open/read/hash/schema/key/value` 접근 로그.
5. `data/processed/phase289_upper_actual_registry.csv`
   — `S_KOSIS_MMS_KSIC10_2020_2022` 한 행만 delta 갱신.
6. `data/processed/phase289_prior_exposure_ledger.csv`
   — `R12` 한 행만 delta 갱신.
7. `reports/pohang_phase289_s_mms_evidence_delta.md`
   — 이전 상태와 batch 결과의 metadata-only delta, pass/fail와 다음 Sol 입력.

다른 파일을 갱신하거나 actual-bearing normalized CSV를 생성하지 않는다.

### 8.4 Exact queries와 반환 field

| query | 제한 | 반환·보존 field |
|---|---|---|
| KOSIS bulk archive listing: `org_id=101`, `tbl_id=DT_1FS1001_S`, registry의 세 reference file link | listing과 linked raw byte GET만; 통계값 API query 금지 | request URL, final URL, status, retrieved_at UTC, content type/length, ETag, Last-Modified, Content-Disposition, provider filename, provider generation/post date, redirect chain, TLS/HTTP error, byte size, SHA-256 |
| KOSIS official table/codebook metadata: `orgId=101`, `tblId=DT_1FS1001_S` | value field 요청·출력 금지 | table ID/name, survey name, statistical unit, population threshold, geography attribution, parent/child level and code fields, item code/name/unit/definition, time code, KSIC revision, release date, revision date, confidentiality symbol and rule, other/unclassified semantics, explicit same-universe parent-row availability |
| KOSTAT/KSSC KSIC10 codebook 및 MOIS/KOSTAT boundary history | registry 기간의 code validity만 | region code/type, parent code, valid-from/to, autonomous-gu/general-gu type, duplicate/missing status, KSIC code/level/parent, lossless mapping status |
| local lineage scan: exact tokens `DT_1FS1001_S`, `S_KOSIS_MMS_KSIC10_2020_2022`, provider filename/URL/hash 및 successor `DT_1FS1101` | reports, scripts, manifests, logs의 metadata·access receipt만; prior prediction detail/value file parse 금지 | prior phase, artifact path/SHA, access mode, actor/time if known, source/block overlap, value_opened, candidate_exposed, metric_exposed, selection_exposed, `YES/NO/UNKNOWN` eligibility reason |
| feature release metadata for the fixed Phase278-compatible family `establishment_count`, `employee_count` | target-year co-released value 사용 금지; lagged/external official byte의 release metadata만 | source/table ID, reference period, first release, revision, available_from, historical byte/SHA, statistical unit, geography basis, coverage threshold, fine-available flag, fold-cutoff eligibility |

`schema_key_manifest.csv`에는 target value, target share, rank, residual, suppression-derived
mass, prediction 또는 metric 열을 넣지 않는다. Exact cell-level suppression mask가
outcome-side 정보를 드러내는 경우 custodian 밖으로 내보내지 않고, official rule과
사전 fail-closed block policy만 반환한다.

### 8.5 PASS 기준

아래를 **모두** 만족해야 batch가 `PASS_FOR_SOL_RECONSIDERATION`이다.

1. 세 provider archive byte와 per-file SHA, HTTP receipt 및 closed raw inventory가
   존재하고 독립 재해시와 일치한다.
2. outer target value read 성공이 0이고, access log가 완전하며, exact source/block의
   이전 value·candidate·metric·selection exposure collision이 0이다. `UNKNOWN`은
   PASS가 아니다.
3. official codebook이 survey-VA item, 10인 이상 establishment universe,
   province parent와 sigungu child, 사업체 소재지 geography 및 KSIC10을 명시한다.
4. 같은 source·unit·coverage·period의 explicit official parent와 complete child code
   universe가 존재한다. child actual 합을 parent 대용으로 쓰지 않는다.
5. official suppression/other/unclassified 규칙과 whole-block fail-closed policy가
   확정되고 0대체·parent residual 복원·사후 complete-case 재정의가 불가능하다.
6. reference-year boundary와 KOSIS↔official region code mapping이 complete·unique하고
   자치구·일반구 혼동과 임의 KSIC weight가 없다.
7. first-release/revision/vintage 상태가 공식 evidence로 분류되고, strict track의 각
   fixed feature가 fold cutoff 전에 이용 가능했던 exact historical byte로 연결된다.
8. clean outer support가 최소 3개의 독립 `province×year` cluster로 사전 식별된다.
   3–4개이면 이후에도 point-estimate limited, 5개 이상이어야 지원된 5% 문구의
   필요조건을 충족한다.
9. raw→metadata lineage, registry R12/S-MMS delta, access log와 verifier가 서로
   일치하고 보호 26, staged 11, final cube P0와 Phase279 P1이 불변이다.

PASS는 actual 성능 PASS가 아니다. PASS 뒤에도 허용되는 다음 상태는
`READY_FOR_ONE_ROUTE_PREREGISTRATION_REVIEW`뿐이며 outer value unseal과 model run은
별도 hash-lock 전까지 금지한다.

### 8.6 FAIL 기준과 stop/no-pivot

다음 중 하나면 batch는 즉시 FAIL이다.

- provider original·HTTP receipt·SHA 중 하나라도 미확보 또는 불일치;
- prior exposure가 발견되거나 `UNKNOWN`으로 남음;
- first-release/revision, same-universe parent, local-unit geography, suppression,
  boundary/KSIC 또는 feature cutoff 중 하나라도 미해결;
- clean independent cluster가 3개 미만;
- prereg 이전 target value read, normalized target table, target-derived universe 또는
  actual-derived metadata가 생성됨;
- protected/Git receipt drift.

**Stop rule:** 이 batch는 한 번만 실행한다. 실패하거나 결론이 바뀌지 않으면 검색을
종료한다. S-MMS shipment, S-GRDP, 다른 연도·table, latest-revised 시간, 기존 산업
panel 또는 joint view로 pivot하지 않는다. 새 source 검색, model tuning, actual 값
개봉, metric 계산, feature/window 교체도 하지 않는다. 실패 사유에 따라 다음 Sol이
`BLOCKED_BY_MISSING_UPPER_ACTUAL` 또는 `BLOCKED_BY_NON_ISOMORPHIC_TASK` 중 하나를
선택하되, 이번 문서가 자동으로 대체 판정을 만들지는 않는다.

## 9. Exact next action

F가 `E1_S_MMS_SURVEY_VA_METADATA_PROVENANCE_SEAL`을 독립 custodian으로 한 번
실행하고, C·A·I가 각각 source/schema, exposure, blindness를 서명한 뒤 L이 byte/hash와
보호 receipt를 재검산한다. Sol은 `reports/pohang_phase289_s_mms_evidence_delta.md`의
delta만 다시 읽는다.

그 전에는 다음을 실행하지 않는다.

- Phase289 preregistration hash 생성;
- candidate·baseline fit;
- outer actual value unseal;
- prediction·WMAPE·5%·bootstrap 계산;
- temporal/industry/joint retrospective replay;
- shadow cube 또는 final cube write.

## 10. Claim ceiling

### 현재

허용되는 최대 주장은 다음뿐이다.

> 공식 upper-actual 후보의 metadata registry와 prior-exposure audit를 완료했으며,
> S-MMS 한 source의 strict eligibility를 판정하기 위한 bounded provenance batch가
> 남아 있다. 현재 검증된 축별 성능 후보는 없다.

현재 upper WMAPE point estimate, 5% 달성, baseline 개선, transfer grade A/B,
joint PASS 및 fine shadow 주장은 모두 금지한다.

### Evidence batch가 PASS하더라도

최대 상태는 `READY_FOR_ONE_ROUTE_PREREGISTRATION_REVIEW`다. 이후 사전등록된
실험까지 모든 gate를 통과할 경우에도 claim ceiling은 다음과 같다.

> `upper-resolution manufacturing survey-value-added spatial transfer candidate`

이는 10인 이상 제조업 사업체 소재지의 survey-VA 공간배분에 한정된다. 다음은
계속 금지한다.

- 읍면동×KSIC 소분류×월 GVA/매출 정확도 또는 평균 5%;
- survey VA를 national-accounts GVA로, shipment를 sales로 전환;
- 광역시 자치구 결과를 포항 일반구 actual 검증으로 표현;
- 공간 한 축 PASS를 산업·시간·joint 또는 fine cube PASS로 확대;
- prior-exposed retrospective 결과를 confirmatory evidence로 승격;
- Phase279 또는 기존 final cube 교체.

## 11. Protected·Git constraints

| 보호 단위 | 동결 receipt |
|---|---|
| Phase287/288 보호 26-path canonical map | `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7` |
| final multiresolution cube P0 | `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63` |
| Phase279 directory P1 | `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3` |
| 기존 nationwide staged 11 restricted patch | `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4` |

- 기존 dirty/staged/untracked 변경은 사용자 소유다. reset·checkout·clean·덮어쓰기를
  하지 않는다.
- Phase279, Phase45 final cube, Phase44~288 report/code/raw는 read-only다.
- `git add .`, `git add -A`, broad force-add와 pathspec 없는 commit을 금지한다.
- 향후 batch는 위 §8.3 exact path만 다루고 ignored data는 exact path만
  `git add -f --`할 수 있다. 이 결정 자체는 stage·commit을 승인하지 않는다.
- 보호 26과 staged 11은 entry/pre-run/post-run/pre-commit/post-commit마다 path·blob·
  restricted patch로 재검산한다. 전체 index count가 11이어야 한다고 가정하지 않는다.
- Phase283의 existing-cube accounting PASS는 성능 증거가 아니다. 기존 cube에는
  권위 상한을 유지하고 새 단위 tolerance는 preregistration에서 별도 정의한다.
- manual report hash보다 최신 manifest와 현재 bytes의 기계 재산출을 우선한다.

## 12. Round 2 종료 상태

```text
round=2
decision=COLLECT_ONE_ADDITIONAL_EVIDENCE_BATCH
evidence_batch=E1_S_MMS_SURVEY_VA_METADATA_PROVENANCE_SEAL
selected_axis_routes=NONE
selected_joint_route=NONE
hard_gate_eligible_routes=0
route_scores_created=0
upper_accuracy_metrics_created=0
fine_accuracy_metrics_created=0
final_cube_modified=false
next_review_input=DELTA_ONLY
no_pivot=true
```
## 13. Round 2 Delta Final Decision — E1 종료 후 (append-only)

### 13.1 Delta-only adjudication boundary

- 이 절은 `reports/pohang_phase289_s_mms_evidence_delta.md`의 고정 SHA-256 `39c65e22b8995661d6540ed342ecdecf5f6943998130e6e4fafd2f09d9cc6ddf`와 본 의사결정서만 사용한 Round 2 최종 판정이다.
- §§1–12의 최초 결정 이력은 보존한다. 이 절은 그 이력을 덮어쓰지 않으며, E1 종료 이후의 현재 상태만 최종화한다.
- outer actual 값, target-cell 값, prior prediction detail, 성능 값은 열거나 계산하지 않았다.

### 13.2 Exact final decision

**`BLOCKED_BY_MISSING_UPPER_ACTUAL`**

공식 공급자 아카이브의 존재와 raw/hash 무결성은 확인되었지만, 그것은 clean confirmatory upper actual의 적격성을 뜻하지 않는다. E1에서 정확한 과거 접근 이력은 `UNKNOWN`, 2020–2022 successor panel의 value/candidate/metric/selection 노출은 `YES`, clean independent cluster 수는 `0`으로 확정되었다. 따라서 현재 Phase289가 사용할 수 있는 **prior-unexposed, vintage-locked, schema-resolved upper actual이 없다**.

동형성은 반대로 확정된 것이 아니다. parent/child universe, suppression, boundary, first-release vintage, feature cutoff가 미해결이므로 비동형임이 입증된 상태가 아니라 동형성 심사를 통과할 입력 자체가 없는 상태다. 그러므로 최종 차단 원인은 non-isomorphism이 아니라 missing eligible upper actual이다.

### 13.3 E1 hard-gate result

| E1 criterion | Final | Round 2 basis |
|---:|---|---|
| 1 | PASS | 세 공급자 archive, HTTP metadata, hash, closed inventory가 봉인됨 |
| 2 | FAIL | current-batch value read는 0이나 exact historical access는 `UNKNOWN`; successor 2020–2022 value/candidate/metric/selection은 `YES` |
| 3 | FAIL | construct/threshold/KSIC10은 부분 식별이나 exact item/unit/geography codebook 불완전 |
| 4 | FAIL | same-universe parent 및 complete child universe 부재 |
| 5 | FAIL | exact suppression symbol/threshold/other/whole-block 규칙 미확정 |
| 6 | FAIL | boundary/region mapping 불완전 |
| 7 | FAIL | first release 미입증, revision 상태 미확정, historical feature-cutoff bytes 부재 |
| 8 | FAIL | clean independent clusters = 0 |
| 9 | PASS | lineage/registry/ledger/access/protection receipt 일치 |

Criterion 2–8 중 하나라도 FAIL이면 hard gate는 닫힌다. 현재는 일곱 기준이 동시에 FAIL이며, 3–4개 cluster의 제한적 point support에도 못 미치고, 지지 가능한 5% claim에 필요한 5개 이상 independent clean clusters와도 거리가 있다. 따라서 pooled WMAPE primary 및 `macro + pooled <= 5%` 절대 co-gate는 계산 대상으로 진입하지 않는다.

### 13.4 Route and experiment lock

| Axis/view | Selected route | Hard-gate eligible | Score | Disposition |
|---|---|---:|---|---|
| spatial | `NONE` | No | Not scored | blocked; header-only |
| temporal | `NONE` | No | Not scored | blocked; header-only |
| industry | `NONE` | No | Not scored | blocked; header-only |
| joint | `NONE` | No | Not scored | blocked; header-only |

```text
hard_gate_eligible_routes=0
selected_spatial_route=NONE
selected_temporal_route=NONE
selected_industry_route=NONE
selected_joint_route=NONE
preregistration_created=false
preregistration_authorized=false
model_training_authorized=false
performance_metric_creation_authorized=false
```

후보 route가 0이므로 actual directness, isomorphism, vintage, mapping, independent folds, baseline, leakage, downside, reproducibility, fine transfer의 route score는 생성하지 않는다. preregistration, model fit, prediction, WMAPE/MAE 계산, bootstrap, baseline comparison, shadow write, final cube write도 모두 금지한다.

### 13.5 Final bounded-state mapping

```text
round2_final_decision=BLOCKED_BY_MISSING_UPPER_ACTUAL
phase289_bounded_end_state=blocked_by_missing_upper_actual
evidence_batch_status=E1_FAIL_STOP_NO_PIVOT
clean_independent_clusters=0
hard_gate_eligible_routes=0
baseline_disposition=RETAIN_PHASE278_PHASE44_45_DENTON_BASELINES
fine_actual_available=false
shadow_only=true
final_cube_modified=false
```

raw/hash acquisition PASS는 source integrity만 지지한다. 이는 actual eligibility, task isomorphism, leakage cleanliness, independent-fold sufficiency 또는 성능 eligibility로 승격되지 않는다.

### 13.6 Exact next deliverable action

다음 작업은 **fail-closed header-only implementation/audit artifacts** 작성으로 한정한다. 성능 experiment는 실행하지 않는다.

1. 구현 담당자는 spatial, temporal, industry, joint prediction/policy/transfer/negative-control 출력에 계약된 header만 두고 data row를 0으로 유지한다. 어떤 target, prediction, metric, candidate ranking도 쓰지 않는다.
2. `data/processed/phase289_execution_manifest.json`에는 위 bounded-state mapping, 입력 artifact hash, header-only row-count assertion, baseline-retained assertion, shadow/final-cube 불변 assertion만 기록한다.
3. verifier 및 audit 담당자는 header/schema, zero-row, forbidden-field absence, protection path, Git path-scope를 검사하고 재현성 감사·red-team·final handoff에 blocked 상태만 기록한다.
4. preregistration 문서/manifest, model configuration, metric configuration은 만들지 않는다. 실패한 evidence gate를 분석 계약으로 변환하지 않는다.

이 action의 완료 조건은 모든 axis/joint artifact가 `NONE`/0-row이고 verifier가 fail-closed 상태 및 보호 불변식을 확인하는 것이다. 어떠한 성능 결과도 완료 조건이 아니다.

### 13.7 Claim ceiling

허용되는 최대 주장은 다음뿐이다.

> E1은 세 공식 공급자 archive의 bytes/hash와 current-batch value-read 0을 확인했으나, exact historical access 및 schema/vintage/feature-cutoff 조건을 해소하지 못했고 clean cluster가 0이어서 Phase289의 clean confirmatory upper-actual route는 없다.

금지되는 주장은 upper/fine WMAPE·MAE, `<=5%` 달성, baseline 개선, axis/joint PASS, transferable candidate, Grade A/B, uncertainty calibration, production readiness, shadow 개선 또는 final-cube 변경이다. S-MMS는 더 이상 conditional candidate가 아니며 E1 실패로 본 Phase289 route set에서 닫힌다.

### 13.8 Stop/no-pivot closure

E1 evidence loop는 종료되었다. 이 Phase289 안에서는 다른 S-MMS shipment/year/table, S-GRDP, latest-revised temporal panel, industry replay, joint view, 새 source 탐색, archive decompress, value open, feature/candidate 변경으로 pivot하지 않는다. 추가 metadata/provenance batch도 수집하지 않는다.

재개는 현재 Phase289의 후속 pivot이 아니라, genuinely new prior-unexposed direct upper actual과 완전한 provenance/schema/vintage/feature-cutoff 증거를 범위에 명시한 새 Goal에서만 가능하다. 그 전까지 route selection, preregistration, model, metric, performance experiment는 닫힌다.

### 13.9 Protection and Git constraints

- Phase278/Phase44/45 Denton baseline을 유지하며 source actual, calibration factor, shadow prediction, `data/final`/`data/processed` output을 덮어쓰지 않는다.
- protected actual, target-cell value, prior prediction detail을 열거나 파생하지 않는다.
- 허용 변경 경로는 Phase289 계약상 header-only blocked artifacts, execution manifest, verifier/audit/final-handoff 문서로 한정한다.
- unrelated file, historical report, registry/ledger, outer split/fold assignment, baseline artifact는 수정하지 않는다.
- Git 상태는 path-scoped diff와 `git diff --check`로 검증하고, unrelated pre-existing change는 stage/commit하지 않는다.
