"""V port compiled limits vs the landed lanes (vport_limits.py), the DQ/RT bounds and their use in bind.py."""
import importlib.util
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "qwen_kv_die")]
import latency_policy as LP          # noqa: E402
import svc_arrival_check as SAC      # noqa: E402
import vport_limits as VL            # noqa: E402


def _m(src, port, d):
    return dict(source=src, sink_port=port, sink_bits=[[0, 0]], asbuilt_stages=1, bound_stages=d - 1, landed_stages=d)


def _landing(p="vport_EN_0", vq=(50, 50), rsp=(41, 41), req=60, ret=20, ctl="pvw_1__u_ctl"):
    a, b = f"slg_{p[6:]}a", f"slg_{p[6:]}b"
    out = [dict(sink=s, members=[_m(f"{p}.vq{i}_valid", "vreq", vq[i])]) for i, s in enumerate((a, b))]
    out.append(dict(sink=p, members=[_m(f"{s}.rsp", f"in{i}_valid", rsp[i]) for i, s in enumerate((a, b))]
                    + [_m(f"{ctl}.req_t", "pr_t", req)]))
    if ret is not None:
        out.append(dict(sink=ctl, members=[_m(f"{p}.out_valid", "in_valid", ret)]))
    return out


def _ports(dq=104, rt=150, **types):
    return {p: dict(DQ=dq, RT=rt, type=t) for p, t in (types or dict(vport_EN_0="kv3_pv_v1n")).items()}


def _cls(errs):
    return sorted(e.split()[0] for e in errs)


def test_exact_limits_pass_and_one_more_stage_fails():
    rec, errs = VL.check(_landing(), _ports(rt=100))                # 9 + 50 + 41, landed (not bound) stages
    assert not errs and rec["ports"]["vport_EN_0"]["RT"] == 100
    assert rec["FIRST_INPUT_AGE"] == 4 + 60 + 100 + 20 + 1
    assert _cls(VL.check(_landing(), _ports(rt=99))[1]) == ["VPORT_RT_LIMIT"]


def test_counted_limits_fail():
    assert _cls(VL.check(_landing(), _ports(dq=15, rt=31))[1]) == ["VPORT_RT_LIMIT"]


def test_unequal_sides_fail():
    assert _cls(VL.check(_landing(vq=(50, 49)), _ports())[1]) == ["VPORT_SIDES"]
    assert not VL.check(_landing(vq=(50, 49), rsp=(41, 42)), _ports())[1]


def test_request_wait_counts_the_return_lane():
    land = _landing() + _landing("vport_WN_0", ret=35)
    p = _ports(vport_EN_0="a", vport_WN_0="b", dq=15)
    rec, errs = VL.check(land, p)
    assert not errs and rec["ports"]["vport_EN_0"]["DQ"] == 15 and rec["ports"]["vport_WN_0"]["DQ"] == 0
    assert _cls(VL.check(land, {k: dict(v, DQ=14) for k, v in p.items()})[1]) == ["VPORT_DQ_LIMIT"]


@pytest.mark.parametrize("land", [[], _landing(ret=None), _landing()[1:]])
def test_missing_lane_is_no_pass(land):
    rec, errs = VL.check(land, _ports())
    assert "VPORT_LANE_MISSING" in _cls(errs) and not rec["complete"]


def test_port_with_one_answering_side_is_no_pass():
    land = [g for g in _landing() if g["sink"] != "slg_EN_0b"]
    land[1]["members"] = [m for m in land[1]["members"] if m["source"] != "slg_EN_0b.rsp"]
    assert _cls(VL.check(land, _ports())[1]) == ["VPORT_LANE_MISSING"]


def test_unreadable_limit_is_no_pass():
    assert "VPORT_LANE_MISSING" in _cls(VL.check(_landing(), _ports(rt=None))[1])


