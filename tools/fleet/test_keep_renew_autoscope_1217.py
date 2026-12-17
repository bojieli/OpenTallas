"""FLEET-FIX 12-17 (COORD, hub disk): keep_renew's AUTO marker ("new lane-root entry < 24 h, auto marker") is a short bridge for work being written, not a lease:
never on reviewer scratch, at most 32 h after the entry's last write, not under the disk alarm, not in a lane the live-lane registry does not list, and the run
reports how many auto markers exist and the GB they protect.  Harness as in test_keep_renew.py (ctime cannot be set back: the script runs SHIFT later)."""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
SHIFT = 30 * 3600
NOW = time.time() + SHIFT
AUTO = "[FLEET keep_renew: new lane-root entry < 24 h, auto marker]"
H = 3600


def _at(p, h_ago):
    t = NOW - h_ago * H
    os.utime(p, (t, t))


def _entry(root, lane, name, written_h_ago, marker=None, size=1):
    """marker = (hours left, text) or None"""
    d = root / lane / name
    d.mkdir(parents=True)
    f = d / "out.db"
    f.write_text("x" * size)
    _at(f, written_h_ago)
    m = d / ".ot-keep-until"
    if marker:
        m.write_text("%d %s\n" % (NOW + marker[0] * H, marker[1]))
    return d, m


def _run(root, *args, **env):
    e = dict(os.environ, KEEP_RENEW_ROOT=str(root), KEEP_RENEW_NOW=str(NOW), KEEP_RENEW_STATE=str(root / ".state" / "idle.json"), KEEP_RENEW_DISK_ALARM_GB="0")
    e.update(env)
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "keep_renew.py")] + list(args), capture_output=True, text=True, env=e, check=True)
    return json.loads(r.stdout)


def _until(m):
    return int(m.read_text().split()[0])


def _rows(out, tag):
    return [r for r in out["rows"] if r[2].startswith(tag)]


# ---- creation
def test_a_new_entry_gets_an_auto_marker_of_8_hours_not_30(tmp_path):
    d, m = _entry(tmp_path, "LANE", "fresh", 1)
    out = _run(tmp_path, "--apply")
    assert m.exists() and AUTO in m.read_text()
    assert abs(_until(m) - (NOW + 8 * H)) < 5
    assert out["auto"]["markers"] == 1


def test_no_auto_marker_on_review_lanes_or_entries_or_flagged_scratch(tmp_path):
    a, ma = _entry(tmp_path, "review-178", "coord", 1)
    b, mb = _entry(tmp_path, "REVIEW-PR50-scratch", "head", 1)
    c, mc = _entry(tmp_path, "LANE", "review-out", 1)
    d, md = _entry(tmp_path, "LANE", "flagged", 1)
    (d / ".no-auto-keep").write_text("")
    e, me = _entry(tmp_path, "LANE", "scr", 1)
    (e / ".scratch").write_text("")
    f, mf = _entry(tmp_path, "FLAGLANE", "x", 1)
    (tmp_path / "FLAGLANE" / ".scratch").write_text("")
    g, mg = _entry(tmp_path, "LANE", "real", 1)
    out = _run(tmp_path, "--apply")
    assert [x.exists() for x in (ma, mb, mc, md, me, mf)] == [False] * 6
    assert mg.exists()                                                           # an ordinary entry still gets one
    assert out["auto"]["skipped_scratch"] == 6


def test_existing_auto_markers_on_scratch_are_removed_but_human_markers_are_not(tmp_path):
    a, ma = _entry(tmp_path, "review-178", "coord", 1, (20, AUTO))
    b, mb = _entry(tmp_path, "review-178", "pinned", 1, (20, "lane hold: a reviewer asked for this"))
    out = _run(tmp_path, "--apply")
    assert not ma.exists() and mb.exists()                                       # only keep_renew's own marker goes
    assert out["auto"]["removed_scratch"] == 1
    assert _rows(out, "AUTO-REMOVED-SCRATCH")


# ---- renewal horizon
def test_an_auto_marker_is_renewed_to_8_hours_when_under_4_hours_are_left(tmp_path):
    d, m = _entry(tmp_path, "LANE", "w", 20, (3, AUTO))
    _run(tmp_path, "--apply")
    assert abs(_until(m) - (NOW + 8 * H)) < 5                                    # not now + 47 h


