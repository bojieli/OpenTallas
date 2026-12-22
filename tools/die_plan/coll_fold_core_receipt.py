#!/usr/bin/env python3
"""Module-level RTL receipt of the QC coll_fold hard cores (top ot_coll_fold_slice): the RTL the counted cores were built from
against the RTL the die elaborates now (core_module_receipt.py), no core rebuilt.  Same method as su_lane_core_receipt.py.

Kit side  = the COUNTED kit: qc_core_wave.COLL_FOLD_COUNTED_SOURCES with COLL_FOLD_COUNTED_PATCHES applied (the synchronous
            landing patched into the shared ot_coll_rst_leaf), or --kit-root DIR = the real kit rtl copies (counting evidence).
Die side  = qc_core_wave.COLL_FOLD_SOURCES (ot_coll_fold_slice instantiates the core-specific ot_qc_coll_rst_leaf).
Map       = ot_coll_rst_leaf -> ot_qc_coll_rst_leaf.
Formal    = shared asynchronous ot_coll_rst_leaf against the new form (same release); counted kit text against the new form (strict).
usage: coll_fold_core_receipt.py --out DIR [--kit-root DIR] [--repo DIR]"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_module_receipt as CMR  # noqa: E402
import su_lane_core_receipt as SL  # noqa: E402

TOP = "ot_coll_fold_slice"
NAME_MAP = {"ot_coll_rst_leaf": "ot_qc_coll_rst_leaf"}
LEAF = "rtl/rom/ot_coll_rst_leaf.sv"
NEW = "rtl/rom/ot_qc_coll_rst_leaf.sv"
PORTS = "ports=clk,arst_n,q"


def build_counted_kit(repo, dest):
    W, G = SL.load_wave(repo)
    patches = {p["file"]: p for p in W.COLL_FOLD_COUNTED_PATCHES}
    for f in W.COLL_FOLD_COUNTED_SOURCES:
        d = Path(dest) / f
        d.parent.mkdir(parents=True, exist_ok=True)
        t = (Path(repo) / f).read_text()
        if f == "rtl/rom/ot_coll_fold_slice.sv":       # the fold slice of the counted build instantiated the shared leaf
            t = t.replace("ot_qc_coll_rst_leaf u_rs", "ot_coll_rst_leaf u_rs")
        if f in patches:
            t = G.apply_patch(t, patches[f]["edits"], f)
        d.write_text(t)
    return list(W.COLL_FOLD_COUNTED_SOURCES)


def receipt(repo, out, kit_root=None, verilator=CMR.VERILATOR, yosys=CMR.YOSYS):
    W, _ = SL.load_wave(repo)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    supplied = kit_root
    with tempfile.TemporaryDirectory(prefix="cfcr_") as t:
        if kit_root is None:
            kit_root = Path(t) / "kit"
            kit_files = build_counted_kit(repo, kit_root)
        else:
            kit_files = list(W.COLL_FOLD_COUNTED_SOURCES)
        die_files = list(W.COLL_FOLD_SOURCES)
        for n, fl in (("kit", kit_files), ("die", die_files)):
            (out / f"coll_fold.{n}.files").write_text("\n".join(fl) + "\n")
        (out / "coll_fold.map.json").write_text(json.dumps(dict(name_map=NAME_MAP), indent=1))
        return CMR.main(["--top", TOP, "--kit-files", str(out / "coll_fold.kit.files"), "--die-files", str(out / "coll_fold.die.files"),
                         "--kit-root", str(kit_root), "--die-root", str(repo), "--map", str(out / "coll_fold.map.json"),
                         "--out", str(out / "coll_fold.receipt.json"), "--kit-source", "rebuilt" if supplied is None else "kit-root",
                         "--prove-landing", f"{Path(repo) / LEAF}:ot_coll_rst_leaf:{Path(repo) / NEW}:ot_qc_coll_rst_leaf:{PORTS}",
                         "--prove-landing", f"{Path(kit_root) / LEAF}:ot_coll_rst_leaf:{Path(repo) / NEW}:ot_qc_coll_rst_leaf:strict:{PORTS}",
                         "--verilator", verilator, "--yosys", yosys])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--kit-root")
    ap.add_argument("--repo", default=str(HERE.parents[1]))
    a = ap.parse_args(argv)
    return receipt(a.repo, a.out, a.kit_root)


if __name__ == "__main__":
    sys.exit(main())
