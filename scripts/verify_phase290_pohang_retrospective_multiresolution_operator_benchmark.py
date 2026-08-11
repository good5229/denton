#!/usr/bin/env python3
"""Runner-independent Phase290 Delta Review 1 verifier.

This verifier intentionally does not import the integrated runner.  Frozen
schemas, physical-source identities, directory digest algorithms, protection
receipts, and forbidden-artifact rules are reconstructed independently.
"""

from __future__ import annotations

import copy
import csv
import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data/processed"
REPORTS = ROOT / "reports"
PREREG = PROCESSED / "phase290_preregistration_manifest.json"
EXECUTION = PROCESSED / "phase290_execution_manifest.json"
PANEL_REGISTRY = PROCESSED / "phase290_upper_panel_registry.csv"
AMENDMENT = PROCESSED / "phase290_preregistration_amendment_log.jsonl"
SCHEMA_REPORT = REPORTS / "pohang_phase290_schema_expansion_audit.md"
DELTA_REPORT = REPORTS / "pohang_phase290_delta_review_1.md"
DELTA3_REPORT = REPORTS / "pohang_phase290_delta_review_3.md"
GOAL_STATUS = REPORTS / "pohang_phase290_goal_status.md"
ATTACHMENT = Path(
    "/Users/bellhundred/.codex/attachments/082596f3-8182-4e7f-84bb-4955be6657a8/pasted-text.txt"
)

SCHEMA_VERSION = "phase290_sol_lock_1_schema_only_v1"
LOCK_ID = "PHASE290_SOL_LOCK_1"
LOCK_STATUS = "GO_FOR_CONTRACT_SCHEMA_IMPLEMENTATION_AND_SYNTHETIC_TESTS_ONLY"
PREREG_SEMANTIC = "aa95d4aba1b6fa7ca8ae7d133f3a060a9845472ce3e6ee75d03eaab08a186e2d"
PREVIOUS_PREREG_SEMANTIC = "597b36dd79cf66318e85b2bbdb7089f8924d489fb5b9f394a85c0d4ccbeb80a8"
BASELINE_LOCK_GOAL_STATUS_SHA = "668ac0735257ed4ccaa5f96dfde78836f6d0c663afb12cf91853ea63b2c52b46"
AUTHORIZATION_SHA = "cd9b4b04ca2193a2d789febeb0261c6d558865341548cfe74f8cb91bc512ce74"
DELTA_LOCK_SHA = "b306ec9e2c4a7cfe3ab8dc3e0573d0180b01621ee80fa4a133f935a81e83021b"
ROUTE_CONTRACT_SHA = "5b321ac1e0eec267fe27197b7aee2ca2cb7e911a5a3de27db66c21a858720bb8"

TEMPORAL_CANONICAL_PATH = "data/raw/sido_quarterly/2026년_1분기_실질_지역내총생산(잠정).xlsx"
TEMPORAL_SHA = "5b129a6b4fad128a48cb8a0a98ad27d6278573ca908405d5908fb32b41bc29c7"
MMS_RAW_PATH = "data/raw/expanded_manufacturing_sigungu_by_code/"
MMS_PROVIDER_SHA = "91d4f82ce3eb72f4350bcff4d5d7928ba7becba786acea83c81365de1b14ead4"
MMS_RECURSIVE_SHA = "9475c74e502f18c1968ac0de6758d04005ca8306ce9e7ef58be094af4c766feb"
MMS_FILE_COUNT = 933
MMS_PROCESSED_PATH = "data/processed/expanded_manufacturing_sigungu_ksic.csv"
MMS_PROCESSED_SHA = "f19c4920d0b2b17f62e7e432a59aee24781bc506320b3965f1f863c6f2840d41"

FINAL_CUBE = PROCESSED / "partial_stats_phase45_pohang_final_multiresolution_cube.parquet"
PHASE279 = PROCESSED / "phase279_pohang_gu_sales_full_nested_cv"
PHASE287 = PROCESSED / "phase287_buildinghub/execution_manifest.json"
FINAL_CUBE_SHA = "372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63"
PHASE279_SHA = "b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3"
PROTECTED_MAP_SHA = "f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7"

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
STAGED_PATCH_SHA = "be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4"

