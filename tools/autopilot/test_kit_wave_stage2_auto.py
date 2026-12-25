"""STAGE1-PROFILE: stage2_pass launches ONE stage-2 job per ROUTED item, strictly after the die's unrouted stage-1 candidates."""
from unittest import mock

import kit_wave as K


class AP:
    DRY = False

    def __init__(self, rcs=(0,)):
        self.cmds, self.rcs = [], list(rcs)

    def sh(self, argv, timeout=0, input=None):
        self.cmds.append(argv)
        return (self.rcs.pop(0) if len(self.rcs) > 1 else self.rcs[0]), "unit oth-123", ""

    def log(self, m):
        pass

    def ssh_host(self, h):
        return h


def mk(die="s81", item="a", q="ROUTED"):
    return {"die": die, "item": item, "status": "ENQUEUED", "q_status": q, "kit": f"epyc7:/k/{item}"}


def run(st, cfg=None, ap=None, **kw):
    ap = ap or AP()
    cfg = cfg if cfg is not None else {"dies": {"s81": {}, "qwen_kvsys": {}}}
    with mock.patch.object(K, "save_state"), mock.patch.object(K, "place_mem_gb", return_value=48), \
         mock.patch.object(K, "opt", return_value=4):
        n = K.stage2_pass(ap, cfg, st, {}, **kw)
    return n, ap


def test_default_on_launches_command_once_per_item():
    st = {"items": {"a": mk(), "b": mk(item="b", q="RUNNING")}}
    n, ap = run(st)
    assert n == 1 and len(ap.cmds) == 1
    cmd = ap.cmds[0][-1]
    assert "stage1_resume.py /k/a --stage 2 --mem 48 --threads 4 --priority none --launch" in cmd and cmd.startswith("python3 -I ")
    assert st["items"]["a"]["stage2"]["state"] == "QUEUED" and "stage2" not in st["items"]["b"]
    n2, ap2 = run(st)                                    # never re-enqueued after a result
    assert n2 == 0 and not ap2.cmds


def test_off_switches(monkeypatch):
    st = {"items": {"a": mk()}}
    n, ap = run(st, cfg={"dies": {"s81": {"stage2_auto": False}}})
    assert n == 0 and not ap.cmds and "stage2" not in st["items"]["a"]
    monkeypatch.setenv("OT_STAGE2_AUTO", "0")
    n, ap = run(st)
    assert n == 0 and not ap.cmds


def test_lowest_priority_waits_for_unlaunched_stage1_of_same_die_only():
    st = {"items": {"a": mk(), "k": mk(die="qwen_kvsys", item="k")}}
    n, ap = run(st, unlaunched={"s81": 2})
    assert n == 1 and "/k/k " in ap.cmds[0][-1] and "stage2" not in st["items"]["a"]
    n, ap = run(st, unlaunched={})
    assert n == 1 and "/k/a " in ap.cmds[0][-1]


def test_rc4_is_not_a_result_and_retries_next_tick():
    st = {"items": {"a": mk()}}
    n, ap = run(st, ap=AP(rcs=(4,)))
    assert n == 0 and "stage2" not in st["items"]["a"] and st["items"]["a"]["stage2_notready"] == 1
    n, ap = run(st, ap=AP(rcs=(0,)))
    assert n == 1 and st["items"]["a"]["stage2"]["state"] == "QUEUED"


def test_other_rc_is_recorded_and_not_retried_and_stages_row_shows_stage2():
    st = {"items": {"a": mk()}}
    n, ap = run(st, ap=AP(rcs=(3,)))
    assert st["items"]["a"]["stage2"]["state"] == "FAILED"
    n, ap = run(st)
    assert n == 0 and not ap.cmds


def test_all_eligible_items_reach_admission():
    st = {"items": {f"i{i}": mk(item=f"i{i}") for i in range(12)}}
    st["items"]["parked"] = mk(die="hbm", item="parked")
    n, ap = run(st, cfg={"dies": {"s81": {}, "hbm": {"enabled": True}}})
    assert n == 12
    assert len(ap.cmds) == 12
    assert "stage2" not in st["items"]["parked"]


def test_timeout_preserves_claim_and_other_items_proceed():
    import subprocess

    class APOnceTimeout(AP):
        def sh(self, argv, timeout=0, input=None):
            if not self.cmds:
                self.cmds.append(argv)
                raise subprocess.TimeoutExpired(argv, timeout)
            return super().sh(argv, timeout, input)

    st = {"items": {"a": mk(), "b": mk(item="b")}}
    n, ap = run(st, ap=APOnceTimeout())
    assert n == 1
    assert st["items"]["a"]["stage2"]["state"] == "UNKNOWN"
    assert st["items"]["b"]["stage2"]["state"] == "QUEUED"
    assert run(st)[0] == 0


def test_host_skipped_as_down_is_not_a_result():
    class APDown(AP):
        def sh(self, argv, timeout=0, input=None):
            return 255, "", "skipped: host epyc13 down (timeout) (not checked: rc 255)"

    st = {"items": {"a": mk()}}
    assert run(st, ap=APDown())[0] == 0 and "stage2" not in st["items"]["a"]
    assert run(st)[0] == 1 and st["items"]["a"]["stage2"]["state"] == "QUEUED"
