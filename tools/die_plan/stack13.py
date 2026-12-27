#!/usr/bin/env python3
"""stack13: "ASAP7 + 4 added layers", the ONE adopted metal stack (OWNER 12-08, verbatim: "use ASAP7 plus four layers" and "yes,
adopt the coarser pitch according to TSMC table").  Supersedes stack14.  Opt-in per kit; every value above M9 is an ASSUMPTION.

  M1-M9  unchanged ASAP7     M10 H, M11 V  signal, 124 nm pitch, only where physical fixes cannot solve congestion
  M12 H, M13 V  thick 720 nm: die PG, die clock, die reset.  NO block signal on M12 or above.

  stack13.py build PLATFORM_DIR OUT
  stack13.py patch KIT [--taps F | --plan P --type T] [--max-layer M9|M10|M11] [--files DIR]    (default M9; before floorplan)
  stack13.py fixlef --kit KIT [--taps F] LEF...  cut the die pads out of the block abstract's M8..M11 OBS (after export)
A patched kit needs its 1_synth.odb rebuilt on the new LEF (make ... do-1_synth from the existing 1_2_yosys.v).
In generation: OT_GEN_STACK13=1 [OT_GEN_STACK13_MAX=M9|M10|M11]."""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = HERE.parent.parent / "physical" / "common_flow" / "stack13"
VERSION = "stack13.v1"
FINE = (("M10", "H"), ("M11", "V"))
THICK = (("M12", "H"), ("M13", "V"))
SIGNAL_TOP = "M11"          # highest block signal layer
DEFAULT_MAX = "M9"
FINE_PITCH, FINE_W = 0.124, 0.062
GDS = {"M10": 110, "V10": 115, "M11": 120, "V11": 125, "M12": 130, "V12": 135, "M13": 140, "V13": 145}
RC = {"H": ("5.45010E-03", "1.03962E-01"), "V": ("5.73907E-03", "9.28446E-02")}   # kOhm/um, fF/um: M8 / M9 R x 40/62, C kept
THICK_RC = ("6.11000E-05", "2.00000E-01")                                          # 0.022 ohm/sq / 0.36 um; C assumed
VIA_R = {"V9": "6.30000E-03", "V10": "4.00000E-03", "V11": "1.00000E-03", "V12": "5.00000E-04"}
STACK_Y_PITCH, STACK_Y_OFF, STACK_H, TAP_HALF = 4.32, 2.16, 0.20, 0.20             # um
STACK_Y_EDGE = 4.411          # DIE-ASSEMBLY 12-07: no PG stack site closer than this to the block's S / N edge
PG_V4_BAR = "OT_PG_V4_M5_120"
PG_V4_BAR_LEF = f"""VIA {PG_V4_BAR}
  LAYER M4 ;
 RECT -0.072 -0.012 0.072 0.012 ;
  LAYER V4 ;
 RECT -0.060 -0.012 0.060 0.012 ;
  LAYER M5 ;
 RECT -0.060 -0.024 0.060 0.024 ;
END {PG_V4_BAR}

"""
ASSUMPTIONS = [
    "No foundry or ASAP7 rule, RC or GDS layer exists above M9; every value below is invented for academic validation.",
    "M10 (H), M11 (V): pitch 124 nm, width 62, spacing 62 (OWNER: coarser pitch per the TSMC table), M8 / M9 rule shapes otherwise; "
    "R = M8 / M9 R x 40/62, C unchanged; V9 40 nm cut (M9 side), V10 62 nm cut / spacing 90.",
    "M12 (H), M13 (V): thick, pitch 720 nm, width 360, spacing 360, thickness 850 nm, 0.022 ohm/sq, C 0.20 fF/um, max width 12 um; "
    "V11 180 nm cut / spacing 200 (lands inside the die pad on M11), V12 360 nm / 340.",
    "The 124 nm tracks do not repeat on the 8.64 um die lattice: M10 / M11 are block-internal; a die route over a block on them is "
    "not track-aligned with mirrored instances.",
    "ASAP7 Pad stays above M13 and is not routed; V9 joins M9-M10, V13 joins M13-Pad.  GDS M10..M13 = 110,120,130,140.",
    "KLayout DRC: width / spacing / area / cut size / cut spacing / 20 nm two-side enclosure for the added layers only (no deck).",
    "OpenRCX: no field solver; stack13.rcx.rules borrows M8 / M9 tables (M10 / M11 resistance x 40/62, M12 / M13 thick value).",
    "Die PG reaches a block's M7 straps by via stacks: one per M7 strap per 4.32 um, a (strap width) x 0.20 um pad on M8..M11; "
    "y = 2.16 + 4.32k with 4.411 <= y <= H - 4.411; die clock / reset reach each tap and reset pin by a 0.40 um pad on M8..M11. "
    "IR drop is NOT analysed.",
]


# ------------------------------------------------------------------------------------------------------------------ LEF
def _block(text, name):
    return re.search(r"LAYER %s\n.*?END %s\n" % (name, name), text, re.S)[0]


