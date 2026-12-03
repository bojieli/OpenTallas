"""TOOL-LECGUIDE (OWNER 11-29): LEC guidance (Formality SVF / Conformal mapping style) -- records, staged mapping,
latency-shifted pipeline stages and mutant guidance that must be caught.
    python3 -m pytest -q tools/die_plan/test_lec_guidance.py"""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lec  # noqa: E402

_spec = importlib.util.spec_from_file_location("lec_guidance_ut", HERE / "lec_guidance.py")
LG = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(LG)


def _sim_prove(m, *a, **k):
    val, mask = m.simulate(16, seed=12345)
    return {n: ("proved" if lec.lit_val(val, mask, o) == 0 else "differs") for n, o in zip(m.onames, m.outs)}


def _aig(tmp_path, name, nxt, latch_names, inputs=("d",)):
    """raw AIGER with len(inputs) inputs, one latch per name (no ANDs unless given as ('and', a, b) next states)"""
    ni, nl = len(inputs), len(nxt)
    ands, outs = [], []
    var = ni + nl
    for x in nxt:
        if isinstance(x, tuple):              # ('and', lit_a, lit_b)
            var += 1
            a, b = sorted(x[1:], reverse=True)
            ands.append((2 * var, a, b))
            outs.append(2 * var)
        else:
            outs.append(x)
    body = bytearray(f"aig {var} {ni} {nl} 0 {len(ands)}\n".encode() + "".join(f"{o}\n" for o in outs).encode())
    for lhs, a, b in ands:
        for dlt in (lhs - a, a - b):
            while dlt > 0x7F:
                body.append((dlt & 0x7F) | 0x80)
                dlt >>= 7
            body.append(dlt)
    p = tmp_path / (name + ".aig")
    p.write_bytes(bytes(body))
    mp = {"input": {i: [(n, 0)] for i, n in enumerate(inputs)},
          "latch": {i: [(f"u_dut.{n}$_DFF_P_.lecq", 0)] for i, n in enumerate(latch_names)}, "output": {}}
    return lec.read_aig(p), mp


def _rec(kind, **f):
    return dict(schema=lec.GUIDANCE_SCHEMA, kind=kind, step="unit", **f)


def _write(tmp_path, recs, name="lec_guidance.jsonl"):
    p = tmp_path / name
    p.write_text("".join(json.dumps(r) + "\n" for r in recs))
    return p


def _g(tmp_path, recs):
    return lec.compile_guidance(lec.load_guidance([_write(tmp_path, recs)]))


def _grec():
    return {"guidance": dict(errors=[])}


# ------------------------------------------------------------------------------------------------ records
def test_load_validates_and_fails_closed(tmp_path):
    ok = _rec("insert_relay", inst="u_rrl_1", cell="ot_dp_rrelay", d="rst_root_n", q="r1")
    assert lec.load_guidance([_write(tmp_path, [ok])])[0]["_id"] == "lec_guidance.jsonl:1"
    for bad in (dict(ok, cell="ot_dp_st"),                         # not a relay cell
                dict(ok, kind="teleport"),                          # unknown kind
                dict(ok, schema="other.v9"),                        # wrong schema
                dict(ok, step=""),                                  # no producer step
                dict(ok, extra=1),                                  # unknown field
                _rec("insert_relay", inst="g", cell="ot_dp_rgate", d="x", q="y"),            # gate relay without run
                _rec("constant", reg="a", value=2),
                _rec("pipeline_stage_added", bus="b", n=2, stages=[["s1"]], src=["a"])):    # n != len(stages)
        with pytest.raises(lec.LecError):
            lec.load_guidance([_write(tmp_path, [bad], "bad.jsonl")])
    with pytest.raises(lec.LecError):                               # one relay inserted twice, differently
        lec.compile_guidance(lec.load_guidance([_write(tmp_path, [ok, dict(ok, d="other")], "dup.jsonl")]))
    g = lec.compile_guidance(lec.load_guidance([_write(tmp_path, [ok, ok], "same.jsonl")]))   # a re-run's copy
    assert g["records"] == 1 and g["duplicates_dropped"] == 1
    for bad in (_rec("invert", reg="a"),                                         # unsupported (would not map)
                _rec("insert_relay", inst="u_a.u_b", cell="ot_dp_rrelay", d="x", q="y"),
                _rec("merge", keep="net:x", merged=["a"]),
                _rec("pipeline_stage_added", bus="b", n=True, stages=[["s"]], src=["a"]),
                _rec("pipeline_stage_added", bus="b", n=1, stages=[["port:p[0]"]], src=["a"])):
        with pytest.raises(lec.LecError):
            lec.load_guidance([_write(tmp_path, [bad], "bad2.jsonl")])
    with pytest.raises(lec.LecError):                               # contradictory records on one register
        lec.compile_guidance(lec.load_guidance([_write(tmp_path, [_rec("merge", keep="a", merged=["b"]),
                                                                   _rec("constant", reg="b", value=0)], "c.jsonl")]))


