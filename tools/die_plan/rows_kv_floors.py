#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): rows_kv_floors.py IN OUT REPORT --floors FLOORS.json     (KV-AREA-C1 12-08)      |      --make PLAN FLOORS.json
PRESENT-count floor: for every rebuilt type the plan must still carry at least as many internal station rows / station registers /
ft registers / PV pass-through rows / relay_depth rows as the proven offline chain (a row that silently adds nothing -- hub row without
connectivity: 0 link stations -- passes every "missing" baseline; it fails here).  The plan is copied unchanged; below a floor: rc 1."""
import argparse, json, re, sys
from pathlib import Path

REBUILT = r"^kv3_(hg($|_)|pv|hub_(C|Wo|Eo|Wi|Ei)$|sys_c$|io_ft)"


def counts(t):
    ist = t.get("internal_stations") or []
    return dict(station_rows=len(ist), station_regs=sum(len(s.get("regs_um") or []) for s in ist),
                ft_regs=sum(len(s.get("regs_um") or []) for s in t.get("ft_slots") or []),
                passthrough_rows=sum("face-to-face pass-through" in (s.get("note") or "") for s in ist),
                relay_depth_rows=len(t.get("relay_depth") or []))


def below(plan, floors):
    bad = []
    for tn, f in floors.items():
        t = plan["partition_types"].get(tn)
        if t is None:
            bad.append((tn, "type absent"))
            continue
        c = counts(t)
        bad += [(tn, k, c[k], "<", v) for k, v in f.items() if c[k] < v]
    return bad


if __name__ == "__main__":
    if sys.argv[1:2] == ["--make"]:
        p = json.loads(Path(sys.argv[2]).read_text())["partition_types"]
        f = {tn: counts(t) for tn, t in p.items() if re.match(REBUILT, tn)}
        Path(sys.argv[3]).write_text(json.dumps(f, indent=1) + "\n")
        tot = {k: sum(v[k] for v in f.values()) for k in next(iter(f.values()))}
        print("KV_FLOORS made types", len(f), tot, "hub_Wi", f.get("kv3_hub_Wi"), "v1p2", f.get("kv3_hg_v1p2"))
        sys.exit(0)
    ap = argparse.ArgumentParser()
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report"); ap.add_argument("--floors", required=True)
    a = ap.parse_args()
    text = Path(a.plan_in).read_text()
    floors = json.loads(Path(a.floors).read_text())
    plan = json.loads(text)
    bad = below(plan, floors)
    # a kit view has no gate work/ directory: a clock sink-bins file must be a tree-relative path after the rebin row
    bad += [(tn, "absolute sink_bins_file", (t.get("clock") or {}).get("sink_bins_file")) for tn, t in plan["partition_types"].items()
            if str((t.get("clock") or {}).get("sink_bins_file") or "").startswith("/")]
    Path(a.plan_out).write_text(text)
    Path(a.report).write_text(json.dumps(dict(below=bad, violations=[], tap_types=[], intended_drops=[]), indent=1) + "\n")
    print("KV_FLOORS types checked", len(floors), "below floor", len(bad), json.dumps(bad[:8]))
    sys.exit(1 if bad else 0)
