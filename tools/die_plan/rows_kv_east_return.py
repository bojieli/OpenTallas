"""Apply the guarded KV east-return plan and landing-sidecar rows in a gate fork."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plan_patch import apply_row


def read(path):
    return json.loads(path.read_bytes())


def replace_json(path, value):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as out:
        json.dump(value, out, separators=(",", ":"))
        out.write("\n")
    os.replace(out.name, path)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("plan_in", type=Path)
    cli.add_argument("plan_out", type=Path)
    cli.add_argument("report", type=Path)
    cli.add_argument("--asbuilt", type=Path, required=True)
    cli.add_argument("--patches", type=Path, required=True)
    cli.add_argument("--side-patch", type=Path, help="guarded sidecar row for a later strip revision")
    args = cli.parse_args()
    side = Path(read(args.asbuilt)["clock_landing_table"]).resolve()
    if args.plan_in.resolve() == args.plan_out.resolve():
        cli.error("use a distinct output plan")
    plan_patch = read(args.patches / "plan.json")
    side_patch = read(args.side_patch or (args.patches / "side.json"))
    # Check both inputs before publishing either. All changes are confined to
    # the gate fork, including an atomic replacement of its landing sidecar.
    plan = apply_row(read(args.plan_in), plan_patch)
    table = apply_row(read(side), side_patch)
    replace_json(args.plan_out, plan)
    replace_json(args.report, {
        "types": ["kv3_hgi", "kv3_pv", "kv3_pve"],
        "return_lanes": ["L411", "L475"],
        "companion_lanes": ["L408", "L472"],
        "plan_ops": len(plan_patch["ops"]),
        "sidecar_ops": len(side_patch["ops"]),
    })
    replace_json(side, table)


if __name__ == "__main__":
    main()
