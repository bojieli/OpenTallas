"""NEGEDGE-SEAM: extraction from small netlists, the die gate, and planted-fault controls."""
import json

import pytest

import negedge_seam_gate as G
import unit_port_edges as U

LIB = '''library (l) {
  cell (core) {
    pin (clk) { direction : input; clock : true; }
    bus (q) { direction : output;
      timing () { related_pin : "clk"; timing_type : falling_edge; } }
    pin (d) { direction : input;
      timing () { related_pin : "clk"; timing_type : setup_falling; } }
  }
}
'''


def netlist(tmp_path, name, body, ports='input clk;\n input a;\n output y;'):
    p = tmp_path / (name + '.v')
    p.write_text('module %s (clk, a, y);\n %s\n%s\nendmodule\n' % (name, ports, body))
    return str(p)


def edges(tmp_path, name, body, macros=None):
    return U.extract(netlist(tmp_path, name, body), macros or {}, name)


def flop(cell, d, q, clk='clk'):
    return ' %s_ASAP7_75t_R u_%s (.CLK(%s), .D(%s), .QN(%s));' % (cell, q, clk, d, q)


def plan(*types):
    return {'partitions': [{'name': 'u%d' % i, 'type': t} for i, t in enumerate(types)],
            'ports': [{'id': 'c%d' % i, 'width': 1, 'src': {'part': 'u%d' % i, 'bus': 'y'},
                       'dst': {'part': 'u%d' % (i + 1), 'bus': 'a'}} for i in range(len(types) - 1)]}


def run(tmp_path, p, *units):
    d = tmp_path / 'edges'
    d.mkdir(exist_ok=True)
    for u in units:
        (d / (u['unit'] + '.json')).write_text(json.dumps(u))
    pf = tmp_path / 'plan.json'
    pf.write_text(json.dumps(p))
    out = tmp_path / 'r.json'
    rc = G.main(['--plan', str(pf), '--edges', str(d), '--json', str(out)])
    return rc, json.loads(out.read_text())


def test_labels(tmp_path):
    u = edges(tmp_path, 'm', flop('DFFLQNx1', 'a', 'y'))
    assert u['ports']['a']['bits']['0'] == 'F' and u['ports']['y']['bits']['0'] == 'F'
    u = edges(tmp_path, 'm', flop('DFFHQNx1', 'a', 'y'))
    assert u['ports']['a']['bits']['0'] == 'R' and u['ports']['y']['bits']['0'] == 'R'
    # a rising flop on an inverted clock is falling
    u = edges(tmp_path, 'm', ' INVx1_ASAP7_75t_R i (.A(clk), .Y(ckn));\n' + flop('DFFHQNx1', 'a', 'y', 'ckn'))
    assert u['ports']['y']['bits']['0'] == 'F'
    u = edges(tmp_path, 'm', ' DLLx1_ASAP7_75t_R l (.CLK(clk), .D(a), .Q(y));')
    assert u['ports']['y']['bits']['0'] == 'F:latch' and u['ports']['a']['bits']['0'] == 'R:latch'


def test_macro_edges_from_lib(tmp_path):
    (tmp_path / 'c.lib').write_text(LIB)
    U.main(['libs', '--out', str(tmp_path / 'm.json'), str(tmp_path / 'c.lib')])
    macros = json.loads((tmp_path / 'm.json').read_text())
    u = edges(tmp_path, 'm', ' core c (.clk(clk), .d(a), .q(y));', macros)
    assert u['ports']['a']['bits']['0'] == 'F:macro' and u['ports']['y']['bits']['0'] == 'F:macro'
    u = edges(tmp_path, 'm', ' core c (.clk(clk), .d(a), .q(y));')
    assert all(v.startswith('UNK:') for p in ('a', 'y') for v in u['ports'][p]['bits'].values())


def test_disagreeing_views_are_dropped(tmp_path):
    (tmp_path / 'c.lib').write_text(LIB)
    (tmp_path / 'r.lib').write_text(LIB.replace('falling_edge', 'rising_edge'))
    assert U.lib_merge([str(tmp_path / 'c.lib'), str(tmp_path / 'r.lib')]) == ({}, {'core'})
    U.main(['libs', '--out', str(tmp_path / 'm.json'), str(tmp_path / 'c.lib'), '--fallback', str(tmp_path / 'r.lib')])
    assert json.loads((tmp_path / 'm.json').read_text())['core']['q']['edges'] == ['F']


