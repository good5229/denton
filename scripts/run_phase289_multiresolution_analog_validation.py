#!/usr/bin/env python3
"""Build the Phase289 fail-closed, header-only blocked package.

The Sol council selected no spatial, industry, temporal, or joint route.  This
runner therefore audits metadata receipts only.  It never opens an archive
with a content parser, never reads an actual or prediction table, and never
computes an empirical performance metric.  Its only numeric helpers are pure
functions exercised on synthetic fixtures by the unit tests.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence


ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"

SCHEMA_VERSION = "phase289_blocked_header_only_v1"
BOUNDED_STATE = "blocked_by_missing_upper_actual"
SOL_DECISION = "BLOCKED_BY_MISSING_UPPER_ACTUAL"
EMPTY_REASON = "NO_HARD_GATE_ELIGIBLE_UPPER_ACTUAL_ROUTE"
CSV_ENCODING = "utf-8"

SOL_REPORT = REPORTS / "pohang_phase289_sol_council_decision.md"
EVIDENCE_DELTA = REPORTS / "pohang_phase289_s_mms_evidence_delta.md"
RESOLUTION_CONTRACT = REPORTS / "pohang_phase289_resolution_substitution_contract.md"
UPPER_AVAILABILITY = REPORTS / "pohang_phase289_upper_actual_availability.md"
VINTAGE_MATRIX = REPORTS / "phase289_prior_exposure_vintage_matrix.md"
PHASE288_HANDOFF = REPORTS / "pohang_phase288_final_handoff.md"
PHASE288_CLAIM = REPORTS / "pohang_phase288_no_actual_claim_contract.md"
PHASE288_ESTIMAND = REPORTS / "pohang_phase288_estimand_proxy_contract.md"

UPPER_REGISTRY = PROCESSED / "phase289_upper_actual_registry.csv"
RESOLUTION_MAPPING = PROCESSED / "phase289_resolution_mapping.csv"
EXPOSURE_LEDGER = PROCESSED / "phase289_prior_exposure_ledger.csv"
RAW_RECEIPT = PROCESSED / "phase289_s_mms_provenance_receipt.json"
ACCESS_LOG = PROCESSED / "phase289_s_mms_access_log.jsonl"
SCHEMA_MANIFEST = PROCESSED / "phase289_s_mms_schema_key_manifest.csv"
PHASE287_MANIFEST = PROCESSED / "phase287_buildinghub" / "execution_manifest.json"

FINAL_CUBE = PROCESSED / "partial_stats_phase45_pohang_final_multiresolution_cube.parquet"
PHASE279_DIR = PROCESSED / "phase279_pohang_gu_sales_full_nested_cv"
FINAL_CUBE_SHA256 = "372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63"
PHASE279_AGGREGATE_SHA256 = "b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3"
PROTECTED_26_MAP_SHA256 = "f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7"

PREREGISTRATION_PATHS = (
    REPORTS / "phase289_preregistration.md",
    REPORTS / "pohang_phase289_preregistration.md",
    PROCESSED / "phase289_preregistration_manifest.json",
)
FORBIDDEN_RUNTIME_ARTIFACTS = (
    PROCESSED / "phase289_model_config.json",
    PROCESSED / "phase289_metrics.csv",
    PROCESSED / "phase289_shadow_cube.csv",
    PROCESSED / "phase289_outer_predictions.csv",
)

SPATIAL_PREDICTIONS = PROCESSED / "phase289_spatial_predictions.csv"
INDUSTRY_PREDICTIONS = PROCESSED / "phase289_industry_predictions.csv"
TEMPORAL_PREDICTIONS = PROCESSED / "phase289_temporal_predictions.csv"
JOINT_PREDICTIONS = PROCESSED / "phase289_joint_predictions.csv"
POLICY_COMPARISON = PROCESSED / "phase289_policy_comparison.csv"
TRANSFERABILITY_GRADES = PROCESSED / "phase289_transferability_grades.csv"
NEGATIVE_CONTROLS = PROCESSED / "phase289_negative_controls.csv"
EXECUTION_MANIFEST = PROCESSED / "phase289_execution_manifest.json"

SPATIAL_REPORT = REPORTS / "pohang_phase289_spatial_analog_validation.md"
INDUSTRY_REPORT = REPORTS / "pohang_phase289_industry_analog_validation.md"
TEMPORAL_REPORT = REPORTS / "pohang_phase289_temporal_analog_validation.md"
JOINT_REPORT = REPORTS / "pohang_phase289_joint_coarse_cube_validation.md"
TRANSFER_REPORT = REPORTS / "pohang_phase289_transferability_assessment.md"

AXIS_COLUMNS = (
    "schema_version", "axis", "route", "execution_status",
    "baseline_disposition", "result_scope", "empty_reason",
)
POLICY_COLUMNS = (
    "schema_version", "axis", "route", "policy_id", "execution_status",
    "selection_status", "baseline_disposition", "empty_reason",
)
TRANSFER_COLUMNS = (
    "schema_version", "operator", "route", "execution_status",
    "transfer_grade", "claim_scope", "baseline_disposition", "empty_reason",
)
CONTROL_COLUMNS = (
    "schema_version", "axis", "route", "control_id", "execution_status",
    "selection_status", "empty_reason",
)

CSV_SCHEMAS: dict[Path, tuple[str, ...]] = {
    SPATIAL_PREDICTIONS: AXIS_COLUMNS,
    INDUSTRY_PREDICTIONS: AXIS_COLUMNS,
    TEMPORAL_PREDICTIONS: AXIS_COLUMNS,
    JOINT_PREDICTIONS: AXIS_COLUMNS,
    POLICY_COMPARISON: POLICY_COLUMNS,
    TRANSFERABILITY_GRADES: TRANSFER_COLUMNS,
    NEGATIVE_CONTROLS: CONTROL_COLUMNS,
}

REPORT_PATHS = (
    SPATIAL_REPORT, INDUSTRY_REPORT, TEMPORAL_REPORT, JOINT_REPORT, TRANSFER_REPORT,
)

INPUT_SHA256: dict[Path, str] = {
    SOL_REPORT: "be643d05f320aa0c9a3d1de953d33c934faf44bab1abcfa9509f52aa5f91815d",
    EVIDENCE_DELTA: "39c65e22b8995661d6540ed342ecdecf5f6943998130e6e4fafd2f09d9cc6ddf",
    RESOLUTION_CONTRACT: "223ff0d3f7c996192c9c4fed3cabc4b5b50954fccc22ab8feef9a99c481b0142",
    UPPER_AVAILABILITY: "9fda2cfc3771efd65302afffa8d30c6b2dc74ad219170276347074b9a0eee878",
    VINTAGE_MATRIX: "dead21f81a394a1f7a5c9242002fef18cee7dc718e8b5321e7b5c1caf0996c70",
    UPPER_REGISTRY: "bee060dc51b70f0aba4cdf3b5035aa0964ab81c3632dc995ac902ad8af7cb914",
    RESOLUTION_MAPPING: "0711ca820d8207096359e0c7e6db2ca8a68647785d8af09b50670b671157992c",
    EXPOSURE_LEDGER: "ed30666a86de142106230edd506e5815558a1cc096949ade401dfae1bfeaf514",
    RAW_RECEIPT: "59c004b3565a8e5565a18de26edf31c4cd7f368674c72552ddb49c09f6e4d327",
    ACCESS_LOG: "a71ae6e830771e53a1cd5642b92a604c306fc097083b6fd9457d90fd4f461a20",
    SCHEMA_MANIFEST: "6a67e68b390efca454545ef0980294a06aa93c1c80ecf4ce4edd513c12e9baea",
    PHASE287_MANIFEST: "9778e6b14a89f76c2aafb4048107d1f3819e417e51f39af21f3728fc5b3f88be",
    PHASE288_HANDOFF: "3efb110efccc206929f2af11aa3da202f21764cc4a0caf3de7e329731df4a49b",
    PHASE288_CLAIM: "9444b13321b8e5a15fcccc9bb7611fd913ef173bfaec4ead00d98e13ca95cc18",
    PHASE288_ESTIMAND: "a24be26dd37a2f97d7457a799a88bfbea61c6c650e1062536ef19b9bce79d9f6",
}

UPPER_REGISTRY_COLUMNS = (
    "axis", "source_id", "institution", "dataset_name", "target_variable",
    "actual_or_proxy", "geography_parent", "geography_child", "industry_parent",
    "industry_child", "period_parent", "period_child", "reference_start",
    "reference_end", "release_date", "revision_date", "historical_vintage",
    "ksic_revision", "coverage", "suppression_rule",
    "available_at_prediction_time", "raw_path", "sha256", "use_decision",
    "limitation",
)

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

PHASE289_CODE_PATHS = (
    ROOT / "scripts" / "run_phase289_multiresolution_analog_validation.py",
    ROOT / "scripts" / "verify_phase289_multiresolution_analog_validation.py",
    ROOT / "scripts" / "build_phase289_upper_actual_registry.py",
    ROOT / "scripts" / "run_phase289_spatial_analog_validation.py",
    ROOT / "scripts" / "run_phase289_industry_analog_validation.py",
    ROOT / "scripts" / "run_phase289_temporal_analog_validation.py",
    ROOT / "scripts" / "run_phase289_joint_coarse_cube_validation.py",
    ROOT / "tests" / "test_phase289_multiresolution_analog_validation.py",
)

# The mixed-index contract deliberately permits only Phase289-owned additions
# alongside the frozen nationwide eleven.  Prefixes are repo-relative and
# include the complete Goal output families, council reports, implementation,
# tests, and the Phase289 raw/processed namespace.  No generic reports/scripts
# or data prefix is allowed.
PHASE289_OWNED_EXACT_PATHS = frozenset({
    "docs/dev-wiki/log.md",
    "scripts/build_phase289_upper_actual_registry.py",
    "reports/red_team_review_289.md",
    "reports/reproducibility_git_audit_289.md",
})
PHASE289_OWNED_PREFIXES = (
    "reports/phase289_",
    "reports/pohang_phase289_",
    "scripts/run_phase289_",
    "scripts/verify_phase289_",
    "tests/test_phase289_",
    "data/processed/phase289_",
    "data/raw/phase289_",
)

FORBIDDEN_RESULT_COLUMN_TOKENS = frozenset({
    "actual", "target", "value", "prediction", "predicted", "truth", "observed",
    "wmape", "mape", "wape", "mae", "error", "ape", "accuracy", "improvement",
})
FORBIDDEN_POSITIVE_CLAIMS = (
    "검증 결과 평균 5% 이내를 달성했다",
    "상위 actual에서 성능이 개선됐다",
    "세부 정확도가 개선됐다",
    "transfer_grade=A",
    "transfer_grade=B",
    "production_ready=true",
)


class ContractError(RuntimeError):
    """A stable fail-closed contract violation."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def rel(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def path_digest(path: Path) -> dict[str, Any]:
    """Hash a file/directory without parsing its contents."""
    if not path.exists():
        return {"status": "MISSING", "sha256": "", "files": 0}
    if path.is_file():
        return {"status": "PRESENT", "sha256": sha256_file(path), "files": 1}
    entries = [
        f"{child.relative_to(path).as_posix()}\0{sha256_file(child)}"
        for child in sorted(p for p in path.rglob("*") if p.is_file())
    ]
    return {
        "status": "PRESENT",
        "sha256": sha256_bytes("\n".join(entries).encode()),
        "files": len(entries),
    }


