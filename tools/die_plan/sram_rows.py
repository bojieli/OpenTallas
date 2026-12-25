#!/usr/bin/env python3
"""sram_rows.py PLAN_IN PLAN_OUT REPORT --types RE [--off 20] [--root TREE]      (S81-WIDEN-BIND 12-08, PD-AUDIT S81-2)
Register banks (clock.soft_reg_banks) standing within --off um of a LONG edge of an SRAM 512x128 (u_vp.u_b0 / u_b1; the SRAM has no
pins there) are moved to >= --off um off that edge: nearest legal lattice translate (leaf_resite.legalise: inside the outline, clear
of every hard core, of the SRAM keep-out and of every other bank), a lane bank takes its station with it (stations_to_banks).
A type whose check fails keeps its base rows.  Outline, pins, cycles unchanged."""
import argparse, copy, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leaf_resite as X  # noqa: E402


def sram_boxes(t):
    out = []
    for h in t["hard_cores"]:
        if re.search(r"u_vp\.u_b[01]$", h["inst"]):
            w, hh = h["outline_um"]
            if h.get("orient") in ("R90", "R270"):
                w, hh = hh, w
            x, y = h["origin_um"]
            out.append((h["inst"], x, y, x + w, y + hh))
    return out


def clear_type(tn, t, off):
    base = copy.deepcopy(t)
    banks = (t.get("clock") or {}).get("soft_reg_banks") or []
    S = sram_boxes(t)
    keep = []
    for _, x0, y0, x1, y1 in S:
        keep.append((x0, y0 - off, x1, y1 + off) if (x1 - x0) >= (y1 - y0) else (x0 - off, y0, x1 + off, y1))
    hard = X.hard_rects(t) + keep
    moved, left = [], []
    todo = [b for b in banks if any(X.hit(X.bank_box(b), k) for k in keep)]
    for b in todo:
        occ = X.Occ()
        for o in banks:
            if o is not b:
                for c in X.cells(o["bit_sites_um"], o["bit_site_cell_um"]):
                    occ.add(c)
        d = X.legalise(t, b["bit_sites_um"], b["bit_site_cell_um"], (0.0, 0.0), hard, occ, reach=3 * off)
        if d is None or (abs(d[0]) < 1e-9 and abs(d[1]) < 1e-9):
            left.append(b["id"]); continue
        b["bit_sites_um"] = X.shift_sites(b["bit_sites_um"], d[0], d[1])
        moved.append(dict(bank=b["id"], dx=round(d[0], 3), dy=round(d[1], 3)))
    r = dict(type=tn, srams=len(S), banks_on_long_edges=len(todo), moved=len(moved), left=left, moves=moved)
    try:
        r["stations_to_banks"] = X.stations_to_banks(t, base)
        c = X.check_type(tn, t, base)
        still = [b["id"] for b in banks if any(X.hit(X.bank_box(b), k) for k in keep)]
        r["still_on_edge"] = len(still)
        if not c["pass"]:
            raise ValueError("check: " + "; ".join(c["fail"][:4]))
        r["result"] = "moved" if moved else "nothing to move"
        if moved:
            t["note"] = t.get("note", "") + f" | S81-WIDEN-BIND 12-08: {len(moved)} register bank(s) moved >= {off:g} um off the SRAM long edges (sram_rows.py)"
    except ValueError as e:
        t.clear(); t.update(base); r["result"] = f"REFUSED {e}"
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("plan"); ap.add_argument("out"); ap.add_argument("report")
    ap.add_argument("--types", required=True); ap.add_argument("--off", type=float, default=20.0); ap.add_argument("--root")
    a = ap.parse_args(argv)
    P = json.load(open(a.plan)); X.plan_env(a.plan, a.root)
    rep = [clear_type(tn, t, a.off) for tn, t in P["partition_types"].items() if re.search(a.types, tn)]
    json.dump(rep, open(a.report, "w"), indent=1)
    for r in rep:
        print("SRAM_ROWS", r["type"], r["result"], "banks on long edges", r["banks_on_long_edges"], "moved", r["moved"], "left", len(r["left"]), "still", r.get("still_on_edge"), "stations", len(r.get("stations_to_banks") or []))
    if any(r["result"] == "moved" for r in rep):
        json.dump(P, open(a.out, "w"), separators=(",", ":"))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