def test_relay_records_compile_to_the_structural_class_hints(tmp_path):
    """the guidance path gives exactly the hints the LEC-RELAYHINT-1 text parse gave (same point counts)"""
    rh = importlib.util.module_from_spec(importlib.util.spec_from_file_location("rh_ut", HERE / "relay_hints.py"))
    rh.__spec__.loader.exec_module(rh)
    top = Path(HERE / "test_relay_hints.py").read_text().split('TOP = """', 1)[1].split('"""', 1)[0]
    rows = rh.relays(rh.module_text(top, "top_ep"))
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "top.sv").write_text(top)
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = top_ep\nexport VERILOG_FILES = /work/rtl/top.sv\n")
    info = LG.stage_kit(tmp_path)
    assert info["kit_rtl"] == len(rows) == 10
    recs = lec.load_guidance([tmp_path / "lec_guidance.jsonl"])
    assert {r["step"] for r in recs} == {"kit_rtl"} and all(r.get("rtl_sha256") for r in recs)
    g = lec.compile_guidance(recs)
    assert g["hints"] == rh.hints(rows)
    assert all(g["hint_src"][(h[0], h[1])] for h in g["hints"])
    # the in-process derived producer is the same
    d = lec.compile_guidance(lec.derive_relay_guidance(lec.parse_config(str(tmp_path)), str(tmp_path), "top_ep"))
    assert d["hints"] == g["hints"]
    # re-staging replaces kit_rtl records and keeps other steps' records
    LG.Writer(tmp_path, step="relay_bay").tie("strap_id", 5)
    LG.stage_kit(tmp_path)
    steps = [r["step"] for r in lec.load_guidance([tmp_path / "lec_guidance.jsonl"])]
    assert steps.count("kit_rtl") == 10 and steps.count("relay_bay") == 1


def test_writer_rejects_a_malformed_record(tmp_path):
    w = LG.Writer(tmp_path, step="kit_istations")
    with pytest.raises(ValueError):
        w.constant("u_x.q[0]", 3)
    with pytest.raises(ValueError):
        w.pipeline_stage_added("b", 1, [["s"]], ["a"], reset={"ref": "port:rst_n", "active": 2, "value": 0})
    assert not (tmp_path / "lec_guidance.jsonl").exists()
    w.seat_station("u_ist_x_0", site=[1.0, 2.0])
    assert LG.main(["validate", str(tmp_path / "lec_guidance.jsonl")]) == 0


def test_tie_records_drive_the_wrapper_with_a_constant(tmp_path):
    g = _g(tmp_path, [_rec("tie", port="strap_id", value=5)])
    t = lec.guidance_ties(g, [("strap_id", "input", 4, 0), ("x", "output", 1, 0)])
    assert t == {"strap_id": "4'd5"}
    v = lec.wrapper_verilog("top", [("strap_id", "input", 4, 0), ("x", "output", 1, 0)], ties=t)
    assert ".strap_id(4'd5)" in v
    with pytest.raises(lec.LecError):
        lec.guidance_ties(_g(tmp_path, [_rec("tie", port="strap_id", value=17)]), [("strap_id", "input", 4, 0)])
    for p in ("rst_n", "arst_n", "clk", "clk_t3"):       # MUTANT: a tie that would mask a reset / clock difference
        with pytest.raises(lec.LecError):
            lec.guidance_ties(_g(tmp_path, [_rec("tie", port=p, value=0)]), [(p, "input", 1, 0)])


# ------------------------------------------------------------------------------------------------ stage G: correspondences
def _relay_design(tmp_path, gate_r2_depth2=False):
    """input d; relays r1.q' = d, r2.q' = d (one class), v' = r2 in the gold; the gate's v tap was re-pointed to r1
    (hd_mesh RENAMED-BEFORE-HINTS shape).  gate_r2_depth2: the gate's r2 really is r1 delayed (a different class)."""
    g, gm = _aig(tmp_path, "gold", [2, 2, 6], ["r1.q", "r2.q", "v"])
    t, tm = _aig(tmp_path, "gate", [2, 4 if gate_r2_depth2 else 2, 4], ["r1.q", "r2.q", "v"])
    return lec.Lec(g, gm, t, tm)


RELAYS = [_rec("insert_relay", inst="r1", cell="ot_dp_rrelay", d="rst_root", q="n1"),
          _rec("insert_relay", inst="r2", cell="ot_dp_rrelay", d="rst_root", q="n2")]


def _run_stage_g(tmp_path, monkeypatch, L, recs):
    monkeypatch.setattr(lec, "prove", _sim_prove)
    g = _g(tmp_path, recs)
    rec = _grec()
    lec.guidance_sides(L, g, rec)
    L.relay_pre = list(g["hints"])
    lec.correspond(L, tmp_path, 100, [])
    lec.apply_hints(L, g["hints"], tmp_path, 100, [])
    lec.guidance_outcomes(L, g, rec)
    m, _ = L.build(with_compare=True, with_hyp=True)
    return g, rec, set(_sim_prove(m).values())


def test_relay_guidance_maps_a_merged_relay_and_holds(tmp_path, monkeypatch):
    L = _relay_design(tmp_path)
    g, rec, st = _run_stage_g(tmp_path, monkeypatch, L, RELAYS)
    assert st == {"proved"} and not rec["guidance"]["errors"]
    assert rec["guidance"]["hint_outcomes"] == {"held": 1}
    assert L.hyp[("both", "ff:u_dut.r2.q")] == ("eq", "gold", "ff:u_dut.r1.q", 0)
    lv_g = [k for k in L.gonly if ("gold", k) not in L.hyp]
    lec.mapping_census(L, g, rec, tmp_path, lv_g, [])
    assert rec["mapping"]["counts"]["guidance"] == 1 and rec["mapping"]["counts"]["name"] == 2


