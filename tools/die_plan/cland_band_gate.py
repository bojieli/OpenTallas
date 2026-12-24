#!/usr/bin/env python3
"""Clock-landing band gate, one function for every lane (COORD 12-24).

A landing band (type.clock.landing_contract.bands[bus].rect_um / rects_um) is a row region where the ring flops of one bus are placed.
Spreading or growing a type moves macros; a macro (plus the row cut beside it) over a band removes rows the band needs.

  free = band area - area covered by the UNION of the macro boxes grown by ROW_CUT (4.32 um, the kit halo) + the macro's own halo_um
  FAIL  free < 0.95 x band area                       (the probe's limit; always judged)
  FAIL  free < 1.0 x need                             (judged only when a need is given: need_of / the kit's own demand)
  WARN  free < 1.3 x need                             (a target, never a gate; only with a need)
Bands of signed hard children (clock_landing_plan.hard_ring_band) hold no rows and are skipped.

    python3 -I cland_band_gate.py PLAN.json [TYPE_REGEX] [--bands-from OTHER_PLAN.json]
        one line per band.  Exit 0 = every band ok, 1 = a band FAILS, 2 = no band was found at all in the selected types (a vacuous pass is not
        a pass: the kit then derives its bands from the plan itself; give the rects of the same type from a plan that carries them with
        --bands-from - the rects are type-frame boxes and only the macros are taken from PLAN.json).  A selected type without bands, when the
        regex names types, also exits 2.
    In spread_type.py the failing bands are keep-clear regions: macros move out (cascade), a row that still fails is refused.
"""
import json
import sys
from pathlib import Path

ROW_CUT = 4.32          # kit macro halo (ROW FACTORY: rs t1 passed at 0, failed at 4.32); measured row cut beside a macro is ~2.17
MIN_OF_BAND = 0.95
MIN_OF_NEED = 1.0
WARN_OF_NEED = 1.3
TARGET_OF_NEED = WARN_OF_NEED


def _macros(t):
    out, seen = [], set()
    for key in ("hard_cores", "contents"):
        for m in t.get(key, []):
            if "origin_um" in m and "outline_um" in m and m.get("inst") not in seen:
                seen.add(m.get("inst"))
                x, y = m["origin_um"]
                w, h = m["outline_um"]
                g = ROW_CUT + float(m.get("halo_um") or 0.0)
                out.append((x - g, y - g, x + w + g, y + h + g))
    return out


def covered(r, boxes):
    """area of rect r under the union of boxes (exact, coordinate compression)."""
    bs = [(max(b[0], r[0]), max(b[1], r[1]), min(b[2], r[2]), min(b[3], r[3])) for b in boxes]
    bs = [b for b in bs if b[2] > b[0] and b[3] > b[1]]
    if not bs:
        return 0.0
    xs = sorted({v for b in bs for v in (b[0], b[2])})
    tot = 0.0
    for x0, x1 in zip(xs, xs[1:]):
        iv = sorted((b[1], b[3]) for b in bs if b[0] <= x0 and b[2] >= x1)
        run, end = 0.0, None
        for a, c in iv:
            if end is None or a > end:
                run += c - a
                end = c
            elif c > end:
                run += c - end
                end = c
        tot += run * (x1 - x0)
    return tot


def _hard_ring(b, t, bus):
    if isinstance(b, dict) and b.get("hard_core"):
        return True
    return any(h.get("inst") in ("cl_" + bus,) or str(h.get("physical_inst", "")).endswith("u_cland_" + bus)
               for h in t.get("hard_cores", []) or [])


def check_type(t, need_of=None, buses=None, boxes=None):
    """-> list of dict(bus, rects, band_um2, need_um2, free_um2, free_over_band, free_over_need, ok, target_ok, macros)"""
    lc = ((t.get("clock") or {}).get("landing_contract") or {})
    boxes = _macros(t) if boxes is None else boxes
    rows = []
    for bus, b in sorted((lc.get("bands") or {}).items()):
        if buses is not None and bus not in buses:
            continue
        rects = b.get("rects_um") or ([b["rect_um"]] if b.get("rect_um") else [])
        if not rects or _hard_ring(b, t, bus):
            continue
        area = sum((r[2] - r[0]) * (r[3] - r[1]) for r in rects)
        cov = sum(covered(r, boxes) for r in rects)
        free = area - cov
        need = (need_of or {}).get(bus)
        hit = [i for i, bx in enumerate(boxes) if any(min(r[2], bx[2]) > max(r[0], bx[0]) and min(r[3], bx[3]) > max(r[1], bx[1]) for r in rects)]
        rows.append(dict(bus=bus, rects=rects, band_um2=round(area, 1), need_um2=None if need is None else round(need, 1), free_um2=round(free, 1),
                         free_over_band=round(free / area, 3) if area else 0.0,
                         free_over_need=None if not need else round(free / need, 3),
                         ok=free + 1e-6 >= MIN_OF_BAND * area and (not need or free + 1e-6 >= MIN_OF_NEED * need),
                         target_ok=None if not need else free + 1e-6 >= WARN_OF_NEED * need, macros=hit))
    return rows


