#!/usr/bin/env python3
"""Independent verifier for the Phase289 blocked header-only package."""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "scripts" / "run_phase289_multiresolution_analog_validation.py"
SPEC = importlib.util.spec_from_file_location("phase289_blocked_contract", RUNNER)
if not SPEC or not SPEC.loader:
    raise SystemExit("cannot load Phase289 runner contract")
r = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = r
SPEC.loader.exec_module(r)

EXPECTED_CODE_PATHS = (
    ROOT / "scripts" / "run_phase289_multiresolution_analog_validation.py",
    ROOT / "scripts" / "verify_phase289_multiresolution_analog_validation.py",
    ROOT / "scripts" / "build_phase289_upper_actual_registry.py",
    ROOT / "scripts" / "run_phase289_spatial_analog_validation.py",
    ROOT / "scripts" / "run_phase289_industry_analog_validation.py",
    ROOT / "scripts" / "run_phase289_temporal_analog_validation.py",
    ROOT / "scripts" / "run_phase289_joint_coarse_cube_validation.py",
    ROOT / "tests" / "test_phase289_multiresolution_analog_validation.py",
)


def fail(message: str) -> None:
    raise SystemExit(f"Phase289 blocked verification FAIL: {message}")


def verify_manifest(manifest: Mapping[str, Any]) -> None:
    stable = r.stable_semantic_contract()
    if manifest.get("semantic_contract") != stable:
        fail("semantic contract drift")
    if manifest.get("semantic_contract_sha256") != r.canonical_sha256(stable):
        fail("semantic contract hash mismatch")
    expected = {
        "phase": 289,
        "schema_version": r.SCHEMA_VERSION,
        "bounded_state": r.BOUNDED_STATE,
        "sol_decision": r.SOL_DECISION,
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
        "duplicate_rows": 0,
        "nonfinite_rows": 0,
        "numeric_metric_rows": 0,
        "forbidden_result_columns": 0,
        "no_value_access": True,
    }
    for key, value in expected.items():
        if manifest.get(key) != value:
            fail(f"manifest invariant mismatch {key}={manifest.get(key)!r}")
    if set(manifest.get("preregistration_absence", {}).values()) != {True}:
        fail("preregistration absence assertion failed")
    if set(manifest.get("forbidden_runtime_artifact_absence", {}).values()) != {True}:
        fail("forbidden runtime artifact absence assertion failed")
    integration = manifest.get("integration", {})
    if integration.get("wrapper_mode") != "READ_ONLY_BLOCKED_STATE_AUDIT_NO_MODEL_CALL":
        fail("thin-wrapper integration contract drift")
    owned_contract = manifest.get("phase289_owned_path_contract", {})
    if owned_contract != {
        "exact_paths": sorted(r.PHASE289_OWNED_EXACT_PATHS),
        "prefixes": list(r.PHASE289_OWNED_PREFIXES),
        "mixed_index_policy": "FROZEN_11_SUBSET_PLUS_PHASE289_OWNED_EXTRAS_ONLY",
    }:
        fail("Phase289-owned path contract drift")


def verify_inputs_and_metadata(manifest: Mapping[str, Any]) -> None:
    for path, expected in r.INPUT_SHA256.items():
        if not path.is_file() or r.sha256_file(path) != expected:
            fail(f"input hash mismatch {r.rel(path)}")
        if manifest.get("input_hashes", {}).get(r.rel(path)) != expected:
            fail(f"manifest input receipt mismatch {r.rel(path)}")
    expected_code_hashes = {r.rel(path): r.sha256_file(path) for path in EXPECTED_CODE_PATHS}
    if len(expected_code_hashes) != 8 or manifest.get("code_hashes") != expected_code_hashes:
        fail("Phase289 code/test hash receipt mismatch")
    try:
        expected_metadata = r.audit_registry_ledger_schema()
        expected_access = r.audit_raw_receipt_and_access_log()
    except r.ContractError as exc:
        fail(str(exc))
    if manifest.get("metadata_receipts") != expected_metadata:
        fail("registry/ledger/schema metadata receipt drift")
    if manifest.get("raw_hash_receipt") != expected_access["raw_inventory"]:
        fail("raw 3/3 hash receipt drift")
    if manifest.get("access_log_receipt") != expected_access["access_log"]:
        fail("26-row access log receipt drift")
    access = manifest["access_log_receipt"]
    if access.get("rows") != 26 or access.get("sequence_start") != 1 or access.get("sequence_end") != 26:
        fail("access log sequence contract failed")
    for field in ("target_value_read_success", "value_parser_ran", "schema_parser_ran",
                  "archive_decompressed"):
        if access.get(field) != 0:
            fail(f"access log nonzero forbidden action {field}")


