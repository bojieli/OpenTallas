from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_preflight as kp


def kit(tmp_path, q='rst_rl_7', tree=True):
    (tmp_path/'config.mk').write_text('export DESIGN_NAME = top\nexport VERILOG_FILES = /work/top.sv\n')
    (tmp_path/'top.sv').write_text(f'module top; ot_dp_rrelay u_rrl_7 (.clk(clk), .d(d), .q({q})); endmodule\n')
    if tree:
        (tmp_path/'reset_tree.tcl').write_text('rtr_place rst_rl_7 {*u_rrl_7[./]*} 10 20 rrl:wire1\n')
    return tmp_path


def test_coherent(tmp_path):
    assert kp.reset_tree_coherence(kit(tmp_path)) == []


def test_renumbered_tree_mutant(tmp_path):
    errors = kp.reset_tree_coherence(kit(tmp_path, q='rst_n_t0'))
    assert len(errors) == 1 and 'rst_n_t0' in errors[0]


def test_missing_relay(tmp_path):
    k = kit(tmp_path)
    (k/'top.sv').write_text('module top; endmodule\n')
    assert 'MISSING/AMBIGUOUS' in kp.reset_tree_coherence(k)[0]


def test_other_module_same_name_ignored(tmp_path):
    k = kit(tmp_path)
    with (k/'top.sv').open('a') as f:
        f.write('module child; ot_dp_rrelay u_rrl_7 (.q(other)); endmodule\n')
    assert kp.reset_tree_coherence(k) == []


def test_no_tree_unchanged(tmp_path):
    assert kp.reset_tree_coherence(kit(tmp_path, tree=False)) == []


def test_start_relay(tmp_path):
    k = kit(tmp_path)
    (k/'top.sv').write_text('module top; ot_dp_rrelay u_srl_2 (.clk(clk), .d(d), .q(rn_rst_rl_2)); endmodule\n')
    (k/'reset_tree.tcl').write_text('rtr_place rn_rst_rl_2 {*u_srl_2[./]*} 10 20 rrl:wire1\n')
    assert kp.reset_tree_coherence(k) == []


# ---- dedicated registered reset-OUT relay (reset_tree.py DIE-S81-27) -------------------------------------------------
# Verbatim shape of PHY-BRIDGE kit k12 (phy_bridge__8_12 from the live S81 plan): u_rrl_188 drives the port rst_o_0, its
# sibling u_rrl_188_t carries the tap net rst_n_t24, reset_tree.tcl lines 240/241.
OUT_RTL = (
    'module top (input wire clk, output wire rst_o_0);\n'
    '  wire rst_rl_187; wire rst_n_t24;\n'
    '  ot_dp_rrelay u_rrl_187 (.clk(clk), .d(rst_rl_186), .q(rst_rl_187));  // wire tap None depth 17\n'
    '  ot_dp_rrelay u_rrl_188 (.clk(clk), .d(rst_rl_187), .q(rst_o_0));  // registered reset out rst_o_0\n'
    '  ot_dp_rrelay u_rrl_188_t (.clk(clk), .d(rst_rl_187), .q(rst_n_t24));  // tap-net copy\n'
    'endmodule\n')
OUT_TCL = ('rtr_place rst_n_t24 {*u_rrl_188[./]*} 3537.568 8.608 rrl:tap18\n'
           'rtr_place_opt rst_n_t24:copy {*u_rrl_188_t[./]*} 3537.568 8.608 rrl:tap18c\n')


def out_kit(tmp_path, rtl=OUT_RTL, tcl=OUT_TCL):
    (tmp_path/'config.mk').write_text('export DESIGN_NAME = top\nexport VERILOG_FILES = /work/top.sv\n')
    (tmp_path/'top.sv').write_text(rtl)
    (tmp_path/'reset_tree.tcl').write_text(tcl)
    return tmp_path


def test_out_relay_good_case(tmp_path):
    assert kp.reset_tree_coherence(out_kit(tmp_path)) == []


def test_out_relay_a_not_an_output_port(tmp_path):
    errs = kp.reset_tree_coherence(out_kit(tmp_path, rtl=OUT_RTL.replace('output wire rst_o_0', 'input wire rst_o_0')))
    assert len(errs) == 1 and '(a)' in errs[0]


