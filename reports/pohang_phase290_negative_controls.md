# 포항 Phase290 negative controls — Loop 2

모든 control은 실행 또는 명시적 rejection path를 통과했으며 candidate 선택에는 포함하지 않았다.

- `baseline_reconstruction`: `PASS`; veto=`false`
- `target_shuffle`: `PASS`; veto=`false`
- `quarter_permutation`: `PASS`; veto=`false`
- `t_plus_1_rejection`: `PASS`; veto=`false`
- `target_region_exclusion_canary`: `PASS`; veto=`false`
- `noise_feature`: `PASS`; veto=`false`
- `feature_removal`: `PASS`; veto=`false`
- `reconciliation_ablation`: `PASS`; veto=`false`
- `alias_collapse`: `PASS`; veto=`false`

Full co-gate를 control이 통과해 후보가 되는 경로는 없다. Veto 발생 시 temporal grade는 자동 D/U다.