def build_lef(base):
    m8, m9 = _block(base, "M8"), _block(base, "M9")
    cutl = "LAYER %s\n  TYPE CUT ;\n SPACING %s ;\n WIDTH %s ;\nEND %s\n\n"

    def fine(n, d):
        src, old = (m8, "M8") if d == "H" else (m9, "M9")
        t = re.sub(r" MINIMUMCUT[^\n]*\n| MAXWIDTH[^\n]*\n", "", src.replace("LAYER " + old, "LAYER " + n).replace("END " + old, "END " + n))
        t = t.replace(" PITCH 0.08 0.08 ;", " PITCH 0.124 0.124 ;").replace(" WIDTH 0.04 ;", " WIDTH 0.062 ;")
        t = t.replace(" AREA 0.00752 ;", " AREA 0.01807 ;").replace(" MINSTEP 0.04 STEP ;", " MINSTEP 0.062 STEP ;")
        t = re.sub(r"(?m)^( WIDTH \S+)((?: 0\.04)+)", lambda m: m[1] + m[2].replace("0.04", "0.062"), t)
        return t + "\n"

    def thick(n, d):
        return ("LAYER %s\n  TYPE ROUTING ;\n  DIRECTION %s ;\n PITCH 0.72 0.72 ;\n WIDTH 0.36 ;\n SPACING 0.36 ;\n AREA 0.5184 ;\n"
                " THICKNESS 0.85 ;\n RESISTANCE RPERSQ 0.022 ;\n MAXWIDTH 12.0 ;\nEND %s\n\n" % (n, "HORIZONTAL" if d == "H" else "VERTICAL", n))

    def via(lo, c, hi, lr, hr, ch):
        box = lambda r: " RECT %g %g %g %g ;\n" % (-r[0], -r[1], r[0], r[1])
        return "VIA VIA%s_%s Default\n  LAYER %s ;\n%s  LAYER %s ;\n%s  LAYER %s ;\n%sEND VIA%s_%s\n\n" % (
            lo, hi, lo, box(lr), hi, box(hr), c, box((ch, ch)), lo, hi)

    def rule(lo, c, hi, ch, sp, elo, ehi):
        return ("VIARULE %s_%s GENERATE DEFAULT\n  LAYER %s ;\n ENCLOSURE %g %g ;\n  LAYER %s ;\n ENCLOSURE %g %g ;\n  LAYER %s ;\n"
                " RECT %g %g %g %g ;\n SPACING %g BY %g ;\nEND %s_%s\n\n" % (hi, lo, lo, elo[0], elo[1], hi, ehi[0], ehi[1], c,
                                                                       -ch, -ch, ch, ch, sp, sp, hi, lo))
    add = fine("M10", "H") + cutl % ("V10", "0.09", "0.062", "V10") + fine("M11", "V") + cutl % ("V11", "0.2", "0.18", "V11")
    add += thick("M12", "H") + cutl % ("V12", "0.34", "0.36", "V12") + thick("M13", "V") + cutl % ("V13", "0.057", "0.04", "V13")
    # via shapes keep 20 nm enclosure of the cut along each metal's own direction
    vias = via("M9", "V9", "M10", (0.02, 0.04), (0.042, 0.031), 0.02) + rule("M9", "V9", "M10", 0.02, 0.097, (0.0, 0.02), (0.022, 0.011))
    vias += via("M10", "V10", "M11", (0.051, 0.031), (0.031, 0.051), 0.031) + rule("M10", "V10", "M11", 0.031, 0.152, (0.02, 0.0), (0.0, 0.02))
    vias += via("M11", "V11", "M12", (0.09, 0.11), (0.18, 0.18), 0.09) + rule("M11", "V11", "M12", 0.09, 0.38, (0.0, 0.02), (0.02, 0.02))
    vias += via("M12", "V12", "M13", (0.18, 0.18), (0.18, 0.18), 0.18) + rule("M12", "V12", "M13", 0.18, 0.70, (0.0, 0.0), (0.0, 0.0))
    s = base.replace("LAYER Pad\n", add + "LAYER Pad\n", 1)

    def retarget(m):
        return m[0].replace("LAYER M9", "LAYER M13").replace("LAYER V9", "LAYER V13")
    s = re.sub(r"VIA VIA9Pad Default\n.*?END VIA9Pad\n", retarget, s, flags=re.S)
    s = re.sub(r"VIARULE Pad_M9 GENERATE.*?END Pad_M9\n", retarget, s, flags=re.S)
    i = s.index("VIA VIA9Pad Default")
    hdr = "# ASAP7 + 4 ADDED LAYERS (%s, tools/die_plan/stack13.py).  NOT the ASAP7 PDK; opt-in per kit.\n" % VERSION
    hdr += "".join("# ASSUMPTION: %s\n" % a for a in ASSUMPTIONS)
    return hdr + s[:i] + vias + PG_V4_BAR_LEF + s[i:]


# ------------------------------------------------------------------------------------------------------- layer map, DRC
def build_lyt(base):
    ent = ""
    for n, g in GDS.items():
        ent += ";'%s : %d/0'" % (n, g)
        if n.startswith("M"):
            ent += ";'%s.LABEL : %d/2';'%s.PIN : %d/251'" % (n, g, n, g)
    # LYT-MAP 12-08: the technology file has empty layer maps too; extend the one that maps M9 (extending an empty one gave
    # "layer_map(;..." and every stack13 GDS merge died in Technology.load)
    s, k = re.subn(r"(<layer-map>layer_map\([^<]*?'M9 : [^<]*?)(\)</layer-map>)", lambda m: m[1] + ent + m[2], base, count=1)
    assert k == 1, "lyt: no layer-map that maps M9"
    chain = ["M9", "V9", "M10", "V10", "M11", "V11", "M12", "V12", "M13", "V13", "Pad"]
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
    """added metals: width, spacing, area; added cuts: size, spacing; 20 nm enclosure on two opposite sides for V9 (M10) and V10;
    V9 joins M9-M10"""
    defs = "".join("\n%s = input(%d, 0)" % (n.lower(), g) for n, g in GDS.items())
    s, k = re.subn(r"(?m)^(m9 = input\(90, 0\))$", lambda m: m[1] + defs, base, count=1)
    assert k == 1, "lydrc: no m9 input"
    assert "((v9 - m9) + (v9 - pad))" in s and "V9.PAD.EN.2" in s, "lydrc: V9 rules changed"
    s = re.sub(r"(?m)^v9\.interacting\(pad\.enclosing.*$",
               lambda m: m[0].replace("pad", "m10").replace("V9.PAD.EN.2", "V9.M10.EN.2").replace("PAD", "M10"), s)
    s = s.replace("((v9 - m9) + (v9 - pad))", "((v9 - m9) + (v9 - m10))").replace("V9 must be inside M9 and PAD", "V9 must be inside M9 and M10")
    add = "\n###   %s added layers (assumed rules)\n" % VERSION
    for n, w, area in (("M10", 62, 0.01807), ("M11", 62, 0.01807), ("M12", 360, 0.5184), ("M13", 360, 0.5184)):
        low = n.lower()
        add += ('%s.width(%d.nm).output("%s.W.1", "%s min width %dnm")\n%s.space(%d.nm, projection).output("%s.S.1", "%s min space %dnm")\n'
                '%s.with_area(0 .. %.6f).output("%s.A.1", "%s min area")\n' % (low, w, n, n, w, low, w, n, n, w, low, area, n, n))
    for c, lo, hi, cw, cs in (("V10", "m10", "m11", 62, 90), ("V11", "m11", "m12", 180, 200), ("V12", "m12", "m13", 360, 340)):
        low = c.lower()
        add += ('%s.width(%d.nm).output("%s.W.1", "%s min width %dnm")\n%s.space(%d.nm).output("%s.S.1", "%s min spacing %dnm")\n'
                '(%s - %s).output("%s.AUX.1", "%s must be inside the upper metal")\n(%s - %s).output("%s.AUX.2", "%s must be inside the lower metal")\n'
                % (low, cw, c, c, cw, low, cs, c, c, cs, low, hi, c, c, low, lo, c, c))
    i = s.rindex("</text>")
    return keep_slivers(s[:i] + add + s[i:])


