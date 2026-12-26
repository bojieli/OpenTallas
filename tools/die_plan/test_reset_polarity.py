"""reset_reader.py on small sources and reset_polarity.py on a small die, each fault planted."""
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from reset_reader import Reader                                              # noqa: E402

HEAD = 'module m(input wire clk, input wire r, input wire d, output reg q);\n'
KIDS = {'lo': HEAD.replace('module m', 'module lo') + 'always @(posedge clk or negedge r) if (!r) q<=0; else q<=d; endmodule',
        'hi': 'module hi(input clk, rst_n, d, output reg q); always @(posedge clk) if (rst_n) q<=0; else q<=d; endmodule'}
MACROS = {'OT_ARST': {'', 'or negedge'}, 'KID': {'lo'}}
FORMS = [
    ('low', 'wire [1:0] c = {1\'b0, W}; always @(posedge clk) if (!r) q<=c[0]; else q<=d;'),
    ('unknown', 'wire [1:0] c = {1\'b0, d}; always @(posedge clk) if (!r) q<=c[0]; else q<=d;'),
    ('data', 'wire g = clk & r; always @(posedge g) q<=d;'),
    ('low', 'wire g = clk & r; always @(posedge g or negedge r) if (!r) q<=0; else q<=d;'),
    ('unknown', 'wire i = r; always @(posedge clk or negedge r) if (!i) q<=0; else q<=d;'),
    ('low', 'always @(posedge clk or negedge r) if (!r) q<=0; else q<=d;'),
    ('low', "always @(posedge clk) if (!r) q<=1'b0; else q<=d;"),
    ('high', 'always @(posedge clk or posedge r) if (r) q<=0; else q<=d;'),
    ('high', 'always @(posedge clk) if (r) q<=0; else q<=d;'),
    ('high', "always @(posedge clk) if (r == 1'b1) q<=0; else q<=d;"),
    ('low', "always @(posedge clk) if (r == 1'b0) q<=0; else q<=d;"),
    ('unknown', 'always @(posedge clk) if (~r == 0) q<=0; else q<=d;'),
    ('high', "always @(posedge clk) if (~r == 1'b0) q<=0; else q<=d;"),
    ('high', 'always @(posedge clk) if (!r) q<=d; else q<=0;'),
    ('unknown', 'always @(posedge clk or negedge r) if (r) q<=0; else q<=d;'),
    ('low', 'wire i=~r; always @(posedge clk or posedge i) if (i) q<=0; else q<=d;'),
    ('high', 'wire i=~r; always @(posedge clk or negedge i) if (!i) q<=0; else q<=d;'),
    ('unknown', 'parameter AH=1; wire i = AH ? r : ~r; always @(posedge clk) if (i) q<=0; else q<=d;'),
    ('unknown', 'parameter AH=1; wire i = r ^ AH; always @(posedge clk) if (i) q<=0; else q<=d;'),
    ('unknown', 'parameter AH=1; always @(posedge clk) if (r == AH) q<=0; else q<=d;'),
    ('unknown', 'always @(posedge clk `RSTX(r)) if (r) q<=0; else q<=d;'),
    ('low', 'always @(posedge clk `OT_ARST(r)) if (!r) q<=0; else q<=d;'),
    ('unknown', 'always @(posedge clk `OT_ARST(r)) if (r) q<=0; else q<=d;'),
    ('low', "DFFASRHQNx1_ASAP7_75t_R f(.CLK(clk),.D(d),.RESETN(r),.SETN(1'b1),.QN(q));"),
    ('high', 'wire n; INVx1_ASAP7_75t_R i(.A(r),.Y(n)); DFFASRHQNx1_ASAP7_75t_R f(.CLK(clk),.D(d),.RESETN(n),.QN(q));'),
    ('unknown', 'FOREIGNFF f(.CK(clk),.D(d),.RST(r),.Q(q));'),
    ('low', 'lo u(.clk(clk),.r(r),.d(d),.q(q));'),
    ('high', 'lo u(.clk(clk),.r(!r),.d(d),.q(q));'),
    ('low', 'lo u(clk, r, d, q);'),
    ('high', 'hi u(clk, r, d, q);'),
    ('unknown', 'lo u(.clk(clk),.rr(r),.d(d),.q(q));'),
    ('unknown', 'gone u(.clk(clk),.r(r),.q(q));'),
    ('high', 'hi `PARS u(.clk(clk),.rst_n(r),.d(d),.q(q));'),
    ('low', '`KID u(.clk(clk),.r(r),.d(d),.q(q));'),
    ('unknown', '`NOKID u(.clk(clk),.r(r),.d(d),.q(q));'),
    ('low', 'reg [1:0] s; always @(posedge clk) s <= {s[0], r}; lo u(.clk(clk),.r(s[1]),.d(d),.q(q));'),
    ('high', 'parameter D=2; reg [D-1:0] s; always @(posedge clk) s <= (D==1) ? r : {s[(D > 1 ? D - 2 : 0):0], r}; hi u(.clk(clk),.rst_n(s[D-1]),.d(d),.q(q));'),
    ('unknown', 'wire [1:0] s = {d, r}; hi u(.clk(clk),.rst_n(s[1]),.d(d),.q(q));'),
    ('data', 'wire [1:0] s = {d, r}; always @(posedge clk) q <= s[0];'),
    ('high', 'hi u(.clk(clk),.rst_n(r),.d(d),.q(q));'),
    ('low', 'reg a,b; always @(posedge clk) begin a<=r; b<=a; end always @(posedge clk) if (!b) q<=0; else q<=d;'),
    ('low', 'reg a; always @(posedge clk) begin a<=r; q<=d; if (!a) q<=0; end'),
    ('low', 'always @(posedge clk) if (!r || d) q<=0; else q<=d;'),
    ('unknown', 'always @(posedge clk) if (r && d) q<=0; else q<=d;'),
    ('data', 'always @(posedge clk) q <= d & r;'),
    ('data', 'always @(posedge clk) if (r) q<=d;'),
    ('low', 'reg s; always @(posedge clk or negedge r) if (!r) s<=0; else s<=1; always @(posedge clk or negedge s) if (!s) q<=0; else q<=d;'),
    ('low', 'reg s; always @(posedge clk) if (!r) s<=1; else s<=0; always @(posedge clk) if (s) q<=0; else q<=d;'),
    ('high', 'reg s; always @(posedge clk) if (!r) s<=1; else s<=0; always @(posedge clk) if (!s) q<=0; else q<=d;'),
    ('low', 'always @(posedge clk or negedge r) if (!r) q<=0; else begin q<=d; if (d) q<=1; end'),
    ('unknown', 'always @(posedge clk or negedge r) if (!r) q<=d; else q<=0;'),
    ('low', 'always @(posedge clk) begin if (!r) q<=0;\n`ifdef A\n else if (d) begin q<=1;\n`else\n else begin q<=d;\n`endif\n end end'),
    ('both', 'always @(posedge clk)\n`ifdef AH\n if (r)\n`else\n if (!r)\n`endif\n q<=0; else q<=d;'),
    ('low', 'always @(posedge clk)\n`ifdef RST_MUT\n if (r)\n`else\n if (!r)\n`endif\n q<=0; else q<=d;'),
    ('unknown', 'always @(posedge clk) if (r && d) q<=0; else if (!r) q<=d;'),
    ('unknown', 'not (n, r); always @(posedge clk) if (n) q<=0; else q<=d;'),
    ('unknown', 'always @(posedge clk) case (r) 0: q<=0; default: q<=d; endcase'),
    ('both', 'always @(posedge clk) if (!r) q<=0; else q<=d; reg z; always @(posedge clk) if (r) z<=0; else z<=d;'),
    ('unknown', 'function f(input x); f=x; endfunction always @(posedge clk) if (f(r)) q<=0; else q<=d;'),
    ('low', 'always @(posedge clk) begin if (!r) begin q<=0; end else if (d) begin q<=d; end end'),
]


