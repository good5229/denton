from __future__ import annotations

import importlib.util
import json
import sys
import urllib.error
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "scripts" / "run_phase287_buildinghub_complete_reingestion.py"
SPEC = importlib.util.spec_from_file_location("phase287_buildinghub", MODULE_PATH)
assert SPEC and SPEC.loader
m = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = m
SPEC.loader.exec_module(m)


def payload(page: int, total: int, items: list[dict], *, num_rows: int = 100,
            code: str = "00", message: str = "NORMAL_SERVICE", extra_body=None) -> bytes:
    body = {"numOfRows": str(num_rows), "pageNo": str(page), "totalCount": str(total),
            "items": {"item": items}}
    body.update(extra_body or {})
    return json.dumps({"response": {"header": {"resultCode": code, "resultMsg": message},
                                     "body": body}}, sort_keys=True).encode()


def item(pk, **changes):
    value = {"mgmPmsrgstPk": pk, "sigunguCd": "47111", "bjdongCd": "10100", "totArea": 1.0}
    value.update(changes)
    return value


def http(raw: bytes, status=200):
    return m.HTTPResult(status, "application/json;charset=UTF-8", raw,
                        "2026-08-11T00:00:00+00:00", "2026-08-11T00:00:01+00:00", 0.01)


def sequence_fetcher(pages):
    calls = []
    def fetch(params):
        page_no = int(params["pageNo"])
        calls.append(page_no)
        value = pages[page_no]
        if isinstance(value, BaseException):
            raise value
        return value
    fetch.calls = calls
    return fetch


def test_requested_1000_returned_100_total_73008_complete_sequential_pagination():
    total = 73_008
    def fetch(params):
        page = int(params["pageNo"])
        start = (page - 1) * 100
        end = min(start + 100, total)
        return http(payload(page, total, [item(i + 1) for i in range(start, end)]))
    result = m.collect_partition("pohang", "city", {"sigunguCd": "47110", "bjdongCd": "",
                                                     "numOfRows": 1000}, fetch, sleeper=lambda _: None)
    assert [p.page_no for p in result.pages] == list(range(1, 732))
    assert result.pages[-1].requested_num_rows == 1000
    assert len(result.pages[-1].items) == 8
    assert result.received_raw_rows == result.stable_total_count == total
    assert result.unique_pk_count == total
    assert result.status == "LIMITED_PK_SEMANTICS"


def test_raw_and_pk_diagnostics_are_separate_for_exact_duplicate_conflict_and_missing_pk():
    pages = {
        1: http(payload(1, 7, [item("A"), item("B")])),
        2: http(payload(2, 7, [item("A"), item("C")])),
        3: http(payload(3, 7, [item("A", totArea=2.0), item(""), item("D")]))
    }
    result = m.collect_partition("x", "legal_dong", {"sigunguCd": "47111", "bjdongCd": "10100"},
                                 sequence_fetcher(pages), sleeper=lambda _: None)
    assert result.received_raw_rows == result.stable_total_count == 7
    assert result.nonempty_pk_count == 6
    assert result.unique_pk_count == 4
    assert result.exact_duplicate_rows == 1
    assert result.conflicting_same_pk_rows == 1
    assert result.cross_page_duplicate_rows == 2
    assert result.missing_pk_count == 1
    assert result.status == "LIMITED_CONFLICTING_PK"


@pytest.mark.parametrize("bad_page,error", [(1, "REPEATED_PAGE"), (2, "NONPROGRESS_PAGE")])
def test_duplicate_page_and_nonprogress_fail_closed(bad_page, error):
    if bad_page == 1:
        pages = {1: http(payload(1, 4, [item("A"), item("B")])),
                 2: http(payload(2, 4, [item("A"), item("B")]))}
    else:
        pages = {1: http(payload(1, 4, [item("A"), item("B")])),
                 2: http(payload(2, 4, [item("A")]))}
    result = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""},
                                 sequence_fetcher(pages), sleeper=lambda _: None)
    assert result.status == "FAIL"
    assert result.error_code == error


