"""core_input_lockup on grouped hard cores and the bit-by-bit audit of the finished RTL (su_l0 12-25: 0 of 760 latches, rc 0)."""
import copy
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as N

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind  # noqa: E402
import core_input_lockup_rtl as LK  # noqa: E402
from qc_su_lane_cut import cut  # noqa: E402
from test_qc_su_lane_cut import fixture  # noqa: E402

GRP = "qfd_qc_su_lane_w_l0"
HC = dict(inst="u_lane0", module=GRP, bound_group={"members": []})


def plan(modules=None, **kw):
    cfg = dict(modules={GRP: ["c_i"]} if modules is None else modules, all=True, pipe=1, pipe_except=["c_i"])
    cfg.update(kw)
    return dict(clock=dict(core_input_lockup=cfg), partition_types={"t0": dict(hard_cores=[HC])})


@pytest.fixture(scope="module")
def grouped():
    core, frame, _ = cut(fixture(), 0)
    return core, frame


# ---- emission on a grouped core

def test_grouped_core_gets_one_latch_per_bit_and_nothing_else_changes(grouped):
    _, frame = grouped
    text, rec = LK.emit_group(plan(), "t0", HC, frame)
    assert rec == dict(inst="u_lane0", module=GRP, port="c_i", width=8, latched=8, excepted=0)
    assert "ot_dp_lk #(.W(8)) u_lk_nk_u_lane0_c_i (.clk(clk), .d({x_q[7], x_q[6]" in text
    assert LK.audit_type(plan(), "t0", text, [HC]) == []
    a, b = frame.splitlines(), text.splitlines()
    assert len(b) == len(a) + 2                                       # the wire and the latch; the hookup line is the only other change
    assert [x for x in a if x not in b] == [x for x in a if " u_lane0 (" in x]


@pytest.mark.parametrize("p", [{}, {"clock": {}}, plan(modules={"other": ["c_i"]}), plan(**{"except": ["t0"]}), plan(all=False, types=["t1"])])
def test_not_requested_is_byte_identical(grouped, p):
    assert LK.emit_group(p, "t0", HC, grouped[1]) == (grouped[1], None)
    assert LK.audit_type(p, "t0", grouped[1], [HC]) == []


def test_bit_exceptions_keep_order(grouped):
    p = plan(latch_except={GRP: ["c_i[0]", "c_i[3]"]})
    text, rec = LK.emit_group(p, "t0", HC, grouped[1])
    assert (rec["latched"], rec["excepted"]) == (6, 2) and "ot_dp_lk #(.W(6))" in text
    pin = re.search(r"\.c_i\(\{([^}]*)\}\)", text)[1].split(", ")[::-1]
    d = re.search(r"\.d\(\{([^}]*)\}\)", text)[1].split(", ")[::-1]
    assert [d[int(re.search(r"\[(\d+)\]", x)[1])] if x.startswith("lk_") else x for x in pin] == [f"x_q[{i}]" for i in range(8)]
    assert LK.audit_type(p, "t0", text, [HC]) == []
    assert LK.audit_type(plan(), "t0", text, [HC])                    # the same RTL under the plan without exceptions
    with pytest.raises(LK.LockupError, match="outside"):
        LK.emit_group(plan(latch_except={GRP: ["c_i[8]"]}), "t0", HC, grouped[1])
    text, rec = LK.emit_group(plan(latch_except={GRP: ["c_i[7]"]}), "t0", HC, grouped[1])
    assert rec["latched"] == 7


@pytest.mark.parametrize("kw", [dict(no_latch=["t0"]), dict(latch_except={GRP: ["c_i"]})])
def test_declared_without_latch_is_unchanged_and_accepted(grouped, kw):
    text, rec = LK.emit_group(plan(**kw), "t0", HC, grouped[1])
    assert text == grouped[1] and rec["latched"] == 0 and rec["excepted"] == 8
    assert LK.audit_type(plan(**kw), "t0", text, [HC]) == []


@pytest.mark.parametrize("p,why", [
    (plan(pipe_except=[]), "pipe register"),
    (plan(modules={GRP: ["c_i", "rst_n"]}), "cannot carry a lockup"),
    (plan(latch_except={GRP: ["c_i[0]"]}, latch_except_hb4={GRP: {"c_i[0]": 3}}), "hb4")])
def test_what_a_group_input_cannot_carry_is_refused(grouped, p, why):
    with pytest.raises(LK.LockupError, match=why):
        LK.emit_group(p, "t0", HC, grouped[1])


