"""Host duties around a fault (docs/QWEN_TP8_HOST_FULLCONTROL.md) on the real register block and package controller (Icarus).

CASE 0 no fault, 1 fault with nothing in flight, 2 fault in the middle of a token, 3 one die never answers, 4 token comes back marked faulty.
SKIP leaves one duty out: 1 mask written, 2 mask read back, 3 status before a token, 4 status before a token counts, 5 fault bit, 6 chip reset."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
T = "tb_host_fault_contract"
SRC = [HERE / f"{T}.sv", *(ROOT / p for p in ("rtl/qwen_sys/host_20261013/qkd_host_sys_csr_service.sv", "rtl/physical/ot_qwen_host_ctl.sv",
                                              "rtl/qwen_sys/system_20261008/ot_qfd_pkgctl.sv"))]


def run(tmp, skip, case):
    if not shutil.which("iverilog"):
        pytest.skip("iverilog is not installed")
    exe = tmp / "t"
    subprocess.run(["iverilog", "-g2012", "-s", T, f"-P{T}.SKIP={skip}", f"-P{T}.CASE={case}", "-o", str(exe), *map(str, SRC)],
                   check=True, capture_output=True, text=True)
    out = subprocess.run(["vvp", "-n", str(exe)], capture_output=True, text=True, timeout=300).stdout
    m = re.search(r"^CONTRACT .*: (PASS|FAIL)$", out, re.M)
    assert m, out[-500:]
    return m[1]


@pytest.mark.parametrize("case", range(5))
def test_all_duties_done(tmp_path, case):
    assert run(tmp_path, 0, case) == "PASS"


@pytest.mark.parametrize("skip,case", [(1, 1), (2, 1), (3, 1), (4, 2), (5, 4), (6, 1), (6, 2)])
def test_control_one_duty_left_out(tmp_path, skip, case):
    assert run(tmp_path, skip, case) == "FAIL"
