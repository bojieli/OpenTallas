"""SIGN-S81 1224 PR4 class A for the legacy core generator: a clock root the plan pins as the one-bit vector ck[0] is written
`get_ports {ck[0]}` (the database port), a root pinned as a plain bus or scalar stays whole.
    python3 -m pytest -q -p no:cacheprovider --noconftest physical/die_plan/s81/cores/legacy/test_gen_core_kit_legacy_bit0.py"""
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "tools" / "die_plan"))
import sdc_bit0  # noqa: E402


def _kit_sdc(tmp_path, module):
    if not (ROOT / "physical" / "ref_tile").is_dir():
        pytest.skip("repository without physical/ref_tile")
    r = subprocess.run([sys.executable, str(HERE / "gen_core_kit_legacy.py"), "--module", module, "--out", str(tmp_path),
                        "--suffix", "t", "--trial"], capture_output=True, text=True, env=dict(__import__("os").environ, OT_AUTO_EXPORT="0"))
    f = tmp_path / f"{module}_t" / "constraint.sdc"
    assert f.is_file(), r.stderr[-1500:]            # the SDC is written before the kit's later bundle / mode steps
    return f.read_text()


def test_one_bit_clock_root_is_ck0(tmp_path):
    t = _kit_sdc(tmp_path, "dsfd_rstg")             # plan pins ck[0] / rs[0]
    assert "create_clock -name clk -period 833.0000 [get_ports {ck[0]}]\n" in t
    assert "{ck}" not in t and "set_input_delay -max" in t


def test_helper_restricts_to_the_clock_roots():
    names = ["ck[0]", "rs[0]", "d[0]", "d[1]"]
    assert sdc_bit0.one_bit_vectors(names) & {"ck"} == {"ck"}
    t = "create_clock [get_ports {ck}]\nset_input_delay -min 0 [get_ports {rs}]\n"
    o = sdc_bit0.bit0_get_ports(t, sdc_bit0.one_bit_vectors(names) & {"ck"})
    assert "{ck[0]}" in o and "{rs}" in o
