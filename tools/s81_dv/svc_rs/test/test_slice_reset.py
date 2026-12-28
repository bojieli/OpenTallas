"""Slice reset: the as-built die source holds buffers, and exchange_slice_reset.py changes one kit or refuses."""
import importlib.util
import json
import re
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('exchange_slice_reset', HERE.parent / 'exchange_slice_reset.py')
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)
DIE = HERE.parents[3] / 'physical/die_plan/s81/bind/asbuilt/die_j6_h8_gp1076.v'
T = 'svc_hi_dsdv_svc_rs__t1'
BOUND = '''module s81p_x_bound (input wire clk, input wire rst_n);
    wire [0:0] w_rinv_Y;
    ot_dp_st #(.W(2)) u_bout (.clk(clk), .rst_n(rst_n), .d({q, w_rinv_Y[0]}));
    // as-built rinv_rsv_01
    INVx2_ASAP7_75t_R u_rinv (
        .A(rst_n),
        .Y(w_rinv_Y)
    );
    // as-built u_rsv_01.u.g_pc[0].u_pc
    pc #(.W(4)) u_pc (
        .ck(clk),
        .rst(w_rinv_Y[0])
    );
endmodule
'''
LIB = '''module pc #(parameter W = 1) (input wire ck, input wire rst);
    reg r; wire rl = rst;  // alias
    always @(posedge ck or negedge rst) if (!rst) r <= 1'b0; else r <= 1'b1;
    kreg #(.W(1), .R(1)) u_k [1:0] (.clk(ck), .rst_n(rl));
endmodule
module kreg #(parameter W = 1, parameter R = 0) (input wire clk, input wire rst_n);
    reg q; always @(posedge clk or negedge rst_n) if (!rst_n) q <= 1'b0; else q <= 1'b1;
endmodule
'''
CELLS = 'module BUFx8_ASAP7_75t_R (input A, output Y); assign Y = A; endmodule\nmodule INVx2_ASAP7_75t_R (input A, output Y); assign Y = ~A; endmodule\n'


def kit(tmp, type_=T, bound=BOUND, lib=LIB, cells=CELLS):
    k = tmp / type_
    (k / 'rtl').mkdir(parents=True)
    names = {f's81p_{type_}_bound.sv': bound, 'lib.sv': lib, 'cells_used.v': cells}
    for n, t in names.items():
        (k / 'rtl' / n).write_text(t)
    (k / 'config.mk').write_text('export VERILOG_FILES = ' + ' '.join(f'/work/rtl/{n}' for n in names) + '\n')
    return k, k / f'rtl/s81p_{type_}_bound.sv'


def refused(k, f, match, capsys):
    before = f.read_bytes()
    assert ex.main([str(k)]) == 1
    assert re.search(match, capsys.readouterr().out)
    assert f.read_bytes() == before and not (k / ex.RECORD).exists()


@pytest.mark.parametrize('name', ['u_rinv', 'u_rinv_rsv_01'])
def test_one_cell_changes_and_the_linked_original_stays(tmp_path, capsys, name):
    k, f = kit(tmp_path, bound=BOUND.replace('u_rinv (', name + ' ('))
    (tmp_path / 'bind.sv').hardlink_to(f)
    old = f.read_text()
    assert ex.main([str(k)]) == 0
    assert 'GREEN rinv_rsv_01 INVx2 -> BUFx8' in capsys.readouterr().out
    assert f.read_text() == old.replace(ex.OLD, ex.NEW) and (tmp_path / 'bind.sv').read_text() == old
    r = json.loads((k / ex.RECORD).read_text())
    assert r['before'] == ex.sha(old.encode()) and r['after'] == ex.sha(f.read_bytes())
    (k / 'kit_env_provenance.json').write_text('{}')
    assert ex.main([str(k)]) == 0 and 'already exchanged' in capsys.readouterr().out


def test_half_without_the_cell(tmp_path, capsys):
    plain = re.sub(r'    // as-built rinv.*?\);\n', '', BOUND, flags=re.S)
    k, _ = kit(tmp_path, T + '_rs', plain)
    assert ex.main([str(k)]) == 0 and 'has no reset cell, as the map says' in capsys.readouterr().out
    k, f = kit(tmp_path, T, plain)
    refused(k, f, 'expected exactly 1', capsys)
    k, f = kit(tmp_path, 'svc_hi_dsdv_svc_rs__t6_rs', BOUND)
    refused(k, f, 'the map gives it to the other half', capsys)


@pytest.mark.parametrize('old,new,match', [
    ('rinv_rsv_01\n', 'rinv_rsv_03\n', 'is slice 1'), ('INVx2_ASAP7_75t_R u', 'INVx4_ASAP7_75t_R u', 'expected INVx2'),
    ('INVx2_ASAP7_75t_R u', 'BUFx8_ASAP7_75t_R u', 'does not say so'), ('.A(rst_n)', '.A(rst)', 'hangs on rst'),
    ('endmodule', '    INVx2_ASAP7_75t_R u_b (.A(q), .Y(z));\nendmodule', 'used 2 times')])
def test_other_netlists_are_refused(tmp_path, capsys, old, new, match):
    refused(*kit(tmp_path, bound=BOUND.replace(old, new)), match, capsys)


@pytest.mark.parametrize('old,new', [
    ('negedge rst_n) if (!rst_n)', 'posedge rst_n) if (rst_n)'),                  # two levels down, behind an alias
    ('negedge rst) if (!rst)', 'posedge rst) if (rst)')])
def test_active_high_reader_is_refused(tmp_path, capsys, old, new):
    assert old in LIB
    refused(*kit(tmp_path, lib=LIB.replace(old, new)), 'not clearly active-low', capsys)


def test_late_foreign_and_unsealed_kits_are_refused(tmp_path, capsys):
    k, f = kit(tmp_path / 'a')
    (k / 'kit_env_provenance.json').write_text('{}')
    refused(k, f, 'too late', capsys)
    k, f = kit(tmp_path / 'b')
    f.rename(tmp_path / 'away.sv')
    f.symlink_to(tmp_path / 'away.sv')
    refused(k, f, 'outside the kit', capsys)
    k, f = kit(tmp_path / 'c')
    (k / 'kit_rtl_paths.json').write_text(json.dumps(dict(input_closure=dict(files={f.name: dict(sha256='00')}))))
    refused(k, f, 'not the sealed source', capsys)
    refused(*kit(tmp_path / 'd', cells=''), 'no model of BUFx8', capsys)


def test_netlist_after_synthesis(tmp_path, capsys):
    k, _ = kit(tmp_path)
    n = tmp_path / 'n.v'
    for cell, rc in (('BUFx8_ASAP7_75t_R', 0), ('BUFx12f_ASAP7_75t_R', 0), ('INVx2_ASAP7_75t_R', 1), ('', 1)):
        n.write_text(f'  {cell} \\u_bound.u_rinv  (.A(a),\n .Y(b));\n' if cell else 'module x; endmodule\n')
        assert ex.main([str(k), '--netlist', str(n)]) == rc


@pytest.mark.skipif(not DIE.exists(), reason='sparse checkout')
def test_as_built_source_has_buffers():
    cells = re.findall(r'\b(\w+) rinv_rsv_(\d\d) \(', DIE.read_text())
    assert cells == [(ex.NEW, f'{i:02d}') for i in range(16)]