# ---------------------------------------------------------------------------------------------------------------- OpenRCX
RCX_TEMPLATE = {10: 8, 11: 9, 12: 8, 13: 9, 14: 10}       # new metal -> platform metal whose tables it borrows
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
    """OpenRCX pattern file for 14 routing levels (M1..M13 + Pad).  ASSUMPTION: no field solver; every table of a new level is
    the platform table of M8 (H) / M9 (V) at the same relative layer distance (M13/M14 resistance scaled to the thick value,
    their capacitance left at the M9/M8 value); Pad keeps the old Pad tables."""
    tables, widths = _rcx_parse(base)
    assert "LayerCount 10\n" in base and 8 in widths and 9 in widths, "rcx: unexpected platform rules"
    head = base[:base.index("Metal 1 RESOVER\n")].replace("LayerCount 10\n", "LayerCount 14\n")
    top, out = 14, [head]
    for n in range(1, top + 1):
        t = RCX_TEMPLATE.get(n, n)
        w = "%g" % FINE_W if n in (10, 11) else widths.get(t, widths[9])
        ratio = RCX_THICK_R / 8.9e-3 if n in (12, 13) else 40.0 / 62.0 if n in (10, 11) else 1.0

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
    res = {"stack13.lef": build_lef((platform / "asap7_tech_1x_201209.lef").read_text()),
           "stack13.lyt": build_lyt((platform / "asap7.lyt").read_text()),
           "stack13.lydrc": build_lydrc((platform / "asap7.lydrc").read_text()),
           "stack13.rcx.rules": build_rcx((platform / "rcx_patterns.rules").read_text())}
    for n, t in res.items():
        (out / n).write_text(t)
    man = dict(version=VERSION, fine_pitch_um=FINE_PITCH, signal_top=SIGNAL_TOP, gds=GDS, assumptions=ASSUMPTIONS,
               sha256={n: hashlib.sha256(t.encode()).hexdigest() for n, t in res.items()})
    (out / "stack13.json").write_text(json.dumps(man, indent=1) + "\n")
    return man


# ------------------------------------------------------------------------------------------------------------ kit patch
def tracks_lines(kit_tracks):
    """thick M12 / M13 at 0.72, M10 / M11 at 124 nm (offset = pitch / 2)"""
    out = "".join("make_tracks %s -x_offset 0.36 -x_pitch 0.72 -y_offset 0.36 -y_pitch 0.72\n" % n for n, _ in reversed(THICK))
    return out + "".join("make_tracks %s -x_offset 0.062 -x_pitch 0.124 -y_offset 0.062 -y_pitch 0.124\n" % n for n, _ in reversed(FINE))


def rc_lines():
    s = "\n# STACK13 BEGIN %s: added layers (ASSUMED R/C)\n" % VERSION
    s += "".join("set_layer_rc -layer %s -resistance %s -capacitance %s\n" % ((n,) + RC[d]) for n, d in FINE)
    s += "".join("set_layer_rc -layer %s -resistance %s -capacitance %s\n" % ((n,) + THICK_RC) for n, _ in THICK)
    s += "".join("set_layer_rc -via %s -resistance %s\n" % kv for kv in VIA_R.items())
    return s + "# STACK13 END\n"


GRANT_BODY = re.compile(r"^(set blk |set dbu |set lay |odb::dbObstruction_create )")


def strip_die_reservation(pdn):
    """remove every die M8 / M9 reservation block of a kit pdn.tcl (m8_grant '# M8 GRANT' / '# M9 GRANT', the LAYERS-M10M11 M9
    study blocks) and an earlier stack14 block.  -> (text, {block kind: obstruction lines removed})"""
    out, removed, mode = [], {}, None
    pdn = re.sub(r"(?s)\n+# STACK1[34] BEGIN.*?# STACK1[34] END\n", "\n", pdn)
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


def keepout_tcl(straps, taps, max_layer=DEFAULT_MAX):
    w, sp, pitch, off = straps
    names = ["M8", "M9", "M10", "M11"]
    layers = names[:names.index(max_layer) + 1] if max_layer in names else []
    if not layers:
        return ""
    pts = " ".join("{%.3f %.3f}" % p for p in taps)
    names = " ".join(layers)
    t = [
        "",
        "# STACK13 BEGIN %s: die PG via-stack sites on this block's M7 straps and die clock pads over the M7 tap pins" % VERSION,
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
        'puts "STACK13 keepout: $s14_n PG stack sites and %d clock tap pads on %s"' % (len(taps), names),
        "# STACK13 END",
        ""]
    return "\n".join(t)


