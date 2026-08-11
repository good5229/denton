from __future__ import annotations

import importlib.util
import math
import sys
from pathlib import Path
from unittest import mock

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py"
SPEC = importlib.util.spec_from_file_location("phase290_test_contract", RUNNER)
assert SPEC and SPEC.loader
r = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = r
SPEC.loader.exec_module(r)


def aggregate(values: np.ndarray, frequency: int = 4) -> np.ndarray:
    return values.reshape(-1, frequency).sum(axis=1)


def oracle_distribution(
    design: np.ndarray, annual_totals: np.ndarray, covariance: np.ndarray,
    frequency: int = 4,
) -> tuple[np.ndarray, np.ndarray]:
    """Independent direct matrix oracle; does not call runner internals."""
    length = design.shape[0]
    constraint = np.zeros((length // frequency, length))
    for block in range(constraint.shape[0]):
        constraint[block, block * frequency:(block + 1) * frequency] = 1.0
    low_x = constraint @ design
    low_cov = constraint @ covariance @ constraint.T
    weight = np.linalg.pinv(low_cov)
    beta = np.linalg.pinv(low_x.T @ weight @ low_x) @ low_x.T @ weight @ annual_totals
    preliminary = design @ beta
    constrained = preliminary + covariance @ constraint.T @ weight @ (
        annual_totals - constraint @ preliminary
    )
    return preliminary, constrained


def test_preregistration_hashes_and_lock_are_frozen() -> None:
    receipt = r.validate_preregistration_hashes()
    assert receipt["lock_id"] == r.LOCK_ID
    assert receipt["lock_status"] == r.LOCK_STATUS
    assert receipt["numeric_authorized"] is False
    assert receipt["checked_path_count"] >= 15
    manifest = r.json.loads(r.PREREG_MANIFEST.read_text(encoding="utf-8"))
    assert all(item["path"] != r.rel(r.GOAL_STATUS) for item in manifest["authority_inputs"])
    assert manifest["baseline_lock_receipt"] == {
        "path": r.rel(r.GOAL_STATUS),
        "sha256": r.BASELINE_LOCK_GOAL_STATUS_SHA,
        "role": "LOCK_TIME_STATUS_SNAPSHOT_HASH_ONLY",
        "current_content_may_change": True,
    }
    assert manifest["mutable_status_artifacts"] == [{
        "path": r.rel(r.GOAL_STATUS),
        "hash_policy": "OBSERVE_CURRENT_SHA256_AT_EXECUTION",
        "immutable_prereg_authority": False,
    }]
    current = receipt["mutable_status_artifact_receipts"]
    assert current == [{
        "path": r.rel(r.GOAL_STATUS),
        "sha256": r.sha256_file(r.GOAL_STATUS),
        "policy": "OBSERVED_CURRENT_AT_EXECUTION_NOT_PREREG_AUTHORITY",
    }]
    assert current[0]["sha256"] != r.BASELINE_LOCK_GOAL_STATUS_SHA


def test_proportional_denton_recovers_indicator_when_already_constrained() -> None:
    indicator = np.asarray([1, 2, 3, 4, 2, 3, 4, 5], dtype=float)
    result = r.proportional_denton(indicator, aggregate(indicator))
    assert np.allclose(result.constrained, indicator)
    assert result.annual_residual_max_abs < 1e-10


def test_additive_denton_recovers_indicator_when_already_constrained() -> None:
    indicator = np.asarray([1, -1, 3, 4, 2, 3, 4, 5], dtype=float)
    result = r.additive_denton(indicator, aggregate(indicator))
    assert np.allclose(result.constrained, indicator)
    assert result.annual_residual_max_abs < 1e-10


def test_denton_lstsq_fallback_is_explicit() -> None:
    with mock.patch.object(r.np.linalg, "solve", side_effect=np.linalg.LinAlgError):
        result = r.proportional_denton([1, 2, 3, 4], [100])
    assert "LSTSQ_FALLBACK" in result.solver_status
    assert result.annual_residual_max_abs < 1e-8


def test_chow_lin_synthetic_linear_recovery_and_constraint() -> None:
    indicator = np.arange(1.0, 13.0)
    design = np.column_stack([np.ones(12), indicator])
    truth = 5.0 + 2.0 * indicator
    result = r.chow_lin(design, aggregate(truth), rho=0.3)
    assert np.allclose(result.preliminary, truth, atol=1e-8)
    assert np.allclose(result.constrained, truth, atol=1e-8)
    assert result.annual_residual_max_abs < 1e-8


def test_fernandez_synthetic_linear_recovery_and_constraint() -> None:
    indicator = np.arange(1.0, 13.0)
    design = np.column_stack([np.ones(12), indicator])
    truth = 3.0 + 1.5 * indicator
    result = r.fernandez(design, aggregate(truth))
    assert np.allclose(result.preliminary, truth, atol=1e-8)
    assert np.allclose(result.constrained, truth, atol=1e-8)
    assert result.annual_residual_max_abs < 1e-8


def test_chow_lin_rho_and_fernandez_are_method_discriminating() -> None:
    time = np.arange(12.0)
    design = np.column_stack([np.ones(12), np.sin((time + 1.0) / 2.0)])
    totals = np.asarray([18.0, 31.0, 23.0])
    paths = []
    for rho in (-0.9, 0.0, 0.9):
        result = r.chow_lin(design, totals, rho=rho)
        index = np.arange(12)
        covariance = np.power(rho, np.abs(index[:, None] - index[None, :]))
        preliminary, expected = oracle_distribution(design, totals, covariance)
        assert np.allclose(result.preliminary, preliminary, atol=1e-10)
        assert np.allclose(result.constrained, expected, atol=1e-10)
        assert np.allclose(aggregate(result.constrained), totals, atol=1e-10)
        paths.append(result.constrained)
    assert not np.allclose(paths[0], paths[1])
    assert not np.allclose(paths[1], paths[2])

    fernandez = r.fernandez(design, totals)
    index = np.arange(1, 13, dtype=float)
    covariance = np.minimum(index[:, None], index[None, :])
    preliminary, expected = oracle_distribution(design, totals, covariance)
    assert np.allclose(fernandez.preliminary, preliminary, atol=1e-10)
    assert np.allclose(fernandez.constrained, expected, atol=1e-10)
    assert not np.allclose(fernandez.constrained, paths[1])


def test_chow_lin_and_fernandez_rank_deficient_design_use_pinv_and_constrain() -> None:
    base = np.linspace(1.0, 2.0, 12)
    design = np.column_stack([np.ones(12), base, base])
    totals = np.asarray([10.0, 22.0, 17.0])
    chow = r.chow_lin(design, totals, rho=0.9)
    fernandez = r.fernandez(design, totals)
    for result in (chow, fernandez):
        assert result.solver_status == "PINV_GLS_BLUP"
        assert np.all(np.isfinite(result.constrained))
        assert np.allclose(aggregate(result.constrained), totals, atol=1e-8)


def test_temporal_invalid_inputs_fail_closed() -> None:
    with pytest.raises(r.ContractError):
        r.proportional_denton([1, 0, 2, 3], [10])
    with pytest.raises(r.ContractError):
        r.chow_lin([[1], [2], [3], [4]], [10], rho=1.0)
    with pytest.raises(r.ContractError):
        r.additive_denton([1, 2, 3], [10])


def test_t4_alpha_zero_is_t0_identity() -> None:
    indicator = [1, 2, 3, 4, 2, 3, 4, 5]
    totals = [100, 120]
    baseline = r.proportional_denton(indicator, totals)
    t4 = r.denton_logratio_correction(indicator, totals, np.linspace(-1, 1, 8), 0.0)
    assert np.allclose(t4.preliminary, indicator)
    assert np.allclose(t4.constrained, baseline.constrained, rtol=1e-10, atol=1e-12)


def test_simplex_projection_and_logratio_roundtrip() -> None:
    projected = r.project_simplex([-1, 2, 4])
    assert np.all(projected >= 0)
    assert projected.sum() == pytest.approx(1.0)
    composition = np.asarray([0.2, 0.3, 0.5])
    assert np.allclose(r.inverse_alr(r.alr(composition)), composition)
    with pytest.raises(r.ContractError):
        r.alr([0.0, 1.0])


def test_metric_utilities_are_synthetic_and_zero_safe() -> None:
    assert r.wmape([1, 3], [2, 2]) == pytest.approx(0.5)
    assert math.isnan(r.wmape([0, 0], [1, 1]))
    assert r.macro_wmape([([1, 3], [2, 2]), ([2, 2], [2, 2])]) == pytest.approx(0.25)
    assert r.share_mae_pp([1, 3], [2, 2]) == pytest.approx(25.0)
    assert r.js_divergence([1, 3], [1, 3]) == pytest.approx(0.0)


def test_paired_block_bootstrap_is_deterministic() -> None:
    first = r.paired_block_bootstrap_probability([1.0, 2.0, -0.1], repetitions=500, seed=4)
    second = r.paired_block_bootstrap_probability([1.0, 2.0, -0.1], repetitions=500, seed=4)
    assert first == second
    assert 0 <= first <= 1


def test_prediction_hash_key_sort_and_alias_contract() -> None:
    first = r.canonical_prediction_hash(["b", "a"], [2.0, 1.0])
    second = r.canonical_prediction_hash(["a", "b"], [1.0, 2.0])
    assert first == second
    assert r.alias_relation(["a", "b"], [1, 2], ["a", "b"], [1, 2]) == "EXACT_ALIAS"
    assert r.alias_relation(
        ["a", "b"], [1, 2], ["a", "b"], [1 + 1e-13, 2]
    ) == "NUMERICAL_ALIAS"
    with pytest.raises(r.ContractError):
        r.canonical_prediction_hash(["a"], [math.nan])


def test_lag_descendant_purge_is_transitive() -> None:
    graph = {"t": [], "t1_lag": ["t"], "t2_roll": ["t1_lag"], "safe": []}
    assert r.purge_lag_descendants(graph, ["t"]) == ("t", "t1_lag", "t2_roll")
    with pytest.raises(r.ContractError):
        r.purge_lag_descendants({"a": ["b"], "b": ["a"]}, ["target"])


def test_dependency_failure_propagates_only_to_descendants() -> None:
    status = r.propagate_dependency_status({"AXIS_S": "PASS", "AXIS_I": "BLOCKED", "AXIS_T": "PASS"})
    assert status["AXIS_S"] == "PASS"
    assert status["AXIS_T"] == "PASS"
    assert "AXIS_I" in status["J2_SI"]
    assert status["J2_ST"] == "BLOCKED_NEW_JOINT_PREREGISTRATION_REQUIRED"
    assert "AXIS_I" in status["J3"]


def test_staged11_subset_allows_phase290_extra_only() -> None:
    paths = [*r.STAGED_11, "scripts/run_phase290_spatial_benchmark.py"]
    blobs = {path: f"blob-{index}" for index, path in enumerate(paths)}
    receipt = r.validate_staged_contract(paths, r.STAGED_11_PATCH_SHA256, blobs)
    assert receipt["extra_staged_paths"] == ["scripts/run_phase290_spatial_benchmark.py"]
    with pytest.raises(r.ContractError):
        r.validate_staged_contract(paths[:-2], r.STAGED_11_PATCH_SHA256, blobs)
    bad = [*r.STAGED_11, "unrelated/file.txt"]
    with pytest.raises(r.ContractError):
        r.validate_staged_contract(bad, r.STAGED_11_PATCH_SHA256,
                                   {path: "blob" for path in bad})


def test_phase290_owned_status_filter_preserves_unrelated() -> None:
    raw = (
        b"?? reports/pohang_phase290_schema_expansion_audit.md\0"
        b" M unrelated/user_file.md\0"
    )
    receipt = r.unrelated_git_status_from_bytes(raw)
    assert receipt["paths"] == ["unrelated/user_file.md"]


def test_schema_expansion_is_status_only_and_all_numeric_gates_closed() -> None:
    evidence = r.safe_schema_evidence()
    assert evidence["mms_codebook"]["T06_present"] is True
    assert evidence["mms_codebook"]["actual_rows_read"] == 0
    rows, receipts = r.build_schema_rows()
    assert set(rows) == {"spatial", "industry", "temporal"}
    assert len(receipts) == 10
    assert all(item["numeric_gate"] == "BLOCKED_SOL_LOCK_1" for item in receipts.values())
    assert all(item["schema_blocked"] is True for item in receipts.values())


def test_value_text_classifier_never_returns_or_converts_numeric_content() -> None:
    assert r.classify_value_text("1,234.50") == "numeric_like"
    assert r.classify_value_text("X") == "suppression_x"
    assert r.classify_value_text("...") == "suppression_ellipsis"
    assert r.classify_value_text("-") == "suppression_dash"
    assert r.classify_value_text("") == "missing"
    assert r.classify_value_text("비공개") == "other_token"


def test_schema_key_manifest_is_key_only_and_numeric_gate_stays_closed() -> None:
    rows, receipts = r.build_schema_key_manifest()
    summaries = {row["route_id"]: row for row in rows if row["record_type"] == "ROUTE_SUMMARY"}
    assert len(rows) == 1448
    assert set(summaries) == {
        "S_GRVA_REAL_2019_2023", "S_MMS_SUCCESSOR_2020_2024",
        "I_MMS_POHANG_2020_2024", "I_MMS_NATIONAL_2020_2024",
        "T_SIDO_GRDP_2015_2025",
    }
    assert all(row["numeric_gate"] == "BLOCKED_SOL_DELTA_REQUIRED" for row in rows)
    assert all(row["legacy16_rows_used"] == "0" for row in rows)
    assert "value" not in r.KEY_MANIFEST_COLUMNS
    assert summaries["I_MMS_NATIONAL_2020_2024"]["parent_key_status"] == "MISSING_EXPLICIT_C_T06"
    assert summaries["I_MMS_NATIONAL_2020_2024"]["child_universe_status"] == "OFFICIAL_L2_29_KEY_UNIVERSE"
    assert summaries["T_SIDO_GRDP_2015_2025"]["complete_block_count"] == "2618"
    assert summaries["T_SIDO_GRDP_2015_2025"]["duplicate_key_count"] == "0"
    assert all(receipt.get("numeric_values_parsed") == 0 for key, receipt in receipts.items()
               if key != "MMS_CLASSIFICATION_TOTALS")


def test_delta_lock2_is_single_route_and_parser_fails_without_token() -> None:
    prereg = r.validate_preregistration_hashes()
    token = r.validate_numeric_authorization(prereg)
    assert token["route_id"] == r.AUTHORIZED_ROUTE
    assert token["candidate_allowlist"] == "T0|T1|T2|T3|T4"
    with pytest.raises(r.ContractError):
        r.parse_authorized_temporal_values({"route_id": r.AUTHORIZED_ROUTE})


def test_authorized_temporal_parser_excludes_target_and_closes_keys() -> None:
    token = r.validate_numeric_authorization(r.validate_preregistration_hashes())
    blocks = r.parse_authorized_temporal_values(token)
    assert len(blocks) == 17 * 14 * 11
    block = blocks[("경북", sorted({item.activity for item in blocks.values()})[0], 2019)]
    assert block.actual.shape == (4,)
    assert block.indicator_share.sum() == pytest.approx(1.0)
    assert block.annual == pytest.approx(block.actual.sum())
    assert np.all(np.isfinite(block.other_region_total))


def test_loop1_outputs_use_common_outer_and_frozen_candidates() -> None:
    import csv

    with r.TEMPORAL_PREDICTIONS.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 33320
    assert {row["candidate_id"] for row in rows} == {"T0", "T1", "T2", "T3", "T4"}
    assert {row["outer_id"] for row in rows} == {f"T_LV_{year}" for year in range(2019, 2026)}
    assert all(row["feature_excludes_target_region"] == "true" for row in rows)
    assert all(row["size_bin"] in {"zero", "near_zero", "small", "medium", "large"} for row in rows)
    assert all(row["ape_eligible"] == str(float(row["actual"]) > float(row["outer_train_q10"])).lower()
               for row in rows)


def test_loop2_size_thresholds_are_fit_on_outer_train_only() -> None:
    token = r.validate_numeric_authorization(r.validate_preregistration_hashes())
    blocks = r.parse_authorized_temporal_values(token)
    train_positive = np.asarray([
        value for block in blocks.values() if block.year < 2019 for value in block.actual if value > 0
    ])
    expected = np.quantile(train_positive, [.10, .25, .75])
    manifest = r.load_execution_manifest()
    observed = manifest["loop1_temporal_receipt"]["size_bin_outer_train_thresholds"]["2019"]
    assert [observed["q10"], observed["q25"], observed["q75"]] == pytest.approx(expected)


def test_loop2_baseline_grade_controls_and_role_separation() -> None:
    import csv

    with r.CANDIDATE_GRADES.open(encoding="utf-8", newline="") as handle:
        grades = list(csv.DictReader(handle))
    baseline = next(row for row in grades if row["candidate_id"] == "T0")
    assert baseline["grade"] == "BASELINE"
    assert baseline["decision"] == "RETAIN_BASELINE"
    assert all(row["grade"] in {"A", "B", "C", "D"} for row in grades if row["candidate_id"] != "T0")
    with r.NEGATIVE_CONTROLS.open(encoding="utf-8", newline="") as handle:
        controls = list(csv.DictReader(handle))
    assert all(row["mechanical_veto_rule"] and row["status"] == "PASS" and row["veto"] == "false"
               for row in controls)
    manifest = r.load_execution_manifest()
    assert manifest["loop1_temporal_receipt"]["loop2"] is True
    separated = manifest["post_review_artifact_role_separation"]
    assert separated["runner_owns_content"] is False
    assert all(path not in manifest["output_hashes"] for path in separated["paths"])
    assert r.rel(r.GOAL_STATUS) not in manifest["output_hashes"]
    expected_baseline = {
        "path": r.rel(r.GOAL_STATUS),
        "sha256": r.BASELINE_LOCK_GOAL_STATUS_SHA,
        "role": "LOCK_TIME_STATUS_SNAPSHOT_HASH_ONLY",
        "current_content_may_change": True,
    }
    assert manifest["baseline_lock_receipt"] == expected_baseline
    assert manifest["mutable_status_artifact_receipts"] == [{
        "path": r.rel(r.GOAL_STATUS),
        "sha256": r.sha256_file(r.GOAL_STATUS),
        "policy": "OBSERVED_CURRENT_AT_EXECUTION_NOT_PREREG_AUTHORITY",
    }]


def test_stable_contract_forbids_numeric_and_final_mutation() -> None:
    contract = r.stable_contract()
    assert contract["numeric_authorized"] is False
    assert contract["actual_parser_runs"] == 0
    assert contract["metric_rows"] == 0
    assert contract["outer_result_rows"] == 0
    assert contract["final_cube_modified"] is False
    assert contract["phase279_modified"] is False


def test_generated_data_receipt_accepts_post_commit_tracked_state() -> None:
    receipt = r.ignored_data_receipt([r.AXIS_METRICS, r.EXECUTION_MANIFEST])
    assert receipt == {
        r.rel(r.AXIS_METRICS): True,
        r.rel(r.EXECUTION_MANIFEST): True,
    }


def test_independent_verifier_does_not_import_runner() -> None:
    verifier = (
        ROOT / "scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py"
    ).read_text(encoding="utf-8")
    assert "importlib" not in verifier
    assert "import run_phase290" not in verifier
    assert "Runner-independent" in verifier
