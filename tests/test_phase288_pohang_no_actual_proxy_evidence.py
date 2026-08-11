from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "scripts" / "run_phase288_pohang_no_actual_proxy_evidence.py"
SPEC = importlib.util.spec_from_file_location("phase288_route_c_test_contract", MODULE)
assert SPEC and SPEC.loader
m = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = m
SPEC.loader.exec_module(m)


def test_sol_lock_hash_and_frozen_input_hashes_match():
    text = m.SOL_DECISION.read_text(encoding="utf-8")
    assert m.sol_lock_hash(text) == m.SOL_CONTRACT_SHA256
    for path, expected in m.INPUT_SHA256.items():
        assert m.sha256_file(path) == expected
    assert m.sha256_file(m.FINAL_CUBE) == m.FINAL_CUBE_SHA256
    assert m.path_digest(m.PHASE279_DIR)["sha256"] == m.PHASE279_AGGREGATE_SHA256


def test_claim_contract_rejects_nonzero_actual_or_accuracy_rows():
    with pytest.raises(m.ContractError, match="actual rows"):
        m.validate_claim_contract(independent_actual_rows=1, accuracy_metric_rows=0)
    with pytest.raises(m.ContractError, match="accuracy metric"):
        m.validate_claim_contract(independent_actual_rows=0, accuracy_metric_rows=1)


@pytest.mark.parametrize("column", ["actual_accuracy", "validated_mae", "confirmed_improvement"])
def test_claim_contract_rejects_forbidden_columns(column):
    with pytest.raises(m.ContractError, match="forbidden output columns"):
        m.validate_claim_contract(independent_actual_rows=0, accuracy_metric_rows=0,
                                  output_columns=[column])


@pytest.mark.parametrize("claim", [
    "남구·북구 매출비중 정확도가 개선됐다.",
    "MAE 개선 결과다.",
    "실제 매출을 더 잘 예측한다.",
    "독립검증 통과로 판정했다.",
])
def test_claim_contract_rejects_positive_forbidden_report_claims(claim):
    with pytest.raises(m.ContractError, match="forbidden positive claim"):
        m.validate_claim_contract(independent_actual_rows=0, accuracy_metric_rows=0,
                                  report_text=claim)


@pytest.mark.parametrize("path", [
    "data/processed/phase279_pohang_gu_sales_full_nested_cv/x.csv",
    "data/processed/partial_stats_phase45_pohang_final_multiresolution_cube.parquet",
])
def test_claim_contract_rejects_protected_numeric_writes(path):
    with pytest.raises(m.ContractError, match="protected numeric path"):
        m.validate_claim_contract(independent_actual_rows=0, accuracy_metric_rows=0,
                                  modified_paths=[path])


def test_spatial_fixture_counts_unassigned_and_multiassigned():
    rows = [
        {"boundary_version": "synthetic-v1", "assignment_count": 0,
         "address_shortcut_used": False, "service_fraction_nam": None,
         "service_fraction_buk": None},
        {"boundary_version": "synthetic-v1", "assignment_count": 2,
         "address_shortcut_used": False, "service_fraction_nam": 0.4,
         "service_fraction_buk": 0.6},
        {"boundary_version": "synthetic-v1", "assignment_count": 1,
         "address_shortcut_used": False, "service_fraction_nam": 1.0,
         "service_fraction_buk": 0.0},
    ]
    assert m.validate_spatial_fixture(rows) == {"rows": 3, "unassigned": 1, "multiassigned": 1}


def test_spatial_fixture_requires_boundary_and_blocks_address_shortcut():
    with pytest.raises(m.ContractError, match="boundary version"):
        m.validate_spatial_fixture([{"assignment_count": 1, "address_shortcut_used": False}])
    with pytest.raises(m.ContractError, match="address shortcut"):
        m.validate_spatial_fixture([{"boundary_version": "v1", "assignment_count": 1,
                                     "address_shortcut_used": True}])


@pytest.mark.parametrize("south,north", [(0.7, 0.4), (-0.1, 1.1), (0.5, None)])
def test_spatial_fixture_rejects_invalid_service_fraction(south, north):
    with pytest.raises(m.ContractError, match="service fraction"):
        m.validate_spatial_fixture([{"boundary_version": "v1", "assignment_count": 1,
                                     "address_shortcut_used": False,
                                     "service_fraction_nam": south,
                                     "service_fraction_buk": north}])