def test_an_auto_marker_with_more_than_4_hours_left_is_not_rewritten(tmp_path):
    d, m = _entry(tmp_path, "LANE", "w", 20, (4.5, AUTO))
    before = m.read_text()
    _run(tmp_path, "--apply")
    assert m.read_text() == before


def test_the_worst_case_is_32_hours_after_the_last_write(tmp_path):
    d, m = _entry(tmp_path, "LANE", "w", 23.9, (1, AUTO))                        # renewed in the last minutes of its 24 h window
    _run(tmp_path, "--apply")
    last_write = NOW - 23.9 * H
    assert _until(m) - last_write <= 32 * H + 5


def test_an_auto_marker_is_not_renewed_when_the_entry_was_not_written_in_24_hours(tmp_path):
    d, m = _entry(tmp_path, "LANE", "idle", 40, (1, AUTO))
    before = m.read_text()
    _run(tmp_path, "--apply")
    assert m.read_text() == before


def test_a_long_old_auto_marker_on_an_idle_entry_is_clamped(tmp_path):
    d, m = _entry(tmp_path, "LANE", "idle", 40, (40, AUTO))
    out = _run(tmp_path, "--apply")
    assert abs(_until(m) - (NOW + 8 * H)) < 5
    assert out["auto"]["clamped"] == 1


def test_a_long_auto_marker_on_an_active_entry_is_left(tmp_path):
    d, m = _entry(tmp_path, "LANE", "busy", 1, (40, AUTO))
    before = m.read_text()
    _run(tmp_path, "--apply")
    assert m.read_text() == before


def test_human_and_lane_markers_keep_the_old_47_hour_renewal(tmp_path):
    d, m = _entry(tmp_path, "LANE", "held", 20, (2, "lane hold"))
    _run(tmp_path, "--apply")
    assert _until(m) > NOW + 46 * H


# ---- disk alarm
def test_under_the_disk_alarm_no_auto_marker_is_created_or_renewed(tmp_path):
    d1, m1 = _entry(tmp_path, "LANE", "new", 1)
    d2, m2 = _entry(tmp_path, "LANE", "old", 20, (1, AUTO))
    before = m2.read_text()
    out = _run(tmp_path, "--apply", KEEP_RENEW_DISK_ALARM_GB="1000000000")
    assert not m1.exists() and m2.read_text() == before
    assert out["auto"]["low_disk"] is True and out["auto"]["skipped_disk"] == 2


def test_the_disk_alarm_leaves_human_markers_alone(tmp_path):
    d, m = _entry(tmp_path, "LANE", "held", 20, (2, "lane hold"))
    _run(tmp_path, "--apply", KEEP_RENEW_DISK_ALARM_GB="1000000000")
    assert _until(m) > NOW + 46 * H


# ---- registry
def test_a_lane_missing_from_the_registry_gets_no_new_auto_marker(tmp_path):
    a, ma = _entry(tmp_path, "LIVE-LANE", "x", 1)
    b, mb = _entry(tmp_path, "GONE-LANE", "x", 1)
    reg = tmp_path / "LIVE-LANES.tsv"
    reg.write_text("lane\tdie\tclasses\tagent\tlast_post\tstatus\n" "LIVE-LANE\tS81\t\t-\t2026-12-17 06:00\tlive\n" "GONE-LANE\tS81\t\t-\t2026-12-01 06:00\tdead\n")
    out = _run(tmp_path, "--apply", "--live-lanes", str(reg))
    assert ma.exists() and not mb.exists()
    assert out["auto"]["skipped_unregistered"] == 1 and out["auto"]["registry"] == 1


def test_without_a_registry_every_lane_is_eligible(tmp_path):
    a, ma = _entry(tmp_path, "ANY-LANE", "x", 1)
    _run(tmp_path, "--apply")
    assert ma.exists()


# ---- report
def test_the_run_reports_the_count_and_the_protected_gb(tmp_path):
    d, m = _entry(tmp_path, "LANE", "big", 1)
    with open(d / "sparse.bin", "wb") as f:
        f.truncate(2 * 1024 ** 3)                                                # 2 GiB apparent, no blocks
    _entry(tmp_path, "LANE", "small", 1)
    out = _run(tmp_path, "--apply")
    assert out["auto"]["markers"] == 2 and out["auto"]["measured"] == 2 and out["auto"]["unmeasured"] == 0
    assert 2.0 <= out["auto"]["protected_gb"] < 2.1
    assert "free_gb" in out["auto"]


