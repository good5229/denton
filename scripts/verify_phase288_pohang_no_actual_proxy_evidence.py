#!/usr/bin/env python3
"""Independent fail-closed verifier for the Phase288 Route-C package."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "scripts" / "run_phase288_pohang_no_actual_proxy_evidence.py"
SPEC = importlib.util.spec_from_file_location("phase288_route_c_contract", RUNNER)
if not SPEC or not SPEC.loader:
    raise SystemExit("cannot load Phase288 runner contract")
r = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = r
SPEC.loader.exec_module(r)


def fail(message: str) -> None:
    raise SystemExit(f"Phase288 Route-C verification FAIL: {message}")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding=r.CSV_ENCODING, newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def assert_manifest(manifest: Mapping[str, Any]) -> None:
    expected = {
        "phase": 288,
        "schema_version": r.SCHEMA_VERSION,
        "selected_route": r.SELECTED_ROUTE,
        "next_action": r.NEXT_ACTION,
        "bounded_end_state_candidate": r.END_STATE,
        "sol_contract_sha256": r.SOL_CONTRACT_SHA256,
        "independent_actual_rows": 0,
        "accuracy_metric_rows": 0,
        "numeric_output_data_rows": 0,
        "production_epsilon": "NONE",
        "confidence_grade": "NOT_GRADED_METADATA_ONLY",
        "confidence_is_accuracy": False,
        "Phase279_modified": False,
        "final_cube_modified": False,
        "external_actual_contact_allowed": False,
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
    }
    for key, value in expected.items():
        if manifest.get(key) != value:
            fail(f"manifest invariant mismatch {key}={manifest.get(key)!r}")
    if manifest.get("scenario_status") != r.SCENARIO_STATUS:
        fail("scenario lock drift")
    if manifest.get("validation_status") != r.VALIDATION_STATUS:
        fail("V1-V9 status drift")
    if manifest.get("spatial_attribution_coverage_status") != "NOT_ESTIMABLE_ROUTE_C_NO_NUMERIC_MAPPING":
        fail("spatial attribution coverage status missing")
    labels = manifest.get("current_snapshot_labels", {})
    if labels.get("BuildingHUB") != r.BUILDING_LABEL:
        fail("BuildingHUB current snapshot label missing")
    if labels.get("BuildingHUB_limitations") != ["LIMITED_PK_SEMANTICS", "LIMITED_EFFECTIVE_DATE"]:
        fail("BuildingHUB limitation labels changed")
    if manifest.get("archive_state", {}).get("status") != "archived_not_actionable_due_to_permanent_unavailability":
        fail("old actual-contact route is not archived")
    if manifest.get("archive_state", {}).get("external_contact_allowed") is not False:
        fail("external actual contact was authorized")
    stable = r.stable_semantic_contract()
    digest = r.sha256_bytes(json.dumps(stable, ensure_ascii=False, sort_keys=True,
                                       separators=(",", ":")).encode())
    if manifest.get("semantic_contract_sha256") != digest:
        fail("semantic contract hash mismatch")


def verify_source_provenance(manifest: Mapping[str, Any]) -> list[dict[str, str]]:
    fields, rows = read_csv(r.SOURCE_LEDGER)
    if len(rows) != 8 or len({row.get("source_id") for row in rows}) != 8:
        fail("source ledger is not eight unique rows")
    for field in r.MANDATORY_SOURCE_FIELDS:
        if field not in fields:
            fail(f"source ledger missing mandatory field {field}")
    for row in rows:
        missing = [field for field in r.MANDATORY_SOURCE_FIELDS if not row.get(field, "").strip()]
        if missing:
            fail(f"source {row.get('source_id')} missing provenance {missing}")
        raw = ROOT / row["local_raw_path"]
        if not raw.is_file() or sha256_file(raw) != row["sha256"]:
            fail(f"raw source hash mismatch {row['source_id']}")
        receipt = manifest.get("source_raw_hashes", {}).get(row["source_id"], {})
        if receipt != {"path": row["local_raw_path"], "sha256": row["sha256"]}:
            fail(f"manifest raw receipt mismatch {row['source_id']}")
    inventory = manifest.get("raw_inventory", {})
    if inventory.get("root") != r.rel(r.OFFICIAL_RAW_DIR):
        fail("raw inventory root mismatch")
    if (inventory.get("primary_count"), inventory.get("auxiliary_count"),
            inventory.get("total_count")) != (8, 4, 12):
        fail("raw inventory counts must be 8 primary + 4 auxiliary = 12")
    expected_auxiliary = {r.rel(path): digest for path, digest in r.AUXILIARY_RAW_SHA256.items()}
    if inventory.get("auxiliary") != expected_auxiliary:
        fail("auxiliary raw inventory mismatch")
    observed_paths = sorted(path for path in r.OFFICIAL_RAW_DIR.iterdir() if path.is_file())
    observed = {r.rel(path): sha256_file(path) for path in observed_paths}
    if len(observed) != 12 or inventory.get("all_files") != observed:
        fail("complete 12-file raw inventory mismatch")
    for path, expected in r.AUXILIARY_RAW_SHA256.items():
        if not path.is_file() or sha256_file(path) != expected:
            fail(f"auxiliary raw hash mismatch {r.rel(path)}")
    return rows


def verify_inputs_and_protection(manifest: Mapping[str, Any]) -> None:
    if r.sol_lock_hash(r.SOL_DECISION.read_text(encoding="utf-8")) != r.SOL_CONTRACT_SHA256:
        fail("Sol lock hash mismatch")
    for path, expected in r.INPUT_SHA256.items():
        if not path.is_file() or sha256_file(path) != expected:
            fail(f"input hash mismatch {r.rel(path)}")
        if manifest.get("input_hashes", {}).get(r.rel(path)) != expected:
            fail(f"manifest input receipt mismatch {r.rel(path)}")
    if sha256_file(r.FINAL_CUBE) != r.FINAL_CUBE_SHA256:
        fail("final cube hash changed")
    if r.path_digest(r.PHASE279_DIR)["sha256"] != r.PHASE279_AGGREGATE_SHA256:
        fail("Phase279 aggregate hash changed")
    protected = manifest.get("protected_hashes", {})
    if protected.get(r.rel(r.FINAL_CUBE)) != r.FINAL_CUBE_SHA256:
        fail("manifest final-cube receipt mismatch")
    if protected.get(r.rel(r.PHASE279_DIR)) != r.PHASE279_AGGREGATE_SHA256:
        fail("manifest Phase279 receipt mismatch")

    building = json.loads(r.BUILDING_MANIFEST.read_text(encoding="utf-8"))
    expected_paths = building.get("protection", {}).get("post", {}).get("protected_paths", {})
    current = {path: r.path_digest(ROOT / path) for path in expected_paths}
    if len(current) != 26 or current != expected_paths:
        fail("Phase287 protected 26 paths changed")
    protection = manifest.get("protection", {})
    if protection.get("unchanged") is not True:
        fail("manifest protection unchanged flag false")
    for side in ("pre", "post"):
        receipt = protection.get(side, {})
        if receipt.get("protected_paths") != current:
            fail(f"manifest {side} protected receipt mismatch")
        staged = receipt.get("staged_11", {})
        if staged.get("paths") != list(r.STAGED_11):
            fail(f"manifest {side} staged path receipt mismatch")
        if staged.get("cached_patch_sha256") != r.STAGED_11_PATCH_SHA256:
            fail(f"manifest {side} staged hash mismatch")
    try:
        current_stage = r.staged_11_receipt()
    except r.ContractError as exc:
        fail(str(exc))
    if current_stage != protection["post"]["staged_11"]:
        fail("current staged eleven changed after runner")


def verify_metadata_outputs(
    sources: list[dict[str, str]], manifest: Mapping[str, Any]
) -> None:
    proxy_fields, proxy = read_csv(r.PROXY_REGISTRY)
    side_fields, sidecar = read_csv(r.SIDECAR)
    if proxy_fields != list(r.PROXY_REGISTRY_COLUMNS) or len(proxy) != 8:
        fail("proxy registry schema or row count mismatch")
    if side_fields != list(r.SIDECAR_COLUMNS) or len(sidecar) != 8:
        fail("sidecar schema or row count mismatch")
    if manifest.get("proxy_registry_columns") != list(r.PROXY_REGISTRY_COLUMNS):
        fail("manifest proxy registry schema mismatch")
    if manifest.get("metadata_sidecar_columns") != list(r.SIDECAR_COLUMNS):
        fail("manifest sidecar schema mismatch")

    source_by_id = {row["source_id"]: row for row in sources}
    if {row["source_id"] for row in proxy} != set(source_by_id):
        fail("proxy registry source set drift")
    if {row["source_id"] for row in sidecar} != set(source_by_id):
        fail("sidecar source set drift")
    for row in proxy:
        source = source_by_id[row["source_id"]]
        checks = {
            "schema_version": r.SCHEMA_VERSION,
            "raw_sha256": source["sha256"],
            "local_raw_path": source["local_raw_path"],
            "source_route": source["route"],
            "source_family_id": r.SOURCE_FAMILIES[row["source_id"]],
            "spatial_gate": "UNMAPPED_GATE_FAILED",
            "construct_role": r.CONSTRUCT_ROLES[row["source_id"]],
            "accuracy_status": r.ACCURACY_STATUS,
        }
        for key, value in checks.items():
            if row.get(key) != value:
                fail(f"proxy registry value drift {row['source_id']} {key}")
    for row in sidecar:
        source = source_by_id[row["source_id"]]
        checks = {
            "schema_version": r.SCHEMA_VERSION,
            "selected_route": r.SELECTED_ROUTE,
            "source_family_id": r.SOURCE_FAMILIES[row["source_id"]],
            "source_route": source["route"],
            "use_decision": source["use_decision"],
            "reference_period": source["reference_period"],
            "historical_vintage_status": source["historical_vintage_status"],
            "geography": source["geography"],
            "spatial_gate": "UNMAPPED_GATE_FAILED",
            "construct_role": r.CONSTRUCT_ROLES[row["source_id"]],
            "raw_sha256": source["sha256"],
            "local_raw_path": source["local_raw_path"],
            "limitation": source["limitation"],
            "accuracy_status": r.ACCURACY_STATUS,
            "baseline_link_status": r.BASELINE_LINK_STATUS,
        }
        for key, value in checks.items():
            if row.get(key) != value:
                fail(f"sidecar value drift {row['source_id']} {key}")

    numeric_semantics = re.compile(
        r"(^|_)(baseline_share|proxy_share|prediction|error|mae|wape|interval|median|min|max|iqr|rank|distance)($|_)",
        re.IGNORECASE,
    )
    for fields in (proxy_fields, side_fields):
        lowered = {field.lower() for field in fields}
        if lowered & r.FORBIDDEN_COLUMNS:
            fail("forbidden semantic column found")
        if any(numeric_semantics.search(field) for field in fields):
            fail("numeric result column found in metadata table")


def verify_empty_outputs(manifest: Mapping[str, Any]) -> None:
    total_rows = 0
    for path, columns in r.EMPTY_OUTPUT_COLUMNS.items():
        fields, rows = read_csv(path)
        if fields != list(columns):
            fail(f"empty numeric output schema drift {r.rel(path)}")
        if rows:
            fail(f"numeric-shaped output has data rows {r.rel(path)}")
        total_rows += len(rows)
        if manifest.get("empty_reasons", {}).get(r.rel(path)) != r.EMPTY_REASON:
            fail(f"empty reason missing {r.rel(path)}")
        if manifest.get("row_counts", {}).get(r.rel(path)) != 0:
            fail(f"manifest nonzero row count {r.rel(path)}")
    if total_rows != 0 or manifest.get("numeric_output_data_rows") != 0:
        fail("numeric output rows are nonzero")


def verify_output_hashes(manifest: Mapping[str, Any]) -> None:
    expected_paths = [r.PROXY_REGISTRY, r.SIDECAR, *r.EMPTY_OUTPUT_COLUMNS]
    expected_rel = {r.rel(path) for path in expected_paths}
    receipts = manifest.get("output_hashes", {})
    if set(receipts) != expected_rel:
        fail("manifest output hash pathset drift")
    for path in expected_paths:
        if not path.is_file() or receipts.get(r.rel(path)) != sha256_file(path):
            fail(f"output hash mismatch {r.rel(path)}")
    expected_counts = {r.rel(r.PROXY_REGISTRY): 8, r.rel(r.SIDECAR): 8,
                       **{r.rel(path): 0 for path in r.EMPTY_OUTPUT_COLUMNS}}
    if manifest.get("row_counts") != expected_counts:
        fail("manifest row count receipt drift")


def verify_positive_claim_boundary() -> None:
    """Scan only synthesized Phase288 result reports, not contract/memo quotations."""
    excluded = {r.CLAIM_CONTRACT, r.SOL_DECISION}
    reports = sorted((ROOT / "reports").glob("pohang_phase288_*.md"))
    for path in reports:
        if path in excluded:
            continue
        text = path.read_text(encoding="utf-8")
        for token in r.FORBIDDEN_POSITIVE_CLAIMS:
            if token in text:
                fail(f"forbidden positive claim in {r.rel(path)}: {token}")


def main() -> None:
    required = [r.PROXY_REGISTRY, r.SIDECAR, *r.EMPTY_OUTPUT_COLUMNS, r.EXECUTION_MANIFEST]
    for path in required:
        if not path.is_file():
            fail(f"required output missing {r.rel(path)}")
    manifest = json.loads(r.EXECUTION_MANIFEST.read_text(encoding="utf-8"))
    assert_manifest(manifest)
    verify_inputs_and_protection(manifest)
    sources = verify_source_provenance(manifest)
    verify_metadata_outputs(sources, manifest)
    verify_empty_outputs(manifest)
    verify_output_hashes(manifest)
    verify_positive_claim_boundary()

    coverage = manifest.get("coverage_receipt", {})
    if coverage.get("legal_partitions") != 257 or coverage.get("raw_rows") != 73_008:
        fail("BuildingHUB metadata coverage receipt drift")
    if coverage.get("observed_unique_pks") != 73_008:
        fail("BuildingHUB observed PK receipt drift")
    f37 = manifest.get("f37_mapping_receipt", {})
    if f37.get("mapping_rows") != 14 or f37.get("mapping_fail_rows") != 14:
        fail("F37 14/14 mapping failure receipt drift")
    if f37.get("candidate_share_rows") != 0 or f37.get("facility_address_shortcut_rows") != 0:
        fail("F37 numeric mapping or address shortcut found")

    print("Phase288 Route-C verification: PASS")
    print(json.dumps({"selected_route": r.SELECTED_ROUTE, "source_rows": len(sources),
                      "sidecar_rows": 8, "numeric_output_rows": 0,
                      "independent_actual_rows": 0, "accuracy_metric_rows": 0,
                      "protected_paths": 26, "staged_11_unchanged": True,
                      "final_cube_modified": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
