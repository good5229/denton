# 포항 Phase290 Delta Review 1 — schema/provenance bugfix

## 허용 범위

이 변경은 Sol Lock 1의 schema/code bugfix만 반영한다. Candidate, grid, fold, feature,
promotion threshold는 변경하지 않았고 actual row, official model fit, outer result, metric을
열거나 생성하지 않았다. Numeric authorization은 계속 `false`다.

## Amendment

- Preregistration semantic hash는
  `a43272df27c07f291db755e09c8d4c439ae87da4631e076b8bedf6a83b9e9154`에서
  `490286a7e4c18338a80677bda03ee13b6e7303d476e0cd3e5f423d2f5fc39294`로 변경했다.
- Append-only record는
  `data/processed/phase290_preregistration_amendment_log.jsonl`에 보존한다.

## Canonical temporal source

`PF_MODS_QUARTERLY_GRDP`의 존재하지 않는 영문 alias를 제거하고 panel registry와 같은 실제
relative path `data/raw/sido_quarterly/2026년_1분기_실질_지역내총생산(잠정).xlsx`로 통일했다.
파일 SHA-256 `5b129a6b4fad128a48cb8a0a98ad27d6278573ca908405d5908fb32b41bc29c7`은
그 경로의 bytes와 일치한다. Basename 번역이나 fallback alias는 허용하지 않는다.

## MMS raw/processed lineage

`data/raw/expanded_manufacturing_sigungu_by_code/`의 933개 provider file을 archive/parser 없이
byte hash로 재계산했다.

- direct provider digest: `91d4f82ce3eb72f4350bcff4d5d7928ba7becba786acea83c81365de1b14ead4`
- recursive relative-path digest: `9475c74e502f18c1968ac0de6758d04005ca8306ce9e7ef58be094af4c766feb`
- processed derivative: `data/processed/expanded_manufacturing_sigungu_ksic.csv`
- processed SHA-256: `f19c4920d0b2b17f62e7e432a59aee24781bc506320b3965f1f863c6f2840d41`

`f19c…`를 raw directory digest로 사용하지 않고 processed lineage로 분리했다. 이 provenance
수정은 explicit parent, official child universe, `X` suppression, 2024 KSIC bridge 또는 common
fold gate를 통과시키지 않는다.

## Verifier와 synthetic tests

Verifier는 runner import 없이 frozen schema, physical path/digest, status-row identity,
preregistration semantic/output/input hash, forbidden artifact, protected26/P0/P1/staged11를
독립 재계산한다. T2/T3 tests는 design span 밖의 residual을 가진 fixture, rho별 path 차이,
Fernández random-walk covariance 차이, rank-deficient design과 annual constraint를 독립 oracle로
검사한다.

## 판정

- schema/provenance delta: `PASS_VERIFIED_SCHEMA_ONLY`
- spatial numeric: `BLOCKED`
- industry numeric: `BLOCKED`
- temporal numeric: `BLOCKED`
- transfer/joint: `BLOCKED`
- clean/fine/5%/shadow/final claim: `NO_GO`

이 Delta가 통과해도 parent/universe/suppression/mapping/vintage/common-fold를 여는 별도 Sol
Delta Lock 없이는 어떤 official actual/model/metric도 실행할 수 없다.