def test_mutant_wrong_relay_class_is_caught(tmp_path, monkeypatch):
    """MUTANT: the gate's r2 is r1 delayed (depth 2), the guidance claims both relays load rst_root (one class)"""
    L = _relay_design(tmp_path, gate_r2_depth2=True)
    _, rec, _ = _run_stage_g(tmp_path, monkeypatch, L, RELAYS)
    assert rec["guidance"]["hint_outcomes"].get("refuted") == 1
    assert rec["guidance"]["errors"] and "refuted" in rec["guidance"]["errors"][0]["why"]


def test_mutant_wrong_merge_and_constant_are_caught(tmp_path, monkeypatch):
    """gold a' = d, b' = !d, c' = d; gate the same.  MUTANT merge b into a, MUTANT constant c = 0"""
    def side(name):
        return _aig(tmp_path, name, [2, 3, 2], ["a", "b", "c"])
    (g, gm), (t, tm) = side("gold"), side("gate")
    L = lec.Lec(g, gm, t, tm)
    _, rec, _ = _run_stage_g(tmp_path, monkeypatch, L, [_rec("merge", keep="a", merged=["b"]),
                                                         _rec("constant", reg="c", value=0)])
    assert rec["guidance"]["hint_outcomes"].get("refuted") == 2
    assert len(rec["guidance"]["errors"]) == 2
    # MUTANT on a register the gate removed (gold-only b, merged by synthesis): sided as a gold hint, still refuted
    gg, ggm = _aig(tmp_path, "gold4", [2, 3, 2], ["a", "b", "c"])
    tt, ttm = _aig(tmp_path, "gate4", [2, 2], ["a", "c"])
    L = lec.Lec(gg, ggm, tt, ttm)
    g = _g(tmp_path, [_rec("merge", keep="a", merged=["b"])])
    rec = _grec()
    lec.guidance_sides(L, g, rec)
    assert g["hints"][0][0] == "gold"
    monkeypatch.setattr(lec, "prove", _sim_prove)
    lec.apply_hints(L, g["hints"], tmp_path, 100, [])
    lec.guidance_outcomes(L, g, rec)
    assert rec["guidance"]["hint_outcomes"].get("refuted") == 1
    # MUTANT: a misspelled register is an error, never "not applicable"
    rec = _grec()
    g = _g(tmp_path, [_rec("constant", reg="nosuch", value=0)])
    lec.guidance_sides(L, g, rec)
    assert rec["guidance"]["errors"] and not g["hints"]
    # the correct record (b is a inverted) holds
    L = lec.Lec(*side("gold2"), *side("gate2"))
    _, rec, st = _run_stage_g(tmp_path, monkeypatch, L, [_rec("merge", keep="a", merged=["b"], inv=1)])
    assert not rec["guidance"]["errors"] and st == {"proved"}


def test_rename_and_identity_records(tmp_path):
    g0, gm = _aig(tmp_path, "gold", [2, 4], ["u_st.q[0]", "u_st.q[1]"])
    t0, tm = _aig(tmp_path, "gate", [2, 4], ["u_st.q[0]", "u_st.qq[1]"])
    L = lec.Lec(g0, gm, t0, tm)
    assert "ff:u_dut.u_st.qq[1]" in L.tonly
    g = _g(tmp_path, [_rec("rename", **{"from": "u_st.qq[1]", "to": "u_st.q[1]"}),
                      _rec("seat_station", inst="u_st"), _rec("seat_station", inst="u_gone"),
                      _rec("insert_buffer", inst="u_st")])
    rec = _grec()
    assert lec.guidance_renames(L, g, rec) == 1 and not L.tonly and not L.gonly
    lec.guidance_identity(L, g, rec)
    whys = [e["why"] for e in rec["guidance"]["errors"]]
    assert len(whys) == 2 and "u_gone" in whys[0] and "combinational" in whys[1]


# ------------------------------------------------------------------------------------------------ latency-shifted stages
def _stage_rec(n=1, reset=None, src="a"):
    return _rec("pipeline_stage_added", bus="b", n=n, src=[src], stages=[[f"u_ist_b_{j}.q[0]"] for j in range(n)],
                **({"reset": reset} if reset else {}))


