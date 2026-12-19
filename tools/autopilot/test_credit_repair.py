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
RECS = dict(cur=H("1"), nosweep=H("2"), bad=H("3"), unindexed=H("4"), ready=H("5"), exists=H("6"))


def _tree(tmp_path):
    lanes = tmp_path / "lanes"
    ev = lanes / "evidence" / "SIGNED-DRC-SWEEP2"
    (ev / "markers" / "u_ready").mkdir(parents=True)
    (ev / "markers" / "u_ready" / "result.json").write_text("{}\n")
    (ev / "markers" / "u_exists").mkdir(parents=True)
    (ev / "markers" / "u_exists" / "result.json").write_text("{}\n")
    (ev / "results.tsv").write_text("".join("%s\t%s\tOK\t%d\t10\n" % (u, DBS[k], n) for u, k, n in (
        ("u_cur", "cur", 0), ("u_bad", "bad", 5), ("u_unindexed", "unindexed", 0), ("u_ready", "ready", 0), ("u_exists", "exists", 0))))
    (lanes / "STAGE1-TALLY.tsv").write_text("# t\ndie\tunit\todb_sha256\nQC\tu_cur\t%s\n" % DBS["cur"])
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
    text, s = C.plan(C.read_wave(wave), tmp_path, idx)
    assert s == dict(units=6, current=1, stop=1, sweep=1, enqueue=2, row=1, row_exists=1)
    blocks = {b.split()[1]: b for b in text.split("\nQC ")[0:1] + ["QC " + x for x in text.split("\nQC ")[1:]]}
    assert "CURRENT" in blocks["u_cur"]
    assert "NOT SWEPT" in blocks["u_nosweep"] and "enqueue /k/u_nosweep/signoff.json --die qwen_compute --element u_nosweep" in blocks["u_nosweep"]
    assert "STOP, judged real 5" in blocks["u_bad"] and "SWAP-ALLOWED: waits for a real-0 sweep" in blocks["u_bad"].replace("and the record in the index", "")
    assert "on epyc14: python3 -I <rt>/tools/autopilot/auto_export.py enqueue /k/u_unindexed/signoff.json" in blocks["u_unindexed"] and "waits for the record in the index" in blocks["u_unindexed"]
    assert "INDEXED" in blocks["u_ready"] and "dry row, writer validated it" in blocks["u_ready"] and RECS["ready"] in blocks["u_ready"].replace(" | ", "\t").replace("\t", "")
    assert "ROW EXISTS" in blocks["u_exists"]
    assert "read-only" in text.splitlines()[1]


def test_plan_writes_nothing_and_reports_a_row_the_writer_refuses(tmp_path):
    idx, wave = _tree(tmp_path)
    before = sorted(str(p.relative_to(tmp_path)) + str(p.stat().st_size) for p in tmp_path.rglob("*") if p.is_file())
    C.plan(C.read_wave(wave), tmp_path, idx)
    assert sorted(str(p.relative_to(tmp_path)) + str(p.stat().st_size) for p in tmp_path.rglob("*") if p.is_file()) == before          # nothing written
    os.remove(tmp_path / "lanes/evidence/SIGNED-DRC-SWEEP2/markers/u_ready/result.json")                                              # the cited evidence file is gone
    text, s = C.plan(C.read_wave(wave), tmp_path, idx)
    assert s["row"] == 0 and "refused by the writer" in text and "does not exist as a file" in text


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
    (ev / "results-s81-other-lane.tsv").write_text("u\t%s\tOK\t3\t1\nu\t%s\tFAIL\t0\t1\nu\t%s\tOK\tx\t1\n" % (H("a"), H("b"), H("c")))
    got = C.sweep_rows(tmp_path)
    assert got == {H("a"): (3, "SIGNED-DRC-SWEEP2/results-s81-other-lane.tsv")}                  # worse count wins; non-OK and non-numeric rows are ignored
