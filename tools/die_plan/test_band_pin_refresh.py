"""band_pin_refresh: the recorded landing pin against its real port window -- audit, group repair, PINWINDOW gate.

The fixtures mirror the measured KV cases: a sound band (pin == window centre), kv3_pv_v3's 100.8294 um stale pin
that flips a band from 402.316 (in reach) to 443.713 um (over), and kv3_pv_v2's 1,080.0 um cut-sized offset.
"""
import copy
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import band_pin_refresh as B  # noqa: E402
import clock_landing_plan as C  # noqa: E402

REACH = 405 - 2.16


def _plan(pin=None, xy=None, rects=None, hop=None, tap=True, ports=(), outline=(2160.0, 1520.64),
          window=(2018.988, 2068.78), face="S", bus="i_vport_W_N_vo_d2"):
    """one type, one S-face band; `pin` defaults to the real window centre so the band is sound"""
    centre = [sum(window) / 2, 0.0] if face == "S" else [0.0, sum(window) / 2]
    pin = list(centre if pin is None else pin)
    rects = [list(r) for r in (rects if rects is not None else [[2073.6, 302.4, 2114.64, 331.56]])]
    band = {"instance": "u_cland_" + bus, "rect_um": list(rects[0]), "width": 671,
            "max_pin_to_band_hop_um": 402.316 if hop is None else hop}
    if len(rects) > 1:
        band["rects_um"] = rects
    src = {"name": bus, "ready": "landing_ready_" + bus, "fault": "landing_fault_" + bus, "tap": 0,
           "xy_um": list(pin if xy is None else xy), "pin_xy_um": list(pin),
           "band": {"rect_um": list(rects[0]), "max_pin_to_band_hop_um": band["max_pin_to_band_hop_um"]}}
    clock = {"landing_contract": {"bands": {bus: band}, "collector_local_sources": [src], "pins": []}}
    if tap:
        # as on the real plans: _scalar quantises the entry window, so the tap sits a couple of um off the pin
        clock["edge_clocks"] = [{"port": "fclk_in_" + bus,
                                 "tap_um": [round(pin[0] - 2.144, 3), round(pin[1] + 0.432, 3)],
                                 "period_mult": 1}]
    t = {"outline_um": list(outline), "hard_cores": [],
         "buses": [{"name": bus, "dir": "in", "kind": "data", "width": 671, "face": face,
                    "window_um": list(window)}] + [dict(p) for p in ports],
         "clock": clock}
    return {"die": {"name": "qwen_kvsys", "period_ps": 833}, "partition_types": {"kv3_pv_v3": t}}


def _rows(raw, **kw):
    return B.band_rows(raw, C, **kw)


def _row(raw, **kw):
    return _rows(raw, **kw)[0]


# ---------------------------------------------------------------- audit


def test_sound_band_agrees_whatever_its_geometry():
    """the gate reads no reach and no area: a band whose pin matches its window passes even when it is over reach"""
    r = _row(_plan())
    assert r["verdict"] == "AGREE" and r["pin_delta_um"] == 0.0
    assert json.loads(r["window_pin"]) == [2043.884, 0]     # _bus_xy's own value, written back verbatim
    over = _row(_plan(rects=[[0.0, 1000.0, 50.0, 1100.0]], hop=1.0))
    assert over["verdict"] == "AGREE" and over["hop_from_window"] > REACH


def test_stale_pin_measured_against_the_window_centre():
    r = _row(_plan(pin=[2144.7134, 0.0], rects=[[1762.56, 17.28, 2123.28, 20.52],
                                                [2114.64, 185.76, 2141.64, 211.68],
                                                [1973.16, 221.4, 2141.64, 231.12],
                                                [1981.8, 231.12, 2027.16, 280.8],
                                                [2073.6, 302.4, 2114.64, 331.56]]))
    assert r["verdict"] == "STALE-PIN" and r["pin_delta_um"] == pytest.approx(100.8294)
    assert r["rects"] == 5
    assert r["hop_from_window"] == pytest.approx(402.316) and r["hop_from_window"] <= REACH
    assert r["hop_from_recorded"] == pytest.approx(443.713) and r["hop_from_recorded"] > REACH
    assert r["flips_over_reach"] == "yes" and r["masks_over_reach"] == "no"