def test_scoped_bind_judges_only_its_own_ports():
    rec, errs = VL.check(_landing(), _ports(rt=31), scope={"kv3_hub_C"})
    assert not errs and rec["ports"]["vport_EN_0"]["findings"]
    assert VL.check(_landing(), _ports(rt=31), scope={"kv3_pv_v1n"})[1]


def test_port_of_unknown_type_is_a_finding_in_every_bind():
    for scope in (None, {"kv3_hub_C"}):
        rec, errs = VL.check(_landing(), {"vport_EN_0": dict(DQ=104, RT=150, type=None)}, scope=scope)
        assert _cls(errs) == ["VPORT_TYPE_UNKNOWN"] and rec["ports"]["vport_EN_0"]["judged"]


def test_errors_are_never_latency_advisory():
    land = _landing(vq=(50, 49), ret=None)
    for e in VL.check(land, _ports(rt=31))[1]:
        assert not LP.is_advisory(e, {}) and not LP.is_advisory(e, {LP.LAST_ENV: "1"}), e


def _binder(dq, rt):
    cell = NS(kind="leaf", module="qkd_pv16_vport_b", ytype="$paramod", path="vport_EN_0", params={"RT": rt})
    other = NS(kind="leaf", module="qkd_pv16_selcp", ytype="x", path="u", params={})
    return NS(F=NS(cells=[cell, other]), param_defaults={("$paramod", "qkd_pv16_vport_b"): {"DQ": dq, "RT": "15"}},
              cpart={0: "pv_1"}, parts={"pv_1": {"type": "kv3_pv_v1n"}})


def test_bind_check_reads_the_bound_parameters():
    assert VL.binder_ports(_binder("104", "150")) == {"vport_EN_0": dict(DQ=104, RT=150, type="kv3_pv_v1n")}
    assert not VL.bind_check(_binder("104", "150"), dict(landing=_landing()))[1]
    errs = VL.bind_check(_binder("15", "31"), dict(landing=_landing()))[1]
    assert _cls(errs) == ["VPORT_LIMITS_HELP", "VPORT_RT_LIMIT"] and errs[-1] == VL.HELP.format(n=1)
    assert "--types" in VL.HELP and "--trial" in VL.HELP and not LP.is_advisory(errs[-1], {})
    empty = _binder("1", "1")
    empty.F.cells = empty.F.cells[1:]
    assert VL.bind_check(empty, dict(landing=[])) == (None, [])


def test_bind_py_runs_the_check(tmp_path):
    """execute bind.py's own lines, so a wrong name there fails here and not in a launch"""
    text = (HERE / "bind.py").read_text()
    block = re.search(r"    # VPORT-LIMITS.*?\n(?=    # DIE-HBM-92-LCHK F4)", text, re.S).group(0)
    B = _binder("15", "31")
    B.by_type, B.types, B.errors = {"kv3_pv_v1n": 1}, {}, []
    rep, wrote = {}, {}
    env = dict(a=NS(trial=False), plan_read_sha="p" * 64, B=B, bg=dict(landing=_landing()), rep=rep, out=tmp_path, json=json, only_types_select=lambda a, b: None,
               _fresh_write_text=lambda f, t: wrote.update({f.name: json.loads(t)}))
    exec(re.sub(r"^    ", "", block, flags=re.M), env)
    assert _cls(B.errors) == ["VPORT_LIMITS_HELP", "VPORT_RT_LIMIT"] and rep["vport_limits"]["errors"] == 1
    assert wrote["bind_vport_limits.json"]["ports"]["vport_EN_0"]["RT"] == 100
    B.errors.clear()
    env.update(a=NS(trial=True), only_types_select=lambda a, b: {"kv3_pv_v1n"})
    exec(re.sub(r"^    ", "", block, flags=re.M), env)
    assert not B.errors and rep["vport_limits"]["trial"] and SAC.bind_do_not_count(tmp_path)["do_not_count"]
    env.update(a=NS(trial=False), only_types_select=lambda a, b: {"kv3_hub_C"})
    exec(re.sub(r"^    ", "", block, flags=re.M), env)
    assert not B.errors and not rep["vport_limits"]["trial"] and not SAC.bind_do_not_count(tmp_path)


