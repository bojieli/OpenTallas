"""FLEET 12-11 (COORD): the delete guard refuses a tree holding the database of a counted unit that is not archived; fail-closed when a list is missing or unparseable; a stale parseable list is still used, with an alert."""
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
    why = g.counted_db_refusal(str(t), counted={sha: "unit_a"}, archived=set(), **kw)
    assert why and "unit_a" in why and "not archived" in why and sha[:12] in why
    assert g.counted_db_refusal(str(t), counted={sha: "unit_a"}, archived={sha}, **kw) is None
    # a counted sha that is not in this tree does not refuse it
    assert g.counted_db_refusal(str(t), counted={"0" * 64: "other"}, archived=set(), **kw) is None
    assert not os.path.exists(tmp_path / "alerts.log")


def test_small_or_non_odb_files_are_not_hashed(tmp_path):
    t = tmp_path / "claude" / "LANE" / "a"
    t.mkdir(parents=True)
    (t / "tiny.odb").write_bytes(b"x" * 100)
    (t / "big.dat").write_bytes(BIG)
    sha = hashlib.sha256(BIG).hexdigest()
    assert g.counted_db_refusal(str(t), counted={sha: "u"}, archived=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(tmp_path / "a.log")) is None


def test_tally_list_unreadable_refuses_and_alerts(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    monkeypatch.setattr(g, "COUNTED_LIST", str(tmp_path / "no_such_counted_dbs.txt"))
    al = tmp_path / "alerts.log"
    why = g.counted_db_refusal(str(t), archived=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(al))
    assert why and "fail closed" in why and "5_2_route.odb" in why
    assert "FAIL-CLOSED" in al.read_text() and "counted_dbs.txt" in al.read_text()
    g.counted_db_refusal(str(t), archived=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(al))
    assert len(al.read_text().splitlines()) == 1             # the alert is not repeated inside 30 minutes


def test_unreadable_list_does_not_block_trees_without_odb(tmp_path, monkeypatch):
    t = tmp_path / "claude" / "LANE" / "a"
    t.mkdir(parents=True)
    (t / "notes.txt").write_text("x")
    monkeypatch.setattr(g, "COUNTED_LIST", str(tmp_path / "missing.txt"))
    assert g.counted_db_refusal(str(t), archived=set(), alert_path=str(tmp_path / "a.log")) is None


def test_stale_list_is_used_and_refuses_only_matching_shas(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    lst = tmp_path / "counted_dbs.txt"
    monkeypatch.setattr(g, "COUNTED_LIST", str(lst))
    al = tmp_path / "alerts.log"
    kw = dict(archived=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(al))
    cd.build(str(_tally(tmp_path, sha)), str(lst), True, now=time.time() - 100 * 3600)
    why = g.counted_db_refusal(str(t), **kw)
    assert why and "not archived" in why and "unit_a" in why           # the stale list still refuses its matching sha
    assert "counted_dbs.txt is" in al.read_text() and "h old" in al.read_text()
    cd.build(str(_tally(tmp_path, "2" * 64)), str(lst), True, now=time.time() - 100 * 3600)
    assert g.counted_db_refusal(str(t), **kw) is None                  # a non-matching tree is not refused by a stale list


def _arch_row(sha):
    return "%s\tagidock\t/archive/opentallas-signed-1114/s81/u/6_final.odb\t%d\t%d\n" % (sha, len(BIG), time.time())


def test_lists_older_than_bound_alert_and_old_archived_list_releases_nothing(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    lst, arl = tmp_path / "counted_dbs.txt", tmp_path / "archived_dbs.txt"
    monkeypatch.setattr(g, "COUNTED_LIST", str(lst))
    monkeypatch.setattr(g, "ARCHIVED_LIST", str(arl))
    al = tmp_path / "alerts.log"
    kw = dict(cache_path=str(tmp_path / "c.json"), alert_path=str(al))
    cd.build(str(_tally(tmp_path, sha)), str(lst), True, now=time.time() - 1 * 3600)
    arl.write_text("# archived-bytes-verified %d\n" % (time.time() - 1 * 3600))
    assert g.counted_db_refusal(str(t), **kw)
    assert not al.exists()                                             # both under 12h: silent
    arl.write_text("# archived-bytes-verified %d\n%s" % (time.time() - 20 * 3600, _arch_row(sha)))
    why = g.counted_db_refusal(str(t), **kw)                           # an old verification is not reused: the listed sha is refused
    assert why and "untrusted" in why and "h old" in why
    assert "FAIL-CLOSED" in al.read_text() and "archived_dbs.txt is" in al.read_text()
    cd.build(str(_tally(tmp_path, sha)), str(lst), True, now=time.time() - 30 * 3600)
    g.counted_db_refusal(str(t), **kw)
    assert "counted_dbs.txt is" in al.read_text()
    arl.write_text("# archived-bytes-verified %d\n%s" % (time.time(), _arch_row(sha)))
    assert g.counted_db_refusal(str(t), **kw) is None                  # the same sha verified archived releases it


def test_unparseable_list_fails_closed(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    lst = tmp_path / "counted_dbs.txt"
    lst.write_text("garbage\n")
    monkeypatch.setattr(g, "COUNTED_LIST", str(lst))
    why = g.counted_db_refusal(str(t), archived=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(tmp_path / "a.log"))
    assert why and "fail closed" in why


def test_old_cron_warn_flag_still_builds(tmp_path):
    import subprocess
    out = tmp_path / "o.txt"
    r = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "counted_dbs.py"), "--warn",
                        "--tally", str(_tally(tmp_path, "3" * 64)), "--out", str(out)], capture_output=True, text=True)
    assert r.returncode == 0 and out.read_text().startswith("# built")


def test_missing_archived_list_refuses(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    monkeypatch.setattr(g, "ARCHIVED_LIST", str(tmp_path / "no_archived.txt"))
    why = g.counted_db_refusal(str(t), counted={sha: "u"}, cache_path=str(tmp_path / "c.json"), alert_path=str(tmp_path / "a.log"))
    assert why and "untrusted" in why and "unreadable" in why


def _tally(tmp, sha, stage1="yes"):
    p = tmp / "STAGE1-TALLY.tsv"
    p.write_text("# 2026-12-11 tally\ndie\tunit\tkind\tstage1\todb_sha256\nS81\tunit_a\ttype\t%s\t%s\nS81\tunit_b\ttype\tno\t%s\n" % (stage1, sha, "1" * 64))
    return p


def test_header_values_off_and_warn_no_longer_weaken(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    tal = _tally(tmp_path, sha)
    assert cd.counted_rows(str(tal)) == {sha: ("unit_a", "S81")}      # the stage1 == no row is not counted
    lst = tmp_path / "counted_dbs.txt"
    monkeypatch.setattr(g, "COUNTED_LIST", str(lst))
    kw = dict(archived=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(tmp_path / "a.log"))
    for mode in (0, 1, 2):
        assert cd.build(str(tal), str(lst), mode) == 1
        assert "unit_a" in g.counted_db_refusal(str(t), **kw)
    assert g.counted_db_refusal(str(t), archived={sha}, cache_path=kw["cache_path"], alert_path=kw["alert_path"]) is None


def test_env_override_is_gone(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    monkeypatch.setenv("OT_GUARD_COUNTED_DB", "0")
    assert g.counted_db_refusal(str(t), counted={sha: "u"}, archived=set(), cache_path=str(tmp_path / "c.json"), alert_path=str(tmp_path / "a.log"))


def test_single_odb_file_target_refused(tmp_path):
    t, sha = tree(tmp_path)
    f = t / "results" / "5_2_route.odb"
    kw = dict(cache_path=str(tmp_path / "c.json"), alert_path=str(tmp_path / "a.log"))
    assert "unit_a" in g.counted_db_refusal(str(f), counted={sha: "unit_a"}, archived=set(), **kw)
    assert g.counted_db_refusal(str(f), counted={sha: "unit_a"}, archived={sha}, **kw) is None


def test_hash_bound_fails_closed_and_warm_cache_clears_it(tmp_path, monkeypatch):
    t, sha = tree(tmp_path)
    cp = str(tmp_path / "c.json")
    kw = dict(counted={"0" * 64: "other"}, archived=set(), cache_path=cp, alert_path=str(tmp_path / "a.log"))
    monkeypatch.setattr(g, "COUNTED_HASH_MAX_BYTES", 1000)
    why = g.counted_db_refusal(str(t), **kw)
    assert why and "hash bound" in why
    monkeypatch.setattr(g, "COUNTED_HASH_MAX_BYTES", 1 << 40)
    assert g.warm_odb_cache([str(t)], cache_path=cp) == 1
    monkeypatch.setattr(g, "COUNTED_HASH_MAX_BYTES", 1000)
    assert g.counted_db_refusal(str(t), **kw) is None                  # cached: no on-demand hashing needed


def test_builder_refuses_an_empty_tally(tmp_path):
    p = tmp_path / "t.tsv"
    p.write_text("die\tunit\tkind\tstage1\todb_sha256\n")
    try:
        cd.build(str(p), str(tmp_path / "o.txt"), True)
    except SystemExit as e:
        assert "no counted rows" in str(e)
    else:
        raise AssertionError("empty tally must not write a list")


def test_warm_budget_stops_new_hashes_and_cli_passes_it(tmp_path):
    import subprocess
    t, sha = tree(tmp_path)
    cp = str(tmp_path / "c.json")
    assert g.warm_odb_cache([str(t)], cache_path=cp, budget_s=-1) == 0         # budget spent: no new file is started
    assert g.warm_odb_cache([str(t)], cache_path=cp, budget_s=60) == 1
    r = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "counted_dbs.py"), "--warm", str(t),
                        "--warm-budget-s", "-1"], capture_output=True, text=True, env=dict(os.environ, HOME=str(tmp_path / "h")))
    assert r.returncode == 0 and "hashed 0 new" in r.stdout
