#!/usr/bin/env python3
"""stack14: "ASAP7 + 5 added layers" metal stack, one versioned definition for all dies (OWNER 12-07 01:2x, verbatim: "yes, add one
more horizontal signal layer").  Opt-in per kit; never the platform default.  EVERY value above M9 is an ASSUMPTION (see ASSUMPTIONS).

  M1-M9  unchanged ASAP7        M10 H, M11 V, M12 H  fine 80 nm signal (M8 / M9 rules)        M13 V, M14 H  thick: die PG, die clock,
  very long die wires only      M8-M9 are free for block signals (no die PG / clock / reset straps there any more)

  stack14.py build PLATFORM_DIR OUT      write the stack files from the platform copies (asap7_tech_1x_201209.lef, asap7.lyt, asap7.lydrc)
  stack14.py fixlef --kit KIT [--taps F] LEF...  cut the die pads out of the block abstract's M8..M12 OBS (after export)
  stack14.py patch KIT [--taps F | --plan P --type T] [--max-layer M12] [--files DIR]
                                         turn an existing partition kit (before floorplan) into a stack14 kit
A patched kit needs its 1_synth.odb rebuilt on the new LEF (make ... do-1_synth from the existing 1_2_yosys.v; no re-synthesis)."""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = HERE.parent.parent / "physical" / "common_flow" / "stack14"
VERSION = "stack14.v1"
FINE = (("M10", "H"), ("M11", "V"), ("M12", "H"))
THICK = (("M13", "V"), ("M14", "H"))
SIGNAL_TOP = "M12"
GDS = {"M10": 110, "V10": 115, "M11": 120, "V11": 125, "M12": 130, "V12": 135, "M13": 140, "V13": 145, "M14": 150, "V14": 155}
RC = {"H": ("8.44765E-03", "1.03962E-01"), "V": ("8.89556E-03", "9.28446E-02")}   # kOhm/um, fF/um: M8 (H), M9 (V)
THICK_RC = ("6.11000E-05", "2.00000E-01")                                          # 0.022 ohm/sq / 0.36 um; C assumed
VIA_R = {"V9": "6.30000E-03", "V10": "6.30000E-03", "V11": "6.30000E-03", "V12": "1.00000E-03", "V13": "5.00000E-04"}
STACK_Y_PITCH, STACK_Y_OFF, STACK_H, TAP_HALF = 4.32, 2.16, 0.20, 0.20             # um
STACK_Y_EDGE = 4.411          # DIE-ASSEMBLY 12-07: no PG stack site closer than this to the block's S / N edge
ASSUMPTIONS = [
    "No foundry or ASAP7 rule, RC or GDS layer exists above M9; every value below is invented for academic validation.",
    "M10 (H), M11 (V), M12 (H): copies of the ASAP7 M8 / M9 rules (pitch 80 nm, width 40, spacing 40, cut 40 / spacing 57), "
    "R and C of M8 (H) / M9 (V), via 6.3 ohm.  MINIMUMCUT rules dropped.",
    "M13 (V), M14 (H): thick, pitch 720 nm, width 360, spacing 360, thickness 850 nm, 0.022 ohm/sq, C 0.20 fF/um, max width 12 um, "
    "V13 cut 360 nm / spacing 340; V12 cut 180 nm / spacing 200 so that it lands inside the die pad on M12; V12 about 1 ohm, V13 0.5 ohm.",
    "ASAP7 Pad stays above M14 and is not routed; V9 now joins M9-M10, V14 joins M14-Pad.",
    "GDS numbers M10..M14 = 110,120,130,140,150 /0 (pin /251, label /2); cuts V10..V14 = 115..155 /0.",
    "KLayout DRC: M10/M12 copy the M8 rules, M11 the M9 rules, V10/V11 the V8 rules (width, spacing, area, edge length, cut size, "
    "spacing, enclosure); V9 joins M9-M10; M13/M14 width/space 360 nm, area 0.5184 um2; V12 180/200 nm, V13 360/340 nm cut/spacing.",
    "OpenRCX: no field solver. stack14.rcx.rules borrows the M8 / M9 tables for M10-M14 at equal relative layer distance; M13/M14 "
    "resistance scaled to 0.061 ohm/um, their capacitance unchanged. Parasitics above M9 are estimates, not characterised.",
    "Die PG reaches a block's M7 straps by via stacks: one per M7 strap per 4.32 um, a (strap width) x 0.20 um pad on every block "
    "signal layer from M8 up; x = the block's OWN M7 strap positions (core origin + stripe offset), y = 2.16 + 4.32k with "
    "4.411 <= y <= H - 4.411; the die clock reaches each block tap pin (M7 in exported views) by a 0.40 x 0.40 um pad on M8 and up. "
    "IR drop of thick-only die PG is NOT analysed.  Views routed before stack14 hold M8 under the pad sites and cannot take stacks.",
]


