#!/usr/bin/env python3
"""apply_port_window_override.py PLAN_IN OUT --patch PATCH.json --why W [--note N] [--dry]

KV-PV-REBUILD 2026-12-15 (COORD-approved v3e PIN-FACE fix, arm b3): a narrow, private --plan override that widens die-plan port
windows on ONE shared cut, in the same receipted style as apply_type_m9_grant_override.py.  PATCH is a JSON list of
{"id", "bus", "width", "old_window_um": [a, b], "new_window_um": [a, b]} (e.g. posts/GRT-LOCALDENSITY-pv3_cut_patch_K1.8.json).

Writes a plan identical to PLAN_IN except ports[id].window_um of each patched link.  Refuses (writes nothing) unless ALL hold:
  * every patch id exists exactly once in PLAN_IN.ports, and its old_window_um equals the plan window (stale-patch guard, 1e-3 um);
  * every patched link joins the SAME two partition instances (one shared cut), and its width matches the plan port width;
  * every new window lies inside the shared face span of both endpoint instances (their overlap along the cut axis);
  * the new windows do not overlap each other, nor any other port window on the same cut (same endpoint pair);
  * the link order along the cut is preserved (new windows sorted the same way as the old ones);
  * nothing but window_um of the patched ports changes (verified by a semantic diff of OUT against PLAN_IN before writing);
    a patched SEGMENTED port (window_um = envelope of its segments, schema) is refused unless --drop-segments, which makes it one
    contiguous window by removing its segments key (recorded per link in the receipt);
  * OUT does not exist (never clobbers); OUT passes schema.validate (the schema.py beside this tool).
Writes OUT and OUT + ".receipt.json" (sha256 of plan in / out / patch, per-link old and new window and bits/um, --why, UTC).
Not a publish / adopt step for the die plan of record; changes no other lane's kit."""
import argparse
import hashlib
import json
import math
import sys
import time
from pathlib import Path

TOL = 1e-3


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def inst_rect(plan, name):
    """partition instance -> (x0, y0, x1, y1) in the die frame (origin = bbox lower-left; R90-class orients swap w / h)"""
    parts = plan["partitions"]
    d = parts.get(name) if isinstance(parts, dict) else next((p for p in parts if p.get("name") == name), None)
    if not isinstance(d, dict):
        raise ValueError(f"partition {name} not found")
    w, h = plan["partition_types"][d["type"]]["outline_um"]
    if d.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
        w, h = h, w
    x, y = d["origin_um"]
    return (float(x), float(y), float(x) + float(w), float(y) + float(h))


def shared_span(a, b):
    """the shared face of two abutting / facing instances -> (axis, lo, hi): axis 'y' for a vertical cut (E / W faces), 'x' for a
    horizontal one (N / S faces); lo..hi = the overlap of the two instances along that axis"""
    ylo, yhi = max(a[1], b[1]), min(a[3], b[3])
    xlo, xhi = max(a[0], b[0]), min(a[2], b[2])
    if yhi - ylo > TOL and not xhi - xlo > TOL:
        return "y", ylo, yhi
    if xhi - xlo > TOL and not yhi - ylo > TOL:
        return "x", xlo, xhi
    raise ValueError(f"instances {a} and {b} do not share a single straight face")


def ends(p):
    return tuple(sorted(x for x in ((p.get("src") or {}).get("part"), (p.get("dst") or {}).get("part")) if x))


REQUIRED_KEYS = ("id", "width", "old_window_um", "new_window_um")


def _is_window(w):
    """a [lo, hi] pair of finite numbers with lo <= hi (NaN would silently pass every TOL comparison; a reversed pair would
    defeat the overlap test)"""
    return (isinstance(w, (list, tuple)) and len(w) == 2
            and all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in w)
            and w[0] <= w[1])


def check_patch_rows(patch):
    """shape check before anything else: a list of rows, each with every required key, well-formed windows, an integer width
    and a unique id -> ValueError('REFUSED: ...'), never a KeyError / TypeError traceback"""
    if not isinstance(patch, list) or not patch:
        raise ValueError(f"REFUSED: the patch must be a non-empty JSON list of rows, got {type(patch).__name__}")
    errs, seen = [], set()
    for n, e in enumerate(patch):
        if not isinstance(e, dict):
            errs.append(f"patch row {n}: not an object ({type(e).__name__})")
            continue
        tag = f"patch row {n} (id {e.get('id')!r})"
        miss = [k for k in REQUIRED_KEYS if k not in e]
        if miss:
            errs.append(f"{tag}: missing required key(s) {', '.join(miss)}")
            continue
        if not isinstance(e["id"], str) or not e["id"]:
            errs.append(f"{tag}: id must be a non-empty string")
        elif e["id"] in seen:
            errs.append(f"{tag}: duplicate patch id {e['id']}")
        else:
            seen.add(e["id"])
        wd = e["width"]
        if isinstance(wd, bool) or not (isinstance(wd, int) or (isinstance(wd, float) and wd.is_integer())):
            errs.append(f"{tag}: width {e['width']!r} is not an integer")
        for k in ("old_window_um", "new_window_um"):
            if not _is_window(e[k]):
                errs.append(f"{tag}: {k} {e[k]!r} is not a [lo, hi] pair of finite numbers with lo <= hi")
    if errs:
        raise ValueError("REFUSED:\n  " + "\n  ".join(errs[:40]))


