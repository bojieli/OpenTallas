"""FORMG-GEN-PIN 12-16 (option a'): the BIND-PIN overlay of the S81 formG / QC binds was refused by the static API scan because rt/current's
bind.py calls reset_port_relays.apply_lane_trees, which the bind's reset_port_relays.py lacks.  bind.py calls it only for a type with
reset.lane_trees, so for a plan that never names lane_trees the gap is waived (the pin is accepted); a plan that names it, a plan that cannot
be read, no plan, or any other gap keeps the refusal.
    python3 -m pytest -q tools/autopilot/test_bind_pin_lanetrees_guard.py"""
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

GAP = "bind.py: reset_port_relays.apply_lane_trees"
RPR_OLD = "class PortRelayError(Exception):\n    pass\n\ndef apply(text, rows):\n    return text, {}\n"
RPR_NEW = RPR_OLD + "\ndef apply_lane_trees(text, rows):\n    return text, {}\n"
BIND_NEW = ("def emit(t, f):\n    lane_trees = t.get('reset', {}).get('lane_trees')\n    if lane_trees:\n        import reset_port_relays\n"
            "        reset_port_relays.apply_lane_trees(f, lane_trees)\n    import reset_port_relays\n    reset_port_relays.apply(f, [])\n")
BIND_OLD = "def emit(t, f):\n    import reset_port_relays\n    reset_port_relays.apply(f, [])\n"


def rt(root, rpr, bind, extra=""):
    d = Path(root) / "tools" / "die_plan"
    d.mkdir(parents=True)
    (d / "reset_port_relays.py").write_text(rpr)
    (d / "bind.py").write_text(bind + extra)
    return str(root)


def rts(tmp_path, extra=""):
    new = rt(tmp_path / "new", RPR_NEW, BIND_NEW, extra)
    old = rt(tmp_path / "old", RPR_OLD, BIND_OLD)
    return new, old, {"generators": KW.rt_generator_hashes(old)}


def plan(tmp_path, types):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps({"partition_types": types}))
    return str(p)


@pytest.fixture(autouse=True)
def fresh():
    KW.PLAN_KEY_MEMO.clear()
    KW.PIN_API_MEMO.clear()
    yield
    KW.PLAN_KEY_MEMO.clear()


def test_the_static_scan_reports_exactly_this_gap(tmp_path):
    new, old, stamp = rts(tmp_path)
    assert stamp["generators"], "bind_tool_stamp GENERATORS must list reset_port_relays.py"
    assert KW.pin_api_gaps(new, old, ["reset_port_relays.py"]) == [GAP]


def test_a_plan_without_lane_trees_accepts_the_pin(tmp_path):
    new, old, stamp = rts(tmp_path)
    p = plan(tmp_path, {"svc_lo_dsdv_svc_rs__t3": {"reset": {"port_relays": [], "bank_taps": []}}})
    pins = KW.bind_pins(stamp, new, old, "ac15acf1d7e8", plan=p)
    assert pins and pins["rt"] == old and pins["sha"] == "ac15acf1d7e8" and list(pins["files"]) == ["reset_port_relays.py"]
    assert pins["waived_gaps"] == [GAP]


@pytest.mark.parametrize("how", ["lane_trees", "no_plan", "unreadable"])
def test_the_pin_stays_refused_otherwise(tmp_path, how):
    new, old, stamp = rts(tmp_path)
    p = {"lane_trees": plan(tmp_path, {"kv3_pc": {"reset": {"lane_trees": [{"net": "rst_n"}]}}}), "no_plan": None,
         "unreadable": str(tmp_path / "gone.json")}[how]
    assert KW.bind_pins(stamp, new, old, "x", plan=p) is None


def test_another_gap_still_refuses(tmp_path):
    new, old, stamp = rts(tmp_path, extra="\ndef other(f):\n    import reset_port_relays as R\n    R.apply_newer_thing(f)\n")
    p = plan(tmp_path, {"t": {}})
    assert sorted(KW.pin_api_gaps(new, old, ["reset_port_relays.py"])) == sorted([GAP, "bind.py: reset_port_relays.apply_newer_thing"])
    assert KW.bind_pins(stamp, new, old, "x", plan=p) is None


