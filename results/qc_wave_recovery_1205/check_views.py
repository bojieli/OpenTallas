"""Check both child models with the wave's parent-plan and signed-view predicates."""
import argparse
import hashlib
import json
import sys
from pathlib import Path


def run(plan_path, parent, src, providers):
    sys.path.insert(0, str(src / "tools/autopilot"))
    import prov_view as wave

    plan = json.loads(plan_path.read_bytes())
    modules = {"qfd_dv_s8x_btab", "qfd_dv_s8x_prog"}
    validated = {}
    for entry, kind in wave.needed(plan, parent):
        module = entry.get("module")
        if module not in modules:
            continue
        folder = providers / module
        pins = wave.plan_pins(entry, str(plan_path.parent))
        if not pins:
            raise ValueError(f"missing parent-plan pin table for {module}")
        lef = wave.resolve(entry.get("lef"), [str(src), str(plan_path.parent)]) if kind == "noview" else None
        if kind == "noview" and not lef:
            raise ValueError(f"missing planned LEF for {module}")
        ok, why = wave.check_routed(str(folder), module, entry, pins, lef, str(src))
        signed = wave.signed_view_ok(str(folder), module, {"counted": True}, lef)
        if not ok or not signed:
            raise ValueError(f"{module} acceptance failed: {why}, signed={signed}")
        validated[module] = {"plan_pins": len(pins), "check_routed": why, "signed_record": signed}
    if set(validated) != modules:
        raise ValueError(f"{parent} resolved {sorted(validated)}")
    return {"parent": parent, "plan_sha256": hashlib.sha256(plan_path.read_bytes()).hexdigest(), "children": validated}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("parent")
    parser.add_argument("src", type=Path)
    parser.add_argument("providers", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.plan, args.parent, args.src, args.providers), indent=2))