SCHEMA_COLUMNS = (
    "schema_version", "axis", "panel_id", "physical_family", "key_dimension",
    "declared_field", "metadata_evidence", "audit_status", "blocking",
    "numeric_gate", "reason_code", "source_path", "source_hash_status",
)
CANDIDATE_COLUMNS = (
    "schema_version", "axis", "candidate_id", "implementation_status",
    "synthetic_test_scope", "official_data_execution", "numeric_gate", "claim_scope",
)
DEPENDENCY_COLUMNS = (
    "schema_version", "node", "node_type", "upstream_nodes", "execution_status",
    "numeric_gate", "propagation_reason", "independent_routes_unchanged",
)
OUTPUTS = {
    PROCESSED / "phase290_schema_expansion_spatial.csv": (SCHEMA_COLUMNS, 75),
    PROCESSED / "phase290_schema_expansion_industry.csv": (SCHEMA_COLUMNS, 30),
    PROCESSED / "phase290_schema_expansion_temporal.csv": (SCHEMA_COLUMNS, 45),
    PROCESSED / "phase290_candidate_implementation_receipt.csv": (CANDIDATE_COLUMNS, 22),
    PROCESSED / "phase290_dependency_status.csv": (DEPENDENCY_COLUMNS, 7),
}
KEY_DIMENSIONS = (
    "geography_parent", "geography_child", "industry_parent", "industry_child",
    "time_parent", "time_child", "unit", "parent_available", "child_universe_complete",
    "suppression_rule_resolved", "boundary_mapping_status", "ksic_mapping_status",
    "vintage_class", "physical_provenance", "sol_lock_gate",
)
KEY_MANIFEST = PROCESSED / "phase290_schema_key_manifest.csv"
KEY_CLOSURE_REPORT = REPORTS / "pohang_phase290_schema_key_closure.md"
KEY_MANIFEST_COLUMNS = (
    "schema_version", "record_type", "route_id", "axis", "scope_key",
    "source_path", "source_encoding", "key_columns", "expanded_key_sha256",
    "row_count", "unique_key_count", "duplicate_key_count", "visible_support_count",
    "numeric_like_count", "suppression_x_count", "suppression_ellipsis_count",
    "suppression_dash_count", "missing_count", "other_token_count",
    "parent_key_status", "child_universe_status", "stable_bridge_status",
    "mapping_sha256", "complete_block_count", "incomplete_block_count",
    "potential_common_outer_count", "potential_common_inner_count",
    "sol_delta_status", "numeric_gate", "legacy16_rows_used", "note",
)
OUTPUTS[KEY_MANIFEST] = (KEY_MANIFEST_COLUMNS, 1448)
PREDICTION_COLUMNS = (
    "route_id", "validation_mode", "outer_id", "target_region", "activity", "year",
    "quarter", "candidate_id", "selected_hyperparameter", "actual", "annual_parent",
    "indicator_share", "raw_prediction", "reconciled_prediction", "raw_error",
    "reconciled_error", "annual_residual", "model_spec_hash", "fit_data_hash",
    "feature_hash", "prediction_hash_raw", "prediction_hash_reconciled", "alias_of",
    "feature_excludes_target_region", "size_bin", "ape_eligible",
    "outer_train_q10", "outer_train_q25", "outer_train_q75", "claim_limit",
)
AXIS_METRIC_COLUMNS = (
    "route_id", "axis", "candidate_id", "scope", "outer_id", "raw_wmape",
    "reconciled_wmape", "macro_parent_wmape", "share_mae_pp", "js_divergence",
    "median_eligible_ape", "p90_eligible_ape", "small_cell_wmape", "large_cell_wmape",
    "small_cell_mae_abs", "large_cell_mae_abs", "small_cell_share_mae_pp",
    "large_cell_share_mae_pp", "near_zero_cell_mae_abs", "near_zero_cell_share_mae_pp",
    "zero_cell_count", "near_zero_cell_count",
    "small_cell_count", "medium_cell_count", "large_cell_count",
    "worst_block_degradation_pp", "outer_wins", "outer_total", "new_ape_gt20_count",
    "bootstrap_mean_gain", "bootstrap_ci_low", "bootstrap_ci_high",
    "bootstrap_p_candidate_better", "bootstrap_unit", "bootstrap_gain_sign",
    "secondary_parent_block_macro_mean_gain", "secondary_parent_block_macro_ci_low",
    "secondary_parent_block_macro_ci_high", "secondary_parent_block_macro_p_better",
    "physical_family_count", "pooled_gain_absolute_wmape", "macro_gain_absolute_wmape",
    "annual_residual_max_abs", "metric_status",
)
TRANSFER_COLUMNS = (
    "train_panel_family", "test_panel_family", "axis", "construct_distance",
    "baseline_metric", "candidate_metric", "relative_improvement", "macro_improvement",
    "worst_group", "transfer_grade", "status", "reason",
)
JOINT_COLUMNS = ("joint_id", "upstream_axes", "metric_name", "metric_value", "status", "reason")
CONTROL_COLUMNS = (
    "route_id", "control_id", "executed", "candidate_eligible", "baseline_metric",
    "control_metric", "delta", "expected_relation", "observed_relation",
    "mechanical_veto_rule", "status", "veto", "evidence_hash", "note",
)
GRADE_COLUMNS = (
    "axis", "route_id", "baseline_id", "candidate_id", "alias_of", "pooled_improvement",
    "macro_improvement", "outer_wins", "outer_total", "worst_degradation_pp",
    "new_ape_gt20_count", "bootstrap_p", "raw_nonworse", "control_gate", "grade",
    "near_small_absolute_nonworse", "near_small_share_nonworse", "decision",
    "claim_ceiling", "loop2_required", "reason",
)
OUTPUTS.update({
    PROCESSED / "phase290_spatial_predictions.csv": (PREDICTION_COLUMNS, 0),
    PROCESSED / "phase290_industry_predictions.csv": (PREDICTION_COLUMNS, 0),
    PROCESSED / "phase290_temporal_predictions.csv": (PREDICTION_COLUMNS, 33320),
    PROCESSED / "phase290_axis_metrics.csv": (AXIS_METRIC_COLUMNS, 40),
    PROCESSED / "phase290_cross_panel_transfer.csv": (TRANSFER_COLUMNS, 0),
    PROCESSED / "phase290_joint_metrics.csv": (JOINT_COLUMNS, 0),
    PROCESSED / "phase290_negative_controls.csv": (CONTROL_COLUMNS, 9),
    PROCESSED / "phase290_candidate_grades.csv": (GRADE_COLUMNS, 5),
})
EXPECTED_KEY_SUMMARIES = {
    "S_GRVA_REAL_2019_2023": {
        "axis": "spatial", "expanded_key_sha256": "11c8e9bedbe090364201f2d6315ced50ed904894416ee1db29f4de03ca18e88a",
        "row_count": "17859", "unique_key_count": "17859", "duplicate_key_count": "0",
        "numeric_like_count": "17622", "suppression_dash_count": "237",
        "potential_common_outer_count": "5", "potential_common_inner_count": "4",
    },
    "S_MMS_SUCCESSOR_2020_2024": {
        "axis": "spatial", "expanded_key_sha256": "f2b12e5b460312bec61514420282dbdf894c14919e716466cc30147b12364684",
        "row_count": "23183", "unique_key_count": "23183", "duplicate_key_count": "0",
        "numeric_like_count": "15735", "suppression_x_count": "7448",
        "potential_common_outer_count": "23", "potential_common_inner_count": "22",
    },
    "I_MMS_POHANG_2020_2024": {
        "axis": "industry", "expanded_key_sha256": "6587956bd8110a44ba6d0518885daf041cac9a7188e15aba0d2c18a0771e8ecf",
        "row_count": "111", "unique_key_count": "111", "duplicate_key_count": "0",
        "numeric_like_count": "83", "suppression_x_count": "28",
        "potential_common_outer_count": "2", "potential_common_inner_count": "2",
    },
    "I_MMS_NATIONAL_2020_2024": {
        "axis": "industry", "expanded_key_sha256": "f2b12e5b460312bec61514420282dbdf894c14919e716466cc30147b12364684",
        "row_count": "23183", "unique_key_count": "23183", "duplicate_key_count": "0",
        "numeric_like_count": "15735", "suppression_x_count": "7448",
        "potential_common_outer_count": "29", "potential_common_inner_count": "28",
    },
    "T_SIDO_GRDP_2015_2025": {
        "axis": "temporal", "expanded_key_sha256": "83f81df56fe86c8ca3b79543f11f7cf43444e92fd9d512822f45654fcce7bd83",
        "row_count": "10472", "unique_key_count": "10472", "duplicate_key_count": "0",
        "numeric_like_count": "10472", "complete_block_count": "2618",
        "incomplete_block_count": "0", "potential_common_outer_count": "7",
        "potential_common_inner_count": "2",
    },
}
CODE_PATHS = (
    "scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py",
    "scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py",
    "scripts/run_phase290_spatial_benchmark.py", "scripts/run_phase290_industry_benchmark.py",
    "scripts/run_phase290_temporal_benchmark.py", "scripts/run_phase290_cross_panel_transfer.py",
    "tests/test_phase290_pohang_retrospective_multiresolution_operator_benchmark.py",
)
FORBIDDEN = (
    PROCESSED / "phase290_metrics.csv", PROCESSED / "phase290_outer_predictions.csv",
    PROCESSED / "phase290_model_results.json", PROCESSED / "phase290_shadow_cube.parquet",
    PROCESSED / "phase290_transfer_results.csv",
)