def verify_csv_outputs(manifest: Mapping[str, Any]) -> None:
    expected_schema_receipts: dict[str, Any] = {}
    for path, columns in r.CSV_SCHEMAS.items():
        if not path.is_file():
            fail(f"missing header-only CSV {r.rel(path)}")
        try:
            r.assert_header_only(path, columns)
        except r.ContractError as exc:
            fail(str(exc))
        fields, rows = r.read_csv(path)
        if rows:
            fail(f"data rows found in {r.rel(path)}")
        if r.forbidden_column_tokens(fields):
            fail(f"forbidden result column found in {r.rel(path)}")
        expected_schema_receipts[r.rel(path)] = {
            "columns": list(columns), "rows": 0, "header_only": True,
        }
    output_schemas = manifest.get("output_schemas", {})
    for path, receipt in expected_schema_receipts.items():
        if output_schemas.get(path) != receipt:
            fail(f"manifest schema receipt mismatch {path}")
        if manifest.get("row_counts", {}).get(path) != 0:
            fail(f"manifest row count is not zero {path}")


def verify_reports_and_output_hashes(manifest: Mapping[str, Any]) -> None:
    report_requirements = {
        r.SPATIAL_REPORT: ("`route`: `NONE`", "`execution_status`: `NOT_ESTIMABLE`",
                           "Phase278 공간 baseline"),
        r.INDUSTRY_REPORT: ("`route`: `NONE`", "`execution_status`: `NOT_ESTIMABLE`",
                            "Phase44/45 산업 anchor"),
        r.TEMPORAL_REPORT: ("`route`: `NONE`", "`execution_status`: `NOT_ESTIMABLE`",
                            "비례형 Denton"),
        r.JOINT_REPORT: ("`route`: `NONE`", "`execution_status`: `NOT_ESTIMABLE`",
                         "결합순서, 신규 fit"),
        r.TRANSFER_REPORT: ("| spatial | `NONE` | `NOT_ESTIMABLE` | `E` |",
                            "5% point estimate", "final-cube"),
    }
    expected_output_paths = {r.rel(path) for path in (*r.CSV_SCHEMAS, *r.REPORT_PATHS)}
    receipts = manifest.get("output_hashes", {})
    if set(receipts) != expected_output_paths:
        fail("output hash pathset drift")
    for path in (*r.CSV_SCHEMAS, *r.REPORT_PATHS):
        if not path.is_file() or receipts.get(r.rel(path)) != r.sha256_file(path):
            fail(f"output hash mismatch {r.rel(path)}")
        payload = path.read_bytes()
        if not payload.endswith(b"\n") or b"\r" in payload:
            fail(f"output newline contract failed {r.rel(path)}")
        for line_number, line in enumerate(payload.splitlines(), start=1):
            if line.endswith((b" ", b"\t")):
                fail(f"output trailing whitespace {r.rel(path)}:{line_number}")
    for path, tokens in report_requirements.items():
        text = path.read_text(encoding="utf-8")
        for token in tokens:
            if token not in text:
                fail(f"blocked report token missing {r.rel(path)}: {token}")
        if "평균 5% 이내를 달성" in text or "세부 정확도가 개선됐다" in text:
            fail(f"forbidden positive claim found {r.rel(path)}")
        if "금지 주장" not in text and path != r.TRANSFER_REPORT:
            fail(f"forbidden-claim section missing {r.rel(path)}")
        if "재개" not in text and "다음 source 조건" not in text:
            fail(f"next-source condition missing {r.rel(path)}")