def canonical_sha256(value: Any) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True,
                         separators=(",", ":")).encode("utf-8")
    return sha256_bytes(payload)


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding=CSV_ENCODING, newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, columns: Sequence[str], rows: Iterable[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding=CSV_ENCODING, newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(columns), extrasaction="raise",
                                lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column, "") for column in columns})


def wmape_pct(y_true: Sequence[float], y_pred: Sequence[float], epsilon: float = 1e-12) -> float:
    """Goal-defined WMAPE; intended only for synthetic unit fixtures here."""
    if len(y_true) != len(y_pred):
        raise ContractError("WMAPE sequences must have equal length")
    truth = [float(value) for value in y_true]
    pred = [float(value) for value in y_pred]
    if any(not math.isfinite(value) for value in (*truth, *pred)):
        raise ContractError("WMAPE inputs must be finite")
    denominator = sum(abs(value) for value in truth)
    if denominator <= epsilon:
        return math.nan
    return sum(abs(a - b) for a, b in zip(truth, pred)) / denominator * 100.0


def improvement_pct(baseline_wmape: float, model_wmape: float, epsilon: float = 1e-12) -> float:
    """Relative improvement; intended only for synthetic unit fixtures here."""
    baseline = float(baseline_wmape)
    model = float(model_wmape)
    if not math.isfinite(baseline) or not math.isfinite(model):
        raise ContractError("improvement inputs must be finite")
    if abs(baseline) <= epsilon:
        return math.nan
    return (baseline - model) / baseline * 100.0


