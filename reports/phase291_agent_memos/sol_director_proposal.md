# Phase291 Sol Checkpoint A — director 사전 proposal

## 결론

Checkpoint A의 판정은 **`PROVISIONAL_S_GB37_FIRST / NUMERIC_NOT_AUTHORIZED`**다. `S-GB37`은 포항을 직접 포함하고 동일 KOSIS table에 경상북도 parent, 선언된 시군 children, A3 명목 GRVA와 백만원 unit이 있어 첫 schema-acquisition 대상에 적합하다. 그러나 current-price actual의 cell status, complete universe, raw closure, boundary vintage, feature cutoff가 아직 닫히지 않았다. 따라서 지금 고정하는 것은 조사 우선순위와 fail-closed decision tree뿐이며 numeric route, candidate fit, prediction, metric은 고정하거나 실행하지 않는다.

Candidate 상태는 두 단계뿐이다.

- `candidate_count=0`: 기본 상태. Schema·additivity·suppression·crosswalk·feature cutoff·baseline parity 중 하나라도 미해결이면 baseline audit 외 실행은 없다.
- `candidate_count=1`: 모든 선행 gate가 PASS한 뒤에만 `C1_OFFSET_SOFTMAX_RIDGE_V1` 하나를 연다. 추가 compositional transform, ElasticNet, XGBoost, unpooled child model 또는 실패 뒤 replacement candidate는 없다.

## 직접 확인한 저장소·데이터 근거