# ------------------------------------------------------------------------------------------------------------------ LEF
def _block(text, name):
    return re.search(r"LAYER %s\n.*?END %s\n" % (name, name), text, re.S)[0]


def build_lef(base):
    m8, m9 = _block(base, "M8"), _block(base, "M9")
    cut = "LAYER %s\n  TYPE CUT ;\n SPACING %s ;\n WIDTH %s ;\nEND %s\n\n"

    def fine(n, d):
        src, old = (m8, "M8") if d == "H" else (m9, "M9")
        return re.sub(r" MINIMUMCUT[^\n]*\n", "", src.replace("LAYER " + old, "LAYER " + n).replace("END " + old, "END " + n)) + "\n"

    def thick(n, d):
        return ("LAYER %s\n  TYPE ROUTING ;\n  DIRECTION %s ;\n PITCH 0.72 0.72 ;\n WIDTH 0.36 ;\n SPACING 0.36 ;\n AREA 0.5184 ;\n"
                " THICKNESS 0.85 ;\n RESISTANCE RPERSQ 0.022 ;\n MAXWIDTH 12.0 ;\nEND %s\n\n" % (n, "HORIZONTAL" if d == "H" else "VERTICAL", n))

    def via(lo, c, hi, h):
        r = " RECT %g %g %g %g ;\n" % (-h, -h, h, h)
        return "VIA VIA%s_%s Default\n  LAYER %s ;\n%s  LAYER %s ;\n%s  LAYER %s ;\n%sEND VIA%s_%s\n\n" % (lo, hi, lo, r, hi, r, c, r, lo, hi)

    def rule(lo, c, hi, h, sp):
        return ("VIARULE %s_%s GENERATE DEFAULT\n  LAYER %s ;\n ENCLOSURE 0.0 0.0 ;\n  LAYER %s ;\n ENCLOSURE 0.0 0.02 ;\n  LAYER %s ;\n"
                " RECT %g %g %g %g ;\n SPACING %g BY %g ;\nEND %s_%s\n\n" % (hi, lo, lo, hi, c, -h, -h, h, h, sp, sp, hi, lo))
    add, vias, prev = "", "", "M9"
    for i, (n, d) in enumerate(FINE + THICK):
        c, thk = "V%d" % (9 + i), (n, d) in THICK
        if i:                                                   # V9 already exists in the platform LEF
            sp_, w_ = ("0.2", "0.18") if c == "V12" else ("0.34", "0.36") if thk else ("0.057", "0.04")
            add += cut % (c, sp_, w_, c)
        add += thick(n, d) if thk else fine(n, d)
        h, sp = (0.18, 0.70) if thk else (0.02, 0.097)
        if c == "V12":                  # fine side 0.18 x 0.20 (inside the die pad), thick side 0.36 square, cut 0.18 square
            vias += ("VIA VIAM12_M13 Default\n  LAYER M12 ;\n RECT -0.09 -0.1 0.09 0.1 ;\n  LAYER M13 ;\n RECT -0.18 -0.18 0.18 0.18 ;\n"
                     "  LAYER V12 ;\n RECT -0.09 -0.09 0.09 0.09 ;\nEND VIAM12_M13\n\n") + rule(prev, c, n, 0.09, 0.38)
        else:
            vias += via(prev, c, n, h) + rule(prev, c, n, h, sp)
        prev = n
    add += cut % ("V14", "0.057", "0.04", "V14")
    s = base.replace("LAYER Pad\n", add + "LAYER Pad\n", 1)

    def retarget(m):
        return m[0].replace("LAYER M9", "LAYER " + prev).replace("LAYER V9", "LAYER V14")
    s = re.sub(r"VIA VIA9Pad Default\n.*?END VIA9Pad\n", retarget, s, flags=re.S)
    s = re.sub(r"VIARULE Pad_M9 GENERATE.*?END Pad_M9\n", retarget, s, flags=re.S)
    i = s.index("VIA VIA9Pad Default")
    hdr = "# ASAP7 + 5 ADDED LAYERS (%s, tools/die_plan/stack14.py).  NOT the ASAP7 PDK; opt-in per kit.\n" % VERSION
    hdr += "".join("# ASSUMPTION: %s\n" % a for a in ASSUMPTIONS)
    return hdr + s[:i] + vias + s[i:]