def verdict(got):
    pol = {x for x in got if x in (0, 1)}
    return 'unknown' if any(isinstance(x, tuple) for x in got) else {0: 'data', 2: 'both'}.get(len(pol)) or ('high' if 1 in pol else 'low')


@pytest.mark.parametrize('want,body', FORMS)
def test_form(want, body):
    assert verdict(Reader(dict(KIDS, m=HEAD + body + '\nendmodule').get, MACROS).port('m', 'r')) == want


def test_port_that_the_text_does_not_have():
    assert verdict(Reader(KIDS.get).port('lo', 'rst')) == 'unknown'


DIE = """module dv_die (input rst_n, input clk, input d, output [2:0] o);
  wire rl; wire [1:0] bus;
  dsfd_rly_2_WE st (.ck(clk), .i({rst_n, d}), .o(bus));
  BUFx8_ASAP7_75t_R b (.A(bus[1]), .Y(rl));
  lo a (.clk(clk), .r(rl), .d(d), .q(o[0]));
  lo c (.clk(clk), .r(rst_n), .d(d), .q(o[1]));
endmodule
"""


def run(tmp_path, die, kids=None, *more):
    (tmp_path / 'rtl').mkdir()
    (tmp_path / 'rtl' / 'kids.sv').write_text('\n'.join((kids or KIDS).values()))
    (tmp_path / 'die.v').write_text(die)
    p = subprocess.run([sys.executable, '-B', str(HERE / 'reset_polarity.py'), '--die', 's81', '--tree', str(tmp_path), '--netlist', str(tmp_path / 'die.v'), *more],
                       capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def test_exact_defines(tmp_path):
    """active-high only when A is on and B is off: neither "nothing" nor "everything" shows it, the exact list does"""
    kids = dict(KIDS, lo="""`ifdef A
`define A2
`endif
module lo(input wire clk, input wire r, input wire d, output reg q);
`ifdef A2
`ifndef B
wire i = ~r;
`else
wire i = r;
`endif
`else
wire i = r;
`endif
always @(posedge clk) if (!i) q<=0; else q<=d; endmodule""")
    die = DIE.replace('.r(', '.rst(')
    kids['lo'] = kids['lo'].replace('input wire r,', 'input wire rst,').replace('~r;', '~rst;').replace('= r;', '= rst;')
    for text, want in (('A B', 0), ('A', 1), ('', 0), ('{"defines": ["A=3"]}', 1)):
        d = tmp_path / f'run{len(list(tmp_path.iterdir()))}'
        d.mkdir()
        (d / 'defs').write_text(text)
        assert run(d, die, kids, '--defines', str(d / 'defs'))[0] == want, text
    d = tmp_path / 'plain'
    d.mkdir()
    assert run(d, die, kids)[0] == 0


def test_die_green(tmp_path):
    rc, out = run(tmp_path, DIE)
    assert rc == 0 and 'GREEN s81' in out and '2 reset pins fit, 0 wrong' in out


@pytest.mark.parametrize('old,new', [
    ('BUFx8_ASAP7_75t_R b', 'INVx2_ASAP7_75t_R b'),                           # an inverter in the way, behind a relay
    ('.r(rst_n), .d(d), .q(o[1])', '.rst_n(rst_n), .d(d), .q(o[1])'),         # a block that is active-high although its port is called rst_n
])
def test_die_red(tmp_path, old, new):
    die = DIE.replace(old, new)
    rc, out = run(tmp_path, die.replace('lo c', 'hi c') if 'rst_n(rst_n)' in new else die)
    assert rc == 1 and out.count('WRONG') == 1 and '1 wrong' in out


@pytest.mark.parametrize('old,new', [
    ('lo c', 'gone c'),                                                        # no source
    ('.r(rst_n), .d(d), .q(o[1])', '.rst(rst_n), .d(d), .q(o[1])'),           # a port the source does not have
    ('.r(rst_n), .d(d), .q(o[1])', '.rst(o[2]), .d(d), .q(o[1])'),            # a reset pin on a net nobody declared
])
def test_die_open(tmp_path, old, new):
    kids = dict(KIDS, lo=KIDS['lo'].replace('input wire r,', 'input wire r, input wire rst,').replace('endmodule', 'reg z; always @(posedge clk) if (!rst) z<=0; else z<=d; endmodule')) \
        if 'o[2]' in new else None
    rc, out = run(tmp_path, DIE.replace(old, new), kids)
    assert rc == 2 and 'OPEN s81' in out and '0 wrong' in out


C = "lo c (.clk(clk), .r(rst_n), .d(d), .q(o[1]));"


@pytest.mark.parametrize('new,say', [
    ('wire n; gone c (.clk(clk), .rst_n(n), .d(d), .q(o[1]));', 'unknown origins'),   # no source, fed from a net nobody drives
    ('wire n; hi c (.clk(clk), .d(d), .q(o[1]));', 'not connected'),                  # the reset input is left out
    ('lo c (clk, rst_n, d, o[1]);', 'positional or implicit'),
    ('lo c (.clk, .r(rst_n), .d, .q(o[1]));', 'positional or implicit'),
    ('lo c (.*);', 'positional or implicit'),
])
def test_die_not_proven(tmp_path, new, say):
    kids = dict(KIDS, hi=KIDS['hi'])
    rc, out = run(tmp_path, DIE.replace(C, new), kids)
    assert rc == 2 and 'OPEN s81' in out and say in out and '0 wrong' in out
