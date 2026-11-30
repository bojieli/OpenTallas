"""unit tests for landface.py (LANDFACE, QC-R3-STREET 11-29): cbn_q00 landing pile rule on synthetic plans."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landface as LF  # noqa: E402
import row_gate  # noqa: E402

PAD = "    ot_dp_dly #(.W(1), .D({d})) u_pd{d}_{bus}_{j} (.clk(clk), .d({bus}_q[{j}]), .q(pd{d}_{bus}_{j}));  // landing pad: as-built relative timing\n"
TAIL = ("    ot_dp_dly #(.W(1), .D(3)) u_pd3_{bus}_{j}_t_1_9 (.clk(clk), .d({bus}_q[{j}]), .q(x{j}));  "
        "// landing pad tail copy for core t_1: pipe tail, as-built relative timing\n")


def rtl(bus="na_i00", d=12, bits=8, tail=False):
    s = "module m (input clk);\n" + "".join(PAD.format(d=d, bus=bus, j=j) for j in range(bits))
    if tail:
        s += "".join(TAIL.format(bus=bus, j=j) for j in range(bits))
    return s + "endmodule\n"


def a0_pins(ppum=5.1, n=100, y0=768.68):
    """W-face window n_a of a core at x 103.68: n pins at ppum pins/um from y0 (core frame: x = 0)"""
    return [("n_a", 103.68, y0 + k / ppum) for k in range(n)] + [("n_b", 103.68, 900.0 + k / ppum) for k in range(n)]


def plan(lockup=True, foreign=None, own=None):
    t = dict(module="cbn_q00__x", outline_um=[1235.52, 2566.08],
             hard_cores=[dict(inst="u_t00", origin_um=[103.68, 69.12], outline_um=[457.92, 1157.76], orient="R0", pins_file="p.json")],
             internal_stations=[dict(conn="bus:na_i00", bits=8, capture="u_t00.n_a", launch="face flop",
                                     from_um=[138.92, 2566.08], to_um=[103.776, 827.559], regs_um=[[43.2, 1166.4]]),
                                dict(conn="bus:y_o00", bits=8, capture="face flop", launch="u_t00.n_y",
                                     from_um=[103.776, 1129.99], to_um=[56.96, 0.0], regs_um=[[43.2, 777.6]])],
             relay_sites={"u_lpad_na_i00.q[0]": [47.2, 1403.8]})
    if foreign:
        t["relay_sites"].update(foreign)
    if own:
        t["relay_sites"].update(own)
    b = dict(r_dly_spread=["cbn_"], r_dly_lockup={"cbn_": {}} if lockup else {})
    return dict(budgets=b, partition_types={"cbn_q00__x": t})


@pytest.fixture(autouse=True)
def pins(monkeypatch):
    state = dict(p=a0_pins())
    monkeypatch.setattr(LF.RS, "core_pins", lambda h, die_dir, repo: list(state["p"]))
    return state


def F(raw, txt, tn="cbn_q00__x"):
    return LF.findings(raw, tn, raw["partition_types"][tn], txt, Path("."), Path("."))


def test_pad_lines_skip_tail_copies():
    p = LF.pad_lines(rtl(d=12, bits=4, tail=True))
    assert list(p) == ["na_i00"] and len(p["na_i00"]) == 4 and {d for _n, d in p["na_i00"]} == {12}


def test_end_stages_follow_kit_dly_lockup():
    assert LF.end_stages(12, {}) == 6                       # seg 8: 6 + 6, the measured sg1 bank
    assert LF.end_stages(11, {}) == 5                       # cldbcda913 pd11: 6 + 5
    assert LF.end_stages(12, {"pad_min_stations": 12}) == 1
    assert LF.end_stages(12, {"seg": 8, "pad_min_stations": 4}) == 3
    assert LF.end_stages(5, {}) == 1                        # unsplit line (one segment, no latch): per-stage spread
    assert LF.end_stages(8, {}) == 1                        # cbn_q01 nb_i12 pd8 under seg 8


def test_cbn_window_is_a_finding_and_fix_leaves_one_bank():
    raw = plan()
    f = F(raw, rtl())
    assert [x["rule"] for x in f] == ["LANDFACE"]
    x = f[0]
    assert (x["bus"], x["pin"], x["face"], x["D"], x["end_stages"], x["end_flops"]) == ("na_i00", "n_a", "W", 12, 6, 48)
    assert x["ppum"] >= LF.DENSE_PPUM
    base = copy.deepcopy(raw)
    log = []
    ops = LF.fix_type(raw, "cbn_q00__x", raw["partition_types"]["cbn_q00__x"], rtl(), Path("."), Path("."), log)
    assert raw["budgets"]["r_dly_lockup"]["cbn_q00__x"]["pad_min_stations"] == 12
    assert raw["budgets"]["r_dly_lockup"]["cbn_"] == {}                    # the family entry is untouched
    assert log[0]["end_stages_before"] == 6 and log[0]["end_stages_after"] == 1
    assert F(raw, rtl()) == []
    n, conf = row_gate.apply_ops(base, ops)                                # replace ops apply on the base plan
    assert n == len(ops) == 1 and not conf and base["budgets"] == raw["budgets"]


def test_family_entry_keys_are_kept():
    raw = plan()
    raw["budgets"]["r_dly_lockup"]["cbn_"] = {"seg": 8, "r2r_margin_ps": 20}
    LF.fix_type(raw, "cbn_q00__x", raw["partition_types"]["cbn_q00__x"], rtl(), Path("."), Path("."), [])
    e = raw["budgets"]["r_dly_lockup"]["cbn_q00__x"]
    assert e["seg"] == 8 and e["r2r_margin_ps"] == 20 and e["pad_min_stations"] == 12


def test_control_without_pad_chain_has_no_finding():
    """cbf_q00__cl1b5a6458 / cbn_q00__cl622f65d2: same core and windows, no u_pd line in the bound RTL"""
    raw = plan()
    assert F(raw, "module m (input clk);\nendmodule\n") == []
    assert F(raw, None) == []


def test_no_lockup_form_or_sparse_window_is_not_a_finding(pins):
    assert F(plan(lockup=False), rtl()) == []           # unsplit line: dly_spread spreads one stage per site
    pins["p"] = a0_pins(ppum=1.0)
    assert F(plan(), rtl()) == []


def test_one_stage_pad_and_unsplit_line_are_not_findings():
    assert F(plan(), rtl(d=1)) == [] and F(plan(), rtl(d=8)) == []


def test_two_entries_on_one_window_report_a_foreign_site_once():
    raw = plan(foreign={"u_lpad_y_o00.q[0]": [95.0, 775.0]})
    t = raw["partition_types"]["cbn_q00__x"]
    t["internal_stations"].append(dict(t["internal_stations"][0], conn="bus:na_i01"))
    assert [x["rule"] for x in F(raw, rtl())].count("LANDFACE-FOREIGN") == 1


def test_foreign_site_in_the_landing_zone_moves_out():
    raw = plan(foreign={"u_lpad_y_o00.q[0]": [95.0, 775.0], "u_lpad_y_o00.q[1]": [60.0, 775.0],
                        "u_d16_u_t_1_3_n_y_sg1.q[0]": [95.0, 776.0]},
               own={"u_pd12_na_i00_3.q": [100.0, 776.0], "u_lpad_na_i00.r[3][0]": [100.0, 777.0]})
    f = [x for x in F(raw, rtl()) if x["rule"] == "LANDFACE-FOREIGN"]
    # own-bus sites, x 60 (43 um deep) and an unattributed link pipe u_d<N>_ are not foreign
    assert [x["where"] for x in f] == ["relay_sites/u_lpad_y_o00.q[0]"]
    t = raw["partition_types"]["cbn_q00__x"]
    ops = LF.fix_type(raw, "cbn_q00__x", t, rtl(), Path("."), Path("."), [])
    assert t["relay_sites"]["u_lpad_y_o00.q[0]"] == [round(103.68 - LF.LANDING_DEPTH_UM - LF.SITE_UM, 4), 775.0]
    assert any(o["path"].endswith("u_lpad_y_o00.q[0]") for o in ops)
    assert [x for x in F(raw, rtl()) if x["rule"] == "LANDFACE-FOREIGN"] == []


def test_foreign_station_reg_in_the_zone_moves_out():
    raw = plan()
    t = raw["partition_types"]["cbn_q00__x"]
    t["internal_stations"][1]["regs_um"] = [[90.0, 777.6]]
    f = [x for x in F(raw, rtl()) if x["rule"] == "LANDFACE-FOREIGN"]
    assert [x["where"] for x in f] == ["internal_stations/1/regs_um/0"]
    LF.fix_type(raw, "cbn_q00__x", t, rtl(), Path("."), Path("."), [])
    assert t["internal_stations"][1]["regs_um"][0][0] < 103.68 - LF.LANDING_DEPTH_UM


def test_cli_check_and_fix(tmp_path):
    raw = plan()
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "cbn_q00__x.sv").write_text(rtl())
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(raw))
    assert LF.main(["check", str(p), "--bound-rtl", str(tmp_path / "rtl"), "--out", str(tmp_path / "c.json")]) == 0
    c = json.loads((tmp_path / "c.json").read_text())
    assert [x["rule"] for x in c["types"]["cbn_q00__x"]] == ["LANDFACE"]
    assert LF.main(["fix", str(p), "--bound-rtl", str(tmp_path / "rtl"), "--types", "cbn_q00__x", "--out-plan", str(tmp_path / "o.json"),
                    "--ops", str(tmp_path / "ops.json"), "--ledger", str(tmp_path / "l.json")]) == 0
    o = json.loads((tmp_path / "o.json").read_text())
    assert o["budgets"]["r_dly_lockup"]["cbn_q00__x"]["pad_min_stations"] == 12
    led = json.loads((tmp_path / "l.json").read_text())["cbn_q00__x"]
    assert led["before"] == {"LANDFACE": 1} and led["after"] == {}
    ops = json.loads((tmp_path / "ops.json").read_text())
    assert ops["schema"] == "plan_ops.v1" and len(ops["ops"]) == 1
    assert LF.main(["check", str(tmp_path / "o.json"), "--bound-rtl", str(tmp_path / "rtl"), "--out", str(tmp_path / "c2.json")]) == 0
    assert json.loads((tmp_path / "c2.json").read_text())["types"] == {}


def test_missing_rtl_is_reported(tmp_path):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(plan()))
    (tmp_path / "rtl").mkdir()
    assert LF.main(["check", str(p), "--bound-rtl", str(tmp_path / "rtl"), "--out", str(tmp_path / "c.json")]) == 0
    assert [x["rule"] for x in json.loads((tmp_path / "c.json").read_text())["types"]["cbn_q00__x"]] == ["LANDFACE-NO-RTL"]


def test_rtl_lookup_prefers_the_per_type_copy(tmp_path):
    (tmp_path / "m.sv").write_text("A")
    (tmp_path / "m__t1.sv").write_text("B")
    assert LF._rtl(tmp_path, "t1", dict(module="m")) == "B" and LF._rtl(tmp_path, "t2", dict(module="m")) == "A"
    assert LF._rtl(tmp_path, "t3", dict(module="zz")) is None


def test_budget_entry_passes_the_plan_schema():
    import schema as S
    raw = plan()
    raw["budgets"]["r_dly_lockup"]["cbn_"] = {"seg": 8}
    LF.fix_type(raw, "cbn_q00__x", raw["partition_types"]["cbn_q00__x"], rtl(), Path("."), Path("."), [])
    props = S.SCHEMA["properties"]["budgets"]["properties"]["r_dly_lockup"]["additionalProperties"]["properties"]
    assert set(raw["budgets"]["r_dly_lockup"]["cbn_q00__x"]) <= set(props)


def test_street_lanes_fix_runs_landface_on_its_types(tmp_path, monkeypatch):
    import street_lanes as SL
    raw = plan()
    raw["partition_types"]["cbn_q00__y"] = copy.deepcopy(raw["partition_types"]["cbn_q00__x"])
    (tmp_path / "rtl").mkdir()
    for tn in ("cbn_q00__x", "cbn_q00__y"):
        (tmp_path / "rtl" / f"{tn}.sv").write_text(rtl(d=12 if tn.endswith("x") else 11))
    for tn in raw["partition_types"]:
        raw["partition_types"][tn]["module"] = tn
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(raw))
    monkeypatch.setattr(SL, "findings", lambda P, tn, t=None: [])
    for nm in ("destack", "fix_ft"):
        monkeypatch.setattr(SL, nm, lambda *x, **k: None)

    class _P:                                             # schema.Plan stand-in: the street part is stubbed
        def __init__(self, r):
            self.types = r["partition_types"]
    monkeypatch.setattr(SL, "load", lambda path: (json.loads(Path(path).read_text()),) * 1 + (_P(json.loads(Path(path).read_text())),))
    assert SL.main(["fix", str(p), "--types", "cbn_q00__x,cbn_q00__y", "--out-plan", str(tmp_path / "o.json"), "--ops", str(tmp_path / "ops.json"),
                    "--landface", "--bound-rtl", str(tmp_path / "rtl")]) == 0
    o = json.loads((tmp_path / "o.json").read_text())
    lk = o["budgets"]["r_dly_lockup"]
    assert lk["cbn_q00__x"]["pad_min_stations"] == 12 and lk["cbn_q00__y"]["pad_min_stations"] == 11
    ops = json.loads((tmp_path / "ops.json").read_text())["ops"]
    bud = [x for x in ops if x["path"] == "/budgets/r_dly_lockup"]
    assert len(bud) == 1 and bud[0]["old"] == raw["budgets"]["r_dly_lockup"] and bud[0]["value"] == lk
