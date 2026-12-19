"""R84 I2 / K6: the guarded DIE-BOUND writer (die_bound.py): one row per unit, a record id that is the unit's own record of that database, dry run by default,
atomic, backed up; the tally reads what it writes."""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import die_bound as D  # noqa: E402

DB, DB2, REC, REC2 = "a" * 64, "b" * 64, "1" * 64, "2" * 64
EV = "gate PASS, lanes/evidence/KV-PV-STRAP/gate.txt, 0 new markers"


def _index(tmp_path, rows):
    head = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"
    body = "".join("\t".join([d, e, "t", r, "", "", "1", sha, "", "", "", ""]) + "\n" for d, e, r, sha in rows)
    p = tmp_path / "idx.json"
    p.write_text(json.dumps({"agidock_index_tsv": head + body}))
    return p


def test_add_is_dry_run_validated_atomic_and_backed_up(tmp_path):
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB), ("qwen_kvsys", "u", REC2, DB2)])
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    (lanes / "DIE-BOUND.tsv").write_text("# header\nQC\tother\t%s\told 4-column row\n" % DB)
    before = (lanes / "DIE-BOUND.tsv").read_text()
    row, bak = D.add(lanes, "KV", "u", DB, REC, EV, index=idx, write=False, author="t")
    assert bak is None and (lanes / "DIE-BOUND.tsv").read_text() == before                          # dry run touches nothing
    row, bak = D.add(lanes, "KV", "u", DB, REC, EV, index=idx, author="count-audit", now=0)
    assert row.split("\t") == ["KV", "u", DB, EV, REC, "count-audit", "1970-01-01T00:00:00Z"]
    assert (lanes / "DIE-BOUND.tsv").read_text() == before + row + "\n" and bak.read_text() == before    # old rows byte-identical, backup kept
    assert not list(lanes.glob(".DIE-BOUND.tsv.tmp"))                                                      # renamed over, nothing left


def test_the_refusals(tmp_path):
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB), ("qwen_kvsys", "u", REC2, DB2)])
    lanes = tmp_path / "lanes"
    D.add(lanes, "KV", "u", DB, REC, EV, index=idx)
    for args, why in ((("KV", "u", DB2, REC2, EV), "already has 1 row"),                                    # a second row for the unit: duplicate key
                      (("KV", "v", DB, REC, EV), "not in the archive index"),                               # not a unit of the index
                      (("KV", "u2", DB, "3" * 64, EV), "not in the archive index"),                         # record not in the index
                      (("qwen_kvsys", "u3", DB, REC, EV), "tally's name"),                                  # archive die name
                      (("KV", "u3", DB, "", EV), "record id"),                                              # no record id
                      (("KV", "u3", DB, "zz" * 32, EV), "record id"),
                      (("KV", "u3", DB[:12], REC, EV), "64 lowercase hex"),
                      (("KV", "u3", DB, REC, "too short"), ">= 20 chars")):
        with pytest.raises(ValueError, match=why):
            D.add(lanes, *args, index=idx)
    with pytest.raises(ValueError, match="carries database"):                                              # the record is the unit's, but of ANOTHER database
        D.add(lanes, "KV", "w", DB, REC2, EV, index=_index(tmp_path, [("qwen_kvsys", "w", REC2, DB2)]))
    (lanes / "DIE-BOUND.tsv").write_text((lanes / "DIE-BOUND.tsv").read_text().rstrip("\n"))               # a torn last row
    with pytest.raises(ValueError, match="torn last row"):
        D.add(lanes, "KV", "x", DB, REC, EV, index=_index(tmp_path, [("qwen_kvsys", "x", REC, DB)]))


def test_remove_takes_every_row_of_the_unit_only(tmp_path):
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    old = "# header\nQC\tu\t%s\told\nQC\tu\t%s\tnew\nQC\tv\t%s\tkeep\nKV\tu\t%s\tother die keeps\n" % (DB, DB2, DB, DB)
    (lanes / "DIE-BOUND.tsv").write_text(old)
    gone, bak = D.remove(lanes, "QC", "u", write=False)
    assert len(gone) == 2 and (lanes / "DIE-BOUND.tsv").read_text() == old                                # dry run
    gone, bak = D.remove(lanes, "QC", "u", now=0)
    assert (lanes / "DIE-BOUND.tsv").read_text() == "# header\nQC\tv\t%s\tkeep\nKV\tu\t%s\tother die keeps\n" % (DB, DB) and bak.read_text() == old
    with pytest.raises(ValueError, match="has no row"):
        D.remove(lanes, "QC", "u")


def test_the_tally_reads_what_the_writer_wrote(tmp_path):
    """the pin written by the writer (7 columns) moves the unit exactly like a hand row; the fixture index uses the real archive die names"""
    import stage1_tally as S
    from test_stage1_tally import CACHE, X, Y, by_unit, item, seed_required_ledgers
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    idx = _index(tmp_path, [("qwen_kvsys", "a", "2" * 64, Y)])
    (lanes / "DIE-BOUND.tsv").write_text("# seeded\n")
    D.add(lanes, "KV", "a", Y, "2" * 64, EV, index=idx)
    rows = S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="2" * 64, odb_sha256=Y, generated="2")], cache, tmp_path, "t2")
    assert by_unit(rows)["a"]["odb_sha256"] == Y
