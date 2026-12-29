#!/usr/bin/env python3
"""pad_hop_forms.py -- PAD-HOP-FORM 12-25 (KV-PV): latch or buffer on every hop of a landing pad line, from measured limits.

A pad hop (register -> register or core pin) that changes the clock tap carries a lockup latch today (kit_dly_lockup.py).  Over long
distance the latch takes half a cycle that the wire needs; without it the hop needs enough hold.  Which form holds depends on three
values: distance, W (late minus early source latency of the tap, 2 x tol of clock.tap_offset.per_port_ps) and s (clock arrival at the receiver
minus at the sender).  The limits are data, not code: a preliminary table can be replaced without a tool change.

  build HOPS.tsv --limits L.json --taps T.json --type NAME --out F.json --pairs P.tsv [--clock-targets C.txt --cap PS]
  check HOPS.tsv F.json --limits L.json --taps T.json --arrivals A.tsv

HOPS.tsv  latch, word, kind, dist_um, pin_um, from_tap, to_tap   (latch = instance name u_fl_* that kit_dly_lockup gives the hop; every hop of one
          `word` and `kind` gets one form, so the bits of a word never differ; kind reg = register -> register, core = register -> core
          pin; dist_um = wire path, pin_um = pin to pin, never above dist_um)
T.json    {tap: {"w_ps": W, "offset_ps": planned arrival offset}}; the tap positions the values were made for are the caller's duty
L.json    {"status": "preliminary" | "released", "rows": [{"dist_um": [lo, hi], "w_max_ps": W, "latch": [s_min, s_max] | null, "buffer": [s_min, s_max] | null,
          "prefer": "latch" | "buffer"}], "buffer_proof": {"file": path, "sha256": sha} }
          a hop uses the first row with lo <= dist < hi and W <= w_max_ps.  Latch: the row of dist_um.  Buffer: the lower end (setup) from
          the row of dist_um, the upper end (hold) from the row of pin_um, so a detour never helps the hold side on paper.
          "core": {"latch_max_um": N}: a core hop is a latch up to N um and is listed as NOT CALCULATED; no other form, no limit in s.  "buffer" ranges count only with a readable buffer_proof.
          preliminary limits: the kit entry refuses the forms file (no counting kit) unless OT_HOP_FORMS_TRIAL=1.
A.tsv     latch, launch_ps, capture_ps: real clock arrivals after the clock step; s = capture - launch, per hop, not per tap.

Stops (exit 2, nothing written): a tap without W or offset, a hop no row covers, a word no single form fits, a buffer without proof,
a latch named twice.  check: exit 1 with every hop whose real s is outside the limits of its form."""
import argparse
import csv
import hashlib
import json
import math
import os
import sys
from collections import defaultdict
from pathlib import Path

FORMS = ("latch", "buffer")
SCHEMA = "pad_hop_forms_v1"


class FormError(Exception):
    pass


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def number(v, what):
    try:
        x = float(v)
    except (TypeError, ValueError):
        raise FormError(f"{what}: no value ({v!r})") from None
    if not math.isfinite(x):
        raise FormError(f"{what}: {v!r} is not a number")
    return x


def load_hops(path):
    with open(path, newline="") as fh:
        rows = list(csv.DictReader((x for x in fh if not x.startswith("#")), delimiter="\t"))
    if not rows:
        raise FormError(f"{path}: no hops")
    seen = set()
    for r in rows:
        if r["latch"] in seen:
            raise FormError(f"latch {r['latch']} is named twice")
        seen.add(r["latch"])
        for k in ("dist_um", "pin_um"):
            r[k] = number(r.get(k), f"{r['latch']} {k}")
        if not 0 <= r["pin_um"] <= r["dist_um"] + 0.5:
            raise FormError(f"{r['latch']}: pin distance {r['pin_um']:.0f} is above the wire path {r['dist_um']:.0f}")
        if r.get("kind") not in ("reg", "core"):
            raise FormError(f"{r['latch']}: kind {r.get('kind')!r} is not reg or core")
    return rows


def load_limits(path):
    lim = json.loads(Path(path).read_text())
    if lim.get("status") not in ("preliminary", "released"):
        raise FormError(f"{path}: status must be preliminary or released, not {lim.get('status')!r}")
    if not lim.get("rows"):
        raise FormError(f"{path}: no rows")
    for r in lim["rows"]:
        if r.get("prefer") not in FORMS or not any(r.get(f) for f in FORMS):
            raise FormError(f"{path}: a row needs prefer latch / buffer and at least one range: {r}")
    return lim


def proof_ok(lim, base):
    """the buffer ranges are usable only with their hold proof: file readable, content as recorded"""
    p = lim.get("buffer_proof") or {}
    if not p.get("file") or not p.get("sha256"):
        return False
    f = Path(base) / p["file"]
    return f.is_file() and sha(f) == p["sha256"]


def tap_value(taps, tap, key):
    if tap not in taps or taps[tap].get(key) is None:
        raise FormError(f"tap {tap}: no {key}")
    return number(taps[tap][key], f"tap {tap} {key}")


