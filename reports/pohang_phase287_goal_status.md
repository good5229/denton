# 포항 Phase287 증거복구·독립검증 Goal 상태

- goal_id: `pohang_phase287_evidence_recovery`
- phase_number: `287`
- objective: Phase286의 fail-closed 결론과 운영 기준선을 보존하면서 Phase52 BuildingHUB pagination을 수정·완전 재수집하고, 독립 outcome·공식 공간귀속·historical vintage를 outcome-blind하게 복구해 단일 route를 사전등록·평가하거나 증거부족을 확정한다.
- bounded_end_states: `validated_and_adoptable`, `validated_limited_candidate`, `validated_rejected`, `blocked_by_missing_outcome`, `blocked_by_missing_spatial_attribution`, `blocked_by_missing_historical_vintage`, `blocked_by_api_or_source_failure`, `data_quality_fix_only`
- current_checkpoint: `완료`
- progress_pct: `100%`
- current_git_branch: `codex/pohang-phase287-evidence-recovery`
- current_head: `cd47e6f47335f0ade72a4be55a0191cd35121b84` (`pushed_evidence_head`; 본 상태마감 문서는 후속 close commit)
- active_agents: `none`
- last_sol_decision: `no-performance-route; DQ-BH52-COMPLETE-REINGESTION approved as data_quality_repair_only`
- last_red_team_status: `Phase287 blocked_by_missing_evidence; BuildingHUB pagination fix approve_with_limits; performance/final cube not approved`

## completed_evidence

- 새 Goal 원문 1,738행을 전부 읽고 bounded 종료상태와 금지사항을 확인했다.
- 실제 branch와 HEAD가 Phase287 예상 기준과 일치함을 확인했다.
- 기존 전국 Phase267/268 staged 변경 11개를 path 목록으로 고정했다.
- Phase287 번호가 현재 저장소 파일명에서 미사용임을 확인했다.
- 상위 `AGENTS.md`를 읽었고 저장소 내부 `docs/index.md`, `.codex/config.toml`, `.codex/agents/`가 없음을 확인했다.
- Phase286 고정 사실: F41 gate FAIL 8/100, F37 mapping 14/14 FAIL, holdout 0, predictions 0행, numeric metric 0, red-team `blocked_by_missing_evidence`, final cube 미연결.
- 폐기 증거: Phase52 포항 73,008건 중 23,276건, 남구 24.46%, 북구 42.47%만 수집돼 기존 F41 7.169%p와 top-project/LOO 수치를 confirmatory evidence에서 제외한다.
- 고정 기준선: Phase44/45 `8.4941%p`, Phase278 `2.8744%p`, Phase279 `8.8019%p`, 회계 최대오차 `4.657e-10` 이하.
- 2026-08-11 12:19:04~12:19:10 KST에 Phase286 ingestion/validation, 성능 파이프라인, 제출지표, Phase283 27/27 회계, 포스터, `git diff --check`를 재실행해 모두 PASS했다.
- Agent A~J Round 0 독립 memo 10개와 outcome·city·source registry 및 preregistration skeleton을 완료했다.
- Outcome registry 11개 source에서 독립 actual `PASS`는 0개이며 공개 KOSIS는 geography 불일치, 경제총조사는 suppression 제한, MDIS/RDC는 기관 확인이 필요한 상태다.
- 정확히 2개 일반구 구조가 확인된 비교 후보는 안양·안산·천안·전주지만 동일 정의의 일반구별 매출표는 아직 확인되지 않았다.
- Phase287 source ledger 33행을 작성하고 로컬 원문 20개의 현재 SHA-256 일치를 확인했다.
- 지정 6개 쌍의 양방향 cross-review 12건을 완료하고 공통 7개 반증항목을 검증했다.
- Sol Round 2는 H1 independent outcome PASS 0개를 확인해 모든 performance route를 무점수 기각하고 Phase52 완전 재수집만 `data_quality_repair_only`로 승인했다.
- Phase287 collector·verifier와 15개 deterministic test를 구현했고 pagination·duplicate·retry·resume·schema·partition·fail-fast 계약이 모두 PASS했다.
- 공식 API run `phase287_buildinghub_20260811T141817`에서 법정동 257개·867페이지·73,008행을 수집했다. 남구 42,910행, 북구 30,098행이며 모든 partition에서 raw rows=stable totalCount=unique PK, missing/duplicate/conflict 0, re-probe stable이다.
- 공식 totalCount↔PK cardinality 의미와 법정동 universe effective date가 미확정이므로 terminal status는 `LIMITED_PK_SEMANTICS`로 유지했다. verifier PASS, protected 26개와 staged 11개 불변이다.
- Phase52 delta A/B/J와 Sol 최종판정을 완료했다. 최종 bounded end state는 `data_quality_fix_only`, performance는 `blocked_by_missing_outcome`, `final_cube=false`다.
- Outcome availability audit와 `DRAFT_NOT_SENT` MDIS/RDC schema-only request spec을 완성했다.
- Fail-closed 독립평가 runner/verifier를 실행해 holdout 0, predictions 0행, numeric metrics 0, route pivot false를 확인했다.
- 최종 red-team은 동결 universe 257/257, collection page 862+support probe 5, raw/global-unique PK 73,008, cross-partition PK 0을 독립 재계산하고 `blocked_by_missing_evidence`로 판정했다. 현재 수집 fix만 절차적으로 제한 승인했으며 performance와 final cube는 불승인했다.
- 재현성·회계·Git 감사는 pagination test 15개, 전체 pytest 188개, 모든 verifier, Phase283 회계 27/27, poster, protected 26개와 staged 11개 불변을 확인해 PASS했다. Phase287 성능은 별도로 NOT_ESTIMABLE이다.
- red-team 지적을 반영해 BuildingHUB verifier가 raw JSON에서 universe set, response metadata, schema, PK, query-item 행정코드, cross-partition overlap과 `totArea` 유효성을 직접 재계산하도록 보강했다. 73,008행/PK, overlap 0, area positive 64,950·zero 8,058·missing 0으로 PASS했다.
- `reports/pohang_next_experiment_handoff_phase287.md`에 MDIS/RDC schema-only 문의를 다음 단일 아이디어로 고정하고 재개 hard gate와 실행 프롬프트를 작성했다.
- Phase287를 5개 scoped commit으로 분리해 `origin/codex/pohang-phase287-evidence-recovery`에 push했고, 각 commit 뒤 기존 전국 staged 11개가 정확히 보존됨을 확인했다.