def test_bad_frames_are_refused(grouped):
    f = grouped[1]
    with pytest.raises(LK.LockupError, match="0 group instances"):
        LK.emit_group(plan(), "t0", HC, f.replace(" u_lane0 (", " u_lane1 ("))
    with pytest.raises(LK.LockupError, match="constant"):
        LK.emit_group(plan(), "t0", HC, f.replace(".c_i({x_q[7]", ".c_i({1'b0"))
    with pytest.raises(LK.LockupError, match="taken"):
        LK.emit_group(plan(), "t0", HC, f.replace("endmodule", "    wire lk_u_lane0_c_i;\nendmodule"))
    with pytest.raises(LK.LockupError, match="clk"):
        LK.emit_group(plan(), "t0", HC, f.replace("u_lane0 (.clk(clk)", "u_lane0 (.clk(clk_c1)"))


# ---- bind.py's own path: bound_groups.materialize puts it in, records it, and the finished file is audited

def _materialize(tmp_path, monkeypatch, p):
    import bound_groups as G
    import reset_tree as RT
    (tmp_path / "rtl/physical").mkdir(parents=True)
    src = fixture().replace(".rst_n(rst_n)", ".rst_n(rst_n_t10)").replace("    wire [7:0] x_q;", "    wire rst_n_t10;\n    wire [7:0] x_q;")
    src = src.replace("leaf u_u_head0 (", "leaf #(.MEMORY_ALIGNMENT(3)) u_u_head0 (")
    core, _, _ = cut(src, 0)
    (tmp_path / "rtl/physical" / (GRP + ".sv")).write_text(core)
    hc = dict(inst="u_lane0", module=GRP, bound_group=dict(memory_alignment=3, members=[
        dict(inst="u_%s0" % k, module="leaf", reset_pin="rst_n") for k in ("exp", "head", "lrly", "rcp", "rsq")]))
    tree = dict(relays=[dict(q="rst_n_t3", depth=4), dict(q="rst_n_t10", depth=4)], core_resets=[dict(inst="u_lane0", tap=10)])
    monkeypatch.setattr(RT, "for_type", lambda *a: tree)
    monkeypatch.setattr(RT, "leaf_tap", lambda *a: 3)
    B = N(types={"t0": dict(hard_cores=[hc])}, base=str(tmp_path), extra_lib=[], plan=p, wavefront_plan=lambda: 1)
    f = tmp_path / "t0.sv"
    f.write_text(src)
    G.materialize(B, "t0", f)
    return B, f, hc


def test_materialize_emits_records_and_passes_the_audit(tmp_path, monkeypatch):
    p = plan()
    B, f, hc = _materialize(tmp_path, monkeypatch, p)
    assert "u_lk_nk_u_lane0_c_i" in f.read_text()
    assert B.bound_group_records["t0"][0]["core_input_lockup"]["latched"] == 8
    assert B.lockup_seen == {GRP} and B.typed_lockup_seen == {("t0", GRP)}
    assert LK.audit(p, "t0", f, [hc]) == []
    f.write_text(f.read_text().replace("lk_u_lane0_c_i[5], ", "x_q[5], ", 1))
    assert "1 of 8 bits: no lockup latch (first bit 5" in LK.audit(p, "t0", f, [hc])[0]


def test_materialize_without_the_row_is_unchanged(tmp_path, monkeypatch):
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    B0, f0, _ = _materialize(tmp_path / "a", monkeypatch, {})
    B1, f1, _ = _materialize(tmp_path / "b", monkeypatch, plan(modules={"x": ["c_i"]}))
    assert f0.read_text() == f1.read_text() and "ot_dp_lk" not in f0.read_text()
    assert "core_input_lockup" not in B0.bound_group_records["t0"][0] and not hasattr(B1, "lockup_seen")


@pytest.mark.parametrize("jobs", ["1", "4"])
def test_the_emitter_audits_every_finished_file_serial_and_parallel(tmp_path, monkeypatch, jobs):
    """the real Binder.emit: the errors of forked emit workers reach the bind's own list too"""
    import test_bind_wavefront as W
    monkeypatch.setenv("OT_BIND_EMIT_J", jobs)
    monkeypatch.setattr(LK, "audit", lambda plan, tn, path, hc=(): [f"LOCKUP_NOT_EMITTED {tn}"] if "endmodule" in Path(path).read_text()[-60:] else ["EARLY"])
    b = W.emitter(W.plan())
    b.errors = []
    b.emit(tmp_path)
    assert len(b.types) > 1 and sorted(b.errors) == [f"LOCKUP_NOT_EMITTED {t}" for t in sorted(b.types)]


# ---- audit on the leaf form

