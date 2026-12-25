"""unit tests for landface.py (LANDFACE, QC-R3-STREET 11-29): cbn_q00 landing pile rule on synthetic plans + kit_dly_lockup."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_dly_lockup as DLK  # noqa: E402
import landface as LF  # noqa: E402
import row_gate  # noqa: E402

PAD = "    ot_dp_dly #(.W(1), .D({d})) u_pd{d}_{bus}_{j} (.clk(clk), .d({bus}_q[{j}]), .q(pd{d}_{bus}_{j}));  // landing pad: as-built relative timing\n"
TAIL = ("    ot_dp_dly #(.W(1), .D(3)) u_pd3_{bus}_{j}_t_1_9 (.clk(clk), .d({bus}_q[{j}]), .q(x{j}));  "
        "// landing pad tail copy for core t_1: pipe tail, as-built relative timing\n")
READER = "u_pc_nk_u_t_0_0_n_a"


def rtl(bus="na_i00", d=12, bits=8, tail=False, reader=True):
    s = (f"module m (input clk, input [{bits - 1}:0] {bus}_q, output [{bits - 1}:0] y);\n"
         + "".join(PAD.format(d=d, bus=bus, j=j) for j in range(bits)))
    if tail:
        s += "".join(TAIL.format(bus=bus, j=j) for j in range(bits))
    cat = ", ".join(f"pd{d}_{bus}_{j}[0]" for j in reversed(range(bits)))
    if reader:
        s += f"    ot_dp_dly #(.W({bits}), .D(1)) {READER} (.clk(clk), .d({{{cat}}}), .q(y));\n"
    else:
        s += f"    assign y = {{{cat}}};\n"
    return s + "endmodule\n"


def a0_pins(ppum=5.1, n=100, y0=768.68):
    """W-face windows of a core at x 103.68: n pins at ppum pins/um (type frame)"""
    return [("n_a", 103.68, y0 + k / ppum) for k in range(n)] + [("n_b", 103.68, 900.0 + k / ppum) for k in range(n)]


def plan(lockup=True, seg=None):
    t = dict(module="cbn_q00__x", outline_um=[1235.52, 2566.08],
             hard_cores=[dict(inst="u_t00", origin_um=[103.68, 69.12], outline_um=[457.92, 1157.76], orient="R0", pins_file="p.json")],
             internal_stations=[dict(conn="bus:na_i00", bits=8, capture="u_t00.n_a", launch="face flop",
                                     from_um=[138.92, 2566.08], to_um=[103.776, 827.559], regs_um=[[43.2, 1166.4]]),
                                dict(conn="bus:y_o00", bits=8, capture="face flop", launch="u_t00.n_y",
                                     from_um=[103.776, 1129.99], to_um=[56.96, 0.0], regs_um=[[43.2, 777.6]])],
             relay_sites={"u_lpad_na_i00.q[0]": [47.2, 1403.8]})
    fam = {} if seg is None else {"seg": seg}
    b = dict(r_dly_spread=["cbn_"], r_dly_lockup={"cbn_": fam, "cbf_": {}} if lockup else {})
    return dict(budgets=b, partition_types={"cbn_q00__x": t})


@pytest.fixture(autouse=True)
def pins(monkeypatch):
    state = dict(p=a0_pins())
    monkeypatch.setattr(LF.RS, "core_pins", lambda h, die_dir, repo: list(state["p"]))
    return state


def F(raw, txt, tn="cbn_q00__x"):
    return LF.findings(raw, tn, raw["partition_types"][tn], txt, Path("."), Path("."))


def fix(raw, txt, tn="cbn_q00__x", log=None):
    return LF.fix_type(raw, tn, raw["partition_types"][tn], txt, Path("."), Path("."), [] if log is None else log)


def test_pad_lines_find_the_reader_and_skip_tail_copies():
    p = LF.pad_lines(rtl(d=12, bits=4, tail=True))
    assert list(p) == ["na_i00"] and len(p["na_i00"]) == 4
    assert {(d, r) for _n, d, r in p["na_i00"]} == {(12, READER)}
    assert {r for _n, _d, r in LF.pad_lines(rtl(reader=False))["na_i00"]} == {None}


def test_segments_follow_kit_dly_lockup():
    assert LF.segments("x", 12, {}) == [6, 6]
    assert LF.segments("x", 11, {}) == [6, 5]
    assert LF.segments("x", 8, {}) == [8]
    assert LF.segments("x", 12, {"pad_min_stations": 4}) == [3, 3, 3, 3]
    assert LF.segments("x", 12, {"inst_seg": {"x": 4}}) == [4, 4, 4] and LF.segments("y", 12, {"inst_seg": {"x": 4}}) == [6, 6]


def test_cbn_window_is_a_finding_and_the_fix_adds_the_out_latch():
    raw = plan()
    f = F(raw, rtl())
    assert [x["rule"] for x in f] == ["LANDFACE"]
    x = f[0]
    assert (x["bus"], x["pin"], x["face"], x["D"], x["end_stages"], x["end_flops"], x["readers"]) == \
        ("na_i00", "n_a", "W", 12, 6, 48, [READER])
    base = copy.deepcopy(raw)
    log = []
    ops = fix(raw, rtl(), log=log)
    assert raw["budgets"]["r_dly_lockup"] == {"cbn_": {"out_latch_re": READER}, "cbf_": {}}     # family entry, no type key
    assert log[0]["latches_added"] == 8 and F(raw, rtl()) == []
    assert [o["path"] for o in ops] == ["/budgets/r_dly_lockup/cbn_"]
    n, conf = row_gate.apply_ops(base, ops)
    assert n == 1 and not conf and base["budgets"] == raw["budgets"]


def test_fix_keeps_family_keys_and_existing_readers():
    raw = plan(seg=8)
    raw["budgets"]["r_dly_lockup"]["cbn_"]["out_latch_re"] = "u_pc_nk_u_t_9_9_n_b"
    fix(raw, rtl())
    e = raw["budgets"]["r_dly_lockup"]["cbn_"]
    assert e["seg"] == 8 and e["out_latch_re"] == f"(?:u_pc_nk_u_t_9_9_n_b)|{READER}"
    raw = plan()
    raw["budgets"]["r_dly_lockup"]["cbn_"]["out_latch_re"] = "u_pc_nk_u_t_(0_0_n_a|9_9_n_b)"
    assert F(raw, rtl()) == [] and fix(raw, rtl()) == []                                     # already covered: no op


def test_kit_round_trip_moves_the_last_segment_off_the_anchor():
    """kit_dly_lockup with the fixed plan's key: one u_fl_<pad>_o latch per line, the stage count unchanged"""
    raw = plan()
    fix(raw, rtl())
    import gen_phys
    cfg = gen_phys.dly_lockup_cfg(raw["budgets"], "cbn_q00__x")
    assert cfg["core_re"] == READER
    before = DLK.apply(rtl(), seg=8)
    after = DLK.apply(rtl(), seg=8, core_re=cfg["core_re"])
    kinds = lambda lat: sorted({x["kind"] for x in lat})                                        # noqa: E731
    assert kinds(before[1]) == ["seg"] and kinds(after[1]) == ["out", "seg"]
    assert len(after[1]) == 2 * len(before[1]) == 16
    assert before[2]["stages"] == after[2]["stages"]


