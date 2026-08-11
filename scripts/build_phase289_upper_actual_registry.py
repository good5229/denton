#!/usr/bin/env python3
"""Read-only Phase289 upper-actual registry audit.

The registry is council-owned evidence and must not be rebuilt after Sol's
no-pivot decision.  This compatibility entry point delegates to the integrated
fail-closed auditor and performs no write.
"""

from run_phase289_multiresolution_analog_validation import (
    ContractError,
    registry_audit_entrypoint,
)


if __name__ == "__main__":
    try:
        registry_audit_entrypoint()
    except ContractError as exc:
        raise SystemExit(f"Phase289 registry audit FAIL: {exc}") from exc