def test_stage_check_proves_a_delay_line_and_catches_a_wrong_lag(tmp_path, monkeypatch):
    """gate: a' = d, s0' = a, s1' = s0, c' = s1 (lag 2).  Gold has the same stages (kit RTL carries them)."""
    monkeypatch.setattr(lec, "prove", _sim_prove)
    names = ["a", "u_ist_b_0.q[0]", "u_ist_b_1.q[0]", "c"]
    L = lec.Lec(*_aig(tmp_path, "gold", [2, 4, 6, 8], names), *_aig(tmp_path, "gate", [2, 4, 6, 8], names))
    rec = _grec()
    lec.guidance_stage_checks(L, _g(tmp_path, [_stage_rec(2)]), rec, tmp_path, 100, [])
    assert not rec["guidance"]["errors"] and rec["guidance"]["stage_checks"][0]["obligations"] == 2
    # MUTANT: lag 3 claimed (a third stage the netlist does not have)
    rec = _grec()
    lec.guidance_stage_checks(L, _g(tmp_path, [_stage_rec(3)]), rec, tmp_path, 100, [])
    assert rec["guidance"]["errors"] and "missing" in rec["guidance"]["errors"][0]["why"]
    # MUTANT: a stage that is not a pure delay (s1' = s0 & d)
    L = lec.Lec(*_aig(tmp_path, "gold3", [2, 4, ("and", 4, 2), 8], names),
                *_aig(tmp_path, "gate3", [2, 4, ("and", 4, 2), 8], names))
    rec = _grec()
    lec.guidance_stage_checks(L, _g(tmp_path, [_stage_rec(2)]), rec, tmp_path, 100, [])
    assert rec["guidance"]["errors"] and "exact 2-cycle delay" in rec["guidance"]["errors"][0]["why"]


def test_stage_check_with_a_declared_reset(tmp_path, monkeypatch):
    """inputs d, rst_n: s0' = rst_n & a (reset value 0 while rst_n = 0); declared reset holds, a wrong value fails"""
    monkeypatch.setattr(lec, "prove", _sim_prove)
    names = ["a", "u_ist_b_0.q[0]", "c"]
    ins = ("d", "rst_n")
    # vars: d=1, rst_n=2, a=3, s0=4, c=5, and 6 = a & rst_n
    L = lec.Lec(*_aig(tmp_path, "gold", [2, ("and", 6, 4), 8], names, ins),
                *_aig(tmp_path, "gate", [2, ("and", 6, 4), 8], names, ins))
    ok = dict(ref="port:rst_n", active=0, value=0)
    rec = _grec()
    lec.guidance_stage_checks(L, _g(tmp_path, [_stage_rec(1, ok)]), rec, tmp_path, 100, [])
    assert not rec["guidance"]["errors"]
    for bad in (None, dict(ok, value=1), dict(ok, active=1)):
        rec = _grec()
        lec.guidance_stage_checks(L, _g(tmp_path, [_stage_rec(1, bad)]), rec, tmp_path, 100, [])
        assert rec["guidance"]["errors"], bad


def _ghost_design(tmp_path, gate_consumer_next=6, n=1):
    """gold (RTL before the stage): a' = d, c' = a.  gate: a' = d, s0' = a [, s1' = s0], c' = <gate_consumer_next>"""
    g = _aig(tmp_path, "gold", [2, 4], ["a", "c"])
    names = ["a"] + [f"u_ist_b_{j}.q[0]" for j in range(n)] + ["c"]
    nxt = [2] + [4 + 2 * j for j in range(n)] + [gate_consumer_next]
    return g, _aig(tmp_path, "gate", nxt, names)


def _ghost_run(tmp_path, monkeypatch, design, recs):
    monkeypatch.setattr(lec, "prove", _sim_prove)
    (g, gm), (t, tm) = design
    G = _g(tmp_path, recs)
    rec = _grec()
    g2, gm2 = lec.guidance_ghosts(G, g, gm, t, tm, rec)
    L = lec.Lec(g2, gm2, t, tm)
    lec.guidance_stage_checks(L, G, rec, tmp_path, 100, [])
    m, _ = L.build(with_compare=True, with_hyp=True)
    return L, rec, _sim_prove(m)


def test_ghost_stage_proves_the_latency_shifted_design(tmp_path, monkeypatch):
    """the gold RTL predates the stage; the gate's consumer c reads the stage: c(gate) == c(gold) delayed 1"""
    L, rec, st = _ghost_run(tmp_path, monkeypatch, _ghost_design(tmp_path), [_stage_rec(1)])
    assert not rec["guidance"]["errors"] and set(st.values()) == {"proved"}
    assert rec["guidance"]["ghosts"] == [dict(record="lec_guidance.jsonl:1", bus="b", n=1, bits=1, consumers=1,
                                              consumer_points=["ff:u_dut.c"], ghost_keys=["ff:u_dut.u_ist_b_0.q[0]"])]
    assert "ff:u_dut.u_ist_b_0.q[0]" in L.matched and not L.gonly and not L.tonly
    # lag 2 the same way
    L, rec, st = _ghost_run(tmp_path, monkeypatch, _ghost_design(tmp_path, gate_consumer_next=8, n=2), [_stage_rec(2)])
    assert not rec["guidance"]["errors"] and set(st.values()) == {"proved"}


def test_ghost_mutants_are_caught(tmp_path, monkeypatch):
    # without guidance the stale gold differs (what LEC-R3 saw as KEEP FAIL / differs on the relay_bay regen)
    (g, gm), (t, tm) = _ghost_design(tmp_path)
    m, _ = lec.Lec(g, gm, t, tm).build(with_compare=True, with_hyp=True)
    assert "differs" in set(_sim_prove(m).values())
    # MUTANT: lag 1 claimed, the gate has 2 stages (consumer reads s1): the record misses s1 -> the consumer differs
    L, rec, st = _ghost_run(tmp_path, monkeypatch, _ghost_design(tmp_path, gate_consumer_next=8, n=2), [_stage_rec(1)])
    assert "differs" in set(st.values())
    # MUTANT: the gate consumer inverts the stage (a real function change): never hidden by the ghost
    L, rec, st = _ghost_run(tmp_path, monkeypatch, _ghost_design(tmp_path, gate_consumer_next=7), [_stage_rec(1)])
    assert st["ff:u_dut.c"] == "differs"
    # MUTANT: wrong source register
    L, rec, st = _ghost_run(tmp_path, monkeypatch, _ghost_design(tmp_path), [_stage_rec(1, src="c")])
    assert rec["guidance"]["errors"]


