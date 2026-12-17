"""ADV-STN-SRC-HOP: first-station hop measured from the SEATED source register, per source; zero / missing station legs (KV-PV-REBUILD, COORD 12-17).

Fixtures (fixtures/stn_src_hop/) are cut from the real KV inputs, keys and values unchanged:
  v6e_plan.json / kv3_pv_v6e_part.sv  kv3_pv_v6e (TT -962 ps) from plan_P11_c5_v6 + its bound RTL: the IST row of bus o_astk_E..._p_2
      (from_um (1687.5, 0), stations (1501.2,170.6) (1125.9,189.0) (750.6,170.6) (375.3,170.6)), the 257 relay_sites seats of the source register
      u_bin_i_astk_E... (mean (485,1451)) and the three real source registers + the shared u_ist_..._p_2_0 concat.  The plan has NO relay_sites seat
      for u_bin_i_vport_E/W_N_vo_d2: their MEASURED routed-db means ((702,116) and (1492,78), COORD brief) enter as seats=, as the kit side does.
  v5n_plan.json  kv3_pv_v5n (TT -1,582 ps): the IST row of the 12-bit receiver leg i_vport_E_N_vo_d3_p (note 'routed 1149 um ... 0 register stage(s)
      credited', widened to 1151.111 um with 3 regs) and the 652-bit bus o_vport_E_N_vo_d3 it feeds, lane L2776.
"""
import copy
import json
import os
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_stn_src_hop as S  # noqa: E402
import plan_advisory as PA  # noqa: E402

FX = Path(__file__).resolve().parent / "fixtures" / "stn_src_hop"
AST = "i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data"
CONN = "bus:o_" + AST[2:] + "_p_2"
TYPE = "kv3_pv_v6e"
MEASURED = {TYPE: {"u_bin_i_vport_E_N_vo_d2": [702.0, 116.0], "u_bin_i_vport_W_N_vo_d2": [1492.0, 78.0]}}   # routed-db means, COORD brief


def _plan(**over):
    fx = json.loads((FX / "v6e_plan.json").read_text())
    t = {"outline_um": fx["outline_um"], "hard": False, "module": "kv3_pv_v6e_part", "internal_stations": fx["internal_stations"],
         "relay_sites": fx["relay_sites"], "buses": fx["buses"]}
    t.update(over)
    return {"die": {"name": "kv"}, "partitions": [{"type": TYPE}], "partition_types": {TYPE: t}}


def _bind_out(tmp, under_tree=False):
    out = (tmp / "physical" / "die_plan" / "kv" / "plan_of_record" / "native_bind" / "out") if under_tree else (tmp / "bind_out")
    (out / "rtl").mkdir(parents=True)
    (out / "bind_report.json").write_text(json.dumps({"die": "kv", "types": {TYPE: {"module": "kv3_pv_v6e_part"}}}))
    (out / "rtl" / "kv3_pv_v6e_part.sv").write_text((FX / "kv3_pv_v6e_part.sv").read_text())
    return str(out)


def _by_src(rows):
    return {r["src"]: r for r in rows if r["kind"] == "SRC-HOP"}


def _near(v, want, tol=0.05):
    return v is not None and abs(v - want) <= tol * want


# ----------------------------------------------------------------------------------------------- case 1
def test_case1_per_source_hops_from_the_seat(tmp_path):
    raw = _plan()
    rr, st = S.rows(raw, "plan.json", None, _bind_out(tmp_path), seats=MEASURED)
    by = _by_src(rr)
    assert set(by) == {AST, "i_vport_E_N_vo_d2", "i_vport_W_N_vo_d2"}                      # the shared station is split per source
    a, e, w = by[AST], by["i_vport_E_N_vo_d2"], by["i_vport_W_N_vo_d2"]
    assert a["status"] == "FLAG" and _near(a["hop_um"], 2297)
    assert e["status"] == "FLAG" and _near(e["hop_um"], 850)
    assert w["status"] == "OK" and _near(w["hop_um"], 100)
    assert a["bits"] == e["bits"] == w["bits"] == 256
    assert a["seat_how"] == "relay_sites" and e["seat_how"] == "measured"
    assert _near(a["hop_um"] / st["reach"], 5.7)                                           # 5.7x the reach


