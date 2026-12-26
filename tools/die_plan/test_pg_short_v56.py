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
  odb::dbBox_create $v $::m5 -[d 60] -[d 200] [d 60] [d 200]; odb::dbBox_create $v $::m6 -[d 60] -[d 144] [d 60] [d 144]
  odb::dbBox_create $v $::v5 -[d [expr {{$cw / 2}}]] -[d [expr {{$ch / 2}}]] [d [expr {{$cw / 2}}]] [d [expr {{$ch / 2}}]]; return $v }}
set vf [mkvia $b full 24 288]; set vs [mkvia $b short 24 32]
set nf {nfull}
for {{set k 0}} {{$k <= $nf}} {{incr k}} {{ set y [expr {{1000 + 4320 * $k}}]; odb::dbSBox_create $sw $m6 0 [d [expr {{$y - 144}}]] [d 5000] [d [expr {{$y + 144}}]] STRIPE
  if {{$k > 0}} {{ odb::dbSBox_create $sw $vf [d 2000] [d $y] STRIPE; odb::dbSBox_create $sw $vf [d 2000] [d $y] STRIPE }} }}
odb::dbSBox_create $sw $m5 [d 1940] [d 1000] [d 2060] [d [expr {{1500 + 4320 * $nf}}]] STRIPE
odb::dbSBox_create $sw $vs [d 2000] [d 1040] STRIPE; odb::dbSBox_create $sw $vs [d 2000] [d 1040] STRIPE
proc nv {{}} {{ set f 0; set s 0; foreach x [$::sw getWires] {{ if {{[$x isVia]}} {{ if {{[[$x getBlockVia] getName] eq "short"}} {{ incr s }} else {{ incr f }} }} }}; return "$f $s" }}
puts "BEFORE [nv]"
source /s/pg_short_v56.tcl
puts "AFTER [nv]"
"""


@pytest.mark.parametrize("nfull,left", [(4, 0), (3, 2)])
def test_tcl_on_a_small_grid(tmp_path, nfull, left):
    if not shutil.which("docker") or subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode:
        pytest.skip("no docker or no asap7 image")
    (tmp_path / "t.tcl").write_text(GRID.format(lef=PLAT, nfull=nfull))
    r = subprocess.run(["docker", "run", "--rm", "--network", "none", "--memory", "2g", "-v", f"{HERE}:/s:ro", "-v", f"{tmp_path}:/t:ro", IMAGE,
                        ORD, "-no_init", "-exit", "/t/t.tcl"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    o = r.stdout + r.stderr
    assert f"BEFORE {2 * nfull} 2" in o, o[-1500:]
    # each place counts once: 3 full vias stored twice are 3, not 6, so the short via stays there
    assert f"AFTER {2 * nfull} {left}" in o, o[-1500:]
    assert ("KEPT VDD" in o) is (left > 0)
