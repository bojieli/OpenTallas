"""LI-RESETORIGIN 12-06: OT_LI_HBM_TIMEBASE bench, short form (release skew 0..6 edges, 4 seeds).

Full form: bash tools/qwen_static_kv/run_li_hbm_timebase.sh OUT 300 64
"""
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
NEED = ["rtl/test/qwen_static_kv/tb_li_hbm_timebase.sv", "rtl/lib/ot_li_timebase.sv",
        "rtl/qwen_sys/static_kv_20261014/qkd_ctrl_pc_nc.sv", "rtl/qwen_sys/static_kv_20261014/ot_qkd_static_ctrl_pc_emb.sv",
        "rtl/qwen_sys/static_kv_20261014/ot_qkd_static_kv_timing.sv", "rtl/qwen_sys/kv_die_20261009/ot_qkvd_kcmd_tap.sv"]


def test_li_hbm_timebase_bench(tmp_path):
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        pytest.skip("iverilog not installed")
    missing = [p for p in NEED if not (ROOT / p).is_file()]
    if missing:
        pytest.skip(f"sparse checkout without {missing[0]}")
    r = subprocess.run(["bash", "tools/qwen_static_kv/run_li_hbm_timebase.sh", str(tmp_path / "o"), "6", "4"],
                       cwd=ROOT, capture_output=True, text=True, timeout=1800)
    assert r.returncode == 0 and "RESULT OK li_hbm_timebase" in r.stdout, r.stdout[-3000:] + r.stderr[-1000:]
    assert "UNEXPECTED" not in r.stdout
