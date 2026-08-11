#!/usr/bin/env python3
"""Verify Phase286 F37 audit-only, fail-closed validation artifacts."""

from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/processed/phase286_pohang_f37"
INGESTION_MANIFEST = OUT / "execution_manifest.json"
PREDICTIONS = OUT / "predictions.csv"
METRICS = OUT / "metrics.csv"
DECISION = OUT / "decision.json"
REPORT = ROOT / "reports/partial_statistics_estimation_phase286_pohang_f37_independent_validation.md"
RUNNER = ROOT / "scripts/run_phase286_pohang_f37_independent_validation.py"
PREREG = ROOT / "reports/pohang_phase286_f37_preregistration.md"
COUNCIL = ROOT / "reports/pohang_experiment_council_decision.md"
RED_TEAM = ROOT / "reports/red_team_prereg_review_286.md"

EXPECTED_HEADINGS = [
    "## 1. 실험 질문과 사전 가설",
    "## 2. Subagent 구성과 합의·반대의견",
    "## 3. 데이터 계보",
    "## 4. 공표시점·vintage·누수 감사",
    "## 5. discovery와 holdout 정의",
    "## 6. Phase279 기준선 재현",
    "## 7. 후보 정의와 사전등록",
    "## 8. 전체 결과",
    "## 9. 도시·연도·셀별 결과",
    "## 10. 최대악화·신규 고오차 셀",
    "## 11. F42 또는 대체 negative control",
    "## 12. 수행지 귀속률·결측률·매핑감사",
    "## 13. 회계·재현성 검증",
    "## 14. Red-team 지적과 반영",
    "## 15. 채택 / 제한후보 / 기각 / 검증불가 판정",
    "## 16. 최종 큐브 연결 여부",
    "## 17. 정확도 주장 가능 범위",
    "## 18. 남은 제약과 재개 조건",
    "## 19. 생성 파일과 재실행 명령",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def semantic_hash(payload: dict[str, Any]) -> str:
    encoded = json.dumps(
        payload,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def is_numeric(value: str) -> bool:
    if value.strip() == "":
        return False
    try:
        number = float(value)
    except ValueError:
        return False
    return math.isfinite(number)


def main() -> int:
    for path in (INGESTION_MANIFEST, PREDICTIONS, METRICS, DECISION, REPORT, RUNNER):
        assert path.exists() and path.stat().st_size > 0, path

    ingestion = read_json(INGESTION_MANIFEST)
    decision = read_json(DECISION)
    prediction_columns, predictions = read_csv(PREDICTIONS)
    metric_columns, metrics = read_csv(METRICS)

    # The validation starts only from an already verified fail-closed ingestion state.
    assert ingestion["phase"] == 286 and ingestion["lane"] == "F37"
    assert ingestion["decision"] == "data_unavailable_for_candidate_mapping"
    assert ingestion["secondary_decision"] == "data_unavailable_for_independent_validation"
    assert ingestion["mapping"]["gate"] == "FAIL"
    assert ingestion["mapping"]["official_service_fraction_available"] is False
    assert ingestion["mapping"]["candidate_share_computed"] is False
    assert ingestion["mapping"]["facility_location_shortcut_applied"] is False
    assert ingestion["independent_holdout_count"] == 0
    assert ingestion["holdout_ids"] == []
    assert ingestion["candidate_outputs_created"] is False
    assert ingestion["wired_to_final_cube"] is False

    # Authority and ingestion hashes: the baseline is hashed but never parsed here.
    expected_authority = {
        "preregistration": (PREREG, ingestion["preregistration"]["sha256"]),
        "council_decision": (COUNCIL, ingestion["council_decision"]["sha256"]),
        "baseline_actual_artifact": (
            ROOT / ingestion["baseline_actual_artifact"]["path"],
            ingestion["baseline_actual_artifact"]["sha256"],
        ),
        "red_team_prereg_review": (RED_TEAM, sha256(RED_TEAM)),
        "ingestion_manifest": (INGESTION_MANIFEST, sha256(INGESTION_MANIFEST)),
    }
    for key, (path, expected_hash) in expected_authority.items():
        assert sha256(path) == expected_hash
        assert decision["authority_hashes"][key] == expected_hash
    for artifact_id, artifact in ingestion["outputs"].items():
        path = ROOT / artifact["path"]
        assert sha256(path) == artifact["sha256"]
        assert decision["ingestion_output_hashes"][artifact_id] == artifact["sha256"]

    # Empty predictions and one explicitly non-estimable metric status row.
    assert prediction_columns == [
        "evaluation_id", "city", "reference_year", "division_code", "candidate_id",
        "discovery_or_holdout", "actual_south_share", "baseline_south_share",
        "candidate_south_share", "status",
    ]
    assert predictions == []
    assert metric_columns == [
        "metric_id", "status", "numeric_value", "unit", "evaluation_rows",
        "independent_holdout_count", "reason",
    ]
    assert len(metrics) == 1
    assert metrics[0]["metric_id"] == "F37_independent_validation"
    assert metrics[0]["status"] == "not_estimable"
    assert metrics[0]["numeric_value"] == ""
    assert metrics[0]["unit"] == ""
    assert metrics[0]["evaluation_rows"] == "0"
    assert metrics[0]["independent_holdout_count"] == "0"
    assert not any(is_numeric(row["numeric_value"]) for row in metrics)

    # Exact data-unavailable decision; no performance/candidate state is allowed.
    exact = {
        "decision": "data_unavailable_for_candidate_mapping",
        "secondary_decision": "data_unavailable_for_independent_validation",
        "mapping_gate": "FAIL",
        "independent_holdout_count": 0,
        "candidate_share_computed": False,
        "candidate_prediction_rows": 0,
        "metric_numeric_value_count": 0,
        "facility_location_shortcut_applied": False,
        "forbidden_facility_location_shortcut_applied": False,
        "selected_candidate_id": None,
        "candidate_results": [],
        "holdout_ids": [],
        "wired_to_final_cube": False,
        "performance_evaluation_status": "not_estimable",
        "validation_runner_fail_closed": True,
        "shortcut_applied": False,
        "bootstrap_executed": False,
        "candidate_ranking_created": False,
        "performance_numeric_values_created": False,
    }
    for key, expected in exact.items():
        assert decision[key] == expected, (key, decision[key], expected)
    assert decision["execution_mode"] == "audit_only_fail_closed"
    assert decision["candidate_ids_preregistered_but_not_computed"] == ingestion["candidate_ids"]
    assert decision["known_discovery_ids_not_read_for_performance"] == ingestion["discovery_ids"]
    assert decision["semantic_payload_sha256"] == semantic_hash(decision["semantic_payload"])
    for key in (
        "decision", "secondary_decision", "mapping_gate", "independent_holdout_count",
        "candidate_share_computed", "candidate_prediction_rows", "metric_numeric_value_count",
        "facility_location_shortcut_applied", "forbidden_facility_location_shortcut_applied",
        "selected_candidate_id", "candidate_results", "holdout_ids", "wired_to_final_cube",
    ):
        assert decision["semantic_payload"][key] == decision[key]
    assert decision["decision"] not in {"adopt", "limited_candidate", "reject_candidate"}

    # Output and script hashes.
    for artifact_id, path in (
        ("predictions", PREDICTIONS),
        ("metrics", METRICS),
        ("report", REPORT),
    ):
        assert decision["output_artifacts"][artifact_id]["sha256"] == sha256(path)
    assert decision["output_artifacts"]["predictions"]["rows"] == 0
    assert decision["output_artifacts"]["metrics"]["rows"] == 1
    assert decision["output_artifacts"]["metrics"]["numeric_metric_values"] == 0
    assert decision["validation_scripts"][str(RUNNER.relative_to(ROOT))] == sha256(RUNNER)
    assert decision["validation_scripts"][str(Path(__file__).resolve().relative_to(ROOT))] == sha256(Path(__file__).resolve())

    # Guarded Phase45/277/282 code and artifacts must be byte-identical pre/post/current.
    guarded = ingestion["guarded_final_artifact_hashes"]
    assert decision["guarded_final_artifact_hashes_pre"] == guarded
    assert decision["guarded_final_artifact_hashes_post"] == guarded
    for relative, expected_hash in guarded.items():
        assert sha256(ROOT / relative) == expected_hash, relative

    # Service fractions remain empty; no facility-location shortcut was introduced.
    _, mapping = read_csv(ROOT / ingestion["outputs"]["mapping_audit"]["path"])
    _, normalized = read_csv(ROOT / ingestion["outputs"]["normalized_facility_year"]["path"])
    assert len(mapping) == 14 and all(row["mapping_gate"] == "FAIL" for row in mapping)
    assert all(row["service_fraction_south"] == "" and row["service_fraction_north"] == "" for row in mapping)
    assert all(row["forbidden_facility_location_shortcut_applied"] == "false" for row in mapping)
    assert all(row["candidate_share_computed"] == "false" for row in mapping)
    assert all(row["service_fraction_south"] == "" and row["service_fraction_north"] == "" for row in normalized)
    assert all(row["candidate_share_computed"] == "false" for row in normalized)

    # Goal section 19 structure and no known discovery performance values in new outputs.
    report = REPORT.read_text(encoding="utf-8")
    assert report.startswith("# 포항 Phase286 F37 독립검증 최종 보고서\n")
    assert [line for line in report.splitlines() if line.startswith("## ")] == EXPECTED_HEADINGS
    combined = "\n".join(
        [
            report,
            PREDICTIONS.read_text(encoding="utf-8-sig"),
            METRICS.read_text(encoding="utf-8-sig"),
            DECISION.read_text(encoding="utf-8"),
        ]
    )
    for forbidden in (
        "0.4917386643122911",
        "0.7595363085149740",
        "26.779764420268293",
    ):
        assert forbidden not in combined
    runner_text = RUNNER.read_text(encoding="utf-8")
    assert "normalized_facility_year.csv" not in runner_text
    assert "phase279_gu_sales_cv_detail.csv" not in runner_text
    assert "wired_to_final_cube\": False" in runner_text

    print(
        "phase286 F37 independent-validation verification: PASS "
        "status=not_estimable mapping=FAIL holdouts=0 prediction_rows=0 "
        "numeric_metrics=0 location_shortcut=false guarded_hashes=unchanged final_cube=false"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
