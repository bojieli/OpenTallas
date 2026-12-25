#!/usr/bin/env python3
"""CORE-ABUTMENT REPORT (COL-ABUT 12-05): hard macros inside a partition type that abut, or leave less than a channel.

REPORT-ONLY (COORD 12-05): it never gates a column kit, G0 or a plan event, and it is no reason for a gap-based plan event.
Its findings are never ERRORs and `plan` exits 0.

    abut_g0.py plan PLAN.json [--types T1,T2 | --match RE] [--repo ROOT] [--out PAIRS.json] [--tsv PAIRS.tsv]
    abut_g0.py kit KIT_DIR [...]        edge-obstruction DETAIL_ROUTE hooks (kit_contract.edge_obstruction_hooks)
    abut_g0.py strip-hooks KIT_DIR      removes ONLY the marked edge-obstruction hook lines from KIT_DIR/config.mk

PAIR CLASSES.  Boxes are the placed boxes (origin_um + track_offset_um, outline after orient).  Two hard cores whose
projections overlap on one axis FACE each other with gap g.  Only pairs with g < channel_um (kit_contract.MIN_CHANNEL_UM,
10.8 um) are listed:
    overlap      boxes intersect by area
    no_channel   unrouted facing pins >= dense_pins (16)
    abutted      g <= 1 nm and >= dense_pins pin PAIRS sit pin on pin (connection by abutment)
    sparse       anything else under channel_um
    no_pins      a core of the pair has no pin table
"unrouted" = signal pins (no clk / strap) within edge_um of the facing face, inside the shared span, that have no partner
pin on the other face at the same along-face coordinate (+-align_um).  Pin centres only: shapes and net identity are not
read.  need_um = max(channel_um, unrouted x 0.048 / (3 layers x 0.6 fill)) snapped up to 4.32 (an estimate, not measured).

WHAT IS AND IS NOT MEASURED (S81 BF wing, 12-05): abutment is not shown to stall the router (an old flat column with the
abutted BF pairs routed DRT 0, S81-COL-REP), and no controlled abutted-against-gapped merged-DRC pair exists.  What stalled
detailed route was the edge-obstruction hooks, on wing kits that already had a 12.96- or 39.85-um channel.

G0: check.py --abut-rule warn (default) | off.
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


MISSING = []                  # pin files referenced but not found, of the last plan_pairs() run


def placed(h, die_dir, repo):
    """(box [x0, y0, x1, y1], {face: [along-face type coordinate]} or None) of one hard core."""
    w, hh = RS.placed_dims(h.get("orient", "R0"), *h["outline_um"])
    ox, oy = h["origin_um"]
    dx, dy = h.get("track_offset_um") or (0.0, 0.0)
    box = (ox + dx, oy + dy, ox + dx + w, oy + dy + hh)
    try:
        pins = RS.core_pins(h, die_dir, repo)
    except RS.MissingRef as e:          # this rule is report only: say so (g0_check warns), never stop G0
        MISSING.append(str(e))
        pins = None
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
    del MISSING[:]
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


def g0_check(raw, R, plan_dir, repo=None, max_msgs=40):
    """report-only: one WARN per (type, pair class) with its worst pair."""
    rows, n = plan_pairs(raw, plan_dir, repo)
    by = collections.defaultdict(list)
    for r in rows:
        if r["kind"] in VIOLATIONS:
            by[(r["type"], r["kind"])].append(r)
    for k, ((tn, kind), vs) in enumerate(sorted(by.items())):
        w = max(vs, key=lambda r: (r["unrouted"] or 0, r.get("aligned", 0), -r["gap_um"]))
        msg = ("%s: %d %s hard-core pairs (report only, abut_g0.py); worst %s|%s gap %.3f um over %.1f um, facing "
               "pins %s (%s pin on pin, %s unrouted), channel needed %.2f um"
               % (tn, len(vs), kind, w["a"], w["b"], w["gap_um"], w["span_um"], w["pins"], w.get("aligned"), w["unrouted"],
                  w["need_um"]))
        if k < max_msgs:
            R.warn("abut_pairs", msg, type=tn)
    if MISSING:
        R.warn("abut_pairs", "%d hard cores reference a pins file that is not found (their pin faces are not judged); first: %s"
               % (len(MISSING), MISSING[0][:300]))
    return dict(summarize(rows, n), mode="report")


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
    return 0


if __name__ == "__main__":
    sys.exit(main())