def test_masked_over_reach_is_reported_and_is_not_a_flip():
    """the C5 form of the same band: the recorded number comes from the stale pin and hides a 26.5 um over-reach"""
    r = _row(_plan(pin=[2144.7134, 0.0], hop=402.673,
                   rects=[[2114.64, 185.76, 2141.64, 211.68], [1973.16, 221.4, 2141.64, 231.12],
                          [1762.56, 17.28, 2123.28, 20.52], [2073.6, 302.4, 2141.64, 331.56]]))
    assert r["hop_from_window"] == pytest.approx(429.316) and r["hop_from_recorded"] == pytest.approx(402.673)
    assert r["masks_over_reach"] == "yes" and r["flips_over_reach"] == "no"


def test_tolerance_sits_in_the_measured_gap():
    assert B.TOL_UM == 0.01
    assert _row(_plan(pin=[2043.8845, 0.0]))["verdict"] == "AGREE"        # 5e-4: writer rounding
    assert _row(_plan(pin=[2043.984, 0.0]))["verdict"] == "STALE-PIN"     # 0.1: the next populated decade


def test_no_window_and_no_pin_record_are_named_not_skipped():
    raw = _plan()
    raw["partition_types"]["kv3_pv_v3"]["buses"] = []
    r = _row(raw)
    assert r["verdict"] == "NO-WINDOW" and "landing bus geometry missing" in r["why"]
    raw2 = _plan()
    B._lc(raw2["partition_types"]["kv3_pv_v3"])["collector_local_sources"] = []
    assert _row(raw2)["verdict"] == "NO-PIN-RECORD"
    raw3 = _plan()
    B._source(raw3["partition_types"]["kv3_pv_v3"], "i_vport_W_N_vo_d2")["pin_xy_um"] = "nope"
    assert _row(raw3)["verdict"] == "BAD-PIN"


# ---------------------------------------------------------------- apply


def test_apply_moves_the_whole_point_group_by_one_vector():
    raw = _plan(pin=[2144.7134, 0.0])
    t = raw["partition_types"]["kv3_pv_v3"]
    tap_before = list(t["clock"]["edge_clocks"][0]["tap_um"])
    changed, refused = B.apply(raw, C, [("kv3_pv_v3", "i_vport_W_N_vo_d2")])
    assert not refused and len(changed) == 1
    s = B._source(t, "i_vport_W_N_vo_d2")
    assert s["pin_xy_um"] == [2043.884, 0.0] and s["xy_um"] == [2043.884, 0.0]
    tap = t["clock"]["edge_clocks"][0]["tap_um"]
    assert tap == [round(tap_before[0] - 100.8294, 6), tap_before[1]]
    assert {f["field"] for f in changed[0]["fields"]} == {
        "collector_local_sources.pin_xy_um", "collector_local_sources.xy_um", "clock.edge_clocks.tap_um"}
    assert changed[0]["shift_um"] == [-100.8294, 0.0] and changed[0]["delta_um"] == pytest.approx(100.8294)
    assert _row(raw)["verdict"] == "AGREE"


def test_partial_repair_hazard_is_avoided_landing_place_match_survives():
    """landing_place resolves a stale status site by matching xy_um == pin_xy_um; the repair keeps them equal"""
    raw = _plan(pin=[2144.7134, 0.0])
    B.apply(raw, C, [("kv3_pv_v3", "i_vport_W_N_vo_d2")])
    s = B._source(raw["partition_types"]["kv3_pv_v3"], "i_vport_W_N_vo_d2")
    assert s["xy_um"] == s["pin_xy_um"]


