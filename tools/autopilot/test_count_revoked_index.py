"""FFLIB-RETIME 12-03: netlist-sha and host:dir COUNT-REVOKED rows stop the any-plan (INDEX) count, not only 'odb:' rows."""
import gzip
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import count_hourly as ch  # noqa: E402

HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"
NET, OTHER = "e" * 64, "f" * 64


def row(el, rid, sha, src="x"):
    return "\t".join(["s81_head", el, "t", rid, "", "", "1", sha, "", "m", "ARCHIVED", src])


def store(coord, rid, **entry):
    p = coord / "signed-store" / "records" / rid[:2] / (rid + ".json.gz")
    p.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(p, "wt") as fh:
        json.dump(entry, fh)


def test_revoked_rows_leave_the_any_plan_rows(tmp_path, monkeypatch):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes/COUNT-REVOKED.tsv").write_text(
        "# h\n"
        "head\thd_serdes\tsha256:%s\trails\t11-17\n"
        "head\thd_ctl\tepyc7:/w/bad/signoff\tx\t11-17\n"
        "head\thd_turn\tsha256:%s\tledger\t11-17\n"
        "head\thd_odb\todb:%s\tx\t11-17\n" % (NET, NET, "6" * 64))
    ids = {n: n * 64 for n in "abcdef"}
    store(tmp_path, ids["a"], netlist_sha=NET, name="dp_hd_serdes")      # sha row, record name dp_<name>
    store(tmp_path, ids["b"], netlist_sha=OTHER)                           # same name, new netlist: still counts
    store(tmp_path, ids["c"], aliases=["epyc7:/w/bad/signoff/signoff.json"])
    store(tmp_path, ids["d"], aliases=["epyc7:/w/bad/signoff_2/signoff.json"])
    store(tmp_path, ids["f"], netlist_sha=NET)                             # same netlist, another name: not matched
    ledger = tmp_path / "ledger.json"
    ledger.write_text(json.dumps({"units": {"u": {"odb_sha": "5" * 64, "shas": {"6_final.v": NET}},
                                           "v": {"odb_sha": "5" * 64}}}))      # a second unit of the same DB without shas
    lines = [HEAD, row("ot_x", ids["a"], "1" * 64), row("hd_serdes", ids["b"], "2" * 64), row("hd_ctl", ids["c"], "3" * 64),
             row("hd_ctl__a1_0001", ids["d"], "4" * 64), row("hd_turn", ids["e"], "5" * 64), row("hd_other", ids["f"], "7" * 64),
             row("hd_odb", "9" * 64, "6" * 64)]
    idx = tmp_path / "agidock_archive_index.json"
    idx.write_text(json.dumps({"agidock_index_tsv": "\n".join(lines)}))
    monkeypatch.setattr(ch, "COORD", tmp_path)
    monkeypatch.setattr(ch, "HOME", tmp_path)
    monkeypatch.setattr(ch, "LEDGER", ledger)
    monkeypatch.setattr(ch, "index_record_counts", lambda a, row: True)
    monkeypatch.setattr(ch.merged_drc_gate, "mgd_needed", lambda rec: False)
    assert [r["element"] for r in ch.archived_index_rows(idx)] == ["hd_serdes", "hd_ctl__a1_0001", "hd_other"]
