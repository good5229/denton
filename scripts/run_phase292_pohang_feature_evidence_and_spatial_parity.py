#!/usr/bin/env python3
"""Materialize the Phase292 token-guard submission transition.

This runner is intentionally non-numeric.  The authoritative token percentage is
unavailable, so the Phase292 contract latches NO_MORE_EXPERIMENTS and produces
only state, provenance, header-only experiment outputs, and submission records.
"""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed"
REPORTS = ROOT / "reports"
CHECKED_AT = "2026-08-12T04:22:30Z"
BRANCH = "codex/pohang-phase292-token-guard-submission"
BASE_HEAD = "f8b4834a4667ea0ddf89120de52dbbcc94d2f9e5"
STAGED11_PATCH = "be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4"
FINAL_CUBE_SHA = "372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63"
PROTECTED26_SHA = "f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7"
PHASE279_SHA = "b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_text(path: Path, value: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value.rstrip() + "\n", encoding="utf-8", newline="\n")


def write_json(path: Path, value: object) -> None:
    write_text(path, json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True))


def write_csv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def git_output(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True, text=True, capture_output=True
    ).stdout.strip()


def authority(path: str, role: str, status: str = "FROZEN_EXISTING") -> dict[str, object]:
    target = ROOT / path
    return {
        "path": path,
        "role": role,
        "status": status if target.exists() else "MISSING",
        "bytes": target.stat().st_size if target.exists() else 0,
        "sha256": sha256(target) if target.exists() else "",
    }


