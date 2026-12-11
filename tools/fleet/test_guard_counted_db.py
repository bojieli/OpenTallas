"""FLEET 12-11 (COORD): the delete guard refuses a tree holding the database of a counted unit that is not archived; fail-open with an alert when a list cannot be read."""
import hashlib, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as g
import counted_dbs as cd

BIG = b"routed-database-bytes" * 70000      # > 1 MiB


def tree(tmp):
    t = tmp / "claude" / "LANE" / "attempt"
    (t / "results").mkdir(parents=True)
    (t / "results" / "5_2_route.odb").write_bytes(BIG)
    (t / "results" / "notes.txt").write_text("x")
    return t, hashlib.sha256(BIG).hexdigest()


def test_counted_unarchived_refused_and_archived_allowed(tmp_path):
    t, sha = tree(tmp_path)
    kw = dict(cache_path=str(tmp_path / "cache.json"), alert_path=str(tmp_path / "alerts.log"))
    why = g.counted_db_refusal(str(t), counted={sha: "unit_a"}, exported=set(), **kw)
    assert why and "unit_a" in why and "not archived" in why and sha[:12] in why
    assert g.counted_db_refusal(str(t), counted={sha: "unit_a"}, exported={sha}, **kw) is None
    # a counted sha that is not in this tree does not refuse it
    assert g.counted_db_refusal(str(t), counted={"0" * 64: "other"}, exported=set(), **kw) is None
    assert not os.path.exists(tmp_path / "alerts.log")


def test_small_or_non_odb_files_are_not_hashed(tmp_path):
    t = tmp_path / "claude" / "LANE" / "a"
    t.mkdir(parents=True)
    (t / "tiny.odb").write_bytes(b"x" * 100)
    (t / "big.dat").write_bytes(BIG)
    sha = hashlib.sha256(BIG).hexdigest()
    assert g.counted_db_refusal(str(t), counted={sha: "u"}, exported=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(tmp_path / "a.log")) is None


def test_tally_list_unreadable_allows_and_alerts(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    monkeypatch.setattr(g, "COUNTED_LIST", str(tmp_path / "no_such_counted_dbs.txt"))
    al = tmp_path / "alerts.log"
    assert g.counted_db_refusal(str(t), exported=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(al)) is None
    line = al.read_text()
    assert "FAIL-OPEN" in line and "counted_dbs.txt" in line
    # the same alert is not repeated inside 30 minutes
    g.counted_db_refusal(str(t), exported=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(al))
    assert len(al.read_text().splitlines()) == 1


def test_stale_list_allows_and_alerts(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    lst = tmp_path / "counted_dbs.txt"
    cd.build(str(_tally(tmp_path, sha)), str(lst), True, now=time.time() - 100 * 3600)
    monkeypatch.setattr(g, "COUNTED_LIST", str(lst))
    al = tmp_path / "alerts.log"
    assert g.counted_db_refusal(str(t), exported=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(al)) is None
    assert "older than" in al.read_text()


def _tally(tmp, sha, stage1="yes"):
    p = tmp / "STAGE1-TALLY.tsv"
    p.write_text("# 2026-12-11 tally\ndie\tunit\tkind\tstage1\todb_sha256\nS81\tunit_a\ttype\t%s\t%s\nS81\tunit_b\ttype\tno\t%s\n" % (stage1, sha, "1" * 64))
    return p


def test_builder_and_switch(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    tal = _tally(tmp_path, sha)
    assert cd.counted_rows(str(tal)) == {sha: ("unit_a", "S81")}      # the stage1 == no row is not counted
    lst = tmp_path / "counted_dbs.txt"
    assert cd.build(str(tal), str(lst), False) == 1
    monkeypatch.setattr(g, "COUNTED_LIST", str(lst))
    kw = dict(exported=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(tmp_path / "a.log"))
    assert g.counted_db_refusal(str(t), **kw) is None                  # '# enabled 0': the 12-06 rule is unchanged
    cd.build(str(tal), str(lst), True)
    assert "unit_a" in g.counted_db_refusal(str(t), **kw)              # enabled: refused
    monkeypatch.setenv("OT_GUARD_COUNTED_DB", "0")
    assert g.counted_db_refusal(str(t), **kw) is None                  # env switch off


def test_builder_refuses_an_empty_tally(tmp_path):
    p = tmp_path / "t.tsv"
    p.write_text("die\tunit\tkind\tstage1\todb_sha256\n")
    try:
        cd.build(str(p), str(tmp_path / "o.txt"), True)
    except SystemExit as e:
        assert "no counted rows" in str(e)
    else:
        raise AssertionError("empty tally must not write a list")


def test_warn_mode_alerts_and_does_not_refuse(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    tal = _tally(tmp_path, sha)
    lst = tmp_path / "counted_dbs.txt"
    cd.build(str(tal), str(lst), 2)
    monkeypatch.setattr(g, "COUNTED_LIST", str(lst))
    al = tmp_path / "a.log"
    kw = dict(exported=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(al))
    assert g.counted_db_refusal(str(t), **kw) is None                  # WARN: the delete proceeds
    line = al.read_text()
    assert "WARN" in line and "unit_a" in line and sha[:12] in line and "5_2_route.odb" in line
    assert g.counted_db_refusal(str(t), exported={sha}, cache_path=str(tmp_path / "c.json"), alert_path=str(tmp_path / "b.log")) is None
    assert not os.path.exists(tmp_path / "b.log")                      # archived: no alert
    cd.build(str(tal), str(lst), 1)
    assert "unit_a" in g.counted_db_refusal(str(t), **kw)              # REFUSE stays available behind its own switch