LEAF = """module t (input wire clk, input wire rst_n);
    wire [3:0] s;
    (* keep = 1 *) wire rst_n_t8;
    wire [3:0] pq;
    wire [2:0] lk;
    wire pad;
    ot_dp_dly #(.W(4), .D(1)) u_pc_nk_u_t_d (.clk(clk), .d(s), .q(pq));  // pipe
    ot_dp_lk #(.W(3)) u_lk_nk_u_t_d (.clk(clk), .d({pq[3:2], pq[0]}), .q(lk));
    ot_dp_hd #(.W(1), .N(2)) u_hdly_lk_u_t_d_1 (.a(pq[1]), .y(pad));
    // as-built x
    leaf #(.P(1)) u_u_t (
        .clk(clk),
        .rst_n(rst_n_t8),
        .d({lk[2:1], pad, lk[0]})
    );
endmodule
"""


def leafplan(**kw):
    return plan(**{**dict(modules={"leaf": ["d"]}, pipe_except=[], latch_except={"leaf": ["d[1]"]}, latch_except_hb4={"leaf": {"d[1]": 2}}), **kw})


def test_leaf_form_passes():
    assert LK.audit_type(leafplan(), "t0", LEAF, [dict(inst="u_t", module="leaf")]) == []


@pytest.mark.parametrize("a,b,why", [
    ("lk[0]})", "pq[0]})", "1 of 4 bits: no lockup latch (first bit 0"),
    ("{lk[2:1], ", "{pq[3], lk[1], ", "1 of 4 bits: no lockup latch (first bit 3"),
    (".d(s), .q(pq)", ".d(s[2:0]), .q(pq[2:0])", "1-stage pipe register (first bit 3"),
    (".D(1)) u_pc_nk", ".D(2)) u_pc_nk", "4 of 4 bits: no 1-stage pipe register"),
    (".N(2)", ".N(1)", "no 2 x HB4 hold pad (first bit 1"),
    ("pad, lk[0]", "pq[1], lk[0]", "no 2 x HB4 hold pad (first bit 1"),
    ("u_lk_nk_u_t_d", "u_other", "3 of 4 bits: no lockup latch"),
    (".d({lk[2:1], pad, lk[0]})", ".e(s)", "no connected input d"),
    (".d({lk[2:1]", ".d({lk[2:1], ~s[0]", "cannot read the connection")])
def test_leaf_form_faults(a, b, why):
    assert LEAF.count(a) == 1
    got = LK.audit_type(leafplan(), "t0", LEAF.replace(a, b), [])
    assert len(got) == 1 and why in got[0] and got[0].startswith("LOCKUP_NOT_EMITTED t0")


def test_latch_where_the_plan_declares_none():
    got = LK.audit_type(leafplan(latch_except={"leaf": ["d[1]", "d[2]"]}), "t0", LEAF, [])
    assert "a latch on a bit declared without one (first bit 2" in got[0]


def test_link_pipe_after_the_latch_is_passed_through():
    t = LEAF.replace(".d({lk[2:1], pad, lk[0]})", ".d(lp)").replace(
        "    // as-built x", "    wire [3:0] lp;\n    ot_dp_dly #(.W(4), .D(3)) u_pc_lp_u_t_d_0 (.clk(clk), .d({lk[2:1], pad, lk[0]}), .q(lp));\n    // as-built x")
    assert LK.audit_type(leafplan(), "t0", t, []) == []
    assert LK.audit_type(leafplan(), "t0", t.replace("u_pc_lp_", "u_xx_"), [])


def test_fewer_bound_instances_than_planned_cores():
    hcs = [dict(inst="a", module="leaf"), dict(inst="b", module="leaf")]
    got = LK.audit_type(leafplan(), "t0", LEAF, hcs)
    assert len(got) == 1 and "on 2 hard core(s)" in got[0] and "holds 1 instance" in got[0]
    assert "holds 0 instance" in LK.audit_type(leafplan(), "t0", "module t;\nendmodule\n", hcs[:1])[0]
    # a plan name bound under another listed name (qfd_tile_nk_a0c -> romleaf) is counted, not refused
    p = leafplan(modules={"leaf": ["d"], "planname": ["d"]})
    assert LK.audit_type(p, "t0", LEAF, [dict(inst="a", module="planname")]) == []


def test_unreadable_file_is_an_error_and_absent_key_reads_nothing(tmp_path):
    assert "cannot be checked" in LK.audit(plan(), "t0", tmp_path / "none.sv")[0]
    assert LK.audit({}, "t0", tmp_path / "none.sv") == []