def test_a_dry_run_changes_nothing(tmp_path):
    d, m = _entry(tmp_path, "review-x", "y", 1, (20, AUTO))
    d2, m2 = _entry(tmp_path, "LANE", "z", 1)
    before = m.read_text()
    _run(tmp_path)
    assert m.read_text() == before and not m2.exists()


def test_the_hub_can_pass_the_live_lanes_inline(tmp_path):
    a, ma = _entry(tmp_path, "LIVE-LANE", "x", 1)
    b, mb = _entry(tmp_path, "GONE-LANE", "x", 1)
    out = _run(tmp_path, "--apply", "--live-lanes-csv", "LIVE-LANE,OTHER")
    assert ma.exists() and not mb.exists() and out["auto"]["registry"] == 2


def test_keep_renew_all_passes_the_registry_only_when_asked_and_fresh(tmp_path):
    sh = open(os.path.join(HERE, "keep_renew_all.sh")).read()
    assert 'KEEP_RENEW_REGISTRY:-0}" = 1' in sh and "-lt 10800" in sh and "--live-lanes-csv" in sh
    tsv = tmp_path / "LIVE-LANES.tsv"
    tsv.write_text("lane\tdie\tclasses\tagent\tlast_post\tstatus\nA-1\tS81\t\t-\tx\tlive\nB 2\tS81\t\t-\tx\tlive\nC-3\tS81\t\t-\tx\tdead\n")
    frag = sh[sh.index('REG=""'):sh.index("out=$(mktemp -d)")]
    def reg(**env):
        return subprocess.run(["bash", "-c", frag + 'printf "%s" "$REG"'], capture_output=True, text=True, env=dict(os.environ, **env)).stdout
    assert reg() == ""                                                           # off by default
    assert reg(KEEP_RENEW_REGISTRY="1", LIVE_LANES_TSV=str(tsv)) == "A-1"        # live only, odd names dropped
    old = time.time() - 4 * H
    os.utime(tsv, (old, old))
    assert reg(KEEP_RENEW_REGISTRY="1", LIVE_LANES_TSV=str(tsv)) == ""           # older than 3 h: fail open


def test_the_role_is_explicit_a_build_host_with_coord_lanes_is_still_a_build_host(tmp_path):
    # PR-REVIEW-190 B1: ~/coord/lanes exists on epyc8/9/10/14 too; only --role hub / KEEP_RENEW_ROLE=hub measures "/" with the 100 GB hub floor
    home = tmp_path / "home"
    (home / "coord" / "lanes").mkdir(parents=True)
    root = tmp_path / "scratch"
    root.mkdir()
    base = dict(KEEP_RENEW_DISK_ALARM_GB="", HOME=str(home))
    build = _run(root, "--apply", **base)["auto"]
    assert (build["disk_path"], build["disk_alarm_gb"], build["hub"], build["role"]) == (str(root), 150.0, False, "build")
    hub = _run(root, "--apply", "--role", "hub", **base)["auto"]
    assert (hub["disk_path"], hub["disk_alarm_gb"], hub["hub"]) == ("/", 100.0, True)
    hub2 = _run(root, "--apply", KEEP_RENEW_ROLE="hub", **base)["auto"]
    assert hub2["hub"] is True
    over = _run(root, "--apply", "--role", "hub", KEEP_RENEW_DISK_PATH=str(root), KEEP_RENEW_DISK_ALARM_GB="7", HOME=str(home))["auto"]
    assert (over["disk_path"], over["disk_alarm_gb"]) == (str(root), 7.0)


def test_the_alarm_reads_the_configured_path_not_the_scratch_root(tmp_path):
    d, m = _entry(tmp_path, "LANE", "new", 1)
    out = _run(tmp_path, "--apply", KEEP_RENEW_DISK_PATH="/", KEEP_RENEW_DISK_ALARM_GB="1000000000")
    assert out["auto"]["low_disk"] is True and not m.exists()
    out = _run(tmp_path, "--apply", KEEP_RENEW_DISK_PATH=str(tmp_path), KEEP_RENEW_DISK_ALARM_GB="0")
    assert out["auto"]["low_disk"] is False and m.exists()


def test_reviewed_tiles_is_not_scratch_but_review_dash_and_REVIEW_underscore_are(tmp_path):
    # PR-REVIEW-190 N1: the word must be followed by a separator
    a, ma = _entry(tmp_path, "LANE", "reviewed_tiles", 1)
    b, mb = _entry(tmp_path, "LANE", "review-x", 1)
    c, mc = _entry(tmp_path, "LANE", "REVIEW_x", 1)
    d, md = _entry(tmp_path, "reviewers", "x", 1)
    _run(tmp_path, "--apply")
    assert ma.exists() and md.exists() and not mb.exists() and not mc.exists()