# ------------------------------------------------------------------------------------------------------- layer map, DRC
def build_lyt(base):
    ent = ""
    for n, g in GDS.items():
        ent += ";'%s : %d/0'" % (n, g)
        if n.startswith("M"):
            ent += ";'%s.LABEL : %d/2';'%s.PIN : %d/251'" % (n, g, n, g)
    s, k = re.subn(r"(<layer-map>layer_map\([^<]*?'M9 : [^<]*?)(\)</layer-map>)", lambda m: m[1] + ent + m[2], base, count=1)
    assert k == 1, "lyt: no layer-map"
    chain = ["M9", "V9", "M10", "V10", "M11", "V11", "M12", "V12", "M13", "V13", "M14", "V14", "Pad"]
    conn = "\n  ".join("<connection>%s,%s,%s</connection>" % tuple(chain[i:i + 3]) for i in range(0, len(chain) - 2, 2))
    old = "<connection>M9,V9,Pad</connection>"
    assert old in s, "lyt: no M9,V9,Pad connection"
    s = s.replace(old, conn)
    sym = "".join("\n  <symbols>%s='%d/0'</symbols>" % (n, g) for n, g in GDS.items())
    return re.sub(r"(<symbols>V9='95/0'</symbols>)", lambda m: m[1] + sym, s, count=1)


def _drc_block(base, title, nxt):
    a = base.index("###   %s\n" % title)
    b = base.index("###   %s\n" % nxt, a)
    return base[a:b]


def _rename(block, pairs):
    """rename layer variables and rule names (two passes, so M8 -> M10 never chains into the next pair)"""
    for i, (old, _new) in enumerate(pairs):
        block = re.sub(r"\b%s\b" % old.lower(), "\x00%d\x00" % i, block)
        block = re.sub(r"\b%s\b" % old, "\x01%d\x01" % i, block)
    for i, (_old, new) in enumerate(pairs):
        block = block.replace("\x00%d\x00" % i, new.lower()).replace("\x01%d\x01" % i, new)
    return block


# A corner-to-corner violation just under its limit is a polygon one database unit wide; ``.polygons.not_interacting(...)`` and
# ``.polygons.not(...)`` merge it away once the other set is not empty (planted controls, 26 Dec 2026: M1/M2/M3.S.6, V0.S.1).
# V1/V2/V3.S.1 selected a set against itself and could never report: they now mirror V0.S.1.
def keep_slivers(s):
    for pat, rep, n in ((r"^(m[123]\.space\([^\n]*?)\.polygons\.not_interacting\(", r"\1.polygons(1.dbu).not_interacting(", 15),
                        (r"^(v0\.space\(27\.nm, euclidian\))\.polygons\.not_interacting\(", r"\1.polygons(1.dbu).not_interacting(", 1),
                        (r"^(v[0123]\.edges\.and\([^\n]*?\.space\(23\.nm, euclidian\))\.polygons\.not\(", r"\1.polygons(1.dbu).not(", 4),
                        (r"^(v([123])\.space\(27\.nm, )projection\)\.polygons\.not_interacting\(v\2spaceortho\)",
                         r"\1euclidian).polygons(1.dbu).not_interacting(v\2spaceortho)", 3)):
        s, k = re.subn(pat, rep, s, flags=re.M)
        assert k == n, "lydrc: sliver rules changed (%s: %d of %d)" % (pat, k, n)
    return s


def build_lydrc(base):
    """fine layers: the platform M8 (H) / M9 (V) / V8 rule blocks (width, spacing, area, edge length, cut size, cut spacing,
    enclosure) copied to M10..M12 / V10, V11; V9 now joins M9-M10; thick M13/M14, V12, V13: assumed width, spacing, area, cut rules"""
    defs = "".join("\n%s = input(%d, 0)" % (n.lower(), g) for n, g in GDS.items())
    s, k = re.subn(r"(?m)^(m9 = input\(90, 0\))$", lambda m: m[1] + defs, base, count=1)
    assert k == 1, "lydrc: no m9 input"
    m8, m9, v8 = _drc_block(base, "M8", "M9"), _drc_block(base, "M9", "V8"), _drc_block(base, "V8", "V9")
    assert "((v9 - m9) + (v9 - pad))" in s and "V9.PAD.EN.2" in s, "lydrc: V9 rules changed"
    s = re.sub(r"(?m)^v9\.interacting\(pad\.enclosing.*$",
               lambda m: _rename(m[0].replace("pad", "m10").replace("V9.PAD.EN.2", "V9.M10.EN.2").replace("PAD", "M10"), []), s)
    s = s.replace("((v9 - m9) + (v9 - pad))", "((v9 - m9) + (v9 - m10))").replace("V9 must be inside M9 and PAD", "V9 must be inside M9 and M10")
    add = "\n###   %s added layers (assumed rules: M8/M9/V8 copied; thick layers invented)\n" % VERSION
    add += _rename(m8, [("M8", "M10")]) + _rename(m9, [("M9", "M11")]) + _rename(m8, [("M8", "M12")])
    add += _rename(v8, [("V8", "V10"), ("M8", "M10"), ("M9", "M11")])
    add += _rename(v8, [("V8", "V11"), ("M8", "M12"), ("M9", "M11")])
    for n, _ in THICK:
        low = n.lower()
        add += ('%s.width(360.nm).output("%s.W.1", "%s min width 360nm")\n%s.space(360.nm, projection).output("%s.S.1", "%s min space 360nm")\n'
                '%s.with_area(0 .. 0.518400).output("%s.A.1", "%s min area 518400nm2")\n' % (low, n, n, low, n, n, low, n, n))
    for c, lo, hi, cw, cs in (("V12", "m12", "m13", 180, 200), ("V13", "m13", "m14", 360, 340)):
        low = c.lower()
        add += ('%s.width(%d.nm).output("%s.W.1", "%s min width %dnm")\n%s.space(%d.nm).output("%s.S.1", "%s min spacing %dnm")\n'
                '(%s - %s).output("%s.AUX.1", "%s must be inside the upper metal")\n(%s - %s).output("%s.AUX.2", "%s must be inside the lower metal")\n'
                % (low, cw, c, c, cw, low, cs, c, c, cs, low, hi, c, c, low, lo, c, c))
    i = s.rindex("</text>")
    return keep_slivers(s[:i] + add + s[i:])