def composition_shares(values: Sequence[float]) -> tuple[float, ...]:
    """Normalize a synthetic nonnegative composition; all-zero uses uniform fallback."""
    if not values:
        raise ContractError("composition requires at least one child")
    observed = tuple(float(value) for value in values)
    if any(not math.isfinite(value) or value < 0 for value in observed):
        raise ContractError("composition values must be finite and nonnegative")
    total = sum(observed)
    if total == 0:
        return tuple(1.0 / len(observed) for _ in observed)
    return tuple(value / total for value in observed)


def reconcile_to_parent(values: Sequence[float], parent_total: float) -> tuple[float, ...]:
    """Scale a synthetic composition to a nonnegative parent total."""
    parent = float(parent_total)
    if not math.isfinite(parent) or parent < 0:
        raise ContractError("parent total must be finite and nonnegative")
    shares = composition_shares(values)
    if parent == 0:
        return tuple(0.0 for _ in shares)
    return tuple(parent * share for share in shares)


def reconciliation_error(values: Sequence[float], parent_total: float) -> float:
    parent = float(parent_total)
    observed = tuple(float(value) for value in values)
    if any(not math.isfinite(value) for value in (*observed, parent)):
        raise ContractError("reconciliation inputs must be finite")
    return abs(sum(observed) - parent)


def assert_reconciled(values: Sequence[float], parent_total: float,
                      tolerance: float = 4.657e-10) -> None:
    if tolerance < 0 or not math.isfinite(tolerance):
        raise ContractError("reconciliation tolerance must be finite and nonnegative")
    error = reconciliation_error(values, parent_total)
    if error > tolerance:
        raise ContractError(f"reconciliation error {error} exceeds tolerance {tolerance}")


def forbidden_column_tokens(columns: Iterable[str]) -> set[str]:
    found: set[str] = set()
    for column in columns:
        tokens = str(column).lower().replace("-", "_").split("_")
        found.update(FORBIDDEN_RESULT_COLUMN_TOKENS.intersection(tokens))
    return found


def assert_header_only(path: Path, expected_columns: Sequence[str]) -> None:
    fields, rows = read_csv(path)
    if fields != list(expected_columns):
        raise ContractError(f"header-only schema drift: {rel(path)}")
    if rows:
        raise ContractError(f"header-only artifact has data rows: {rel(path)}")
    forbidden = forbidden_column_tokens(fields)
    if forbidden:
        raise ContractError(f"forbidden result columns in {rel(path)}: {sorted(forbidden)}")


def git_output(args: Sequence[str]) -> bytes:
    return subprocess.run(list(args), cwd=ROOT, check=True, capture_output=True).stdout


def is_phase289_owned_path(path: str) -> bool:
    normalized = str(path).replace("\\", "/").lstrip("./")
    return (normalized in PHASE289_OWNED_EXACT_PATHS or
            any(normalized.startswith(prefix) for prefix in PHASE289_OWNED_PREFIXES))