def test_a_human_marker_that_mentions_keep_renew_and_the_phrase_is_not_an_auto_marker(tmp_path):
    # PR-REVIEW-190 B2: it was clamped 40 -> 6 h, and one in a review-* lane was deleted
    text = "owner hold: new lane-root entry kept by hand, see keep_renew notes"
    a, ma = _entry(tmp_path, "LANE", "idle", 40, (40, text))
    b, mb = _entry(tmp_path, "review-x", "pinned", 1, (20, text))
    before = ma.read_text()
    out = _run(tmp_path, "--apply")
    assert ma.read_text() == before and mb.exists()
    assert out["auto"]["clamped"] == 0 and out["auto"]["removed_scratch"] == 0


def test_the_auto_marker_needs_both_the_guard_tag_and_the_phrase(tmp_path):
    sys.path.insert(0, HERE)
    import ot_marker as M
    assert M.is_auto_marker("1 " + AUTO)
    assert M.is_auto_marker("1 " + AUTO + " [renewed by FLEET keep_renew]")
    assert not M.is_auto_marker("1 owner hold: new lane-root entry")                       # phrase without the tag
    assert not M.is_auto_marker("1 [FLEET keep_renew: critical lane entry written < 24 h, no marker]")      # tag without the phrase
    assert not M.is_auto_marker("")


def test_the_tag_is_the_one_the_guard_uses():
    sys.path.insert(0, HERE)
    import ot_marker as M
    import ot_delete_guard as G
    assert M.AUTO_TAG.pattern == G._AUTO_TAG.pattern


def test_a_late_run_is_reported(tmp_path):
    d, m = _entry(tmp_path, "LANE", "x", 1)
    _run(tmp_path, "--apply")                                                              # records the run time (NOW)
    later = subprocess.run([sys.executable, "-I", os.path.join(HERE, "keep_renew.py"), "--apply"], capture_output=True, text=True, check=True,
                           env=dict(os.environ, KEEP_RENEW_ROOT=str(tmp_path), KEEP_RENEW_NOW=str(NOW + 2 * H), KEEP_RENEW_STATE=str(tmp_path / ".state" / "idle.json"),
                                    KEEP_RENEW_DISK_ALARM_GB="0"))
    out = json.loads(later.stdout)
    assert out["auto"]["late_run"] is True and out["auto"]["since_last_run_min"] == 120.0
    assert "previous run was 120 min ago" in later.stderr


def test_keep_renew_all_works_on_hosts_that_only_get_the_script_on_stdin(tmp_path):
    # the live failure: `ssh host python3 -` has no sibling modules, so `import ot_marker` crashed on every build host since MARKER-READ-1216
    fake = tmp_path / "bin"
    fake.mkdir()
    (fake / "ssh").write_text('#!/bin/bash\nwhile [ "$1" = -o ]; do shift 2; done\nshift\ncd "$FAKE_REMOTE_HOME" && exec bash -c "$*"\n')
    (fake / "ssh").chmod(0o755)
    remote = tmp_path / "remote"
    remote.mkdir()
    root = tmp_path / "root"
    d, m = _entry(root, "LANE", "x", 1)
    env = dict(os.environ, PATH="%s:%s" % (fake, os.environ["PATH"]), FAKE_REMOTE_HOME=str(remote), HOME=str(tmp_path / "hubhome"), TMPDIR=str(tmp_path),
               KEEP_RENEW_ROOT=str(root), KEEP_RENEW_NOW=str(NOW), KEEP_RENEW_STATE=str(tmp_path / "st" / "idle.json"), KEEP_RENEW_DISK_ALARM_GB="0")
    r = subprocess.run(["bash", os.path.join(HERE, "keep_renew_all.sh")], capture_output=True, text=True, env=env, timeout=120)
    lines = [l for l in r.stdout.splitlines() if l.strip()]
    assert len(lines) == 8, r.stdout + r.stderr
    assert not any("FAILED" in l for l in lines), r.stdout
    assert all('"host"' in l for l in lines)
    assert sum('"role": "hub"' in l for l in lines) == 1 and sum('"role": "build"' in l for l in lines) == 7
