#!/usr/bin/env python3
"""rb_wait_same.py --tree TREE --files LIST [--netlist DIE.v] [--work DIR] : wait 0 = the slice without OT_S81SL_RBWAIT.

1 ot_s81sl_rbw alone, proved by induction from the reset state: with a wait field of 0 at every NORM go, o_v = five copies of i_v,
  o_d = i_d and fault = 0 in every cycle.  Control: with a free field the same proof must fail.
2 every slice master the die netlist selects: elaborated with the define and u_rbw replaced by exactly those wires, and without it.  Every
  input bit of every cell of the hub must have the same driver; only the fault collector may have one more input, tied to 0.  Control:
  with leaf 0 and the fault of the stand-in crossed the comparison must fail.
"""
import argparse, json, os, pathlib, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rb_wait_check as C

PORTS = 'input wire clk, rst_n, go, mode, input wire [49:0] w, input wire i_v, input wire [31:0] i_d, output wire [4:0] o_v, output wire [31:0] o_d, output wire fault'
WIRES = f'module ot_s81sl_rbw({PORTS}); assign o_v = {{5{{i_v}}}}; assign o_d = i_d; assign fault = 1\'b0; endmodule\n'
CROSS = WIRES.replace('{5{i_v}}', "{{4{i_v}}, 1'b0}").replace("fault = 1'b0", 'fault = i_v')
MITER = '''module miter(input wire clk, go, mode, i_v, input wire [31:0] i_d, input wire [49:0] w, output wire ok);
  wire [4:0] o_v; wire [31:0] o_d; wire f;
  ot_s81sl_rbw d(.clk(clk), .rst_n(1'b1), .go(go), .mode(mode), .w(FIELD), .i_v(i_v), .i_d(i_d), .o_v(o_v), .o_d(o_d), .fault(f));
  assign ok = o_v == {5{i_v}} && o_d == i_d && !f; endmodule
'''


def run(yosys, script): return subprocess.run([yosys, '-q', '-p', script], capture_output=True, text=True)


def proof(yosys, glue, work, field):
    d = pathlib.Path(tempfile.mkdtemp(dir=work)); (d / 'm.sv').write_text(MITER.replace('FIELD', field))
    state = ' '.join(f'-prove \\d.{x} 0' for x in [f'{n}[{k}]' for n in ('wq', 'c') for k in range(5)] + ['v', 'bad', 'u_sel0.s', 'u_sel1.s'])   # the state that stays 0
    r = run(yosys, f'read_verilog -sv -D{C.RBW} {glue} {d}/m.sv; hierarchy -top miter; proc; setattr -mod -unset keep_hierarchy *; flatten; async2sync; sat -verify -tempinduct -set-init-zero -prove ok 1 {state} -seq 0 -maxsteps 6 miter')
    out = r.stdout + r.stderr
    if r.returncode and 'proof did fail' not in out and 'SAT proof finished - model found' not in out: raise SystemExit('STOP: proof run broken: ' + out[-400:])
    return r.returncode == 0