def validate_staged_index_contract(
    all_staged_paths: Sequence[str],
    restricted_patch_sha256: str,
    index_blobs: Mapping[str, str],
) -> dict[str, Any]:
    """Validate the frozen subset while allowing only Phase289 mixed-index extras."""
    all_paths = tuple(dict.fromkeys(str(path) for path in all_staged_paths))
    all_set = set(all_paths)
    frozen_set = set(STAGED_11)
    missing_frozen = sorted(frozen_set - all_set)
    if missing_frozen:
        raise ContractError(f"frozen staged path missing: {missing_frozen}")
    if restricted_patch_sha256 != STAGED_11_PATCH_SHA256:
        raise ContractError("staged eleven restricted patch changed")
    missing_blobs = sorted(path for path in all_paths if not index_blobs.get(path))
    if missing_blobs:
        raise ContractError(f"staged path lacks index blob: {missing_blobs}")
    extras = tuple(path for path in all_paths if path not in frozen_set)
    unrelated_extras = sorted(path for path in extras if not is_phase289_owned_path(path))
    if unrelated_extras:
        raise ContractError(f"unrelated extra staged path forbidden: {unrelated_extras}")
    return {
        "paths": list(STAGED_11),
        "frozen_paths": list(STAGED_11),
        "all_staged_paths": list(all_paths),
        "extra_staged_paths": list(extras),
        "cached_patch_sha256": restricted_patch_sha256,
        "index_blobs": {path: index_blobs[path] for path in all_paths},
    }


def staged_11_receipt() -> dict[str, Any]:
    names = git_output(("git", "diff", "--cached", "--name-only")).decode().splitlines()
    patch = git_output(("git", "diff", "--cached", "--binary", "--", *STAGED_11))
    patch_sha = sha256_bytes(patch)
    blobs: dict[str, str] = {}
    for path in names:
        line = git_output(("git", "ls-files", "-s", "--", path)).decode().strip()
        if not line:
            raise ContractError(f"staged path lacks index blob: {path}")
        blobs[path] = line.split()[1]
    return validate_staged_index_contract(names, patch_sha, blobs)


GENERATED_PATHS = frozenset(
    rel(path) for path in (*CSV_SCHEMAS, EXECUTION_MANIFEST, *REPORT_PATHS)
)


def parse_porcelain_z(raw: bytes) -> list[dict[str, Any]]:
    chunks = raw.split(b"\0")
    parsed: list[dict[str, Any]] = []
    index = 0
    while index < len(chunks):
        item = chunks[index]
        index += 1
        if not item:
            continue
        if len(item) < 4 or item[2:3] != b" ":
            raise ContractError("malformed porcelain-v1 -z status entry")
        status = item[:2].decode("ascii", errors="strict")
        paths = [item[3:].decode("utf-8", errors="surrogateescape")]
        if "R" in status or "C" in status:
            if index >= len(chunks) or not chunks[index]:
                raise ContractError("malformed porcelain rename/copy entry")
            paths.append(chunks[index].decode("utf-8", errors="surrogateescape"))
            index += 1
        parsed.append({"status": status, "paths": paths})
    return parsed


def unrelated_git_status_receipt_from_bytes(raw: bytes) -> dict[str, Any]:
    unrelated: list[dict[str, Any]] = []
    for entry in parse_porcelain_z(raw):
        paths = entry["paths"]
        if all(is_phase289_owned_path(path) for path in paths):
            continue
        unrelated.append(entry)
    return {
        "sha256": canonical_sha256(unrelated),
        "entry_count": len(unrelated),
        "paths": sorted({path for entry in unrelated for path in entry["paths"]}),
    }


def unrelated_git_status_receipt() -> dict[str, Any]:
    raw = git_output(("git", "status", "--porcelain=v1", "-z", "--untracked-files=all"))
    return unrelated_git_status_receipt_from_bytes(raw)


def protected_receipt() -> dict[str, Any]:
    manifest = json.loads(PHASE287_MANIFEST.read_text(encoding="utf-8"))
    expected = manifest.get("protection", {}).get("post", {}).get("protected_paths", {})
    if len(expected) != 26 or canonical_sha256(expected) != PROTECTED_26_MAP_SHA256:
        raise ContractError("protected 26-path authority drift")
    current = {path: path_digest(ROOT / path) for path in expected}
    if current != expected:
        changed = [path for path in expected if current.get(path) != expected.get(path)]
        raise ContractError(f"protected path changed: {changed}")
    if sha256_file(FINAL_CUBE) != FINAL_CUBE_SHA256:
        raise ContractError("final cube P0 changed")
    phase279 = path_digest(PHASE279_DIR)
    if phase279.get("sha256") != PHASE279_AGGREGATE_SHA256:
        raise ContractError("Phase279 P1 changed")
    return {
        "protected_path_count": 26,
        "protected_paths": current,
        "protected_map_sha256": PROTECTED_26_MAP_SHA256,
        "P0_final_cube": {"path": rel(FINAL_CUBE), "sha256": FINAL_CUBE_SHA256},
        "P1_phase279": {"path": rel(PHASE279_DIR), "sha256": PHASE279_AGGREGATE_SHA256,
                        "files": phase279["files"]},
    }


