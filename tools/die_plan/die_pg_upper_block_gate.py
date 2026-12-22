#!/usr/bin/env python3
"""die_pg_upper_block_gate.py -- no die M12/M13 strap over a block whose counted database routes signal on M12/M13.

die_pg_stack13.py draws M12 rows (centre y = 2.16 + 4.32 k, width w12) and M13 columns (x0_13 + half13 k, width w13) over the
whole die and states that "blocks stop at M9".  Counted KV blocks kv3_hgi_v1__cl141fc26e, kv3_hgi_v1__cl42bc8b12 and kv3_hgi_v8
have thousands of signal segments on M12 (KV-PV-REBUILD list 12-22), so a die stripe over their footprint overlaps or shorts
that metal.  COORD 12-22 approved the rule: no die strap on M12/M13 across such a footprint (cut the stripe or stay out).

  die_pg_upper_block_gate.py --plan PLAN.json --wires WIRESDIR [--strap-json S.json] [--w12 1080 --w13 1800 --half13 21600 --x0-13 10800]

Every plan type needs a wire dump (missing ones are listed and fail).  Spacing: a strap closer than SPACING_NM (360, stack13 M12/M13
spacing) to a footprint counts as an overlap.  --strap-json = {"w12": nm, "w13": nm, "M12": [[y_centre, x0, x1]], "M13": [[x_centre, y0, y1]]}:
both lists must be non-empty, no unknown keys, widths required and equal to --w12/--w13 when those are given; piece counts are printed.

Types with M12/M13 metal = types whose wires/<type>/wires.tsv has a box on M12 or M13 (nm, `#DBU`).  Their instance footprints
come from the plan (origin = bbox lower-left, R90-class orients swap w/h).  Straps: the generated pattern by default, or
--strap-json {"M12": [[y_centre_nm, x0_nm, x1_nm]], "M13": [[x_centre_nm, y0_nm, y1_nm]]} of what a generator really wrote
(pieces cut around the footprints do not count).  Exit 1 when any strap piece overlaps a footprint, listing instance, layer
and number of strap pieces."""
import argparse
import json
import os
import sys

UP = ("M12", "M13")
SPACING_NM = 360                                  # stack13 M12 / M13 minimum spacing
JSON_KEYS = {"w12", "w13", "M12", "M13"}


def types_with_upper_metal(wires_dir):
    """{type: {layer: boxes}} for every type whose wire dump has M12 / M13 boxes"""
    out = {}
    for t in sorted(os.listdir(wires_dir)):
        f = os.path.join(wires_dir, t, "wires.tsv")
        if not os.path.isfile(f):
            continue
        n = {}
        with open(f) as fh:
            for line in fh:
                p = line.split("\t", 2)
                if len(p) > 2 and p[1] in UP:
                    n[p[1]] = n.get(p[1], 0) + 1
        if n:
            out[t] = n
    return out


def footprints(plan, types):
    res = []
    for d in plan["partitions"]:
        if d["type"] not in types:
            continue
        w, h = plan["partition_types"][d["type"]]["outline_um"]
        if d.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
            w, h = h, w
        x, y = d["origin_um"]
        res.append((d["name"], d["type"], round(x * 1000), round(y * 1000), round((x + w) * 1000), round((y + h) * 1000)))
    return res


def generated_straps(die_w, die_h, w12=1080, w13=1800, half13=21600, x0_13=10800, row0=2160, row=4320):
    m12, k = [], 0
    while row0 + row * k + w12 // 2 <= die_h:
        m12.append((row0 + row * k, 0, die_w))
        k += 1
    m13, k = [], 0
    while x0_13 + half13 * k + w13 // 2 <= die_w:
        m13.append((x0_13 + half13 * k, 0, die_h))
        k += 1
    return {"M12": m12, "M13": m13}


def violations(fps, straps, w12, w13):
    """[(instance, type, layer, pieces)] strap pieces whose metal overlaps the footprint rectangle"""
    out = []
    for name, t, x0, y0, x1, y1 in fps:
        for layer, half in (("M12", w12 // 2), ("M13", w13 // 2)):
            n = 0
            for c, a, b in straps.get(layer, ()):
                h = SPACING_NM
                if layer == "M12":
                    hit = y0 - h < c + half and c - half < y1 + h and a < x1 + h and x0 - h < b
                else:
                    hit = x0 - h < c + half and c - half < x1 + h and a < y1 + h and y0 - h < b
                n += bool(hit)
            if n:
                out.append((name, t, layer, n))
    return out


def load_straps(path, w12, w13):
    d = json.load(open(path))
    extra = sorted(set(d) - JSON_KEYS)
    if extra:
        raise ValueError("%s: unknown key(s) %s" % (path, extra))
    for k in sorted(JSON_KEYS - set(d)):
        raise ValueError("%s: missing key %s" % (path, k))
    for k, want in (("w12", w12), ("w13", w13)):
        if want is not None and int(d[k]) != want:
            raise ValueError("%s: %s = %s disagrees with --%s %s" % (path, k, d[k], k, want))
    for k in UP:
        if not d[k]:
            raise ValueError("%s: no %s strap pieces" % (path, k))
    return {k: [tuple(v) for v in d[k]] for k in UP}, int(d["w12"]), int(d["w13"])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--wires", required=True)
    ap.add_argument("--strap-json")
    ap.add_argument("--w12", type=int)
    ap.add_argument("--w13", type=int)
    ap.add_argument("--half13", type=int, default=21600)
    ap.add_argument("--x0-13", type=int, default=10800)
    a = ap.parse_args(argv)
    plan = json.load(open(a.plan))
    used = sorted({d["type"] for d in plan["partitions"]})
    missing = [t for t in used if not os.path.isfile(os.path.join(a.wires, t, "wires.tsv"))]
    ty = types_with_upper_metal(a.wires)
    fps = footprints(plan, ty)
    if a.strap_json:
        try:
            straps, w12, w13 = load_straps(a.strap_json, a.w12, a.w13)
        except (ValueError, KeyError, OSError) as e:
            print("die_pg_upper_block_gate: RESULT FAIL: %s" % e)
            return 1
        what = "strap pieces of %s (M12 %d, M13 %d)" % (a.strap_json, len(straps["M12"]), len(straps["M13"]))
    else:
        w12, w13 = a.w12 or 1080, a.w13 or 1800
        W, H = plan["die"]["outline_um"]
        straps = generated_straps(round(W * 1000), round(H * 1000), w12, w13, a.half13, a.x0_13)
        what = "the generated die_pg_stack13 pattern (M12 %d, M13 %d)" % (len(straps["M12"]), len(straps["M13"]))
    bad = violations(fps, straps, w12, w13)
    print("die_pg_upper_block_gate: %d of %d plan types have a wire dump; %d type(s) with M12/M13 block metal %s; %d instances; straps = %s" % (
        len(used) - len(missing), len(used), len(ty), ty, len(fps), what))
    if missing:
        print("  FAIL no wire dump for %d type(s): %s" % (len(missing), missing))
    for b in bad:
        print("  FAIL", *b)
    ok = not bad and not missing
    print("RESULT", "PASS: no die M12/M13 strap within %d nm of a block with M12/M13 metal" % SPACING_NM if ok else
          "FAIL: %d instance/layer overlaps, %d type(s) without wire dump" % (len(bad), len(missing)))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