def test_status_forced_to_the_band_centre_is_left_where_it_is():
    rect = [2073.6, 302.4, 2114.64, 331.56]
    centre = [round((rect[0] + rect[2]) / 2, 3), round((rect[1] + rect[3]) / 2, 3)]
    raw = _plan(pin=[2144.7134, 0.0], xy=centre, rects=[rect])
    changed, refused = B.apply(raw, C, [("kv3_pv_v3", "i_vport_W_N_vo_d2")])
    assert not refused and len(changed) == 1
    s = B._source(raw["partition_types"]["kv3_pv_v3"], "i_vport_W_N_vo_d2")
    assert s["pin_xy_um"] == [2043.884, 0.0] and s["xy_um"] == centre
    assert "collector_local_sources.xy_um" not in {f["field"] for f in changed[0]["fields"]}


@pytest.mark.parametrize("mutate,expect", [
    (lambda raw, t: B._source(t, "i_vport_W_N_vo_d2").update(xy_um=[11.0, 22.0]), "XY-UNEXPLAINED"),
    (lambda raw, t: t["clock"]["edge_clocks"][0].update(tap_um=[500.0, 500.0]), "TAP-UNEXPLAINED"),
    (lambda raw, t: t["clock"]["edge_clocks"][0].update(tap_um="nope"), "TAP-UNEXPLAINED"),
    (lambda raw, t: t["buses"].append({"name": "fclk_in_i_vport_W_N_vo_d2", "dir": "in", "width": 1,
                                       "face": "S", "window_um": [2144.5, 2144.9]}), "PORT-PRESENT"),
    (lambda raw, t: t["buses"].append({"name": "cland_fstart_in_i_vport_W_N_vo_d2", "dir": "in", "width": 1,
                                       "face": "S", "window_um": [2144.5, 2144.9]}), "PORT-PRESENT"),
])
def test_an_unexplained_group_member_is_a_refusal_and_nothing_is_written(mutate, expect):
    raw = _plan(pin=[2144.7134, 0.0])
    mutate(raw, raw["partition_types"]["kv3_pv_v3"])
    before = json.dumps(raw, sort_keys=True)
    changed, refused = B.apply(raw, C, [("kv3_pv_v3", "i_vport_W_N_vo_d2")])
    assert not changed and len(refused) == 1 and expect in refused[0]["why"]
    assert json.dumps(raw, sort_keys=True) == before


def test_apply_refuses_a_band_that_already_agrees_and_an_absent_one():
    raw = _plan()
    before = json.dumps(raw, sort_keys=True)
    changed, refused = B.apply(raw, C, [("kv3_pv_v3", "i_vport_W_N_vo_d2"), ("nope", "x"),
                                        ("kv3_pv_v3", "nope")])
    assert not changed and json.dumps(raw, sort_keys=True) == before
    assert [r["why"].split(":")[0] for r in refused] == ["ALREADY-AGREES", "TYPE-ABSENT", "BAND-ABSENT"]


def test_hop_is_untouched_by_default_and_rewritten_on_both_copies_on_request():
    raw = _plan(pin=[2144.7134, 0.0], hop=402.673,
                rects=[[2114.64, 185.76, 2141.64, 211.68], [2073.6, 302.4, 2141.64, 331.56]])
    B.apply(raw, C, [("kv3_pv_v3", "i_vport_W_N_vo_d2")])
    t = raw["partition_types"]["kv3_pv_v3"]
    assert B._lc(t)["bands"]["i_vport_W_N_vo_d2"]["max_pin_to_band_hop_um"] == 402.673

    raw = _plan(pin=[2144.7134, 0.0], hop=402.673,
                rects=[[2114.64, 185.76, 2141.64, 211.68], [2073.6, 302.4, 2141.64, 331.56]])
    changed, _ = B.apply(raw, C, [("kv3_pv_v3", "i_vport_W_N_vo_d2")], rewrite_hop=True)
    t = raw["partition_types"]["kv3_pv_v3"]
    assert B._lc(t)["bands"]["i_vport_W_N_vo_d2"]["max_pin_to_band_hop_um"] == pytest.approx(429.316)
    assert [h["copy"] for h in changed[0]["hop_rewritten"]] == ["clock.landing_contract.bands",
                                                               "collector_local_sources.band"]
    assert changed[0]["hop_rewritten"][0]["over_reach"] == "yes"


