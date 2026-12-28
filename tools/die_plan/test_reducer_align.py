import json
from pathlib import Path

import pytest

import bind as BD
import reducer_align as A
from test_bind_svc_arrival_stage import run_bind, torn_check  # noqa: F401  (cmd_bind with its heavy stages stubbed)

SUB = "dvs_W0.u_core.u_sub"
RED = SUB + ".u_red"


# lanes 4-7 as on v5x_r10b E0: answers 5 earlier, so their results and writes must fly longer
A_D = lambda l: 21 if l >= 4 else 26            # noqa: E731
Q_D = lambda l: 17 if l >= 4 else 22            # noqa: E731
F_D = lambda l: 33 if l >= 4 else 28            # noqa: E731
W_D = lambda l: 35 if l >= 4 else 30            # noqa: E731


def sinks(a=A_D, q=Q_D, f=F_D, w=W_D, consumers=("u_suvm.u_vm8q.u_vwa", "u_ctl", "u_stm")):
    s = {}
    for lane in range(8):
        lr = f"{SUB}.u_lrly{lane}"
        for p in A.ANSWERS:
            s[f"{lr}.{p}[0]"] = ["pin", f"{SUB}.u_suvm.u_vm8q.o.q[0]", a(lane), False]
        for b in range(256):
            s[f"{lr}.gb[{b}]"] = ["pin", f"{SUB}.u_suvm.u_su8.gb[{b}]", q(lane), False]
        s[f"{RED}.l_ov[{lane}]"] = ["pin", f"{lr}.l_ov[0]", f(lane), False]
        for b in range(32):
            s[f"{RED}.l_out[{32 * lane + b}]"] = ["pin", f"{lr}.l_out[{b}]", f(lane), False]
        for c in consumers:
            s[f"{SUB}.{c}.d[{lane}]"] = ["pin", f"{lr}.vm_wdata[0]", w(lane), False]
    return s


def test_unequal_flight_that_makes_up_for_the_answer_passes():
    rec, errs = A.check(sinks(), ["W0"])
    assert not errs
    assert rec["dvs_W0.u_core"]["answer_plus_result"] == [[54]] * 8


@pytest.mark.parametrize("kw,what", [
    (dict(f=lambda l: 28), "answer_plus_result"),            # equal flight to the adder is wrong
    (dict(w=lambda l: 30), "answer_plus_write into u_ctl"),
    (dict(q=lambda l: 22), "answer_minus_wrom"),
    (dict(a=lambda l: 22 if l == 7 else A_D(l)), "answer_plus_result"),
])
def test_lanes_out_of_step_fail(kw, what):
    errs = A.check(sinks(**kw), ["W0"])[1]
    assert any(what in e for e in errs), errs


@pytest.mark.parametrize("sink", [f"{RED}.l_out[200]", f"{SUB}.u_ctl.d[6]", f"{SUB}.u_stm.d[6]"])
def test_one_short_bit_or_one_consumer_alone_fails(sink):
    s = sinks()
    s[sink][2] -= 1
    assert A.check(s, ["W0"])[1]


@pytest.mark.parametrize("leaf", ["u_red.l_ov[0]", "u_red.l_ov[7]", "u_red.l_out[0]", "u_red.l_out[131]",
                                  "u_red.l_out[255]", "u_lrly0.va_q[0]", "u_lrly7.cr_q[0]", "u_lrly4.gb[0]",
                                  "u_lrly4.gb[255]", "u_suvm.u_vm8q.u_vwa.d[7]", "u_ctl.d[0]"])
def test_a_missing_or_tied_bit_fails(leaf):
    s = sinks()
    del s[f"{SUB}.{leaf}"]
    assert A.check(s, ["W0"])[1]
    s[f"{SUB}.{leaf}"] = ["strap", "0"]
    if ".d[" not in leaf:
        assert A.check(s, ["W0"])[1]


def test_an_empty_record_or_a_renamed_lane_fails():
    renamed = {k.replace("u_lrly4", "u_lane4"): [v[0], v[1].replace("u_lrly4", "u_lane4"), *v[2:]]
               for k, v in sinks().items()}
    for record in ({}, renamed):
        assert A.check(record, ["W0"])[1]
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
    assert any("own lane" in e for e in errs), errs


