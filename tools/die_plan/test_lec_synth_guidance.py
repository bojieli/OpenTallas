"""TOOL-LECGUIDE 2026-11-29: the synthesis-side LEC guidance emitter (the SVF equivalent) --
physical/common_flow/ot_lec_synth_guidance.tcl (sourced by the ot_keep_regs.tcl SYNTH_CANONICALIZE_TCL hook) +
ot_lec_synth_guidance.py, and lec.py reading the records beside the netlist as synthesis predictions.
    python3 -m pytest -q tools/die_plan/test_lec_synth_guidance.py
The docker tests (the ORFS image's yosys) run the hook on a small design and a full lec.py check."""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CF = ROOT / "physical" / "common_flow"
sys.path.insert(0, str(HERE))
import lec  # noqa: E402

_spec = importlib.util.spec_from_file_location("ot_lsg_ut", CF / "ot_lec_synth_guidance.py")
LSG = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(LSG)


def _aig(tmp_path, name, nxt, latch_names, inputs=("d",)):
    """raw AIGER: one latch per name, next state = a literal (2 = input d, 3 = !d, 0 = constant 0)"""
    ni, nl = len(inputs), len(nxt)
    p = tmp_path / (name + ".aig")
    p.write_bytes(f"aig {ni + nl} {ni} {nl} 0 0\n".encode() + "".join(f"{o}\n" for o in nxt).encode())
    mp = {"input": {i: [(n, 0)] for i, n in enumerate(inputs)},
          "latch": {i: [(f"u_dut.{n}$_DFF_P_.lecq", 0)] for i, n in enumerate(latch_names)}, "output": {}}
    return lec.read_aig(p), mp


def _sim_prove(m, *a, **k):
    val, mask = m.simulate(16, seed=12345)
    return {n: ("proved" if lec.lit_val(val, mask, o) == 0 else "differs") for n, o in zip(m.onames, m.outs)}


def _srec(kind, **f):
    return dict(schema=lec.GUIDANCE_SCHEMA, kind=kind, step="synth", tool="unit", **f)


def _load(tmp_path, recs, name="lec_guidance_synth.jsonl"):
    p = tmp_path / name
    p.write_text("".join(json.dumps(r) + "\n" for r in recs))
    return lec.load_guidance([p])


# ------------------------------------------------------------------------------------------------ converter
def _regmap():
    mk = {"ot_lsg_reg": "00000000000000000000000000000001"}
    nets = {
        "a": dict(bits=[2, 3], attributes=mk), "b": dict(bits=[2, 3], attributes=mk),   # b folded into a (per bit)
        "c": dict(bits=["0"], attributes=mk),                                            # constant register
        "vv": dict(bits=[4, 4], attributes=mk),                                          # replicated bits of a vector
        "r": dict(bits=[7], attributes=mk), "o": dict(bits=[7], attributes={}),          # flop named after port o
        "u": dict(bits=[8, 9], offset=4, upto=1, attributes=mk),                         # u[4:5] (upto), both kept
        "z": dict(bits=[10], attributes=mk),                                             # removed: no driver
        "$auto$x": dict(bits=[2], attributes=mk), "h": dict(bits=[2], hide_name=1, attributes=mk),
    }
    ff = lambda n, q: dict(type="$_DFF_P_", connections=dict(Q=[q], D=[1], C=[1]))
    cells = {"\\b[0]$_DFF_P_": ff("b[0]", 2), "\\b[1]$_DFF_P_": ff("b[1]", 3), "\\vv[0]$_DFF_P_": ff("vv", 4),
             "\\o$_DFF_P_": ff("o", 7), "\\u[5]$_DFF_P_": ff("u", 8), "\\u[4]$_DFF_P_": ff("u", 9)}
    return {"modules": {"t": dict(attributes={"top": "00000000000000000000000000000001"}, netnames=nets, cells=cells),
                        "sub": dict(attributes={}, netnames={}, cells={})}}


def test_bit_names_follow_the_lec_key_convention():
    assert LSG.bit_names("\\u_a.v", dict(bits=[5])) == [(0, "u_a.v")]
    assert LSG.bit_names("q", dict(bits=[5, 6], offset=2)) == [(0, "q[2]"), (1, "q[3]")]
    assert LSG.bit_names("q", dict(bits=[5, 6], offset=4, upto=1)) == [(0, "q[5]"), (1, "q[4]")]
    assert LSG.bit_names("one", dict(bits=[5], offset=3)) == [(0, "one[3]")]


def test_converter_records_merges_constants_and_renames():
    recs, st = LSG.records(_regmap())
    by = {}
    for r in recs:
        assert r["schema"] == lec.GUIDANCE_SCHEMA and r["step"] == "synth"
        lec._guidance_check(r, "unit")            # every emitted record is a valid record
        by.setdefault(r["kind"], []).append(r)
    merges = sorted((r["keep"], tuple(r["merged"])) for r in by["merge"])
    # the survivor is the bit the surviving flop is named after (b, as synthesis kept it), not the RTL order
    assert merges == [("reg:b[0]", ("reg:a[0]",)), ("reg:b[1]", ("reg:a[1]",)), ("reg:vv[0]", ("reg:vv[1]",))]
    assert [(r["reg"], r["value"]) for r in by["constant"]] == [("reg:c", 0)]
    assert [(r["from"], r["to"]) for r in by["rename"]] == [("reg:o", "reg:r")]
    assert st["dropped"] == 1 and st["kept"] == 2 and st["merged"] == 3


def test_converter_cli_writes_jsonl(tmp_path):
    js = tmp_path / "regmap.json"
    js.write_text(json.dumps(_regmap()))
    out = tmp_path / "lec_guidance_synth.jsonl"
    assert LSG.main([str(js), str(out), "--top", "t"]) == 0
    assert len(lec.load_guidance([out])) == 5


