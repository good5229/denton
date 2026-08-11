#!/usr/bin/env python3
"""Read-only industry wrapper for the integrated Phase289 blocked runner."""

from run_phase289_multiresolution_analog_validation import ContractError, axis_audit_entrypoint


if __name__ == "__main__":
    try:
        axis_audit_entrypoint("industry")
    except ContractError as exc:
        raise SystemExit(f"Phase289 industry blocked audit FAIL: {exc}") from exc