def test_case1_plan_from_um_hides_it(tmp_path):
    """every plan hop from from_um is <= 405 um (the old checks' view), yet the seated source is 2,297 um away"""
    rr, _ = S.rows(_plan(), "plan.json", None, _bind_out(tmp_path), seats=MEASURED)
    a = _by_src(rr)[AST]
    assert a["plan_hop_um"] <= S.REACH_UM < a["hop_um"]
    row = _plan()["partition_types"][TYPE]["internal_stations"][0]
    pts = [row["from_um"]] + row["regs_um"] + [row["to_um"]]
    assert max(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(pts, pts[1:])) <= S.REACH_UM


def test_case1_finding_lines(tmp_path):
    lines = S.findings(_plan(), "plan.json", None, _bind_out(tmp_path), seats=MEASURED)
    row = [x for x in lines if CONN in x]
    assert len(row) == 1 and row[0].startswith("WARN ADV-STN-SRC-HOP kv3_pv_v6e:")
    assert "FLAG" in row[0] and "OK" in row[0] and "i_vport_W_N_vo_d2" in row[0] and "hides it" in row[0]
    assert lines[-1].startswith("WARN ADV-STN-SRC-HOP summary:") and "advisory" in lines[-1]


def test_unseated_source_is_unknown_never_clean(tmp_path):
    rr, _ = S.rows(_plan(), "plan.json", None, _bind_out(tmp_path))                         # no measured seats: the vports have no relay_sites seat
    by = _by_src(rr)
    for k in ("i_vport_E_N_vo_d2", "i_vport_W_N_vo_d2"):
        assert by[k]["status"] == "UNSEATED" and by[k]["hop_um"] is None
    assert by[AST]["status"] == "FLAG"
    txt = "\n".join(S.findings(_plan(), "plan.json", None, _bind_out(tmp_path / "y")))
    assert "UNSEATED" in txt and "UNKNOWN, not clean" in txt


def test_every_source_unseated_row_is_reported_not_silent(tmp_path):
    raw = _plan(relay_sites={})                                                             # nothing seated at all
    lines = S.findings(raw, "plan.json", None, _bind_out(tmp_path))
    assert any("UNSEATED 1 first station(s)" in x and CONN[4:] in x for x in lines)
    assert "0 OK" in lines[-1] and "3 UNSEATED" in lines[-1]


def test_chain_all_hops_within_reach_is_clean(tmp_path):
    seats = {TYPE: {"u_bin_" + AST: [1500.0, 300.0], "u_bin_i_vport_E_N_vo_d2": [1400.0, 100.0], "u_bin_i_vport_W_N_vo_d2": [1492.0, 78.0]}}
    raw = _plan(relay_sites={})
    rr, _ = S.rows(raw, "plan.json", None, _bind_out(tmp_path), seats=seats)
    assert rr and all(r["status"] == "OK" and r["hop_um"] <= S.REACH_UM for r in rr)
    lines = S.findings(raw, "plan.json", None, _bind_out(tmp_path / "z"), seats=seats)
    assert len(lines) == 1 and lines[0].startswith("WARN ADV-STN-SRC-HOP summary: 0 FLAG, 0 UNSEATED, 3 OK")


def test_measured_seat_overrides_relay_sites(tmp_path):
    seats = {TYPE: {"u_bin_" + AST: [1500.0, 300.0]}}
    rr, _ = S.rows(_plan(), "plan.json", None, _bind_out(tmp_path), seats=seats)
    a = _by_src(rr)[AST]
    assert a["status"] == "OK" and a["seat_how"] == "measured"


def test_no_bind_out_names_the_gap(tmp_path):
    lines = S.findings(_plan(), "plan.json", None, None)
    assert "not checked: no strict bind out" in lines[0]


