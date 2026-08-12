# Phase291 Round 0 — feature cutoff auditor

- role: `feature_cutoff_auditor`
- branch: `codex/pohang-phase291-additive-axis-recovery`
- audit mode: schema, provenance, reference period, release and code inspection only
- independence: no other Phase291 memo or cross-review was opened
- target model/metric/prediction runs: `0`

## 결론

**`LIMITED / NO_NUMERIC_FEATURE_GO_YET`.** Spatial-first route에서 지금 즉시 PASS인 것은
reference-year geography에 붙인 정적 `region_type_code`, 사전 고정 `industry_family_code`, 그리고
outer-train만으로 계산하는 `parent_internal_rank_train`뿐이다. Historical 주민등록 인구 share는
공식 월별 공표체계가 있어 가장 빨리 PASS로 만들 수 있지만 exact historical bytes/hash를 아직
lock하지 않아 현재는 LIMITED다. 사업체·종사자 share와 lagged child share도 개념적으로는 최종
EMD 배분과 동형이나, 현재 로컬 artifact의 release/available-from ledger가 outer별로 완전하지 않아
LIMITED다.

Phase278의 포항 EMD 입력을 그대로 Phase291의 2020–2022 spatial outer에 복제하는 것은 FAIL이다.
그 입력은 2023 사업체조사, 2025-08-13 공장 snapshot, 2026-03-23 인구 snapshot과 선택된 19개
LOCALDATA 업종 current panel을 섞는다. 이는 전국 시군구 current-price GVA의 historical cutoff를
재현하지 않고, 포항 전용 proxy는 전국 child에 공통으로 구성되지도 않는다.

Industry fallback에서는 `lagged_T06_share_1`과 `lagged_T01_share_1`은 strict lag·release gate·
descendant purge 아래 LIMITED, `target_year_T02_share`는 같은 MMS physical family의 동시 공표
feature이므로 `POSTPUBLICATION_ALLOCATION_ONLY / LIMITED`다. 독립 predictive feature 또는 transfer
근거로 쓰면 FAIL이다.

## 직접 확인한 저장소·데이터 근거

### Phase278/42 공간 feature lineage

- `scripts/run_phase278_pohang_spatial_full_nested_cv.py`는
  `partial_stats_phase43_pohang_spatial_cv_detail.csv`의 `centroid_share`, `special_share`,
  `population_share`를 혼합한다. Outer는 year가 아니라 산업 중분류이며, release cutoff 검사는 없다.
- 그 upstream `scripts/run_partial_statistics_phase42_gva.py`는 2023 EMD 사업체·종사자의 평균을
  `actual_share`로 만든다. 즉 사업체·종사자는 Phase278에서 독립 feature가 아니라 criterion 자체다.
  이를 Phase291 GVA feature 검증 성과로 재사용하면 construct와 role이 바뀐다.
- `partial_stats_phase42_pohang_emd_population.csv`의 유일 reference date는 `2026-03-23`이다.
- `partial_stats_phase42_pohang_factory_snapshot.csv`의 유일 기준일은 `2025-08-13`이다.
- EMD industry actual은 2023 한 해뿐이다.
- monthly proxy는 2021-01~2026-06이지만 caveat가
  `LOCALDATA 19 selected license categories, not all establishments`다.
- Phase278 script/manifest는 input hash와 실행시각을 남기지만 원자료별 official `release_date`와
  historical `available_from`을 fold마다 강제하지 않는다.

따라서 Phase278의 parent-relative transformation 형태는 참고할 수 있지만 그 snapshot과 학습된
가중치는 Phase291 outer에 전달하지 않는다.

### 전국 spatial analog 후보

- 저장소의 KOSIS metadata에는 경제총조사 시군구×산업 사업체수/종사자수 표가 있다.
  `101/DT_1KI3017`은 278개 시군구×791 산업 key와 T10 사업체수/T20 종사자수를 정의하며 metadata
  renewal은 2021-08-12다. 이는 2020 경제총조사 snapshot 후보이지 연례 t-1 series 증거가 아니다.
- `101/DT_2KI2010_11`도 279개 시군구×324 소분류와 사업체수/종사자수를 정의하지만 현재 metadata
  renewal 2026-05-06만 있다. Renewal/retrieval date를 과거 `available_from`으로 사용하지 않는다.