def fail(message: str) -> None:
    raise SystemExit(f"Phase290 independent verification FAIL: {message}")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def canonical_sha(value: Any) -> str:
    return sha256_bytes(json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8"))


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def exact_key_sha(keys: Iterable[Sequence[str]]) -> str:
    payload = "\n".join(
        "\0".join(key) for key in sorted({tuple(map(str, key)) for key in keys})
    ).encode("utf-8")
    return sha256_bytes(payload)


def verify_source_key_oracles() -> None:
    """Independently recompute key hashes without opening numeric target content."""
    grva_keys = []
    with (PROCESSED / "expanded_sigungu_grva_real.csv").open(
        encoding="cp949", newline=""
    ) as handle:
        for item in csv.DictReader(handle):
            grva_keys.append((
                item["source_region"], item["c1_id"], item["c1_nm"], item["prd_de"],
                item["c2_id"], item["c2_nm"], item["item_id"], item["unit_nm"],
            ))
    expected = EXPECTED_KEY_SUMMARIES["S_GRVA_REAL_2019_2023"]
    if len(grva_keys) != int(expected["row_count"]) or exact_key_sha(grva_keys) != expected["expanded_key_sha256"]:
        fail("independent GRVA source key oracle drift")

    mms_keys = []
    pohang_keys = []
    with (PROCESSED / "expanded_manufacturing_sigungu_ksic.csv").open(
        encoding="cp949", newline=""
    ) as handle:
        for item in csv.DictReader(handle):
            if item["item_id"] != "T06" or item["ksic_level"] != "middle":
                continue
            key = (item["c1_id"], item["c1_nm"], item["prd_de"],
                   item["c2_id"], item["c2_nm"], item["item_id"])
            mms_keys.append(key)
            if item["c1_id"] == "37010":
                pohang_keys.append(key)
    for route, keys in (("I_MMS_NATIONAL_2020_2024", mms_keys),
                        ("I_MMS_POHANG_2020_2024", pohang_keys)):
        expected = EXPECTED_KEY_SUMMARIES[route]
        if len(keys) != int(expected["row_count"]) or exact_key_sha(keys) != expected["expanded_key_sha256"]:
            fail(f"independent MMS source key oracle drift: {route}")

    target_regions = {
        "서울", "부산", "대구", "인천", "광주", "대전", "울산", "세종", "경기도",
        "강원", "충북", "충남", "전북", "전남", "경북", "경남", "제주",
    }
    temporal_keys = []
    with (PROCESSED / "phase211_gyeonggi_2024_2025_grdp_extension" /
          "phase211_sido_quarterly_xlsx_long.csv").open(encoding="utf-8-sig", newline="") as handle:
        for item in csv.DictReader(handle):
            if (item["region"] in target_regions and "2015" <= item["year"] <= "2025"
                    and item["activity"] not in {"지역내총생산(시장가격)", "서비스업"}):
                temporal_keys.append((item["region"], item["activity"], item["year"], item["quarter"]))
    expected = EXPECTED_KEY_SUMMARIES["T_SIDO_GRDP_2015_2025"]
    if len(temporal_keys) != int(expected["row_count"]) or exact_key_sha(temporal_keys) != expected["expanded_key_sha256"]:
        fail("independent temporal source key oracle drift")


def verify_loop1_numeric_outputs() -> None:
    if sha256_file(PROCESSED / "phase290_numeric_route_authorization.csv") != AUTHORIZATION_SHA:
        fail("authorization changed before numeric output verification")
    if sha256_file(REPORTS / "pohang_phase290_sol_delta_lock_2.md") != DELTA_LOCK_SHA:
        fail("Delta Lock 2 report changed before numeric output verification")
    _, rows = read_csv(PROCESSED / "phase290_temporal_predictions.csv")
    candidates = {row["candidate_id"] for row in rows}
    outers = {row["outer_id"] for row in rows}
    if candidates != {"T0", "T1", "T2", "T3", "T4"} or outers != {f"T_LV_{y}" for y in range(2019, 2026)}:
        fail("Loop1 candidate/common outer set drift")
    identities = [(row["candidate_id"], row["target_region"], row["activity"], row["year"], row["quarter"])
                  for row in rows]
    if len(identities) != len(set(identities)) or any(row["feature_excludes_target_region"] != "true" for row in rows):
        fail("Loop1 duplicate prediction or target exclusion receipt failure")
    for row in rows:
        actual = float(row["actual"])
        q10, q25, q75 = (float(row["outer_train_q10"]), float(row["outer_train_q25"]),
                         float(row["outer_train_q75"]))
        expected_bin = ("zero" if actual <= 0 else "near_zero" if actual <= q10 else
                        "small" if actual <= q25 else "medium" if actual <= q75 else "large")
        if row["size_bin"] != expected_bin or row["ape_eligible"] != str(actual > q10).lower():
            fail("outer-train size bin/APE eligibility application drift")
    by_candidate: dict[str, list[dict[str, str]]] = {}
    by_block: dict[tuple[str, str, str, str], list[dict[str, str]]] = {}
    for row in rows:
        by_candidate.setdefault(row["candidate_id"], []).append(row)
        key = (row["candidate_id"], row["target_region"], row["activity"], row["year"])
        by_block.setdefault(key, []).append(row)
    for key, group in by_block.items():
        if {row["quarter"] for row in group} != {"1", "2", "3", "4"}:
            fail(f"Loop1 quarter universe drift: {key}")
        parent = float(group[0]["annual_parent"])
        if abs(sum(float(row["reconciled_prediction"]) for row in group) - parent) > 1e-5:
            fail(f"Loop1 annual reconciliation failure: {key}")
    _, metrics = read_csv(PROCESSED / "phase290_axis_metrics.csv")
    metric_by_candidate = {row["candidate_id"]: row for row in metrics
                           if row["scope"] == "POOLED_7_COMMON_OUTER"}
    if len(metrics) != 40 or sum(row["scope"] == "OUTER_BLOCK" for row in metrics) != 35:
        fail("Loop1 pooled/outer metric row contract drift")
    for candidate, group in by_candidate.items():
        denominator = sum(abs(float(row["actual"])) for row in group)
        observed = sum(abs(float(row["actual"])-float(row["reconciled_prediction"])) for row in group) / denominator
        if abs(observed - float(metric_by_candidate[candidate]["reconciled_wmape"])) > 1e-10:
            fail(f"independent pooled WMAPE mismatch: {candidate}")
        if (metric_by_candidate[candidate]["bootstrap_unit"] !=
                "OUTER_YEAR_PAIRED_POOLED_WMAPE_ABSOLUTE_GAIN_RATIO"
                or metric_by_candidate[candidate]["bootstrap_gain_sign"] !=
                "POSITIVE_MEANS_CANDIDATE_BETTER"
                or metric_by_candidate[candidate]["physical_family_count"] != "1"):
            fail(f"Loop2 bootstrap sign/unit/family receipt drift: {candidate}")
        baseline_group = by_candidate["T0"]
        year_gains = []
        for year in range(2019, 2026):
            candidate_year = [row for row in group if int(row["year"]) == year]
            baseline_year = [row for row in baseline_group if int(row["year"]) == year]
            truth_year = [float(row["actual"]) for row in candidate_year]
            denominator_year = sum(abs(value) for value in truth_year)
            candidate_wmape = sum(abs(float(row["actual"])-float(row["reconciled_prediction"]))
                                  for row in candidate_year) / denominator_year
            baseline_wmape = sum(abs(float(row["actual"])-float(row["reconciled_prediction"]))
                                 for row in baseline_year) / denominator_year
            year_gains.append(baseline_wmape-candidate_wmape)
        rng = np.random.default_rng(290)
        draws = rng.choice(np.asarray(year_gains), size=(10000, 7), replace=True).mean(axis=1)
        if abs(float(np.mean(draws > 0))-float(metric_by_candidate[candidate]["bootstrap_p_candidate_better"])) > 1e-10:
            fail(f"independent outer-year bootstrap P mismatch: {candidate}")
    _, controls = read_csv(PROCESSED / "phase290_negative_controls.csv")
    required_controls = {
        "baseline_reconstruction", "target_shuffle", "quarter_permutation", "t_plus_1_rejection",
        "target_region_exclusion_canary", "noise_feature", "feature_removal",
        "reconciliation_ablation", "alias_collapse",
    }
    if ({row["control_id"] for row in controls} != required_controls
            or any(row["executed"] != "true" or row["candidate_eligible"] != "false"
                   or not row["mechanical_veto_rule"] or not row["expected_relation"]
                   or not row["observed_relation"] for row in controls)):
        fail("negative control execution/nonselection contract drift")
    if any(row["veto"] == "true" for row in controls):
        fail("Loop2 mechanical negative-control veto fired")
    _, grades = read_csv(PROCESSED / "phase290_candidate_grades.csv")
    if len(grades) != 5 or any(row["loop2_required"] != "false" for row in grades):
        fail("Loop1 grade/Loop2 contract drift")
    baseline_grade = next(row for row in grades if row["candidate_id"] == "T0")
    if baseline_grade["decision"] != "RETAIN_BASELINE" or baseline_grade["grade"] != "BASELINE":
        fail("Loop1 baseline retention drift")
    if any(row["grade"] not in {"A", "B", "C", "D"} for row in grades if row["candidate_id"] != "T0"):
        fail("challenger grade domain drift")


def provider_digest(path: Path) -> tuple[str, int]:
    payload = bytearray()
    files = sorted(item for item in path.iterdir() if item.is_file())
    for child in files:
        payload.extend(child.name.encode("utf-8"))
        payload.extend(b"\0")
        payload.extend(sha256_file(child).encode("ascii"))
        payload.extend(b"\n")
    return sha256_bytes(bytes(payload)), len(files)


def recursive_digest(path: Path) -> tuple[str, int]:
    entries = [
        f"{child.relative_to(path).as_posix()}\0{sha256_file(child)}"
        for child in sorted(item for item in path.rglob("*") if item.is_file())
    ]
    return sha256_bytes("\n".join(entries).encode("utf-8")), len(entries)


def path_digest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"status": "MISSING", "sha256": "", "files": 0}
    if path.is_file():
        return {"status": "PRESENT", "sha256": sha256_file(path), "files": 1}
    digest, count = recursive_digest(path)
    return {"status": "PRESENT", "sha256": digest, "files": count}


