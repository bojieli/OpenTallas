#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): rows_kv_c4fix.py PLAN_IN PLAN_OUT REPORT [--refit-lib DIR]   (KV-AREA-C1 gate C4; after the station row, before start_settle)
(1) kv3_hub_C core chains ahub.fr_{rz,epoch,valid}|pvfin_lo.*: ranks on the two 1.3 mm hops (rows_kv_stretch_ist.refit); refused unless
    the three chains of the bundle get the same count.
(2) internal_stations whose bit_sites_um count differs from regs_um (stages added by STREET-RULE-1 without sites): the optional
    bit_sites_um / bit_site_cell_um are dropped and re-sited by the kit flow (the rigid_refloor rule)."""
import json, re, sys
from pathlib import Path


def main(argv):
    pin, pout, report = argv[:3]
    lib = Path(argv[argv.index("--refit-lib") + 1]) if "--refit-lib" in argv else Path(__file__).resolve().parent
    sys.path.insert(0, str(lib))
    import rows_kv_stretch_ist as IST
    raw = json.loads(Path(pin).read_text())
    t = raw["partition_types"]["kv3_hub_C"]
    chains = [e for e in t.get("internal_stations") or [] if re.match(r"ahub\.fr_(rz|epoch|valid)\|pvfin_lo\.", e.get("conn", ""))]
    if len(chains) != 3:
        raise SystemExit("KV_C4FIX: expected the 3 ahub.fr -> pvfin_lo chains, found %d" % len(chains))
    added = {e["conn"]: IST.refit(e, t, 395.0) for e in chains}
    if len(set(added.values())) != 1:
        raise SystemExit("KV_C4FIX: unequal additions on one bundle: %s" % added)
    dropped = {}
    for tn, ty in raw["partition_types"].items():
        for e in ty.get("internal_stations") or []:
            b, r = e.get("bit_sites_um"), e.get("regs_um")
            if b is not None and r is not None and len(b) != len(r):
                e.pop("bit_sites_um"); e.pop("bit_site_cell_um", None)
                e["note"] = (e.get("note") or "") + " | KV-C4FIX: optional bit_sites_um dropped (count != regs_um), re-sited by the kit flow"
                dropped[tn] = dropped.get(tn, 0) + 1
    Path(pout).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(dict(hub_C_ranks_added=added, bit_sites_dropped=dropped, violations=[], intended_drops=[
        "partition_types.%s.internal_stations*.bit_sites_um* # KV-C4FIX" % tn for tn in dropped], tap_types=[]), indent=1) + "\n")
    print("KV_C4FIX hub_C ranks added", json.dumps(added), "| chains with bit_sites dropped", json.dumps(dropped), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