def validate_inputs() -> dict[str, Any]:
    for path, expected in INPUT_SHA256.items():
        if not path.is_file() or sha256_file(path) != expected:
            raise ContractError(f"input hash mismatch: {rel(path)}")
    sol_text = SOL_REPORT.read_text(encoding="utf-8")
    required_sol_tokens = (
        "**`BLOCKED_BY_MISSING_UPPER_ACTUAL`**",
        "selected_spatial_route=NONE",
        "selected_temporal_route=NONE",
        "selected_industry_route=NONE",
        "selected_joint_route=NONE",
        "preregistration_created=false",
        "performance_metric_creation_authorized=false",
    )
    for token in required_sol_tokens:
        if token not in sol_text:
            raise ContractError(f"Sol final lock token missing: {token}")
    for path in (*PREREGISTRATION_PATHS, *FORBIDDEN_RUNTIME_ARTIFACTS):
        if path.exists():
            raise ContractError(f"forbidden blocked-state artifact exists: {rel(path)}")
    return {
        "protected": protected_receipt(),
        "staged_11": staged_11_receipt(),
        "unrelated_git_status": unrelated_git_status_receipt(),
    }


def audit_registry_ledger_schema() -> dict[str, Any]:
    registry_fields, registry_rows = read_csv(UPPER_REGISTRY)
    if registry_fields != list(UPPER_REGISTRY_COLUMNS) or len(registry_rows) != 10:
        raise ContractError("upper registry must be 10 rows x exact 25 columns")
    source_ids = [row["source_id"] for row in registry_rows]
    if len(source_ids) != len(set(source_ids)):
        raise ContractError("upper registry duplicate source_id")
    e1 = [row for row in registry_rows if row["source_id"] == "S_KOSIS_MMS_KSIC10_2020_2022"]
    if len(e1) != 1 or e1[0]["use_decision"] != "E1_FAIL_STOP_NO_PIVOT_NEXT_SOL_DELTA_ONLY":
        raise ContractError("S-MMS registry row is not fail-closed")

    ledger_fields, ledger_rows = read_csv(EXPOSURE_LEDGER)
    if len(ledger_fields) != 49 or len(ledger_rows) != 12:
        raise ContractError("exposure ledger must be 12 rows x 49 columns")
    if len({row["record_id"] for row in ledger_rows}) != 12:
        raise ContractError("exposure ledger duplicate record_id")
    eligible = [row for row in ledger_rows if row.get("confirmatory_eligibility") == "YES"]
    if eligible:
        raise ContractError("confirmatory eligible ledger row found")
    r12 = [row for row in ledger_rows if row.get("record_id") == "R12"]
    if len(r12) != 1 or r12[0].get("confirmatory_eligibility") != "NO":
        raise ContractError("R12 exposure collision is not closed as NO")

    mapping_fields, mapping_rows = read_csv(RESOLUTION_MAPPING)
    if len(mapping_fields) != 39 or len(mapping_rows) != 13:
        raise ContractError("resolution mapping must be 13 rows x 39 columns")

    schema_fields, schema_rows = read_csv(SCHEMA_MANIFEST)
    forbidden = forbidden_column_tokens(schema_fields)
    if forbidden:
        raise ContractError(f"schema manifest contains forbidden result columns: {sorted(forbidden)}")
    if len(schema_fields) != 47 or len(schema_rows) != 15:
        raise ContractError("schema-key manifest must be 15 rows x 47 columns")
    keys = [(row.get("batch_id"), row.get("source_id"), row.get("manifest_row_id"))
            for row in schema_rows]
    if len(keys) != len(set(keys)):
        raise ContractError("schema-key manifest duplicate composite key")
    return {
        "upper_registry": {"rows": 10, "columns": 25, "duplicate_source_ids": 0,
                           "eligible_routes": 0,
                           "e1_use_decision": e1[0]["use_decision"]},
        "exposure_ledger": {"rows": 12, "columns": 49, "duplicate_record_ids": 0,
                            "confirmatory_eligible_rows": 0,
                            "R12_confirmatory_eligibility": "NO"},
        "resolution_mapping": {"rows": 13, "columns": 39},
        "schema_key_manifest": {"rows": 15, "columns": 47,
                                "duplicate_keys": 0,
                                "forbidden_result_columns": 0},
    }