# ---------------------------------------------------------------------------------------------------------------- OpenRCX
RCX_TEMPLATE = {10: 8, 11: 9, 12: 8, 13: 9, 14: 8, 15: 10}       # new metal -> platform metal whose tables it borrows
RCX_THICK_R = float(THICK_RC[0])


def _rcx_parse(base):
    tables = {}
    for m in re.finditer(r"(?m)^Metal (\d+) (RESOVER|OVER|UNDER|DIAGUNDER)((?: \d+)(?: UNDER \d+)?)\n(DIST count \d+ width \S+\n.*?END DIST\n)",
                         base, re.S):
        n, kind, key, body = int(m[1]), m[2], m[3].split(), m[4]
        if len(key) == 3:
            tables[(n, "OVERUNDER", int(key[0]), int(key[2]))] = body
        else:
            tables[(n, kind, int(key[0]))] = body
    widths = {int(m[1]): m[2] for m in re.finditer(r"(?m)^Metal (\d+) RESOVER\nWIDTH Table 1 entries:\s+(\S+)", base)}
    return tables, widths


def _rcx_scale(body, ratio):
    out = []
    for line in body.split("\n"):
        f = line.split()
        if len(f) == 4 and re.match(r"^[\d.eE+-]+$", f[0]):
            f[3] = "%.6g" % (float(f[3]) * ratio)
            line = " ".join(f)
        out.append(line)
    return "\n".join(out)


def build_rcx(base):
    """OpenRCX pattern file for 15 routing levels (M1..M14 + Pad).  ASSUMPTION: no field solver; every table of a new level is
    the platform table of M8 (H) / M9 (V) at the same relative layer distance (M13/M14 resistance scaled to the thick value,
    their capacitance left at the M9/M8 value); Pad keeps the old Pad tables."""
    tables, widths = _rcx_parse(base)
    assert "LayerCount 10\n" in base and 8 in widths and 9 in widths, "rcx: unexpected platform rules"
    head = base[:base.index("Metal 1 RESOVER\n")].replace("LayerCount 10\n", "LayerCount 15\n")
    top, out = 15, [head]
    for n in range(1, top + 1):
        t = RCX_TEMPLATE.get(n, n)
        w = widths.get(t, widths[9])
        ratio = RCX_THICK_R / float(RC["V" if t == 9 else "H"][0]) if n in (13, 14) else 1.0

        def low(k):                       # lower neighbour at the same distance (0 = substrate stays 0)
            return 0 if k == 0 else max(1, t - (n - k))

        def up(m):                        # upper neighbour at the same distance, capped at the old top
            return min(10, t + (m - n))

        def section(kind, items):
            got = [(key, tables.get((t, kind) + src)) for key, src in items]
            got = [(key, body) for key, body in got if body]
            out.append("Metal %d %s\n" % (n, kind))
            out.append("WIDTH Table 1 entries:  %s\n\n" % w if got else "WIDTH Table 0 entries: \n\n")
            for key, body in got:
                label = "Metal %d %s %d" % (n, kind, key[0]) if len(key) == 1 else "Metal %d OVER %d UNDER %d" % (n, key[0], key[1])
                out.append(label + "\n" + _rcx_scale(body, ratio) + "\n")

        def lowsrc(k):
            for c in (low(k), t - 1, 0):  # fall back to the nearest platform table that exists
                if (t, "OVER", c) in tables:
                    return c
            return 0
        section("RESOVER", [((k,), (low(k) if (t, "RESOVER", low(k)) in tables else lowsrc(k),)) for k in range(0, n)])
        section("OVER", [((k,), (lowsrc(k),)) for k in range(0, n)])
        section("UNDER", [((m,), (up(m),)) for m in range(n + 1, top + 1)])
        section("DIAGUNDER", [((m,), (up(m),)) for m in range(n + 1, top + 1)])
        if 1 < n < top:
            section("OVERUNDER", [((k, m), (max(1, lowsrc(k)), up(m))) for k in range(1, n) for m in range(n + 1, top + 1)])
    out.append(base[base.rindex("END DensityModel"):])
    return "".join(out)


