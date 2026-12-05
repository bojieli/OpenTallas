"""Reconcile t74 VP high-stage site counts with its HIDD-enabled bound RTL."""
import argparse
import fnmatch
import hashlib
import json
from pathlib import Path
import re

from core_station_inventory import native_banks
from soft_reg_banks import validated_banks


def centered_sites(sites, count):
    """Keep legal original sites closest to the original bank centroid, in site order."""
    cx = sum(x for x, _ in sites) / len(sites)
    cy = sum(y for _, y in sites) / len(sites)
    ordered = sorted(range(len(sites)), key=lambda i: abs(sites[i][0] - cx) + abs(sites[i][1] - cy))
    return [sites[i] for i in sorted(ordered[:count])]


def reconcile(typ, bound):
    inventory = {b["id"]: b for b in native_banks(bound)}
    rows = typ["clock"]["soft_reg_banks"]
    if set(inventory) != {r["id"] for r in rows}:
        raise ValueError("t74 declared and realized bank identities differ")
    hi_pattern = re.compile(r"g_u_lf4_u_vp_g_ln_(\d+)_u_cst_hi_gd_s_(\d+)_u")
    stages = {(int(m[1]), int(m[2])) for name, bank in inventory.items()
              if (m := hi_pattern.fullmatch(name)) and bank["flops"] == 134}
    if stages != {(lane, stage) for lane in range(16) for stage in range(3)}:
        raise ValueError("expected 48 realized 134-bit VP high stages")
    changed = []
    sha = hashlib.sha256(bound.encode()).hexdigest()
    for row in rows:
        bank = inventory[row["id"]]
        count = bank["flops"]
        sites = row["bit_sites_um"]
        if count == len(sites):
            continue
        if (len(sites), count) != (257, 134) or not hi_pattern.fullmatch(bank["id"]):
            raise ValueError("unexpected bank width change: " + bank["id"])
        if not all(fnmatch.fnmatchcase(r["name"], row["cell_glob"]) for r in bank["registers"]):
            raise ValueError("bank glob misses a realized register: " + bank["id"])
        row["bit_sites_um"] = centered_sites(sites, count)
        row["source"] = "nativeRTL:" + sha + "#" + bank["id"]
        changed.append(bank["id"])
    validated_banks(typ)
    return changed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ["plan", "bound", "output"]:
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    plan = json.loads(args.plan.read_bytes())
    changed = reconcile(plan["partition_types"]["ot_s81sl_leaf__t74"], args.bound.read_text())
    with args.output.open("x") as out:
        json.dump(plan, out, separators=(",", ":"))
        out.write("\n")
    print(f"{len(changed)} HIDD bank inventories reconciled: {len(changed) * (257 - 134)} sites released")
