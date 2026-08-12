from __future__ import annotations

import csv
import importlib.util
import json
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
RUNNER_PATH = ROOT / "scripts" / "run_phase291_pohang_additive_axis_recovery.py"
VERIFIER_PATH = ROOT / "scripts" / "verify_phase291_pohang_additive_axis_recovery.py"
SPEC = importlib.util.spec_from_file_location("phase291_final_runner", RUNNER_PATH)
assert SPEC and SPEC.loader
runner = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = runner
SPEC.loader.exec_module(runner)


def test_sol_authority_is_fail_closed() -> None:
    authority = json.loads((ROOT / "data" / "processed" / "phase291_route_lock_manifest.json").read_text(encoding="utf-8"))
    assert authority["verdict"] == "BLOCK_ALL_NUMERIC_ROUTES"
    assert authority["numeric_target_open_authorized"] is False
    assert authority["model_fit_authorized"] is False
    assert authority["prediction_authorized"] is False
    assert authority["performance_metric_authorized"] is False
    assert authority["selected_numeric_route"] is None
    assert authority["semantic_lock"]["features"]["s0a"]["status"] == "BLOCKED_FEATURE_CUTOFF"
    assert runner.canonical_sha(authority["semantic_lock"]) == authority["semantic_sha256"]


def test_fold_and_candidate_registries_enable_nothing() -> None:
    folds = runner.read_csv(runner.FOLD_REGISTRY)[1]
    candidates = runner.read_csv(runner.CANDIDATE_REGISTRY)[1]
    assert len(folds) == 4
    assert all(row["numeric_common_outer_eligible"] == "False" for row in folds)
    assert len(candidates) == 3
    assert all(row["enabled"] == "False" for row in candidates)
    assert {row["status"] for row in candidates} == {
        "BLOCKED_FEATURE_CUTOFF",
        "BLOCKED_FOLD_FEASIBILITY",
        "BLOCKED_DEPENDENT_BASELINE",
    }


@pytest.mark.parametrize("path,columns", list(runner.OUTPUT_SPECS.items()))
def test_header_only_writer_has_exact_schema(tmp_path: Path, path: Path, columns: tuple[str, ...]) -> None:
    target = tmp_path / path.name
    runner.write_header_only(target, columns)
    with target.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        assert tuple(reader.fieldnames or ()) == columns
        assert list(reader) == []


def test_phase291_owned_path_contract() -> None:
    assert runner.is_phase291_owned("scripts/run_phase291_pohang_additive_axis_recovery.py")
    assert runner.is_phase291_owned("data/processed/phase291_metrics.csv")
    assert not runner.is_phase291_owned("scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py")
    assert not runner.is_phase291_owned("reports/user_unrelated.md")


def test_final_runner_has_no_actual_parser_or_numeric_engine() -> None:
    source = RUNNER_PATH.read_text(encoding="utf-8")
    assert "import run_phase291_schema_acquisition" not in source
    assert "parse_data(" not in source
    assert "wmape(" not in source.lower()
    assert "model.fit" not in source
    assert "HASH_ONLY_NO_PARSE" in source


def test_verifier_is_independent_of_runner_import() -> None:
    source = VERIFIER_PATH.read_text(encoding="utf-8")
    assert "import run_phase291_pohang_additive_axis_recovery" not in source
    assert "from run_phase291_pohang_additive_axis_recovery" not in source
    assert "EXPECTED =" in source
    assert "verify_protection" in source


def test_materialized_manifest_and_outputs_if_present() -> None:
    manifest_path = ROOT / "data" / "processed" / "phase291_execution_manifest.json"
    if not manifest_path.exists():
        pytest.skip("final runner has not materialized outputs")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["terminal_status"] == "BLOCK_ALL_NUMERIC_ROUTES"
    assert manifest["spatial_status"] == "BLOCKED_FEATURE_CUTOFF"
    assert manifest["industry_status"] == "NOT_SELECTED_BY_SOL"
    assert manifest["negative_controls_status"] == "NOT_EXECUTED_NUMERIC_BLOCKED"
    assert manifest["raw_actual_access"] == "HASH_ONLY_NO_PARSE"
    for count in (
        "model_fit_count", "prediction_row_count", "metric_row_count", "size_metric_row_count",
        "bootstrap_row_count", "negative_control_row_count",
    ):
        assert manifest[count] == 0
    for path, columns in runner.OUTPUT_SPECS.items():
        header, rows = runner.read_csv(path)
        assert tuple(header) == columns
        assert rows == []
        assert manifest["outputs"][runner.rel(path)]["sha256"] == runner.sha256_file(path)

