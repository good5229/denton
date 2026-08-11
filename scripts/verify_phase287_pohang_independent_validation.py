#!/usr/bin/env python3
"""Verify the Phase287 no-outcome, no-metric fail-closed result."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUNNER_PATH = ROOT / "scripts/run_phase287_pohang_independent_validation.py"
SPEC = importlib.util.spec_from_file_location("phase287_validation_contract", RUNNER_PATH)
if not SPEC or not SPEC.loader:
    raise SystemExit("cannot import Phase287 validation contract")
r = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = r
SPEC.loader.exec_module(r)


def fail(message: str) -> None:
    raise SystemExit(f"Phase287 independent validation verification FAIL: {message}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def main() -> None:
    required = [r.PREDICTIONS, r.METRICS, r.DECISION, r.MANIFEST, r.REPORT]
    for path in required:
        if not path.is_file():
            fail(f"missing output {path}")

    prediction_fields, predictions = read_csv(r.PREDICTIONS)
    metric_fields, metrics = read_csv(r.METRICS)
    if prediction_fields != r.PREDICTION_COLUMNS or predictions:
        fail("predictions must be exact-header and zero-row")
    if metric_fields != r.METRIC_COLUMNS or len(metrics) != 1:
        fail("metrics must contain one status-only row")
    metric = metrics[0]
    if metric["status"] != "NOT_ESTIMABLE" or metric["numeric_value"].strip():
        fail("numeric metric or wrong status found")
    if metric["evaluation_rows"] != "0" or metric["independent_holdout_count"] != "0":
        fail("nonzero evaluation population found")

    decision = json.loads(r.DECISION.read_text(encoding="utf-8"))
    expected = {
        "final_bounded_end_state": "data_quality_fix_only",
        "performance_disposition": "blocked_by_missing_outcome",
        "buildinghub_terminal_status": "LIMITED_PK_SEMANTICS",
        "H1_independent_outcome_PASS_count": 0,
        "independent_holdout_count": 0,
        "performance_route_count_authorized": 0,
        "candidate_executed": False,
        "target_actual_opened": False,
        "numerical_performance_evaluation_run": False,
        "prediction_rows": 0,
        "numeric_metric_count": 0,
        "route_pivoted": False,
        "wired_to_final_cube": False,
        "red_team_status": "blocked_by_missing_evidence",
        "reproducibility_audit_status": "PASS",
    }
    for key, value in expected.items():
        if decision.get(key) != value:
            fail(f"decision mismatch {key}={decision.get(key)!r}")

    _, sources = read_csv(r.OUTCOME_REGISTRY)
    if any(row.get("status", "").startswith("PASS_") for row in sources):
        fail("outcome registry now contains a PASS source")
    _, candidates = read_csv(r.CANDIDATE_REGISTRY)
    performance = [x for x in candidates if x["target_sector"] != "NOT_A_PERFORMANCE_SECTOR"]
    if any(x["overall_hard_gate_status"] != "FAIL" for x in performance):
        fail("performance route no longer hard-gate failed")
    if any(x["soft_score"].strip() for x in candidates):
        fail("soft score exists without an all-gate-PASS route")

    building = json.loads(r.BUILDING_MANIFEST.read_text(encoding="utf-8"))
    if building.get("terminal_status") != "LIMITED_PK_SEMANTICS":
        fail("BuildingHUB terminal status changed")
    if building.get("target_outcome_opened") or building.get("performance_evaluation_authorized") or building.get("final_cube"):
        fail("BuildingHUB guard boolean changed")
    current = r.protected_current(building)
    if current != decision.get("protected_hashes"):
        fail("protected hash receipt changed")

    manifest = json.loads(r.MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("target_actual_opened") is not False or manifest.get("numeric_evaluation_authorized") is not False:
        fail("manifest authorizes target or numeric evaluation")
    for relative, expected_hash in manifest.get("input_hashes", {}).items():
        path = ROOT / relative
        if not path.is_file() or sha256(path) != expected_hash:
            fail(f"input hash mismatch {relative}")
    for relative, expected_hash in manifest.get("output_hashes", {}).items():
        path = ROOT / relative
        if not path.is_file() or sha256(path) != expected_hash:
            fail(f"output hash mismatch {relative}")
    if manifest.get("semantic_decision_hash") != r.semantic_hash(decision):
        fail("semantic decision hash mismatch")
    required_manifest = (
        "run_id", "git_commit_hash", "execution_datetime", "python_version",
        "library_versions", "random_seed", "source_urls", "retrieval_dates",
        "reference_periods", "release_dates", "revision_dates",
        "preregistration_hash", "agent_memo_hashes",
    )
    missing_manifest = [key for key in required_manifest if key not in manifest]
    if missing_manifest:
        fail(f"manifest provenance keys missing: {missing_manifest}")
    if manifest["preregistration_hash"] != sha256(r.PREREG):
        fail("preregistration hash mismatch")
    if not manifest["agent_memo_hashes"]:
        fail("agent memo hash registry is empty")
    for relative, expected_hash in manifest["agent_memo_hashes"].items():
        path = ROOT / relative
        if not path.is_file() or sha256(path) != expected_hash:
            fail(f"agent memo hash mismatch {relative}")

    report = r.REPORT.read_text(encoding="utf-8")
    headings = [
        "1. 목표와 bounded 종료상태", "2. Phase286에서 상속한 사실과 폐기 증거",
        "3. Agent 구성과 독립 자문", "4. Cross-review와 minority opinion",
        "5. Sol route 판정", "6. Phase52 pagination 수정",
        "7. 완전 재수집 coverage와 이전 편향 영향", "8. 독립 actual source registry",
        "9. 공식 공간귀속·vintage·KSIC 감사", "10. Outcome-blind 후보선정과 사전등록",
        "11. 독립평가 또는 검증불가 결과", "12. 기준선 대비 전체·세부 성능",
        "13. Maximum degradation 및 신규 고오차 셀", "14. Negative controls와 placebo",
        "15. 회계·재현성·Git 감사", "16. Red-team 판정",
        "17. 채택 / 제한후보 / 기각 / 검증불가", "18. Final cube 연결 여부",
        "19. 허용 가능한 정확도 주장", "20. 공식 데이터 요청 사양과 재개조건",
        "21. 생성 파일과 재실행 명령",
    ]
    for heading in headings:
        if f"## {heading}" not in report:
            fail(f"missing report heading {heading}")
    for token in ("data_quality_fix_only", "blocked_by_missing_outcome",
                  "predictions 0행", "numeric metrics 0", "wired_to_final_cube=false",
                  "blocked_by_missing_evidence", "862개", "support probe 5개"):
        if token not in report:
            fail(f"missing fail-closed report token {token}")

    print("Phase287 independent validation verification: PASS")
    print(json.dumps({"status": "NOT_ESTIMABLE", "holdouts": 0,
                      "prediction_rows": 0, "numeric_metrics": 0,
                      "final_cube": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