- Round0와 완료된 fixed-pair review는 S-GB37을 `CURRENT_PRICE_ADDITIVE_SCHEMA_CANDIDATE`로만 지지한다. 확인된 것은 table/item/unit과 explicit-parent key, declared-child keys이지 complete additive panel이 아니다.
- S-GB37의 metadata 기간은 짧고 current/latest snapshot이다. Historical first-release 또는 pseudo-real-time panel 증거가 아니며, 현재 기간만으로는 promotion에 필요한 outer breadth를 충족하지 못한다.
- Feature review는 S0A population/business/employment shares와 S0B lagged share를 모두 `CONDITIONAL`로 판정했다. S0A에는 exact historical bytes·release ledger·complete geography join이 없고, S0B에는 same-family/latest-revised ceiling과 descendant purge가 필요하다.
- Validation review는 baseline과 enabled candidate가 value-blind common folds를 공유하고 parent block을 하나의 dependent composition으로 취급해야 한다고 고정했다. Native softmax closure는 raw operator의 일부이며 별도 hierarchy projection만 reconciled다.
- 현재 독립 Git 확인에서 HEAD는 `4bf102900a6bc6d259d58f25fa0d282b5bc5b8df`, branch는 `codex/pohang-phase291-additive-axis-recovery`다. Cached path는 기존 nationwide 11개이고 cached binary patch SHA-256은 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`로 lineage receipt와 일치한다. Index는 변경하지 않았다.
- 이 proposal 작성 중 target actual, model, prediction, metric을 열거나 계산하지 않았다.

## 외부 공식·학술 근거

- KOSIS 경북 표 `216/DT_GRDP202037_02`의 공식 metadata와 경상북도 시군 GRDP 공표 경로는 A3 명목 item, 작성기관 및 포항 포함 child schema의 출처다. 이는 schema 후보를 지지하지만 cell completeness나 first-release vintage를 증명하지 않는다.
- OECD와 Eurostat national-accounts guidance가 설명하는 current-price/chain-linked 구분은 current-price level을 additive audit 대상으로 삼고 chain-linked component sum을 금지할 근거다. Current price라는 사실만으로 지방작성 parent-child 모집단과 closure가 같아지지는 않는다.
- Aitchison의 compositional-data 원칙은 한 parent 안 child shares를 독립 Euclidean row로 세지 않고 simplex-native operator를 쓰는 근거다.
- Cawley–Talbot의 selection-overfitting 논의는 후보·configuration budget, nested selection, 결과 후 route·feature·threshold rescue 금지의 근거다.

외부 근거는 모두 Round0 memo에 이미 인용된 공식 문서·논문을 사용한다. Checkpoint A에서 새 target 자료나 performance evidence를 추가하지 않는다.

## 적용 가능한 가정

### Route와 baseline

1. S-GB37은 첫 **schema acquisition route**다. `numeric_authorized=false`를 기본값으로 둔다.
2. Baseline 우선순위는 cutoff-safe external population 및 사업체·종사자 share가 complete할 때 `S0A`; 그것이 실패하면 same-family lag, release gate, boundary bridge와 descendant purge가 모두 닫힌 경우에만 `S0B_LATEST_REVISED_BASELINE_ONLY`다.
3. S0A와 S0B를 metric 결과로 선택하지 않는다. Feature/provenance receipt만으로 Checkpoint B 전에 하나를 고정한다.
4. Current parent total은 ex-post constraint/context일 뿐 predictive feature가 아니다. Current target child, target rank/scaler 및 outer target에서 파생된 statistic은 feature path에 접근할 수 없다.

### Fold contract

- 첫 검토는 `S_OUTER_PROVINCE_YEAR`: 같은 reference-year의 모든 activity와 모든 child를 한 outer cluster에 둔다. 같은 parent-year-activity composition의 child를 train/test로 나누지 않는다.
- Outer-train 안의 inner folds도 동일 cluster identity를 지키며 최소 두 개가 필요하다. Standardization, zero rule, feature processing과 Ridge selection은 outer-train/inner-train 안에서만 수행한다.
- Baseline과 C1의 comparison universe는 value-blind `COMMON` fold intersection 하나다. Symbol, release, key, solver contract로만 만들고 actual 또는 metric을 본 뒤 fold를 제거하지 않는다.
- Route 실행 최소치는 outer cluster 3개 이상, complete eligible parent block 30개 이상, outer별 block 5개 이상이다. Candidate promotion에는 outer 5개 이상이 별도로 필요하다. 따라서 현재 S-GB37 metadata span만 유지되면 통과 가능한 결과 상한은 baseline parity 또는 descriptive benchmark이며 promotion은 불가하다.

### Metric와 decision contract

- Primary comparison은 raw pooled WMAPE이고 macro parent-block WMAPE를 co-gate로 둔다. Raw non-worse가 먼저이며 reconciled-only improvement는 실패다.
- Outer win은 frozen outer cluster의 pooled WMAPE가 strict lower일 때만 하나로 센다. Child, activity, seed, parent block은 outer win이 아니다.
- Large/small/near-zero bins는 outer-train만으로 동결하고 pooled, macro, worst-block, size-bin, raw/reconciled를 각각 보고한다. Closure는 accounting receipt이지 accuracy metric이 아니다.
- Primary uncertainty는 outer-cluster paired bootstrap이다. Outer가 promotion minimum에 못 미치면 descriptive only로 두고 promotion probability를 판정하지 않는다. Secondary parent-block hierarchical bootstrap은 small-block sensitivity이며 primary를 대체하지 않는다.
- Candidate는 사전등록 promotion co-gate를 모두 통과해야 한다. Physical family가 하나이면 통과 후에도 claim ceiling은 `RETROSPECTIVE_AXIS_DEVELOPMENT_CANDIDATE`이고 independent confirmation, transfer, production 또는 final-cube replacement를 주장하지 않는다.

## 확인되지 않은 가정

- A3 current-price cells의 exact source bytes/hash, raw symbol legend와 cell status가 아직 acquisition receipt로 닫히지 않았다.
- 경상북도 parent와 declared children이 같은 population, valuation, activity attribution, extra-regio 처리로 편제됐는지 확인되지 않았다.
- Expected child set 전부가 각 parent-year-activity block에서 observed numeric이며 duplicate·dash·suppression·blank·unknown-other가 없는지 확인되지 않았다.
- Display precision에 기반한 사전 tolerance 안에서 official parent와 children이 raw로 닫히는지 확인되지 않았다.
- Boundary 변화의 valid interval과 annual attribution, 특히 마지막 reference-year를 앞선 기간과 같은 universe로 연결할 수 있는지 확인되지 않았다.
- S0A exact feature bytes, official `release_date/available_from`, geography version과 complete siblings가 outer cutoff마다 존재하는지 확인되지 않았다.
- S0B lag source가 모든 필요한 outer에 존재하며 latest revision과 descendant purge를 위반하지 않는지 확인되지 않았다.
- S-GB37이 baseline과 다른 C1 prediction을 식별할 feature breadth와 common folds를 제공하는지 확인되지 않았다.
- Phase290 보호 pathset 전체의 현재 독립 hash와 zero-action numeric access log가 Checkpoint A manifest로 아직 묶이지 않았다.

## hard blocker

- Sol Checkpoint B의 route/source/fold/feature/semantic hash 전에 target numeric actual, model, prediction 또는 metric을 여는 행위.
- A3가 아닌 real/chain-linked/index/growth component를 합하거나 parent로 쓰는 행위.
- Parent key 존재를 complete official parent로 승격하거나 dash/X/blank/unknown을 zero·imputation·parent residual로 복원하는 행위.
- Expected/observed child set 불일치, duplicate, unresolved boundary/crosswalk, population mismatch 또는 unexplained raw closure residual이 하나라도 남는 상태.
- `available_from` UNKNOWN, current snapshot backdate, outer cutoff 뒤 feature, target-family current child feature 또는 t+1 descendant 접근.
- S0A/S0B, fold priority, tolerance, feature set, zero/pooling mode를 actual·metric 뒤 변경하는 행위.
- Baseline parity 실패, common fold 부재, minimum fold/block gate 실패, 또는 outer breadth 부족인데 candidate promotion을 시도하는 행위.
- C1 이외의 candidate 추가, candidate spec의 configuration 상한 초과, alias를 별도 candidate/win으로 계산, 실패 budget 재사용.
- Native softmax closure를 reconciliation gain으로 중복 계산하거나 reconciled gain으로 raw degradation을 숨기는 행위.
- 한 physical source family의 year/activity/child/region을 independent family 또는 transfer replicate로 세는 행위.
- Phase290 protected path, final cube, prior outputs 또는 기존 nationwide staged 11을 변경하거나 Phase291 pathset과 혼합하는 행위.

## 권장 route와 이유

Checkpoint A의 유일한 우선 route ID는 `S-GB37_SCHEMA_ACQUISITION`이다. 포항을 직접 child로 포함하고 current-price item과 화폐 unit, parent 및 declared children이 한 table에 있어 spatial-first 목표와 가장 가깝다. 이는 성능 우선순위가 아니라 schema relevance 우선순위다.

고정 decision tree는 다음과 같다.

1. A3 source bytes/hash와 official symbol/comment, exact parent/child keys, boundary ledger, population contract를 acquisition한다.
2. Value-blind block registry에서 completeness, status, uniqueness, current-price identity와 raw-closure 검증 계약을 닫는다.
3. S0A feature release/common-support를 먼저 닫는다. 실패 시 S0B의 strict lag/latest-revised/descendant-purge 계약을 한 번만 검사한다.
4. Fold minimum과 baseline parity가 PASS할 때까지 `candidate_count=0`을 유지한다.
5. 모든 선행 gate가 PASS하고 external-to-target feature가 하나 이상 존재할 때만 `candidate_count=1`, C1 하나를 common folds에서 연다.
6. 현재 짧은 outer span에서는 benchmark를 수행할 수 있어도 promotion하지 않는다. 더 넓은 eligible outer는 사전 acquisition에서 자연히 확인된 동일 contract만 허용하며 결과 후 다른 table/기간을 붙이지 않는다.
7. S-GB37 hard fail이면 실패 사유와 hash를 동결하고, 사전 순서 `S-JN36 → S-CB33 → I-JN36`의 다음 schema checkpoint를 별도 승인한다. 이 proposal 자체는 그 route들의 numeric authorization이 아니다.

## kill criterion

다음 중 하나면 S-GB37을 fail-closed 종료하고 C1 slot을 열지 않는다.

1. Official current-price item/unit 또는 physical source hash가 불명확하다.
2. Complete child universe, symbol-free status, same-population explicit parent, raw closure 또는 boundary mapping 중 하나라도 실패한다.
3. S0A와 S0B 모두 release/cutoff/common-support gate를 실패한다.
4. Baseline deterministic reconstruction, accounting identity, independent verifier 또는 common-fold parity가 실패한다.
5. Outer·block minimum이 미달하거나 promotion에 필요한 outer breadth가 없는데 promotion을 요구한다.
6. Actual/metric 결과를 보고 route, stable subset, activity, feature, tolerance, fold, candidate 또는 reconciliation을 바꿔야 한다.
7. Negative control, leakage deny, prediction alias, raw non-worse 또는 red-team gate가 하나라도 실패한다.
8. 보호 hash/index receipt 또는 numeric access log가 예상 상태와 다르다.

실패한 candidate slot은 다른 candidate로 채우지 않는다. Schema hard fail 뒤의 route 전환은 위 사전 순서에 따른 새 checkpoint이지 rescue loop가 아니다.

## 다음 agent가 반박해야 할 핵심 주장

다음 agent는 **“S-GB37은 첫 schema acquisition 대상으로는 최선이지만 현재 기간·vintage·feature 증거만으로 numeric promotion route가 아니며, candidate는 baseline parity 전 0, 모든 gate 뒤에도 C1 하나뿐이어야 한다”**를 반박해야 한다.

반박에는 최소한 official A3 raw status와 exact child-set closure, boundary valid-time, S0A 또는 S0B의 outer별 cutoff receipt, common-fold breadth, protection/access receipts가 필요하다. Metadata dimension의 잠재 block 수, current retrieval 가능성, child row 수 또는 같은 family 내부 반복은 반증이 아니다.