def test_a_plan_on_another_host_is_read_with_grep(tmp_path, monkeypatch):
    new, old, stamp = rts(tmp_path)
    calls = []

    def fake_run(argv, **kw):
        calls.append(argv)
        rc = {"h_absent": 1, "h_present": 0}.get(argv[-2], 255)
        return SimpleNamespace(returncode=rc, stdout="", stderr="")
    monkeypatch.setattr(KW.HH, "run", fake_run)
    remote = "/srv/remote/plan.json"
    assert KW.bind_pins(stamp, new, old, "x", plan=remote, hosts=["down", "h_absent"])["waived_gaps"] == [GAP]
    assert [c[-2] for c in calls] == ["down", "h_absent"] and "grep -qF '\"lane_trees\"' /srv/remote/plan.json" == calls[-1][-1]
    KW.PLAN_KEY_MEMO.clear()
    assert KW.bind_pins(stamp, new, old, "x", plan=remote, hosts=["h_present"]) is None
    KW.PLAN_KEY_MEMO.clear()
    assert KW.bind_pins(stamp, new, old, "x", plan=remote, hosts=["down"]) is None             # nobody could read it: refused


def test_bind_rt_follow_reads_the_die_plan(tmp_path, monkeypatch):
    new, old, stamp = rts(tmp_path)
    p = plan(tmp_path, {"t": {"reset": {}}})
    cfg = {"dies": {"s81": {"plan": p, "gen_host": "epyc8", "kit_rtl": {"mode": "bind", "bind_out": "/b"}}}}
    monkeypatch.setattr(KW, "load_bind_stamp", lambda c, d, b: stamp)
    monkeypatch.setattr(KW, "rt_fit_for_stamp", lambda st, root, cur: (old, "ac15acf1d7e8"))
    KW.BIND_RT_FIT.clear()
    f = KW.bind_rt_follow(cfg, "s81", {"tools_rt": new, "tools_sha": "ffee479587ad"})
    assert f["tools_rt"] == new and f["gen_pins"]["sha"] == "ac15acf1d7e8" and f["gen_pins"]["waived_gaps"] == [GAP]
    KW.BIND_RT_FIT.clear()
    KW.PLAN_KEY_MEMO.clear()
    (tmp_path / "x").mkdir()
    lt = plan(tmp_path / "x", {"t": {"reset": {"lane_trees": [1]}}})
    f = KW.bind_rt_follow(cfg, "s81", {"tools_rt": new, "tools_sha": "ffee479587ad"}, plan=lt)     # the row's plan wins over the die's
    assert f["tools_rt"] == old                                                                     # refused: whole bind rt


def test_real_bind_py_guards_the_call():
    src = (Path(KW.__file__).resolve().parents[1] / "die_plan" / "bind.py").read_text()
    i = src.index("reset_port_relays.apply_lane_trees(")
    assert 'lane_trees = t.get("reset", {}).get("lane_trees")\n        if lane_trees:' in src[i - 400:i]
    assert src.count("apply_lane_trees(") == 1


def test_spec_plan_path():
    assert KW.spec_plan_path({"src": "/s", "plan": "physical/p.json"}) == "/s/physical/p.json"
    assert KW.spec_plan_path({"src": "/s", "plan": "/a/p.json"}) == "/a/p.json" and KW.spec_plan_path({}) == ""
    cfg = {"dies": {"s81": {"plan": "/die/plan.json"}}}
    assert KW.rt_plan_kw(cfg, "s81", {"plan": "/die/plan.json"}) == {}                  # the die plan: bind_rt_follow's default
    assert KW.rt_plan_kw(cfg, "s81", {"plan": "/row/plan.json"}) == {"plan": "/row/plan.json"}


def test_shell_probe_matches_python(tmp_path):
    p = plan(tmp_path, {"t": {"reset": {"lane_trees": []}}})
    assert subprocess.run(["bash", "-c", "grep -qF '\"lane_trees\"' " + p]).returncode == 0
