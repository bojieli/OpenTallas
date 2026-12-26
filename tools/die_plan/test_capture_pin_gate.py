import argparse
import json
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import capture_pin_gate as C

TGT, OTH = "blk_t1", "other_t2"


def ptype(rect, window=(100, 200), face="W", outline=(1000.0, 1000.0), **band):
    return {"outline_um": list(outline), "buses": [{"name": "x_i", "face": face, "window_um": list(window), "width": 64}],
            "clock": {"landing_contract": {"bands": {"x_i": dict(rect_um=rect, **band)}}}}


def plan(**types):
    return {"partitions": [{"name": "p_" + t, "type": t} for t in types], "partition_types": types}


def run(p, targets=None, env=None):
    logs = []
    C.check(p, targets=targets, environ=env or {}, log=logs.append)
    return logs


def test_band_beside_its_pins_passes_even_when_its_far_corner_is_far():
    logs = run(plan(**{TGT: ptype([17, 100, 700, 200])}), {TGT})
    assert "1 band(s) judged" in logs[0]


def test_exactly_at_the_limit_passes_and_just_over_fails_with_the_names():
    run(plan(**{TGT: ptype([200, 100, 300, 200])}), {TGT})
    with pytest.raises(C.CapturePinError) as e:
        run(plan(**{TGT: ptype([200.2, 100, 300, 200])}), {TGT})
    assert "type blk_t1 band x_i: farthest pin to capture band 200.2 um > limit 200 um (default)" in str(e.value)


def test_the_farthest_pin_counts_not_the_window_centre():
    # band just above the window: near end 20, centre 120, far end 220
    with pytest.raises(C.CapturePinError):
        run(plan(**{TGT: ptype([10, 210, 60, 250], window=(0, 200))}), {TGT})
    run(plan(**{TGT: ptype([10, 210, 60, 250], window=(20, 200))}), {TGT})


@pytest.mark.parametrize("face,near,far", [
    ("W", [10, 100, 60, 200], [300, 100, 350, 200]), ("E", [940, 100, 990, 200], [600, 100, 650, 200]),
    ("S", [100, 10, 200, 60], [100, 300, 200, 350]), ("N", [100, 940, 200, 990], [100, 600, 200, 650])])
def test_every_face(face, near, far):
    run(plan(**{TGT: ptype(near, face=face)}), {TGT})
    with pytest.raises(C.CapturePinError):
        run(plan(**{TGT: ptype(far, face=face)}), {TGT})


def test_real_su_c_rows_before_and_after():
    old, new = [17.28, 933.0172, 108.752, 975.9106], [17.28, 478.17, 108.752, 521.06]
    kw = dict(window=(553.968, 645.44), outline=(1226.88, 1399.68))
    with pytest.raises(C.CapturePinError):
        run(plan(**{TGT: ptype(old, **kw)}), {TGT})
    run(plan(**{TGT: ptype(new, **kw)}), {TGT})


def test_other_types_are_reported_not_failed_and_no_target_never_fails():
    p = plan(**{TGT: ptype([10, 100, 60, 200]), OTH: ptype([500, 100, 550, 200])})
    for t in ({TGT}, None):
        assert any("1 other type(s)" in x and "other_t2 (worst 500)" in x for x in run(p, t))


def test_every_rect_of_a_split_band_is_judged():
    t = ptype([10, 100, 60, 200], rects_um=[[10, 100, 60, 200], [500, 100, 550, 200]])
    with pytest.raises(C.CapturePinError):
        run(plan(**{TGT: t}), {TGT})


def test_feed_through_window_and_missing_window():
    t = ptype([500, 100, 550, 200])
    t["buses"] = []
    assert any("cannot judge (no-window) type blk_t1 band x_i" in x for x in run(plan(**{TGT: t}), {TGT}))
    t["ft_slots"] = [{"name": "x", "in_face": "W", "in_window_um": [100, 200]}]
    with pytest.raises(C.CapturePinError):
        run(plan(**{TGT: t}), {TGT})


def test_malformed_target_fails_malformed_other_does_not():
    bad = ptype([10, 100, 60])
    with pytest.raises(C.CapturePinError) as e:
        run(plan(**{TGT: bad}), {TGT})
    assert "cannot judge type blk_t1 band x_i" in str(e.value)
    assert any("cannot judge (malformed) type other_t2" in x for x in run(plan(**{TGT: ptype([10, 100, 60, 200]), OTH: bad}), {TGT}))


def test_monitor_bands_are_skipped_and_the_limit_can_be_set():
    t = ptype([300, 100, 350, 200])
    t["clock"]["landing_contract"]["bands"]["monitor_0"] = {"rect_um": [900, 900, 950, 950]}
    logs = run(plan(**{TGT: t}), {TGT}, {C.ENV_LIMIT: "300"})
    assert "limit 300 um (env" in logs[0] and "1 band(s) judged" in logs[0]
    with pytest.raises(C.CapturePinError):
        run(plan(**{TGT: t}), {TGT}, {C.ENV_LIMIT: "abc"})
    assert any("WARNING" in x for x in run(plan(**{TGT: t}), None, {C.ENV_LIMIT: "-1"}))


