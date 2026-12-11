import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import live_lanes as ll  # noqa: E402


def test_build_and_resolve(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    (posts / "QC-INT-R2.md").write_text("- 2026-11-26 09:03 PST x\n- 2026-11-26 09:10 PST y\n")
    rows = ll.build([{"lane": "QC-INT-R2", "die": "QC", "classes": "all", "agent": "a1"}],
                    [{"lane": "QC-ALLFIX", "die": "QC", "owns": "o", "claude_agent": "x"},
                     {"lane": "S81-C9-ROWS", "die": "", "owns": "", "claude_agent": ""},
                     {"lane": "QC-INT-R2", "die": "QC"}], str(posts))
    assert [r["status"] for r in rows] == ["live", "dead", "dead"]
    assert rows[0]["last_post"] == "2026-11-26 09:10"
    assert ll.resolve("QC-ALLFIX", rows) == "QC-PUB"
    assert ll.resolve("S81-C9-ROWS", rows) == "COORD"      # die inferred from the lane name
    assert ll.resolve("qc-int-r2", rows) == "QC-INT-R2" and ll.resolve("COORD", rows) == "COORD"


def test_active_lanes_added_case_insensitive(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    (posts / "head-int-r2.md").write_text("- 2026-11-26 10:23 PST DONE x\n")
    (posts / "S81-OLD.md").write_text("- 2026-11-25 10:23 PST DONE x\n")
    (posts / "QC-NEW.md").write_text("- 2026-11-26 10:00 PST DONE x\n")
    rows = ll.build([{"lane": "HEAD-INT-R2", "die": "HEAD", "classes": "", "agent": ""}], [], str(posts), "2026-11-26 06:00")
    by = {r["lane"]: r for r in rows}
    assert by["HEAD-INT-R2"]["last_post"] == "2026-11-26 10:23" and len(rows) == 3
    assert by["QC-NEW"]["status"] == "live" and by["S81-OLD"]["status"] == "dead" and by["S81-OLD"]["integrator"] == "COORD"


def test_quiet_spec_lane_pruned_integrator_kept(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    (posts / "S81-OLD-SUB.md").write_text("- 2026-11-26 01:00 PST x\n")
    (posts / "QC-PUB.md").write_text("- 2026-11-25 01:00 PST x\n")
    spec = [{"lane": "S81-OLD-SUB", "die": "S81", "classes": "", "agent": ""}, {"lane": "QC-PUB", "die": "QC", "classes": "", "agent": ""}]
    by = {r["lane"]: r for r in ll.build(spec, [], str(posts), "2026-11-26 06:00")}
    assert by["S81-OLD-SUB"]["status"] == "dead" and by["QC-PUB"]["status"] == "live"
    assert ll.INTEGRATOR["FLEET"] == "COORD" and not [v for v in ll.INTEGRATOR.values() if "INT-R" in v]


def test_stood_down_lane_that_posts_or_runs_a_job_is_live_again_fleet_ops_r5(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    (posts / "A-LANE.md").write_text("- 2026-11-29 04:00 PST x\n")
    (posts / "B-LANE.md").write_text("- 2026-11-28 04:00 PST x\n")
    (posts / "C-LANE.md").write_text("- 2026-11-28 04:00 PST x\n")
    (posts / "D-LANE.md").write_text("- 2026-11-28 04:00 PST x\n")
    dead = [{"lane": n, "die": "", "owns": ""} for n in ("A-LANE", "B-LANE", "C-LANE", "GHOST")]
    rows = ll.build([], dead, str(posts), "2026-11-28 23:00", running={"c-lane", "ghost"})
    st = {r["lane"]: r["status"] for r in rows}
    assert st == {"A-LANE": "live", "B-LANE": "dead", "C-LANE": "live-with-jobs", "GHOST": "live-with-jobs", "D-LANE": "dead"}


def test_running_job_lanes_reads_ot_run_dir(tmp_path):
    for pid, argv in (("11", b"python3\0/x/ot-run\0--hosts\0e\0--dir\0/srv/opentallas-scratch2/claude/Kv-Int-R3/landreach\0--\0bash"),
                      ("12", b"python3\0/x/other\0--dir\0/srv/opentallas-scratch2/claude/nope/x"),
                      ("13", b"python3\0/x/ot-run\0--mem\0 8\0--\0bash")):
        (tmp_path / pid).mkdir()
        (tmp_path / pid / "cmdline").write_bytes(argv)
    (tmp_path / "self").mkdir()
    assert ll.running_job_lanes(str(tmp_path)) == {"kv-int-r3"}


def test_iso_unbulleted_auto_dir_and_utc_stamps(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    (tmp_path / "posts-auto").mkdir()
    (posts / "CODEX-A.md").write_text("2026-11-26T09:41:16-08:00 CODEX-A opened\n- 2026-11-26T09:14:30-08:00 CODEX-A x\n")
    (posts / "J.md").write_text("")
    (tmp_path / "posts-auto" / "J.md").write_text("- 2026-11-26 09:50 PST DONE [J] ot-run u on h: rc=0 after 1 s\n")
    (posts / "U.md").write_text("- 2026-11-26 17:00 UTC x\n")
    assert ll.last_post(str(posts), "CODEX-A") == "2026-11-26 09:41"
    assert ll.last_post(str(posts), "J") == "2026-11-26 09:50"
    assert ll.last_post(str(posts), "U") == "2026-11-26 09:00"


def test_templated_post_and_pin_and_heartbeat_ledger_integ(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    (posts / "CODEX-R.md").write_text("- 2026-12-05 18:40 PST [CODEX-R] arm3 DRT complete\n- 2026-12-05 19:10 PST [CODEX-R] arm3 DRT complete\n")
    (posts / "CODEX-K.md").write_text("- 2026-12-05 19:00 PST [CODEX-K] real news\n")
    (posts / "ALIVE.md").write_text("- 2026-12-05 10:00 PST old\n")
    (posts / "OLD.md").write_text("- 2026-12-05 10:00 PST old\n")
    since = "2026-12-05 13:10"
    assert ll.last_post(str(posts), "CODEX-R") == "2026-12-05 18:40"        # the 19:10 repeat does not count
    rows = ll.build([], [], str(posts), since, running={"codex-k"}, pins={"CODEX-K": "2026-12-05 19:05", "CODEX-R": "2026-12-05 19:05"},
                    heartbeats={"alive": "2026-12-05 19:08", "CODEX-R": "2026-12-05 19:09", "old": "2026-12-05 09:00"})
    by = {r["lane"]: r for r in rows}
    assert by["CODEX-K"]["status"] == "dead" and "pinned" in by["CODEX-K"]["evidence"]     # fresh post + running job, still dead
    assert by["CODEX-R"]["status"] == "live" and by["CODEX-R"]["evidence"] == "heartbeat after pin"
    assert by["OLD"]["status"] == "dead"                                                   # stale heartbeat does not revive
