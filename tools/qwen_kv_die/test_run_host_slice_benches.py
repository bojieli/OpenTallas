"""Hub slice wrapper benches (qkd_host_pc_slice_die), short form (200 cycles, Icarus, about 1 min each, run in parallel).

LI-RESETORIGIN 12-06: run_host_slice_leaf_bench.sh failed on main from 796108742a1 (10-17) to 12-06 because its DUT followed
the PINCAP default while the bench describes the pre-PINCAP wrapper; nothing ran it.  This test keeps both benches alive:
  leaf   = history form PINCAP 0 / ESPIN 0 (must PASS, mutant must FAIL)
  pinreg = die-bindable default, also with OT_LI_RESET_ORIGIN (guard 0: same boot edge as the fixed form) (must PASS)
Full form: OT_SLICE_BENCH_DEFS unset (6000 cycles, about 35 min each under Icarus).
"""
import os
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
NEED = ["rtl/test/qwen_split/tb_host_pc_slice_die_pin_capture.sv", "rtl/test/qwen_split/tb_host_pc_slice_die_pinreg.sv",
        "rtl/qwen_sys/split_20261014/qkd_host_pc_slice_die.sv", "rtl/qwen_sys/split_20261014/qkd_host_pc_slice.sv",
        "rtl/qwen_sys/host_20261013/qkd_host_ingest_station.sv", "rtl/qwen_sys/host_20261013/qkd_host_static_pc_emback.sv",
        "rtl/qwen_sys/split_20261014/qkd_hbm_boot_static_completion.sv", "rtl/qwen_sys/split_20261014/qkd_hbm_boot_static.sv",
        "rtl/qwen_sys/split_20261014/qkd_hbm_boot_pc.sv", "rtl/qwen_sys/split_20261014/qkd_static_completion_ownerdemux.sv"]
CASES = [  # tag, script, mut, extra defines, expected first word
    ("leaf", "run_host_slice_leaf_bench.sh", 0, "", "PASS"),
    ("leaf_mut1", "run_host_slice_leaf_bench.sh", 1, "", "FAIL"),
    ("pinreg", "run_host_slice_pinreg_bench.sh", 0, "", "PASS"),
    ("pinreg_mut2", "run_host_slice_pinreg_bench.sh", 2, "", "FAIL"),
    ("pinreg_li", "run_host_slice_pinreg_bench.sh", 0, "-DOT_LI_RESET_ORIGIN -DOT_LI_BOOT_GUARD=0", "PASS"),
]


def run(case, tmp):
    tag, script, mut, defs, want = case
    env = dict(os.environ, OT_SLICE_BENCH_DEFS=("-DCYCLES=200 " + defs).strip())
    r = subprocess.run(["bash", f"tools/qwen_kv_die/{script}", str(tmp / tag), str(mut)], cwd=ROOT, env=env,
                       capture_output=True, text=True, timeout=1500)
    lines = [l for l in r.stdout.splitlines() if l.startswith(("PASS", "FAIL"))]
    return tag, want, (lines[-1].split()[0] if lines else "NONE"), r.stdout[-600:] + r.stderr[-300:]


def test_host_slice_benches(tmp_path):
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        pytest.skip("iverilog not installed")
    missing = [p for p in NEED if not (ROOT / p).is_file()]
    if missing:
        pytest.skip(f"sparse checkout without {missing[0]}")
    with ThreadPoolExecutor(len(CASES)) as ex:
        res = list(ex.map(lambda c: run(c, tmp_path), CASES))
    bad = [(t, w, g, o) for t, w, g, o in res if w != g]
    assert not bad, bad
