import json, pathlib, sys
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import ft_unrouted as F

UT = "dsdv_slice_c3x_C__t1"      # on the unrouted list
RT = "tf"                        # on the routed list


def plan(stations, t=UT, w=1000.0, h=1000.0, n=1):
    slot = {"name": "s0", "in_face": "W", "out_face": "E", "in_window_um": [400, 600], "out_window_um": [400, 600],
            "stations": len(stations), "regs_um": stations}
    return {"partitions": [{"name": "p0", "type": t}],
            "partition_types": {t: {"outline_um": [w, h], "ft_slots": [dict(slot, name="s%d" % i) for i in range(n)]}}}


def run(p, env=None):
    logs = []
    F.check(p, environ=env or {}, log=logs.append)
    return logs


def two_leg(L):
    # in (0,500) -> station (L,500) -> out (2L,500): both legs are exactly L
    return plan([[L, 500]], w=2 * L)


def test_below_limit_passes():
    run(two_leg(404.0))


def test_exactly_at_limit_passes():
    run(two_leg(405.0))


def test_just_over_limit_fails_naming_type_slot_leg_limit():
    with pytest.raises(SystemExit) as e:
        run(two_leg(405.001))
    m = str(e.value)
    assert UT in m and "slot s0" in m and "405.001" in m and "limit 405" in m and "respace_ft.py" in m


def test_routed_type_is_not_checked():
    run(plan([[5000, 500]], t=RT, w=10000))


def test_unrouted_types_are_printed_in_the_output():
    assert UT in run(two_leg(100.0))[0]


def test_control_removing_a_station_makes_it_red():
    ok = plan([[250, 500], [500, 500], [750, 500]])      # legs 250 each
    run(ok)
    bad = json.loads(json.dumps(ok))
    bad["partition_types"][UT]["ft_slots"][0]["regs_um"].pop(1)   # legs 250, 500, 250
    with pytest.raises(SystemExit):
        run(bad)


def test_manhattan_not_euclid():
    # (0,500)->(300,800): Manhattan 600 > 405 although Euclid 424.3 ... use 250,250: Manhattan 500, Euclid 353.6 < 405
    p = plan([[250, 750]], w=250)         # in (0,500)->(250,750)=500 M / 353.6 E ; (250,750)->(250,500)=250
    with pytest.raises(SystemExit):
        run(p)


def test_every_slot_is_checked_not_only_the_first():
    p = plan([[300, 500]], w=600, n=3)
    p["partition_types"][UT]["ft_slots"][2]["regs_um"] = [[500, 500]]    # legs 500, 100
    with pytest.raises(SystemExit) as e:
        run(p)
    assert "slot s2" in str(e.value) and "slot s0" not in str(e.value)


def test_env_override_is_applied_and_recorded():
    p = two_leg(500.0)
    logs = run(p, {"OT_FT_LEG_MAX_UM": "600"})
    assert "OT_FT_LEG_MAX_UM=600" in logs[0]
    with pytest.raises(SystemExit):
        run(p, {"OT_FT_LEG_MAX_UM": "450"})
    assert "default" in run(two_leg(100.0))[0]


def test_completeness_a_type_on_neither_list_fails():
    with pytest.raises(SystemExit) as e:
        run(plan([[10, 500]], t="brand_new_type__t1"))
    assert "type brand_new_type__t1 is neither on the unrouted nor on the routed list of ft_unrouted.py" in str(e.value)


def test_completeness_a_type_on_both_lists_fails(monkeypatch):
    monkeypatch.setattr(F, "_R", F._R + [F.re.compile(UT)])
    with pytest.raises(SystemExit):
        run(plan([[10, 500]]))


def test_type_without_stations_or_unused_is_not_classified():
    p = plan([[10, 500]], t="new_t")
    p["partitions"] = []
    run(p)
    q = plan([[10, 500]], t="new_t")
    q["partition_types"]["new_t"]["ft_slots"][0].pop("regs_um")
    run(q)


def test_unrouted_list_matches_the_epyc7_source_samples():
    for t in ("col_h10_r0_p1__t1__cl911743eb_x", "dsdv_slice_c1x_C__t10", "dsdv_slice_lepe_mu_a", "svc_lo_dsdv_svc_rs__t7",
              "svc_hi_dsdv_svc_rs__t4_att", "ot_s81sl_kv_leaf__t2"):
        assert F.is_unrouted(t), t
    for t in ("dsdv_slice_c1x_C__t6", "dsdv_slice_c1x_C__t11", "svc_lo_dsdv_svc_rs__t8", "xdsdv_slice_c3x_C__t1", "tf"):
        assert not F.is_unrouted(t), t


def test_gate_is_wired_into_write_kit(monkeypatch, tmp_path):
    import die_trial as DT
    seen = []

    class Stop(Exception):
        pass

    def fake(raw, *a, **k):
        seen.append(raw)
        raise Stop
    monkeypatch.setattr(F, "check", fake)
    with pytest.raises(Stop):
        DT.write_kit(str(pathlib.Path(__file__).parent / "examples" / "tiny_plan.json"), str(tmp_path))
    assert seen and "partition_types" in seen[0]