# ---------------------------------------------------------------- gate


def test_gate_never_fails_a_pre_existing_disagreement_the_event_did_not_touch():
    base = _plan(pin=[2144.7134, 0.0])
    out = copy.deepcopy(base)
    find, pre, ok = B.gate(base, out, C, C)
    assert find == [] and len(pre) == 1 and ok == 0


def test_gate_fails_a_band_the_event_changed_and_left_stale():
    base = _plan(pin=[2144.7134, 0.0])
    out = copy.deepcopy(base)
    bd = B._lc(out["partition_types"]["kv3_pv_v3"])["bands"]["i_vport_W_N_vo_d2"]
    bd["rects_um"] = [list(bd["rect_um"]), [1981.8, 231.12, 2027.16, 280.8]]
    find, pre, _ok = B.gate(base, out, C, C)
    assert len(find) == 1 and "this event changed the band" in find[0] and pre == []


def test_gate_fails_a_disagreement_that_grew():
    base = _plan(pin=[2100.0, 0.0])
    out = copy.deepcopy(base)
    B._source(out["partition_types"]["kv3_pv_v3"], "i_vport_W_N_vo_d2")["pin_xy_um"] = [2144.7134, 0.0]
    find, _pre, _ok = B.gate(base, out, C, C)
    assert len(find) == 1 and "worse than the" in find[0]


def test_gate_passes_after_the_repair():
    base = _plan(pin=[2144.7134, 0.0])
    out = copy.deepcopy(base)
    B.apply(out, C, [("kv3_pv_v3", "i_vport_W_N_vo_d2")])
    find, pre, ok = B.gate(base, out, C, C)
    assert find == [] and pre == [] and ok == 1


def test_gate_does_not_read_reach_so_a_sound_over_reach_band_passes():
    """the reach-keyed gate two lanes measured fails sound bands; this one cannot, because it never reads reach"""
    base = _plan(rects=[[0.0, 1000.0, 50.0, 1100.0]], hop=1.0)
    out = copy.deepcopy(base)
    B._lc(out["partition_types"]["kv3_pv_v3"])["bands"]["i_vport_W_N_vo_d2"]["rect_um"] = [0.0, 1100.0, 50.0,
                                                                                           1200.0]
    assert _row(out)["hop_from_window"] > REACH
    assert B.gate(base, out, C, C)[0] == []


# ---------------------------------------------------------------- CLI and inputs


def _write(p, obj, compact=True):
    p.write_bytes(B.dump_plan(obj, compact))
    return str(p)


def test_each_input_fails_on_its_own_name(tmp_path, capsys):
    good = _write(tmp_path / "p.json", _plan())
    tree = tmp_path / "t"
    (tree / "physical").mkdir(parents=True)

    assert B.main(["audit", str(tmp_path / "nope.json"), "--tree", str(tree)]) == 2
    assert "plan: MISSING" in capsys.readouterr().err

    (tmp_path / "empty.json").write_bytes(b"")
    assert B.main(["audit", str(tmp_path / "empty.json"), "--tree", str(tree)]) == 2
    assert "plan: EMPTY (0 bytes)" in capsys.readouterr().err

    (tmp_path / "bad.json").write_text("{nope")
    assert B.main(["audit", str(tmp_path / "bad.json"), "--tree", str(tree)]) == 2
    assert "plan: UNREADABLE" in capsys.readouterr().err

    (tmp_path / "noty.json").write_text('{"partition_types": {}}')
    assert B.main(["audit", str(tmp_path / "noty.json"), "--tree", str(tree)]) == 2
    assert "plan: SCHEMA" in capsys.readouterr().err

    assert B.main(["audit", good]) == 2
    assert "tree: no --tree given" in capsys.readouterr().err

    assert B.main(["audit", good, "--tree", str(tmp_path / "notree")]) == 2
    assert "tree: MISSING or not a directory" in capsys.readouterr().err

    (tmp_path / "bare").mkdir()
    assert B.main(["audit", good, "--tree", str(tmp_path / "bare")]) == 2
    assert "has no 'physical' subtree" in capsys.readouterr().err

    assert B.main(["gate", good, "--no-tree", "--base", str(tmp_path / "nope.json")]) == 2
    assert "base plan: MISSING" in capsys.readouterr().err

    assert B.main(["apply", good, "--no-tree"]) == 2
    assert "out: apply mode needs --out" in capsys.readouterr().err


