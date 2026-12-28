"""Exercise the Tcl picker on frozen metal and the opt-in path from stage 2."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as eco  # noqa: E402
import stage2_close as stage  # noqa: E402


def test_guarded_pad_uses_nearest_clean_site():
    src = (HERE / "post_route_drv/hold_eco_internal_insert.tcl").read_text()
    # Run the production selector without an OpenROAD dependency. The first
    # site crosses a bin boundary. The next only touches the wire on its edge.
    program = src[:src.index("proc ot_hei_run")] + """
proc choose {guard current selected} {
    set rows {{10 90 130 R0 20}}
    set mw 20; set mh 10; set dbu 100; set n 1; set rejects 0; set occ {}
    set bincap 0; set binc [dict create]; set binmax 0; set bindbu 1000
    set m2 [dict create 1,0 {{104 19 110 22 frozen} {110 20 130 22 clock}}]
    set chosen [ot_hei_choose 100 10 20 1]
    puts [list $chosen $rejects]
}
choose 0 target {}
choose 1 target {}
choose 1 frozen {}
choose 1 target {frozen 1}
"""
    result = subprocess.run(["tclsh"], text=True, input=program, capture_output=True, check=True)
    assert not result.stderr
    assert result.stdout.splitlines() == [
        "{{90 10 R0}} 0", "{{110 10 R0}} 1", "{{90 10 R0}} 0", "{{90 10 R0}} 0"]


def test_only_standard_hb4_gets_opt_in(monkeypatch, tmp_path):
    assert eco.drv_tcl() == eco.DRV
    assert "avoid_frozen_m2" not in eco.drv_tcl(20)
    driver = eco.drv_tcl(20, avoid_frozen_m2=True)
    assert driver.index("set ::ot_hei_avoid_frozen_m2 1") < driver.index("source /ro/hold_eco_internal_insert.tcl")
    commands = []
    monkeypatch.setattr(stage, "sh", lambda cmd, log: commands.append(cmd) or 0)
    for enabled, custom in [(False, None), (True, None), (True, "custom.tcl")]:
        monkeypatch.setattr(stage, "HEI_AVOID_FROZEN_M2", enabled)
        stage.eco_once(".", ".", "unit", ".", tmp_path, 1, "plan", insert_tcl=custom)
    assert ["--avoid-frozen-m2" in cmd for cmd in commands] == [False, True, False]
    assert commands[1][commands[1].index("--slot-radius-um") + 1] == 20
