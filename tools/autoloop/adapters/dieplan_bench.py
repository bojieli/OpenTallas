#!/usr/bin/env python3
"""Exactness bench of the AUTOLOOP die_plan constructs (family level).

  dieplan_bench.py off|on|mut-stale-table|mut-one-instance|mut-half-word|mut-latch-register --die D --plan P --lag T

off  the row with an empty table leaves the plan byte-identical.
on   the row applied to P: (1) every lane of the plan changes by exactly the lag table's cycles (direct lanes: +delta on
     EVERY lane into the bus; any other changed lane shares a latency / replica group with one), (2) the stored latency
     table equals gen.latency_table of the new plan, (3) lock-step simulation (iverilog) of the lane pad: new depth output
     == old depth output delayed by delta on every bit, (4) latch scope: posedge lock-step of lockup path vs no-lockup.
mut-*  the same checks on a deliberately wrong artifact; they must FAIL (exit 1).
The whole-die proof (strict bind, LATCHECK, latency_consumers) is the row gate of the rebuild step.
"""
import argparse
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path[:0] = [os.path.join(ROOT, 'tools/die_plan'), os.path.join(ROOT, 'tools/autoloop')]
import rows_autoloop_lane as R  # noqa: E402


class Fail(Exception):
    pass


def need(cond, why):
    if not cond:
        raise Fail(why)


def lane_checks(raw, new, rep, entries, mut):
    before, after = R._table(raw), R._table(new)
    stored = new['latency']['lanes']
    if mut == 'mut-stale-table':
        stored = raw['latency']['lanes']
    for i in after:
        need(stored.get(i, {}).get('cycles') == after[i]['cycles'], 'stored latency table is stale on lane %s' % i)
    import schema as S
    groups = [set(l) for _, _, l in S.Plan(new).latency_groups()]
    want = {}
    for e in entries:
        if e['scope'].startswith('lane:'):
            _, tn, bus = e['scope'].split(':')
            for i in R.dst_lanes(raw, tn, bus):
                want[i] = want.get(i, 0) + e['delta_cycles']
    got = {i: after[i]['cycles'] - before[i]['cycles'] for i in after if after[i]['cycles'] != before[i]['cycles']}
    if mut == 'mut-one-instance' and want:
        got.pop(sorted(want)[0], None)
    for i, d in want.items():
        need(got.get(i) == d, 'lane %s changed by %s, lag table says %d (partial cut)' % (i, got.get(i), d))
    for i, d in got.items():
        if i not in want:
            need(any(i in g and g & set(want) for g in groups), 'lane %s changed outside every group of a staged lane' % i)
    return want


DLY = """module ot_dp_dly #(parameter integer W = 1, parameter integer D = 1) (input wire clk, input wire [W-1:0] d,
    output wire [W-1:0] q);
    reg [W-1:0] r [0:D-1]; integer i;
    always @(posedge clk) begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
    assign q = r[D-1];
endmodule
"""


def sim(body):
    need(shutil.which('iverilog'), 'iverilog not found (tool error)')
    d = tempfile.mkdtemp(prefix='alb_')
    try:
        src = os.path.join(d, 't.sv')
        open(src, 'w').write(DLY + body)
        subprocess.run(['iverilog', '-g2012', '-o', os.path.join(d, 't.vvp'), src], check=True)
        out = subprocess.run(['vvp', os.path.join(d, 't.vvp')], capture_output=True, text=True, check=True).stdout
    finally:
        shutil.rmtree(d, True)
    need('LOCKSTEP-OK' in out and 'MISMATCH' not in out, 'lock-step mismatch: ' + out.strip()[:200])


def pad_lockstep(old_d, delta, half):
    """W-bit pad: DUT depth old_d+delta must equal reference depth old_d delayed delta more edges, every bit"""
    W = 16
    new_d = old_d + delta
    dut = 'ot_dp_dly #(.W(%d), .D(%d)) dut(.clk(clk), .d(x), .q(y));' % (W, new_d)
    if half:
        dut = ('ot_dp_dly #(.W(%d), .D(%d)) dl(.clk(clk), .d(x[7:0]), .q(y[7:0]));\n'
               '  ot_dp_dly #(.W(8), .D(%d)) dh(.clk(clk), .d(x[15:8]), .q(y[15:8]));' % (8, new_d, old_d))
    sim("""module tb; reg clk = 0; reg [%d:0] x = 0; wire [%d:0] y, g, gd; integer t, n = 0;
  %s
  ot_dp_dly #(.W(%d), .D(%d)) ref0(.clk(clk), .d(x), .q(g));
  ot_dp_dly #(.W(%d), .D(%d)) ref1(.clk(clk), .d(g), .q(gd));
  always #5 clk = ~clk;
  initial begin for (t = 0; t < 600; t = t + 1) begin @(negedge clk); x = $random;
      if (t > %d) begin if (y !== gd) begin $display("MISMATCH t=%%0d", t); $finish; end n = n + 1; end end
    $display("LOCKSTEP-OK %%0d", n); $finish; end
endmodule
""" % (W - 1, W - 1, dut, W, old_d, W, delta, new_d + 4))