def test_transient_5xx_and_timeout_retry_then_success_and_terminal_failure():
    attempts = [http(b"", 503), TimeoutError("timeout"), http(payload(1, 1, [item("A")]))]
    def fetch(_):
        value = attempts.pop(0)
        if isinstance(value, BaseException):
            raise value
        return value
    result = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""}, fetch,
                                 sleeper=lambda _: None)
    assert result.pages[0].retries == 2
    assert result.received_raw_rows == 1

    terminal = sequence_fetcher({1: http(payload(1, 0, [], code="30"), 400)})
    failed = m.collect_partition("y", "gu", {"sigunguCd": "47113", "bjdongCd": ""}, terminal,
                                 sleeper=lambda _: None)
    assert failed.status == "FAIL"
    assert failed.error_code == "TERMINAL_HTTP_OR_RESULT"


def test_transient_result_code_retry_and_retry_exhaustion():
    calls = 0
    def eventually(params):
        nonlocal calls
        calls += 1
        if calls < 3:
            return http(payload(1, 1, [], code="22"))
        return http(payload(1, 1, [item("A")]))
    ok = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""}, eventually,
                             max_retries=2, sleeper=lambda _: None)
    assert ok.pages[0].retries == 2

    always = lambda params: http(payload(1, 1, [], code="23"))
    bad = m.collect_partition("z", "gu", {"sigunguCd": "47113", "bjdongCd": ""}, always,
                              max_retries=1, sleeper=lambda _: None)
    assert bad.status == "FAIL"
    assert bad.error_code == "RETRY_EXHAUSTED"


def test_early_empty_page_is_not_success():
    pages = {1: http(payload(1, 3, [item("A"), item("B")])), 2: http(payload(2, 3, []))}
    result = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""},
                                 sequence_fetcher(pages), sleeper=lambda _: None)
    assert result.status == "FAIL"
    assert result.early_empty
    assert result.error_code == "EARLY_EMPTY_PAGE"


def test_response_page_gap_total_drift_and_response_size_conflict():
    gap = sequence_fetcher({1: http(payload(0, 1, [item("A")]))})
    r = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""}, gap,
                            sleeper=lambda _: None)
    assert r.error_code == "PAGE_GAP" and r.page_gap

    drift = sequence_fetcher({1: http(payload(1, 2, [item("A")])),
                              2: http(payload(2, 3, [item("B")]))})
    r = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""}, drift,
                            sleeper=lambda _: None)
    assert r.error_code == "UNSTABLE_TOTAL_COUNT"

    size = sequence_fetcher({1: http(payload(1, 2, [item("A"), item("B")], num_rows=1))})
    r = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""}, size,
                            sleeper=lambda _: None)
    assert r.error_code == "RESPONSE_SIZE_CONFLICT"


def test_schema_additive_allowed_but_required_removal_and_type_conflict_fail():
    additive = sequence_fetcher({
        1: http(payload(1, 2, [item("A")])),
        2: http(payload(2, 2, [item("B", newOfficialField="v")]))})
    r = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""}, additive,
                            sleeper=lambda _: None)
    assert r.schema_status == "APPROVED_ADDITIVE_DRIFT"

    missing = sequence_fetcher({1: http(payload(1, 1, [{"sigunguCd": "47111", "bjdongCd": "10100"}]))})
    r = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""}, missing,
                            sleeper=lambda _: None)
    assert r.error_code == "BREAKING_REQUIRED_REMOVAL"

    conflict = sequence_fetcher({1: http(payload(1, 2, [item("A")])),
                                 2: http(payload(2, 2, [item("B", totArea="not-number")]))})
    r = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""}, conflict,
                            sleeper=lambda _: None)
    assert r.error_code == "BREAKING_TYPE_CONFLICT"


def test_resume_identity_and_page_hash_mutation(tmp_path):
    raw = payload(1, 1, [item("A")])
    p = tmp_path / "page.json"
    p.write_bytes(raw)
    state = {"canonical_query_hash": "q", "universe_hash": "u", "source_version": "v",
             "schema_fingerprint": "s", "stable_total_count": 1,
             "pages": [{"raw_path": "page.json", "raw_sha256": m.sha256_bytes(raw)}]}
    m.validate_resume(state, canonical_query_hash="q", universe_hash="u", source_version="v",
                      raw_root=tmp_path, live_page_one=raw)
    p.write_bytes(raw + b" ")
    with pytest.raises(m.CollectionError, match="page.json") as exc:
        m.validate_resume(state, canonical_query_hash="q", universe_hash="u", source_version="v",
                          raw_root=tmp_path)
    assert exc.value.code == "RAW_PAGE_HASH_MUTATION"
    p.write_bytes(raw)
    with pytest.raises(m.CollectionError) as exc:
        m.validate_resume(state, canonical_query_hash="q", universe_hash="u", source_version="v",
                          raw_root=tmp_path, live_page_one=raw + b" ")
    assert exc.value.code == "SOURCE_PAGE_HASH_MUTATION"


