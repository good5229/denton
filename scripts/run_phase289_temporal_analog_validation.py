#!/usr/bin/env python3
"""Read-only temporal wrapper for the integrated Phase289 blocked runner."""

from run_phase289_multiresolution_analog_validation import ContractError, axis_audit_entrypoint


if __name__ == "__main__":
    try:
        axis_audit_entrypoint("temporal")
    except ContractError as exc:
        raise SystemExit(f"Phase289 temporal blocked audit FAIL: {exc}") from exc
