#!/usr/bin/env python3
"""Defines a counted hard core was built with, and the plan rows that must carry them.

A partition type that contains such a core needs the same defines in its ``verilog_defines``; otherwise the source of the type
describes another circuit than the core, and a comparison of the core's netlist with that source fails.

  python3 tools/die_plan/core_defines.py PLAN.json                  report; exit 1 when a type lacks a define
  python3 tools/die_plan/core_defines.py PLAN.json --write NEW.json  write a copy of the plan with the missing defines appended

  ... --asbuilt MANIFEST.json                                        defines set for the whole die count too

A define read by many types (DSFD_BF_N32: every column) belongs into the die-wide list, one of a few types into their rows.
The plan given is never changed.  main's die_plan.json is not the plan a release is built from: run this on the release's plan.
"""
import argparse
import json
import sys
from pathlib import Path

# core module: (sha256 start of the counted database, defines it was built with)
CORES = {
    # OLATCH: falling-edge flop behind every output register (pins move half a period later: time the core -> slice paths with the
    # core's own library).  Data, address and valid are the same at every rising edge with and without the six; ED_FACE_DELAYED_FAULT
    # lets the fault pin rise one clock later.  The counted ot_s81sl_cap_rt inside was built with RF1 = 4 (source of PR #1452);
    # the define alone gives RF1 = 1, same values at the pins, other registers.
    "ot_s81sl_capc5r": ("1bd42f9b082c", ("OT_S81_CAPC5R_OLATCH", "OT_S81_CAP_RT_RF1", "OT_S81_CAP_RT_FACE_REGS", "OT_S81_CAP_TR_FACE_REGS",
                                          "OT_S81_CAP_LD_FACE_VALID", "OT_S81_CAP_ED_FACE_DELAYED_FAULT")),
    # native 32-load front; compared register by register with the counted netlist (751 registers)
    "dsfd_bf_front_roots": ("cf4bae456ed1", ("DSFD_BF_N32=1",)),
}


def norm(d):
    """'-DX', 'X' and 'X=1' are the same define; 'X=0' is not"""
    d = str(d).removeprefix("-D")
    return d if "=" in d else d + "=1"


def missing(plan, die=()):
    """{type: [(core, define), ...]} for every partition type with a core of CORES; an empty list means complete.  die = die-wide defines."""
    out = {}
    for tn, t in plan["partition_types"].items():
        have = {norm(d) for d in [*die, *(t.get("verilog_defines") or [])]}
        cores = {h.get("module") for h in t.get("hard_cores") or [] if isinstance(h, dict)} & CORES.keys()
        if cores:
            out[tn] = [(c, d) for c in sorted(cores) for d in CORES[c][1] if norm(d) not in have]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan", type=Path)
    ap.add_argument("--write", type=Path, metavar="NEW", help="new plan file; must not exist")
    ap.add_argument("--asbuilt", type=Path, metavar="MANIFEST", help="as-built manifest of the bind; its die-wide defines count for every type")
    a = ap.parse_args(argv)
    plan = json.loads(a.plan.read_text())
    m = missing(plan, json.loads(a.asbuilt.read_text())["defines"] if a.asbuilt else ())
    if not m:
        print("CORE-DEFINES: no type of this plan contains one of", ", ".join(sorted(CORES)))
        return 2
    for tn, l in m.items():
        print(f"{'MISSING' if l else 'OK'}\t{tn}\t{' '.join(d for _, d in l)}")
    bad = sum(map(bool, m.values()))
    print(f"CORE-DEFINES: {len(m)} types, {bad} incomplete")
    if a.write:
        for tn, l in m.items():
            if l:
                t = plan["partition_types"][tn]
                t["verilog_defines"] = list(t.get("verilog_defines") or []) + [d for _, d in l]
        with a.write.open("x") as f:
            json.dump(plan, f, indent=1)
            f.write("\n")
        print("written", a.write)
        return 0
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