# ------------------------------------------------------------------------------------------------ lec.py side
def _design(tmp_path, b_next=2, gate=("a", "e"), gold_extra=()):
    """gold a' = d, b' = <b_next>, c' = 0, e' = d; the gate keeps `gate` (synthesis folded b into a, c to 0)"""
    names = ["a", "b", "c", "e"] + list(gold_extra)
    nxt = {"a": 2, "b": b_next, "c": 0, "e": 2}
    g, gm = _aig(tmp_path, "gold", [nxt.get(n, 2) for n in names], names)
    t, tm = _aig(tmp_path, "gate", [nxt.get(n, 2) for n in gate], list(gate))
    return lec.Lec(g, gm, t, tm)


def _stage_g(tmp_path, monkeypatch, L, recs, extra=None):
    monkeypatch.setattr(lec, "prove", _sim_prove)
    rs = (lec.load_guidance([extra]) if extra else []) + _load(tmp_path, recs)
    g = lec.compile_guidance(rs)
    rec = {"guidance": dict(errors=[])}
    lec.guidance_renames(L, g, rec)
    lec.guidance_sides(L, g, rec)
    lec.correspond(L, tmp_path, 100, [])
    lec.apply_hints(L, g["hints"], tmp_path, 100, [])
    lec.guidance_outcomes(L, g, rec)
    return g, rec


def test_synth_records_map_the_folded_registers(tmp_path, monkeypatch):
    L = _design(tmp_path)
    recs = [_srec("merge", keep="a", merged=["b"]), _srec("constant", reg="c", value=0)]
    g, rec = _stage_g(tmp_path, monkeypatch, L, recs)
    assert not rec["guidance"]["errors"], rec["guidance"]["errors"]
    assert rec["guidance"]["synth"]["applied"] == 2 and not rec["guidance"]["synth"]["not_applied"]
    assert rec["guidance"]["hint_outcomes"] == {"held": 2}
    assert L.hyp[("gold", "ff:u_dut.b")] == ("eq", "gold", "ff:u_dut.a", 0)


def test_survivor_is_the_member_the_netlist_kept(tmp_path, monkeypatch):
    """the record named a as the survivor; the netlist kept b instead: the class is sided on the netlist"""
    L = _design(tmp_path, gate=("b", "e"))
    g, rec = _stage_g(tmp_path, monkeypatch, L, [_srec("merge", keep="a", merged=["b"])])
    assert not rec["guidance"]["errors"] and rec["guidance"]["synth"]["applied"] == 1
    assert L.hyp[("gold", "ff:u_dut.a")] == ("eq", "gold", "ff:u_dut.b", 0)


def test_predictions_the_netlist_does_not_bear_out_are_not_applied(tmp_path, monkeypatch):
    """the gate kept both a and b, and c as a flop; 'nosuch' is on neither side: nothing applied, no error"""
    L = _design(tmp_path, gate=("a", "b", "c", "e"))
    recs = [_srec("merge", keep="a", merged=["b", "nosuch"]), _srec("constant", reg="c", value=0),
            _srec("constant", reg="nosuch2", value=1), _srec("rename", **{"from": "reg:x", "to": "reg:e"})]
    g, rec = _stage_g(tmp_path, monkeypatch, L, recs)
    s = rec["guidance"]["synth"]
    assert not rec["guidance"]["errors"] and s["applied"] == 0
    assert s["not_applied"] == {"merge: register on neither side": 1, "merge: the netlist kept the flop": 1,
                                "constant: the netlist kept the flop": 1, "constant: register on neither side": 1,
                                "rename: netlist does not bear it out": 1}


def test_mutant_synth_merge_of_unequal_registers_is_caught(tmp_path, monkeypatch):
    """MUTANT: b' = !d recorded as folded into a (the netlist dropped b): applied, refuted, GUIDANCE error"""
    L = _design(tmp_path, b_next=3)
    g, rec = _stage_g(tmp_path, monkeypatch, L, [_srec("merge", keep="a", merged=["b"])])
    assert rec["guidance"]["hint_outcomes"].get("refuted") == 1 and rec["guidance"]["errors"]
    # MUTANT: a wrong constant on a register the netlist dropped
    L = _design(tmp_path)
    g, rec = _stage_g(tmp_path, monkeypatch, L, [_srec("constant", reg="c", value=1)])
    assert rec["guidance"]["hint_outcomes"].get("refuted") == 1 and rec["guidance"]["errors"]


def test_a_producer_record_outranks_a_synth_prediction(tmp_path, monkeypatch):
    kit = tmp_path / "kit.jsonl"
    kit.write_text(json.dumps(dict(schema=lec.GUIDANCE_SCHEMA, kind="constant", step="unit", reg="c", value=0)) + "\n"
                   + json.dumps(dict(schema=lec.GUIDANCE_SCHEMA, kind="merge", step="unit", keep="a",
                                     merged=["b"])) + "\n")
    L = _design(tmp_path)
    recs = [_srec("merge", keep="a", merged=["b"]), _srec("constant", reg="c", value=0)]
    g, rec = _stage_g(tmp_path, monkeypatch, L, recs, extra=kit)
    assert not rec["guidance"]["errors"] and rec["guidance"]["hint_outcomes"] == {"held": 2}
    assert rec["guidance"]["synth"]["applied"] == 0 and rec["guidance"]["synth"]["yielded"] == 2
    assert g["synth_yield"] == 1                   # the constant yielded at compile, the merge at sides
    # synth first, the producer second: the producer's record replaces the prediction (no 'bound twice' error)
    rs = _load(tmp_path, recs, "s.jsonl") + lec.load_guidance([kit])
    g2 = lec.compile_guidance(rs)
    assert g2["synth_yield"] == 1 and not g2["synth"]


