"""R84 P1 credit tool: credit_repair.py plan prints, per repaired database of a wave, where it stands and the exact next command (read-only)."""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import credit_repair as C  # noqa: E402
import swap_allowed  # noqa: E402

H = lambda c: c * 64
DBS = dict(cur=H("a"), nosweep=H("b"), bad=H("c"), unindexed=H("d"), ready=H("e"), exists=H("f"))
BASE = {k: H(str(i)) for i, k in enumerate(("nosweep", "bad", "unindexed", "ready", "exists"), 7)}      # the counted (base) record of each unit
RECS = dict(cur=H("1"), nosweep=H("2"), bad=H("3"), unindexed=H("4"), ready=H("5"), exists=H("6"))


def _loader(wired=None, **over):
    """record bodies for the base and the repaired records; every record has `wired` wired nets (default 1000) unless overridden by record id"""
    def load(rid):
        n = over.get(rid, 1000 if wired is None else wired)
        return None if n is None else {"short_scan": {"nets_wired": n}}
    return load


def _tree(tmp_path):
    lanes = tmp_path / "lanes"
    ev = lanes / "evidence" / "SIGNED-DRC-SWEEP2"
    (ev / "markers" / "u_ready").mkdir(parents=True)
    (ev / "markers" / "u_ready" / "result.json").write_text(json.dumps({"odb_sha256": DBS["ready"]}))
    (ev / "markers" / "u_exists").mkdir(parents=True)
    (ev / "markers" / "u_exists" / "result.json").write_text(json.dumps({"odb_sha256": DBS["exists"]}))
    (ev / "results.tsv").write_text("".join("%s\t%s\tOK\t%d\t10\n" % (u, DBS[k], n) for u, k, n in (
        ("u_cur", "cur", 0), ("u_bad", "bad", 5), ("u_unindexed", "unindexed", 0), ("u_ready", "ready", 0), ("u_exists", "exists", 0))))
    (lanes / "STAGE1-TALLY.tsv").write_text("# t\ndie\tunit\todb_sha256\trecord\nQC\tu_cur\t%s\t%s\n" % (DBS["cur"], RECS["cur"])
                                            + "".join("QC\tu_%s\t%s\t%s\n" % (k, H("0"), BASE[k]) for k in ("nosweep", "bad", "unindexed", "ready", "exists")))
    rows = [("qwen_compute", "u_%s" % k, RECS[k], DBS[k]) for k in ("ready", "exists", "cur", "bad")]
    head = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"
    idx = tmp_path / "idx.json"
    idx.write_text(json.dumps({"agidock_index_tsv": head + "".join("\t".join([d, e, "t", r, "", "", "1", s, "", "", "", ""]) + "\n" for d, e, r, s in rows)}))
    (lanes / "SWAP-ALLOWED.tsv").write_text("# h\nQC\tu_exists\t%s\tgate text lanes/x/y\n" % RECS["exists"])
    wave = tmp_path / "wave.tsv"
    wave.write_text("# wave\n" + "".join("QC\tu_%s\tepyc14\t/k/u_%s/signoff.json\t%s\t%s\n" % (k, k, RECS[k], DBS[k]) for k in ("cur", "nosweep", "bad", "unindexed", "ready", "exists")))
    return idx, wave


def test_plan_says_where_each_unit_stands_and_the_exact_next_step(tmp_path):
    idx, wave = _tree(tmp_path)
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert s == dict(units=6, current=1, stop=1, sweep=1, enqueue=2, row=1, row_exists=1, nets_stop=0, nets_nc=0)
    blocks = {b.split()[1]: b for b in text.split("\nQC ")[0:1] + ["QC " + x for x in text.split("\nQC ")[1:]]}
    assert "CURRENT" in blocks["u_cur"]
    assert "NOT SWEPT" in blocks["u_nosweep"] and "enqueue /k/u_nosweep/signoff.json --die qwen_compute --element u_nosweep" in blocks["u_nosweep"]
    assert "STOP, judged real 5" in blocks["u_bad"] and "SWAP-ALLOWED: waits for a good sweep" in blocks["u_bad"]
    assert "on epyc14: python3 -I <rt>/tools/autopilot/auto_export.py enqueue /k/u_unindexed/signoff.json" in blocks["u_unindexed"] and "waits for the record in the index" in blocks["u_unindexed"]
    assert "INDEXED" in blocks["u_ready"] and "dry row, writer validated it" in blocks["u_ready"] and RECS["ready"] in blocks["u_ready"].replace(" | ", "\t").replace("\t", "")
    assert "ROW EXISTS" in blocks["u_exists"]
    assert "read-only" in text.splitlines()[1]