def audit_raw_receipt_and_access_log() -> dict[str, Any]:
    receipt = json.loads(RAW_RECEIPT.read_text(encoding="utf-8"))
    inventory = receipt.get("closed_raw_inventory", {})
    files = receipt.get("files", [])
    if (inventory.get("expected_file_count"), inventory.get("observed_file_count"),
            inventory.get("missing_file_count"), inventory.get("unexpected_file_count")) != (3, 3, 0, 0):
        raise ContractError("raw inventory is not closed 3/3")
    if inventory.get("inventory_closed") is not True or len(files) != 3:
        raise ContractError("raw receipt inventory closure mismatch")
    aggregate_bytes = bytearray()
    file_receipts: list[dict[str, Any]] = []
    for item in sorted(files, key=lambda value: value["provider_filename"]):
        path = ROOT / item["local_path"]
        if not path.is_file() or path.stat().st_size != item["byte_size"]:
            raise ContractError(f"raw archive size/path mismatch: {item['local_path']}")
        digest = sha256_file(path)  # byte hashing only; no archive listing/parser/decompression
        if digest != item["sha256"]:
            raise ContractError(f"raw archive hash mismatch: {item['local_path']}")
        if item.get("content_inspected") is not False or item.get("archive_decompressed") is not False:
            raise ContractError("raw receipt reports archive content access")
        if item.get("target_value_read_success") != 0:
            raise ContractError("raw receipt reports target-value access")
        aggregate_bytes.extend(item["provider_filename"].encode("utf-8"))
        aggregate_bytes.extend(b"\0")
        aggregate_bytes.extend(digest.encode("ascii"))
        aggregate_bytes.extend(b"\n")
        file_receipts.append({"path": item["local_path"], "bytes": item["byte_size"],
                              "sha256": digest})
    aggregate = sha256_bytes(bytes(aggregate_bytes))
    if aggregate != "4d5f5050814b06b0722911a4e067cba08db9b0327c90c8d3a097d5e5949ad5e8":
        raise ContractError("raw aggregate hash mismatch")

    logs = [json.loads(line) for line in ACCESS_LOG.read_text(encoding="utf-8").splitlines()
            if line.strip()]
    if [row.get("sequence") for row in logs] != list(range(1, 27)):
        raise ContractError("access log must have sequential rows 1..26")
    sums = {field: sum(int(row.get(field, 0) or 0) for row in logs) for field in (
        "target_value_read_success", "value_parser_ran", "schema_parser_ran",
        "archive_decompressed",
    )}
    if any(sums.values()):
        raise ContractError(f"access log reports forbidden value/parser/decompress action: {sums}")
    summary = receipt.get("value_access_summary", {})
    expected_summary = {
        "target_value_read_attempts": 0,
        "target_value_read_success": 0,
        "value_parser_runs": 0,
        "schema_parser_runs_on_provider_archives": 0,
        "archive_list_or_decompression_runs": 0,
    }
    if any(summary.get(key) != value for key, value in expected_summary.items()):
        raise ContractError("raw receipt value-access summary drift")
    return {
        "raw_inventory": {"expected": 3, "observed": 3, "missing": 0,
                          "unexpected": 0, "closed": True,
                          "aggregate_sha256": aggregate, "files": file_receipts,
                          "archive_content_opened": False},
        "access_log": {"rows": 26, "sequence_start": 1, "sequence_end": 26,
                       **sums},
        "no_value_access": True,
    }


def stable_semantic_contract() -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "bounded_state": BOUNDED_STATE,
        "sol_decision": SOL_DECISION,
        "selected_routes": {"spatial": "NONE", "industry": "NONE",
                            "temporal": "NONE", "joint": "NONE"},
        "hard_gate_eligible_routes": 0,
        "clean_independent_clusters": 0,
        "preregistration_created": False,
        "model_trained": False,
        "metric_created": False,
        "accuracy_metric_rows": 0,
        "numeric_result_rows": 0,
        "baseline_disposition": "RETAIN_PHASE278_PHASE44_45_DENTON_BASELINES",
        "fine_actual_available": False,
        "fine_accuracy_metric_created": False,
        "upper_validation_claim_only": True,
        "upper_performance_claim_created": False,
        "five_percent_claim_created": False,
        "shadow_cube_created": False,
        "final_cube_modified": False,
        "Phase279_modified": False,
        "archive_decompressed": False,
        "value_parser_runs": 0,
        "target_value_read_success": 0,
        "no_pivot": True,
    }


def axis_report(axis: str, baseline: str, next_source: str) -> str:
    title = {"spatial": "공간", "industry": "산업", "temporal": "시간"}[axis]
    return f"""# 포항 Phase289 {title}축 상위 유사검증

## 판정

- `route`: `NONE`
- `execution_status`: `NOT_ESTIMABLE`
- `bounded_state`: `{BOUNDED_STATE}`
- `clean_independent_clusters`: `0`
- `performance_metric_created`: `false`
- `five_percent_claim_created`: `false`

Sol의 E1 최종 판정에서 prior-unexposed·vintage-locked·schema-resolved 공식 상위
actual 경로가 하나도 남지 않았다. 따라서 actual 값, prediction, WMAPE·MAE,
bootstrap 또는 baseline 비교를 열거나 계산하지 않았다. 이 보고서의 완료는 성능
PASS가 아니라 fail-closed 차단 상태의 재현이다.

## Baseline disposition

`{baseline}`을 그대로 유지한다. Phase279와 기존 final cube는 수정하지 않았고,
shadow cube도 만들지 않았다.

## 구현 구조

통합 runner가 7개 결과 CSV를 exact header-only 0행으로 생성한다. 축별 thin wrapper는
Sol의 `route=NONE`, 해당 CSV의 0행, manifest의 차단 상태만 재감사하며 모델 코드를
호출하지 않는다.

## 금지 주장

- 상위 analog 성능 또는 평균 5% 달성
- baseline 대비 개선 또는 축 PASS
- 읍면동×소분류×월 세부 정확도 개선
- reconciliation 또는 원문 hash 일치를 predictive accuracy로 해석
- transfer grade A/B, production readiness 또는 final-cube 교체

## 재개 조건

{next_source} 이 자료는 prior-unexposed여야 하고 동일 universe의 parent/child,
suppression·other 규칙, complete boundary/KSIC mapping, first-release/revision vintage,
fold-cutoff feature bytes를 함께 제공해야 한다. 수치 point estimate에는 최소 3개,
지원된 상위 5% 문구에는 최소 5개의 clean independent cluster가 필요하다. 재개는
Phase289 내부 pivot이 아니라 별도 새 Goal에서만 허용된다.
"""


