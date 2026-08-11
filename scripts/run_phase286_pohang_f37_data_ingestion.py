#!/usr/bin/env python3
"""Phase286 F37 official-source ingestion and service-area mapping audit.

This phase is deliberately evaluation-only.  It preserves the downloaded
Korea Environment Corporation annual files byte-for-byte, normalizes the
Pohang facility rows, and fails closed when an official Nam-gu/Buk-gu service
fraction cannot be established.  Facility location is retained only as an
audit field and is never used as a service-area shortcut.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import subprocess
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/keco/public_sewer_facilities/2026-08-11"
OUT = ROOT / "data/processed/phase286_pohang_f37"
PREREG = ROOT / "reports/pohang_phase286_f37_preregistration.md"
COUNCIL = ROOT / "reports/pohang_experiment_council_decision.md"

DATASET_PAGE = "https://www.data.go.kr/data/3073222/fileData.do"
POHANG_FACILITY_PAGE = "https://pohang.go.kr/dept/contents.do?mid=0201020000"
POHANG_MASTER_PLAN_NOTICE = (
    "https://pimac.kdi.re.kr/notice/accept_view.jsp?pageNo=7&seq_no=21980&showListSize=10"
)
KST = timezone(timedelta(hours=9))

SOURCE_META: dict[int, dict[str, str]] = {
    2015: {"detail_pk": "uddi:341a7210-2b79-4f46-885f-f5f15132db14_201909161331", "attachment_id": "FILE_000000002463073", "registration_date": "2019-09-16", "sha256": "f02197f570e875e088ffc0e058ad63775d298044ecfc7f08aa0c0908f15b8406"},
    2016: {"detail_pk": "uddi:0ebfe30f-6def-4c2c-9c75-a376821e4181", "attachment_id": "FILE_000000002463074", "registration_date": "2020-12-07", "sha256": "30302fe1634aeac12fcf045daea17a5fdc1a90516ffcdba460f8cc93ffc8d6b3"},
    2017: {"detail_pk": "uddi:56bbe43a-022f-424a-a665-93a87a7db0fc", "attachment_id": "FILE_000000002455721", "registration_date": "2021-04-01", "sha256": "51cf20fe5643705eff100c1782d2e6a9ea5b2fbbb76d86426d6d04cc9231f57c"},
    2018: {"detail_pk": "uddi:40b002b0-fcd7-4936-9628-f37c0530052c", "attachment_id": "FILE_000000002467222", "registration_date": "2021-07-01", "sha256": "fff931ab961fa9badb79c9a06a3b1b517a4ca12561dc766a39b96c0e1db02a04"},
    2019: {"detail_pk": "uddi:24573f92-7eae-4146-96a9-93983d0e5f91", "attachment_id": "FILE_000000002451785", "registration_date": "2021-09-27", "sha256": "0f409d8f00aa555503fe7644cbb4d8bf3bd06ae59e58dd31f807fce1c5474788"},
    2020: {"detail_pk": "uddi:3587c2e0-9841-4799-adb3-c35fabb11177", "attachment_id": "FILE_000000002641319", "registration_date": "2022-04-07", "sha256": "5b3e32bb8b0bc2a7968708dc751327dc7f01e9aa4400125c2757ff5502e2c159"},
    2021: {"detail_pk": "uddi:23c5b7b2-efe3-4adc-8d49-db48ba990da9", "attachment_id": "FILE_000000002819109", "registration_date": "2023-03-29", "sha256": "40877463b5595d9bc9815f7a8a2e0fd6dfbb823b70d31cb1351783229d728b21"},
    2022: {"detail_pk": "uddi:a7dd1ed4-3e9f-48ad-9cfa-f5ec105c2683", "attachment_id": "FILE_000000003040059", "registration_date": "2024-09-11", "sha256": "5e3209879bbbfebd353768d2824df27dea1e181cbfe146c0e7631f1ae2608654"},
    2023: {"detail_pk": "uddi:bd10430d-aa4b-4449-a524-aa4a1bfcf0dc", "attachment_id": "FILE_000000003127311", "registration_date": "2025-04-22", "sha256": "01ab1ea8c68bc2fa520872c6d6a8b1a6c1856e47d4e4c1d33d613b8ea29d12e8"},
    2024: {"detail_pk": "uddi:dacf5c58-5dd0-4bd1-8cf0-923d27aaf9d2", "attachment_id": "FILE_000000003611994", "registration_date": "2025-09-04", "sha256": "341afa19843e90d90ceae9505d66462bedf6e5732157c8752dd992b7caa60f12"},
}

# Exact Content-Disposition names returned by the official portal.
ORIGINAL_FILENAMES = {
    2015: "2015년 공공하수처리시설 현황.csv",
    2016: "2016년 공공하수처리시설 현황.csv",
    2017: "2017년 공공하수처리시설 현황.csv",
    2018: "2018년 공공하수처리시설 현황.csv",
    2019: "2019년 공공하수처리시설현황.csv",
    2020: "한국환경공단_공공하수처리시설 현황_20201231.csv",
    2021: "한국환경공단_공공하수처리시설 현황_20211231.csv",
    2022: "한국환경공단_공공하수처리시설 현황_20221231.csv",
    2023: "공공하수처리시설 현황_20231231.csv",
    2024: "공공하수처리시설 현황_20241231.csv",
}

FIELD_ALIASES = {
    "province": ["지역(시·도)", "시도"],
    "municipality": ["지역(시·군·구)", "시군구", "구군"],
    "admin_area": ["행정구역명"],
    "facility_name": ["시설명", "시설명(500톤/일이상/미만)"],
    "facility_location": ["소재지"],
    "capacity": ["시설용량", "시설용량(톤/일)"],
    "inflow": ["유입량", "유입하수량", "유입하수량(톤/일)"],
    "discharge": ["방류량", "방류량(톤/일)"],
    "treated_volume": ["처리량"],
    "operation_start": ["가동개시일"],
    "operator": ["운영주체", "운영주체(자체/공기업/민간대행)"],
    "contractor": ["위탁업체명", "위탁 업체명"],
}

CANONICAL_LABELS = {
    "pohang_main": "포항",
    "guryongpo": "구룡포",
    "heunghae": "흥해",
    "jangnyang_stage1": "장량",
    "jangnyang_stage2": "장량2",
    "cheongha": "청하",
    "gigye": "기계",
    "daebo": "대보",
    "jukjang_ipam": "죽장입암",
    "gigye_hwadae": "기계화대",
    "gigye_guji": "기계구지",
    "yeonil_bujo": "연일부조",
    "cheongha_sodongri": "청하소동리",
    "cheongha_cheongjinri": "청하청진리",
}

GUARDED_FINAL_FILES = [
    "scripts/run_partial_statistics_phase45_gva.py",
    "scripts/verify_partial_statistics_phase45_gva.py",
    "scripts/run_phase277_pohang_operational_candidate_registry.py",
    "scripts/run_phase282_pohang_operational_release_bundle.py",
    "data/processed/partial_stats_phase45_pohang_final_multiresolution_cube.parquet",
    "data/processed/partial_stats_phase45_pohang_final_accounting.csv",
    "data/processed/partial_stats_phase45_pohang_status.json",
    "data/processed/phase277_pohang_operational_candidate_registry/execution_manifest.json",
    "data/processed/phase277_pohang_operational_candidate_registry/phase277_operational_candidate_registry.csv",
    "data/processed/phase282_pohang_operational_release_bundle/execution_manifest.json",
    "data/processed/phase282_pohang_operational_release_bundle/phase282_accuracy_claim_matrix.csv",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def clean_header(value: str) -> str:
    return value.lstrip("\ufeff").strip()


def detect_encoding(path: Path) -> str:
    for encoding in ("utf-8-sig", "cp949"):
        try:
            path.read_text(encoding=encoding)
            return encoding
        except UnicodeDecodeError:
            continue
    raise ValueError(f"unsupported encoding: {path}")


def pick(row: dict[str, str], logical_name: str) -> tuple[str, str]:
    for alias in FIELD_ALIASES[logical_name]:
        if alias in row:
            return alias, (row.get(alias) or "").strip()
    return "", ""


def number(value: str) -> float | None:
    stripped = value.strip().replace(",", "")
    if stripped in {"", "-", "해당없음", "해당사항없음"}:
        return None
    try:
        result = float(stripped)
    except ValueError:
        return None
    return result if math.isfinite(result) else None


def facility_id(raw_name: str) -> str:
    name = re.sub(r"\s+", "", raw_name)
    if "청하청진리" in name or name.startswith("청진리"):
        return "cheongha_cheongjinri"
    if "청하소동리" in name or name.startswith("소동리"):
        return "cheongha_sodongri"
    if "죽장입암" in name or name.startswith("입암"):
        return "jukjang_ipam"
    if "기계구지" in name or name.startswith("구지"):
        return "gigye_guji"
    if "연일부조" in name or name.startswith("부조"):
        return "yeonil_bujo"
    if "기게화대" in name or "기계화대" in name:
        return "gigye_hwadae"
    if name.startswith("장량2"):
        return "jangnyang_stage2"
    for prefix, canonical in [
        ("구룡포", "guryongpo"), ("흥해", "heunghae"),
        ("장량", "jangnyang_stage1"), ("청하", "cheongha"),
        ("기계", "gigye"), ("대보", "daebo"), ("포항", "pohang_main"),
    ]:
        if name.startswith(prefix):
            return canonical
    raise ValueError(f"unmapped Pohang facility name: {raw_name!r}")


def location_district(location: str) -> str:
    has_south = "남구" in location
    has_north = "북구" in location
    if has_south and not has_north:
        return "남구"
    if has_north and not has_south:
        return "북구"
    return "unknown"


def write_csv(path: Path, rows: list[dict[str, Any]], columns: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(
            stream, fieldnames=columns, extrasaction="ignore", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def raw_path(year: int) -> Path:
    return RAW / ORIGINAL_FILENAMES[year]


def source_download_url(year: int) -> str:
    meta = SOURCE_META[year]
    return (
        "https://www.data.go.kr/cmm/cmm/fileDownload.do?"
        f"atchFileId={meta['attachment_id']}&fileDetailSn=1&insertDataPrcus=N"
    )


def ingest() -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    normalized: list[dict[str, Any]] = []
    source_rows: list[dict[str, Any]] = []
    per_year: dict[str, Any] = {}

    for year in range(2015, 2025):
        path = raw_path(year)
        if not path.exists():
            raise FileNotFoundError(path)
        actual_hash = sha256(path)
        expected_hash = SOURCE_META[year]["sha256"]
        if actual_hash != expected_hash:
            raise ValueError(f"raw hash mismatch for {year}: {actual_hash} != {expected_hash}")
        encoding = detect_encoding(path)
        with path.open("r", encoding=encoding, newline="") as stream:
            reader = csv.DictReader(stream)
            raw_headers = [clean_header(h or "") for h in (reader.fieldnames or [])]
            rows: list[dict[str, str]] = []
            for raw_row in reader:
                row = {clean_header(k or ""): (v or "") for k, v in raw_row.items()}
                rows.append(row)

        pohang_rows: list[dict[str, str]] = []
        for row in rows:
            _, municipality = pick(row, "municipality")
            _, location = pick(row, "facility_location")
            if municipality == "포항시" or "포항시" in location:
                pohang_rows.append(row)

        if not pohang_rows:
            raise ValueError(f"Pohang filter returned no records for {year}")

        field_sources: dict[str, str] = {}
        for logical_name in FIELD_ALIASES:
            field_sources[logical_name] = pick(pohang_rows[0], logical_name)[0]
        for required in ("municipality", "facility_name", "facility_location", "capacity", "inflow"):
            if not field_sources[required]:
                raise ValueError(f"missing required logical field {required} in {year}")

        discharge_semantics = "explicit_discharge" if field_sources["discharge"] else "treated_volume_not_explicit_discharge"
        unit_status = "explicit_ton_per_day_in_raw_header" if year == 2018 else "flow_unit_not_explicit_in_raw_header"
        year_records: list[dict[str, Any]] = []
        for row in pohang_rows:
            source_fields = {logical: pick(row, logical) for logical in FIELD_ALIASES}
            raw_name = source_fields["facility_name"][1]
            canonical = facility_id(raw_name)
            location = source_fields["facility_location"][1]
            inflow_value = number(source_fields["inflow"][1])
            discharge_value = number(source_fields["discharge"][1]) if field_sources["discharge"] else None
            treated_value = number(source_fields["treated_volume"][1]) if field_sources["treated_volume"] else None
            record = {
                "year": year,
                "reference_date": f"{year}-12-31",
                "facility_id": canonical,
                "facility_label": CANONICAL_LABELS[canonical],
                "facility_name_raw": raw_name,
                "province": source_fields["province"][1],
                "municipality": source_fields["municipality"][1],
                "admin_area": source_fields["admin_area"][1],
                "facility_location": location,
                "facility_location_district": location_district(location),
                "facility_location_only_not_service_area": "true",
                "capacity_source_field": source_fields["capacity"][0],
                "capacity_raw": source_fields["capacity"][1],
                "capacity_reported_value": number(source_fields["capacity"][1]),
                "inflow_source_field": source_fields["inflow"][0],
                "inflow_raw": source_fields["inflow"][1],
                "inflow_reported_value": inflow_value,
                "inflow_is_blank": str(inflow_value is None).lower(),
                "inflow_is_zero": str(inflow_value == 0 if inflow_value is not None else False).lower(),
                "discharge_source_field": source_fields["discharge"][0],
                "discharge_raw": source_fields["discharge"][1],
                "discharge_reported_value": discharge_value,
                "discharge_is_blank": str(discharge_value is None).lower(),
                "discharge_is_zero": str(discharge_value == 0 if discharge_value is not None else False).lower(),
                "treated_volume_source_field": source_fields["treated_volume"][0],
                "treated_volume_raw": source_fields["treated_volume"][1],
                "treated_volume_reported_value": treated_value,
                "discharge_semantics": discharge_semantics,
                "flow_unit_status": unit_status,
                "operation_start_date_raw": source_fields["operation_start"][1],
                "operator_raw": source_fields["operator"][1],
                "contractor_raw": source_fields["contractor"][1],
                "crosswalk_status": "mapped_explicit_alias_rule",
                "service_fraction_south": "",
                "service_fraction_north": "",
                "service_fraction_source": "",
                "service_mapping_status": "FAIL_no_official_gu_fraction",
                "candidate_share_computed": "false",
                "raw_filename": path.name,
                "raw_sha256": actual_hash,
            }
            year_records.append(record)
            normalized.append(record)

        duplicate_keys = Counter((r["year"], r["facility_id"]) for r in year_records)
        duplicates = [key for key, count in duplicate_keys.items() if count > 1]
        if duplicates:
            raise ValueError(f"duplicate facility-year keys in {year}: {duplicates}")

        per_year[str(year)] = {
            "national_row_count": len(rows),
            "pohang_row_count": len(year_records),
            "column_count": len(raw_headers),
            "columns": raw_headers,
            "encoding": encoding,
            "logical_source_fields": field_sources,
            "inflow_blank_count": sum(r["inflow_reported_value"] is None for r in year_records),
            "inflow_zero_count": sum(r["inflow_reported_value"] == 0 for r in year_records if r["inflow_reported_value"] is not None),
            "discharge_blank_count": sum(r["discharge_reported_value"] is None for r in year_records),
            "discharge_zero_count": sum(r["discharge_reported_value"] == 0 for r in year_records if r["discharge_reported_value"] is not None),
            "treated_volume_blank_count": sum(r["treated_volume_reported_value"] is None for r in year_records),
            "discharge_semantics": discharge_semantics,
            "flow_unit_status": unit_status,
        }

        source_rows.append({
            "year": year,
            "reference_date": f"{year}-12-31",
            "registration_date": SOURCE_META[year]["registration_date"],
            "retrieval_date": "2026-08-11",
            "agency": "한국환경공단",
            "dataset_name": "한국환경공단_공공하수처리시설 현황",
            "dataset_page_url": DATASET_PAGE,
            "public_data_detail_pk": SOURCE_META[year]["detail_pk"],
            "attachment_id": SOURCE_META[year]["attachment_id"],
            "download_url": source_download_url(year),
            "raw_filename": path.name,
            "raw_path": str(path.relative_to(ROOT)),
            "bytes": path.stat().st_size,
            "sha256": actual_hash,
            "portal_declared_extension": "CSV",
            "http_content_type": "application/octet-stream; charset=UTF-8",
            "local_mime": "text/csv",
            "encoding": encoding,
            "csv_parse_status": "PASS",
            "national_row_count": len(rows),
            "column_count": len(raw_headers),
            "license": "이용허락범위 제한 없음",
            "vintage": f"annual_reference_date_{year}-12-31_released_{SOURCE_META[year]['registration_date']}",
        })

    normalized.sort(key=lambda r: (int(r["year"]), str(r["facility_id"])))
    return normalized, source_rows, per_year


def mapping_audit(normalized: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in normalized:
        grouped[str(row["facility_id"])].append(row)
    rows: list[dict[str, Any]] = []
    for canonical, records in sorted(grouped.items()):
        years = sorted({int(r["year"]) for r in records})
        aliases = sorted({str(r["facility_name_raw"]) for r in records})
        districts = sorted({str(r["facility_location_district"]) for r in records})
        rows.append({
            "facility_id": canonical,
            "facility_label": CANONICAL_LABELS[canonical],
            "raw_aliases": " | ".join(aliases),
            "first_year": min(years),
            "last_year": max(years),
            "observed_years": "|".join(map(str, years)),
            "observed_year_count": len(years),
            "facility_location_districts_observed": "|".join(districts),
            "facility_location_only_not_service_area": "true",
            "official_facility_listing_source_url": POHANG_FACILITY_PAGE,
            "official_service_area_search_source_url": POHANG_MASTER_PLAN_NOTICE,
            "official_evidence_summary": (
                "포항시 공식 페이지는 주요 처리시설의 처리용량·수혜인구를 제시하지만 남구·북구별 시설 서비스 fraction은 제시하지 않음; "
                "공식 민간투자 공고는 2012·2020 하수도정비기본계획을 기간 제한 현장 열람자료로만 안내함; "
                "한국환경공단 연파일의 소재지는 시설 위치일 뿐 하수 발생 서비스권역이 아님"
            ),
            "service_fraction_south": "",
            "service_fraction_north": "",
            "fraction_sum": "",
            "mapping_gate": "FAIL",
            "mapping_failure_reason": "official_facility_by_gu_service_fraction_not_publicly_available",
            "forbidden_facility_location_shortcut_applied": "false",
            "candidate_share_computed": "false",
        })
    return rows


def git_output(*args: str) -> str:
    result = subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True)
    return result.stdout.strip()


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    normalized, source_rows, per_year = ingest()
    mapping_rows = mapping_audit(normalized)

    normalized_columns = [
        "year", "reference_date", "facility_id", "facility_label", "facility_name_raw",
        "province", "municipality", "admin_area", "facility_location",
        "facility_location_district", "facility_location_only_not_service_area",
        "capacity_source_field", "capacity_raw", "capacity_reported_value",
        "inflow_source_field", "inflow_raw", "inflow_reported_value", "inflow_is_blank", "inflow_is_zero",
        "discharge_source_field", "discharge_raw", "discharge_reported_value", "discharge_is_blank", "discharge_is_zero",
        "treated_volume_source_field", "treated_volume_raw", "treated_volume_reported_value",
        "discharge_semantics", "flow_unit_status", "operation_start_date_raw", "operator_raw", "contractor_raw",
        "crosswalk_status", "service_fraction_south", "service_fraction_north", "service_fraction_source",
        "service_mapping_status", "candidate_share_computed", "raw_filename", "raw_sha256",
    ]
    mapping_columns = [
        "facility_id", "facility_label", "raw_aliases", "first_year", "last_year", "observed_years",
        "observed_year_count", "facility_location_districts_observed", "facility_location_only_not_service_area",
        "official_facility_listing_source_url", "official_service_area_search_source_url", "official_evidence_summary",
        "service_fraction_south", "service_fraction_north", "fraction_sum", "mapping_gate", "mapping_failure_reason",
        "forbidden_facility_location_shortcut_applied", "candidate_share_computed",
    ]
    source_columns = [
        "year", "reference_date", "registration_date", "retrieval_date", "agency", "dataset_name",
        "dataset_page_url", "public_data_detail_pk", "attachment_id", "download_url", "raw_filename", "raw_path",
        "bytes", "sha256", "portal_declared_extension", "http_content_type", "local_mime", "encoding",
        "csv_parse_status", "national_row_count", "column_count", "license", "vintage",
    ]

    normalized_path = OUT / "normalized_facility_year.csv"
    mapping_path = OUT / "mapping_audit.csv"
    source_path = OUT / "source_audit.csv"
    write_csv(normalized_path, normalized, normalized_columns)
    write_csv(mapping_path, mapping_rows, mapping_columns)
    write_csv(source_path, source_rows, source_columns)

    baseline_path = ROOT / "data/processed/phase279_pohang_gu_sales_full_nested_cv/phase279_gu_sales_cv_detail.csv"
    verifier_path = ROOT / "scripts/verify_phase286_pohang_f37_data_ingestion.py"
    guarded_hashes = {
        relative: sha256(ROOT / relative)
        for relative in GUARDED_FINAL_FILES
        if (ROOT / relative).exists()
    }
    dirty_entries = git_output("status", "--short").splitlines()
    semantic_payload = {
        "source_audit_sha256": sha256(source_path),
        "normalized_facility_year_sha256": sha256(normalized_path),
        "mapping_audit_sha256": sha256(mapping_path),
        "mapping_gate": "FAIL",
        "decision": "data_unavailable_for_candidate_mapping",
        "wired_to_final_cube": False,
    }
    semantic_hash = hashlib.sha256(
        json.dumps(semantic_payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    manifest = {
        "phase": 286,
        "lane": "F37",
        "mode": "data_availability_audit_with_discovery_only_if_mapping_passes",
        "preregistration": {
            "path": str(PREREG.relative_to(ROOT)),
            "sha256": sha256(PREREG),
            "frozen_at": "2026-08-11T10:02:04+09:00",
        },
        "council_decision": {"path": str(COUNCIL.relative_to(ROOT)), "sha256": sha256(COUNCIL)},
        "git": {
            "preregistered_head": "c49329b4ac904f1c182aa911654bebbcc2782d3a",
            "execution_head": git_output("rev-parse", "HEAD"),
            "dirty_worktree": bool(dirty_entries),
            "dirty_worktree_warning": "Existing and Phase286 changes may be present; hashes, not worktree cleanliness, are authoritative.",
            "dirty_entry_count": len(dirty_entries),
            "dirty_entries": dirty_entries,
        },
        "scripts": {
            str(Path(__file__).resolve().relative_to(ROOT)): sha256(Path(__file__).resolve()),
            str(verifier_path.relative_to(ROOT)): sha256(verifier_path),
        },
        "baseline_actual_artifact": {
            "path": str(baseline_path.relative_to(ROOT)),
            "sha256": sha256(baseline_path),
            "known_discovery_actual_years": [2024],
            "independent_holdout_count": 0,
        },
        "raw_sources": source_rows,
        "facility_year_audit": {
            "year_coverage": list(range(2015, 2025)),
            "normalized_row_count": len(normalized),
            "unique_facility_count": len({r["facility_id"] for r in normalized}),
            "per_year": per_year,
            "negative_value_count": sum(
                value is not None and value < 0
                for row in normalized
                for value in (row["capacity_reported_value"], row["inflow_reported_value"], row["discharge_reported_value"])
            ),
        },
        "mapping": {
            "gate": "FAIL",
            "facility_count": len(mapping_rows),
            "official_service_fraction_available": False,
            "facility_location_shortcut_forbidden": True,
            "facility_location_shortcut_applied": False,
            "candidate_share_computed": False,
            "reason": "official_facility_by_gu_service_fraction_not_publicly_available",
            "official_facility_page": POHANG_FACILITY_PAGE,
            "official_master_plan_notice": POHANG_MASTER_PLAN_NOTICE,
        },
        "candidate_ids": ["P1_service_area_weighted_inflow_share", "P2_service_area_weighted_discharge_share"],
        "candidate_outputs_created": False,
        "discovery_ids": ["pohang_2024_F37_sales_share_already_opened"],
        "holdout_ids": [],
        "independent_holdout_count": 0,
        "decision": "data_unavailable_for_candidate_mapping",
        "secondary_decision": "data_unavailable_for_independent_validation",
        "limitations": [
            "No official facility-by-Nam-gu/Buk-gu service fraction was publicly available; no P1/P2 share was computed.",
            "Facility location is not a service area and was retained only for audit.",
            "The 2015-2016 raw schemas report treated volume rather than an explicitly named discharge field.",
            "Flow units are explicit in the 2018 raw headers but not explicit in most other annual raw headers.",
            "The 2015-2024 facility activity series is an F37 sales proxy history, not ten sales holdouts.",
            "Independent same-definition F37 gu sales actual count remains zero.",
        ],
        "outputs": {
            "source_audit": {"path": str(source_path.relative_to(ROOT)), "sha256": sha256(source_path), "rows": len(source_rows)},
            "normalized_facility_year": {"path": str(normalized_path.relative_to(ROOT)), "sha256": sha256(normalized_path), "rows": len(normalized)},
            "mapping_audit": {"path": str(mapping_path.relative_to(ROOT)), "sha256": sha256(mapping_path), "rows": len(mapping_rows)},
        },
        "semantic_output": {"payload": semantic_payload, "sha256": semantic_hash},
        "execution_metadata": {"executed_at": datetime.now(KST).isoformat(timespec="seconds"), "retrieval_date": "2026-08-11"},
        "guarded_final_artifact_hashes": guarded_hashes,
        "wired_to_final_cube": False,
    }
    manifest_path = OUT / "execution_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        "phase286 F37 ingestion: PASS "
        f"raw_years=10 pohang_facility_years={len(normalized)} mapping_gate=FAIL "
        "candidate_share=not_computed wired_to_final_cube=false"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
