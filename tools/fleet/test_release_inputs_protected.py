"""The release suite's frozen inputs are protected and never idle-lane candidates (DISK 12-01)."""
import json
import auto_retire as AR
import build_protected_live as B


def test_suite_paths_protected(tmp_path):
    suite = tmp_path / "flow_suite.json"
    suite.write_text(json.dumps({"cmd": "test -d /srv/opentallas-scratch2/claude/lane/pub/tree_a && echo /srv/opentallas-scratch2/claude/rt-qualify/work/x/y"}))
    out = set()
    B.release_input_paths(out, lambda p: p, str(suite))
    assert out == {"/srv/opentallas-scratch2/claude/lane/pub/tree_a", "/srv/opentallas-scratch2/claude/rt-qualify/inputs"}


def test_missing_suite_still_protects_frozen_inputs(tmp_path):
    out = set()
    B.release_input_paths(out, lambda p: p, str(tmp_path / "none.json"))
    assert out == {"/srv/opentallas-scratch2/claude/rt-qualify/inputs"}


def test_release_lanes_not_idle_candidates():
    assert {"rt-qualify", "flow-canary"} <= AR.LANE_SKIP
