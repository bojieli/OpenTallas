"""PLACE-REGION members bound through a dbGroup are frozen by the stage balancer (SVC2 12-05)."""
import pathlib
import re
import shutil
import subprocess

import pytest

HERE = pathlib.Path(__file__).resolve().parent
TCL = (HERE / "stage_balance.tcl").read_text()


def proc_text():
    return re.search(r"^proc sb_in_region \{i\} \{.*?^\}$", TCL, re.M | re.S).group(0)


def test_freeze_rule_uses_group_aware_test():
    assert "[sb_in_region $i]" in TCL
    assert "[$i getRegion] ne \"NULL\" || [dict exists $frz" not in TCL


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
@pytest.mark.parametrize("region,group,group_region,want", [
    ("NULL", "NULL", "NULL", 0), ("r", "NULL", "NULL", 1), ("NULL", "g", "r", 1), ("NULL", "g", "NULL", 0)])
def test_sb_in_region(tmp_path, region, group, group_region, want):
    f = tmp_path / "t.tcl"
    f.write_text(proc_text() + """
proc i {m} { if {$m eq "getRegion"} { return %s }; return %s }
proc g {m} { return %s }
puts [sb_in_region i]
""" % (region, group, group_region))
    r = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, check=True)
    assert r.stdout.strip() == str(want)
