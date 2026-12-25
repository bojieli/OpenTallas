#!/usr/bin/env python3
"""MDRC-ABSTRACT: opt-in router tech setting that carries the signoff-deck rules the stock tech LEF cannot express to DRT.

Default OFF except the S81 column wing kit (WING-NM 12-05: ot_s81_bfwing* gets 'prl' from gen_phys; gen env OT_ROUTER_TECH_RULES=off
disables, =prl enables any kit, e.g. col_* / ot_s81_bftile*; see KIT DEFAULT below).  The patched tech LEF is a COPY, the platform file is never edited.

DECK vs ROUTER TECH (asap7 deck beol.lydrc vs asap7_tech_1x_201209.lef + LEF58 constructs, measured 12-05):
  modelled by the stock tech LEF (DRT sees it): M4/M5 W.1 (WIDTH), S.1 (SPACING), S.2/S.3/S.4 (LEF58_SPACING ENDOFLINE .025 WITHIN .04
  ENDTOEND .04), AREA, RIGHTWAYONGRIDONLY / RECTONLY (AUX.3 no bends), EOL keep-out, CONVEXCORNER CORNERSPACING 0.04 (the 191
  'Corner Spacing' a flush macro-edge clip adds are this rule firing), cut spacing V3/V4/V5 (SPACINGTABLE DEFAULT .034), V*.M*.EN
  (LEF58_ENCLOSURE).
  NOT modelled -> router-blind deck rules (a DRT-clean route can still be a deck marker):
    M4.S.5 / M5.S.5  min parallel run 44 nm between wires on adjacent tracks.  ASAP7 tracks are 48 nm pitch with 24 nm wires, so two
        adjacent-track wires sit exactly at the 24 nm minimum spacing, and the deck wants 25 nm unless they run parallel >= 44 nm: the
        tech LEF's SPACINGTABLE has one PRL column (0.0) so DRT never sees it.  FIXED HERE by the 'prl' setting (a second PRL column).
        (M6.S.5/M7.S.5 cannot fire: M6/M7 min spacing is 32 nm > 25 nm.)
    V4.M5.AUX.2 / V3.M4.AUX.2 / V5.M6.AUX.2  via width must equal the metal width perpendicular to the wire: DRT via generation is
        on-grid and only fails with foreign hidden metal; NOT modelled.
    M4.W.2/M4.W.3/M5.W.2/M5.W.3  max width 480 nm / no even-multiple widths: LEF58_WIDTHTABLE exists, the router makes only 24 nm wires.
    M4.W.5/M5.W.5 min wire length 44 nm: covered only through AREA 0.002 (a 24 nm x 84 nm patch), not as a length rule.
    everything inside a hard core (core-internal markers, e.g. M4.W.3 of dsfd_node_LLd): not reachable by the router.
  The limitation record (limitation_record()) is written next to the patched LEF so a result produced with the setting off says so.

  python3 -I router_tech_rules.py patch --tech asap7_tech_1x_201209.lef --out tech_prl.lef [--layers M4,M5] [--receipt r.json]
  python3 -I router_tech_rules.py limitations            -> JSON record of the router-blind deck rules
  python3 -I router_tech_rules.py kit-tech --kit /work   -> path of the kit's patched tech LEF (config.mk TECH_LEF; see KIT DEFAULT)
"""
import argparse
import json
import re
import sys
from pathlib import Path

PRL_LAYERS = ("M4", "M5")          # the only layers whose min spacing (24 nm) is below the deck's 25 nm S.5 spacing
PRL_NM = 43                        # deck: PRL must be >= 44 nm; DRT picks a PRL column when the run is strictly greater, so 43 flags 0 < PRL <= 43 nm
                                   # exactly like the deck (measured on micro DEFs: PRL 24/40/44 nm with 44 -> 24/40/44 all flagged; 44 is legal in the deck)
DECK_SPACING_NM = 25
ENV = "OT_ROUTER_TECH_RULES"       # kit setting: unset/'' = off, 'prl' = patched tech LEF

_TABLE = re.compile(r"(SPACINGTABLE\s*\n\s*PARALLELRUNLENGTH\s+)([\d.]+)(\s*\n\s*WIDTH\s+)([\d.]+)\s+([\d.]+)(\s*\n\s*WIDTH\s+)([\d.]+)\s+([\d.]+)(\s*;)")