def resolve(path_text: str) -> Path:
    if path_text == "ATTACHMENT/phase290_goal":
        return ATTACHMENT
    path = Path(path_text)
    return path if path.is_absolute() else ROOT / path


def verify_preregistration() -> dict[str, Any]:
    manifest = json.loads(PREREG.read_text(encoding="utf-8"))
    if manifest.get("lock_id") != LOCK_ID or manifest.get("lock_status") != LOCK_STATUS:
        fail("preregistration lock drift")
    if manifest.get("numeric_actual_model_metric_allowed") is not False:
        fail("preregistration numeric authorization opened")
    semantic_payload = copy.deepcopy(manifest)
    declared = semantic_payload["integrity"].pop("manifest_semantic_sha256")
    observed = canonical_sha(semantic_payload)
    if declared != PREREG_SEMANTIC or observed != PREREG_SEMANTIC:
        fail("preregistration semantic hash mismatch")
    for group in ("authority_inputs", "council_inputs"):
        for item in manifest[group]:
            path = resolve(item["path"])
            if not path.is_file() or sha256_file(path) != item["sha256"]:
                fail(f"{group} hash mismatch: {item['path']}")
    for item in manifest["output_artifacts"]:
        if item["path"] == rel(PREREG):
            if item["sha256"] != "SEMANTIC_HASH_IN_INTEGRITY":
                fail("preregistration self sentinel drift")
            continue
        path = ROOT / item["path"]
        if not path.is_file() or sha256_file(path) != item["sha256"]:
            fail(f"preregistration output hash mismatch: {item['path']}")

    baseline_lock = manifest.get("baseline_lock_receipt", {})
    if baseline_lock != {
        "path": rel(GOAL_STATUS), "sha256": BASELINE_LOCK_GOAL_STATUS_SHA,
        "role": "LOCK_TIME_STATUS_SNAPSHOT_HASH_ONLY", "current_content_may_change": True,
    }:
        fail("baseline lock-time goal-status receipt drift")
    mutable = manifest.get("mutable_status_artifacts", [])
    if mutable != [{
        "path": rel(GOAL_STATUS), "hash_policy": "OBSERVE_CURRENT_SHA256_AT_EXECUTION",
        "immutable_prereg_authority": False,
    }]:
        fail("mutable goal-status declaration drift")
    if any(item.get("path") == rel(GOAL_STATUS) for item in manifest.get("authority_inputs", [])):
        fail("mutable goal status remains in immutable authority inputs")
    if not GOAL_STATUS.is_file():
        fail("current mutable goal status missing")

    physical = {item["physical_family_id"]: item for item in manifest["physical_sources"]}
    temporal = physical.get("PF_MODS_QUARTERLY_GRDP", {})
    if temporal.get("path") != TEMPORAL_CANONICAL_PATH or temporal.get("sha256") != TEMPORAL_SHA:
        fail("temporal canonical path/hash drift")
    if sha256_file(ROOT / TEMPORAL_CANONICAL_PATH) != TEMPORAL_SHA:
        fail("temporal canonical file mismatch")
    mms = physical.get("PF_KOSIS_MMS_SUCCESSOR", {})
    required_mms = {
        "path": MMS_RAW_PATH, "sha256": MMS_PROVIDER_SHA,
        "recursive_sha256": MMS_RECURSIVE_SHA, "file_count": MMS_FILE_COUNT,
        "processed_path": MMS_PROCESSED_PATH, "processed_sha256": MMS_PROCESSED_SHA,
        "derived_from_raw_provider_sha256": MMS_PROVIDER_SHA,
    }
    if any(mms.get(key) != value for key, value in required_mms.items()):
        fail("MMS manifest raw/processed lineage drift")
    provider, provider_count = provider_digest(ROOT / MMS_RAW_PATH)
    recursive, recursive_count = recursive_digest(ROOT / MMS_RAW_PATH)
    if (provider, provider_count) != (MMS_PROVIDER_SHA, MMS_FILE_COUNT):
        fail("MMS provider directory digest mismatch")
    if (recursive, recursive_count) != (MMS_RECURSIVE_SHA, MMS_FILE_COUNT):
        fail("MMS recursive directory digest mismatch")
    if sha256_file(ROOT / MMS_PROCESSED_PATH) != MMS_PROCESSED_SHA:
        fail("MMS processed derivative hash mismatch")
    return manifest


