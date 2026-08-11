#!/usr/bin/env python3
"""Fail-closed verifier for the isolated Phase287 BuildingHUB retrieval."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
COLLECTOR_PATH = ROOT / "scripts" / "run_phase287_buildinghub_complete_reingestion.py"
SPEC = importlib.util.spec_from_file_location("phase287_buildinghub_verifier_contract", COLLECTOR_PATH)
if not SPEC or not SPEC.loader:
    raise SystemExit("cannot load Phase287 collector contract")
c = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = c
SPEC.loader.exec_module(c)


def fail(message: str) -> None:
    raise SystemExit(f"Phase287 BuildingHUB verification FAIL: {message}")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def verify_protection(manifest: dict[str, Any]) -> None:
    protection = manifest.get("protection", {})
    pre = protection.get("pre", {})
    post = protection.get("post", {})
    if not protection.get("unchanged") or not protection.get("staged_11_unchanged"):
        fail("manifest reports a changed protected or staged path")
    if pre.get("protected_paths") != post.get("protected_paths"):
        fail("protected pre/post hashes differ")
    if pre.get("staged_paths") != post.get("staged_paths") or pre.get("staged_paths") != list(c.STAGED_11):
        fail("staged eleven path list changed")
    if pre.get("staged_11_cached_patch_sha256") != post.get("staged_11_cached_patch_sha256"):
        fail("staged eleven cached patch changed")
    if set(pre.get("protected_paths", {})) != set(c.PROTECTED_PATHS):
        fail("protected path universe does not match collector contract")
    current = c.snapshot_protection()
    if current["protected_paths"] != post["protected_paths"]:
        fail("a protected path changed after collection")
    if current["staged_paths"] != list(c.STAGED_11):
        fail("current staged paths are not the frozen eleven")
    if current["staged_11_cached_patch_sha256"] != post["staged_11_cached_patch_sha256"]:
        fail("current staged patch hash changed")


def verify_pages(rows: list[dict[str, str]], coverage: list[dict[str, str]]) -> dict[str, int]:
    by_partition: dict[str, list[dict[str, str]]] = defaultdict(list)
    legal_partition_pks: dict[str, set[str]] = defaultdict(set)
    global_pk_owner: dict[str, str] = {}
    semantic_raw_rows = 0
    area_positive = 0
    area_zero = 0
    area_missing = 0
    for row in rows:
        by_partition[row["partition_id"]].append(row)
        if "serviceKey" in row["canonical_query"] or "credential" in row["canonical_query"].lower():
            fail(f"credential-bearing canonical query: {row['partition_id']}")
        payload = row["canonical_query"]
        if c.sha256_bytes(payload.encode()) != row["canonical_query_hash"]:
            fail(f"canonical query hash mismatch: {row['partition_id']}")
        raw_path = ROOT / row["raw_path"]
        try:
            raw_path.relative_to(c.RAW_ROOT)
        except ValueError:
            fail(f"raw path escapes Phase287 root: {raw_path}")
        if not raw_path.is_file() or sha256(raw_path) != row["raw_sha256"]:
            fail(f"raw page missing or hash mismatch: {raw_path}")
        raw_bytes = raw_path.read_bytes()
        try:
            header, body, items = c.response_parts(raw_bytes)
        except c.CollectionError as exc:
            fail(f"raw page cannot be parsed: {raw_path}: {exc.code}")
        try:
            response_page_no = int(body.get("pageNo"))
            response_num_rows = int(body.get("numOfRows"))
            response_total_count = int(body.get("totalCount"))
        except Exception as exc:
            fail(f"raw response metadata is invalid: {raw_path}: {exc!r}")
        if response_page_no != int(row["response_page_no"]):
            fail(f"raw/manifest response page mismatch: {raw_path}")
        if response_num_rows != int(row["response_num_rows"]):
            fail(f"raw/manifest response num rows mismatch: {raw_path}")
        if response_total_count != int(row["response_total_count"]):
            fail(f"raw/manifest totalCount mismatch: {raw_path}")
        if len(items) != int(row["actual_items_count"]):
            fail(f"raw/manifest actual item count mismatch: {raw_path}")
        if str(header.get("resultCode", "")) != row["result_code"]:
            fail(f"raw/manifest result code mismatch: {raw_path}")
        schema, schema_fingerprint = c.schema_signature(items)
        del schema
        if schema_fingerprint != row["schema_fingerprint"]:
            fail(f"raw/manifest schema fingerprint mismatch: {raw_path}")
        pks = [str(item.get(c.PK_FIELD, "") or "").strip() for item in items]
        unique_page_pks = sorted({pk for pk in pks if pk})
        if sum(bool(pk) for pk in pks) != int(row["nonempty_pk_count_page"]):
            fail(f"raw/manifest nonempty PK count mismatch: {raw_path}")
        if len(unique_page_pks) != int(row["unique_pk_count_page"]):
            fail(f"raw/manifest unique PK count mismatch: {raw_path}")
        if c.sha256_bytes("\n".join(unique_page_pks).encode()) != row["page_pk_set_hash"]:
            fail(f"raw/manifest PK-set hash mismatch: {raw_path}")
        if (pks[0] if pks else "") != row["first_pk"] or (pks[-1] if pks else "") != row["last_pk"]:
            fail(f"raw/manifest first/last PK mismatch: {raw_path}")

        query = json.loads(row["canonical_query"])["params"]
        query_sigungu = str(query.get("sigunguCd", ""))
        query_bjdong = str(query.get("bjdongCd", ""))
        for item in items:
            item_sigungu = str(item.get("sigunguCd", "") or "").zfill(5)
            item_bjdong = str(item.get("bjdongCd", "") or "").zfill(5)
            if query_sigungu and item_sigungu != query_sigungu.zfill(5):
                fail(f"query/item sigungu mismatch: {raw_path}")
            if query_bjdong and item_bjdong != query_bjdong.zfill(5):
                fail(f"query/item bjdong mismatch: {raw_path}")
            if row["partition_kind"] == "legal_dong":
                raw_area = item.get("totArea", "")
                value = "" if raw_area is None else str(raw_area).strip()
                if not value:
                    area_missing += 1
                else:
                    try:
                        area = float(value)
                    except ValueError:
                        fail(f"unparseable totArea: {raw_path}")
                    if not math.isfinite(area) or area < 0:
                        fail(f"nonfinite or negative totArea: {raw_path}")
                    if area == 0:
                        area_zero += 1
                    else:
                        area_positive += 1

        if row["partition_kind"] == "legal_dong":
            semantic_raw_rows += len(items)
            partition_id = row["partition_id"]
            for pk in pks:
                if not pk:
                    fail(f"missing PK in promoted legal-dong page: {raw_path}")
                owner = global_pk_owner.get(pk)
                if owner is not None:
                    fail(f"cross-page or cross-partition duplicate PK: {pk} ({owner}, {partition_id})")
                global_pk_owner[pk] = partition_id
                legal_partition_pks[partition_id].add(pk)
        if row["requested_page_no"] != row["response_page_no"]:
            fail(f"request/response page mismatch: {row['partition_id']}")
        if int(row["actual_items_count"]) > int(row["response_num_rows"]):
            fail(f"actual count exceeds response page capacity: {row['partition_id']}")
        if row["schema_status"].startswith("BREAKING"):
            fail(f"breaking schema page was promoted: {row['partition_id']}")
        if row["result_code"] not in c.SUCCESS_RESULT_CODES:
            fail(f"non-success result promoted as page: {row['partition_id']}")

    coverage_partitions = {r["partition_id"]: r for r in coverage
                           if r["record_type"] in {"partition", "support_probe"}}
    for pid, part_rows in by_partition.items():
        part_rows.sort(key=lambda x: int(x["requested_page_no"]))
        pages = [int(r["requested_page_no"]) for r in part_rows]
        if pages != list(range(1, len(pages) + 1)):
            fail(f"page gap for {pid}")
        totals = {int(r["response_total_count"]) for r in part_rows}
        if len(totals) != 1:
            fail(f"unstable totalCount for {pid}")
        cumulative = 0
        for row in part_rows:
            cumulative += int(row["actual_items_count"])
            if cumulative != int(row["received_raw_rows_cumulative"]):
                fail(f"bad cumulative raw count for {pid}")
        audit = coverage_partitions.get(pid)
        if audit is None:
            fail(f"missing coverage audit row for {pid}")
        if int(audit["received_raw_rows"] or 0) != cumulative:
            fail(f"manifest/audit raw count mismatch for {pid}")
        if audit["collection_status"] not in {"FAIL", "PROBE_ONLY"} and cumulative != int(audit["stable_total_count"] or 0):
            fail(f"non-failed partition lacks raw-row completeness: {pid}")

    universe_rows, universe_hash, _, _ = c.load_universe()
    expected_legal = {f"legal_{row['sigungu_cd']}_{row['bjdong_cd']}" for row in universe_rows}
    actual_legal = {row["partition_id"] for row in rows if row["partition_kind"] == "legal_dong"}
    if actual_legal != expected_legal:
        fail("legal-dong manifest partition set differs from frozen universe")
    manifest_universe_hashes = {row["universe_hash"] for row in rows}
    if manifest_universe_hashes != {universe_hash}:
        fail("page manifest universe hash differs from current frozen universe")
    coverage_legal = {row["partition_id"] for row in coverage if row["record_type"] == "partition"}
    if coverage_legal != expected_legal:
        fail("coverage partition set differs from frozen universe")
    if semantic_raw_rows != len(global_pk_owner):
        fail("legal-dong raw row count differs from global unique PK count")
    return {
        "legal_partitions": len(actual_legal),
        "legal_collection_pages": sum(row["partition_kind"] == "legal_dong" for row in rows),
        "support_probe_pages": sum(row["partition_kind"] != "legal_dong" for row in rows),
        "semantic_raw_rows": semantic_raw_rows,
        "global_unique_pks": len(global_pk_owner),
        "cross_partition_duplicate_pks": 0,
        "area_positive": area_positive,
        "area_zero": area_zero,
        "area_missing": area_missing,
    }


def verify_coverage(rows: list[dict[str, str]], manifest: dict[str, Any]) -> None:
    record_types = {"partition", "support_probe", "reconciliation", "blocker"}
    support_statuses = {"SUPPORTED", "NOT_SUPPORTED_CROSSCHECK", "BLOCKED_NOT_RUN", ""}
    collection_statuses = {
        "LIMITED_PK_SEMANTICS", "LIMITED_CONFLICTING_PK", "FAIL", "PROBE_ONLY",
        "PASS", "FAIL_UNEXPLAINED_SET_DIFFERENCE", "NOT_SUPPORTED_CROSSCHECK",
        "BLOCKED_NOT_RUN", "",
    }
    for row in rows:
        if row["record_type"] not in record_types:
            fail(f"invalid coverage record_type {row['record_type']}")
        if row["support_status"] not in support_statuses:
            fail(f"invalid support status {row['support_status']}")
        if row["collection_status"] not in collection_statuses:
            fail(f"invalid collection status {row['collection_status']}")
        if row["record_type"] == "reconciliation" and row["collection_status"].startswith("FAIL"):
            if not manifest["terminal_status"].startswith("FAIL"):
                fail("failed reconciliation did not fail terminal status")
    probes = {r["partition_id"] for r in rows if r["record_type"] == "support_probe"}
    required = {"city_47110", "gu_47111", "gu_47113", "legal_probe_47111", "legal_probe_47113"}
    if manifest.get("terminal_error") and not probes:
        # A failure before networking still needs explicit blocked rows.
        fail("terminal pre-probe failure lacks explicit support-probe statuses")
    if probes and not required.issubset(probes):
        fail("support probe coverage incomplete")


def main() -> None:
    required = [c.RUN_META, c.PAGE_MANIFEST, c.COVERAGE_AUDIT, c.REPORT]
    for path in required:
        if not path.is_file():
            fail(f"missing output {path}")
    manifest = json.loads(c.RUN_META.read_text(encoding="utf-8"))
    if manifest.get("authorized_action_class") != "data_quality_repair_only":
        fail("wrong authorized action class")
    if manifest.get("collection_label") != c.COLLECTION_LABEL or manifest.get("event_interpretation") != c.EVENT_LABEL:
        fail("current retrieval labels missing")
    for key in ("atomic_snapshot", "historical_vintage", "performance_evaluation_authorized",
                "target_outcome_opened", "final_cube", "credential_persisted"):
        if manifest.get(key) is not False:
            fail(f"guard boolean must be false: {key}")
    if manifest.get("pk_semantics_status") != "LIMITED_PK_SEMANTICS":
        fail("official PK cardinality was improperly promoted")
    allowed_terminal = {"LIMITED_PK_SEMANTICS", "BLOCKED_BY_API_OR_SOURCE_FAILURE",
                        "FAIL_PROTECTION_OR_RECONCILIATION"}
    if manifest.get("terminal_status") not in allowed_terminal:
        fail(f"invalid terminal status {manifest.get('terminal_status')}")

    page_fields, pages = read_csv(c.PAGE_MANIFEST)
    coverage_fields, coverage = read_csv(c.COVERAGE_AUDIT)
    if page_fields != list(c.PAGE_COLUMNS):
        fail("page manifest columns changed")
    if coverage_fields != list(c.COVERAGE_COLUMNS):
        fail("coverage audit columns changed")
    semantic_summary = verify_pages(pages, coverage)
    verify_coverage(coverage, manifest)
    verify_protection(manifest)

    for name, entry in manifest.get("outputs", {}).items():
        path = ROOT / entry["path"]
        if path.is_dir():
            if c.path_digest(path).get("sha256") != entry["sha256"]:
                fail(f"output directory hash mismatch: {name}")
        elif not path.is_file() or sha256(path) != entry["sha256"]:
            fail(f"output hash mismatch: {name}")
    text = c.REPORT.read_text(encoding="utf-8")
    for token in (c.COLLECTION_LABEL, c.EVENT_LABEL, "data_quality_repair_only",
                  "Collection completeness is not F41 performance", "final-cube"):
        if token not in text:
            fail(f"report missing guard token {token}")
    for path in (c.PAGE_MANIFEST, c.COVERAGE_AUDIT, c.RUN_META, c.REPORT):
        if "serviceKey" in path.read_text(encoding="utf-8-sig", errors="replace"):
            fail(f"credential parameter name persisted in artifact: {path}")

    print("Phase287 BuildingHUB verification: PASS")
    print(json.dumps({"terminal_status": manifest["terminal_status"], "manifest_rows": len(pages),
                      "coverage_rows": len(coverage), "protected_paths": len(c.PROTECTED_PATHS),
                      "staged_11_unchanged": True, **semantic_summary}, ensure_ascii=False))


if __name__ == "__main__":
    main()