def _layer_span(text, layer):
    m = re.search(r"^LAYER %s\s*$" % layer, text, re.M)
    if not m:
        return None
    e = re.search(r"^END %s\s*$" % layer, text[m.end():], re.M)
    return (m.start(), m.end() + e.end()) if e else None


def patch(text, layers=PRL_LAYERS):
    """-> (new text, {layer: 'patched'|reason}).  Table  PRL 0 / WIDTH 0 s0 / WIDTH w1 s1   becomes  PRL 0 0.044 with the
    width-0 row (s0 -> 0.025 at PRL<44 nm, s0 at PRL>=44 nm) and the wide row unchanged in both columns."""
    out, st = text, {}
    for L in layers:
        sp = _layer_span(out, L)
        if not sp:
            st[L] = "layer not found"
            continue
        seg = out[sp[0]:sp[1]]
        m = _TABLE.search(seg)
        if not m:
            st[L] = "no single-column SPACINGTABLE (already patched or other form)"
            continue
        prl0, w0, s0, w1, s1 = m.group(2), m.group(4), float(m.group(5)), m.group(7), m.group(8)
        if prl0 != "0.0" and float(prl0) != 0.0:
            st[L] = "unexpected PRL origin %s" % prl0
            continue
        if s0 * 1000 >= DECK_SPACING_NM:
            st[L] = "min spacing %.0f nm already >= deck %d nm: rule cannot fire" % (s0 * 1000, DECK_SPACING_NM)
            continue
        new = ("SPACINGTABLE\n PARALLELRUNLENGTH %s %.3f\n WIDTH %s %.3f %.3f\n WIDTH %s %s %s ;" % (
            prl0, PRL_NM / 1000.0, w0, DECK_SPACING_NM / 1000.0, s0, w1, s1, s1))
        out = out[:sp[0]] + seg[:m.start()] + new + seg[m.end():] + out[sp[1]:]
        st[L] = "patched"
    return out, st


def limitations():
    return dict(schema="opentallas.router_blind_deck_rules.v1", setting=ENV, default="off",
                modelled_by="prl: M4.S.5, M5.S.5 (second PRL column 43 nm / 25 nm spacing)",
                not_modelled=[
                    dict(rule="V3.M4.AUX.2/V4.M5.AUX.2/V5.M6.AUX.2", why="via width = metal width perpendicular to the wire; no LEF construct"),
                    dict(rule="M4/M5.W.2,W.3", why="max width / even-multiple width; router only draws 24 nm wires"),
                    dict(rule="M4/M5.W.5", why="min length 44 nm only through AREA"),
                    dict(rule="core-internal markers", why="inside a hard core (not routable)")],
                note="a route that is DRT-clean with this setting off can still carry M4.S.5/M5.S.5 deck markers")


def kit_hook(env, tech_in, workdir):
    """kit helper: returns the tech LEF path the route stage must read (the platform one when the setting is off)"""
    if (env.get(ENV) or "").strip().lower() not in ("prl",):
        return str(tech_in)
    out = Path(workdir) / "asap7_tech_prl.lef"
    txt, st = patch(Path(tech_in).read_text())
    out.write_text(txt)
    Path(workdir, "router_tech_rules.json").write_text(json.dumps(dict(setting="prl", layers=st, limitations=limitations()), indent=1))
    return str(out)


# KIT DEFAULT (WING-NM 12-05, COORD): gen_phys stages this file into the kit and config.mk takes TECH_LEF from `kit-tech`, evaluated by
# make inside the flow container (the platform tech LEF only exists there).  Measured on the S81 column wing (S81-COL-REP armP / armWP,
# OT_PINREG_PAD=0): merged DRC 122 -> 2 / 0 hard-core markers, the M4.S.5 / M5.S.5 class (a DRT patch 1 nm inside the macro edge on the
# track next to a flush abstract pin; 36 of 40 markers of BFWING-ROUTE a7) gone, TT setup +44.55 / +49.01.
KIT_PLATFORM_TECH = "/OpenROAD-flow-scripts/flow/platforms/asap7/lef/asap7_tech_1x_201209.lef"
KIT_LEF = "asap7_tech_prl.lef"
KIT_FAIL = "ROUTER_TECH_RULES_PATCH_FAILED.lef"      # never written: a failed patch makes the first read_lef of the flow fail, by name
KIT_RECEIPT = "router_tech_rules.json"
OFF = ("", "0", "off", "none")
DEFAULT_PRL_PREFIXES = ("ot_s81_bfwing",)      # the only kit where the rule is proven in a route.  NOT col_* / ot_s81_bftile*: on the flat column
# col_h9_r2 pv858fb2ba (MDRC-PROOF 12-05, router counts, unconverged) the PRL arm stood at 98..122 markers against about 90 without it, so
# those kits stay opt-in (gen env OT_ROUTER_TECH_RULES=prl) until one of them routes clean with it.


