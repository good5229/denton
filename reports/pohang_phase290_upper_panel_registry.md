# 포항 Phase290 Sol Lock 1 — Upper panel registry 판정

## 목적과 권위

이 문서는 `data/processed/phase290_upper_panel_registry.csv`,
`phase290_resolution_contract.csv`, `phase290_prior_exposure_ledger.csv`를 Round 0 memo
4개와 Round 1 교차검토 6개에 대조한 Sol Lock 1 판정이다. 이 작업에서는 actual cell,
prediction, metric을 열거나 계산하지 않았다. Phase289의
`blocked_by_missing_upper_actual`, prior exposure, final cube 보호는 변경하지 않는다.

CSV 원본의 행을 소급 수정하지 않고 아래 **effective Sol decision**을 적용한다. CSV와 이
문서가 다르면 numeric 실행 허가에는 더 보수적인 이 문서와 preregistration manifest가
우선한다.

## 공통 판정 규칙

1. Header·metadata·파일 hash만 확인한 상태는 `DISCOVERY_ONLY`다. 이 단계는
   suppression, complete universe, same-universe parent, historical availability를 PASS시킬
   수 없다.
2. `reference_period`, official release, first available, revision, retrieval은 서로 대체할 수
   없다. 파일 mtime·table renewal·retrieval date는 `available_from`의 fallback이 아니다.
3. `LATEST_REVISED`와 `CURRENT_SNAPSHOT_RETROSPECTIVE`는 retrospective structural 또는
   locked diagnostic만 허용한다. forward fold도 이를 historical as-of로 바꾸지 않는다.
4. Explicit parent는 같은 source·item·unit·population·geography·industry·period의 공식
   parent여야 한다. Child actual 합으로 만든 parent는 explicit parent가 아니다.
5. Suppressed/missing/other가 남은 공개 child는 `VISIBLE_SUBCOMPOSITION_ONLY`다. 공개
   support 내부 conditional shape만 평가할 수 있으며 full-universe parent allocation,
   mass 복원, 5% 또는 transfer promotion에 산입하지 않는다.
6. `X`, `...`, `-`, `▽`, blank, UI zero, structural zero, observed zero를 분리한다. Parent
   residual·비례배분·0 대체로 suppression을 복원하지 않는다.
7. Same workbook/table의 province·region·activity slice는 parent block을 늘릴 수 있지만
   `physical_source_family`는 1이다.
8. 한 panel의 실패는 독립 panel을 차단하지 않는다. 다만 그 panel/axis를 요구하는
   dependent joint에는 `BLOCKED_UPSTREAM_<axis>_<reason>`을 강제 전파한다.

## Physical-source family map

| physical family | 포함 panel | family count | Sol 해석 |
|---|---|---:|---|
| `PF_KOSIS_SIGUNGU_GRVA` | `S_GRVA_REAL_2019_2023` | 1 | 모든 지역·활동 view가 하나의 compiled/revision family |
| `PF_POHANG_BUSINESS_SURVEY` | `S_EMD_BUSINESS_2023`, `S_GU_SALES_2024` | 1 | 연도별 ZIP은 서로 다른 construct diagnostic이나 독립 GVA family가 아님 |
| `PF_KOSIS_MMS_SUCCESSOR` | `S_MMS_SUCCESSOR_2020_2024`, `I_MMS_POHANG_2020_2024`, `I_MMS_NATIONAL_2020_2024` | 1 | 동일 `DT_1FS1101` 조사·revision·suppression lineage |
| `PF_MODS_QUARTERLY_GRDP` | `T_SIDO_GRDP_2015_2025`, 그 J-IT view | 1 | 17개 시도·14개 활동도 하나의 latest workbook family |
| `PF_MODS_FIRST_RELEASE_PDF` | `T_SIDO_GRDP_FIRST_RELEASE_2025_2026` | 1 | first-release 문서이나 matching level parent/child와 outer 수 부족 |
| `PF_KOSIS_MMS_EXACT_ARCHIVE` | `S_MMS_EXACT_2020_2022` | 1 | historical-period provider files; first-release vintage는 미입증 |
| `PF_PHASE20_PROJECT_PROXY` | `T_PHASE20_PROXY` | 0 eligible | actual criterion 금지 |

