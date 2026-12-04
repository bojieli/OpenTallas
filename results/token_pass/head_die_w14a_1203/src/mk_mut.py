#!/usr/bin/env python3
"""Mutation vehicle (runtime plusargs, +MUT_* default off = identical function) from the die/ W14a vehicle.
  +MUT=1  x data [511:0] of the lane into the real tile tE3b4 (chE3_b5) one cycle late (one relay off by one)
  +MUT=2  the whole lane chE3_b5 one cycle late (go and data together)
  +MUT=3  x 16-b lanes 0 and 1 of that lane swapped
  +NOSTART the die START tree root held in reset (= the live W14a top as composed: no START provider)
  +XLAT=n  ctl schedule constant: x slice m at go + n + m (contract 5)"""
from pathlib import Path
O = Path(__file__).resolve().parent; D = O / 'die'; M = D / 'mut'; M.mkdir(exist_ok=True)
top = (D / 's81_head_top.sv').read_text()
assert top.count('.i(w_chE3_b5__0),') == 1
top = top.replace('.i(w_chE3_b5__0),', '.i(mut_chE3_b5),')
decl = '''    wire [565:0] w_chE3_b5__0;  // tE3b5.o -> tE3b4.i
'''
assert top.count(decl) == 1
top = top.replace(decl, decl + '''    integer mut_sel = 0; initial if ($value$plusargs("MUT=%d", mut_sel)) $display("MUTATION MUT=%0d", mut_sel);
    reg [565:0] mut_q = '0;
    always @(posedge clock_landing_fwd_tE3b5__o) mut_q <= w_chE3_b5__0;
    wire [565:0] mut_chE3_b5 = (mut_sel == 1) ? {w_chE3_b5__0[565:512], mut_q[511:0]}
        : (mut_sel == 2) ? mut_q
        : (mut_sel == 3) ? {w_chE3_b5__0[565:32], w_chE3_b5__0[15:0], w_chE3_b5__0[31:16]}
        : w_chE3_b5__0;
''')
(M / 's81_head_top.sv').write_text(top)
st = (O / 'tb5/start_stages.sv').read_text()
old = 'u_st_b0 (.clk(t_st_b0__clk), .rst_raw_n(wrst_sp3__rst_start_raw_22)'
if st.count(old) != 1:
    raise SystemExit('start root anchor %d' % st.count(old))
i = st.index('module ot_die_start_stages ('); j = st.index(');', i) + 2
st = st[:j] + '\n    integer nostart = 0; initial if ($test$plusargs("NOSTART")) begin nostart = 1; $display("MUTATION NOSTART"); end' + st[j:]
st = st.replace(old, 'u_st_b0 (.clk(t_st_b0__clk), .rst_raw_n(wrst_sp3__rst_start_raw_22 & (nostart == 0))')
(M / 'start_stages.sv').write_text(st)
drv = (D / 'ctl_core_drv.sv').read_text()
for a, b in (('integer go_at, npos, gap, exp_row, xshift;', 'integer go_at, npos, gap, exp_row, xshift, xlat;'),
             ('if (!$value$plusargs("XSHIFT=%d", xshift)) xshift = 0;', 'if (!$value$plusargs("XSHIFT=%d", xshift)) xshift = 0;\n  if (!$value$plusargs("XLAT=%d", xlat)) xlat = 5;'),
             ('t <= (t - 5 + 1 >= NX) ? -1 : t + 1;', 't <= (t - xlat + 1 >= NX) ? -1 : t + 1;'),
             ('if (t >= 5) begin xq[255:0] <= xa[(t - 5 + xshift) % 256]; xq[511:256] <= xb[(t - 5) % 64]; end', 'if (t >= xlat) begin xq[255:0] <= xa[(t - xlat + xshift) % 256]; xq[511:256] <= xb[(t - xlat) % 64]; end'),
             ('if (t - 5 + 1 >= NX) pos <= pos + 1;', 'if (t - xlat + 1 >= NX) pos <= pos + 1;')):
    assert drv.count(a) == 1, a
    drv = drv.replace(a, b)
(M / 'ctl_core_drv.sv').write_text(drv)
f = (D / 'die.f').read_text().split('\n')
sub = {str(D / 's81_head_top.sv'): str(M / 's81_head_top.sv'), str(O / 'tb5/start_stages.sv'): str(M / 'start_stages.sv'), str(D / 'ctl_core_drv.sv'): str(M / 'ctl_core_drv.sv')}
assert all(k in f for k in sub), [k for k in sub if k not in f]
(D / 'die_mut.f').write_text('\n'.join(sub.get(x, x) for x in f))
print('MUT vehicle ok')