def test_control_and_non_findings(pins):
    raw = plan()
    assert F(raw, "module m (input clk);\nendmodule\n") == [] and F(raw, None) == []        # cbf control: no u_pd line
    assert F(raw, rtl(d=8)) == []                                                            # one segment, no hop latch
    assert F(raw, rtl(reader=False)) == []                                                   # no anchored reader
    assert F(plan(lockup=False), rtl()) == []                                                # no lockup form
    pins["p"] = a0_pins(ppum=1.0)
    assert F(plan(), rtl()) == []                                                            # sparse window


def test_missing_pins_are_reported(pins):
    pins["p"] = []
    assert [x["rule"] for x in F(plan(), rtl())] == ["LANDFACE-NO-PINS"]


def test_cli_check_and_fix(tmp_path):
    raw = plan()
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "cbn_q00__x.sv").write_text(rtl())
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(raw))
    assert LF.main(["check", str(p), "--bound-rtl", str(tmp_path / "rtl"), "--out", str(tmp_path / "c.json")]) == 0
    assert [x["rule"] for x in json.loads((tmp_path / "c.json").read_text())["types"]["cbn_q00__x"]] == ["LANDFACE"]
    assert LF.main(["fix", str(p), "--bound-rtl", str(tmp_path / "rtl"), "--types", "cbn_q00__x", "--out-plan", str(tmp_path / "o.json"),
                    "--ops", str(tmp_path / "ops.json"), "--ledger", str(tmp_path / "l.json")]) == 0
    led = json.loads((tmp_path / "l.json").read_text())["cbn_q00__x"]
    assert led["before"] == {"LANDFACE": 1} and led["after"] == {}
    ops = json.loads((tmp_path / "ops.json").read_text())
    assert ops["schema"] == "plan_ops.v1" and len(ops["ops"]) == 1
    assert LF.main(["check", str(tmp_path / "o.json"), "--bound-rtl", str(tmp_path / "rtl"), "--out", str(tmp_path / "c2.json")]) == 0
    assert json.loads((tmp_path / "c2.json").read_text())["types"] == {}
    with pytest.raises(SystemExit):
        LF.main(["fix", str(p), "--bound-rtl", str(tmp_path / "none"), "--types", "cbn_q00__x", "--out-plan", str(tmp_path / "o2.json"),
                 "--ops", str(tmp_path / "ops2.json")])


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
    fix(raw, rtl())
    props = S.SCHEMA["properties"]["budgets"]["properties"]["r_dly_lockup"]["additionalProperties"]["properties"]
    assert set(raw["budgets"]["r_dly_lockup"]["cbn_"]) <= set(props)


