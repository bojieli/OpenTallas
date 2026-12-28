"""PG-SHORT-V56: the generator option and, where docker and the asap7 image exist, the Tcl step on a small grid."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
IMAGE = "openroad/orfs:asap7lock"
ORD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
PLAT = "/OpenROAD-flow-scripts/flow/platforms/asap7/lef/"


def test_option_default_off(monkeypatch):
    import gen_phys
    monkeypatch.delenv("OT_PG_SHORT_V56", raising=False)
    assert gen_phys.pg_short_v56_on() is False
    monkeypatch.setenv("OT_PG_SHORT_V56", "0")
    assert gen_phys.pg_short_v56_on() is False
    monkeypatch.setenv("OT_PG_SHORT_V56", "drop")
    assert gen_phys.pg_short_v56_on() is True
    monkeypatch.setenv("OT_PG_SHORT_V56", "yes")
    with pytest.raises(SystemExit):
        gen_phys.pg_short_v56_on()


def test_step_runs_before_the_checks():
    s = (HERE / "gen_phys.py").read_text()
    a = s.index('post_pdn.append("/work/pg_short_v56.tcl")')
    assert a < s.index('post_pdn.append("/work/pg_pin_check_hook.tcl")') < s.index('post_pdn.append("/work/pg_rail_check_hook.tcl")')
    assert a > s.index('post_pdn.append("/work/pg_core_m6_clear.tcl")')


# one VDD M5 strap (120 nm) over NFULL M6 straps (288 nm) with full vias, and an end inside one more M6 strap with a 32 nm via, stored twice
GRID = """
read_lef {lef}asap7_tech_1x_201209.lef
set tech [ord::get_db_tech]; set db [ord::get_db]
set chip [odb::dbChip_create $db $tech]; set b [odb::dbBlock_create $chip t]
$b setDieArea [odb::Rect x 0 0 20000 80000]
set u [$tech getDbUnitsPerMicron]; proc d {{nm}} {{ expr {{int(round($nm * $::u / 1000.0))}} }}
set net [odb::dbNet_create $b VDD]; $net setSigType POWER; $net setSpecial
set sw [odb::dbSWire_create $net ROUTED]; set m5 [$tech findLayer M5]; set m6 [$tech findLayer M6]; set v5 [$tech findLayer V5]
proc mkvia {{b name cw ch}} {{
  set v [odb::dbVia_create $b $name]
  odb::dbBox_create $v $::m5 -[d 60] -[d 144] [d 60] [d 144]; odb::dbBox_create $v $::m6 -[d 60] -[d 144] [d 60] [d 144]
  odb::dbBox_create $v $::v5 -[d [expr {{$cw / 2}}]] -[d [expr {{$ch / 2}}]] [d [expr {{$cw / 2}}]] [d [expr {{$ch / 2}}]]; return $v }}
set vf [mkvia $b full 24 288]; set vs [mkvia $b short 24 32]
set nf {nfull}
for {{set k 0}} {{$k <= $nf}} {{incr k}} {{ set y [expr {{1000 + 4320 * $k}}]; odb::dbSBox_create $sw $m6 0 [d [expr {{$y - 144}}]] [d 5000] [d [expr {{$y + 144}}]] STRIPE
  if {{$k > 0}} {{ odb::dbSBox_create $sw $vf [d 2000] [d $y] STRIPE; odb::dbSBox_create $sw $vf [d 2000] [d $y] STRIPE }} }}
