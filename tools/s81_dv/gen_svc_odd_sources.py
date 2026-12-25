#!/usr/bin/env python3
"""The odd S81 service slices (u_rsv_01 .. 15) are bound from renamed copies of the common service sources:

  s81_svc_r5_hi4_sources/dsdv_svc_rs_c_j7_hi4.sv = `define OT_SVC_ATTCUT + dsdv_svc_rs.sv up to the end of dsdv_svc_rs_c
  s81_svc_r5_hi4_sources/dsdv_svc_att_j7_hi4.sv  = `define OT_SVC_ATT_LAND_SRAM + dsdv_svc_att.sv up to the source identity

with the module renamed.  This tool writes them, and --check fails when a copy differs from what the common file gives, so a
change of the common file (a register stage, for example) can never reach only the even slices.
"""
import argparse
import re
import sys
from pathlib import Path

RS = "rtl/dsrom_sys/s81_dv/svc_rs/"
OUT = "s81_svc_r5_hi4_sources/"
IDENT = "// Exact source-owned identity used by the real ATT header above."


def _once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f"expected exactly one {old.strip()!r}, found {text.count(old)}")
    return text.replace(old, new)


def rs_c(text):
    m = re.search(r"\nmodule dsdv_svc_rs_c\b", text)
    if not m:
        raise SystemExit("dsdv_svc_rs.sv: module dsdv_svc_rs_c not found")
    end = text.index("\nendmodule", m.start()) + len("\nendmodule")
    if not re.search(r"`ifdef OT_SVC_ATTCUT\s+dsdv_svc_att_cut\s+`else\s+dsdv_svc_att\s+`endif", text[m.start():end]):
        raise SystemExit("dsdv_svc_rs.sv: dsdv_svc_rs_c does not select dsdv_svc_att_cut under OT_SVC_ATTCUT: the odd slices would lose "
                         "the registers of the attention seam")
    body = _once(text[:end], "\nmodule dsdv_svc_rs_c ", "\nmodule dsdv_svc_rs_c_j7_hi4 ")
    return "`define OT_SVC_ATTCUT\n" + body + "\n`undef OT_SVC_ATTCUT\n"


def att(text):
    body = text[:text.index(IDENT)].rstrip("\n")
    body = _once(body, "\nmodule dsdv_svc_att #(", "\nmodule dsdv_svc_att_j7_hi4 #(")
    return "`define OT_SVC_ATT_LAND_SRAM\n" + body + "\n`undef OT_SVC_ATT_LAND_SRAM\n"


RULES = ((RS + "dsdv_svc_rs.sv", OUT + "dsdv_svc_rs_c_j7_hi4.sv", rs_c), (RS + "dsdv_svc_att.sv", OUT + "dsdv_svc_att_j7_hi4.sv", att))


def stale(root):
    root = Path(root)
    return [dst for src, dst, rule in RULES
            if not (root / dst).is_file() or (root / dst).read_text() != rule((root / src).read_text())]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    if a.check:
        bad = stale(a.root)
        for p in bad:
            print("STALE", p)
        return 1 if bad else 0
    for src, dst, rule in RULES:
        (Path(a.root) / dst).write_text(rule((Path(a.root) / src).read_text()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
