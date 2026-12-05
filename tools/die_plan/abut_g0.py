#!/usr/bin/env python3
"""NO-ABUTMENT G0 rule (COL-ABUT 12-05): hard macros inside a partition type may not abut (or leave less than a routable
channel) when their facing faces carry pins that do not cross straight to the other macro.

    abut_g0.py plan PLAN.json [--types T1,T2 | --match RE] [--repo ROOT] [--out PAIRS.json] [--tsv PAIRS.tsv]
    abut_g0.py kit KIT_DIR [...]        edge-obstruction DETAIL_ROUTE hooks (kit_contract.edge_obstruction_hooks)
    abut_g0.py strip-hooks KIT_DIR      removes ONLY the marked edge-obstruction hook lines from KIT_DIR/config.mk

PAIR RULE.  Boxes are the placed boxes (origin_um + track_offset_um, outline after orient).  Two hard cores whose
projections overlap on one axis FACE each other with gap g.  Only pairs with g < channel_um (kit_contract.MIN_CHANNEL_UM,
10.8 um) are judged:
    overlap      boxes intersect by area                                                      violation
    no_channel   unrouted facing pins >= dense_pins (16)                                      violation
    abutted      g <= 1 nm and >= dense_pins pin PAIRS sit pin on pin (connection by abutment)   violation
    sparse       anything else under channel_um (fewer than dense_pins unrouted facing pins)  legal
    no_pins      a core of the pair has no pin table: reported, never a PASS and never a violation
"unrouted" = signal pins (no clk / strap) within edge_um of the facing face, inside the shared span, that have no partner
pin on the other face at the same along-face coordinate (+-align_um): such a pin needs a track that runs ALONG the slot.
A net made by abutment is a wire with no place for a cell: no repair buffer, no hold pad, no ECO (S81-COL-SEAMPAD
12-03: 267 FF hold endpoints on the abutted BF seam of the column DBs, post-route pad driver unproven), and the router
works its two pins at the macro edge (REDESIGN-COL 12-03 design decision: >= 12.96-um channels, no connection by
abutment).  die.abut_connected_ok = true keeps a plan's pin-on-pin pairs legal (a signed abutted pair).

need_um in the report = max(channel_um, unrouted x 0.048 / (3 layers x 0.6 fill)) snapped up to 4.32.

WHY (measured, S81 BF wing, BFWING-ROUTE 12-05): with the halves abutted to col3_c the kits patched the edge with
temporary M4/M5 route blockages (edge_obs.py); every arm that carried them stayed at hundreds of router violations,
the same wing with a 12.96-um channel and no blockage reached 1 router violation in under 10 iterations.

G0: check.py --abut-rule warn (default, report only) | error | off; die.abut_rule = "error" in a plan raises it.
"""
import argparse
import collections
import gzip
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_supply as RS  # noqa: E402
import kit_contract as KC  # noqa: E402

SCHEMA = "opentallas.abut_g0.v1"
DEFAULTS = dict(channel_um=KC.MIN_CHANNEL_UM, dense_pins=16, edge_um=1.0, align_um=0.012, pin_pitch_um=0.048,
                street_layers=3.0, street_fill=0.6, connected_ok=False)
VIOLATIONS = ("overlap", "no_channel", "abutted")
EPS = 1e-3                    # 1 nm


def placed(h, die_dir, repo):
    """(box [x0, y0, x1, y1], {face: [along-face type coordinate]} or None) of one hard core."""
    w, hh = RS.placed_dims(h.get("orient", "R0"), *h["outline_um"])
    ox, oy = h["origin_um"]
    dx, dy = h.get("track_offset_um") or (0.0, 0.0)
    box = (ox + dx, oy + dy, ox + dx + w, oy + dy + hh)
    pins = RS.core_pins(h, die_dir, repo)
    if not pins:
        return box, None
    faces = collections.defaultdict(list)
    for bus, x, y in pins:
        if "clk" in bus or bus.startswith("strap_"):
            continue
        u, v = x - ox, y - oy
        d, f = min((u, "W"), (w - u, "E"), (v, "S"), (hh - v, "N"))
        faces[f].append((box[1] + v if f in "EW" else box[0] + u, d))
    return box, faces