def limits_of(lim, dist, w, name):
    for r in lim["rows"]:
        if r["dist_um"][0] <= dist < r["dist_um"][1] and w <= r["w_max_ps"]:
            return r
    raise FormError(f"{name}: no limit for {dist:.0f} um at W {w:.1f} ps")


def inside(rng, s):
    return bool(rng) and rng[0] <= s <= rng[1]


def ranges(h, lim, w):
    """-> ({form: [s_min, s_max] | None}, preferred form) of one register -> register hop"""
    far = limits_of(lim, h["dist_um"], w, h["latch"])
    near = limits_of(lim, h["pin_um"], w, h["latch"])
    a, b = far.get("buffer"), near.get("buffer")
    return dict(latch=far.get("latch"), buffer=[a[0], b[1]] if a and b and a[0] <= b[1] else None), far["prefer"]


def hop_w_s(h, taps):
    w = max(tap_value(taps, h[t], "w_ps") for t in ("from_tap", "to_tap"))
    s = 0.0 if h["from_tap"] == h["to_tap"] else tap_value(taps, h["to_tap"], "offset_ps") - tap_value(taps, h["from_tap"], "offset_ps")
    return w, s


def core_latch(h, lim):
    n = (lim.get("core") or {}).get("latch_max_um")
    if n is None:
        raise FormError(f"{h['latch']}: the limits file has no rule for hops to a core pin")
    if h["dist_um"] > n:
        raise FormError(f"{h['latch']}: {h['dist_um']:.0f} um to the core pin, at most {n:g} with a latch: one more register")


def build(hops, lim, taps, proof):
    """{latch: (form, W, s, s range | None)}; raises FormError with every word that has no form"""
    words, out, bad = defaultdict(list), {}, []
    for h in hops:
        w, s = hop_w_s(h, taps)
        if h["kind"] == "core":
            core_latch(h, lim)
            out[h["latch"]] = ("latch", w, s, None)
        else:
            words[h["word"]].append((h, w, s, *ranges(h, lim, w)))
    for word, hs in words.items():
        fit = [f for f in FORMS if (f != "buffer" or proof) and all(inside(r[f], s) for _h, _w, s, r, _p in hs)]
        if not fit:
            why = " (a buffer fits, but its hold proof is missing)" if not proof and all(inside(r["buffer"], s) for _h, _w, s, r, _p in hs) else ""
            h, w, s, _r, _p = hs[0]
            bad.append(f"{word}: no form fits all {len(hs)} hops, e.g. {h['latch']} {h['dist_um']:.0f} um W {w:.1f} s {s:+.1f}{why}")
            continue
        votes = [p for *_x, p in hs if p in fit]
        form = max(fit, key=votes.count)
        for h, w, s, r, _p in hs:
            out[h["latch"]] = (form, w, s, r[form])
    if bad:
        raise FormError(f"{len(bad)} word(s) without a form: " + "; ".join(bad[:8]))
    return out


def pairs(hops, forms):
    """one line per ordered tap pair and form: tightest s limits over its hops"""
    p = {}
    for h in hops:
        form, w, _s, r = forms[h["latch"]]
        if r is None:                                # core hop: no limit in s, listed by the caller
            continue
        lo, hi = r
        k = (h["from_tap"], h["to_tap"], form)
        q = p.setdefault(k, dict(hops=0, dmin=1e9, dmax=0.0, w=0.0, lo=-1e9, hi=1e9))
        q.update(hops=q["hops"] + 1, dmin=min(q["dmin"], h["dist_um"]), dmax=max(q["dmax"], h["dist_um"]), w=max(q["w"], w), lo=max(q["lo"], lo), hi=min(q["hi"], hi))
    return p


def pairs_tsv(p, limits_sha):
    rows = ["from_tap\tto_tap\thops\tdist_min_um\tdist_max_um\tform\tW_ps\ts_min_ps\ts_max_ps\tlimit_file_sha"]
    rows += [f"{a}\t{b}\t{q['hops']}\t{q['dmin']:.0f}\t{q['dmax']:.0f}\t{f}\t{q['w']:.1f}\t{q['lo']:.1f}\t{q['hi']:.1f}\t{limits_sha[:12]}" for (a, b, f), q in sorted(p.items())]
    return "\n".join(rows) + "\n"


def clock_targets(p, cap):
    """the clock step's file: one line per unordered pair `tap_a tap_b limit_ps`.  A symmetric limit exists only when 0 is allowed in
    both directions; other pairs are comments and must be looked at (the balance target 0 would break them)."""
    lim, odd = {}, []
    for (a, b, form), q in sorted(p.items()):
        if a == b:
            continue
        if q["lo"] > 0 or q["hi"] < 0:
            odd.append(f"# NOT SYMMETRIC {a} {b} {form}: s must be {q['lo']:.1f} .. {q['hi']:.1f} ps")
            continue
        k = tuple(sorted((a, b)))
        lim[k] = min(lim.get(k, 1e9), -q["lo"], q["hi"], cap)
    return f"# cap_ps {cap:g}\n" + "".join(f"{a} {b} {v:.1f}\n" for (a, b), v in sorted(lim.items())) + "".join(x + "\n" for x in odd)


