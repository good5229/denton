from __future__ import annotations

import csv
import importlib.util
import json
import math
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "scripts" / "run_phase289_multiresolution_analog_validation.py"
SPEC = importlib.util.spec_from_file_location("phase289_blocked_test_contract", MODULE)
assert SPEC and SPEC.loader
m = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = m
SPEC.loader.exec_module(m)


def test_sol_and_metadata_input_hashes_are_frozen():
    for path, expected in m.INPUT_SHA256.items():
        assert path.is_file()
        assert m.sha256_file(path) == expected
    sol = m.SOL_REPORT.read_text(encoding="utf-8")
    assert "**`BLOCKED_BY_MISSING_UPPER_ACTUAL`**" in sol
    assert "selected_spatial_route=NONE" in sol
    assert "selected_temporal_route=NONE" in sol
    assert "selected_industry_route=NONE" in sol
    assert "selected_joint_route=NONE" in sol


def test_bounded_semantic_contract_has_no_performance_execution():
    contract = m.stable_semantic_contract()
    assert contract["bounded_state"] == "blocked_by_missing_upper_actual"
    assert contract["selected_routes"] == {
        "spatial": "NONE", "industry": "NONE", "temporal": "NONE", "joint": "NONE",
    }
    assert contract["hard_gate_eligible_routes"] == 0
    assert contract["clean_independent_clusters"] == 0
    assert contract["preregistration_created"] is False
    assert contract["model_trained"] is False
    assert contract["metric_created"] is False
    assert contract["five_percent_claim_created"] is False
    assert contract["shadow_cube_created"] is False
    assert contract["final_cube_modified"] is False
    assert contract["Phase279_modified"] is False


def test_preregistration_model_metric_shadow_artifacts_are_absent():
    for path in (*m.PREREGISTRATION_PATHS, *m.FORBIDDEN_RUNTIME_ARTIFACTS):
        assert not path.exists(), path


def test_wmape_hand_calculation_and_units():
    assert m.wmape_pct([100.0, 300.0], [90.0, 330.0]) == pytest.approx(10.0)
    assert m.wmape_pct([-100.0, 100.0], [-90.0, 90.0]) == pytest.approx(10.0)


def test_wmape_zero_denominator_returns_nan():
    assert math.isnan(m.wmape_pct([0.0, 0.0], [1.0, -1.0]))


def test_wmape_rejects_shape_and_nonfinite_inputs():
    with pytest.raises(m.ContractError, match="equal length"):
        m.wmape_pct([1.0], [1.0, 2.0])
    with pytest.raises(m.ContractError, match="finite"):
        m.wmape_pct([math.nan], [0.0])


def test_improvement_hand_calculation_and_zero_baseline():
    assert m.improvement_pct(10.0, 8.0) == pytest.approx(20.0)
    assert m.improvement_pct(10.0, 12.0) == pytest.approx(-20.0)
    assert math.isnan(m.improvement_pct(0.0, 0.0))


def test_composition_normalization_and_all_zero_fallback():
    shares = m.composition_shares([1.0, 3.0])
    assert shares == pytest.approx((0.25, 0.75))
    assert sum(shares) == pytest.approx(1.0, abs=1e-12)
    fallback = m.composition_shares([0.0, 0.0, 0.0])
    assert fallback == pytest.approx((1 / 3, 1 / 3, 1 / 3))
    assert sum(fallback) == pytest.approx(1.0, abs=1e-12)


def test_composition_rejects_empty_negative_and_nonfinite():
    with pytest.raises(m.ContractError, match="at least one"):
        m.composition_shares([])
    with pytest.raises(m.ContractError, match="nonnegative"):
        m.composition_shares([1.0, -1.0])
    with pytest.raises(m.ContractError, match="finite"):
        m.composition_shares([1.0, math.inf])


def test_reconcile_to_parent_preserves_composition_and_handles_all_zero():
    result = m.reconcile_to_parent([1.0, 3.0], 200.0)
    assert result == pytest.approx((50.0, 150.0))
    m.assert_reconciled(result, 200.0)
    zero_fallback = m.reconcile_to_parent([0.0, 0.0], 100.0)
    assert zero_fallback == pytest.approx((50.0, 50.0))
    m.assert_reconciled(zero_fallback, 100.0)
    assert m.reconcile_to_parent([1.0, 2.0], 0.0) == (0.0, 0.0)


