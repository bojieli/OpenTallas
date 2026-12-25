"""TOOL-REGDUP N3 kit hook (gen_phys.regdup_cfg, OT_REGDUP=1): opt-in PRE_CTS register duplication."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys as G  # noqa: E402


def test_on_by_default_and_opt_out_keeps_kit_byte_identical():
    assert G.regdup_cfg({}, env={}) == ([], "")                  # OWNER 11-29: opt-in only
    cfg, hook = G.regdup_cfg({}, env={"OT_REGDUP": "1"})
    assert cfg == ["export OT_REGDUP = 1"] and "source /work/regdup.tcl" in hook
    assert G.regdup_cfg({"regdup": True}, env={})[0] == ["export OT_REGDUP = 1"]   # a plan row still applies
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


def test_merge_record_escapes_bus_bit_names(tmp_path):
    """run regdup.tcl's rd_js in tclsh on an odb bus-bit name and parse the result as JSON"""
    import json
    import shutil
    import subprocess
    import pytest
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    rd = (HERE / "regdup.tcl").read_text()
    proc = next(l for l in rd.splitlines() if l.startswith("proc rd_js "))
    f = tmp_path / "t.tcl"
    name = "u/r\\[0\\]$_DFF_P_"
    f.write_text(proc + "\nputs [rd_js {" + name + "}]\n")
    out = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, check=True).stdout.strip()
    assert json.loads('"' + out + '"') == name


def test_every_trial_repairs_its_inputs_and_is_undone_when_worse():
    """C-REGDUP-INPUT-UNBUFFERED (hd_serdes, CTS setup -45 -> -547 ps): clones loaded unbuffered input nets."""
    import re
    rd = (HERE / "regdup.tcl").read_text()
    loop = rd[rd.index("foreach f $rd_sel {"):]
    assert loop.index("drives async set / reset pins") < loop.index("dbDatabase_beginEco")
    assert loop.index("dbDatabase_beginEco") < loop.index("odb::dbInst_destroy $b")
    assert loop.index("foreach nn [rd_in_nets $f] { lappend fix") < loop.index("rd_repair_nets") < loop.index("rd_worse $before $after")
    assert loop.index("rd_worse $before $after") < loop.index("lappend rd_records")
    body = loop[loop.index("dbDatabase_beginEco"):loop.index("odb::dbDatabase_endEco $rd_block\n  puts [format \"REGDUP ACCEPT")]
    assert body.count("rd_undo") == 3                     # port refusal, under-threshold skip, rejection
    refuse = next(l for l in rd.splitlines() if l.startswith("set rd_refuse "))
    pat = refuse[refuse.index("{(") + 1:refuse.rindex("}]")]
    assert re.search(pat, r"u_phy.u_link.rs_r\[1\]$_DFF_PN0_") and not re.search(pat, r"u_core.users_r\[1\]$_DFF_P_")


def test_plan_schema_accepts_the_regdup_key():
    """gen phys refused partition_types.<t>.regdup as an unknown key (HEAD-EAST-R5 11-29 08:09), so no plan could tune it."""
    import schema as S
    s = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["regdup"]
    assert set(s["properties"]) == set(G.REGDUP_KEYS)
    for ok in (False, True, {"fanout": 16, "bbox_um": 150, "cap": 24, "radius_um": 120, "refuse_re": "^x"}):
        errs = []
        S._check(ok, s, "regdup", errs)
        assert not errs, errs
    for bad in ({"fanouts": 16}, {"cap": "24"}, "off"):
        errs = []
        S._check(bad, s, "regdup", errs)
        assert errs, bad