def test_netlist_adjacent_file_is_read_and_can_be_switched_off(tmp_path, monkeypatch):
    kit = tmp_path / "kit"
    nd = kit / "run" / "results" / "asap7" / "t" / "base"
    nd.mkdir(parents=True)
    (nd / "1_2_yosys.v").write_text("module t; endmodule\n")
    (nd / lec.SYNTH_GUIDANCE_FILE).write_text(json.dumps(_srec("constant", reg="c", value=0)) + "\n" + lec.SYNTH_GUIDANCE_END + "1\n")
    monkeypatch.delenv("OT_LEC_SYNTH_GUIDANCE", raising=False)
    monkeypatch.delenv("OT_LEC_GUIDANCE", raising=False)
    monkeypatch.delenv("OT_LEC_GUIDANCE_FILES", raising=False)
    assert lec.guidance_paths(kit, None, str(nd / "1_2_yosys.v")) == [nd / lec.SYNTH_GUIDANCE_FILE]
    assert lec.guidance_paths(kit, None, None) == []
    monkeypatch.setenv("OT_LEC_SYNTH_GUIDANCE", "0")
    assert lec.guidance_paths(kit, None, str(nd / "1_2_yosys.v")) == []
    monkeypatch.setenv("OT_LEC_SYNTH_GUIDANCE", "1")
    monkeypatch.setenv("OT_LEC_GUIDANCE", "0")
    assert lec.guidance_paths(kit, None, str(nd / "1_2_yosys.v")) == []


def test_hook_is_installed_with_the_kit_and_sourced_only_when_present():
    gp = (HERE / "gen_phys.py").read_text()
    assert '"ot_lec_synth_guidance.tcl", "ot_lec_synth_guidance.py"' in gp
    kr = (CF / "ot_keep_regs.tcl").read_text()
    assert "ot_lec_synth_guidance.tcl" in kr and "file isfile $ot_lsg_tcl" in kr
    t = (CF / "ot_lec_synth_guidance.tcl").read_text()
    assert "design -push-copy" in t and "design -pop" in t and 'OT_LEC_SYNTH_GUIDANCE) ne "0"' in t
    assert '"ot_lec_synth_guidance_bg.tcl"' in gp
    sc = (CF / "ot_synth_canon.tcl").read_text()
    assert "ot_lsgbg_start" in sc and sc.index("ot_lsgbg_start }") < sc.index("source $::env(SCRIPTS_DIR)/synth.tcl") < sc.index("{ ot_lsgbg_join }")


# ------------------------------------------------------------------------------------------------ docker
def _have_image():
    if not shutil.which("docker"):
        return False
    return subprocess.run(["docker", "image", "inspect", lec.IMAGE], capture_output=True).returncode == 0


needs_image = pytest.mark.skipif(not _have_image(), reason="needs docker + the ORFS image")

RTL = """module lsg_t(input clk, input [3:0] d, input e, output [3:0] o1, output [3:0] o2, output k, output [1:0] v,
             output p);
  reg [3:0] a, b; reg c; reg [1:0] vv; reg q;
  always @(posedge clk) begin a <= d; b <= d; c <= 1'b0; vv <= {2{e}}; q <= e & d[0]; end
  assign o1 = a; assign o2 = b ^ {4{c}}; assign k = c; assign v = vv; assign p = q;
endmodule
"""
SEQ_LIB = "/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_SEQ_RVT_TT_nldm_220123.lib"


def _docker(work, script, env=(), cf=None):
    uid = f"{os.getuid()}:{os.getgid()}"
    cmd = ["docker", "run", "--rm", "-u", uid, "-v", f"{work}:/work", "-v", f"{cf or CF}:/cf:ro"]
    for k, v in env:
        cmd += ["-e", f"{k}={v}"]
    return subprocess.run(cmd + [lec.IMAGE, "bash", "-lc", script], capture_output=True, text=True, timeout=900)


def test_every_kit_generator_that_copies_the_hook_ships_the_emitter():
    # COORD 506f8ff 11-29: guidance LEC is the default for every new sign-off LEC -- a generator that copies
    # ot_keep_regs.tcl into its kit copies the record emitter with it (gen_phys does it through KEEP_REGS_HOOK)
    root = Path(__file__).resolve().parents[2]
    gens = ["physical/die_plan/hbm_arch_cores/gen_core_kit_hbm.py", "physical/die_plan/s81/cores/legacy/gen_core_kit_legacy.py",
            "physical/die_plan/qwen_compute/cores/legacy/gen_core_kit_qc.py", "tools/s81_head/prepare_head_native_l4.py"]
    for g in gens:
        src = (root / g).read_text()
        assert '"ot_lec_synth_guidance.tcl", "ot_lec_synth_guidance.py"' in src, g
    gp = (root / "tools/die_plan/gen_phys.py").read_text()
    assert '"ot_lec_synth_guidance.tcl", "ot_lec_synth_guidance.py"' in gp