def apply_patch(plan, patch, drop_segments=False, resolve=None):
    """resolve: optional port -> die-frame [lo, hi] for ports without an explicit window_um (geometry from the type bus
    declaration, schema.Plan._resolve_port); an unpatched port on the cut whose window cannot be resolved refuses."""
    check_patch_rows(patch)
    ports = plan["ports"]
    idx = {}
    for i, p in enumerate(ports):
        idx.setdefault(p.get("id"), []).append(i)
    errs, rows = [], []
    pair = None
    for e in patch:
        hits = idx.get(e["id"]) or []
        if len(hits) != 1:
            errs.append(f"{e['id']}: {len(hits)} ports carry that id (need exactly 1)")
            continue
        p = ports[hits[0]]
        w = p.get("window_um")
        if not _is_window(w) or abs(float(w[0]) - e["old_window_um"][0]) > TOL or abs(float(w[1]) - e["old_window_um"][1]) > TOL:
            errs.append(f"{e['id']}: stale patch: plan window {w} != old_window_um {e['old_window_um']}")
        if int(p.get("width") or 0) != int(e["width"]):
            errs.append(f"{e['id']}: width {e['width']} != plan width {p.get('width')}")
        pr = ends(p)
        if len(pr) != 2:
            errs.append(f"{e['id']}: link has {len(pr)} partition endpoints")
        pair = pair or pr
        if pr != pair:
            errs.append(f"{e['id']}: joins {pr}, not the cut {pair} (one shared cut per patch)")
        n0, n1 = (float(v) for v in e["new_window_um"])
        if not n1 > n0:
            errs.append(f"{e['id']}: empty new window {e['new_window_um']}")
        rows.append({"id": e["id"], "bus": e.get("bus"), "width": int(e["width"]), "old": [float(v) for v in e["old_window_um"]],
                     "new": [n0, n1], "plan_index": hits[0] if hits else None})
    if errs:
        raise ValueError("REFUSED:\n  " + "\n  ".join(errs[:40]))
    a, b = (inst_rect(plan, n) for n in pair)
    axis, lo, hi = shared_span(a, b)
    for r in rows:
        if r["new"][0] < lo - TOL or r["new"][1] > hi + TOL:
            errs.append(f"{r['id']}: new window {r['new']} leaves the shared {axis} span {lo:.3f}..{hi:.3f} of {pair}")
    by_new = sorted(rows, key=lambda r: r["new"][0])
    for u, v in zip(by_new, by_new[1:]):
        if v["new"][0] < u["new"][1] - TOL:
            errs.append(f"new windows overlap: {u['id']} {u['new']} / {v['id']} {v['new']}")
    if [r["id"] for r in sorted(rows, key=lambda r: r["old"][0])] != [r["id"] for r in by_new]:
        errs.append("link order along the cut changes (new windows are not in the old order)")
    pids = {r["id"] for r in rows}
    for q in ports:
        if q.get("id") in pids or ends(q) != pair:
            continue
        qw = q.get("window_um")
        src = "plan"
        if not qw and resolve is not None:
            src = "resolved"
            try:
                qw = resolve(q)
            except Exception:
                qw = None
        if not _is_window(qw):
            errs.append(f"unpatched port {q.get('id')} on the same cut has no resolvable window_um ({qw!r}); "
                        "overlap cannot be checked")
            continue
        q0, q1 = (float(v) for v in qw)
        for r in rows:
            if r["new"][0] < q1 - TOL and q0 < r["new"][1] - TOL:
                errs.append(f"{r['id']}: new window {r['new']} overlaps unpatched port {q.get('id')} {src} window "
                            f"[{q0}, {q1}] on the same cut")
    if errs:
        raise ValueError("REFUSED:\n  " + "\n  ".join(errs[:40]))
    out = json.loads(json.dumps(plan))
    for r in rows:
        q = out["ports"][r["plan_index"]]
        q["window_um"] = [round(r["new"][0], 6), round(r["new"][1], 6)]
        if "segments" in q:
            if not drop_segments:
                errs.append(f"{r['id']}: the port is segmented {q['segments']}; its window must stay the envelope of the "
                            "segments (schema) -- pass --drop-segments to make it one contiguous window (opt-in, COORD decision)")
            else:
                r["segments_dropped"] = q.pop("segments")
    if errs:
        raise ValueError("REFUSED:\n  " + "\n  ".join(errs[:40]))
    for r in rows:
        r["bits_per_um_old"] = round(r["width"] / max(TOL, r["old"][1] - r["old"][0]), 3)
        r["bits_per_um_new"] = round(r["width"] / max(TOL, r["new"][1] - r["new"][0]), 3)
        del r["plan_index"]
    return out, {"cut": list(pair), "axis": axis, "shared_span_um": [lo, hi], "links": rows,
                 "total_old_um": round(sum(r["old"][1] - r["old"][0] for r in rows), 3),
                 "total_new_um": round(sum(r["new"][1] - r["new"][0] for r in rows), 3)}


