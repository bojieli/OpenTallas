#!/usr/bin/env python3
"""Module-level RTL receipt of the QC coll_fold hard cores (top ot_coll_fold_slice): the RTL the counted cores were built from
against the RTL the die elaborates now (core_module_receipt.py), no core rebuilt.  Same method as su_lane_core_receipt.py.

Kit side  = the COUNTED kit: qc_core_wave.COLL_FOLD_COUNTED_SOURCES with COLL_FOLD_COUNTED_PATCHES applied (the synchronous
            landing patched into the shared ot_coll_rst_leaf), or --kit-root DIR = the real kit rtl copies (counting evidence).
Die side  = the SAME shared sources (qc_core_wave.COLL_FOLD_SOURCES) elaborated with the kit spec parameter SYNC_RST=1
            (qc_core_wave.COLL_FOLD_PARAMS, passed as -GSYNC_RST=1): ot_coll_fold_slice selects ot_qc_coll_rst_leaf (defined in
            ot_coll_rst_leaf.sv).  A die that forgets the parameter elaborates the asynchronous leaf and goes red.
            The fold slice itself is parametrised (parameter + generate), so its own tree/text differ from the counted text by design:
            TEXT_EDITS gives the die text back as the counted text byte for byte, its cells are compared, everything below it is tree-equal.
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
NEW = "rtl/rom/ot_coll_rst_leaf.sv"
# the die text of the parametrised fold slice, edited back, is the counted kit text (SYNC_RST generate collapsed to the async instance)
TEXT_EDITS = {TOP: [
    [" parameter integer SEAM = 1,\n    parameter integer SYNC_RST = 0) (   // 0: asynchronous-assert reset leaf (every existing build); 1: QC cores (OWNER DECISION 13), synchronous 2-stage relay",
     " parameter integer SEAM = 1) ("],
    ["    generate if (SYNC_RST != 0) begin : g_rs_sync\n        (* keep_hierarchy *) ot_qc_coll_rst_leaf u_rs (.clk(clk), .arst_n(rst_n), .q(rs));\n"
     "    end else begin : g_rs_async\n        (* keep_hierarchy *) ot_coll_rst_leaf u_rs (.clk(clk), .arst_n(rst_n), .q(rs));\n    end endgenerate\n",
     "    (* keep_hierarchy *) ot_coll_rst_leaf u_rs (.clk(clk), .arst_n(rst_n), .q(rs));\n"]]}
PORTS = "ports=clk,arst_n,q"


def build_counted_kit(repo, dest):
    W, G = SL.load_wave(repo)
    patches = {p["file"]: p for p in W.COLL_FOLD_COUNTED_PATCHES}
    for f in W.COLL_FOLD_COUNTED_SOURCES:
        d = Path(dest) / f
        d.parent.mkdir(parents=True, exist_ok=True)
        t = (Path(repo) / f).read_text()
        if f == "rtl/rom/ot_coll_fold_slice.sv":       # rebuilt side only (never counting evidence): the pre-SYNC_RST text of the counted cores
            for new, old in TEXT_EDITS[TOP]:
                t = t.replace(new, old, 1)
        if f == LEAF:                                  # the counted kit had no ot_qc_coll_rst_leaf module (leaf patched in place)
            t = t[:t.index("\n// QC cores (OWNER DECISION 13)")].rstrip("\n") + "\n" if "// QC cores (OWNER DECISION 13)" in t else t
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
            if (Path(kit_root) / "rtl").is_dir() and not (Path(kit_root) / "rtl/hdc").exists():
                kit_files = [f"rtl/{Path(f).name}" for f in kit_files]     # a real kit keeps its RTL flat: <kit>/rtl/<name>
        flat = kit_files[0] == f"rtl/{Path(kit_files[0]).name}"
        kit_leaf = Path(kit_root) / (f"rtl/{Path(LEAF).name}" if flat else LEAF)
        die_files = list(W.COLL_FOLD_SOURCES)
        for n, fl in (("kit", kit_files), ("die", die_files)):
            (out / f"coll_fold.{n}.files").write_text("\n".join(fl) + "\n")
        (out / "coll_fold.map.json").write_text(json.dumps(dict(name_map=NAME_MAP), indent=1))
        (out / "coll_fold.text_edits.json").write_text(json.dumps(TEXT_EDITS, indent=1))
        return CMR.main(["--top", TOP, "--kit-files", str(out / "coll_fold.kit.files"), "--die-files", str(out / "coll_fold.die.files"),
                         "--kit-root", str(kit_root), "--die-root", str(repo), "--map", str(out / "coll_fold.map.json"), "--text-edits", str(out / "coll_fold.text_edits.json"),
                         *[x for k, v in sorted(W.COLL_FOLD_PARAMS.items()) for x in ("--die-param", f"{k}={v}")],
                         "--out", str(out / "coll_fold.receipt.json"), "--kit-source", "rebuilt" if supplied is None else "kit-root",
                         *(["--kit-record", str(Path(kit_root) / "core_receipt.json")] if supplied is not None else []),
                         "--prove-landing", f"{Path(repo) / LEAF}:ot_coll_rst_leaf:{Path(repo) / NEW}:ot_qc_coll_rst_leaf:{PORTS}",
                         "--prove-landing", f"{kit_leaf}:ot_coll_rst_leaf:{Path(repo) / NEW}:ot_qc_coll_rst_leaf:strict:{PORTS}",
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
