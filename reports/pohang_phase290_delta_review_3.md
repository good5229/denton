# 포항 Phase290 Delta3 — mutable goal-status role split

`reports/pohang_phase290_goal_status.md`는 최종 Sol 진행에 따라 바뀌는 상태 문서이므로 immutable
preregistration authority에서 제외했다. Lock 당시 SHA-256
`668ac0735257ed4ccaa5f96dfde78836f6d0c663afb12cf91853ea63b2c52b46`는
`baseline_lock_receipt`로 보존하고, 현재 SHA-256은 execution manifest가 실행 시점에 관측한다.

- previous semantic: `597b36dd79cf66318e85b2bbdb7089f8924d489fb5b9f394a85c0d4ccbeb80a8`
- Delta3 semantic: `aa95d4aba1b6fa7ca8ae7d133f3a060a9845472ce3e6ee75d03eaab08a186e2d`
- candidate/grid/fold/metric/result 변경: `false`
- claim contract, registries, council, preregistration authority: immutable 유지
- current Sol/final/red-team/repro: benchmark runner output-hash 대상 아님

이 변경은 finalization manifest의 역할 분류 오류만 수정하며 성능 결론을 바꾸지 않는다.
