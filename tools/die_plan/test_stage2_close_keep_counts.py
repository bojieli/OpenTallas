"""SIGN-QC-HEAD-R2 12-17 (COORD): stage2_close's keep check compared FAIL vs PASS only, so it went blind once the base already read FAIL.
On hd_lep0N_w the new scanner read the clean base (router DRC 0) as 29,676 'M1 VDD vs <open>' shorts on 2 pairs, and pad ECOs that added
router DRC 46 and 15 real different-net shorts were KEPT.  The fixtures are those records' shapes: the base report is TRUNCATED (the
scanner runs --max-list 200), so only the scanner's uncapped pairs_full list can say what is new.
Contract: a step is never kept when its router DRC is not bound to its own database or rises above the base's, or when it adds a
different-net pair outside the '<open>' class; and when that cannot be shown (no complete pair list on either side), it is not kept."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import odb_short_scan as O  # noqa: E402
import stage2_close as S2  # noqa: E402

JUDGE_PAIRS = None


def _rec(d, drc, verdict, pairs_full, binding="BOUND-RECEIPT", shorts=None, truncated=None, with_full=True, report=True):
    """a sign-off record dir: checks.drc (count + binding) and checks.short_scan pointing at a scanner report"""
    d.mkdir(parents=True, exist_ok=True)
    sites = [{"cls": "net", "layer": p[0], "a": p[1], "b": p[2]} for p in pairs_full][:200]
    n = shorts if shorts is not None else len(pairs_full)
    rep = {"shorts": n, "short_pairs": len(pairs_full), "sites": sites, "truncated": n > 200 if truncated is None else truncated}
    if with_full:
        rep["pairs_full"] = [list(p) for p in pairs_full]
    if report:
        (d / "short_scan.json").write_text(json.dumps(rep))
    (d / "signoff.json").write_text(json.dumps({
        "verdict": "NOT SIGNED",
        "checks": {"drc": {"verdict": "PASS" if drc == 0 else "FAIL", "count": drc, "binding": binding},
                   "short_scan": {"verdict": verdict, "shorts": n, "short_pairs": len(pairs_full), "report_file": str(d / "short_scan.json")}},
        "internal_hold": {"complete": True, "violators": 0}}))
    return d


OPEN2 = [("M1", "<open>", "VDD"), ("M1", "<open>", "VSS")]
REAL = [("M5", "net70933", "net78746")] + [("M2", "net8%04d" % i, "u_rg1.g_txf.d\\[%d\\]" % i) for i in range(14)]


def _base(tmp_path, drc=0):
    return _rec(tmp_path / "so0", drc, "FAIL", OPEN2, shorts=29676)             # truncated report, 2 open pairs


def test_the_hd_lep0n_w_case_is_no_longer_kept(tmp_path):
    base, step = _base(tmp_path), _rec(tmp_path / "i2", 46, "FAIL", REAL)
    assert S2.short_fail(step) and S2.short_fail(base)                           # both FAIL: the old check is blind here
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "router DRC rises 0 -> 46" in why


def test_a_new_real_pair_is_refused_although_the_base_report_is_truncated(tmp_path):
    base = _base(tmp_path)
    step = _rec(tmp_path / "s", 0, "FAIL", OPEN2[:1] + REAL[:1], shorts=29500)  # same DRC, same pair COUNT, one open pair became real
    assert json.loads((base / "short_scan.json").read_text())["truncated"]       # the real-record shape: sites alone cannot tell
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "1 new different-net overlap" in why and "net70933" in why


def test_the_open_class_alone_never_refuses_a_step(tmp_path):
    base = _base(tmp_path)
    more_open = OPEN2 + [("M2", "<open>", "clk_t3")]                             # one MORE open pair: not a reason to refuse
    assert S2.record_keep(True, "gain", base, _rec(tmp_path / "s", 0, "FAIL", more_open, shorts=30000)) == (True, "gain")


def test_no_regression_and_improvements_are_kept(tmp_path):
    base = _rec(tmp_path / "b", 19, "FAIL", REAL[:3])
    assert S2.record_keep(True, "gain", base, _rec(tmp_path / "same", 19, "FAIL", REAL[:3])) == (True, "gain")
    assert S2.record_keep(True, "gain", base, _rec(tmp_path / "better", 14, "FAIL", REAL[:2])) == (True, "gain")
    assert S2.record_keep(True, "gain", base, _rec(tmp_path / "clean", 0, "PASS", [])) == (True, "gain")
    clean = _rec(tmp_path / "cb", 0, "PASS", [])
    assert S2.record_keep(True, "gain", clean, _rec(tmp_path / "cs", 0, "PASS", [])) == (True, "gain")


def test_unbound_or_missing_step_drc_is_never_trusted(tmp_path):
    base = _rec(tmp_path / "b", 0, "PASS", [])
    keep, why = S2.record_keep(True, "gain", base, _rec(tmp_path / "u", 0, "PASS", [], binding="UNBOUND"))
    assert not keep and "not measured on its own database" in why              # a stale router count equal to the base's
    keep, why = S2.record_keep(True, "gain", base, _rec(tmp_path / "n", None, "PASS", []))
    assert not keep and "not measured on its own database" in why
    assert S2.record_keep(True, "gain", base, _rec(tmp_path / "r", 0, "PASS", [], binding="RECHECKED added=0")) == (True, "gain")


def test_no_complete_pair_list_is_fail_closed(tmp_path):
    base = _base(tmp_path)
    old_scanner = _rec(tmp_path / "old", 0, "FAIL", OPEN2, shorts=29676, with_full=False)
    keep, why = S2.record_keep(True, "gain", base, old_scanner)
    assert not keep and "step's short scan FAIL has no complete" in why
    no_report = _rec(tmp_path / "nr", 0, "FAIL", OPEN2, report=False)
    assert not S2.record_keep(True, "gain", base, no_report)[0]                  # unreadable report: cannot show it adds no short
    old_base = _rec(tmp_path / "ob", 0, "FAIL", OPEN2, shorts=29676, with_full=False)
    keep, why = S2.record_keep(True, "gain", old_base, _rec(tmp_path / "s", 0, "FAIL", OPEN2, shorts=29676))
    assert not keep and "base's short scan FAIL has no complete" in why
    assert S2.record_keep(True, "gain", old_base, _rec(tmp_path / "p", 0, "PASS", [])) == (True, "gain")   # a PASS step needs no base list


def test_a_pair_without_a_layer_does_not_crash_the_loop(tmp_path):
    base = _rec(tmp_path / "b", 0, "FAIL", [("M2", "x", "y")])
    step = _rec(tmp_path / "s", 0, "FAIL", [("M2", "x", "y"), (None, "p", "q"), ("M3", "r", "t")])
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "2 new different-net overlap" in why


def test_no_gain_stays_no_gain_and_the_old_check_reads_the_old_way(tmp_path):
    base = _rec(tmp_path / "b", 0, "PASS", [])
    assert S2.record_keep(False, "no gain", base, _rec(tmp_path / "s", 0, "PASS", [])) == (False, "no gain")
    keep, why = S2.record_keep(True, "gain", base, _rec(tmp_path / "f", 0, "FAIL", REAL[:4]))
    assert not keep and "4 shorts (short scan FAIL)" in why


def test_the_scanner_lists_every_pair_even_when_its_sites_are_truncated():
    S = O.Shapes()
    for i in range(5):                                                           # 5 overlapping pairs, 3 shorts each
        a, b = S.owner("a%d" % i), S.owner("b%d" % i)
        for k in range(3):
            y = i * 1000 + k * 100
            S.add("M2", 0, y, 100, y + 18, a)
            S.add("M2", 50, y, 150, y + 18, b)
    rep = O.scan(S, max_list=4)
    assert rep["truncated"] and len(rep["sites"]) == 4                          # the capped list cannot say what is there ...
    assert len(rep["pairs_full"]) == 5 == rep["short_pairs"]                     # ... the uncapped pair list can
    assert ["M2", "a0", "b0"] in [list(p) for p in rep["pairs_full"]]
