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


def _gate(tmp_path):
    """the evidence file EV cites, under the coord tree (the parent of lanes/)"""
    f = tmp_path / "lanes" / "evidence" / "KV-PV-STRAP" / "gate.txt"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("gate PASS\n")
    return f


def _index(tmp_path, rows):
    head = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"
    body = "".join("\t".join([d, e, "t", r, "", "", "1", sha, "", "", "", ""]) + "\n" for d, e, r, sha in rows)
    p = tmp_path / "idx.json"
    p.write_text(json.dumps({"agidock_index_tsv": head + body}))
    return p


def test_add_is_dry_run_validated_atomic_and_backed_up(tmp_path):
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB), ("qwen_kvsys", "u", REC2, DB2)])
    lanes = tmp_path / "lanes"
    _gate(tmp_path)
    (lanes / "DIE-BOUND.tsv").write_text("# header\nQC\tother\t%s\told 4-column row\n" % DB)
    before = (lanes / "DIE-BOUND.tsv").read_text()
    row, bak = D.add(lanes, "KV", "u", DB, REC, EV, index=idx, write=False, author="t")
    assert bak is None and (lanes / "DIE-BOUND.tsv").read_text() == before                          # dry run touches nothing
    row, bak = D.add(lanes, "KV", "u", DB, REC, EV, index=idx, author="count-audit", now=0)
    import hashlib
    assert row.split("\t") == ["KV", "u", DB, EV, REC, "count-audit", "1970-01-01T00:00:00Z", hashlib.sha256(b"gate PASS\n").hexdigest(), "lanes/evidence/KV-PV-STRAP/gate.txt"]
    assert (lanes / "DIE-BOUND.tsv").read_text() == before + row + "\n" and bak.read_text() == before    # old rows byte-identical, backup kept
    assert not list(lanes.glob(".DIE-BOUND.tsv.tmp"))                                                      # renamed over, nothing left


def test_the_refusals(tmp_path):
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB), ("qwen_kvsys", "u", REC2, DB2)])
    lanes = tmp_path / "lanes"
    _gate(tmp_path)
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
    _gate(tmp_path)
    idx = _index(tmp_path, [("qwen_kvsys", "a", "2" * 64, Y)])
    (lanes / "DIE-BOUND.tsv").write_text("# seeded\n")
    D.add(lanes, "KV", "a", Y, "2" * 64, EV, index=idx)
    (lanes / "DIE-FIT.tsv").write_text("# seeded\nKV\ta\tyes\tno\t%s\tFITS\t0\t0\t0\n" % Y[:12])        # the pin moves a unit only onto a database DIE-FIT says FITS (R86 P28)
    rows = S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="2" * 64, odb_sha256=Y, generated="2")], cache, tmp_path, "t2")
    assert by_unit(rows)["a"]["odb_sha256"] == Y


def test_the_evidence_must_cite_a_real_first_path(tmp_path):
    """follow-up of #328: the evidence was free text"""
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB)])
    lanes = tmp_path / "lanes"
    _gate(tmp_path)
    (tmp_path / "lanes" / "evidence" / "EMPTY.txt").write_text("")
    for ev, why in (("gate PASS, a long text with no path at all", "cites no path"), ("gate PASS lanes/evidence/NOT-THERE.txt, 0 new markers", "does not exist as a file"),
                    ("gate PASS lanes/evidence/NOT-THERE.txt and lanes/evidence/KV-PV-STRAP/gate.txt", "FIRST path"), ("gate PASS lanes/evidence/EMPTY.txt ok", "is empty"),
                    ("gate PASS ../outside/x.txt and more words", "outside the coord tree")):
        with pytest.raises(ValueError, match=why):
            D.add(lanes, "KV", "u", DB, REC, ev, index=idx)


def test_a_backup_is_never_overwritten_within_one_second_and_the_default_author_is_set(tmp_path):
    """follow-up of #328: the .bak name had one-second resolution: a remove then an add in the same second clobbered the first backup"""
    import getpass
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB)])
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    _gate(tmp_path)
    (lanes / "DIE-BOUND.tsv").write_text("# header\nKV\tu\t%s\tfirst pin\n" % DB)
    _gone, bak1 = D.remove(lanes, "KV", "u", now=5)
    state1 = bak1.read_text()
    row, bak2 = D.add(lanes, "KV", "u", DB, REC, EV, index=idx, now=5)                                  # the same second
    assert bak1 != bak2 and bak1.read_text() == state1 and "first pin" in state1                       # the first backup is intact, the second has its own name
    _gone, bak3 = D.remove(lanes, "KV", "u", now=5)
    assert len({bak1, bak2, bak3}) == 3 and bak2.read_text().count("\n") == 1                         # three writes in one second, three backups
    assert row.split("\t")[5] == getpass.getuser() and row.split("\t")[5]                              # the default author is the uid, never blank


