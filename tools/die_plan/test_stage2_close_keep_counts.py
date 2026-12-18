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


def _rec(d, drc, verdict, pairs_full, binding="BOUND-RECEIPT", shorts=None, truncated=None, with_full=True, report=True,
         counts=None, open_pins=None, with_count=True):
    """a sign-off record dir: checks.drc (count + binding) and checks.short_scan pointing at a scanner report.
    counts: {pair: overlaps} (default 1 per pair); open_pins: stats.open_signal_pins of the report (omitted when None)"""
    d.mkdir(parents=True, exist_ok=True)
    counts = counts or {}
    sites = [{"cls": "net", "layer": p[0], "a": p[1], "b": p[2]} for p in pairs_full][:200]
    n = shorts if shorts is not None else sum(counts.get(p, 1) for p in pairs_full)
    rep = {"shorts": n, "short_pairs": len(pairs_full), "sites": sites, "truncated": n > 200 if truncated is None else truncated}
    if with_full:
        rep["pairs_full"] = [list(p) + ([counts.get(p, 1)] if with_count else []) for p in pairs_full]
    if open_pins is not None:
        rep["stats"] = {"open_signal_pins": open_pins}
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
    return _rec(tmp_path / "so0", drc, "FAIL", OPEN2, shorts=29676, counts={OPEN2[0]: 14838, OPEN2[1]: 14838})   # truncated, 2 open pairs


def test_the_hd_lep0n_w_case_is_no_longer_kept(tmp_path):
    base, step = _base(tmp_path), _rec(tmp_path / "i2", 46, "FAIL", REAL)
    assert S2.short_fail(step) and S2.short_fail(base)                           # both FAIL: the old check is blind here
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "router DRC rises 0 -> 46" in why


def test_a_new_real_pair_is_refused_although_the_base_report_is_truncated(tmp_path):
    base = _base(tmp_path)
    step = _rec(tmp_path / "s", 0, "FAIL", OPEN2[:1] + REAL[:1], shorts=14839, counts={OPEN2[0]: 14838})  # one open pair became real
    assert json.loads((base / "short_scan.json").read_text())["truncated"]       # the real-record shape: sites alone cannot tell
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "1 different-net pair(s) appear or grow" in why and "net70933" in why and "0 -> 1" in why


def test_the_open_class_alone_never_refuses_a_step(tmp_path):
    base = _base(tmp_path)
    fewer = {OPEN2[0]: 14000, OPEN2[1]: 14000}                                   # the open class itself shrinking: never a reason to refuse
    assert S2.record_keep(True, "gain", base, _rec(tmp_path / "s", 0, "FAIL", OPEN2, counts=fewer)) == (True, "gain")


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
    assert not keep and "step's short scan FAIL has no complete per-pair" in why
    no_report = _rec(tmp_path / "nr", 0, "FAIL", OPEN2, report=False)
    assert not S2.record_keep(True, "gain", base, no_report)[0]                  # unreadable report: cannot show it adds no short
    old_base = _rec(tmp_path / "ob", 0, "FAIL", OPEN2, shorts=29676, with_full=False)
    keep, why = S2.record_keep(True, "gain", old_base, _rec(tmp_path / "s", 0, "FAIL", OPEN2, shorts=29676))
    assert not keep and "base's short scan FAIL has no complete per-pair" in why
    assert S2.record_keep(True, "gain", old_base, _rec(tmp_path / "p", 0, "PASS", [])) == (True, "gain")   # a PASS step needs no base list


def test_a_pair_without_a_layer_does_not_crash_the_loop(tmp_path):
    base = _rec(tmp_path / "b", 0, "FAIL", [("M2", "x", "y")])
    step = _rec(tmp_path / "s", 0, "FAIL", [("M2", "x", "y"), (None, "p", "q"), ("M3", "r", "t")])
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "2 different-net pair(s) appear or grow" in why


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
    assert len(rep["pairs_full"]) == 5 == rep["short_pairs"]                     # ... the uncapped pair list can, with each pair's count
    assert ["M2", "a0", "b0", 3] in [list(p) for p in rep["pairs_full"]]
    assert sum(p[3] for p in rep["pairs_full"]) == rep["shorts"] == 15


# ---- #143 review (REVIEW-147, 12-17): D2 growth inside a pair, D3 unreadable base DRC, open signal pins, D1 the call site in run()

def test_d2_a_pair_already_in_the_base_may_not_grow(tmp_path):
    base = _rec(tmp_path / "b", 0, "FAIL", [("M1", "VDD", "VSS")])
    grown = _rec(tmp_path / "s", 0, "FAIL", [("M1", "VDD", "VSS")], counts={("M1", "VDD", "VSS"): 5000})
    keep, why = S2.record_keep(True, "gain", base, grown)
    assert not keep and "M1: VDD vs VSS 1 -> 5000 overlaps" in why
    same = _rec(tmp_path / "t", 0, "FAIL", [("M1", "VDD", "VSS")])
    assert S2.record_keep(True, "gain", base, same) == (True, "gain")
    no_count = _rec(tmp_path / "u", 0, "FAIL", [("M1", "VDD", "VSS")], with_count=False)
    assert not S2.record_keep(True, "gain", base, no_count)[0]                    # a row without its count: not complete, fail-closed


