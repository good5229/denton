#!/usr/bin/env python3
"""Materialize the fail-closed Phase291 terminal artifacts.

The Sol authority blocks every numeric route.  This runner therefore validates
only metadata/registry/hash receipts.  It never parses the Phase291 raw actual
response and never imports the schema acquisition collector.
"""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence


ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"
ROUTE_LOCK = PROCESSED / "phase291_route_lock_manifest.json"
SCHEMA_MANIFEST = PROCESSED / "phase291_schema_acquisition_manifest.json"
SOL_REPORT = REPORTS / "pohang_phase291_sol_route_lock.md"
FOLD_REGISTRY = PROCESSED / "phase291_fold_registry.csv"
CANDIDATE_REGISTRY = PROCESSED / "phase291_candidate_registry.csv"
PHASE287_MANIFEST = PROCESSED / "phase287_buildinghub" / "execution_manifest.json"
FINAL_CUBE = PROCESSED / "partial_stats_phase45_pohang_final_multiresolution_cube.parquet"
PHASE279 = PROCESSED / "phase279_pohang_gu_sales_full_nested_cv"

FINAL_CUBE_SHA = "372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63"
PHASE279_SHA = "b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3"
PROTECTED_MAP_SHA = "f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7"
STAGED_PATCH_SHA = "be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4"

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

PHASE291_PREFIXES = (
    "data/processed/phase291_",
    "data/raw/phase291_",
    "reports/phase291_",
    "reports/pohang_phase291_",
    "reports/red_team_review_291.md",
    "reports/reproducibility_git_audit_291.md",
    "scripts/run_phase291_",
    "scripts/verify_phase291_",
    "tests/test_phase291_",
)

PREDICTION_COLUMNS = (
    "phase", "route_id", "fold_id", "candidate_id", "prediction_kind",
    "parent_region_code", "child_region_code", "activity_code", "reference_year",
    "actual_value", "predicted_value", "predicted_share", "execution_status",
)
METRIC_COLUMNS = (
    "phase", "route_id", "candidate_id", "metric_scope", "metric_name", "metric_unit",
    "baseline_value", "candidate_value", "improvement", "eligible_cell_count",
    "eligible_block_count", "execution_status",
)
SIZE_COLUMNS = (
    "phase", "route_id", "candidate_id", "fold_id", "size_bin", "threshold_source",
    "metric_name", "metric_value", "eligible_cell_count", "eligible_block_count", "execution_status",
)
BOOTSTRAP_COLUMNS = (
    "phase", "route_id", "candidate_id", "bootstrap_role", "resampling_unit", "seed",
    "repetitions", "gain_probability", "confidence_lower", "confidence_upper", "execution_status",
)
CONTROL_COLUMNS = (
    "phase", "route_id", "control_id", "control_family", "expected_direction", "metric_name",
    "control_value", "mechanical_veto", "execution_status", "reason",
)

OUTPUT_SPECS = {
    PROCESSED / "phase291_predictions.csv": PREDICTION_COLUMNS,
    PROCESSED / "phase291_metrics.csv": METRIC_COLUMNS,
    PROCESSED / "phase291_size_bin_metrics.csv": SIZE_COLUMNS,
    PROCESSED / "phase291_bootstrap_results.csv": BOOTSTRAP_COLUMNS,
    PROCESSED / "phase291_negative_controls.csv": CONTROL_COLUMNS,
}

REPORT_SPECS = {
    REPORTS / "pohang_phase291_baseline_parity.md": (
        "BLOCKED_FEATURE_CUTOFF",
        "Enabled baseline이 0이고 numeric common outer가 0이므로 baseline parity를 실행하지 않았다.",
    ),
    REPORTS / "pohang_phase291_spatial_axis_benchmark.md": (
        "BLOCKED_FEATURE_CUTOFF",
        "S_GB37 schema는 복구됐지만 cutoff-safe S0A와 feasible S0B가 없어 공간 수치 benchmark를 실행하지 않았다.",
    ),
    REPORTS / "pohang_phase291_industry_axis_benchmark.md": (
        "NOT_SELECTED_BY_SOL",
        "Industry source acquisition과 별도 Sol 승인이 없으므로 fallback을 선택하거나 실행하지 않았다.",
    ),
    REPORTS / "pohang_phase291_negative_controls.md": (
        "NOT_EXECUTED_NUMERIC_BLOCKED",
        "모델·예측·metric이 모두 금지되어 numeric negative control도 실행하지 않았다.",
    ),
}


