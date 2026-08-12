from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VERIFY_PATH = ROOT / "scripts/verify_phase293_official_submission_package.py"


def load_verifier():
    spec = importlib.util.spec_from_file_location("phase293_verifier", VERIFY_PATH)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_phase293_package_contract() -> None:
    assert load_verifier().main() == 0


def test_builder_contains_no_network_or_experiment_runner() -> None:
    source = (ROOT / "scripts/build_phase293_official_submission_package.py").read_text(encoding="utf-8")
    forbidden = ("requests.get", "urllib.request", "subprocess.run", "fit(", "predict(", "web.run")
    assert all(token not in source for token in forbidden)


def test_final_files_do_not_claim_unsigned_forms_are_ready() -> None:
    final = ROOT / "submission/2026_pohang_data_idea/final"
    assert (final / "붙임2_아이디어계획서.pdf").is_file()
    assert len(list(final.glob("*USER_INPUT_REQUIRED_SIGNATURE_REQUIRED.pdf"))) == 3
    assert not (final / "붙임1_참가신청서.pdf").exists()
    assert not (final / "붙임3_개인정보동의서.pdf").exists()
    assert not (final / "붙임4_참가서약서.pdf").exists()


def test_verifier_has_visible_render_guard() -> None:
    source = VERIFY_PATH.read_text(encoding="utf-8")
    assert "dark_pixels_in_pdf_rect" in source
    assert "page1 summary visible text" in source
    assert "OFFICIAL_FONT_GLYPH_OUTLINES" in source