def test_d2_the_same_nets_on_a_new_layer_are_a_new_pair(tmp_path):
    base = _rec(tmp_path / "b", 0, "FAIL", [("M2", "x", "y")])
    step = _rec(tmp_path / "s", 0, "FAIL", [("M2", "x", "y"), ("M3", "x", "y")])
    keep, why = S2.record_keep(True, "gain", base, step)
    assert not keep and "M3: x vs y 0 -> 1" in why


def test_d2_net_order_does_not_make_a_new_pair(tmp_path):
    base = _rec(tmp_path / "b", 0, "FAIL", [("M2", "x", "y")])
    swapped = _rec(tmp_path / "s", 0, "FAIL", [("M2", "y", "x")])
    assert S2.record_keep(True, "gain", base, swapped) == (True, "gain")


def test_d3_an_unreadable_base_drc_refuses(tmp_path):
    base = _rec(tmp_path / "b", None, "PASS", [])
    keep, why = S2.record_keep(True, "gain", base, _rec(tmp_path / "s", 99, "PASS", []))
    assert not keep and "base's router DRC count is unreadable" in why


def test_unconnected_signal_pins_may_not_rise(tmp_path):
    base = _rec(tmp_path / "b", 0, "PASS", [], open_pins=840)                     # the hd_lep0N_w base after #147: 840
    keep, why = S2.record_keep(True, "gain", base, _rec(tmp_path / "s", 0, "PASS", [], open_pins=841))
    assert not keep and "unconnected signal pins rise 840 -> 841" in why
    assert S2.record_keep(True, "gain", base, _rec(tmp_path / "t", 0, "PASS", [], open_pins=840)) == (True, "gain")
    keep, why = S2.record_keep(True, "gain", base, _rec(tmp_path / "u", 0, "PASS", []))      # the step's count missing
    assert not keep and "no open_signal_pins count" in why


def test_overlaps_on_unconnected_signal_pins_may_not_rise(tmp_path):
    op = ("M2", "<open>", "sigX")
    base = _rec(tmp_path / "b", 0, "FAIL", [op], counts={op: 2})
    keep, why = S2.record_keep(True, "gain", base, _rec(tmp_path / "s", 0, "FAIL", [op], counts={op: 7}))
    assert not keep and "('<open>') rise 2 -> 7" in why


def _run_one_pad_step(tmp_path, monkeypatch, step_drc):
    """drive run() through ONE kept-or-restored pads step: a first sign-off with one internal hold end, an ECO whose timing fixes it,
    whose record carries router DRC step_drc.  -> the S2CLOSE.json record"""
    kit = tmp_path / "kit"
    (kit / "base").mkdir(parents=True)
    (kit / "base" / "6_final.odb").write_bytes(b"odb-base")
    (kit / "constraint.sdc").write_text("")
    so0 = kit / "so0"

    def tables(so, hold):
        (so / "tt").mkdir(parents=True)
        (so / "ff").mkdir()
        (so / "tt" / "ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\nu1/D\t300.0\n")
        (so / "ff" / "ep_ff.tsv").write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\nu1/D\tu0/QN\treg\treg\t%.1f\n" % hold)

    _rec(so0, 0, "PASS", [], open_pins=840)
    rec0 = json.loads((so0 / "signoff.json").read_text())
    rec0["inputs"] = {"odb_sha256": S2.odb_sha256(kit / "base" / "6_final.odb")}
    (so0 / "signoff.json").write_text(json.dumps(rec0))
    tables(so0, -10.0)

    def fake_eco(kit_, base_, name, so_, out, *a, **k):
        out.mkdir(parents=True)
        b = out / "so_run" / "results" / "asap7" / "dp_u" / "base"
        b.mkdir(parents=True)
        (b / "6_final.odb").write_bytes(b"odb-eco")
        _rec(out / "so_out", step_drc, "PASS", [], open_pins=840)
        tables(out / "so_out", 5.0)
        return 0, {"dir": str(out), "why": "SIGNED", "final_routed_db": str(b / "6_final.odb"), "attempt": 1}

    monkeypatch.setattr(S2, "eco", fake_eco)
    monkeypatch.setattr(S2, "wait_for_memory", lambda *a, **k: 0)
    S2.main(["run", "--kit", str(kit), "--base", str(kit / "base"), "--name", "dp_u", "--out", str(kit / "s2close"),
             "--steps", "pads", "--max-iter", "2", "--no-docker-check", "--first-signoff", str(so0)])
    return json.loads((kit / "s2close" / "S2CLOSE.json").read_text())


def test_d1_run_restores_a_physically_worse_step_through_record_keep(tmp_path, monkeypatch):
    rec = _run_one_pad_step(tmp_path, monkeypatch, step_drc=46)
    st = rec["steps"][0]
    assert st["step"] == "pads" and st["result"].startswith("RESTORE: the step's database is physically worse than its base")
    assert "router DRC rises 0 -> 46" in st["result"] and rec["final"]["internal_hold_ends"] == 1     # the base stayed


def test_d1_run_keeps_a_clean_step(tmp_path, monkeypatch):
    rec = _run_one_pad_step(tmp_path, monkeypatch, step_drc=0)
    assert rec["steps"][0]["result"].startswith("KEEP:") and rec["final"]["passed"] is True
