"""SIGN-QC-HEAD-R2 12-17 (COORD): stage2_close's keep check compared FAIL vs PASS only, so it went blind once the base already read FAIL.
On hd_lep0N_w the new scanner read the clean base (router DRC 0) as 29,676 'M1 VDD vs <open>' shorts on 2 pairs, and pad ECOs that added
router DRC 46 and 15 real different-net shorts were KEPT.  The fixtures below are those records' shapes.  The contract: a step is never
kept when its router DRC or its different-net pair count rises above the base's, or a different-net overlap appears outside '<open>'."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage2_close as S2  # noqa: E402


def _rec(d, drc, verdict, shorts, pairs, sites, truncated=False):
    d.mkdir(parents=True, exist_ok=True)
    rep = d / "short_scan.json"
    rep.write_text(json.dumps({"shorts": shorts, "short_pairs": pairs, "sites": sites, "truncated": truncated}))
    (d / "signoff.json").write_text(json.dumps({
        "verdict": "NOT SIGNED",
        "checks": {"drc": {"verdict": "PASS" if drc == 0 else "FAIL", "count": drc},
                   "short_scan": {"verdict": verdict, "shorts": shorts, "short_pairs": pairs, "report_file": str(rep)}},
        "internal_hold": {"complete": True, "violators": 0}}))
    return d


OPEN = [{"cls": "net", "layer": "M1", "a": "VDD", "b": "<open>"}] * 2
REAL15 = [{"cls": "net", "layer": "M5", "a": "net70933", "b": "net78746"}] + \
         [{"cls": "net", "layer": "M2", "a": "u_rg1.g_txf.d\\[%d\\]" % i, "b": "net8%04d" % i} for i in range(14)]


def test_the_hd_lep0n_w_case_is_no_longer_kept(tmp_path):
    base = _rec(tmp_path / "so0", 0, "FAIL", 29676, 2, OPEN)          # clean base under the new scanner (open-only class)
    step = _rec(tmp_path / "i2", 46, "FAIL", 15, 15, REAL15)          # the kept i2_pads of 12-16
    assert S2.short_fail(step) and S2.short_fail(base)                  # both FAIL: the old check is blind here
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "router DRC rises 0 -> 46" in why


def test_more_short_pairs_alone_is_refused(tmp_path):
    base = _rec(tmp_path / "b", 3, "FAIL", 29676, 2, OPEN)
    step = _rec(tmp_path / "s", 3, "FAIL", 9, 9, REAL15[:9])
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "short pairs rise 2 -> 9" in why


def test_a_new_real_overlap_with_equal_counts_is_refused(tmp_path):
    base = _rec(tmp_path / "b", 0, "FAIL", 29676, 2, OPEN)
    step = _rec(tmp_path / "s", 0, "FAIL", 2, 2, OPEN[:1] + REAL15[:1])  # an <open> pair swapped for a real one: counts unchanged
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "new different-net overlap" in why and "net70933" in why


def test_no_regression_is_still_kept(tmp_path):
    base = _rec(tmp_path / "b", 19, "FAIL", 3, 3, REAL15[:3])
    same = _rec(tmp_path / "s", 19, "FAIL", 3, 3, REAL15[:3])
    better = _rec(tmp_path / "t", 14, "FAIL", 2, 2, REAL15[:2])
    assert S2.record_keep(True, "gain", base, same) == (True, "gain")
    assert S2.record_keep(True, "gain", base, better) == (True, "gain")
    clean_base = _rec(tmp_path / "cb", 0, "PASS", 0, 0, [])
    clean_step = _rec(tmp_path / "cs", 0, "PASS", 0, 0, [])
    assert S2.record_keep(True, "gain", clean_base, clean_step) == (True, "gain")


def test_a_truncated_report_does_not_invent_new_overlaps(tmp_path):
    base = _rec(tmp_path / "b", 0, "FAIL", 29676, 2, OPEN, truncated=True)
    step = _rec(tmp_path / "s", 0, "FAIL", 2, 2, REAL15[:2], truncated=True)
    assert S2.physical_counts(step)["real"] is None                      # unknown, not empty
    assert S2.record_keep(True, "gain", base, step) == (True, "gain")    # counts equal, overlap set unknown: not refused on a guess


def test_no_gain_stays_no_gain(tmp_path):
    base = _rec(tmp_path / "b", 0, "PASS", 0, 0, [])
    step = _rec(tmp_path / "s", 0, "PASS", 0, 0, [])
    assert S2.record_keep(False, "no gain", base, step) == (False, "no gain")


def test_the_old_checks_are_kept_in_order(tmp_path):
    base = _rec(tmp_path / "b", 0, "PASS", 0, 0, [])
    step = _rec(tmp_path / "s", 0, "FAIL", 4, 4, REAL15[:4])
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "4 shorts (short scan FAIL)" in why                # the PASS -> FAIL case still reads the old way


def test_the_open_class_alone_never_refuses_a_step(tmp_path):
    """'<open>' overlaps are a scanner class under review (STACK-TOOLS): a step whose only change is in that class is not refused"""
    base = _rec(tmp_path / "b", 0, "FAIL", 29676, 2, OPEN)
    step = _rec(tmp_path / "s", 0, "FAIL", 29501, 2, [{"cls": "net", "layer": "M2", "a": "VSS", "b": "<open>"}] * 2)
    assert S2.record_keep(True, "gain", base, step) == (True, "gain")
