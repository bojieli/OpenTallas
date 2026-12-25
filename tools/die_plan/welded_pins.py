"""welded_pins.py: the pure judge of the WELDED-PIN check of the internal hold ECO (TOOLFIX 12-24, COORD-approved).

The ECO moves the capture pin of one macro onto a new hold_int net.  If a shape of that pin touches or overlaps (gap <= 0) a shape of
another macro's pin, or of a die port, on the SAME layer, the two pins end on two nets: a short per weld (pvd9381c1d: u_ha/oerr M4 ends
where u_c/r_err_a M4 starts, 35 shorts = 35 hold ends).  Classes (nm, per SHAPE pair, never bounding boxes):
  welded     gap <= 0 (shared edge, shared corner or overlap), different owner, same layer, different net after the ECO -> REFUSED, no buffer
  too close  0 < gap < the layer minimum of pin_gap_rules.pair_gap_nm            -> WARNING only (exists without the ECO)
Same net after the ECO: not welded (post_net label equal).  Same instance (a macro's own pins) is not judged.
Pins are dicts: inst (None for a die port), pin, net, shapes [(layer, (x0, y0, x1, y1))] in nm of the die frame.
"""
import pin_gap_rules as PR


def shape_gap(a, b):
    """(dx, dy): separation of two rects along each axis; both <= 0 means they touch or overlap"""
    return max(b[0] - a[2], a[0] - b[2]), max(b[1] - a[3], a[1] - b[3])


def post_label(pin, candidates):
    """net a pin sits on after the ECO: a candidate moves onto its own new hold_int net, anything else keeps its net"""
    if (pin["inst"], pin["pin"]) in candidates:
        return "hold_int:%s/%s" % (pin["inst"], pin["pin"])
    return pin["net"]


def _desc(p, layer, r):
    return {"owner": p["inst"] if p["inst"] is not None else "<die port>", "pin": p["pin"], "net": p["net"], "layer": layer, "rect": list(r)}


def judge(cands, others, table=None):
    """cands: capture pins the ECO would move; others: every pin near them (macros and die ports; may contain the candidates themselves).
    -> {"welded": [one entry per candidate pin], "too_close": [pair entries], "welded_pins": n, "welded_pairs": n, "too_close_pairs": n}"""
    cset = {(c["inst"], c["pin"]) for c in cands}
    welded, close = [], []
    for c in cands:
        mine = post_label(c, cset)
        partners = []
        for o in others:
            if o["inst"] == c["inst"] and o["inst"] is not None:
                continue
            same_net_after = post_label(o, cset) == mine and mine is not None
            for lc, rc in c["shapes"]:
                for lo, ro in o["shapes"]:
                    if lo != lc:
                        continue
                    dx, dy = shape_gap(rc, ro)
                    if dx <= 0 and dy <= 0:
                        if not same_net_after:
                            partners.append({"cand_shape": _desc(c, lc, rc), "partner": _desc(o, lo, ro)})
                    elif not same_net_after:
                        try:
                            g, kind, m = PR.pair_gap_nm(rc, ro, lc, table)
                        except PR.RuleError:
                            continue
                        if 0 < g < m:
                            close.append({"cand_shape": _desc(c, lc, rc), "partner": _desc(o, lo, ro), "gap_nm": g, "min_nm": m, "kind": kind})
        if partners:
            welded.append({"inst": c["inst"], "pin": c["pin"], "net": c["net"], "touching": partners})
    return {"welded": welded, "too_close": close, "welded_pins": len(welded),
            "welded_pairs": sum(len(w["touching"]) for w in welded), "too_close_pairs": len(close)}


def verdict(rep):
    """(exit code, summary) of the run: 0 = nothing welded; 4 = refused, the summary carries `welded N` exactly"""
    n = rep["welded_pins"]
    if not n:
        return 0, "welded 0"
    first = rep["welded"][0]
    t = first["touching"][0]
    return 4, "welded %d capture pin(s), nothing inserted; first %s/%s %s %s touches %s/%s" % (
        n, first["inst"], first["pin"], t["cand_shape"]["layer"], t["cand_shape"]["rect"], t["partner"]["owner"], t["partner"]["pin"])
