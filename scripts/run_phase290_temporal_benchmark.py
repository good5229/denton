#!/usr/bin/env python3
"""Fail-closed Phase290 temporal schema-gate wrapper."""
from run_phase290_pohang_retrospective_multiresolution_operator_benchmark import (
    ContractError, status_only_entrypoint,
)

if __name__ == "__main__":
    try:
        status_only_entrypoint("temporal")
    except ContractError as exc:
        raise SystemExit(f"Phase290 temporal wrapper FAIL: {exc}") from exc
