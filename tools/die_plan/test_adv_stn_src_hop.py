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
    return {"die": {"name": "kv", "reach_um": 405.0}, "partitions": [{"type": TYPE}], "partition_types": {TYPE: t}}


def _bind_out(tmp, under_tree=False, sv=None, with_sv=True):
    out = (tmp / "physical" / "die_plan" / "kv" / "plan_of_record" / "native_bind" / "out") if under_tree else (tmp / "bind_out")
    (out / "rtl").mkdir(parents=True)
    (out / "bind_report.json").write_text(json.dumps({"die": "kv", "types": {TYPE: {"module": "kv3_pv_v6e_part"}}}))
    if with_sv:
        (out / "rtl" / "kv3_pv_v6e_part.sv").write_text(sv if sv is not None else (FX / "kv3_pv_v6e_part.sv").read_text())
    return str(out)


def _by_src(rows, station=None):
    return {r["src"]: r for r in rows if r["kind"] == "SRC-HOP" and (station is None or r["station"].endswith(station))}


SRCSEG = [("i_astk", 767, 640, AST, 127), ("i_astk", 639, 512, AST, 255), ("vE", 511, 384, "i_vport_E_N_vo_d2", 127),
          ("vE", 383, 256, "i_vport_E_N_vo_d2", 255), ("vW", 255, 128, "i_vport_W_N_vo_d2", 158), ("vW", 127, 0, "i_vport_W_N_vo_d2", 286)]


def _dsrc(i):
    """d bit i of the real shared station -> (source register, source bit) from the real concat (first item = MSB)"""
    for _t, hi, lo, inst, top in SRCSEG:
        if lo <= i <= hi:
            return inst, top - (hi - i)
    raise AssertionError(i)


def _seats_q(inst, pts):
    return {f"u_bin_{inst}.q[{b}]": list(p) for b, p in pts.items()}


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
    assert any("UNSEATED source bits at 1 station(s)" in x and CONN[4:] in x for x in lines)
    assert "0 OK" in lines[-1] and "3 UNSEATED" in lines[-1] and "0 FLAG" in lines[-1]


def _near_seats():
    return {TYPE: {"u_bin_" + AST: [1500.0, 300.0], "u_bin_i_vport_E_N_vo_d2": [1400.0, 100.0], "u_bin_i_vport_W_N_vo_d2": [1492.0, 78.0]}}


def test_clean_from_relay_sites_seats_only(tmp_path):
    """every source seated by the PLAN's relay_sites (no measured seats), every bit within reach: no finding but the summary"""
    rs = {}
    for inst, pt in (("i_vport_E_N_vo_d2", (1400.0, 100.0)), ("i_vport_W_N_vo_d2", (1492.0, 78.0)), (AST, (1500.0, 300.0))):
        rs.update(_seats_q(inst, {b: pt for b in range(287 if "vport" in inst else 256)}))
    raw = _plan(relay_sites=rs)
    lines = S.findings(raw, "plan.json", None, _bind_out(tmp_path))
    assert len(lines) == 1 and "0 FLAG group(s), 0 UNSEATED, 0 UNKNOWN, 3 OK" in lines[0]
    rr, _ = S.rows(raw, "plan.json", None, _bind_out(tmp_path / "b"))
    assert rr and all(r["status"] == "OK" and r["seat_how"] == "relay_sites" and r["seated"] == r["bits"] == 256 for r in rr)


def test_measured_seat_used_only_where_plan_has_none_and_disagreement_is_named(tmp_path):
    seats = {TYPE: {"u_bin_" + AST: [1500.0, 300.0]}}                                       # the plan seats astk_E at (485, 1451)
    rr, _ = S.rows(_plan(), "plan.json", None, _bind_out(tmp_path), seats=seats)
    a = _by_src(rr)[AST]
    assert a["status"] == "FLAG" and a["seat_how"] == "relay_sites" and _near(a["mean_hop_um"], 2297)   # the PLAN seat wins
    dis = [r for r in rr if r["kind"] == "SEAT-DISAGREE"]
    assert len(dis) == 1 and dis[0]["hop_um"] > 2000
    lines = S.findings(_plan(), "plan.json", None, _bind_out(tmp_path / "b"), seats=seats)
    assert any("SEAT-DISAGREE" in x and "PLAN seat is used" in x for x in lines)
    assert "seats file seats=" in lines[-1]


