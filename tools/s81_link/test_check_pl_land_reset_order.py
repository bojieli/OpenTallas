"""Controls of check_pl_land_reset_order.py on a small hand-written netlist: one writer / reader pair from a shared async
reset synchroniser.  Each mutant moves one side's reset by register stages and must FAIL for the named order."""
import check_pl_land_reset_order as C

R = "$paramod$a\\ot_pl_land_local_r"
W = "$paramod$b\\ot_pl_land_local_w"


def inv_flop(name, ck, d, q, typ="DFFHQNx1_ASAP7_75t_R"):
    return [f"  wire {q}_n, {q};\n", f"  {typ} {name}  (\n", f"    .CLK({ck}),\n", f"    .D({d}),\n", f"    .QN({q}_n)\n", "  );\n",
            f"  INVx1_ASAP7_75t_R {name}_i  (\n", f"    .A({q}_n),\n", f"    .Y({q})\n", "  );\n"]


def side(mod, extra):
    head = [f"module \\{mod} (ck, rsi, bank);\n", "  input ck;\n", "  input rsi;\n", f"  {'input' if extra == 'r' else 'output'} bank;\n"]
    return head + inv_flop("\\rq$_DFF_P_ ", "ck", "rsi", "rq") + ["endmodule\n"]


def netlist():
    top = ["module top(clk, rst);\n", "  input clk;\n", "  input rst;\n", "  wire bank;\n"]
    top += inv_flop("\\sync$_DFF_PN0_ ", "clk", "rst", "s", "DFFASRHQNx1_ASAP7_75t_R")
    top += inv_flop("\\leaf$_DFF_P_ ", "clk", "s", "l")
    for mod, inst in ((W, "u_w"), (R, "u_r")):
        top += [f"  \\{mod}  {inst}  (\n", "    .bank(bank),\n", "    .ck(clk),\n", "    .rsi(l)\n", "  );\n"]
    return side(W, "w") + side(R, "r") + top + ["endmodule\n"]


def rtlil(K=2, bias=0, rvld=1):
    return [f"module {R}\n", f"  parameter \\D 4\n", f"  parameter \\K {K}\n", f"  parameter \\EPOCH_BIAS {bias}\n",
            f"  parameter \\RVLD {rvld}\n", "end\n"]


def run(net, rtl=None):
    return C.check(net, rtl or rtlil(), verbose=False)


def mutant(inst, stages):
    _, d, _ = run(netlist())
    return run(C.mutate(netlist(), d, (inst,), stages))[0]


def test_equal_depth_passes():
    assert run(netlist())[0] == []


def test_reader_one_stage_late_fails_assertion_order():
    assert any("ASSERTION" in e for e in mutant("u_r", 1))


def test_writer_two_stages_late_fails_release_order():
    e = mutant("u_w", 2)
    assert any("RELEASE" in x for x in e) and not any("ASSERTION" in x for x in e)


def test_bias_at_k_fails_release_order():
    assert any("RELEASE" in e for e in run(netlist(), rtlil(K=1, bias=1))[0])


def test_define_off_is_not_a_pass():
    assert run(netlist(), rtlil(rvld=0))[0]