def check(hops, forms, lim, taps, arr):
    """real arrivals per hop against the limits of the chosen form -> findings"""
    out = []
    for h in hops:
        n = h["latch"]
        if n not in forms:
            out.append(f"{n}: no form recorded")
            continue
        if n not in arr:
            out.append(f"{n}: no clock arrival")
            continue
        s = arr[n][1] - arr[n][0]
        if h["kind"] == "core":
            continue                                 # not calculated: only the timing run judges it
        r, _p = ranges(h, lim, hop_w_s(h, taps)[0])
        if not inside(r[forms[n]], s):
            out.append(f"{n}: s {s:+.1f} ps is outside {r[forms[n]]} ({forms[n]}, {h['dist_um']:.0f} um, {h['from_tap']} -> {h['to_tap']})")
    return out


def load_forms(path, tn, base="."):
    """kit entry (gen_phys.dly_lockup_cfg): the exact latch names that become buffers.  Stops on another type or a changed proof."""
    d = json.loads(Path(path).read_text())
    if d.get("schema") != SCHEMA or d.get("type") != tn:
        raise FormError(f"{path}: made for type {d.get('type')!r}, schema {d.get('schema')!r}, not for {tn}")
    if d.get("limits_status") != "released" and os.environ.get("OT_HOP_FORMS_TRIAL") != "1":
        raise FormError(f"{path}: made with {d.get('limits_status')} limits: no counting kit (trial only: OT_HOP_FORMS_TRIAL=1)")
    names = sorted(n for n, f in d["forms"].items() if f == "buffer")
    if names and not proof_ok(d, base):
        raise FormError(f"{path}: {len(names)} buffer hop(s), but the hold proof is missing or changed")
    return names


def write(path, text):
    t = Path(str(path) + ".tmp")
    t.write_text(text)
    os.replace(t, path)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=("build", "check"))
    ap.add_argument("hops")
    ap.add_argument("forms", nargs="?")
    ap.add_argument("--limits", required=True)
    ap.add_argument("--taps", required=True)
    ap.add_argument("--type")
    ap.add_argument("--out")
    ap.add_argument("--pairs")
    ap.add_argument("--clock-targets")
    ap.add_argument("--cap", type=float, default=50.0)
    ap.add_argument("--arrivals")
    ap.add_argument("--root", default=".", help="folder the proof path is relative to")
    a = ap.parse_args(argv)
    try:
        hops, lim, taps = load_hops(a.hops), load_limits(a.limits), json.loads(Path(a.taps).read_text())
        if a.mode == "check":
            if not a.forms or not a.arrivals:
                raise FormError("check needs the forms file and --arrivals")
            forms = json.loads(Path(a.forms).read_text())
            if forms.get("limits_sha256") != sha(a.limits):
                raise FormError("the forms file was made with another limits file")
            with open(a.arrivals, newline="") as fh:
                arr = {r["latch"]: (number(r["launch_ps"], r["latch"]), number(r["capture_ps"], r["latch"])) for r in csv.DictReader(fh, delimiter="\t")}
            bad = check(hops, forms["forms"], lim, taps, arr)
            nc = sum(h["kind"] == "core" for h in hops)
            print(f"PAD-HOP-SKEW {'FAIL' if bad else 'PASS'}: {len(hops) - nc} hops, {len(bad)} outside their limits; {nc} core hops NOT CALCULATED")
            for x in bad[:40]:
                print("  " + x)
            return 1 if bad else 0
        if not (a.type and a.out and a.pairs):
            raise FormError("build needs --type, --out and --pairs")
        forms = build(hops, lim, taps, proof_ok(lim, a.root))
    except FormError as e:
        print(f"PAD-HOP-FORMS STOP: {e}")
        return 2
    p = pairs(hops, forms)
    rec = dict(schema=SCHEMA, type=a.type, limits_status=lim["status"], limits_sha256=sha(a.limits), hops_sha256=sha(a.hops), taps_sha256=sha(a.taps),
               buffer_proof=lim.get("buffer_proof"), forms={n: f[0] for n, f in sorted(forms.items())}, not_calculated=sorted(h["latch"] for h in hops if h["kind"] == "core"))
    write(a.pairs, pairs_tsv(p, rec["limits_sha256"]))
    if a.clock_targets:
        write(a.clock_targets, clock_targets(p, a.cap))
    write(a.out, json.dumps(rec, indent=1) + "\n")
    n = sum(f == "buffer" for f in rec["forms"].values())
    print(f"PAD-HOP-FORMS {a.type}: {len(hops)} hops, {n} buffer, {len(hops) - n} latch, {len(p)} tap pairs; {len(rec['not_calculated'])} core hops NOT CALCULATED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
