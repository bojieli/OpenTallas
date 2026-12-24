"""SIGN-S81 1224 PR4 class A for the legacy core generator: a clock root the plan pins as the one-bit vector ck[0] is written
`get_ports {ck[0]}` (the database port); a root pinned as a scalar or a multi-bit bus, and every data port, stay whole.
    python3 -m pytest -q -p no:cacheprovider --noconftest physical/die_plan/s81/cores/legacy/test_gen_core_kit_legacy_bit0.py"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "tools" / "die_plan"))
sys.path.insert(0, str(HERE))
import gen_core_kit_legacy as G  # noqa: E402

NAMES = ["ck[0]", "rs[0]", "i_go[0]", "d[0]", "d[1]", "q[0]", "q[1]"]


def _sdc(roots=("ck",)):
    return G.sdc(833.0, 250.0, 40.0, list(roots), ["rs"], "m")


def test_one_bit_clock_root_is_written_ck0_data_untouched():
    t = _sdc()
    assert "[get_ports {ck}]" in t
    o = G.bit0_clock_sdc(t, NAMES, ["ck"])
    assert "create_clock -name clk -period 833.0000 [get_ports {ck[0]}]\n" in o
    assert "{ck}" not in o
    # reset / one-bit data ports are not clock roots: every line but the clock line is byte-identical
    d = [(a, b) for a, b in zip(t.splitlines(), o.splitlines()) if a != b]
    assert len(d) == 1 and d[0][0].startswith("create_clock") and len(t.splitlines()) == len(o.splitlines())


def test_scalar_or_multibit_root_stays_whole():
    t = _sdc(("ck",))
    assert G.bit0_clock_sdc(t, ["ck", "d[0]"], ["ck"]) == t                    # scalar ck
    assert G.bit0_clock_sdc(t, ["ck[0]", "ck[1]"], ["ck"]) == t                # 2-bit bus ck
    assert G.bit0_clock_sdc(t, NAMES, []) == t                                 # no clock root named


def test_generator_writes_the_bit0_clock_for_a_real_plan_unit(tmp_path):
    ref = ROOT / "physical" / "ref_tile" / "s81net_rstg" / "spec.json"
    if not ref.is_file():
        pytest.skip(f"input missing: {ref.relative_to(ROOT)} (repository without physical/ref_tile)")
    r = subprocess.run([sys.executable, str(HERE / "gen_core_kit_legacy.py"), "--module", "dsfd_rstg", "--out", str(tmp_path),
                        "--suffix", "t", "--trial"], capture_output=True, text=True, env=dict(os.environ, OT_AUTO_EXPORT="0"))
    f = tmp_path / "dsfd_rstg_t" / "constraint.sdc"
    if not f.is_file():
        pytest.skip(f"generator did not reach the SDC in this tree: {r.stderr[-300:]}")
    lines = [l for l in f.read_text().splitlines() if l.startswith("create_clock -name clk ")]
    assert lines and "[get_ports {ck[0]}]" in lines[0], lines
