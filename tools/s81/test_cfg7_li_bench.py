"""LI-ROMREAD 12-06: the latency-insensitive cfg ROM read (rtl/v41die/ot_s81_cfg7_seq_li.sv, +define+OT_S81_CFG7_LI) keeps its
gate: tools/s81/cfg7_li_bench.sh (random stage depths per ROM, every negative control FAILS, the file is empty without the
define).  Short form here (3 trials); the full form is `cfg7_li_bench.sh <src> <out> 8 10`."""
import shutil
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
NEED = ["rtl/v41die/ot_s81_cfg7_seq_li.sv", "rtl/v41die/test/tb_ot_s81_cfg7_seq_li.sv", "rtl/lib/ot_rst_relay.sv",
        "rtl/dsrom_sys/s81_die_bind/ot_s81_bf_prog_seq.sv", "tools/s81/cfg7_li_bench.sh"]


def test_cfg7_li_bench(tmp_path):
    if shutil.which("iverilog") is None:
        pytest.skip("iverilog not installed")
    missing = [f for f in NEED if not (REPO / f).exists()]
    assert not missing, f"missing (sparse checkout?): {missing}"
    r = subprocess.run(["bash", str(REPO / "tools/s81/cfg7_li_bench.sh"), str(REPO), str(tmp_path), "6", "3"],
                       capture_output=True, text=True, timeout=2400)
    assert r.returncode == 0 and "CFG7_LI_BENCH PASS" in r.stdout, r.stdout[-3000:] + r.stderr[-1000:]