def verify_amendment() -> None:
    lines = [json.loads(line) for line in AMENDMENT.read_text(encoding="utf-8").splitlines() if line]
    if not lines or len({item["amendment_id"] for item in lines}) != len(lines):
        fail("amendment log missing or duplicate ids")
    latest = lines[-1]
    if latest.get("amendment_id") != "PHASE290_DELTA3_MUTABLE_GOAL_STATUS_ROLE_SPLIT":
        fail("latest amendment is not Delta3 role split")
    if latest.get("append_only") is not True:
        fail("amendment is not append-only")
    if latest.get("previous_manifest_semantic_sha256") != PREVIOUS_PREREG_SEMANTIC:
        fail("amendment previous semantic mismatch")
    if latest.get("new_manifest_semantic_sha256") != PREREG_SEMANTIC:
        fail("amendment new semantic mismatch")
    if latest.get("candidate_grid_fold_metric_result_changed") is not False:
        fail("amendment changed frozen experiment/result policy")
    if latest.get("blanket_numeric_authorization") is not False:
        fail("amendment opened blanket numeric gate")
    if latest.get("performance_result_changed") is not False:
        fail("amendment changed performance result")


def verify_execution_outputs() -> Mapping[str, Any]:
    manifest = json.loads(EXECUTION.read_text(encoding="utf-8"))
    expected_scalars = {
        "phase": 290, "schema_version": SCHEMA_VERSION, "lock_id": LOCK_ID,
        "lock_status": LOCK_STATUS, "numeric_status": "ROUTE_LEVEL_LIMITED_NUMERIC_EXECUTED",
        "numeric_authorized": False, "actual_parser_runs": 1,
        "archive_decompression_runs": 0, "official_fit_attempt_count": 95249,
        "spec_evaluation_count": 700,
        "outer_result_rows": 33320, "metric_rows": 40, "performance_claim_created": False,
        "five_percent_claim_created": False, "clean_confirmation_created": False,
        "shadow_cube_created": False, "final_cube_modified": False,
        "phase279_modified": False, "legacy16_rows_used": 0,
        "joint_numeric_authorized": False,
    }
    for key, value in expected_scalars.items():
        if manifest.get(key) != value:
            fail(f"execution invariant mismatch: {key}")
    auth = manifest.get("route_numeric_authorization", {})
    if auth != {
        "blanket_numeric_authorized": False,
        "authorized_route_ids": ["T_GRDP_CROSSREGION_EXPOST_LV"],
        "authorized_route_contract_sha256": ROUTE_CONTRACT_SHA,
        "authorization_report_sha256": DELTA_LOCK_SHA,
        "authorization_csv_sha256": AUTHORIZATION_SHA,
        "target_access_verified_before_parse": True,
    }:
        fail("route numeric authorization receipt drift")
    prereg_receipt = manifest.get("preregistration_hash_receipt", {})
    if prereg_receipt.get("semantic_sha256") != PREREG_SEMANTIC:
        fail("execution preregistration semantic receipt drift")
    expected_baseline_lock = {
        "path": rel(GOAL_STATUS), "sha256": BASELINE_LOCK_GOAL_STATUS_SHA,
        "role": "LOCK_TIME_STATUS_SNAPSHOT_HASH_ONLY", "current_content_may_change": True,
    }
    if manifest.get("baseline_lock_receipt") != expected_baseline_lock:
        fail("execution baseline lock receipt drift")
    if prereg_receipt.get("baseline_lock_receipt") != expected_baseline_lock:
        fail("nested preregistration baseline lock receipt drift")
    expected_current = [{
        "path": rel(GOAL_STATUS), "sha256": sha256_file(GOAL_STATUS),
        "policy": "OBSERVED_CURRENT_AT_EXECUTION_NOT_PREREG_AUTHORITY",
    }]
    if manifest.get("mutable_status_artifact_receipts") != expected_current:
        fail("execution current mutable status receipt drift")
    if prereg_receipt.get("mutable_status_artifact_receipts") != expected_current:
        fail("nested preregistration current mutable status receipt drift")
    physical_receipts = prereg_receipt.get("physical_sources", {})
    if physical_receipts.get("PF_MODS_QUARTERLY_GRDP", {}).get("path") != TEMPORAL_CANONICAL_PATH:
        fail("execution temporal family receipt unmapped")
    if physical_receipts.get("PF_KOSIS_MMS_SUCCESSOR", {}).get("provider_sha256") != MMS_PROVIDER_SHA:
        fail("execution MMS provider receipt drift")
    if physical_receipts.get("PF_KOSIS_MMS_SUCCESSOR", {}).get("processed_sha256") != MMS_PROCESSED_SHA:
        fail("execution MMS derivative receipt drift")
    amendment_receipt = manifest.get("preregistration_amendment_receipt", {})
    if amendment_receipt.get("path") != rel(AMENDMENT):
        fail("execution amendment path receipt drift")
    if amendment_receipt.get("sha256") != sha256_file(AMENDMENT) or amendment_receipt.get("rows") < 1:
        fail("execution amendment hash/row receipt drift")

    panel_fields, panels = read_csv(PANEL_REGISTRY)
    if "panel_id" not in panel_fields or len(panels) != 10:
        fail("panel registry schema/count drift")
    expected_by_axis: dict[str, set[tuple[str, str, str]]] = {axis: set() for axis in ("spatial", "industry", "temporal")}
    for panel in panels:
        for dimension in KEY_DIMENSIONS:
            expected_by_axis[panel["axis"]].add((panel["axis"], panel["panel_id"], dimension))

    for path, (columns, count) in OUTPUTS.items():
        fields, rows = read_csv(path)
        if fields != list(columns) or len(rows) != count:
            fail(f"status output schema/count drift: {rel(path)}")
        expected_gate = ("BLOCKED_SOL_DELTA_REQUIRED" if path == KEY_MANIFEST
                         else "BLOCKED_SOL_LOCK_1")
        if "numeric_gate" in fields and any(row.get("numeric_gate") != expected_gate for row in rows):
            fail(f"numeric gate open in {rel(path)}")
        if path == KEY_MANIFEST:
            if "value" in fields or any(row.get("legacy16_rows_used") != "0" for row in rows):
                fail("key manifest retained values or used legacy16")
            type_counts: dict[str, int] = {}
            for row in rows:
                type_counts[row["record_type"]] = type_counts.get(row["record_type"], 0) + 1
                if row["record_type"] == "REGION_YEAR_SUPPORT":
                    classified = sum(int(row[column]) for column in (
                        "numeric_like_count", "suppression_x_count", "suppression_ellipsis_count",
                        "suppression_dash_count", "missing_count", "other_token_count",
                    ))
                    if classified != int(row["row_count"]):
                        fail("region-year lexical classes do not exhaust support rows")
            if type_counts != {
                "ROUTE_SUMMARY": 5, "REGION_SUPPORT": 16,
                "OFFICIAL_L2_CHILD": 29, "REGION_YEAR_SUPPORT": 1398,
            }:
                fail("key manifest record type counts drift")
            summaries = {row["route_id"]: row for row in rows
                         if row["record_type"] == "ROUTE_SUMMARY"}
            if set(summaries) != set(EXPECTED_KEY_SUMMARIES):
                fail("key manifest route summary set drift")
            for route, expected in EXPECTED_KEY_SUMMARIES.items():
                if any(summaries[route].get(key) != value for key, value in expected.items()):
                    fail(f"key manifest static oracle drift: {route}")
            if summaries["I_MMS_NATIONAL_2020_2024"]["parent_key_status"] != "MISSING_EXPLICIT_C_T06":
                fail("MMS explicit parent status unexpectedly opened")
            if summaries["T_SIDO_GRDP_2015_2025"]["stable_bridge_status"] != (
                "NATIONAL_AND_TARGET_SAME_ACTIVITY_KEYS_PRESENT_SUBTRACTION_NOT_RUN"
            ):
                fail("temporal indicator key-only feasibility drift")
        elif path.name.startswith("phase290_schema_expansion_"):
            axis = path.stem.rsplit("_", 1)[-1]
            identities = {(row["axis"], row["panel_id"], row["key_dimension"]) for row in rows}
            if identities != expected_by_axis[axis]:
                fail(f"status row identity drift: {rel(path)}")
            if axis == "temporal":
                target = [row for row in rows if row["panel_id"] == "T_SIDO_GRDP_2015_2025"]
                if any(row["physical_family"] != "PF_MODS_QUARTERLY_GRDP" for row in target):
                    fail("temporal panel remains family-unmapped")
            if axis in {"spatial", "industry"}:
                mms_rows = [row for row in rows if "MMS" in row["panel_id"] and "SUCCESSOR" in row["panel_id"] or row["panel_id"].startswith("I_MMS")]
                for row in mms_rows:
                    if row["source_hash_status"] != "VERIFIED_RAW_PROVIDER_RECURSIVE_AND_DERIVATIVE_LINEAGE":
                        fail("MMS status row lacks separated lineage receipt")
        if manifest.get("output_hashes", {}).get(rel(path)) != sha256_file(path):
            fail(f"execution output hash mismatch: {rel(path)}")
        if manifest.get("output_row_counts", {}).get(rel(path)) != len(rows):
            fail(f"execution output row receipt mismatch: {rel(path)}")
    for path_text, digest in manifest.get("code_hashes", {}).items():
        if path_text not in CODE_PATHS or sha256_file(ROOT / path_text) != digest:
            fail(f"code hash mismatch/unexpected path: {path_text}")
    if set(manifest.get("code_hashes", {})) != set(CODE_PATHS):
        fail("code hash pathset drift")
    if any(value is not True for value in manifest.get("gitignored_data_paths", {}).values()):
        fail("generated data tracked-or-ignored receipt failed")
    if set(manifest.get("forbidden_numeric_artifact_absence", {}).values()) != {True}:
        fail("forbidden numeric artifact receipt failed")
    access = manifest.get("schema_key_value_access_contract", {})
    if access != {
        "scope": "SCHEMA_KEY_EXPANSION_PRE_AUTH_ONLY",
        "key_columns_read": True, "value_text_lexically_classified": True,
        "numeric_value_conversion_count": 0, "numeric_value_storage_count": 0,
        "target_value_aggregation_count": 0, "model_fit_count": 0,
        "metric_rows": 0, "numeric_unlock": False,
    }:
        fail("schema key value-access contract drift")
    receipts = manifest.get("schema_key_expansion_receipts", {})
    for route, expected in EXPECTED_KEY_SUMMARIES.items():
        if receipts.get(route, {}).get("expanded_key_sha256") != expected["expanded_key_sha256"]:
            fail(f"execution key hash receipt drift: {route}")
        if receipts.get(route, {}).get("numeric_values_parsed") != 0:
            fail(f"execution numeric parse receipt opened: {route}")
    loop1 = manifest.get("loop1_temporal_receipt", {})
    if (loop1.get("authorized_route") != "T_GRDP_CROSSREGION_EXPOST_LV"
            or loop1.get("target_parser_runs") != 1 or loop1.get("parsed_value_rows") != 10472
            or loop1.get("prediction_rows") != 33320
            or loop1.get("metric_rows") != 40
            or loop1.get("candidate_allowlist") != ["T0", "T1", "T2", "T3", "T4"]
            or loop1.get("candidate_grid_fold_changed") is not False):
        fail("Loop1 execution receipt drift")
    if (loop1.get("loop2") is not True or len(loop1.get("loop2_bugfixes", [])) != 6
            or loop1.get("fit_attempt_count") != 95249
            or loop1.get("spec_evaluation_count") != 700
            or loop1.get("operator_block_evaluation_count") != 8330):
        fail("Loop2 bugfix/attempt-count receipt drift")
    target_path = (PROCESSED / "phase211_gyeonggi_2024_2025_grdp_extension" /
                   "phase211_sido_quarterly_xlsx_long.csv")
    if loop1.get("processed_target_sha256") != sha256_file(target_path):
        fail("Loop1 processed target byte hash receipt drift")
    return manifest


