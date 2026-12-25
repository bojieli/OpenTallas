"""SOFTCS-ALIAS-1225: synthesis names the flop of a one-bit slice (the valid bits of an S81 leaf bank) after another alias of its output
wire; the bank's cell glob misses it and the flop was placed freely (32 per leaf kit).  bank_alias.py finds it, is_soft_cs_banks seats it."""
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import soft_cs_placement as S

HERE = Path(__file__).resolve().parent
RTL = '''module s81p_t_bound (input clk);
    wire [1:0] w_b_1_Q;
    wire [1:0] w_b_2_Y;
    wire [1:0] w_v_1_Q;
    wire [1:0] w_v_2_Y;
    wire [0:0] w_7_Y;
    wire [0:0] w_8_Y;
    wire [0:0] w_9_Y;
    (* keep = 1 *) reg [1:0] g_u_b_gd_s_1_u_src_b0_q;
    (* keep = 1 *) reg [1:0] g_u_b_gd_s_1_u_src_a0_q;
    assign w_b_1_Q = g_u_b_gd_s_1_u_src_b0_q;
    assign w_v_1_Q = g_u_b_gd_s_1_u_src_a0_q;
    assign w_b_2_Y = w_b_1_Q[1:0];
    assign w_v_2_Y = w_v_1_Q[1:0];
    assign w_7_Y = w_v_2_Y[0];
    assign w_8_Y = w_v_2_Y[1] && w_9_Y[0];
    assign w_9_Y = 1'b1;
    always @(posedge clk) g_u_b_gd_s_1_u_src_b0_q <= w_9_Y;
    always @(posedge clk) g_u_b_gd_s_1_u_src_a0_q <= w_9_Y;
    leafcell u_c (.a(w_b_2_Y[0]), .v(w_7_Y[0]), .w(w_8_Y[0]));
endmodule
'''
FLOPS = ['g_u_b_gd_s_1_u_src_b0_q[0]', 'w_7_Y', 'w_8_Y']       # b0_q[1] drives nothing: removed; the valid bits renamed
BANK = '{{g_u_b_gd_s_1_u} {*u_b_gd_s_1_u_*} {{1.08 0} {3.24 0} {5.4 0} {7.56 0}} 1.08 0.27}'


