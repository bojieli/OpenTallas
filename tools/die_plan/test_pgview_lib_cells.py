"""LIB-CELL 12-26: gen looks a hard core's timing cell up by the LEF macro name (macro_ff_refresh.library_cells); a view whose
libs keep the RTL module name stops every kit that uses it (the four attn_tr_x offsets, about 16 die types)."""
from pathlib import Path
import re
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import macro_ff_refresh as M  # noqa: E402

ROOT = HERE.parents[1]
FOLDERS = sorted({p.parent for p in ROOT.glob("physical/die_plan/*/pgviews*/*/*.lef")})


@pytest.mark.skipif(not FOLDERS, reason="no pgviews in this checkout")
@pytest.mark.parametrize("folder", FOLDERS, ids=lambda p: p.name)
def test_every_view_library_has_the_lef_macro_as_its_cell(folder):
    macros = [m for lef in folder.glob("*.lef") for m in re.findall(r"^\s*MACRO\s+(\S+)", lef.read_text(), re.M)]
    for corner in ("tt", "ff"):
        libs = sorted(folder.glob(f"*_{corner}.lib*"))
        if libs:
            M.library_cells(libs, macros, corner=corner.upper())
