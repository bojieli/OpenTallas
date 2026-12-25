"""Read-only QC STM1 RX adoption check on a generation host.

Pass the candidate kit_wave.json. Read the configured plan and the sidecar
in the configured source tree. This checks the RX row and the raw plan pin.
It does not establish bind, physical fit, or timing.
"""
import argparse
import hashlib
import json
from pathlib import Path

import rows_qc_stm1_rxstage as row

SIDECAR = Path("physical/die_plan/qwen_compute/qc_start_1106/runtime/zz_sidecar_n46r4_final_preview.json")


def verify(wave):
    qc = wave["dies"]["qwen_compute"]
    plan = Path(qc["plan"])
    src = Path(qc["src"])
    if not plan.is_absolute() or not src.is_absolute():
        raise ValueError("expected absolute plan and src paths")
    raw = plan.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != qc["plan_sha256"]:
        raise ValueError(f"plan SHA mismatch at {plan}, got {digest}")
    part = json.loads(raw)["partition_types"][row.TYPE]
    for key, value in row.PLAN_KEYS.items():
        if type(part.get(key)) is not type(value) or part[key] != value:
            raise ValueError(f"{row.TYPE} requires {key}={value!r}")
    side = src / SIDECAR
    side_bytes = side.read_bytes()
    relay = json.loads(side_bytes)["count_aligned"]["parts"][row.REGION]
    expected = dict(row.SIDECAR_BASE, stages=row.SIDECAR_STAGES)
    if relay != expected or type(relay["stages"]) is not int:
        raise ValueError(f"{side} requires {row.REGION} relay {expected!r}")
    return {"plan": str(plan), "plan_sha256": digest, "sidecar": str(side),
            "sidecar_sha256": hashlib.sha256(side_bytes).hexdigest()}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wave", type=Path)
    args = parser.parse_args(argv)
    try:
        print(json.dumps(verify(json.loads(args.wave.read_bytes())), sort_keys=True))
    except (KeyError, OSError, ValueError, TypeError, AttributeError) as exc:
        parser.error(f"QC STM1 adoption check failed at {args.wave} ({exc})")


if __name__ == "__main__":
    main()