def setting(tn=None, env=None):
    """effective kit setting: gen env OT_ROUTER_TECH_RULES (prl | off/0/none) wins; unset -> 'prl' for the S81 column wing kit
    (DEFAULT_PRL_PREFIXES on the type name), '' for every other kit (their config.mk stays byte-identical)."""
    import os
    v = (os.environ if env is None else env).get(ENV)
    if v is not None and v.strip() != "":
        v = v.strip().lower()
        if v in OFF:
            return ""
        if v != "prl":
            raise SystemExit("%s=%s: unknown setting (prl | off)" % (ENV, v))
        return v
    return "prl" if tn and tn.split("__")[0].startswith(DEFAULT_PRL_PREFIXES) else ""


def config_mk_lines():
    return ["# ROUTER-TECH (router_tech_rules.py, %s=off at generation disables): tech LEF with the deck's M4.S.5/M5.S.5 parallel-run rule" % ENV,
            "export %s = prl" % ENV,
            "override export TECH_LEF := $(shell python3 -I /work/router_tech_rules.py kit-tech --kit /work)"]


def stage(kd, mode):
    """gen_phys: copy this file into the kit and return the config.mk lines; mode '' -> [] and no writes."""
    if mode != "prl":
        return []
    import shutil
    dst = Path(kd) / Path(__file__).name
    if Path(__file__).resolve() != dst.resolve():
        shutil.copyfile(__file__, dst)
    return config_mk_lines()


def kit_tech(kit, tech=KIT_PLATFORM_TECH):
    """-> path of the patched tech LEF in the kit.  Written only when missing or different (make evaluates this on every
    invocation; an unchanged file keeps its mtime).  Any failure -> the KIT_FAIL path, which does not exist."""
    kit = Path(kit)
    out = kit / KIT_LEF
    try:
        txt, st = patch(Path(tech).read_text())
        if not all(st.get(L) == "patched" for L in PRL_LAYERS):
            raise ValueError("layers not patched: %s" % st)
        if not out.is_file() or out.read_text() != txt:
            out.write_text(txt)
            (kit / KIT_RECEIPT).write_text(json.dumps(dict(setting="prl", tech=str(tech), layers=st, limitations=limitations()), indent=1))
        return str(out)
    except Exception as e:      # noqa: BLE001  (fail closed by name; the reason goes to stderr of the make $(shell))
        print("router_tech_rules kit-tech: %r" % (e,), file=sys.stderr)
        return str(kit / KIT_FAIL)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("patch")
    p.add_argument("--tech", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--layers", default=",".join(PRL_LAYERS))
    p.add_argument("--receipt")
    sub.add_parser("limitations")
    kt = sub.add_parser("kit-tech", help="print the kit's patched tech LEF path (written when missing or different)")
    kt.add_argument("--kit", required=True)
    kt.add_argument("--tech", default=KIT_PLATFORM_TECH)
    a = ap.parse_args(argv)
    if a.cmd == "kit-tech":
        print(kit_tech(a.kit, a.tech))
        return 0
    if a.cmd == "limitations":
        print(json.dumps(limitations(), indent=1))
        return 0
    txt, st = patch(Path(a.tech).read_text(), tuple(x for x in a.layers.split(",") if x))
    Path(a.out).write_text(txt)
    rec = dict(layers=st, limitations=limitations())
    if a.receipt:
        Path(a.receipt).write_text(json.dumps(rec, indent=1))
    print(json.dumps(rec, indent=1))
    return 0 if all(v == "patched" for v in st.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