def drivers(yosys, tree, files, keep, top, defs, extra, work):
    """{(cell, port, bit): driver} of the hub; every child but u_rbw is a black box, the fault collector gives a set"""
    d = pathlib.Path(tempfile.mkdtemp(dir=work)); names = []
    for i, f in enumerate(files):
        q = d / f'{i}_{pathlib.Path(f).name}'; q.write_text(C.blackbox_free((pathlib.Path(tree) / f).read_text(errors='replace'), keep - {'ot_s81sl_rbw', 'ot_s81sl_rbw_sel'})); names.append(str(q))
    if extra: (d / 'x.sv').write_text(extra); names.append(str(d / 'x.sv'))
    r = run(yosys, f'read_verilog -sv {" ".join("-D" + x for x in defs)} {" ".join(names)}; hierarchy -top {top}; proc; setattr -mod -unset keep_hierarchy *; flatten; opt_clean; write_json {d}/n.json')
    if r.returncode: raise SystemExit(f'STOP: {top} does not elaborate: {(r.stdout + r.stderr)[-500:]}')
    m = json.loads((d / 'n.json').read_text())['modules'][top]; use, drv = {}, {}
    # children are black boxes without directions: a net is named by the child pins and ports on it and, if own logic drives it, its function
    for p, v in m['ports'].items():
        for i, b in enumerate(v['bits']): use.setdefault(b, set()).add(('port', p, i))
    for c, v in m['cells'].items():
        own = v['type'].startswith('$')
        for p, bits in v['connections'].items():
            for i, b in enumerate(bits):
                if not own: use.setdefault(b if isinstance(b, int) else (b, c, p, i), set()).add((c, p, i))      # constants stay separate, by pin
                elif v['port_directions'][p] == 'output': drv[b] = (v, i)
    memo = {}
    def func(b):
        """OR trees as the set of their inputs without constant 0, other cells by type, parameters and inputs, else the child pins on the net"""
        if not isinstance(b, int): return b
        if b in memo: return memo[b]
        memo[b] = ('loop', b)
        if b not in drv: r = frozenset(use.get(b, ()))
        else:
            v, i = drv[b]; con = v['connections']; ins = {p: [func(x) for x in con[p]] for p in con if v['port_directions'][p] == 'input'}
            if v['type'] in ('$or', '$reduce_or', '$reduce_bool', '$logic_or'):
                L = ins['A'][i:i + 1] + ins['B'][i:i + 1] if v['type'] == '$or' else [x for p in ins for x in ins[p]]; r = set()
                for x in L: r |= x[1] if isinstance(x, tuple) and x[0] == 'or' else {x}
                r = ('or', frozenset(r - {'0'}))
            elif 'dff' in v['type']: r = ('dff', v['type'], ins['D'][i], tuple((p, tuple(ins[p])) for p in sorted(ins) if p != 'D'))
            else: r = (v['type'], i, tuple((p, tuple(ins[p])) for p in sorted(ins)))
        memo[b] = r; return r
    return {(frozenset(s), func(b) if b in drv else b[0] if isinstance(b, tuple) else None) for b, s in use.items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--tree', required=True); ap.add_argument('--files', required=True); ap.add_argument('--work', default=None)
    ap.add_argument('--netlist', default='physical/die_plan/s81/bind/asbuilt/die_j6_h8_gp1076.v')
    a = ap.parse_args(); y = shutil.which('yosys') or os.path.expanduser('~/.local/opentallas-tools/bin/yosys'); bad = 0
    ix = C.Index(a.tree, a.files); glue = pathlib.Path(a.tree) / ix.file('ot_s81sl_rbw')
    p, q = proof(y, glue, a.work, "50'd0"), proof(y, glue, a.work, 'w')
    print(f'module: wait 0 = wires, by induction: {"proved" if p else "NOT PROVED"}; control with a free field: {"fails as required" if not q else "NOT SEEN"}'); bad += (not p) + q
    M = C.masters(pathlib.Path(a.tree) / a.netlist); xk = ix.closure('ot_s81dv_xfin')[0] | {'ot_s81dv_xfin'}
    for top in sorted(set(M.values())):
        keep = ix.closure(top)[0] - xk | {top}; files = sorted({ix.file(m) for m in keep})
        off, on, x = (drivers(y, a.tree, files, keep, top, d, e, a.work) for d, e in (([], ''), ([C.RBW], WIRES), ([C.RBW], CROSS)))
        same, seen = off == on, off != x; bad += (not same) + (not seen)
        print(f'{top}\tnets {len(off)}\t{"same" if same else "DIFFERENT: " + str(sorted(map(str, off ^ on))[:2])[:400]}\tcontrol {"seen" if seen else "NOT SEEN"}')
    print(f'RB_WAIT_SAME {"FAIL" if bad else "PASS"}'); return 1 if bad else 0


if __name__ == '__main__': sys.exit(main())