def test_never_raises():
    assert S.findings({}, "x")[0].startswith("WARN ADV-STN-SRC-HOP not checked")
    assert S.findings({"partition_types": {"t": {"internal_stations": [None, {"conn": "bus:x", "note": 5}]}}}, "x")[-1].startswith("WARN ADV-STN-SRC-HOP")


# ----------------------------------------------------------------------------------------------- case 2
def _v5n(**row_over):
    fx = json.loads((FX / "v5n_plan.json").read_text())
    row = fx["internal_stations"][0]
    row.update(row_over)
    t = {"outline_um": fx["outline_um"], "hard": False, "internal_stations": [row], "buses": fx["buses"]}
    return {"die": {"name": "kv"}, "partition_types": {"kv3_pv_v5n": t}}, fx


def test_case2_zero_station_1149_leg_flagged():
    """the leg before the station insert: the cutroute_stage note says 'routed 1149 um ... 0 register stage(s)'; no stations = FLAG ZERO-STATION"""
    raw, _ = _v5n(regs_um=[], note=_v5n()[1]["internal_stations"][0]["note"].split(" | ")[0])
    rr, _ = S.rows(raw, "p.json")
    z = [r for r in rr if r["kind"] == "LEG"]
    assert len(z) == 1 and z[0]["src"] == "ZERO-STATION" and z[0]["status"] == "FLAG" and _near(z[0]["routed_um"], 1149, 0.01)
    assert z[0]["stations_have"] == 0 and z[0]["stations"] == 2
    assert any("ZERO-STATION" in x and "1,149 um" in x for x in S.findings(raw, "p.json"))


def test_case2_staged_leg_ok_but_the_other_640_bits_have_no_station_row():
    raw, fx = _v5n()
    assert fx["lanes"][0]["id"] == "L2776"
    rr, _ = S.rows(raw, "p.json")
    assert not [r for r in rr if r["kind"] == "LEG"]                                        # 3 stations on 1151 um = 288 um/hop: fine
    u = [r for r in rr if r["kind"] == "UNSTAGED-BITS"]
    assert len(u) == 1 and u[0]["src"] == "o_vport_E_N_vo_d3" and u[0]["bits"] == 640 and u[0]["width"] == 652 and u[0]["covered"] == 12
    assert _near(u[0]["routed_um"], 1149, 0.01) and u[0]["status"] == "FLAG"
    assert any("UNSTAGED-BITS" in x and "640 of 652" in x and "zero stations" in x for x in S.findings(raw, "p.json"))


def test_case2_under_staged_leg_flagged():
    raw, _ = _v5n(regs_um=[[2090.88, 790.56]])                                               # 1 station on 1151 um: 576 um/hop
    rr, _ = S.rows(raw, "p.json")
    leg = [r for r in rr if r["kind"] == "LEG"]
    assert len(leg) == 1 and leg[0]["src"] == "UNDER-STAGED" and leg[0]["stations_have"] == 1 and _near(leg[0]["hop_um"], 576, 0.01)


def test_case2_fully_covered_bus_and_short_leg_are_clean():
    raw, _ = _v5n()
    raw["partition_types"]["kv3_pv_v5n"]["buses"][0]["width"] = 12                           # the staged rows cover the whole bus
    assert not S.rows(raw, "p.json")[0]
    raw, _ = _v5n(note="KV-LANDREACH ... -> face:o_vport_E_N_vo_d3, routed 300 um round the hard cores, 0 register stage(s) credited")
    assert not S.rows(raw, "p.json")[0]


# ----------------------------------------------------------------------------------------------- registration / receipt / gate
def test_registered_and_runs_through_plan_advisory(tmp_path):
    assert ("STN-SRC-HOP", "adv_stn_src_hop") in PA.CHECKS
    tree = tmp_path / "tree"
    _bind_out(tree, under_tree=True)
    os.environ["OT_ADV_STN_SRC_HOP_SEATS"] = _seats_file(tmp_path)
    try:
        lines = PA.run(_plan(), "plan.json", str(tree), checks=["STN-SRC-HOP"], jobs=1)
    finally:
        os.environ.pop("OT_ADV_STN_SRC_HOP_SEATS")
    assert any(CONN in x and x.startswith("WARN ADV-STN-SRC-HOP ") for x in lines)