FAR, NEAR = [300, 100, 350, 200], [10, 100, 60, 200]


def bind_run(monkeypatch, tmp_path, rect, **env):
    """-> True when cmd_bind refused with 4, False when it went on to the first step after the checks"""
    import bind as BD
    raw = plan(**{TGT: ptype(rect), OTH: ptype([500, 100, 550, 200])})
    pf = tmp_path / "p.json"
    pf.write_text(json.dumps(raw))

    class Stop(Exception):
        pass

    def stop(*a, **k):
        raise Stop
    monkeypatch.setattr(BD, "_seal_gate", lambda *_: 0)
    monkeypatch.setattr(BD, "_bind_through_landings", lambda a: (raw, tmp_path, object(), {}, {}))
    monkeypatch.setattr(BD, "unknown_plan_keys", lambda r: [])
    monkeypatch.setattr(BD, "r8_fail_fast", stop)            # the first call after the checks
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", TGT)
    for k in (C.ENV_STOP, C.ENV_LIMIT):
        monkeypatch.delenv(k, raising=False)
    for k, v in env.items():
        monkeypatch.setenv(k, v)
    try:
        assert BD.cmd_bind(argparse.Namespace(plan=str(pf))) == 4
        return True
    except Stop:
        return False


def test_bind_over_the_limit_warns_by_default_and_goes_on(monkeypatch, tmp_path, capsys):
    assert bind_run(monkeypatch, tmp_path, FAR) is False
    out = capsys.readouterr().out
    assert "bind: WARNING: capture_pin_gate FAILED (1)" in out and "type blk_t1 band x_i: farthest pin to capture band 300.0 um > limit 200" in out
    assert "bind: goes on" in out and "REFUSED" not in out and "1 other type(s) with capture bands" in out


def test_bind_with_the_stop_setting_refuses_only_a_finding(monkeypatch, tmp_path, capsys):
    assert bind_run(monkeypatch, tmp_path, FAR, OT_CAPTURE_PIN_STOP="1") is True
    assert "bind: REFUSED: capture_pin_gate FAILED (1)" in capsys.readouterr().out
    assert bind_run(monkeypatch, tmp_path, NEAR, OT_CAPTURE_PIN_STOP="1") is False
    assert "WARNING" not in capsys.readouterr().out


def test_unreadable_band_warns_and_stops_only_with_the_setting(monkeypatch, tmp_path, capsys):
    assert bind_run(monkeypatch, tmp_path, [10, 100, 60]) is False
    assert "bind: WARNING:" in capsys.readouterr().out
    assert bind_run(monkeypatch, tmp_path, [10, 100, 60], OT_CAPTURE_PIN_STOP="1") is True


def test_malformed_limit_never_ends_a_bind_and_the_default_is_used(monkeypatch, tmp_path, capsys):
    assert bind_run(monkeypatch, tmp_path, FAR, OT_CAPTURE_PIN_MAX_UM="abc") is False
    out = capsys.readouterr().out
    assert "is not a positive number of um; using the default 200 um" in out and "band x_i: farthest pin to capture band 300.0 um" in out
    assert bind_run(monkeypatch, tmp_path, NEAR, OT_CAPTURE_PIN_MAX_UM="abc", OT_CAPTURE_PIN_STOP="1") is True


@pytest.mark.parametrize("where", ["check", "resolve_targets"])
def test_any_other_exception_in_the_check_never_ends_a_bind(monkeypatch, tmp_path, capsys, where):
    def boom(*a, **k):
        raise RuntimeError("broken check")
    monkeypatch.setattr(C, where, boom)
    assert bind_run(monkeypatch, tmp_path, NEAR) is False
    assert "bind: WARNING: capture_pin_gate could not judge the plan: RuntimeError: broken check" in capsys.readouterr().out
    assert bind_run(monkeypatch, tmp_path, NEAR, OT_CAPTURE_PIN_STOP="1") is True


def test_window_declared_only_on_the_die_port_is_used(monkeypatch):
    import clock_landing_plan as L
    t = ptype([500, 100, 550, 200])
    t["buses"] = [{"name": "x_i", "width": 64}]
    p = plan(**{TGT: t})
    assert any("cannot judge (no-window)" in x for x in run(p, {TGT}))
    monkeypatch.setattr(L, "_fill_ft_windows", lambda raw, path: (_ for _ in ()).throw(KeyError("die")))
    monkeypatch.setattr(L, "_fill_port_windows", lambda raw, path, table: raw["partition_types"][TGT].update(
        _cland_geom={"x_i": {"face": "W", "window_um": [100, 200]}}))
    logs = []
    with pytest.raises(C.CapturePinError):
        C.check(p, {TGT}, environ={}, log=logs.append, path="p.json")
    assert any("slot window fill did not run (KeyError" in x for x in logs)
    assert "_cland_geom" not in p["partition_types"][TGT], "the caller's plan must stay unchanged"
