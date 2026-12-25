import json, os, sys
BASE = 'tools/autoloop/fixtures'
HDR = 'module t(input wire clk, input wire rst_n, %s);\n'
ARST = 'always @(posedge clk or negedge rst_n)'

def mod(ports, body):
    return '// synthetic netlist for tools/autoloop/test_exact_check.py\n' + HDR % ports + body + 'endmodule\n'

F = {}
# FF: one stage on the whole word (two co-travelling buses) in front of a mixing gate
P = 'input wire [3:0] x, input wire [3:0] y, output reg [3:0] q'
F['ff_stage'] = dict(
  off=mod(P, '    reg [3:0] a, b;\n    always @(posedge clk) begin a <= x; b <= y; q <= (a ^ b) + a; end\n'),
  on=mod(P, '    reg [3:0] a, b, a_s, b_s;\n    always @(posedge clk) begin a <= x; b <= y; a_s <= a; b_s <= b; q <= (a_s ^ b_s) + a_s; end\n'),
  bad=mod(P, '    reg [3:0] a, b, a_s;\n    always @(posedge clk) begin a <= x; b <= y; a_s <= a; q <= (a_s ^ b) + a_s; end\n'),
  lag=[dict(scope='t|q', delta_cycles=1)], struct=dict(nodes=[dict(scope='t|q', match=r'^q\[')]), off_s='q=0', on_s='q=1',
  cons=r'start/q')
# PORT: registered boundary on an output port
P = 'input wire [3:0] x, input wire [3:0] y, output wire [3:0] q, output wire [3:0] z'
F['port_stage'] = dict(
  off=mod(P, '    reg [3:0] a, c;\n    always @(posedge clk) begin a <= x; c <= y; end\n    assign q = a;\n    assign z = c;\n'),
  on=mod(P, '    reg [3:0] a, c, q_s;\n    always @(posedge clk) begin a <= x; c <= y; q_s <= a; end\n    assign q = q_s;\n    assign z = c;\n'),
  bad=mod(P, '    reg [3:0] a, c; reg [2:0] q_s;\n    always @(posedge clk) begin a <= x; c <= y; q_s <= a[2:0]; end\n    assign q = {a[3], q_s};\n    assign z = c;\n'),
  lag=[dict(scope='t|port q', delta_cycles=1)], struct=dict(nodes=[dict(scope='t|port q', match=r'^q\[')]), off_s='q=0,z=0', on_s='q=1,z=0',
  cons=r'start/q')
# MACRO: 2-cycle access: address held, capture on the second edge, phase counter is the only new control
P = 'input wire [3:0] x, output wire [3:0] q'
F['macro_access2'] = dict(
  off=mod(P, '    reg [3:0] addr, cap;\n    always @(posedge clk) begin addr <= x; cap <= (addr * 4\'d5) ^ {addr[0], addr[3:1]}; end\n    assign q = cap;\n'),
  on=mod(P, '    reg [3:0] addr, cap; reg ph;\n    %s if (!rst_n) ph <= 1\'b0; else ph <= ~ph;\n    always @(posedge clk) if (ph) begin addr <= x; cap <= (addr * 4\'d5) ^ {addr[0], addr[3:1]}; end\n    assign q = cap;\n' % ARST),
  bad=mod(P, '    reg [3:0] addr, cap; reg ph;\n    %s if (!rst_n) ph <= 1\'b0; else ph <= ~ph;\n    always @(posedge clk) if (ph) addr <= x;\n    always @(posedge clk) cap <= (addr * 4\'d5) ^ {addr[0], addr[3:1]};\n    assign q = cap;\n' % ARST),
  lag=[dict(scope='t|cap', delta_cycles=1, access_cycles=2)],
  struct=dict(aux=r'^ph', access=[dict(scope='t|cap', capture=r'^cap\[', hold=r'^addr\[')], nodes=[dict(scope='t|cap', match=r'^q\[')]),
  off_s='q=0', on_s='q=0', sim=['--hold', '2'], bad_bench=False, cons=r'start/q')
# RESET: one more register in the reset tree, start held one cycle by the calendar
P = 'output wire [3:0] q'
SY = '    reg [1:0] s;\n    %s if (!rst_n) s <= 2\'b0; else s <= {s[0], 1\'b1};\n' % ARST
CNT = '    reg [3:0] cnt;\n    always @(posedge clk or negedge %s) if (!%s) cnt <= 4\'d0; else cnt <= cnt + 4\'d3;\n    assign q = cnt;\n'
F['reset_stage'] = dict(
  off=mod(P, SY + CNT % ('s[1]', 's[1]')),
  on=mod(P, SY + '    reg rs2;\n    %s if (!rst_n) rs2 <= 1\'b0; else rs2 <= s[1];\n' % ARST + CNT % ('rs2', 'rs2')),
  bad=mod(P, SY + '    reg rs2;\n    %s if (!rst_n) rs2 <= 1\'b0; else rs2 <= s[1];\n' % ARST +
          '    reg [3:0] cnt;\n    always @(posedge clk or negedge rs2) if (!rs2) cnt[1:0] <= 2\'d0; else cnt[1:0] <= cnt[1:0] + 2\'d3;\n'
          '    always @(posedge clk or negedge s[1]) if (!s[1]) cnt[3:2] <= 2\'d0; else cnt[3:2] <= cnt[3:2] + {1\'b0, &cnt[1:0]} + 2\'d0;\n    assign q = cnt;\n'),
  lag=[dict(scope='t|reset start', delta_cycles=1)], struct=dict(reset=[dict(scope='t|reset start', match=r'^cnt\[\d\]\.R$')]),
  off_s='q=0', on_s='q=1', cons=r'start/q')