PAD_SAME_UM = 0.005     # a plan tap and a pin are the SAME pad only within 5 nm (QC-CL622 12-10: 0.21 hid 40 offset cl622 pads); that pad is drawn at the PIN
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


def fix_abstract_lef(text, pads, layers=("M8", "M9", "M10", "M11")):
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
    rec = json.loads((kit / "stack13_kit.json").read_text())
    cfg = (kit / "config.mk").read_text()
    die = [float(v) for v in re.findall(r"(?m)^export DIE_AREA\s*=\s*(.*)$", cfg)[-1].split()]
    core = [float(v) for v in re.findall(r"(?m)^export CORE_AREA\s*=\s*(.*)$", cfg)[-1].split()]
    straps = m7_straps((kit / "pdn.tcl").read_text())
    taps = taps if taps is not None else [tuple(p) for p in rec.get("taps", [])]
    if not taps:
        raise ValueError("stack14 fixlef: the kit record has no tap list; give --taps")
    if HEAD_START_FLAG in cfg.splitlines() or "head_start_pads_nm" in rec:
        starts = head_start_boxes_nm(_pins(kit, None))
        if starts != rec.get("head_start_pads_nm") or not set(head_start_sites(starts)).issubset(map(tuple, taps)):
            raise ValueError("missing or stale START pads in abstract")
    return pad_rects((die[2], die[3]), straps, core[0], taps)


# LANDING-PADS 12-26 (DIE-S81, COORD): the die reaches the M7 pins fclk_* / cland_* only from M8 or above; keepout_tcl frees M8..M11 over clk* and reset
# pins alone.  landing_pads.py puts a block with its value (LAYERS:HX,HY, half sizes in um around the pin centre) into pdn.tcl; config.mk may override it.
LANDING_ENV = "OT_LANDING_PIN_PADS"
LANDING_PIN_RE = re.compile(r"^(fclk|cland)_")
LANDING_LAYERS = ("M8", "M9", "M10", "M11")


def landing_spec(spec):
    """'M8,M9:0.2,0.4' -> (("M8", "M9"), 0.2, 0.4); layers and size have no default"""
    m = re.fullmatch(r"(M\d+(?:,M\d+)*):(\d+(?:\.\d+)?),(\d+(?:\.\d+)?)", str(spec or "").strip())
    if not m:
        raise ValueError(f"{LANDING_ENV}: {spec!r} is not LAYERS:HX,HY, e.g. M8,M9:0.2,0.4 (half sizes in um)")
    layers, hx, hy = tuple(m[1].split(",")), float(m[2]), float(m[3])
    if len(set(layers)) != len(layers) or set(layers) - set(LANDING_LAYERS):
        raise ValueError(f"{LANDING_ENV}: layers {m[1]}: each at most once, only {', '.join(LANDING_LAYERS)}")
    if not (0 < hx <= 5 and 0 < hy <= 5):
        raise ValueError(f"{LANDING_ENV}: half size {hx:g} x {hy:g} um is not within 0..5")
    return layers, hx, hy


def landing_value(kit):
    """the value the supply grid step used: config.mk, else the block in pdn.tcl ("" = off or no block)"""
    kit = Path(kit)
    pdn = (kit / "pdn.tcl").read_text() if (kit / "pdn.tcl").is_file() else ""
    b = re.search(r"(?s)# LANDING-PADS BEGIN.*?# LANDING-PADS END", pdn)
    if not b:
        return ""
    v = [x for x in re.findall(r"(?m)^\s*(?:override\s+)?export\s+%s\s*[:?]?=[ \t]*(.*?)[ \t]*$" % LANDING_ENV, (kit / "config.mk").read_text())][-1:]
    v = (v[0] if v and v[0] else re.search(r'(?m)^  set spec "([^"]*)"$', b[0])[1])
    return "" if v == "off" else v


def landing_pins(pins):
    """the landing pins of the plan's pin records; raises when there is none or one is not on M7"""
    mine = [p for p in pins if LANDING_PIN_RE.match(str(p.get("name", "")))]
    if not mine:
        raise ValueError(f"{LANDING_ENV} is on, but no pin is named fclk_* or cland_*")
    off = sorted(f"{p['name']} on {p.get('layer')}" for p in mine if p.get("layer") != "M7")
    if off:
        raise ValueError(f"{LANDING_ENV}: {len(off)} of {len(mine)} landing pins are not on M7: " + ", ".join(off[:4]))
    return mine


def landing_pads(kit, pins=None):
    """(pads, layers) for the block abstract; ([], ()) with the switch off"""
    v = landing_value(kit)
    if not v:
        return [], ()
    layers, hx, hy = landing_spec(v)
    return [(float(p["x"]) - hx, float(p["y"]) - hy, float(p["x"]) + hx, float(p["y"]) + hy) for p in landing_pins(_pins(kit, pins))], layers


def _rewrite(p, new, ref):
    """replace the file (kits hardlink: never write through) and keep a reference mtime (re-synthesis guard compares mtimes)"""
    st = os.stat(p) if p.exists() else ref
    if p.exists():
        p.unlink()
    p.write_text(new)
    os.utime(p, (st.st_atime, st.st_mtime))


