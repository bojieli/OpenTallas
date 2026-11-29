"""TOOL-REGDUP N3 kit hook (gen_phys.regdup_cfg, OT_REGDUP=1): opt-in PRE_CTS register duplication."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys as G  # noqa: E402


def test_on_by_default_and_opt_out_keeps_kit_byte_identical():
    cfg, hook = G.regdup_cfg({}, env={})                       # COORD 506f8ff: default ON for every kit the wave builds
    assert cfg == ["export OT_REGDUP = 1"] and "source /work/regdup.tcl" in hook
    assert G.regdup_cfg({}, env={"OT_REGDUP": "0"}) == ([], "")
    assert G.regdup_cfg({"regdup": False}, env={"OT_REGDUP": "1"}) == ([], "")   # plan false wins over the env


def test_env_and_plan_turn_it_on():
    cfg, hook = G.regdup_cfg({}, env={"OT_REGDUP": "1"})
    assert cfg == ["export OT_REGDUP = 1"]
    assert "source /work/regdup.tcl" in hook and "RD_PRECTS) 1" in hook and "RD_INKIT) 1" in hook and "RD_AUTO) 1" in hook
    cfg, hook = G.regdup_cfg({"regdup": {"cap": 16, "radius_um": 100, "fanout": 48, "bbox_um": 250}}, env={})
    assert cfg == ["export OT_REGDUP = 1", "export RD_CAP = 16", "export RD_RADIUS = 100", "export RD_FANOUT = 48",
                   "export RD_BBOX_UM = 250"]


def test_inkit_mode_neither_measures_nor_exits():
    rd = (HERE / "regdup.tcl").read_text()
    i = rd.index('if {[rd_env RD_INKIT 0] eq "1"} {')
    inkit, rest = rd[i:].split("} else {", 1)
    assert "exit 0" not in inkit and "ot_tt_wns" not in inkit and "write_db" not in inkit
    assert "ot_tt_wns measure" in rest and "exit 0" in rest


def test_hook_runs_before_clock_taps_in_pre_cts():
    src = (HERE / "gen_phys.py").read_text()
    line = next(l for l in src.splitlines() if '(kd / "pre_cts.tcl").write_text(hc_hook + rd_hook' in l)
    assert line.index("rd_hook") < line.index("clock_phase_tcl")
    assert "OT_REGDUP" in (HERE / "kit_flags.py").read_text()