def _seats_file(tmp):
    p = tmp / "seats.json"
    p.write_text(json.dumps(MEASURED))
    return str(p)


def test_finding_reaches_the_bind_receipt(tmp_path, monkeypatch, capsys):
    """plan_gate_pre.advisory_lines is what the PRE (standalone, or in-bind with OT_PLAN_GATE_ADVISORY=on) runs; bind prints every finding as
    'bind: plan_gate_pre <line>' and a standalone PRE record keeps them"""
    import bind
    import plan_gate_pre as G
    tree = tmp_path / "tree"
    _bind_out(tree, under_tree=True)
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(_plan()))
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_SEATS", _seats_file(tmp_path))
    monkeypatch.delenv("OT_PLAN_GATE_PRE", raising=False)
    monkeypatch.delenv("OT_PLAN_GATE_BASELINE", raising=False)
    monkeypatch.setenv("OT_PLAN_GATE_ADVISORY", "on")
    monkeypatch.setenv("OT_PLAN_GATE_PRE_REUSE", "0")
    monkeypatch.setattr(bind.E, "REPO", tree, raising=False)

    def check(tree_, plan_, asbuilt=None, baseline=None, skip=(), **_kw):
        assert "ADVISORY" not in skip                                                         # OT_PLAN_GATE_ADVISORY=on keeps the class
        return G.advisory_lines(str(tree), plan_)

    fake = types.ModuleType("plan_gate_pre")
    fake.check, fake.advisory_lines = check, G.advisory_lines
    monkeypatch.setitem(sys.modules, "plan_gate_pre", fake)
    a = types.SimpleNamespace(plan=str(plan), out=str(tmp_path / "out"), asbuilt=None, cmd="bind")
    assert bind._plan_gate_pre(a) == 0                                                        # advisory: the bind is never refused
    txt = capsys.readouterr().out
    hit = [x for x in txt.splitlines() if x.startswith("bind: plan_gate_pre WARN ADV-STN-SRC-HOP ") and CONN in x]
    assert len(hit) == 1 and "FLAG" in hit[0]


def test_advisory_never_changes_exit_status_gate_env_opt_in(tmp_path, monkeypatch, capsys):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(_plan()))
    bo = _bind_out(tmp_path)
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_SEATS", _seats_file(tmp_path))
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_GATE", raising=False)
    assert S.main([str(plan), "--bind-out=" + bo]) == 0                                       # flags present, still 0
    assert "FLAG" in capsys.readouterr().out
    lines = S.findings(_plan(), str(plan), None, bo, seats=MEASURED)
    assert not any(x.startswith("FAIL ") for x in lines)
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_GATE", "1")
    assert S.main([str(plan), "--bind-out=" + bo]) == 1
    gl = S.findings(_plan(), str(plan), None, bo, seats=MEASURED)
    assert any(x.startswith("FAIL ADV-STN-SRC-HOP ") and CONN in x for x in gl)
    assert PA._norm("STN-SRC-HOP", gl)[0].startswith("FAIL ADV-STN-SRC-HOP ")               # plan_advisory keeps the FAIL line
    clean = S.findings(_plan(relay_sites={}), str(plan), None, _bind_out(tmp_path / "c"),
                       seats={TYPE: {"u_bin_" + AST: [1500.0, 300.0], "u_bin_i_vport_E_N_vo_d2": [1400.0, 100.0], "u_bin_i_vport_W_N_vo_d2": [1492.0, 78.0]}})
    assert not any(x.startswith("FAIL ") for x in clean)
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_SEATS")
    plan.write_text(json.dumps(_plan(relay_sites={})))
    assert S.main([str(plan), "--bind-out=" + _bind_out(tmp_path / "d")]) == 0        # UNSEATED alone never fails the gate
