"""LI-RESETORIGIN 12-06: OT_LI_RESET_ORIGIN bench (short form: release skew 0..8 cycles, 8 random seeds; seconds).

Full form (every core/HBM phase): bash tools/qwen_static_kv/run_li_reset_origin.sh OUT 767 256
"""
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
NEED = ["rtl/test/qwen_static_kv/tb_li_reset_origin.sv", "rtl/test/qwen_static_kv/tb_li_boot_origin.sv",
        "rtl/qwen_sys/static_kv_20261014/qkd_kv_landing_cal.sv", "rtl/qwen_sys/static_kv_20261014/qkd_static_kv_phase_launch.sv",
        "rtl/qwen_sys/static_kv_20261014/qkd_kv_front_cal.sv", "rtl/qwen_sys/static_kv_20261014/qkd_kv_hbm_elastic_front.sv",
        "rtl/qwen_sys/static_kv_20261014/qkd_static_kv_return_slots.sv", "rtl/qwen_sys/split_20261014/qkd_host_pc_slice_die.sv",
        "rtl/qwen_sys/kv_plan_leaves_1023/qkd_host_pc_slice_die_head.sv", "rtl/qwen_sys/split_20261014/qkd_host_pc_slice.sv",
        "rtl/qwen_sys/host_20261013/qkd_host_ingest_station.sv", "rtl/qwen_sys/host_20261013/qkd_host_static_pc_emback.sv",
        "rtl/qwen_sys/split_20261014/qkd_hbm_boot_static_completion.sv", "rtl/qwen_sys/split_20261014/qkd_hbm_boot_static.sv",
        "rtl/qwen_sys/split_20261014/qkd_hbm_boot_pc.sv", "rtl/qwen_sys/split_20261014/qkd_static_completion_ownerdemux.sv"]


def test_li_reset_origin_bench(tmp_path):
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        pytest.skip("iverilog not installed")
    missing = [p for p in NEED if not (ROOT / p).is_file()]
    if missing:
        pytest.skip(f"sparse checkout without {missing[0]}")
    r = subprocess.run(["bash", "tools/qwen_static_kv/run_li_reset_origin.sh", str(tmp_path / "o"), "8", "8"],
                       cwd=ROOT, capture_output=True, text=True, timeout=1200)
    assert r.returncode == 0 and "RESULT OK li_reset_origin" in r.stdout, r.stdout[-3000:] + r.stderr[-1000:]
    assert "UNEXPECTED" not in r.stdout