def errors(t, need_of=None, buses=None):
    return ["landing band %s: free rows %.1f um2 = %.2f x band%s (limits 0.95 x band, 1.0 x need); %d macro(s) over it" %
            (r["bus"], r["free_um2"], r["free_over_band"], "" if r["free_over_need"] is None else ", %.2f x need" % r["free_over_need"], len(r["macros"]))
            for r in check_type(t, need_of, buses) if not r["ok"]]


def macro_boxes(t, rects=None):
    """macro boxes grown by the halo; `rects` (macro rect tuples in macros order of hard_cores then contents) replace the plan's positions"""
    ms, seen = [], set()
    for key in ("hard_cores", "contents"):
        for m in t.get(key, []):
            if "origin_um" in m and "outline_um" in m and m.get("inst") not in seen:
                seen.add(m.get("inst"))
                ms.append(m)
    out = []
    for k, m in enumerate(ms):
        g = ROW_CUT + float(m.get("halo_um") or 0.0)
        r = rects[k] if rects is not None else (m["origin_um"][0], m["origin_um"][1], m["origin_um"][0] + m["outline_um"][0], m["origin_um"][1] + m["outline_um"][1])
        out.append((r[0] - g, r[1] - g, r[2] + g, r[3] + g))
    return out


def failing_rects(t, boxes, buses=None):
    """-> ([rect ...], {tuple(rect): bus}) of the bands that fail the gate with these macro boxes (macro_boxes())"""
    rs, names = [], {}
    for r in check_type(t, None, buses, boxes):
        if not r["ok"]:
            for q in r["rects"]:
                rs.append(list(q))
                names[tuple(q)] = r["bus"]
    return rs, names


def band_rects(t, buses=None):
    """every rect of every row-holding band (keep-clear regions for macros)"""
    lc = ((t.get("clock") or {}).get("landing_contract") or {})
    return [list(r) for bus, b in sorted((lc.get("bands") or {}).items()) if not _hard_ring(b, t, bus) and (buses is None or bus in buses)
            for r in (b.get("rects_um") or ([b["rect_um"]] if b.get("rect_um") else []))]


def main(argv=None):
    import re
    a = list(argv if argv is not None else sys.argv[1:])
    donor = None
    if "--bands-from" in a:
        i = a.index("--bands-from")
        donor = json.loads(Path(a[i + 1]).read_text())
        del a[i:i + 2]
    P = json.loads(Path(a[0]).read_text())
    rx = a[1] if len(a) > 1 else "."
    bad = nob = total = 0
    for tn, t in sorted(P["partition_types"].items()):
        if not re.search(rx, tn):
            continue
        if donor is not None and tn in donor["partition_types"]:
            t = dict(t)
            t["clock"] = dict(t.get("clock") or {})
            t["clock"]["landing_contract"] = ((donor["partition_types"][tn].get("clock") or {}).get("landing_contract") or {})
        rs = check_type(t)
        total += len(rs)
        if not rs and rx != "." and not ((t.get("clock") or {}).get("landing_contract") or {}).get("bands"):
            print("NOBANDS %s: no landing_contract.bands in the plan (use --bands-from)" % tn)
            nob += 1
        for r in rs:
            bad += not r["ok"]
            print("%s %s band=%.0f need=%s free=%.0f free/band=%.2f free/need=%s macros=%d %s%s" % (
                tn, r["bus"], r["band_um2"], "n/a" if r["need_um2"] is None else "%.0f" % r["need_um2"], r["free_um2"], r["free_over_band"],
                "n/a" if r["free_over_need"] is None else "%.2f" % r["free_over_need"], len(r["macros"]),
                "ok" if r["ok"] else "FAIL", " WARN(<1.3 x need)" if r["target_ok"] is False else ""))
        if rs:
            print("TYPE %s bands %d fail %d" % (tn, len(rs), sum(not r["ok"] for r in rs)))
    if not total:
        print("NOBANDS: no landing band found in the selected types of this plan (exit 2, not a pass)")
    return 1 if bad else (2 if (nob or not total) else 0)


if __name__ == "__main__":
    sys.exit(main())