def test_partition_collection_resumes_only_after_live_page_one_hash_check(tmp_path):
    pages = {1: http(payload(1, 2, [item("A")])), 2: http(payload(2, 2, [item("B")]))}
    first = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""},
                                sequence_fetcher(pages), raw_dir=tmp_path, sleeper=lambda _: None)
    assert first.received_raw_rows == 2
    resumed_fetch = sequence_fetcher({1: pages[1]})
    resumed = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""},
                                  resumed_fetch, raw_dir=tmp_path, sleeper=lambda _: None, resume=True)
    assert resumed.received_raw_rows == 2
    assert resumed_fetch.calls == [1]

    mutated = sequence_fetcher({1: http(payload(1, 2, [item("CHANGED")]))})
    rejected = m.collect_partition("x", "gu", {"sigunguCd": "47111", "bjdongCd": ""},
                                   mutated, raw_dir=tmp_path, sleeper=lambda _: None, resume=True)
    assert rejected.status == "FAIL"
    assert rejected.error_code == "SOURCE_PAGE_HASH_MUTATION"


def test_partition_overlap_and_same_universe_reconciliation():
    ok = m.reconcile_sets("legal", {"A", "B", "C"}, "gu", {"A", "B", "C"})
    assert ok["status"] == "PASS" and ok["overlap_count"] == 3
    bad = m.reconcile_sets("legal", {"A", "B"}, "gu", {"B", "C"})
    assert bad["status"] == "FAIL_UNEXPLAINED_SET_DIFFERENCE"
    allowed = m.reconcile_sets("legal", {"A", "B"}, "gu", {"B", "C"},
                               allowed_left_only={"A"}, allowed_right_only={"C"})
    assert allowed["status"] == "PASS"


def test_query_is_credential_free_and_has_no_requested_size_ceiling():
    canonical, digest = m.canonical_query({"serviceKey": "SECRET", "pageNo": 9,
                                           "numOfRows": 1000, "sigunguCd": "47111"})
    assert "SECRET" not in canonical and "serviceKey" not in canonical and "pageNo" not in canonical
    assert len(digest) == 64


def test_probe_network_failure_is_blocked_and_required_legal_probe_fails_fast():
    def dns_failure(_params):
        raise urllib.error.URLError(OSError("dns unavailable"))

    status, page, note = m.probe_shape(
        "legal_probe_47111",
        "legal_dong_probe",
        {"sigunguCd": "47111", "bjdongCd": "10100"},
        dns_failure,
        sleeper=lambda _: None,
    )
    assert status == "BLOCKED_NOT_RUN"
    assert page is None
    assert "RETRY_EXHAUSTED" in note
    support = {
        "city_47110": "BLOCKED_NOT_RUN",
        "gu_47111": "BLOCKED_NOT_RUN",
        "gu_47113": "BLOCKED_NOT_RUN",
        "legal_probe_47111": "BLOCKED_NOT_RUN",
        "legal_probe_47113": "BLOCKED_NOT_RUN",
    }
    reason = m.required_probe_error(support)
    assert "legal_probe_47111=BLOCKED_NOT_RUN" in reason
    assert "legal_probe_47113=BLOCKED_NOT_RUN" in reason
    support["legal_probe_47111"] = "SUPPORTED"
    support["legal_probe_47113"] = "SUPPORTED"
    assert m.required_probe_error(support) == ""


def test_protection_contract_contains_phase52_phase279_phase285_and_staged_11():
    protected = set(m.PROTECTED_PATHS)
    assert "data/raw/phase52_building_permit_events" in protected
    assert "data/processed/phase279_pohang_gu_sales_full_nested_cv" in protected
    assert "data/processed/phase285_pohang_historical_backtest_source_and_family_gate" in protected
    assert len(m.STAGED_11) == 11
    assert all(not path.startswith("data/raw/phase287_buildinghub") for path in protected)
