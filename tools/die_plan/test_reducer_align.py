import json
from pathlib import Path

import pytest

import bind as BD
import r8 as R8
import reducer_align as A
from test_bind_svc_arrival_stage import run_bind, torn_check  # noqa: F401  (cmd_bind with its heavy stages stubbed)

SUB = "dvs_W0.u_core.u_sub"
RED = SUB + ".u_red"


def sinks(st=lambda lane: 28, drop=()):
    s = {}
    for lane in range(8):
        s[f"{RED}.l_ov[{lane}]"] = ["pin", f"{SUB}.u_lrly{lane}.l_ov[0]", st(lane), False]
        for b in range(32):
            s[f"{RED}.l_out[{32 * lane + b}]"] = ["pin", f"{SUB}.u_lrly{lane}.l_out[{b}]", st(lane), False]
    return {k: v for k, v in s.items() if k not in drop}


def test_equal_depths_pass():
    rec, errs = A.check(sinks(), ["W0"])
    assert not errs and rec[RED] == {28: list(range(8))}


@pytest.mark.parametrize("short", [1, 12])
def test_a_short_lane_group_fails(short):
    _, errs = A.check(sinks(lambda lane: 28 - short if lane >= 4 else 28), ["W0"])
    assert len(errs) == 1 and "lanes [4, 5, 6, 7]" in errs[0]


def test_one_short_bit_fails():
    s = sinks()
    s[f"{RED}.l_out[200]"][2] = 27
    assert A.check(s, ["W0"])[1]


@pytest.mark.parametrize("bit", ["l_ov[0]", "l_ov[5]", "l_ov[7]", "l_out[0]", "l_out[131]", "l_out[255]"])
def test_a_missing_or_tied_bit_fails(bit):
    assert A.check(sinks(drop=(f"{RED}.{bit}",)), ["W0"])[1]
    s = sinks()
    s[f"{RED}.{bit}"] = ["strap", "0"]
    assert A.check(s, ["W0"])[1]


def test_an_empty_record_or_a_missing_or_renamed_reducer_fails():
    renamed = {k.replace(".u_red.", ".u_red2."): v for k, v in sinks().items()}
    for record in ({}, renamed):
        errs = A.check(record, ["W0"])[1]
        assert len(errs) == 1 and "slice W0: no reducer" in errs[0]
    assert "slice E1" in A.check(sinks(), ["E1", "W0"])[1][0]


def test_the_expected_slices_come_from_the_su_partitions_and_the_qc_die_must_have_some():
    assert A.expected_slices("qwen_compute", ["sl_W0_su_c", "sl_E1_su_l1", "sl_W0_su_l0", "sl_W0_ctl"]) == (["E1", "W0"], [])
    assert A.expected_slices("qwen_compute", ["renamed"])[1]
    assert A.expected_slices("qwen_kv", ["renamed"]) == ([], [])


@pytest.mark.parametrize("bit,source", [
    ("l_out[128]", "x.u_other.q[0]"),                               # another leaf
    ("l_out[128]", "dvs_W1.u_core.u_sub.u_lrly4.l_out[0]"),         # another slice's lane 4
    ("l_out[128]", "dvs_W0.u_core.u_sub.u_lrly5.l_out[0]"),         # another lane
    ("l_out[128]", "dvs_W0.u_core.u_sub.u_lrly4.l_out[1]"),         # another bit
    ("l_ov[4]", "dvs_W0.u_core.u_sub.u_lrly5.l_ov[0]"),             # swapped valids
])
def test_a_bit_from_the_wrong_lane_or_leaf_fails(bit, source):
    s = sinks()
    s[f"{RED}.{bit}"][1] = source
    errs = A.check(s, ["W0"])[1]
    assert len(errs) == 1 and "own lane bit" in errs[0]


