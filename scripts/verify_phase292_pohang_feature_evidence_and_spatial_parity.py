#!/usr/bin/env python3
"""Independent fail-closed verifier for the Phase292 submission transition."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed"
REPORTS = ROOT / "reports"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    token = json.loads((DATA / "phase292_token_budget_guard.json").read_text(encoding="utf-8"))
    assert token["token_remaining_pct"] == "UNKNOWN"
    assert token["token_signal_source"] == "UNAVAILABLE"
    assert token["threshold_state"] == "SOFT_STOP_PENDING_CONFIRMATION"
    assert token["submission_transition_latched"] is True
    assert token["no_more_experiments"] is True

    execution = json.loads((DATA / "phase292_execution_manifest.json").read_text(encoding="utf-8"))
    assert execution["status"] == "TOKEN_SOFT_STOP_TO_SUBMISSION"
    assert execution["submission_terminal_state"] == "SUBMISSION_BLOCKED_USER_ACTION_REQUIRED"
    for key in ("actual_rows_read", "new_source_count", "model_fit_count", "prediction_rows", "metric_rows", "bootstrap_rows", "negative_control_rows"):
        assert execution[key] == 0, (key, execution[key])
    assert execution["final_cube_sha256"] == "372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63"
    assert execution["final_cube_sha256"] == execution["final_cube_expected_sha256"]
    assert execution["token_guard_sha256"] == sha256(DATA / "phase292_token_budget_guard.json")
    for item in execution["outputs"]:
        target = ROOT / item["path"]
        assert target.is_file(), item["path"]
        assert sha256(target) == item["sha256"], item["path"]
        assert target.stat().st_size == item["bytes"], item["path"]

    for name in ("phase292_baseline_predictions.csv", "phase292_candidate_predictions.csv", "phase292_metrics.csv", "phase292_negative_controls.csv"):
        assert rows(DATA / name) == [], name
    candidates = rows(DATA / "phase292_candidate_registry.csv")
    assert len(candidates) == 4
    assert all(row["enabled"] == "false" for row in candidates)
    panels = rows(DATA / "phase292_panel_registry.csv")
    assert len(panels) == 3
    assert all(row["numeric_authorized"] == "false" for row in panels)

    contest = json.loads((DATA / "contest_submission_manifest.json").read_text(encoding="utf-8"))
    assert contest["submission_terminal_state"] == "SUBMISSION_BLOCKED_USER_ACTION_REQUIRED"
    assert contest["deadline_kst"] == "2026-08-14T18:00:00+09:00"
    assert contest["submission_email"] == "support@sppartners.co.kr"
    assert contest["packaging_script"] == "NOT_FOUND_NO_ZIP_CREATED"
    for item in contest["artifacts"]:
        target = ROOT / item["path"]
        assert target.is_file(), item["path"]
        assert sha256(target) == item["sha256"], item["path"]

    claims = (REPORTS / "contest_claim_ledger.md").read_text(encoding="utf-8")
    for phrase in ("SUPPORTED", "LIMITED", "PROHIBITED", "0행 blocked 결과가 0% error"):
        assert phrase in claims
    status = (REPORTS / "pohang_phase292_goal_status.md").read_text(encoding="utf-8")
    assert "TOKEN_SOFT_STOP_TO_SUBMISSION" in status
    assert "SUBMISSION_BLOCKED_USER_ACTION_REQUIRED" in status
    assert "Phase292 numeric rows: 0" in status

    staged = subprocess.run(
        ["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True, check=True, capture_output=True
    ).stdout.splitlines()
    frozen = {
        "nationwide/active_goal_2015_2025_collection_and_validation_status.md",
        "nationwide/active_goal_requirement_audit_2015_2025.md",
        "nationwide/collect_phase267_mof_port_cargo_nationwide.py",
        "nationwide/data_sources_and_release_cycles.md",
        "nationwide/run_active_goal_requirement_audit_2015_2025.py",
        "nationwide/run_phase268_port_cargo_transport_gate.py",
        "nationwide/run_source_coverage_audit_2015_2025.py",
        "nationwide/source_coverage_audit_2015_2025.md",
        "reports/partial_statistics_estimation_phase257_pps_api_smoke.md",
        "reports/partial_statistics_estimation_phase267_mof_port_cargo_nationwide.md",
        "reports/partial_statistics_estimation_phase268_port_cargo_transport_gate.md",
    }
    staged_set = set(staged)
    assert frozen <= staged_set, sorted(frozen - staged_set)
    extras = staged_set - frozen
    allowed_exact = {
        "docs/dev-wiki/log.md",
        "scripts/run_phase292_pohang_feature_evidence_and_spatial_parity.py",
        "scripts/verify_phase292_pohang_feature_evidence_and_spatial_parity.py",
        "tests/test_phase292_pohang_feature_evidence_and_spatial_parity.py",
    }
    assert all(
        path in allowed_exact
        or path.startswith("reports/pohang_phase292_")
        or path in {"reports/red_team_review_292.md", "reports/reproducibility_git_audit_292.md"}
        or path.startswith("reports/contest_")
        or path.startswith("data/processed/phase292_")
        or path.startswith("data/processed/contest_submission_")
        for path in extras
    ), sorted(extras)
    print("Phase292 independent verification: PASS token=UNKNOWN latch=true numeric_rows=0 submission=user_action_required")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
