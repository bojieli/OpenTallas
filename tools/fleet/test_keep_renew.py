"""keep_renew (hub cron, every 10 min): a marker is renewed only for an entry written in the last RECENT_H hours (lane-level markers always).
Every file a test creates has ctime = the real now, which cannot be set back; the script runs SHIFT later (KEEP_RENEW_NOW) so that a file left
alone reads as SHIFT old, and os.utime moves only mtimes."""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
SHIFT = 30 * 3600
NOW = time.time() + SHIFT


def _at(p, h_ago):
    t = NOW - h_ago * 3600
    os.utime(p, (t, t))


def _entry(root, name, written_h_ago, marker_left_h, lane="LANE"):
    d = root / lane / name
    d.mkdir(parents=True)
    f = d / "out.db"
    f.write_text("x")
    _at(f, written_h_ago)
    m = d / ".ot-keep-until"
    m.write_text("%d lane hold\n" % (NOW + marker_left_h * 3600))
    return m


def _run(root, *args, **env_extra):
    env = dict(os.environ, KEEP_RENEW_ROOT=str(root), KEEP_RENEW_NOW=str(NOW), KEEP_RENEW_STATE=str(root / ".state" / "idle.json"))
    env.update(env_extra)
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "keep_renew.py")] + list(args), capture_output=True, text=True, env=env, check=True)
    return json.loads(r.stdout)


def _until(m):
    return int(m.read_text().split()[0])


def test_only_entries_written_in_the_last_24h_are_renewed(tmp_path):
    fresh = _entry(tmp_path, "fresh", 20, 2)
    stale = _entry(tmp_path, "stale", 40, 2)
    before = stale.read_text()
    out = _run(tmp_path, "--apply")
    assert out["renewed"] == 1
    assert _until(fresh) > NOW + 46 * 3600                                       # written 20 h ago: renewed to now + 47 h
    assert stale.read_text() == before                                           # untouched for 30 h (mtime 40 h): left to lapse


def test_the_marker_itself_does_not_count_as_a_write(tmp_path):
    # renew() rewrites the marker: before, that write alone made the entry "recently written" again, so a marked entry was held for ever
    m = _entry(tmp_path, "idle", 40, 2)
    _at(m, 0)                                                                    # the marker was rewritten "just now"
    before = m.read_text()
    assert _run(tmp_path, "--apply")["renewed"] == 0 and m.read_text() == before


def test_a_tree_copied_in_with_old_mtimes_counts_as_a_write(tmp_path):
    # COORD repro23: cp -a / rsync -a / tar x land files with the source's old mtimes; their ctime is the copy
    m = _entry(tmp_path, "copied", 40, 2)
    src = tmp_path / "src" / "kit" / "run"
    src.mkdir(parents=True)
    (src / "6_final.odb").write_text("db")
    for p in (src / "6_final.odb", src, src.parent):
        os.utime(p, (1, 1))
    subprocess.run(["cp", "-a", str(src.parent), str(m.parent)], check=True)
    os.utime(m.parent / "out.db", (1, 1))
    m.write_text("%d lane hold\n" % (time.time() + 2 * 3600))                     # 2 h left at the real now
    assert _run(tmp_path, "--apply", KEEP_RENEW_NOW=str(time.time()))["renewed"] == 1     # at the real now: the copy is seconds old


def test_a_write_at_any_depth_keeps_the_renewal(tmp_path):
    m = _entry(tmp_path, "deep", 40, 2)
    deep = m.parent / "a" / "b" / "c" / "d" / "e"
    deep.mkdir(parents=True)
    f = deep / "progress.log"
    f.write_text("y")
    _at(f, 1)                                                                     # 6 levels down, written an hour ago
    assert _run(tmp_path, "--apply")["renewed"] == 1


def test_a_new_sub_directory_counts_as_a_write(tmp_path):
    m = _entry(tmp_path, "mk", 40, 2)
    (m.parent / "step7").mkdir()
    _at(m.parent / "step7", 1)
    assert _run(tmp_path, "--apply")["renewed"] == 1


def test_walk_budget_spent_keeps_the_marker(tmp_path):
    m = _entry(tmp_path, "idle", 40, 2)
    out = _run(tmp_path, "--apply", KEEP_RENEW_WALK_BUDGET_S="0")
    assert out["renewed"] == 1 and _until(m) > NOW + 46 * 3600                   # cannot tell: renewed, never dropped
    m.write_text("%d lane hold\n" % (NOW + 2 * 3600))
    assert _run(tmp_path, "--apply", KEEP_RENEW_ENTRY_BUDGET_S="0")["renewed"] == 1        # the per-entry cap answers the same


def test_lane_marker_stays_renewed_unconditionally(tmp_path):
    # COORD 12-16: keep the lane-level marker unconditional until the owner rules otherwise
    _entry(tmp_path, "old", 40, 72)
    lm = tmp_path / "LANE" / ".ot-keep-until"
    lm.write_text("%d lane lease\n" % (NOW + 3600))
    assert _run(tmp_path, "--apply")["renewed"] == 1 and _until(lm) > NOW + 46 * 3600


def test_an_idle_entry_is_walked_once_per_hour_but_always_before_its_marker_lapses(tmp_path):
    m = _entry(tmp_path, "idle", 40, 5)                                            # 5 h left: the cache may answer
    assert _run(tmp_path, "--apply")["renewed"] == 0
    cache = json.loads((tmp_path / ".state" / "idle.json").read_text())
    assert str(m.parent) in cache
    f = m.parent / "late.log"
    f.write_text("z")
    _at(f, 1)                                                                     # a write the cached answer does not see
    os.utime(m.parent, ns=(cache[str(m.parent)][1][0], cache[str(m.parent)][1][0]))      # ... in a sub-tree: the entry dir itself unchanged
    assert _run(tmp_path, "--apply")["renewed"] == 0                               # within the hour: cached "idle"
    m.write_text("%d lane hold\n" % (NOW + 0.5 * 3600))                            # its last half hour: a fresh walk, never the cache
    os.utime(m.parent, ns=(cache[str(m.parent)][1][0], cache[str(m.parent)][1][0]))
    assert _run(tmp_path, "--apply")["renewed"] == 1


def test_dry_run_changes_nothing(tmp_path):
    fresh = _entry(tmp_path, "fresh", 1, 2)
    before = fresh.read_text()
    out = _run(tmp_path)
    assert out["renewed"] == 0 and fresh.read_text() == before and not (tmp_path / ".state").exists()


def test_renewal_keeps_one_tag_and_drops_a_cut_off_one(tmp_path):
    """PR #37 review: tags piled up on every renewal and the 200-char cut left a partial tag that read as lane text"""
    tag = "[renewed by FLEET keep_renew]"
    m = _entry(tmp_path, "fresh", 1, 2)
    m.write_text("%d lane hold %s %s [renewed by FLEET keep_\n" % (NOW + 2 * 3600, tag, tag))
    _run(tmp_path, "--apply")
    first = m.read_text()
    assert first.split(None, 1)[1] == "lane hold %s\n" % tag
    os.utime(m, (NOW - 47 * 3600, NOW - 47 * 3600))                  # expiring again: renewed again, still one tag
    m.write_text("%d %s" % (NOW + 3600, first.split(None, 1)[1]))
    _run(tmp_path, "--apply")
    assert m.read_text().count("renewed by") == 1
    a = _entry(tmp_path, "auto", 1, 2)
    a.write_text("%d %s\n" % (NOW + 2 * 3600, tag))                  # renewed-only marker stays text-free
    _run(tmp_path, "--apply")
    assert a.read_text().split(None, 1)[1] == tag + "\n"
