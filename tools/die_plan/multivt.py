#!/usr/bin/env python3
"""multivt.py (TOOL-MULTIVT 11-29): opt-in ASAP7 LVT / SLVT cells for kits of types that have not closed.

OWNER ruling (given directly to COORD 11-29 ~01:20): use the ASAP7 LVT and SLVT libraries for types that have not closed;
leakage is accepted; signed RVT types are not re-signed for this.

One switch, read when the kit is generated: OT_MULTIVT = lvt | lvt+slvt (gen env / kit-wave item_env).  Unset, "", 0, off or
rvt -> nothing changes (config.mk, run_kit.sh hooks and the kit's nomcap/ are byte-identical to an RVT kit).

What a multi-VT kit gets (config.mk lines written last, after the generator's own lines):
  * TC/BC/WC_NLDM_LIB_FILES += the LVT (and SLVT) AO / INVBUF / OA / SIMPLE / SEQ libraries of the corner.  INVBUF and SEQ are
    the r708 nominal clock-pin-cap copies (nomcap.py, staged into KIT/nomcap) unless OT_NOMCAP=0.  Every consumer that resolves
    the kit's make lists sees them: ORFS floorplan..route, tt_setup_repair.tcl, the hold / post-CTS gates, timing_libs.tcl
    (ot_lib_validate already accepts RVT|LVT|SLVT), signoff.py and lec.py (functional models of all three VTs).
  * The additions are wrapped in $(if $(filter 1,$(OT_MULTIVT_SYNTH)),,...): run_kit.sh runs `make synth OT_MULTIVT_SYNTH=1`
    for such a kit, so yosys / abc map to RVT only (RVT stays the default cell choice) and the kit RTL / LEC inputs are the
    same as for an RVT kit; run_kit.sh then FAILs the kit (FAIL_PREFLOOR multivt_synth) if the synthesis netlist still holds
    an _L / _SL cell.
  * ADDITIONAL_LEFS += asap7sc7p5t_28_{L,SL}_1x_220121a.lef (unconditional: 1_synth.odb then carries the masters, so the
    resizer can swap to them in later stages) and ADDITIONAL_GDS += asap7sc7p5t_28_{L,SL}_220121a.gds (GDS merge / KLayout DRC
    see the cells; the KLayout tech LEF list already takes ADDITIONAL_LEFS).
  * override PLATFORM_TCL = /work/multivt_platform.tcl: sources the platform liberty_suppressions.tcl, then
    set_opt_config -sizing_leakage_limit OT_MULTIVT_LEAKAGE_LIMIT (default 1000).  Measured 11-29 (t12 4_cts.odb): this
    OpenROAD (26Q3-1510) leaves every _L / _SL equivalent out of sizing by default (leakage ratio limit; report_equiv_cells
    marks them), so loading the libraries alone changed nothing (0 VT moves, bit-identical WNS).  ORFS load_design sources
    PLATFORM_TCL in every stage; tt_setup_repair.tcl reads OT_MULTIVT_LEAKAGE_LIMIT from config.mk itself.
  * Hold: hold repair still runs after setup repair at FF on the BC lists (which include the fast-VT FF views), and the hold
    gates measure the final DB; HOLD_BUF_CELL stays the platform RVT BUFx2.  Fill and tap cells stay RVT.
  * Power stays advisory (no gate reads leakage); `multivt.py census` reports the cell mix per VT.

Commands:
  multivt.py census FILE...     VT mix (R / L / SL instance counts) of Verilog netlists or DEF files
  multivt.py check-synth FILE   exit 1 when a synthesis netlist holds an _L / _SL cell
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

ENV = "OT_MULTIVT"
CHOICES = {"lvt": ("LVT",), "lvt+slvt": ("LVT", "SLVT"), "slvt+lvt": ("LVT", "SLVT")}
OFF = ("", "0", "off", "no", "false", "rvt", "none")
TAG = {"RVT": "R", "LVT": "L", "SLVT": "SL"}
DEFAULT_LEAKAGE_LIMIT = 1000
CORNER_KEY = (("TT", "TC"), ("FF", "BC"), ("SS", "WC"))
PLATFORM = "$(PLATFORM_DIR)"
LIB_GROUPS = (("AO", "211120", False), ("INVBUF", "220122", True), ("OA", "211120", False),
              ("SIMPLE", "211120", False), ("SEQ", "220123", True))   # (group, date, has an r708 nomcap copy)
SYNTH_FLAG = "OT_MULTIVT_SYNTH"
PLATFORM_TCL = "multivt_platform.tcl"
CELL_RE = re.compile(r"\b([A-Za-z][A-Za-z0-9]*)_ASAP7_75t_(R|L|SL)\b")


def parse(value):
    """OT_MULTIVT value -> tuple of the extra VTs (() = off).  Unknown values are an error, never a silent RVT kit."""
    v = (value or "").strip().lower().replace(" ", "")
    if v in OFF:
        return ()
    if v not in CHOICES:
        raise SystemExit(f"{ENV} must be one of lvt | lvt+slvt (or unset), got {value!r}")
    return CHOICES[v]


def vts_from_env(env=None):
    env = os.environ if env is None else env
    return parse(env.get(ENV, ""))


def label(vts):
    return "+".join(v.lower() for v in vts)


def leakage_limit(env=None):
    env = os.environ if env is None else env
    raw = (env.get("OT_MULTIVT_LEAKAGE_LIMIT", "") or str(DEFAULT_LEAKAGE_LIMIT)).strip()
    try:
        x = float(raw)
    except ValueError:
        raise SystemExit(f"OT_MULTIVT_LEAKAGE_LIMIT must be a number, got {raw!r}")
    if x <= 0:
        raise SystemExit(f"OT_MULTIVT_LEAKAGE_LIMIT must be > 0, got {raw!r}")
    return x


def lib_files(vt, corner, nomcap_dir="/work/nomcap"):
    """the five standard-cell libraries of VT at CORNER (INVBUF/SEQ from the r708 copies when nomcap_dir is set)."""
    out = []
    for g, date, nc in LIB_GROUPS:
        name = f"asap7sc7p5t_{g}_{vt}_{corner}_nldm_{date}.lib" + ("" if g == "SEQ" else ".gz")
        if nc and nomcap_dir:
            out.append(f"{nomcap_dir}/{name if name.endswith('.gz') else name + '.gz'}")
        else:
            out.append(f"{PLATFORM}/lib/NLDM/{name}")
    return out


def config_mk_lines(vts, nomcap_dir="/work/nomcap", limit=DEFAULT_LEAKAGE_LIMIT):
    """config.mk lines of a multi-VT kit ([] when vts is empty)."""
    if not vts:
        return []
    L = [f"# TOOL-MULTIVT 11-29 (gen env {ENV}={label(vts)}; OWNER ruling 11-29: LVT/SLVT for unclosed types, leakage accepted):",
         f"# extra VT libraries for STA + the resizer (not for synthesis: run_kit.sh passes {SYNTH_FLAG}=1 to make synth)",
         f"export {ENV} = {label(vts)}",
         f"export OT_MULTIVT_LEAKAGE_LIMIT = {limit:g}"]
    for corner, key in CORNER_KEY:
        files = [f for vt in vts for f in lib_files(vt, corner, nomcap_dir)]
        L.append(f"export {key}_NLDM_LIB_FILES += $(if $(filter 1,$({SYNTH_FLAG})),,{' '.join(files)})")
    for vt in vts:
        L.append(f"export ADDITIONAL_LEFS += {PLATFORM}/lef/asap7sc7p5t_28_{TAG[vt]}_1x_220121a.lef")
        L.append(f"export ADDITIONAL_GDS += {PLATFORM}/gds/asap7sc7p5t_28_{TAG[vt]}_220121a.gds")
    L.append(f"override export PLATFORM_TCL = /work/{PLATFORM_TCL}")
    return L


def platform_tcl():
    return ("# GENERATED (TOOL-MULTIVT, tools/die_plan/multivt.py): ORFS load_design sources PLATFORM_TCL in every stage.\n"
            "# The platform's own PLATFORM_TCL first, then let the resizer size to the LVT / SLVT equivalents: this OpenROAD\n"
            "# leaves every high-leakage equivalent out of sizing unless the leakage ratio limit is raised.\n"
            "source $::env(PLATFORM_DIR)/liberty_suppressions.tcl\n"
            "if {[info exists ::env(OT_MULTIVT_LEAKAGE_LIMIT)] && $::env(OT_MULTIVT_LEAKAGE_LIMIT) ne \"\"} {\n"
            "  set_opt_config -sizing_leakage_limit $::env(OT_MULTIVT_LEAKAGE_LIMIT)\n"
            "  puts \"OT_MULTIVT $::env(OT_MULTIVT) sizing_leakage_limit $::env(OT_MULTIVT_LEAKAGE_LIMIT)\"\n"
            "}\n")


def stage(kd, vts, env=None):
    """write the kit files of a multi-VT kit into KD; returns the config.mk lines ([] and no writes when vts is empty)."""
    if not vts:
        return []
    import nomcap
    env = os.environ if env is None else env
    kd = Path(kd)
    nomcap_dir = None
    if nomcap.enabled():
        nomcap.stage(kd / "nomcap", vts=("RVT",) + tuple(vts))
        nomcap_dir = "/work/nomcap"
    (kd / PLATFORM_TCL).write_text(platform_tcl())
    return config_mk_lines(vts, nomcap_dir, leakage_limit(env))


def census_text(text):
    out = {"R": 0, "L": 0, "SL": 0}
    for m in CELL_RE.finditer(text):
        out[m.group(2)] += 1
    return out


def census_file(path):
    """instance counts per VT: Verilog (one master token per instance line) or DEF (COMPONENTS section)."""
    p = Path(path)
    text = p.read_text(errors="replace")
    if p.suffix.lower() == ".def":
        m = re.search(r"^COMPONENTS\b.*?^END COMPONENTS", text, re.S | re.M)
        text = m.group(0) if m else ""
    else:
        text = "\n".join(ln for ln in text.splitlines() if not ln.lstrip().startswith(("//", "module ", "input ", "output ", "wire ")))
    return census_text(text)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("census")
    c.add_argument("files", nargs="+")
    k = sp.add_parser("check-synth")
    k.add_argument("netlist")
    a = ap.parse_args(argv)
    if a.cmd == "census":
        for f in a.files:
            n = census_file(f)
            tot = sum(n.values()) or 1
            print(json.dumps(dict(file=f, **n, fast_frac=round((n["L"] + n["SL"]) / tot, 4))))
        return 0
    n = census_file(a.netlist)
    if n["L"] or n["SL"]:
        print(f"OT_MULTIVT check-synth FAIL {a.netlist}: synthesis mapped {n['L']} _L and {n['SL']} _SL cells (RVT only expected)")
        return 1
    print(f"OT_MULTIVT check-synth PASS {a.netlist}: {n['R']} RVT cells, no _L / _SL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
