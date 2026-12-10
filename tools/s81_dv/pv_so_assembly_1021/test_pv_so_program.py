"""Exercise public index-key traffic through the enabled PVSO decoders."""

from pathlib import Path
from shutil import which
import subprocess

import pytest


@pytest.mark.parametrize("suffix", ["", "_h8"])
def test_index_key_frame_passes_pvso_decoder(tmp_path, suffix):
    iverilog, vvp = which("iverilog"), which("vvp")
    if not (iverilog and vvp):
        pytest.skip("Icarus Verilog is unavailable")

    bench = Path(__file__).resolve().parent
    repo = bench.parents[2]
    source = repo / "rtl" / "dsrom_sys" / "s81_dv" / "pv_so"
    top = f"tb_pv_so_program{suffix}"
    simulation = tmp_path / "pvso.vvp"
    subprocess.run(
        [iverilog, "-g2012", "-s", top, "-o", str(simulation),
         str(source / f"dsdv_pv_so_program{suffix}.sv"), str(bench / f"{top}.sv")],
        check=True,
    )
    for mode in range(4):
        run = subprocess.run([vvp, str(simulation), f"+mut={mode}"], check=True,
                             capture_output=True, text=True)
        assert ("PROGRAM_PASS" if mode == 0 else f"PROGRAM_CAUGHT mut{mode}") in run.stdout
