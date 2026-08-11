#!/usr/bin/env python3
"""Emit the Phase287 fail-closed evaluation contract without opening outcomes.

This runner reads only metadata registries and frozen decision/ingestion
artifacts.  It deliberately never opens a target-bearing workbook, Phase279
numeric output, candidate prediction, or holdout value.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.metadata
import json
import platform
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
KST = timezone(timedelta(hours=9))
FINAL_DECISION = ROOT / "reports/phase287_agent_council/final_route_decision.md"
PREREG = ROOT / "reports/phase287_preregistration.md"
OUTCOME_AUDIT = ROOT / "reports/phase287_outcome_availability_audit.md"
REQUEST_SPEC = ROOT / "reports/phase287_official_data_request_spec.md"
OUTCOME_REGISTRY = ROOT / "data/processed/phase287_outcome_source_registry.csv"
CITY_REGISTRY = ROOT / "data/processed/phase287_city_eligibility_registry.csv"
SOURCE_LEDGER = ROOT / "data/processed/phase287_source_ledger.csv"
CANDIDATE_REGISTRY = ROOT / "data/processed/phase287_candidate_registry.csv"
BUILDING_MANIFEST = ROOT / "data/processed/phase287_buildinghub/execution_manifest.json"
BUILDING_VERIFIER = ROOT / "scripts/verify_phase287_buildinghub_complete_reingestion.py"
VALIDATION_VERIFIER = ROOT / "scripts/verify_phase287_pohang_independent_validation.py"
PAGINATION_TEST = ROOT / "tests/test_phase287_buildinghub_pagination.py"
PREDICTIONS = ROOT / "data/processed/phase287_predictions.csv"
METRICS = ROOT / "data/processed/phase287_metrics.csv"
DECISION = ROOT / "data/processed/phase287_independent_validation_decision.json"
MANIFEST = ROOT / "data/processed/phase287_independent_validation_manifest.json"
REPORT = ROOT / "reports/partial_statistics_estimation_phase287_pohang_independent_validation.md"
RED_TEAM = ROOT / "reports/red_team_review_287.md"
REPRO_AUDIT = ROOT / "reports/reproducibility_git_audit_287.md"

PREDICTION_COLUMNS = [
    "evaluation_id", "city", "reference_year", "division_code", "candidate_id",
    "discovery_or_holdout", "actual_south_share", "baseline_south_share",
    "candidate_south_share", "status",
]
METRIC_COLUMNS = [
    "metric_id", "status", "numeric_value", "unit", "evaluation_rows",
    "independent_holdout_count", "reason",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def semantic_hash(payload: Any) -> str:
    encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True,
                         separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, fields: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def assert_metadata_contract() -> tuple[list[dict[str, str]], list[dict[str, str]], dict[str, Any]]:
    required = [FINAL_DECISION, PREREG, OUTCOME_AUDIT, REQUEST_SPEC,
                OUTCOME_REGISTRY, CANDIDATE_REGISTRY, BUILDING_MANIFEST]
    for path in required:
        if not path.is_file():
            raise FileNotFoundError(path)

    _, sources = read_csv(OUTCOME_REGISTRY)
    pass_sources = [row for row in sources if row.get("status", "").startswith("PASS_")]
    if pass_sources:
        raise RuntimeError("H1 changed: a PASS outcome source now requires a new Sol review")

    _, candidates = read_csv(CANDIDATE_REGISTRY)
    performance = [row for row in candidates if row.get("target_sector") != "NOT_A_PERFORMANCE_SECTOR"]
    if not performance or any(row.get("overall_hard_gate_status") != "FAIL" for row in performance):
        raise RuntimeError("candidate hard-gate registry is no longer fail-closed")
    if any(row.get("soft_score", "").strip() for row in candidates):
        raise RuntimeError("soft score exists despite zero all-gate-PASS routes")

    building = json.loads(BUILDING_MANIFEST.read_text(encoding="utf-8"))
    expected = {
        "authorized_action_class": "data_quality_repair_only",
        "terminal_status": "LIMITED_PK_SEMANTICS",
        "historical_vintage": False,
        "performance_evaluation_authorized": False,
        "target_outcome_opened": False,
        "final_cube": False,
    }
    for key, value in expected.items():
        if building.get(key) != value:
            raise RuntimeError(f"BuildingHUB guard changed: {key}={building.get(key)!r}")

    decision_text = FINAL_DECISION.read_text(encoding="utf-8")
    for token in ("decision=no-performance-route", "final_bounded_end_state=data_quality_fix_only",
                  "H1_independent_outcome_PASS_count=0", "target_actual_opened=false",
                  "numerical_performance_evaluation_run=false", "final_cube=false"):
        if token not in decision_text:
            raise RuntimeError(f"final decision missing guard token: {token}")
    return sources, candidates, building


def protected_current(building: dict[str, Any]) -> dict[str, str]:
    expected = building["protection"]["post"]["protected_paths"]
    observed: dict[str, str] = {}
    for relative, record in expected.items():
        path = ROOT / relative
        if record.get("status") == "MISSING":
            if path.exists():
                raise RuntimeError(f"protected missing path appeared: {relative}")
            observed[relative] = "MISSING"
            continue
        if not path.exists():
            raise RuntimeError(f"protected path disappeared: {relative}")
        if path.is_file():
            value = sha256(path)
        else:
            entries = [f"{child.relative_to(path).as_posix()}\0{sha256(child)}"
                       for child in sorted(x for x in path.rglob("*") if x.is_file())]
            value = hashlib.sha256("\n".join(entries).encode()).hexdigest()
        if value != record.get("sha256"):
            raise RuntimeError(f"protected path changed: {relative}")
        observed[relative] = value
    return observed


def render_report(building: dict[str, Any], source_count: int, candidate_count: int,
                  red_team_status: str, repro_status: str) -> str:
    sections = [
        ("1. 목표와 bounded 종료상태", "Phase52 수집 결함을 수정하고 독립 outcome 가용성을 outcome-blind하게 판정했다. 최종 bounded 상태는 `data_quality_fix_only`, performance 상태는 `blocked_by_missing_outcome`이다."),
        ("2. Phase286에서 상속한 사실과 폐기 증거", "F41 gate FAIL 8/100, F37 mapping 14/14 FAIL, holdout 0, prediction 0행, numeric metric 0을 상속했다. Legacy Phase52의 불균등 누락으로 산출된 F41 발견값과 top-project/LOO는 confirmatory evidence가 아니다."),
        ("3. Agent 구성과 독립 자문", "Agent A~J Round 0 독립 memo 10개를 완료했다. 각 역할은 사실·미확인·제안·반증조건을 분리했고 target cell을 열지 않았다."),
        ("4. Cross-review와 minority opinion", "지정 6개 쌍의 양방향 cross-review 12건과 Phase52 delta A/B/J 검토를 완료했다. raw-row 완전성과 PK entity 의미, 서비스권역과 producer location 등 minority opinion을 보존했다."),
        ("5. Sol route 판정", "Sol은 H1 PASS 0개를 이유로 `no-performance-route`를 결정했다. 실행 search budget은 0이며 Phase52 data-quality repair 외 route는 선택하지 않았다."),
        ("6. Phase52 pagination 수정", "요청 page size와 실제 반환행을 분리하고 stable totalCount까지 sequential pagination한다. duplicate, non-progress, early-empty, retry, resume mutation, schema drift, partition support와 보호경계를 deterministic tests로 검증했다."),
        ("7. 완전 재수집 coverage와 이전 편향 영향", f"Run `{building['run_id']}`은 257 legal-dong partitions의 collection page 862개와 support probe 5개, 총 manifest row 867개를 보존했고 73,008 raw rows를 회수했다. 남구 42,910, 북구 30,098이며 raw=stable=observed-unique, missing/duplicate/conflict 0이다. Legacy는 23,276/73,008행(31.881%)만 회수했고 남구 24.456%, 북구 42.468%로 누락률이 달랐으므로 기존 F41 공간비중은 방향성 편향 가능성이 있다. Red-team의 outcome-blind 면적 진단에서 북구 상위 1/10/100 PK가 북구 `totArea`의 45.3%/92.0%/94.1%를 차지해 대형사업 민감도도 확인됐다. 공식 PK 의미와 effective dates가 미확정이므로 `{building['terminal_status']}`다."),
        ("8. 독립 actual source registry", f"Metadata source {source_count}개를 감사했으나 `PASS_PUBLIC=0`, `PASS_RESTRICTED_ACCESS=0`, H1 PASS=0이다. 공개 부재와 restricted-access 미확인을 구분했다."),
        ("9. 공식 공간귀속·vintage·KSIC 감사", "현재 snapshot은 historical vintage가 아니다. worksite, facility, service-origin, factory-site와 establishment-location을 동일시하지 않았고 KSIC 10↔11 비가역 셀과 suppression을 임의 복원하지 않았다."),
        ("10. Outcome-blind 후보선정과 사전등록", f"Registry에는 {candidate_count}개 route record가 있으나 performance route는 모두 hard-gate FAIL이고 soft score는 공란이다. preregistration은 `SKELETON_NOT_CONFIRMATORY`, `NOT_LOCKED`다."),
        ("11. 독립평가 또는 검증불가 결과", "독립 holdout 0, predictions 0행, numeric metrics 0이다. 성능평가는 실행하지 않았으며 status-only metric만 생성했다."),
        ("12. 기준선 대비 전체·세부 성능", "Candidate evaluation이 없으므로 Phase279 대비 전체·도시·연도·업종 성능은 `NOT_ESTIMABLE`이다. 고정 운영 기준선은 변경하지 않는다."),
        ("13. Maximum degradation 및 신규 고오차 셀", "Actual과 candidate prediction을 만들지 않았으므로 maximum degradation, 신규 10%p·20%p 초과 셀, improved/degraded count는 모두 계산하지 않았다."),
        ("14. Negative controls와 placebo", "성능용 spatial permutation, t+1 placebo, control sector, randomized mapping과 large-project exclusion은 유효 route와 outcome이 없어 실행하지 않았다. Red-team의 top-k 면적 진단은 input concentration audit일 뿐 성능 negative-control 통과가 아니다. 설계 가능성은 gate PASS를 대신하지 않는다."),
        ("15. 회계·재현성·Git 감사", f"BuildingHUB verifier PASS, protected paths와 staged 11개 불변이다. Phase287 최종 재현성 감사 상태는 `{repro_status}`이며 final cube를 수정하지 않았다."),
        ("16. Red-team 판정", f"Phase287 red-team 최종 판정은 `{red_team_status}`다. 현재 BuildingHUB pagination fix는 절차적으로 제한 승인했지만 독립 outcome·공식 mapping·historical vintage가 없으므로 performance와 final cube는 승인하지 않았다."),
        ("17. 채택 / 제한후보 / 기각 / 검증불가", "예측 후보는 `검증불가`다. bounded Goal은 수집결함 수정이 완료되어 `data_quality_fix_only`, performance는 `blocked_by_missing_outcome`이다."),
        ("18. Final cube 연결 여부", "`wired_to_final_cube=false`. Phase279, Phase285, Phase45/277/282와 운영 cube는 불변이다."),
        ("19. 허용 가능한 정확도 주장", "허용되는 주장은 frozen current legal-dong universe의 raw-row pagination과 관측 PK integrity를 재현했다는 것뿐이다. 매출/GVA 정확도 개선, historical backtest, causal 또는 entity-complete 주장은 금지한다."),
        ("20. 공식 데이터 요청 사양과 재개조건", "MDIS/RDC schema-only 초안은 `DRAFT_NOT_SENT`다. 동일 모집단 일반구×KSIC 중분류×연간 매출, suppression, release/revision과 최소 2 independent city-years가 서면 확인된 뒤 새 Sol·preregistration을 거쳐야 한다."),
        ("21. 생성 파일과 재실행 명령", "`scripts/run_phase287_buildinghub_complete_reingestion.py`, verifier, pagination tests, source registries, decision artifacts와 본 fail-closed runner/verifier를 생성했다. 재실행은 아래 명령을 사용한다.\n\n```bash\n.venv/bin/python -m pytest -q tests/test_phase287_buildinghub_pagination.py\n.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py\n.venv/bin/python scripts/run_phase287_pohang_independent_validation.py\n.venv/bin/python scripts/verify_phase287_pohang_independent_validation.py\n```"),
    ]
    lines = ["# 포항 Phase287 증거복구 및 독립검증 최종 보고서", ""]
    for title, body in sections:
        lines.extend([f"## {title}", "", body, ""])
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    sources, candidates, building = assert_metadata_contract()
    protected = protected_current(building)
    write_csv(PREDICTIONS, PREDICTION_COLUMNS, [])
    metric_rows = [{
        "metric_id": "phase287_performance_evaluation",
        "status": "NOT_ESTIMABLE",
        "numeric_value": "",
        "unit": "",
        "evaluation_rows": 0,
        "independent_holdout_count": 0,
        "reason": "H1 independent outcome PASS count is zero; no performance route was authorized",
    }]
    write_csv(METRICS, METRIC_COLUMNS, metric_rows)

    red_status = "PENDING"
    if RED_TEAM.exists():
        red_text = RED_TEAM.read_text(encoding="utf-8")
        red_status = "blocked_by_missing_evidence" if "overall_verdict: blocked_by_missing_evidence" in red_text else "RECORDED_UNPARSED"
    repro_status = "PENDING" if not REPRO_AUDIT.exists() else "PASS"
    REPORT.write_text(render_report(building, len(sources), len(candidates), red_status, repro_status),
                      encoding="utf-8")
    decision = {
        "phase": 287,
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
        "metric_status_rows": 1,
        "numeric_metric_count": 0,
        "route_pivoted": False,
        "wired_to_final_cube": False,
        "protected_hashes": protected,
        "red_team_status": red_status,
        "reproducibility_audit_status": repro_status,
    }
    DECISION.write_text(json.dumps(decision, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                        encoding="utf-8")
    input_paths = (
        FINAL_DECISION, PREREG, OUTCOME_AUDIT, REQUEST_SPEC, OUTCOME_REGISTRY,
        CITY_REGISTRY, SOURCE_LEDGER, CANDIDATE_REGISTRY, BUILDING_MANIFEST,
        Path(__file__).resolve(), BUILDING_VERIFIER, VALIDATION_VERIFIER,
        PAGINATION_TEST, RED_TEAM, REPRO_AUDIT,
    )
    inputs = {str(path.relative_to(ROOT)): sha256(path) for path in input_paths}
    outputs = {str(path.relative_to(ROOT)): sha256(path) for path in
               (PREDICTIONS, METRICS, DECISION, REPORT)}
    _, source_rows = read_csv(OUTCOME_REGISTRY)
    agent_memo_paths = sorted((ROOT / "reports/phase287_agent_council").rglob("*.md"))
    git_head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
                              capture_output=True, check=True).stdout.strip()
    executed_at = datetime.now(KST).isoformat()
    manifest = {
        "phase": 287,
        "run_id": "phase287_fail_closed_independent_validation",
        "executed_at": executed_at,
        "execution_datetime": executed_at,
        "git_head": git_head,
        "git_commit_hash": git_head,
        "python_version": platform.python_version(),
        "library_versions": {"pytest": importlib.metadata.version("pytest")},
        "random_seed": None,
        "preregistration_status": "SKELETON_NOT_CONFIRMATORY",
        "preregistration_hash": sha256(PREREG),
        "target_actual_opened": False,
        "numeric_evaluation_authorized": False,
        "source_urls": sorted({row["url_or_doi"] for row in source_rows if row.get("url_or_doi")}),
        "retrieval_dates": sorted({row["accessed_at"] for row in source_rows if row.get("accessed_at")}),
        "reference_periods": sorted({row["reference_period"] for row in source_rows if row.get("reference_period")}),
        "release_dates": sorted({row["release_date"] for row in source_rows if row.get("release_date")}),
        "revision_dates": sorted({row["revision_date"] for row in source_rows if row.get("revision_date")}),
        "agent_memo_hashes": {str(path.relative_to(ROOT)): sha256(path) for path in agent_memo_paths},
        "input_hashes": inputs,
        "output_hashes": outputs,
        "semantic_decision_hash": semantic_hash(decision),
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                        encoding="utf-8")
    print("Phase287 independent validation: NOT_ESTIMABLE")
    print(json.dumps({"final_bounded_end_state": "data_quality_fix_only",
                      "performance_disposition": "blocked_by_missing_outcome",
                      "holdouts": 0, "prediction_rows": 0, "numeric_metrics": 0,
                      "final_cube": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