def test_plan_writes_nothing_and_reports_a_row_the_writer_refuses(tmp_path):
    idx, wave = _tree(tmp_path)
    before = sorted(str(p.relative_to(tmp_path)) + str(p.stat().st_size) for p in tmp_path.rglob("*") if p.is_file())
    C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert sorted(str(p.relative_to(tmp_path)) + str(p.stat().st_size) for p in tmp_path.rglob("*") if p.is_file()) == before          # nothing written
    def boom(*a, **k):
        raise ValueError("boom: the writer refuses this row")
    mp = pytest.MonkeyPatch()
    mp.setattr(swap_allowed, "append", boom)
    try:
        text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    finally:
        mp.undo()
    assert s["row"] == 0 and "refused by the writer: boom" in text


def test_a_malformed_wave_row_is_an_error_not_skipped(tmp_path):
    for bad in ("QC\tu\tepyc14\t/k/signoff.json\tzz\t%s\n" % H("a"), "QC\tu\tepyc14\t/k/not-a-signoff\t%s\t%s\n" % (H("1"), H("a")), "XX\tu\tepyc14\t/k/signoff.json\t%s\t%s\n" % (H("1"), H("a")), "QC\tu\n"):
        w = tmp_path / "w.tsv"
        w.write_text(bad)
        with pytest.raises(ValueError, match="need die"):
            C.read_wave(w)


def test_the_worse_of_two_sweep_rows_wins(tmp_path):
    ev = tmp_path / "lanes" / "evidence" / "SIGNED-DRC-SWEEP2"
    ev.mkdir(parents=True)
    (ev / "results.tsv").write_text("u\t%s\tOK\t0\t1\n" % H("a"))
    (ev / "results-s81-other-lane.tsv").write_text("u\t%s\tOK\t3\t1\nu\t%s\tFAIL\t0\t1\nu\t%s\tOK\tx\t1\nu\tnot-a-sha\tOK\t9\t1\n" % (H("a"), H("b"), H("c")))
    got, failed = C.sweep_rows(tmp_path)
    assert got == {H("a"): (3, "SIGNED-DRC-SWEEP2/results-s81-other-lane.tsv")}                  # worse count wins; non-numeric rows are ignored
    assert failed == {H("b"): ("FAIL", "SIGNED-DRC-SWEEP2/results-s81-other-lane.tsv")}          # a non-OK last row is a failed sweep, not nothing


def test_the_evidence_must_name_the_exact_database(tmp_path):
    """review of #329: markers/<unit>/result.json can be the OLD database's result, and S81 results-file sweeps have none"""
    idx, wave = _tree(tmp_path)
    rj = tmp_path / "lanes/evidence/SIGNED-DRC-SWEEP2/markers/u_ready/result.json"
    rj.write_text(json.dumps({"odb_sha256": H("9")}))                                                  # a result of ANOTHER database (the pre-repair one)
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert s["row"] == 0 and "the evidence is of another database" in text
    rj.unlink()                                                                                        # no marker file (an S81 results-file sweep): cite the results file the row is in
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert s["row"] == 1 and "lanes/evidence/SIGNED-DRC-SWEEP2/results.tsv" in text and "markers/u_ready" not in text.split("u_ready")[1].split("QC ")[0]


