#!/usr/bin/env python3
"""Module-level RTL receipt of the 8 su_lane hard cores (qfd_qc_su_lane_w_l0..7; the east cut files are left alone): the RTL the counted cores were
built from against the RTL the die elaborates now (core_module_receipt.py), no core rebuilt.

Kit side  = the COUNTED kit: qc_core_wave.SU_LANE_COUNTED_SOURCES with SU_LANE_COUNTED_PATCHES applied (the synchronous
            landing patched into the shared qfd_dv_s5_rst2 text), or --kit-root DIR = the real kit rtl copies (same
            relative names) of a core receipt, which is the evidence to run before counting.
Die side  = qc_core_wave.SU_LANE_SOURCES: the lane cut file + the core-specific ot_qc_su_qfd_dv_s5_lrly.sv.
Map       = qfd_dv_s5_lrly -> ot_qc_su_qfd_dv_s5_lrly, qfd_dv_s5_rst2 -> ot_qc_su_qfd_dv_s5_rst2 (two names, written into the receipt).
Formal    = (1) shared asynchronous qfd_dv_s5_rst2 (the old die form) against the new synchronous form: release equal;
            (2) the counted kit's patched text against the new form: strictly equal in every cycle.
usage: su_lane_core_receipt.py --out DIR [--lane w_l0 ...] [--kit-root DIR] [--repo DIR]"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_module_receipt as CMR  # noqa: E402

SRAM_BB = "physical/asap7_memory_macros_v2/ot_sram_1r1w2c_128x64_m1/ot_sram_1r1w2c_128x64_m1_bb.v"
NAME_MAP = {"qfd_dv_s5_lrly": "ot_qc_su_qfd_dv_s5_lrly", "qfd_dv_s5_rst2": "ot_qc_su_qfd_dv_s5_rst2"}
LANES = [f"w_l{i}" for i in range(8)]   # qc_core_wave.family() builds the west cores only; the east cut files do not elaborate with slang (-Wcannot-index-scalar) and are outside the recipe
LEAVES = "rtl/qwen_dv/s5/qfd_dv_s5_leaves.sv"


def load_wave(repo):
    sys.path.insert(0, str(Path(repo) / "physical/die_plan/qwen_compute/cores"))
    sys.path.insert(0, str(Path(repo) / "physical/die_plan/qwen_compute/cores/legacy"))
    import importlib
    import qc_core_wave as W
    import gen_core_kit_qc as G
    importlib.reload(W)
    return W, G


def lane_files(sources, lane):
    return [SRAM_BB] + [f.format(lane=f"rtl/physical/qfd_qc_su_lane_{lane}.sv") for f in sources]


def build_counted_kit(repo, lane, dest):
    """counted kit RTL of a lane: counted sources of the repo, the counted patches applied."""
    W, G = load_wave(repo)
    patches = {p["file"]: p for p in W.SU_LANE_COUNTED_PATCHES}
    files = lane_files(W.SU_LANE_COUNTED_SOURCES, lane)
    # the counted kit instantiated the shared leaf: its lane file is the one before the core-specific name
    for f in files:
        d = Path(dest) / f
        d.parent.mkdir(parents=True, exist_ok=True)
        t = (Path(repo) / f).read_text()
        if f.startswith("rtl/physical/qfd_qc_su_lane_"):
            t = t.replace("    ot_qc_su_qfd_dv_s5_lrly u_u_lrly", "    qfd_dv_s5_lrly u_u_lrly")   # the lane file of the counted build
        if f in patches:
            t = G.apply_patch(t, patches[f]["edits"], f)
        d.write_text(t)
    return files


def receipt(repo, lane, out, kit_root=None, verilator=CMR.VERILATOR, yosys=CMR.YOSYS):
    W, _ = load_wave(repo)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    supplied = kit_root
    top = f"qfd_qc_su_lane_{lane}"
    with tempfile.TemporaryDirectory(prefix="slcr_") as t:
        if kit_root is None:
            kit_root = Path(t) / "kit"
            kit_files = build_counted_kit(repo, lane, kit_root)
        else:
            kit_files = lane_files(W.SU_LANE_COUNTED_SOURCES, lane)
            if (Path(kit_root) / "rtl").is_dir() and not (Path(kit_root) / "rtl/hdc").exists():
                kit_files = [f"rtl/{Path(f).name}" for f in kit_files]     # a real kit keeps its RTL flat: <kit>/rtl/<name>
        die_files = lane_files(W.SU_LANE_SOURCES, lane)
        kit_leaves = Path(kit_root) / (f"rtl/{Path(LEAVES).name}" if kit_files[0].startswith("rtl/") and not kit_files[0].startswith("rtl/hdc") and "/" not in kit_files[0][4:] else LEAVES)
        lists = {}
        for n, fl in (("kit", kit_files), ("die", die_files)):
            lists[n] = out / f"{lane}.{n}.files"
            lists[n].write_text("\n".join(fl) + "\n")
        mp = out / f"{lane}.map.json"
        mp.write_text(json.dumps(dict(name_map=NAME_MAP), indent=1))
        rc = CMR.main(["--top", top, "--kit-files", str(lists["kit"]), "--die-files", str(lists["die"]),
                       "--kit-root", str(kit_root), "--die-root", str(repo), "--map", str(mp), "--out", str(out / f"{lane}.receipt.json"), "--kit-source", "rebuilt" if supplied is None else "kit-root",
                       *(["--kit-record", str(Path(kit_root) / "core_receipt.json")] if supplied is not None and (Path(kit_root) / "core_receipt.json").is_file() else []),
                       "--prove-landing", f"{Path(repo) / LEAVES}:qfd_dv_s5_rst2:{Path(repo) / 'rtl/physical/ot_qc_su_qfd_dv_s5_lrly.sv'}:ot_qc_su_qfd_dv_s5_rst2",
                       "--prove-landing", f"{kit_leaves}:qfd_dv_s5_rst2:{Path(repo) / 'rtl/physical/ot_qc_su_qfd_dv_s5_lrly.sv'}:ot_qc_su_qfd_dv_s5_rst2:strict",
                       "--verilator", verilator, "--yosys", yosys])
    return rc


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lane", action="append")
    ap.add_argument("--kit-root")
    ap.add_argument("--repo", default=str(HERE.parents[1]))
    a = ap.parse_args(argv)
    bad = [lane for lane in (a.lane or LANES) if receipt(a.repo, lane, a.out, a.kit_root) != 0]
    print("lanes refused:", bad or "none")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