def test_the_qc_release_asbuilt_lists_the_pad_table():
    root = Path(__file__).resolve().parents[2]
    name = "physical/die_plan/qwen_compute/bind/landing_1227/zz_extra_reducer_align_r10b.json"
    asbuilt = json.loads((root / "physical/die_plan/qwen_compute/bind/asbuilt_pad_s5_die3.json").read_text())
    assert name in asbuilt["land_r8_extra"]
    members = json.loads((root / name).read_text())["members"]
    assert len(members) == 108 and all(m["sink"].endswith("u_sub.u_red") and m["sink_port"] in A.BITS for m in members)


def _no_stop(out, tree, sha, allow, scoped):
    return dict(torn_check(out, tree, sha, allow, scoped), stop=[], open_die_obligation=None)


@pytest.mark.parametrize("mode", ["strict", "trial", "scoped"])
def test_cmd_bind_runs_the_gate_and_only_a_full_strict_bind_stops(run_bind, monkeypatch, capsys, tmp_path, mode):  # noqa: F811
    monkeypatch.delenv("OT_BIND_TRIAL", raising=False)
    monkeypatch.setattr(BD, "only_types_select", lambda *a, **k: True if mode == "scoped" else None)

    class Plan(dict):
        pass
    plan = Plan(die=dict(name="qwen_compute"), partitions=[dict(name="sl_W0_su_c")])
    monkeypatch.setattr(BD, "_bind_through_landings",
                        (lambda f: lambda a: (lambda r: (r[0], r[1], setattr(r[2], "plan", plan) or setattr(r[2], "plan_dir", tmp_path) or r[2], r[3], r[4]))(f(a)))(
                            BD._bind_through_landings))
    rc, B, rep = run_bind(_no_stop, trial=mode == "trial")
    mine = [e for e in B.errors if e.startswith("REDUCER_LANE_SKEW")]
    printed = "bind: DO_NOT_COUNT REDUCER_LANE_SKEW slice W0" in capsys.readouterr().out
    assert rep["reducer_align"]["errors"]
    assert (bool(mine), printed) == ((True, False) if mode == "strict" else (False, True))
    # the report is what the release gate reads (rc is 1 only with --strict; the stub binds without it)
    assert any(e.startswith("REDUCER_LANE_SKEW") for e in rep["errors"]) == (mode == "strict")


def _bus_groups():
    def m(port, bit, lane, depth, src):
        return dict(sink_port=port, sink_bits=[[bit, bit]], source=f"{src}.{port}", asbuilt_stages=0,
                    bound_stages=depth, landed_stages=depth, lane=lane)

    def g(src_part, members):
        return dict(sink=RED, sink_part="sl_W0_su_c", src_part=src_part, members=members)
    other = dict(sink="dvs_W0.u_core.u_sub.u_suvm.u_vm8q.u_rda", sink_part="sl_W0_su_c")
    return dict(die="d", replica=[], landing=[
        g("sl_W0_su_l0", [m("l_ov", 0, "a", 28, "l0"), m("l_red0", 0, "a", 28, "l0")]),
        g("sl_W0_su_l1", [m("l_ov", 4, "b", 16, "l1"), m("l_out", 128, "b", 16, "l1")]),
        dict(other, src_part="sl_W0_su_l0", members=[m("d", 0, "a", 28, "r0")]),
        dict(other, src_part="sl_W0_su_l1", members=[m("d", 4, "b", 16, "r1")])])


def test_r8_pads_the_reducer_inputs_to_one_depth_and_leaves_lane_requests():
    raw = dict(partitions=[dict(name="sl_W0_su_c", type="su_c")])
    mem, _ = R8.solve(_bus_groups(), raw)
    landed = {(x["source"].split(".")[0], x["sink_port"]): x["landed"] for x in mem}
    assert [landed[k] for k in (("l0", "l_ov"), ("l1", "l_ov"), ("l1", "l_out"))] == [28, 28, 28]
    assert (landed[("r0", "d")], landed[("r1", "d")]) == (28, 16)     # the loadable lane values cover requests


def test_r8_check_fails_the_unpadded_reducer():
    raw = dict(partitions=[dict(name="sl_W0_su_c", type="su_c")])
    msgs, _ = R8.check(_bus_groups(), raw)
    assert any(s == "ERROR" and "joined sink" in t for s, t in msgs)
