# Phase291 Round 1 — feature cutoff on official panel scout

## 검토 대상과 독립성

고정 pair의 `feature_cutoff_auditor → official_panel_scout` 방향을 검토했다. 읽은 Phase291 문서는
`reports/phase291_agent_memos/feature_cutoff_auditor.md`와
`reports/phase291_agent_memos/official_panel_scout.md` 두 개뿐이며 다른 memo, cross-review,
registry 또는 status는 열지 않았다. Target value, model, prediction, metric은 열거나 계산하지 않았다.

검토 대상은 spatial `S-GB37`, `S-JN36`, `S-CB33`과 industry fallback `I-JN36`의 feature
release/vintage, target-family contamination, exact geography-year support, S0A/S0B viability다.
판정 enum은 `SUPPORTED`, `CONDITIONAL`, `UNSUPPORTED`, `VETO`로 제한한다.

## 동의

1. 세 spatial panel 모두 current-price parent/child **schema discovery** 후보라는 결론은
   `SUPPORTED`다. Scout는 potential block과 eligible block을 구분했고 numeric GO를 내리지 않았다.
2. `renewalDate`와 reference period를 first-release/available-from으로 해석하지 않고 세 panel을
   `LATEST_CURRENT_SNAPSHOT_RETROSPECTIVE`로 둔 것은 `SUPPORTED`다.
3. S-GB37을 포항 직접 포함성 때문에 첫 schema-resolution 대상으로 두는 것은 Goal의 spatial-first
   relevance 관점에서 `SUPPORTED`다. 다만 feature feasibility 우위까지 뜻하지 않는다.
4. S-JN36/S-CB33의 긴 span이 boundary-consistent feature panel을 자동 보장하지 않는다는 경고는
   `SUPPORTED`다.
5. Spatial 세 후보가 실패했을 때 I-JN36 하나만 industry fallback으로 두고 MMS를 추가하지 않는
   것은 candidate/source 탐색 budget 관점에서 `SUPPORTED`다.
6. Target-independent feature가 확보되지 않으면 spatial route를 kill한다는 scout 조건은
   `SUPPORTED`다. 다만 아래처럼 feature별 machine gate가 더 필요하다.

## 강한 반박

### Route별 판정

| route | geography-year support | release/vintage | target-family contamination | S0A/S0B 또는 fallback baseline | 종합 판정 |
|---|---|---|---|---|---|
| `S-GB37` | metadata 2020–2023×경북+23시군은 potential support일 뿐이다. 2023 군위 관할변경과 annual reference geography를 exact code/validity로 닫지 않았다. | target와 모든 target-lag는 current/latest snapshot; first-release chain 없음. External population/business/employment도 exact outer별 release ledger 없음. | historical population/business는 별도 family 후보지만 미잠금. `lagged_share_1`과 current parent size는 GB GRDP target family다. | S0A `CONDITIONAL`; S0B도 `CONDITIONAL`, 2021–2023 세 outer가 모두 stable·purged일 때만 최소 3. | `CONDITIONAL` |
| `S-JN36` | 2005–2023 parent+22 child는 name/code dimension support다. Current code list의 과거 유효성과 complete feature siblings는 미확인. | long reference span은 vintage archive가 아니다. 주민등록 historical source는 2008 이후 후보라 2005–2007을 자동 덮지 못한다. | lagged GRVA는 same JN target family/latest revision. 주민등록·전국사업체조사는 external 후보지만 exact hash/cutoff join 없음. | S0A `CONDITIONAL` for common years with locked population/business releases; S0B `CONDITIONAL_LATEST_REVISED_ONLY`. | `CONDITIONAL` |
| `S-CB33` | 2000–2023 support는 청주·청원 통합 전후를 단일 child identity로 만들지 않는다. Stable post-change subset 또는 lossless bridge가 필요하다. | current snapshot뿐이며 historical `available_from` 미확인. 주민등록은 2008 이후여서 초기 span을 지원하지 않는다. | lagged GRVA는 same CB target family. External feature family는 아직 source/version 미잠금. | Full-span S0A/S0B는 `UNSUPPORTED`; 사전 고정 stable later subset은 각각 `CONDITIONAL`. | `CONDITIONAL` stable subset only |
| `I-JN36` | 2005–2023×region×U10/16 activity는 potential key support다. Activity-version과 region-year complete feature support 미확인. | same latest/current JN table; historical release chain 없음. | lagged industry GVA share는 same target family. External region×activity business/employment는 exact release/crosswalk가 없다. | `S0A/S0B` 명칭 적용은 `UNSUPPORTED`; industry는 `I0A employment/business share` 또는 `I0B lagged industry structure`로 별도 lock해야 한다. | `CONDITIONAL` fallback only |