def build(platform, out):
    platform, out = Path(platform), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    res = {"stack14.lef": build_lef((platform / "asap7_tech_1x_201209.lef").read_text()),
           "stack14.lyt": build_lyt((platform / "asap7.lyt").read_text()),
           "stack14.lydrc": build_lydrc((platform / "asap7.lydrc").read_text()),
           "stack14.rcx.rules": build_rcx((platform / "rcx_patterns.rules").read_text())}
    for n, t in res.items():
        (out / n).write_text(t)
    man = dict(version=VERSION, signal_top=SIGNAL_TOP, gds=GDS, assumptions=ASSUMPTIONS,
               sha256={n: hashlib.sha256(t.encode()).hexdigest() for n, t in res.items()})
    (out / "stack14.json").write_text(json.dumps(man, indent=1) + "\n")
    return man


# ------------------------------------------------------------------------------------------------------------ kit patch
def tracks_lines(kit_tracks):
    m = re.search(r"(?m)^make_tracks M9 -x_offset (\S+) -x_pitch \S+ -y_offset (\S+)", kit_tracks)
    xo, yo = (m[1], m[2]) if m else ("0.04", "0.04")
    out = "".join("make_tracks %s -x_offset 0.36 -x_pitch 0.72 -y_offset 0.36 -y_pitch 0.72\n" % n for n, _ in reversed(THICK))
    return out + "".join("make_tracks %s -x_offset %s -x_pitch 0.08 -y_offset %s -y_pitch 0.08\n" % (n, xo, yo) for n, _ in reversed(FINE))


def rc_lines():
    s = "\n# STACK14 BEGIN %s: added layers (ASSUMED R/C)\n" % VERSION
    s += "".join("set_layer_rc -layer %s -resistance %s -capacitance %s\n" % ((n,) + RC[d]) for n, d in FINE)
    s += "".join("set_layer_rc -layer %s -resistance %s -capacitance %s\n" % ((n,) + THICK_RC) for n, _ in THICK)
    s += "".join("set_layer_rc -via %s -resistance %s\n" % kv for kv in VIA_R.items())
    return s + "# STACK14 END\n"


GRANT_BODY = re.compile(r"^(set blk |set dbu |set lay |odb::dbObstruction_create )")


def strip_die_reservation(pdn):
    """remove every die M8 / M9 reservation block of a kit pdn.tcl (m8_grant '# M8 GRANT' / '# M9 GRANT', the LAYERS-M10M11 M9
    study blocks) and an earlier stack14 block.  -> (text, {block kind: obstruction lines removed})"""
    out, removed, mode = [], {}, None
    pdn = re.sub(r"(?s)\n+# STACK14 BEGIN.*?# STACK14 END\n", "\n", pdn)
    for line in pdn.split("\n"):
        g = re.match(r"# (M[89]) GRANT ", line)
        if g or line.startswith("# LAYERS-M10M11"):
            mode = g[1] if g else "study"
            removed.setdefault(mode, 0)
            continue
        if mode:
            if GRANT_BODY.match(line) or line.startswith('puts "LAYERS-M10M11') or line.startswith("for {set x 0}"):
                removed[mode] += line.count("odb::dbObstruction_create")
                continue
            if not line.strip():
                continue
            mode = None
        out.append(line)
    return "\n".join(out).rstrip("\n") + "\n", removed


def m7_straps(pdn):
    m = re.search(r"add_pdn_stripe[^\n]*-layer \{M7\} -width \{([\d.]+)\} -spacing \{([\d.]+)\} -pitch \{([\d.]+)\} -offset \{([\d.]+)\}", pdn)
    if not m:
        raise ValueError("stack14: pdn.tcl has no M7 PG stripe (add_pdn_stripe -layer {M7} -width -spacing -pitch -offset)")
    return tuple(float(v) for v in m.groups())