def test_a_missing_index_a_failed_sweep_and_a_hub_refusal_stop_cleanly(tmp_path, capsys, monkeypatch):
    import pytest
    idx, wave = _tree(tmp_path)
    for bad in (None, tmp_path / "nope.json"):
        with pytest.raises(ValueError, match="archive index is not readable"):
            C.plan(C.read_wave(wave), tmp_path, bad)                                                   # not 'ENQUEUE' for every unit
    ev = tmp_path / "lanes/evidence/SIGNED-DRC-SWEEP2/results.tsv"
    ev.write_text(ev.read_text() + "u_ready\t%s\tFAILED-rc137\t0\t10\n" % DBS["ready"])           # the newest row of the database is a failed run
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert s["row"] == 0 and "STOP, the sweep row of this database is FAILED-rc137" in text
    monkeypatch.delenv("COUNT_COORD_ALLOW_NONHUB", raising=False)
    monkeypatch.delenv("COUNT_COORD", raising=False)
    assert C.main(["plan", "--wave", str(wave), "--coord", str(tmp_path / "not-the-hub")]) == 2           # a CoordError is a clean message, not a traceback
    assert "credit_repair:" in capsys.readouterr().err


def test_the_enqueue_flags_are_passed_through(tmp_path):
    idx, wave = _tree(tmp_path)
    wave.write_text(wave.read_text().replace("/k/u_nosweep/signoff.json\t%s\t%s\n" % (RECS["nosweep"], DBS["nosweep"]),
                                             "/k/u_nosweep/signoff.json\t%s\t%s\t--supersede-die QC\n" % (RECS["nosweep"], DBS["nosweep"])))
    text, _ = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert "enqueue /k/u_nosweep/signoff.json --die qwen_compute --element u_nosweep --supersede-die QC" in text


def test_the_worse_row_in_a_LATER_file_wins_over_the_first_row(tmp_path):
    """follow-up of #329: put the worse row in a later file so first-row-wins differs from worse-count-wins"""
    ev = tmp_path / "lanes" / "evidence" / "SIGNED-DRC-SWEEP2"
    ev.mkdir(parents=True)
    (ev / "results-s81-other-lane.tsv").write_text("u\t%s\tOK\t0\t1\n" % H("a"))                 # the first file in SWEEP_FILES order: real 0
    (ev / "results.tsv").write_text("u\t%s\tOK\t4\t1\n" % H("a"))                               # a later file: real 4
    got, _failed = C.sweep_rows(tmp_path)
    assert got == {H("a"): (4, "SIGNED-DRC-SWEEP2/results.tsv")}


def test_a_repair_that_lost_wired_nets_stops_and_a_missing_figure_is_not_comparable(tmp_path):
    """R84 (pv1a6ec9c2): a rip / reroute that left 94 of 167 nets without a wire passed markers, shorts, router DRC and the net NAME set: the repaired record must not
    have fewer wired nets than the counted one"""
    idx, wave = _tree(tmp_path)
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert s["row"] == 1 and s["nets_stop"] == 0 and "WIRED NETS: OK: wired nets 1000 (counted 1000)" in text
    lost = _loader(**{RECS["ready"]: 999})                                                             # ONE net lost its wire
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, lost)
    assert s["row"] == 0 and s["nets_stop"] == 1 and "STOP: the repaired record has 999 wired nets, the counted one 1000: 1 net(s) LOST their wire" in text
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader(**{RECS["ready"]: 1001}))               # more wired nets is fine
    assert s["row"] == 1 and s["nets_stop"] == 0
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader(**{RECS["ready"]: None}))              # the repaired record has no figure
    assert s["row"] == 0 and s["nets_nc"] >= 1 and "NOT-COMPARABLE: wired-net count missing (short_scan.nets_wired of the repaired record)" in text
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader(**{BASE["ready"]: None}))               # the counted record has none
    assert s["row"] == 0 and "of the counted record" in text
    text, s = C.plan(C.read_wave(wave), tmp_path, idx)                                                 # no record loader at all: nothing is comparable, no row
    assert s["row"] == 0 and s["nets_nc"] >= 1
    assert C.nets_wired({"checks": {"short_scan": {"nets_wired": 7}}}) == 7 and C.nets_wired({"short_scan": {"nets_wired": True}}) is None and C.nets_wired(None) is None