def test_audit_of_nothing_fails_rather_than_reporting_clean(tmp_path, capsys):
    good = _write(tmp_path / "p.json", _plan())
    assert B.main(["audit", good, "--no-tree", "--types", "zzz"]) == 2
    assert "name no partition type" in capsys.readouterr().err
    assert B.main(["audit", good, "--no-tree", "--types-regex", "zzz"]) == 2
    assert "fullmatches no partition type" in capsys.readouterr().err
    # a type that exists but carries no landing band
    raw = _plan()
    raw["partition_types"]["bare"] = {"outline_um": [10.0, 10.0], "buses": [], "clock": {}}
    assert B.main(["audit", _write(tmp_path / "q.json", raw), "--no-tree", "--types", "bare"]) == 2
    assert "refusing to report a clean audit of nothing" in capsys.readouterr().err


def test_apply_with_nothing_stale_fails_rather_than_writing_a_no_op(tmp_path, capsys):
    good = _write(tmp_path / "p.json", _plan())
    assert B.main(["apply", good, "--no-tree", "--out", str(tmp_path / "o.json")]) == 2
    assert "no STALE-PIN band selected" in capsys.readouterr().err
    assert not (tmp_path / "o.json").exists()


def test_apply_writes_the_plan_and_a_receipt_bound_to_the_final_bytes(tmp_path, capsys):
    import hashlib
    src = _write(tmp_path / "p.json", _plan(pin=[2144.7134, 0.0]))
    out = str(tmp_path / "o.json")
    assert B.main(["apply", src, "--no-tree", "--out", out, "--why", "KV-STALEPIN test"]) == 0
    capsys.readouterr()
    rec = json.loads(open(out + ".receipt.json").read())
    assert rec["schema"] == B.SCHEMA and rec["applied"] == 1 and rec["refused"] == []
    assert rec["plan_in_sha256"] == hashlib.sha256(open(src, "rb").read()).hexdigest()
    assert rec["out_sha256"] == hashlib.sha256(open(out, "rb").read()).hexdigest()
    assert rec["why"] == "KV-STALEPIN test" and rec["rewrite_hop"] is False
    assert rec["bands"][0]["pin_before"] == [2144.7134, 0.0] and rec["bands"][0]["pin_after"] == [2043.884, 0.0]
    assert json.loads(open(out).read())["partition_types"]["kv3_pv_v3"]["clock"]["landing_contract"][
        "collector_local_sources"][0]["pin_xy_um"] == [2043.884, 0.0]
    assert B.main(["gate", out, "--no-tree", "--base", src]) == 0


def test_window_is_read_from_the_filled_copy_and_never_written_into_the_plan():
    """_fill_port_windows injects _cland_geom into every type; the plan that gets written must not carry it"""
    pristine = _plan(pin=[1391.04, 30.4633], window=(100.0, 200.0), face="S")
    work = copy.deepcopy(pristine)
    wt = work["partition_types"]["kv3_pv_v3"]
    wt["buses"] = []                                   # only the injected geometry resolves, as on a real plan
    wt["_cland_geom"] = {"i_vport_W_N_vo_d2": {"name": "i_vport_W_N_vo_d2", "face": "E",
                                               "window_um": [836.8713, 837.8793], "width": 5}}
    changed, refused = B.apply(pristine, C, [("kv3_pv_v3", "i_vport_W_N_vo_d2")], derive=work)
    assert not refused and len(changed) == 1
    assert changed[0]["pin_after"] == [2160.0, 837.3753]            # E face of the outline, window centre
    assert "_cland_geom" not in pristine["partition_types"]["kv3_pv_v3"]
    assert B.apply(pristine, C, [("kv3_pv_v3", "x")], derive={"partition_types": {}})[1][0]["why"] \
        == "BAND-ABSENT"


