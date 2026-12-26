"""rb_wait_stages.py on a small bound slice in the binder's own spelling: good forms pass, every wrong stage or wire is found."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rb_wait_stages as R


def net(rb=1, go=0, cd=None, vonly=0, w='lw', order='c_d_s[145:96]', inst=1):
    cd = go if cd is None else cd; o = []
    o.append('module t(input wire clk); wire [159:0] xc; wire [0:0] xg; wire [0:0] xm; wire [0:0] xv; wire [31:0] xd;\n wire [49:0] c_d_s; wire [0:0] gs, ms; wire [32:0] rs; wire [32:0] r0;')
    o.append('ot_s81sl_xrt1 #(.OLAT(1), .PDSK(15\'b0)) u_xr (.c_d(xc), .x_go(xg), .x_mode(xm), .rb_v(xv), .rb_d(xd));')
    def st(name, W, d, q, n): return f'ot_dp_dly #(.W({W}), .D({n})) {name} (.clk(clk), .d({d}), .q({q}));  // relay_depth: stage' if n else f'assign {q} = {d};'
    o += [st('a', 33, '{xv[0], xd[31:0]}', 'r0', rb), 'reg [0:0] vq; always @(posedge clk) vq <= r0[32];', f'assign rs = {{{"vq[0]" if vonly else "r0[32]"}, r0[31:0]}};']
    o += [st('b', 1, 'xg', 'gs', go), st('c', 1, 'xm', 'ms', go), 'wire [159:0] xc_s;', st('d', 160, 'xc', 'xc_s', cd), f'assign c_d_s = {order.replace("c_d_s", "xc_s")};']
    for i in range(inst): o.append(f'ot_s81sl_rbw u_rbw{i} (.clk(clk), .go(gs[0]), .mode(ms[0]), .w(c_d_s), .i_v(rs[32]), .i_d(rs[31:0]));')
    return '\n'.join(o) + '\nendmodule\n'


def test_good_forms():
    for rb in (0, 1, 2):
        for go in (0, 1, 3): assert R.check('t', net(rb, go)) == ([], {'rb': [rb], 'go': [go]})


def test_red():
    for k in (dict(cd=1), dict(go=1, cd=0), dict(vonly=1), dict(order='c_d_s[144:95]'), dict(order='{c_d_s[135:126], c_d_s[145:136], c_d_s[125:96]}'), dict(inst=0), dict(inst=2)):
        assert R.check('t', net(**k))[0], k


def test_width_limits_the_range():
    bad = net(order="{15'd0, c_d_s[130:96]}")
    assert R.check('t', bad, 10)[0] and not R.check('t', bad, 7)[0]
