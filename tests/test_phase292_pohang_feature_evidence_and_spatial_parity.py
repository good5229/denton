from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed"


def csv_rows(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_token_unknown_latches_submission() -> None:
    value = json.loads((DATA / "phase292_token_budget_guard.json").read_text(encoding="utf-8"))
    assert value["token_remaining_pct"] == "UNKNOWN"
    assert value["token_signal_source"] == "UNAVAILABLE"
    assert value["submission_transition_latched"] is True
    assert value["no_more_experiments"] is True


def test_numeric_outputs_are_header_only() -> None:
    for name in (
        "phase292_baseline_predictions.csv",
        "phase292_candidate_predictions.csv",
        "phase292_metrics.csv",
        "phase292_negative_controls.csv",
    ):
        assert csv_rows(name) == []


def test_no_candidate_is_enabled() -> None:
    assert all(row["enabled"] == "false" for row in csv_rows("phase292_candidate_registry.csv"))


def test_submission_requires_user_documents() -> None:
    value = json.loads((DATA / "contest_submission_manifest.json").read_text(encoding="utf-8"))
    assert value["submission_terminal_state"] == "SUBMISSION_BLOCKED_USER_ACTION_REQUIRED"
    assert len(value["required_user_documents"]) == 3


def test_execution_is_non_numeric() -> None:
    value = json.loads((DATA / "phase292_execution_manifest.json").read_text(encoding="utf-8"))
    assert value["actual_rows_read"] == 0
    assert value["model_fit_count"] == 0
    assert value["metric_rows"] == 0
