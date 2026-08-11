#!/usr/bin/env python3
"""Fail-closed Phase290 cross-panel transfer wrapper."""
from run_phase290_pohang_retrospective_multiresolution_operator_benchmark import (
    ContractError, status_only_entrypoint,
)

if __name__ == "__main__":
    try:
        status_only_entrypoint("transfer")
    except ContractError as exc:
        raise SystemExit(f"Phase290 transfer wrapper FAIL: {exc}") from exc
