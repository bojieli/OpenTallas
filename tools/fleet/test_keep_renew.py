"""keep_renew (hub cron, every 10 min): a marker is renewed only for an entry written in the last RECENT_H hours."""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))


def _entry(root, name, written_h_ago, marker_left_h):
    d = root / "LANE" / name
    d.mkdir(parents=True)
    f = d / "out.db"
    f.write_text("x")
    t = time.time() - written_h_ago * 3600
    os.utime(f, (t, t))
    m = d / ".ot-keep-until"
    m.write_text("%d lane hold\n" % (time.time() + marker_left_h * 3600))
    return m


def _run(root, *args, **env_extra):
    env = dict(os.environ, KEEP_RENEW_ROOT=str(root), **env_extra)
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "keep_renew.py")] + list(args), capture_output=True, text=True, env=env, check=True)
    return json.loads(r.stdout)


def test_only_entries_written_in_the_last_24h_are_renewed(tmp_path):
    fresh = _entry(tmp_path, "fresh", 20, 2)
    stale = _entry(tmp_path, "stale", 30, 2)
    before = stale.read_text()
    out = _run(tmp_path, "--apply")
    assert out["renewed"] == 1
    assert int(fresh.read_text().split()[0]) > time.time() + 46 * 3600          # written 20 h ago: renewed to now + 47 h
    assert stale.read_text() == before                                           # written 30 h ago: left to lapse at its own expiry


def test_the_marker_itself_does_not_count_as_a_write(tmp_path):
    # renew() rewrites the marker: before, that write alone made the entry "recently written" again, so a marked entry was held for ever
    m = _entry(tmp_path, "idle", 30, 2)
    os.utime(m, None)                                                            # the marker was rewritten just now
    before = m.read_text()
    assert _run(tmp_path, "--apply")["renewed"] == 0 and m.read_text() == before


def test_a_write_at_any_depth_keeps_the_renewal(tmp_path):
    m = _entry(tmp_path, "deep", 30, 2)
    deep = m.parent / "a" / "b" / "c" / "d" / "e"
    deep.mkdir(parents=True)
    (deep / "progress.log").write_text("y")                                       # 6 levels down, written now
    assert _run(tmp_path, "--apply")["renewed"] == 1


def test_walk_budget_spent_keeps_the_marker(tmp_path):
    m = _entry(tmp_path, "idle", 30, 2)
    out = _run(tmp_path, "--apply", KEEP_RENEW_WALK_BUDGET_S="0")
    assert out["renewed"] == 1 and int(m.read_text().split()[0]) > time.time() + 46 * 3600     # cannot tell: renewed, never dropped
    m.write_text("%d lane hold\n" % (time.time() + 2 * 3600))
    assert _run(tmp_path, "--apply", KEEP_RENEW_ENTRY_BUDGET_S="0")["renewed"] == 1        # the per-entry cap answers the same


def test_a_new_sub_directory_counts_as_a_write(tmp_path):
    m = _entry(tmp_path, "mk", 30, 2)
    (m.parent / "step7").mkdir()                                                  # written now, holds no file yet
    assert _run(tmp_path, "--apply")["renewed"] == 1


def test_lane_marker_is_renewed_only_while_the_lane_is_written(tmp_path):
    _entry(tmp_path, "old", 30, 72)                                               # entry marker still far from expiry
    lm = tmp_path / "LANE" / ".ot-keep-until"
    lm.write_text("%d lane lease\n" % (time.time() + 3600))
    t = time.time() - 30 * 3600
    os.utime(tmp_path / "LANE" / "old", (t, t))
    before = lm.read_text()
    assert _run(tmp_path, "--apply")["renewed"] == 0 and lm.read_text() == before     # idle lane: the lease runs out
    (tmp_path / "LANE" / "old" / "new.log").write_text("w")
    assert _run(tmp_path, "--apply")["renewed"] == 1 and lm.read_text() != before


def test_dry_run_changes_nothing(tmp_path):
    fresh = _entry(tmp_path, "fresh", 1, 2)
    before = fresh.read_text()
    out = _run(tmp_path)
    assert out["renewed"] == 0 and fresh.read_text() == before