## Panel별 effective Sol decision

| panel | current registry 요약 | effective decision | numeric 전 필수 gate | claim ceiling |
|---|---|---|---|---|
| `S_GRVA_REAL_2019_2023` | current revised real GRVA; visible child sum | `CONDITIONAL_SCHEMA_CONSTRUCT_GATE` | reporting/attribution basis; official parent 또는 fixed visible support; table별 suppression; chain-volume aggregation; stable geography; feature provenance; crossed fold expansion | same-construct complete block이면 within-family retrospective spatial; 그 외 visible-shape diagnostic |
| `S_EMD_BUSINESS_2023` | one-year establishments/employees | `DIAGNOSTIC_ONLY` | raw symbol map; 29-EMD universe; boundary/KSIC; explicit parent same universe | own-variable allocation diagnostic; GVA transfer 금지 |
| `S_GU_SALES_2024` | one-year two-gu sales | `DESCRIPTIVE_LOCKED_DIAGNOSTIC` | two-child closure; suppression; KSIC; current-release label | two-part sales sensitivity only; selection/confirmation 금지 |
| `S_MMS_SUCCESSOR_2020_2024` | current revised survey VA | `CONDITIONAL_SCHEMA_GATE` | explicit spatial parent; official child list; suppression; geography; 2024 KSIC; source-only fold map | survey-VA visible/full mode별 retrospective only |
| `I_MMS_POHANG_2020_2024` | legacy16 exposed | `CONDITIONAL_SCHEMA_GATE_LEGACY16_DESCRIPTIVE_ONLY` | explicit `C/T06` same-universe parent; official L2 list; raw suppression symbols; official 2024 bridge; post-publication feature label; lag purge/common-fold feasibility | survey-VA industry allocation development only |
| `I_MMS_NATIONAL_2020_2024` | same MMS source, more regions | `CONDITIONAL_SCHEMA_AND_ZERO_RETUNE_GATE` | 위 산업 gate + official region keys; source-only fit; target-label access guard | within-source region transfer; independent family count는 1 |
| `T_SIDO_GRDP_2015_2025` | one latest quarterly workbook | `CONDITIONAL_LATEST_VINTAGE_WITHIN_FAMILY` | same-concept annual parent; official time aggregation; external non-target-derived indicator provenance; complete quarters; candidate implementation tests; exact forward folds; alias/control gate | latest-vintage within-family retrospective temporal only |
| `T_SIDO_GRDP_FIRST_RELEASE_2025_2026` | first-release growth/contribution PDFs | `METADATA_ONLY_BLOCKED_LEVEL_AND_FOLDS` | matching level parent/child archive와 최소 forward folds가 새 lock에서 확보되어야 함 | no metric |
| `S_MMS_EXACT_2020_2022` | provider archive; schema unresolved | `BLOCKED_SCHEMA_AND_VINTAGE_CLASS` | exact item/unit/parent/child/symbol/geography + official publication/revision evidence | metadata only |
| `T_PHASE20_PROXY` | model-derived proxy | `EXCLUDED_PROXY` | 해제 불가; actual로 사용 금지 | provenance/alias diagnostic only |

## Registry 과장 정정

### `S_MMS_EXACT_2020_2022`

Current CSV의 `FIRST_RELEASE_ARCHIVE`는 Sol Lock에서 유효 vintage 판정으로 인정하지
않는다. 과거 reference-year를 담은 provider ZIP이 현재 보존된 사실은 해당 연도 당시
배포된 first-release bytes였다는 증명이 아니다. Official publication/revision ledger와
snapshot별 `available_from`이 없으므로 effective vintage는
`UNKNOWN_BLOCKING_FIRST_RELEASE_UNPROVEN`이다.