def test_guidance_and_synth_records_are_on_by_default(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_LEC_GUIDANCE", raising=False)
    monkeypatch.delenv("OT_LEC_SYNTH_GUIDANCE", raising=False)
    net = tmp_path / "6_final.v"; net.write_text("module m; endmodule\n")
    (tmp_path / lec.SYNTH_GUIDANCE_FILE).write_text(lec.SYNTH_GUIDANCE_END + "0\n")
    assert any(Path(x).name == lec.SYNTH_GUIDANCE_FILE for x in lec.guidance_paths(tmp_path, netlist=net))


def _synth_kit(tmp_path, env=(), hook="/cf/ot_keep_regs.tcl", copy=(), inline=True):
    """a kit synthesised the ORFS way (canonicalize hook, synth -flatten, rename -wire, dfflibmap) in the image"""
    k = tmp_path / "kit"
    res = k / "run" / "results" / "asap7" / "lsg_t" / "base"
    (k / "rtl").mkdir(parents=True)
    res.mkdir(parents=True)
    (k / "rtl" / "lsg_t.v").write_text(RTL)
    for f in copy:
        shutil.copy(f, k / Path(f).name)
    (k / "config.mk").write_text("export DESIGN_NAME = lsg_t\nexport PLATFORM = asap7\n"
                                 "export VERILOG_FILES = /work/rtl/lsg_t.v\nexport VERILOG_INCLUDE_DIRS = /work/rtl\n"
                                 "export VERILOG_DEFINES = -DSYNTHESIS\n")
    tcl = (f"yosys read_verilog /work/rtl/lsg_t.v\nyosys hierarchy -check -top lsg_t\n"
           f"yosys write_rtlil /work/before.il\nsource {hook}\nyosys write_rtlil /work/after.il\n"
           f"yosys synth -flatten -top lsg_t -run :fine\nyosys synth -top lsg_t -run fine: -noabc\n"
           f"yosys rename -wire\nyosys opt -purge\nyosys dfflibmap -liberty {SEQ_LIB}\nyosys opt\n"
           f"yosys setundef -zero\nyosys splitnets\nyosys opt_clean -purge\n"
           f"yosys write_verilog -noattr -nohex -nodec /work/run/results/asap7/lsg_t/base/1_2_yosys.v\n")
    (k / "synth.tcl").write_text(tcl)
    r = _docker(k, "yosys -q -c /work/synth.tcl",
                [("RESULTS_DIR", "/work/run/results/asap7/lsg_t/base"), ("DESIGN_NAME", "lsg_t")]
                + ([("OT_LSG_INLINE", "1")] if inline else []) + list(env))
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
    return k, res, r.stdout + r.stderr


@needs_image
def test_hook_emits_records_and_leaves_the_canonical_design_unchanged(tmp_path):
    k, res, log = _synth_kit(tmp_path)
    assert "OT_LEC_SYNTH_GUIDANCE:" in log
    recs = lec.load_guidance([res / lec.SYNTH_GUIDANCE_FILE])
    kinds = {r["kind"] for r in recs}
    assert {"merge", "constant"} <= kinds and all(r["step"] == "synth" for r in recs)
    merged = {x for r in recs if r["kind"] == "merge" for x in [r["keep"]] + r["merged"]}
    assert {"reg:a[0]", "reg:b[0]", "reg:vv[0]", "reg:vv[1]"} <= merged
    assert any(r["kind"] == "constant" and r["reg"] == "reg:c" for r in recs)
    assert not (res / "ot_lec_synth_regmap.json").exists()
    # OFF: no records, and the canonical RTLIL synth reads is the same design as with the emitter (only the yosys
    # autoidx counter line moves: the emitter works on a copy)
    off = tmp_path / "off"
    off.mkdir()
    k0, res0, _ = _synth_kit(off, env=[("OT_LEC_SYNTH_GUIDANCE", "0")])
    assert not (res0 / lec.SYNTH_GUIDANCE_FILE).exists()
    strip = lambda p: [x for x in p.read_text().splitlines() if not x.startswith("autoidx ")]
    assert strip(k / "after.il") and strip(k / "after.il") == strip(k0 / "after.il")


@needs_image
def test_hook_without_the_emitter_installed(tmp_path):
    # a kit generator that copies only ot_keep_regs.tcl: the hook skips the emitter, synthesis is unaffected
    k2 = tmp_path / "k2"
    k2.mkdir()
    k, res, log = _synth_kit(k2, hook="/work/ot_keep_regs.tcl", copy=[CF / "ot_keep_regs.tcl"])
    assert not (res / lec.SYNTH_GUIDANCE_FILE).exists()


def _lec(kit, env=None):
    e = dict(os.environ, **(env or {}))
    r = subprocess.run([sys.executable, str(HERE / "lec.py"), str(kit), "--mem", "4"], capture_output=True,
                       text=True, timeout=900, env=e)
    return r.returncode, json.loads((kit / "lec" / "lec.json").read_text())


@needs_image
def test_lec_proves_the_synthesised_kit_through_the_synth_records(tmp_path):
    k, res, _ = _synth_kit(tmp_path)
    rc, r = _lec(k)
    assert rc == 0 and r["verdict"] == "EQUIVALENT", r.get("reason")
    s = r["guidance"]["synth"]
    assert s["applied"] >= 6 and r["guidance"]["records"] >= 6 and not r["guidance"]["errors"]
    assert r["mapping"]["counts"].get("guidance", 0) >= 6      # the folded registers are mapped by the records
    # MUTANT: a record that claims vv[1] was folded into a[0] (vv[1] = e, a[0] = d): GUIDANCE FAIL, exit 1
    p = res / lec.SYNTH_GUIDANCE_FILE
    recs = [json.loads(x) for x in p.read_text().splitlines() if not x.startswith("#")]
    bad = [x for x in recs if not (x["kind"] == "merge" and "reg:vv[1]" in [x["keep"]] + x["merged"])]
    bad.append(_srec("merge", keep="reg:a[0]", merged=["reg:b[0]", "reg:vv[1]"]))     # survivor: the kept one
    p.write_text("".join(json.dumps(x) + "\n" for x in bad) + lec.SYNTH_GUIDANCE_END + f"{len(bad)}\n")
    rc, r = _lec(k)
    assert rc == 1 and r["verdict"] == "GUIDANCE FAIL" and r["guidance"]["errors"]


def test_synth_names_with_unnamed_generate_scopes_resolve(tmp_path, monkeypatch):
    """the synthesis frontend names an unnamed generate scope 'genblk1.'; lec.py keys drop it"""
    L = _design(tmp_path)
    recs = [_srec("merge", keep="genblk1.a", merged=["genblk2.b"]), _srec("constant", reg="genblk1.c", value=0)]
    g, rec = _stage_g(tmp_path, monkeypatch, L, recs)
    assert not rec["guidance"]["errors"] and rec["guidance"]["synth"]["applied"] == 2
    assert L.hyp[("gold", "ff:u_dut.b")] == ("eq", "gold", "ff:u_dut.a", 0)


def test_synth_names_follow_the_gold_alias_rekey(tmp_path, monkeypatch):
    """Lec re-keys a gold register to the alias name the gate flop carries; a synth record naming the RTL register
    resolves through that re-key"""
    L = _design(tmp_path)
    L.gp["ff:u_dut.b2"] = L.gp.pop("ff:u_dut.b")
    L.gc["ff:u_dut.b2"] = L.gc.pop("ff:u_dut.b")
    L.aliased = ["ff:u_dut.b->ff:u_dut.b2"]
    L.gonly = sorted(set(L.gp) - set(L.tp))
    g, rec = _stage_g(tmp_path, monkeypatch, L, [_srec("merge", keep="a", merged=["b"])])
    assert not rec["guidance"]["errors"] and rec["guidance"]["synth"]["applied"] == 1
    assert L.hyp[("gold", "ff:u_dut.b2")] == ("eq", "gold", "ff:u_dut.a", 0)


# ------------------------------------------------------------------------------------------------ physical-only cells
def test_physical_only_cells_are_ignored(tmp_path):
    """an odb write_verilog keeps tap / filler / decap instances (no function): lec.py drops them, as commercial LEC
    does; an instance of such a cell with a signal pin connected is an error, never dropped"""
    net = tmp_path / "x.v"
    net.write_text("module t(a, y);\n  input a; output y;\n"
                   "  TAPCELL_ASAP7_75t_R TAP_TAPCELL_ROW_0_1 ();\n"
                   "  FILLERxp5_ASAP7_75t_R FILLER_0_0 (.VDD(VDD),\n    .VSS(VSS));\n"
                   "  DECAPx10_ASAP7_75t_R DECAP_3 ();\n"
                   "  BUFx2_ASAP7_75t_R u_b (.A(a), .Y(y));\nendmodule\n")
    rec = {}
    out = lec.physical_cell_strip(str(net), tmp_path, rec)
    t = Path(out).read_text()
    assert rec["physical_cells_ignored"]["n"] == 3 and "TAPCELL" not in t and "FILLER" not in t and "DECAP" not in t
    assert "BUFx2_ASAP7_75t_R u_b (.A(a), .Y(y));" in t and t.rstrip().endswith("endmodule")
    clean = tmp_path / "c.v"
    clean.write_text("module t(a, y);\n  input a; output y;\n  BUFx2_ASAP7_75t_R u_b (.A(a), .Y(y));\nendmodule\n")
    assert lec.physical_cell_strip(str(clean), tmp_path, {}) == str(clean)
    # MUTANT: a 'decap' that drives logic is not physical-only
    bad = tmp_path / "b.v"
    bad.write_text("module t(a, y);\n  DECAPx1_ASAP7_75t_R d (.A(a),\n .Y(y));\nendmodule\n")
    with pytest.raises(lec.LecError):
        lec.physical_cell_strip(str(bad), tmp_path, {})


def test_keep_tracks_proved_synth_rename_without_reusing_flop(tmp_path, monkeypatch):
    # VE_M x_nf[3] and x_nfe capture the same data. Only x_nf[3] is kept.
    src, dst = "add.lane[0].add.u.x_nf[3]", "add.lane[0].add.u.x_nfe"
    a, b = "ff:u_dut." + src, "ff:u_dut." + dst
    gold = _aig(tmp_path, "gold", [2, 2], [src, dst])
    gate = _aig(tmp_path, "gate", [2], [src])
    L = lec.Lec(*gold, *gate)
    g, rec = _stage_g(tmp_path, monkeypatch, L, [
        _srec("rename", **{"from": "reg:" + src, "to": "reg:" + dst})])
    assert not rec["guidance"]["errors"] and a not in L.tp and b in L.tp
    m, _ = L.build()
    status = _sim_prove(m)
    hyp = "hyp:gold:" + a
    assert status == {b: "proved", hyp: "proved"}
    keep = tmp_path / "gold.keep"
    keep.write_text(a[3:] + "\n")
    aliases = tmp_path / "gold.aliases.json"
    aliases.write_text(json.dumps({"modules": {lec.WRAP: {"netnames": {
        a[3:]: {"bits": [10]}, b[3:]: {"bits": [11]}}}}}))
    # A record alone is not evidence. Both separately proved obligations matter.
    assert lec.kept_wire_alias_copies(L, [a], aliases) == set()
    assert lec.kept_registers(L, keep, status)[1] == []
    assert L.kept_alias_unassigned == []
    for key in (b, hyp):
        for verdict in ("differs", "unproven", None):
            wrong = dict(status)
            if verdict is None:
                del wrong[key]
            else:
                wrong[key] = verdict
            assert lec.kept_wire_alias_copies(L, [a], aliases, wrong) == set()
    assert lec.kept_wire_alias_copies(L, [a, b], aliases, status) == {b}
    L.hyp["gold", a] = ("eq", "gold", b, 1)
    assert lec.kept_wire_alias_copies(L, [a], aliases, status) == set()


@pytest.mark.parametrize("gate_next,src_next,failed", [(3, 2, "gate"), (2, 3, "gold")])
def test_keep_rejects_wrong_synth_rename(tmp_path, monkeypatch, gate_next, src_next, failed):
    gold = _aig(tmp_path, "gold", [src_next, 2], ["a", "b"])
    gate = _aig(tmp_path, "gate", [gate_next], ["a"])
    L = lec.Lec(*gold, *gate)
    _stage_g(tmp_path, monkeypatch, L, [_srec("rename", **{"from": "reg:a", "to": "reg:b"})])
    a, b = "ff:u_dut.a", "ff:u_dut.b"
    # Retain the proposed relation in the miter even when refinement dropped it.
    L.hyp["gold", a] = ("eq", "gold", b, 0)
    m, _ = L.build()
    status = _sim_prove(m)
    assert status[b if failed == "gate" else "hyp:gold:" + a] == "differs"
    aliases = tmp_path / "gold.aliases.json"
    aliases.write_text(json.dumps({"modules": {lec.WRAP: {"netnames": {}}}}))
    assert lec.kept_wire_alias_copies(L, [a], aliases, status) == set()


def test_keep_synth_rename_shared_representative(tmp_path, monkeypatch):
    # The actual VE_M lane 0 miter has four kept x_nf bits and an unkept x_nfe.
    prefix = "add.lane[0].add.u."
    names = [prefix + f"x_nf[{i}]" for i in range(4)]
    alias = prefix + "x_nfe"
    L = lec.Lec(*_aig(tmp_path, "gold", [2]*5, names + [alias]),
                *_aig(tmp_path, "gate", [2]*4, names))
    _stage_g(tmp_path, monkeypatch, L, [
        _srec("rename", **{"from": "reg:" + names[3], "to": "reg:" + alias})])
    keys = ["ff:u_dut." + n for n in names]
    src, dst, rep = keys[3], "ff:u_dut." + alias, keys[0]
    assert L.hyp["both", dst] == L.hyp["gold", src] == ("eq", "gold", rep, 0)
    status = _sim_prove(L.build()[0])
    aliases = tmp_path / "gold.aliases.json"
    aliases.write_text(json.dumps({"modules": {lec.WRAP: {"netnames": {}}}}))
    match = lambda proof: lec.kept_wire_alias_copies(L, keys, aliases, proof)
    assert match(status) == set(keys)
    for point in [rep, dst, "hyp:gold:" + src, "hyp:both:" + dst, "hyp:bothg:" + dst]:
        assert status[point] == "proved"
        assert src not in match({k: v for k, v in status.items() if k != point})
        assert src not in match({**status, point: "differs"})
    L.hyp["both", dst] = ("eq", "gold", rep, 1)
    assert src not in match(status)
    L.hyp["both", dst] = ("eq", "gold", rep, 0)
    L.tp[dst] = L.tp[rep]
    assert src not in match(status)


# ------------------------------------------------------------------------------------------------ LSG-BG: emitter beside synthesis
def _bg_kit(tmp_path, env=(), cf=None, join_expected=True):
    """canonicalize stage (hook, write 1_1 rtlil) then the real ot_synth_canon.tcl around a stubbed flow synth.tcl"""
    k = tmp_path / "bgkit"
    res = k / "run" / "results" / "asap7" / "lsg_t" / "base"
    (k / "rtl").mkdir(parents=True)
    (k / "scripts").mkdir()
    res.mkdir(parents=True)
    (k / "rtl" / "lsg_t.v").write_text(RTL)
    (k / "c.tcl").write_text("yosys read_verilog /work/rtl/lsg_t.v\nyosys hierarchy -check -top lsg_t\nsource /cf/ot_keep_regs.tcl\n"
                             "yosys write_rtlil /work/run/results/asap7/lsg_t/base/1_1_yosys_canonicalize.rtlil\n")
    (k / "scripts" / "synth.tcl").write_text(
        "yosys read_rtlil $::env(RESULTS_DIR)/1_1_yosys_canonicalize.rtlil\n"
        "yosys synth -flatten -top lsg_t -run :fine\nyosys synth -top lsg_t -run fine: -noabc\nyosys rename -wire\n"
        f"yosys opt -purge\nyosys dfflibmap -liberty {SEQ_LIB}\nyosys opt\nyosys setundef -zero\nyosys splitnets\n"
        "yosys opt_clean -purge\nyosys write_verilog -noattr -nohex -nodec $::env(RESULTS_DIR)/1_2_yosys.v\n")
    e = [("RESULTS_DIR", "/work/run/results/asap7/lsg_t/base"), ("DESIGN_NAME", "lsg_t"), ("SCRIPTS_DIR", "/work/scripts"),
         ("YOSYS_EXE", "yosys")] + list(env)
    r1 = _docker(k, "yosys -q -c /work/c.tcl", e, cf)
    assert r1.returncode == 0, r1.stdout[-2000:] + r1.stderr[-2000:]
    assert not (res / lec.SYNTH_GUIDANCE_FILE).exists()      # canonicalize no longer runs the emitter
    r2 = _docker(k, "yosys -c /cf/ot_synth_canon.tcl", e, cf)
    assert r2.returncode == 0, r2.stdout[-2000:] + r2.stderr[-2000:]
    return k, res, r2.stdout + r2.stderr


@needs_image
def test_background_emitter_gives_the_same_records_and_the_same_netlist(tmp_path):
    inl = tmp_path / "inl"; inl.mkdir()
    _, res_i, _ = _synth_kit(inl)                         # old inline form
    bg = tmp_path / "bg"; bg.mkdir()
    k, res, log = _bg_kit(bg)
    assert "started in the background" in log and "OT_LEC_SYNTH_GUIDANCE:" in log.split("started in the background", 1)[1]
    assert (res / lec.SYNTH_GUIDANCE_FILE).read_bytes() == (res_i / lec.SYNTH_GUIDANCE_FILE).read_bytes()
    assert not list(res.glob("*.done")) and not (res / "ot_lsg_input.rtlil").exists() and not (res / "ot_lec_synth_regmap.json").exists()
    off = tmp_path / "off"; off.mkdir()
    k0, res0, _ = _bg_kit(off, env=[("OT_LEC_SYNTH_GUIDANCE", "0")])
    assert not (res0 / lec.SYNTH_GUIDANCE_FILE).exists()
    assert (res / "1_2_yosys.v").read_bytes() == (res0 / "1_2_yosys.v").read_bytes()          # netlist byte-equal
    assert (res / "1_1_yosys_canonicalize.rtlil").read_bytes() == (res0 / "1_1_yosys_canonicalize.rtlil").read_bytes()


def _cf_copy(tmp_path, name, edit):
    d = tmp_path / name
    shutil.copytree(CF, d)
    edit(d)
    return d


@needs_image
def test_mutants_of_the_background_launch_are_caught(tmp_path):
    # MUTANT 1: the launcher never starts the emitter -> no records
    def no_start(d):
        f = d / "ot_synth_canon.tcl"
        f.write_text(f.read_text().replace("ot_lsgbg_start }", "}"))
    a = tmp_path / "a"; a.mkdir()
    _, res, _ = _bg_kit(a, cf=_cf_copy(tmp_path, "cf1", no_start))
    assert not (res / lec.SYNTH_GUIDANCE_FILE).exists()
    # MUTANT 2: nobody joins the emitter -> the result line (and the guarantee the file is complete) is missing
    def no_join(d):
        f = d / "ot_synth_canon.tcl"
        f.write_text(f.read_text().replace("{ ot_lsgbg_join }", "{ }"))
    b = tmp_path / "b"; b.mkdir()
    _, _, log = _bg_kit(b, cf=_cf_copy(tmp_path, "cf2", no_join))
    assert "started in the background" in log and "no records" not in log
    assert log.count("OT_LEC_SYNTH_GUIDANCE:") == 1


@needs_image
def test_failing_background_emitter_never_fails_synthesis(tmp_path):
    def broken(d):
        (d / "ot_lec_synth_guidance.py").write_text("raise SystemExit(3)\n")
    a = tmp_path / "a"; a.mkdir()
    k, res, log = _bg_kit(a, cf=_cf_copy(tmp_path, "cf3", broken))
    assert "no records written" in log and not (res / lec.SYNTH_GUIDANCE_FILE).exists()
    assert (res / "1_2_yosys.v").stat().st_size > 0


@needs_image
def test_kit_without_the_launcher_keeps_the_inline_emitter(tmp_path):
    # the hbm / legacy / qc / head generators install the emitter but not ot_synth_canon.tcl / the launcher
    assert "ot_lec_synth_guidance_bg.tcl" in (CF / "ot_lec_synth_guidance.tcl").read_text()
    cf = tmp_path / "cf"; shutil.copytree(CF, cf); (cf / "ot_lec_synth_guidance_bg.tcl").unlink()
    k = tmp_path / "kit"
    res = k / "run" / "results" / "asap7" / "lsg_t" / "base"
    (k / "rtl").mkdir(parents=True); res.mkdir(parents=True)
    (k / "rtl" / "lsg_t.v").write_text(RTL)
    (k / "c.tcl").write_text("yosys read_verilog /work/rtl/lsg_t.v\nyosys hierarchy -check -top lsg_t\nsource /cf/ot_keep_regs.tcl\n")
    r = _docker(k, "yosys -q -c /work/c.tcl", [("RESULTS_DIR", "/work/run/results/asap7/lsg_t/base"), ("DESIGN_NAME", "lsg_t")], cf)
    assert r.returncode == 0, r.stderr[-1500:]
    assert (res / lec.SYNTH_GUIDANCE_FILE).stat().st_size > 0


# ------------------------------------------------------------------------------------------------ review #1135 follow-ups
def test_lec_refuses_incomplete_synth_guidance(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_LEC_SYNTH_GUIDANCE", raising=False)
    monkeypatch.delenv("OT_LEC_SYNTH_GUIDANCE_LEGACY", raising=False)
    net = tmp_path / "1_2_yosys.v"; net.write_text("module m; endmodule\n")
    f = tmp_path / lec.SYNTH_GUIDANCE_FILE
    rec = json.dumps(_srec("constant", reg="c", value=0)) + "\n"
    f.write_text(rec + lec.SYNTH_GUIDANCE_END + "1\n")
    assert lec.guidance_paths(tmp_path, netlist=net) == [f]
    f.write_text(rec + rec)                                         # killed emitter: no marker
    with pytest.raises(lec.LecError, match="no end marker"):
        lec.guidance_paths(tmp_path, netlist=net)
    f.write_text(rec + rec + lec.SYNTH_GUIDANCE_END + "1\n")      # marker disagrees with the body
    with pytest.raises(lec.LecError, match="truncated or edited"):
        lec.guidance_paths(tmp_path, netlist=net)
    f.write_text(rec)
    monkeypatch.setenv("OT_LEC_SYNTH_GUIDANCE_LEGACY", "1")         # explicit opt-in for pre-marker files
    assert lec.guidance_paths(tmp_path, netlist=net) == [f]
    monkeypatch.delenv("OT_LEC_SYNTH_GUIDANCE_LEGACY")
    monkeypatch.setenv("OT_LEC_SYNTH_GUIDANCE", "0")                # switched off: the file is not even read
    assert lec.guidance_paths(tmp_path, netlist=net) == []


def test_converter_writes_marker_and_renames_only_when_complete(tmp_path):
    js = tmp_path / "r.json"
    js.write_text(json.dumps({"modules": {"t": {"attributes": {"top": 1}, "netnames": {}, "cells": {}}}}))
    out = tmp_path / "o.jsonl"
    assert LSG.main([str(js), str(out), "--top", "t"]) == 0
    assert out.read_text().splitlines()[-1] == LSG.END_MARK + "0" and not (tmp_path / "o.jsonl.tmp").exists()
    # MUTANT guard: a converter that dies mid-write leaves the destination untouched (no half file under the final name)
    out.unlink()
    real = LSG.json.dumps
    def boom(*a, **k):
        raise KeyboardInterrupt
    LSG.records = lambda *a, **k: ([{"kind": "x"}] * 3, {"merged": 0, "constant": 0, "renamed": 0, "register_bits": 0})
    LSG.json.dumps = boom
    try:
        with pytest.raises(KeyboardInterrupt):
            LSG.main([str(js), str(out)])
    finally:
        LSG.json.dumps = real
    assert not out.exists()


def _kill_emitter_cf(tmp_path, name):
    """an emitter that writes half the file (no marker, no rename) and is SIGKILLed, like an OOM kill"""
    def broken(d):
        (d / "ot_lec_synth_guidance.py").write_text(
            "import os, signal, sys\nout = sys.argv[2]\nopen(out, 'w').write('{\"schema\": \"opentallas.lec_guidance.v1\"}\\n' * 5)\n"
            "os.kill(os.getpid(), signal.SIGKILL)\n")
    return _cf_copy(tmp_path, name, broken)


@needs_image
def test_killed_emitter_that_wrote_half_leaves_no_usable_file(tmp_path):
    a = tmp_path / "a"; a.mkdir()
    # NOTE the broken emitter writes straight to the final name (it does not use the converter's tmp+rename): the join must
    # still remove what it left, and lec.py must refuse it if it were still there
    k, res, log = _bg_kit(a, cf=_kill_emitter_cf(tmp_path, "cfk"))
    assert not (res / lec.SYNTH_GUIDANCE_FILE).exists(), "half file survived"
    assert (res / "1_2_yosys.v").stat().st_size > 0
    half = res / lec.SYNTH_GUIDANCE_FILE
    half.write_text('{"schema": "opentallas.lec_guidance.v1"}\n' * 5)
    with pytest.raises(lec.LecError, match="no end marker"):
        lec._check_synth_guidance_complete(half)


@needs_image
def test_stale_file_never_survives_a_run_that_writes_none(tmp_path):
    for i, (env, drop_rtlil) in enumerate([([("OT_LEC_SYNTH_GUIDANCE", "0")], False), ([], True)]):
        d = tmp_path / f"s{i}"; d.mkdir()
        k = d / "bgkit"
        # build the kit by hand: canonicalize stage once, then plant a stale file and rerun only the synth stage
        k2, res, _ = _bg_kit(d)
        stale = res / lec.SYNTH_GUIDANCE_FILE
        stale.write_text("stale\n")
        if drop_rtlil:
            (res / "1_1_yosys_canonicalize.rtlil.bak").write_bytes((res / "1_1_yosys_canonicalize.rtlil").read_bytes())
        e = [("RESULTS_DIR", "/work/run/results/asap7/lsg_t/base"), ("DESIGN_NAME", "lsg_t"), ("SCRIPTS_DIR", "/work/scripts"),
             ("YOSYS_EXE", "yosys")] + env
        # the stub flow synth.tcl reads the rtlil; for the missing-input case point it at the backup
        script = "yosys -c /cf/ot_synth_canon.tcl"
        if drop_rtlil:
            (k2 / "scripts" / "synth.tcl").write_text((k2 / "scripts" / "synth.tcl").read_text().replace(
                "1_1_yosys_canonicalize.rtlil", "1_1_yosys_canonicalize.rtlil.bak"))
            (res / "1_1_yosys_canonicalize.rtlil").unlink()
            (res / "ot_lsg_input.rtlil").unlink(missing_ok=True)
        r = _docker(k2, script, e)
        assert r.returncode == 0, r.stdout[-1500:] + r.stderr[-1500:]
        assert not stale.exists(), f"stale file survived (case {i})"
        if drop_rtlil:
            assert "not started" in r.stdout + r.stderr and "missing" in r.stdout + r.stderr


@needs_image
def test_memory_guard_skips_the_emitter_with_a_log_line(tmp_path):
    a = tmp_path / "a"; a.mkdir()
    k, res, log = _bg_kit(a, env=[("OT_LSG_MIN_AVAIL_GB", "100000000")])
    assert "not started, MemAvailable" in log and not (res / lec.SYNTH_GUIDANCE_FILE).exists()
    assert (res / "1_2_yosys.v").stat().st_size > 0


@needs_image
def test_memory_cap_kills_an_emitter_that_needs_more_and_synthesis_goes_on(tmp_path):
    a = tmp_path / "a"; a.mkdir()
    k, res, log = _bg_kit(a, env=[("OT_LSG_MAX_GB", "0.01")])
    assert "memory cap" in log and "ended without a result" in log, log[-1500:]
    assert not (res / lec.SYNTH_GUIDANCE_FILE).exists()
    assert (res / "1_2_yosys.v").stat().st_size > 0