class ContractError(RuntimeError):
    pass


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_sha(value: Any) -> str:
    return sha256_bytes(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def path_digest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"status": "MISSING", "sha256": "", "files": 0}
    if path.is_file():
        return {"status": "PRESENT", "sha256": sha256_file(path), "files": 1}
    entries = [
        f"{child.relative_to(path).as_posix()}\0{sha256_file(child)}"
        for child in sorted(item for item in path.rglob("*") if item.is_file())
    ]
    return {"status": "PRESENT", "sha256": sha256_bytes("\n".join(entries).encode("utf-8")), "files": len(entries)}


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def write_header_only(path: Path, columns: Sequence[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        csv.writer(stream, lineterminator="\n").writerow(columns)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ContractError(message)


def validate_authority() -> dict[str, Any]:
    authority = json.loads(ROUTE_LOCK.read_text(encoding="utf-8"))
    require(authority.get("verdict") == "BLOCK_ALL_NUMERIC_ROUTES", "Sol verdict drift")
    for flag in ("numeric_target_open_authorized", "model_fit_authorized", "prediction_authorized", "performance_metric_authorized"):
        require(authority.get(flag) is False, f"authorization unexpectedly opened: {flag}")
    require(authority.get("selected_numeric_route") is None, "numeric route unexpectedly selected")
    require(authority.get("industry_fallback_authorized") is False, "industry fallback unexpectedly authorized")
    require(canonical_sha(authority["semantic_lock"]) == authority["semantic_sha256"], "route-lock semantic hash drift")
    require(authority["semantic_lock"]["features"]["s0a"]["status"] == "BLOCKED_FEATURE_CUTOFF", "S0A blocker drift")
    require(authority["semantic_lock"]["stop"]["numeric_routes_blocked"] is True, "numeric stop drift")

    for path_text, expected in authority.get("upstream_files", {}).items():
        path = ROOT / path_text
        require(path.exists() and sha256_file(path) == expected, f"upstream authority hash drift: {path_text}")
    for path_text, receipt in authority.get("outputs", {}).items():
        path = ROOT / path_text
        require(path.exists() and sha256_file(path) == receipt["sha256"], f"route-lock output hash drift: {path_text}")
        if "row_count" in receipt:
            require(len(read_csv(path)[1]) == receipt["row_count"], f"route-lock row count drift: {path_text}")

    folds = read_csv(FOLD_REGISTRY)[1]
    candidates = read_csv(CANDIDATE_REGISTRY)[1]
    require(len(folds) == 4 and all(row["numeric_common_outer_eligible"] == "False" for row in folds), "fold lock opened")
    require(len(candidates) == 3 and all(row["enabled"] == "False" for row in candidates), "candidate lock opened")
    return authority


def validate_schema_receipts(authority: Mapping[str, Any]) -> dict[str, Any]:
    schema = json.loads(SCHEMA_MANIFEST.read_text(encoding="utf-8"))
    require(schema.get("numeric_model_opened") is False, "schema model flag opened")
    require(schema.get("prediction_created") is False, "schema prediction flag opened")
    require(schema.get("performance_metric_computed") is False, "schema metric flag opened")
    require(schema.get("selected_schema_route_pending_sol_lock") == "S_GB37", "schema route drift")
    for path_text, receipt in schema.get("outputs", {}).items():
        path = ROOT / path_text
        require(path.exists() and sha256_file(path) == receipt["sha256"], f"schema output drift: {path_text}")
    raw_receipts: list[dict[str, Any]] = []
    for relative in (
        "data/raw/phase291_schema_acquisition/S_GB37/data_receipt.json",
        "data/raw/phase291_schema_acquisition/S_GB37/metadata_receipt.json",
    ):
        receipt = json.loads((ROOT / relative).read_text(encoding="utf-8"))
        require(receipt.get("api_key_persisted") is False, "API key persistence flag opened")
        if "apiKey" in receipt.get("params", {}):
            require(receipt["params"]["apiKey"] == "<REDACTED>", "API key not redacted")
        raw_path = ROOT / receipt["raw_path"]
        # Hash only.  Do not parse the provider actual response.
        require(raw_path.exists() and sha256_file(raw_path) == receipt["raw_sha256"], "raw receipt hash drift")
        raw_receipts.append({"receipt_path": relative, "raw_path": receipt["raw_path"], "raw_sha256": receipt["raw_sha256"]})
    return {
        "schema_manifest_path": rel(SCHEMA_MANIFEST),
        "schema_manifest_sha256": sha256_file(SCHEMA_MANIFEST),
        "raw_receipts": raw_receipts,
        "raw_actual_access": "HASH_ONLY_NO_PARSE",
    }


def git_output(args: Sequence[str]) -> bytes:
    return subprocess.run(list(args), cwd=ROOT, check=True, capture_output=True).stdout


def is_phase291_owned(path: str) -> bool:
    normalized = path.replace("\\", "/").lstrip("./")
    return any(normalized.startswith(prefix) for prefix in PHASE291_PREFIXES)


def staged_receipt() -> dict[str, Any]:
    names = git_output(("git", "diff", "--cached", "--name-only")).decode().splitlines()
    require(set(STAGED_11).issubset(names), "frozen staged11 path missing")
    patch = git_output(("git", "diff", "--cached", "--binary", "--", *STAGED_11))
    require(sha256_bytes(patch) == STAGED_PATCH_SHA, "frozen staged11 restricted patch drift")
    extras = [path for path in names if path not in STAGED_11]
    require(all(is_phase291_owned(path) for path in extras), "unrelated staged extra")
    blobs: dict[str, str] = {}
    for path in names:
        line = git_output(("git", "ls-files", "-s", "--", path)).decode().strip()
        require(bool(line), f"staged path lacks index blob: {path}")
        blobs[path] = line.split()[1]
    return {
        "frozen_paths": list(STAGED_11),
        "all_staged_paths": names,
        "extra_staged_paths": extras,
        "cached_patch_sha256": STAGED_PATCH_SHA,
        "index_blobs": blobs,
    }


def protected_receipt() -> dict[str, Any]:
    authority = json.loads(PHASE287_MANIFEST.read_text(encoding="utf-8"))
    expected = authority["protection"]["post"]["protected_paths"]
    require(len(expected) == 26 and canonical_sha(expected) == PROTECTED_MAP_SHA, "protected26 authority drift")
    current = {name: path_digest(ROOT / name) for name in expected}
    require(current == expected, "protected26 content drift")
    p0 = sha256_file(FINAL_CUBE)
    p1 = path_digest(PHASE279)
    require(p0 == FINAL_CUBE_SHA and p1["sha256"] == PHASE279_SHA, "P0/P1 drift")
    return {
        "protected_path_count": 26,
        "protected_map_sha256": PROTECTED_MAP_SHA,
        "protected_paths": current,
        "P0_final_cube": {"path": rel(FINAL_CUBE), "sha256": p0},
        "P1_phase279": {"path": rel(PHASE279), "sha256": p1["sha256"], "files": p1["files"]},
    }


def write_reports() -> None:
    for path, (status, reason) in REPORT_SPECS.items():
        title = path.stem.replace("_", " ")
        path.write_text(
            f"# {title}\n\n"
            f"- phase: `291`\n"
            f"- status: `{status}`\n"
            f"- Sol verdict: `BLOCK_ALL_NUMERIC_ROUTES`\n"
            f"- model fit rows: `0`\n"
            f"- prediction rows: `0`\n"
            f"- performance metric rows: `0`\n"
            f"- final cube modified: `false`\n\n"
            f"## 판정 근거\n\n{reason}\n\n"
            "## 금지된 해석\n\n"
            "성능 개선, 5% 달성, clean confirmation, pseudo-real-time, production readiness, "
            "fine EMD accuracy 또는 final cube replacement를 주장하지 않는다.\n",
            encoding="utf-8",
        )


def main() -> int:
    authority = validate_authority()
    schema_receipt = validate_schema_receipts(authority)
    protection_before = protected_receipt()
    staged_before = staged_receipt()
    for path, columns in OUTPUT_SPECS.items():
        write_header_only(path, columns)
    write_reports()
    protection_after = protected_receipt()
    staged_after = staged_receipt()
    require(protection_before == protection_after, "protection changed during runner")
    require(staged_before == staged_after, "index changed during runner")

    output_receipts: dict[str, Any] = {}
    for path, columns in OUTPUT_SPECS.items():
        header, rows = read_csv(path)
        require(tuple(header) == tuple(columns) and len(rows) == 0, f"header-only contract failed: {rel(path)}")
        output_receipts[rel(path)] = {"sha256": sha256_file(path), "columns": list(columns), "row_count": 0}
    report_receipts = {rel(path): {"sha256": sha256_file(path), "status": status} for path, (status, _) in REPORT_SPECS.items()}
    code_paths = (
        ROOT / "scripts" / "run_phase291_schema_acquisition.py",
        ROOT / "tests" / "test_phase291_schema_acquisition.py",
        ROOT / "scripts" / "run_phase291_pohang_additive_axis_recovery.py",
        ROOT / "scripts" / "verify_phase291_pohang_additive_axis_recovery.py",
        ROOT / "tests" / "test_phase291_pohang_additive_axis_recovery.py",
    )
    require(all(path.exists() for path in code_paths), "Phase291 code receipt path missing")
    manifest = {
        "phase": 291,
        "stage": "FINAL_FAIL_CLOSED_MATERIALIZATION",
        "created_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "terminal_status": "BLOCK_ALL_NUMERIC_ROUTES",
        "spatial_status": "BLOCKED_FEATURE_CUTOFF",
        "industry_status": "NOT_SELECTED_BY_SOL",
        "negative_controls_status": "NOT_EXECUTED_NUMERIC_BLOCKED",
        "numeric_target_opened_by_final_runner": False,
        "raw_actual_access": "HASH_ONLY_NO_PARSE",
        "model_fit_count": 0,
        "prediction_row_count": 0,
        "metric_row_count": 0,
        "size_metric_row_count": 0,
        "bootstrap_row_count": 0,
        "negative_control_row_count": 0,
        "baseline_parity_executed": False,
        "challenger_executed": False,
        "performance_claim_allowed": False,
        "final_cube_modified": False,
        "phase279_modified": False,
        "shadow_cube_created": False,
        "route_lock": {
            "path": rel(ROUTE_LOCK),
            "sha256": sha256_file(ROUTE_LOCK),
            "semantic_sha256": authority["semantic_sha256"],
            "sol_report_path": rel(SOL_REPORT),
            "sol_report_sha256": sha256_file(SOL_REPORT),
            "fold_registry_sha256": sha256_file(FOLD_REGISTRY),
            "candidate_registry_sha256": sha256_file(CANDIDATE_REGISTRY),
        },
        "schema": schema_receipt,
        "code_hashes": {rel(path): sha256_file(path) for path in code_paths},
        "outputs": output_receipts,
        "reports": report_receipts,
        "protection": {"before": protection_before, "after": protection_after},
        "staged_11": {"before": staged_before, "after": staged_after},
        "forbidden_claims": [
            "PERFORMANCE_IMPROVEMENT", "FIVE_PERCENT_ACHIEVED", "CLEAN_CONFIRMATION",
            "PSEUDO_REAL_TIME", "PRODUCTION_READINESS", "FINE_EMD_ACCURACY", "FINAL_CUBE_REPLACEMENT",
        ],
    }
    manifest_path = PROCESSED / "phase291_execution_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "terminal_status": manifest["terminal_status"],
        "spatial_status": manifest["spatial_status"],
        "numeric_rows": 0,
        "final_cube_modified": False,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
