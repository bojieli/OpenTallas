"""DLY-SPREAD-REGION 12-25 (KV-PV): the cells a place_regions fence holds are anchors of dly_spread.tcl.  A chain with a hop latch is
re-placed at every kit (segment form), so without this its registers and latches left the box global placement had put them in.
Needs docker + openroad/orfs:asap7lock (skipped otherwise)."""
import re
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_dly_spread as T  # noqa: E402

pytestmark = pytest.mark.skipif(not shutil.which("docker"), reason="no docker")
SRC = (HERE / "dly_spread.tcl").read_text()
CLAUSE = "[ds_fenced $i]"
MEMBER = r"""
set rg [odb::dbRegion_create $blk ot_region_mid]
odb::dbBox_create $rg [expr {2300*$u}] [expr {200*$u}] [expr {2480*$u}] [expr {400*$u}]
set gr [odb::dbGroup_create $rg ot_region_mid_grp]
foreach i [$blk getInsts] { if {[regexp {@RE@} [string map {\\ {}} [$i getName]]]} { $gr addInst $i } }
"""
FF_RE = r"u_pd9_x_t_5_sg[0-2]"
LK_RE = r"u_fl_pd9_x_t_5_sg[12]"


def run(tmp_path, extra="", src=None):
    """{instance: (x, y)} and the log of dly_spread on the 3 x 3 stage chain with two latches, all at x 2450 after placement"""
    tcl = T.TCL_SEG.replace("source /w/dly_spread.tcl", extra + "\nsource /w/dut.tcl")
    (tmp_path / "dut.tcl").write_text(SRC if src is None else src)
    shutil.copy(HERE / "place_regions_release.tcl", tmp_path)
    tmp_path.chmod(0o777)
    out = T._run_seg(tcl, tmp_path)
    pos = {m.group(1): (float(m.group(2)), float(m.group(3))) for m in re.finditer(r"POS (\S+) ([0-9.]+) ([0-9.]+)", out)}
    assert len(pos) == 13, out[-3000:]
    return pos, out


def dut(pos, pat):
    return {n: xy for n, xy in pos.items() if re.search(pat, n)}


def inbox(xy):
    return 2300 <= xy[0] <= 2480 and 200 <= xy[1] <= 400


def without_clause():
    assert SRC.count(CLAUSE) == 1
    return SRC.replace(CLAUSE, "0")


def test_members_of_a_fence_stay_in_their_box(tmp_path):
    pos, out = run(tmp_path, MEMBER.replace("@RE@", f"{FF_RE}|{LK_RE}"))
    mine = dut(pos, f"{FF_RE}|{LK_RE}")
    assert len(mine) == 11 and all(abs(x - 2450) < 1 for x, _ in mine.values()), mine
    assert "fail 0" in out and "OT_DLY_SPREAD FENCED 11 " in out


def test_red_control_without_the_clause_they_leave_it(tmp_path):
    pos, _ = run(tmp_path, MEMBER.replace("@RE@", f"{FF_RE}|{LK_RE}"), without_clause())
    assert sum(not inbox(xy) for xy in dut(pos, FF_RE).values()) == 9
    assert sum(not inbox(xy) for xy in dut(pos, LK_RE).values()) == 2


def test_only_the_members_are_anchors(tmp_path):
    """the middle section is fenced: it stays, the sections before and behind it are spread up to it"""
    pos, _ = run(tmp_path, MEMBER.replace("@RE@", r"u_pd9_x_t_5_sg1[.]"))
    assert all(abs(x - 2450) < 1 for x, _ in dut(pos, r"u_pd9_x_t_5_sg1[.]").values())
    head = sorted(x for x, _ in dut(pos, r"u_pd9_x_t_5_sg0[.]").values())
    assert 100 < head[0] and head[-1] < 2300, head


def test_no_fence_gives_the_places_and_the_log_of_the_old_rule(tmp_path):
    """no region at all, a soft region released before (the kit's order), a group without a region"""
    (tmp_path / "old").mkdir()
    old, old_log = run(tmp_path / "old", src=without_clause())
    soft = MEMBER.replace("@RE@", FF_RE) + 'set ::ot_place_regions {{mid {x} 0.6 {} {} {} soft}}\nsource /w/place_regions_release.tcl\n'
    group = 'set gr [odb::dbGroup_create $blk ot_plain_grp]\nforeach i [$blk getInsts] { $gr addInst $i }\n'
    for name, extra in (("none", ""), ("soft", soft), ("group", group)):
        (tmp_path / name).mkdir()
        new, log = run(tmp_path / name, extra)
        assert new == old, name
        keep = lambda t: [ln for ln in t.splitlines() if ln.startswith("OT_DLY_SPREAD")]  # noqa: E731
        assert keep(log) == keep(old_log) and keep(log), name
    assert (sorted(x for x, _ in dut(old, FF_RE).values())[0]) < 800


def test_the_release_hook_drops_soft_regions_before_the_spread():
    """dly_spread is appended to face_flops_release.tcl, whose own text releases the soft regions"""
    assert "place_regions_release.tcl" in (HERE / "face_flops_release.tcl").read_text()
    assert 'hook.write_text(hook.read_text() + "\\n" + DLY_SPREAD_HOOK + "\\n")' in (HERE / "gen_phys.py").read_text()
