#!/usr/bin/env python3
"""Build the Phase288 Route-C metadata-only evidence package.

This runner is intentionally fail-closed.  It never parses Phase279 cells or
final-cube values, creates no numeric proxy/share rows, and publishes only the
metadata outputs locked by the Sol council decision.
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
OFFICIAL_RAW_DIR = ROOT / "data" / "raw" / "phase288_official_data_registry_20260811"

SOL_DECISION = ROOT / "reports" / "pohang_phase288_sol_council_decision.md"
CLAIM_CONTRACT = ROOT / "reports" / "pohang_phase288_no_actual_claim_contract.md"
SOURCE_LEDGER = PROCESSED / "phase288_source_ledger.csv"
BUILDING_MANIFEST = PROCESSED / "phase287_buildinghub" / "execution_manifest.json"
BUILDING_COVERAGE = PROCESSED / "phase287_buildinghub_coverage_audit.csv"
F37_MAPPING = PROCESSED / "phase286_pohang_f37" / "mapping_audit.csv"
FINAL_CUBE = PROCESSED / "partial_stats_phase45_pohang_final_multiresolution_cube.parquet"
PHASE279_DIR = PROCESSED / "phase279_pohang_gu_sales_full_nested_cv"

PROXY_REGISTRY = PROCESSED / "phase288_proxy_registry.csv"
SPATIAL_AUDIT = PROCESSED / "phase288_spatial_attribution_audit.csv"
PROXY_SCENARIOS = PROCESSED / "phase288_proxy_scenarios.csv"
VALIDATION_DIAGNOSTICS = PROCESSED / "phase288_proxy_validation_diagnostics.csv"
SENSITIVITY_RESULTS = PROCESSED / "phase288_sensitivity_results.csv"
CONFIDENCE_SCORES = PROCESSED / "phase288_confidence_scores.csv"
SIDECAR = PROCESSED / "phase288_pohang_proxy_evidence_sidecar.csv"
EXECUTION_MANIFEST = PROCESSED / "phase288_execution_manifest.json"

SELECTED_ROUTE = "C_BASELINE_UNCERTAINTY_METADATA"
NEXT_ACTION = "VALIDATION_ONLY"
END_STATE = "baseline_only_with_uncertainty_metadata"
SOL_CONTRACT_SHA256 = "84a81a3fafcdbe6a66bf9432aa5a843366c8435d785ceda75d87800e82a02392"
EMPTY_REASON = "ROUTE_C_NO_NUMERIC_PROXY"
ACCURACY_STATUS = "NOT_ESTIMABLE_NO_INDEPENDENT_ACTUAL"
BASELINE_LINK_STATUS = "IDENTITY_REFERENCE_ONLY_NO_VALUE_READ"
BUILDING_LABEL = "current_snapshot_retrospective_reconstruction"
CSV_ENCODING = "utf-8-sig"
SCHEMA_VERSION = "phase288_route_c_v1"

INPUT_SHA256 = {
    CLAIM_CONTRACT: "9444b13321b8e5a15fcccc9bb7611fd913ef173bfaec4ead00d98e13ca95cc18",
    SOURCE_LEDGER: "6672f154304699afac62b82b70e37d3bbefe6019a00fd948508f45a8d0a66b26",
    BUILDING_MANIFEST: "9778e6b14a89f76c2aafb4048107d1f3819e417e51f39af21f3728fc5b3f88be",
    BUILDING_COVERAGE: "992285291309461f1b783d4ad4a7d7e54a9ef6ed13d3ac064872388b33a13abd",
    F37_MAPPING: "af37d26c9b5e7477b0305d60b5a8435ce94b6a4fa964e310067d38160b0bbaf0",
}
FINAL_CUBE_SHA256 = "372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63"
PHASE279_AGGREGATE_SHA256 = "b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3"
AUXILIARY_RAW_SHA256 = {
    OFFICIAL_RAW_DIR / "hasudoinfo_layer_config.js":
        "5a50400b1407e04cb1b225d5910c48ff148750fb119f040343d46c83bc62a731",
    OFFICIAL_RAW_DIR / "hasudoinfo_main.js":
        "17fee36437f545d06e40bcc5fe00f497cb5ae4bbc4e28c51c40b9684b43668ce",
    OFFICIAL_RAW_DIR / "pohang_construction_payment_current.pdf":
        "cab71533478e23afe9f45d8e7925d93df545ef1089ae8051eb0b77e6329da1b5",
    OFFICIAL_RAW_DIR / "pohang_sewer_plan_access_notice.html":
        "83b3412309494d3555720782270801aca0604ce1802a23b6a5c7f8a78589ed95",
}

MANDATORY_SOURCE_FIELDS = (
    "source_id", "title", "institution", "url_or_doi", "source_type",
    "reference_period", "release_date", "revision_date", "retrieved_at",
    "historical_vintage_status", "geography", "industry_classification",
    "spatial_attribution_rule", "claim_supported", "limitation",
    "local_raw_path", "sha256",
)

PROXY_REGISTRY_COLUMNS = (
    "schema_version", "source_id", "title", "institution", "url_or_doi",
    "source_type", "reference_period", "release_date", "revision_date",
    "retrieved_at", "historical_vintage_status", "geography",
    "industry_classification", "spatial_attribution_rule", "claim_supported",
    "limitation", "local_raw_path", "raw_sha256", "status", "source_route",
    "use_decision", "source_family_id", "spatial_gate", "construct_role",
    "accuracy_status",
)

SIDECAR_COLUMNS = (
    "schema_version", "selected_route", "source_id", "source_family_id",
    "source_route", "use_decision", "reference_period",
    "historical_vintage_status", "geography", "spatial_gate",
    "construct_role", "raw_sha256", "local_raw_path", "limitation",
    "accuracy_status", "baseline_link_status",
)

EMPTY_OUTPUT_COLUMNS = {
    SPATIAL_AUDIT: (
        "schema_version", "selected_route", "source_id", "assignment_rule",
        "district_attribution_rate", "unassigned_rate", "multiassigned_rate",
        "boundary_version", "address_shortcut_used", "data_status",
    ),
    PROXY_SCENARIOS: (
        "schema_version", "scenario_id", "scenario_status", "source_family_id",
        "year", "activity_nam", "activity_buk", "share_nam", "share_buk",
        "log_ratio_nam_buk", "empty_reason",
    ),
    VALIDATION_DIAGNOSTICS: (
        "schema_version", "validation_id", "status", "metric_name",
        "structural_consistency", "empty_reason",
    ),
    SENSITIVITY_RESULTS: (
        "schema_version", "configuration_id", "scenario_id", "diagnostic_type",
        "proxy_gap", "scenario_spread", "empty_reason",
    ),
    CONFIDENCE_SCORES: (
        "schema_version", "route", "evidence_score", "evidence_grade",
        "confidence_is_accuracy", "empty_reason",
    ),
}

FORBIDDEN_COLUMNS = frozenset({"actual_accuracy", "validated_mae", "confirmed_improvement"})
FORBIDDEN_POSITIVE_CLAIMS = (
    "남구·북구 매출비중 정확도가 개선됐다",
    "정확도 개선",
    "MAE 개선",
    "WAPE 개선",
    "실제 매출을 더 잘 예측",
    "독립검증 통과",
    "통계적 유의성이 확인",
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

SOURCE_FAMILIES = {
    "F41_BUILDINGHUB_ARCHPMS": "BUILDINGHUB_ARCHPMS_CURRENT",
    "F41_PPS_CONTRACT": "PPS_CONTRACT_CURRENT_REGISTER",
    "F41_POHANG_PAYMENT": "POHANG_PAYMENT_CURRENT_REGISTER",
    "F41_KOSIS_ORDERS": "KOSIS_CONSTRUCTION_ORDERS_METHOD",
    "F37_KECO_FACILITY_YEAR": "KECO_PUBLIC_SEWER_FACILITY_ANNUAL",
    "F37_HASUDO_GIS": "HASUDO_CURRENT_GIS",
    "F37_POHANG_FACILITIES": "POHANG_SEWER_FACILITY_SUMMARY",
    "F37_SEWER_STATS_METHOD": "SEWER_STATISTICS_METHOD",
}

CONSTRUCT_ROLES = {
    "F41_BUILDINGHUB_ARCHPMS": "RELATED_BUILDING_SITE_ADMINISTRATIVE_ACTIVITY",
    "F41_PPS_CONTRACT": "PUBLIC_CONTRACT_REGISTER_NOT_EARNED_FLOW",
    "F41_POHANG_PAYMENT": "MUNICIPAL_PAYMENT_REGISTER_PARTIAL_COVERAGE",
    "F41_KOSIS_ORDERS": "HIGHER_LEVEL_SEMANTIC_BENCHMARK_ONLY",
    "F37_KECO_FACILITY_YEAR": "FACILITY_PHYSICAL_ACTIVITY_NOT_SERVICE_ORIGIN",
    "F37_HASUDO_GIS": "CURRENT_SERVICE_AREA_METADATA_UNUSABLE_FOR_MAPPING",
    "F37_POHANG_FACILITIES": "FACILITY_INFRASTRUCTURE_SUMMARY_ONLY",
    "F37_SEWER_STATS_METHOD": "SEMANTIC_DEFINITION_ONLY",
}

SCENARIO_STATUS = {
    "S0": "REFERENCE_ONLY_NO_VALUE_READ_NO_ROW_EMISSION",
    "S1": "NOT_EXECUTABLE_ROUTE_NOT_SELECTED",
    "S2": "NOT_EXECUTABLE_ROUTE_NOT_SELECTED",
    "S3": "NOT_EXECUTABLE_ROUTE_NOT_SELECTED",
    "S4": "NA_GATE_FAILED_AND_ROUTE_NOT_SELECTED",
}

VALIDATION_STATUS = {
    "V1": "EXECUTABLE_METADATA_ONLY",
    "V2": "EXECUTABLE_RUBRIC_ONLY",
    "V3": "NOT_EXECUTABLE_NO_NUMERIC_PROXY",
    "V4": "NOT_EXECUTABLE_NO_INTENDED_PROXY_OR_CONTROL",
    "V5": "NOT_EXECUTABLE_NO_PROXY_AGGREGATE",
    "V6": "NOT_EXECUTABLE_NO_PROXY_AND_NO_INDEPENDENT_EVENT_REGISTRY",
    "V7": "NOT_EXECUTABLE_NO_NUMERIC_MAPPING",
    "V8": "NOT_EXECUTABLE_NO_PROXY_SERIES_OR_INDEPENDENT_CRITERION",
    "V9": "EXECUTABLE_FAIL_CLOSED_FIXTURE_ONLY",
}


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


def path_digest(path: Path) -> dict[str, Any]:
    """Match the Phase287 directory digest contract without parsing values."""
    if not path.exists():
        return {"status": "MISSING", "sha256": "", "files": 0}
    if path.is_file():
        return {"status": "PRESENT", "sha256": sha256_file(path), "files": 1}
    entries: list[str] = []
    for child in sorted(p for p in path.rglob("*") if p.is_file()):
        entries.append(f"{child.relative_to(path).as_posix()}\0{sha256_file(child)}")
    return {
        "status": "PRESENT",
        "sha256": sha256_bytes("\n".join(entries).encode()),
        "files": len(entries),
    }


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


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


def sol_lock_hash(text: str) -> str:
    marker = "\nLOCK_BEGIN\n"
    start = text.find(marker)
    if start < 0:
        raise ContractError("Sol LOCK_BEGIN block missing")
    start += 1
    end_marker = "\nLOCK_END\n"
    end = text.find(end_marker, start)
    if end < 0:
        raise ContractError("Sol LOCK_END block missing")
    end += len(end_marker)
    return sha256_bytes(text[start:end].encode("utf-8"))


def validate_claim_contract(
    *,
    independent_actual_rows: int,
    accuracy_metric_rows: int,
    output_columns: Iterable[str] = (),
    report_text: str = "",
    modified_paths: Iterable[str] = (),
) -> None:
    if independent_actual_rows != 0:
        raise ContractError("independent actual rows must be zero")
    if accuracy_metric_rows != 0:
        raise ContractError("accuracy metric rows must be zero")
    normalized = {str(column).strip().lower() for column in output_columns}
    if normalized & FORBIDDEN_COLUMNS:
        raise ContractError(f"forbidden output columns: {sorted(normalized & FORBIDDEN_COLUMNS)}")
    for token in FORBIDDEN_POSITIVE_CLAIMS:
        if token in report_text:
            raise ContractError(f"forbidden positive claim: {token}")
    protected = ("phase279_pohang_gu_sales_full_nested_cv", "partial_stats_phase45_pohang_final_multiresolution_cube")
    for path in modified_paths:
        if any(token in path for token in protected):
            raise ContractError(f"protected numeric path modified: {path}")


def composition_from_activity(
    nam: float,
    buk: float,
    *,
    q_m: float | None = None,
    lambda_ratio: float = 0.5,
) -> dict[str, Any]:
    """Synthetic-only two-part composition contract used by V9 tests."""
    for value in (nam, buk):
        if not math.isfinite(value) or value < 0:
            raise ContractError("activity must be finite and nonnegative")
    if nam == 0 and buk == 0:
        return {"status": "NA_BOTH_ZERO", "dof": 1, "share_nam": None, "share_buk": None,
                "log_ratio": None, "ilr": None, "epsilon_used": False}
    epsilon_used = False
    if nam == 0 or buk == 0:
        if q_m is None:
            share_nam = nam / (nam + buk)
            share_buk = buk / (nam + buk)
            log_ratio = math.inf if nam > 0 else -math.inf
            return {"status": "BOUNDARY_ZERO_NO_FINITE_METRIC", "dof": 1,
                    "share_nam": share_nam, "share_buk": share_buk,
                    "log_ratio": log_ratio, "ilr": math.copysign(math.inf, log_ratio),
                    "epsilon_used": False}
        if not math.isfinite(q_m) or q_m <= 0:
            raise ContractError("official q_m must be positive")
        if lambda_ratio not in {0.25, 0.5, 1.0}:
            raise ContractError("lambda ratio must be q/4, q/2, or q")
        replacement = q_m * lambda_ratio
        nam = replacement if nam == 0 else nam
        buk = replacement if buk == 0 else buk
        epsilon_used = True
    total = nam + buk
    share_nam = nam / total
    share_buk = buk / total
    log_ratio = math.log(share_nam / share_buk)
    return {"status": "OK_ROUNDED_ZERO_REPLACED" if epsilon_used else "OK_INTERIOR",
            "dof": 1, "share_nam": share_nam, "share_buk": share_buk,
            "log_ratio": log_ratio, "ilr": log_ratio / math.sqrt(2),
            "epsilon_used": epsilon_used}


def validate_spatial_fixture(rows: Sequence[Mapping[str, Any]]) -> dict[str, int]:
    """Synthetic-only spatial contract; production Route C passes no rows."""
    unassigned = 0
    multiassigned = 0
    for row in rows:
        if not str(row.get("boundary_version", "")).strip():
            raise ContractError("boundary version is required")
        if bool(row.get("address_shortcut_used", False)):
            raise ContractError("facility/worksite address shortcut is forbidden")
        assignments = int(row.get("assignment_count", 0))
        if assignments < 0:
            raise ContractError("negative assignment count")
        if assignments == 0:
            unassigned += 1
        elif assignments > 1:
            multiassigned += 1
        south = row.get("service_fraction_nam")
        north = row.get("service_fraction_buk")
        if (south is None) != (north is None):
            raise ContractError("service fractions must be paired")
        if south is not None:
            south_f, north_f = float(south), float(north)
            if min(south_f, north_f) < 0 or abs(south_f + north_f - 1.0) > 1e-12:
                raise ContractError("service fractions must be nonnegative and sum to one")
    return {"rows": len(rows), "unassigned": unassigned, "multiassigned": multiassigned}


def validate_scenario_budget(scenario_ids: Iterable[str]) -> tuple[str, ...]:
    values = tuple(dict.fromkeys(scenario_ids))
    if len(values) > 5:
        raise ContractError("named scenario budget exceeds five")
    return values


def remove_top_k(values: Sequence[float], k: int) -> tuple[float, ...]:
    if k < 0 or k > len(values):
        raise ContractError("invalid top-k removal")
    indexed = sorted(enumerate(values), key=lambda pair: (-pair[1], pair[0]))
    removed = {index for index, _ in indexed[:k]}
    return tuple(value for index, value in enumerate(values) if index not in removed)


def source_removal_sets(source_families: Iterable[str]) -> tuple[tuple[str, ...], ...]:
    families = tuple(sorted(set(source_families)))
    return (families,) + tuple(tuple(x for x in families if x != drop) for drop in families)


def temporal_parameter_grid(
    event_to_activity_delay: Sequence[int] = (0, 1, 2),
    criterion_proxy_offset: Sequence[int] = (-2, -1, 0, 1),
) -> tuple[dict[str, int], ...]:
    return tuple({"event_to_activity_delay": delay, "criterion_proxy_offset": offset}
                 for delay in event_to_activity_delay for offset in criterion_proxy_offset)


def git_output(args: Sequence[str]) -> bytes:
    proc = subprocess.run(list(args), cwd=ROOT, check=True, capture_output=True)
    return proc.stdout


def staged_11_receipt() -> dict[str, Any]:
    names = git_output(("git", "diff", "--cached", "--name-only")).decode().splitlines()
    if names != list(STAGED_11):
        raise ContractError(f"staged path set differs from frozen eleven: {names}")
    patch = git_output(("git", "diff", "--cached", "--binary", "--", *STAGED_11))
    digest = sha256_bytes(patch)
    if digest != STAGED_11_PATCH_SHA256:
        raise ContractError("staged eleven cached patch hash changed")
    blobs: dict[str, str] = {}
    for path in STAGED_11:
        line = git_output(("git", "ls-files", "-s", "--", path)).decode().strip()
        if not line:
            raise ContractError(f"staged path has no index entry: {path}")
        blobs[path] = line.split()[1]
    return {"paths": names, "cached_patch_sha256": digest, "index_blobs": blobs}


def current_protection(expected: Mapping[str, Any]) -> dict[str, Any]:
    current = {path: path_digest(ROOT / path) for path in expected}
    if current != dict(expected):
        changed = [path for path in expected if current.get(path) != expected.get(path)]
        raise ContractError(f"protected Phase287 path changed: {changed}")
    return current


def validate_inputs() -> tuple[list[dict[str, str]], dict[str, Any]]:
    if sol_lock_hash(SOL_DECISION.read_text(encoding="utf-8")) != SOL_CONTRACT_SHA256:
        raise ContractError("Sol contract hash mismatch")
    for path, expected in INPUT_SHA256.items():
        if not path.is_file() or sha256_file(path) != expected:
            raise ContractError(f"input hash mismatch: {rel(path)}")
    if sha256_file(FINAL_CUBE) != FINAL_CUBE_SHA256:
        raise ContractError("final cube hash changed")
    if path_digest(PHASE279_DIR)["sha256"] != PHASE279_AGGREGATE_SHA256:
        raise ContractError("Phase279 aggregate hash changed")

    fields, sources = read_csv(SOURCE_LEDGER)
    missing_columns = [field for field in MANDATORY_SOURCE_FIELDS if field not in fields]
    if missing_columns:
        raise ContractError(f"source ledger mandatory columns missing: {missing_columns}")
    if len(sources) != 8 or len({row["source_id"] for row in sources}) != 8:
        raise ContractError("source ledger must contain eight unique sources")
    for row in sources:
        missing = [field for field in MANDATORY_SOURCE_FIELDS if not row.get(field, "").strip()]
        if missing:
            raise ContractError(f"source {row.get('source_id')} missing mandatory values: {missing}")
        raw = ROOT / row["local_raw_path"]
        if not raw.is_file() or sha256_file(raw) != row["sha256"]:
            raise ContractError(f"source raw missing or hash mismatch: {row['source_id']}")
        if row["source_id"] not in SOURCE_FAMILIES or row["source_id"] not in CONSTRUCT_ROLES:
            raise ContractError(f"unregistered source role: {row['source_id']}")

    primary_paths = {ROOT / row["local_raw_path"] for row in sources}
    auxiliary_paths = set(AUXILIARY_RAW_SHA256)
    observed_paths = {path for path in OFFICIAL_RAW_DIR.iterdir() if path.is_file()}
    if observed_paths != primary_paths | auxiliary_paths:
        raise ContractError("Phase288 official raw inventory pathset drift")
    for path, expected in AUXILIARY_RAW_SHA256.items():
        if not path.is_file() or sha256_file(path) != expected:
            raise ContractError(f"auxiliary raw hash mismatch: {rel(path)}")

    building = json.loads(BUILDING_MANIFEST.read_text(encoding="utf-8"))
    if building.get("event_interpretation") != BUILDING_LABEL:
        raise ContractError("BuildingHUB current snapshot label changed")
    if building.get("pk_semantics_status") != "LIMITED_PK_SEMANTICS":
        raise ContractError("BuildingHUB PK limitation changed")
    expected_protection = building.get("protection", {}).get("post", {}).get("protected_paths", {})
    if len(expected_protection) != 26:
        raise ContractError("Phase287 protected path universe is not 26")
    protection = current_protection(expected_protection)
    return sources, {"protected_paths": protection, "staged_11": staged_11_receipt()}


def proxy_rows(sources: Sequence[Mapping[str, str]]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for source in sources:
        source_id = source["source_id"]
        rows.append({
            "schema_version": SCHEMA_VERSION,
            "source_id": source_id,
            "title": source["title"],
            "institution": source["institution"],
            "url_or_doi": source["url_or_doi"],
            "source_type": source["source_type"],
            "reference_period": source["reference_period"],
            "release_date": source["release_date"],
            "revision_date": source["revision_date"],
            "retrieved_at": source["retrieved_at"],
            "historical_vintage_status": source["historical_vintage_status"],
            "geography": source["geography"],
            "industry_classification": source["industry_classification"],
            "spatial_attribution_rule": source["spatial_attribution_rule"],
            "claim_supported": source["claim_supported"],
            "limitation": source["limitation"],
            "local_raw_path": source["local_raw_path"],
            "raw_sha256": source["sha256"],
            "status": source["status"],
            "source_route": source["route"],
            "use_decision": source["use_decision"],
            "source_family_id": SOURCE_FAMILIES[source_id],
            "spatial_gate": "UNMAPPED_GATE_FAILED",
            "construct_role": CONSTRUCT_ROLES[source_id],
            "accuracy_status": ACCURACY_STATUS,
        })
    return rows


def sidecar_rows(sources: Sequence[Mapping[str, str]]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for source in sources:
        source_id = source["source_id"]
        rows.append({
            "schema_version": SCHEMA_VERSION,
            "selected_route": SELECTED_ROUTE,
            "source_id": source_id,
            "source_family_id": SOURCE_FAMILIES[source_id],
            "source_route": source["route"],
            "use_decision": source["use_decision"],
            "reference_period": source["reference_period"],
            "historical_vintage_status": source["historical_vintage_status"],
            "geography": source["geography"],
            "spatial_gate": "UNMAPPED_GATE_FAILED",
            "construct_role": CONSTRUCT_ROLES[source_id],
            "raw_sha256": source["sha256"],
            "local_raw_path": source["local_raw_path"],
            "limitation": source["limitation"],
            "accuracy_status": ACCURACY_STATUS,
            "baseline_link_status": BASELINE_LINK_STATUS,
        })
    return rows


def coverage_receipt() -> dict[str, Any]:
    _, rows = read_csv(BUILDING_COVERAGE)
    parts = [row for row in rows if row.get("record_type") == "partition"]
    raw_rows = sum(int(row.get("received_raw_rows") or 0) for row in parts)
    unique_pks = sum(int(row.get("unique_pk_count") or 0) for row in parts)
    return {"coverage_rows": len(rows), "legal_partitions": len(parts),
            "raw_rows": raw_rows, "observed_unique_pks": unique_pks}


def f37_receipt() -> dict[str, Any]:
    _, rows = read_csv(F37_MAPPING)
    failed = [row for row in rows if row.get("mapping_gate") == "FAIL"]
    return {"mapping_rows": len(rows), "mapping_fail_rows": len(failed),
            "candidate_share_rows": 0, "facility_address_shortcut_rows": 0}


def stable_semantic_contract() -> dict[str, Any]:
    return {
        "contract_version": SCHEMA_VERSION,
        "selected_route": SELECTED_ROUTE,
        "next_action": NEXT_ACTION,
        "bounded_end_state_candidate": END_STATE,
        "sol_contract_sha256": SOL_CONTRACT_SHA256,
        "scenario_status": SCENARIO_STATUS,
        "validation_status": VALIDATION_STATUS,
        "independent_actual_rows": 0,
        "accuracy_metric_rows": 0,
        "numeric_output_data_rows": 0,
        "production_epsilon": "NONE",
        "confidence_grade": "NOT_GRADED_METADATA_ONLY",
        "confidence_is_accuracy": False,
        "Phase279_modified": False,
        "final_cube_modified": False,
        "external_actual_contact_allowed": False,
    }


def build_manifest(
    sources: Sequence[Mapping[str, str]],
    pre: Mapping[str, Any],
    post: Mapping[str, Any],
    output_hashes: Mapping[str, str],
    row_counts: Mapping[str, int],
) -> dict[str, Any]:
    stable = stable_semantic_contract()
    return {
        "phase": 288,
        "schema_version": SCHEMA_VERSION,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "branch": subprocess.run(["git", "branch", "--show-current"], cwd=ROOT, text=True,
                                 capture_output=True, check=True).stdout.strip(),
        "git_head": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
                                   capture_output=True, check=True).stdout.strip(),
        "environment": {"python": sys.version.split()[0], "platform": platform.platform(),
                        "csv_encoding": CSV_ENCODING},
        **stable,
        "semantic_contract_sha256": sha256_bytes(
            json.dumps(stable, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
        ),
        "input_hashes": {rel(path): digest for path, digest in INPUT_SHA256.items()},
        "protected_hashes": {
            rel(FINAL_CUBE): FINAL_CUBE_SHA256,
            rel(PHASE279_DIR): PHASE279_AGGREGATE_SHA256,
            "phase279_digest_algorithm": "SORTED_RELATIVE_PATH_NUL_FILE_SHA256_NEWLINE_JOIN_THEN_SHA256",
        },
        "source_raw_hashes": {row["source_id"]: {"path": row["local_raw_path"],
                                                   "sha256": row["sha256"]} for row in sources},
        "raw_inventory": {
            "root": rel(OFFICIAL_RAW_DIR),
            "primary_count": len(sources),
            "auxiliary_count": len(AUXILIARY_RAW_SHA256),
            "total_count": len(sources) + len(AUXILIARY_RAW_SHA256),
            "auxiliary": {rel(path): digest for path, digest in AUXILIARY_RAW_SHA256.items()},
            "all_files": {
                rel(path): sha256_file(path)
                for path in sorted(p for p in OFFICIAL_RAW_DIR.iterdir() if p.is_file())
            },
        },
        "output_hashes": dict(output_hashes),
        "row_counts": dict(row_counts),
        "empty_reasons": {rel(path): EMPTY_REASON for path in EMPTY_OUTPUT_COLUMNS},
        "proxy_registry_columns": list(PROXY_REGISTRY_COLUMNS),
        "metadata_sidecar_columns": list(SIDECAR_COLUMNS),
        "empty_numeric_output_columns": {rel(path): list(columns)
                                         for path, columns in EMPTY_OUTPUT_COLUMNS.items()},
        "forbidden_columns": sorted(FORBIDDEN_COLUMNS),
        "mapping_rule": "IDENTITY_REFERENCE_ONLY_NO_VALUE_READ_NO_NEW_ATTRIBUTION",
        "metadata_grain": "SELECTED_ROUTE_X_SOURCE_ID",
        "source_family_contract": SOURCE_FAMILIES,
        "n_numeric_proxy_families": 0,
        "n_independent_numeric_proxies": 0,
        "active_numeric_scenarios": 0,
        "production_local_sensitivity_configurations": 0,
        "production_global_sensitivity_configurations": 0,
        "production_source_removal_runs": 0,
        "baseline_to_scenario_gap_rows": 0,
        "metadata_validation_runs": 1,
        "V9_fixture_runs": 1,
        "all_scenario_shares_sum_to_one": True,
        "nonfinite_predictions": 0,
        "negative_shares": 0,
        "spatial_attribution_coverage_status": "NOT_ESTIMABLE_ROUTE_C_NO_NUMERIC_MAPPING",
        "current_snapshot_labels": {
            "BuildingHUB": BUILDING_LABEL,
            "BuildingHUB_limitations": ["LIMITED_PK_SEMANTICS", "LIMITED_EFFECTIVE_DATE"],
            "KECO": "annual_reference_files_with_release_lag",
            "sewer_GIS": "current_snapshot_only",
        },
        "archive_state": {
            "status": "archived_not_actionable_due_to_permanent_unavailability",
            "replacement": rel(CLAIM_CONTRACT),
            "external_contact_allowed": False,
        },
        "coverage_receipt": coverage_receipt(),
        "f37_mapping_receipt": f37_receipt(),
        "protection": {"pre": pre, "post": post, "unchanged": pre == post},
        "commands": [
            ".venv/bin/python -m pytest -q tests/test_phase288_pohang_no_actual_proxy_evidence.py",
            ".venv/bin/python scripts/run_phase288_pohang_no_actual_proxy_evidence.py",
            ".venv/bin/python scripts/verify_phase288_pohang_no_actual_proxy_evidence.py",
        ],
    }


def main() -> None:
    sources, pre = validate_inputs()
    validate_claim_contract(independent_actual_rows=0, accuracy_metric_rows=0,
                            output_columns=(*PROXY_REGISTRY_COLUMNS, *SIDECAR_COLUMNS,
                                            *(column for columns in EMPTY_OUTPUT_COLUMNS.values()
                                              for column in columns)))
    validate_scenario_budget(SCENARIO_STATUS)
    if SCENARIO_STATUS["S4"] != "NA_GATE_FAILED_AND_ROUTE_NOT_SELECTED":
        raise ContractError("S4 contract drift")

    with tempfile.TemporaryDirectory(prefix=".phase288_route_c_", dir=PROCESSED) as temp_name:
        temp = Path(temp_name)
        staged_paths: dict[Path, Path] = {}

        def temp_path(final: Path) -> Path:
            value = temp / final.name
            staged_paths[final] = value
            return value

        proxy = proxy_rows(sources)
        sidecar = sidecar_rows(sources)
        write_csv(temp_path(PROXY_REGISTRY), PROXY_REGISTRY_COLUMNS, proxy)
        write_csv(temp_path(SIDECAR), SIDECAR_COLUMNS, sidecar)
        for final, columns in EMPTY_OUTPUT_COLUMNS.items():
            write_csv(temp_path(final), columns, [])

        row_counts: dict[str, int] = {}
        output_hashes: dict[str, str] = {}
        for final, staged in staged_paths.items():
            fields, rows = read_csv(staged)
            expected = (PROXY_REGISTRY_COLUMNS if final == PROXY_REGISTRY else
                        SIDECAR_COLUMNS if final == SIDECAR else EMPTY_OUTPUT_COLUMNS[final])
            if fields != list(expected):
                raise ContractError(f"staged output schema drift: {rel(final)}")
            expected_rows = 8 if final in {PROXY_REGISTRY, SIDECAR} else 0
            if len(rows) != expected_rows:
                raise ContractError(f"staged output row drift: {rel(final)}")
            row_counts[rel(final)] = len(rows)
            output_hashes[rel(final)] = sha256_file(staged)

        post = {"protected_paths": current_protection(pre["protected_paths"]),
                "staged_11": staged_11_receipt()}
        if pre != post:
            raise ContractError("protection receipt changed during generation")
        manifest = build_manifest(sources, pre, post, output_hashes, row_counts)
        if not manifest["protection"]["unchanged"]:
            raise ContractError("protection changed")
        manifest_stage = temp / EXECUTION_MANIFEST.name
        manifest_stage.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                                  encoding="utf-8")

        for final, staged in staged_paths.items():
            os.replace(staged, final)
        os.replace(manifest_stage, EXECUTION_MANIFEST)

    print("Phase288 Route-C metadata runner: PASS")
    print(json.dumps({"selected_route": SELECTED_ROUTE, "proxy_registry_rows": 8,
                      "sidecar_rows": 8, "numeric_output_rows": 0,
                      "independent_actual_rows": 0, "accuracy_metric_rows": 0,
                      "bounded_end_state_candidate": END_STATE}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except ContractError as exc:
        raise SystemExit(f"Phase288 Route-C runner FAIL: {exc}") from exc