def joint_report() -> str:
    return f"""# 포항 Phase289 결합 상위 큐브 검증

## 판정

- `route`: `NONE`
- `execution_status`: `NOT_ESTIMABLE`
- `bounded_state`: `{BOUNDED_STATE}`
- `axis_pass_count`: `0`
- `joint_metric_created`: `false`
- `five_percent_claim_created`: `false`

축별 hard-gate eligible route와 PASS가 모두 0이고, prior-unexposed·동일 vintage의
pairwise/3-axis 공식 child cube도 없다. 결합순서, 신규 fit, prediction, negative
control, WMAPE·MAE 또는 accounting-to-accuracy 변환을 실행하지 않았다. 결합 CSV는
계약 header만 가진 0행이다.

기존 Phase278 공간, Phase44/45 산업, 비례형 Denton 시간 baseline과 기존 final cube를
유지한다. pairwise source의 존재나 여러 view의 합을 full 3D evidence로 세지 않는다.

금지 주장은 joint PASS, 평균 5%, transfer grade A/B, fine shadow, production readiness,
reconciliation-only gain의 predictive improvement 해석이다.

재개에는 최소 두 축의 사전등록 독립 PASS와, 같은 cell·construct·vintage의 새
prior-unexposed 공식 pairwise 또는 3-axis actual, 완전한 margin/accounting 계약이
필요하다. 이는 별도 새 Goal에서만 심사한다.
"""


def transfer_report() -> str:
    return f"""# 포항 Phase289 전이 가능성 평가

## 최종 평가

| operator | route | status | grade | baseline |
| --- | --- | --- | --- | --- |
| spatial | `NONE` | `NOT_ESTIMABLE` | `E` | Phase278 유지 |
| industry | `NONE` | `NOT_ESTIMABLE` | `E` | Phase44/45·fallback 유지 |
| temporal | `NONE` | `NOT_ESTIMABLE` | `E` | 비례형 Denton 유지 |
| joint | `NONE` | `NOT_ESTIMABLE` | `E` | 기존 결합 baseline 유지 |

`E`는 성능이 나쁘다는 수치등급이 아니라 eligible upper actual·vintage·schema가
부족해 검증할 수 없다는 증거 차단 등급이다. metric, fold win, bootstrap,
negative-control 성능과 5% point estimate는 모두 생성하지 않았다.

## Claim ceiling

허용되는 최대 주장은 E1에서 raw archive 3/3의 bytes/hash와 current-batch value-read
0을 확인했으나 exact historical access UNKNOWN, successor exposure, parent·suppression·
boundary·vintage·feature-cutoff 결손 때문에 clean confirmatory route가 0이라는 것이다.

상위 또는 fine WMAPE·MAE, 평균 5%, baseline 개선, transferable candidate, Grade A/B,
fine shadow, final-cube 변경 및 production readiness 주장은 금지한다.

## 다음 source 조건

genuinely new prior-unexposed direct upper actual이 source bytes, exact schema, 동일
universe parent/child, suppression closure, mapping, first-release/revision history와
prediction-cutoff feature bytes를 함께 제공할 때만 별도 Goal에서 재개한다. 현재
Phase289에서는 no-pivot이며 baseline과 final cube를 유지한다.
"""


def report_payloads() -> dict[Path, str]:
    return {
        SPATIAL_REPORT: axis_report(
            "spatial", "Phase278 공간 baseline",
            "새 공식 parent→child 공간 actual과 기준연도 경계 crosswalk가 필요하다."),
        INDUSTRY_REPORT: axis_report(
            "industry", "Phase44/45 산업 anchor와 기존 소분류 fallback",
            "새 공식 대/중분류 parent→child 산업 actual과 lossless KSIC crosswalk가 필요하다."),
        TEMPORAL_REPORT: axis_report(
            "temporal", "현행 비례형 Denton/indicator temporal baseline",
            "새 공식 annual→quarter child actual과 각 fold 당시의 historical indicator bytes가 필요하다."),
        JOINT_REPORT: joint_report(),
        TRANSFER_REPORT: transfer_report(),
    }


def build_manifest(
    pre: Mapping[str, Any],
    post: Mapping[str, Any],
    metadata_audit: Mapping[str, Any],
    access_audit: Mapping[str, Any],
    output_hashes: Mapping[str, str],
    output_schemas: Mapping[str, Any],
) -> dict[str, Any]:
    stable = stable_semantic_contract()
    return {
        "phase": 289,
        "schema_version": SCHEMA_VERSION,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "semantic_contract": stable,
        "semantic_contract_sha256": canonical_sha256(stable),
        **stable,
        "branch": subprocess.run(["git", "branch", "--show-current"], cwd=ROOT,
                                 text=True, capture_output=True, check=True).stdout.strip(),
        "git_head": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                   text=True, capture_output=True, check=True).stdout.strip(),
        "environment": {"python": sys.version.split()[0], "platform": platform.platform(),
                        "csv_encoding": CSV_ENCODING},
        "input_hashes": {rel(path): digest for path, digest in INPUT_SHA256.items()},
        "code_hashes": {rel(path): sha256_file(path) for path in PHASE289_CODE_PATHS},
        "phase289_owned_path_contract": {
            "exact_paths": sorted(PHASE289_OWNED_EXACT_PATHS),
            "prefixes": list(PHASE289_OWNED_PREFIXES),
            "mixed_index_policy": "FROZEN_11_SUBSET_PLUS_PHASE289_OWNED_EXTRAS_ONLY",
        },
        "output_hashes": dict(output_hashes),
        "output_schemas": dict(output_schemas),
        "row_counts": {path: value["rows"] for path, value in output_schemas.items()},
        "duplicate_rows": 0,
        "nonfinite_rows": 0,
        "numeric_metric_rows": 0,
        "forbidden_result_columns": 0,
        "metadata_receipts": dict(metadata_audit),
        "raw_hash_receipt": access_audit["raw_inventory"],
        "access_log_receipt": access_audit["access_log"],
        "no_value_access": access_audit["no_value_access"],
        "preregistration_absence": {rel(path): not path.exists()
                                     for path in PREREGISTRATION_PATHS},
        "forbidden_runtime_artifact_absence": {rel(path): not path.exists()
                                                for path in FORBIDDEN_RUNTIME_ARTIFACTS},
        "protection": {
            "pre": pre,
            "post": post,
            "unchanged": pre == post,
        },
        "integration": {
            "owner": "scripts/run_phase289_multiresolution_analog_validation.py",
            "wrappers": {
                "registry": "scripts/build_phase289_upper_actual_registry.py",
                "spatial": "scripts/run_phase289_spatial_analog_validation.py",
                "industry": "scripts/run_phase289_industry_analog_validation.py",
                "temporal": "scripts/run_phase289_temporal_analog_validation.py",
                "joint": "scripts/run_phase289_joint_coarse_cube_validation.py",
            },
            "wrapper_mode": "READ_ONLY_BLOCKED_STATE_AUDIT_NO_MODEL_CALL",
        },
        "commands": [
            ".venv/bin/python -m pytest -q tests/test_phase289_multiresolution_analog_validation.py",
            ".venv/bin/python scripts/run_phase289_multiresolution_analog_validation.py",
            ".venv/bin/python scripts/verify_phase289_multiresolution_analog_validation.py",
        ],
    }