def verify_reports_and_forbidden() -> None:
    schema_text = SCHEMA_REPORT.read_text(encoding="utf-8")
    delta_text = DELTA_REPORT.read_text(encoding="utf-8")
    closure_text = KEY_CLOSURE_REPORT.read_text(encoding="utf-8")
    delta3_text = DELTA3_REPORT.read_text(encoding="utf-8")
    for token in (
        "`numeric_authorized`: `false`", "legacy16은 사용하지 않았다",
        "raw provider/recursive digest", "Temporal canonical source path",
    ):
        if token not in schema_text:
            fail(f"schema report token missing: {token}")
    for token in (MMS_PROVIDER_SHA, MMS_RECURSIVE_SHA, TEMPORAL_CANONICAL_PATH):
        if token not in delta_text:
            fail(f"delta report token missing: {token}")
    for token in (PREREG_SEMANTIC, BASELINE_LOCK_GOAL_STATUS_SHA, "candidate/grid/fold/metric/result"):
        if token not in delta3_text:
            fail(f"Delta3 report token missing: {token}")
    for token in (
        "BLOCKED_SOL_DELTA_REQUIRED", "MISSING_EXPLICIT_C_T06",
        EXPECTED_KEY_SUMMARIES["T_SIDO_GRDP_2015_2025"]["expanded_key_sha256"],
        "legacy16", "NUMERIC BLOCKED",
    ):
        if token not in closure_text:
            fail(f"schema key closure report token missing: {token}")
    for path in FORBIDDEN:
        if path.exists():
            fail(f"forbidden numeric artifact exists: {rel(path)}")
    required_reports = {
        REPORTS / "pohang_phase290_spatial_operator_benchmark.md": "NOT_ESTIMABLE_SCHEMA",
        REPORTS / "pohang_phase290_industry_operator_benchmark.md": "NOT_ESTIMABLE_SCHEMA",
        REPORTS / "pohang_phase290_temporal_operator_benchmark.md": "T_GRDP_CROSSREGION_EXPOST_LV",
        REPORTS / "pohang_phase290_cross_panel_transfer.md": "BLOCKED_INDEPENDENT_FAMILY_COUNT",
        REPORTS / "pohang_phase290_joint_operator_benchmark.md": "BLOCKED_UPSTREAM_AND_NEW_LOCK",
        REPORTS / "pohang_phase290_negative_controls.md": "candidate 선택에는 포함하지 않았다",
    }
    execution = json.loads(EXECUTION.read_text(encoding="utf-8"))
    for path, token in required_reports.items():
        if not path.is_file() or token not in path.read_text(encoding="utf-8"):
            fail(f"required Loop1 report missing/token drift: {rel(path)}")
        if execution.get("output_hashes", {}).get(rel(path)) != sha256_file(path):
            fail(f"Loop1 report execution hash drift: {rel(path)}")
    separated = execution.get("post_review_artifact_role_separation", {})
    if (separated.get("sentinel") != "EXTERNAL_POST_REVIEW_ARTIFACTS_NOT_GENERATED_OR_HASHED_BY_BENCHMARK_RUNNER"
            or separated.get("runner_owns_content") is not False):
        fail("post-review artifact role-separation sentinel drift")
    for path_text in separated.get("paths", []):
        if path_text in execution.get("output_hashes", {}):
            fail(f"benchmark runner hashed external post-review artifact: {path_text}")
    if rel(GOAL_STATUS) in execution.get("output_hashes", {}):
        fail("benchmark runner treated mutable goal status as an owned output")