### 핵심 반박

- Scout의 potential block 수는 target schema feasibility만 말한다. **Feature-complete block 수를 전혀
  말하지 않는다.** Target parent/children이 있어도 같은 geography-year-activity sibling 전체에
  population/business/employment feature가 cutoff 전에 없으면 S0A block은 0이다.
- S-GB37의 2020–2023 4개 target year는 S0B outer 4개가 아니다. Strict lag는 최소 2020 predecessor가
  필요하므로 table 내 lag만 쓰면 후보 outer는 2021–2023 최대 3개다. 2023 군위 bridge 또는
  descendant purge 하나가 실패하면 outer<3이 되어 S0B numeric route를 kill해야 한다.
- S-JN36/S-CB33의 긴 time span을 “release-feasible”로 해석하는 것은 `VETO`다. Current/latest snapshot의
  과거 row는 그 당시 공개된 vintage가 아니다. Long span은 오직
  `LATEST_REVISED_STRUCTURAL` common-fold 후보 수를 늘린다.
- `parent_log_size`가 current target GRVA parent에서 오면 target family contamination이다. Ex-post
  allocation의 constraint/context로는 LIMITED지만 predictive S0A feature나 독립 signal로 쓰면
  `VETO`다.
- Lagged target share는 feature 부재의 깨끗한 해결책이 아니다. Same-family/shared-revision feature이며
  outer t를 lag로 쓰는 descendant t+1 train/inner row를 purge해야 한다. 이를 independent feature,
  pseudo-real-time 또는 transfer evidence로 부르면 `VETO`다.
- I-JN36은 spatial S0A/S0B를 재사용할 수 없다. Official scout가 선택한 estimand는 한 region 안
  U10→16 activities이므로 baseline은 industry I0A/I0B로 새 contract를 가져야 한다.

## 필수 수정

Scout 제안이 Sol route lock 입력이 되려면 route registry에 다음을 추가해야 한다.

1. 각 outer별 `target_reference_period`, `target_release_date`, `cutoff_ts`, `cutoff_mode`,
   `target_vintage_class`, `target_source_sha256`.
2. 각 feature snapshot별 `feature_id`, `physical_family_id`, `reference_period`, `release_date`,
   `available_from`, `revision_date`, `vintage_class`, `source_sha256`, `geography_version`,
   `industry_version`.
3. `(route, outer, parent, child, activity, feature)` exact join과 `available_from <= cutoff_ts` boolean.
   Retrieval, mtime, KOSIS renewal은 available-from fallback이 될 수 없다.
4. Feature sibling completeness 100%, unresolved geography row 0, missing/suppressed feature 0인 block만
   S0A eligible로 세는 receipt. Missing feature를 0 또는 parent residual로 채우지 않는다.
5. `PREDICTIVE_STRICT`, `LATEST_REVISED_STRUCTURAL`, `POSTPUBLICATION_ALLOCATION_ONLY` 중 mode 하나를
   route별로 target 전에 고정한다. Outer/candidate마다 mode를 섞지 않는다.
6. S-GB37은 2023 군위의 reference-year parent, exact effective date와 2022→2023 lag mapping을
   명시한다. S-CB33은 청주·청원 통합 전후를 full span으로 합치지 말고 stable subset 또는 공식
   lossless bridge를 고정한다.
7. S0A 변환은 같은 parent-period-vintage의 complete children에서만
   `(x_child+epsilon_train)/sum_siblings(x+epsilon_train)`로 만들고 target GVA child/rank/scaler를
   접근하지 않는다.
8. S0B는 `lagged_share_1`의 exact source row, release/cutoff, latest-revised ceiling과 outer t
   descendant purge DAG를 hash-lock한다.
9. I-JN36은 `I0A`와 `I0B`를 별도 이름으로 등록하고, region×activity employment/business feature의
   construct·release·classification crosswalk가 없으면 I0A를 BLOCKED로 남긴다.