def keepout_tcl(straps, taps, max_layer=SIGNAL_TOP):
    w, sp, pitch, off = straps
    names = ["M8", "M9", "M10", "M11", "M12"]
    layers = names[:names.index(max_layer) + 1] if max_layer in names else []
    if not layers:
        return ""
    pts = " ".join("{%.3f %.3f}" % p for p in taps)
    names = " ".join(layers)
    t = [
        "",
        "# STACK14 BEGIN %s: die PG via-stack sites on this block's M7 straps and die clock pads over the M7 tap pins" % VERSION,
        "set s14_blk [ord::get_db_block]",
        "set s14_u [$s14_blk getDbUnitsPerMicron]",
        "set s14_d [$s14_blk getDieArea]",
        "# pdngen measures the stripe offset from the CORE origin",
        "set s14_cx [expr {double([[$s14_blk getCoreArea] xMin]) / $s14_u}]",
        "set s14_xm [expr {double([$s14_d xMax]) / $s14_u}]",
        "set s14_ym [expr {double([$s14_d yMax]) / $s14_u}]",
        "set s14_n 0",
        "proc s14_obs {blk u layers x0 y0 x1 y1} {",
        "  set d [$blk getDieArea]",
        "  set x0 [expr {max($x0, [$d xMin] / double($u))}]; set y0 [expr {max($y0, [$d yMin] / double($u))}]",
        "  set x1 [expr {min($x1, [$d xMax] / double($u))}]; set y1 [expr {min($y1, [$d yMax] / double($u))}]",
        "  if {$x1 <= $x0 || $y1 <= $y0} return",
        "  foreach n $layers {",
        "    odb::dbObstruction_create $blk [[ord::get_db_tech] findLayer $n] [expr {round($x0*$u)}] [expr {round($y0*$u)}] "
        "[expr {round($x1*$u)}] [expr {round($y1*$u)}] } }",
        "for {set x0 [expr {$s14_cx + %g}]} {$x0 < $s14_xm} {set x0 [expr {$x0 + %g}]} {" % (off, pitch),
        "  foreach dx {0.0 %g} {" % (w + sp),
        "    set x [expr {$x0 + $dx}]",
        "    if {$x + %g > $s14_xm} continue" % (w / 2),
        "    for {set y %g} {$y <= $s14_ym - %g} {set y [expr {$y + %g}]} {" % (STACK_Y_OFF, STACK_Y_EDGE, STACK_Y_PITCH),
        "      if {$y < %g} continue" % STACK_Y_EDGE,
        "      s14_obs $s14_blk $s14_u {%s} [expr {$x - %g}] [expr {$y - %g}] [expr {$x + %g}] [expr {$y + %g}]"
        % (names, w / 2, STACK_H / 2, w / 2, STACK_H / 2),
        "      incr s14_n } } }",
        "foreach p {%s} {" % pts,
        "  lassign $p x y",
        "  s14_obs $s14_blk $s14_u {%s} [expr {$x - %g}] [expr {$y - %g}] [expr {$x + %g}] [expr {$y + %g}] }"
        % (names, TAP_HALF, TAP_HALF, TAP_HALF, TAP_HALF),
        'puts "STACK14 keepout: $s14_n PG stack sites and %d clock tap pads on %s"' % (len(taps), names),
        "# STACK14 END",
        ""]
    return "\n".join(t)


PAD_SPACE = 0.04        # um kept free around a pad in the block abstract (min spacing of M8..M12)


def pad_rects(die, straps, core_x0, taps):
    """the keepout_tcl pads as (x0, y0, x1, y1) um rects for a block of size die = (W, H)"""
    w, sp, pitch, off = straps
    xm, ym = die
    ys, y = [], STACK_Y_OFF
    while y <= ym - STACK_Y_EDGE + 1e-9:
        if y >= STACK_Y_EDGE:
            ys.append(y)
        y += STACK_Y_PITCH
    out, x0 = [], core_x0 + off
    while x0 < xm:
        for dx in (0.0, w + sp):
            x = x0 + dx
            if x + w / 2 <= xm + 1e-9:
                out += [(x - w / 2, y - STACK_H / 2, x + w / 2, y + STACK_H / 2) for y in ys]
        x0 += pitch
    return out + [(x - TAP_HALF, y - TAP_HALF, x + TAP_HALF, y + TAP_HALF) for x, y in taps]


def subtract(rect, holes):
    """rect minus holes -> rects (horizontal bands)"""
    x0, y0, x1, y1 = rect
    hit = sorted((h for h in holes if h[0] < x1 - 1e-9 and h[2] > x0 + 1e-9 and h[1] < y1 - 1e-9 and h[3] > y0 + 1e-9), key=lambda h: h[1])
    if not hit:
        return [rect]
    edges = sorted({y0, y1} | {min(max(v, y0), y1) for h in hit for v in (h[1], h[3])})
    out, active, i, prev = [], [], 0, None
    for a, b in zip(edges, edges[1:]):
        while i < len(hit) and hit[i][1] <= a + 1e-9:
            active.append(hit[i])
            i += 1
        active = [h for h in active if h[3] > a + 1e-9]
        keep, x = [], x0
        for h0, h1 in sorted((h[0], h[2]) for h in active):
            if h0 > x + 1e-9:
                keep.append((x, min(h0, x1)))
            x = max(x, h1)
        if x < x1 - 1e-9:
            keep.append((x, x1))
        if prev is not None and prev[0] == keep:          # merge equal bands
            for j in range(prev[1], len(out)):
                out[j] = (out[j][0], out[j][1], out[j][2], b)
        else:
            prev = (keep, len(out))
            out += [(p, a, q, b) for p, q in keep]
    return out