# LOOP: one more register inside an accumulate loop; the schedule regenerates (an operand every 2nd cycle, identity between)
P = 'input wire [3:0] x, output wire [3:0] q'
F['loop_stage'] = dict(
  off=mod(P, '    reg [3:0] acc;\n    %s if (!rst_n) acc <= 4\'d0; else acc <= acc + x;\n    assign q = acc;\n' % ARST),
  on=mod(P, '    reg [3:0] acc, m;\n    %s if (!rst_n) begin acc <= 4\'d0; m <= 4\'d0; end else begin m <= acc + x; acc <= m; end\n    assign q = acc;\n' % ARST),
  bad=mod(P, '    reg [3:0] acc; reg [1:0] m;\n    %s if (!rst_n) begin acc <= 4\'d0; m <= 2\'d0; end else begin m <= acc[1:0] + x[1:0]; acc <= {acc[3:2] + x[3:2], m}; end\n    assign q = acc;\n' % ARST),
  lag=[dict(scope='t|acc loop', delta_cycles=1)], struct=dict(loop_cut=[dict(scope='t|acc loop', sinks=r'^acc\[')]),
  off_s='q=0', on_s='q=0', sim=['--hold', '2', '--fill', 'zero'], cons=r'start/q')

def emit(root):
    for name, f in F.items():
        d = os.path.join(root, name); os.makedirs(d, exist_ok=True)
        rel = '%s/%s' % (BASE, name)
        for s in ('off', 'on', 'bad'):
            open(os.path.join(d, s + '.sv'), 'w').write(f[s])
        lag = [dict(dict(rate=1, access_cycles=1), **e) for e in f['lag']]
        k = lag[0]['delta_cycles']
        json.dump(dict(schema='autoloop.lag.v1', die='SYN', plan='fixture', entries=[dict(e, type=name, request=name + '/0/r001', generator_args=[]) for e in lag]),
                  open(os.path.join(d, 'lag.json'), 'w'), indent=1)
        json.dump(dict(start=dict(q=10, other=3), source='off'), open(os.path.join(d, 'cal_off.json'), 'w'))
        json.dump(dict(start=dict(q=10 + k, other=3), source='on'), open(os.path.join(d, 'cal_on.json'), 'w'))
        st = dict(netlist_off=dict(yosys=dict(files=[rel + '/off.sv'], top='t')), netlist_on=dict(yosys=dict(files=[rel + '/on.sv'], top='t')))
        st.update(f['struct'])
        def sim(a, b, offs, extra=()):
            return ['{python}', '{tool}', 'sim', '--off', '{out}/%s.json' % a, '--on', '{out}/%s.json' % b, '--offsets', offs] + list(extra)
        x = f.get('sim', [])
        prep = [['{python}', '{tool}', 'netlist', '--top', 't', '--out', '{out}/%s.json' % s, rel + '/%s.sv' % s] for s in ('off', 'on', 'bad')]
        if f.get('bad_bench', True):
            muts = [dict(name='partial-cut netlist', argv=sim('off', 'bad', f['on_s'], x), expect='FAIL')]
        else:   # a missing hold is invisible to a zero-delay simulation: the structural layer owns that mutant
            muts = [dict(name='sample one cycle late', argv=sim('off', 'on', 'q=2', x), expect='FAIL')]
        if x:
            muts.append(dict(name='stale schedule (back to back operands)', argv=sim('off', 'on', f['on_s']), expect='FAIL'))
        else:
            muts.append(dict(name='stale calendar (lag omitted)', argv=sim('off', 'on', f['off_s']), expect='FAIL'))
        resp = dict(schema='autoloop.cut_response.v1', die='SYN', type=name, iter=0, request_sha='fixture',
                    x_asbuilt=dict(leaf_internal='synthetic unit fixture: no die lane exists'),
                    results=[dict(id='r001', status='APPLIED', reason='', generator=dict(tool='fixture', args=[]),
                                  cut=dict(bundles=[], instances='all'), lag=lag, price=dict(tok_s_pct=0, basis='MODEL'))],
                    outputs=[], new_plan='fixture',
                    exact=dict(x_prepare=prep, x_identity=[dict(out=rel + '/off.sv', ref=rel + '/off.sv')],
                               bench_off=sim('off', 'off', f['off_s']), bench_on=sim('off', 'on', f['on_s'], x), mutations=muts,
                               lag_table=rel + '/lag.json', x_structural=st,
                               x_consumers=[dict(scope='.*', type='json_delta', off=rel + '/cal_off.json', on=rel + '/cal_on.json',
                                                 keys=f['cons'], ignore='source')]))
        json.dump(resp, open(os.path.join(d, 'cut_response.json'), 'w'), indent=1)
if __name__ == "__main__":
    emit(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