def run_integrated() -> None:
    pre = validate_inputs()
    metadata_audit = audit_registry_ledger_schema()
    access_audit = audit_raw_receipt_and_access_log()
    reports = report_payloads()
    unrelated_before = pre["unrelated_git_status"]

    with tempfile.TemporaryDirectory(prefix=".phase289_blocked_", dir=PROCESSED) as temp_name:
        temp = Path(temp_name)
        staged: dict[Path, Path] = {}

        for final, columns in CSV_SCHEMAS.items():
            candidate = temp / final.name
            write_csv(candidate, columns, [])
            assert_header_only(candidate, columns)
            staged[final] = candidate

        for final, text in reports.items():
            for claim in FORBIDDEN_POSITIVE_CLAIMS:
                if claim in text:
                    raise ContractError(f"forbidden positive claim in generated report: {claim}")
            candidate = temp / final.name
            candidate.write_text(text, encoding="utf-8")
            staged[final] = candidate

        output_hashes = {rel(final): sha256_file(candidate) for final, candidate in staged.items()}
        output_schemas = {
            rel(path): {"columns": list(columns), "rows": 0, "header_only": True}
            for path, columns in CSV_SCHEMAS.items()
        }
        for path in REPORT_PATHS:
            output_schemas[rel(path)] = {"format": "markdown", "rows": None,
                                         "semantic_status": "BLOCKED_NOT_ESTIMABLE"}

        post = validate_inputs()
        if pre != post:
            raise ContractError("input/protection/Git receipt changed during generation")
        if unrelated_before != post["unrelated_git_status"]:
            raise ContractError("unrelated Git state changed during generation")
        manifest = build_manifest(pre, post, metadata_audit, access_audit,
                                  output_hashes, output_schemas)
        manifest_stage = temp / EXECUTION_MANIFEST.name
        manifest_stage.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

        for final, candidate in staged.items():
            final.parent.mkdir(parents=True, exist_ok=True)
            os.replace(candidate, final)
        os.replace(manifest_stage, EXECUTION_MANIFEST)

    print("Phase289 blocked header-only runner: PASS")
    print(json.dumps({"bounded_state": BOUNDED_STATE, "selected_routes": "NONE",
                      "header_only_csvs": len(CSV_SCHEMAS), "data_rows": 0,
                      "metric_rows": 0, "five_percent_claim_created": False,
                      "final_cube_modified": False}, ensure_ascii=False))


def load_execution_manifest() -> dict[str, Any]:
    if not EXECUTION_MANIFEST.is_file():
        raise ContractError("execution manifest missing; run integrated runner first")
    return json.loads(EXECUTION_MANIFEST.read_text(encoding="utf-8"))


def axis_audit_entrypoint(axis: str) -> None:
    mapping = {
        "spatial": SPATIAL_PREDICTIONS,
        "industry": INDUSTRY_PREDICTIONS,
        "temporal": TEMPORAL_PREDICTIONS,
        "joint": JOINT_PREDICTIONS,
    }
    if axis not in mapping:
        raise ContractError(f"unknown axis: {axis}")
    manifest = load_execution_manifest()
    if manifest.get("bounded_state") != BOUNDED_STATE:
        raise ContractError("execution manifest bounded state drift")
    if manifest.get("selected_routes", {}).get(axis) != "NONE":
        raise ContractError(f"{axis} route is not NONE")
    assert_header_only(mapping[axis], CSV_SCHEMAS[mapping[axis]])
    print(f"Phase289 {axis} blocked audit: PASS (route=NONE, rows=0)")


def registry_audit_entrypoint() -> None:
    receipt = audit_registry_ledger_schema()
    if receipt["upper_registry"]["eligible_routes"] != 0:
        raise ContractError("eligible registry route found")
    print("Phase289 upper-actual registry read-only audit: PASS (eligible_routes=0)")


def main() -> None:
    run_integrated()


if __name__ == "__main__":
    try:
        main()
    except ContractError as exc:
        raise SystemExit(f"Phase289 blocked runner FAIL: {exc}") from exc