def _face(faces, f, lo, hi, edge):
    return sorted(a for a, d in faces.get(f, ()) if d <= edge and lo - EPS <= a <= hi + EPS)


def _aligned(a, b, tol):
    i = j = n = 0
    while i < len(a) and j < len(b):
        if abs(a[i] - b[j]) <= tol + 1e-9:
            n, i, j = n + 1, i + 1, j + 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return n


def pair(a, b, cfg):
    """None when a and b are >= channel_um apart (or only diagonal), else the pair row.  a, b = (box, faces)."""
    (A, pa), (B, pb) = a, b
    gx = max(B[0] - A[2], A[0] - B[2])
    gy = max(B[1] - A[3], A[1] - B[3])
    if gx < -EPS and gy < -EPS:
        return dict(kind="overlap", gap_um=round(max(gx, gy), 4), axis="x" if gx > gy else "y",
                    span_um=round(-min(gx, gy), 3), faces="", pins=[0, 0], aligned=0, unrouted=0,
                    need_um=cfg["channel_um"])
    if gy < -EPS:
        axis, gap, lo, hi = "x", gx, max(A[1], B[1]), min(A[3], B[3])
        fa, fb = ("E", "W") if A[0] <= B[0] else ("W", "E")
    elif gx < -EPS:
        axis, gap, lo, hi = "y", gy, max(A[0], B[0]), min(A[2], B[2])
        fa, fb = ("N", "S") if A[1] <= B[1] else ("S", "N")
    else:
        return None
    if gap >= cfg["channel_um"] - EPS:
        return None
    r = dict(axis=axis, gap_um=round(gap, 4), span_um=round(hi - lo, 3), faces=fa + fb, need_um=cfg["channel_um"])
    if pa is None or pb is None:
        r.update(kind="no_pins", pins=[None, None], aligned=0, unrouted=None)
        return r
    qa, qb = _face(pa, fa, lo, hi, cfg["edge_um"]), _face(pb, fb, lo, hi, cfg["edge_um"])
    m = _aligned(qa, qb, cfg["align_um"])
    un = len(qa) + len(qb) - 2 * m
    need = max(cfg["channel_um"], un * cfg["pin_pitch_um"] / (cfg["street_layers"] * cfg["street_fill"]))
    kind = "no_channel" if un >= cfg["dense_pins"] else "sparse"
    if kind == "sparse" and gap <= EPS and m >= cfg["dense_pins"]:
        kind = "connected" if cfg["connected_ok"] else "abutted"
    r.update(pins=[len(qa), len(qb)], aligned=m, unrouted=un, kind=kind,
             need_um=round(math.ceil(need / 4.32 - 1e-9) * 4.32, 2))
    return r


def type_pairs(tn, t, die_dir, repo, cfg):
    cores = t.get("hard_cores") or []
    P = [placed(h, die_dir, repo) for h in cores]
    rows = []
    for i in range(len(cores)):
        for j in range(i + 1, len(cores)):
            r = pair(P[i], P[j], cfg)
            if r:
                r.update(type=tn, a=cores[i].get("inst") or str(i), b=cores[j].get("inst") or str(j),
                         a_module=cores[i].get("module"), b_module=cores[j].get("module"))
                rows.append(r)
    return rows


def plan_pairs(raw, plan_dir, repo=None, types=None, cfg=None):
    repo = Path(repo or HERE.parents[1]).resolve()
    plan_dir = Path(plan_dir)
    die = (raw.get("die") or {}).get("name") or plan_dir.name
    die_dir = repo / "physical" / "die_plan" / die
    if not die_dir.is_dir():
        die_dir = plan_dir
    cfg = dict(DEFAULTS, **(cfg or {}))
    if (raw.get("die") or {}).get("abut_connected_ok"):
        cfg["connected_ok"] = True
    old = list(RS.REF_DIRS)
    RS.REF_DIRS[:] = [str(plan_dir)]
    try:
        rows, n = [], 0
        for tn, t in raw["partition_types"].items():
            if (types is None or tn in types) and t.get("hard_cores"):
                n += 1
                rows += type_pairs(tn, t, die_dir, repo, cfg)
    finally:
        RS.REF_DIRS[:] = old
    return rows, n