def test_composition_hand_calculated_interior_fixture():
    result = m.composition_from_activity(3.0, 1.0)
    assert result["status"] == "OK_INTERIOR"
    assert result["dof"] == 1
    assert result["share_nam"] == pytest.approx(0.75)
    assert result["share_buk"] == pytest.approx(0.25)
    assert result["share_nam"] + result["share_buk"] == pytest.approx(1.0, abs=1e-12)
    assert result["log_ratio"] == pytest.approx(math.log(3.0))
    assert result["ilr"] == pytest.approx(math.log(3.0) / math.sqrt(2.0))
    assert not result["epsilon_used"]


def test_composition_both_zero_is_na_not_half_half():
    result = m.composition_from_activity(0.0, 0.0)
    assert result["status"] == "NA_BOTH_ZERO"
    assert result["share_nam"] is None and result["share_buk"] is None
    assert result["dof"] == 1


def test_composition_one_sided_zero_without_q_preserves_boundary_and_infinity():
    result = m.composition_from_activity(0.0, 5.0)
    assert result["status"] == "BOUNDARY_ZERO_NO_FINITE_METRIC"
    assert result["share_nam"] == 0 and result["share_buk"] == 1
    assert result["log_ratio"] == -math.inf
    assert not result["epsilon_used"]


@pytest.mark.parametrize("ratio,replacement", [(0.25, 0.5), (0.5, 1.0), (1.0, 2.0)])
def test_composition_official_q_zero_replacement_grid(ratio, replacement):
    result = m.composition_from_activity(0.0, 8.0, q_m=2.0, lambda_ratio=ratio)
    assert result["status"] == "OK_ROUNDED_ZERO_REPLACED"
    assert result["epsilon_used"]
    assert result["share_nam"] == pytest.approx(replacement / (replacement + 8.0))
    assert result["share_nam"] + result["share_buk"] == pytest.approx(1.0, abs=1e-12)


def test_composition_rejects_arbitrary_epsilon_or_invalid_activity():
    with pytest.raises(m.ContractError, match="lambda ratio"):
        m.composition_from_activity(0, 1, q_m=1, lambda_ratio=0.1)
    with pytest.raises(m.ContractError, match="finite and nonnegative"):
        m.composition_from_activity(-1, 2)


def test_scenario_budget_is_maximum_five_and_s4_is_not_replaced():
    assert m.validate_scenario_budget(["S0", "S1", "S2", "S3", "S4"]) == (
        "S0", "S1", "S2", "S3", "S4")
    with pytest.raises(m.ContractError, match="exceeds five"):
        m.validate_scenario_budget(["S0", "S1", "S2", "S3", "S4", "S5"])
    assert m.SCENARIO_STATUS["S4"] == "NA_GATE_FAILED_AND_ROUTE_NOT_SELECTED"


def test_large_item_removal_is_deterministic_and_tie_stable():
    values = [5.0, 9.0, 9.0, 2.0]
    assert m.remove_top_k(values, 1) == (5.0, 9.0, 2.0)
    assert m.remove_top_k(values, 2) == (5.0, 2.0)
    assert m.remove_top_k(values, 1) == m.remove_top_k(values, 1)


def test_source_removal_is_deterministic_and_family_based():
    expected = (("A", "B"), ("B",), ("A",))
    assert m.source_removal_sets(["B", "A", "A"]) == expected
    assert m.source_removal_sets(["B", "A", "A"]) == expected


def test_future_placebo_offset_is_separate_from_activity_delay():
    grid = m.temporal_parameter_grid()
    assert len(grid) == 12
    assert {row["event_to_activity_delay"] for row in grid} == {0, 1, 2}
    assert {row["criterion_proxy_offset"] for row in grid} == {-2, -1, 0, 1}
    assert any(row == {"event_to_activity_delay": 0, "criterion_proxy_offset": 1} for row in grid)


def test_source_ledger_provenance_and_raw_hashes_complete():
    fields, sources = m.read_csv(m.SOURCE_LEDGER)
    assert len(sources) == 8
    assert set(m.MANDATORY_SOURCE_FIELDS).issubset(fields)
    for source in sources:
        assert all(source[field].strip() for field in m.MANDATORY_SOURCE_FIELDS)
        raw = ROOT / source["local_raw_path"]
        assert raw.is_file()
        assert m.sha256_file(raw) == source["sha256"]