def test_the_qc_release_asbuilt_lists_the_pad_table():
    root = Path(__file__).resolve().parents[2]
    name = "physical/die_plan/qwen_compute/bind/landing_1227/zz_extra_reducer_align_r10b.json"
    asbuilt = json.loads((root / "physical/die_plan/qwen_compute/bind/asbuilt_pad_s5_die3.json").read_text())
    assert name in asbuilt["land_r8_extra"]
    members = json.loads((root / name).read_text())["members"]
    assert len(members) == 108 and all(m["sink"].endswith("u_sub.u_red") and m["sink_port"] in A.BITS for m in members)


def test_the_qc_release_asbuilt_lists_the_pad_table():
    root = Path(__file__).resolve().parents[2]
    name = "physical/die_plan/qwen_compute/bind/landing_1227/zz_extra_lane_align_r10b.json"
    asbuilt = json.loads((root / "physical/die_plan/qwen_compute/bind/asbuilt_pad_s5_die3.json").read_text())
    assert name in asbuilt["land_r8_extra"]
    members = json.loads((root / name).read_text())["members"]
    assert len(members) == 444 and all(m["landed"] > m["bound"] for m in members)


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
    mine = [e for e in B.errors if e.startswith("LANE_ALIGN")]
    printed = "bind: DO_NOT_COUNT LANE_ALIGN slice W0" in capsys.readouterr().out
    assert rep["reducer_align"]["errors"]
    assert (bool(mine), printed) == ((True, False) if mode == "strict" else (False, True))
    # the report is what the release gate reads (rc is 1 only with --strict; the stub binds without it)
    assert any(e.startswith("LANE_ALIGN") for e in rep["errors"]) == (mode == "strict")


def _groups():
    def m(port, bit, lane, depth, src):
        return dict(sink_port=port, sink_bits=[[bit, bit]], source=src, asbuilt_stages=0, bound_stages=depth,
                    landed_stages=depth, lane=f"b{lane}")

    def g(leaf, members):
        return dict(sink=f"{SUB}.{leaf}", sink_part="c", src_part="l", members=members)
    out = []
    for l in range(8):
        a, q, f, w = (21, 17, 28, 30) if l >= 4 else (26, 22, 28, 30)
        lr = f"{SUB}.u_lrly{l}"
        out.append(g(f"u_lrly{l}", [m("va_q", 0, l, a, f"{SUB}.u_suvm.o.q"), m("gb", 0, l, q, f"{SUB}.u_suvm.gb"),
                                    m("cmd", 0, l, 9, f"{SUB}.u_ctl.cmd")]))
        out.append(g("u_red", [m("l_ov", l, l, f, f"{lr}.l_ov"), m("l_red0", 0, l, f, f"{lr}.l_red0")]))
        out.append(g("u_ctl", [m("kv_we", l, l, w, f"{lr}.kv_we")]))
    return dict(landing=out)


def _pads(g):
    return {(x["sink"].split(".")[-1], m["sink_port"], m["lane"]): n for x, m, n in A.solve(g)}


def test_solve_levels_the_early_lanes_answers_and_wrom_word():
    assert _pads(_groups()) == {(f"u_lrly{l}", p, f"b{l}"): 5 for l in range(4, 8) for p in ("va_q", "gb")}


def test_solve_levels_results_and_writes_at_the_longest_flight():
    g = _groups()
    for x in g["landing"]:
        for m in x["members"]:
            if m["lane"] == "b6" and m["sink_port"] in ("l_ov", "kv_we"):
                m["landed_stages"] -= 2
    got = _pads(g)
    assert (got["u_red", "l_ov", "b6"], got["u_ctl", "kv_we", "b6"]) == (2, 2)
    assert ("u_red", "l_ov", "b5") not in got and ("u_ctl", "kv_we", "b5") not in got


def test_a_bit_short_in_every_lane_alike_fails():
    s = sinks()
    for lane in range(8):
        s[f"{RED}.l_out[{32 * lane}]"][2] -= 1
    assert any("answer_plus_result" in e for e in A.check(s, ["W0"])[1])