def summarize(rows, n):
    c = collections.Counter(r["kind"] for r in rows)
    bad = {r["type"] for r in rows if r["kind"] in VIOLATIONS}
    return dict(types_with_cores=n, pairs=len(rows), counts=dict(c), types_with_violations=len(bad))


def g0_check(raw, R, plan_dir, mode="warn", repo=None, max_msgs=40):
    """one finding per (type, violation kind) with its worst pair; ERROR under mode 'error', else WARN."""
    if (raw.get("die") or {}).get("abut_rule") == "error":
        mode = "error"
    rows, n = plan_pairs(raw, plan_dir, repo)
    by = collections.defaultdict(list)
    for r in rows:
        if r["kind"] in VIOLATIONS:
            by[(r["type"], r["kind"])].append(r)
    for k, ((tn, kind), vs) in enumerate(sorted(by.items())):
        w = max(vs, key=lambda r: (r["unrouted"] or 0, r.get("aligned", 0), -r["gap_um"]))
        msg = ("%s: %d %s hard-core pairs (no-abutment rule, COL-ABUT); worst %s|%s gap %.3f um over %.1f um, facing "
               "pins %s (%s pin on pin, %s unrouted), channel needed %.2f um"
               % (tn, len(vs), kind, w["a"], w["b"], w["gap_um"], w["span_um"], w["pins"], w.get("aligned"), w["unrouted"],
                  w["need_um"]))
        if mode == "error":
            R.err("abut_pairs", msg, type=tn)
        elif k < max_msgs:
            R.warn("abut_pairs", msg, type=tn)
    return dict(summarize(rows, n), mode=mode)


def strip_hooks(kd):
    """remove the config.mk lines whose DETAIL_ROUTE hook is an edge obstruction; other hooks stay.  Returns the lines."""
    p = Path(kd) / "config.mk"
    keep, gone = [], []
    for line in p.read_text().splitlines(True):
        m = re.match(r"^\s*(?:override\s+)?(?:export\s+)?(?:PRE|POST)_DETAIL_ROUTE_TCL\s*[:?]?=\s*(\S+)", line)
        (gone if m and KC.is_edge_obstruction(kd, m.group(1)) else keep).append(line)
    if gone:
        tmp = p.with_name("config.mk.tmp")
        tmp.write_text("".join(keep))
        tmp.replace(p)
    return [g.strip() for g in gone]


COLS = ("type", "kind", "a", "b", "a_module", "b_module", "gap_um", "span_um", "faces", "pins", "aligned", "unrouted",
        "need_um")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("plan")
    p.add_argument("--types")
    p.add_argument("--match")
    p.add_argument("--repo")
    p.add_argument("--out")
    p.add_argument("--tsv")
    k = sub.add_parser("kit")
    k.add_argument("kits", nargs="+")
    s = sub.add_parser("strip-hooks")
    s.add_argument("kit")
    a = ap.parse_args(argv)
    if a.cmd == "kit":
        bad = 0
        for kd in a.kits:
            errors, _ = KC.edge_obstruction_hooks(kd)
            bad += bool(errors)
            print(("FAIL " if errors else "PASS ") + str(kd) + "".join("\n  " + e for e in errors))
        return 1 if bad else 0
    if a.cmd == "strip-hooks":
        gone = strip_hooks(a.kit)
        print("\n".join("removed: " + g for g in gone) or "no edge-obstruction hook in config.mk")
        return 0
    path = Path(a.plan).resolve()
    blob = path.read_bytes()
    raw = json.loads(gzip.decompress(blob) if path.suffix == ".gz" else blob)
    types = None
    if a.types or a.match:
        types = {t for t in raw["partition_types"]
                 if (not a.types or t in a.types.split(",")) and (not a.match or re.search(a.match, t))}
    rows, n = plan_pairs(raw, path.parent, a.repo, types)
    summ = summarize(rows, n)
    if a.out:
        Path(a.out).write_text(json.dumps(dict(schema=SCHEMA, plan=str(path), summary=summ, pairs=rows), indent=1) + "\n")
    if a.tsv:
        Path(a.tsv).write_text("\t".join(COLS) + "\n"
                               + "".join("\t".join(str(r.get(c)) for c in COLS) + "\n" for r in rows))
    print(json.dumps(summ))
    return 1 if summ["types_with_violations"] else 0


if __name__ == "__main__":
    sys.exit(main())