def pg_v4_bar(pdn):
    """Use a full-width V4 cut on the stock 120 nm M5 power stripes."""
    widths = re.findall(r"(?m)^add_pdn_stripe -grid \{top\} -layer \{M5\} -width \{([^{}]+)\}", pdn)
    if widths != ["0.12"]:
        return pdn
    # M5 is vertical. A 120 nm bar spanning its width satisfies V4.M5.AUX.2.
    # Limit the fixed via to the stock top stack and M4 macro connections.
    stock = (r"(?m)^(add_pdn_connect -grid \{top\} -layers \{M2 M5\}|"
             r"add_pdn_connect -grid \{(?:core_pg_M4|core_macros|macro)\} -layers \{M4 M5\})$")
    return re.sub(stock, lambda m: f"{m[0]} -fixed_vias {{{PG_V4_BAR}}}", pdn)


LOW_STACK_ENV = "OT_ALLOW_LOW_STACK"                 # =1 together with a reason: the documented override of the M9 default (no tool sets it)
LOW_STACK_REASON_ENV = "OT_ALLOW_LOW_STACK_REASON"
CEILING_RECEIPT = "stack_ceiling.json"
CONS_DEFAULT_CAP = "M6"                              # gen_phys.CONS_KIT_MAX_LAYER


class StackCeilingRefused(ValueError):
    """a routing ceiling the OWNER rule does not allow: M8 or lower without the override, M10 / M11 without the plan's listed exception"""


def _layer_n(name):
    m = re.fullmatch(r"M(\d+)", str(name or "").strip())
    return int(m[1]) if m else 0


def resolve(layer_budget, env, plan_known=True):
    """LAYER-DEFAULT 12-17 (OWNER rule: the default routing stack is M1-M9, M1-M8 is never attempted, the only exception is M1-M11).
    -> dict(wanted, max_layer, low_stack_reason, exception, asked).  No flag and no plan key = stack13 with MAX_ROUTING_LAYER M9.
      - env OT_GEN_STACK13 = 0, OT_GEN_STACK13_MAX below M9, or plan layer_budget.stack_layers other than 13 (when set): a LOW stack.
        Refused (StackCeilingRefused) unless env OT_ALLOW_LOW_STACK = 1 AND OT_ALLOW_LOW_STACK_REASON is non-blank; the reason is returned
        as low_stack_reason for the kit receipt.  OT_GEN_STACK13 = 0 / stack_layers != 13 under the override = no stack13 patch (wanted False).
      - OT_GEN_STACK13_MAX = M10 / M11: only when the plan lists layer_budget.stack_exception = {"max": that layer, "reason": non-blank}.
        Listing the exception alone never raises the default.
    plan_known=False: the plan's stack_exception is not at hand (a preflight on the env alone): M10 / M11 pass here and are judged where the plan is.
    NOTE: M9 is a VERTICAL layer: lifting the cap from M7/M8 to M9 adds vertical capacity only (horizontal overflow needs wider channels /
    a different placement)."""
    lb, env = layer_budget or {}, env or {}
    off = str(env.get("OT_GEN_STACK13", "")).strip() == "0"
    mx = str(env.get("OT_GEN_STACK13_MAX") or "").strip() or DEFAULT_MAX
    n = _layer_n(mx)
    if not n:
        raise StackCeilingRefused(f"stack13: OT_GEN_STACK13_MAX {mx!r} is not a layer name M<n>")
    sl = lb.get("stack_layers")
    plan_low = False
    if sl not in (None, "", 0, "0"):
        try:
            plan_low = int(sl) != 13
        except (TypeError, ValueError):
            raise StackCeilingRefused(f"stack13: plan layer_budget.stack_layers {sl!r} is neither 13 nor unset: refused (the default stack is M1-M9)")
    exc = lb.get("stack_exception")
    if exc is not None and not (isinstance(exc, dict) and exc.get("max") in ("M10", "M11") and str(exc.get("reason") or "").strip()):
        raise StackCeilingRefused(f"stack13: layer_budget.stack_exception must be {{\"max\": \"M10\"|\"M11\", \"reason\": <text>}}, got {exc!r}")
    cons_cap = cons_req = None                           # OT_CONS_KIT=1 caps the SIGNALS at OT_CONS_MAX_LAYER (default M6): cons_grt_pre.tcl, OT_CONS_SIGNAL_MAX
    if str(env.get("OT_CONS_KIT", "")).strip() == "1":
        cons_cap = str(env.get("OT_CONS_MAX_LAYER") or "").strip() or CONS_DEFAULT_CAP
        if not _layer_n(cons_cap):
            raise StackCeilingRefused(f"stack13: OT_CONS_MAX_LAYER {cons_cap!r} is not a layer name M<n>")
        cons_req = cons_cap
    asked = [w for w, hit in (("OT_GEN_STACK13=0", off), (f"OT_GEN_STACK13_MAX={mx}", n < 9), (f"plan layer_budget.stack_layers={sl}", plan_low),
                              (f"OT_CONS_KIT=1 caps signals at {cons_cap}", bool(cons_cap) and _layer_n(cons_cap) < 9)) if hit]
    low_reason = None
    if asked:
        reason = str(env.get(LOW_STACK_REASON_ENV, "")).strip()
        if str(env.get(LOW_STACK_ENV, "")).strip() != "1" or not reason:
            raise StackCeilingRefused(
                f"stack13: {', '.join(asked)} asks for a routing ceiling below M9; the default routing stack is M1-M9 and M1-M8 is never attempted. "
                f"Documented override only: {LOW_STACK_ENV}=1 with {LOW_STACK_REASON_ENV}=<reason> (logged into {CEILING_RECEIPT})")
        low_reason = reason
    if n > 11:
        raise StackCeilingRefused(f"stack13: max layer {mx}: no block signal on M12 or above")
    if n >= 10 and not (off or plan_low):
        pass          # OWNER 12-23 "up to M11 is no longer an exception": the stack13 patch (keepout_tcl windows up to this layer) is what admits M10 / M11; no unit row needed
    elif n >= 10 and plan_known and not (isinstance(exc, dict) and exc.get("max") == mx):
        raise StackCeilingRefused(f"stack13: OT_GEN_STACK13_MAX={mx} asks M10 / M11 without the stack13 patch (OT_GEN_STACK13=0 / stack_layers != 13): refused")
    return dict(wanted=not (off or plan_low), max_layer=mx, low_stack_reason=low_reason, exception=exc if n >= 10 else None, asked=asked,
                cons_cap=cons_cap, cons_req=cons_req)


