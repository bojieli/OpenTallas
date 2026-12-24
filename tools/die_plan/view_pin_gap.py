#!/usr/bin/env python3
"""view_pin_gap.py VIEWDIR [--tech TECH.lef] [--min LAYER=x_um[,y_um] ...] [--out OUT.json] [--types a,b]

REPORT ONLY (DIE-QC2 12-22, taken over and fixed by PIN-GAP 12-22): two pins of DIFFERENT names whose shapes on one layer are
closer than the deck minimum are a defect of the block's pin placement that the plan and the block's own routing DRC do not see
(the merged-DRC tool copies every pin shape to drawing metal, where the deck flags the pair).
The minimum is DIRECTIONAL (asap7.lydrc): side by side in x the x value applies, tip to tip in y the y value (M7: 32 nm in x,
40 nm in y; M4 40x/24y; M5 24x/40y; M6 40x/32y; M8/M9 40; M1-M3 18).  A corner pair uses the value of the axis with the larger gap.
--tech supplies a plain SPACING for the layers it names; it can only RAISE the directional minimum (never lower the 40 nm of M7 in y); a tech file
that gives no plain SPACING for any M layer, an unknown --types name, a layer without a rule value or an unreadable view STOP the run
(exit 2): a silent '0 pairs' would be read as clean.  Only SIGNAL / CLOCK pins are compared (USE POWER / GROUND skipped).
Exit 0 = ran and read at least one view (pairs are only reported), 2 = input problem; with --strict (GUARD) exit 1 when a pair exists.
"""
import argparse
import collections
import json
import os
import re
import sys

import pin_gap_rules as PR

RECT = re.compile(r"\bRECT\s+(?:MASK\s+\d+\s+)?([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)")
# layer: (minimum for a gap in x, minimum for a gap in y), um, from asap7.lydrc as measured by TRUTH-RECHECK 12-22
DEFAULT_RULES = {L: (x / 1000.0, y / 1000.0) for L, (x, y) in PR.RULES_NM.items()}


class InputError(Exception):
    pass


def tech_spacing(path):
    """{layer: first plain SPACING} of a tech LEF (the line `SPACING x ;` inside LAYER Mn)"""
    out, lay = {}, None
    for ln in open(path):
        s = ln.split()
        if len(s) >= 2 and s[0] == "LAYER":
            lay = s[1]
        elif len(s) >= 3 and s[0] == "SPACING" and lay and lay not in out and s[2] == ";":
            out[lay] = float(s[1])
        elif len(s) >= 2 and s[0] == "END" and s[1] == lay:
            lay = None
    return out


def lef_pins(path):
    """[(pin, layer, x0, y0, x1, y1)] signal / clock pins of the first MACRO (PORT rects; OBS blocks are skipped, later PINs are kept)"""
    rows, cur, use, lay, buf, in_obs = [], None, None, None, [], False
    for ln in open(path):
        s = ln.split()
        if not s:
            continue
        if s[0] == "OBS":
            in_obs, cur = True, None
        elif in_obs:
            if s[0] == "END" and len(s) == 1:
                in_obs = False
        elif s[0] == "PIN":
            cur, use, lay, buf = s[1], None, None, []
        elif cur and s[0] == "USE":
            use = s[1]
        elif cur and s[0] == "LAYER":
            lay = s[1]
        elif cur and s[0] == "RECT" and lay:
            m = RECT.search(ln)
            if m:
                buf.append((lay, *map(float, m.groups())))
        elif cur and s[0] == "END" and len(s) > 1 and s[1] == cur:
            if use not in ("POWER", "GROUND"):
                rows += [(cur, *b) for b in buf]
            cur = None
    return rows


def pair_gap(a, b, rule, layer=None, wide=False):
    """(gap_um, kind, minimum_um) of two rects (x0,y0,x1,y1) in um; rule = (x_min, y_min) um (arithmetic of pin_gap_rules in nm).
    With the default rule of a technology layer the technology is applied in full (wide wires 72 nm side by side, corner spacing): same as pinfix.
    wide=True: the rules_wide verdict (72 nm for a wide wire tip to tip too; only with the default rule of a technology layer)."""
    nm = lambda r: tuple(round(c * 1000) for c in r)
    if layer in PR.LEF_TECH and tuple(rule) == DEFAULT_RULES[layer]:
        g, kind, m = (PR.pair_gap_wide_nm if wide else PR.pair_gap_nm)(nm(a), nm(b), layer)
        return g / 1000.0, kind, m / 1000.0
    g, kind, m = PR.pair_gap_nm(nm(a), nm(b), "L", {"L": (round(rule[0] * 1000), round(rule[1] * 1000))})
    return g / 1000.0, kind, m / 1000.0


def check(rows, rules, wide=False):
    """pairs of different pins on one layer closer than the layer's directional minimum:
    [(pinA, pinB, layer, gap, rectA, rectB, kind, min)].  rules: {layer: (x_min, y_min)} or {layer: m}.  wide=True: the rules_wide verdict (see pair_gap)"""
    out = []
    by = collections.defaultdict(list)
    for p, L, x0, y0, x1, y1 in rows:
        if L in rules:
            by[L].append((x0, y0, x1, y1, p))
    for L, rs in by.items():
        r = rules[L]
        r = (r, r) if not isinstance(r, (tuple, list)) else tuple(r)
        m = max(max(r), (PR.max_gap_nm(L) / 1000.0) if L in PR.LEF_TECH and tuple(r) == DEFAULT_RULES[L] else 0)
        rs.sort()
        for i, a in enumerate(rs):
            for b in rs[i + 1:]:
                if b[0] - a[2] >= m:
                    break          # sorted by x0: every later rect is at least m right of a's right edge only if x0 grows, so a is done
                if a[4] == b[4]:
                    continue
                g, kind, mn = pair_gap(a[:4], b[:4], r, L, wide)
                if g < mn - 1e-9:
                    out.append((a[4], b[4], L, round(g, 4), [round(c, 4) for c in a[:4]], [round(c, 4) for c in b[:4]], kind, mn))
    return out