def test_retime_guidance_is_unproven_never_guessed(tmp_path):
    p = _write(tmp_path, [_rec("retime", regs=["u_x.q[0]"])])
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = t\nexport VERILOG_FILES = /work/x.sv\n")
    with pytest.raises(lec.Unproven):
        lec.guidance_setup({"VERILOG_FILES": ""}, str(tmp_path), "t", {}, [p])


def test_guidance_off_switch_and_verdict_wiring(tmp_path, monkeypatch):
    (tmp_path / "lec_guidance.jsonl").write_text(json.dumps(RELAYS[0]) + "\n")
    assert lec.guidance_paths(tmp_path) == [tmp_path / "lec_guidance.jsonl"]
    monkeypatch.setenv("OT_LEC_GUIDANCE", "0")
    assert lec.guidance_paths(tmp_path) == []
    assert lec.AUTOPART_RANK["GUIDANCE FAIL"] == 2
    src = (HERE / "lec.py").read_text()
    assert '"GUIDANCE FAIL": 1' in src and 'rec["verdict"] = "GUIDANCE FAIL"' in src


def test_producers_are_wired():
    """gen_phys stages the kit_rtl records with the freeze; relay_bay records the stations it appends"""
    gp = (HERE / "gen_phys.py").read_text()
    i = gp.index("def write_partition_freeze(")
    assert "lec_guidance.stage_kit(kd)" in gp[i:gp.index("\ndef ", i + 10)]
    rb = (HERE / "relay_bay.py").read_text()
    assert "guidance_records(s, k, k2, W, gpfx)" in rb and 'lec_guidance.jsonl' in rb
    assert LG.stage_kit(HERE / "no_such_kit_dir") is None


def test_relay_bay_records_name_the_appended_stations(tmp_path):
    spec = importlib.util.spec_from_file_location("rb_ut", HERE / "relay_bay.py")
    rb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rb)
    recs = rb.guidance_records("ft0", 4, 6, 3, "u_bound.")
    assert [r["bus"] for r in recs] == ["ft0.q", "ft0.eq"] and recs[0]["n"] == 2
    assert recs[0]["src"] == ["u_bound.u_ft_ft0_o_3.q[0]", "u_bound.u_ft_ft0_o_3.q[1]", "u_bound.u_ft_ft0_o_3.q[2]"]
    assert recs[0]["stages"][1][2] == "u_bound.u_ft_ft0_o_5.q[2]"
    assert recs[1]["reset"] == {"ref": "net:u_bound.u_ft_ft0_o_3.rst_n", "active": 0, "value": 0}
    p = _write(tmp_path, recs)
    g = lec.compile_guidance(lec.load_guidance([p]))
    assert g["stages"][1]["reset"]["ref"] == "net:u_dut.u_bound.u_ft_ft0_o_3.rst_n"
    (tmp_path / "rtl").mkdir()
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = t\nexport VERILOG_FILES = /work/rtl/t.sv\n")
    (tmp_path / "rtl" / "t_bound.sv").write_text("module t_bound(); endmodule")
    (tmp_path / "rtl" / "t.sv").write_text("module t(); t_bound u_bound (); endmodule")
    assert rb.guidance_prefix(str(tmp_path), str(tmp_path / "rtl" / "t_bound.sv"), "module t_bound();") == "u_bound."


def test_relay_bay_records_name_scalar_w1_stations(tmp_path):
    """a W=1 station's data register is the scalar u_ft_*.q: q[0] names nothing (GUIDANCE FAIL, S81 station t8)"""
    spec = importlib.util.spec_from_file_location("rb_w1", HERE / "relay_bay.py")
    rb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rb)
    data, ep = rb.guidance_records("ft1", 5, 6, 1, "u_bound.")
    assert data["src"] == ["u_bound.u_ft_ft1_o_4.q"] and data["stages"] == [["u_bound.u_ft_ft1_o_5.q"]]
    assert ep["src"] == ["u_bound.u_ft_ft1_o_4.eq"]
    lec.compile_guidance(lec.load_guidance([_write(tmp_path, [data, ep])]))
    before = "ot_dp_st #(.W(1)) u_a (.d(x), .ea(e), .q(aq), .eq(aeq), .rst_n(r));"
    after = before + " ot_dp_st #(.W(1)) u_n (.d(aq), .ea(aeq), .q(nq), .eq(neq), .rst_n(r));"
    recs, loose = LG.station_chain_records(before, after, "kit_istations", "t")
    assert not loose and recs[0]["src"] == ["u_a.q"] and recs[0]["stages"] == [["u_n.q"]]