### `T_SIDO_GRDP_2015_2025`

Current CSV의 `INCLUDE_DEVELOPMENT`는 unconditional numeric 허가가 아니다. 같은 latest
workbook으로 parent/child와 feature를 만들면 target-derived 또는 shared-revision leakage가
생길 수 있다. Target snapshot과 feature snapshot을 분리하고 외부 indicator의 source/hash를
잠그기 전에는 `CONDITIONAL_LATEST_VINTAGE_WITHIN_FAMILY`다.

### visible mass와 coverage

Explicit same-universe parent가 관측된 block에서만 `visible_child_sum / explicit_parent`를
descriptive coverage receipt로 계산할 수 있다. Parent가 suppressed이거나 universe가 다르면
mass coverage percentage는 식별되지 않는다. 이 경우 official-key/status coverage만 보고하고
값을 추정하지 않는다.

## Route 상태기계

| 단계 | 허용 작업 | numeric 허가 |
|---|---|---|
| `DISCOVERY_ONLY` | path/hash/header/codebook/release 문서 inventory | 없음 |
| `STRUCTURAL_CLOSURE` | construct·unit·parent·universe·suppression·boundary·KSIC·aggregation 판정 | 없음 |
| `VINTAGE_VALIDATION_CLOSURE` | target/feature snapshot·release·available-from·cutoff·lineage 판정 | 없음 |
| `FOLD_IDENTITY_CLOSURE` | common outer/inner expansion; purge; candidate implementation/unit test; identity/alias receipt | 없음 |
| `LIMITED_NUMERIC_WITHIN_FAMILY` | 모든 앞 단계 통과 panel의 frozen candidate 실행 | retrospective within-family only |
| `CROSS_PANEL_TRANSFER_ELIGIBLE` | same/C0-C1 construct의 독립 physical family 2개 이상과 zero-retune artifact | transfer gate 평가 가능 |

현재 Sol Lock 1은 첫 단계의 inventory를 동결하고 이후 단계의 verifier 계약을 승인한다.
어떤 panel도 현재 `LIMITED_NUMERIC_WITHIN_FAMILY`에 도달하지 않았다.

## Axis와 joint 전파

- Spatial: `S_GRVA`와 `S_MMS_SUCCESSOR`가 각각 gate를 통과한 범위만 평가한다. EMD/구
  자료는 diagnostic이며 family promotion 분모가 아니다.
- Industry: MMS explicit/full 또는 사전고정 visible subcomposition gate를 통과한 경우만
  평가한다. `legacy16` fold·metric·threshold는 primary에 한 건도 산입하지 않는다.
- Temporal: official GRDP는 family=1 latest-vintage within-family route만 조건부다. PDF와
  Phase20 proxy는 second transfer family가 아니다.
- `J2_SI`는 S와 I, `J2_IT`는 I와 T, `J2_ST`는 S와 T, `J3`는 S·I·T가 모두 PASS한
  dependency cell에서만 새 preregistration으로 열린다. Upstream block/mode 하나가 fail이면
  그 cell/outer cluster는 residual fill 없이 차단한다.

## Sol Lock 1 판정

- `GO_FOR_CONTRACT_AND_SCHEMA_VERIFIER_ONLY`
- spatial/industry: `CONDITIONAL_AFTER_SCHEMA_CONSTRUCT_SUPPRESSION_MAPPING_FOLD_GATE`
- temporal: `CONDITIONAL_LATEST_VINTAGE_WITHIN_FAMILY_AFTER_PARENT_FEATURE_FOLD_IDENTITY_GATE`
- cross-panel transfer: `NO_GO_CURRENT_INDEPENDENT_C0_C1_FAMILY_COUNT_UNPROVEN`
- joint: `BLOCKED_UPSTREAM_UNTIL_AXIS_PASS_AND_NEW_JOINT_LOCK`
- clean confirmation, pseudo-real-time outcome, fine accuracy, official/fine 5%, shadow/final cube:
  `NO_GO`