def kit(tmp_path, flops=FLOPS):
    (tmp_path / 'rtl').mkdir()
    (tmp_path / 'rtl' / 's81p_t_bound.sv').write_text(RTL)
    (tmp_path / '1_synth_odb.v').write_text('module t;\n' + ''.join(' DFFHQNx1_ASAP7_75t_R \\u_bound.%s$_DFF_P_ (.CLK(clk), .D(d), .QN(q));\n' % f for f in flops) + 'endmodule\n')
    (tmp_path / 'istations.tcl').write_text('is_soft_cs_banks {' + BANK + '}\n')
    r = subprocess.run([sys.executable, str(HERE / 'bank_alias.py'), str(tmp_path), '--write'], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def test_alias_removed_gate_and_unused_bit(tmp_path):
    rc, out = kit(tmp_path)
    assert rc == 0, out
    t = (tmp_path / 'istations_alias.tcl').read_text()
    assert '{u_bound.w_7_Y$_DFF_P_}' in t and '{u_bound.w_8_Y$_DFF_P_}' in t
    assert 'is_soft_unused [dict create {g_u_b_gd_s_1_u} {{g_u_b_gd_s_1_u_src_b0_q[1]}}]' in t
    assert hashlib.sha256((tmp_path / '1_synth_odb.v').read_bytes()).hexdigest() in t


def test_unexplained_bit_stops_and_writes_nothing(tmp_path):
    rc, out = kit(tmp_path, FLOPS[:1] + ['other', 'w_8_Y'])
    assert rc == 1 and 'src_a0_q[0]' in out and 'FAIL' in out
    assert not (tmp_path / 'istations_alias.tcl').exists()


MOCK = r'''
set ff_dbu 1000; set ff_sw 54; set ff_x0 0; set ff_y0 0; set ff_x1 100000; set ff_y1 100000; set ff_rh 270
set ff_orient [dict create 0 R0 270 MX]; set ff_explicit_occ {}
set is_n 0; set is_fh stderr
set LOC {}
proc ff_hits_explicit {args} {return 0}
proc M_FF {op} { switch $op { getName {return DFFHQNx1} getWidth {return 1080} getHeight {return 270} isBlock {return 0} } }
proc mkinst {nm} {
  set c I_[string map {. _ [ _ ] _ $ _} $nm]
  proc $c {op args} "global LOC; switch \$op { getName {return {$nm}} getMaster {return M_FF} setLocation {dict set LOC {$nm} \$args} default {} }"
  return $c
}
proc ff_blk {op} { global INSTS; if {$op eq "getInsts"} {return $INSTS}; return {} }
set ff_blk ff_blk
'''


def place(tmp_path, body=S.LEGACY_TCL, pre='', alias=True):
    insts = ' '.join('[mkinst {u_bound.%s$_DFF_P_}]' % f for f in FLOPS)
    code = MOCK + 'set INSTS [list %s]\n' % insts + body + pre + 'if {[catch {\n'
    code += (S.ALIAS_TCL.replace('/work', str(tmp_path)) if alias else '') + 'is_soft_cs_banks {' + BANK + '}\n'
    code += '} err]} {puts "ERR:$err"; exit 1}\ndict for {k v} $LOC {puts "AT $k [join $v { }]"}\n'
    r = subprocess.run(['tclsh'], input=code, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


tcl = pytest.mark.skipif(not shutil.which('tclsh'), reason='no tclsh')
COMPLETE = 'set ::env(OT_SOFT_CS_COMPLETE) 1\n'


@tcl
@pytest.mark.parametrize('body', [S.LEGACY_TCL, S.TCL])
def test_alias_flops_take_sites_of_their_bank(tmp_path, body):
    kit(tmp_path)
    rc, out = place(tmp_path, body, COMPLETE)
    assert rc == 0, out
    at = dict(re.findall(r'^AT (\S+) (\d+) 0$', out, re.M))
    assert len(at) == 3 and {'u_bound.w_7_Y$_DFF_P_', 'u_bound.w_8_Y$_DFF_P_'} <= set(at)
    assert set(at.values()) <= {'1080', '3240', '5400', '7560'}


@tcl
def test_short_bank_without_file_stops_when_required(tmp_path):
    rc, out = place(tmp_path, pre=COMPLETE)
    assert rc == 1 and 'g_u_b_gd_s_1_u: 1 flops' in out, out
    rc, out = place(tmp_path)                                   # switch off: as before
    assert rc == 0 and 'OT_SOFT_CS_MERGED' in out, out


@tcl
def test_file_of_another_netlist_is_refused(tmp_path):
    kit(tmp_path)
    with open(tmp_path / '1_synth_odb.v', 'a') as f:
        f.write('// new synthesis\n')
    rc, out = place(tmp_path)
    assert rc == 1 and 'belongs to netlist' in out, out


@tcl
def test_alias_not_in_the_database_is_refused(tmp_path):
    kit(tmp_path)
    p = tmp_path / 'istations_alias.tcl'
    p.write_text(p.read_text().replace('w_7_Y', 'w_6_Y'))
    rc, out = place(tmp_path)
    assert rc == 1 and 'alias flop not in the netlist' in out, out


def test_kit_without_banks_is_unchanged():
    assert S.emit([]) == []


def test_call_stays_its_own_line():
    row = dict(id='b', cell_glob='*b*', bit_sites_um=[[0, 0]], bit_site_cell_um=[1.08, 0.27])
    out = S.emit([row])
    assert len(out) == 2 and out[1].startswith('is_soft_cs_banks {') and 'istations_alias.tcl' in out[0]
