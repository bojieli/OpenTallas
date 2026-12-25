"""STAGE1-PROFILE: ROUTED is a first-class terminal outcome (autopilot class + kit_wave queue state), never signed, never review/structural."""
from unittest import mock

import autopilot as ap
import kit_wave as K

S1 = {"stage1": {"tier": "ROUTED", "drc": 0, "path": "/k/stage1/signoff.json"}, "goal": "route"}


def test_classify_routed_and_not_routed():
    assert ap.classify(S1, {})[:2] == ("ROUTED", "stage1")
    assert ap.classify({"stage1": {"tier": "NOT-ROUTED", "reasons": ["x"]}, "goal": "route"}, {})[:2] == ("STRUCTURAL", "routed-not-signed")


def test_routed_job_is_terminal_no_resubmit_no_tsv_no_archive():
    j = {"id": "j1", "die": "s81", "type": "t", "goal": "route", "host": "h", "kit": "h:/k", "path": "/k", "src": "x@abc", "started": 1, "mem_gb": 8}
    st = {"jobs": {"j1": j}}
    with mock.patch.object(ap, "log"), mock.patch.object(ap, "submit") as sub, mock.patch.object(ap, "save_state"), \
         mock.patch.object(ap, "tsv_append") as tsv, mock.patch.object(ap, "archive") as arch, mock.patch.object(ap, "start_review") as rev, \
         mock.patch.object(ap, "record_failure") as rec, mock.patch.object(ap, "released_cleanup"), mock.patch.object(ap, "rpy") as rp:
        ap.finish(st, j, S1, {"exit": 0})
    assert j["status"] == "ROUTED" and j["cls"] == "ROUTED" and j["delete_pending"] is False
    for m in (sub, tsv, arch, rev, rec, rp):
        assert not m.called
    assert not j.get("data_deleted") and j.get("status") != "SIGNED"


def test_signed_flow_unchanged():
    so = {"verdict": "SIGNED", "tt_wns": 1.0, "ff_wns": 1.0, "drc": 0}
    assert ap.classify({"signoff": so, "goal": "route"}, {})[0] == "SIGNED"


def test_queue_class_routed_is_finished_good_not_fail():
    j = {"status": "ROUTED", "reasons": "STAGE1 ROUTED (router DRC 0)"}
    assert K.queue_class(j) == ("stage1", "ROUTED", "", "STAGE1 ROUTED (router DRC 0)")
    assert "ROUTED" in K.QJOB_TERMINAL
    assert K.queue_class({"status": "SIGNED"})[1] == "RUNNING"          # archive pending, unchanged
    assert K.queue_class({"status": "ARCHIVED"})[1] == "SIGNED"


def test_follow_queue_counts_routed_separately_and_never_signed(tmp_path):
    import json
    job = {"id": "j1", "kit": "h:/k/a", "status": "ROUTED", "reasons": "STAGE1 ROUTED", "updated": 1}
    sgn = {"id": "j2", "kit": "h:/k/b", "status": "ARCHIVED", "archive": "h:/a", "updated": 1}
    (tmp_path / "state.json").write_text(json.dumps({"jobs": {"j1": job, "j2": sgn}}))
    st = {"items": {"a": {"die": "s81", "item": "a", "status": "ENQUEUED", "kit": "h:/k/a"},
                    "b": {"die": "s81", "item": "b", "status": "ENQUEUED", "kit": "h:/k/b"}}}
    notices = {}
    K.follow_queue(st, tmp_path, notices)
    assert st["items"]["a"]["q_status"] == "ROUTED" and st["items"]["a"]["q_stage"] == "stage1" and st["items"]["a"]["q_class"] == ""
    assert st["items"]["b"]["q_status"] == "SIGNED"
    assert st["stage1_routed"] == {"s81": 1}
    assert K.stage1_routed_counts(st) == {"s81": 1}
    assert any("STAGE-1 ROUTED" in m for m in notices["s81"])


def test_routed_pilot_proves_class_for_pilot_purposes_only():
    d = {}
    st = {"items": {"a": {"die": "s81", "item": "a", "status": "ENQUEUED", "q_status": "ROUTED"},
                    "b": {"die": "s81", "item": "b", "status": "ENQUEUED", "q_status": "QUEUED"}}}
    with mock.patch.object(K, "pilot_key", side_effect=lambda d_, die, item, kind: "cls_" + item):
        signed, live = K.pilot_classes_state(d, "s81", st)
    assert signed == {"cls_a"} and live == {"cls_b": 1}
    assert K.kpg_pilot_state(st, "s81", "a") == "SIGNED" and K.kpg_pilot_state(st, "s81", "b") == "LIVE"
    assert "ROUTED" not in K.SIGNED_Q and "ROUTED" not in K.TEMPLATE_SIGNED_JOB and "ROUTED" not in K.GRT_ARM_SIGNED


def test_routed_skips_visual_gate_signed_does_not():
    cfg = {"visual_gate": "signoff"}
    with mock.patch.object(K, "visual_gate_mode", return_value="signoff"):
        base = {"die": "s81", "item": "a", "kind": "type", "status": "ENQUEUED"}
        assert K.visual_signoff_gated(cfg, dict(base, q_status="SIGNED")) is True
        assert K.visual_signoff_gated(cfg, dict(base, q_status="RUNNING")) is True
        assert K.visual_signoff_gated(cfg, dict(base, q_status="ROUTED")) is False