def test_remove_refuses_a_torn_last_row_and_add_takes_the_lock(tmp_path):
    import fcntl
    import threading
    import time
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB)])
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    _gate(tmp_path)
    (lanes / "DIE-BOUND.tsv").write_text("# header\nKV\tu\t%s\tpin" % DB)                               # no trailing newline
    with pytest.raises(ValueError, match="torn last row"):
        D.remove(lanes, "KV", "u")
    (lanes / "DIE-BOUND.tsv").write_text("# header\n")
    done = []
    with open(lanes / ".die-bound.lock", "w") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        t = threading.Thread(target=lambda: (D.add(lanes, "KV", "u", DB, REC, EV, index=idx), done.append(1)), daemon=True)
        t.start()
        time.sleep(0.4)
        assert not done                                                                                    # blocked while the lock is held
    t.join(5)
    assert done


def test_the_cli_is_dry_run_unless_write_and_remove_says_all(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("COUNT_COORD_ALLOW_NONHUB", "1")
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB)])
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    _gate(tmp_path)
    (lanes / "DIE-BOUND.tsv").write_text("# header\n")
    argv = ["add", "--coord", str(tmp_path), "--index", str(idx), "--die", "KV", "--unit", "u", "--db", DB, "--record", REC, "--evidence", EV]
    assert D.main(argv) == 0 and (lanes / "DIE-BOUND.tsv").read_text() == "# header\n" and "DRY RUN" in capsys.readouterr().out      # no --write: nothing written
    assert D.main(argv + ["--write"]) == 0 and "kv" not in (lanes / "DIE-BOUND.tsv").read_text() and "\tu\t" in (lanes / "DIE-BOUND.tsv").read_text()
    capsys.readouterr()
    assert D.main(["remove", "--coord", str(tmp_path), "--die", "KV", "--unit", "u"]) == 0 and "\tu\t" in (lanes / "DIE-BOUND.tsv").read_text()   # dry run again
    with pytest.raises(SystemExit):
        D.main(["--help"])
    assert "ALL rows of the unit" in capsys.readouterr().out


def test_a_lanes_ledger_is_not_evidence_the_path_guard_and_the_remove_lock(tmp_path):
    """follow-up of #327 / #334 nits: DIE-BOUND.tsv (any ledger directly under lanes/) accepted as evidence; the path-escape guard and the remove lock were untested"""
    import fcntl
    import threading
    import time
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB)])
    lanes = tmp_path / "lanes"
    _gate(tmp_path)
    (lanes / "DIE-BOUND.tsv").write_text("# the ledger\nKV\tu\t%s\tpin\n" % DB)
    (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text("# another ledger\n")
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "x.txt").write_text("a real file outside the coord tree\n")
    inner = tmp_path / "coordx"                                                                        # the coord tree; ../outside/x.txt is a real file ABOVE it
    (inner / "lanes").mkdir(parents=True)
    (inner / "lanes" / "DIE-BOUND.tsv").write_text("# a ledger\n")
    (inner / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text("# another ledger\n")
    for ev, why in (("gate PASS lanes/DIE-BOUND.tsv ok", "is not evidence"), ("gate PASS lanes/COUNT-DO-NOT-COUNT.tsv ok", "is not evidence"),
                    ("gate PASS ../outside/x.txt ok", "outside the coord tree")):                    # a REAL file outside the tree is not evidence
        with pytest.raises(ValueError, match=why):
            D.add(tmp_path / "w" / "lanes", "KV", "u", DB, REC, ev, index=idx, coord=inner)
    rows = (lanes / "DIE-BOUND.tsv").read_text()
    D.remove(lanes, "KV", "u", write=False)                                                            # a dry run creates no lock file
    assert not (lanes / ".die-bound.lock").exists() and (lanes / "DIE-BOUND.tsv").read_text() == rows
    done = []
    with open(lanes / ".die-bound.lock", "w") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        t = threading.Thread(target=lambda: (D.remove(lanes, "KV", "u"), done.append(1)), daemon=True)
        t.start()
        time.sleep(0.4)
        assert not done and (lanes / "DIE-BOUND.tsv").read_text() == rows                              # remove waits for the lock
    t.join(5)
    assert done


def test_the_die_bound_evidence_follows_the_allow_list(tmp_path):
    idx = _index(tmp_path, [("qwen_kvsys", "u", REC, DB)])
    root = tmp_path / "coord"
    for dd in ("lanes/evidence/X", "lanes/sub"):
        (root / dd).mkdir(parents=True)
    (root / "lanes" / "DIE-BOUND.tsv").write_text("# a ledger\n")
    (root / "lanes/evidence/X/copy.txt").write_text("# a ledger\n")                                          # a byte copy under evidence/
    (root / "lanes/sub/f.txt").write_text("x\n")
    (root / "DIE-BOUND.tsv").write_text("root\n")
    for cite, why in (("lanes/evidence/X/copy.txt", "byte copy of the ledger"), ("lanes/sub/f.txt", "must live under"), ("./DIE-BOUND.tsv", "must live under")):
        with pytest.raises(ValueError, match=why):
            D.add(tmp_path / "w" / "lanes", "KV", "u", DB, REC, "gate PASS %s ok, 0 new markers" % cite, index=idx, coord=root)