def test_bus_expressions_and_hierarchy(tmp_path):
    p = tmp_path / 'h.v'
    p.write_text("""module leaf (ck, d, q);
 input ck;
 input [1:0] d;
 output [1:0] q;
 DFFLQNx1_ASAP7_75t_R f0 (.CLK(ck), .D(d[0]), .QN(q[0]));
 DFFHQNx1_ASAP7_75t_R f1 (.CLK(ck), .D(d[1]), .QN(q[1]));
endmodule
module top (clk, a, y);
 input clk;
 input [1:0] a;
 output [1:0] y;
 wire [1:0] w;
 assign w = a;
 leaf u (.ck(clk), .d({w[1], w[0]}), .q(y));
endmodule
""")
    u = U.extract(str(p), {}, 'top')
    assert u['ports']['a']['bits'] == {'0': 'F', '1': 'R'}
    assert u['ports']['y']['bits'] == {'0': 'F', '1': 'R'}


def test_gate_and_planted_fault(tmp_path):
    a = edges(tmp_path, 'A', flop('DFFHQNx1', 'a', 'y'))
    b = edges(tmp_path, 'B', flop('DFFLQNx1', 'a', 'y'))
    rc, r = run(tmp_path, plan('A', 'B'), a, b)
    assert rc == 0 and r['status'] == {'PASS': 1, 'FAIL': 0, 'UNKNOWN': 0}
    # planted fault 1: the connection is mutated so a falling output drives the falling input
    rc, r = run(tmp_path, plan('B', 'B'), b)
    assert rc == 1 and r['status']['FAIL'] == 1
    # planted fault 2: the edge table of the driver is mutated to falling
    a['ports']['y']['bits']['0'] = 'F'
    rc, r = run(tmp_path, plan('A', 'B'), a, b)
    assert rc == 1 and r['rows'][0]['bits']['fail'] == 1


def test_unknown_is_never_passed(tmp_path):
    a = edges(tmp_path, 'A', flop('DFFHQNx1', 'a', 'y'))
    rc, r = run(tmp_path, plan('A', 'nonetlist'), a)
    assert rc == 2 and r['status'] == {'PASS': 0, 'FAIL': 0, 'UNKNOWN': 1}
    assert r['unit_types_with_netlist'] == 1 and r['unit_types'] == 2


def test_feedthrough_is_followed_to_the_real_flop(tmp_path):
    f = edges(tmp_path, 'F', flop('DFFLQNx1', 'a', 'y'))
    w = edges(tmp_path, 'W', ' BUFx2_ASAP7_75t_R b (.A(a), .Y(y));')
    assert w['ports']['y']['bits']['0'] == 'THRU:a' and w['ports']['a']['bits']['0'] == 'THRU:y'
    rc, r = run(tmp_path, plan('F', 'W', 'F'), f, w)
    assert rc == 1 and r['status']['FAIL'] == 2


def sink(tmp_path, body):
    """A falling-flop driver into a unit B made of `body`; the gate's exit code and result."""
    a = edges(tmp_path, 'A', flop('DFFLQNx1', 'a', 'y'))
    b = edges(tmp_path, 'B', body)
    return run(tmp_path, plan('A', 'B'), a, b)


def test_empty_label_in_a_table_is_not_a_pass(tmp_path):
    a = edges(tmp_path, 'A', flop('DFFHQNx1', 'a', 'y'))
    b = edges(tmp_path, 'B', flop('DFFHQNx1', 'a', 'y'))
    for label in ('', 'F?', 'R|'):
        a['ports']['y']['bits']['0'] = label
        rc, r = run(tmp_path, plan('A', 'B'), a, b)
        assert rc == 2 and r['status'] == {'PASS': 0, 'FAIL': 0, 'UNKNOWN': 1}, label


def test_output_of_a_combinational_loop_is_not_a_pass(tmp_path):
    loop = edges(tmp_path, 'A', ' BUFx2_ASAP7_75t_R b0 (.A(n), .Y(y));\n BUFx2_ASAP7_75t_R b1 (.A(y), .Y(n));')
    assert loop['ports']['y']['bits']['0'] == 'UNK:no-endpoint'
    b = edges(tmp_path, 'B', flop('DFFLQNx1', 'a', 'y'))
    rc, r = run(tmp_path, plan('A', 'B'), loop, b)
    assert rc == 2 and r['status']['PASS'] == 0