def test_written_plan_is_the_input_plus_the_correction_and_nothing_else(tmp_path, capsys):
    src = _write(tmp_path / "p.json", _plan(pin=[2144.7134, 0.0]))
    out = str(tmp_path / "o.json")
    assert B.main(["apply", src, "--no-tree", "--out", out]) == 0
    capsys.readouterr()
    a, b = json.loads(open(src).read()), json.loads(open(out).read())
    assert set(a) == set(b)
    for tn in a["partition_types"]:
        assert set(a["partition_types"][tn]) == set(b["partition_types"][tn])
        assert not [k for k in b["partition_types"][tn] if k.startswith("_")]


def test_apply_keeps_the_input_json_style(tmp_path, capsys):
    for compact in (True, False):
        src = _write(tmp_path / f"p{int(compact)}.json", _plan(pin=[2144.7134, 0.0]), compact)
        out = str(tmp_path / f"o{int(compact)}.json")
        assert B.main(["apply", src, "--no-tree", "--out", out]) == 0
        capsys.readouterr()
        assert (open(out, "rb").read()[:2] == b'{"') is compact


def test_apply_refuses_every_band_and_writes_nothing(tmp_path, capsys):
    raw = _plan(pin=[2144.7134, 0.0])
    raw["partition_types"]["kv3_pv_v3"]["buses"].append(
        {"name": "fclk_in_i_vport_W_N_vo_d2", "dir": "in", "width": 1, "face": "S", "window_um": [2144.5, 2144.9]})
    src = _write(tmp_path / "p.json", raw)
    out = str(tmp_path / "o.json")
    assert B.main(["apply", src, "--no-tree", "--out", out]) == 1
    assert "all 1 selected band(s) refused" in capsys.readouterr().err
    assert not os.path.exists(out)


def _sha(p):
    import hashlib
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def test_apply_refuses_an_out_that_is_the_input_and_leaves_the_plan_untouched(tmp_path, capsys):
    """review of #109: `apply P --out P` rewrote the plan of record in place (rc 0, sha changed)"""
    src = _write(tmp_path / "p.json", _plan(pin=[2144.7134, 0.0]))
    before = _sha(src)
    assert B.main(["apply", src, "--no-tree", "--out", src]) == 2
    assert "is the input plan" in capsys.readouterr().err
    assert _sha(src) == before and not os.path.exists(src + ".receipt.json")


def test_apply_refuses_an_out_that_reaches_the_input_by_another_path(tmp_path, capsys):
    src = _write(tmp_path / "p.json", _plan(pin=[2144.7134, 0.0]))
    before = _sha(src)
    link, hard, rel = tmp_path / "l.json", tmp_path / "h.json", str(tmp_path / "sub" / ".." / "p.json")
    (tmp_path / "sub").mkdir()
    os.symlink(src, link)
    os.link(src, hard)
    for out in (str(link), str(hard), rel):
        assert B.main(["apply", src, "--no-tree", "--out", out]) == 2, out
        assert "is the input plan" in capsys.readouterr().err
        assert _sha(src) == before


def test_apply_to_a_different_path_still_works_and_leaves_the_input_alone(tmp_path, capsys):
    src = _write(tmp_path / "p.json", _plan(pin=[2144.7134, 0.0]))
    before = _sha(src)
    assert B.main(["apply", src, "--no-tree", "--out", str(tmp_path / "o.json")]) == 0
    assert _sha(src) == before and _sha(tmp_path / "o.json") != before