def test_the_record_cache_loader_reads_the_gzip_bodies(tmp_path):
    import gzip
    (tmp_path / ("a" * 64 + ".json.gz")).write_bytes(gzip.compress(json.dumps({"short_scan": {"nets_wired": 5}}).encode()))
    load = C.cache_records(tmp_path)
    assert C.nets_wired(load("a" * 64)) == 5 and load("b" * 64) is None
    (tmp_path / ("c" * 64 + ".json.gz")).write_bytes(b"not gzip")
    assert load("c" * 64) is None


def test_zero_negative_and_non_dict_figures_are_missing_not_comparable(tmp_path):
    """review of #344 round 1: 0 against 0 read OK and a counted 0 passed any repaired figure; a cache body that is not a dict aborted the whole plan"""
    assert C.nets_wired({"short_scan": {"nets_wired": 0}}) is None and C.nets_wired({"short_scan": {"nets_wired": -1}}) is None
    assert C.nets_wired({"short_scan": {"nets_wired": 1}}) == 1 and C.nets_wired({"checks": []}) is None
    for bad in ([], "text", 7, None):
        assert C.nets_wired(bad) is None
    idx, wave = _tree(tmp_path)
    for loader in (_loader(**{BASE["ready"]: 0}), _loader(**{RECS["ready"]: 0}), _loader(wired=0)):
        text, s = C.plan(C.read_wave(wave), tmp_path, idx, loader)
        assert s["row"] == 0 and "NOT-COMPARABLE" in text                                               # 0 vs anything, anything vs 0, 0 vs 0
    odd = lambda rid: [] if rid == RECS["ready"] else {"short_scan": {"nets_wired": 1000}}
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, odd)                                              # a body that is not a dict: no exception
    assert s["row"] == 0 and "NOT-COMPARABLE" in text


def test_a_unit_with_a_blank_counted_record_is_not_comparable(tmp_path):
    idx, wave = _tree(tmp_path)
    t = tmp_path / "lanes" / "STAGE1-TALLY.tsv"
    t.write_text(t.read_text().replace("\t%s\n" % BASE["ready"], "\t\n"))                                # u_ready is counted with an empty record column
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert s["row"] == 0 and "of the counted record" in text.split("u_ready")[1].split("\nQC ")[0]


def test_a_unit_stopped_twice_is_counted_once_and_the_row_text_names_the_reason(tmp_path):
    idx, wave = _tree(tmp_path)
    ev = tmp_path / "lanes/evidence/SIGNED-DRC-SWEEP2/results.tsv"
    ev.write_text(ev.read_text().replace("u_ready\t%s\tOK\t0" % DBS["ready"], "u_ready\t%s\tOK\t3" % DBS["ready"]))     # the sweep stops u_ready ...
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader(**{RECS["ready"]: 1, RECS["bad"]: 1}))        # ... and its wired nets stop it too; u_bad: sweep + nets
    assert s["nets_stop"] == 2 and s["stop"] == 2                                                         # two stopped units, not four
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader(**{RECS["unindexed"]: 1}))                 # a unit stopped by its wired nets only, not indexed yet
    block = text.split("QC u_unindexed")[1].split("\nQC ")[0]
    assert "waits for a repair that keeps its wired nets" in block and s["nets_stop"] == 1 and s["stop"] == 3   # u_ready + u_bad (sweep) + u_unindexed (nets)