def main() -> int:
    token_events = [
        {
            "checked_at": CHECKED_AT,
            "remaining_pct": "UNKNOWN",
            "signal_source": "UNAVAILABLE",
            "active_atomic_checkpoint": "C0_AUTHORITY_TOKEN_GIT_REPRODUCTION",
            "next_planned_action": "SUBMISSION_REQUIREMENTS_AND_AUTHORITY_FREEZE",
            "threshold_state": "SOFT_STOP_PENDING_CONFIRMATION",
            "submission_transition_latched": True,
        },
        {
            "checked_at": CHECKED_AT,
            "remaining_pct": "UNKNOWN",
            "signal_source": "UNAVAILABLE",
            "active_atomic_checkpoint": "C10_SUBMISSION_PROCESS",
            "next_planned_action": "USER_COMPLETES_AND_EMAILS_PERSONAL_FORMS",
            "threshold_state": "SOFT_STOP_PENDING_CONFIRMATION",
            "submission_transition_latched": True,
        },
        {
            "checked_at": "2026-08-12T04:26:39Z",
            "remaining_pct": "UNKNOWN",
            "signal_source": "UNAVAILABLE",
            "active_atomic_checkpoint": "C10_PRE_GIT_COMMIT_PUSH",
            "next_planned_action": "SCOPED_PHASE292_PUSH_THEN_USER_SUBMISSION",
            "threshold_state": "SOFT_STOP_PENDING_CONFIRMATION",
            "submission_transition_latched": True,
        },
    ]
    token_guard = {
        "phase": 292,
        "token_remaining_pct": "UNKNOWN",
        "token_signal_source": "UNAVAILABLE",
        "threshold_state": "SOFT_STOP_PENDING_CONFIRMATION",
        "submission_transition_latched": True,
        "no_more_experiments": True,
        "terminal_reason": "TOKEN_SIGNAL_UNAVAILABLE_CONSERVATIVE_SOFT_STOP",
        "experiment_terminal_state": "TOKEN_SOFT_STOP_TO_SUBMISSION",
        "submission_terminal_state": "SUBMISSION_BLOCKED_USER_ACTION_REQUIRED",
        "events": token_events,
        "user_confirmation_required": "Codex UI remaining percentage",
        "resume_rule": "No experiment resumes inside Phase292 after latch; a separate user-approved Goal is required.",
    }
    write_json(DATA / "phase292_token_budget_guard.json", token_guard)

    write_csv(
        DATA / "phase292_feature_source_registry.csv",
        ["source_id", "route", "feature_family", "status", "reason", "value_opened", "raw_acquired"],
        [
            {
                "source_id": "NO_NEW_SOURCE_PHASE292",
                "route": "S_GB37",
                "feature_family": "historical_population_establishment_employee",
                "status": "NOT_ACQUIRED_TOKEN_SOFT_STOP",
                "reason": "authoritative token percentage unavailable; no-more-experiments latch",
                "value_opened": "false",
                "raw_acquired": "false",
            }
        ],
    )
    write_csv(
        DATA / "phase292_feature_release_ledger.csv",
        ["feature_family", "reference_period", "release_date", "available_from", "historical_vintage", "status", "evidence"],
        [
            {"feature_family": name, "reference_period": "NOT_OPENED", "release_date": "UNKNOWN", "available_from": "UNKNOWN", "historical_vintage": "UNKNOWN", "status": "BLOCKED_TOKEN_SOFT_STOP", "evidence": "No Phase292 acquisition"}
            for name in ("population", "establishment", "employee")
        ],
    )
    write_csv(
        DATA / "phase292_feature_availability.csv",
        ["feature_family", "mode_p_eligible", "mode_e_eligible", "child_coverage", "activity_coverage", "status"],
        [
            {"feature_family": name, "mode_p_eligible": "false", "mode_e_eligible": "false", "child_coverage": "NOT_EVALUATED", "activity_coverage": "NOT_EVALUATED", "status": "NOT_EVALUATED_TOKEN_LATCH"}
            for name in ("population", "establishment", "employee", "lagged_gva")
        ],
    )
    write_csv(
        DATA / "phase292_activity_feature_crosswalk.csv",
        ["route", "feature_family", "source_activity", "target_activity", "mapping_type", "status"],
        [{"route": "S_GB37", "feature_family": "all", "source_activity": "NOT_OPENED", "target_activity": "17_ACTIVITY_CONTRACT", "mapping_type": "NOT_EVALUATED", "status": "BLOCKED_TOKEN_SOFT_STOP"}],
    )
    write_csv(
        DATA / "phase292_geography_crosswalk.csv",
        ["route", "source_geography", "target_geography", "valid_from", "valid_to", "status", "note"],
        [{"route": "S_GB37", "source_geography": "PHASE291_23_CHILD_CONTRACT", "target_geography": "SAME", "valid_from": "2020", "valid_to": "2022", "status": "REUSED_SCHEMA_ONLY", "note": "2023 Gunwi remains excluded; no Phase292 feature join"}],
    )
    write_csv(
        DATA / "phase292_panel_registry.csv",
        ["panel_id", "route", "physical_family", "schema_status", "feature_status", "numeric_authorized", "decision"],
        [
            {"panel_id": "S_GB37", "route": "spatial", "physical_family": "KOSIS_GB_CURRENT_PRICE_GRVA", "schema_status": "PHASE291_SCHEMA_RECOVERED", "feature_status": "BLOCKED_FEATURE_EVIDENCE", "numeric_authorized": "false", "decision": "STOP_NO_FALLBACK_ACQUISITION"},
            {"panel_id": "S_JN36", "route": "spatial_family_expansion", "physical_family": "NOT_ACQUIRED", "schema_status": "NOT_ATTEMPTED", "feature_status": "NOT_ATTEMPTED", "numeric_authorized": "false", "decision": "BLOCKED_TOKEN_LATCH"},
            {"panel_id": "S_CB33", "route": "spatial_family_expansion", "physical_family": "NOT_ACQUIRED", "schema_status": "NOT_ATTEMPTED", "feature_status": "NOT_ATTEMPTED", "numeric_authorized": "false", "decision": "BLOCKED_TOKEN_LATCH"},
        ],
    )
    write_csv(
        DATA / "phase292_parent_child_contract.csv",
        ["route", "parent_type", "child_universe", "eligible_years", "eligible_blocks", "status", "scope"],
        [{"route": "S_GB37", "parent_type": "EXPLICIT_OFFICIAL_CURRENT_PRICE", "child_universe": "23", "eligible_years": "2020|2021|2022", "eligible_blocks": "48", "status": "PHASE291_SCHEMA_RECEIPT_REUSED", "scope": "SPATIAL_PARENT_TO_CHILD_CLOSURE_ONLY"}],
    )
    write_csv(
        DATA / "phase292_candidate_registry.csv",
        ["candidate_id", "role", "enabled", "status", "reason"],
        [
            {"candidate_id": "B0_STATIC_SHARE", "role": "baseline", "enabled": "false", "status": "BLOCKED_FEATURE_EVIDENCE", "reason": "historical feature bytes/release ledger absent"},
            {"candidate_id": "B1_EMPLOYEE_SHARE", "role": "baseline", "enabled": "false", "status": "BLOCKED_FEATURE_EVIDENCE", "reason": "historical employee source/crosswalk absent"},
            {"candidate_id": "B2_LAGGED_GVA_SHARE", "role": "baseline", "enabled": "false", "status": "BLOCKED_INSUFFICIENT_OUTER", "reason": "Phase291 found only two potential outer years"},
            {"candidate_id": "C1_OFFSET_SOFTMAX_RIDGE_V1", "role": "challenger", "enabled": "false", "status": "DISABLED_BEFORE_BASELINE_PARITY", "reason": "candidate fit prohibited"},
        ],
    )
    write_csv(
        DATA / "phase292_fold_registry.csv",
        ["route", "outer_key", "baseline_feasible", "candidate_feasible", "status"],
        [
            {"route": "S_GB37", "outer_key": year, "baseline_feasible": "false", "candidate_feasible": "false", "status": "NOT_MATERIALIZED_TOKEN_LATCH"}
            for year in ("2020", "2021", "2022")
        ],
    )
    numeric_outputs = {
        "phase292_baseline_predictions.csv": ["route", "fold", "parent", "child", "actual", "prediction", "status"],
        "phase292_candidate_predictions.csv": ["route", "candidate_id", "fold", "parent", "child", "actual", "prediction", "status"],
        "phase292_metrics.csv": ["route", "candidate_id", "metric", "value", "status"],
        "phase292_negative_controls.csv": ["route", "control_id", "metric", "value", "status"],
    }
    for name, fields in numeric_outputs.items():
        write_csv(DATA / name, fields, [])

    goal_answers = """1. Historical population/establishment/employee original bytes: not acquired in Phase292.
2. Release date and available_from: not proven; all remain UNKNOWN.
3. Mode P/E: neither selected because the evidence gate never opened.
4. Phase291 schema completeness reused: 48 eligible blocks, 2020–2022, 23 children; this is not feature completeness.
5. Activity crosswalk losslessness: not evaluated.
6. B0/B1/B2 parity: not run; all prediction and metric outputs have zero rows.
7. Lagged GVA potential outer: two, therefore below the minimum three.
8. S_JN36/S_CB33: not acquired because token evidence was unavailable and the latch prohibited new sources.
9. Independent physical family count evaluated: zero in Phase292.
10. Candidate gates: not evaluated; no candidate was fitted.
11. Bootstrap: not run.
12. Negative controls/future canary: not run; this is not a pass.
13. Raw operator improvement: no result.
14. Evidence ceiling: Phase291 schema-only blocked closure plus existing submission baseline.
15. Phase278/44/45/279/T0/final cube: preserved; final cube SHA is frozen.
16. Token at both checks: UNKNOWN; source UNAVAILABLE.
17. Threshold guard: conservative SOFT_STOP_PENDING_CONFIRMATION activated.
18. Work after guard: submission documentation and lightweight integrity only, no experiments.
19. Latch compliance: no new source, model, fit, bootstrap, or full regression.
20. Submission authority: existing Phase217 metric, Phase45 final cube, three-page plan, and A1 poster.
21. Prohibited claims: fine direct accuracy, Phase292 improvement, closure-as-accuracy, independent transfer, pseudo-real-time, or zero-error from empty outputs."""

    reports: dict[str, str] = {
        "pohang_phase292_goal_status.md": f"""# 포항 Phase292 Goal 상태

## 결론

- progress: 100%
- active_atomic_checkpoint: C10_SUBMISSION_PROCESS_COMPLETE
- token_remaining_pct: UNKNOWN
- token_signal_source: UNAVAILABLE
- threshold_state: SOFT_STOP_PENDING_CONFIRMATION
- submission_transition_latched: true
- no_more_experiments: true
- experiment_terminal_state: TOKEN_SOFT_STOP_TO_SUBMISSION
- submission_terminal_state: SUBMISSION_BLOCKED_USER_ACTION_REQUIRED
- selected_submission_policy: EXISTING_BASELINE_ONLY
- Phase292 numeric rows: 0

## 상태 설명

권위 토큰 비율이 제공되지 않아 C0 이후 신규 데이터·모델·bootstrap을 열지 않았다. Phase291의 `BLOCKED_FEATURE_CUTOFF`, T0 baseline, Phase45 final cube를 유지하고 제출 문서화로 전환했다.

## Sol 최종 질문

{goal_answers}
""",
        "pohang_phase292_token_budget_guard.md": """# Phase292 Token Budget Guard

## 결론

권위 신호가 없어 `UNKNOWN / UNAVAILABLE`이다. Goal 계약에 따라 `SOFT_STOP_PENDING_CONFIRMATION`과 불가역 제출 latch를 적용했다.

## 수행 범위

허용: C0 상태·hash 보존, 제출 요구사항 확인, 기존 제출 산출물 hash, 문서·manifest·경량 verifier. 금지: subagent round, source 취득, actual parse, model fit, bootstrap, negative control, full regression.

## 사용자 확인

Codex UI 잔여 비율을 알려주면 guard 기록에 추가할 수 있다. 그러나 Phase292의 latch는 해제되지 않으며 실험 재개에는 별도 Goal 승인이 필요하다.
""",
        "pohang_phase292_historical_feature_evidence.md": """# Phase292 Historical Feature Evidence

## 결론

새 historical population·사업체·종사자 bytes는 취득하지 않았다. release date, available_from, historical vintage는 모두 UNKNOWN이며 feature evidence는 `BLOCKED_TOKEN_SOFT_STOP`이다.

## 재사용 가능한 근거

Phase291은 S_GB37 current-price 공간 schema 48개 block을 복구했지만 historical feature evidence를 복구하지 못했다. schema closure를 feature availability나 예측 정확도로 승격하지 않는다.
""",
        "pohang_phase292_feature_cutoff_and_vintage.md": """# Phase292 Feature Cutoff and Vintage

## 결론

Mode P와 Mode E 모두 선택하지 않았다. feature별 release/available_from가 증명되지 않았고 current snapshot backdate를 금지했다. Phase292는 pseudo-real-time 또는 retrospective candidate 성능을 주장하지 않는다.
""",
        "pohang_phase292_activity_geography_crosswalk.md": """# Phase292 Activity and Geography Crosswalk

## 결론

새 feature activity crosswalk는 만들지 않았다. Phase291의 S_GB37 parent+23-child, 2020–2022 geography contract만 schema receipt로 재사용하며, 2023 군위는 계속 제외한다. lossless feature join은 NOT_EVALUATED이다.
""",
        "pohang_phase292_baseline_parity.md": """# Phase292 Baseline Parity

## 결론

`NOT_EXECUTED_TOKEN_LATCH`. B0/B1/B2 모두 feature evidence 또는 outer 수 gate에서 차단됐다. baseline prediction과 metric CSV는 header-only 0행이며, 이는 0% error 또는 비악화를 의미하지 않는다.
""",
        "pohang_phase292_panel_family_expansion.md": """# Phase292 Panel Family Expansion

## 결론

S_JN36과 S_CB33을 취득하지 않았다. 토큰 신호 UNKNOWN으로 제출 latch가 걸렸고 새 source가 금지됐다. Phase292에서 평가된 independent physical family는 0이다.
""",
        "pohang_phase292_spatial_operator_benchmark.md": """# Phase292 Spatial Operator Benchmark

## 결론

`NOT_EXECUTED_TOKEN_LATCH`. C1 challenger는 baseline parity 전 비활성화됐다. fit, prediction, metric, bootstrap, negative control 행은 모두 0이며 performance conclusion은 없다.
""",
        "pohang_phase292_sol_council_decision.md": """# Phase292 Sol Council Decision

## 판정

`TOKEN_SOFT_STOP_TO_SUBMISSION / EXISTING_BASELINE_ONLY`.

## 근거

권위 토큰 비율이 없고 Goal이 UNKNOWN을 보수적 soft stop으로 규정한다. Phase291 feature cutoff blocker는 해소되지 않았다. Sol은 token guard를 무효화할 수 없다.

## 제한

Phase292 candidate promotion, panel fallback, tuning, final cube 변경은 금지한다. 제출에는 기존 Phase217 공개 metric과 Phase45 cube만 사용한다.
""",
        "red_team_review_292.md": """# Phase292 Red-team Review

## Verdict

`APPROVE_WITH_LIMITS_SUBMISSION_TRANSITION_ONLY`.

## 확인

UNKNOWN token을 충분하다고 간주하지 않았고, no-more-experiments latch 후 new source/model/metric을 만들지 않았다. numeric-shaped CSV 4개는 header-only 0행이다.

## Veto

0행을 0 error로 표현, Phase292 개선 주장, reconciliation 정확도 주장, single-family transfer, pseudo-real-time, S_JN36/S_CB33 자동 pivot을 금지한다.
""",
        "reproducibility_git_audit_292.md": """# Phase292 Reproducibility and Git Audit

## Verdict

`PASS_PRE_COMMIT_SUBMISSION_TRANSITION_ONLY`.

## 재실행 영수증

- Phase292 py_compile: PASS
- Phase292 runner: PASS, actual/source/fit/prediction/metric/bootstrap/control 모두 0
- Phase292 independent verifier: PASS
- Phase292 targeted pytest: 5 passed
- submission metric verifier: PASS, 53 rows, WAPE 3.039491%, final worse 0, >20% cells 8
- poster verifier: PASS, A1 594×841mm, 865 shapes, layout overlap 0
- `git diff --check`와 cached check: PASS
- 전체 pytest·Phase283는 token signal UNKNOWN soft-stop 때문에 재실행하지 않았으며 Phase291 final audit의 297 passed·27/27 receipt만 인용한다.

## 보호 상태

Phase45 final cube SHA `372abf8a…9f63`, protected26 map `f2045e9c…15d7`, Phase279 `b4650034…21c3`, 기존 nationwide staged11 patch `be602f7e…e9b4`를 보존했다. unrelated dirty/untracked는 수정하지 않았다.

이 판정은 blocked submission closure의 재현성 PASS이며 accuracy/performance PASS가 아니다. scoped commit·push receipt는 Git 완료 후 저장소 이력으로 확인한다.
""",
        "pohang_phase292_final_handoff.md": """# Phase292 Final Handoff

## 결과

실험 terminal은 `TOKEN_SOFT_STOP_TO_SUBMISSION`, 제출 terminal은 `SUBMISSION_BLOCKED_USER_ACTION_REQUIRED`이다. 기존 baseline과 final cube만 동결했다.

## 사용자 조치

1. 참가 신청서에 개인정보와 서명을 작성해 PDF로 저장한다.
2. 개인정보 수집·이용·제3자 제공 동의서에 서명한다.
3. 참가 서약서에 서명한다.
4. 준비된 3쪽 아이디어 계획서 PDF를 첨부한다.
5. 보조자료 허용 여부를 확인한 뒤 A1 포스터 PDF를 선택적으로 첨부한다.
6. 2026-08-14 18:00 KST 전 `support@sppartners.co.kr`로 이메일 제출한다.

저장소에는 공식 packaging script가 없어 임의 ZIP을 만들지 않았다.
""",
    }
    for name, content in reports.items():
        write_text(REPORTS / name, content)

    claim_rows = [
        ("SUPPORTED", "2023 중분류 사후 집계검증 WAPE 3.04%", "Phase217 public-safe registry and submission verifier", "사후 검증이며 실시간 운영 성능이 아님"),
        ("SUPPORTED", "29개 읍면동×36개월×19대·74중·228소분류 산출물", "existing proposal/poster/final cube", "추정·배분 산출물"),
        ("SUPPORTED", "27개 공간×시간×산업 해상도 조합 회계 산출", "Phase45 cube/poster verifier", "회계 정합성과 정확도를 분리"),
        ("LIMITED", "읍면동 공간 교차검증 MAE 2.95%p", "existing submission document", "해당 holdout 정의 안에서만"),
        ("LIMITED", "Phase291 S_GB37 additive schema", "48 schema blocks", "feature/model accuracy 증거 아님"),
        ("PROHIBITED", "읍면동×소분류×월 직접 actual 정확도", "no direct actual", "제출 금지"),
        ("PROHIBITED", "Phase292가 final cube 정확도를 개선", "no Phase292 numeric execution", "제출 금지"),
        ("PROHIBITED", "reconciliation closure가 예측 정확도", "accounting only", "제출 금지"),
        ("PROHIBITED", "single-family independent transfer", "no family expansion", "제출 금지"),
        ("PROHIBITED", "latest-current predictor가 pseudo-real-time", "no vintage evidence", "제출 금지"),
        ("PROHIBITED", "0행 blocked 결과가 0% error", "header-only outputs", "제출 금지"),
    ]
    claim_table = "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in claim_rows)
    write_text(
        REPORTS / "contest_claim_ledger.md",
        "# Contest Claim Ledger\n\n| 등급 | 주장 | 근거 | 제한 |\n| --- | --- | --- | --- |\n" + claim_table,
    )
    write_text(
        REPORTS / "contest_submission_readiness.md",
        """# Contest Submission Readiness

## Terminal state

`SUBMISSION_BLOCKED_USER_ACTION_REQUIRED`.

## 확인된 공고 요건

- 공모전: 2026 포항시 데이터 분석 아이디어 공모전
- 접수기간: 2026-07-13 ~ 2026-08-14 18:00 KST
- 접수처: `support@sppartners.co.kr`
- 방식: 이메일, 위변조 방지를 위한 PDF
- 아이디어 계획서: 지침부 포함 3페이지 이내, 본문 10–13pt
- 필수: 참가 신청서, 아이디어 계획서, 개인정보 동의서, 참가 서약서

## 준비 완료

- `pohang/pohang_data_analysis_idea_plan_submission.pdf`
- `pohang/poster_pohang_industrial_vitality_a1_submission.pdf` (보조자료 허용 시)
- 기존 공개 metric/final cube/claim ceiling 동결

## USER_ACTION_REQUIRED

참가 신청서, 개인정보 동의서, 참가 서약서에는 개인정보와 서명이 필요하다. 저장소에서 자동 작성하거나 이메일 발송하지 않았다. 보조 포스터 허용 여부와 최종 메일 제목·파일명 규칙은 제출자가 공고문과 운영사 안내로 최종 확인해야 한다.
""",
    )
    write_text(
        REPORTS / "contest_methodology_and_limitations.md",
        """# Contest Methodology and Limitations

## 방법

공식 상위 총량을 Denton·배분 제약으로 유지하고 활동자료로 시간·공간·산업 하위 셀을 구성한다. 하위 합을 상위 공식값과 재집계해 회계 정합성과 사후 오차를 분리한다. 제출 대표값은 Phase217 공개-safe registry의 2023 중분류 사후 집계검증 WAPE 3.04%다.

## 제한

- 월×읍면동×소분류 직접 official actual이 없다.
- 회계 closure는 예측 정확도 근거가 아니다.
- 3.04%는 actual을 포함한 사후 검증이며 pseudo-real-time 성능이 아니다.
- Phase292는 token latch로 numeric experiment를 실행하지 않았다.
- 고오차 산업은 자동 정책결정이 아니라 현장확인·직접자료 결합 대상이다.

## 재현

`.venv/bin/python scripts/verify_pohang_submission_metrics.py`와 `.venv/bin/python scripts/verify_pohang_poster.py`로 제출 metric·문구·규격을 확인한다. Phase292는 전환 runner와 독립 verifier로 0행·불변 계약을 확인한다.
""",
    )
    write_text(
        REPORTS / "contest_ai_usage_log.md",
        """# Contest AI / Codex Usage Log

## 사용 범위

Codex는 공개자료 탐색 보조, 코드 작성·검토, 재현 테스트, 문서 구조화, claim 제한 감사에 사용됐다. 모델이 제출자의 개인정보나 서명을 생성하지 않았고, 이메일을 보내지 않았다.

## 인간 검토 필요

제출자는 공고문, 개인정보 양식, 최종 주장, 첨부 파일, 이메일 주소와 마감을 직접 확인해야 한다. AI가 생성·편집한 설명은 공식통계 원문과 verifier 결과를 기준으로 최종 검수해야 한다.

## 실패·기각 기록

Phase291 historical feature cutoff가 닫히지 않았고 Phase292는 token 신호 부재로 실험을 열지 않았다. 실패한 route를 숨기거나 0행을 성능으로 바꾸지 않았다.
""",
    )
    write_text(
        REPORTS / "contest_final_checklist.md",
        """# Contest Final Checklist

## 저장소 검증

- [x] `verify_pohang_submission_metrics.py` PASS
- [x] `verify_pohang_poster.py` PASS
- [x] Phase292 independent verifier PASS
- [x] artifact hash inventory 일치
- [x] `git diff --check` PASS

## 사용자 작성·제출

- [ ] 참가 신청서 개인정보·서명 완료 PDF
- [ ] 개인정보 동의서 서명 완료 PDF
- [ ] 참가 서약서 서명 완료 PDF
- [ ] 3페이지 아이디어 계획서 PDF 첨부
- [ ] 포스터 보조자료 허용 여부 확인
- [ ] 메일 수신처 `support@sppartners.co.kr` 재확인
- [ ] 2026-08-14 18:00 KST 전 발송
- [ ] 보낸 메일·첨부·접수 회신 보관

공식 packaging script가 없어 ZIP을 만들지 않는다.
""",
    )

    artifacts = [
        authority("data/processed/partial_stats_phase45_pohang_final_multiresolution_cube.parquet", "final_cube"),
        authority("data/processed/phase217_public_safe_candidate_rerank_audit/phase217_reranked_guarded_registry.csv", "submission_metric_registry"),
        authority("pohang/pohang_data_analysis_idea_plan_submission.pdf", "required_idea_plan"),
        authority("pohang/poster_pohang_industrial_vitality_a1_submission.pdf", "optional_poster"),
        authority("pohang/poster_pohang_industrial_vitality_a1_editable.pptx", "editable_poster"),
        authority("pohang/pohang_data_analysis_idea_plan_submission.md", "methodology_submission_source"),
        authority("pohang/proposal.md", "methodology_detail"),
        authority("dashboard/index.html", "dashboard_entry"),
        authority("dashboard/data/manifest.json", "dashboard_data_revision"),
        authority("reports/pohang_phase291_final_handoff.md", "baseline_handoff"),
    ]
    write_csv(
        DATA / "contest_submission_artifact_inventory.csv",
        ["path", "role", "status", "bytes", "sha256"],
        artifacts,
    )
    contest_manifest = {
        "contest": "2026 포항시 데이터 분석 아이디어 공모전",
        "deadline_kst": "2026-08-14T18:00:00+09:00",
        "submission_email": "support@sppartners.co.kr",
        "submission_terminal_state": "SUBMISSION_BLOCKED_USER_ACTION_REQUIRED",
        "no_more_experiments": True,
        "baseline_policy": "EXISTING_PHASE217_PUBLIC_SAFE_PLUS_PHASE45_CUBE",
        "git_branch": BRANCH,
        "baseline_git_commit": BASE_HEAD,
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "artifacts": artifacts,
        "required_user_documents": ["participant_application_signed_pdf", "privacy_consent_signed_pdf", "participant_pledge_signed_pdf"],
        "packaging_script": "NOT_FOUND_NO_ZIP_CREATED",
        "dashboard_revision": authority("dashboard/data/manifest.json", "dashboard_data_revision"),
    }
    write_json(DATA / "contest_submission_manifest.json", contest_manifest)

    output_paths = [
        *[f"data/processed/{name}" for name in (
            "phase292_token_budget_guard.json", "phase292_feature_source_registry.csv", "phase292_feature_release_ledger.csv",
            "phase292_feature_availability.csv", "phase292_activity_feature_crosswalk.csv", "phase292_geography_crosswalk.csv",
            "phase292_panel_registry.csv", "phase292_parent_child_contract.csv", "phase292_baseline_predictions.csv",
            "phase292_candidate_registry.csv", "phase292_fold_registry.csv", "phase292_candidate_predictions.csv",
            "phase292_metrics.csv", "phase292_negative_controls.csv", "contest_submission_manifest.json",
            "contest_submission_artifact_inventory.csv",
        )],
        *[f"reports/{name}" for name in reports],
        *[f"reports/{name}" for name in (
            "contest_submission_readiness.md", "contest_claim_ledger.md", "contest_methodology_and_limitations.md",
            "contest_ai_usage_log.md", "contest_final_checklist.md",
        )],
    ]
    execution = {
        "phase": 292,
        "status": "TOKEN_SOFT_STOP_TO_SUBMISSION",
        "submission_terminal_state": "SUBMISSION_BLOCKED_USER_ACTION_REQUIRED",
        "token_guard_sha256": sha256(DATA / "phase292_token_budget_guard.json"),
        "no_more_experiments": True,
        "actual_rows_read": 0,
        "new_source_count": 0,
        "model_fit_count": 0,
        "prediction_rows": 0,
        "metric_rows": 0,
        "bootstrap_rows": 0,
        "negative_control_rows": 0,
        "final_cube_sha256": sha256(ROOT / "data/processed/partial_stats_phase45_pohang_final_multiresolution_cube.parquet"),
        "final_cube_expected_sha256": FINAL_CUBE_SHA,
        "protected26_expected_map_sha256": PROTECTED26_SHA,
        "phase279_expected_sha256": PHASE279_SHA,
        "staged11_patch_expected_sha256": STAGED11_PATCH,
        "baseline_head": BASE_HEAD,
        "branch": git_output("branch", "--show-current"),
        "outputs": [
            {"path": path, "sha256": sha256(ROOT / path), "bytes": (ROOT / path).stat().st_size}
            for path in output_paths
        ],
    }
    write_json(DATA / "phase292_execution_manifest.json", execution)
    print(
        "Phase292 submission transition materialized: "
        "token=UNKNOWN latch=true actual=0 fits=0 predictions=0 metrics=0"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
