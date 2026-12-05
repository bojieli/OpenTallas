"""Generate private t74 bind inputs that specialize the VP before it dissolves."""
import argparse
import json
from pathlib import Path


def specialize(plan, manifest):
    # The existing per-type override acts only on surviving leaf instances.
    # This probe emits t74 only. Its source specialization is die-wide.
    rows = plan["partition_types"]
    if "ot_s81sl_vp" not in manifest["dissolve"]:
        raise ValueError("expected the dissolved VP configuration")
    requested = rows["ot_s81sl_leaf__t74"]["verilog_defines"]
    for name in ["OT_S81SL_VP_XSWPRE", "OT_S81SL_VP_XRB"]:
        if name not in requested:
            raise ValueError(f"t74 plan does not request {name}")
    for desc in rows.values():
        rules = desc.get("leaf_params", [])
        keep = []
        for rule in rules:
            if rule.get("module") == "ot_s81sl_vp":
                if rule.get("params") != {"RDX": 1, "HIDD": 1}:
                    raise ValueError(f"unexpected VP override: {rule}")
            else:
                keep.append(rule)
        if len(keep) != len(rules):
            if keep:
                desc["leaf_params"] = keep
            else:
                del desc["leaf_params"]
    for name in ["OT_S81SL_VP_XSWPRE", "OT_S81SL_VP_XRB", "OT_S81SL_VP_HIDD"]:
        if name not in manifest["defines"]:
            manifest["defines"].append(name)
    if "OT_S81SL_VP_RDX" in manifest["defines"]:
        raise ValueError("this cycle-preserving probe requires RDX off")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ["plan", "manifest", "out_plan", "out_manifest"]:
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    plan = json.loads(args.plan.read_bytes())
    manifest = json.loads(args.manifest.read_bytes())
    specialize(plan, manifest)
    for path, value in [(args.out_plan, plan), (args.out_manifest, manifest)]:
        with path.open("x") as stream:
            json.dump(value, stream, separators=(",", ":"))
            stream.write("\n")