## 반증시험

모두 value-blind key/provenance test이며 target model/metric을 실행하지 않는다.

1. **Release join test:** 각 outer×feature의 `available_from <= cutoff_ts`를 exact timestamp로 검사한다.
   UNKNOWN 또는 renewal/retrieval 대체가 1건이면 그 feature-route를 FAIL한다.
2. **Vintage backdate canary:** current/latest file을 historical outer에서 first-release로 요청하면 hard
   exception과 access log 0 action이어야 한다.
3. **Geography-year identity:** S-GB37 군위, S-CB33 청주·청원, S-JN36 모든 code에 대해 one active
   parent, non-overlapping valid_from/to, unresolved 0을 요구한다.
4. **S0A complete sibling test:** target eligible block과 feature sibling key를 anti-join한다. Missing,
   duplicate, suppression, crosswalk mismatch가 1개라도 있으면 block 전체를 제외한다.
5. **Target-family isolation:** feature builder의 allowlist path에서 current target child GVA가 보이지
   않아야 한다. Parent actual은 ex-post constraint-only 별도 handle로만 접근한다.
6. **Lag purity/t+1 deny:** outer t의 lag feature는 정확히 t-1이고 cutoff 전이어야 한다. Outer t가
   ancestor인 train/inner t+1 이상 row는 0이어야 한다.
7. **Common-fold count:** S0A와 S0B를 각각 baseline+후보 common feasible folds로 계산한다. S-GB37
   S0B가 outer<3, total block<30, any outer<5이면 kill한다.
8. **Homology test:** 사업체·종사자·인구 feature가 selected S route 모든 child와 final EMD에 같은
   parent-relative formula로 생성 가능한지 schema-only 확인한다. 포항 전용 factory/19-license
   proxy가 나타나면 veto한다.
9. **Industry rename test:** I-JN36 registry에 S0A/S0B 또는 MMS T01/T02/T06가 무근거로 남으면
   fail한다. I0A/I0B source contract만 허용한다.

## 판정

- `S-GB37`: **`CONDITIONAL`** — schema-first 순위는 지지하지만 feature 우위는 미입증. S0A release
  ledger와 군위 bridge가 우선이며, S0B는 최대 세 lag outer라 하나의 실패도 허용하지 않는다.
- `S-JN36`: **`CONDITIONAL`** — 긴 structural span은 유리하지만 historical vintage가 아니다.
  2008 이후 exact population 및 business/employment cutoff intersection을 먼저 고정한다.
- `S-CB33`: **`CONDITIONAL_STABLE_SUBSET_ONLY`** — full 2000–2023 S0A/S0B는
  **`UNSUPPORTED`**. 청주·청원과 classification bridge 이후 사전 고정 later subset만 검토한다.
- `I-JN36`: **`CONDITIONAL_FALLBACK_ONLY`** — industry I0A/I0B를 새로 잠가야 하며 spatial
  S0A/S0B 재사용은 **`UNSUPPORTED`**.
- Current snapshot backdate, target-year child GVA feature, same-family lag를 independent signal로
  해석, cutoff 뒤 feature 사용, missing feature의 0/residual 복원은 모두 **`VETO`**다.

따라서 official scout의 route 순서는 지지하지만 현재 어느 route에도 numeric feature GO를 주지
않는다.

## 다음 단계

Sol은 target value를 열기 전에 S-GB37부터 다음 둘 중 하나를 명시적으로 고른다.

1. `S0A_FEATURE_CUTOFF_CLOSURE`: historical population + release-eligible business/employment의 exact
   common-fold contract를 닫는다.
2. `S0B_LATEST_REVISED_BASELINE_ONLY`: S0A가 실패하면 same-family lag·군위 bridge·descendant purge를
   만족하는 2021–2023 세 outer를 baseline parity 전용으로 잠근다.

S0A와 S0B가 모두 hard gate를 실패하면 target 성능을 보지 않고 S-JN36, S-CB33 순으로 같은 검사를
반복한다. 세 spatial route가 모두 실패한 뒤에만 I-JN36을 `I0A`→`I0B` 순서로 한 번 평가한다.
어느 경우에도 current snapshots, 포항 Phase278 special proxy/learned weights, 또는 same-family
lagged target를 독립 confirmation으로 승격하지 않는다.
