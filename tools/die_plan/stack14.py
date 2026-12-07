#!/usr/bin/env python3
"""stack14: "ASAP7 + 5 added layers" metal stack, one versioned definition for all dies (OWNER 12-07 01:2x, verbatim: "yes, add one
more horizontal signal layer").  Opt-in per kit; never the platform default.  EVERY value above M9 is an ASSUMPTION (see ASSUMPTIONS).

  M1-M9  unchanged ASAP7        M10 H, M11 V, M12 H  fine 80 nm signal (M8 / M9 rules)        M13 V, M14 H  thick: die PG, die clock,
  very long die wires only      M8-M9 are free for block signals (no die PG / clock / reset straps there any more)

  stack14.py build PLATFORM_DIR OUT      write the stack files from the platform copies (asap7_tech_1x_201209.lef, asap7.lyt, asap7.lydrc)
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
    "cut 360 nm / spacing 340; V12 about 1 ohm, V13 0.5 ohm.",
    "ASAP7 Pad stays above M14 and is not routed; V9 now joins M9-M10, V14 joins M14-Pad.",
    "GDS numbers M10..M14 = 110,120,130,140,150 /0 (pin /251, label /2); cuts V10..V14 = 115..155 /0.",
    "KLayout DRC: added width / spacing rules only for M10-M14 (no end-of-line, area or enclosure deck above M9).",
    "OpenRCX has NO rules above M9: a stack14 kit sets RCX_RULES empty (final report uses estimates). Stage 2 extraction is NOT built.",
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
            add += cut % (c, "0.34" if thk else "0.057", "0.36" if thk else "0.04", c)
        add += thick(n, d) if thk else fine(n, d)
        h, sp = (0.18, 0.70) if thk else (0.02, 0.097)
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
    s, k = re.subn(r"(<layer-map>layer_map\(.*?)(\)</layer-map>)", lambda m: m[1] + ent + m[2], base, count=1, flags=re.S)
    assert k == 1, "lyt: no layer-map"
    chain = ["M9", "V9", "M10", "V10", "M11", "V11", "M12", "V12", "M13", "V13", "M14", "V14", "Pad"]
    conn = "\n  ".join("<connection>%s,%s,%s</connection>" % tuple(chain[i:i + 3]) for i in range(0, len(chain) - 2, 2))
    old = "<connection>M9,V9,Pad</connection>"
    assert old in s, "lyt: no M9,V9,Pad connection"
    s = s.replace(old, conn)
    sym = "".join("\n  <symbols>%s='%d/0'</symbols>" % (n, g) for n, g in GDS.items())
    return re.sub(r"(<symbols>V9='95/0'</symbols>)", lambda m: m[1] + sym, s, count=1)


def build_lydrc(base):
    low = {n: n.lower() for n in GDS}
    defs = "".join("\n%s = input(%d, 0)" % (low[n], g) for n, g in GDS.items())
    s, k = re.subn(r"(?m)^(m9 = input\(90, 0\))$", lambda m: m[1] + defs, base, count=1)
    assert k == 1, "lydrc: no m9 input"
    old = "((v9 - m9) + (v9 - pad))"
    if old in s:
        s = s.replace(old, "((v9 - m9) + (v9 - m10))")
    rules = "\n###   %s added layers (assumed rules)\n" % VERSION
    for n, _ in FINE:
        rules += ('%s.width(40.nm).output("%s.W.1", "%s min width 40nm")\n%s.space(40.nm, projection).output("%s.S.1", "%s min space 40nm")\n'
                  % (low[n], n, n, low[n], n, n))
    for n, _ in THICK:
        rules += ('%s.width(360.nm).output("%s.W.1", "%s min width 360nm")\n%s.space(360.nm, projection).output("%s.S.1", "%s min space 360nm")\n'
                  % (low[n], n, n, low[n], n, n))
    i = s.rindex("</text>")
    return s[:i] + rules + s[i:]


def build(platform, out):
    platform, out = Path(platform), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    res = {"stack14.lef": build_lef((platform / "asap7_tech_1x_201209.lef").read_text()),
           "stack14.lyt": build_lyt((platform / "asap7.lyt").read_text()),
           "stack14.lydrc": build_lydrc((platform / "asap7.lydrc").read_text())}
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
            "override export RCX_RULES =\n# STACK14 END\n" % VERSION)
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
    pdn += keepout_tcl(m7_straps(pdn), taps, max_layer)
    _rewrite(kit / "pdn.tcl", pdn, ref)
    # the run script rewrites the abstract's M8 / M9 OBS to the die grant when m8_grant.json exists: there is no grant any more
    if (kit / "m8_grant.json").exists():
        os.replace(kit / "m8_grant.json", kit / "m8_grant.json.pre_stack14")
    rec = dict(version=VERSION, max_routing_layer=max_layer, die_reservation_removed=removed, clock_taps=len(taps),
               files=man["sha256"], assumptions=ASSUMPTIONS)
    (kit / "stack14_kit.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def plan_taps(plan, tn):
    sys.path.insert(0, str(HERE))
    import schema as S
    P = S.Plan(S.load(plan), Path(plan))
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
    a = ap.parse_args(argv)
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
    print("STACK14 patched", a.kit, json.dumps({k: r[k] for k in ("max_routing_layer", "die_reservation_removed", "clock_taps")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