def test_only_a_trial_goes_on_and_it_is_marked(tmp_path, monkeypatch):
    bad, bg, own = _binder("15", "31"), dict(landing=_landing()), {"kv3_pv_v1n"}
    for scope, trial, stops in ((own, True, False), (own, False, True), (None, True, False), (None, False, True)):
        rec, errs = VL.bind_check(bad, bg, scope, tmp_path, trial)
        assert bool(errs) is stops and rec["errors"] == 1, (scope, trial)
        d = SAC.bind_do_not_count(tmp_path)
        assert bool(d) is not stops and (stops or "VPORT_RT_LIMIT" in d["findings"][0])
    monkeypatch.setenv(SAC.TRIAL_ENV, "1")
    assert not VL.bind_check(bad, bg, own, tmp_path)[1] and SAC.bind_do_not_count(tmp_path)
    monkeypatch.delenv(SAC.TRIAL_ENV)
    assert VL.bind_check(bad, bg, own, tmp_path)[1] and not SAC.bind_do_not_count(tmp_path)
    assert not VL.bind_check(_binder("104", "150"), bg, own, tmp_path, True)[1] and not SAC.bind_do_not_count(tmp_path)


def _fresh(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def _set(mp, dq, rt):
    for k, v in (("OT_KV_VPORT_DQ", dq), ("OT_KV_VPORT_RT", rt)):
        mp.delenv(k, raising=False) if v is None else mp.setenv(k, str(v))


def test_bounds_follow_the_environment_and_defaults_stay(monkeypatch):
    ba, rc = HERE.parent / "qwen_kv_die/kv_bootage.py", HERE / "regen_constants.py"
    for dq, rt, want in ((None, None, (15, 95)), (104, 150, (104, 150)), (None, 239, (15, 239))):
        _set(monkeypatch, dq, rt)
        b, r = _fresh("ba_probe", ba).BOUNDS, _fresh("rc_probe", rc)
        assert (b["VPORT_DQ"], b["VPORT_RT"]) == want == (r.VPORT_DQ_MAX, r.VPORT_RT_MAX)


@pytest.mark.parametrize("dq,rt", [(105, 150), (104, 151), (14, 95), (15, 240), (15, 94)])
def test_bounds_beyond_the_rtl_tap_are_refused(monkeypatch, dq, rt):
    _set(monkeypatch, dq, rt)
    with pytest.raises(AssertionError):
        _fresh("ba_probe", HERE.parent / "qwen_kv_die/kv_bootage.py")


def test_bind_hook_writes_both_bounds(monkeypatch):
    """the KV param_regen hook is what puts the bounds into the bound port: a DQ left at 15 there is the fault this PR closes"""
    hook = HERE.parents[1] / "physical/die_plan/qwen_kvsys/bind/kvbind1025/regen_agebounds_2144.py"
    port = NS(module="qkd_pv16_vport_b", ytype="p", path="vport_EN_0", params={"DQ": "15", "RT": "31"})
    ctl = NS(module="ot_qwen_tp8_pv_wide_ctl_tbf", ytype="c", path="pvw_0", params={"FIRST_INPUT_AGE": "127"})
    ctx = NS(F=NS(cells=[port, ctl]), param_defaults={})
    monkeypatch.delenv("OT_KV_BOOT_WIDE", raising=False)
    # since #1392 the hook names DQ only when it is not the RTL default 15
    for dq, rt, want in ((None, None, dict(RT=95)), (104, 150, dict(DQ=104, RT=150))):
        _set(monkeypatch, dq, rt)
        assert _fresh("hook_probe", hook).regen(ctx)["params"]["vport_EN_0"] == want