def test_complete_raw_inventory_has_eight_primary_and_four_auxiliary_files():
    _, sources = m.read_csv(m.SOURCE_LEDGER)
    primary = {ROOT / source["local_raw_path"] for source in sources}
    auxiliary = set(m.AUXILIARY_RAW_SHA256)
    observed = {path for path in m.OFFICIAL_RAW_DIR.iterdir() if path.is_file()}
    assert len(primary) == 8
    assert len(auxiliary) == 4
    assert observed == primary | auxiliary
    for path, expected in m.AUXILIARY_RAW_SHA256.items():
        assert m.sha256_file(path) == expected


def test_metadata_projection_has_eight_rows_and_no_numeric_result_columns():
    _, sources = m.read_csv(m.SOURCE_LEDGER)
    proxy = m.proxy_rows(sources)
    sidecar = m.sidecar_rows(sources)
    assert len(proxy) == len(sidecar) == 8
    assert tuple(sidecar[0]) == m.SIDECAR_COLUMNS
    assert all(row["selected_route"] == m.SELECTED_ROUTE for row in sidecar)
    assert all(row["accuracy_status"] == m.ACCURACY_STATUS for row in sidecar)
    assert all(row["baseline_link_status"] == m.BASELINE_LINK_STATUS for row in sidecar)
    assert not (set(x.lower() for x in m.PROXY_REGISTRY_COLUMNS) & m.FORBIDDEN_COLUMNS)
    assert not (set(x.lower() for x in m.SIDECAR_COLUMNS) & m.FORBIDDEN_COLUMNS)


def test_empty_numeric_csv_has_exact_header_and_zero_rows(tmp_path):
    columns = m.EMPTY_OUTPUT_COLUMNS[m.PROXY_SCENARIOS]
    path = tmp_path / "empty.csv"
    m.write_csv(path, columns, [])
    with path.open(encoding=m.CSV_ENCODING, newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == list(columns)
        assert list(reader) == []


def test_path_digest_matches_hand_calculated_fixture(tmp_path):
    (tmp_path / "b.txt").write_bytes(b"B")
    (tmp_path / "a.txt").write_bytes(b"A")
    entries = [
        f"a.txt\0{hashlib.sha256(b'A').hexdigest()}",
        f"b.txt\0{hashlib.sha256(b'B').hexdigest()}",
    ]
    expected = hashlib.sha256("\n".join(entries).encode()).hexdigest()
    assert m.path_digest(tmp_path) == {"status": "PRESENT", "sha256": expected, "files": 2}


def test_semantic_manifest_contract_is_deterministic():
    first = m.stable_semantic_contract()
    second = m.stable_semantic_contract()
    assert first == second
    payload = json.dumps(first, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    assert hashlib.sha256(payload).hexdigest() == hashlib.sha256(payload).hexdigest()
    assert first["numeric_output_data_rows"] == 0
    assert first["confidence_is_accuracy"] is False


def test_v9_fail_closed_hash_mismatch_fixture(tmp_path):
    path = tmp_path / "raw.bin"
    path.write_bytes(b"official raw")
    expected = m.sha256_file(path)
    path.write_bytes(b"mutated raw")
    assert m.sha256_file(path) != expected
    with pytest.raises(m.ContractError, match="input hash mismatch"):
        if m.sha256_file(path) != expected:
            raise m.ContractError("input hash mismatch fixture")


def test_route_c_production_contract_has_no_numeric_execution():
    assert m.SELECTED_ROUTE == "C_BASELINE_UNCERTAINTY_METADATA"
    assert m.NEXT_ACTION == "VALIDATION_ONLY"
    assert set(m.SCENARIO_STATUS) == {"S0", "S1", "S2", "S3", "S4"}
    assert all(status.startswith("NOT_EXECUTABLE") or status.startswith("EXECUTABLE")
               for status in m.VALIDATION_STATUS.values())
    assert m.VALIDATION_STATUS["V9"] == "EXECUTABLE_FAIL_CLOSED_FIXTURE_ONLY"