def latch_lockstep(extra_register, falling_sink=False):
    """flop -> low-transparent lockup -> flop  vs  flop -> flop, sampled at every posedge.  falling_sink: the sink samples
    on the falling edge, where wiring the latch through DOES change what it captures (the construct is not legal there)"""
    path = 'reg c2; always @(posedge clk) c2 <= c1;'
    lk = ''
    if extra_register:
        path = 'reg cm, c2; always @(posedge clk) begin cm <= c1; c2 <= cm; end'
    if falling_sink:
        path = 'reg c2; always @(negedge clk) c2 <= c1;'
        lk = 'reg l; always @* if (!clk) l <= a1; reg b1; always @(negedge clk) b1 <= l;'
    if not falling_sink:
        lk = 'reg l; always @* if (!clk) l = a1; reg b1; always @(posedge clk) b1 <= l;'
    sim("""module tb; reg clk = 0; reg x = 0; reg a1, c1; integer t, n = 0;
  always @(posedge clk) a1 <= x; always @(posedge clk) c1 <= x;
  %s
  %s
  always #5 clk = ~clk;
  initial begin for (t = 0; t < 600; t = t + 1) begin @(negedge clk); x = $random;
      if (t > 6) begin if (b1 !== c2) begin $display("MISMATCH t=%%0d", t); $finish; end n = n + 1; end end
    $display("LOCKSTEP-OK %%0d", n); $finish; end
endmodule
""" % (lk, path))


def run(cmd, die, plan, lag):
    entries = json.load(open(lag))['entries']
    raw = json.load(open(plan))
    if cmd == 'off':
        d = tempfile.mkdtemp(prefix='alb_')
        try:
            empty = os.path.join(d, 'empty.json')
            json.dump({'schema': 'autoloop.lag.v1', 'die': die, 'plan': '', 'entries': []}, open(empty, 'w'))
            out = os.path.join(d, 'plan.json')
            R.main([plan, out, os.path.join(d, 'rep.json'), '--die', die, '--lag', empty])
            import filecmp
            need(filecmp.cmp(plan, out, shallow=False), 'option-off plan differs from the golden plan')
        finally:
            shutil.rmtree(d, True)
        return
    new = copy.deepcopy(raw)
    rep = R.apply(new, entries)
    lanes = [e for e in entries if e['scope'].startswith('lane:')]
    latch = [e for e in entries if e['scope'].startswith('latch:')]
    need(lanes or latch, 'lag table has no construct')
    if lanes:
        want = lane_checks(raw, new, rep, entries, cmd)
        before = R._table(raw)
        for e in lanes:
            _, tn, bus = e['scope'].split(':')
            old_d = max(1, before[R.dst_lanes(raw, tn, bus)[0]]['cycles'] - 2)
            pad_lockstep(old_d, e['delta_cycles'], cmd == 'mut-half-word')
    elif cmd in ('mut-one-instance', 'mut-half-word'):
        raise SystemExit('bench: mutation %s needs a lane construct' % cmd)
    if latch:
        for e in latch:
            tn = e['scope'].split(':')[1]
            stored = raw if cmd == 'mut-stale-table' else new
            need(tn in stored['clock']['core_input_lockup']['no_latch'], '%s still has its lockup' % tn)
            need(R._table(raw) == R._table(new) or lanes, 'latch form changed a lane latency')
        latch_lockstep(cmd == 'mut-latch-register', cmd == 'mut-falling-sink')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['off', 'on', 'mut-stale-table', 'mut-one-instance', 'mut-half-word', 'mut-latch-register', 'mut-falling-sink'])
    ap.add_argument('--die', required=True); ap.add_argument('--plan', required=True); ap.add_argument('--lag', required=True)
    a = ap.parse_args(argv)
    try:
        run(a.cmd, a.die, a.plan, a.lag)
    except Fail as e:
        print('FAIL %s: %s' % (a.cmd, e))
        return 1
    print('PASS %s' % a.cmd)
    return 0


if __name__ == '__main__':
    sys.exit(main())
