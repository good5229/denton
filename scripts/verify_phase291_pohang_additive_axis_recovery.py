#!/usr/bin/env python3
"""Independent verifier for the Phase291 fail-closed materialization."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any, Sequence


ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data" / "processed"
R = ROOT / "reports"
MANIFEST = P / "phase291_execution_manifest.json"
ROUTE_LOCK = P / "phase291_route_lock_manifest.json"
PHASE287 = P / "phase287_buildinghub" / "execution_manifest.json"
FINAL_CUBE = P / "partial_stats_phase45_pohang_final_multiresolution_cube.parquet"
PHASE279 = P / "phase279_pohang_gu_sales_full_nested_cv"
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

EXPECTED = {
    "data/processed/phase291_predictions.csv": (
        "phase", "route_id", "fold_id", "candidate_id", "prediction_kind", "parent_region_code",
        "child_region_code", "activity_code", "reference_year", "actual_value", "predicted_value",
        "predicted_share", "execution_status",
    ),
    "data/processed/phase291_metrics.csv": (
        "phase", "route_id", "candidate_id", "metric_scope", "metric_name", "metric_unit",
        "baseline_value", "candidate_value", "improvement", "eligible_cell_count", "eligible_block_count",
        "execution_status",
    ),
    "data/processed/phase291_size_bin_metrics.csv": (
        "phase", "route_id", "candidate_id", "fold_id", "size_bin", "threshold_source", "metric_name",
        "metric_value", "eligible_cell_count", "eligible_block_count", "execution_status",
    ),
    "data/processed/phase291_bootstrap_results.csv": (
        "phase", "route_id", "candidate_id", "bootstrap_role", "resampling_unit", "seed", "repetitions",
        "gain_probability", "confidence_lower", "confidence_upper", "execution_status",
    ),
    "data/processed/phase291_negative_controls.csv": (
        "phase", "route_id", "control_id", "control_family", "expected_direction", "metric_name",
        "control_value", "mechanical_veto", "execution_status", "reason",
    ),
}

REPORT_STATUS = {
    "reports/pohang_phase291_baseline_parity.md": "BLOCKED_FEATURE_CUTOFF",
    "reports/pohang_phase291_spatial_axis_benchmark.md": "BLOCKED_FEATURE_CUTOFF",
    "reports/pohang_phase291_industry_axis_benchmark.md": "NOT_SELECTED_BY_SOL",
    "reports/pohang_phase291_negative_controls.md": "NOT_EXECUTED_NUMERIC_BLOCKED",
}


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def check(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_sha(value: Any) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def path_digest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"status": "MISSING", "sha256": "", "files": 0}
    if path.is_file():
        return {"status": "PRESENT", "sha256": sha_file(path), "files": 1}
    entries = [
        f"{child.relative_to(path).as_posix()}\0{sha_file(child)}"
        for child in sorted(item for item in path.rglob("*") if item.is_file())
    ]
    return {
        "status": "PRESENT",
        "sha256": hashlib.sha256("\n".join(entries).encode("utf-8")).hexdigest(),
        "files": len(entries),
    }


def csv_content(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def git_bytes(args: Sequence[str]) -> bytes:
    return subprocess.run(list(args), cwd=ROOT, check=True, capture_output=True).stdout


def verify_route_authority() -> dict[str, Any]:
    authority = json.loads(ROUTE_LOCK.read_text(encoding="utf-8"))
    check(authority["verdict"] == "BLOCK_ALL_NUMERIC_ROUTES", "route verdict")
    check(authority["selected_numeric_route"] is None, "selected numeric route")
    check(authority["industry_fallback_authorized"] is False, "industry authorization")
    for key in ("numeric_target_open_authorized", "model_fit_authorized", "prediction_authorized", "performance_metric_authorized"):
        check(authority[key] is False, f"authorization {key}")
    check(canonical_sha(authority["semantic_lock"]) == authority["semantic_sha256"], "semantic hash")
    check(authority["semantic_lock"]["features"]["s0a"]["status"] == "BLOCKED_FEATURE_CUTOFF", "feature blocker")
    for path_text, expected in authority["upstream_files"].items():
        path = ROOT / path_text
        check(path.exists() and sha_file(path) == expected, f"upstream {path_text}")
    for path_text, receipt in authority["outputs"].items():
        path = ROOT / path_text
        check(path.exists() and sha_file(path) == receipt["sha256"], f"route output {path_text}")
        if "row_count" in receipt:
            check(len(csv_content(path)[1]) == receipt["row_count"], f"route rows {path_text}")
    return authority


def verify_protection() -> dict[str, Any]:
    phase287 = json.loads(PHASE287.read_text(encoding="utf-8"))
    expected = phase287["protection"]["post"]["protected_paths"]
    check(len(expected) == 26 and canonical_sha(expected) == PROTECTED_MAP_SHA, "protected map authority")
    current = {name: path_digest(ROOT / name) for name in expected}
    check(current == expected, "protected paths")
    check(sha_file(FINAL_CUBE) == FINAL_CUBE_SHA, "P0 final cube")
    check(path_digest(PHASE279)["sha256"] == PHASE279_SHA, "P1 phase279")
    return current


def verify_index() -> dict[str, Any]:
    names = git_bytes(("git", "diff", "--cached", "--name-only")).decode().splitlines()
    check(set(STAGED_11).issubset(names), "staged11 missing")
    patch = git_bytes(("git", "diff", "--cached", "--binary", "--", *STAGED_11))
    check(hashlib.sha256(patch).hexdigest() == STAGED_PATCH_SHA, "staged11 patch")
    extras = [path for path in names if path not in STAGED_11]
    allowed = (
        "data/processed/phase291_", "data/raw/phase291_", "reports/phase291_", "reports/pohang_phase291_",
        "reports/red_team_review_291.md", "reports/reproducibility_git_audit_291.md", "scripts/run_phase291_",
        "scripts/verify_phase291_", "tests/test_phase291_",
    )
    check(all(any(path.startswith(prefix) for prefix in allowed) for path in extras), "unrelated staged extra")
    return {"all_staged_paths": names, "extra_staged_paths": extras, "cached_patch_sha256": STAGED_PATCH_SHA}


def main() -> int:
    authority = verify_route_authority()
    protected = verify_protection()
    index = verify_index()
    check(MANIFEST.exists(), "execution manifest missing")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    check(manifest["terminal_status"] == "BLOCK_ALL_NUMERIC_ROUTES", "manifest terminal status")
    check(manifest["spatial_status"] == "BLOCKED_FEATURE_CUTOFF", "spatial status")
    check(manifest["industry_status"] == "NOT_SELECTED_BY_SOL", "industry status")
    check(manifest["negative_controls_status"] == "NOT_EXECUTED_NUMERIC_BLOCKED", "control status")
    check(manifest["raw_actual_access"] == "HASH_ONLY_NO_PARSE", "raw access scope")
    check(manifest["numeric_target_opened_by_final_runner"] is False, "numeric target access")
    zero_fields = (
        "model_fit_count", "prediction_row_count", "metric_row_count", "size_metric_row_count",
        "bootstrap_row_count", "negative_control_row_count",
    )
    check(all(manifest[field] == 0 for field in zero_fields), "numeric row count")
    for flag in ("baseline_parity_executed", "challenger_executed", "performance_claim_allowed", "final_cube_modified", "phase279_modified", "shadow_cube_created"):
        check(manifest[flag] is False, f"forbidden flag {flag}")
    check(manifest["route_lock"]["semantic_sha256"] == authority["semantic_sha256"], "manifest semantic authority")
    check(manifest["route_lock"]["sha256"] == sha_file(ROUTE_LOCK), "manifest route hash")

    for relative, columns in EXPECTED.items():
        path = ROOT / relative
        header, rows = csv_content(path)
        check(tuple(header) == columns, f"header {relative}")
        check(rows == [], f"nonzero rows {relative}")
        receipt = manifest["outputs"].get(relative)
        check(receipt and receipt["row_count"] == 0 and receipt["sha256"] == sha_file(path), f"output receipt {relative}")
    for relative, status in REPORT_STATUS.items():
        path = ROOT / relative
        text = path.read_text(encoding="utf-8")
        check(f"status: `{status}`" in text, f"report status {relative}")
        check("performance metric rows: `0`" in text, f"report numeric rows {relative}")
        check("5% 달성" in text and "주장하지 않는다" in text, f"report forbidden claim {relative}")
        check(manifest["reports"][relative]["sha256"] == sha_file(path), f"report hash {relative}")

    for relative, expected_hash in manifest["code_hashes"].items():
        check(sha_file(ROOT / relative) == expected_hash, f"code hash {relative}")
    for raw in manifest["schema"]["raw_receipts"]:
        check(sha_file(ROOT / raw["raw_path"]) == raw["raw_sha256"], f"raw hash {raw['raw_path']}")
    check(manifest["protection"]["before"]["protected_paths"] == protected, "manifest protected before")
    check(manifest["protection"]["after"]["protected_paths"] == protected, "manifest protected after")
    check(manifest["staged_11"]["after"]["cached_patch_sha256"] == index["cached_patch_sha256"], "manifest staged patch")

    runner_source = (ROOT / "scripts" / "run_phase291_pohang_additive_axis_recovery.py").read_text(encoding="utf-8")
    check("import run_phase291_schema_acquisition" not in runner_source, "runner imports acquisition")
    check("parse_data(" not in runner_source, "runner parses actual")
    print("PASS: Phase291 fail-closed verifier (all numeric rows 0; protected P0/P1 unchanged)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