def wanted(layer_budget, env):
    """does this kit get the stack13 patch (signals M2-M9)?  Yes by default (OWNER 12-17); resolve holds the refusals and the override"""
    return resolve(layer_budget, env)["wanted"]


def config_ceiling(cfg_text):
    """-> dict(max_layer, cons_signal_max, effective) of a config.mk text: the LAST MAX_ROUTING_LAYER / OT_CONS_SIGNAL_MAX assignments (override
    included); effective = the lower of the two (cons_grt_pre.tcl keeps signals at or below OT_CONS_SIGNAL_MAX), None when MAX_ROUTING_LAYER is unset"""
    def last(key):
        hit = re.findall(r"(?m)^(?:override\s+)?export\s+%s\s*[:?]?=\s*(M\d+)\s*$" % key, cfg_text)
        return hit[-1] if hit else None
    mx, cs = last("MAX_ROUTING_LAYER"), last("OT_CONS_SIGNAL_MAX")
    eff = min((x for x in (mx, cs) if x), key=_layer_n, default=None)
    return dict(max_layer=mx, cons_signal_max=cs, effective=eff)


def lift_cons_signal_max(kit, to="M9"):
    """raise a cons kit's signal cap OT_CONS_SIGNAL_MAX (config.mk, and cons_kit.json when present) to `to` when it is lower: the cap a cons row that asked M9
    was clamped to on a kit top below M9 (what m9apply.py did after gen).  -> True when something changed."""
    kit = Path(kit)
    cfg = (kit / "config.mk").read_text()
    cur = config_ceiling(cfg)["cons_signal_max"]
    if cur is None or _layer_n(cur) >= _layer_n(to):
        return False
    st = os.stat(kit / "config.mk")
    new = re.sub(r"(?m)^((?:override\s+)?export\s+OT_CONS_SIGNAL_MAX\s*[:?]?=\s*)M\d+[ \t]*$", lambda m: m.group(1) + to, cfg)
    _rewrite(kit / "config.mk", new, st)
    cj = kit / "cons_kit.json"
    if cj.is_file():
        rec = json.loads(cj.read_text())
        rec.setdefault("signal_max_layer", {})["signal_max"] = to
        rec["signal_max_layer"]["lifted_from"] = cur
        _rewrite(cj, json.dumps(rec, indent=1) + "\n", st)
    return True


def write_ceiling_receipt(kit, res, via):
    """KIT/stack_ceiling.json: the routing ceiling this kit was generated with and, for a low stack, the override reason.  max_layer = what the stack13
    patch sets; effective_signal_max = what the kit's own config.mk lets a SIGNAL use (the lower of MAX_ROUTING_LAYER and OT_CONS_SIGNAL_MAX, read AFTER the
    patch): below M9 for a cons kit that stays capped.  pending_m9apply = the cons row asked M9 (OT_CONS_MAX_LAYER) and the kit's effective ceiling is still
    below it: the conversion is owed (m9apply.py / stack13_postgen --cons-request) and kit_wave refuses to route the kit until it is done or overridden."""
    kit = Path(kit)
    cfgp = kit / "config.mk"
    got = config_ceiling(cfgp.read_text()) if cfgp.is_file() else dict(max_layer=None, cons_signal_max=None, effective=None)
    eff = got["effective"]
    if res.get("cons_cap") and eff is None:
        eff = res["cons_cap"]
    req = res.get("cons_req")
    pending = bool(req) and _layer_n(req) >= 9 and (eff is None or _layer_n(eff) < 9)
    rec = dict(max_layer=res["max_layer"] if res["wanted"] else None, effective_signal_max=eff, cons_kit=bool(res.get("cons_cap")),
               pending_m9apply=pending, stack13=bool(res["wanted"]), low_stack_reason=res["low_stack_reason"], exception=res["exception"],
               asked_low=res["asked"], via=via, rule="default routing stack M1-M9; M1-M11 only as a listed exception")
    (kit / CEILING_RECEIPT).write_text(json.dumps(rec, indent=1) + "\n")
    return rec


HEAD_START_FLAG = "override export OT_HEAD_START_PADS = 1"
START_PORT = re.compile(r"start_(?:i|o_[0-9]+)")


def head_start_boxes_nm(pins):
    """C147 START pins mirror the reset fanout. Pin metal is 32 nm by 768 nm."""
    names = {p["name"] for p in pins}
    expected = {"start_i"} | {"start_" + n[4:] for n in names if re.fullmatch(r"rst_o_[0-9]+", n)}
    boxes = {}
    for p in pins:
        n = p["name"]
        if not START_PORT.fullmatch(n):
            continue
        if n in boxes or p.get("layer") != "M7":
            raise ValueError("duplicate or non-M7 START pad " + n)
        x, y = [float(p[k]) * 1000 for k in ("x", "y")]
        if any(abs(v - round(v)) > 1e-6 for v in (x, y)):
            raise ValueError("non-integral START coordinate in nm")
        x, y = round(x), round(y)
        boxes[n] = [x - 16, y - 384, x + 16, y + 384]
    if "arst_n" not in names or set(boxes) != expected:
        raise ValueError("incomplete or unexpected START ports")
    return boxes


def head_start_sites(boxes):
    """Two overlapping standard tap windows cover the full height of each pin."""
    return [((x + 16) / 1000, (y + d) / 1000) for x, y, _, _ in boxes.values() for d in (200, 568)]