def test_a_row_that_names_nothing_is_an_error_in_a_full_bind():
    p = plan(modules={GRP: ["c_i"], "leaf": ["d"], "typo": ["d"]})
    got = LK.unmatched(p, {"leaf"}, True)
    assert len(got) == 1 and got[0].startswith("LOCKUP_NO_MATCH typo")
    assert LK.unmatched(p, {"leaf"}, False) == [] and LK.unmatched({}, set(), True) == []
    src = Path(bind.__file__).read_text()
    assert 'B.errors.extend(core_input_lockup_rtl.unmatched(B.plan, getattr(B, "lockup_seen", set()), not getattr(B, "probe_only", None))' in src


# ---- function: 0 cycles against the bind without the latch; the latch really holds the pin through the first half of the cycle

TB = """module tb;
    reg clk=0, rst_n=0; reg [7:0] x=0; wire [7:0] a, b;
    original ref0(clk,rst_n,x,a); grouped dut(clk,rst_n,x,b);
    always #5 clk=~clk;
    integer i; reg [7:0] held;
    initial begin
      repeat(3) @(posedge clk); #1 rst_n=1;
      for (i=0;i<256;i=i+1) begin
        @(posedge clk); #1 held=dut.u_lane0.c_i; x=i*7+3;            // new data right after the rising edge
        #2 if (dut.u_lane0.c_i!==held) $fatal(1,"pin moved in the high phase at %0d",i);
        @(negedge clk); #1 if (dut.u_lane0.c_i!==x) $fatal(1,"latch not open in the low phase at %0d",i);
        if (a!==b) $fatal(1,"lockup differs at %0d",i);
      end
      $display("LOCKUP LOCKSTEP PASS256"); $finish;
    end endmodule
"""
LEAF_V = """module leaf(input clk,rst_n,input [7:0] x,output reg [7:0] y);
    always @(posedge clk) if(!rst_n) y<=0; else y<={x[6:0],x[7]}^8'h49;
endmodule
"""


def _files(grouped, text):
    return LEAF_V + bind.ft_hop_lockup_cell() + fixture() + text.replace("module original(", "module grouped(") + grouped[0]


@pytest.mark.skipif(not shutil.which("iverilog"), reason="iverilog unavailable")
def test_simulation_lockstep_and_red_controls(tmp_path, grouped):
    def run(text, name):
        p, exe = tmp_path / (name + ".sv"), tmp_path / name
        p.write_text(_files(grouped, text) + TB)
        subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", str(exe), str(p)], check=True, capture_output=True, text=True)
        return subprocess.run(["vvp", str(exe)], capture_output=True, text=True)
    text, _ = LK.emit_group(plan(), "t0", HC, grouped[1])
    good = run(text, "good")
    assert good.returncode == 0 and "LOCKUP LOCKSTEP PASS256" in good.stdout, good.stdout
    assert "pin moved in the high phase" in run(grouped[1], "nolatch").stdout
    ck = "u_lk_nk_u_lane0_c_i (.clk(clk)"
    assert text.count(ck) == 1
    assert "pin moved in the high phase" in run(text.replace(ck, ck.replace("(clk)", "(~clk)")), "phase").stdout
    assert "latch not open in the low phase" in run(text.replace(ck, ck.replace("(clk)", "(1'b1)")), "shut").stdout
    swapped = text.replace("lk_u_lane0_c_i[1], lk_u_lane0_c_i[0]", "lk_u_lane0_c_i[0], lk_u_lane0_c_i[1]")
    assert swapped != text and run(swapped, "swap").returncode != 0


@pytest.mark.skipif(not shutil.which("yosys"), reason="yosys unavailable")
def test_formal_equivalence_with_the_latch_as_a_wire(tmp_path, grouped):
    """the LEC view of a lockup latch (lec.latch_to_wire, bind_verify stages 0) and a red control with two bits swapped"""
    wire = "module ot_dp_lk #(parameter integer W = 1) (input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);\nassign q = d;\nendmodule\n"

    def equal(text, name):
        p = tmp_path / (name + ".sv")
        p.write_text(LEAF_V + wire + fixture() + text.replace("module original(", "module grouped(") + grouped[0])
        ys = (f"read_verilog -sv {p}; hierarchy; proc; flatten; opt_clean; miter -equiv -flatten -make_outputs original grouped m; "
              "hierarchy -top m; opt; sat -verify -prove trigger 0 -seq 6 -tempinduct -set-init-zero -show-inputs m")
        return subprocess.run(["yosys", "-q", "-p", ys], capture_output=True, text=True).returncode == 0
    text, _ = LK.emit_group(plan(), "t0", HC, grouped[1])
    assert equal(text, "good")
    assert not equal(text.replace("lk_u_lane0_c_i[1], lk_u_lane0_c_i[0]", "lk_u_lane0_c_i[0], lk_u_lane0_c_i[1]"), "swap")