def verify_protection_and_git(manifest: Mapping[str, Any]) -> None:
    try:
        current = r.validate_inputs()
    except r.ContractError as exc:
        fail(str(exc))
    protection = manifest.get("protection", {})
    if protection.get("unchanged") is not True:
        fail("manifest protection unchanged flag false")
    for side in ("pre", "post"):
        receipt = protection.get(side, {})
        if receipt.get("protected") != current.get("protected"):
            fail(f"protected26/P0/P1 receipt drift at {side}")
        staged = receipt.get("staged_11", {})
        if staged.get("frozen_paths") != list(r.STAGED_11):
            fail(f"frozen staged11 path receipt drift at {side}")
        if staged.get("cached_patch_sha256") != r.STAGED_11_PATCH_SHA256:
            fail(f"staged11 restricted patch receipt drift at {side}")
        if any(not r.is_phase289_owned_path(path)
               for path in staged.get("extra_staged_paths", [])):
            fail(f"unrelated manifest extra staged path at {side}")
        frozen_blobs = {path: staged.get("index_blobs", {}).get(path) for path in r.STAGED_11}
        current_frozen_blobs = {
            path: current["staged_11"].get("index_blobs", {}).get(path) for path in r.STAGED_11
        }
        if frozen_blobs != current_frozen_blobs or any(not value for value in frozen_blobs.values()):
            fail(f"frozen staged11 index blob drift at {side}")
    protected = current["protected"]
    if protected.get("protected_map_sha256") != r.PROTECTED_26_MAP_SHA256:
        fail("protected 26 map hash mismatch")
    if protected.get("P0_final_cube", {}).get("sha256") != r.FINAL_CUBE_SHA256:
        fail("P0 final cube receipt mismatch")
    if protected.get("P1_phase279", {}).get("sha256") != r.PHASE279_AGGREGATE_SHA256:
        fail("P1 Phase279 receipt mismatch")
    if current["staged_11"].get("cached_patch_sha256") != r.STAGED_11_PATCH_SHA256:
        fail("staged11 restricted patch hash mismatch")
    if not set(r.STAGED_11).issubset(current["staged_11"].get("all_staged_paths", [])):
        fail("frozen staged11 is not a subset of the current index")
    if any(not r.is_phase289_owned_path(path)
           for path in current["staged_11"].get("extra_staged_paths", [])):
        fail("unrelated current extra staged path")
    if protection["post"].get("unrelated_git_status") != current.get("unrelated_git_status"):
        fail("unrelated Git-state receipt drift")

    for command in (("git", "diff", "--check"), ("git", "diff", "--cached", "--check")):
        proc = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
        if proc.returncode != 0:
            fail(f"{' '.join(command)} failed: {proc.stdout}{proc.stderr}")


def verify_absence_contract() -> None:
    for path in (*r.PREREGISTRATION_PATHS, *r.FORBIDDEN_RUNTIME_ARTIFACTS):
        if path.exists():
            fail(f"forbidden blocked-state artifact exists: {r.rel(path)}")
    forbidden_globs = (
        "phase289_*model*.json", "phase289_*metric*.csv", "phase289_*outer*actual*",
        "phase289_*shadow*cube*",
    )
    allowed = {path.name for path in r.CSV_SCHEMAS}
    for pattern in forbidden_globs:
        for path in r.PROCESSED.glob(pattern):
            if path.name not in allowed:
                fail(f"forbidden prereg/model/metric/shadow artifact found: {r.rel(path)}")


def verify_synthetic_utility_smoke() -> None:
    if r.wmape_pct([100.0, 100.0], [90.0, 110.0]) != 10.0:
        fail("WMAPE utility smoke failed")
    if not math.isnan(r.wmape_pct([0.0, 0.0], [0.0, 0.0])):
        fail("WMAPE zero-denominator contract failed")
    if r.improvement_pct(10.0, 8.0) != 20.0:
        fail("improvement utility smoke failed")
    reconciled = r.reconcile_to_parent([1.0, 3.0], 100.0)
    try:
        r.assert_reconciled(reconciled, 100.0)
    except r.ContractError as exc:
        fail(str(exc))


def main() -> None:
    if not r.EXECUTION_MANIFEST.is_file():
        fail("execution manifest missing")
    manifest = json.loads(r.EXECUTION_MANIFEST.read_text(encoding="utf-8"))
    verify_manifest(manifest)
    verify_inputs_and_metadata(manifest)
    verify_csv_outputs(manifest)
    verify_reports_and_output_hashes(manifest)
    verify_protection_and_git(manifest)
    verify_absence_contract()
    verify_synthetic_utility_smoke()
    print("Phase289 blocked header-only verification: PASS")
    print(json.dumps({"bounded_state": r.BOUNDED_STATE, "routes": "NONE",
                      "header_only_csvs": 7, "data_rows": 0,
                      "metric_rows": 0, "raw_hashes": "3/3",
                      "access_log_rows": 26, "protected_paths": 26,
                      "final_cube_modified": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
