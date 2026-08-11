# 포항 Phase290 Sol Lock 1 schema expansion 감사

## 실행 범위

`GO_FOR_CONTRACT_SCHEMA_IMPLEMENTATION_AND_SYNTHETIC_TESTS_ONLY`와 schema expansion batch 2에 따라 preregistration hash, registry metadata,
KOSIS metadata/codebook, processed CSV key와 value 문자열의 lexical class만 감사했다.
ZIP/XLSX/target JSON을 열거나 압축해제하지 않았고 value를 숫자로 변환·저장·집계하지 않았다.
model fit, outer prediction, WMAPE·macro·share·JS, bootstrap 성능 결과도 생성하지 않았다.

## 결과

- `numeric_authorized`: `false`
- `numeric_target_values_parsed`: `0`
- `model_fit_count`: `0`
- `outer_result_rows`: `0`
- `metric_rows`: `0`
- `joint_status`: `BLOCKED_UPSTREAM_AND_NEW_LOCK_REQUIRED`
- `schema_blocked_panels`: `10`

상세 panel key는 `phase290_schema_expansion_spatial.csv`,
`phase290_schema_expansion_industry.csv`, `phase290_schema_expansion_temporal.csv`에
status-only 행으로 기록했다. data 경로는 Git ignore 대상이며 execution manifest에 receipt가
있다.

## 주요 blocker

- Spatial GRVA는 official parent가 아니라 visible-child 조건이며 suppression·stable boundary가
  닫히지 않았다. EMD/구 ZIP은 archive를 열지 않는 현재 lock에서 내부 key closure가 불가하다.
- MMS raw provider/recursive digest와 processed derivative lineage는 분리 검증했다. 다만 explicit
  same-universe parent, official child universe, `X` suppression, 2024 KSIC correspondence는
  닫히지 않았다. legacy16은 사용하지 않았다.
- Temporal canonical source path와 file hash는 검증했지만 workbook 내부를 열지 않았으므로 same-concept annual
  parent, complete quarter universe, external indicator release provenance가 닫히지 않았다.
- 이 section의 schema gate 자체는 numeric BLOCKED다. 이후 Sol Delta Lock 2가 별도 hash gate로
  temporal route 하나만 제한 승인했으며 spatial·industry와 모든 dependent joint는 계속 차단된다.

## Synthetic implementation

T0 proportional Denton, T1 additive Denton, T2 Chow–Lin, T3 Fernández, T4 Denton+log-ratio
correction과 simplex/log-ratio, metric utilities, paired block bootstrap, alias, lag-descendant
purge, dependency propagation은 synthetic fixture에만 구현·시험한다. 이 구현 receipt는 official
panel numeric authorization이 아니다.

## Delta lock 필요조건

각 axis의 expanded official key/universe, suppression, parent, code/boundary, physical provenance,
fold hash가 독립 verifier를 통과하고 Sol이 별도 delta lock으로 numeric gate를 명시적으로 열기
전까지 wrapper는 status-only fail-closed다. Joint는 axis PASS 뒤에도 새 preregistration이 필요하다.