def test_the_cache_loader_survives_every_unreadable_body_and_the_cli_defaults_beside_the_index(tmp_path, monkeypatch, capsys):
    import gzip
    good = gzip.compress(json.dumps({"short_scan": {"nets_wired": 5}}).encode())
    (tmp_path / "c").mkdir()
    for name, data in (("invalid json", gzip.compress(b"not json")), ("truncated", good[:-12]), ("not gzip", b"plain")):
        (tmp_path / "c" / ("%s.json.gz" % ("a" * 64))).write_bytes(data)
        assert C.cache_records(tmp_path / "c")("a" * 64) is None, name
    idx, wave = _tree(tmp_path)
    cache = idx.parent / "tier_record_cache"                                                              # the default: beside the index
    cache.mkdir()
    for rid in list(RECS.values()) + list(BASE.values()):
        (cache / (rid + ".json.gz")).write_bytes(gzip.compress(json.dumps({"short_scan": {"nets_wired": 1000}}).encode()))
    monkeypatch.setenv("COUNT_COORD_ALLOW_NONHUB", "1")
    assert C.main(["plan", "--wave", str(wave), "--coord", str(tmp_path), "--index", str(idx)]) == 0
    assert "WIRED NETS: OK" in capsys.readouterr().out


def test_the_per_sha_result_is_cited_and_a_stale_unit_file_does_not_refuse(tmp_path):
    """SIGN-QC-HEAD-R2 12-19 / COORD option (a): a harvest keyed by unit left the PRE-REPAIR result in markers/<unit>/result.json; a good per-sha file beats it"""
    idx, wave = _tree(tmp_path)
    mk = tmp_path / "lanes/evidence/SIGNED-DRC-SWEEP2/markers/u_ready"
    sha12 = DBS["ready"][:12]
    (mk / "result.json").write_text(json.dumps({"odb_sha256": H("9")}))                                 # stale unit file, only: REFUSED
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert s["row"] == 0 and "result.json names database 999999999999" in text
    (mk / sha12).mkdir()
    (mk / sha12 / "result.json").write_text(json.dumps({"odb_sha256": DBS["ready"]}))                   # stale top-level + good per-sha: OK
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert s["row"] == 1 and "markers/u_ready/%s/result.json" % sha12 in text
    for bad in ({"odb_sha256": H("8")}, {"odb_sha256": DBS["ready"][:12] + "0" * 52}, {}, [], "text"):   # another database / a sha that is not the database / no sha / not an object
        (mk / sha12 / "result.json").write_text(json.dumps(bad))
        text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
        assert s["row"] == 0 and "the evidence is of another database" in text, bad
    (mk / sha12 / "result.json").write_text("not json")
    assert C.plan(C.read_wave(wave), tmp_path, idx, _loader())[1]["row"] == 0
    (mk / sha12 / "result.json").unlink()
    (mk / sha12).rmdir()
    (mk / "result.json").write_text(json.dumps({"odb_sha256": DBS["ready"]}))                           # the unit file names it: cited
    text, s = C.plan(C.read_wave(wave), tmp_path, idx, _loader())
    assert s["row"] == 1 and "markers/u_ready/result.json" in text
    ev = C.evidence_for
    mismatch = tmp_path / "lanes/evidence/SIGNED-DRC-SWEEP2/markers/u_x" / ("a" * 12)                   # a per-sha file under the wrong directory name
    mismatch.mkdir(parents=True)
    (mismatch / "result.json").write_text(json.dumps({"odb_sha256": "a" * 12 + "b" * 52}))
    import pytest
    with pytest.raises(ValueError, match="another database"):
        ev(tmp_path, "u_x", "a" * 12 + "c" * 52, "SIGNED-DRC-SWEEP2/results.tsv")                       # names ITS directory but not the database
    (mismatch / "result.json").write_text(json.dumps({"odb_sha256": "c" * 12 + "d" * 52}))
    with pytest.raises(ValueError, match="another database"):
        ev(tmp_path, "u_x", "c" * 12 + "d" * 52, "SIGNED-DRC-SWEEP2/results.tsv") if False else ev(tmp_path, "u_x", "a" * 12 + "d" * 52, "SIGNED-DRC-SWEEP2/results.tsv")
