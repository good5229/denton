#!/usr/bin/env python3
"""Verify the Phase286 F37 ingestion and fail-closed mapping contract."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/processed/phase286_pohang_f37"
INGESTION = ROOT / "scripts/run_phase286_pohang_f37_data_ingestion.py"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def load_ingestion_module():
    spec = importlib.util.spec_from_file_location("phase286_ingestion", INGESTION)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    module = load_ingestion_module()
    manifest_path = OUT / "execution_manifest.json"
    normalized_path = OUT / "normalized_facility_year.csv"
    mapping_path = OUT / "mapping_audit.csv"
    source_path = OUT / "source_audit.csv"
    for path in (manifest_path, normalized_path, mapping_path, source_path):
        assert path.exists(), path

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    normalized = read_csv(normalized_path)
    mapping = read_csv(mapping_path)
    sources = read_csv(source_path)

    # Raw coverage, official identifiers, bytes, and immutable hashes.
    assert [int(row["year"]) for row in sources] == list(range(2015, 2025))
    assert set(manifest["facility_year_audit"]["year_coverage"]) == set(range(2015, 2025))
    assert len(manifest["raw_sources"]) == 10
    source_by_year = {int(row["year"]): row for row in sources}
    for year in range(2015, 2025):
        meta = module.SOURCE_META[year]
        raw = module.raw_path(year)
        audit = source_by_year[year]
        assert raw.exists()
        assert sha256(raw) == meta["sha256"] == audit["sha256"]
        assert raw.stat().st_size == int(audit["bytes"])
        assert audit["registration_date"] == meta["registration_date"]
        assert audit["attachment_id"] == meta["attachment_id"]
        assert audit["public_data_detail_pk"] == meta["detail_pk"]
        assert audit["portal_declared_extension"] == "CSV"
        assert audit["http_content_type"].startswith("application/octet-stream")
        assert audit["local_mime"] == "text/csv"
        assert audit["csv_parse_status"] == "PASS"
        assert int(audit["national_row_count"]) > 0

    # Pohang filter and normalized required logical columns.
    expected_columns = {
        "year", "facility_id", "facility_name_raw", "municipality", "facility_location",
        "capacity_reported_value", "inflow_reported_value", "discharge_reported_value",
        "treated_volume_reported_value", "discharge_semantics", "flow_unit_status",
        "crosswalk_status", "service_fraction_south", "service_fraction_north",
        "service_mapping_status", "candidate_share_computed", "raw_sha256",
    }
    assert normalized and expected_columns.issubset(normalized[0])
    assert {int(row["year"]) for row in normalized} == set(range(2015, 2025))
    assert len(normalized) == manifest["facility_year_audit"]["normalized_row_count"] == 124
    assert all(row["municipality"] == "포항시" or "포항시" in row["facility_location"] for row in normalized)
    assert all(row["facility_id"] in module.CANONICAL_LABELS for row in normalized)
    assert all(row["crosswalk_status"] == "mapped_explicit_alias_rule" for row in normalized)
    keys = [(row["year"], row["facility_id"]) for row in normalized]
    assert len(keys) == len(set(keys))
    assert len({row["facility_id"] for row in normalized}) == 14
    assert all(row["capacity_reported_value"] != "" for row in normalized)

    # Missing/zero/semantics audit: counts in the manifest must reconcile.
    for year in range(2015, 2025):
        rows = [row for row in normalized if int(row["year"]) == year]
        audit = manifest["facility_year_audit"]["per_year"][str(year)]
        assert len(rows) == audit["pohang_row_count"]
        assert sum(row["inflow_reported_value"] == "" for row in rows) == audit["inflow_blank_count"]
        assert sum(row["inflow_reported_value"] not in {"", None} and float(row["inflow_reported_value"]) == 0 for row in rows) == audit["inflow_zero_count"]
        assert sum(row["discharge_reported_value"] == "" for row in rows) == audit["discharge_blank_count"]
        assert sum(row["discharge_reported_value"] not in {"", None} and float(row["discharge_reported_value"]) == 0 for row in rows) == audit["discharge_zero_count"]
    assert all(row["discharge_semantics"] == "treated_volume_not_explicit_discharge" for row in normalized if int(row["year"]) in {2015, 2016})
    assert all(row["discharge_reported_value"] == "" for row in normalized if int(row["year"]) in {2015, 2016})
    assert all(row["treated_volume_reported_value"] != "" for row in normalized if int(row["year"]) in {2015, 2016})
    assert manifest["facility_year_audit"]["negative_value_count"] == 0

    # Facility crosswalk and service-area gate must fail closed.
    assert len(mapping) == manifest["mapping"]["facility_count"] == 14
    assert {row["facility_id"] for row in mapping} == {row["facility_id"] for row in normalized}
    assert all(row["mapping_gate"] == "FAIL" for row in mapping)
    assert all(row["service_fraction_south"] == "" and row["service_fraction_north"] == "" for row in mapping)
    assert all(row["forbidden_facility_location_shortcut_applied"] == "false" for row in mapping)
    assert all(row["candidate_share_computed"] == "false" for row in mapping)
    assert all(row["facility_location_only_not_service_area"] == "true" for row in normalized)
    assert all(row["service_fraction_south"] == "" and row["service_fraction_north"] == "" for row in normalized)
    assert all(row["service_mapping_status"] == "FAIL_no_official_gu_fraction" for row in normalized)
    assert all(row["candidate_share_computed"] == "false" for row in normalized)
    assert manifest["mapping"]["gate"] == "FAIL"
    assert manifest["mapping"]["official_service_fraction_available"] is False
    assert manifest["mapping"]["facility_location_shortcut_forbidden"] is True
    assert manifest["mapping"]["facility_location_shortcut_applied"] is False
    assert manifest["mapping"]["candidate_share_computed"] is False
    assert manifest["decision"] == "data_unavailable_for_candidate_mapping"
    assert manifest["independent_holdout_count"] == 0
    assert manifest["candidate_outputs_created"] is False

    # Output/script hashes and semantic payload.
    for key, path in [
        ("source_audit", source_path),
        ("normalized_facility_year", normalized_path),
        ("mapping_audit", mapping_path),
    ]:
        assert manifest["outputs"][key]["sha256"] == sha256(path)
    assert manifest["scripts"][str(INGESTION.relative_to(ROOT))] == sha256(INGESTION)
    assert manifest["scripts"][str(Path(__file__).resolve().relative_to(ROOT))] == sha256(Path(__file__).resolve())
    payload = manifest["semantic_output"]["payload"]
    semantic_hash = hashlib.sha256(
        json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    assert manifest["semantic_output"]["sha256"] == semantic_hash

    # No final-cube connection: guarded artifacts are unchanged.  A later
    # fail-closed validation may add a header-only predictions.csv; that is an
    # audit artifact, not a computed candidate.
    assert manifest["wired_to_final_cube"] is False
    for relative, expected_hash in manifest["guarded_final_artifact_hashes"].items():
        assert sha256(ROOT / relative) == expected_hash, relative
    produced_names = {path.name for path in OUT.iterdir() if path.is_file()}
    assert not any("candidate_share" in name or "final_cube" in name for name in produced_names)
    predictions_path = OUT / "predictions.csv"
    if predictions_path.exists():
        assert read_csv(predictions_path) == []
        decision_path = OUT / "decision.json"
        assert decision_path.exists()
        validation_decision = json.loads(decision_path.read_text(encoding="utf-8"))
        assert validation_decision["candidate_prediction_rows"] == 0
        assert validation_decision["candidate_share_computed"] is False
        assert validation_decision["wired_to_final_cube"] is False
    ingestion_text = INGESTION.read_text(encoding="utf-8")
    assert "wired_to_final_cube\": False" in ingestion_text
    assert '(ROOT / "data/processed/partial_stats_phase45' not in ingestion_text
    assert '(ROOT / "data/processed/phase277' not in ingestion_text
    assert '(ROOT / "data/processed/phase282' not in ingestion_text

    print(
        "phase286 F37 ingestion verification: PASS "
        "raw_hashes=10 years=2015-2024 pohang_rows=124 crosswalk=14 "
        "service_area_gate=FAIL location_shortcut=false candidate_share=none final_cube=false"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
