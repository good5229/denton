#!/usr/bin/env python3
"""Phase287 BuildingHUB complete-current retrieval and integrity audit.

This module is deliberately independent of the legacy Phase52 collector.  It
preserves response bytes, paginates from response evidence rather than the
requested size, and never treats a current retrieval as a historical vintage.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import platform
import random
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence


ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = "https://apis.data.go.kr/1613000/ArchPmsHubService/getApBasisOulnInfo"
RAW_ROOT = ROOT / "data" / "raw" / "phase287_buildinghub"
PROCESSED = ROOT / "data" / "processed"
RUN_META = PROCESSED / "phase287_buildinghub" / "execution_manifest.json"
PAGE_MANIFEST = PROCESSED / "phase287_buildinghub_manifest.csv"
COVERAGE_AUDIT = PROCESSED / "phase287_buildinghub_coverage_audit.csv"
REPORT = ROOT / "reports" / "phase287_buildinghub_complete_reingestion.md"
UNIVERSE_PATH = PROCESSED / "buildinghub_legal_dong_request_universe.csv"

COLLECTION_LABEL = "current_retrieval_with_consistency_checks"
EVENT_LABEL = "current_snapshot_retrospective_reconstruction"
PK_FIELD = "mgmPmsrgstPk"
REQUIRED_FIELDS = frozenset({PK_FIELD, "sigunguCd", "bjdongCd"})
TRANSIENT_RESULT_CODES = frozenset({"01", "04", "05", "22", "23"})
SUCCESS_RESULT_CODES = frozenset({"00", "0", "NORMAL_CODE"})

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

# Exact operational paths named by the Phase286 guard plus explicit legacy and
# Phase279/285 lineages named by the Phase287 Sol/A protection boundary.
PROTECTED_PATHS = (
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
    "scripts/run_partial_statistics_phase52_building_permit_events.py",
    "scripts/verify_partial_statistics_phase52_building_permit_events.py",
    "reports/partial_statistics_estimation_phase52_building_permit_events.md",
    "data/raw/phase52_building_permit_events",
    "data/processed/partial_stats_phase52_building_permit_events_goyang_pohang.csv",
    "data/processed/partial_stats_phase52_building_permit_legal_dong_monthly.csv",
    "data/processed/partial_stats_phase52_building_permit_collection_manifest.csv",
    "data/processed/partial_stats_phase52_status.json",
    "scripts/run_phase279_pohang_gu_sales_full_nested_cv.py",
    "reports/partial_statistics_estimation_phase279_pohang_gu_sales_full_nested_cv.md",
    "data/processed/phase279_pohang_gu_sales_full_nested_cv",
    "scripts/run_phase285_pohang_historical_backtest_source_and_family_gate.py",
    "scripts/verify_phase285_pohang_historical_backtest_source_and_family_gate.py",
    "reports/partial_statistics_estimation_phase285_pohang_historical_backtest_source_and_family_gate.md",
    "data/processed/phase285_pohang_historical_backtest_source_and_family_gate",
)

PAGE_COLUMNS = (
    "run_id", "partition_id", "partition_kind", "support_status", "canonical_query",
    "canonical_query_hash", "universe_hash", "source_version", "requested_page_no",
    "response_page_no", "requested_num_rows", "response_num_rows", "response_total_count",
    "actual_items_count", "received_raw_rows_cumulative", "nonempty_pk_count_page",
    "unique_pk_count_page", "first_pk", "last_pk", "page_pk_set_hash", "raw_sha256",
    "raw_path", "schema_fingerprint", "schema_status", "http_status", "result_code",
    "result_message", "content_type", "retrieval_started_at", "retrieval_ended_at",
    "retry_count", "elapsed_seconds", "terminal_status",
)

COVERAGE_COLUMNS = (
    "record_type", "partition_id", "partition_kind", "sigungu_cd", "bjdong_cd",
    "support_status", "collection_status", "stable_total_count", "received_raw_rows",
    "nonempty_pk_count", "unique_pk_count", "missing_pk_count", "exact_duplicate_rows",
    "cross_page_duplicate_rows", "conflicting_same_pk_rows", "unique_gt_total",
    "early_empty", "repeated_page", "nonprogress_page", "page_gap", "schema_status",
    "reprobe_status", "left_partition", "right_partition", "overlap_count",
    "left_only_count", "right_only_count", "unexplained_difference_count", "notes",
)


class CollectionError(RuntimeError):
    """Fail-closed collection error with a stable machine-readable code."""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


@dataclass(frozen=True)
class HTTPResult:
    status: int
    content_type: str
    body: bytes
    started_at: str = ""
    ended_at: str = ""
    elapsed_seconds: float = 0.0


@dataclass
class PageRecord:
    page_no: int
    response_page_no: int
    requested_num_rows: int
    response_num_rows: int
    total_count: int
    items: list[dict[str, Any]]
    raw_bytes: bytes
    raw_sha256: str
    page_pk_set_hash: str
    first_pk: str
    last_pk: str
    schema_fingerprint: str
    schema_status: str
    http_status: int
    result_code: str
    result_message: str
    content_type: str
    started_at: str
    ended_at: str
    retries: int
    elapsed_seconds: float
    raw_path: str = ""


@dataclass
class PartitionResult:
    partition_id: str
    partition_kind: str
    query: dict[str, Any]
    canonical_query: str
    canonical_query_hash: str
    pages: list[PageRecord] = field(default_factory=list)
    support_status: str = "SUPPORTED"
    status: str = "RUNNING"
    stable_total_count: int = 0
    received_raw_rows: int = 0
    nonempty_pk_count: int = 0
    unique_pk_count: int = 0
    missing_pk_count: int = 0
    exact_duplicate_rows: int = 0
    cross_page_duplicate_rows: int = 0
    conflicting_same_pk_rows: int = 0
    unique_gt_total: bool = False
    early_empty: bool = False
    repeated_page: bool = False
    nonprogress_page: bool = False
    page_gap: bool = False
    schema_status: str = "UNCHANGED"
    reprobe_status: str = "NOT_RUN"
    error_code: str = ""
    error_message: str = ""
    pk_set: set[str] = field(default_factory=set, repr=False)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def path_digest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"status": "MISSING", "sha256": "", "files": 0}
    if path.is_file():
        return {"status": "PRESENT", "sha256": sha256_file(path), "files": 1}
    entries = []
    for child in sorted(p for p in path.rglob("*") if p.is_file()):
        entries.append(f"{child.relative_to(path).as_posix()}\0{sha256_file(child)}")
    digest = sha256_bytes("\n".join(entries).encode())
    return {"status": "PRESENT", "sha256": digest, "files": len(entries)}


def snapshot_protection() -> dict[str, Any]:
    protected = {p: path_digest(ROOT / p) for p in PROTECTED_PATHS}
    cached = subprocess.run(
        ["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True,
        capture_output=True, check=True,
    ).stdout.splitlines()
    staged_hashes = {p: path_digest(ROOT / p) for p in STAGED_11}
    cached_patch = subprocess.run(
        ["git", "diff", "--cached", "--binary", "--", *STAGED_11], cwd=ROOT,
        capture_output=True, check=True,
    ).stdout
    return {
        "protected_paths": protected,
        "staged_paths": cached,
        "staged_11_expected": list(STAGED_11),
        "staged_11_worktree_hashes": staged_hashes,
        "staged_11_cached_patch_sha256": sha256_bytes(cached_patch),
        "staged_11_exact": cached == list(STAGED_11),
    }


def canonical_query(params: Mapping[str, Any]) -> tuple[str, str]:
    clean = {str(k): str(v) for k, v in params.items() if k not in {"serviceKey", "pageNo"}}
    payload = json.dumps({"endpoint": ENDPOINT, "params": clean}, sort_keys=True,
                         ensure_ascii=False, separators=(",", ":"))
    return payload, sha256_bytes(payload.encode())


def item_row_hash(item: Mapping[str, Any]) -> str:
    return sha256_bytes(json.dumps(item, sort_keys=True, ensure_ascii=False,
                                   separators=(",", ":")).encode())


def type_family(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return type(value).__name__


def schema_signature(items: Sequence[Mapping[str, Any]]) -> tuple[dict[str, set[str]], str]:
    schema: dict[str, set[str]] = {}
    for item in items:
        for key, value in item.items():
            schema.setdefault(str(key), set()).add(type_family(value))
    serial = {key: sorted(values) for key, values in sorted(schema.items())}
    return schema, sha256_bytes(json.dumps(serial, sort_keys=True).encode())


def classify_schema(baseline: Mapping[str, set[str]] | None,
                    current: Mapping[str, set[str]]) -> str:
    missing_required = REQUIRED_FIELDS.difference(current)
    if missing_required:
        return "BREAKING_REQUIRED_REMOVAL"
    if baseline is None:
        return "BASELINE"
    for key, expected in baseline.items():
        if key in current and current[key] != expected:
            return "BREAKING_TYPE_CONFLICT"
    if set(current).difference(baseline):
        return "APPROVED_ADDITIVE_DRIFT"
    if set(baseline).difference(current):
        # Optional fields can legitimately be absent on a sparse page. Required
        # removals were handled above.
        return "OPTIONAL_SPARSE_FIELDS"
    return "UNCHANGED"


def response_parts(raw: bytes) -> tuple[dict[str, Any], dict[str, Any], list[dict[str, Any]]]:
    try:
        payload = json.loads(raw.decode("utf-8-sig"))
    except Exception as exc:
        raise CollectionError("INVALID_JSON", repr(exc)) from exc
    response = payload.get("response", {}) if isinstance(payload, dict) else {}
    header = response.get("header", {}) if isinstance(response, dict) else {}
    body = response.get("body", {}) if isinstance(response, dict) else {}
    if not isinstance(header, dict) or not isinstance(body, dict):
        raise CollectionError("INVALID_RESPONSE_SHAPE", "response header/body missing")
    container = body.get("items", {})
    value = container.get("item", []) if isinstance(container, dict) else []
    if isinstance(value, dict):
        items = [value]
    elif isinstance(value, list):
        items = [x for x in value if isinstance(x, dict)]
    else:
        items = []
    return header, body, items


Fetcher = Callable[[Mapping[str, Any]], HTTPResult]
AttemptRecorder = Callable[[Mapping[str, Any], int, HTTPResult | None, str], None]


def request_with_retry(params: Mapping[str, Any], fetcher: Fetcher, *, max_retries: int = 4,
                       base_delay: float = 0.25, jitter: Callable[[], float] = random.random,
                       sleeper: Callable[[float], None] = time.sleep,
                       recorder: AttemptRecorder | None = None) -> tuple[HTTPResult, int, str, str]:
    attempts = 0
    while True:
        try:
            result = fetcher(params)
            if recorder:
                recorder(params, attempts, result, "")
            code = ""
            message = ""
            if result.body:
                try:
                    header, _, _ = response_parts(result.body)
                    code = str(header.get("resultCode", ""))
                    message = str(header.get("resultMsg", ""))
                except CollectionError:
                    if result.status < 500:
                        raise
            transient = result.status >= 500 or result.status in {408, 429} or code in TRANSIENT_RESULT_CODES
            success = 200 <= result.status < 300 and (not code or code in SUCCESS_RESULT_CODES)
            if success:
                return result, attempts, code, message
            if not transient:
                raise CollectionError("TERMINAL_HTTP_OR_RESULT", f"http={result.status} resultCode={code}")
        except (TimeoutError, urllib.error.URLError) as exc:
            if recorder:
                recorder(params, attempts, None, repr(exc))
            transient = True
            result = None
            code = ""
            message = repr(exc)
        if not transient or attempts >= max_retries:
            raise CollectionError("RETRY_EXHAUSTED", f"attempts={attempts + 1} code={code} {message}")
        sleeper(base_delay * (2 ** attempts) + base_delay * jitter())
        attempts += 1


def urllib_fetcher(service_key: str, timeout: float = 90.0) -> Fetcher:
    def fetch(params: Mapping[str, Any]) -> HTTPResult:
        query = dict(params)
        query["serviceKey"] = service_key
        url = ENDPOINT + "?" + urllib.parse.urlencode(query)
        request = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "denton-phase287/1.0"})
        started = utc_now()
        clock = time.monotonic()
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                body = response.read()
                return HTTPResult(int(response.status), response.headers.get("Content-Type", ""), body,
                                  started, utc_now(), time.monotonic() - clock)
        except urllib.error.HTTPError as exc:
            return HTTPResult(int(exc.code), exc.headers.get("Content-Type", "") if exc.headers else "",
                              exc.read(), started, utc_now(), time.monotonic() - clock)
    return fetch


def attempt_recorder(raw_dir: Path, partition_id: str) -> AttemptRecorder:
    directory = raw_dir / partition_id / "attempts"
    ledger = raw_dir / partition_id / "attempts.jsonl"
    directory.mkdir(parents=True, exist_ok=True)

    def record(params: Mapping[str, Any], attempt: int, result: HTTPResult | None, error: str) -> None:
        page_no = int(params.get("pageNo", 0))
        raw_path = ""
        raw_hash = ""
        if result is not None:
            suffix = "json" if "json" in result.content_type.lower() else "bin"
            path = directory / f"page_{page_no:06d}_attempt_{attempt:02d}.{suffix}"
            path.write_bytes(result.body)
            raw_path = path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)
            raw_hash = sha256_bytes(result.body)
        clean = {k: v for k, v in params.items() if k != "serviceKey"}
        entry = {
            "canonical_request": clean, "page_no": page_no, "attempt": attempt,
            "http_status": result.status if result else "", "content_type": result.content_type if result else "",
            "started_at": result.started_at if result else utc_now(),
            "ended_at": result.ended_at if result else utc_now(),
            "elapsed_seconds": result.elapsed_seconds if result else "", "raw_path": raw_path,
            "raw_sha256": raw_hash, "error": error,
        }
        with ledger.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n")
    return record


def parse_page(params: Mapping[str, Any], result: HTTPResult, retries: int,
               baseline_schema: Mapping[str, set[str]] | None) -> tuple[PageRecord, dict[str, set[str]]]:
    header, body, items = response_parts(result.body)
    try:
        response_page = int(body.get("pageNo"))
        response_rows = int(body.get("numOfRows"))
        total = int(body.get("totalCount"))
    except Exception as exc:
        raise CollectionError("INVALID_RESPONSE_METADATA", repr(exc)) from exc
    requested_page = int(params["pageNo"])
    if response_page != requested_page:
        raise CollectionError("PAGE_GAP", f"requested={requested_page} response={response_page}")
    if response_rows < len(items):
        raise CollectionError("RESPONSE_SIZE_CONFLICT", f"response_num_rows={response_rows} actual={len(items)}")
    schema, fingerprint = schema_signature(items)
    schema_status = classify_schema(baseline_schema, schema) if items else "EMPTY_PAGE"
    if schema_status.startswith("BREAKING"):
        raise CollectionError(schema_status, f"page={requested_page}")
    pks = [str(x.get(PK_FIELD, "") or "").strip() for x in items]
    unique_pks = sorted(set(x for x in pks if x))
    return PageRecord(
        page_no=requested_page, response_page_no=response_page,
        requested_num_rows=int(params["numOfRows"]), response_num_rows=response_rows,
        total_count=total, items=items, raw_bytes=result.body,
        raw_sha256=sha256_bytes(result.body),
        page_pk_set_hash=sha256_bytes("\n".join(unique_pks).encode()),
        first_pk=pks[0] if pks else "", last_pk=pks[-1] if pks else "",
        schema_fingerprint=fingerprint, schema_status=schema_status,
        http_status=result.status, result_code=str(header.get("resultCode", "")),
        result_message=str(header.get("resultMsg", "")), content_type=result.content_type,
        started_at=result.started_at, ended_at=result.ended_at, retries=retries,
        elapsed_seconds=result.elapsed_seconds,
    ), schema


def write_raw_page(raw_dir: Path, partition_id: str, page: PageRecord) -> str:
    directory = raw_dir / partition_id
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"page_{page.page_no:06d}.json"
    if path.exists() and sha256_file(path) != page.raw_sha256:
        raise CollectionError("RAW_PAGE_HASH_MUTATION", str(path))
    if not path.exists():
        path.write_bytes(page.raw_bytes)
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)


def collect_partition(partition_id: str, partition_kind: str, query: Mapping[str, Any],
                      fetcher: Fetcher, *, raw_dir: Path | None = None, max_retries: int = 4,
                      max_pages: int | None = None,
                      sleeper: Callable[[float], None] = time.sleep,
                      resume: bool = False) -> PartitionResult:
    base = dict(query)
    base.setdefault("_type", "json")
    base.setdefault("numOfRows", 1000)
    canonical, query_hash = canonical_query(base)
    result = PartitionResult(partition_id, partition_kind, base, canonical, query_hash)
    baseline_schema: dict[str, set[str]] | None = None
    stable_total: int | None = None
    page_hashes: set[str] = set()
    page_pk_hashes: set[str] = set()
    seen_pk_rows: dict[str, set[str]] = {}
    seen_pk_pages: dict[str, set[int]] = {}
    page_no = 1
    cached_pages: dict[int, dict[str, Any]] = {}
    checkpoint_path = raw_dir / partition_id / "checkpoint.json" if raw_dir is not None else None
    try:
        if resume and checkpoint_path is not None and checkpoint_path.exists():
            state = json.loads(checkpoint_path.read_text(encoding="utf-8"))
            if state.get("canonical_query_hash") != query_hash:
                raise CollectionError("RESUME_IDENTITY_MISMATCH", partition_id)
            for entry in state.get("pages", []):
                raw_path = ROOT / entry["raw_path"]
                if not raw_path.is_file() or sha256_file(raw_path) != entry["raw_sha256"]:
                    raise CollectionError("RAW_PAGE_HASH_MUTATION", str(raw_path))
                cached_pages[int(entry["page_no"])] = entry
            if sorted(cached_pages) != list(range(1, len(cached_pages) + 1)):
                raise CollectionError("RESUME_PAGE_GAP", partition_id)
            if cached_pages:
                probe_params = {**base, "pageNo": 1}
                live, _, _, _ = request_with_retry(
                    probe_params, fetcher, max_retries=max_retries, sleeper=sleeper,
                    recorder=attempt_recorder(raw_dir, partition_id),
                )
                if sha256_bytes(live.body) != cached_pages[1]["raw_sha256"]:
                    raise CollectionError("SOURCE_PAGE_HASH_MUTATION", f"{partition_id} page 1")
        while True:
            if max_pages is not None and page_no > max_pages:
                raise CollectionError("SAFETY_PAGE_LIMIT", f"max_pages={max_pages}")
            params = {**base, "pageNo": page_no}
            cached = cached_pages.get(page_no)
            if cached is not None:
                raw_path = ROOT / cached["raw_path"]
                http = HTTPResult(
                    int(cached.get("http_status", 200)), str(cached.get("content_type", "application/json")),
                    raw_path.read_bytes(), str(cached.get("retrieval_started_at", "")),
                    str(cached.get("retrieval_ended_at", "")), float(cached.get("elapsed_seconds", 0.0)),
                )
                retries = int(cached.get("retry_count", 0))
            else:
                recorder = attempt_recorder(raw_dir, partition_id) if raw_dir is not None else None
                http, retries, _, _ = request_with_retry(
                    params, fetcher, max_retries=max_retries, sleeper=sleeper, recorder=recorder,
                )
            page, schema = parse_page(params, http, retries, baseline_schema)
            if stable_total is None:
                stable_total = page.total_count
            elif page.total_count != stable_total:
                raise CollectionError("UNSTABLE_TOTAL_COUNT", f"{stable_total}->{page.total_count}")
            if page.items and baseline_schema is None:
                baseline_schema = schema
            if page.schema_status == "APPROVED_ADDITIVE_DRIFT":
                result.schema_status = "APPROVED_ADDITIVE_DRIFT"
                baseline_schema = {**(baseline_schema or {}), **schema}
            if (page.raw_sha256 in page_hashes or page.page_pk_set_hash in page_pk_hashes) and page.items:
                result.repeated_page = True
                raise CollectionError("REPEATED_PAGE", f"page={page_no}")
            page_hashes.add(page.raw_sha256)
            if page.items:
                page_pk_hashes.add(page.page_pk_set_hash)
            if raw_dir is not None:
                page.raw_path = write_raw_page(raw_dir, partition_id, page)
            before_unique = len(seen_pk_rows)
            for item in page.items:
                pk = str(item.get(PK_FIELD, "") or "").strip()
                row_hash = item_row_hash(item)
                if not pk:
                    result.missing_pk_count += 1
                    continue
                previous = seen_pk_rows.setdefault(pk, set())
                pages = seen_pk_pages.setdefault(pk, set())
                if previous:
                    if row_hash in previous:
                        result.exact_duplicate_rows += 1
                    else:
                        result.conflicting_same_pk_rows += 1
                    if page_no not in pages:
                        result.cross_page_duplicate_rows += 1
                previous.add(row_hash)
                pages.add(page_no)
            result.pages.append(page)
            result.received_raw_rows += len(page.items)
            new_unique = len(seen_pk_rows) - before_unique
            if page.items and new_unique == 0:
                result.nonprogress_page = True
                raise CollectionError("NONPROGRESS_PAGE", f"page={page_no}")
            if not page.items and result.received_raw_rows < stable_total:
                result.early_empty = True
                raise CollectionError("EARLY_EMPTY_PAGE", f"page={page_no}")
            if result.received_raw_rows > stable_total:
                raise CollectionError("RAW_ROWS_EXCEED_TOTAL", f"raw={result.received_raw_rows} total={stable_total}")
            if result.received_raw_rows == stable_total:
                if checkpoint_path is not None:
                    checkpoint_path.write_text(json.dumps({
                        "partition_id": partition_id, "canonical_query_hash": query_hash,
                        "schema_fingerprint": result.pages[0].schema_fingerprint,
                        "stable_total_count": stable_total,
                        "pages": [{
                            "page_no": p.page_no, "raw_path": p.raw_path, "raw_sha256": p.raw_sha256,
                            "http_status": p.http_status, "content_type": p.content_type,
                            "retrieval_started_at": p.started_at, "retrieval_ended_at": p.ended_at,
                            "elapsed_seconds": p.elapsed_seconds, "retry_count": p.retries,
                        } for p in result.pages],
                    }, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
                break
            if checkpoint_path is not None:
                checkpoint_path.write_text(json.dumps({
                    "partition_id": partition_id, "canonical_query_hash": query_hash,
                    "schema_fingerprint": result.pages[0].schema_fingerprint,
                    "stable_total_count": stable_total,
                    "pages": [{
                        "page_no": p.page_no, "raw_path": p.raw_path, "raw_sha256": p.raw_sha256,
                        "http_status": p.http_status, "content_type": p.content_type,
                        "retrieval_started_at": p.started_at, "retrieval_ended_at": p.ended_at,
                        "elapsed_seconds": p.elapsed_seconds, "retry_count": p.retries,
                    } for p in result.pages],
                }, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            page_no += 1
        result.stable_total_count = int(stable_total or 0)
        result.nonempty_pk_count = result.received_raw_rows - result.missing_pk_count
        result.unique_pk_count = len(seen_pk_rows)
        result.pk_set = set(seen_pk_rows)
        result.unique_gt_total = result.unique_pk_count > result.stable_total_count
        if result.unique_gt_total:
            raise CollectionError("UNIQUE_GT_TOTAL", "unique PK count exceeds totalCount")
        if result.conflicting_same_pk_rows:
            result.status = "LIMITED_CONFLICTING_PK"
        elif result.unique_pk_count != result.stable_total_count or result.missing_pk_count or result.exact_duplicate_rows:
            result.status = "LIMITED_PK_SEMANTICS"
        else:
            # Official cardinality semantics are not established by observed
            # equality. A caller may only promote this after written evidence.
            result.status = "LIMITED_PK_SEMANTICS"
    except CollectionError as exc:
        result.status = "FAIL"
        result.error_code = exc.code
        result.error_message = str(exc)
        result.stable_total_count = int(stable_total or 0)
        result.nonempty_pk_count = result.received_raw_rows - result.missing_pk_count
        result.unique_pk_count = len(seen_pk_rows)
        result.pk_set = set(seen_pk_rows)
        result.page_gap = exc.code == "PAGE_GAP"
    return result


def validate_resume(state: Mapping[str, Any], *, canonical_query_hash: str,
                    universe_hash: str, source_version: str, raw_root: Path,
                    live_page_one: bytes | None = None) -> None:
    for key, expected in (
        ("canonical_query_hash", canonical_query_hash),
        ("universe_hash", universe_hash),
        ("source_version", source_version),
    ):
        if str(state.get(key, "")) != expected:
            raise CollectionError("RESUME_IDENTITY_MISMATCH", key)
    if not state.get("schema_fingerprint") or state.get("stable_total_count") is None:
        raise CollectionError("RESUME_IDENTITY_MISMATCH", "schema/total absent")
    pages = state.get("pages", [])
    if not isinstance(pages, list):
        raise CollectionError("RESUME_IDENTITY_MISMATCH", "pages")
    for page in pages:
        path = raw_root / str(page["raw_path"])
        if not path.exists() or sha256_file(path) != page["raw_sha256"]:
            raise CollectionError("RAW_PAGE_HASH_MUTATION", str(path))
    if live_page_one is not None and pages:
        if sha256_bytes(live_page_one) != pages[0]["raw_sha256"]:
            raise CollectionError("SOURCE_PAGE_HASH_MUTATION", "page 1 changed")


def reconcile_sets(left_id: str, left: set[str], right_id: str, right: set[str],
                   *, allowed_left_only: Iterable[str] = (),
                   allowed_right_only: Iterable[str] = ()) -> dict[str, Any]:
    left_only = left - right
    right_only = right - left
    unexplained = (left_only - set(allowed_left_only)) | (right_only - set(allowed_right_only))
    return {
        "left_partition": left_id, "right_partition": right_id,
        "overlap_count": len(left & right), "left_only_count": len(left_only),
        "right_only_count": len(right_only),
        "unexplained_difference_count": len(unexplained),
        "status": "PASS" if not unexplained else "FAIL_UNEXPLAINED_SET_DIFFERENCE",
    }


def load_universe() -> tuple[list[dict[str, str]], str, str, str]:
    raw = UNIVERSE_PATH.read_bytes()
    universe_hash = sha256_bytes(raw)
    rows: list[dict[str, str]] = []
    decoded = None
    for encoding in ("utf-8-sig", "cp949"):
        try:
            decoded = raw.decode(encoding)
            break
        except UnicodeDecodeError:
            pass
    if decoded is None:
        raise CollectionError("UNIVERSE_ENCODING", "cannot decode universe")
    for row in csv.DictReader(decoded.splitlines()):
        sigungu = str(row.get("sigungu_cd", "")).zfill(5)
        if sigungu in {"47111", "47113"} and str(row.get("abolished_flag", "")) != "abolished":
            normalized = {k: str(v or "") for k, v in row.items()}
            normalized["sigungu_cd"] = sigungu
            normalized["bjdong_cd"] = normalized.get("bjdong_cd", "").zfill(5)
            rows.append(normalized)
    rows = sorted({(r["sigungu_cd"], r["bjdong_cd"]): r for r in rows}.values(),
                  key=lambda r: (r["sigungu_cd"], r["bjdong_cd"]))
    if not rows:
        raise CollectionError("EMPTY_UNIVERSE", str(UNIVERSE_PATH))
    effective = "PASS" if all(r.get("effective_from") or r.get("effective_to") for r in rows) else "LIMITED_EFFECTIVE_DATE"
    source_version = f"sha256:{universe_hash}"
    return rows, universe_hash, source_version, effective


def probe_shape(partition_id: str, kind: str, query: Mapping[str, Any], fetcher: Fetcher,
                *, sleeper: Callable[[float], None] = time.sleep,
                raw_dir: Path | None = None) -> tuple[str, PageRecord | None, str]:
    params = {"_type": "json", "numOfRows": 1000, **dict(query), "pageNo": 1}
    try:
        recorder = attempt_recorder(raw_dir, partition_id) if raw_dir is not None else None
        http, retries, _, _ = request_with_retry(params, fetcher, sleeper=sleeper, recorder=recorder)
        page, _ = parse_page(params, http, retries, None)
        if raw_dir is not None:
            page.raw_path = write_raw_page(raw_dir, partition_id, page)
        if page.total_count == 0:
            return "NOT_SUPPORTED_CROSSCHECK", page, "zero totalCount for nonempty official universe"
        return "SUPPORTED", page, ""
    except CollectionError as exc:
        # A query returning a valid zero-row response is an unsupported
        # cross-check.  Transport, retry, response-shape, or result-code
        # failures are source blockers and must not be relabelled as query
        # non-support.  In particular, do not iterate through every legal-dong
        # partition after a sandbox/DNS failure at the required probes.
        return "BLOCKED_NOT_RUN", None, f"{exc.code}: {exc}"


def required_probe_error(support: Mapping[str, str]) -> str:
    """Return a fail-fast reason when required legal-dong probes did not run.

    City-wide and unpartitioned general-gu probes are optional reconciliation
    shapes.  One legal-dong probe per general-gu is mandatory before fixing the
    257-partition collection graph.
    """
    required = ("legal_probe_47111", "legal_probe_47113")
    failed = [f"{probe}={support.get(probe, 'MISSING')}" for probe in required
              if support.get(probe) != "SUPPORTED"]
    return "; ".join(failed)


def page_manifest_rows(result: PartitionResult, run_id: str, universe_hash: str,
                       source_version: str) -> list[dict[str, Any]]:
    rows = []
    cumulative = 0
    for page in result.pages:
        cumulative += len(page.items)
        pks = [str(x.get(PK_FIELD, "") or "").strip() for x in page.items]
        rows.append({
            "run_id": run_id, "partition_id": result.partition_id,
            "partition_kind": result.partition_kind, "support_status": result.support_status,
            "canonical_query": result.canonical_query,
            "canonical_query_hash": result.canonical_query_hash,
            "universe_hash": universe_hash, "source_version": source_version,
            "requested_page_no": page.page_no, "response_page_no": page.response_page_no,
            "requested_num_rows": page.requested_num_rows, "response_num_rows": page.response_num_rows,
            "response_total_count": page.total_count, "actual_items_count": len(page.items),
            "received_raw_rows_cumulative": cumulative,
            "nonempty_pk_count_page": sum(bool(x) for x in pks),
            "unique_pk_count_page": len(set(x for x in pks if x)),
            "first_pk": page.first_pk, "last_pk": page.last_pk,
            "page_pk_set_hash": page.page_pk_set_hash, "raw_sha256": page.raw_sha256,
            "raw_path": page.raw_path, "schema_fingerprint": page.schema_fingerprint,
            "schema_status": page.schema_status, "http_status": page.http_status,
            "result_code": page.result_code, "result_message": page.result_message,
            "content_type": page.content_type, "retrieval_started_at": page.started_at,
            "retrieval_ended_at": page.ended_at, "retry_count": page.retries,
            "elapsed_seconds": f"{page.elapsed_seconds:.6f}", "terminal_status": result.status,
        })
    return rows


def coverage_row(result: PartitionResult, query: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "record_type": "partition", "partition_id": result.partition_id,
        "partition_kind": result.partition_kind, "sigungu_cd": query.get("sigunguCd", ""),
        "bjdong_cd": query.get("bjdongCd", ""), "support_status": result.support_status,
        "collection_status": result.status, "stable_total_count": result.stable_total_count,
        "received_raw_rows": result.received_raw_rows, "nonempty_pk_count": result.nonempty_pk_count,
        "unique_pk_count": result.unique_pk_count, "missing_pk_count": result.missing_pk_count,
        "exact_duplicate_rows": result.exact_duplicate_rows,
        "cross_page_duplicate_rows": result.cross_page_duplicate_rows,
        "conflicting_same_pk_rows": result.conflicting_same_pk_rows,
        "unique_gt_total": str(result.unique_gt_total).lower(),
        "early_empty": str(result.early_empty).lower(), "repeated_page": str(result.repeated_page).lower(),
        "nonprogress_page": str(result.nonprogress_page).lower(), "page_gap": str(result.page_gap).lower(),
        "schema_status": result.schema_status, "reprobe_status": result.reprobe_status,
        "left_partition": "", "right_partition": "", "overlap_count": "", "left_only_count": "",
        "right_only_count": "", "unexplained_difference_count": "",
        "notes": f"{result.error_code}: {result.error_message}" if result.error_code else "",
    }


def write_csv(path: Path, columns: Sequence[str], rows: Sequence[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def get_service_key() -> str:
    try:
        from kosis_common import load_env  # type: ignore
        env = load_env()
    except Exception:
        env = os.environ
    for name in ("DATA_GO_KR_DECODING", "DATA_GO_KR_ENCODING"):
        if env.get(name):
            return str(env[name])
    raise CollectionError("MISSING_CREDENTIAL", "DATA_GO_KR_DECODING or DATA_GO_KR_ENCODING unavailable")


def reprobe(result: PartitionResult, fetcher: Fetcher, *, sleeper: Callable[[float], None] = time.sleep) -> None:
    if not result.pages or result.status == "FAIL":
        result.reprobe_status = "NOT_RUN"
        return
    indices = sorted({0, len(result.pages) // 2, len(result.pages) - 1})
    for index in indices:
        original = result.pages[index]
        params = {**result.query, "pageNo": original.page_no}
        try:
            http, retries, _, _ = request_with_retry(params, fetcher, sleeper=sleeper)
            current, _ = parse_page(params, http, retries, None)
        except CollectionError as exc:
            result.reprobe_status = f"FAIL_{exc.code}"
            result.status = "FAIL"
            return
        if current.raw_sha256 != original.raw_sha256 or current.page_pk_set_hash != original.page_pk_set_hash:
            result.reprobe_status = "SOURCE_DRIFT_DETECTED"
            result.status = "FAIL"
            result.error_code = "SOURCE_PAGE_HASH_MUTATION"
            return
    result.reprobe_status = "STABLE_SELECTED_PAGES"


def report_text(manifest: Mapping[str, Any], coverage: Sequence[Mapping[str, Any]]) -> str:
    lines = [
        "# Phase287 BuildingHUB Complete Reingestion",
        "",
        "## Scope and interpretation",
        "",
        f"- Authorized class: `data_quality_repair_only`.",
        f"- Retrieval label: `{COLLECTION_LABEL}`.",
        f"- Event interpretation: `{EVENT_LABEL}`.",
        "- This collection is not an atomic snapshot, an as-of release, a performance evaluation, or final-cube input.",
        f"- Terminal collection verdict: `{manifest['terminal_status']}`.",
        f"- PK cardinality semantics: `{manifest['pk_semantics_status']}`.",
        "",
        "## Partition outcomes",
        "",
        "| partition | kind | support | collection | raw | total | unique PK | reprobe |",
        "| --- | --- | --- | --- | ---: | ---: | ---: | --- |",
    ]
    for row in coverage:
        if row.get("record_type") == "partition":
            lines.append(
                f"| {row['partition_id']} | {row['partition_kind']} | {row['support_status']} | "
                f"{row['collection_status']} | {row['received_raw_rows']} | {row['stable_total_count']} | "
                f"{row['unique_pk_count']} | {row['reprobe_status']} |"
            )
    lines += [
        "",
        "## Completeness and PK diagnostics",
        "",
        "Raw-row completeness is assessed as received raw rows versus a stable response `totalCount`. "
        "PK nonempty/unique/exact-duplicate/conflicting counts are independent diagnostics. Conflicting "
        "same-PK rows are never auto-collapsed. Observed equality is not promoted to official entity "
        "cardinality without written source semantics, so the terminal result may remain `LIMITED_PK_SEMANTICS`.",
        "",
        "## Partition universe and cross-checks",
        "",
        f"- Universe status: `{manifest['partition_universe']['effective_date_status']}`.",
        f"- Universe SHA-256: `{manifest['partition_universe']['sha256']}`.",
        "- Unsupported city/gu query shapes are explicitly `NOT_SUPPORTED_CROSSCHECK`; supported same-universe "
        "set differences are fail-closed.",
        "",
        "## Protection and performance boundary",
        "",
        f"- Protected legacy/operational paths unchanged: `{str(manifest['protection']['unchanged']).lower()}`.",
        f"- Pre-existing staged eleven unchanged: `{str(manifest['protection']['staged_11_unchanged']).lower()}`.",
        "- No target outcome, candidate performance, Phase279/285 performance output, or final cube was opened or changed.",
        "- Collection completeness is not F41 performance; no accuracy or candidate-share result is reported.",
        "",
        "## Reproduction",
        "",
        "```bash",
        ".venv/bin/python -m pytest -q tests/test_phase287_buildinghub_pagination.py",
        ".venv/bin/python scripts/run_phase287_buildinghub_complete_reingestion.py",
        ".venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py",
        "git diff --check",
        "```",
    ]
    return "\n".join(lines) + "\n"


def run_live(resume_run_id: str = "") -> int:
    run_id = resume_run_id or ("phase287_buildinghub_" + datetime.now().strftime("%Y%m%dT%H%M%S"))
    run_dir = RAW_ROOT / run_id
    context_path = run_dir / "run_context.json"
    if resume_run_id:
        if not context_path.is_file():
            raise CollectionError("RESUME_IDENTITY_MISMATCH", str(context_path))
        run_context = json.loads(context_path.read_text(encoding="utf-8"))
        pre = run_context["protection_pre"]
    else:
        pre = snapshot_protection()
        run_dir.mkdir(parents=True, exist_ok=False)
    page_rows: list[dict[str, Any]] = []
    coverage: list[dict[str, Any]] = []
    results: dict[str, PartitionResult] = {}
    terminal_error = ""
    started_at = utc_now()
    universe_rows: list[dict[str, str]] = []
    universe_hash = ""
    source_version = ""
    universe_effective = "FAIL"
    try:
        universe_rows, universe_hash, source_version, universe_effective = load_universe()
        if resume_run_id:
            if run_context.get("universe_hash") != universe_hash or run_context.get("source_version") != source_version:
                raise CollectionError("RESUME_IDENTITY_MISMATCH", "partition universe/source version")
        else:
            context_path.write_text(json.dumps({
                "run_id": run_id, "universe_hash": universe_hash, "source_version": source_version,
                "protection_pre": pre, "created_at": started_at,
            }, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        (run_dir / "partition_universe.csv").write_bytes(UNIVERSE_PATH.read_bytes())
        key = get_service_key()
        fetcher = urllib_fetcher(key)

        # Capability probes precede fixing the reconciliation graph.
        first_by_gu = {gu: next(r for r in universe_rows if r["sigungu_cd"] == gu) for gu in ("47111", "47113")}
        probe_specs = [
            ("city_47110", "city", {"sigunguCd": "47110", "bjdongCd": ""}),
            ("gu_47111", "general_gu", {"sigunguCd": "47111", "bjdongCd": ""}),
            ("gu_47113", "general_gu", {"sigunguCd": "47113", "bjdongCd": ""}),
            ("legal_probe_47111", "legal_dong_probe", {"sigunguCd": "47111", "bjdongCd": first_by_gu["47111"]["bjdong_cd"]}),
            ("legal_probe_47113", "legal_dong_probe", {"sigunguCd": "47113", "bjdongCd": first_by_gu["47113"]["bjdong_cd"]}),
        ]
        support: dict[str, str] = {}
        for pid, kind, query in probe_specs:
            status, page, note = probe_shape(pid, kind, query, fetcher, raw_dir=run_dir)
            support[pid] = status
            probe_coverage = {**{c: "" for c in COVERAGE_COLUMNS}, "record_type": "support_probe",
                              "partition_id": pid, "partition_kind": kind,
                              "sigungu_cd": query["sigunguCd"], "bjdong_cd": query["bjdongCd"],
                              "support_status": status,
                              "collection_status": "BLOCKED_NOT_RUN" if status == "BLOCKED_NOT_RUN" else "PROBE_ONLY",
                              "stable_total_count": page.total_count if page else "", "notes": note}
            if page is not None:
                probe_coverage.update({"received_raw_rows": len(page.items),
                                       "nonempty_pk_count": sum(bool(str(x.get(PK_FIELD, "") or "").strip()) for x in page.items),
                                       "unique_pk_count": len({str(x.get(PK_FIELD, "") or "").strip() for x in page.items if str(x.get(PK_FIELD, "") or "").strip()}),
                                       "missing_pk_count": sum(not bool(str(x.get(PK_FIELD, "") or "").strip()) for x in page.items),
                                       "schema_status": page.schema_status})
                canonical, query_hash = canonical_query({"_type": "json", "numOfRows": 1000, **query})
                probe_result = PartitionResult(pid, kind, dict(query), canonical, query_hash,
                                               pages=[page], support_status=status, status="PROBE_ONLY",
                                               stable_total_count=page.total_count,
                                               received_raw_rows=len(page.items))
                page_rows.extend(page_manifest_rows(probe_result, run_id, universe_hash, source_version))
            coverage.append(probe_coverage)

        probe_error = required_probe_error(support)
        if probe_error:
            raise CollectionError("REQUIRED_LEGAL_PROBE_FAILED", probe_error)

        specs: list[tuple[str, str, dict[str, Any]]] = []
        for gu in ("47111", "47113"):
            if support[f"gu_{gu}"] == "SUPPORTED":
                specs.append((f"gu_{gu}", "general_gu", {"sigunguCd": gu, "bjdongCd": ""}))
        if support["city_47110"] == "SUPPORTED":
            specs.append(("city_47110", "city", {"sigunguCd": "47110", "bjdongCd": ""}))
        for row in universe_rows:
            specs.append((f"legal_{row['sigungu_cd']}_{row['bjdong_cd']}", "legal_dong",
                          {"sigunguCd": row["sigungu_cd"], "bjdongCd": row["bjdong_cd"]}))

        for index, (pid, kind, query) in enumerate(specs, start=1):
            print(f"collect {index}/{len(specs)} {pid}", flush=True)
            result = collect_partition(pid, kind, query, fetcher, raw_dir=run_dir,
                                       resume=bool(resume_run_id))
            result.support_status = "SUPPORTED"
            reprobe(result, fetcher)
            results[pid] = result
            page_rows.extend(page_manifest_rows(result, run_id, universe_hash, source_version))
            coverage.append(coverage_row(result, query))

        # Supported same-universe comparisons only.
        legal_by_gu = {
            gu: set().union(*(r.pk_set for pid, r in results.items() if pid.startswith(f"legal_{gu}_")))
            for gu in ("47111", "47113")
        }
        for gu in ("47111", "47113"):
            gu_id = f"gu_{gu}"
            if gu_id in results:
                rec = reconcile_sets(f"legal_union_{gu}", legal_by_gu[gu], gu_id, results[gu_id].pk_set)
                coverage.append({**{c: "" for c in COVERAGE_COLUMNS}, "record_type": "reconciliation",
                                 "partition_id": f"legal_vs_gu_{gu}", "collection_status": rec["status"], **rec})
        gu_union = legal_by_gu["47111"] | legal_by_gu["47113"]
        if "city_47110" in results:
            rec = reconcile_sets("gu_legal_union", gu_union, "city_47110", results["city_47110"].pk_set)
            coverage.append({**{c: "" for c in COVERAGE_COLUMNS}, "record_type": "reconciliation",
                             "partition_id": "gu_union_vs_city", "collection_status": rec["status"], **rec})
        else:
            coverage.append({**{c: "" for c in COVERAGE_COLUMNS}, "record_type": "reconciliation",
                             "partition_id": "gu_union_vs_city", "support_status": "NOT_SUPPORTED_CROSSCHECK",
                             "collection_status": "NOT_SUPPORTED_CROSSCHECK",
                             "notes": "city-wide query did not establish supported same-universe semantics"})
    except Exception as exc:
        terminal_error = f"{type(exc).__name__}: {exc}"
        if not any(r.get("record_type") == "support_probe" for r in coverage):
            for pid, kind, gu in (("city_47110", "city", "47110"),
                                  ("gu_47111", "general_gu", "47111"),
                                  ("gu_47113", "general_gu", "47113"),
                                  ("legal_probe_47111", "legal_dong_probe", "47111"),
                                  ("legal_probe_47113", "legal_dong_probe", "47113")):
                coverage.append({**{c: "" for c in COVERAGE_COLUMNS}, "record_type": "support_probe",
                                 "partition_id": pid, "partition_kind": kind, "sigungu_cd": gu,
                                 "support_status": "BLOCKED_NOT_RUN", "collection_status": "BLOCKED_NOT_RUN",
                                 "notes": terminal_error})
        coverage.append({**{c: "" for c in COVERAGE_COLUMNS}, "record_type": "blocker",
                         "partition_id": "run", "support_status": "BLOCKED_NOT_RUN",
                         "collection_status": "BLOCKED_NOT_RUN", "notes": terminal_error})

    write_csv(PAGE_MANIFEST, PAGE_COLUMNS, page_rows)
    write_csv(COVERAGE_AUDIT, COVERAGE_COLUMNS, coverage)
    post = snapshot_protection()
    protected_unchanged = pre["protected_paths"] == post["protected_paths"]
    staged_unchanged = (
        pre["staged_paths"] == post["staged_paths"] == list(STAGED_11)
        and pre["staged_11_cached_patch_sha256"] == post["staged_11_cached_patch_sha256"]
    )
    partition_fail = any(r.status == "FAIL" for r in results.values())
    recon_fail = any(r.get("record_type") == "reconciliation" and str(r.get("collection_status", "")).startswith("FAIL") for r in coverage)
    raw_incomplete = any(r.received_raw_rows != r.stable_total_count for r in results.values())
    if terminal_error or partition_fail or recon_fail or raw_incomplete or not protected_unchanged or not staged_unchanged:
        terminal_status = "BLOCKED_BY_API_OR_SOURCE_FAILURE" if terminal_error or partition_fail or raw_incomplete else "FAIL_PROTECTION_OR_RECONCILIATION"
    else:
        terminal_status = "LIMITED_PK_SEMANTICS"
    manifest: dict[str, Any] = {
        "phase": 287, "run_id": run_id, "authorized_action_class": "data_quality_repair_only",
        "collection_label": COLLECTION_LABEL, "event_interpretation": EVENT_LABEL,
        "atomic_snapshot": False, "historical_vintage": False,
        "performance_evaluation_authorized": False, "target_outcome_opened": False,
        "final_cube": False, "terminal_status": terminal_status,
        "pk_semantics_status": "LIMITED_PK_SEMANTICS",
        "terminal_error": terminal_error, "started_at": started_at, "ended_at": utc_now(),
        "endpoint": ENDPOINT, "credential_persisted": False,
        "partition_universe": {"path": str(UNIVERSE_PATH.relative_to(ROOT)), "sha256": universe_hash,
                               "source_version": source_version, "row_count": len(universe_rows),
                               "effective_date_status": universe_effective,
                               "frozen_copy": str((run_dir / "partition_universe.csv").relative_to(ROOT)) if universe_rows else ""},
        "outputs": {}, "protection": {"pre": pre, "post": post, "unchanged": protected_unchanged,
                                      "staged_11_unchanged": staged_unchanged},
        "execution": {"python": platform.python_version(), "platform": platform.platform(),
                      "git_head": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
                                                 capture_output=True, check=True).stdout.strip(),
                      "commands": [
                          ".venv/bin/python -m pytest -q tests/test_phase287_buildinghub_pagination.py",
                          ".venv/bin/python scripts/run_phase287_buildinghub_complete_reingestion.py",
                          ".venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py",
                          "git diff --check",
                      ]},
    }
    RUN_META.parent.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(report_text(manifest, coverage), encoding="utf-8")
    for name, path in (("page_manifest", PAGE_MANIFEST), ("coverage_audit", COVERAGE_AUDIT), ("report", REPORT)):
        manifest["outputs"][name] = {"path": str(path.relative_to(ROOT)), "sha256": sha256_file(path)}
    manifest["outputs"]["raw_run"] = {"path": str(run_dir.relative_to(ROOT)), **path_digest(run_dir)}
    RUN_META.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"terminal_status": terminal_status, "terminal_error": terminal_error,
                      "partitions": len(results), "pages": len(page_rows)}, ensure_ascii=False))
    return 0 if terminal_status == "LIMITED_PK_SEMANTICS" else 2


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="explicit compatibility flag; collection is live by default")
    parser.add_argument("--resume-run-id", default="", help="resume an existing Phase287 raw run after identity/hash checks")
    args = parser.parse_args()
    raise SystemExit(run_live(args.resume_run_id))


if __name__ == "__main__":
    main()