def fix_abstract_lef(text, pads, layers=("M8", "M9", "M10", "M11", "M12")):
    """cut the die's via-stack and clock pads (grown by PAD_SPACE) out of every M8..M12 OBS rect of a block abstract, so the die
    stacks can pass; pins and all other layers are unchanged.  -> (text, {layer: OBS rects touched})"""
    holes = [(a - PAD_SPACE, b - PAD_SPACE, c + PAD_SPACE, d + PAD_SPACE) for a, b, c, d in pads]
    bins = {}
    for h in holes:
        for k in range(int(h[1] // 20), int(h[3] // 20) + 1):
            bins.setdefault(k, []).append(h)
    out, touched, in_obs, layer = [], {}, False, None
    for line in text.split("\n"):
        s = line.strip()
        if s == "OBS":
            in_obs = True
        elif in_obs and s == "END":
            in_obs, layer = False, None
        elif in_obs and s.startswith("LAYER "):
            layer = s.split()[1]
        elif in_obs and layer in layers:
            if s.startswith("POLYGON"):
                raise ValueError(f"stack14 fixlef: POLYGON obstruction on {layer} is not handled")
            if s.startswith("RECT "):
                r = tuple(float(v) for v in s.split()[1:5])
                near = {h for k in range(int(r[1] // 20), int(r[3] // 20) + 1) for h in bins.get(k, ())}
                pieces = subtract(r, near)
                if pieces != [r]:
                    touched[layer] = touched.get(layer, 0) + 1
                    out += ["      RECT %.4f %.4f %.4f %.4f ;" % p for p in pieces]
                    continue
        out.append(line)
    return "\n".join(out), touched


def kit_pads(kit, taps=None):
    kit = Path(kit)
    rec = json.loads((kit / "stack14_kit.json").read_text())
    cfg = (kit / "config.mk").read_text()
    die = [float(v) for v in re.findall(r"(?m)^export DIE_AREA\s*=\s*(.*)$", cfg)[-1].split()]
    core = [float(v) for v in re.findall(r"(?m)^export CORE_AREA\s*=\s*(.*)$", cfg)[-1].split()]
    straps = m7_straps((kit / "pdn.tcl").read_text())
    taps = taps if taps is not None else [tuple(p) for p in rec.get("taps", [])]
    if not taps:
        raise ValueError("stack14 fixlef: the kit record has no tap list; give --taps")
    return pad_rects((die[2], die[3]), straps, core[0], taps)


def _rewrite(p, new, ref):
    """replace the file (kits hardlink: never write through) and keep a reference mtime (re-synthesis guard compares mtimes)"""
    st = os.stat(p) if p.exists() else ref
    if p.exists():
        p.unlink()
    p.write_text(new)
    os.utime(p, (st.st_atime, st.st_mtime))


def patch(kit, taps, max_layer=SIGNAL_TOP, files=FILES):
    kit, files = Path(kit), Path(files)
    man = json.loads((files / "stack14.json").read_text())
    ref = os.stat(kit / "config.mk")
    for n, sha in man["sha256"].items():
        text = (files / n).read_text()
        if hashlib.sha256(text.encode()).hexdigest() != sha:
            raise ValueError(f"stack14: {n} does not match stack14.json")
        _rewrite(kit / n, text, ref)
    cfg = (kit / "config.mk").read_text()
    cfg = re.sub(r"(?s)\n+# STACK14 BEGIN.*?# STACK14 END\n", "\n", cfg)
    cfg = re.sub(r"(?m)^# LAYERS-M10M11[^\n]*\n|^override export TECH_LEF = /work/asap7_PLUS_ADDED_LAYERS[^\n]*\n", "", cfg)
    cfg, k = re.subn(r"(?m)^export MAX_ROUTING_LAYER\s*=.*$", "export MAX_ROUTING_LAYER = %s" % max_layer, cfg)
    if not k:
        raise ValueError("stack14: config.mk has no export MAX_ROUTING_LAYER")
    cfg += ("\n# STACK14 BEGIN %s: ASAP7 + 5 added layers (opt-in)\noverride export TECH_LEF = /work/stack14.lef\n"
            "override export KLAYOUT_TECH_FILE = /work/stack14.lyt\noverride export KLAYOUT_DRC_FILE = /work/stack14.lydrc\n"
            "override export RCX_RULES = /work/stack14.rcx.rules\n# STACK14 END\n" % VERSION)
    _rewrite(kit / "config.mk", cfg, ref)
    tr = (kit / "make_tracks.tcl").read_text()
    tr = re.sub(r"(?m)^make_tracks M1[0-4] [^\n]*\n", "", tr)
    _rewrite(kit / "make_tracks.tcl", tracks_lines(tr) + tr, ref)
    rcf = kit / "setRC_rcx.tcl"
    rc = rcf.read_text()
    rc = re.sub(r"(?s)\n+# STACK14 BEGIN.*?# STACK14 END\n", "\n", rc)
    rc = re.sub(r"(?m)^# LAYERS-M10M11[^\n]*\n|^set_layer_rc -layer M1[0-3] [^\n]*\n|^set_layer_rc -via V1[0-2] [^\n]*\n", "", rc)
    _rewrite(rcf, rc + rc_lines(), ref)
    pdn, removed = strip_die_reservation((kit / "pdn.tcl").read_text())
    resets = [p for p in reset_pin_points(kit) if p not in taps]
    taps = list(taps) + resets
    pdn += keepout_tcl(m7_straps(pdn), taps, max_layer)
    _rewrite(kit / "pdn.tcl", pdn, ref)
    # the run script rewrites the abstract's M8 / M9 OBS to the die grant when m8_grant.json exists: there is no grant any more
    if (kit / "m8_grant.json").exists():
        os.replace(kit / "m8_grant.json", kit / "m8_grant.json.pre_stack14")
    if Path(__file__).resolve() != (kit / "stack14.py").resolve():
        _rewrite(kit / "stack14.py", Path(__file__).read_text(), ref)      # the run script calls it for the abstract
    rec = dict(version=VERSION, max_routing_layer=max_layer, die_reservation_removed=removed, clock_taps=len(taps) - len(resets),
               reset_pin_pads=len(resets), taps=taps,
               files=man["sha256"], assumptions=ASSUMPTIONS)
    (kit / "stack14_kit.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rec


RESET_PIN_RE = re.compile(r"(^|_)(a?rst|reset)(_?n)?(_|\[|$)|^rst_o", re.I)


def reset_pin_points(kit):
    """(x, y) of the block's reset pins from the kit's plan_pins.json (die plan pin records); [] when the kit has none"""
    f = Path(kit) / "plan_pins.json"
    if not f.is_file():
        return []
    d = json.loads(f.read_text())
    pins = d.get("pins", []) if isinstance(d, dict) else d
    return [(float(p["x"]), float(p["y"])) for p in pins if RESET_PIN_RE.search(str(p.get("name", "")))]


def plan_taps(plan, tn):
    sys.path.insert(0, str(HERE))
    import schema as S
    return taps_of(S.Plan(S.load(plan), Path(plan)), tn)


def taps_of(P, tn):
    sys.path.insert(0, str(HERE))
    import schema as S
    return [(float(x), float(y)) for _, x, y in S.tap_grid(P, tn)] + [(float(r[1]), float(r[2])) for r in S.core_taps(P, tn)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("platform")
    b.add_argument("out")
    p = sub.add_parser("patch")
    p.add_argument("kit")
    p.add_argument("--taps")
    p.add_argument("--plan")
    p.add_argument("--type")
    p.add_argument("--max-layer", default=SIGNAL_TOP, choices=["M7", "M8", "M9", "M10", "M11", "M12"])
    p.add_argument("--files", default=str(FILES))
    f = sub.add_parser("fixlef")
    f.add_argument("--kit", required=True)
    f.add_argument("--taps")
    f.add_argument("lef", nargs="+")
    a = ap.parse_args(argv)
    if a.cmd == "fixlef":
        pads = kit_pads(a.kit, [tuple(map(float, x.split())) for x in Path(a.taps).read_text().split("\n") if x.strip()] if a.taps else None)
        for lef in map(Path, a.lef):
            text, touched = fix_abstract_lef(lef.read_text(), pads)
            lef.write_text(text)
            print("STACK14 fixlef", lef, "pads", len(pads), "OBS rects cut", json.dumps(touched))
        return 0
    if a.cmd == "build":
        print("STACK14 built", json.dumps(build(a.platform, a.out)["sha256"]))
        return 0
    if a.taps:
        taps = [tuple(map(float, s.split())) for s in Path(a.taps).read_text().split("\n") if s.strip()]
    elif a.plan and a.type:
        taps = plan_taps(a.plan, a.type)
    else:
        ap.error("patch needs --taps FILE or --plan P --type T (the die clock pads sit over the block's tap pins)")
    r = patch(a.kit, taps, a.max_layer, a.files)
    print("STACK14 patched", a.kit, json.dumps({k: r[k] for k in ("max_routing_layer", "die_reservation_removed", "clock_taps", "reset_pin_pads")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