def test_summary_names_the_seats_file(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_SEATS", _seats_file(tmp_path))
    assert "seats file " + str(tmp_path / "seats.json") in S.findings(_plan(), "p.json", None, _bind_out(tmp_path))[-1]


def _banked(seat_of, sx=None):
    """bit_sites_um for the v6e row: bank 0 (the shared station) one site per d bit (+ epoch); other banks at their regs_um"""
    row = _plan()["partition_types"][TYPE]["internal_stations"][0]
    W = 768
    bank0 = [list(seat_of(i)) for i in range(W)] + [list(row["regs_um"][0])]
    banks = [bank0] + [[list(r)] * (W + 1) for r in row["regs_um"][1:]]
    return dict(row, bit_sites_um=banks, bit_site_cell_um=[1.4, 0.27])


def _plan_with_row(row):
    raw = _plan()
    raw["partition_types"][TYPE]["internal_stations"] = [row]
    return raw


def _all_seats():
    rs = _plan()["partition_types"][TYPE]["relay_sites"]
    pts = {AST: {b: tuple(rs[f"u_bin_{AST}.q[{b}]"]) for b in range(256)}}
    pts["i_vport_E_N_vo_d2"] = {b: (702.0, 116.0) for b in range(287)}
    pts["i_vport_W_N_vo_d2"] = {b: (1492.0, 78.0) for b in range(287)}
    return pts


def test_bit_sites_repaired_row_clears_the_finding_and_badly_sited_flags(tmp_path):
    pts = _all_seats()
    good = _banked(lambda i: pts[_dsrc(i)[0]][_dsrc(i)[1]])                                  # every d bit sited on its own source seat
    rr, _ = S.rows(_plan_with_row(good), "p.json", None, _bind_out(tmp_path / "a"), seats=MEASURED)
    by = _by_src(rr)
    assert len(by) == 3 and all(r["status"] == "OK" and r["hop_um"] == 0.0 and r["seated"] == 256 for r in by.values())
    # regs_um[0] is still 2,297 um from astk_E, yet the repaired row is clean: the per-bit bank is what is measured
    bad = _banked(lambda i: (100.0, 1400.0) if _dsrc(i)[0] != AST else tuple(pts[AST][_dsrc(i)[1]]))
    rr, _ = S.rows(_plan_with_row(bad), "p.json", None, _bind_out(tmp_path / "b"), seats=MEASURED)
    by = _by_src(rr)
    assert by[AST]["status"] == "OK" and by["i_vport_E_N_vo_d2"]["status"] == "FLAG" and by["i_vport_W_N_vo_d2"]["status"] == "FLAG"
    assert _near(by["i_vport_W_N_vo_d2"]["hop_um"], 1392 + 1322, 0.02)


def test_bit_sites_per_bit_range_of_its_own_source(tmp_path):
    """only the d-bit range of ONE source is sited far: only that source flags (the pairing is per d bit, not per row)"""
    pts = _all_seats()
    row = _banked(lambda i: (100.0, 1400.0) if _dsrc(i)[0] == "i_vport_W_N_vo_d2" else tuple(pts[_dsrc(i)[0]][_dsrc(i)[1]]))
    by = _by_src(S.rows(_plan_with_row(row), "p.json", None, _bind_out(tmp_path), seats=MEASURED)[0])
    assert {k: v["status"] for k, v in by.items()} == {AST: "OK", "i_vport_E_N_vo_d2": "OK", "i_vport_W_N_vo_d2": "FLAG"}


def test_partly_seated_source_is_unknown_not_clean(tmp_path):
    rs = _seats_q(AST, {0: (1500.0, 300.0)})                                                # 1 of 256 bits seated, next to the station
    rr, _ = S.rows(_plan(relay_sites=rs), "p.json", None, _bind_out(tmp_path), seats=MEASURED)
    a = _by_src(rr)[AST]
    assert a["status"] == "UNSEATED" and a["seated"] == 1 and a["bits"] == 256


def test_spread_is_not_hidden_by_a_centroid(tmp_path):
    rs = {}
    rs.update(_seats_q(AST, {b: (1451.0 if b < 128 else 2501.0, 170.64) for b in range(256)}))   # 128 bits 50 um left, 128 bits 1,000 um right: the first bit and the mean look fine
    rr, _ = S.rows(_plan(relay_sites=rs), "p.json", None, _bind_out(tmp_path), seats=MEASURED)
    a = _by_src(rr)[AST]
    assert a["status"] == "FLAG" and _near(a["hop_um"], 1000, 0.02) and a["seated"] == 256 and a["mean_hop_um"] < 1100


def test_partly_resolved_concat_reports_unresolved_bits(tmp_path):
    sv = (FX / "kv3_pv_v6e_part.sv").read_text().replace("i_vport_E_N_vo_d2_q[127:0], i_vport_E_N_vo_d2_q[255:128]", "foo[127:0], foo[255:128]")
    sv = sv.replace("endmodule", "    wire [255:0] foo;\nendmodule")
    rr, _ = S.rows(_plan(), "p.json", None, _bind_out(tmp_path, sv=sv), seats=MEASURED)
    by = _by_src(rr)
    assert "i_vport_E_N_vo_d2" not in by
    un = [r for r in rr if r["src"].startswith("(unresolved bits")]
    assert len(un) == 1 and un[0]["bits"] == 256 and un[0]["status"] == "UNSEATED"
    assert any("(unresolved bits" in x and "UNSEATED" in x for x in S.findings(_plan(), "p.json", None, _bind_out(tmp_path / "b", sv=sv), seats=MEASURED))


def test_skipped_station_forms_and_rows_get_unknown_lines(tmp_path):
    base = (FX / "kv3_pv_v6e_part.sv").read_text()
    conn = CONN[4:]
    og = base.replace(f"u_ist_{conn}_0 ", f"u_ist_{conn}__ogx_0 ")
    lines = S.findings(_plan(), "p.json", None, _bind_out(tmp_path / "og", sv=og), seats=MEASURED)
    assert any("UNKNOWN 1 station(s)" in x and f"u_ist_{conn}__ogx_0" in x for x in lines)
    assert any("UNKNOWN 1 row(s)" in x and "no u_ist_<bus>_0" in x for x in lines)           # the plan row lost its station 0
    cores = base.replace(f"u_ist_{conn}_0 ", f"u_ist_{conn}__pvg1_p0_3_0 ")
    assert any("UNKNOWN 1 station(s)" in x for x in S.findings(_plan(), "p.json", None, _bind_out(tmp_path / "cores", sv=cores), seats=MEASURED))
    lines = S.findings(_plan(), "p.json", None, _bind_out(tmp_path / "norf", with_sv=False), seats=MEASURED)
    assert any("UNKNOWN 1 type(s)" in x and "rtl/kv3_pv_v6e_part.sv is missing" in x for x in lines)
    assert "0/1 bound types" in lines[-1] or "0/1 bound" in lines[-1]


def test_source_joining_at_a_later_station_is_judged(tmp_path):
    sv = (FX / "kv3_pv_v6e_part.sv").read_text()
    sv = sv.replace("endmodule", f"    ot_dp_st #(.W(256)) u_ist_{CONN[4:]}_1 (.clk(clk), .rst_n(rst_n), .d({AST}_q[255:0]), .ea(rst_n), .q(x1_q), .eq(x1_eq));\nendmodule")
    rr, _ = S.rows(_plan(), "p.json", None, _bind_out(tmp_path, sv=sv), seats=MEASURED)
    late = _by_src(rr, "_1")
    assert late[AST]["status"] == "FLAG" and _near(late[AST]["mean_hop_um"], 1881 + 1262 - 1262 + 0, 5)   # (485,1451) -> regs_um[1] (1125.9, 189)


def test_planned_chain_hops_are_not_this_checks_scope(tmp_path):
    """a station fed by the previous station of its own chain is judged by the other checks, never here (first-station / own-chain filter)"""
    sv = (FX / "kv3_pv_v6e_part.sv").read_text()
    sv = sv.replace("endmodule", f"    ot_dp_st #(.W(768)) u_ist_{CONN[4:]}_1 (.clk(clk), .rst_n(rst_n), .d(o_x_is0_q), .ea(rst_n), .q(x1_q), .eq(x1_eq));\n"
                    "    wire [767:0] o_x_is0_q;\nendmodule").replace(
        f".q({'o_' + AST[2:] + '_p_2_is0_q'})", ".q(o_x_is0_q)")
    row = _plan()["partition_types"][TYPE]["internal_stations"][0]
    row = dict(row, regs_um=[row["regs_um"][0], [100.0, 1500.0]] + row["regs_um"][2:])        # hop 0 -> 1 is 2,900 um
    rr, _ = S.rows(_plan_with_row(row), "p.json", None, _bind_out(tmp_path, sv=sv), seats=MEASURED)
    assert not _by_src(rr, "_1")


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
    assert _near(u[0]["routed_um"], 1149, 0.01) and u[0]["status"] == "UNKNOWN"          # a question, never a verdict
    assert any("UNSTAGED-BITS" in x and "640 of 652" in x and "no station row" in x for x in S.findings(raw, "p.json"))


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


# ----------------------------------------------------------------------------------------------- review fixes: gate, legs
def _many_legs(n):
    row = json.loads((FX / "v5n_plan.json").read_text())["internal_stations"][0]
    rows = [dict(row, conn=f"bus:x{i}", regs_um=[], note=row["note"].split(" | ")[0]) for i in range(n)]
    return {"die": {"name": "kv"}, "partition_types": {"t": {"outline_um": [2160, 1520], "internal_stations": rows, "buses": []}}}


def test_gate_never_truncates_flags_and_exits_1(tmp_path, monkeypatch, capsys):
    raw = _many_legs(30)
    plan = tmp_path / "p.json"
    plan.write_text(json.dumps(raw))
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_GATE", raising=False)
    adv = S.findings(raw, str(plan))
    assert len([x for x in adv if "ZERO-STATION" in x]) == S.MAX_LINES and "30 FLAG" in adv[-1]       # advisory: capped, counted
    assert S.main([str(plan)]) == 0
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_GATE", "1")
    g = S.findings(raw, str(plan))
    assert len([x for x in g if x.startswith("FAIL ") and "ZERO-STATION" in x]) == 30             # nothing cut away
    assert S.main([str(plan)]) == 1


def test_gate_failed_run_exits_nonzero_and_keeps_leg_rows(tmp_path, monkeypatch):
    raw = _many_legs(2)
    plan = tmp_path / "p.json"
    plan.write_text(json.dumps(raw))
    bad = tmp_path / "seats.json"
    bad.write_text("{not json")
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_SEATS", str(bad))
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_GATE", raising=False)
    adv = S.findings(raw, str(plan))
    assert any("unreadable" in x and x.startswith("WARN") for x in adv) and any("ZERO-STATION" in x for x in adv) and S.main([str(plan)]) == 0
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_GATE", "1")
    g = S.findings(raw, str(plan))
    assert any("unreadable" in x and x.startswith("FAIL") for x in g) and sum("ZERO-STATION" in x for x in g) == 2   # plan-only rows survive
    assert S.main([str(plan)]) == 1
    plan.write_text("{broken")
    assert S.main([str(plan)]) == 2
    assert S.findings({}, "x")[0].startswith("FAIL ADV-STN-SRC-HOP not checked")


def test_unstaged_bits_is_unknown_even_under_the_gate(monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_GATE", "1")
    raw, _ = _v5n()
    lines = S.findings(raw, "p.json")
    assert any("UNKNOWN UNSTAGED-BITS" in x and x.startswith("WARN") for x in lines)
    assert not any(x.startswith("FAIL ") and "no strict bind out" not in x for x in lines)      # only the missing bind out refuses


def test_zero_station_from_geometry_when_the_row_has_no_note():
    """cutroute_stage writes no row for a 0-station leg; a row with regs_um=[] and no routed note is judged on from_um -> to_um"""
    raw = _many_legs(1)
    row = raw["partition_types"]["t"]["internal_stations"][0]
    row.pop("note")
    row.update(from_um=[2160.0, 1081.08], to_um=[2091.79, 0.0], regs_um=[])
    rr, _ = S.rows(raw, "p.json")
    leg = [r for r in rr if r["kind"] == "LEG"]
    assert len(leg) == 1 and leg[0]["src"] == "ZERO-STATION" and leg[0]["length_how"] == "geometry" and _near(leg[0]["routed_um"], 1149, 0.02)


def test_same_instance_in_module_and_pv_variant_is_judged_once(tmp_path):
    bo = _bind_out(tmp_path)
    (Path(bo) / "rtl" / "kv3_pv_v6e_part__pv0123456789ab.sv").write_text((FX / "kv3_pv_v6e_part.sv").read_text())
    one, _ = S.rows(_plan(), "p.json", None, _bind_out(tmp_path / "one"), seats=MEASURED)
    two, st = S.rows(_plan(), "p.json", None, bo, seats=MEASURED)
    assert len(two) == len(one) == 3 and st["stations"] == 1


def test_under_staged_follows_the_generators_own_hop_law():
    import wire_pipe as WP
    raw, _ = _v5n(regs_um=[[2090.88, 790.56]])
    row = raw["partition_types"]["kv3_pv_v5n"]["internal_stations"][0]
    need = WP.hop_need(0, 1151.111, {"hop_limit_um": 405.0})
    assert need == 2
    leg = [r for r in S.rows(raw, "p.json")[0] if r["kind"] == "LEG"]
    assert len(leg) == 1 and leg[0]["src"] == "UNDER-STAGED" and leg[0]["need"] == need and leg[0]["stations"] == 1
    row["note"] = row["note"].replace("0 register stage(s) credited", "1 register stage(s) credited")     # a credited reader register counts (n = count - rg)
    assert not [r for r in S.rows(raw, "p.json")[0] if r["kind"] == "LEG"]


@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.parametrize("lhs", ["bank_q", "{bank_q[255:128], bank_q[127:0]}"])
def test_source_index_follows_repacked_assign(tmp_path, reverse, lhs):
    # Alias bit 0 can be q[128]. Tracing just the register name hides that displacement.
    q = AST + "_q"
    sv = (FX / "kv3_pv_v6e_part.sv").read_text()
    sv = sv.replace(q + "[127:0], " + q + "[255:128]", "bank_q[127:0], bank_q[255:128]")
    sv = sv.replace("    ot_dp_st", "    wire [255:0] bank_q;\n    assign " + lhs + " = {" + q + "[127:0], " + q + "[255:128]};\n    ot_dp_st", 1)
    pts = _all_seats()
    pts[AST] = {b: ((100, 200) if b < 128 else (1050, 200)) for b in range(256)}

    def target(i):
        src, bit = _dsrc(i)
        return pts[src][bit ^ 128 if src == AST and reverse else bit]

    raw = _plan_with_row(_banked(target))
    raw["partition_types"][TYPE]["relay_sites"] = _seats_q(AST, pts[AST])
    row = _by_src(S.rows(raw, "p.json", None, _bind_out(tmp_path, sv=sv), seats=MEASURED)[0])[AST]
    assert (row["status"], row["hop_um"]) == (("OK", 0) if reverse else ("FLAG", 950))


def test_assigns_from_two_drivers_still_unresolved():
    widths = {"dst": (0, 7), "src": (0, 7)}
    resolver = S.H.SegResolver([("dst", "src"), ("dst", "src")], widths, {}, S.H.SKIP_NET)
    assert S._source_bit(resolver, {"src": [("u", 0, 8, 0)]}, "dst", 1) is None


# ----------------------------------------------------------------------------------------------- follow-up to #193: gate hole, guard contracts
def _gate(monkeypatch, on):
    if on:
        monkeypatch.setenv("OT_ADV_STN_SRC_HOP_GATE", "1")
    else:
        monkeypatch.delenv("OT_ADV_STN_SRC_HOP_GATE", raising=False)


def test_gate_without_bind_out_refuses_but_advisory_warns(tmp_path, monkeypatch, capsys):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(_plan()))
    _gate(monkeypatch, False)
    adv = S.findings(_plan(), str(plan), None, None)
    assert adv[0].startswith("WARN ") and "no strict bind out" in adv[0] and not any(x.startswith("FAIL ") for x in adv)
    assert S.main([str(plan)]) == 0
    cli = S.findings(_plan(), str(plan), None, None, require_bind=True)
    assert cli[0].startswith("WARN ") and "no strict bind out" in cli[0] and not any(x.startswith("FAIL ") for x in cli)   # gate off: the CLI path WARNs too
    _gate(monkeypatch, True)
    g = S.findings(_plan(), str(plan), None, None, require_bind=True)
    assert g[0].startswith("FAIL ADV-STN-SRC-HOP source-seat hops not checked: no strict bind out") and "refuses" in g[0]
    assert S.main([str(plan)]) == 1
    capsys.readouterr()
    plan.write_text(json.dumps(_seat_all_at(100.0)))
    assert S.main([str(plan), "--bind-out=" + _bind_out(tmp_path)]) == 0                       # bind out present, every hop within reach: passes
    capsys.readouterr()


def test_gate_without_bind_out_keeps_plan_only_leg_rows(monkeypatch):
    _gate(monkeypatch, True)
    g = S.findings(_many_legs(2), "p.json", require_bind=True)
    assert g[0].startswith("FAIL ") and "no strict bind out" in g[0] and sum("ZERO-STATION" in x and x.startswith("FAIL") for x in g) == 2


def test_gate_unseated_and_unknown_stay_warn_by_design(tmp_path, monkeypatch):
    """0 of 256 source bits seated: UNSEATED is UNKNOWN, never a FAIL, even under the gate (documented in the module docstring)"""
    _gate(monkeypatch, True)
    plan = tmp_path / "p.json"
    plan.write_text(json.dumps(_plan(relay_sites={})))
    lines = S.findings(_plan(relay_sites={}), str(plan), None, _bind_out(tmp_path))
    assert not any(x.startswith("FAIL ") for x in lines) and any("UNSEATED" in x for x in lines)
    assert S.main([str(plan), "--bind-out=" + str(tmp_path / "bind_out")]) == 0
    assert "GATE SCOPE" in S.__doc__ and "still PASSES" in S.__doc__


def _seat_all_at(dx, dy=0.0):
    """every source bit seated (dx, dy) from station 0's site regs_um[0] (1501.2, 170.64)"""
    rs = {}
    for inst, n in ((AST, 256), ("i_vport_E_N_vo_d2", 287), ("i_vport_W_N_vo_d2", 287)):
        rs.update(_seats_q(inst, {b: (1501.2 + dx, 170.64 + dy) for b in range(n)}))
    return _plan(relay_sites=rs)


def test_reach_threshold_hop_between_405_and_810_flags(tmp_path):
    """reach doubled (810) would pass every hop in (405, 810]; the hop law says FLAG"""
    for hop, want in ((400.0, "OK"), (404.0, "OK"), (406.0, "FLAG"), (600.0, "FLAG"), (800.0, "FLAG"), (820.0, "FLAG")):
        rr, st = S.rows(_seat_all_at(hop), "p.json", None, _bind_out(tmp_path / f"h{int(hop)}"))
        assert st["reach"] == 405.0
        assert {r["status"] for r in rr if r["kind"] == "SRC-HOP"} == {want}, hop
    rr, _ = S.rows(_seat_all_at(600.0), "p.json", None, _bind_out(tmp_path / "x"))
    assert all(_near(r["hop_um"], 600, 0.01) and r["stations"] == 1 for r in rr)               # ceil(600/405) - 1
    leg = _v5n(regs_um=[[2090.88, 790.56]])[0]                                                 # leg of ~1151 um: 576 um per hop
    assert [r["src"] for r in S.rows(leg, "p.json")[0] if r["kind"] == "LEG"] == ["UNDER-STAGED"]


def test_reach_equals_the_plan_die_reach(tmp_path, monkeypatch):
    """the check reads cbc_rules.REACH_GATE_UM, not die.reach_um: a divergence must go red (REACH-MISMATCH)"""
    import cbc_rules as C
    assert S.REACH_UM == C.REACH_GATE_UM == S._reach() == 405.0
    raw = _seat_all_at(100.0)
    raw["die"]["reach_um"] = C.REACH_GATE_UM
    bo = _bind_out(tmp_path)
    assert not any("REACH-MISMATCH" in x for x in S.findings(raw, "p.json", None, bo))
    raw["die"]["reach_um"] = 450.0
    adv = [x for x in S.findings(raw, "p.json", None, bo) if "REACH-MISMATCH" in x]
    assert len(adv) == 1 and adv[0].startswith("WARN ") and "450" in adv[0] and "405" in adv[0]
    _gate(monkeypatch, True)
    assert [x for x in S.findings(raw, "p.json", None, bo) if "REACH-MISMATCH" in x][0].startswith("FAIL ")
    monkeypatch.setattr(C, "REACH_GATE_UM", 450.0)                                             # the other way round: the kit changed, die did not
    raw["die"]["reach_um"] = 405.0
    assert any("REACH-MISMATCH" in x for x in S.findings(raw, "p.json", None, bo))


def test_declared_width_mismatch_counts_unresolved_bits(tmp_path):
    sv = (FX / "kv3_pv_v6e_part.sv").read_text()
    assert sv.count("#(.W(768)) u_ist_") == 1
    rr, _ = S.rows(_plan(), "p.json", None, _bind_out(tmp_path / "ok"), seats=MEASURED)
    assert not [r for r in rr if r["src"].startswith("(unresolved bits")]                      # declared 768 == 768 resolved d bits
    rr, _ = S.rows(_plan(), "p.json", None, _bind_out(tmp_path / "w", sv=sv.replace("#(.W(768)) u_ist_", "#(.W(770)) u_ist_")), seats=MEASURED)
    un = [r for r in rr if r["src"].startswith("(unresolved bits")]
    assert len(un) == 1 and un[0]["bits"] == 2 and un[0]["status"] == "UNSEATED"               # |770 - 768|: never assumed to be all of it
    rr, _ = S.rows(_plan(), "p.json", None, _bind_out(tmp_path / "n", sv=sv.replace("#(.W(768)) u_ist_", "#(.W(700)) u_ist_")), seats=MEASURED)
    assert [r["bits"] for r in rr if r["src"].startswith("(unresolved bits")] == [68]


def _kit_row(extra_banks=0, flag=False):
    """the shape the kit accepts (kit_istations.py:313, ist_rows.py:85): one bank per regs_um entry, bank j = station j, width + 1 sites each;
    every d bit of station 0 sited on its own source seat.  explicit_stage0 is an ft_slots key: an internal row's flag is never read."""
    pts = _all_seats()
    row = _plan()["partition_types"][TYPE]["internal_stations"][0]
    W = 768
    st0 = [list(pts[_dsrc(i)[0]][_dsrc(i)[1]]) for i in range(W)] + [list(row["regs_um"][0])]
    banks = [st0] + [[list(r)] * (W + 1) for r in row["regs_um"][1:]]
    if extra_banks > 0:
        banks = [[[100.0, 1400.0]] * (W + 1)] + banks                    # a len+1 table with a far face stage in front
    elif extra_banks < 0:
        banks = banks[:extra_banks]
    return dict(row, bit_sites_um=banks, bit_site_cell_um=[1.4, 0.27], **({"explicit_stage0": True} if flag else {}))


def test_bank_count_follows_the_kit_not_explicit_stage0(tmp_path):
    for n, flag in (("a", False), ("b", True)):                            # the flag changes nothing on an internal row
        by = _by_src(S.rows(_plan_with_row(_kit_row(0, flag)), "p.json", None, _bind_out(tmp_path / n), seats=MEASURED)[0])
        assert len(by) == 3 and all(r["status"] == "OK" and r["hop_um"] == 0.0 for r in by.values()), n
    for n, extra in (("c", 1), ("d", -1)):                                 # any other bank count: UNKNOWN, never guessed
        for flag in (False, True):
            rr, _ = S.rows(_plan_with_row(_kit_row(extra, flag)), "p.json", None, _bind_out(tmp_path / f"{n}{flag}"), seats=MEASURED)
            u = [r for r in rr if r["kind"] == "UNKNOWN-STATION" and "bank count" in r["why"]]
            assert len(u) == 1 and u[0]["status"] == "UNKNOWN" and not _by_src(rr), (n, flag)
    lines = S.findings(_plan_with_row(_kit_row(1, True)), "p.json", None, _bind_out(tmp_path / "e"), seats=MEASURED)
    assert any(x.startswith("WARN") and "bank count != regs_um count" in x for x in lines)


def test_d_not_a_wiring_expression_is_an_unknown_row(tmp_path, monkeypatch):
    sv = (FX / "kv3_pv_v6e_part.sv").read_text()
    i = sv.index("u_ist_" + CONN[4:] + "_0 ")
    j = sv.index(".d(", i)
    k = sv.index(", .ea(", j)
    bad = sv[:j] + ".d(not_wiring(x))" + sv[k:]
    rr, _ = S.rows(_plan(), "p.json", None, _bind_out(tmp_path, sv=bad), seats=MEASURED)
    u = [r for r in rr if r["kind"] == "UNKNOWN-STATION" and "not a wiring expression" in r["why"]]
    assert len(u) == 1 and u[0]["status"] == "UNKNOWN" and u[0]["conn"] == CONN and not _by_src(rr)
    lines = S.findings(_plan(), "p.json", None, _bind_out(tmp_path / "f", sv=bad), seats=MEASURED)
    assert any("UNKNOWN 1 station(s): d is not a wiring expression" in x and x.startswith("WARN") for x in lines)
    _gate(monkeypatch, True)
    assert not any(x.startswith("FAIL ") for x in S.findings(_plan(), "p.json", None, _bind_out(tmp_path / "g", sv=bad), seats=MEASURED))


def test_hard_types_and_the_types_used_filters(tmp_path):
    bo = _bind_out(tmp_path)
    rr, st = S.rows(_plan(), "p.json", None, bo, seats=MEASURED)
    assert st["types"] == 1 and rr
    rr, st = S.rows(_plan(hard=True), "p.json", None, bo, seats=MEASURED)                       # a hard macro has no stations of ours
    assert st["types"] == 0 and st["stations"] == 0 and rr == []
    raw = _plan()
    raw["partitions"] = [{"type": "some_other_type"}]                                           # the type is not instantiated on this die
    rr, st = S.rows(raw, "p.json", None, bo, seats=MEASURED)
    assert st["types"] == 0 and rr == []
    raw["partitions"] = [{"type": TYPE}, {"type": "some_other_type"}]
    assert S.rows(raw, "p.json", None, bo, seats=MEASURED)[1]["types"] == 1
    raw["partitions"] = []                                                                      # no partition list: every type counts
    assert S.rows(raw, "p.json", None, bo, seats=MEASURED)[1]["types"] == 1
    rr, st = S.rows(_plan(), "p.json", None, bo, types={"some_other_type"}, seats=MEASURED)
    assert st["types"] == 0 and rr == []
    rr, st = S.rows(_plan(), "p.json", None, bo, types={TYPE}, seats=MEASURED)
    assert st["types"] == 1 and rr


def test_pv_only_module_is_judged_from_its_pv_file(tmp_path):
    sv = (FX / "kv3_pv_v6e_part.sv").read_text()
    bo = _bind_out(tmp_path / "a", with_sv=False)
    Path(bo, "rtl", "kv3_pv_v6e_part__pv1.sv").write_text(sv)                                   # the module exists ONLY as a pv file
    rr, st = S.rows(_plan(), "p.json", None, bo, seats=MEASURED)
    assert st["bound"] == 1 and not [r for r in rr if r["kind"] == "UNKNOWN-TYPE"] and _by_src(rr)[AST]["status"] == "FLAG"
    # base file without the station + a pv file carrying it: the glob reaches it
    bo2 = _bind_out(tmp_path / "b", sv="module kv3_pv_v6e_part (input clk, input rst_n);\nendmodule\n")
    Path(bo2, "rtl", "kv3_pv_v6e_part__pv2.sv").write_text(sv)
    assert _by_src(S.rows(_plan(), "p.json", None, bo2, seats=MEASURED)[0])[AST]["status"] == "FLAG"
    # neither file: UNKNOWN-TYPE, never silence
    rr, _ = S.rows(_plan(), "p.json", None, _bind_out(tmp_path / "c", with_sv=False), seats=MEASURED)
    assert [r["kind"] for r in rr] == ["UNKNOWN-TYPE"]


# ----------------------------------------------------------------------------------------------- review of #246
def test_pre_run_through_plan_advisory_keeps_missing_bind_warn_under_the_gate(tmp_path, monkeypatch):
    """the in-bind / standalone PRE runs before the bind out exists: the gate must not refuse the first bind of a plan"""
    raw = _seat_all_at(100.0)
    _gate(monkeypatch, True)
    pre = PA.run(raw, "p.json", None, checks=["STN-SRC-HOP"], cap=False)
    assert pre and not any(x.startswith("FAIL ") for x in pre) and any("no strict bind out" in x and x.startswith("WARN") for x in pre)
    assert S.findings(raw, "p.json", None, None, require_bind=True)[0].startswith("FAIL ")            # the post-bind CLI refuses
    flagged = PA.run(_plan(), "p.json", None, checks=["STN-SRC-HOP"], cap=False, bind_out=_bind_out(tmp_path), seats=MEASURED)
    assert any(x.startswith("FAIL ADV-STN-SRC-HOP ") and CONN in x for x in flagged)                  # FLAGs still FAIL through the PRE


def test_reach_not_cross_checked_when_die_reach_is_absent_or_not_numeric(tmp_path, monkeypatch):
    _gate(monkeypatch, True)
    for bad in ("absent", None, "405", True, [405], float("nan"), float("inf")):
        raw = _seat_all_at(100.0)
        if bad == "absent":
            del raw["die"]["reach_um"]
        else:
            raw["die"]["reach_um"] = bad
        lines = S.findings(raw, "p.json", None, _bind_out(tmp_path / ("b" + str(abs(hash(repr(bad)))))))
        hit = [x for x in lines if "reach not cross-checked" in x]
        assert len(hit) == 1 and hit[0].startswith("WARN "), bad                                    # WARN even under the gate (documented)
        assert not any(x.startswith("FAIL ") for x in lines)
    raw = _seat_all_at(100.0)
    del raw["die"]
    assert any("reach not cross-checked" in x for x in S.findings(raw, "p.json", None, _bind_out(tmp_path / "nodie")))
    assert not any("reach not cross-checked" in x for x in S.findings(_seat_all_at(100.0), "p.json", None, _bind_out(tmp_path / "ok")))


def test_real_plans_of_record_carry_the_reach_this_check_uses():
    root = Path(__file__).resolve().parents[2] / "physical" / "die_plan"
    if not root.is_dir():
        pytest.skip("physical/die_plan is not in this checkout (sparse cone too narrow; conftest FULL_SUITE_DIRS names it): no real plan to read")
    found = []
    for f in sorted(root.glob("*/plan_of_record/*.json")):
        try:
            d = json.loads(f.read_text())
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("partition_types") and isinstance(d.get("die"), dict):
            found.append((f.name, d["die"].get("reach_um")))
    assert found, "no plan_of_record plan found to read die.reach_um from"
    assert {r for _n, r in found} == {S._reach()}, found


def test_two_pv_files_that_disagree_are_reported(tmp_path):
    sv = (FX / "kv3_pv_v6e_part.sv").read_text()
    bo = _bind_out(tmp_path, with_sv=False)
    Path(bo, "rtl", "kv3_pv_v6e_part__pv1.sv").write_text(sv)
    Path(bo, "rtl", "kv3_pv_v6e_part__pv2.sv").write_text(sv.replace("#(.W(768)) u_ist_", "#(.W(770)) u_ist_"))
    rr, _ = S.rows(_plan(), "p.json", None, bo, seats=MEASURED)
    d = [r for r in rr if "PV-DISAGREE" in r.get("why", "")]
    assert len(d) == 1 and d[0]["status"] == "UNKNOWN" and "pv2" in d[0]["why"]
    assert not [r for r in rr if r["src"].startswith("(unresolved bits")]                           # the first file is the verdict
    bo3 = _bind_out(tmp_path / "dd", with_sv=False)                                                 # same W, different d
    Path(bo3, "rtl", "kv3_pv_v6e_part__pv1.sv").write_text(sv)
    Path(bo3, "rtl", "kv3_pv_v6e_part__pv2.sv").write_text(sv.replace("q[127:0], i_astk", "q[126:0], i_astk", 1))
    d3 = [r for r in S.rows(_plan(), "p.json", None, bo3, seats=MEASURED)[0] if "PV-DISAGREE" in r.get("why", "")]
    assert len(d3) == 1
    bo2 = _bind_out(tmp_path / "same", with_sv=False)                                               # identical pv files: no disagreement
    for k in ("1", "2"):
        Path(bo2, "rtl", f"kv3_pv_v6e_part__pv{k}.sv").write_text(sv)
    assert not [r for r in S.rows(_plan(), "p.json", None, bo2, seats=MEASURED)[0] if "PV-DISAGREE" in r.get("why", "")]


def test_hard_is_judged_by_identity_not_truthiness(tmp_path):
    rr, st = S.rows(_plan(hard="no"), "p.json", None, _bind_out(tmp_path), seats=MEASURED)
    assert st["types"] == 1 and rr                                                                   # only the literal True skips a type


def _plan_station_source(banks, nregs=1):
    """station 1 of the real row is fed by u_ist_bb_0, itself a plan station of row bus:bb (1 regs_um entry, `banks` banks of 257 sites)"""
    raw = _plan()
    site = [1501.2, 170.64]
    raw["partition_types"][TYPE]["internal_stations"].append(
        {"conn": "bus:bb", "from_um": [1400.0, 170.0], "to_um": [1600.0, 170.0], "regs_um": [site] * nregs, "bits": 256,
         "bit_sites_um": [[site] * 257 for _ in range(banks)]})
    sv = (FX / "kv3_pv_v6e_part.sv").read_text()
    add = (f"    wire [255:0] bbq;\n    ot_dp_st #(.W(256)) u_ist_bb_0 (.clk(clk), .rst_n(rst_n), .d({AST}_q[255:0]), .ea(rst_n), .q(bbq), .eq(bbeq));\n"
           f"    ot_dp_st #(.W(256)) u_ist_{CONN[4:]}_1 (.clk(clk), .rst_n(rst_n), .d(bbq[255:0]), .ea(rst_n), .q(x1_q), .eq(x1_eq));\nendmodule")
    return raw, sv.replace("endmodule", add)


def test_plan_station_source_with_a_bank_count_mismatch_is_unseated_not_guessed(tmp_path):
    raw, sv = _plan_station_source(1)                                                                  # kit shape: 1 bank per regs_um entry
    ok = _by_src(S.rows(raw, "p.json", None, _bind_out(tmp_path / "a", sv=sv), seats=MEASURED)[0], "_1")["u_ist_bb_0"]
    assert ok["status"] == "OK" and ok["seat_how"] == "plan station" and _near(ok["hop_um"], 393, 0.02)
    raw, sv = _plan_station_source(2)                                                                  # len(regs_um) + 1 banks: refused by the kit
    bad = _by_src(S.rows(raw, "p.json", None, _bind_out(tmp_path / "b", sv=sv), seats=MEASURED)[0], "_1")["u_ist_bb_0"]
    assert bad["status"] == "UNSEATED" and bad["hop_um"] is None and bad["seated"] == 0
    raw, sv = _plan_station_source(1, nregs=2)                                                         # FEWER banks than regs_um entries
    few = _by_src(S.rows(raw, "p.json", None, _bind_out(tmp_path / "c", sv=sv), seats=MEASURED)[0], "_1")["u_ist_bb_0"]
    assert few["status"] == "UNSEATED" and few["hop_um"] is None


# ----------------------------------------------------------------------------------------------- source named beyond its banks
def _beyond_rows(tmp, banks_width=None, k=0):
    raw, sv = _plan_station_source(1)
    if banks_width is not None:
        row = [r for r in raw["partition_types"][TYPE]["internal_stations"] if r["conn"] == "bus:bb"][0]
        row["bit_sites_um"] = [[[1501.2, 170.64]] * banks_width]
    return raw, S.rows(raw, "p.json", None, _bind_out(tmp, sv=sv.replace("u_ist_bb_0", f"u_ist_bb_{k}") if k else sv), seats=MEASURED)[0]


def _beyond(rr):
    return [r for r in rr if r.get("gate_fail")]


def test_source_station_beyond_the_row_is_a_named_row_not_an_exception(tmp_path, monkeypatch):
    _gate(monkeypatch, False)
    raw, rr = _beyond_rows(tmp_path, k=5)                                                              # row bus:bb has 1 station; the source says _5
    b = _beyond(rr)
    assert len(b) == 1 and b[0]["status"] == "UNKNOWN" and b[0]["index"] == 5 and b[0]["width"] == 1
    assert "u_ist_bb_5" in b[0]["why"] and "SOURCE-BEYOND-BANKS" in b[0]["why"]
    ln = [x for x in S.findings(raw, "p.json", None, _bind_out(tmp_path / "w", sv=_plan_station_source(1)[1].replace("u_ist_bb_0", "u_ist_bb_5")), seats=MEASURED)
          if "SOURCE-BEYOND-BANKS" in x]
    assert len(ln) == 1 and ln[0].startswith("WARN ADV-STN-SRC-HOP kv3_pv_v6e: UNKNOWN") and "index 5, width 1" in ln[0] and "station u_ist_" in ln[0]


def test_source_bit_beyond_the_bank_width_is_a_named_row(tmp_path):
    _raw, rr = _beyond_rows(tmp_path, banks_width=100)                                                 # source bits 0..255, bank holds 100 sites
    b = _beyond(rr)
    assert len(b) == 1 and b[0]["index"] == 100 and b[0]["width"] == 100 and "bit 100 (156 bit(s) from 100)" in b[0]["why"]
    _raw, ok = _beyond_rows(tmp_path / "ok", banks_width=257)
    assert not _beyond(ok)                                                                             # a bank that holds every bit: no row


def test_source_beyond_banks_fails_under_the_gate_and_is_never_cut(tmp_path, monkeypatch):
    _gate(monkeypatch, True)
    raw, sv = _plan_station_source(1)
    sv = sv.replace("u_ist_bb_0", "u_ist_bb_5")
    lines = S.findings(raw, "p.json", None, _bind_out(tmp_path, sv=sv), seats=MEASURED, max_lines=1)    # a tiny cap must not drop a FAIL
    f = [x for x in lines if "SOURCE-BEYOND-BANKS" in x]
    assert len(f) == 1 and f[0].startswith("FAIL ADV-STN-SRC-HOP ") and "index 5, width 1" in f[0]


# ----------------------------------------------------------------------------------------------- PV-DISAGREE is whitespace-only
def _pv_pair(tmp, edit):
    sv = (FX / "kv3_pv_v6e_part.sv").read_text()
    bo = _bind_out(tmp, with_sv=False)
    Path(bo, "rtl", "kv3_pv_v6e_part__pv1.sv").write_text(sv)
    Path(bo, "rtl", "kv3_pv_v6e_part__pv2.sv").write_text(edit(sv))
    rr, _ = S.rows(_plan(), "p.json", None, bo, seats=MEASURED)
    return rr, [r for r in rr if "PV-DISAGREE" in r.get("why", "")]


def test_pv_disagree_ignores_whitespace_only_differences(tmp_path):
    base, _ = _pv_pair(tmp_path / "base", lambda sv: sv)
    rr, d = _pv_pair(tmp_path / "ws", lambda sv: sv.replace("#(.W(768))", "#( .W( 768 ) )").replace("q[127:0], i_astk", "q[127:0] ,\n      i_astk"))
    assert S._declared_w("ot_dp_st #( .W( 768 ) ) u_x (", "u_x") == 768
    assert not d and len(rr) == len(base)                                                              # no line, same rows


def test_pv_disagree_reports_real_differences(tmp_path):
    for name, edit in (("w", lambda sv: sv.replace("#(.W(768))", "#(.W(770))")), ("d", lambda sv: sv.replace("q[127:0], i_astk", "q[126:0], i_astk", 1)),
                       ("punct", lambda sv: sv.replace("q[127:0], i_astk", "q[127:0] | i_astk", 1)),                  # only punctuation differs: not cosmetic
                       ("w_spaced", lambda sv: sv.replace("#(.W(768))", "#( .W( 770 ) )"))):
        _rr, d = _pv_pair(tmp_path / name, edit)
        assert len(d) == 1, name


# ----------------------------------------------------------------------------------------------- post-bind call
def test_postbind_gate_is_on_by_default_and_a_flag_is_an_error(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_GATE", raising=False)
    bo = _bind_out(tmp_path)
    info = S.postbind(_plan(), "p.json", bo)
    assert info["gate"] and info["verdict"] == "FAIL" and info["n_fail"] >= 1 and info["errors"]
    assert all(e.startswith("ADV_STN_SRC_HOP kv3_pv_v6e") or e.startswith("ADV_STN_SRC_HOP ") for e in info["errors"])
    assert os.environ.get("OT_ADV_STN_SRC_HOP_GATE") is None                                           # the gate env is restored
    rec = json.loads((Path(bo) / "adv_stn_src_hop.json").read_text())
    assert rec["verdict"] == "FAIL" and rec["lines"] == info["lines"] and rec["mode"] == "gate"
    assert any(x.startswith("FAIL ADV-STN-SRC-HOP kv3_pv_v6e:") and "FLAG" in x for x in info["lines"])


def test_postbind_clean_plan_passes_and_unseated_stays_warn(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    info = S.postbind(_seat_all_at(100.0), "p.json", _bind_out(tmp_path))
    assert info["verdict"] == "PASS" and not info["errors"] and info["n_fail"] == 0
    un = S.postbind(_plan(relay_sites={}), "p.json", _bind_out(tmp_path / "u"))                       # nothing seated: UNKNOWN, not clean, not a FAIL
    assert un["verdict"] == "PASS" and any("UNSEATED" in x for x in un["lines"])


def test_postbind_warn_is_the_logged_opt_out(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "warn")
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_GATE", "1")                                                 # an explicit post-bind opt-out wins over the CLI gate env
    info = S.postbind(_plan(), "p.json", _bind_out(tmp_path))
    assert not info["gate"] and info["verdict"] == "ADVISORY" and info["errors"] == [] and info["n_fail"] == 0
    assert any(x.startswith("WARN ") and "FLAG" in x for x in info["lines"]) and not any(x.startswith("FAIL ") for x in info["lines"])
    assert os.environ["OT_ADV_STN_SRC_HOP_GATE"] == "1"
    assert json.loads((Path(tmp_path) / "bind_out" / "adv_stn_src_hop.json").read_text())["mode"] == "warn"


def test_postbind_off_does_not_run_and_says_so(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "off")
    info = S.postbind(_plan(), "p.json", _bind_out(tmp_path))
    assert info["verdict"] == "OFF" and not info["errors"] and len(info["lines"]) == 1 and "OFF" in info["lines"][0]


def test_postbind_failed_run_is_an_error_under_the_gate_never_a_raise(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    monkeypatch.setattr(S, "rows", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("boom")))
    info = S.postbind(_plan(), "p.json", _bind_out(tmp_path))
    assert info["verdict"] == "FAIL" and any("not checked: RuntimeError" in e for e in info["errors"])


# ----------------------------------------------------------------------------------------------- review follow-up (#258)
def test_declared_w_reads_every_spelling_of_the_parameter():
    for spelled in ("#(.W(768))", "#( .W( 768 ) )", "#(. W (768))", "#(.R(1), .W(768))", "#(.W(32'd768))", "#(.R(2), .W(768), .X(2))"):
        assert S._declared_w(f"ot_dp_st {spelled} u_x (", "u_x") == 768, spelled
    assert S._declared_w("ot_dp_st u_x (", "u_x") is None and S._declared_w("ot_dp_st #(.R(1)) u_x (", "u_x") is None


def test_pv_disagree_sees_a_w_difference_after_another_parameter(tmp_path):
    _rr, d = _pv_pair(tmp_path, lambda sv: sv.replace("#(.W(768))", "#(.R(1), .W(770))"))
    assert len(d) == 1


def test_a_bank_that_is_not_a_list_is_a_named_row_not_a_whole_run_failure(tmp_path, monkeypatch):
    _gate(monkeypatch, True)
    row = _banked(lambda i: (1501.2, 170.64))
    row["bit_sites_um"][0] = None
    lines = S.findings(_plan_with_row(row), "p.json", None, _bind_out(tmp_path), seats=MEASURED)
    assert not any("TypeError" in x for x in lines)
    assert any("bit_sites_um has a bank that is not a list" in x for x in lines)
    raw, sv = _plan_station_source(1)                                                              # as a SOURCE station's bank: the named FAIL row
    [r for r in raw["partition_types"][TYPE]["internal_stations"] if r["conn"] == "bus:bb"][0]["bit_sites_um"] = [None]
    lines = S.findings(raw, "p.json", None, _bind_out(tmp_path / "s", sv=sv), seats=MEASURED)
    assert any(x.startswith("FAIL ") and "SOURCE-BEYOND-BANKS" in x and "width 0" in x for x in lines) and not any("TypeError" in x for x in lines)


def test_beyond_banks_warn_lines_are_capped_in_advisory_mode_only(monkeypatch):
    rows_ = [dict(type=TYPE, kind="UNKNOWN-STATION", status="UNKNOWN", conn="bus:bb", src=f"u_ist_bb_{k} <- u_ist_bb_9", bits=1, hop_um=None, plan_hop_um=None,
                  stations=0, over_ps=0, gate_fail=True, index=9, width=1, why="SOURCE-BEYOND-BANKS: x") for k in range(30)]
    monkeypatch.setattr(S, "rows", lambda *a, **k: (rows_, dict(types=1, bound=1, stations=1, bind_out="x", reach=405.0, seats_file=None, seats_error=None, plan_rows=1)))
    _gate(monkeypatch, False)
    capped = [x for x in S.findings(_plan(), "p.json", None, "x", max_lines=5) if "SOURCE-BEYOND-BANKS" in x or "more SOURCE" in x]
    assert len(capped) == 6 and "+25 more" in capped[-1] and all(x.startswith("WARN ") for x in capped)
    _gate(monkeypatch, True)
    assert sum(x.startswith("FAIL ") and "SOURCE-BEYOND-BANKS" in x for x in S.findings(_plan(), "p.json", None, "x", max_lines=5)) == 30


def test_postbind_warn_names_the_env_and_off_names_the_env(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "warn")
    w = S.postbind(_plan(), "p.json", _bind_out(tmp_path))
    assert w["lines"][0].startswith("WARN ADV-STN-SRC-HOP post-bind gate OPT-OUT (OT_ADV_STN_SRC_HOP_POSTBIND=warn)")
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "off")
    assert "OT_ADV_STN_SRC_HOP_POSTBIND=off" in S.postbind(_plan(), "p.json", _bind_out(tmp_path / "o"))["lines"][0]


def test_postbind_sets_the_receipt_and_does_not_touch_the_process_env(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_GATE", "0")
    bo = _bind_out(tmp_path)
    seen = []
    real = S.findings
    monkeypatch.setattr(S, "findings", lambda *a, **k: seen.append((S.gate_on(), os.environ["OT_ADV_STN_SRC_HOP_GATE"])) or real(*a, **k))
    info = S.postbind(_plan(), "p.json", bo)
    assert info["receipt"] == os.path.join(bo, "adv_stn_src_hop.json") and seen == [(True, "0")]      # gate on by the contextvar; the env stays "0"
    assert S.gate_on() is False


def test_postbind_is_time_capped_and_a_timeout_fails_under_the_gate(tmp_path, monkeypatch):
    import time as _t
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND_TIMEOUT_S", "0.2")
    monkeypatch.setattr(S, "findings", lambda *a, **k: _t.sleep(3) or [])
    t0 = _t.time()
    info = S.postbind(_plan(), "p.json", _bind_out(tmp_path))
    assert _t.time() - t0 < 2.5 and info["verdict"] == "FAIL" and any("TIMED OUT after 0.2 s" in e for e in info["errors"])
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "warn")
    info = S.postbind(_plan(), "p.json", _bind_out(tmp_path / "w"))
    assert info["verdict"] == "ADVISORY" and not info["errors"] and any("TIMED OUT" in x for x in info["lines"])


def test_postbind_errors_name_their_type_so_bind_can_refuse_only_that_type(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    info = S.postbind(_plan(), "p.json", _bind_out(tmp_path))
    assert info["errors"] and all(e.startswith(f"ADV_STN_SRC_HOP {TYPE}: ") for e in info["errors"])


def test_postbind_uses_the_bind_types_without_a_report_file(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    bo = _bind_out(tmp_path)
    os.remove(os.path.join(bo, "bind_report.json"))                                                   # the bind has not written it yet
    info = S.postbind(_plan(), "p.json", bo, bind_types={TYPE: {"module": "kv3_pv_v6e_part"}})
    assert info["verdict"] == "FAIL" and info["n_fail"] >= 1 and not any("no strict bind out" in x for x in info["lines"])
    info = S.postbind(_plan(), "p.json", bo)                                                          # without the types: no bind out is found -> FAIL, never a silent PASS
    assert info["verdict"] == "FAIL" and any("no strict bind out" in x for x in info["lines"])


def test_postbind_skip_reasons():
    assert S.postbind_skip(True, False, False) is None
    assert "--strict" in S.postbind_skip(False, False, False)
    assert "already has errors" in S.postbind_skip(True, True, False)
    assert "scoped" in S.postbind_skip(True, False, True) and "NOT checked" in S.postbind_skip(True, False, True)


# ----------------------------------------------------------------------------------------------- re-review (#258): S5 / N6 / N8
def test_declared_ws_reads_a_file_once_and_matches_the_per_name_answer():
    text = "".join(f"ot_dp_st #(.W({100 + k})) u_a{k} (.d(x));\n" for k in range(50)) + "ot_dp_st #(.R(1)) u_nowidth (.d(x));\nfoo #(.W( 7 )) \\u_esc (.d(y));\n"
    S._declared_ws.cache_clear()
    assert S._declared_w(text, "u_a3") == 103 and S._declared_w(text, "u_nowidth") is None and S._declared_w(text, "u_esc") == 7 and S._declared_w(text, "\\u_esc") == 7
    assert S._declared_ws.cache_info().misses == 1 and S._declared_ws.cache_info().hits >= 3         # ONE pass over the file, then lookups


def test_declared_w_runtime_is_linear_in_stations_not_in_stations_times_file():
    import time as _t
    S._declared_ws.cache_clear()
    text = "".join(f"    ot_dp_st #(.W({100 + k % 50})) u_ist_b{k}_0 (.clk(clk), .d({{a[{k}:0], b[3:0]}}), .q(q{k}));\n" for k in range(6000))
    t0 = _t.time()
    for k in range(6000):
        assert S._declared_w(text, f"u_ist_b{k}_0") == 100 + k % 50
    assert _t.time() - t0 < 2.0                                                                        # a whole-file regex per station is far slower at this size


@pytest.mark.parametrize("bad", ["0", "-5", "inf", "nan", "abc", "-inf"])
def test_invalid_timeout_value_falls_back_with_a_line_naming_env_and_value(tmp_path, monkeypatch, bad):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND_TIMEOUT_S", bad)
    assert S._timeout_s()[0] == 120.0
    info = S.postbind(_seat_all_at(100.0), "p.json", _bind_out(tmp_path))
    first = info["lines"][0]
    assert first.startswith("WARN ") and "OT_ADV_STN_SRC_HOP_POSTBIND_TIMEOUT_S=" + repr(bad) in first and "default 120 s" in first
    assert info["verdict"] == "PASS" and not info["errors"]                                           # a bad cap value never fails a bind by itself


def test_valid_and_unset_timeout_have_no_note(monkeypatch):
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_POSTBIND_TIMEOUT_S", raising=False)
    assert S._timeout_s() == (120.0, None)
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND_TIMEOUT_S", "7.5")
    assert S._timeout_s() == (7.5, None)


def test_unwritable_receipt_is_a_bind_error_under_the_gate(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    bo = _bind_out(tmp_path)
    os.mkdir(os.path.join(bo, "adv_stn_src_hop.json"))                                                 # a directory where the receipt goes
    info = S.postbind(_seat_all_at(100.0), "p.json", bo)
    assert info["verdict"] == "FAIL" and info["receipt"] is None and any(e.startswith("ADV_STN_SRC_HOP receipt not written") for e in info["errors"])
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "warn")
    w = S.postbind(_seat_all_at(100.0), "p.json", bo)
    assert w["verdict"] == "ADVISORY" and not w["errors"] and any("receipt not written" in x for x in w["lines"])


def test_bind_types_win_over_a_stale_bind_report_in_a_reused_out(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    bo = _bind_out(tmp_path)
    Path(bo, "bind_report.json").write_text(json.dumps({"die": "kv", "types": {TYPE: {"module": "a_module_of_the_previous_bind"}}}))
    stale = S.postbind(_plan(), "p.json", bo)                                                          # report only: the stale module is not on disk
    assert any("UNKNOWN" in x and "is missing" in x for x in stale["lines"]) and stale["n_fail"] == 0
    fresh = S.postbind(_plan(), "p.json", bo, bind_types={TYPE: {"module": "kv3_pv_v6e_part"}})         # this bind's own types: judged
    assert fresh["verdict"] == "FAIL" and not any("is missing" in x for x in fresh["lines"])


# ----------------------------------------------------------------------------------------------- COORD: the post-bind default is ADVISORY
def test_postbind_default_unset_env_refuses_nothing_even_with_flag_rows(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_POSTBIND", raising=False)
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_GATE", raising=False)
    info = S.postbind(_plan(), "p.json", _bind_out(tmp_path))                                           # _plan(): real FLAG rows (the v6e 2,297 um miss)
    assert info["mode"] == "warn" and info["gate"] is False and info["verdict"] == "ADVISORY"
    assert info["errors"] == [] and info["n_fail"] == 0
    assert any(x.startswith("WARN ") and "FLAG" in x for x in info["lines"]) and not any(x.startswith("FAIL ") for x in info["lines"])
    assert "ADVISORY by default" in info["lines"][0] and "OT_ADV_STN_SRC_HOP_POSTBIND=gate" in info["lines"][0]
    assert json.loads(Path(info["receipt"]).read_text())["verdict"] == "ADVISORY"                       # findings are in the receipt


def test_postbind_gate_is_an_explicit_opt_in_and_unknown_values_are_advisory(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")
    assert S.postbind(_plan(), "p.json", _bind_out(tmp_path))["verdict"] == "FAIL"
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", " GATE ")                                         # case / space insensitive
    assert S.postbind(_plan(), "p.json", _bind_out(tmp_path / "b"))["verdict"] == "FAIL"
    for bad in ("1", "on", "true", "refuse"):
        monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", bad)
        info = S.postbind(_plan(), "p.json", _bind_out(tmp_path / ("x" + bad)))
        assert info["verdict"] == "ADVISORY" and not info["errors"] and f"OT_ADV_STN_SRC_HOP_POSTBIND={bad!r} is not gate / warn / off" in info["lines"][0]
