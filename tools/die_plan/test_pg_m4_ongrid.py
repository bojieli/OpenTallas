"""The supply grid's M4 via pads go on the routing track (add_pdn_connect -ongrid {M4}).

pdngen centres them on the standard-cell rail; off track they sit 42 nm in y from a signal end, past the router's M4 end-of-line
reach (40 nm) and inside the deck's (48 nm): M4.S.3."""
import re
from pathlib import Path

import clock_island_pg
import gen_phys
import stack13

HERE = Path(__file__).resolve().parent


def m2m5(text):
    return [l for l in text.splitlines() if "add_pdn_connect" in l and "{M2 M5}" in l]


def test_partition_pdn_keeps_m4_on_track_and_still_gets_the_v4_bar():
    lines = m2m5(gen_phys.PDN)
    assert lines and all("-ongrid {M4}" in l for l in lines)
    out = m2m5(stack13.pg_v4_bar(gen_phys.PDN.replace("{{", "{").replace("}}", "}")))
    assert out and all("-ongrid {M4}" in l and "-fixed_vias {%s}" % stack13.PG_V4_BAR in l for l in out)


def test_island_and_strip_pdn_keep_m4_on_track():
    for src in ("clock_island_pg.py", "regstrip/ot_regstrip.py"):
        s = (HERE / src).read_text()
        assert "-ongrid {M4}" in s, src


def test_no_emitter_connects_across_m4_without_ongrid():
    tools = HERE.parent
    files = [*tools.glob("chip_assembly/tcl/*.tcl"), tools / "ref_tile" / "ref_tile.py", tools / "w18" / "elem_grid.py"]
    files = [f for f in files if f.is_file()]
    bad = [f.name for f in files if re.search(r"-layers \{M2 (M5|M7)\}(?! -ongrid \{M4\})", f.read_text())]
    assert files and not bad, bad