def diff_paths(x, y, p="", out=None):
    out = [] if out is None else out
    if type(x) is not type(y):
        out.append(p)
    elif isinstance(x, dict):
        for k in set(x) | set(y):
            if k not in x or k not in y:
                out.append(f"{p}.{k}")
            else:
                diff_paths(x[k], y[k], f"{p}.{k}", out)
    elif isinstance(x, list):
        if len(x) != len(y):
            out.append(p)
        else:
            for i, (u, v) in enumerate(zip(x, y)):
                diff_paths(u, v, f"{p}[{i}]", out)
    elif x != y:
        out.append(p)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in")
    ap.add_argument("out")
    ap.add_argument("--patch", required=True)
    ap.add_argument("--why", required=True)
    ap.add_argument("--note", default="")
    ap.add_argument("--drop-segments", action="store_true",
                    help="a patched SEGMENTED port becomes one contiguous window (its segments key is removed); opt-in")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    out = Path(a.out)
    if out.exists() and not a.dry:
        print(f"REFUSED: {out} exists (never clobbers)", file=sys.stderr)
        return 2
    try:
        with open(a.plan_in) as f:
            plan = json.load(f)
        with open(a.patch) as f:
            patch = json.load(f)
    except (OSError, ValueError) as e:
        print(f"APPLY-PORT-WINDOW-OVERRIDE REFUSED: cannot read plan / patch JSON: {e}", file=sys.stderr)
        return 2
    try:
        here = str(Path(__file__).resolve().parent)
        if here not in sys.path:
            sys.path.insert(0, here)
        import schema as S
    except ImportError as e:
        print(f"APPLY-PORT-WINDOW-OVERRIDE REFUSED: schema.py not importable beside this tool: {e}", file=sys.stderr)
        return 2

    def resolve(q):
        if not hasattr(resolve, "P"):
            resolve.P = S.Plan(plan, a.plan_in)
        return resolve.P._resolve_port(q).get("window_um")
    try:
        new, rep = apply_patch(plan, patch, a.drop_segments, resolve)
    except ValueError as e:
        print(f"APPLY-PORT-WINDOW-OVERRIDE {e}", file=sys.stderr)
        return 2
    except (KeyError, TypeError, AttributeError, IndexError) as e:
        print(f"APPLY-PORT-WINDOW-OVERRIDE REFUSED: malformed plan ({type(e).__name__}: {e})", file=sys.stderr)
        return 2
    d = diff_paths(plan, new)
    patched = {f".ports[{i}]" for i, p in enumerate(new["ports"]) if p.get("id") in {e["id"] for e in patch}}
    ok_key = lambda p: p.rsplit(".", 1)[-1].startswith("window_um") or (a.drop_segments and p.endswith(".segments"))
    bad = [p for p in d if not (p.split(".window_um")[0].split(".segments")[0] in patched and ok_key(p))]
    if bad or len(d) > 3 * len(patch):
        print(f"APPLY-PORT-WINDOW-OVERRIDE REFUSED: unexpected differences {bad[:10]} ({len(d)} total)", file=sys.stderr)
        return 2
    errs = S.validate(new) or []
    if errs:
        print(f"APPLY-PORT-WINDOW-OVERRIDE REFUSED: {len(errs)} schema errors: {[str(e)[:160] for e in errs[:5]]}", file=sys.stderr)
        return 2
    segs = [r["id"] for r in rep["links"] if r.get("segments_dropped")]
    print(f"CUT {rep['cut']} axis {rep['axis']} shared span {rep['shared_span_um']}; {len(rep['links'])} links; "
          f"window total {rep['total_old_um']} -> {rep['total_new_um']} um; diffs {len(d)} "
          f"(window_um{' + segments of ' + ','.join(segs) if segs else ' only'}); schema OK")
    if a.dry:
        print("DRY: nothing written")
        return 0
    out.write_text(json.dumps(new, indent=1) + "\n")
    receipt = {"schema": "opentallas.apply_port_window_override.v1", "tool": "apply_port_window_override.py",
               "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), "plan_in": str(Path(a.plan_in).resolve()),
               "plan_in_sha256": sha256_file(a.plan_in), "patch": str(Path(a.patch).resolve()), "patch_sha256": sha256_file(a.patch),
               "out": str(out.resolve()), "out_sha256": sha256_file(out), "note": a.note, "why": a.why, "report": rep}
    Path(str(out) + ".receipt.json").write_text(json.dumps(receipt, indent=1) + "\n")
    print(f"APPLY-PORT-WINDOW-OVERRIDE OK plan_in_sha256={receipt['plan_in_sha256'][:12]} patch_sha256={receipt['patch_sha256'][:12]} "
          f"out={out} out_sha256={receipt['out_sha256'][:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