def test_reconciliation_tolerance_contract():
    m.assert_reconciled([40.0, 60.0 + 1e-11], 100.0, tolerance=4.657e-10)
    with pytest.raises(m.ContractError, match="exceeds tolerance"):
        m.assert_reconciled([40.0, 61.0], 100.0, tolerance=4.657e-10)
    with pytest.raises(m.ContractError, match="tolerance"):
        m.assert_reconciled([1.0], 1.0, tolerance=-1.0)


def test_header_only_gate_accepts_exact_schema_and_zero_rows(tmp_path):
    path = tmp_path / "header.csv"
    m.write_csv(path, m.AXIS_COLUMNS, [])
    m.assert_header_only(path, m.AXIS_COLUMNS)
    with path.open(encoding=m.CSV_ENCODING, newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == list(m.AXIS_COLUMNS)
        assert list(reader) == []


def test_header_only_gate_rejects_data_rows_schema_drift_and_forbidden_columns(tmp_path):
    row_path = tmp_path / "row.csv"
    m.write_csv(row_path, m.AXIS_COLUMNS, [{column: "x" for column in m.AXIS_COLUMNS}])
    with pytest.raises(m.ContractError, match="data rows"):
        m.assert_header_only(row_path, m.AXIS_COLUMNS)

    drift_path = tmp_path / "drift.csv"
    m.write_csv(drift_path, ("schema_version", "axis"), [])
    with pytest.raises(m.ContractError, match="schema drift"):
        m.assert_header_only(drift_path, m.AXIS_COLUMNS)

    forbidden_path = tmp_path / "forbidden.csv"
    forbidden_columns = ("schema_version", "actual_value")
    m.write_csv(forbidden_path, forbidden_columns, [])
    with pytest.raises(m.ContractError, match="forbidden result columns"):
        m.assert_header_only(forbidden_path, forbidden_columns)


def test_all_seven_production_schemas_are_result_value_free():
    assert len(m.CSV_SCHEMAS) == 7
    for columns in m.CSV_SCHEMAS.values():
        assert not m.forbidden_column_tokens(columns)


def test_registry_ledger_and_schema_manifest_are_fail_closed():
    receipt = m.audit_registry_ledger_schema()
    assert receipt["upper_registry"] == {
        "rows": 10,
        "columns": 25,
        "duplicate_source_ids": 0,
        "eligible_routes": 0,
        "e1_use_decision": "E1_FAIL_STOP_NO_PIVOT_NEXT_SOL_DELTA_ONLY",
    }
    assert receipt["exposure_ledger"]["confirmatory_eligible_rows"] == 0
    assert receipt["exposure_ledger"]["R12_confirmatory_eligibility"] == "NO"
    assert receipt["schema_key_manifest"]["forbidden_result_columns"] == 0


def test_raw_receipt_hashes_three_files_without_archive_parser():
    receipt = m.audit_raw_receipt_and_access_log()
    raw = receipt["raw_inventory"]
    assert (raw["expected"], raw["observed"], raw["missing"], raw["unexpected"]) == (3, 3, 0, 0)
    assert raw["closed"] is True
    assert raw["archive_content_opened"] is False
    assert len(raw["files"]) == 3
    assert raw["aggregate_sha256"] == "4d5f5050814b06b0722911a4e067cba08db9b0327c90c8d3a097d5e5949ad5e8"
    access = receipt["access_log"]
    assert access["rows"] == 26
    assert access["sequence_start"] == 1 and access["sequence_end"] == 26
    assert access["target_value_read_success"] == 0
    assert access["value_parser_ran"] == 0
    assert access["schema_parser_ran"] == 0
    assert access["archive_decompressed"] == 0


def test_git_receipts_and_input_hashes_are_stable():
    receipt = m.validate_inputs()
    assert receipt["protected"]["protected_path_count"] == 26
    assert receipt["protected"]["protected_map_sha256"] == m.PROTECTED_26_MAP_SHA256
    assert receipt["protected"]["P0_final_cube"]["sha256"] == m.FINAL_CUBE_SHA256
    assert receipt["protected"]["P1_phase279"]["sha256"] == m.PHASE279_AGGREGATE_SHA256
    staged = receipt["staged_11"]
    assert staged["paths"] == list(m.STAGED_11)
    assert set(m.STAGED_11).issubset(staged["all_staged_paths"])
    assert staged["cached_patch_sha256"] == m.STAGED_11_PATCH_SHA256
    assert all(m.is_phase289_owned_path(path) for path in staged["extra_staged_paths"])
    actual_staged_paths = m.git_output(("git", "diff", "--cached", "--name-only")).decode().splitlines()
    expected_extras = [path for path in actual_staged_paths if path not in set(m.STAGED_11)]
    assert staged["extra_staged_paths"] == expected_extras


def _fake_blobs(paths):
    return {path: f"blob-{index}" for index, path in enumerate(paths)}


def test_staged_contract_allows_frozen_subset_plus_phase289_extras():
    extras = [
        "scripts/run_phase289_multiresolution_analog_validation.py",
        "reports/red_team_review_289.md",
        "docs/dev-wiki/log.md",
        "data/processed/phase289_execution_manifest.json",
    ]
    paths = [*m.STAGED_11, *extras]
    receipt = m.validate_staged_index_contract(
        paths, m.STAGED_11_PATCH_SHA256, _fake_blobs(paths)
    )
    assert receipt["frozen_paths"] == list(m.STAGED_11)
    assert receipt["all_staged_paths"] == paths
    assert receipt["extra_staged_paths"] == extras


def test_staged_contract_rejects_missing_frozen_path():
    paths = list(m.STAGED_11[1:])
    with pytest.raises(m.ContractError, match="frozen staged path missing"):
        m.validate_staged_index_contract(
            paths, m.STAGED_11_PATCH_SHA256, _fake_blobs(paths)
        )


def test_staged_contract_rejects_unrelated_extra_path():
    paths = [*m.STAGED_11, "scripts/generate_pohang_poster.py"]
    with pytest.raises(m.ContractError, match="unrelated extra staged path"):
        m.validate_staged_index_contract(
            paths, m.STAGED_11_PATCH_SHA256, _fake_blobs(paths)
        )


def test_staged_contract_requires_index_blob_for_every_staged_path():
    paths = [*m.STAGED_11, "reports/pohang_phase289_final_handoff.md"]
    blobs = _fake_blobs(paths[:-1])
    with pytest.raises(m.ContractError, match="lacks index blob"):
        m.validate_staged_index_contract(paths, m.STAGED_11_PATCH_SHA256, blobs)


def test_phase289_owned_status_entries_are_filtered_across_stage_states():
    raw = (
        b"?? reports/pohang_phase289_final_handoff.md\0"
        b"A  scripts/run_phase289_spatial_analog_validation.py\0"
        b" M docs/dev-wiki/log.md\0"
        b"A  data/processed/phase289_execution_manifest.json\0"
    )
    receipt = m.unrelated_git_status_receipt_from_bytes(raw)
    assert receipt["entry_count"] == 0
    assert receipt["paths"] == []


def test_unrelated_status_entries_are_retained_while_phase289_is_filtered():
    raw = (
        b"?? reports/pohang_phase289_final_handoff.md\0"
        b" M scripts/generate_pohang_poster.py\0"
        b"?? user_notes/private_experiment.md\0"
    )
    receipt = m.unrelated_git_status_receipt_from_bytes(raw)
    assert receipt["entry_count"] == 2
    assert receipt["paths"] == [
        "scripts/generate_pohang_poster.py",
        "user_notes/private_experiment.md",
    ]


def test_phase289_code_hash_universe_is_exactly_eight_files():
    assert len(m.PHASE289_CODE_PATHS) == 8
    assert len(set(m.PHASE289_CODE_PATHS)) == 8
    for path in m.PHASE289_CODE_PATHS:
        assert path.is_file()
        assert len(m.sha256_file(path)) == 64


def test_blocked_reports_are_deterministic_and_forbid_performance_claims():
    first = m.report_payloads()
    second = m.report_payloads()
    assert first == second
    assert set(first) == set(m.REPORT_PATHS)
    for text in first.values():
        assert "NOT_ESTIMABLE" in text
        assert "5%" in text
        assert "final cube" in text or "final-cube" in text
        assert "평균 5% 이내를 달성" not in text
        assert "세부 정확도가 개선됐다" not in text


def test_semantic_hash_excludes_runtime_timestamp():
    stable = m.stable_semantic_contract()
    assert "generated_at_utc" not in stable
    assert m.canonical_sha256(stable) == m.canonical_sha256(m.stable_semantic_contract())
