"""DLY-FLAT 12-26: kit_dly_ram places a ring's SRAM as u_bound.<ring>.g_b[0].u_m (flat names).  A keep_hierarchy on a ring cell makes the
netlist name <ring>/g_b[0].u_m and the floorplan stops with MPL-0020 (every kit with strap rings)."""
from pathlib import Path
import re

import pytest

HERE = Path(__file__).resolve().parent


@pytest.mark.parametrize("cell", ["ot_dp_dly_ram", "ot_dp_dly_ram_cnt"])
def test_ring_cells_are_flattened_so_the_placed_sram_name_exists(cell):
    text = re.sub(r"//[^\n]*|/\*.*?\*/", "", (HERE / f"{cell}.sv").read_text(), flags=re.S)
    assert f"module {cell}" in text
    assert not re.findall(r"keep_hierarchy", text)


def test_the_placement_name_is_the_flat_one():
    text = (HERE / "kit_dly_ram.py").read_text()
    names = re.findall(r'physical_inst=f"([^"]+)"', text)
    assert names and all(n.startswith("u_bound.") and n.endswith(".g_b[0].u_m") and "/" not in n for n in names)