def test_a_derivation_artifact_in_the_plan_to_be_written_is_refused_and_nothing_is_written(tmp_path, capsys, monkeypatch):
    """the backstop behind the pristine re-parse: if a `_`-keyed derivation artifact ever reaches the plan about to be written
    (here injected by a stand-in apply), the write is refused.  Removing the `if stray:` guard went unnoticed (37 passed)."""
    src = _write(tmp_path / "p.json", _plan(pin=[2144.7134, 0.0]))
    real = B.apply

    def leaky(pristine, C_, sel, *a, **k):
        changed, refused = real(pristine, C_, sel, *a, **k)
        pristine["partition_types"]["kv3_pv_v3"]["_cland_geom"] = {"leak": True}
        return changed, refused
    monkeypatch.setattr(B, "apply", leaky)
    out = str(tmp_path / "o.json")
    assert B.main(["apply", src, "--no-tree", "--out", out]) == 1
    err = capsys.readouterr().err
    assert "derivation artifacts" in err and "_cland_geom" in err
    assert not os.path.exists(out) and not os.path.exists(out + ".receipt.json")


def test_gate_cli_reports_pre_existing_and_fails_only_on_a_finding(tmp_path, capsys):
    base = _write(tmp_path / "b.json", _plan(pin=[2144.7134, 0.0]))
    same = _write(tmp_path / "s.json", _plan(pin=[2144.7134, 0.0]))
    assert B.main(["gate", same, "--no-tree", "--base", base]) == 0
    o = capsys.readouterr().out
    assert "PINWINDOW-GATE PASS" in o and "PRE-EXISTING (reported, never failed): 1" in o

    worse = _plan(pin=[2144.7134, 0.0])
    bd = B._lc(worse["partition_types"]["kv3_pv_v3"])["bands"]["i_vport_W_N_vo_d2"]
    bd["rects_um"] = [list(bd["rect_um"]), [1981.8, 231.12, 2027.16, 280.8]]
    assert B.main(["gate", _write(tmp_path / "w.json", worse), "--no-tree", "--base", base]) == 1
    assert "PINWINDOW-GATE FAIL" in capsys.readouterr().out


def test_bands_selector_rejects_a_malformed_name(tmp_path, capsys):
    src = _write(tmp_path / "p.json", _plan(pin=[2144.7134, 0.0]))
    assert B.main(["apply", src, "--no-tree", "--out", str(tmp_path / "o.json"), "--bands", "nope"]) == 2
    assert "is not type/band" in capsys.readouterr().err


# ------------------------------------------------- the prefix-collision namespace
#
# kv3_pv_v2, kv3_pv_v2e, kv3_pv_v2n and kv3_pv_v2ne are four real types of the KV plan owned by two different
# lanes, and kv3_io_cor is a prefix of kv3_io_cor_v1.  A selection that matches by prefix, substring or
# unanchored regex on "kv3_pv_v2" silently takes all four.

COLLIDE = ["kv3_io_cor", "kv3_io_cor_v1", "kv3_pv_v2", "kv3_pv_v2e", "kv3_pv_v2n", "kv3_pv_v2ne"]


def _collide_plan():
    """every colliding name, each with the same stale pin, so a wrong match shows up as a changed type"""
    raw = _plan(pin=[2144.7134, 0.0])
    one = raw["partition_types"].pop("kv3_pv_v3")
    for n in COLLIDE:
        raw["partition_types"][n] = copy.deepcopy(one)
    return raw


def test_exact_names_take_only_themselves():
    raw = _collide_plan()
    assert B.select_types(raw, ["kv3_pv_v2"]) == ["kv3_pv_v2"]
    assert B.select_types(raw, ["kv3_io_cor"]) == ["kv3_io_cor"]
    assert B.select_types(raw, ["kv3_pv_v2", "kv3_pv_v2ne"]) == ["kv3_pv_v2", "kv3_pv_v2ne"]
    assert B.select_types(raw, None) == sorted(COLLIDE)
    rows = _rows(raw, types=["kv3_pv_v2"])
    assert {r["type"] for r in rows} == {"kv3_pv_v2"}