def view_files(viewdir, types):
    for t in sorted(os.listdir(viewdir)):
        d = os.path.join(viewdir, t)
        if types and t not in types:
            continue
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                if f.endswith(".lef"):
                    yield t, os.path.join(d, f)
                    break
        elif t.endswith(".lef"):
            yield t[:-4], d


def build_rules(tech, mins):
    if not PR.RULES_NM:
        raise InputError("empty rule table")
    rules = dict(DEFAULT_RULES)
    if tech:
        sp = {L: v for L, v in tech_spacing(tech).items() if L.startswith("M") and L[1:].isdigit()}
        if not sp:
            raise InputError(f"--tech {tech}: no plain SPACING for any M layer; refusing to run with an empty table")
        for L, v in sp.items():          # a tech SPACING can only RAISE a directional minimum (M7 keeps 40 nm in y whatever the plain value)
            x, y = rules.get(L, (0.0, 0.0))
            rules[L] = (max(x, v), max(y, v))
    for kv in mins:
        k, _, v = kv.partition("=")
        vals = [float(x) for x in v.split(",") if x]
        if not vals or len(vals) > 2:
            raise InputError(f"--min {kv}: need LAYER=um or LAYER=x_um,y_um")
        rules[k] = (vals[0], vals[-1])
    return rules


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("views")
    ap.add_argument("--tech")
    ap.add_argument("--min", action="append", default=[], help="LAYER=um or LAYER=x_um,y_um")
    ap.add_argument("--out")
    ap.add_argument("--types", default="")
    ap.add_argument("--strict", action="store_true", help="GUARD mode: exit 1 when any pair is found under the DECK minimum (a kit/view gate calls this)")
    ap.add_argument("--strict-wide", action="store_true", help="COUNT mode: exit 1 when any pair is found under the rules_wide minimum (72 nm for a wide wire tip to tip too)")
    a = ap.parse_args(argv)
    try:
        rules = build_rules(a.tech, a.min)
        if not os.path.isdir(a.views):
            raise InputError(f"{a.views}: not a directory")
        want = set(filter(None, a.types.split(",")))
        have = {t for t, _ in view_files(a.views, set())}
        if want - have:
            raise InputError(f"--types names no view: {sorted(want - have)}")
        found, wide_found, n = [], [], 0
        for t, f in view_files(a.views, want):
            try:
                rows = lef_pins(f)
            except OSError as e:
                raise InputError(f"cannot read {f}: {e}")
            n += 1
            missing = sorted({r[1] for r in rows if re.fullmatch(r"M\d+", r[1]) and r[1] not in rules})
            if missing:
                raise InputError(f"{f}: signal pins on metal layer(s) {missing} that have no gap rule (add --min LAYER=x_um,y_um): refusing a silent pass")
            found += [dict(type=t, pin_a=p, pin_b=q, layer=L, gap_um=g, rect_a=ra, rect_b=rb, kind=k, min_um=mn)
                      for p, q, L, g, ra, rb, k, mn in check(rows, rules)]
            deck = {(x[0], x[1], x[2], tuple(x[4]), tuple(x[5])) for x in check(rows, rules)}
            wide_found += [dict(type=t, pin_a=p, pin_b=q, layer=L, gap_um=g, rect_a=ra, rect_b=rb, kind=k, min_um=mn,
                                also_deck=(p, q, L, tuple(ra), tuple(rb)) in deck)
                           for p, q, L, g, ra, rb, k, mn in check(rows, rules, wide=True)]
        if n == 0:
            raise InputError(f"{a.views}: no view (.lef) found")
    except InputError as e:
        print("view_pin_gap: STOP:", e, file=sys.stderr)
        return 2
    # rules_wide (COORD 12-24: PIN-GAP's rules_wide scan decides pin gaps for the count): a SEPARATE verdict, stricter than the deck (stack13.lydrc has
    # no 72 nm rule); `pairs` / `detail` stay the deck verdict, `rules_wide` is the one the count gate reads (it contains every deck pair, also_deck true)
    wide = dict(decides_count=True, pairs=len(wide_found), types=len({x["type"] for x in wide_found}), only_wide=sum(1 for x in wide_found if not x["also_deck"]),
                detail=wide_found)
    rec = dict(schema="ot_view_pin_gap/3", report_only=True, rules_um={k: list(v) for k, v in rules.items()}, views=n,
               pairs=len(found), types=len({x["type"] for x in found}), detail=found, rules_wide=wide)
    if a.out:
        json.dump(rec, open(a.out, "w"), indent=1)
    print(f"view_pin_gap: {n} views, {len(found)} different-pin pairs under the layer minimum in {rec['types']} types (REPORT ONLY)")
    print(f"view_pin_gap: rules_wide (72 nm for wide wires tip to tip too, the COUNT verdict): {wide['pairs']} pairs in {wide['types']} types, {wide['only_wide']} of them only under rules_wide")
    return 1 if ((a.strict and found) or (a.strict_wide and wide_found)) else 0


if __name__ == "__main__":
    sys.exit(main())
