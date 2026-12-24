import json, pathlib, sys
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import ft_leg_gate as F

TGT = "blk_t1"
OTH = "other_t2"


def slot(name, stations, w):
    return {"name": name, "in_face": "W", "out_face": "E", "in_window_um": [400, 600], "out_window_um": [400, 600],
            "stations": len(stations), "regs_um": stations}


def ptype(L, w=None, n=1):
    # in (0,500) -> station (L,500) -> out (2L,500): both legs exactly L
    return {"outline_um": [w or 2 * L, 1000.0], "ft_slots": [slot("s%d" % i, [[L, 500]], 2 * L) for i in range(n)]}


def plan(**types):
    return {"partitions": [{"name": "p_" + t, "type": t} for t in types], "partition_types": types}


def run(p, targets=None, env=None):
    logs = []
    F.check(p, targets=targets, environ=env or {}, log=logs.append)
    return logs


def test_target_below_limit_passes():
    run(plan(**{TGT: ptype(404.0)}), {TGT})


def test_target_exactly_at_limit_passes():
    run(plan(**{TGT: ptype(405.0)}), {TGT})


def test_target_405_001_fails_naming_type_slot_leg_limit():
    with pytest.raises(F.FtLegError) as e:
        run(plan(**{TGT: ptype(405.001)}), {TGT})
    m = str(e.value)
    assert "type blk_t1 slot s0: ft leg in->s0 405.001 um > limit 405 um (default)" in m and "respace_ft.py" in m


def test_other_type_with_500_only_reports_the_summary_line():
    logs = run(plan(**{TGT: ptype(100.0), OTH: ptype(500.0, n=2)}), {TGT})
    assert "ft_leg_gate: 1 other type(s) with ft legs > 405 um (report only, 2 slot(s)): other_t2" in logs


def test_summary_names_every_other_type_sorted_with_count():
    logs = run(plan(zz=ptype(500.0), aa=ptype(600.0), **{TGT: ptype(100.0)}), {TGT})
    assert "ft_leg_gate: 2 other type(s) with ft legs > 405 um (report only, 2 slot(s)): aa, zz" in logs


def test_target_without_ft_slots_passes():
    p = plan(**{TGT: {"outline_um": [100, 100]}, OTH: ptype(500.0)})
    run(p, {TGT})


def test_die_kit_all_abstract_reports_only_never_fails():
    p = plan(a=ptype(900.0), b=ptype(500.0))
    logs = run(p)                       # no target: write_kit
    assert any("2 other type(s) with ft legs > 405 um (report only" in l and "a, b" in l for l in logs)
    assert any("none (report only)" in l for l in logs)


def test_control_removing_a_station_makes_the_target_red():
    ok = plan(**{TGT: {"outline_um": [1000, 1000], "ft_slots": [slot("s0", [[250, 500], [500, 500], [750, 500]], 1000)]}})
    run(ok, {TGT})
    bad = json.loads(json.dumps(ok))
    bad["partition_types"][TGT]["ft_slots"][0]["regs_um"].pop(1)       # legs 250, 500, 250
    with pytest.raises(F.FtLegError):
        run(bad, {TGT})


def test_manhattan_not_euclid():
    p = plan(**{TGT: {"outline_um": [250, 1000], "ft_slots": [slot("s0", [[250, 750]], 250)]}})   # in leg 500 Manhattan / 353.6 Euclid
    assert F.slot_legs(p["partition_types"][TGT], p["partition_types"][TGT]["ft_slots"][0])[0] == 500.0
    with pytest.raises(F.FtLegError):
        run(p, {TGT})


def test_every_slot_of_the_target_is_checked_not_only_the_first():
    t = ptype(300.0, n=3)
    t["outline_um"] = [600, 1000]
    t["ft_slots"][2]["regs_um"] = [[500, 500]]                         # legs 500, 100
    with pytest.raises(F.FtLegError) as e:
        run(plan(**{TGT: t}), {TGT})
    assert "slot s2" in str(e.value) and "slot s0" not in str(e.value)


