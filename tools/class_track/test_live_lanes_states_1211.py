"""R47 12-11: lane status = live / live-with-jobs / idle / dead (COORD)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import live_lanes as L


def test_states():
    run = {"jobby"}
    since, idle = "2026-12-11 07:00", "2026-12-10 13:00"
    assert L.lane_state("2026-12-11 08:00", "a", since, idle, run) == "live"
    assert L.lane_state("2026-12-11 01:00", "jobby", since, idle, run) == "live-with-jobs"
    assert L.lane_state("", "jobby", since, idle, run) == "live-with-jobs"
    assert L.lane_state("2026-12-11 01:00", "a", since, idle, run) == "idle"
    assert L.lane_state("2026-12-10 12:00", "a", since, idle, run) == "dead"
    assert L.lane_state("", "a", since, idle, run) == "dead"
    assert L.lane_state("", "a", "", idle, run) == "live"


def test_running_from_probes(tmp_path):
    (tmp_path / "probe_e1.tsv").write_text(
        "H\te1\t1\n"
        "C\tid1\t/n1\tfalse\t2026\t/srv/opentallas-scratch2/claude/KV-HG-REBUILD/sib/x>/work /srv/opentallas-scratch2/claude/OTHER/y>/w\targs\n"
        "C\tid2\t/n2\ttrue\t2026\t/srv/opentallas-scratch2/claude/PAUSED-LANE/z>/work\targs\n")
    assert L.running_lanes_from_probes(str(tmp_path)) == {"kv-hg-rebuild", "other"}