- `118/DT_118N_MONA49`는 시군구/산업 고용 표이나 현재 metadata renewal 2026-03-06이고, 저장소
  기록도 “속보 후보, 빈티지 미보장”이다. 사업체 전체 universe와 조사대상도 전국사업체조사와
  같다고 볼 수 없다.
- 시도×산업 전국사업체조사 `101/DT_1K52F08`은 2020–2024를 제공하지만 geography가 시도라 S1의
  시군구 child share가 아니다.
- 현재 Phase291 공간 target 후보와 같은 시군구 key를 가진 annual business/employment input에
  대해 reference period별 official release bytes와 `available_from`을 묶은 local ledger는 없다.

### Industry fallback 후보

Phase290 allowlist는 `lagged_T06_share_1`, `target_year_T02_share`, `lagged_T01_share_1`,
`industry_family_code`, `year_trend_train`이었다. T01/T02/T06은 같은 MMS successor table lineage다.
따라서 target-year T02는 target T06과 동일 physical family·release/revision package이고, lagged
T01/T06도 latest snapshot이면 shared revision을 가진다. 값은 열지 않았고 item/key/release class만
판정했다.

## 외부 공식·학술 근거

- 국가데이터처의 [2022년 전국사업체조사 결과](https://kostat.go.kr/board.es?act=view&bid=233&list_no=427257&mid=a10301010000)는 2022 reference 결과가 2023-09-25에 공표됐음을 보여 준다.
  따라서 reference year만 보고 feature를 해당 연도 초에 가용했다고 간주할 수 없다.
- [전국사업체조사 통계정보보고서](https://kostat.go.kr/boardDownload.es?bid=12030&list_no=434429&seq=1)는 잠정결과가 통상 매년 9월 말 공표되는 annual survey임을 설명한다. 이는 outer마다 실제
  release date를 붙여야 한다는 근거이지 모든 세부 KOSIS table이 그날 가용했다는 증거는 아니다.
- 행정안전부 [주민등록 인구통계](https://jumin.mois.go.kr/index.jsp)는 2008년부터 월별 자료를
  제공하고, 월말 기준 자료를 다음 달 1일 12시 이후 공표한다고 설명한다. 이 source는 historical
  population cutoff를 재현할 수 있는 강한 후보지만 exact query/file hash와 boundary code vintage는
  별도로 lock해야 한다.
- Cawley and Talbot, “On Over-fitting in Model Selection and Subsequent Selection Bias in
  Performance Evaluation,” JMLR 11 (2010)은 model/feature 선택이 평가 data에 반복 적응할 때 selection
  bias가 생김을 보인다. 본 memo의 cutoff·outer-train-only 변환·사전 allowlist는 이 일반 원칙의
  적용이며, 특정 한국 source의 release date를 증명하지는 않는다.

## 적용 가능한 가정

### 공통 cutoff 계약

각 raw feature snapshot에 최소 다음을 기록한다.

`feature_id, physical_family_id, reference_period, release_date, available_from, retrieval_date,
revision_date, vintage_class, source_sha256, geography_version, industry_version`.

- `release_date`: provider가 공식 공표한 날짜/시각.
- `available_from`: 그 exact vintage가 일반 사용자에게 실제 접근 가능해진 최초 시각. Official release
  timestamp가 있으면 그것을 쓰고, 없으면 UNKNOWN이다.
- `retrieval_date`, filesystem mtime, KOSIS `renewalDate`는 `available_from` 대용이 아니다.
- `vintage_class`: `FIRST_RELEASE_ARCHIVED`, `HISTORICAL_AS_OF_ARCHIVED`,
  `LATEST_REVISED_STRUCTURAL`, `CURRENT_SNAPSHOT_ONLY`, `UNKNOWN_FAIL` 중 하나.
- Outer cutoff는 Sol이 사전 선택한 `cutoff_ts[o]`다. Strict predictive mode는 예측 origin,
  ex-post allocation mode는 parent가 공개된 시각을 쓰되 target child column은 접근 차단한다.
  두 mode를 결과 후 바꾸지 않는다.

Feature row는 `available_from <= cutoff_ts[o]`이고 `reference_period <= allowed_reference_period[o]`일
때만 쓴다. 최신 snapshot을 과거 cutoff로 backdate하지 않는다.

### Target-independent parent-relative transformation

Child raw feature `x(c,p,t,v)`는 같은 parent·period·vintage의 complete sibling universe에서만

`share(c|p,t,v) = (x(c,p,t,v)+epsilon) / sum_j(x(j,p,t,v)+epsilon)`

로 바꾼다. `epsilon`, clipping, missing rule은 outer-train에서만 고정한다. Target current-price GVA,
target child rank, held-out block mean/variance, target-family fitted scaler/intercept를 분자·분모에 넣지
않는다. 누락 sibling을 0으로 채우지 않는다. 모든 child가 동일 cutoff를 통과해야 parent block이
eligible이다.

## 확인되지 않은 가정

1. 경제총조사/전국사업체조사의 시군구×산업 table이 각 S1 outer와 동일 geography·industry
   crosswalk로 완전하다는 가정.
2. 세부 KOSIS table의 actual `available_from`이 보도자료 게시시각과 같다는 가정.
3. 2020 census snapshot 하나가 2020–2022 모든 outer의 구조를 대표한다는 가정.
4. 사업체수·종사자수가 current-price GVA의 child allocation과 EMD 적용 모두에서 같은 관계를
   가진다는 가정. 개념적 동형은 있으나 성능 transfer는 확인되지 않았다.
5. 주민등록 인구(외국인 제외)가 생산활동 기준 regional GVA의 적절한 지역규모 proxy라는 가정.
6. MMS T01/T02/T06의 release와 revision이 item별로 동일하다는 가정. 같은 table이라는 사실만으로
   disclosure timestamp identity가 완전히 증명되지는 않는다.
7. Lagged target share의 최신 revision이 당시 이용 가능했던 값과 같다는 가정.

## hard blocker

- `BLOCKED_FEATURE_RELEASE_LEDGER`: outer별 exact release/available-from/source hash가 없다.
- `BLOCKED_HISTORICAL_BACKDATE`: Phase278의 2025/2026 snapshot을 2020–2022에 사용할 수 없다.
- `BLOCKED_NATIONWIDE_HOMOLOGY`: 포항 LOCALDATA/공장 proxy를 전국 S1 child에 동일하게 만들 수 없다.
- `BLOCKED_COMPLETE_FEATURE_UNIVERSE`: sibling feature 누락·suppression·경계 mapping 검증이 없다.
- `BLOCKED_TARGET_FAMILY_CONTAMINATION`: current-year MMS T02와 T06은 같은 physical family다.
- `BLOCKED_OUTER_CUTOFF_MODE`: strict predictive와 ex-post allocation 중 하나를 Sol이 아직 hash-lock하지
  않았다.

이 blocker 중 하나라도 남으면 feature candidate fit은 금지한다. Static code-only baseline 또는
strict lag baseline parity만 별도 승인할 수 있다.

## 권장 route와 이유

### Feature별 판정

| axis | feature | 판정 | 허용 조건/이유 |
|---|---|---|---|
| spatial | historical 시군구×산업 `establishment_share` | `LIMITED` | annual/census source는 존재하나 exact release ledger와 complete S1 crosswalk 미잠금; Phase278 2023 EMD snapshot 직접 재사용은 `FAIL` |
| spatial | historical 시군구×산업 `employee_share` | `LIMITED` | 위와 동일; 고용노동부 표는 universe가 달라 대체 금지 |
| spatial | historical 주민등록 `population_share` | `LIMITED` | 월말→익월 공표 규칙은 공식 확인; exact historical bytes/hash와 geography snapshot을 lock하면 PASS 가능; 로컬 2026 snapshot의 historical 사용은 `FAIL` |
| spatial | 면적 등 static `region_size_share` | `LIMITED` | reference-year boundary geometry와 valid_from/to가 있을 때만; current geometry 소급 금지 |
| spatial | `lagged_share_1` | `LIMITED` | t-1 target share, release가 cutoff 전이며 latest-revised label·descendant purge 적용 시 baseline 가능; independent feature 아님 |
| spatial | `parent_log_size` | `LIMITED` | current parent actual은 ex-post allocation에서 constraint/context로만 허용; strict predictive mode와 within-parent share numerator에는 FAIL |
| spatial | `parent_internal_rank_train` | `PASS` | outer-train parent만으로 계산하고 outer target current size/rank를 보지 않을 때 |
| spatial | `region_type_code` | `PASS` | valid-time official crosswalk에서 결정; 이름 suffix 추론 금지 |
| spatial | `industry_family_code` | `PASS` | 사전 고정 official activity mapping, outer target/metric 비의존 |
| spatial | Phase278 `special_share`/factory/license snapshot | `FAIL` | 포항 전용·선택 19업종·2025/26 snapshot이고 전국 S1 동형/과거 가용성 없음 |
| industry | `lagged_T06_share_1` | `LIMITED` | strict lag, release gate, latest-revised 표시, outer t와 descendant t+1 purge; 같은 target family |
| industry | `lagged_T01_share_1` | `LIMITED` | 위와 동일; 사업체 feature지만 MMS population/suppression contract에 종속 |
| industry | `target_year_T02_share` | `LIMITED` | `POSTPUBLICATION_ALLOCATION_ONLY`; same MMS family contamination 명시, predictive/independent/transfer 주장은 `FAIL` |
| industry | `industry_family_code` | `PASS` | official fixed hierarchy이고 outer 결과 비의존일 때 |
| industry | `year_trend_train` | `PASS` | outer-train reference years에서만 생성; test-year target statistics로 center/scale 금지 |

### 권장 spatial baseline 순서

1. Historical population share를 exact monthly vintage로 먼저 lock한다.
2. Annual business/employee release ledger가 닫힌 outer에만 두 share를 추가한다.
3. 하나라도 outer cutoff를 못 맞추면 해당 feature를 전체 common-candidate fold에서 제거한다.
4. S0A는 population + eligible lagged business/employee로만 구성한다. Phase278 learned weights와
   special proxy는 가져오지 않는다.
5. S0A가 common folds에서 불가능하면 S0B `lagged_share_1`로 downgrade하고 evidence ceiling을
   `LATEST_REVISED_WITHIN_TARGET_FAMILY_BASELINE_ONLY`로 낮춘다.

### `t+1` deny와 descendant purge

Outer target `(parent, year=t)`에 대해 다음을 verifier hard error로 둔다.

- feature reference period `> t` 또는 allowed lag가 1이면 `>= t`인 row 접근 금지;
- `available_from > cutoff_ts[o]`인 row 접근 금지;
- outer target t가 lag/rolling ancestor가 되는 train·inner descendant t+1 이상 row 전부 purge;
- target child GVA로 계산한 scaler, rank, missing imputation, feature selection 금지;
- file mtime/renewal/retrieval로 과거 availability를 합성하면 veto;
- ex-post allocation에서 parent total을 열더라도 child target vector는 feature build process에서
  inaccessible한 별도 path/hash guard로 둔다.

## kill criterion

1. 어떤 enabled feature든 `release_date` 또는 `available_from`이 UNKNOWN.
2. Outer 하나라도 feature snapshot이 cutoff 뒤에 공개됐거나 current snapshot을 backdate함.
3. S1 sibling 중 일부만 feature가 있고 0/imputation으로 complete share를 만듦.
4. Phase278 2023/2025/2026 포항 snapshot 또는 learned weight를 2020–2022 전국 outer에 전달함.
5. Current target GVA child, target-derived rank/scaler, t+1 row가 feature pipeline에 접근함.
6. MMS target-year T02를 predictive, independent-family 또는 transfer evidence로 표현함.
7. Outer target t를 제거했지만 t를 lag로 쓰는 descendant t+1 train/inner row를 남김.
8. Population·business·employment의 geography/classification vintage가 target crosswalk와 lossless하게
   맞지 않음.
9. Sol이 cutoff mode를 결과 전 hash-lock하지 않거나 결과 후 predictive/ex-post mode를 바꿈.

## 다음 agent가 반박해야 할 핵심 주장

**“S1의 가장 방어 가능한 feature contract는 exact historical 주민등록 population share를 먼저
PASS시키고, 공표 ledger를 통과한 lagged 사업체·종사자 share만 common folds에 추가하는 것이며,
Phase278의 포항 special proxy/learned weights와 current snapshots는 전달하지 않아야 한다.”**

반박자는 (a) 전국 시군구×산업 annual business/employment의 exact historical release bytes,
(b) 각 outer cutoff 이전 availability, (c) S1 geography/activity complete crosswalk, (d) final EMD에도
같은 변환을 zero-retuning으로 만들 수 있음, (e) target-family 비오염을 모두 제시해야 한다. 단순히
reference year가 과거이거나 현재 KOSIS에서 조회된다는 사실은 반증이 아니다.