def patch(kit, taps, max_layer=DEFAULT_MAX, files=FILES, pins=None, head_start=False):
    """pins: the die-plan pin records, for a generator that has not written plan_pins.json yet"""
    kit, files = Path(kit), Path(files)
    if pins is None and not (kit / "plan_pins.json").is_file():
        # PADSET 12-08: without the pins only plan clock.taps are padded (gen_phys patched before it wrote plan_pins.json)
        raise ValueError("stack13: no plan_pins.json and no pin records: the die clock / reset tap pads cannot be listed")
    if max_layer not in ("M7", "M8", "M9", "M10", "M11"):
        raise ValueError(f"stack13: max layer {max_layer}: no block signal on M12 or above")
    cfg = (kit / "config.mk").read_text()
    starts = None
    if head_start or HEAD_START_FLAG in cfg.splitlines():
        if max_layer not in ("M9", "M10", "M11"):
            raise ValueError("HEAD START pads require M9 or above")
        starts = head_start_boxes_nm(_pins(kit, pins))
    man = json.loads((files / "stack13.json").read_text())
    ref = os.stat(kit / "config.mk")
    for n, sha in man["sha256"].items():
        text = (files / n).read_text()
        if hashlib.sha256(text.encode()).hexdigest() != sha:
            raise ValueError(f"stack13: {n} does not match stack13.json")
        _rewrite(kit / n, text, ref)
    cfg = (kit / "config.mk").read_text()
    cfg = re.sub(r"(?s)\n+# STACK1[34] BEGIN.*?# STACK1[34] END\n", "\n", cfg)
    cfg = re.sub(r"(?m)^# LAYERS-M10M11[^\n]*\n|^override export TECH_LEF = /work/asap7_PLUS_ADDED_LAYERS[^\n]*\n", "", cfg)
    cfg = re.sub(r"(?m)^override export (TECH_LEF|KLAYOUT_TECH_FILE|KLAYOUT_DRC_FILE|RCX_RULES) = /work/stack14[^\n]*\n", "", cfg)
    cfg, k = re.subn(r"(?m)^export MAX_ROUTING_LAYER\s*=.*$", "export MAX_ROUTING_LAYER = %s" % max_layer, cfg)
    if not k:
        raise ValueError("stack13: config.mk has no export MAX_ROUTING_LAYER")
    cfg += ("\n# STACK13 BEGIN %s: ASAP7 + 4 added layers (opt-in)\noverride export TECH_LEF = /work/stack13.lef\n"
            "override export KLAYOUT_TECH_FILE = /work/stack13.lyt\noverride export KLAYOUT_DRC_FILE = /work/stack13.lydrc\n"
            "override export RCX_RULES = /work/stack13.rcx.rules\n# STACK13 END\n" % VERSION)
    if starts and HEAD_START_FLAG not in cfg.splitlines():
        cfg += HEAD_START_FLAG + "\n"
    _rewrite(kit / "config.mk", cfg, ref)
    tr = (kit / "make_tracks.tcl").read_text()
    tr = re.sub(r"(?m)^make_tracks M1[0-4] [^\n]*\n", "", tr)
    stale = [kit / "stack14_kit.json", kit / "stack14.py", kit / "stack14.lef", kit / "stack14.rcx.rules"]
    _rewrite(kit / "make_tracks.tcl", tracks_lines(tr) + tr, ref)
    rcf = kit / "setRC_rcx.tcl"
    rc = rcf.read_text()
    rc = re.sub(r"(?s)\n+# STACK1[34] BEGIN.*?# STACK1[34] END\n", "\n", rc)
    rc = re.sub(r"(?m)^# LAYERS-M10M11[^\n]*\n|^set_layer_rc -layer M1[0-3] [^\n]*\n|^set_layer_rc -via V1[0-2] [^\n]*\n", "", rc)
    _rewrite(rcf, rc + rc_lines(), ref)
    pdn, removed = strip_die_reservation((kit / "pdn.tcl").read_text())
    pdn = pg_v4_bar(pdn)
    taps = list(taps)
    taps = snap_to_pins(taps, clock_pin_points(kit, pins))
    resets = [p for p in reset_pin_points(kit, pins) if p not in taps]
    taps = list(taps) + resets
    non_start_count = len(taps)
    if starts:
        for site in head_start_sites(starts):
            if site not in taps:
                taps.append(site)
    pdn += keepout_tcl(m7_straps(pdn), taps, max_layer)
    _rewrite(kit / "pdn.tcl", pdn, ref)
    # the run script rewrites the abstract's M8 / M9 OBS to the die grant when m8_grant.json exists: there is no grant any more
    if (kit / "m8_grant.json").exists():
        os.replace(kit / "m8_grant.json", kit / "m8_grant.json.pre_stack14")
    if Path(__file__).resolve() != (kit / "stack13.py").resolve():
        _rewrite(kit / "stack13.py", Path(__file__).read_text(), ref)      # the run script calls it for the abstract
    for f in stale:                              # a superseded 14-layer kit: nothing may pick up the 80 nm files again
        if f.exists():
            os.replace(f, f.with_name(f.name + ".superseded"))
    check_no_fine_80nm(kit)
    rec = dict(version=VERSION, max_routing_layer=max_layer, die_reservation_removed=removed, clock_taps=non_start_count - len(resets),
               reset_pin_pads=len(resets), taps=taps, pg_v4_bar=PG_V4_BAR in pdn,
               files=man["sha256"], assumptions=ASSUMPTIONS)
    if starts:
        rec["head_start_pads_nm"] = starts
        rec["start_pad_sites"] = len(taps) - non_start_count
    (kit / "stack13_kit.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rec


RESET_PIN_RE = re.compile(r"(^|_)(a?rst|reset)(_?n)?(_|\[|$)|^rst_o", re.I)


def _pins(kit, pins):
    if pins is not None:
        return pins
    f = Path(kit) / "plan_pins.json"
    if not f.is_file():
        return []
    d = json.loads(f.read_text())
    return d.get("pins", []) if isinstance(d, dict) else d


def snap_to_pins(taps, pin_points):
    """the pad list with every clock pin at its OWN position.  DIE-PAD-SNAP 12-26: a plan tap within PAD_SAME_UM of a pin is the same
    pad, but the pad check takes the PIN (clk pins snap 2-5 nm off the plan tap), so the tap moves onto the pin.  Keeping the plan tap
    left that pad uncovered on M8..M11 (OT_DIE_PADS_HOLD at detailed route)."""
    def nm(p):
        return round(p[0] * 1000), round(p[1] * 1000)
    out = [tuple(t) for t in taps]
    pinned = {nm(p) for p in pin_points}          # a tap already on a pin is that pin's pad and never moves
    for p in pin_points:
        if any(nm(t) == nm(p) for t in out):
            continue
        near = [i for i, t in enumerate(out) if nm(t) not in pinned and abs(p[0] - t[0]) < PAD_SAME_UM and abs(p[1] - t[1]) < PAD_SAME_UM]
        if near:
            out[near[0]] = tuple(p)
        else:
            out.append(tuple(p))
    return out


def reset_pin_points(kit, pins=None):
    """(x, y) of the block's reset pins from the die plan pin records (or the kit's plan_pins.json)"""
    pins = _pins(kit, pins)
    return [(float(p["x"]), float(p["y"])) for p in pins if RESET_PIN_RE.search(str(p.get("name", "")))]


CLOCK_PIN_RE = re.compile(r"^(clk|ck)(_[tc]\d+)?(\[\d+\])?$")


def clock_pin_points(kit, pins=None):
    """(x, y) of the block's die clock-tap pins: INTERIOR M7 pins clk / clk_tN / clk_cN of plan_pins.json.  KEEPOUT-TAPS 12-08:
    the tap list given to the patch (plan clock.taps) missed up to 424 of 437 of them."""
    pins = _pins(kit, pins)
    if not pins:
        return []
    cfg = (Path(kit) / "config.mk").read_text()
    die = re.findall(r"(?m)^export DIE_AREA\s*=\s*(.*)$", cfg)
    x0, y0, x1, y1 = [float(v) for v in die[-1].split()] if die else (-1e18, -1e18, 1e18, 1e18)
    return [(float(p["x"]), float(p["y"])) for p in pins if CLOCK_PIN_RE.match(str(p.get("name", ""))) and p.get("layer") == "M7"
            and x0 + 1.0 < float(p["x"]) < x1 - 1.0 and y0 + 1.0 < float(p["y"]) < y1 - 1.0]


def check_no_fine_80nm(kit):
    """NEGATIVE CHECK (OWNER 12-08): no 80 nm M10 / M11 may reach a build.  Raises when the kit's tracks or the tech LEF it
    selects still give M10 / M11 any pitch but 124 nm, or when it selects any tech LEF other than stack13."""
    kit = Path(kit)
    bad = []
    for ln in (kit / "make_tracks.tcl").read_text().split("\n"):
        m = re.match(r"\s*make_tracks M1[01] .*-x_pitch (\S+) .*-y_pitch (\S+)", ln)
        if m and (float(m[1]) != FINE_PITCH or float(m[2]) != FINE_PITCH):
            bad.append("tracks: " + ln.strip())
    cfg = (kit / "config.mk").read_text()
    lefs = re.findall(r"(?m)^(?:override )?export TECH_LEF\s*=\s*(\S+)", cfg)
    if not lefs or lefs[-1] != "/work/stack13.lef":
        bad.append("TECH_LEF is %s, not /work/stack13.lef" % (lefs[-1] if lefs else "unset"))
    elif (kit / "stack13.lef").is_file():
        t = (kit / "stack13.lef").read_text()
        for n in ("M10", "M11"):
            if " PITCH 0.124 0.124 ;" not in _block(t, n):
                bad.append("%s in stack13.lef is not 124 nm" % n)
    if bad:
        raise ValueError("stack13: superseded M10 / M11 geometry in %s: %s" % (kit, "; ".join(bad)))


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
    p.add_argument("--max-layer", default=DEFAULT_MAX, choices=["M7", "M8", "M9", "M10", "M11"])
    p.add_argument("--files", default=str(FILES))
    f = sub.add_parser("fixlef")
    f.add_argument("--kit", required=True)
    f.add_argument("--taps")
    f.add_argument("lef", nargs="+")
    a = ap.parse_args(argv)
    if a.cmd == "fixlef":
        pads = kit_pads(a.kit, [tuple(map(float, x.split())) for x in Path(a.taps).read_text().split("\n") if x.strip()] if a.taps else None)
        lpads, llayers = landing_pads(a.kit)
        for lef in map(Path, a.lef):
            text, touched = fix_abstract_lef(lef.read_text(), pads)
            if lpads:
                text, t2 = fix_abstract_lef(text, lpads, llayers)
                print("STACK13 fixlef", lef, "landing pads", len(lpads), "OBS rects cut", json.dumps(t2))
            lef.write_text(text)
            print("STACK13 fixlef", lef, "pads", len(pads), "OBS rects cut", json.dumps(touched))
        return 0
    if a.cmd == "build":
        print("STACK13 built", json.dumps(build(a.platform, a.out)["sha256"]))
        return 0
    if a.taps:
        taps = [tuple(map(float, s.split())) for s in Path(a.taps).read_text().split("\n") if s.strip()]
    elif a.plan and a.type:
        taps = plan_taps(a.plan, a.type)
    else:
        ap.error("patch needs --taps FILE or --plan P --type T (the die clock pads sit over the block's tap pins)")
    r = patch(a.kit, taps, a.max_layer, a.files)
    print("STACK13 patched", a.kit, json.dumps({k: r[k] for k in ("max_routing_layer", "die_reservation_removed", "clock_taps", "reset_pin_pads")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