def test_net_reference_resolves_through_gold_aliases():
    nets = lec._alias_index({"ff:u_dut.u_rs.q": {"ff:u_dut.u_b.st_3.rst_n", "ff:u_dut.u_b.rst_n"}})
    assert lec._resolve(nets, "net:u_dut.u_b.st_3.rst_n") == "ff:u_dut.u_rs.q"
    assert lec._resolve(nets, "net:u_dut.nowhere") is None and lec._resolve(nets, "ff:x") == "ff:x"


def test_ghost_consumer_contract_and_and_renumbering(tmp_path, monkeypatch):
    """gold with ANDs (the variable renumbering path): inputs d, e; gold a' = d, c' = a & e, f' = a.
    MUTANT: the gate delays only c (f still reads a) -> the record's 'all' consumers is refuted; the correct gate
    (both delayed) proves latency-shifted."""
    names_g = ["a", "c", "f"]
    g = _aig(tmp_path, "gold", [2, ("and", 6, 4), 6], names_g, ("d", "e"))
    ng = ["a", "u_ist_b_0.q[0]", "c", "f"]
    good = _aig(tmp_path, "gate", [2, 6, ("and", 8, 4), 8], ng, ("d", "e"))
    L, rec, st = _ghost_run(tmp_path, monkeypatch, (g, good), [_stage_rec(1)])
    assert not rec["guidance"]["errors"] and set(st.values()) == {"proved"}
    assert rec["guidance"]["ghosts"][0]["consumer_points"] == ["ff:u_dut.c", "ff:u_dut.f"]
    g = _aig(tmp_path, "gold2", [2, ("and", 6, 4), 6], names_g, ("d", "e"))
    part = _aig(tmp_path, "gate2", [2, 6, ("and", 8, 4), 6], ng, ("d", "e"))
    L, rec, st = _ghost_run(tmp_path, monkeypatch, (g, part), [_stage_rec(1)])
    assert any("declares" in e["why"] for e in rec["guidance"]["errors"])
    # the same partial delay declared explicitly is accepted (and listed)
    g = _aig(tmp_path, "gold3", [2, ("and", 6, 4), 6], names_g, ("d", "e"))
    part = _aig(tmp_path, "gate3", [2, 6, ("and", 8, 4), 6], ng, ("d", "e"))
    r = dict(_stage_rec(1), consumers=["c"])
    L, rec, st = _ghost_run(tmp_path, monkeypatch, (g, part), [r])
    assert not rec["guidance"]["errors"] and set(st.values()) == {"proved"}


def test_chained_stage_records_splice_in_dependency_order(tmp_path, monkeypatch):
    """two producers each add one stage: record 2's source is record 1's stage.  gold a'=d, c'=a; gate a'=d,
    s'=a, t'=s, c'=t.  Records listed in reverse order still splice (level by level) and prove lag 2."""
    g = _aig(tmp_path, "gold", [2, 4], ["a", "c"])
    t = _aig(tmp_path, "gate", [2, 4, 6, 8], ["a", "u_ist_b_0.q[0]", "u_ist_c_0.q[0]", "c"])
    r1 = _rec("pipeline_stage_added", bus="b", n=1, stages=[["u_ist_b_0.q[0]"]], src=["a"])
    r2 = _rec("pipeline_stage_added", bus="c", n=1, stages=[["u_ist_c_0.q[0]"]], src=["u_ist_b_0.q[0]"])
    L, rec, st = _ghost_run(tmp_path, monkeypatch, (g, t), [r2, r1])
    assert not rec["guidance"]["errors"] and set(st.values()) == {"proved"}
    assert sorted(x["bus"] for x in rec["guidance"]["ghosts"]) == ["b", "c"]
    # MUTANT: the second record claims the wrong source (a instead of the first stage) -> caught
    r2bad = dict(r2, src=["a"])
    g = _aig(tmp_path, "gold2", [2, 4], ["a", "c"])
    t = _aig(tmp_path, "gate2", [2, 4, 6, 8], ["a", "u_ist_b_0.q[0]", "u_ist_c_0.q[0]", "c"])
    L, rec, st = _ghost_run(tmp_path, monkeypatch, (g, t), [r1, r2bad])
    assert rec["guidance"]["errors"] or "differs" in set(st.values())
    # a cycle of records is a tool error
    rc1 = _rec("pipeline_stage_added", bus="x", n=1, stages=[["p"]], src=["q"])
    rc2 = _rec("pipeline_stage_added", bus="y", n=1, stages=[["q"]], src=["p"])
    with pytest.raises(lec.LecError):
        _ghost_run(tmp_path, monkeypatch, (g, t), [rc1, rc2])


def test_rename_is_register_to_register_only(tmp_path):
    with pytest.raises(lec.LecError):
        _g(tmp_path, [_rec("rename", **{"from": "a", "to": "port:p[0]"})])