def test_two_types_of_one_family_give_one_op(tmp_path):
    raw = plan()
    raw["partition_types"]["cbn_q00__y"] = copy.deepcopy(raw["partition_types"]["cbn_q00__x"])
    ops = []
    LF.merge_ops(ops, fix(raw, rtl()))
    LF.merge_ops(ops, fix(raw, rtl(d=11), tn="cbn_q00__y"))
    assert len(ops) == 1 and ops[0]["old"] == {} and ops[0]["value"] == {"out_latch_re": READER}


def test_street_lanes_fix_runs_landface_on_its_types(tmp_path, monkeypatch):
    import street_lanes as SL
    raw = plan()
    raw["partition_types"]["cbn_q00__y"] = copy.deepcopy(raw["partition_types"]["cbn_q00__x"])
    (tmp_path / "rtl").mkdir()
    for tn in ("cbn_q00__x", "cbn_q00__y"):
        raw["partition_types"][tn]["module"] = tn
        (tmp_path / "rtl" / f"{tn}.sv").write_text(rtl(d=12 if tn.endswith("x") else 11))
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(raw))
    monkeypatch.setattr(SL, "findings", lambda P, tn, t=None: [])
    for nm in ("destack", "fix_ft"):
        monkeypatch.setattr(SL, nm, lambda *x, **k: None)

    class _P:                                             # schema.Plan stand-in: the street part is stubbed
        def __init__(self, r):
            self.types = r["partition_types"]

    def load(path):
        r = json.loads(Path(path).read_text())
        return r, _P(r)
    monkeypatch.setattr(SL, "load", load)
    assert SL.main(["fix", str(p), "--types", "cbn_q00__x,cbn_q00__y", "--out-plan", str(tmp_path / "o.json"), "--ops", str(tmp_path / "ops.json"),
                    "--landface", "--bound-rtl", str(tmp_path / "rtl")]) == 0
    o = json.loads((tmp_path / "o.json").read_text())
    assert o["budgets"]["r_dly_lockup"]["cbn_"] == {"out_latch_re": READER}
    ops = json.loads((tmp_path / "ops.json").read_text())["ops"]
    assert [x["path"] for x in ops] == ["/budgets/r_dly_lockup/cbn_"] and ops[0]["old"] == {}
    with pytest.raises(SystemExit):
        SL.main(["fix", str(p), "--types", "cbn_q00__x", "--out-plan", str(tmp_path / "o3.json"), "--ops", str(tmp_path / "ops3.json"), "--landface"])
