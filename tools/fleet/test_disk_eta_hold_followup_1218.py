"""#313 review follow-up (F1, F2): the lane hold must be the cause of the ADVISORY line in a test that would fail without it, and the disk_rate ALERT / ot-run lane
text must not claim a hold that no longer exists (disk is not an admission limit, owner 12-13)."""
import os, sys, types, json
sys.path.insert(0, os.path.dirname(__file__))
import test_ot_run_scratch_disk as T
import disk_rate as D

m = T.m
NOW = 1_000_000.0
LANE = "/srv/opentallas-scratch2/claude/qc-types-r"


def lane_row():
    # plenty of disk and NO fall: eta_refusal is empty, so only the lane hold can produce an ADVISORY line
    return dict(disk_gb=500, disk_rate_gb_h=0, disk_rate_t=NOW - 60, lane_holds=[(NOW - 60, LANE)])


def test_lane_hold_alone_produces_the_advisory_and_keeps_the_host():
    r = lane_row()
    assert m.eta_refusal(r, 20, NOW) == ""                       # the fall-rate term is silent: the lane hold is the only cause
    msgs = []
    out, held = m.drop_eta({"a": r}, 20, say=msgs.append, now=NOW, d=LANE + "/x/y")
    assert list(out) == ["a"] and held == {}
    assert len(msgs) == 1 and msgs[0].startswith("ot-run: ADVISORY a") and "lane hold" in msgs[0]


def test_a_job_outside_the_lane_gets_no_advisory_line():
    msgs = []
    out, held = m.drop_eta({"a": lane_row()}, 20, say=msgs.append, now=NOW, d="/srv/opentallas-scratch2/claude/kv-102/x")
    assert list(out) == ["a"] and msgs == []


def test_lane_hold_alone_holds_when_the_opt_in_is_set():
    m.ETA_HOLD = True
    try:
        msgs = []
        out, held = m.drop_eta({"a": lane_row()}, 20, say=msgs.append, now=NOW, d=LANE + "/x")
    finally:
        m.ETA_HOLD = False
    assert out == {} and list(held) == ["a"] and msgs[0].startswith("ot-run: HOLD a")


def test_the_lane_text_does_not_claim_a_hold():
    why = m.lane_hold_refusal(lane_row(), LANE + "/x", NOW)
    assert "advisory only" in why and "admitted anyway" in why and "no new admission" not in why


def test_the_alert_text_does_not_claim_a_hold(tmp_path):
    out = json.dumps({"qc-types-r": 41.2})

    def run(argv, **k):
        return types.SimpleNamespace(returncode=0, stdout=out if "lane_quota" in str(argv) else "", stderr="")
    txt = D.hold_top_lane("epyc9", run=run, switch_off=str(tmp_path / "none"))
    assert "ALERT top writer lane qc-types-r" in txt
    assert "no new admission" not in txt and "until space recovers" not in txt
    assert "ADVISORY" in txt and "nothing is held or stopped" in txt and "running units untouched" in txt