def test_autopart_guidance_aggregates_children():
    """cone partitions: a refuted record in one child fails the merged run; a record that is a compare point of the
    design but was cut out of every child is unjudged (an error), never silently not applicable"""
    def child(outcomes, keys, errors=()):
        return dict(_rec=dict(guidance=dict(schema="s", errors=list(errors), record_outcomes=outcomes,
                                            record_keys=keys)))
    pts = {"ff:u_dut.a", "ff:u_dut.b"}
    rec = dict(verdict="EQUIVALENT")
    lec.autopart_guidance(rec, [child({"r1": "held", "r2": "not_applicable"}, {"r1": "ff:u_dut.a", "r2": "ff:u_dut.b"}),
                                child({"r1": "not_applicable", "r2": "held"}, {"r1": "ff:u_dut.a", "r2": "ff:u_dut.b"})],
                          pts)
    assert rec["verdict"] == "EQUIVALENT" and rec["guidance"]["record_outcomes_merged"] == {"held": 2}
    rec = dict(verdict="EQUIVALENT")
    lec.autopart_guidance(rec, [child({"r2": "not_applicable"}, {"r2": "ff:u_dut.b"}),
                                child({"r2": "not_applicable"}, {"r2": "ff:u_dut.b"})], pts)
    assert rec["verdict"] == "GUIDANCE FAIL" and rec["guidance"]["record_outcomes_merged"] == {"unjudged": 1}
    rec = dict(verdict="EQUIVALENT")
    lec.autopart_guidance(rec, [child({"r1": "held"}, {"r1": "ff:u_dut.a"}),
                                child({"r1": "held"}, {"r1": "ff:u_dut.a"},
                                      [dict(record="r3", why="ghost: wrong consumer set")])], pts)
    assert rec["verdict"] == "GUIDANCE FAIL" and len(rec["guidance"]["errors"]) == 1


def test_reuse_is_refused_when_the_wrappers_changed():
    """--reuse must not prove with AIGs built from another tie set: the AIG input stamp gates the reuse"""
    src = Path(lec.__file__).read_text()
    i = src.index('sf = out / "aig_inputs.sha256"')
    blk = src[i - 300:i + 1400]
    assert "wrap_gold.v" in blk and "wrap_gate.v" in blk and "sf.read_text().strip() != stamp" in blk
    assert "sf.write_text(stamp" in blk


def test_duplicate_records_from_regdup(tmp_path, monkeypatch):
    """TOOL-REGDUP: gold a'=d, c'=a; gate a'=d, a__rd0'=d (the clone), c'=a__rd0 (the clone drives the load).
    The clone is checked structurally (same next state as the original) and proved equal to a's gold partner."""
    monkeypatch.setattr(lec, "prove", _sim_prove)
    clone = "a$_DFF_P___rd0"
    gold = _aig(tmp_path, "gold", [2, 4], ["a", "c"])
    gate = _aig(tmp_path, "gate", [2, 2, 6], ["a", clone, "c"])
    L = lec.Lec(*gold, *gate)
    g = _g(tmp_path, [_rec("duplicate", orig="a$_DFF_P_", clones=[clone])])
    rec = _grec()
    lec.guidance_duplicates(L, g, rec)
    assert not rec["guidance"]["errors"] and rec["guidance"]["duplicates"]["clones_checked"] == 1
    assert g["hints"] == [["gate", "ff:u_dut." + clone, ["eq", "gold", "ff:u_dut.a", 0]]]
    lec.apply_hints(L, g["hints"], tmp_path, 100, [])
    lec.guidance_outcomes(L, g, rec)
    assert rec["guidance"]["hint_outcomes"] == {"held": 1}
    # MUTANT: a "clone" that loads another net (c) is not a duplicate -> error before any proof
    gate = _aig(tmp_path, "gate2", [2, 6, 6], ["a", clone, "c"])
    L = lec.Lec(*gold, *gate)
    rec = _grec()
    g = _g(tmp_path, [_rec("duplicate", orig="a", clones=[clone])])
    lec.guidance_duplicates(L, g, rec)
    assert any("does not load" in e["why"] for e in rec["guidance"]["errors"]) and not g["hints"]
    # MUTANT: a clone name that is not in the netlist
    rec = _grec()
    g = _g(tmp_path, [_rec("duplicate", orig="a", clones=["nosuch__rd9"])])
    lec.guidance_duplicates(L, g, rec)
    assert rec["guidance"]["errors"]


def test_regdup_merge_json_converts(tmp_path):
    import lec_guidance as LG
    mj = tmp_path / "m.json"
    mj.write_text(json.dumps(dict(schema="regdup.merge.v1", merges=[
        dict(orig="u_b.x_q$_DFF_P_", orig_inv="", loads=512, clusters=2, clones=["u_b.x_q$_DFF_P___rd0"],
             inv_clones=[]), dict(orig="u_b.y", clones=[], inv_clones=[])])))
    recs = LG.regdup_records(mj)
    assert len(recs) == 1 and recs[0]["kind"] == "duplicate" and recs[0]["step"] == "regdup"
    assert LG.main(["regdup", str(tmp_path), str(mj)]) == 0
    assert lec.compile_guidance(lec.load_guidance([tmp_path / "lec_guidance.jsonl"]))["dups"][0]["clones"] == \
        ["u_b.x_q$_DFF_P___rd0"]
    mj.write_text(json.dumps(dict(schema="other")))
    with pytest.raises(ValueError):
        LG.regdup_records(mj)