def is_phase290_owned(path: str) -> bool:
    normalized = path.replace("\\", "/").lstrip("./")
    return any(normalized.startswith(prefix) for prefix in (
        "data/processed/phase290_", "data/raw/phase290_", "reports/phase290_",
        "reports/pohang_phase290_", "scripts/run_phase290_", "scripts/verify_phase290_",
        "tests/test_phase290_", "reports/red_team_review_290.md",
        "reports/reproducibility_git_audit_290.md",
    ))


def verify_protection_and_git(manifest: Mapping[str, Any]) -> None:
    authority = json.loads(PHASE287.read_text(encoding="utf-8"))
    expected = authority["protection"]["post"]["protected_paths"]
    if len(expected) != 26 or canonical_sha(expected) != PROTECTED_MAP_SHA:
        fail("protected26 authority drift")
    if {path: path_digest(ROOT / path) for path in expected} != expected:
        fail("protected26 content drift")
    if sha256_file(FINAL_CUBE) != FINAL_CUBE_SHA or path_digest(PHASE279)["sha256"] != PHASE279_SHA:
        fail("P0/P1 drift")
    names = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=ROOT,
                           text=True, capture_output=True, check=True).stdout.splitlines()
    if not set(STAGED_11).issubset(names):
        fail("frozen staged11 missing")
    if any(not is_phase290_owned(path) for path in names if path not in STAGED_11):
        fail("unrelated staged extra")
    patch = subprocess.run(["git", "diff", "--cached", "--binary", "--", *STAGED_11],
                           cwd=ROOT, capture_output=True, check=True).stdout
    if sha256_bytes(patch) != STAGED_PATCH_SHA:
        fail("staged11 restricted patch drift")
    protected_manifest = manifest.get("protection", {})
    for side in ("pre", "post"):
        if protected_manifest.get(side, {}).get("protected", {}).get("protected_map_sha256") != PROTECTED_MAP_SHA:
            fail(f"execution protected map receipt drift at {side}")
        if protected_manifest.get(side, {}).get("staged_11", {}).get("cached_patch_sha256") != STAGED_PATCH_SHA:
            fail(f"execution staged patch receipt drift at {side}")
    for command in (("git", "diff", "--check"), ("git", "diff", "--cached", "--check")):
        proc = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
        if proc.returncode:
            fail(f"{' '.join(command)} failed: {proc.stdout}{proc.stderr}")


def main() -> None:
    verify_preregistration()
    verify_amendment()
    verify_source_key_oracles()
    verify_loop1_numeric_outputs()
    manifest = verify_execution_outputs()
    verify_reports_and_forbidden()
    verify_protection_and_git(manifest)
    print("Phase290 Delta3 mutable-status role split independent verification: PASS")


if __name__ == "__main__":
    main()