## open_blockers

- 포항·비교도시의 독립 일반구×KSIC 중분류×연간 매출 actual availability PASS가 0개다.
- BuildingHUB historical vintage와 F41 수행지 기성액·토목 coverage가 없다.
- F37 시설별 공식 남·북구 service fraction이 없다.
- BuildingHUB 공식 `totalCount`↔PK cardinality 의미와 법정동 universe effective date가 미확정이다.
- 현재 작업트리에 전국 staged 11개 및 기존 unrelated 변경이 있어 모든 Phase287 Git 작업은 명시적 pathspec을 사용해야 한다.

## frozen_decisions

1. 2024 포항 F41/F37 actual은 discovery이며 route·candidate·window·weight 선택에 사용하지 않는다.
2. Phase52 완전 재수집 후 기존 F41 값과의 비교는 data-quality 영향감사일 뿐 성능 채택 근거가 아니다.
3. current snapshot은 historical vintage가 아니다.
4. 사업체 소재지 매출과 수행지·시설·서비스권역 activity를 동일 estimand로 간주하지 않는다.
5. hard gate를 모두 통과한 route 하나만 실행하며 평가 실패 후 다른 route로 pivot하지 않는다.
6. 독립 actual이 0이면 numeric prediction·metric을 만들지 않는다.
7. 명시적 채택 gate 전까지 Phase279와 final cube를 변경하지 않는다.
8. 기존 전국 staged 11개를 수정·unstage·commit하지 않는다.

## next_single_action

Goal 내부 필수작업은 완료했다. 다음 외부 단일 행동은 사용자 또는 담당자가 `DRAFT_NOT_SENT` MDIS/RDC schema-only 문의를 승인·발송하는 것이다. 서면 H1 PASS 전에는 성능 실험을 재개하지 않는다.

## progress_log

| checkpoint | 누적 목표 | 상태 | 근거 |
| --- | ---: | --- | --- |
| 저장소·Git·기존 결과 재현 | 8% | 완료 | 12:19 KST 전체 기준선·회계·poster·diff-check PASS |
| Agent Round 0 독립상황감사 | 15% | 완료 | A~J memo 10개와 registry 3개·prereg skeleton 완료 |
| Phase52 코드 수정·단위테스트 | 27% | 완료 | 15 tests·py_compile·diff-check PASS |
| Phase52 완전 재수집·coverage 감사 | 40% | 완료 | 257 partitions·867 pages·73,008 raw rows, verifier PASS, terminal LIMITED |
| 독립 actual·공간귀속 source registry | 55% | 완료 | H1 PASS=0, outcome audit·request spec 완료 |
| proposal·cross-review·Sol route lock | 67% | 완료 | no-performance-route, data_quality_fix_only |
| outcome-blind preregistration | 75% | 완료 | skeleton NOT_LOCKED, H1 FAIL 시 numeric 금지 계약 |
| 선택 경로 평가 또는 fail-closed | 88% | 완료 | holdout 0·prediction 0·numeric metric 0, verifier PASS |
| red-team·회계·재현성 | 96% | 완료 | red-team 기록, 재현성·회계·Git PASS, 성능 NOT_ESTIMABLE |
| 최종 handoff·Git | 100% | 완료 | scoped commits 및 원격 branch push, 기존 staged 11 보존 |