def test_out_relay_b_no_sibling(tmp_path):
    rtl = OUT_RTL.replace('  ot_dp_rrelay u_rrl_188_t (.clk(clk), .d(rst_rl_187), .q(rst_n_t24));  // tap-net copy\n', '')
    errs = kp.reset_tree_coherence(out_kit(tmp_path, rtl=rtl))
    assert len(errs) == 1 and '(b)' in errs[0]


def test_out_relay_b_sibling_wrong_q(tmp_path):
    errs = kp.reset_tree_coherence(out_kit(tmp_path, rtl=OUT_RTL.replace('.q(rst_n_t24)', '.q(rst_n_t99)')))
    assert len(errs) == 1 and '(b)' in errs[0]


def test_out_relay_c_different_data_input(tmp_path):
    rtl = OUT_RTL.replace('u_rrl_188_t (.clk(clk), .d(rst_rl_187)', 'u_rrl_188_t (.clk(clk), .d(rst_rl_186)')
    errs = kp.reset_tree_coherence(out_kit(tmp_path, rtl=rtl))
    assert len(errs) == 1 and '(c)' in errs[0]


def test_out_relay_c_different_clock(tmp_path):
    rtl = OUT_RTL.replace('u_rrl_188_t (.clk(clk)', 'u_rrl_188_t (.clk(clk_t3)')
    errs = kp.reset_tree_coherence(out_kit(tmp_path, rtl=rtl))
    assert len(errs) == 1 and '(c)' in errs[0]


def test_out_relay_d_loose_glob(tmp_path):
    tcl = OUT_TCL.replace('{*u_rrl_188[./]*}', '{*u_rrl_188*}')
    errs = kp.reset_tree_coherence(out_kit(tmp_path, tcl=tcl))
    assert len(errs) == 1 and '(d)' in errs[0]


def test_out_relay_d_copy_row_missing(tmp_path):
    errs = kp.reset_tree_coherence(out_kit(tmp_path, tcl=OUT_TCL.splitlines(True)[0]))
    assert len(errs) == 1 and '(d)' in errs[0]


def test_out_relay_d_copy_other_site(tmp_path):
    errs = kp.reset_tree_coherence(out_kit(tmp_path, tcl=OUT_TCL.replace('3537.568 8.608 rrl:tap18c', '3000.0 8.608 rrl:tap18c')))
    assert len(errs) == 1 and '(d)' in errs[0]


def test_out_relay_d_extra_row_for_same_instance(tmp_path):
    errs = kp.reset_tree_coherence(out_kit(tmp_path, tcl=OUT_TCL + 'rtr_place rst_n_t3 {*u_rrl_188[./]*} 1 2 rrl:x\n'))
    assert errs and any('(d)' in e for e in errs)


def test_out_relay_d_glob_neighbour_instance(tmp_path):
    # u_rrl_1880 must never be covered by the u_rrl_188 rows: with the exact [./] anchor it is not, and the check proves it.
    rtl = OUT_RTL.replace('endmodule', '  ot_dp_rrelay u_rrl_1880 (.clk(clk), .d(rst_rl_187), .q(rst_rl_1880));\nendmodule')
    tcl = OUT_TCL + 'rtr_place rst_rl_1880 {*u_rrl_1880[./]*} 5 6 rrl:wire1\n'
    assert kp.reset_tree_coherence(out_kit(tmp_path, rtl=rtl, tcl=tcl)) == []


def test_out_q_not_rst_o_still_fails(tmp_path):
    errs = kp.reset_tree_coherence(out_kit(tmp_path, rtl=OUT_RTL.replace('.q(rst_o_0)', '.q(rst_x_0)')))
    assert len(errs) == 1 and 'rst_x_0' in errs[0] and '(' not in errs[0].split('q [')[1].split(']')[1][:3]


def test_key_equals_q_unchanged_for_out_named_net(tmp_path):
    # a normal row whose key is itself rst_o_0 keeps the old path
    k = out_kit(tmp_path, rtl='module top (input wire clk, output wire rst_o_0); ot_dp_rrelay u_rrl_5 (.clk(clk), .d(d), .q(rst_o_0)); endmodule\n',
                tcl='rtr_place rst_o_0 {*u_rrl_5[./]*} 1 2 rrl:x\n')
    assert kp.reset_tree_coherence(k) == []