BOUND_BEFORE = """module m_bound(input clk, input rst_n, input [1:0] a_i, output [1:0] y);
    ot_dp_st #(.W(2)) u_bin_a (.clk(clk), .rst_n(rst_n), .d(a_i[1:0]), .ea(1'b1), .q(a_q[1:0]), .eq(a_eq));
    assign y = a_q;
endmodule
"""
BOUND_AFTER = """module m_bound(input clk, input rst_n, input [1:0] a_i, output [1:0] y);
    ot_dp_st #(.W(2)) u_bin_a (.clk(clk), .rst_n(rst_n), .d(a_i[1:0]), .ea(1'b1), .q(a_q[1:0]), .eq(a_eq));
    ot_dp_st #(.W(2)) u_ist_a_0 (.clk(clk), .rst_n(rst_n), .d(a_q[1:0]), .ea(a_eq), .q(a_s0[1:0]), .eq(a_s0e));
    ot_dp_st #(.W(2)) u_ist_a_1 (.clk(clk), .rst_n(rst_n), .d(a_s0[1:0]), .ea(a_s0e), .q(a_s1[1:0]), .eq(a_s1e));
    ot_dp_st #(.W(2)) u_ist_z_0 (.clk(clk), .rst_n(rst_n), .d(foo ^ bar), .ea(a_eq), .q(z0), .eq(z0e));
    assign y = a_s1;
endmodule
"""


def test_kit_istations_station_chains_become_stage_records(tmp_path):
    import lec_guidance as LG
    recs, loose = LG.station_chain_records(BOUND_BEFORE, BOUND_AFTER, "kit_istations", "t", scope="m_bound")
    assert loose == ["u_ist_z_0"]                    # its source is logic: nothing to state as a delay
    data, ep = recs
    assert data["n"] == 2 and data["src"] == ["u_bin_a.q[0]", "u_bin_a.q[1]"]
    assert data["stages"] == [["u_ist_a_0.q[0]", "u_ist_a_0.q[1]"], ["u_ist_a_1.q[0]", "u_ist_a_1.q[1]"]]
    assert ep["reset"] == dict(ref="net:u_ist_a_0.rst_n", active=0, value=0) and data["scope"] == "m_bound"
    # scope resolution: the top instantiates m_bound once as u_bound -> refs gain 'u_bound.'
    top = tmp_path / "top.sv"
    top.write_text("module t_top(input clk);\n  m_bound u_bound (.clk(clk));\nendmodule\n")
    for r in recs:
        r["_id"] = "x"
    out = lec.guidance_scopes(recs, {"VERILOG_FILES": str(top)}, tmp_path, "t_top")
    assert out[0]["src"][0] == "u_bound.u_bin_a.q[0]" and out[1]["reset"]["ref"] == "net:u_bound.u_ist_a_0.rst_n"
    assert "scope" not in out[0]
    g = lec.compile_guidance(out)
    assert g["stages"][0]["src"][0] == "ff:u_dut.u_bound.u_bin_a.q[0]"
    # an ambiguous scope (two instances) is an error, never guessed
    top.write_text("module t_top(input clk);\n  m_bound u_b0 (.clk(clk));\n  m_bound u_b1 (.clk(clk));\nendmodule\n")
    with pytest.raises(lec.LecError):
        lec.guidance_scopes(recs, {"VERILOG_FILES": str(top)}, tmp_path, "t_top")
    # the kit-rtl file rides into the phys kit by step (re-import replaces, never duplicates)
    src = tmp_path / "krtl" / "lec_guidance.jsonl"
    LG.replace_step(src, "kit_istations", recs)
    dst = tmp_path / "kit" / "lec_guidance.jsonl"
    LG.replace_step(dst, "kit_rtl", [LG.record("tie", "kit_rtl", port="id_i", value=1)])
    assert LG.import_steps(src, dst) == ["kit_istations"] and LG.import_steps(src, dst) == ["kit_istations"]
    kinds = [json.loads(x)["step"] for x in dst.read_text().splitlines()]
    assert sorted(kinds) == ["kit_istations", "kit_istations", "kit_rtl"]


def test_producers_wired_kit_istations_and_straps():
    here = Path(lec.__file__).parent
    ki = (here / "kit_istations.py").read_text()
    assert "lec_guidance.station_chain_records(txt0, txt" in ki and "kit_istations_lec_guidance" in ki
    assert 'lec_guidance.record("tie", "straps"' in (here / "strap_lec.py").read_text()
    assert "lec_guidance.import_steps(src_g" in (here / "gen_phys.py").read_text()


def test_empty_netlist_is_refused_before_any_proof(tmp_path):
    """P-LEC-PROOF-GAP/EMPTY-NETLIST: a 0-byte / missing / foreign netlist is an input error, never UNPROVEN"""
    p = tmp_path / "6_final.v"
    with pytest.raises(lec.LecError, match="does not exist"):
        lec.netlist_present(str(p), "t")
    p.write_text("")
    with pytest.raises(lec.LecError, match="0 bytes"):
        lec.netlist_present(str(p), "t")
    p.write_text("module other(a); input a; endmodule\n")
    with pytest.raises(lec.LecError, match="does not define"):
        lec.netlist_present(str(p), "t")
    p.write_text("// x\nmodule t(a); input a; endmodule\n")
    lec.netlist_present(str(p), "t")
    src = Path(lec.__file__).read_text()
    assert "netlist_present(netlist, top)" in src
