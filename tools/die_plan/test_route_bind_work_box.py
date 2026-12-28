"""WORKBOX-1222 (COORD; hd_spn 1bd3fd857837, "[ERROR DRT-1231] Pin PIN/clk_t33 does not have access point"): the check-only router
iteration is repeated with another work-box size (9, 11, then 15 cells, offset 0) ONLY when it stopped with DRT-1231 (a pin straddling
a box border with every access point on the other side).  That run keeps every limit of check_only (report count, open nets,
geometry equal, obstruction set), and the receipt and its saved log both name the size and the pin."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_bind as RB  # noqa: E402
from test_route_bind import odb, sha  # noqa: E402
from test_route_receipt_guard import CLEAN_DIGEST, CLEAN_LOG, OBS_MARK, digest_equal, rewrite  # noqa: E402,F401

E1231 = "[ERROR DRT-1231] Pin %s does not have access point\nError: check.tcl, 21 DRT-1231\n"
ANT = "[INFO ANT-0002] Found 0 net violations.\n[INFO ANT-0001] Found 0 pin violations.\nOT_ANT_NETS 0\n"


def router(fail=(), other=None, rpt="", lie=None, obstructions=0, seen=None):
    """fake image that READS check.tcl: the box size it runs is the one the script asks for (plain iteration = 7).
    fail = {size: pin} raises DRT-1231 there; other = an error text raised at size 7 instead; lie = size the log names"""
    fail = dict(fail)

    def run(cmd, log):
        work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
        tcl = (work / "check.tcl").read_text()
        step = [ln for ln in tcl.splitlines() if ln.startswith("drt::step_dr ")]
        off = int(step[0].split()[1]) if step else 7
        if step:                                              # what the real image needs for a single-step iteration
            assert "-single_step_dr" in tcl and "drt::step_end" in tcl and tcl.index("drt::step_dr") < tcl.index("drt::step_end")
            assert step[0].split()[2] == "0"                  # offset 0: a negative one aborts iteration 0, a positive one skips cells
        else:
            assert "-single_step_dr" not in tcl and "step_end" not in tcl
        if seen is not None:
            seen.append(dict(size=off, step=step[0] if step else None, tcl=tcl))
        head = "OT_OBSTRUCTIONS %d\nOT_HOOK_BLOCKAGES 0\n" % obstructions
        if other and off == 7:
            Path(log).write_text(head + other)
            return 1
        if off in fail:
            Path(log).write_text(head + E1231 % fail[off])
            return 1
        (work / "check.drc.rpt").write_text(rpt)
        (work / "after.odb").write_text("copy of the database")
        tag = [ln for ln in tcl.splitlines() if RB.BOX_TAG in ln]
        named = "" if not tag else "%s %d\n" % (RB.BOX_TAG, off if lie is None else lie)
        Path(log).write_text(head + CLEAN_LOG + ANT + named + "OT_CHECK_DONE\n")
        return 0
    return run


def db(tmp_path):
    return odb(tmp_path / "base" / "6_final.odb")


def test_a_check_that_runs_with_boxes_of_7_is_not_repeated_and_names_no_work_box(tmp_path, digest_equal):
    p, seen = db(tmp_path), []
    RB.check_only(p, "img", runner=router(seen=seen), mem=8)
    e = RB.receipts(p.parent)[0]
    assert [x["size"] for x in seen] == [7] and seen[0]["step"] is None
    assert "work_box" not in e and "work boxes" not in e["how"] and RB.fault(p.parent, e) is None


def test_drt_1231_repeats_the_check_with_boxes_of_9_cells_and_the_receipt_names_size_and_pin(tmp_path, digest_equal):
    p, seen = db(tmp_path), []
    RB.check_only(p, "img", runner=router(fail={7: "PIN/clk_t33"}, seen=seen), mem=8)
    e = RB.receipts(p.parent)[0]
    assert [x["size"] for x in seen] == [7, 9]
    assert seen[1]["step"] == "drt::step_dr 9 0 3 8 0 8 0.95 3 1"           # iteration 0 of a routed database, boxes of 9 cells
    assert e["work_box"] == dict(size=9, offset=0, step="9 0 3 8 0 8 0.95 3 1", reason="DRT-1231",
                                 tried=[dict(size=7, pin="PIN/clk_t33")])
    assert "work boxes of 9 cells after DRT-1231" in e["how"] and "size 7: pin PIN/clk_t33" in e["how"]
    assert e["drc"] == 0 and e["open_nets"] == 0 and e["antenna"] == 0 and e["odb_sha256"] == sha(p)
    assert RB.fault(p.parent, e) is None and RB.find_receipt(p.parent, None, sha(p)) is not None
    work = next(p.parent.glob("route_binding.*.check"))
    assert "DRT-1231" in (work / "check.size7.log").read_text()            # the stopped run stays as evidence


def test_a_second_pin_at_size_9_moves_on_to_size_11(tmp_path, digest_equal):
    p, seen = db(tmp_path), []
    RB.check_only(p, "img", runner=router(fail={7: "PIN/clk_t33", 9: "PIN/x_i[481]"}, seen=seen), mem=8)
    e = RB.receipts(p.parent)[0]
    assert [x["size"] for x in seen] == [7, 9, 11] and e["work_box"]["size"] == 11
    assert e["work_box"]["tried"] == [dict(size=7, pin="PIN/clk_t33"), dict(size=9, pin="PIN/x_i[481]")]
    assert RB.fault(p.parent, e) is None


def test_a_third_pin_at_size_11_moves_on_to_size_15(tmp_path, digest_equal):
    p, seen = db(tmp_path), []
    RB.check_only(p, "img", runner=router(fail={7: "PIN/a", 9: "PIN/b", 11: "PIN/c"}, seen=seen), mem=8)
    e = RB.receipts(p.parent)[0]
    assert [x["size"] for x in seen] == [7, 9, 11, 15] and e["work_box"]["size"] == 15
    assert e["work_box"]["step"] == "15 0 3 8 0 8 0.95 3 1" and RB.fault(p.parent, e) is None


def test_drt_1231_at_every_size_leaves_no_receipt(tmp_path, digest_equal):
    p, seen = db(tmp_path), []
    with pytest.raises(RuntimeError, match="DRT-1231 at every work-box size"):
        RB.check_only(p, "img", runner=router(fail={7: "PIN/a", 9: "PIN/b", 11: "PIN/c", 15: "PIN/d"}, seen=seen), mem=8)
    assert [x["size"] for x in seen] == [7, 9, 11, 15] and RB.receipts(p.parent) == []


@pytest.mark.parametrize("text", ["[ERROR DRT-0255] Maze Route cannot find path of net a in worker of routeBox (0 0) (1 1).\n",
                                  "[ERROR DRT-1232] Pin PIN/a is only accessible above the top routing layer M8.\n",
                                  "[ERROR ODB-0001] something else\n", "Killed\n"])
def test_any_other_router_error_is_not_retried(tmp_path, digest_equal, text):
    p, seen = db(tmp_path), []
    with pytest.raises(RuntimeError, match="did not run"):
        RB.check_only(p, "img", runner=router(other=text, seen=seen), mem=8)
    assert [x["size"] for x in seen] == [7] and RB.receipts(p.parent) == []


def test_the_size_9_run_counts_its_markers_like_the_plain_one(tmp_path, digest_equal):
    p = db(tmp_path)
    RB.check_only(p, "img", runner=router(fail={7: "PIN/clk_t33"}, rpt=OBS_MARK), mem=8)
    e = RB.receipts(p.parent)[0]
    assert e["drc"] == 1 and e["violations"] == 1 and e["work_box"]["size"] == 9      # a marker found by the size-9 run counts


def test_the_size_9_run_keeps_the_open_net_limit(tmp_path, monkeypatch):
    p = db(tmp_path)
    monkeypatch.setattr(RB.Session, "digest", lambda self, *a, **k: dict(CLEAN_DIGEST, opens=dict(open=1, unresolved=0)))
    with pytest.raises(ValueError, match="1 signal net"):
        RB.check_only(p, "img", runner=router(fail={7: "PIN/clk_t33"}), mem=8)
    assert RB.receipts(p.parent) == []


def test_the_size_9_run_keeps_the_geometry_limit(tmp_path, monkeypatch):
    p = db(tmp_path)
    monkeypatch.setattr(RB.Session, "digest", lambda self, *a, **k: dict(CLEAN_DIGEST, equal=False, difference="net a: 1 wire"))
    with pytest.raises(ValueError, match="changed the geometry"):
        RB.check_only(p, "img", runner=router(fail={7: "PIN/clk_t33"}), mem=8)
    assert RB.receipts(p.parent) == []


def test_the_size_9_run_keeps_the_obstruction_limit(tmp_path, digest_equal):
    p = db(tmp_path)
    with pytest.raises(RB.Refused, match="holds 3 obstruction"):
        RB.check_only(p, "img", runner=router(fail={7: "PIN/clk_t33"}, obstructions=3), mem=8)
    assert RB.receipts(p.parent) == []


def test_a_log_that_names_another_size_than_the_run_asked_for_is_no_result(tmp_path, digest_equal):
    p = db(tmp_path)
    with pytest.raises(RuntimeError, match="names work-box size 11, the run asked for 9"):
        RB.check_only(p, "img", runner=router(fail={7: "PIN/clk_t33"}, lie=11), mem=8)
    assert RB.receipts(p.parent) == []


def test_receipt_and_saved_log_must_name_the_same_size_and_pin(tmp_path, digest_equal):
    p = db(tmp_path)
    RB.check_only(p, "img", runner=router(fail={7: "PIN/clk_t33"}), mem=8)
    d = p.parent
    wb = RB.receipts(d)[0]["work_box"]
    for bad in (KeyError, dict(wb, size=11), dict(wb, size=7), dict(wb, offset=-2), dict(wb, tried=[]), dict(wb, reason="other"),
                dict(wb, tried=[dict(size=7)])):
        e = rewrite(d, work_box=bad)
        assert RB.fault(d, e)[0] == "work_box", bad                                   # a hidden or altered shift is not a receipt
        assert RB.find_receipt(d, None, sha(p)) is None
    assert RB.fault(d, rewrite(d, work_box=wb)) is None


def test_a_plain_receipt_cannot_claim_a_shift_its_log_does_not_show(tmp_path, digest_equal):
    p = db(tmp_path)
    RB.check_only(p, "img", runner=router(), mem=8)
    e = rewrite(p.parent, work_box=dict(size=9, offset=0, step="9 0 3 8 0 8 0.95 3 1", reason="DRT-1231",
                                        tried=[dict(size=7, pin="PIN/a")]))
    assert RB.fault(p.parent, e)[0] == "work_box"


def test_only_sizes_9_11_and_15_have_a_script():
    assert RB.BOX_SIZES == (9, 11, 15)
    for off in (0, 7, 8, 10, -2):
        with pytest.raises(ValueError):
            RB.check_tcl(off)
    plain, shifted = RB.check_tcl(), RB.check_tcl(11)
    assert "step_dr" not in plain and RB.BOX_TAG not in plain
    assert shifted.replace(" -single_step_dr", "").replace("drt::step_dr 11 0 3 8 0 8 0.95 3 1\ndrt::step_end\n", "") \
        .replace('puts "%s 11"\n' % RB.BOX_TAG, "") == plain                          # nothing else differs from the plain check