def test_a_regex_is_fullmatched_not_searched():
    raw = _collide_plan()
    assert B.select_types(raw, None, "kv3_pv_v2") == ["kv3_pv_v2"]          # re.search would give all four
    assert B.select_types(raw, None, "kv3_pv_v2.*") == ["kv3_pv_v2", "kv3_pv_v2e", "kv3_pv_v2n", "kv3_pv_v2ne"]
    assert B.select_types(raw, None, "kv3_io_cor") == ["kv3_io_cor"]
    with pytest.raises(B.InputError, match="fullmatches no partition type"):
        B.select_types(raw, None, "kv3_pv_v9")


def test_an_unknown_exact_name_is_an_error_not_an_empty_selection():
    raw = _collide_plan()
    with pytest.raises(B.InputError, match="name no partition type"):
        B.select_types(raw, ["kv3_pv_v2x"])
    with pytest.raises(B.InputError, match="name no partition type"):
        B.select_types(raw, ["kv3_pv_v2", "kv3_pv_v2x"])


def test_apply_writes_only_the_named_type_of_a_colliding_family(tmp_path, capsys):
    """the placement proof, in miniature: name kv3_pv_v2 and the other five types stay byte-identical"""
    src = _write(tmp_path / "p.json", _collide_plan())
    out = str(tmp_path / "o.json")
    assert B.main(["apply", src, "--no-tree", "--out", out,
                   "--bands", "kv3_pv_v2/i_vport_W_N_vo_d2"]) == 0
    capsys.readouterr()
    a, b = json.loads(open(src).read()), json.loads(open(out).read())
    changed = [t for t in sorted(a["partition_types"])
               if json.dumps(a["partition_types"][t], sort_keys=True)
               != json.dumps(b["partition_types"][t], sort_keys=True)]
    assert changed == ["kv3_pv_v2"]
    rec = json.loads(open(out + ".receipt.json").read())
    assert rec["selection"]["bands"] == "kv3_pv_v2/i_vport_W_N_vo_d2"
    assert "re.fullmatch, never re.search" in rec["selection"]["matching"]


def test_a_pattern_may_not_decide_a_write_unless_the_list_is_accepted(tmp_path, capsys):
    src = _write(tmp_path / "p.json", _collide_plan())
    out = str(tmp_path / "o.json")
    assert B.main(["apply", src, "--no-tree", "--out", out, "--types-regex", "kv3_pv_v2.*"]) == 2
    err = capsys.readouterr().err
    assert "a pattern must not decide what gets written" in err and "kv3_pv_v2ne" in err
    assert not os.path.exists(out)

    assert B.main(["apply", src, "--no-tree", "--out", out, "--types-regex", "kv3_pv_v2.*",
                   "--allow-regex-select"]) == 0
    capsys.readouterr()
    a, b = json.loads(open(src).read()), json.loads(open(out).read())
    changed = [t for t in sorted(a["partition_types"])
               if json.dumps(a["partition_types"][t], sort_keys=True)
               != json.dumps(b["partition_types"][t], sort_keys=True)]
    assert changed == ["kv3_pv_v2", "kv3_pv_v2e", "kv3_pv_v2n", "kv3_pv_v2ne"]
    assert json.loads(open(out + ".receipt.json").read())["selection"]["resolved_types"] == changed


def test_types_and_types_regex_together_is_an_error(tmp_path, capsys):
    src = _write(tmp_path / "p.json", _collide_plan())
    assert B.main(["audit", src, "--no-tree", "--types", "kv3_pv_v2", "--types-regex", "kv3_pv_v2"]) == 2
    assert "not both" in capsys.readouterr().err


def test_bands_with_an_unknown_type_fails_before_anything_is_written(tmp_path, capsys):
    src = _write(tmp_path / "p.json", _collide_plan())
    out = str(tmp_path / "o.json")
    assert B.main(["apply", src, "--no-tree", "--out", out, "--bands", "kv3_pv_v2x/i_vport_W_N_vo_d2"]) == 2
    assert "name no partition type" in capsys.readouterr().err
    assert not os.path.exists(out)
