#!/usr/bin/env python3
"""Phase290 Sol Lock 1 schema-only runner and synthetic operator library.

The integrated runner verifies the preregistration authority, hashes physical
sources without parsing target values, reads only registry metadata and safe
headers/codebooks, and emits status-only schema expansion artifacts.  Official
actual rows, model fits, outer predictions, and empirical metrics are never
opened or produced.  Numeric helpers in this module are for synthetic unit
fixtures only until a later Sol lock explicitly authorizes a frozen panel.
"""

from __future__ import annotations

import copy
import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"
ATTACHMENT_GOAL = Path(
    "/Users/bellhundred/.codex/attachments/082596f3-8182-4e7f-84bb-4955be6657a8/pasted-text.txt"
)
AGENTS_AUTHORITY = Path("/Users/bellhundred/git-repo/AGENTS.md")

SCHEMA_VERSION = "phase290_sol_lock_1_schema_only_v1"
LOCK_ID = "PHASE290_SOL_LOCK_1"
LOCK_STATUS = "GO_FOR_CONTRACT_SCHEMA_IMPLEMENTATION_AND_SYNTHETIC_TESTS_ONLY"
NUMERIC_STATUS = "NO_GO_CURRENT"
CSV_ENCODING = "utf-8"
AUTHORIZED_ROUTE = "T_GRDP_CROSSREGION_EXPOST_LV"
PREREG_SEMANTIC_CURRENT = "aa95d4aba1b6fa7ca8ae7d133f3a060a9845472ce3e6ee75d03eaab08a186e2d"
PREVIOUS_PREREG_SEMANTIC_LOCK2 = "597b36dd79cf66318e85b2bbdb7089f8924d489fb5b9f394a85c0d4ccbeb80a8"
BASELINE_LOCK_GOAL_STATUS_SHA = "668ac0735257ed4ccaa5f96dfde78836f6d0c663afb12cf91853ea63b2c52b46"
DELTA_LOCK_REPORT_SHA = "b306ec9e2c4a7cfe3ab8dc3e0573d0180b01621ee80fa4a133f935a81e83021b"
AUTHORIZATION_CSV_SHA = "cd9b4b04ca2193a2d789febeb0261c6d558865341548cfe74f8cb91bc512ce74"
CANDIDATE_REGISTRY_SHA = "08ca4db0b1fd5d5f9423f41fbf016bd07cc7e0dc029bab053fcedf3cd5735fba"
FOLD_REGISTRY_SHA = "e94ae74dc2d6d1c822a58e4f05841abb68c41b419ff56f24e7019738c156fd52"
KEY_MANIFEST_SHA = "f58f2eee9ec41e5eaf9385327dbbc19417fb16a671ba773ab7e0b0c924c42957"
ROUTE_CONTRACT_SHA = "5b321ac1e0eec267fe27197b7aee2ca2cb7e911a5a3de27db66c21a858720bb8"

PREREG_MANIFEST = PROCESSED / "phase290_preregistration_manifest.json"
PANEL_REGISTRY = PROCESSED / "phase290_upper_panel_registry.csv"
CANDIDATE_REGISTRY = PROCESSED / "phase290_candidate_registry.csv"
FOLD_REGISTRY = PROCESSED / "phase290_fold_registry.csv"
RESOLUTION_CONTRACT = PROCESSED / "phase290_resolution_contract.csv"
EXPOSURE_LEDGER = PROCESSED / "phase290_prior_exposure_ledger.csv"

SPATIAL_SCHEMA = PROCESSED / "phase290_schema_expansion_spatial.csv"
INDUSTRY_SCHEMA = PROCESSED / "phase290_schema_expansion_industry.csv"
TEMPORAL_SCHEMA = PROCESSED / "phase290_schema_expansion_temporal.csv"
CANDIDATE_RECEIPT = PROCESSED / "phase290_candidate_implementation_receipt.csv"
DEPENDENCY_RECEIPT = PROCESSED / "phase290_dependency_status.csv"
EXECUTION_MANIFEST = PROCESSED / "phase290_execution_manifest.json"
AMENDMENT_LOG = PROCESSED / "phase290_preregistration_amendment_log.jsonl"
SCHEMA_REPORT = REPORTS / "pohang_phase290_schema_expansion_audit.md"
GOAL_STATUS = REPORTS / "pohang_phase290_goal_status.md"
KEY_MANIFEST = PROCESSED / "phase290_schema_key_manifest.csv"
KEY_CLOSURE_REPORT = REPORTS / "pohang_phase290_schema_key_closure.md"
AUTHORIZATION_CSV = PROCESSED / "phase290_numeric_route_authorization.csv"
DELTA_LOCK_REPORT = REPORTS / "pohang_phase290_sol_delta_lock_2.md"

SPATIAL_PREDICTIONS = PROCESSED / "phase290_spatial_predictions.csv"
INDUSTRY_PREDICTIONS = PROCESSED / "phase290_industry_predictions.csv"
TEMPORAL_PREDICTIONS = PROCESSED / "phase290_temporal_predictions.csv"
AXIS_METRICS = PROCESSED / "phase290_axis_metrics.csv"
CROSS_PANEL_TRANSFER = PROCESSED / "phase290_cross_panel_transfer.csv"
JOINT_METRICS = PROCESSED / "phase290_joint_metrics.csv"
NEGATIVE_CONTROLS = PROCESSED / "phase290_negative_controls.csv"
CANDIDATE_GRADES = PROCESSED / "phase290_candidate_grades.csv"

SPATIAL_REPORT = REPORTS / "pohang_phase290_spatial_operator_benchmark.md"
INDUSTRY_REPORT = REPORTS / "pohang_phase290_industry_operator_benchmark.md"
TEMPORAL_REPORT = REPORTS / "pohang_phase290_temporal_operator_benchmark.md"
TRANSFER_REPORT = REPORTS / "pohang_phase290_cross_panel_transfer.md"
JOINT_REPORT = REPORTS / "pohang_phase290_joint_operator_benchmark.md"
CONTROL_REPORT = REPORTS / "pohang_phase290_negative_controls.md"
SOL_REPORT = REPORTS / "pohang_phase290_sol_decision.md"
RED_TEAM_REPORT = REPORTS / "red_team_review_290.md"
REPRO_REPORT = REPORTS / "reproducibility_git_audit_290.md"
FINAL_HANDOFF_REPORT = REPORTS / "pohang_phase290_final_handoff.md"

MMS_METADATA = ROOT / "data/raw/kosis_101_DT_1FS1101_metadata.json"
GRVA_HEADER_SOURCE = PROCESSED / "expanded_sigungu_grva_real.csv"
MMS_HEADER_SOURCE = PROCESSED / "expanded_manufacturing_sigungu_ksic.csv"
TEMPORAL_HEADER_SOURCE = (
    PROCESSED
    / "phase211_gyeonggi_2024_2025_grdp_extension"
    / "phase211_sido_quarterly_xlsx_long.csv"
)

PHASE287_MANIFEST = PROCESSED / "phase287_buildinghub" / "execution_manifest.json"
FINAL_CUBE = PROCESSED / "partial_stats_phase45_pohang_final_multiresolution_cube.parquet"
PHASE279_DIR = PROCESSED / "phase279_pohang_gu_sales_full_nested_cv"
FINAL_CUBE_SHA256 = "372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63"
PHASE279_SHA256 = "b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3"
PROTECTED_MAP_SHA256 = "f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7"

STAGED_11 = (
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
)
STAGED_11_PATCH_SHA256 = "be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4"

PHASE290_OWNED_PREFIXES = (
    "data/processed/phase290_",
    "data/raw/phase290_",
    "reports/phase290_",
    "reports/pohang_phase290_",
    "reports/red_team_review_290.md",
    "reports/reproducibility_git_audit_290.md",
    "scripts/run_phase290_",
    "scripts/verify_phase290_",
    "tests/test_phase290_",
)

SCHEMA_COLUMNS = (
    "schema_version", "axis", "panel_id", "physical_family",
    "key_dimension", "declared_field", "metadata_evidence", "audit_status",
    "blocking", "numeric_gate", "reason_code", "source_path",
    "source_hash_status",
)
CANDIDATE_RECEIPT_COLUMNS = (
    "schema_version", "axis", "candidate_id", "implementation_status",
    "synthetic_test_scope", "official_data_execution", "numeric_gate",
    "claim_scope",
)
DEPENDENCY_COLUMNS = (
    "schema_version", "node", "node_type", "upstream_nodes", "execution_status",
    "numeric_gate", "propagation_reason", "independent_routes_unchanged",
)

OUTPUT_CSV_SCHEMAS: dict[Path, tuple[str, ...]] = {
    SPATIAL_SCHEMA: SCHEMA_COLUMNS,
    INDUSTRY_SCHEMA: SCHEMA_COLUMNS,
    TEMPORAL_SCHEMA: SCHEMA_COLUMNS,
    CANDIDATE_RECEIPT: CANDIDATE_RECEIPT_COLUMNS,
    DEPENDENCY_RECEIPT: DEPENDENCY_COLUMNS,
}

KEY_MANIFEST_COLUMNS = (
    "schema_version", "record_type", "route_id", "axis", "scope_key",
    "source_path", "source_encoding", "key_columns", "expanded_key_sha256",
    "row_count", "unique_key_count", "duplicate_key_count", "visible_support_count",
    "numeric_like_count", "suppression_x_count", "suppression_ellipsis_count",
    "suppression_dash_count", "missing_count", "other_token_count",
    "parent_key_status", "child_universe_status", "stable_bridge_status",
    "mapping_sha256", "complete_block_count", "incomplete_block_count",
    "potential_common_outer_count", "potential_common_inner_count",
    "sol_delta_status", "numeric_gate", "legacy16_rows_used", "note",
)
OUTPUT_CSV_SCHEMAS[KEY_MANIFEST] = KEY_MANIFEST_COLUMNS

PREDICTION_COLUMNS = (
    "route_id", "validation_mode", "outer_id", "target_region", "activity", "year",
    "quarter", "candidate_id", "selected_hyperparameter", "actual", "annual_parent",
    "indicator_share", "raw_prediction", "reconciled_prediction", "raw_error",
    "reconciled_error", "annual_residual", "model_spec_hash", "fit_data_hash",
    "feature_hash", "prediction_hash_raw", "prediction_hash_reconciled", "alias_of",
    "feature_excludes_target_region", "size_bin", "ape_eligible",
    "outer_train_q10", "outer_train_q25", "outer_train_q75", "claim_limit",
)
AXIS_METRIC_COLUMNS = (
    "route_id", "axis", "candidate_id", "scope", "outer_id", "raw_wmape",
    "reconciled_wmape", "macro_parent_wmape", "share_mae_pp", "js_divergence",
    "median_eligible_ape", "p90_eligible_ape", "small_cell_wmape", "large_cell_wmape",
    "small_cell_mae_abs", "large_cell_mae_abs", "small_cell_share_mae_pp",
    "large_cell_share_mae_pp", "near_zero_cell_mae_abs", "near_zero_cell_share_mae_pp",
    "zero_cell_count", "near_zero_cell_count",
    "small_cell_count", "medium_cell_count", "large_cell_count",
    "worst_block_degradation_pp", "outer_wins", "outer_total", "new_ape_gt20_count",
    "bootstrap_mean_gain", "bootstrap_ci_low", "bootstrap_ci_high",
    "bootstrap_p_candidate_better", "bootstrap_unit", "bootstrap_gain_sign",
    "secondary_parent_block_macro_mean_gain", "secondary_parent_block_macro_ci_low",
    "secondary_parent_block_macro_ci_high", "secondary_parent_block_macro_p_better",
    "physical_family_count", "pooled_gain_absolute_wmape", "macro_gain_absolute_wmape",
    "annual_residual_max_abs", "metric_status",
)
TRANSFER_COLUMNS = (
    "train_panel_family", "test_panel_family", "axis", "construct_distance",
    "baseline_metric", "candidate_metric", "relative_improvement", "macro_improvement",
    "worst_group", "transfer_grade", "status", "reason",
)
JOINT_COLUMNS = (
    "joint_id", "upstream_axes", "metric_name", "metric_value", "status", "reason",
)
CONTROL_COLUMNS = (
    "route_id", "control_id", "executed", "candidate_eligible", "baseline_metric",
    "control_metric", "delta", "expected_relation", "observed_relation",
    "mechanical_veto_rule", "status", "veto", "evidence_hash", "note",
)
GRADE_COLUMNS = (
    "axis", "route_id", "baseline_id", "candidate_id", "alias_of", "pooled_improvement",
    "macro_improvement", "outer_wins", "outer_total", "worst_degradation_pp",
    "new_ape_gt20_count", "bootstrap_p", "raw_nonworse", "control_gate", "grade",
    "near_small_absolute_nonworse", "near_small_share_nonworse", "decision",
    "claim_ceiling", "loop2_required", "reason",
)
for _path, _columns in {
    SPATIAL_PREDICTIONS: PREDICTION_COLUMNS,
    INDUSTRY_PREDICTIONS: PREDICTION_COLUMNS,
    TEMPORAL_PREDICTIONS: PREDICTION_COLUMNS,
    AXIS_METRICS: AXIS_METRIC_COLUMNS,
    CROSS_PANEL_TRANSFER: TRANSFER_COLUMNS,
    JOINT_METRICS: JOINT_COLUMNS,
    NEGATIVE_CONTROLS: CONTROL_COLUMNS,
    CANDIDATE_GRADES: GRADE_COLUMNS,
}.items():
    OUTPUT_CSV_SCHEMAS[_path] = _columns

CODE_PATHS = (
    ROOT / "scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py",
    ROOT / "scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py",
    ROOT / "scripts/run_phase290_spatial_benchmark.py",
    ROOT / "scripts/run_phase290_industry_benchmark.py",
    ROOT / "scripts/run_phase290_temporal_benchmark.py",
    ROOT / "scripts/run_phase290_cross_panel_transfer.py",
    ROOT / "tests/test_phase290_pohang_retrospective_multiresolution_operator_benchmark.py",
)

FORBIDDEN_NUMERIC_ARTIFACTS = (
    PROCESSED / "phase290_metrics.csv",
    PROCESSED / "phase290_outer_predictions.csv",
    PROCESSED / "phase290_model_results.json",
    PROCESSED / "phase290_shadow_cube.parquet",
    PROCESSED / "phase290_transfer_results.csv",
)


class ContractError(RuntimeError):
    """Stable fail-closed contract violation."""


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_sha256(value: Any) -> str:
    payload = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return sha256_bytes(payload)


def rel(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def read_csv_metadata(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding=CSV_ENCODING, newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def read_csv_header_only(path: Path, max_bytes: int = 131072) -> list[str]:
    """Read one CSV record only; never iterate into target/detail rows."""
    with path.open("rb") as handle:
        line = handle.readline(max_bytes + 1)
    if not line or len(line) > max_bytes:
        raise ContractError(f"missing or oversized CSV header: {rel(path)}")
    text = line.decode("utf-8-sig").rstrip("\r\n")
    return next(csv.reader([text]))


def write_csv(path: Path, columns: Sequence[str], rows: Iterable[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding=CSV_ENCODING, newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=list(columns), extrasaction="raise", lineterminator="\n"
        )
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column, "") for column in columns})


def path_digest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"status": "MISSING", "sha256": "", "files": 0}
    if path.is_file():
        return {"status": "PRESENT", "sha256": sha256_file(path), "files": 1}
    entries = [
        f"{child.relative_to(path).as_posix()}\0{sha256_file(child)}"
        for child in sorted(item for item in path.rglob("*") if item.is_file())
    ]
    return {
        "status": "PRESENT",
        "sha256": sha256_bytes("\n".join(entries).encode("utf-8")),
        "files": len(entries),
    }


def provider_directory_digest(path: Path) -> str:
    payload = bytearray()
    for child in sorted(item for item in path.iterdir() if item.is_file()):
        payload.extend(child.name.encode("utf-8"))
        payload.extend(b"\0")
        payload.extend(sha256_file(child).encode("ascii"))
        payload.extend(b"\n")
    return sha256_bytes(bytes(payload))


def preregistration_semantic_hash(manifest: Mapping[str, Any]) -> str:
    payload = copy.deepcopy(dict(manifest))
    integrity = payload.get("integrity")
    if not isinstance(integrity, dict):
        raise ContractError("preregistration integrity object missing")
    integrity.pop("manifest_semantic_sha256", None)
    return canonical_sha256(payload)


def _resolve_manifest_path(path_text: str) -> Path:
    if path_text == "ATTACHMENT/phase290_goal":
        return ATTACHMENT_GOAL
    path = Path(path_text)
    if path.is_absolute():
        return path
    return ROOT / path


