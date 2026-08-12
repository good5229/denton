from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "run_phase291_schema_acquisition.py"
SPEC = importlib.util.spec_from_file_location("phase291_schema", SCRIPT)
assert SPEC and SPEC.loader
phase291 = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = phase291
SPEC.loader.exec_module(phase291)


def test_lexical_dt_status_preserves_symbol_classes_and_modifiers() -> None:
    assert phase291.lexical_dt_status("1,234.5") == ("NUMERIC_OBSERVED", (), 1234.5)
    assert phase291.lexical_dt_status("0") == ("PROVIDER_LITERAL_ZERO", (), 0.0)
    assert phase291.lexical_dt_status("-") == ("DASH_MISSING", (), None)
    assert phase291.lexical_dt_status("...") == ("ELLIPSIS_UNKNOWN", (), None)
    assert phase291.lexical_dt_status("X") == ("X_SUPPRESSED", (), None)
    assert phase291.lexical_dt_status("▽12p") == (
        "NUMERIC_OBSERVED",
        ("TRIANGLE_BREAK", "P_PROVISIONAL"),
        12.0,
    )
    assert phase291.lexical_dt_status("NaN")[0] == "NONFINITE_OR_PARSE_ERROR"


def test_redacted_params_never_persists_secret() -> None:
    params = {"apiKey": "very-secret", "tblId": "T"}
    redacted = phase291.redacted_params(params)
    payload = phase291.canonical_json(redacted)
    assert redacted["apiKey"] == "<REDACTED>"
    assert b"very-secret" not in payload


def test_exclusive_atomic_write_reuses_identical_and_rejects_overwrite(tmp_path: Path) -> None:
    path = tmp_path / "raw.json"
    digest = phase291.exclusive_atomic_write(path, b"first")
    assert digest == phase291.sha256_bytes(b"first")
    assert phase291.exclusive_atomic_write(path, b"first") == digest
    with pytest.raises(RuntimeError, match="refusing to overwrite"):
        phase291.exclusive_atomic_write(path, b"second")
    assert path.read_bytes() == b"first"


def synthetic_info() -> dict:
    return {
        "unitNm": "백만원",
        "itemInfo": {"itmList": [{"itmId": "A3", "scrKor": "지역내총부가가치(명목)"}]},
        "classInfoList": [
            {
                "itmList": [
                    {"itmId": "P", "scrKor": "부모"},
                    {"itmId": "C1", "scrKor": "자식1"},
                    {"itmId": "C2", "scrKor": "자식2"},
                ]
            },
            {"itmList": [{"itmId": f"I{i}", "scrKor": f"산업{i}"} for i in range(10)]},
        ],
    }


def synthetic_route() -> object:
    return phase291.Route(
        1,
        "S_TEST",
        "PF_TEST",
        "999",
        "TEST",
        "A3",
        "지역내총부가가치(명목)",
        2020,
        2022,
        "부모",
        2,
        {},
    )


def synthetic_rows(symbol: str | None = None, closure_delta: float = 0.0) -> list[dict]:
    rows: list[dict] = []
    for year in range(2020, 2023):
        for index in range(10):
            for code, value in (("P", 30 + closure_delta), ("C1", 10), ("C2", 20)):
                if symbol is not None and year == 2020 and index == 0 and code == "C1":
                    value = symbol
                rows.append(
                    {
                        "ORG_ID": "999",
                        "TBL_ID": "TEST",
                        "ITM_ID": "A3",
                        "UNIT_NM": "백만원",
                        "PRD_DE": str(year),
                        "C1": code,
                        "C2": f"I{index}",
                        "DT": str(value),
                    }
                )
    return rows


def test_audit_route_passes_exact_complete_additive_synthetic_panel() -> None:
    audit = phase291.audit_route(synthetic_route(), synthetic_info(), synthetic_rows())
    assert audit["coverage_pass"] is True
    assert audit["eligible_block_count"] == 30
    assert audit["eligible_outer_years"] == [2020, 2021, 2022]
    assert audit["hard_fail_reasons"] == []


def test_audit_route_excludes_symbol_block_without_zero_fill() -> None:
    audit = phase291.audit_route(synthetic_route(), synthetic_info(), synthetic_rows(symbol="X"))
    assert audit["status_counts"]["X_SUPPRESSED"] == 1
    assert audit["eligible_block_count"] == 29
    assert audit["coverage_pass"] is False
    block = next(row for row in audit["contracts"] if row["reference_year"] == 2020 and row["activity_code"] == "I0")
    assert block["eligible_schema_block"] is False
    assert block["suppressed_or_unknown_count"] == 1
    assert block["closure_error_million_krw"] == ""


def test_audit_route_rejects_closure_outside_rounding_envelope() -> None:
    audit = phase291.audit_route(synthetic_route(), synthetic_info(), synthetic_rows(closure_delta=2.0))
    assert audit["eligible_block_count"] == 0
    assert audit["coverage_pass"] is False
    assert all(row["closure_pass"] is False for row in audit["contracts"])


def test_checked_in_route_order_and_no_model_vocabulary_outputs() -> None:
    assert [route.source_id for route in phase291.ROUTES] == ["S_GB37", "S_JN36", "S_CB33"]
    source = SCRIPT.read_text(encoding="utf-8")
    assert "prediction_created\": False" in source
    assert "performance_metric_computed\": False" in source
    assert "residual 복원" in source


def test_materialized_checkpoint1_receipts_and_registries() -> None:
    manifest_path = ROOT / "data" / "processed" / "phase291_schema_acquisition_manifest.json"
    if not manifest_path.exists():
        pytest.skip("schema acquisition has not run")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["fixed_route_order"] == ["S_GB37", "S_JN36", "S_CB33"]
    assert manifest["attempted_routes"] == ["S_GB37"]
    assert manifest["selected_schema_route_pending_sol_lock"] == "S_GB37"
    assert manifest["numeric_model_opened"] is False
    assert manifest["prediction_created"] is False
    assert manifest["performance_metric_computed"] is False
    assert manifest["routes"][0]["eligible_outer_years"] == [2020, 2021, 2022]
    assert manifest["routes"][0]["eligible_block_count"] >= 30
    assert manifest["routes"][0]["coverage_pass"] is True
    for relative, receipt in manifest["outputs"].items():
        path = ROOT / relative
        assert path.exists()
        assert phase291.sha256_path(path) == receipt["sha256"]
    raw_receipt_path = ROOT / "data" / "raw" / "phase291_schema_acquisition" / "S_GB37" / "data_receipt.json"
    raw_receipt_text = raw_receipt_path.read_text(encoding="utf-8")
    raw_receipt = json.loads(raw_receipt_text)
    assert raw_receipt["params"]["apiKey"] == "<REDACTED>"
    assert raw_receipt["api_key_persisted"] is False
    assert raw_receipt["raw_sha256"] == phase291.sha256_path(ROOT / raw_receipt["raw_path"])
