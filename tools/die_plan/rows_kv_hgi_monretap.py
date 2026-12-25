#!/usr/bin/env python3
"""rows_kv_hgi_monretap.py PLAN_IN PLAN_OUT REPORT [--types RE] [--sidecar IN --sidecar-out OUT]

KV-AREA-RST, OPTIONAL (not applied anywhere: the KV owner may take it at an hgi rebuild instead of in-block stages).
A seam collector monitor (u_cland_monitor_<i>, band monitor_<i>) takes its reset from a copy of the tree relay named by
landing_contract.collector_children[i].node.  Where the SOLVED relay of that name is over 405 um from the band, re-tap to the
nearest rst_n_t<k> relay of the SAME depth (same release cycle).  Edits node / tap in the plan and, when given, in the landing
sidecar copy (the bind reads the sidecar).  No outline, pin, band or cycle change; the hgi netlist changes: rebuild."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
REACH = 405.0


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def pick(relays, node, mid):
    """-> (old row, new row) of the solved relays [{q, d, xy, depth}], or None when the node is within reach"""
    by = {r["q"]: r for r in relays}
    old = by.get(node)
    if old is None or man(mid, old["xy"]) <= REACH:
        return None
    cand = [r for q, r in by.items() if re.fullmatch(r"rst_n_t\d+", q) and r["depth"] == old["depth"]]
    if not cand:
        raise ValueError(f"{node}: no tap relay of depth {old['depth']}")
    new = min(cand, key=lambda r: (man(mid, r["xy"]), r["q"]))
    if man(mid, new["xy"]) > REACH:
        raise ValueError(f"{node}: nearest same-depth tap {new['q']} is {man(mid, new['xy']):.0f} um from the monitor")
    return old, new


def retap(raw, trees, types_re, side=None):
    """trees(type) -> solved relay rows; edits raw (and side) in place -> report rows"""
    out = []
    for tn, t in sorted(raw["partition_types"].items()):
        lc = (t.get("clock") or {}).get("landing_contract") or {}
        if not re.search(types_re, tn) or not lc.get("collector_children"):
            continue
        relays = None
        for ch in lc["collector_children"]:
            band = lc.get("bands", {}).get(f"monitor_{ch['index']}")
            if not ch.get("seam") or not band:
                continue
            relays = relays or trees(tn)
            r = band["rect_um"]
            mid = ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
            got = pick(relays, ch["node"], mid)
            if not got:
                continue
            old, new = got
            tap = int(new["q"][len("rst_n_t"):])
            row = dict(type=tn, monitor=f"u_cland_monitor_{ch['index']}", old=old["q"], new=new["q"], depth=old["depth"],
                       old_um=round(man(mid, old["xy"])), new_um=round(man(mid, new["xy"])), old_parent=old["d"],
                       new_parent=new["d"], old_xy=list(old["xy"]), new_xy=list(new["xy"]), sidecar="not given")
            ch["node"], ch["tap"] = new["q"], tap
            if side is not None:
                hit = [c for c in ((side.get("collector") or {}).get("types", {}).get(tn) or {}).get("children", [])
                       if c.get("index") == ch["index"]]
                if len(hit) != 1:
                    raise ValueError(f"{tn}: sidecar has no single child {ch['index']}")
                row["sidecar"] = f"{hit[0].get('node')} -> {new['q']}"
                hit[0]["node"], hit[0]["tap"] = new["q"], tap
            out.append(row)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--types", default=r"^kv3_hgi_v[3467]$")
    ap.add_argument("--sidecar"), ap.add_argument("--sidecar-out")
    a = ap.parse_args(argv)
    if bool(a.sidecar) != bool(a.sidecar_out) or (a.sidecar and Path(a.sidecar).resolve() == Path(a.sidecar_out).resolve()):
        raise SystemExit("--sidecar needs a different --sidecar-out")
    import reset_tree as RT
    import schema as S
    raw = json.loads(Path(a.plan_in).read_text())
    P = S.Plan(json.loads(Path(a.plan_in).read_text()))
    side = json.loads(Path(a.sidecar).read_text()) if a.sidecar else None
    rows = retap(raw, lambda tn: RT.for_type(P, tn)["relays"], a.types, side)
    Path(a.plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    if side is not None:
        Path(a.sidecar_out).write_text(json.dumps(side, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(dict(row="KV-HGI-MONRETAP", retaps=rows), indent=1) + "\n")
    for r in rows:
        print("MONRETAP", r["type"], r["monitor"], f"{r['old']}({r['old_um']}um, d={r['old_parent']}) -> {r['new']}({r['new_um']}um, d={r['new_parent']}) depth {r['depth']} sidecar {r['sidecar']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
