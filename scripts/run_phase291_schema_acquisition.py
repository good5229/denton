#!/usr/bin/env python3
"""Acquire and audit Phase291 current-price parent/child schemas.

This is deliberately separate from the eventual benchmark runner.  It may read
official target levels solely to test accounting closure, but it never fits a
model, creates a prediction, or computes a performance metric.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import math
import os
import re
import ssl
import tempfile
import urllib.parse
import urllib.request
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
RAW_ROOT = ROOT / "data" / "raw" / "phase291_schema_acquisition"
OUT = ROOT / "data" / "processed"
REPORT = ROOT / "reports" / "pohang_phase291_additivity_schema_audit.md"
DATA_ENDPOINT = "https://kosis.kr/openapi/Param/statisticsParameterData.do"
META_ENDPOINT = "https://kosis.kr/statHtml/statHtmlContent.do"
USER_AGENT = "denton-phase291-schema-audit/1.0"


@dataclass(frozen=True)
class Route:
    route_order: int
    source_id: str
    physical_family_id: str
    org_id: str
    table_id: str
    item_id: str
    item_label: str
    start_year: int
    end_year: int
    expected_parent_name: str
    expected_child_count: int
    known_boundary_blocks: dict[int, str]


ROUTES = (
    Route(
        1,
        "S_GB37",
        "PF_GB_GRDP_CURRENT_SNAPSHOT",
        "216",
        "DT_GRDP202037_02",
        "A3",
        "지역내총부가가치(명목)",
        2020,
        2023,
        "경상북도",
        23,
        {2023: "UNRESOLVED_GUNWI_TRANSFER_EFFECTIVE_2023"},
    ),
    Route(
        2,
        "S_JN36",
        "PF_JN_GRDP_CURRENT_SNAPSHOT",
        "215",
        "DT_2020Y36GRDP2",
        "T03",
        "지역내총부가가치(명목)",
        2005,
        2023,
        "전라남도",
        22,
        {year: "LONG_PANEL_BOUNDARY_BRIDGE_NOT_MATERIALIZED" for year in range(2005, 2020)},
    ),
    Route(
        3,
        "S_CB33",
        "PF_CB_GRDP_CURRENT_SNAPSHOT",
        "212",
        "DT_2020Y33GRDP2",
        "T03",
        "지역내총부가가치(명목)",
        2000,
        2023,
        "충청북도",
        12,
        {year: "CHEONGJU_CHEONGWON_BOUNDARY_BRIDGE_NOT_MATERIALIZED" for year in range(2000, 2020)},
    ),
)


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_api_key() -> str:
    env = dict(os.environ)
    env_path = ROOT / ".env"
    if env_path.exists():
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            env.setdefault(key.strip(), value.strip().strip('"').strip("'"))
    for key in ("KOSIS_API_KEY", "KOSIS_KEY", "KOSIS_OPENAPI_KEY", "API_KEY"):
        if env.get(key):
            return env[key]
    raise RuntimeError("KOSIS API key is not configured")


def redacted_params(params: dict[str, str]) -> dict[str, str]:
    return {key: ("<REDACTED>" if key.lower() == "apikey" else value) for key, value in sorted(params.items())}


def exclusive_atomic_write(path: Path, payload: bytes) -> str:
    """Create path atomically; an existing byte-identical receipt is reusable."""
    path.parent.mkdir(parents=True, exist_ok=True)
    digest = sha256_bytes(payload)
    if path.exists():
        if sha256_path(path) != digest:
            raise RuntimeError(f"refusing to overwrite nonidentical Phase291 raw file: {path}")
        return digest
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(temp_name, path)
        except FileExistsError:
            if sha256_path(path) != digest:
                raise RuntimeError(f"concurrent nonidentical Phase291 raw file: {path}")
        finally:
            Path(temp_name).unlink(missing_ok=True)
    except Exception:
        Path(temp_name).unlink(missing_ok=True)
        raise
    return digest


def fetch_raw(endpoint: str, params: dict[str, str], body_path: Path, receipt_path: Path) -> dict[str, Any]:
    """Fetch raw provider bytes once, or validate and reuse a prior immutable receipt."""
    public = redacted_params(params)
    request_hash = sha256_bytes(canonical_json({"endpoint": endpoint, "params": public}))
    if body_path.exists() and receipt_path.exists():
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        if receipt.get("request_semantic_sha256") != request_hash:
            raise RuntimeError(f"request receipt mismatch: {receipt_path}")
        if receipt.get("raw_sha256") != sha256_path(body_path):
            raise RuntimeError(f"raw receipt hash mismatch: {body_path}")
        return receipt

    started = now_utc()
    query = urllib.parse.urlencode(params)
    request = urllib.request.Request(f"{endpoint}?{query}", headers={"User-Agent": USER_AGENT})
    context = None
    try:
        import certifi  # type: ignore

        context = ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        context = ssl.create_default_context()
    try:
        with urllib.request.urlopen(request, timeout=180, context=context) as response:
            body = response.read()
            headers = {key.lower(): value for key, value in response.headers.items()}
            status = int(getattr(response, "status", 200))
    except Exception as exc:
        # Do not serialize exception text: some urllib errors echo the secret URL.
        raise RuntimeError(f"KOSIS acquisition failed ({type(exc).__name__})") from exc
    raw_hash = exclusive_atomic_write(body_path, body)
    receipt = {
        "endpoint": endpoint,
        "http_method": "GET",
        "params": public,
        "request_semantic_sha256": request_hash,
        "requested_at_utc": started,
        "completed_at_utc": now_utc(),
        "http_status": status,
        "content_type": headers.get("content-type", ""),
        "content_length_header": headers.get("content-length", ""),
        "etag": headers.get("etag", ""),
        "last_modified": headers.get("last-modified", ""),
        "raw_path": str(body_path.relative_to(ROOT)),
        "raw_bytes": len(body),
        "raw_sha256": raw_hash,
        "api_key_persisted": False,
    }
    exclusive_atomic_write(receipt_path, json.dumps(receipt, ensure_ascii=False, indent=2).encode("utf-8"))
    return receipt


def extract_metadata(payload: bytes) -> dict[str, Any]:
    text = payload.decode("utf-8", errors="replace")
    match = re.search(r"var\s+g_jsonStatInfo\s*=\s*'(.+?)';", text, re.S)
    if not match:
        raise RuntimeError("g_jsonStatInfo not found")
    return json.loads(html.unescape(match.group(1)))


def metadata_dimensions(info: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    classes = info.get("classInfoList") or []
    if len(classes) != 2:
        raise RuntimeError(f"expected two class dimensions, got {len(classes)}")
    geography = list(classes[0].get("itmList") or [])
    activity = list(classes[1].get("itmList") or [])
    return geography, activity


BASE_SYMBOLS = {
    "": "BLANK_UNKNOWN",
    "-": "DASH_MISSING",
    "－": "DASH_MISSING",
    "...": "ELLIPSIS_UNKNOWN",
    "…": "ELLIPSIS_UNKNOWN",
    "X": "X_SUPPRESSED",
    "x": "X_SUPPRESSED",
}
NUMERIC_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$")


def lexical_dt_status(raw: Any) -> tuple[str, tuple[str, ...], float | None]:
    text = "" if raw is None else str(raw).strip()
    modifiers: list[str] = []
    if text.startswith("▽"):
        modifiers.append("TRIANGLE_BREAK")
        text = text[1:].strip()
    if text and text[-1:].lower() in {"e", "p"}:
        modifiers.append("E_ESTIMATE" if text[-1:].lower() == "e" else "P_PROVISIONAL")
        text = text[:-1].strip()
    if text in BASE_SYMBOLS:
        return BASE_SYMBOLS[text], tuple(modifiers), None
    numeric_text = text.replace(",", "")
    if not NUMERIC_RE.fullmatch(numeric_text):
        return "NONFINITE_OR_PARSE_ERROR", tuple(modifiers), None
    value = float(numeric_text)
    if not math.isfinite(value):
        return "NONFINITE_OR_PARSE_ERROR", tuple(modifiers), None
    return ("PROVIDER_LITERAL_ZERO" if value == 0 else "NUMERIC_OBSERVED"), tuple(modifiers), value


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def key_hash(values: Iterable[Any]) -> str:
    return sha256_bytes(canonical_json(sorted(values)))


def parse_data(payload: bytes) -> list[dict[str, Any]]:
    data = json.loads(payload.decode("utf-8-sig"))
    if isinstance(data, dict) and data.get("err"):
        raise RuntimeError(f"KOSIS provider error {data.get('err')}")
    if not isinstance(data, list):
        raise RuntimeError("KOSIS response is not a row list")
    return data


def audit_route(route: Route, info: dict[str, Any], rows: list[dict[str, Any]]) -> dict[str, Any]:
    geography, activities = metadata_dimensions(info)
    geo_pairs = [(str(item.get("itmId")), str(item.get("scrKor"))) for item in geography]
    activity_pairs = [(str(item.get("itmId")), str(item.get("scrKor"))) for item in activities]
    parent_candidates = [pair for pair in geo_pairs if pair[1] == route.expected_parent_name]
    if len(parent_candidates) != 1:
        raise RuntimeError("explicit parent metadata key is not unique")
    parent_code = parent_candidates[0][0]
    children = [pair for pair in geo_pairs if pair[0] != parent_code]
    expected_child_codes = {code for code, _ in children}
    expected_geo_codes = expected_child_codes | {parent_code}
    expected_activity_codes = {code for code, _ in activity_pairs}
    item_rows = [row for row in (info.get("itemInfo") or {}).get("itmList", []) if str(row.get("itmId")) == route.item_id]
    item_ok = len(item_rows) == 1 and str(item_rows[0].get("scrKor")) == route.item_label
    unit_ok = str(info.get("unitNm") or "") == "백만원"

    grouped: dict[tuple[int, str], list[dict[str, Any]]] = defaultdict(list)
    schema_errors: list[str] = []
    returned_years: set[int] = set()
    for row in rows:
        try:
            year = int(str(row.get("PRD_DE")))
        except ValueError:
            schema_errors.append("INVALID_YEAR")
            continue
        returned_years.add(year)
        if year < route.start_year or year > route.end_year:
            schema_errors.append("UNEXPECTED_YEAR")
        if str(row.get("ORG_ID")) != route.org_id or str(row.get("TBL_ID")) != route.table_id:
            schema_errors.append("SOURCE_ID_MISMATCH")
        if str(row.get("ITM_ID")) != route.item_id:
            schema_errors.append("ITEM_ID_MISMATCH")
        if str(row.get("UNIT_NM")) != "백만원":
            schema_errors.append("UNIT_MISMATCH")
        if str(row.get("C1")) not in expected_geo_codes:
            schema_errors.append("UNEXPECTED_GEOGRAPHY_KEY")
        if str(row.get("C2")) not in expected_activity_codes:
            schema_errors.append("UNEXPECTED_ACTIVITY_KEY")
        grouped[(year, str(row.get("C2")))].append(row)
    if returned_years != set(range(route.start_year, route.end_year + 1)):
        schema_errors.append("RETURNED_YEAR_SET_MISMATCH")

    contracts: list[dict[str, Any]] = []
    status_counts: dict[str, int] = defaultdict(int)
    modifier_counts: dict[str, int] = defaultdict(int)
    for year in range(route.start_year, route.end_year + 1):
        for activity_code, activity_name in activity_pairs:
            block_rows = grouped.get((year, activity_code), [])
            by_geo: dict[str, list[dict[str, Any]]] = defaultdict(list)
            for row in block_rows:
                by_geo[str(row.get("C1"))].append(row)
            observed_codes = set(by_geo)
            duplicate_count = sum(max(0, len(items) - 1) for items in by_geo.values())
            missing_children = expected_child_codes - observed_codes
            unexpected = observed_codes - expected_child_codes - {parent_code}
            statuses: list[str] = []
            values: dict[str, float] = {}
            for code, code_rows in by_geo.items():
                if len(code_rows) != 1:
                    continue
                status, modifiers, value = lexical_dt_status(code_rows[0].get("DT"))
                statuses.append(status)
                status_counts[status] += 1
                for modifier in modifiers:
                    modifier_counts[modifier] += 1
                if value is not None:
                    values[code] = value
            nonnumeric_count = sum(status not in {"NUMERIC_OBSERVED", "PROVIDER_LITERAL_ZERO"} for status in statuses)
            boundary_reason = route.known_boundary_blocks.get(year, "")
            crosswalk_status = "UNRESOLVED" if boundary_reason else "PASS_TABLE_LOCAL_YEAR_KEY"
            complete = (
                parent_code in observed_codes
                and not missing_children
                and not unexpected
                and duplicate_count == 0
                and len(observed_codes) == len(expected_child_codes) + 1
            )
            closure_error: float | None = None
            closure_tolerance = 0.5 * len(expected_child_codes) + 1e-9
            closure_pass = False
            if complete and nonnumeric_count == 0 and all(code in values for code in expected_child_codes | {parent_code}):
                closure_error = values[parent_code] - sum(values[code] for code in expected_child_codes)
                closure_pass = abs(closure_error) <= closure_tolerance
            eligible = bool(
                item_ok
                and unit_ok
                and not schema_errors
                and complete
                and nonnumeric_count == 0
                and not boundary_reason
                and closure_pass
            )
            contracts.append(
                {
                    "source_id": route.source_id,
                    "reference_year": year,
                    "activity_code": activity_code,
                    "activity_name": activity_name,
                    "explicit_parent_code": parent_code,
                    "explicit_official_parent": parent_code in observed_codes and len(by_geo[parent_code]) == 1,
                    "expected_children_count": len(expected_child_codes),
                    "observed_children_count": len(observed_codes - {parent_code}),
                    "missing_children_count": len(missing_children),
                    "unexpected_children_count": len(unexpected),
                    "duplicate_key_count": duplicate_count,
                    "suppressed_or_unknown_count": nonnumeric_count,
                    "complete_official_children": complete,
                    "derived_complete_parent": False,
                    "other_unclassified_status": "OFFICIAL_ACTIVITY_MEMBER_ONLY",
                    "closure_error_million_krw": "" if closure_error is None else f"{closure_error:.12g}",
                    "closure_tolerance_million_krw": f"{closure_tolerance:.12g}",
                    "closure_pass": closure_pass,
                    "crosswalk_status": crosswalk_status,
                    "boundary_reason": boundary_reason,
                    "eligible_schema_block": eligible,
                }
            )

    eligible = [row for row in contracts if row["eligible_schema_block"]]
    per_year: dict[int, int] = defaultdict(int)
    for row in eligible:
        per_year[int(row["reference_year"])] += 1
    eligible_years = sorted(year for year, count in per_year.items() if count >= 5)
    eligible_unresolved = sum(row["crosswalk_status"] != "PASS_TABLE_LOCAL_YEAR_KEY" for row in eligible)
    coverage_pass = (
        len(eligible_years) >= 3
        and len(eligible) >= 30
        and all(per_year[year] >= 5 for year in eligible_years)
        and eligible_unresolved == 0
    )
    hard_fail_reasons: list[str] = []
    if not item_ok:
        hard_fail_reasons.append("ITEM_IDENTITY_FAIL")
    if not unit_ok:
        hard_fail_reasons.append("UNIT_FAIL")
    if len(children) != route.expected_child_count:
        hard_fail_reasons.append("DECLARED_CHILD_COUNT_FAIL")
    if schema_errors:
        hard_fail_reasons.append("ROW_SCHEMA_FAIL")
    if not coverage_pass:
        hard_fail_reasons.append("COVERAGE_GATE_FAIL")
    return {
        "route": route,
        "parent_code": parent_code,
        "children": children,
        "activities": activity_pairs,
        "contracts": contracts,
        "status_counts": dict(sorted(status_counts.items())),
        "modifier_counts": dict(sorted(modifier_counts.items())),
        "item_ok": item_ok,
        "unit_ok": unit_ok,
        "returned_years": sorted(returned_years),
        "row_count": len(rows),
        "eligible_block_count": len(eligible),
        "eligible_outer_years": eligible_years,
        "eligible_blocks_per_year": {str(year): per_year[year] for year in eligible_years},
        "eligible_crosswalk_unresolved_count": eligible_unresolved,
        "coverage_pass": coverage_pass,
        "hard_fail_reasons": hard_fail_reasons,
        "hard_fail": bool(hard_fail_reasons),
        "geography_key_hash": key_hash(geo_pairs),
        "activity_key_hash": key_hash(activity_pairs),
        "contract_key_hash": key_hash(
            (row["reference_year"], row["activity_code"], row["explicit_parent_code"])
            for row in contracts
        ),
    }


def acquire_route(route: Route, api_key: str) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    route_dir = RAW_ROOT / route.source_id
    meta_params = {"orgId": route.org_id, "tblId": route.table_id, "conn_path": "C1"}
    meta_receipt = fetch_raw(
        META_ENDPOINT,
        meta_params,
        route_dir / "metadata_statHtmlContent.html",
        route_dir / "metadata_receipt.json",
    )
    info = extract_metadata((route_dir / "metadata_statHtmlContent.html").read_bytes())
    params = {
        "method": "getList",
        "apiKey": api_key,
        "orgId": route.org_id,
        "tblId": route.table_id,
        "itmId": route.item_id,
        "prdSe": "Y",
        "startPrdDe": str(route.start_year),
        "endPrdDe": str(route.end_year),
        "format": "json",
        "jsonVD": "Y",
        "objL1": "ALL",
        "objL2": "ALL",
    }
    data_receipt = fetch_raw(
        DATA_ENDPOINT,
        params,
        route_dir / "current_price_response.json",
        route_dir / "data_receipt.json",
    )
    rows = parse_data((route_dir / "current_price_response.json").read_bytes())
    audit = audit_route(route, info, rows)
    return meta_receipt, data_receipt, audit


UPPER_FIELDS = [
    "route_order", "source_id", "physical_family_id", "org_id", "table_id", "item_code", "unit_code",
    "price_basis", "reference_period", "release_date", "revision_date", "latest_or_first_release",
    "raw_path", "raw_sha256", "raw_bytes", "row_count", "geography_key_hash", "activity_key_hash",
    "route_status", "hard_fail_reasons",
]
ADDITIVITY_FIELDS = [
    "source_id", "item_code", "unit_code", "price_basis", "seasonal_adjustment", "additivity_class",
    "additive_across_region", "additive_across_industry", "additive_across_time", "provider_method_note",
    "item_identity_pass", "unit_pass", "coverage_pass", "status_counts", "modifier_counts",
]
PARENT_FIELDS = [
    "source_id", "reference_year", "activity_code", "activity_name", "explicit_parent_code",
    "explicit_official_parent", "expected_children_count", "observed_children_count", "missing_children_count",
    "unexpected_children_count", "duplicate_key_count", "suppressed_or_unknown_count",
    "complete_official_children", "derived_complete_parent", "other_unclassified_status",
    "closure_error_million_krw", "closure_tolerance_million_krw", "closure_pass", "crosswalk_status",
    "boundary_reason", "eligible_schema_block",
]
GEO_FIELDS = [
    "source_id", "reference_year", "table_local_region_code", "region_name", "region_role",
    "parent_region_code", "mapping_type", "mapping_weight", "boundary_status", "boundary_reason",
    "valid_from", "valid_to", "crosswalk_resolved",
]
IND_FIELDS = [
    "source_id", "table_local_activity_code", "activity_name", "activity_role", "official_hierarchy_level",
    "crosswalk_type", "crosswalk_weight", "crosswalk_resolved", "industry_key_hash",
]
FEATURE_FIELDS = [
    "source_id", "feature_id", "physical_family_id", "reference_period", "release_date", "available_from",
    "vintage_class", "source_sha256", "geography_version", "industry_version", "target_derived",
    "sibling_complete", "cutoff_status", "feature_status",
]


def materialize(results: list[dict[str, Any]], attempted: list[str], stop_reason: str) -> dict[str, Any]:
    by_source = {result["audit"]["route"].source_id: result for result in results}
    upper: list[dict[str, Any]] = []
    additivity: list[dict[str, Any]] = []
    parent_rows: list[dict[str, Any]] = []
    geography_rows: list[dict[str, Any]] = []
    industry_rows: list[dict[str, Any]] = []
    feature_rows: list[dict[str, Any]] = []
    for route in ROUTES:
        result = by_source.get(route.source_id)
        if result is None:
            upper.append(
                {
                    "route_order": route.route_order,
                    "source_id": route.source_id,
                    "physical_family_id": route.physical_family_id,
                    "org_id": route.org_id,
                    "table_id": route.table_id,
                    "item_code": route.item_id,
                    "unit_code": "백만원",
                    "price_basis": "CURRENT_PRICE",
                    "reference_period": f"{route.start_year}-{route.end_year}",
                    "latest_or_first_release": "LATEST_CURRENT_SNAPSHOT",
                    "route_status": "NOT_ATTEMPTED_FIXED_FALLBACK_ORDER",
                    "hard_fail_reasons": "",
                }
            )
            continue
        audit = result["audit"]
        receipt = result["data_receipt"]
        route_status = "SCHEMA_GATE_PASS" if audit["coverage_pass"] else "HARD_FAIL_SCHEMA_GATE"
        upper.append(
            {
                "route_order": route.route_order,
                "source_id": route.source_id,
                "physical_family_id": route.physical_family_id,
                "org_id": route.org_id,
                "table_id": route.table_id,
                "item_code": route.item_id,
                "unit_code": "백만원",
                "price_basis": "CURRENT_PRICE",
                "reference_period": f"{route.start_year}-{route.end_year}",
                "release_date": "",
                "revision_date": "",
                "latest_or_first_release": "LATEST_CURRENT_SNAPSHOT",
                "raw_path": receipt["raw_path"],
                "raw_sha256": receipt["raw_sha256"],
                "raw_bytes": receipt["raw_bytes"],
                "row_count": audit["row_count"],
                "geography_key_hash": audit["geography_key_hash"],
                "activity_key_hash": audit["activity_key_hash"],
                "route_status": route_status,
                "hard_fail_reasons": "|".join(audit["hard_fail_reasons"]),
            }
        )
        additivity.append(
            {
                "source_id": route.source_id,
                "item_code": route.item_id,
                "unit_code": "백만원",
                "price_basis": "CURRENT_PRICE",
                "seasonal_adjustment": "NOT_APPLICABLE_ANNUAL",
                "additivity_class": "CURRENT_PRICE_ADDITIVE_COMPLETE_BLOCK" if audit["coverage_pass"] else "CURRENT_PRICE_ADDITIVE_SCHEMA_CANDIDATE",
                "additive_across_region": "CONDITIONAL_COMPLETE_BLOCK_ONLY",
                "additive_across_industry": "CONDITIONAL_COMPLETE_BLOCK_ONLY",
                "additive_across_time": False,
                "provider_method_note": "current/latest provider snapshot; closure is audited per parent-year-activity",
                "item_identity_pass": audit["item_ok"],
                "unit_pass": audit["unit_ok"],
                "coverage_pass": audit["coverage_pass"],
                "status_counts": json.dumps(audit["status_counts"], ensure_ascii=False, sort_keys=True),
                "modifier_counts": json.dumps(audit["modifier_counts"], ensure_ascii=False, sort_keys=True),
            }
        )
        parent_rows.extend(audit["contracts"])
        boundary_by_year = route.known_boundary_blocks
        for year in range(route.start_year, route.end_year + 1):
            boundary_reason = boundary_by_year.get(year, "")
            resolved = not boundary_reason
            geography_rows.append(
                {
                    "source_id": route.source_id,
                    "reference_year": year,
                    "table_local_region_code": audit["parent_code"],
                    "region_name": route.expected_parent_name,
                    "region_role": "EXPLICIT_PARENT",
                    "parent_region_code": "",
                    "mapping_type": "TABLE_LOCAL_OFFICIAL_PARENT",
                    "mapping_weight": 1,
                    "boundary_status": "PASS" if resolved else "UNRESOLVED",
                    "boundary_reason": boundary_reason,
                    "valid_from": f"{year}-01-01",
                    "valid_to": f"{year}-12-31",
                    "crosswalk_resolved": resolved,
                }
            )
            for child_code, child_name in audit["children"]:
                geography_rows.append(
                    {
                        "source_id": route.source_id,
                        "reference_year": year,
                        "table_local_region_code": child_code,
                        "region_name": child_name,
                        "region_role": "DIRECT_CHILD",
                        "parent_region_code": audit["parent_code"],
                        "mapping_type": "DIRECT_OFFICIAL_TABLE_CHILD",
                        "mapping_weight": 1,
                        "boundary_status": "PASS" if resolved else "UNRESOLVED",
                        "boundary_reason": boundary_reason,
                        "valid_from": f"{year}-01-01",
                        "valid_to": f"{year}-12-31",
                        "crosswalk_resolved": resolved,
                    }
                )
        for code, name in audit["activities"]:
            industry_rows.append(
                {
                    "source_id": route.source_id,
                    "table_local_activity_code": code,
                    "activity_name": name,
                    "activity_role": "EXPLICIT_TOTAL" if code in {"01", "U10"} else "OFFICIAL_BROAD_CHILD",
                    "official_hierarchy_level": "BROAD_ACTIVITY",
                    "crosswalk_type": "TABLE_LOCAL_IDENTITY",
                    "crosswalk_weight": 1,
                    "crosswalk_resolved": True,
                    "industry_key_hash": audit["activity_key_hash"],
                }
            )
        for feature_id, status in (
            ("region_type_code", "PASS_YEAR_VALID_TABLE_TYPE"),
            ("industry_family_code", "PASS_FIXED_OFFICIAL_ACTIVITY"),
            ("historical_population_share", "BLOCKED_EXACT_HISTORICAL_BYTES_AND_CUTOFF"),
            ("historical_establishment_share", "BLOCKED_RELEASE_LEDGER_AND_COMPLETE_CROSSWALK"),
            ("historical_employee_share", "BLOCKED_RELEASE_LEDGER_AND_COMPLETE_CROSSWALK"),
            ("lagged_child_share_1", "BLOCKED_FIRST_RELEASE_LEDGER"),
        ):
            feature_rows.append(
                {
                    "source_id": route.source_id,
                    "feature_id": feature_id,
                    "physical_family_id": "STATIC_SCHEMA" if status.startswith("PASS") else "UNRESOLVED",
                    "reference_period": f"{route.start_year}-{route.end_year}",
                    "release_date": "",
                    "available_from": "",
                    "vintage_class": "LATEST_REVISED_STRUCTURAL" if status.startswith("PASS") else "UNKNOWN_FAIL",
                    "source_sha256": "",
                    "geography_version": audit["geography_key_hash"],
                    "industry_version": audit["activity_key_hash"],
                    "target_derived": feature_id == "lagged_child_share_1",
                    "sibling_complete": False,
                    "cutoff_status": "NOT_APPLICABLE_STATIC" if status.startswith("PASS") else "BLOCKED",
                    "feature_status": status,
                }
            )

    paths = {
        "upper_panel": OUT / "phase291_upper_panel_registry.csv",
        "additivity": OUT / "phase291_additivity_registry.csv",
        "parent_child": OUT / "phase291_parent_child_contract.csv",
        "geography": OUT / "phase291_geography_crosswalk.csv",
        "industry": OUT / "phase291_industry_crosswalk.csv",
        "feature": OUT / "phase291_feature_availability.csv",
    }
    write_csv(paths["upper_panel"], upper, UPPER_FIELDS)
    write_csv(paths["additivity"], additivity, ADDITIVITY_FIELDS)
    write_csv(paths["parent_child"], parent_rows, PARENT_FIELDS)
    write_csv(paths["geography"], geography_rows, GEO_FIELDS)
    write_csv(paths["industry"], industry_rows, IND_FIELDS)
    write_csv(paths["feature"], feature_rows, FEATURE_FIELDS)

    selected = next((result for result in results if result["audit"]["coverage_pass"]), None)
    manifest = {
        "phase": 291,
        "stage": "CHECKPOINT1_SCHEMA_ACQUISITION",
        "created_at_utc": now_utc(),
        "fixed_route_order": [route.source_id for route in ROUTES],
        "attempted_routes": attempted,
        "stop_reason": stop_reason,
        "selected_schema_route_pending_sol_lock": None if selected is None else selected["audit"]["route"].source_id,
        "numeric_model_opened": False,
        "prediction_created": False,
        "performance_metric_computed": False,
        "raw_actual_access_scope": "ACCOUNTING_CLOSURE_ONLY",
        "routes": [
            {
                "source_id": result["audit"]["route"].source_id,
                "row_count": result["audit"]["row_count"],
                "status_counts": result["audit"]["status_counts"],
                "eligible_block_count": result["audit"]["eligible_block_count"],
                "eligible_outer_years": result["audit"]["eligible_outer_years"],
                "eligible_blocks_per_year": result["audit"]["eligible_blocks_per_year"],
                "coverage_pass": result["audit"]["coverage_pass"],
                "hard_fail_reasons": result["audit"]["hard_fail_reasons"],
                "data_raw_sha256": result["data_receipt"]["raw_sha256"],
                "metadata_raw_sha256": result["meta_receipt"]["raw_sha256"],
                "contract_key_hash": result["audit"]["contract_key_hash"],
            }
            for result in results
        ],
        "outputs": {
            str(path.relative_to(ROOT)): {
                "sha256": sha256_path(path),
                "row_count": len(rows),
                "columns": fields,
            }
            for path, rows, fields in (
                (paths["upper_panel"], upper, UPPER_FIELDS),
                (paths["additivity"], additivity, ADDITIVITY_FIELDS),
                (paths["parent_child"], parent_rows, PARENT_FIELDS),
                (paths["geography"], geography_rows, GEO_FIELDS),
                (paths["industry"], industry_rows, IND_FIELDS),
                (paths["feature"], feature_rows, FEATURE_FIELDS),
            )
        },
    }
    manifest_path = OUT / "phase291_schema_acquisition_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    report_lines = [
        "# 포항 Phase291 Checkpoint 1 가산성·스키마 감사",
        "",
        f"- 고정 route 순서: `{' → '.join(route.source_id for route in ROUTES)}`",
        f"- 실제 시도 route: `{', '.join(attempted)}`",
        f"- 중단 사유: `{stop_reason}`",
        f"- Sol lock 전 schema 후보: `{manifest['selected_schema_route_pending_sol_lock'] or 'NONE'}`",
        "- 모델·예측·성능 metric: `0 / 0 / 0`",
        "- actual 접근 범위: parent-child accounting closure 감사에만 제한",
        "",
        "## Route gate",
        "",
        "| route | raw rows | lexical status | eligible blocks | eligible outer | coverage | hard fail |",
        "| --- | ---: | --- | ---: | --- | --- | --- |",
    ]
    for result in results:
        audit = result["audit"]
        report_lines.append(
            f"| {audit['route'].source_id} | {audit['row_count']} | "
            f"`{json.dumps(audit['status_counts'], ensure_ascii=False, sort_keys=True)}` | "
            f"{audit['eligible_block_count']} | `{audit['eligible_outer_years']}` | "
            f"{'PASS' if audit['coverage_pass'] else 'FAIL'} | `{'|'.join(audit['hard_fail_reasons']) or 'NONE'}` |"
        )
    report_lines += [
        "",
        "## 해석 제한",
        "",
        "이 결과는 current/latest provider snapshot의 schema·기호·closure·coverage 판정이다. "
        "First-release vintage, feature cutoff, 모델 성능 또는 최종 포항 EMD 개선을 주장하지 않는다.",
        "Reconciliation, residual 복원, suppression의 0 대체는 수행하지 않았다.",
    ]
    REPORT.write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    manifest["report"] = {"path": str(REPORT.relative_to(ROOT)), "sha256": sha256_path(REPORT)}
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def run() -> dict[str, Any]:
    api_key = load_api_key()
    results: list[dict[str, Any]] = []
    attempted: list[str] = []
    stop_reason = "ALL_FIXED_ROUTES_HARD_FAILED"
    for route in ROUTES:
        attempted.append(route.source_id)
        meta_receipt, data_receipt, audit = acquire_route(route, api_key)
        results.append({"meta_receipt": meta_receipt, "data_receipt": data_receipt, "audit": audit})
        if audit["coverage_pass"]:
            stop_reason = f"{route.source_id}_SCHEMA_GATE_PASS_STOP_BEFORE_FALLBACK"
            break
    return materialize(results, attempted, stop_reason)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.parse_args()
    manifest = run()
    print(json.dumps({
        "attempted_routes": manifest["attempted_routes"],
        "stop_reason": manifest["stop_reason"],
        "selected_schema_route_pending_sol_lock": manifest["selected_schema_route_pending_sol_lock"],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