def test_input_that_only_feeds_a_loop_is_not_open(tmp_path):
    rc, r = sink(tmp_path, ' AND2x2_ASAP7_75t_R g0 (.A(a), .B(m), .Y(n));\n BUFx2_ASAP7_75t_R g1 (.A(n), .Y(m));')
    assert rc == 2 and r['status']['PASS'] == 0


@pytest.mark.parametrize('body', [
    ' reg q;\n always @(negedge clk) q <= a;\n assign y = q;',
    ' DFFLQNx1_ASAP7_75t_R #(.P(1)) f (.CLK(clk), .D(a), .QN(y));',
    ' DFFLQNx1_ASAP7_75t_R f (y, clk, a);',
    ' DFFHQNx1_ASAP7_75t_R f (.CLK(~clk), .D(a), .QN(y));',
    ' wire ck;\n assign ck = ~clk;\n DFFHQNx1_ASAP7_75t_R f (.CLK(ck), .D(a), .QN(y));',
    ' wire w; assign w = a; DFFLQNx1_ASAP7_75t_R f (.CLK(clk), .D(w), .QN(y))',
    '`ifdef NEG\n DFFLQNx1_ASAP7_75t_R f (.CLK(clk), .D(a), .QN(y));\n`endif',
], ids=['always', 'parameters', 'positional', 'inverted-pin', 'inverting-assign', 'no-semicolon', 'ifdef'])
def test_unread_statement_is_not_a_pass(tmp_path, body):
    rc, r = sink(tmp_path, body)
    assert rc != 0 and r['status']['PASS'] == 0


def test_long_bad_expression_is_rejected_quickly(tmp_path):
    rc, r = sink(tmp_path, ' assign y = ' + 'a_long_signal_name' * 20 + ' ~ a;')
    assert rc != 0 and r['status']['PASS'] == 0


def test_statements_sharing_a_line_are_all_read(tmp_path):
    body = (' (* keep *) wire w; /* two\n lines ; */ wire v; assign w = a; assign v = w;'
            ' DFFLQNx1_ASAP7_75t_R f (.CLK(clk), .D(v), .QN(y)); // tail ; comment')
    u = edges(tmp_path, 'B', body)
    assert u['unparsed'] == 0 and u['ports']['a']['bits']['0'] == 'F'


def test_unread_statement_does_not_hide_a_found_fail(tmp_path):
    a = edges(tmp_path, 'A', flop('DFFLQNx1', 'a', 'y'))
    b = edges(tmp_path, 'B', flop('DFFLQNx1', 'a', 'y') + '\n initial $stop;')
    assert b['unparsed'] == 1
    rc, r = run(tmp_path, plan('A', 'B'), a, b)
    assert rc == 1 and r['status']['FAIL'] == 1


def test_table_from_the_old_extractor_is_not_a_pass(tmp_path):
    a = edges(tmp_path, 'A', flop('DFFHQNx1', 'a', 'y'))
    b = edges(tmp_path, 'B', flop('DFFHQNx1', 'a', 'y'))
    del a['format']
    rc, r = run(tmp_path, plan('A', 'B'), a, b)
    assert rc == 2 and r['status']['PASS'] == 0


@pytest.mark.parametrize('body', [
    # a clock buffer with its input left off (seen in signed netlists), an empty connection, and a flop with no clock
    ' BUFx2_ASAP7_75t_R b (.Y(n));\n' + flop('DFFHQNx1', 'a', 'y', 'n'),
    ' BUFx2_ASAP7_75t_R b (.A(), .Y(n));\n' + flop('DFFHQNx1', 'a', 'y', 'n'),
    ' DFFHQNx1_ASAP7_75t_R u (.CLK(), .D(a), .QN(y));',
])
def test_flop_with_no_clock_is_not_a_pass(tmp_path, body):
    u = edges(tmp_path, 'm', body)
    for p in ('a', 'y'):
        assert u['ports'][p]['bits']['0'].startswith('UNK:')
    rc, r = run(tmp_path, plan('m', 'm'), u)
    assert rc == 2 and r['status']['PASS'] == 0
