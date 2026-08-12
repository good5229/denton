# 포항 Phase291 상위 패널 inventory

## 결론

Phase291의 공간 우선 패널 inventory는 `S_GB37 → S_JN36 → S_CB33` 순서로 동결됐다.
공식 current-price 원자료를 실제 취득·감사한 패널은 `S_GB37` 하나이며, 이 패널이 schema gate를
통과해 나머지 두 fallback은 취득하지 않았다. 이 보고서는 패널의 가용성과 회계 계약을
요약하는 inventory이지, 모델 성능 또는 numeric route 승인 보고서가 아니다.

최종 상태는 다음과 같다.

- selected schema route: `S_GB37`
- Sol numeric verdict: `BLOCK_ALL_NUMERIC_ROUTES`
- spatial status: `SCHEMA_RECOVERED_NUMERIC_NOT_RUN / BLOCKED_FEATURE_CUTOFF`
- industry status: `NOT_SELECTED_BY_SOL`
- model, prediction, metric rows: `0`

## 패널 목록

| 순서 | source_id | provider table / item | 기간 | parent-child 후보 | 취득 상태 | 최종 판정 |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | `S_GB37` | KOSIS `216/DT_GRDP202037_02/A3` | 2020–2023 | 경상북도 → 23개 시군, 17개 activity | raw·metadata 취득 | `SCHEMA_GATE_PASS_PENDING_FEATURE` |
| 2 | `S_JN36` | KOSIS `215/DT_2020Y36GRDP2/T03` | 2005–2023 | 전라남도 → 22개 시군, 17개 activity | 미취득 | `NOT_ATTEMPTED_AFTER_PRIMARY_PASS` |
| 3 | `S_CB33` | KOSIS `212/DT_2020Y33GRDP2/T03` | 2000–2023 | 충청북도 → 12개 시군, 17개 activity | 미취득 | `NOT_ATTEMPTED_AFTER_PRIMARY_PASS` |

권위 기계판독 inventory는
`data/processed/phase291_upper_panel_registry.csv`이며 3개 route를 모두 포함한다. 패널 선택은
성능값이 아니라 사전에 정한 공간 우선 순서와 schema gate로만 이뤄졌다.

## S_GB37 공식 source 계약

| field | value |
| --- | --- |
| physical family | `PF_GB_GRDP_CURRENT_SNAPSHOT` |
| provider / table | KOSIS 경상북도 `216/DT_GRDP202037_02` |
| item | `A3 지역내총부가가치(명목)` |
| unit / price basis | `백만원 / CURRENT_PRICE` |
| geography | explicit 경상북도 parent + 23개 table-local direct children |
| activity | 총부가가치 포함 17개 official table activity |
| reference period | 2020–2023 |
| vintage ceiling | `LATEST_CURRENT_SNAPSHOT_RETROSPECTIVE` |
| raw response SHA-256 | `cc077d3a58633e484edca10a5b0f7471f8400006d8d73c91d93d460c537c6f63` |
| metadata HTML SHA-256 | `76f10d7f166c76aff5d6835dbc3e211a087c06826c2616bc5f061ff3b0a28e86` |

Provider raw bytes와 request receipt는
`data/raw/phase291_schema_acquisition/S_GB37/`에 immutable 경로로 보존했다. API key는 receipt에
저장하지 않았고 public query semantic hash만 기록했다.

## Row·기호·closure inventory

- Raw row: `1,632 = 24 geographies × 17 activities × 4 years`
- Unique Cartesian key: `1,632`
- `NUMERIC_OBSERVED`: `1,628`
- `DASH_MISSING`: `4`
- Dash 위치: 2020–2023 각 연도의 `울릉군 × 광업`
- Dash를 0으로 바꾸거나 sibling·parent residual로 복원한 행: `0`
- Parent-child contract row: `68 = 4 years × 17 activities`
- Eligible block: `48`
- Eligible outer: 2020, 2021, 2022 각 `16` block
- Eligible complete-child rate: `100%`
- Eligible crosswalk unresolved: `0`
- Eligible max absolute closure error: `3` 백만원
- Closure tolerance: `11.500000001` 백만원