odb::dbSBox_create $sw $m5 [d 1940] [d 1000] [d 2060] [d [expr {{1500 + 4320 * $nf}}]] STRIPE
odb::dbSBox_create $sw $vs [d 2000] [d 1040] STRIPE; odb::dbSBox_create $sw $vs [d 2000] [d 1040] STRIPE
proc nv {{}} {{ set f 0; set s 0; foreach x [$::sw getWires] {{ if {{[$x isVia]}} {{ if {{[[$x getBlockVia] getName] eq "short"}} {{ incr s }} elseif {{[[$x getBlockVia] getName] eq "full"}} {{ incr f }} }} }}; return "$f $s" }}
{extra}
puts "BEFORE [nv]"
source /s/pg_short_v56.tcl
puts "AFTER [nv]"
"""


@pytest.mark.parametrize("nfull,left", [(4, 0), (3, 2)])
def test_tcl_on_a_small_grid(tmp_path, nfull, left):
    o = run_grid(tmp_path, nfull, "")
    assert f"BEFORE {2 * nfull} 2" in o, o[-1500:]
    # each place counts once: 3 full vias stored twice are 3, not 6, so the short via stays there
    assert f"AFTER {2 * nfull} {left}" in o, o[-1500:]
    assert ("KEPT VDD" in o) is (left > 0)


# a V4 row between the narrow via and the first full via; in the second case a foreign M5 strap lies 60 nm beside the needed M5 extension
ROWT = """set vr [odb::dbVia_create $b row]
odb::dbBox_create $vr [$tech findLayer M4] -[d 60] -[d 12] [d 60] [d 12]; odb::dbBox_create $vr $m5 -[d 72] -[d 24] [d 72] [d 24]
odb::dbBox_create $vr [$tech findLayer V4] -[d 60] -[d 12] [d 60] [d 12]
odb::dbSBox_create $sw $vr [d 2000] [d {y}] STRIPE
"""
ROW = ROWT.replace("{y}", "3000")          # 2.3 um from the next full via: about 0.6 mV more without the narrow via
CLOSE = ROWT.replace("{y}", "5100")        # 0.2 um: below both limits
NEAR = """set n2 [odb::dbNet_create $b VSS]; $n2 setSigType GROUND; $n2 setSpecial
odb::dbSBox_create [odb::dbSWire_create $n2 ROUTED] $m5 [d 2120] [d 400] [d 2240] [d 900] STRIPE
"""
# a block over the place, mirrored (MX): its M5 obstruction lies on the extension only when the mirroring is applied, or only when it is not
BLOCK = """set lib [odb::dbLib_create $db l $tech]; set m [odb::dbMaster_create $lib blk]; $m setType BLOCK; $m setWidth [d 1000]; $m setHeight [d 1000]
odb::dbBox_create $m $m5 [d 400] [d {lo}] [d 600] [d {hi}]; $m setFrozen
set i [odb::dbInst_create $b $m u]; $i setOrient MX; $i setLocation [d 1500] [d 200]; $i setPlacementStatus PLACED
"""


@pytest.mark.parametrize("extra,after,word", [
    (ROW, "AFTER 9 0", "REPLACED VDD"), (ROW + NEAR, "AFTER 8 2", "KEPT VDD"),
    (CLOSE + NEAR, "AFTER 8 0", "REMOVED VDD"), (CLOSE, "AFTER 9 0", "REPLACED VDD"),
    (ROW + BLOCK.format(lo=100, hi=300), "AFTER 8 2", "KEPT VDD"), (ROW + BLOCK.format(lo=600, hi=900), "AFTER 9 0", "REPLACED VDD")])
def test_row_past_the_last_full_via(tmp_path, extra, after, word):
    o = run_grid(tmp_path, 4, extra)
    assert "BEFORE 8 2" in o and after in o and word in o, o[-1500:]


def test_two_straps_on_one_x(tmp_path):
    """The full vias of a second strap of the same net behind the first one don't count for the first."""
    second = """for {set k 0} {$k < 9} {incr k} { set y [expr {30000 + 4320 * $k}]; odb::dbSBox_create $sw $m6 0 [d [expr {$y - 144}]] [d 5000] [d [expr {$y + 144}]] STRIPE
  odb::dbSBox_create $sw $vf [d 2000] [d $y] STRIPE }
odb::dbSBox_create $sw $m5 [d 1940] [d 29000] [d 2060] [d 66000] STRIPE
"""
    o = run_grid(tmp_path, 3, second)
    assert "BEFORE 15 2" in o and "AFTER 15 2" in o and "KEPT VDD" in o, o[-1500:]


def test_no_m6_under_a_v5_stops(tmp_path):
    o = run_grid(tmp_path, 4, "odb::dbSBox_create $sw $vf [d 2000] [d 70000] STRIPE\n")
    assert "no M6 strap under a V5" in o and "AFTER" not in o, o[-1500:]


def run_grid(tmp_path, nfull, extra):
    if not shutil.which("docker") or subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode:
        pytest.skip("no docker or no asap7 image")
    (tmp_path / "t.tcl").write_text(GRID.format(lef=PLAT, nfull=nfull, extra=extra))
    r = subprocess.run(["docker", "run", "--rm", "--network", "none", "--memory", "2g", "-v", f"{HERE}:/s:ro", "-v", f"{tmp_path}:/t:ro", IMAGE,
                        ORD, "-no_init", "-exit", "/t/t.tcl"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    return r.stdout + r.stderr
