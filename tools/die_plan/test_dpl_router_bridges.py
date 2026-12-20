"""Generation and Tcl-level tests of the XG router fence hook."""
from pathlib import Path
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dpl_unstick as unstick  # noqa: E402


def test_explicit_kit_only(tmp_path, monkeypatch):
    config = "export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer\n"
    for key in ("OT_DPL_SPREAD", "OT_DPL_ROW_SEED", "OT_DPL_RELEASE_ROUTER_BRIDGES"):
        monkeypatch.delenv(key, raising=False)
    for name in ("other", "target", "plain", "incompatible"):
        kit = tmp_path / name
        kit.mkdir()
        (kit / "config.mk").write_text(config)
    ordinary = (HERE / unstick.TCL).read_bytes()
    assert unstick.install(tmp_path / "plain")
    assert (tmp_path / "plain" / unstick.TCL).read_bytes() == ordinary
    monkeypatch.setenv("OT_DPL_RELEASE_ROUTER_BRIDGES", "target")
    assert unstick.install(tmp_path / "other")
    assert (tmp_path / "other" / unstick.TCL).read_bytes() == ordinary
    target = tmp_path / "target"
    assert unstick.install(target) and unstick.install(target)
    assert (target / unstick.TCL).read_bytes() == ordinary + b"\n" + (HERE / "dpl_router_bridges.tcl").read_bytes()
    monkeypatch.delenv("OT_DPL_RELEASE_ROUTER_BRIDGES")
    with pytest.raises(ValueError, match="fresh"):
        unstick.install(target)
    monkeypatch.setenv("OT_DPL_RELEASE_ROUTER_BRIDGES", "plain")
    with pytest.raises(ValueError, match="fresh"):
        unstick.install(tmp_path / "plain")
    monkeypatch.setenv("OT_DPL_RELEASE_ROUTER_BRIDGES", "incompatible")
    monkeypatch.setenv("OT_DPL_SPREAD", "1")
    with pytest.raises(ValueError):
        unstick.install(tmp_path / "incompatible")


# Minimal OpenDB model in Tcl. Unexpected object methods abort the interpreter.
MODEL = r"""
namespace eval ord {proc get_db_block {} {return block}}
set released {}
proc obj {name args} {
    global values
    foreach {k v} $args {set values($name,$k) $v}
    interp alias {} $name {} dispatch $name
}
proc dispatch {name method args} {
    global values released
    if {$name eq "group" && $method eq "removeInst"} {
        lappend released [lindex $args 0]
        set values([lindex $args 0],getGroup) NULL
        return
    }
    return $values($name,$method)
}
obj block findGroup group getDbUnitsPerMicron 1000
obj group getRegion region getInsts cell
obj region getBoundaries box
obj box xMin 100000 yMin 100000 xMax 200000 yMax 200000
obj master isBlock 0 getName INVx1_ASAP7_75t_R
obj cell getId 1 getName inv isFixed 0 isPlaced 1 getMaster master getGroup group \
    getLocation {250000 120000} getITerms {a y vdd}
obj vdd getSigType POWER
obj left getId 2 getGroup NULL isPlaced 1 getMaster master getLocation {250100 119000}
obj right getId 3 getGroup NULL isPlaced 1 getMaster master getLocation {250100 121000}
obj a getInst cell getSigType SIGNAL getNet ni getIoType INPUT
obj y getInst cell getSigType SIGNAL getNet no getIoType OUTPUT
obj driver getInst left getIoType OUTPUT
obj sink getInst right getIoType INPUT
obj ni getSigType SIGNAL getITermCount 2 getBTerms {} getITerms {driver a}
obj no getSigType SIGNAL getITermCount 2 getBTerms {} getITerms {y sink}
"""


@pytest.mark.parametrize("change,expected", [
    ("", "cell"), ("master,getName BUFx8_ASAP7_75t_L", "cell"),
    ("master,getName ANDx2", ""), ("cell,isFixed 1", ""), ("cell,isPlaced 0", ""),
    ("cell,getLocation {249999 120000}", ""), ("right,getLocation {100000 220000}", ""),
    ("no,getITermCount 3", ""), ("ni,getBTerms port", ""), ("left,getGroup group", ""),
    ("left,isPlaced 0", ""), ("ni,getSigType CLOCK", ""), ("a,getNet NULL", ""),
    ("right,getId 2", ""), ("sink,getIoType OUTPUT", ""), ("y,getSigType CLOCK", ""),
])
def test_fence_predicate(tmp_path, change, expected):
    script = tmp_path / "probe.tcl"
    command = "set values(%s) %s" % tuple(change.split(" ", 1)) if change else ""
    script.write_text(MODEL + command + "\nsource dpl_router_bridges.tcl\nputs result=$released\n")
    result = subprocess.run(["tclsh", str(script)], cwd=HERE, check=True, text=True, capture_output=True)
    assert result.stdout.splitlines()[-1] == "result=" + expected