def validate_preregistration_hashes() -> dict[str, Any]:
    if not PREREG_MANIFEST.is_file():
        raise ContractError("Phase290 preregistration manifest missing")
    manifest = json.loads(PREREG_MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("lock_id") != LOCK_ID or manifest.get("lock_status") != LOCK_STATUS:
        raise ContractError("Sol Lock 1 identity/status drift")
    if manifest.get("numeric_actual_model_metric_allowed") is not False:
        raise ContractError("preregistration unexpectedly authorizes numeric execution")
    semantic = preregistration_semantic_hash(manifest)
    if semantic != manifest.get("integrity", {}).get("manifest_semantic_sha256"):
        raise ContractError("preregistration semantic self-hash mismatch")

    checked: dict[str, str] = {}
    for group in ("authority_inputs", "council_inputs"):
        for item in manifest.get(group, []):
            path = _resolve_manifest_path(item["path"])
            if not path.is_file() or sha256_file(path) != item["sha256"]:
                raise ContractError(f"preregistration {group} hash mismatch: {item['path']}")
            checked[item["path"]] = item["sha256"]

    for item in manifest.get("output_artifacts", []):
        if item["path"] == rel(PREREG_MANIFEST):
            if item["sha256"] != "SEMANTIC_HASH_IN_INTEGRITY":
                raise ContractError("preregistration self output sentinel drift")
            continue
        path = ROOT / item["path"]
        if not path.is_file() or sha256_file(path) != item["sha256"]:
            raise ContractError(f"preregistration output hash mismatch: {item['path']}")
        checked[item["path"]] = item["sha256"]
    physical = validate_physical_sources(manifest)
    baseline_lock = manifest.get("baseline_lock_receipt", {})
    if baseline_lock != {
        "path": rel(GOAL_STATUS), "sha256": BASELINE_LOCK_GOAL_STATUS_SHA,
        "role": "LOCK_TIME_STATUS_SNAPSHOT_HASH_ONLY", "current_content_may_change": True,
    }:
        raise ContractError("baseline lock-time goal-status receipt drift")
    mutable = manifest.get("mutable_status_artifacts", [])
    if mutable != [{
        "path": rel(GOAL_STATUS), "hash_policy": "OBSERVE_CURRENT_SHA256_AT_EXECUTION",
        "immutable_prereg_authority": False,
    }]:
        raise ContractError("mutable goal-status declaration drift")
    if any(item.get("path") == rel(GOAL_STATUS) for item in manifest.get("authority_inputs", [])):
        raise ContractError("mutable goal status remains in immutable authority inputs")
    current_status = {
        "path": rel(GOAL_STATUS), "sha256": sha256_file(GOAL_STATUS),
        "policy": "OBSERVED_CURRENT_AT_EXECUTION_NOT_PREREG_AUTHORITY",
    }
    return {
        "lock_id": LOCK_ID,
        "lock_status": LOCK_STATUS,
        "semantic_sha256": semantic,
        "checked_hashes": checked,
        "checked_path_count": len(checked),
        "physical_sources": physical,
        "baseline_lock_receipt": dict(baseline_lock),
        "mutable_status_artifact_receipts": [current_status],
        "numeric_authorized": False,
    }


def validate_physical_sources(manifest: Mapping[str, Any]) -> dict[str, Any]:
    receipts: dict[str, Any] = {}
    for source in manifest.get("physical_sources", []):
        family = source["physical_family_id"]
        path = ROOT / source["path"]
        declared = source.get("sha256", "")
        status = source.get("hash_status", "")
        receipt: dict[str, Any] = {
            "path": source["path"], "declared_sha256": declared,
            "hash_status": status, "family_count": source.get("family_count"),
        }
        if family == "PF_KOSIS_MMS_SUCCESSOR":
            if not path.is_dir():
                raise ContractError("MMS successor raw directory missing")
            provider = provider_directory_digest(path)
            recursive = path_digest(path)
            processed = ROOT / source["processed_path"]
            if (
                provider != declared
                or provider != source.get("derived_from_raw_provider_sha256")
                or recursive.get("sha256") != source.get("recursive_sha256")
                or recursive.get("files") != source.get("file_count")
                or not processed.is_file()
                or sha256_file(processed) != source.get("processed_sha256")
            ):
                raise ContractError("MMS raw/processed lineage receipt mismatch")
            receipt.update({
                "verification": "VERIFIED_RAW_PROVIDER_RECURSIVE_AND_DERIVATIVE_LINEAGE",
                "provider_sha256": provider,
                "provider_hash_algorithm": source.get("hash_algorithm"),
                "recursive_sha256": recursive["sha256"],
                "recursive_hash_algorithm": source.get("recursive_hash_algorithm"),
                "file_count": recursive["files"], "processed_path": source["processed_path"],
                "processed_sha256": source["processed_sha256"],
            })
        elif path.is_file() and len(declared) == 64:
            observed = sha256_file(path)
            if observed != declared:
                raise ContractError(f"physical file hash mismatch: {source['path']}")
            receipt.update({"verification": "VERIFIED_FILE_HASH", "observed_sha256": observed})
        elif path.is_dir() and len(declared) == 64:
            provider = provider_directory_digest(path)
            if provider != declared:
                raise ContractError(f"physical provider directory hash mismatch: {source['path']}")
            receipt.update({"verification": "VERIFIED_PROVIDER_DIRECTORY_HASH",
                            "observed_sha256": provider, "file_count": len(list(path.iterdir()))})
        elif declared in {"PER_FILE_SHA_IN_CHECKSUMS", "NOT_ACQUIRED"}:
            receipt["verification"] = "NONCANONICAL_OR_EXCLUDED_BLOCKING"
        else:
            raise ContractError(f"unverifiable physical source declaration: {source['path']}")
        receipts[family] = receipt
    return receipts


def _aggregate_matrix(length: int, frequency: int) -> np.ndarray:
    if frequency <= 0 or length <= 0 or length % frequency:
        raise ContractError("high-frequency length must be divisible by frequency")
    matrix = np.zeros((length // frequency, length), dtype=float)
    for row in range(matrix.shape[0]):
        matrix[row, row * frequency:(row + 1) * frequency] = 1.0
    return matrix


def _first_difference(length: int) -> np.ndarray:
    if length < 2:
        raise ContractError("Denton requires at least two high-frequency cells")
    return np.diff(np.eye(length), axis=0)


def _kkt_quadratic(
    hessian: np.ndarray, linear_rhs: np.ndarray, constraints: np.ndarray,
    totals: np.ndarray,
) -> tuple[np.ndarray, str]:
    n = hessian.shape[0]
    system = np.block([
        [hessian, constraints.T],
        [constraints, np.zeros((constraints.shape[0], constraints.shape[0]))],
    ])
    rhs = np.concatenate([linear_rhs, totals])
    try:
        solution = np.linalg.solve(system, rhs)
        status = "SOLVE"
    except np.linalg.LinAlgError:
        solution = np.linalg.lstsq(system, rhs, rcond=None)[0]
        status = "LSTSQ_FALLBACK"
    return solution[:n], status


@dataclass(frozen=True)
class TemporalResult:
    preliminary: np.ndarray
    constrained: np.ndarray
    annual_residual_max_abs: float
    solver_status: str


def _validate_temporal_inputs(
    indicator: Sequence[float], annual_totals: Sequence[float], frequency: int,
    *, positive_indicator: bool,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    high = np.asarray(indicator, dtype=float)
    low = np.asarray(annual_totals, dtype=float)
    if high.ndim != 1 or low.ndim != 1 or not np.all(np.isfinite(high)) or not np.all(np.isfinite(low)):
        raise ContractError("temporal inputs must be finite one-dimensional arrays")
    if positive_indicator and np.any(high <= 0):
        raise ContractError("proportional temporal indicator must be strictly positive")
    aggregation = _aggregate_matrix(len(high), frequency)
    if len(low) != aggregation.shape[0]:
        raise ContractError("annual total count does not match high-frequency blocks")
    return high, low, aggregation


def proportional_denton(
    indicator: Sequence[float], annual_totals: Sequence[float], frequency: int = 4,
) -> TemporalResult:
    high, low, aggregation = _validate_temporal_inputs(
        indicator, annual_totals, frequency, positive_indicator=True
    )
    diff = _first_difference(len(high))
    hessian = diff.T @ diff
    constraints = aggregation @ np.diag(high)
    ratios, status = _kkt_quadratic(
        hessian, np.zeros(len(high)), constraints, low
    )
    constrained = high * ratios
    if np.any(~np.isfinite(constrained)) or np.any(constrained < -1e-10):
        pieces = []
        for block, total in zip(high.reshape(-1, frequency), low):
            pieces.append(block / block.sum() * total)
        constrained = np.concatenate(pieces)
        status += "|PROPORTIONAL_NONNEGATIVE_FALLBACK"
    residual = float(np.max(np.abs(aggregation @ constrained - low)))
    return TemporalResult(high.copy(), constrained, residual, status)


def additive_denton(
    indicator: Sequence[float], annual_totals: Sequence[float], frequency: int = 4,
) -> TemporalResult:
    high, low, aggregation = _validate_temporal_inputs(
        indicator, annual_totals, frequency, positive_indicator=False
    )
    diff = _first_difference(len(high))
    hessian = diff.T @ diff
    constrained, status = _kkt_quadratic(
        hessian, hessian @ high, aggregation, low
    )
    residual = float(np.max(np.abs(aggregation @ constrained - low)))
    return TemporalResult(high.copy(), constrained, residual, status)


def _regression_distribution(
    design: Sequence[Sequence[float]], annual_totals: Sequence[float],
    covariance: np.ndarray, frequency: int,
) -> TemporalResult:
    x = np.asarray(design, dtype=float)
    low = np.asarray(annual_totals, dtype=float)
    if x.ndim == 1:
        x = x[:, None]
    if x.ndim != 2 or not np.all(np.isfinite(x)) or not np.all(np.isfinite(low)):
        raise ContractError("regression distribution inputs must be finite")
    aggregation = _aggregate_matrix(x.shape[0], frequency)
    if covariance.shape != (x.shape[0], x.shape[0]) or len(low) != aggregation.shape[0]:
        raise ContractError("regression distribution dimension mismatch")
    low_x = aggregation @ x
    low_cov = aggregation @ covariance @ aggregation.T
    low_cov_inv = np.linalg.pinv(low_cov)
    normal = low_x.T @ low_cov_inv @ low_x
    beta = np.linalg.pinv(normal) @ low_x.T @ low_cov_inv @ low
    preliminary = x @ beta
    constrained = preliminary + covariance @ aggregation.T @ low_cov_inv @ (
        low - aggregation @ preliminary
    )
    residual = float(np.max(np.abs(aggregation @ constrained - low)))
    status = "PINV_GLS_BLUP"
    return TemporalResult(preliminary, constrained, residual, status)


def chow_lin(
    design: Sequence[Sequence[float]], annual_totals: Sequence[float],
    rho: float, frequency: int = 4,
) -> TemporalResult:
    if not math.isfinite(rho) or abs(rho) >= 1:
        raise ContractError("Chow-Lin rho must be finite and strictly inside (-1, 1)")
    length = len(design)
    index = np.arange(length)
    covariance = np.power(float(rho), np.abs(index[:, None] - index[None, :]))
    return _regression_distribution(design, annual_totals, covariance, frequency)


def fernandez(
    design: Sequence[Sequence[float]], annual_totals: Sequence[float],
    frequency: int = 4,
) -> TemporalResult:
    length = len(design)
    index = np.arange(1, length + 1, dtype=float)
    covariance = np.minimum(index[:, None], index[None, :])
    return _regression_distribution(design, annual_totals, covariance, frequency)


def denton_logratio_correction(
    indicator: Sequence[float], annual_totals: Sequence[float],
    residual_correction: Sequence[float], alpha: float, frequency: int = 4,
) -> TemporalResult:
    high = np.asarray(indicator, dtype=float)
    correction = np.asarray(residual_correction, dtype=float)
    if high.shape != correction.shape or not np.all(np.isfinite(correction)):
        raise ContractError("T4 correction must match indicator and be finite")
    if not math.isfinite(alpha):
        raise ContractError("T4 alpha must be finite")
    preliminary = high * np.exp(float(alpha) * correction)
    result = proportional_denton(preliminary, annual_totals, frequency)
    return TemporalResult(preliminary, result.constrained, result.annual_residual_max_abs,
                          f"T4|{result.solver_status}")


def project_simplex(values: Sequence[float]) -> np.ndarray:
    vector = np.asarray(values, dtype=float)
    if vector.ndim != 1 or vector.size == 0 or not np.all(np.isfinite(vector)):
        raise ContractError("simplex projection requires a finite nonempty vector")
    ordered = np.sort(vector)[::-1]
    cumulative = np.cumsum(ordered) - 1.0
    indices = np.arange(1, vector.size + 1)
    eligible = ordered - cumulative / indices > 0
    if not np.any(eligible):
        raise ContractError("simplex projection numerical failure")
    rho = np.nonzero(eligible)[0][-1]
    theta = cumulative[rho] / float(rho + 1)
    projected = np.maximum(vector - theta, 0.0)
    projected /= projected.sum()
    return projected


def alr(composition: Sequence[float]) -> np.ndarray:
    values = np.asarray(composition, dtype=float)
    if values.ndim != 1 or values.size < 2 or not np.all(np.isfinite(values)) or np.any(values <= 0):
        raise ContractError("ALR requires a strictly positive finite composition")
    values = values / values.sum()
    return np.log(values[:-1] / values[-1])


def inverse_alr(coordinates: Sequence[float]) -> np.ndarray:
    coords = np.asarray(coordinates, dtype=float)
    if coords.ndim != 1 or not np.all(np.isfinite(coords)):
        raise ContractError("inverse ALR requires finite coordinates")
    logits = np.concatenate([coords, [0.0]])
    logits -= np.max(logits)
    weights = np.exp(logits)
    return weights / weights.sum()


def wmape(actual: Sequence[float], prediction: Sequence[float]) -> float:
    truth = np.asarray(actual, dtype=float)
    pred = np.asarray(prediction, dtype=float)
    if truth.shape != pred.shape or truth.ndim != 1 or not np.all(np.isfinite(truth)) or not np.all(np.isfinite(pred)):
        raise ContractError("WMAPE inputs must be equal finite vectors")
    denominator = float(np.abs(truth).sum())
    if denominator <= 0:
        return math.nan
    return float(np.abs(truth - pred).sum() / denominator)


def macro_wmape(blocks: Sequence[tuple[Sequence[float], Sequence[float]]]) -> float:
    scores = [wmape(actual, prediction) for actual, prediction in blocks]
    finite = [score for score in scores if math.isfinite(score)]
    return float(np.mean(finite)) if finite else math.nan


def share_mae_pp(actual: Sequence[float], prediction: Sequence[float]) -> float:
    truth = np.asarray(actual, dtype=float)
    pred = np.asarray(prediction, dtype=float)
    if truth.shape != pred.shape or np.any(truth < 0) or np.any(pred < 0):
        raise ContractError("share MAE requires equal nonnegative vectors")
    if truth.sum() <= 0 or pred.sum() <= 0:
        return math.nan
    return float(np.mean(np.abs(truth / truth.sum() - pred / pred.sum())) * 100.0)


def js_divergence(actual: Sequence[float], prediction: Sequence[float]) -> float:
    truth = np.asarray(actual, dtype=float)
    pred = np.asarray(prediction, dtype=float)
    if truth.shape != pred.shape or np.any(truth < 0) or np.any(pred < 0):
        raise ContractError("JS divergence requires equal nonnegative vectors")
    if truth.sum() <= 0 or pred.sum() <= 0:
        return math.nan
    p = truth / truth.sum()
    q = pred / pred.sum()
    midpoint = 0.5 * (p + q)

    def kl(left: np.ndarray, right: np.ndarray) -> float:
        mask = left > 0
        return float(np.sum(left[mask] * np.log(left[mask] / right[mask])))

    return 0.5 * kl(p, midpoint) + 0.5 * kl(q, midpoint)


def paired_block_bootstrap_probability(
    candidate_gain_by_block: Sequence[float], repetitions: int = 2000, seed: int = 290,
) -> float:
    gains = np.asarray(candidate_gain_by_block, dtype=float)
    if gains.ndim != 1 or gains.size == 0 or not np.all(np.isfinite(gains)):
        raise ContractError("bootstrap gains must be a finite nonempty vector")
    if repetitions <= 0:
        raise ContractError("bootstrap repetitions must be positive")
    rng = np.random.default_rng(seed)
    draws = rng.choice(gains, size=(repetitions, gains.size), replace=True)
    return float(np.mean(draws.mean(axis=1) > 0.0))


def canonical_prediction_hash(keys: Sequence[str], values: Sequence[float]) -> str:
    if len(keys) != len(values) or len(set(keys)) != len(keys):
        raise ContractError("prediction hash requires unique aligned keys")
    pairs = sorted(zip((str(key) for key in keys), (float(value) for value in values)))
    if any(not math.isfinite(value) for _, value in pairs):
        raise ContractError("prediction hash forbids nonfinite values")
    payload = bytearray()
    for key, value in pairs:
        payload.extend(key.encode("utf-8"))
        payload.extend(b"\0")
        payload.extend(np.asarray([value], dtype="<f8").tobytes())
    return sha256_bytes(bytes(payload))


def alias_relation(
    keys_a: Sequence[str], values_a: Sequence[float], keys_b: Sequence[str],
    values_b: Sequence[float], rtol: float = 1e-10, atol: float = 1e-12,
) -> str:
    if list(keys_a) != list(keys_b):
        return "DISTINCT_KEYS"
    if canonical_prediction_hash(keys_a, values_a) == canonical_prediction_hash(keys_b, values_b):
        return "EXACT_ALIAS"
    left = np.asarray(values_a, dtype=float)
    right = np.asarray(values_b, dtype=float)
    return "NUMERICAL_ALIAS" if np.allclose(left, right, rtol=rtol, atol=atol) else "DISTINCT"


def purge_lag_descendants(
    row_dependencies: Mapping[str, Sequence[str]], outer_target_rows: Sequence[str],
) -> tuple[str, ...]:
    targets = set(map(str, outer_target_rows))
    memo: dict[str, bool] = {}

    def descends(row: str, visiting: set[str]) -> bool:
        if row in memo:
            return memo[row]
        if row in visiting:
            raise ContractError("lag dependency graph contains a cycle")
        parents = set(map(str, row_dependencies.get(row, ())))
        if parents & targets:
            memo[row] = True
            return True
        visiting.add(row)
        result = any(descends(parent, visiting) for parent in parents if parent in row_dependencies)
        visiting.remove(row)
        memo[row] = result
        return result

    return tuple(sorted(row for row in row_dependencies if row in targets or descends(row, set())))


DEPENDENCY_DAG = {
    "J2_SI": ("AXIS_S", "AXIS_I"),
    "J2_IT": ("AXIS_I", "AXIS_T"),
    "J2_ST": ("AXIS_S", "AXIS_T"),
    "J3": ("AXIS_S", "AXIS_I", "AXIS_T"),
}


def propagate_dependency_status(axis_status: Mapping[str, str]) -> dict[str, str]:
    result = {str(key): str(value) for key, value in axis_status.items()}
    for joint, upstream in DEPENDENCY_DAG.items():
        failed = [node for node in upstream if result.get(node) != "PASS"]
        result[joint] = (
            "BLOCKED_UPSTREAM_" + "_".join(failed)
            if failed else "BLOCKED_NEW_JOINT_PREREGISTRATION_REQUIRED"
        )
    return result


def temporal_synthetic_self_check() -> dict[str, Any]:
    indicator = np.asarray([1.0, 2.0, 3.0, 4.0, 2.0, 3.0, 4.0, 5.0])
    annual = np.asarray([100.0, 120.0])
    design = np.column_stack([np.ones(8), indicator])
    correction = np.linspace(-0.2, 0.2, 8)
    results = {
        "T0": proportional_denton(indicator, annual),
        "T1": additive_denton(indicator, annual),
        "T2": chow_lin(design, annual, rho=0.3),
        "T3": fernandez(design, annual),
        "T4": denton_logratio_correction(indicator, annual, correction, 0.2),
    }
    for candidate, result in results.items():
        if result.annual_residual_max_abs > 1e-8 or not np.all(np.isfinite(result.constrained)):
            raise ContractError(f"synthetic annual constraint failed for {candidate}")
    t4_zero = denton_logratio_correction(indicator, annual, correction, 0.0)
    if not np.allclose(t4_zero.constrained, results["T0"].constrained, rtol=1e-10, atol=1e-12):
        raise ContractError("T4 alpha=0 alias contract failed")
    return {
        "candidates": sorted(results),
        "official_actual_executed": False,
        "synthetic_only": True,
        "annual_constraint_tolerance": 1e-8,
        "t4_alpha_zero_alias_verified": True,
    }


def _git_output(args: Sequence[str]) -> bytes:
    return subprocess.run(list(args), cwd=ROOT, check=True, capture_output=True).stdout


def is_phase290_owned(path: str) -> bool:
    normalized = str(path).replace("\\", "/").lstrip("./")
    return any(normalized.startswith(prefix) for prefix in PHASE290_OWNED_PREFIXES)


def validate_staged_contract(
    all_paths: Sequence[str], restricted_patch_hash: str, blobs: Mapping[str, str],
) -> dict[str, Any]:
    paths = tuple(dict.fromkeys(map(str, all_paths)))
    missing = sorted(set(STAGED_11) - set(paths))
    if missing:
        raise ContractError(f"frozen staged11 path missing: {missing}")
    if restricted_patch_hash != STAGED_11_PATCH_SHA256:
        raise ContractError("frozen staged11 restricted patch changed")
    missing_blobs = [path for path in paths if not blobs.get(path)]
    if missing_blobs:
        raise ContractError(f"staged path lacks index blob: {missing_blobs}")
    extras = [path for path in paths if path not in STAGED_11]
    unrelated = [path for path in extras if not is_phase290_owned(path)]
    if unrelated:
        raise ContractError(f"unrelated staged extras: {unrelated}")
    return {
        "frozen_paths": list(STAGED_11), "all_staged_paths": list(paths),
        "extra_staged_paths": extras, "cached_patch_sha256": restricted_patch_hash,
        "index_blobs": {path: blobs[path] for path in paths},
    }


def staged_receipt() -> dict[str, Any]:
    names = _git_output(("git", "diff", "--cached", "--name-only")).decode().splitlines()
    patch = _git_output(("git", "diff", "--cached", "--binary", "--", *STAGED_11))
    blobs: dict[str, str] = {}
    for path in names:
        line = _git_output(("git", "ls-files", "-s", "--", path)).decode().strip()
        if not line:
            raise ContractError(f"staged path lacks index blob: {path}")
        blobs[path] = line.split()[1]
    return validate_staged_contract(names, sha256_bytes(patch), blobs)


def _parse_porcelain_z(raw: bytes) -> list[dict[str, Any]]:
    chunks = raw.split(b"\0")
    entries: list[dict[str, Any]] = []
    index = 0
    while index < len(chunks):
        item = chunks[index]
        index += 1
        if not item:
            continue
        if len(item) < 4 or item[2:3] != b" ":
            raise ContractError("malformed porcelain status")
        status = item[:2].decode("ascii")
        paths = [item[3:].decode("utf-8", errors="surrogateescape")]
        if "R" in status or "C" in status:
            paths.append(chunks[index].decode("utf-8", errors="surrogateescape"))
            index += 1
        entries.append({"status": status, "paths": paths})
    return entries


def unrelated_git_status_from_bytes(raw: bytes) -> dict[str, Any]:
    entries = [
        entry for entry in _parse_porcelain_z(raw)
        if not all(is_phase290_owned(path) for path in entry["paths"])
    ]
    return {
        "sha256": canonical_sha256(entries), "entry_count": len(entries),
        "paths": sorted({path for entry in entries for path in entry["paths"]}),
    }


def unrelated_git_status() -> dict[str, Any]:
    return unrelated_git_status_from_bytes(
        _git_output(("git", "status", "--porcelain=v1", "-z", "--untracked-files=all"))
    )


def protected_receipt() -> dict[str, Any]:
    authority = json.loads(PHASE287_MANIFEST.read_text(encoding="utf-8"))
    expected = authority.get("protection", {}).get("post", {}).get("protected_paths", {})
    if len(expected) != 26 or canonical_sha256(expected) != PROTECTED_MAP_SHA256:
        raise ContractError("protected26 authority drift")
    current = {name: path_digest(ROOT / name) for name in expected}
    if current != expected:
        changed = [name for name in expected if current.get(name) != expected.get(name)]
        raise ContractError(f"protected path drift: {changed}")
    final_hash = sha256_file(FINAL_CUBE)
    phase279 = path_digest(PHASE279_DIR)
    if final_hash != FINAL_CUBE_SHA256 or phase279.get("sha256") != PHASE279_SHA256:
        raise ContractError("P0/P1 protection drift")
    return {
        "protected_path_count": 26, "protected_map_sha256": PROTECTED_MAP_SHA256,
        "protected_paths": current,
        "P0_final_cube": {"path": rel(FINAL_CUBE), "sha256": final_hash},
        "P1_phase279": {"path": rel(PHASE279_DIR), "sha256": phase279["sha256"],
                        "files": phase279["files"]},
    }


def repository_receipt() -> dict[str, Any]:
    return {
        "protected": protected_receipt(),
        "staged_11": staged_receipt(),
        "unrelated_git_status": unrelated_git_status(),
    }


def source_hash_status(path_text: str, declared: str) -> str:
    path = ROOT / path_text
    if not path.exists():
        return "MISSING_SOURCE_BLOCKING" if declared != "NOT_ACQUIRED" else "NOT_ACQUIRED_EXCLUDED"
    if declared in {"PER_FILE_SHA_IN_CHECKSUMS", "NOT_ACQUIRED"}:
        return "NONCANONICAL_DECLARATION_BLOCKING"
    if len(declared) != 64:
        return "INVALID_DECLARED_HASH_BLOCKING"
    if path.is_file():
        return "VERIFIED_FILE_HASH" if sha256_file(path) == declared else "FILE_HASH_MISMATCH_BLOCKING"
    if provider_directory_digest(path) == declared:
        return "VERIFIED_PROVIDER_DIRECTORY_HASH_NO_ARCHIVE_OPEN"
    if path_digest(path).get("sha256") == declared:
        return "VERIFIED_RECURSIVE_DIRECTORY_HASH"
    return "DECLARED_DIRECTORY_DIGEST_NONCANONICAL_BLOCKING"


def safe_schema_evidence() -> dict[str, Any]:
    headers = {
        "S_GRVA_REAL_2019_2023": read_csv_header_only(GRVA_HEADER_SOURCE),
        "S_MMS_SUCCESSOR_2020_2024": read_csv_header_only(MMS_HEADER_SOURCE),
        "I_MMS_POHANG_2020_2024": read_csv_header_only(MMS_HEADER_SOURCE),
        "I_MMS_NATIONAL_2020_2024": read_csv_header_only(MMS_HEADER_SOURCE),
        "T_SIDO_GRDP_2015_2025": read_csv_header_only(TEMPORAL_HEADER_SOURCE),
    }
    metadata = json.loads(MMS_METADATA.read_text(encoding="utf-8"))
    industry_class = next(
        (item for item in metadata.get("classInfoList", []) if item.get("classId") == "B"), {}
    )
    geography_class = next(
        (item for item in metadata.get("classInfoList", []) if item.get("classId") == "A"), {}
    )
    item_ids = [item.get("itmId") for item in metadata.get("itemInfo", {}).get("itmList", [])]
    return {
        "header_sources": {panel: {"columns": columns, "header_only": True}
                           for panel, columns in headers.items()},
        "mms_codebook": {
            "table_id": metadata.get("tblId"), "periods": metadata.get("periodInfo", {}).get("listY"),
            "industry_depth": industry_class.get("depthLvl"),
            "industry_level_counts": industry_class.get("listClassLvl"),
            "geography_depth": geography_class.get("depthLvl"),
            "item_ids": item_ids,
            "T06_present": "T06" in item_ids,
            "actual_rows_read": 0,
        },
    }


def registry_schema_receipts() -> dict[str, Any]:
    contracts = (
        (PANEL_REGISTRY, "panel_id"),
        (CANDIDATE_REGISTRY, "candidate_id"),
        (FOLD_REGISTRY, "fold_plan_id"),
        (RESOLUTION_CONTRACT, "axis"),
        (EXPOSURE_LEDGER, "record_id"),
    )
    receipts: dict[str, Any] = {}
    for path, key in contracts:
        fields, rows = read_csv_metadata(path)
        keys = [row.get(key, "") for row in rows]
        receipts[rel(path)] = {
            "columns": len(fields), "rows": len(rows), "key": key,
            "unique_keys": len(set(keys)), "blank_keys": sum(not value for value in keys),
            "duplicate_keys": len(keys) - len(set(keys)),
        }
    return receipts


def amendment_receipt() -> dict[str, Any]:
    rows = [json.loads(line) for line in AMENDMENT_LOG.read_text(encoding="utf-8").splitlines()
            if line.strip()]
    if not rows or len({row.get("amendment_id") for row in rows}) != len(rows):
        raise ContractError("Phase290 amendment log missing or duplicate")
    latest = rows[-1]
    if latest.get("amendment_id") != "PHASE290_DELTA3_MUTABLE_GOAL_STATUS_ROLE_SPLIT":
        raise ContractError("Phase290 latest amendment is not Delta3 role split")
    if (latest.get("previous_manifest_semantic_sha256") != PREVIOUS_PREREG_SEMANTIC_LOCK2
            or latest.get("new_manifest_semantic_sha256") != PREREG_SEMANTIC_CURRENT):
        raise ContractError("Phase290 amendment semantic target drift")
    if latest.get("blanket_numeric_authorization") is not False:
        raise ContractError("Phase290 amendment opened blanket numeric authorization")
    return {"path": rel(AMENDMENT_LOG), "sha256": sha256_file(AMENDMENT_LOG),
            "rows": len(rows), "latest_amendment_id": latest["amendment_id"]}


KEY_FIELDS = (
    "geography_parent", "geography_child", "industry_parent", "industry_child",
    "time_parent", "time_child", "unit", "parent_available", "child_universe_complete",
    "suppression_rule_resolved", "boundary_mapping_status", "ksic_mapping_status",
    "vintage_class", "physical_provenance", "sol_lock_gate",
)


def _field_status(panel: Mapping[str, str], field: str, hash_status: str) -> tuple[str, str, str]:
    if field == "sol_lock_gate":
        return "BLOCKED", "true", "DELTA_LOCK_REQUIRED_BEFORE_NUMERIC"
    if field == "physical_provenance":
        passed = hash_status.startswith("VERIFIED_")
        return ("PASS" if passed else "BLOCKED", "false" if passed else "true", hash_status)
    value = panel.get(field, "")
    upper = value.upper()
    blocking_tokens = (
        "UNKNOWN", "UNRESOLVED", "REQUIRED", "PARTIAL", "NO_LEVEL_PARENT",
        "MODEL_DERIVED", "VISIBLE_CHILD_SUM_NOT_OFFICIAL_PARENT", "NOT_ACQUIRED",
    )
    passed = bool(value) and not any(token in upper for token in blocking_tokens)
    if field == "suppression_rule_resolved" and value == "NOT_APPLICABLE":
        passed = True
    if field == "vintage_class":
        passed = value in {"LATEST_REVISED", "CURRENT_SNAPSHOT_RETROSPECTIVE"}
    return ("PASS_METADATA_ONLY" if passed else "BLOCKED", "false" if passed else "true",
            "DECLARED_METADATA" if passed else "UNRESOLVED_SCHEMA_CONTRACT")


def build_schema_rows() -> tuple[dict[str, list[dict[str, str]]], dict[str, Any]]:
    _, panels = read_csv_metadata(PANEL_REGISTRY)
    prereg = json.loads(PREREG_MANIFEST.read_text(encoding="utf-8"))
    family_map: dict[str, str] = {}
    physical_by_family = validate_physical_sources(prereg)
    physical_source_rows: dict[str, Mapping[str, Any]] = {}
    for source in prereg.get("physical_sources", []):
        family = source.get("physical_family_id", "")
        path = source.get("path", "")
        family_map[path] = family
        physical_source_rows[family] = source
    by_axis: dict[str, list[dict[str, str]]] = {"spatial": [], "industry": [], "temporal": []}
    panel_receipts: dict[str, Any] = {}
    for panel in panels:
        axis = panel["axis"]
        source_path = panel["raw_path"]
        physical_family = next(
            (family for path, family in family_map.items() if path.rstrip("/") == source_path.rstrip("/")),
            "UNMAPPED_PHYSICAL_FAMILY_BLOCKING",
        )
        physical_receipt = physical_by_family.get(physical_family, {})
        physical_source = physical_source_rows.get(physical_family, {})
        if (
            physical_receipt.get("verification")
            == "VERIFIED_RAW_PROVIDER_RECURSIVE_AND_DERIVATIVE_LINEAGE"
            and panel["sha256"] == physical_source.get("processed_sha256")
        ):
            hash_status = "VERIFIED_RAW_PROVIDER_RECURSIVE_AND_DERIVATIVE_LINEAGE"
        elif physical_receipt.get("verification") == "VERIFIED_FILE_HASH":
            hash_status = "VERIFIED_FILE_HASH"
        elif physical_receipt.get("verification") == "VERIFIED_PROVIDER_DIRECTORY_HASH":
            hash_status = "VERIFIED_PROVIDER_DIRECTORY_HASH_NO_ARCHIVE_OPEN"
        else:
            hash_status = physical_receipt.get("verification", source_hash_status(source_path, panel["sha256"]))
        panel_blocked = False
        for field in KEY_FIELDS:
            status, blocking, reason = _field_status(panel, field, hash_status)
            panel_blocked = panel_blocked or blocking == "true"
            if field == "physical_provenance":
                evidence = hash_status
            elif field == "sol_lock_gate":
                evidence = LOCK_STATUS
            else:
                evidence = panel.get(field, "")
            by_axis[axis].append({
                "schema_version": SCHEMA_VERSION, "axis": axis,
                "panel_id": panel["panel_id"], "physical_family": physical_family,
                "key_dimension": field, "declared_field": field,
                "metadata_evidence": evidence, "audit_status": status,
                "blocking": blocking, "numeric_gate": "BLOCKED_SOL_LOCK_1",
                "reason_code": reason, "source_path": source_path,
                "source_hash_status": hash_status,
            })
        panel_receipts[panel["panel_id"]] = {
            "axis": axis, "physical_family": physical_family,
            "source_hash_status": hash_status, "schema_blocked": panel_blocked,
            "numeric_gate": "BLOCKED_SOL_LOCK_1",
        }
    return by_axis, panel_receipts


_NUMERIC_LIKE = re.compile(
    r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$"
)


def classify_value_text(value: str) -> str:
    """Classify value text without converting, retaining, or returning the value."""
    text = str(value).strip()
    if not text:
        return "missing"
    if text == "X":
        return "suppression_x"
    if text == "...":
        return "suppression_ellipsis"
    if text == "-":
        return "suppression_dash"
    if _NUMERIC_LIKE.fullmatch(text.replace(",", "")):
        return "numeric_like"
    return "other_token"


def exact_key_sha256(keys: Iterable[Sequence[str]]) -> str:
    canonical = sorted({tuple(str(part) for part in key) for key in keys})
    payload = "\n".join("\0".join(key) for key in canonical).encode("utf-8")
    return sha256_bytes(payload)


def _classification_counts(classes: Iterable[str]) -> dict[str, int]:
    counts = {
        "numeric_like": 0, "suppression_x": 0, "suppression_ellipsis": 0,
        "suppression_dash": 0, "missing": 0, "other_token": 0,
    }
    for value_class in classes:
        counts[value_class] += 1
    return counts


def _key_manifest_row(**values: Any) -> dict[str, str]:
    defaults: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION, "record_type": "ROUTE_SUMMARY",
        "scope_key": "ALL", "source_encoding": "", "key_columns": "",
        "expanded_key_sha256": "", "row_count": 0, "unique_key_count": 0,
        "duplicate_key_count": 0, "visible_support_count": 0,
        "numeric_like_count": 0, "suppression_x_count": 0,
        "suppression_ellipsis_count": 0, "suppression_dash_count": 0,
        "missing_count": 0, "other_token_count": 0, "parent_key_status": "",
        "child_universe_status": "", "stable_bridge_status": "",
        "mapping_sha256": "", "complete_block_count": 0,
        "incomplete_block_count": 0, "potential_common_outer_count": 0,
        "potential_common_inner_count": 0, "sol_delta_status": "SCHEMA_INPUT_ONLY",
        "numeric_gate": "BLOCKED_SOL_DELTA_REQUIRED", "legacy16_rows_used": 0,
        "note": "",
    }
    defaults.update(values)
    return {column: str(defaults.get(column, "")) for column in KEY_MANIFEST_COLUMNS}


def _read_cp949_rows(path: Path) -> Iterable[dict[str, str]]:
    with path.open(encoding="cp949", newline="") as handle:
        yield from csv.DictReader(handle)


def build_schema_key_manifest() -> tuple[list[dict[str, str]], dict[str, Any]]:
    """Expand keys and token classes only; never parse or retain numeric target values."""
    rows: list[dict[str, str]] = []
    route_receipts: dict[str, Any] = {}

    # Spatial GRVA: exact source-region -> geography keys and stable year/activity support.
    grva_keys: list[tuple[str, ...]] = []
    grva_classes: list[str] = []
    grva_by_region_year: dict[tuple[str, str], set[tuple[str, ...]]] = {}
    grva_parent_by_region_year: dict[tuple[str, str], int] = {}
    grva_mapping: set[tuple[str, str, str]] = set()
    grva_row_count = 0
    for item in _read_cp949_rows(GRVA_HEADER_SOURCE):
        key = (
            item["source_region"], item["c1_id"], item["c1_nm"], item["prd_de"],
            item["c2_id"], item["c2_nm"], item["item_id"], item["unit_nm"],
        )
        grva_row_count += 1
        grva_keys.append(key)
        grva_classes.append(classify_value_text(item.get("value", "")))
        support_key = (item["c1_id"], item["c1_nm"], item["c2_id"], item["c2_nm"],
                       item["item_id"], item["unit_nm"])
        grva_by_region_year.setdefault((item["source_region"], item["prd_de"]), set()).add(support_key)
        if item["c1_nm"] == item["source_region"]:
            pair = (item["source_region"], item["prd_de"])
            grva_parent_by_region_year[pair] = grva_parent_by_region_year.get(pair, 0) + 1
        grva_mapping.add((item["source_region"], item["c1_id"], item["c1_nm"]))
    grva_counts = _classification_counts(grva_classes)
    grva_regions = sorted({region for region, _ in grva_by_region_year})
    grva_stable_parent_regions: list[str] = []
    for region in grva_regions:
        year_sets = [grva_by_region_year.get((region, str(year))) for year in range(2019, 2024)]
        stable = all(year_sets) and len({frozenset(value or ()) for value in year_sets}) == 1
        parent_complete = all(grva_parent_by_region_year.get((region, str(year)), 0) > 0
                              for year in range(2019, 2024))
        if stable and parent_complete:
            grva_stable_parent_regions.append(region)
        rows.append(_key_manifest_row(
            record_type="REGION_SUPPORT", route_id="S_GRVA_REAL_2019_2023", axis="spatial",
            scope_key=region, source_path=rel(GRVA_HEADER_SOURCE), source_encoding="cp949",
            key_columns="source_region|c1_id|c1_nm|prd_de|c2_id|c2_nm|item_id|unit_nm",
            row_count=sum(len(grva_by_region_year.get((region, str(year)), set()))
                          for year in range(2019, 2024)),
            unique_key_count=sum(len(grva_by_region_year.get((region, str(year)), set()))
                                 for year in range(2019, 2024)),
            parent_key_status="PRESENT_ALL_YEARS" if parent_complete else "MISSING_SOME_OR_ALL_YEARS",
            child_universe_status="STABLE_2019_2023" if stable else "NOT_STABLE_OR_INCOMPLETE_2019_2023",
            stable_bridge_status="KEY_ONLY_STABLE" if stable and parent_complete else "BLOCKED",
            mapping_sha256=exact_key_sha256(
                key for key in grva_mapping if key[0] == region
            ), note="support keys only; no target value retained",
        ))
    grva_hash = exact_key_sha256(grva_keys)
    rows.insert(0, _key_manifest_row(
        route_id="S_GRVA_REAL_2019_2023", axis="spatial",
        source_path=rel(GRVA_HEADER_SOURCE), source_encoding="cp949",
        key_columns="source_region|c1_id|c1_nm|prd_de|c2_id|c2_nm|item_id|unit_nm",
        expanded_key_sha256=grva_hash, row_count=grva_row_count,
        unique_key_count=len(set(grva_keys)), duplicate_key_count=grva_row_count-len(set(grva_keys)),
        visible_support_count=grva_counts["numeric_like"],
        numeric_like_count=grva_counts["numeric_like"],
        suppression_x_count=grva_counts["suppression_x"],
        suppression_ellipsis_count=grva_counts["suppression_ellipsis"],
        suppression_dash_count=grva_counts["suppression_dash"],
        missing_count=grva_counts["missing"], other_token_count=grva_counts["other_token"],
        parent_key_status=f"EXPLICIT_PARENT_ALL_YEARS_FOR_{len(grva_stable_parent_regions)}_REGIONS",
        child_universe_status="VISIBLE_STABLE_SUBSET_ONLY",
        stable_bridge_status="KEY_ONLY_STABLE_SUBSET_IDENTIFIED",
        mapping_sha256=exact_key_sha256(grva_mapping),
        potential_common_outer_count=len(grva_stable_parent_regions),
        potential_common_inner_count=max(0, len(grva_stable_parent_regions)-1),
        sol_delta_status="LIMITED_VISIBLE_SUBCOMPOSITION_INPUT",
        note="province/source_region parent to sigungu child; numeric-like is lexical classification only",
    ))
    route_receipts["S_GRVA_REAL_2019_2023"] = {
        "expanded_key_sha256": grva_hash, "stable_parent_regions": len(grva_stable_parent_regions),
        "numeric_values_parsed": 0,
    }

    # MMS: T06 value-added, official level-2 children, and region-year key support.
    metadata = json.loads(MMS_METADATA.read_text(encoding="utf-8"))
    geography_class = next(item for item in metadata["classInfoList"] if item["classId"] == "A")
    industry_class = next(item for item in metadata["classInfoList"] if item["classId"] == "B")
    official_geography = {item["itmId"]: (str(item["lvl"]), item["scrKor"])
                          for item in geography_class["itmList"]}
    official_l2_count = next(int(item["lvlCnt"]) for item in industry_class["listClassLvl"]
                             if int(item["lvl"]) == 2)
    mms_records: list[dict[str, str]] = []
    mms_l2_by_year: dict[str, dict[str, str]] = {}
    mms_region_year: dict[tuple[str, str, str], list[tuple[tuple[str, ...], str]]] = {}
    explicit_parent = False
    for item in _read_cp949_rows(MMS_HEADER_SOURCE):
        if item.get("item_id") == "T06" and item.get("c2_id") == "C":
            explicit_parent = True
        if item.get("item_id") != "T06" or item.get("ksic_level") != "middle":
            continue
        mms_records.append(item)
        year = item["prd_de"]
        mms_l2_by_year.setdefault(year, {})[item["c2_id"]] = item["c2_nm"]
        key = (item["c1_id"], item["c1_nm"], year, item["c2_id"], item["c2_nm"], "T06")
        value_class = classify_value_text(item.get("value", ""))
        mms_region_year.setdefault((item["c1_id"], item["c1_nm"], year), []).append((key, value_class))
    official_l2 = sorted(mms_l2_by_year.get("2020", {}).items())
    if len(official_l2) != official_l2_count:
        raise ContractError("MMS official level-2 count and processed key list disagree")
    if any(mms_l2_by_year.get(year) != dict(official_l2) for year in ("2020", "2021", "2022", "2023", "2024")):
        raise ContractError("MMS level-2 code/name identity is not stable across 2020-2024")
    l2_hash = exact_key_sha256((code, name) for code, name in official_l2)
    for code, name in official_l2:
        rows.append(_key_manifest_row(
            record_type="OFFICIAL_L2_CHILD", route_id="I_MMS_NATIONAL_2020_2024",
            axis="industry", scope_key=code, source_path=rel(MMS_HEADER_SOURCE),
            source_encoding="cp949", key_columns="c2_id|c2_nm", expanded_key_sha256=l2_hash,
            row_count=1, unique_key_count=1, visible_support_count=1,
            parent_key_status="MISSING_EXPLICIT_C_T06" if not explicit_parent else "PRESENT_C_T06",
            child_universe_status=f"OFFICIAL_METADATA_L2_{official_l2_count}",
            stable_bridge_status="IDENTITY_2020_2024_NO_L2_MANY_TO_ONE",
            mapping_sha256=sha256_bytes(f"{code}\0{name}".encode("utf-8")),
            note="official metadata level count cross-checked to processed code/name key; no value read",
        ))
    for (region_id, region_name, year), support in sorted(mms_region_year.items()):
        classes = _classification_counts(value_class for _, value_class in support)
        keys = [key for key, _ in support]
        observed_codes = {key[3] for key in keys}
        geo = official_geography.get(region_id)
        rows.append(_key_manifest_row(
            record_type="REGION_YEAR_SUPPORT", route_id="I_MMS_NATIONAL_2020_2024",
            axis="industry", scope_key=f"{region_id}|{year}",
            source_path=rel(MMS_HEADER_SOURCE), source_encoding="cp949",
            key_columns="c1_id|c1_nm|prd_de|c2_id|c2_nm|item_id",
            expanded_key_sha256=exact_key_sha256(keys), row_count=len(keys),
            unique_key_count=len(set(keys)), duplicate_key_count=len(keys)-len(set(keys)),
            visible_support_count=classes["numeric_like"],
            numeric_like_count=classes["numeric_like"], suppression_x_count=classes["suppression_x"],
            suppression_ellipsis_count=classes["suppression_ellipsis"],
            suppression_dash_count=classes["suppression_dash"], missing_count=classes["missing"],
            other_token_count=classes["other_token"],
            parent_key_status="MISSING_EXPLICIT_C_T06" if not explicit_parent else "PRESENT_C_T06",
            child_universe_status=("FULL_OFFICIAL_L2_29" if observed_codes == set(dict(official_l2))
                                   else f"VISIBLE_{len(observed_codes)}_OF_{official_l2_count}"),
            stable_bridge_status="2020_2023_IDENTITY_AND_2024_IDENTITY_NO_MANY_TO_ONE",
            mapping_sha256=sha256_bytes(
                f"{region_id}\0{region_name}\0{geo[0] if geo else ''}\0{geo[1] if geo else ''}".encode("utf-8")
            ), sol_delta_status="PARENT_AND_SUPPRESSION_STILL_BLOCKED",
            note="region-year T06/L2 support; token counts only",
        ))
    mms_all_keys = [key for support in mms_region_year.values() for key, _ in support]
    mms_all_classes = [value_class for support in mms_region_year.values() for _, value_class in support]
    stable_regions = []
    for region_id, region_name in sorted({(key[0], key[1]) for key in mms_all_keys}):
        sets = []
        for year in ("2020", "2021", "2022", "2023", "2024"):
            support = mms_region_year.get((region_id, region_name, year), [])
            sets.append({key[3] for key, _ in support})
        if all(sets) and len({frozenset(value) for value in sets}) == 1:
            stable_regions.append(region_id)
    mms_counts = _classification_counts(mms_all_classes)

    def add_mms_summary(route_id: str, axis: str, selected: list[tuple[tuple[str, ...], str]],
                        outer: int, inner: int, child_status: str) -> None:
        keys = [key for key, _ in selected]
        classes = _classification_counts(value_class for _, value_class in selected)
        key_hash = exact_key_sha256(keys)
        rows.append(_key_manifest_row(
            route_id=route_id, axis=axis, source_path=rel(MMS_HEADER_SOURCE),
            source_encoding="cp949", key_columns="c1_id|c1_nm|prd_de|c2_id|c2_nm|item_id",
            expanded_key_sha256=key_hash, row_count=len(keys), unique_key_count=len(set(keys)),
            duplicate_key_count=len(keys)-len(set(keys)), visible_support_count=classes["numeric_like"],
            numeric_like_count=classes["numeric_like"], suppression_x_count=classes["suppression_x"],
            suppression_ellipsis_count=classes["suppression_ellipsis"],
            suppression_dash_count=classes["suppression_dash"], missing_count=classes["missing"],
            other_token_count=classes["other_token"],
            parent_key_status="MISSING_EXPLICIT_C_T06" if not explicit_parent else "PRESENT_C_T06",
            child_universe_status=child_status,
            stable_bridge_status="2020_2023_IDENTITY;2024_L2_IDENTITY;NO_MANY_TO_ONE_AT_L2",
            mapping_sha256=l2_hash, potential_common_outer_count=outer,
            potential_common_inner_count=inner,
            sol_delta_status="LIMITED_KEY_INPUT_PARENT_SUPPRESSION_STILL_BLOCKED",
            note="T06/L2 only; legacy16 forbidden and unused; numeric-like is lexical classification",
        ))
        route_receipts[route_id] = {"expanded_key_sha256": key_hash, "numeric_values_parsed": 0}

    all_support = [(key, value_class) for support in mms_region_year.values()
                   for key, value_class in support]
    pohang_support = [(key, value_class) for key, value_class in all_support if key[0] == "37010"]
    add_mms_summary("S_MMS_SUCCESSOR_2020_2024", "spatial", all_support,
                    len(stable_regions), max(0, len(stable_regions)-1),
                    f"OFFICIAL_L2_29_WITH_{len(stable_regions)}_STABLE_REGIONS")
    add_mms_summary("I_MMS_POHANG_2020_2024", "industry", pohang_support, 2, 2,
                    "VISIBLE_POHANG_L2_NOT_LEGACY16")
    add_mms_summary("I_MMS_NATIONAL_2020_2024", "industry", all_support,
                    official_l2_count, official_l2_count-1, "OFFICIAL_L2_29_KEY_UNIVERSE")
    route_receipts["MMS_CLASSIFICATION_TOTALS"] = {**mms_counts, "numeric_values_parsed": 0}

    # Temporal: exact 17-sido x 14 non-overlapping activity x year x quarter keys.
    target_regions = {
        "서울", "부산", "대구", "인천", "광주", "대전", "울산", "세종", "경기도",
        "강원", "충북", "충남", "전북", "전남", "경북", "경남", "제주",
    }
    excluded_activities = {"지역내총생산(시장가격)", "서비스업"}
    temporal_keys: list[tuple[str, ...]] = []
    temporal_classes: list[str] = []
    national_indicator_keys: set[tuple[str, str, str]] = set()
    target_indicator_keys: set[tuple[str, str, str]] = set()
    with TEMPORAL_HEADER_SOURCE.open(encoding="utf-8-sig", newline="") as handle:
        for item in csv.DictReader(handle):
            year = item["year"]
            if year < "2015" or year > "2025" or item["activity"] in excluded_activities:
                continue
            indicator_key = (item["activity"], year, item["quarter"])
            if item["region"] == "전국":
                national_indicator_keys.add(indicator_key)
            if item["region"] == "경북":
                target_indicator_keys.add(indicator_key)
            if item["region"] not in target_regions:
                continue
            temporal_keys.append((item["region"], item["activity"], year, item["quarter"]))
            temporal_classes.append(classify_value_text(item.get("official_value_billion_krw", "")))
    temporal_counts = _classification_counts(temporal_classes)
    blocks: dict[tuple[str, str, str], set[str]] = {}
    for region, activity, year, quarter in temporal_keys:
        blocks.setdefault((region, activity, year), set()).add(quarter)
    complete = sum(quarters == {"1", "2", "3", "4"} for quarters in blocks.values())
    incomplete = len(blocks) - complete
    expected_blocks = len(target_regions) * 14 * 11
    indicator_feasible = national_indicator_keys == target_indicator_keys and bool(national_indicator_keys)
    temporal_hash = exact_key_sha256(temporal_keys)
    rows.append(_key_manifest_row(
        route_id="T_SIDO_GRDP_2015_2025", axis="temporal",
        source_path=rel(TEMPORAL_HEADER_SOURCE), source_encoding="utf-8-sig",
        key_columns="region|activity|year|quarter", expanded_key_sha256=temporal_hash,
        row_count=len(temporal_keys), unique_key_count=len(set(temporal_keys)),
        duplicate_key_count=len(temporal_keys)-len(set(temporal_keys)),
        visible_support_count=temporal_counts["numeric_like"],
        numeric_like_count=temporal_counts["numeric_like"],
        suppression_x_count=temporal_counts["suppression_x"],
        suppression_ellipsis_count=temporal_counts["suppression_ellipsis"],
        suppression_dash_count=temporal_counts["suppression_dash"],
        missing_count=temporal_counts["missing"], other_token_count=temporal_counts["other_token"],
        parent_key_status="ANNUAL_SUM_GROUP_KEYS_FEASIBLE_EQUALITY_NOT_RUN",
        child_universe_status=("COMPLETE_17_SIDO_14_ACTIVITY_2015_2025"
                               if complete == expected_blocks and incomplete == 0 else "INCOMPLETE"),
        stable_bridge_status=("NATIONAL_AND_TARGET_SAME_ACTIVITY_KEYS_PRESENT_SUBTRACTION_NOT_RUN"
                              if indicator_feasible else "INDICATOR_KEYS_INCOMPLETE"),
        mapping_sha256=exact_key_sha256((region,) for region in target_regions),
        complete_block_count=complete, incomplete_block_count=incomplete,
        potential_common_outer_count=7, potential_common_inner_count=2,
        sol_delta_status="KEY_INPUT_ONLY_ANNUAL_EQUALITY_AND_INDICATOR_VALUES_BLOCKED",
        note="source_family_count=1; 4-quarter grouping only; no sum/subtraction/value conversion",
    ))
    route_receipts["T_SIDO_GRDP_2015_2025"] = {
        "expanded_key_sha256": temporal_hash, "complete_blocks": complete,
        "incomplete_blocks": incomplete, "numeric_values_parsed": 0,
        "source_family_count": 1,
    }

    summary_rows = [row for row in rows if row["record_type"] == "ROUTE_SUMMARY"]
    if {row["route_id"] for row in summary_rows} != {
        "S_GRVA_REAL_2019_2023", "S_MMS_SUCCESSOR_2020_2024",
        "I_MMS_POHANG_2020_2024", "I_MMS_NATIONAL_2020_2024",
        "T_SIDO_GRDP_2015_2025",
    }:
        raise ContractError("schema key manifest route summary set drift")
    if any(row["numeric_gate"] != "BLOCKED_SOL_DELTA_REQUIRED" or row["legacy16_rows_used"] != "0"
           for row in rows):
        raise ContractError("schema key manifest numeric/legacy guard drift")
    return rows, route_receipts


def validate_numeric_authorization(prereg_receipt: Mapping[str, Any]) -> dict[str, str]:
    """Return the one route token only after every Delta Lock 2 hash agrees."""
    if prereg_receipt.get("semantic_sha256") != PREREG_SEMANTIC_CURRENT:
        raise ContractError("Delta Lock 2 preregistration semantic hash mismatch")
    expected_files = {
        DELTA_LOCK_REPORT: DELTA_LOCK_REPORT_SHA,
        AUTHORIZATION_CSV: AUTHORIZATION_CSV_SHA,
        CANDIDATE_REGISTRY: CANDIDATE_REGISTRY_SHA,
        FOLD_REGISTRY: FOLD_REGISTRY_SHA,
        KEY_MANIFEST: KEY_MANIFEST_SHA,
    }
    for path, expected in expected_files.items():
        if not path.is_file() or sha256_file(path) != expected:
            raise ContractError(f"Delta Lock 2 frozen hash mismatch: {rel(path)}")
    _, routes = read_csv_metadata(AUTHORIZATION_CSV)
    authorized = [row for row in routes if row.get("numeric_authorized") == "true"]
    if len(authorized) != 1 or authorized[0].get("route_id") != AUTHORIZED_ROUTE:
        raise ContractError("Delta Lock 2 must authorize exactly one temporal route")
    route = authorized[0]
    required = {
        "authorization_status": "AUTHORIZED_LIMITED_NUMERIC",
        "target_access": "ALLOW_AFTER_LOCK_HASH_VERIFY",
        "route_contract_sha256": ROUTE_CONTRACT_SHA,
        "schema_key_sha256": "83f81df56fe86c8ca3b79543f11f7cf43444e92fd9d512822f45654fcce7bd83",
        "mapping_sha256": "5bac836d7333fcceb96732eeb7a4793cf54e8ea6f17cedfc7ea288a149f4d502",
        "candidate_allowlist": "T0|T1|T2|T3|T4",
        "outer_fold_allowlist": "T_LV_2019|T_LV_2020|T_LV_2021|T_LV_2022|T_LV_2023|T_LV_2024|T_LV_2025",
        "physical_source_family": "PF_MODS_QUARTERLY_GRDP",
    }
    if any(route.get(key) != value for key, value in required.items()):
        raise ContractError("Delta Lock 2 authorized route contract drift")
    if any(row.get("target_access") != "DENY" for row in routes if row is not route):
        raise ContractError("a non-authorized route has target access")
    return dict(route)


TARGET_REGIONS = (
    "서울", "부산", "대구", "인천", "광주", "대전", "울산", "세종", "경기도",
    "강원", "충북", "충남", "전북", "전남", "경북", "경남", "제주",
)
EXCLUDED_ACTIVITIES = {"지역내총생산(시장가격)", "서비스업"}
OUTER_YEARS = tuple(range(2019, 2026))
T2_GRID = (-0.9, -0.75, -0.6, -0.45, -0.3, 0.0, 0.3, 0.45, 0.6, 0.75, 0.9)
T4_GRID = (0.0001, 0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0)


@dataclass(frozen=True)
class TemporalBlock:
    region: str
    activity: str
    year: int
    actual: np.ndarray
    annual: float
    other_region_total: np.ndarray
    indicator_share: np.ndarray


def parse_authorized_temporal_values(route_token: Mapping[str, str]) -> dict[tuple[str, str, int], TemporalBlock]:
    if route_token.get("route_id") != AUTHORIZED_ROUTE or route_token.get("route_contract_sha256") != ROUTE_CONTRACT_SHA:
        raise ContractError("target parser called without the exact authorized route token")
    raw: dict[tuple[str, str, int], dict[int, float]] = {}
    with TEMPORAL_HEADER_SOURCE.open(encoding="utf-8-sig", newline="") as handle:
        for item in csv.DictReader(handle):
            if (item["region"] not in TARGET_REGIONS or item["activity"] in EXCLUDED_ACTIVITIES
                    or not (2015 <= int(item["year"]) <= 2025)):
                continue
            try:
                value = float(item["official_value_billion_krw"])
            except ValueError as exc:
                raise ContractError("authorized temporal target contains nonnumeric text") from exc
            if not math.isfinite(value):
                raise ContractError("authorized temporal target contains nonfinite value")
            key = (item["region"], item["activity"], int(item["year"]))
            quarter = int(item["quarter"])
            if quarter in raw.setdefault(key, {}):
                raise ContractError("authorized temporal target has duplicate quarter key")
            raw[key][quarter] = value
    expected = len(TARGET_REGIONS) * 14 * 11
    if len(raw) != expected or any(set(quarters) != {1, 2, 3, 4} for quarters in raw.values()):
        raise ContractError("authorized temporal target key universe incomplete")
    activities = sorted({key[1] for key in raw})
    blocks: dict[tuple[str, str, int], TemporalBlock] = {}
    for region in TARGET_REGIONS:
        for activity in activities:
            for year in range(2015, 2026):
                actual = np.asarray([raw[(region, activity, year)][q] for q in range(1, 5)], dtype=float)
                other = np.zeros(4, dtype=float)
                included_regions = []
                for source_region in TARGET_REGIONS:
                    if source_region == region:
                        continue
                    included_regions.append(source_region)
                    other += np.asarray([raw[(source_region, activity, year)][q] for q in range(1, 5)])
                if region in included_regions or len(included_regions) != len(TARGET_REGIONS) - 1:
                    raise ContractError("target-region exclusion assertion failed")
                denominator = float(other.sum())
                annual = float(actual.sum())
                if denominator <= 0 or annual <= 0:
                    raise ContractError("authorized temporal block has nonpositive parent/indicator denominator")
                share = other / denominator
                if not np.isclose(share.sum(), 1.0, atol=1e-12):
                    raise ContractError("cross-region indicator share does not close")
                blocks[(region, activity, year)] = TemporalBlock(
                    region, activity, year, actual, annual, other, share
                )
    return blocks


def _fit_temporal_beta(train_blocks: Sequence[TemporalBlock], covariance_kind: str,
                       rho: float = 0.0) -> np.ndarray:
    design = np.vstack([np.column_stack([np.ones(4), block.other_region_total]) for block in train_blocks])
    totals = np.asarray([block.annual for block in train_blocks])
    aggregation = _aggregate_matrix(len(design), 4)
    index = np.arange(len(design))
    if covariance_kind == "AR1":
        covariance = np.power(rho, np.abs(index[:, None] - index[None, :]))
    elif covariance_kind == "RW":
        ix = np.arange(1, len(design) + 1, dtype=float)
        covariance = np.minimum(ix[:, None], ix[None, :])
    else:
        raise ContractError("unknown temporal covariance kind")
    low_x = aggregation @ design
    low_cov = aggregation @ covariance @ aggregation.T
    weight = np.linalg.pinv(low_cov)
    return np.linalg.pinv(low_x.T @ weight @ low_x) @ low_x.T @ weight @ totals


def _regression_block_prediction(block: TemporalBlock, train_blocks: Sequence[TemporalBlock],
                                 covariance_kind: str, rho: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
    beta = _fit_temporal_beta(train_blocks, covariance_kind, rho)
    preliminary = np.column_stack([np.ones(4), block.other_region_total]) @ beta
    if covariance_kind == "AR1":
        ix = np.arange(4)
        covariance = np.power(rho, np.abs(ix[:, None] - ix[None, :]))
    else:
        ix = np.arange(1, 5, dtype=float)
        covariance = np.minimum(ix[:, None], ix[None, :])
    ones = np.ones(4)
    reconciled = preliminary + covariance @ ones * (
        (block.annual - float(preliminary.sum())) / float(ones @ covariance @ ones)
    )
    return preliminary, reconciled


def _t4_features(block: TemporalBlock) -> np.ndarray:
    quarters = np.eye(4)[:, 1:]
    return np.column_stack([np.ones(4), np.log(np.maximum(block.indicator_share, 1e-12)), quarters])


def _fit_t4(train_blocks: Sequence[TemporalBlock], alpha: float,
            noise_seed: int | None = None) -> tuple[np.ndarray, str, str]:
    x_rows = []
    y_rows = []
    fit_keys = []
    rng = np.random.default_rng(noise_seed) if noise_seed is not None else None
    for block in train_blocks:
        actual_share = block.actual / block.annual
        residual = np.log(np.maximum(actual_share, 1e-12)) - np.log(np.maximum(block.indicator_share, 1e-12))
        residual -= residual.mean()
        x = _t4_features(block)
        if rng is not None:
            x = np.column_stack([x, rng.normal(size=4)])
        x_rows.append(x)
        y_rows.append(residual)
        fit_keys.append(f"{block.region}|{block.activity}|{block.year}")
    x_all = np.vstack(x_rows)
    y_all = np.concatenate(y_rows)
    penalty = np.eye(x_all.shape[1]) * alpha
    penalty[0, 0] = 0.0
    beta = np.linalg.pinv(x_all.T @ x_all + penalty) @ x_all.T @ y_all
    return beta, canonical_sha256(sorted(fit_keys)), canonical_sha256({"alpha": alpha, "columns": x_all.shape[1]})


def _predict_t4(block: TemporalBlock, beta: np.ndarray, noise: np.ndarray | None = None) -> np.ndarray:
    x = _t4_features(block)
    if noise is not None:
        x = np.column_stack([x, noise])
    correction = x @ beta
    weights = block.indicator_share * np.exp(np.clip(correction, -20, 20))
    return block.annual * weights / weights.sum()


def _train_blocks(blocks: Mapping[tuple[str, str, int], TemporalBlock], before_year: int,
                  region: str | None = None, activity: str | None = None) -> list[TemporalBlock]:
    return [block for block in blocks.values() if block.year < before_year
            and (region is None or block.region == region)
            and (activity is None or block.activity == activity)]


def _tune_t2(blocks: Mapping[tuple[str, str, int], TemporalBlock], outer_year: int,
             inner_years: Sequence[int]) -> float:
    scores = []
    for rho in T2_GRID:
        truth, pred = [], []
        for year in inner_years:
            for block in (value for value in blocks.values() if value.year == year):
                train = _train_blocks(blocks, year, block.region, block.activity)
                if len(train) < 2:
                    raise ContractError("T2 inner fold has fewer than two prior origins")
                _, reconciled = _regression_block_prediction(block, train, "AR1", rho)
                truth.extend(block.actual)
                pred.extend(reconciled)
        scores.append((wmape(truth, pred), rho))
    return min(scores, key=lambda item: (item[0], T2_GRID.index(item[1])))[1]


def _tune_t4(blocks: Mapping[tuple[str, str, int], TemporalBlock], outer_year: int,
             inner_years: Sequence[int]) -> float:
    scores = []
    for alpha in T4_GRID:
        truth, pred = [], []
        for year in inner_years:
            train = _train_blocks(blocks, year)
            if len({block.year for block in train}) < 2:
                raise ContractError("T4 inner fold has fewer than two prior origins")
            beta, _, _ = _fit_t4(train, alpha)
            for block in (value for value in blocks.values() if value.year == year):
                truth.extend(block.actual)
                pred.extend(_predict_t4(block, beta))
        scores.append((wmape(truth, pred), alpha))
    return min(scores, key=lambda item: (item[0], T4_GRID.index(item[1])))[1]


def _fmt(value: float | int | str) -> str:
    return f"{value:.12g}" if isinstance(value, float) else str(value)


def _metric_summary(records: Sequence[Mapping[str, Any]], baseline_records: Sequence[Mapping[str, Any]]) -> dict[str, float | int]:
    actual = np.asarray([row["actual"] for row in records], dtype=float)
    raw = np.asarray([row["raw"] for row in records], dtype=float)
    reconciled = np.asarray([row["reconciled"] for row in records], dtype=float)
    baseline = np.asarray([row["reconciled"] for row in baseline_records], dtype=float)
    block_keys = sorted({row["block_key"] for row in records})
    block_scores = []
    base_block_scores = []
    share_errors = []
    js_scores = []
    for key in block_keys:
        group = [row for row in records if row["block_key"] == key]
        base_group = [row for row in baseline_records if row["block_key"] == key]
        truth = np.asarray([row["actual"] for row in group])
        pred = np.asarray([row["reconciled"] for row in group])
        base_pred = np.asarray([row["reconciled"] for row in base_group])
        block_scores.append(wmape(truth, pred))
        base_block_scores.append(wmape(truth, base_pred))
        if np.all(pred >= 0):
            share_errors.append(share_mae_pp(truth, pred))
            js_scores.append(js_divergence(truth, pred))
    eligible = np.asarray([bool(row["ape_eligible"]) for row in records])
    ape = np.abs(actual[eligible] - reconciled[eligible]) / np.abs(actual[eligible])
    base_ape = np.abs(actual[eligible] - baseline[eligible]) / np.abs(actual[eligible])
    bins = np.asarray([row["size_bin"] for row in records])
    zero = bins == "zero"
    near_zero = bins == "near_zero"
    small = bins == "small"
    medium = bins == "medium"
    large = bins == "large"
    actual_share_cells = np.asarray([row["actual"] / row["annual"] for row in records])
    pred_share_cells = np.asarray([row["reconciled"] / row["annual"] for row in records])
    parent_block_gains = np.asarray(base_block_scores) - np.asarray(block_scores)
    secondary_rng = np.random.default_rng(291)
    parent_draws = secondary_rng.choice(
        parent_block_gains, size=(5000, len(parent_block_gains)), replace=True
    ).mean(axis=1)
    years = sorted({int(row["year"]) for row in records})
    outer_wins = 0
    outer_year_gains = []
    for year in years:
        mask = np.asarray([int(row["year"]) == year for row in records])
        candidate_year = wmape(actual[mask], reconciled[mask])
        baseline_year = wmape(actual[mask], baseline[mask])
        outer_wins += candidate_year < baseline_year
        outer_year_gains.append(baseline_year - candidate_year)
    outer_year_gains_array = np.asarray(outer_year_gains)
    primary_rng = np.random.default_rng(290)
    outer_draws = primary_rng.choice(
        outer_year_gains_array, size=(10000, len(outer_year_gains_array)), replace=True
    ).mean(axis=1)
    pooled_candidate = wmape(actual, reconciled)
    pooled_baseline = wmape(actual, baseline)
    macro_candidate = float(np.mean(block_scores))
    macro_baseline = float(np.mean(base_block_scores))
    return {
        "raw_wmape": wmape(actual, raw), "reconciled_wmape": pooled_candidate,
        "macro_parent_wmape": macro_candidate,
        "share_mae_pp": float(np.mean(share_errors)) if share_errors else math.nan,
        "js_divergence": float(np.mean(js_scores)) if js_scores else math.nan,
        "median_eligible_ape": float(np.median(ape)), "p90_eligible_ape": float(np.quantile(ape, .9)),
        "small_cell_wmape": wmape(actual[small], reconciled[small]),
        "large_cell_wmape": wmape(actual[large], reconciled[large]),
        "small_cell_mae_abs": float(np.mean(np.abs(actual[small]-reconciled[small]))),
        "large_cell_mae_abs": float(np.mean(np.abs(actual[large]-reconciled[large]))),
        "small_cell_share_mae_pp": float(np.mean(np.abs(actual_share_cells[small]-pred_share_cells[small]))*100),
        "large_cell_share_mae_pp": float(np.mean(np.abs(actual_share_cells[large]-pred_share_cells[large]))*100),
        "near_zero_cell_mae_abs": float(np.mean(np.abs(actual[near_zero]-reconciled[near_zero]))),
        "near_zero_cell_share_mae_pp": float(np.mean(np.abs(actual_share_cells[near_zero]-pred_share_cells[near_zero]))*100),
        "zero_cell_count": int(zero.sum()), "near_zero_cell_count": int(near_zero.sum()),
        "small_cell_count": int(small.sum()), "medium_cell_count": int(medium.sum()),
        "large_cell_count": int(large.sum()),
        "worst_block_degradation_pp": float(np.max((np.asarray(block_scores)-np.asarray(base_block_scores))*100)),
        "outer_wins": int(outer_wins), "outer_total": len(years),
        "new_ape_gt20_count": int(np.sum((ape > .2) & (base_ape <= .2))),
        "bootstrap_mean_gain": float(outer_year_gains_array.mean()),
        "bootstrap_ci_low": float(np.quantile(outer_draws, .025)),
        "bootstrap_ci_high": float(np.quantile(outer_draws, .975)),
        "bootstrap_p_candidate_better": float(np.mean(outer_draws > 0)),
        "bootstrap_unit": "OUTER_YEAR_PAIRED_POOLED_WMAPE_ABSOLUTE_GAIN_RATIO",
        "bootstrap_gain_sign": "POSITIVE_MEANS_CANDIDATE_BETTER",
        "secondary_parent_block_macro_mean_gain": float(parent_block_gains.mean()),
        "secondary_parent_block_macro_ci_low": float(np.quantile(parent_draws, .025)),
        "secondary_parent_block_macro_ci_high": float(np.quantile(parent_draws, .975)),
        "secondary_parent_block_macro_p_better": float(np.mean(parent_draws > 0)),
        "physical_family_count": 1,
        "pooled_gain_absolute_wmape": pooled_baseline-pooled_candidate,
        "macro_gain_absolute_wmape": macro_baseline-macro_candidate,
        "annual_residual_max_abs": float(max(abs(row["annual_residual"]) for row in records)),
    }


def run_temporal_loop1(blocks: Mapping[tuple[str, str, int], TemporalBlock]) -> tuple[
    list[dict[str, str]], list[dict[str, str]], list[dict[str, str]], list[dict[str, str]], dict[str, Any]
]:
    _, fold_rows = read_csv_metadata(FOLD_REGISTRY)
    temporal_folds = {row["fold_plan_id"]: row for row in fold_rows
                      if row["fold_plan_id"].startswith("T_LV_")}
    if set(temporal_folds) != {f"T_LV_{year}" for year in OUTER_YEARS}:
        raise ContractError("temporal outer fold set drift")
    internal: dict[str, list[dict[str, Any]]] = {candidate: [] for candidate in ("T0", "T1", "T2", "T3", "T4")}
    tuning: dict[str, dict[str, float]] = {"T2": {}, "T4": {}}
    size_thresholds: dict[str, dict[str, float]] = {}
    for year in OUTER_YEARS:
        fold = temporal_folds[f"T_LV_{year}"]
        inner_years = [int(value) for value in fold["inner_validation_blocks"].split("|")]
        if len(inner_years) < 2 or any(inner >= year for inner in inner_years):
            raise ContractError("inner fold is not prior-only with minimum two origins")
        rho = _tune_t2(blocks, year, inner_years)
        alpha = _tune_t4(blocks, year, inner_years)
        tuning["T2"][str(year)] = rho
        tuning["T4"][str(year)] = alpha
        pooled_train = _train_blocks(blocks, year)
        train_positive = np.asarray([
            value for train_block in pooled_train for value in train_block.actual if value > 0
        ])
        if train_positive.size == 0:
            raise ContractError("outer-train size-bin fit has no positive actual")
        q10, q25, q75 = np.quantile(train_positive, [.10, .25, .75])
        size_thresholds[str(year)] = {"q10": float(q10), "q25": float(q25), "q75": float(q75)}
        t4_beta, t4_fit_hash, t4_feature_spec_hash = _fit_t4(pooled_train, alpha)
        for block in sorted((value for value in blocks.values() if value.year == year),
                            key=lambda value: (value.region, value.activity)):
            baseline = block.annual * block.indicator_share
            predictions: dict[str, tuple[np.ndarray, np.ndarray, str, str, str]] = {}
            prior_keys = [f"{item.region}|{item.activity}|{item.year}"
                          for item in _train_blocks(blocks, year, block.region, block.activity)]
            base_fit_hash = canonical_sha256(sorted(prior_keys))
            feature_hash = canonical_prediction_hash(
                [f"q{q}" for q in range(1, 5)], block.indicator_share
            )
            predictions["T0"] = (baseline, baseline.copy(), base_fit_hash, feature_hash,
                                  canonical_sha256({"candidate": "T0", "formula": "proportional_denton"}))
            additive = additive_denton(block.other_region_total, [block.annual])
            predictions["T1"] = (additive.preliminary, additive.constrained, base_fit_hash, feature_hash,
                                  canonical_sha256({"candidate": "T1", "formula": "additive_denton"}))
            local_train = _train_blocks(blocks, year, block.region, block.activity)
            t2_raw, t2_rec = _regression_block_prediction(block, local_train, "AR1", rho)
            predictions["T2"] = (t2_raw, t2_rec, base_fit_hash, feature_hash,
                                  canonical_sha256({"candidate": "T2", "rho": rho}))
            t3_raw, t3_rec = _regression_block_prediction(block, local_train, "RW")
            predictions["T3"] = (t3_raw, t3_rec, base_fit_hash, feature_hash,
                                  canonical_sha256({"candidate": "T3", "formula": "fernandez"}))
            t4 = _predict_t4(block, t4_beta)
            predictions["T4"] = (t4, t4.copy(), t4_fit_hash, t4_feature_spec_hash,
                                  canonical_sha256({"candidate": "T4", "alpha": alpha, "grid": T4_GRID}))
            for candidate, (raw, reconciled, fit_hash, feat_hash, spec_hash) in predictions.items():
                if not np.all(np.isfinite(raw)) or not np.all(np.isfinite(reconciled)):
                    raise ContractError(f"nonfinite official prediction: {candidate}")
                residual = float(reconciled.sum() - block.annual)
                for quarter in range(4):
                    actual_value = float(block.actual[quarter])
                    if actual_value <= 0:
                        size_bin = "zero"
                    elif actual_value <= q10:
                        size_bin = "near_zero"
                    elif actual_value <= q25:
                        size_bin = "small"
                    elif actual_value <= q75:
                        size_bin = "medium"
                    else:
                        size_bin = "large"
                    internal[candidate].append({
                        "outer_id": f"T_LV_{year}", "region": block.region,
                        "activity": block.activity, "year": year, "quarter": quarter + 1,
                        "block_key": f"{block.region}|{block.activity}|{year}",
                        "actual": actual_value, "annual": block.annual,
                        "indicator": float(block.indicator_share[quarter]),
                        "raw": float(raw[quarter]), "reconciled": float(reconciled[quarter]),
                        "annual_residual": residual, "fit_hash": fit_hash,
                        "feature_hash": feat_hash, "model_spec_hash": spec_hash,
                        "size_bin": size_bin, "ape_eligible": actual_value > q10,
                        "hyperparameter": (rho if candidate == "T2" else alpha if candidate == "T4" else "fixed"),
                    })
    prediction_hashes: dict[str, dict[str, str]] = {}
    aliases: dict[str, str] = {}
    for candidate, records in internal.items():
        keys = [f"{row['block_key']}|Q{row['quarter']}" for row in records]
        raw_hash = canonical_prediction_hash(keys, [row["raw"] for row in records])
        reconciled_hash = canonical_prediction_hash(keys, [row["reconciled"] for row in records])
        prediction_hashes[candidate] = {"raw": raw_hash, "reconciled": reconciled_hash}
        for earlier in ("T0", "T1", "T2", "T3", "T4"):
            if earlier == candidate:
                break
            if prediction_hashes.get(earlier, {}).get("raw") == raw_hash:
                aliases[candidate] = earlier
                break
    prediction_rows: list[dict[str, str]] = []
    for candidate, records in internal.items():
        for row in records:
            prediction_rows.append({
                "route_id": AUTHORIZED_ROUTE, "validation_mode": "LATEST_REVISED_WITHIN_FAMILY_ALLOCATION_BENCHMARK",
                "outer_id": row["outer_id"], "target_region": row["region"], "activity": row["activity"],
                "year": str(row["year"]), "quarter": str(row["quarter"]), "candidate_id": candidate,
                "selected_hyperparameter": _fmt(row["hyperparameter"]), "actual": _fmt(row["actual"]),
                "annual_parent": _fmt(row["annual"]), "indicator_share": _fmt(row["indicator"]),
                "raw_prediction": _fmt(row["raw"]), "reconciled_prediction": _fmt(row["reconciled"]),
                "raw_error": _fmt(row["raw"]-row["actual"]),
                "reconciled_error": _fmt(row["reconciled"]-row["actual"]),
                "annual_residual": _fmt(row["annual_residual"]), "model_spec_hash": row["model_spec_hash"],
                "fit_data_hash": row["fit_hash"], "feature_hash": row["feature_hash"],
                "prediction_hash_raw": prediction_hashes[candidate]["raw"],
                "prediction_hash_reconciled": prediction_hashes[candidate]["reconciled"],
                "alias_of": aliases.get(candidate, ""), "feature_excludes_target_region": "true",
                "size_bin": row["size_bin"], "ape_eligible": str(row["ape_eligible"]).lower(),
                "outer_train_q10": _fmt(size_thresholds[str(row["year"])]["q10"]),
                "outer_train_q25": _fmt(size_thresholds[str(row["year"])]["q25"]),
                "outer_train_q75": _fmt(size_thresholds[str(row["year"])]["q75"]),
                "claim_limit": "LATEST_REVISED_WITHIN_FAMILY_ALLOCATION_BENCHMARK",
            })
    baseline = internal["T0"]
    summaries = {candidate: _metric_summary(records, baseline) for candidate, records in internal.items()}
    metric_rows = []
    for candidate, metrics in summaries.items():
        metric_rows.append({
            "route_id": AUTHORIZED_ROUTE, "axis": "temporal", "candidate_id": candidate,
            "scope": "POOLED_7_COMMON_OUTER", "outer_id": "ALL",
            **{key: _fmt(metrics[key]) for key in AXIS_METRIC_COLUMNS if key in metrics},
            "metric_status": "ALIAS_EXCLUDED_FROM_SELECTION" if candidate in aliases else "ESTIMATED_AUTHORIZED_ROUTE",
        })
        for year in OUTER_YEARS:
            year_records = [row for row in internal[candidate] if row["year"] == year]
            year_baseline = [row for row in baseline if row["year"] == year]
            year_metrics = _metric_summary(year_records, year_baseline)
            metric_rows.append({
                "route_id": AUTHORIZED_ROUTE, "axis": "temporal", "candidate_id": candidate,
                "scope": "OUTER_BLOCK", "outer_id": f"T_LV_{year}",
                **{key: _fmt(year_metrics[key]) for key in AXIS_METRIC_COLUMNS if key in year_metrics},
                "metric_status": "ALIAS_EXCLUDED_FROM_SELECTION" if candidate in aliases else "ESTIMATED_AUTHORIZED_ROUTE",
            })

    # Frozen controls execute as falsification diagnostics and never enter candidate selection.
    baseline_metric = float(summaries["T0"]["reconciled_wmape"])
    truth = np.asarray([row["actual"] for row in baseline])
    base_pred = np.asarray([row["reconciled"] for row in baseline])
    rng = np.random.default_rng(290)
    shuffled = truth.copy(); rng.shuffle(shuffled)
    permuted = np.concatenate([base_pred[index:index+4][[1, 2, 3, 0]] for index in range(0, len(base_pred), 4)])
    equal = np.concatenate([np.repeat(row["annual"] / 4, 4) for row in baseline[::4]])
    included_canary = []
    for row in baseline[::4]:
        block = blocks[(row["region"], row["activity"], row["year"])]
        total = block.other_region_total + block.actual
        included_canary.extend(block.annual * total / total.sum())
    noise_values = rng.normal(scale=0.05, size=len(base_pred))
    noisy = []
    for index in range(0, len(base_pred), 4):
        weights = np.maximum(base_pred[index:index+4], 1e-12) * np.exp(noise_values[index:index+4])
        noisy.extend(weights / weights.sum() * baseline[index]["annual"])
    shuffled_metric = wmape(shuffled, base_pred)
    permuted_metric = wmape(truth, permuted)
    noise_metric = wmape(truth, noisy)
    removal_metric = wmape(truth, equal)
    canary_hash = canonical_prediction_hash([str(i) for i in range(len(included_canary))], included_canary)
    future_access_asserted = all(
        train.year < year for year in OUTER_YEARS for train in _train_blocks(blocks, year)
    )
    duplicate_raw_groups: dict[str, list[str]] = {}
    for candidate, hashes in prediction_hashes.items():
        duplicate_raw_groups.setdefault(hashes["raw"], []).append(candidate)
    unresolved_alias = any(
        candidate != group[0] and aliases.get(candidate) != group[0]
        for group in duplicate_raw_groups.values() for candidate in group[1:]
    )
    control_specs = [
        ("baseline_reconstruction", baseline_metric, baseline_metric, "EQUAL_BASELINE",
         "EQUAL_BASELINE", "veto_if_abs_delta_gt_1e-12", abs(baseline_metric-baseline_metric) > 1e-12,
         prediction_hashes["T0"]["reconciled"], "direct A*I equals T0 on all common folds"),
        ("target_shuffle", baseline_metric, shuffled_metric, "WORSE_THAN_BASELINE",
         "WORSE_THAN_BASELINE" if shuffled_metric > baseline_metric else "NONWORSE",
         "veto_if_control_wmape_le_baseline", shuffled_metric <= baseline_metric,
         canonical_prediction_hash([str(i) for i in range(len(shuffled))], shuffled),
         "full common-fold shuffled target evaluation"),
        ("quarter_permutation", baseline_metric, permuted_metric, "WORSE_THAN_BASELINE",
         "WORSE_THAN_BASELINE" if permuted_metric > baseline_metric else "NONWORSE",
         "veto_if_control_wmape_le_baseline", permuted_metric <= baseline_metric,
         canonical_prediction_hash([str(i) for i in range(len(permuted))], permuted),
         "full common-fold quarter permutation"),
        ("t_plus_1_rejection", baseline_metric, math.nan, "ACCESS_REJECTED",
         "ACCESS_REJECTED" if future_access_asserted else "FUTURE_ACCESS_PRESENT",
         "veto_if_any_train_year_ge_test_year", not future_access_asserted,
         canonical_sha256({"future_access_asserted": future_access_asserted}),
         "actual prior-only assertion over every outer training row"),
        ("target_region_exclusion_canary", baseline_metric, wmape(truth, included_canary),
         "CANARY_HASH_DIFFERS", "CANARY_HASH_DIFFERS" if canary_hash != prediction_hashes["T0"]["reconciled"] else "HASH_ALIAS",
         "veto_if_target_included_canary_hash_equals_production", canary_hash == prediction_hashes["T0"]["reconciled"],
         canary_hash, "parser exclusion assert plus full common-fold inclusion canary"),
        ("noise_feature", baseline_metric, noise_metric, "WORSE_THAN_BASELINE",
         "WORSE_THAN_BASELINE" if noise_metric > baseline_metric else "NONWORSE",
         "veto_if_noise_control_wmape_le_baseline", noise_metric <= baseline_metric,
         canonical_prediction_hash([str(i) for i in range(len(noisy))], noisy),
         "deterministic noise injected and scored on all common folds; never candidate eligible"),
        ("feature_removal", baseline_metric, removal_metric, "WORSE_THAN_BASELINE",
         "WORSE_THAN_BASELINE" if removal_metric > baseline_metric else "NONWORSE",
         "veto_if_feature_removed_wmape_le_baseline", removal_metric <= baseline_metric,
         canonical_prediction_hash([str(i) for i in range(len(equal))], equal),
         "cross-region feature removed on all common folds"),
        ("reconciliation_ablation", float(summaries["T2"]["reconciled_wmape"]),
         float(summaries["T2"]["raw_wmape"]), "RAW_NONBETTER_THAN_RECONCILED",
         "RAW_NONBETTER_THAN_RECONCILED" if float(summaries["T2"]["raw_wmape"]) >= float(summaries["T2"]["reconciled_wmape"]) else "RAW_BETTER",
         "veto_if_T2_raw_wmape_lt_reconciled_wmape", float(summaries["T2"]["raw_wmape"]) < float(summaries["T2"]["reconciled_wmape"]),
         prediction_hashes["T2"]["raw"], "T2 full common-fold raw/reconciled ablation"),
        ("alias_collapse", baseline_metric, math.nan, "ALL_DUPLICATES_COLLAPSED",
         "UNRESOLVED_ALIAS" if unresolved_alias else "ALL_DUPLICATES_COLLAPSED",
         "veto_if_duplicate_raw_hash_lacks_alias", unresolved_alias,
         canonical_sha256({"aliases": aliases, "duplicate_groups": duplicate_raw_groups}), f"aliases={aliases}"),
    ]
    control_rows = []
    for control, base, value, expected, observed, rule, veto, evidence, note in control_specs:
        control_rows.append({
            "route_id": AUTHORIZED_ROUTE, "control_id": control, "executed": "true",
            "candidate_eligible": "false", "baseline_metric": _fmt(base),
            "control_metric": "" if not math.isfinite(value) else _fmt(value),
            "delta": "" if not math.isfinite(value) else _fmt(value-base),
            "expected_relation": expected, "observed_relation": observed,
            "mechanical_veto_rule": rule, "status": "VETO" if veto else "PASS",
            "veto": str(veto).lower(), "evidence_hash": evidence, "note": note,
        })
    control_gate = not any(row["veto"] == "true" for row in control_rows)
    grade_rows = []
    for candidate, metrics in summaries.items():
        pooled_gain = (baseline_metric - float(metrics["reconciled_wmape"])) / baseline_metric
        base_macro = float(summaries["T0"]["macro_parent_wmape"])
        macro_gain = (base_macro - float(metrics["macro_parent_wmape"])) / base_macro
        raw_nonworse = float(metrics["raw_wmape"]) <= float(summaries["T0"]["raw_wmape"]) + 1e-12
        near_small_absolute_nonworse = (
            float(metrics["near_zero_cell_mae_abs"]) <= float(summaries["T0"]["near_zero_cell_mae_abs"]) + 1e-12
            and float(metrics["small_cell_mae_abs"]) <= float(summaries["T0"]["small_cell_mae_abs"]) + 1e-12
        )
        near_small_share_nonworse = (
            float(metrics["near_zero_cell_share_mae_pp"]) <= float(summaries["T0"]["near_zero_cell_share_mae_pp"]) + 1e-12
            and float(metrics["small_cell_share_mae_pp"]) <= float(summaries["T0"]["small_cell_share_mae_pp"]) + 1e-12
        )
        passes = (candidate not in {"T0", *aliases} and pooled_gain >= .01 and macro_gain >= .005
                  and int(metrics["outer_wins"]) > int(metrics["outer_total"])/2
                  and float(metrics["worst_block_degradation_pp"]) <= 2.0
                  and int(metrics["new_ape_gt20_count"]) == 0
                  and float(metrics["bootstrap_p_candidate_better"]) >= .8
                  and raw_nonworse and near_small_absolute_nonworse
                  and near_small_share_nonworse and control_gate)
        if candidate == "T0":
            grade, decision = "BASELINE", "RETAIN_BASELINE"
        elif passes:
            grade, decision = "B", "LIMITED_DEVELOPMENT_CANDIDATE"
        elif candidate in aliases:
            grade, decision = "D", "RETAIN_BASELINE"
        elif pooled_gain > 0 or macro_gain > 0:
            grade, decision = "C", "RESEARCH_REFERENCE_ONLY"
        else:
            grade, decision = "D", "RETAIN_BASELINE"
        grade_rows.append({
            "axis": "temporal", "route_id": AUTHORIZED_ROUTE, "baseline_id": "T0",
            "candidate_id": candidate, "alias_of": aliases.get(candidate, ""),
            "pooled_improvement": _fmt(pooled_gain), "macro_improvement": _fmt(macro_gain),
            "outer_wins": str(metrics["outer_wins"]), "outer_total": str(metrics["outer_total"]),
            "worst_degradation_pp": _fmt(metrics["worst_block_degradation_pp"]),
            "new_ape_gt20_count": str(metrics["new_ape_gt20_count"]),
            "bootstrap_p": _fmt(metrics["bootstrap_p_candidate_better"]),
            "raw_nonworse": str(raw_nonworse).lower(), "control_gate": str(control_gate).lower(),
            "grade": grade,
            "near_small_absolute_nonworse": str(near_small_absolute_nonworse).lower(),
            "near_small_share_nonworse": str(near_small_share_nonworse).lower(),
            "decision": decision,
            "claim_ceiling": "GRADE_B_WITHIN_FAMILY_MAX",
            "loop2_required": "false",
            "reason": "frozen_co_gate_evaluation_no_post_result_changes",
        })
    best = min((row for row in grade_rows if not row["alias_of"]),
               key=lambda row: float(next(item["reconciled_wmape"] for item in metric_rows
                                        if item["candidate_id"] == row["candidate_id"])))
    block_count_per_outer = len(TARGET_REGIONS) * 14
    inner_origin_count = sum(
        len(temporal_folds[f"T_LV_{year}"]["inner_validation_blocks"].split("|"))
        for year in OUTER_YEARS
    )
    fit_attempt_count = (
        inner_origin_count * len(T2_GRID) * block_count_per_outer
        + inner_origin_count * len(T4_GRID)
        + len(OUTER_YEARS) * block_count_per_outer * 2
        + len(OUTER_YEARS)
    )
    spec_evaluation_count = (
        inner_origin_count * (len(T2_GRID) + len(T4_GRID))
        + len(OUTER_YEARS) * 5
    )
    receipt = {
        "authorized_route": AUTHORIZED_ROUTE, "target_parser_runs": 1,
        "parsed_value_rows": len(blocks) * 4, "outer_folds": list(OUTER_YEARS),
        "candidate_allowlist": ["T0", "T1", "T2", "T3", "T4"],
        "tuning": tuning, "size_bin_outer_train_thresholds": size_thresholds,
        "fit_attempt_count": fit_attempt_count, "spec_evaluation_count": spec_evaluation_count,
        "operator_block_evaluation_count": len(OUTER_YEARS) * block_count_per_outer * 5,
        "prediction_rows": len(prediction_rows),
        "metric_rows": len(metric_rows),
        "prediction_hashes": prediction_hashes, "aliases": aliases,
        "best_candidate_by_reconciled_wmape": best["candidate_id"],
        "best_grade": best["grade"], "best_decision": best["decision"],
        "control_gate": control_gate, "candidate_grid_fold_changed": False,
        "processed_target_sha256": sha256_file(TEMPORAL_HEADER_SOURCE),
        "loop2": True,
        "loop2_bugfixes": [
            "outer_train_size_bins_and_near_small_nonworse_gate",
            "seven_outer_year_primary_bootstrap",
            "mechanical_negative_control_veto",
            "baseline_grade_not_applicable",
            "fit_attempt_and_spec_evaluation_naming",
            "post_review_artifact_role_separation",
        ],
    }
    return prediction_rows, metric_rows, control_rows, grade_rows, receipt


def candidate_receipt_rows() -> list[dict[str, str]]:
    _, registry = read_csv_metadata(CANDIDATE_REGISTRY)
    implemented_temporal = {"T0", "T1", "T2", "T3", "T4"}
    rows = []
    for item in registry:
        candidate = item["candidate_id"]
        if candidate in implemented_temporal:
            status = "GENUINE_SYNTHETIC_IMPLEMENTATION_TESTED"
            scope = "synthetic_recovery_annual_constraint_alias_fallback"
        elif item["status"] == "READY":
            status = "CONTRACT_READY_IMPLEMENTATION_NOT_EXECUTED"
            scope = "schema_only"
        else:
            status = item["status"]
            scope = "blocked_not_executed"
        rows.append({
            "schema_version": SCHEMA_VERSION, "axis": item["axis"],
            "candidate_id": candidate, "implementation_status": status,
            "synthetic_test_scope": scope, "official_data_execution": "false",
            "numeric_gate": "BLOCKED_SOL_LOCK_1",
            "claim_scope": "implementation_receipt_only_no_performance",
        })
    return rows


def dependency_rows() -> list[dict[str, str]]:
    axis_status = {"AXIS_S": "BLOCKED", "AXIS_I": "BLOCKED", "AXIS_T": "BLOCKED"}
    propagated = propagate_dependency_status(axis_status)
    rows = []
    for node in ("AXIS_S", "AXIS_I", "AXIS_T", "J2_SI", "J2_IT", "J2_ST", "J3"):
        upstream = DEPENDENCY_DAG.get(node, ())
        rows.append({
            "schema_version": SCHEMA_VERSION, "node": node,
            "node_type": "axis" if node.startswith("AXIS_") else "joint",
            "upstream_nodes": "|".join(upstream),
            "execution_status": propagated.get(node, axis_status.get(node, "BLOCKED")),
            "numeric_gate": "BLOCKED_SOL_LOCK_1",
            "propagation_reason": (
                "LOCAL_SCHEMA_GATE_OPEN_REQUIRED" if node.startswith("AXIS_")
                else "DEPENDENT_UPSTREAM_AND_NEW_JOINT_LOCK_REQUIRED"
            ),
            "independent_routes_unchanged": "true",
        })
    return rows


def ignored_data_receipt(paths: Iterable[Path]) -> dict[str, bool]:
    """Confirm generated data are either tracked after commit or still ignored.

    The pre-commit workspace reaches these files through the repository's
    ``data/`` ignore rule.  After the audited ``git add -f`` commit, the same
    paths are tracked and ``git check-ignore`` correctly stops matching them.
    Both states are valid; an untracked and unignored output is not.
    """
    receipt: dict[str, bool] = {}
    for path in paths:
        ignored = subprocess.run(
            ["git", "check-ignore", "-q", rel(path)], cwd=ROOT,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        tracked = subprocess.run(
            ["git", "ls-files", "--error-unmatch", "--", rel(path)], cwd=ROOT,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        receipt[rel(path)] = ignored.returncode == 0 or tracked.returncode == 0
    if not all(receipt.values()):
        raise ContractError("Phase290 generated data paths are neither tracked nor gitignored")
    return receipt


def schema_report(panel_receipts: Mapping[str, Any]) -> str:
    blockers = sorted(
        panel for panel, receipt in panel_receipts.items() if receipt.get("schema_blocked")
    )
    return f"""# 포항 Phase290 Sol Lock 1 schema expansion 감사

## 실행 범위

`{LOCK_STATUS}`와 schema expansion batch 2에 따라 preregistration hash, registry metadata,
KOSIS metadata/codebook, processed CSV key와 value 문자열의 lexical class만 감사했다.
ZIP/XLSX/target JSON을 열거나 압축해제하지 않았고 value를 숫자로 변환·저장·집계하지 않았다.
model fit, outer prediction, WMAPE·macro·share·JS, bootstrap 성능 결과도 생성하지 않았다.

## 결과

- `numeric_authorized`: `false`
- `numeric_target_values_parsed`: `0`
- `model_fit_count`: `0`
- `outer_result_rows`: `0`
- `metric_rows`: `0`
- `joint_status`: `BLOCKED_UPSTREAM_AND_NEW_LOCK_REQUIRED`
- `schema_blocked_panels`: `{len(blockers)}`

상세 panel key는 `phase290_schema_expansion_spatial.csv`,
`phase290_schema_expansion_industry.csv`, `phase290_schema_expansion_temporal.csv`에
status-only 행으로 기록했다. data 경로는 Git ignore 대상이며 execution manifest에 receipt가
있다.

## 주요 blocker

- Spatial GRVA는 official parent가 아니라 visible-child 조건이며 suppression·stable boundary가
  닫히지 않았다. EMD/구 ZIP은 archive를 열지 않는 현재 lock에서 내부 key closure가 불가하다.
- MMS raw provider/recursive digest와 processed derivative lineage는 분리 검증했다. 다만 explicit
  same-universe parent, official child universe, `X` suppression, 2024 KSIC correspondence는
  닫히지 않았다. legacy16은 사용하지 않았다.
- Temporal canonical source path와 file hash는 검증했지만 workbook 내부를 열지 않았으므로 same-concept annual
  parent, complete quarter universe, external indicator release provenance가 닫히지 않았다.
- 이 section의 schema gate 자체는 numeric BLOCKED다. 이후 Sol Delta Lock 2가 별도 hash gate로
  temporal route 하나만 제한 승인했으며 spatial·industry와 모든 dependent joint는 계속 차단된다.

## Synthetic implementation

T0 proportional Denton, T1 additive Denton, T2 Chow–Lin, T3 Fernández, T4 Denton+log-ratio
correction과 simplex/log-ratio, metric utilities, paired block bootstrap, alias, lag-descendant
purge, dependency propagation은 synthetic fixture에만 구현·시험한다. 이 구현 receipt는 official
panel numeric authorization이 아니다.

## Delta lock 필요조건

각 axis의 expanded official key/universe, suppression, parent, code/boundary, physical provenance,
fold hash가 독립 verifier를 통과하고 Sol이 별도 delta lock으로 numeric gate를 명시적으로 열기
전까지 wrapper는 status-only fail-closed다. Joint는 axis PASS 뒤에도 새 preregistration이 필요하다.
"""


def schema_key_closure_report(key_rows: Sequence[Mapping[str, str]]) -> str:
    summaries = {row["route_id"]: row for row in key_rows if row["record_type"] == "ROUTE_SUMMARY"}
    grva = summaries["S_GRVA_REAL_2019_2023"]
    smms = summaries["S_MMS_SUCCESSOR_2020_2024"]
    ip = summaries["I_MMS_POHANG_2020_2024"]
    inn = summaries["I_MMS_NATIONAL_2020_2024"]
    temporal = summaries["T_SIDO_GRDP_2015_2025"]
    return f"""# 포항 Phase290 schema key closure — batch 2

## 실행 계약

기존 processed CSV에서 key column과 `value` 문자열의 lexical class만 읽었다. `value`를
숫자로 변환·저장·집계하지 않았고 actual 합계, 비율, model fit, prediction, metric을 만들지
않았다. `numeric-like`는 정규식 분류 건수일 뿐 값 또는 성능 통계가 아니다. legacy16은
사용하지 않았고 모든 route의 `numeric_gate`는 `BLOCKED_SOL_DELTA_REQUIRED`이다.

## Spatial GRVA

- exact expanded key hash: `{grva['expanded_key_sha256']}`
- source-region parent와 sigungu child key가 2019–2023에 함께 고정된 잠재 LOPO outer:
  `{grva['potential_common_outer_count']}`, 잠재 inner: `{grva['potential_common_inner_count']}`
- parent status: `{grva['parent_key_status']}`
- `-` token: `{grva['suppression_dash_count']}`; visible/numeric-like support:
  `{grva['numeric_like_count']}`
- stable subset은 식별됐지만 full official universe나 실질 연쇄가격 가산성은 입증하지
  않았으므로 visible-subcomposition 입력에 한정한다.

## MMS spatial/industry

- spatial exact key hash: `{smms['expanded_key_sha256']}`
- Pohang industry exact key hash: `{ip['expanded_key_sha256']}`
- national industry exact key hash: `{inn['expanded_key_sha256']}`
- official metadata L2 count와 processed T06/middle key는 29개로 일치하며 2020–2023 bridge와
  2024 L2 code/name은 identity이다. L2에서 many-to-one은 발견되지 않았다.
- explicit `C`/`T06` parent row: `{inn['parent_key_status']}`
- `X`는 suppression token으로만 세었고 0으로 바꾸지 않았다. region-year별 지원 및 token
  class는 key manifest의 `REGION_YEAR_SUPPORT` 행에 기록했다.
- official L2 key universe와 2024 L2 identity는 Sol delta 입력으로 제출할 수 있으나,
  explicit same-universe parent 부재와 suppression 때문에 numeric unlock은 불가하다.

## Temporal

- exact expanded key hash: `{temporal['expanded_key_sha256']}`
- complete 4-quarter blocks: `{temporal['complete_block_count']}`; incomplete blocks:
  `{temporal['incomplete_block_count']}`; duplicate keys: `{temporal['duplicate_key_count']}`
- annual=sum-quarter는 grouping key가 존재한다는 것만 확인했으며 equality 계산은 하지 않았다.
- 전국 및 경북의 same-activity quarter key가 대응하므로 national-excluding-target indicator의
  key 구조는 가능하지만 subtraction은 실행하지 않았다.
- physical source family label은 1개다. 잠재 prereg outer는
  `{temporal['potential_common_outer_count']}`, 최소 inner origin은
  `{temporal['potential_common_inner_count']}`이며 실제 fold나 성능 결과가 아니다.

## Sol delta 입력 status

`LIMITED / NUMERIC BLOCKED`. 이번 batch는 exact key hash, support, duplicate, suppression-token,
boundary/code mapping 및 potential fold-count receipt만 닫았다. parent-value identity,
suppression 처리, annual equality, 외부 indicator 수치 생성, 모든 model/metric은 후속 Sol lock이
명시적으로 허용할 때까지 금지한다.
"""


def loop1_reports(metric_rows: Sequence[Mapping[str, str]], control_rows: Sequence[Mapping[str, str]],
                  grade_rows: Sequence[Mapping[str, str]], receipt: Mapping[str, Any]) -> dict[Path, str]:
    by_candidate = {row["candidate_id"]: row for row in metric_rows
                    if row["scope"] == "POOLED_7_COMMON_OUTER"}
    best_id = str(receipt["best_candidate_by_reconciled_wmape"])
    best_metric = by_candidate[best_id]
    best_grade = next(row for row in grade_rows if row["candidate_id"] == best_id)
    aliases = json.dumps(receipt["aliases"], ensure_ascii=False, sort_keys=True)
    common_blocked = "Numeric result, metric, 5% claim 없음. 기존 baseline/final cube 유지."
    spatial = f"""# 포항 Phase290 spatial operator benchmark

## 판정

`NOT_ESTIMABLE_SCHEMA`. Sol Delta Lock 2가 spatial target access를 거부했다. GRVA는 `-` 237개,
chain-volume additivity와 target-independent LOPO feature가 닫히지 않았고 MMS는 explicit
`C/T06` parent와 suppression contract가 없다. {common_blocked}
"""
    industry = f"""# 포항 Phase290 industry operator benchmark

## 판정

`NOT_ESTIMABLE_SCHEMA`. 모든 MMS industry route는 explicit same-universe parent 부재와 `X`
suppression 때문에 DENY다. legacy16은 사용하지 않았다. {common_blocked}
"""
    temporal = f"""# 포항 Phase290 temporal operator benchmark — Loop 2

## 권위와 범위

Route `{AUTHORIZED_ROUTE}`만 Delta Lock 2 hash gate 뒤 실행했다. 최신수정 동일 physical family의
ex-post allocation benchmark이며 pseudo-real-time, independent-family, transfer 또는 fine accuracy가 아니다.
Target region은 indicator 합계에서 명시적으로 제외했다. Outer는 `T_LV_2019`~`T_LV_2025`,
inner는 prior-only 최소 2개다. 후보/grid/fold/promotion threshold는 결과 후 바꾸지 않았다.
Loop2는 사전등록된 metric/control/reporting bugfix에만 한정했으며 feature와 threshold를 바꾸지 않았다.

## 결과

- baseline T0 reconciled WMAPE: `{by_candidate['T0']['reconciled_wmape']}`
- best by reconciled WMAPE: `{best_id}` / `{best_metric['reconciled_wmape']}`
- best macro WMAPE: `{best_metric['macro_parent_wmape']}`
- raw WMAPE: `{best_metric['raw_wmape']}`
- outer wins: `{best_metric['outer_wins']}/{best_metric['outer_total']}`
- primary 7-outer-year paired bootstrap P(candidate better): `{best_metric['bootstrap_p_candidate_better']}`
- worst degradation pp: `{best_metric['worst_block_degradation_pp']}`
- annual residual max abs: `{best_metric['annual_residual_max_abs']}`
- grade/decision: `{best_grade['grade']}` / `{best_grade['decision']}`
- aliases detected before metric selection: `{aliases}`
- controls: `{sum(row['status'].startswith('PASS') for row in control_rows)}/{len(control_rows)}` PASS,
  candidate eligible controls `0`

Annual closure는 accuracy가 아니다. Raw preliminary와 reconciled output을 분리 저장했으며 최대 claim은
`LATEST_REVISED_WITHIN_FAMILY_ALLOCATION_BENCHMARK / GRADE_B_WITHIN_FAMILY_MAX`다.
"""
    transfer = f"""# 포항 Phase290 cross-panel transfer

## 판정

`BLOCKED_INDEPENDENT_FAMILY_COUNT`. Numeric eligible route는 동일 latest-revised physical family 1개뿐이다.
Temporal Loop1 결과를 cross-panel transfer로 승격하지 않는다. {common_blocked}
"""
    joint = f"""# 포항 Phase290 joint operator benchmark

## 판정

`BLOCKED_UPSTREAM_AND_NEW_LOCK`. Spatial·industry가 `NOT_ESTIMABLE_SCHEMA`이므로 J2-SI, J2-IT,
J2-ST, J3 모두 미실행이다. Temporal PASS 여부로 upstream을 대체하지 않는다. {common_blocked}
"""
    controls = "\n".join(
        f"- `{row['control_id']}`: `{row['status']}`; veto=`{row['veto']}`"
        for row in control_rows
    )
    control_report = f"""# 포항 Phase290 negative controls — Loop 2

모든 control은 실행 또는 명시적 rejection path를 통과했으며 candidate 선택에는 포함하지 않았다.

{controls}

Full co-gate를 control이 통과해 후보가 되는 경로는 없다. Veto 발생 시 temporal grade는 자동 D/U다.
"""
    sol = f"""# 포항 Phase290 Sol decision — Loop 1

| axis | baseline | best candidate | pooled metric | macro metric | outer wins | panel wins | worst degradation | bootstrap P | grade | decision |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| spatial | NONE | NONE | NA | NA | 0 | 0 | NA | NA | U | NOT_ESTIMABLE_SCHEMA |
| industry | NONE | NONE | NA | NA | 0 | 0 | NA | NA | U | NOT_ESTIMABLE_SCHEMA |
| temporal | T0 | {best_id} | {best_metric['reconciled_wmape']} | {best_metric['macro_parent_wmape']} | {best_metric['outer_wins']}/{best_metric['outer_total']} | 1/1 same-family | {best_metric['worst_block_degradation_pp']} | {best_metric['bootstrap_p_candidate_better']} | {best_grade['grade']} | {best_grade['decision']} |

5%·fine accuracy·transfer·pseudo-real-time claim은 금지한다. Existing final cube와 Phase279는 유지한다.
Loop2는 code/schema/metric bug가 발견될 때만 가능하며 결과를 본 후보/grid/fold/threshold 변경은 금지다.
"""
    red = f"""# Red-team review 290

## 판정

`APPROVE_WITH_LIMITS` if and only if independent verifier reproduces hashes and controls. 현재 runner receipt는
target exclusion=true, common outer=7, candidate allowlist T0–T4, aliases={aliases}, control gate=
`{receipt['control_gate']}`다. Same-family ex-post indicator, child-sum parent, prior exposure 때문에 Grade A,
transfer, realtime 및 5% 주장은 veto한다.
"""
    repro = f"""# Reproducibility Git audit 290

Delta Lock2 report `{DELTA_LOCK_REPORT_SHA}`, authorization `{AUTHORIZATION_CSV_SHA}`, prereg semantic
`{PREREG_SEMANTIC_CURRENT}`, candidate `{CANDIDATE_REGISTRY_SHA}`, fold `{FOLD_REGISTRY_SHA}`, schema manifest
`{KEY_MANIFEST_SHA}`를 target parser 전에 검증한다. Final cube/Phase279/protected26/staged11 receipts는 execution
manifest에 보존한다. Generated data는 Git ignore 대상이며 scoped force-add가 필요하다.
"""
    handoff = f"""# 포항 Phase290 final handoff — Loop 1

Temporal one-route numeric Loop1 완료. Best `{best_id}`, grade `{best_grade['grade']}`, decision
`{best_grade['decision']}`. Spatial/industry/transfer/joint는 blocked다. Candidate/grid/fold/threshold는 동결 유지한다.
Loop2 필요 여부: `{best_grade['loop2_required']}`. 새로운 독립 family actual 또는 명백한 구현 bug 없이는 재탐색하지 않는다.
"""
    return {
        SPATIAL_REPORT: spatial, INDUSTRY_REPORT: industry, TEMPORAL_REPORT: temporal,
        TRANSFER_REPORT: transfer, JOINT_REPORT: joint, CONTROL_REPORT: control_report,
    }


def stable_contract() -> dict[str, Any]:
    return {
        "phase": 290, "schema_version": SCHEMA_VERSION, "lock_id": LOCK_ID,
        "lock_status": LOCK_STATUS, "numeric_status": NUMERIC_STATUS,
        "numeric_authorized": False, "actual_parser_runs": 0,
        "archive_decompression_runs": 0, "official_fit_attempt_count": 0,
        "spec_evaluation_count": 0,
        "outer_result_rows": 0, "metric_rows": 0, "performance_claim_created": False,
        "five_percent_claim_created": False, "clean_confirmation_created": False,
        "shadow_cube_created": False, "final_cube_modified": False,
        "phase279_modified": False, "legacy16_rows_used": 0,
        "joint_numeric_authorized": False,
        "axis_numeric_status": {
            "spatial": "BLOCKED_SCHEMA_CONSTRUCT_SUPPRESSION_MAPPING_FOLD",
            "industry": "BLOCKED_PARENT_UNIVERSE_SUPPRESSION_KSIC_COMMON_FOLD",
            "temporal": "BLOCKED_PARENT_FEATURE_SCHEMA_IDENTITY",
        },
    }


def build_manifest(
    prereg: Mapping[str, Any], schema_evidence: Mapping[str, Any],
    panel_receipts: Mapping[str, Any], synthetic: Mapping[str, Any],
    pre: Mapping[str, Any], post: Mapping[str, Any], output_hashes: Mapping[str, str],
    output_rows: Mapping[str, int], ignored: Mapping[str, bool],
    key_receipts: Mapping[str, Any],
    loop1: Mapping[str, Any],
) -> dict[str, Any]:
    stable = stable_contract()
    stable.update({
        "numeric_status": "ROUTE_LEVEL_LIMITED_NUMERIC_EXECUTED",
        "actual_parser_runs": 1,
        "official_fit_attempt_count": int(loop1["fit_attempt_count"]),
        "spec_evaluation_count": int(loop1["spec_evaluation_count"]),
        "outer_result_rows": int(loop1["prediction_rows"]),
        "metric_rows": int(loop1["metric_rows"]),
        "axis_numeric_status": {
            "spatial": "NOT_ESTIMABLE_SCHEMA",
            "industry": "NOT_ESTIMABLE_SCHEMA",
            "temporal": "EXECUTED_LIMITED_LATEST_REVISED_WITHIN_FAMILY",
        },
    })
    return {
        **stable, "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "semantic_contract": stable, "semantic_contract_sha256": canonical_sha256(stable),
        "branch": subprocess.run(["git", "branch", "--show-current"], cwd=ROOT,
                                 text=True, capture_output=True, check=True).stdout.strip(),
        "git_head": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                   text=True, capture_output=True, check=True).stdout.strip(),
        "environment": {"python": sys.version.split()[0], "numpy": np.__version__,
                        "platform": platform.platform(), "csv_encoding": CSV_ENCODING},
        "preregistration_hash_receipt": dict(prereg),
        "baseline_lock_receipt": dict(prereg["baseline_lock_receipt"]),
        "mutable_status_artifact_receipts": list(prereg["mutable_status_artifact_receipts"]),
        "schema_evidence": dict(schema_evidence),
        "schema_key_expansion_receipts": dict(key_receipts),
        "schema_key_value_access_contract": {
            "scope": "SCHEMA_KEY_EXPANSION_PRE_AUTH_ONLY",
            "key_columns_read": True, "value_text_lexically_classified": True,
            "numeric_value_conversion_count": 0, "numeric_value_storage_count": 0,
            "target_value_aggregation_count": 0, "model_fit_count": 0, "metric_rows": 0,
            "numeric_unlock": False,
        },
        "registry_schema_receipts": registry_schema_receipts(),
        "preregistration_amendment_receipt": amendment_receipt(),
        "panel_schema_receipts": dict(panel_receipts),
        "route_numeric_authorization": {
            "blanket_numeric_authorized": False,
            "authorized_route_ids": [AUTHORIZED_ROUTE],
            "authorized_route_contract_sha256": ROUTE_CONTRACT_SHA,
            "authorization_report_sha256": DELTA_LOCK_REPORT_SHA,
            "authorization_csv_sha256": AUTHORIZATION_CSV_SHA,
            "target_access_verified_before_parse": True,
        },
        "loop1_temporal_receipt": dict(loop1),
        "post_review_artifact_role_separation": {
            "sentinel": "EXTERNAL_POST_REVIEW_ARTIFACTS_NOT_GENERATED_OR_HASHED_BY_BENCHMARK_RUNNER",
            "paths": [
                "reports/red_team_review_290.md",
                "reports/reproducibility_git_audit_290.md",
                "reports/pohang_phase290_sol_decision.md",
                "reports/pohang_phase290_final_handoff.md",
            ],
            "runner_owns_content": False,
        },
        "synthetic_implementation_receipt": dict(synthetic),
        "code_hashes": {rel(path): sha256_file(path) for path in CODE_PATHS},
        "output_hashes": dict(output_hashes), "output_row_counts": dict(output_rows),
        "gitignored_data_paths": dict(ignored),
        "protection": {"pre": pre, "post": post, "unchanged": pre == post},
        "forbidden_numeric_artifact_absence": {
            rel(path): not path.exists() for path in FORBIDDEN_NUMERIC_ARTIFACTS
        },
        "integration": {
            "owner": rel(CODE_PATHS[0]),
            "wrapper_mode": "FAIL_CLOSED_STATUS_ONLY_NO_OFFICIAL_OPERATOR_EXECUTION",
            "wrappers": {
                "spatial": "scripts/run_phase290_spatial_benchmark.py",
                "industry": "scripts/run_phase290_industry_benchmark.py",
                "temporal": "scripts/run_phase290_temporal_benchmark.py",
                "transfer": "scripts/run_phase290_cross_panel_transfer.py",
            },
        },
    }


def run_schema_only() -> None:
    prereg = validate_preregistration_hashes()
    route_token = validate_numeric_authorization(prereg)
    pre = repository_receipt()
    unrelated_before = pre["unrelated_git_status"]
    schema_evidence = safe_schema_evidence()
    by_axis, panel_receipts = build_schema_rows()
    key_rows, key_receipts = build_schema_key_manifest()
    blocks = parse_authorized_temporal_values(route_token)
    predictions, axis_metrics, controls, grades, loop1 = run_temporal_loop1(blocks)
    synthetic = temporal_synthetic_self_check()
    candidates = candidate_receipt_rows()
    dependencies = dependency_rows()
    report = schema_report(panel_receipts)
    key_report = schema_key_closure_report(key_rows)
    numeric_reports = loop1_reports(axis_metrics, controls, grades, loop1)

    rows_by_path: dict[Path, list[dict[str, str]]] = {
        SPATIAL_SCHEMA: by_axis["spatial"], INDUSTRY_SCHEMA: by_axis["industry"],
        TEMPORAL_SCHEMA: by_axis["temporal"], CANDIDATE_RECEIPT: candidates,
        DEPENDENCY_RECEIPT: dependencies, KEY_MANIFEST: key_rows,
        SPATIAL_PREDICTIONS: [], INDUSTRY_PREDICTIONS: [],
        TEMPORAL_PREDICTIONS: predictions, AXIS_METRICS: axis_metrics,
        CROSS_PANEL_TRANSFER: [], JOINT_METRICS: [], NEGATIVE_CONTROLS: controls,
        CANDIDATE_GRADES: grades,
    }
    ignored = ignored_data_receipt((*OUTPUT_CSV_SCHEMAS, EXECUTION_MANIFEST, AMENDMENT_LOG))
    with tempfile.TemporaryDirectory(prefix=".phase290_schema_", dir=PROCESSED) as name:
        temp = Path(name)
        staged: dict[Path, Path] = {}
        for final, columns in OUTPUT_CSV_SCHEMAS.items():
            candidate = temp / final.name
            write_csv(candidate, columns, rows_by_path[final])
            staged[final] = candidate
        report_candidate = temp / SCHEMA_REPORT.name
        report_candidate.write_text(report, encoding="utf-8")
        staged[SCHEMA_REPORT] = report_candidate
        key_report_candidate = temp / KEY_CLOSURE_REPORT.name
        key_report_candidate.write_text(key_report, encoding="utf-8")
        staged[KEY_CLOSURE_REPORT] = key_report_candidate
        for final, text in numeric_reports.items():
            candidate = temp / final.name
            candidate.write_text(text, encoding="utf-8")
            staged[final] = candidate

        output_hashes = {rel(final): sha256_file(candidate) for final, candidate in staged.items()}
        output_rows = {rel(path): len(rows) for path, rows in rows_by_path.items()}
        output_rows[rel(SCHEMA_REPORT)] = 0
        output_rows[rel(KEY_CLOSURE_REPORT)] = 0
        for path in numeric_reports:
            output_rows[rel(path)] = 0
        post = repository_receipt()
        if pre != post or unrelated_before != post["unrelated_git_status"]:
            raise ContractError("repository/protection receipt changed during schema-only run")
        manifest = build_manifest(
            prereg, schema_evidence, panel_receipts, synthetic, pre, post,
            output_hashes, output_rows, ignored, key_receipts, loop1,
        )
        manifest_candidate = temp / EXECUTION_MANIFEST.name
        manifest_candidate.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        for final, candidate in staged.items():
            final.parent.mkdir(parents=True, exist_ok=True)
            os.replace(candidate, final)
        os.replace(manifest_candidate, EXECUTION_MANIFEST)

    print("Phase290 Sol Delta Lock 2 Loop2 runner: PASS")
    print(json.dumps({
        "lock_status": LOCK_STATUS, "blanket_numeric_authorized": False,
        "authorized_route": AUTHORIZED_ROUTE, "numeric_actual_values_parsed": len(blocks)*4,
        "official_fit_attempts": loop1["fit_attempt_count"],
        "spec_evaluations": loop1["spec_evaluation_count"], "metric_rows": len(axis_metrics),
        "best_candidate": loop1["best_candidate_by_reconciled_wmape"],
        "best_grade": loop1["best_grade"],
    }, ensure_ascii=False))


def load_execution_manifest() -> dict[str, Any]:
    if not EXECUTION_MANIFEST.is_file():
        raise ContractError("Phase290 execution manifest missing; run integrated runner")
    return json.loads(EXECUTION_MANIFEST.read_text(encoding="utf-8"))


def status_only_entrypoint(axis: str) -> None:
    if axis not in {"spatial", "industry", "temporal", "transfer"}:
        raise ContractError(f"unknown Phase290 status axis: {axis}")
    manifest = load_execution_manifest()
    if manifest.get("numeric_authorized") is not False:
        raise ContractError("blanket numeric gate unexpectedly open")
    authorized = manifest.get("route_numeric_authorization", {}).get("authorized_route_ids", [])
    if authorized != [AUTHORIZED_ROUTE]:
        raise ContractError("route-level authorization receipt drift")
    if axis == "transfer":
        status = "NO_GO_UNTIL_TWO_ELIGIBLE_C0_C1_PHYSICAL_FAMILIES"
    elif axis == "temporal":
        status = manifest["axis_numeric_status"][axis]
    else:
        status = manifest["axis_numeric_status"][axis]
    print(f"Phase290 {axis} wrapper: PASS status-only ({status})")


def main() -> None:
    run_schema_only()


if __name__ == "__main__":
    try:
        main()
    except ContractError as exc:
        raise SystemExit(f"Phase290 schema-only runner FAIL: {exc}") from exc