2023년 17개 block은 군위군의 2023 행정구역 이동과 provider annual attribution을 lossless하게
연결하지 못해 전부 제외했다. 따라서 2023 광업의 dash block과 boundary 제외는 중복되며 unique
제외 block은 총 20개다.

## Additivity와 parent-child 범위

입증된 가산성은 같은 activity 안에서 current-price 지역 child를 경상북도 parent로 합산하는
공간 closure에 한정한다. 산업 activity를 합쳐 총부가가치를 만드는 계약, 시간 합산, chain-linked
volume 가산성은 입증하지 않았으며 이 inventory의 PASS로 해석하면 안 된다.

Parent는 derived sum이 아니라 table에 존재하는 explicit official `경상북도` 행이다. Child 합으로
parent를 덮어쓰거나 derived parent를 independent actual처럼 사용하지 않았다.

## Crosswalk 상태

- 2020–2022: table-local direct identity, mapping weight `1`, duplicate·unresolved `0`
- 2023: `UNRESOLVED_GUNWI_TRANSFER_EFFECTIVE_2023`, 전 block 제외
- External 일반구·자치구 rollup: 사용하지 않음
- Fractional areal/population mapping: 사용하지 않음
- Industry crosswalk: 같은 table의 broad-activity identity만 기록; external KSIC bridge 아님

권위 경로는 `data/processed/phase291_geography_crosswalk.csv`와
`data/processed/phase291_industry_crosswalk.csv`다.

## Feature availability

Schema gate는 통과했지만 allocation baseline에 필요한 feature는 통과하지 못했다.

| feature | 상태 | blocker |
| --- | --- | --- |
| region type code | PASS | static schema field이며 allocation signal 아님 |
| industry family code | PASS | static schema field이며 allocation signal 아님 |
| historical population share | BLOCKED | exact historical bytes·cutoff 미잠금 |
| historical establishment share | BLOCKED | release ledger·complete crosswalk 미잠금 |
| historical employee share | BLOCKED | release ledger·complete crosswalk 미잠금 |
| lagged child share | BLOCKED | first-release/available-from ledger 미잠금 |

S0A external baseline은 가능한 feature가 0개다. S0B lag baseline은 가장 넓게 허용해도
2021–2022 두 potential outer뿐이어서 최소 3 outer parity 조건에 미달한다. 이에 따라 Sol은
`BLOCK_ALL_NUMERIC_ROUTES / BLOCKED_FEATURE_CUTOFF`를 확정했다.

## Source·artifact 연결

- Raw acquisition 및 회계 감사:
  `data/processed/phase291_schema_acquisition_manifest.json`
- Panel inventory:
  `data/processed/phase291_upper_panel_registry.csv`
- Additivity:
  `data/processed/phase291_additivity_registry.csv`
- Parent-child contract:
  `data/processed/phase291_parent_child_contract.csv`
- Feature availability:
  `data/processed/phase291_feature_availability.csv`
- Sol lock:
  `data/processed/phase291_route_lock_manifest.json`
- Final fail-closed execution:
  `data/processed/phase291_execution_manifest.json`

## 해석 상한과 다음 evidence batch

이 inventory는 `SCHEMA_RECOVERED`만 입증한다. Baseline parity, candidate 성능, fine EMD transfer,
production readiness, independent confirmation 또는 final cube 교체를 입증하지 않는다.

다음 단계는 2020–2022 경북 23개 child 전체의 historical population·사업체·종사자 raw bytes,
공식 release timestamp, `available_from`, geography vintage와 sibling completeness를 하나의
value-blind evidence batch로 잠그는 것이다. 이 증거가 통과한 뒤 새 Sol checkpoint에서 baseline
parity만 먼저 열어야 하며, 현재 outer 3개만으로 candidate promotion을 주장할 수 없다.