def test_env_override_is_applied_and_recorded():
    p = plan(**{TGT: ptype(500.0)})
    logs = run(p, {TGT}, {"OT_FT_LEG_MAX_UM": "600"})
    assert "leg limit 600 um (env OT_FT_LEG_MAX_UM=600)" in logs[0]
    with pytest.raises(F.FtLegError) as e:
        run(p, {TGT}, {"OT_FT_LEG_MAX_UM": "450"})
    assert "limit 450 um (env OT_FT_LEG_MAX_UM=450)" in str(e.value)
    assert "(default)" in run(plan(**{TGT: ptype(100.0)}), {TGT})[0]


def test_resolve_targets_by_name_pattern_and_variant():
    types = {"blk_t1": {}, "blk_t1__v2": {}, "blk_t2": {}, "x": {"split_of": "blk_t2"}}
    assert F.resolve_targets(types, "blk_t1") == {"blk_t1", "blk_t1__v2"}
    assert F.resolve_targets(types, "blk_t2, nothing") == {"blk_t2", "x"}
    assert F.resolve_targets(types, "blk_*") == {"blk_t1", "blk_t1__v2", "blk_t2", "x"}
    assert F.resolve_targets(types, None) == set()


def _bind_args(tmp_path):
    import argparse
    pf = tmp_path / "p.json"
    pf.write_text("{}")
    return argparse.Namespace(plan=str(pf))


def _prep_bind(monkeypatch, raw, tmp_path):
    import bind as BD
    monkeypatch.setattr(BD, "_seal_gate", lambda *_: 0)
    monkeypatch.setattr(BD, "_bind_through_landings", lambda a: (raw, tmp_path, object(), {}, {}))
    monkeypatch.setattr(BD, "unknown_plan_keys", lambda r: [])

    class Stop(Exception):
        pass

    def stop(*a, **k):
        raise Stop
    monkeypatch.setattr(BD, "r8_fail_fast", stop)       # first call after the gate: a passing gate reaches it
    return BD, Stop


def test_gate_is_wired_into_cmd_bind_a_target_over_the_limit_refuses(monkeypatch, tmp_path, capsys):
    raw = plan(**{TGT: ptype(405.001), OTH: ptype(500.0)})
    BD, Stop = _prep_bind(monkeypatch, raw, tmp_path)
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", TGT)
    assert BD.cmd_bind(_bind_args(tmp_path)) == 4
    out = capsys.readouterr().out
    assert "bind: REFUSED: ft_leg_gate FAILED" in out and "type blk_t1 slot s0" in out


def test_cmd_bind_passes_the_gate_when_only_another_type_is_over(monkeypatch, tmp_path, capsys):
    raw = plan(**{TGT: ptype(100.0), OTH: ptype(500.0)})
    BD, Stop = _prep_bind(monkeypatch, raw, tmp_path)
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", TGT)
    with pytest.raises(Stop):
        BD.cmd_bind(_bind_args(tmp_path))
    assert "1 other type(s) with ft legs > 405 um (report only, 1 slot(s)): other_t2" in capsys.readouterr().out


def test_full_bind_without_target_reports_only(monkeypatch, tmp_path):
    raw = plan(**{TGT: ptype(900.0)})
    BD, Stop = _prep_bind(monkeypatch, raw, tmp_path)
    monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
    with pytest.raises(Stop):
        BD.cmd_bind(_bind_args(tmp_path))


def test_die_kit_write_kit_is_wired_report_only(monkeypatch, tmp_path):
    import die_trial as DT
    seen = []

    class Stop(Exception):
        pass

    def fake(raw, targets=None, **k):
        seen.append((raw, targets))
        raise Stop
    monkeypatch.setattr(F, "check", fake)
    with pytest.raises(Stop):
        DT.write_kit(str(pathlib.Path(__file__).parent / "examples" / "tiny_plan.json"), str(tmp_path))
    assert seen and "partition_types" in seen[0][0] and not seen[0][1]
