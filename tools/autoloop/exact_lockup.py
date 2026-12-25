#!/usr/bin/env python3
"""exact_lockup.py (AUTOLOOP/GEN-QCHEAD, lead ruling 12-03): proof that hop lockup latches may be wired through.

A half-cycle lockup between a rising-edge flop and rising-edge sinks does not change any value a sink captures.  This
module only removes LISTED latches from the OFF netlist, each after proving, on the netlist:
  L1  it is a $_DLATCH_ transparent while its clock is LOW; the clock is one input net reached through buffers only
      (the single inversion that spells "low transparent" aside): no gate in the clock path;
  L2  its D is driven directly by a rising-edge flop clocked by the SAME net, not inverted;
  L3  every reader of its Q is the D pin of a rising-edge flop on that net, or an output bit with a sink contract; any
      gate, latch, clock, enable, set or reset pin as a reader refuses it;
  L4  a sink contract is a hard-block pin: the block's liberty gives that pin setup_rising and hold_rising arcs related to
      its clock pin and no other timing type (no falling, recovery or removal arc), AND the net on that clock pin is
      STRUCTURALLY the latch clock (DIECOMP ruling 12-03): traced back through buffers only to the same source as the
      latch clock, on the bound partition netlist and, where the two arrive on different partition ports, on the die
      netlist for every instance of the type.  Any inverter, gate / ICG, mux, divider or unknown driver on the way, an
      unconnected port, or no netlist that shows the two joining = FAIL (verdict CHECK-BLIND).  A create_clock grouping
      in the SDC is a constraint, not a proof: it is recorded as evidence and passes nothing.
Then exact_netlist's rule applies unchanged: OFF-with-listed-latches-wired and ON must match register for register, so
an unlisted missing register still fails.  Hold is NOT proven here (the latches exist for hold): the rebuilt kit's own
sign-off decides FF internal hold >= 0.

slice_bound() cuts the lockup cone out of a bound partition netlist (the real generator output): every hard-block input
pin that a core input lockup / pad drives, back to the first rising-edge flop.  The same function reads OFF (latched)
and ON (rebound) netlists.

  exact_lockup.py rebound --off-bound F --on-bound F --cells F --sdc F --lib F [--lib F ...] --out DIR
      the post-gate check on the REALLY bound ON RTL; exit 0 PASS, 1 FAIL.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import exact_netlist as EN  # noqa: E402

LATCH_MOD = 'ot_dp_lk'
WIRE_MOD = 'ot_dp_hd'                 # HB4 hold pad: assign y = a without SYNTHESIS
STOP_MODS = ('ot_dp_dly', 'ot_dp_dly_keep', 'ot_dp_rgate', 'ot_dp_rrelay')   # rising-edge registers
SINK_PINS = ('n_a', 'n_b', 'tap', 'rst_n')
POSEDGE = re.compile(r'^\$_(DFF_P|DFF_P[NP][01]|DFFE_P[NP]|DFFE_P[NP][01][NP]|SDFF_P[NP][01]|SDFFE_P[NP][01][NP]|SDFFCE_P[NP][01][NP])_$')


class LockupError(Exception):
    pass


# ------------------------------------------------------------------------------------------------ slice of a bound netlist
def _idents(expr):
    expr = re.sub(r"\d+'[bdh][0-9a-fA-FxzXZ_]+", ' ', expr)
    return [m.group(1) for m in re.finditer(r'(?<![A-Za-z0-9_$.\[])([A-Za-z_][A-Za-z0-9_$]*)', expr)]


def _split_ports(body):
    """'.a(x), .b({y, z[3:0]})' -> {'a': 'x', 'b': '{y, z[3:0]}'}"""
    out, i = {}, 0
    for m in re.finditer(r'\.([A-Za-z_]\w*)\s*\(', body):
        if m.start() < i:
            continue
        d, j = 1, m.end()
        while d:
            d += {'(': 1, ')': -1}.get(body[j], 0)
            j += 1
        out[m.group(1)] = body[m.end():j - 1].strip()
        i = j
    return out


def parse_bound(text):
    text = re.sub(r'//[^\n]*', '', re.sub(r'/\*.*?\*/', ' ', text, flags=re.S))
    widths = {}
    for m in re.finditer(r'\b(?:input|output|wire|reg)\s+(?:wire\s+|reg\s+)?(\[\s*(\d+)\s*:\s*0\s*\])?\s*([A-Za-z_]\w*)\s*(?=[;,)\n])', text):
        widths[m.group(3)] = int(m.group(2)) + 1 if m.group(1) else 1
    cells, blocks = [], []
    names = '|'.join((LATCH_MOD, WIRE_MOD) + STOP_MODS)
    for m in re.finditer(r'(?m)^\s*(?:\(\*[^\n]*?\*\)\s*)?(%s)\b\s*(#\s*\((?:[^()]|\([^()]*\))*\))?\s*([A-Za-z_]\w*)\s*\((.*?)\)\s*;' % names, text, re.S):
        cells.append(dict(mod=m.group(1), params=m.group(2) or '', name=m.group(3), ports=_split_ports(m.group(4))))
    for m in re.finditer(r'(?m)^\s*(qfd_tile_\w+)\s+([A-Za-z_]\w*)\s*\((.*?)\)\s*;', text, re.S):
        blocks.append(dict(cell=m.group(1), name=m.group(2), ports=_split_ports(m.group(3))))
    assigns = [(m.group(1).strip(), m.group(2).strip()) for m in re.finditer(r'(?:(?<=;)|^)\s*assign\s+([^=;]+?)\s*=\s*([^;]+);', text, re.M)]
    return widths, cells, blocks, assigns


def input_ports(text):
    text = re.sub(r'//[^\n]*', '', re.sub(r'/\*.*?\*/', ' ', text, flags=re.S))
    return {m.group(1) for m in re.finditer(r'\binput\s+(?:wire\s+)?(?:\[[^\]]*\]\s*)?([A-Za-z_]\w*)', text)}


def expr_width(e, widths):
    e = e.strip()
    if e.startswith('{') and e.endswith('}'):
        parts, d, cur = [], 0, ''
        for c in e[1:-1]:
            d += {'{': 1, '}': -1}.get(c, 0)
            if c == ',' and d == 0:
                parts.append(cur)
                cur = ''
            else:
                cur += c
        return sum(expr_width(p, widths) for p in parts + [cur])
    m = re.fullmatch(r"(\d+)'[bdh][0-9a-fA-FxzXZ_]+", e)
    if m:
        return int(m.group(1))
    m = re.fullmatch(r'[A-Za-z_]\w*\s*\[\s*(\d+)\s*:\s*(\d+)\s*\]', e)
    if m:
        return int(m.group(1)) - int(m.group(2)) + 1
    if re.fullmatch(r'[A-Za-z_]\w*\s*\[\s*\d+\s*\]', e):
        return 1
    if e in widths:
        return widths[e]
    raise LockupError('cannot size expression %r' % e[:80])


def module_text(cells_text, name):
    m = re.search(r'(?ms)^module %s\b.*?^endmodule' % name, cells_text)
    if not m:
        raise LockupError('cell module %s not found' % name)
    return m.group(0)


def wire_module(cells_text):
    """the HB4 hold pad as its logical function: HB4xp67 is a non-inverting buffer (yosys predefines SYNTHESIS, which
    would instantiate the library cell).  The cell module must itself say `assign y = a` for simulation."""
    t = module_text(cells_text, WIRE_MOD)
    if 'assign y = a;' not in t or 'HB4' in t and re.search(r'\.Y\s*\(\s*~', t):
        raise LockupError('cell module %s is not the buffer pad this rule knows' % WIRE_MOD)
    head = t[:t.index(');') + 2]
    return head + '\n    assign y = a;\nendmodule'


def slice_bound(bound_text, cells_text, top='lk_slice'):
    """-> (verilog text of the lockup cone, {port: {inst, cell, pin, ck_net, width}})"""
    widths, cells, blocks, assigns = parse_bound(bound_text)
    driver = {}
    for c in cells:
        out = c['ports'].get('q', c['ports'].get('y'))
        if out is None:
            continue
        for n in _idents(out):
            driver.setdefault(n, []).append(c)
    for l, r in assigns:
        for n in _idents(l):
            driver.setdefault(n, []).append(dict(mod='assign', name='assign', lhs=l, rhs=r))
    sinks, outs, todo = {}, [], []
    for b in sorted(blocks, key=lambda b: b['name']):
        ck = b['ports'].get('ck')
        for pin in SINK_PINS:
            e = b['ports'].get(pin)
            if e is None:
                continue
            port = 's_%s_%s' % (b['name'], pin)
            w = expr_width(e, widths)
            sinks[port] = dict(inst=b['name'], cell=b['cell'], pin=pin, ck_net=ck, width=w)
            outs.append((port, w, e))
            todo += _idents(e)
    if not sinks:
        raise LockupError('no hard-block input pin found in the bound netlist')
    seen, used, used_assign, inputs, wires = set(), {}, [], set(), set()
    while todo:
        n = todo.pop()
        if n in seen:
            continue
        seen.add(n)
        ds = driver.get(n)
        if not ds:
            inputs.add(n)
            continue
        wires.add(n)
        for c in ds:
            if c['mod'] == 'assign':
                if (c['lhs'], c['rhs']) not in used_assign:
                    used_assign.append((c['lhs'], c['rhs']))
                    todo += _idents(c['rhs'])
            elif c['name'] not in used:
                used[c['name']] = c
                for p, e in c['ports'].items():
                    if p in ('q', 'y'):
                        for x in _idents(e):
                            wires.add(x)
                    elif c['mod'] in STOP_MODS and p != 'clk':
                        for x in _idents(e):          # a register's data inputs are the slice's inputs; its clock is traced
                            seen.add(x)
                            inputs.add(x)
                    else:
                        todo += _idents(e)
    inputs -= wires
    # a clock the cone does not drive must be a real input port of the bound module (an unparsed gate is not a clock)
    ports_in = input_ports(bound_text)
    for c in used.values():
        for n in _idents(c['ports'].get('clk', '')):
            if n not in wires and n not in ports_in:
                raise LockupError('L1 clock net %s of %s is neither an input port nor driven in the cone (gated?)' % (n, c['name']))
    rng = lambda n: '[%d:0] ' % (widths[n] - 1) if widths.get(n, 1) > 1 else ''
    missing = [n for n in sorted(inputs | wires) if n not in widths]
    if missing:
        raise LockupError('undeclared nets in the cone: %s' % missing[:5])
    ports = ['    input wire %s%s' % (rng(n), n) for n in sorted(inputs)]
    ports += ['    output wire %s%s' % ('[%d:0] ' % (w - 1) if w > 1 else '', p) for p, w, _ in outs]
    body = ['    wire %s%s;' % (rng(n), n) for n in sorted(wires)]
    for name in sorted(used):
        c = used[name]
        body.append('    %s %s %s (%s);' % (c['mod'], c['params'], name, ', '.join('.%s(%s)' % kv for kv in c['ports'].items())))
    body += ['    assign %s = %s;' % a for a in used_assign]
    body += ['    assign %s = %s;' % (p, e) for p, _, e in outs]
    mods = sorted({c['mod'] for c in used.values()})
    text = '\n'.join([wire_module(cells_text) if m == WIRE_MOD else module_text(cells_text, m) for m in mods] + ['module %s (' % top, ',\n'.join(ports), ');'] + body + ['endmodule', ''])
    return text, sinks


def wire_through(slice_text):
    """the construct as specified: every lockup instance of the slice replaced by a wire (HB4 pads stay wires)"""
    n = [0]

    def sub(m):
        p = _split_ports(m.group(1))
        n[0] += 1
        return '    assign %s = %s;' % (p['q'], p['d'])
    out = re.sub(r'(?m)^    %s\s[^\n]*?\s[A-Za-z_]\w*\s\((\.clk\([^\n]*)\);$' % LATCH_MOD, sub, slice_text)
    if not n[0]:
        raise LockupError('no lockup instance in the slice')
    return out


# ------------------------------------------------------------------------------------------------ the clock trace
BUF_CELL = re.compile(r'^(BUFx\w*|HB\d\w*|CKBUF\w*|CLKBUF\w*)$')
OUT_PINS = ('Y', 'y', 'Q', 'q', 'QN', 'X', 'Z', 'O', 'o', 'out', 'clk_o', 'clk_out', 'gclk', 'GCLK', 'GCK', 'clko')


def _strip(text):
    return re.sub(r'//[^\n]*', '', re.sub(r'/\*.*?\*/|\(\*.*?\*\)', ' ', text, flags=re.S))


def module_body(text, name):
    m = re.search(r'(?ms)^\s*module\s+%s\b.*?^\s*endmodule' % re.escape(name), text)
    return m.group(0) if m else None


def _driver_kind(mod):
    for rx, kind in ((r'(?i)inv', 'inverter'), (r'(?i)icg|and|or|nor|xor|gate', 'gate'), (r'(?i)mux', 'mux'),
                     (r'(?i)div|dff|dlh|latch', 'divider / register')):
        if re.search(rx, mod):
            return kind
    return 'unknown driver'


def trace_clock(body, net, modules=''):
    """follow `net` of one module back to an input port through buffers only -> (port | None, path, why)"""
    inputs = input_ports(body)
    path, seen = [net], set()
    while True:
        if net in inputs:
            return net, path, ''
        if net in seen:
            return None, path, 'loop at %s' % net
        seen.add(net)
        n = re.escape(net)
        drivers = []
        for m in re.finditer(r'(?:(?<=;)|^)\s*(?:assign|wire)\s+(?:\[[^\]]*\]\s*)?%s\s*=\s*([^;]+);' % n, body, re.M):
            drivers.append(('assign', m.group(1).strip()))
        for m in re.finditer(r'(?m)(?:^|;)\s*([A-Za-z_]\w*)\s*(?:#\s*\((?:[^()]|\([^()]*\))*\))?\s+(\\\S+|[A-Za-z_]\w*)\s*\(((?:[^;])*?)\)\s*(?=;)', body):
            mod, inst, conns = m.group(1), m.group(2), _split_ports(m.group(3))
            if mod in ('module', 'assign', 'wire', 'input', 'output', 'reg'):
                continue
            sub = module_body(modules, mod)
            outs = [p for p in re.findall(r'\boutput\s+(?:wire\s+|reg\s+)?(?:\[[^\]]*\]\s*)?([A-Za-z_]\w*)', sub)] if sub else list(OUT_PINS)
            for p in outs:
                if conns.get(p) == net:
                    drivers.append(('inst', (mod, inst, conns, sub)))
        if len(drivers) != 1:
            return None, path, ('no driver of %s in this netlist and it is not an input port' % net if not drivers
                                else '%d drivers of %s' % (len(drivers), net))
        kind, d = drivers[0]
        if kind == 'assign':
            if re.fullmatch(r'[A-Za-z_]\w*', d):
                net = d
                path.append('assign <- %s' % d)
                continue
            what = 'inverter' if re.fullmatch(r'[~!]\s*[A-Za-z_]\w*', d) else 'mux' if '?' in d else \
                'divider / select' if '[' in d else 'gate'
            return None, path, '%s on the clock: %s = %s' % (what, net, d[:60])
        mod, inst, conns, sub = d
        if BUF_CELL.match(mod) and 'A' in conns and re.fullmatch(r'[A-Za-z_]\w*', conns['A']):
            net = conns['A']
        elif sub and (w := re.search(r'\bassign\s+(\w+)\s*=\s*(\w+)\s*;', sub)) and len(re.findall(r'\bassign\b|\balways\b', sub)) == 1 \
                and re.fullmatch(r'[A-Za-z_]\w*', conns.get(w.group(2), '')) and conns.get(w.group(1)) == net:
            net = conns[w.group(2)]
        else:
            return None, path, '%s on the clock: %s %s drives %s' % (_driver_kind(mod), mod, inst, net)
        path.append('%s %s <- %s' % (mod, inst, net))


def instances_of(top_text, mod):
    return {m.group(1): _split_ports(m.group(2)) for m in re.finditer(
        r'(?ms)^\s*%s\s+(?:#\s*\((?:[^()]|\([^()]*\))*\)\s*)?([A-Za-z_]\w*)\s*\((.*?)\)\s*;' % re.escape(mod), top_text)}


def trace_pair(bound_text, cells_text, latch_net, sink_net, top_text=None, typ=None):
    """is sink_net the same clock as latch_net?  -> dict(verdict PASS|FAIL, latch_path, sink_path, why)"""
    bound, cells = _strip(bound_text), _strip(cells_text)
    a, pa, wa = trace_clock(bound, latch_net, cells)
    b, pb, wb = trace_clock(bound, sink_net, cells)
    r = dict(verdict='FAIL', latch_path=pa, sink_path=pb, why=wa or wb)
    if a is None or b is None:
        return r
    if a == b:
        return dict(r, verdict='PASS', why='both reach input port %s through buffers only' % a)
    r['why'] = 'sink clock %s cannot be traced to the latch clock source: they enter the partition on different ports %s and %s' % (sink_net, b, a)
    if not top_text:
        r['why'] += ', and no die netlist is given'
        return r
    top = _strip(top_text)
    insts = instances_of(top, typ) if typ else {}
    if not insts:
        r['why'] += ', and the die netlist has no instance of %s' % typ
        return r
    paths = []
    for name, conns in sorted(insts.items()):
        ends = []
        for port in (a, b):
            net = conns.get(port, '').strip()
            if not net:
                r['why'] = 'port %s of instance %s is not connected in the die netlist' % (port, name)
                r['instance'] = dict(name=name, connected={p: conns.get(p) for p in (a, b)})
                return r
            if not re.fullmatch(r'[A-Za-z_]\w*', net):
                r['why'] = 'port %s of instance %s is driven by an expression %s' % (port, name, net[:60])
                return r
            ends.append(trace_clock(top, net, cells))
        if ends[0][0] is None or ends[1][0] is None or ends[0][0] != ends[1][0]:
            r['why'] = 'in the die netlist, instance %s: %s' % (name, ends[0][2] or ends[1][2] or
                                                              'different die sources %s and %s' % (ends[0][0], ends[1][0]))
            r['instance'] = dict(name=name, latch=ends[0][1], sink=ends[1][1])
            return r
        paths.append((name, ends[0][1], ends[1][1]))
    return dict(verdict='PASS', latch_path=pa, sink_path=pb, die_paths=paths[:4], instances=len(paths),
                why='same die source on all %d instances through buffers only' % len(paths))


# ------------------------------------------------------------------------------------------------ facts outside the netlist
def sdc_clocks(sdc_text):
    """{clock name: set of ports} of every create_clock on ports"""
    out = {}
    for m in re.finditer(r'(?m)^\s*create_clock\b[^\n]*?-name\s+(\S+)[^\n]*?\[get_ports\s+(\{[^}]*\}|\S+?)\]', sdc_text):
        out.setdefault(m.group(1), set()).update(m.group(2).strip('{}').split())
    return out


def lib_arcs(lib_text, pin):
    """{(related_pin, timing_type)} of every bit of input pin / bus `pin`"""
    arcs, found = set(), False
    for m in re.finditer(r'(?m)^\s*(?:bus|pin)\s*\(\s*"?%s(?:\[\d+\])?"?\s*\)\s*\{' % re.escape(pin), lib_text):
        found = True
        d, i = 1, m.end()
        while d:
            j = lib_text.find('}', i)
            k = lib_text.find('{', i, j)
            if k >= 0:
                d, i = d + 1, k + 1
            else:
                d, i = d - 1, j + 1
        for x in re.split(r'\btiming\s*\(\s*\)', lib_text[m.end():i - 1])[1:]:
            r = re.search(r'related_pin\s*:\s*"([^"]+)"', x)
            t = re.search(r'timing_type\s*:\s*"?([a-z_]+)', x)
            arcs.add((r.group(1) if r else None, t.group(1) if t else 'combinational'))
    return arcs if found else None


def lib_clock_pins(lib_text):
    return {m.group(1) for m in re.finditer(r'pin\s*\(\s*"?(\w+)"?\s*\)\s*\{[^{}]*?\bclock\s*:\s*true', lib_text)}


def contracts(sinks, libs, sdc_text, latch_clock_port, traces, enforce=True):
    """-> ({output port: fact text}, {output port: refusal}) per sink port of the slice"""
    ok, bad = {}, {}
    clocks = sdc_clocks(sdc_text)
    same = [(n, p) for n, p in clocks.items() if latch_clock_port in p]
    cache = {}
    for port, s in sinks.items():
        text = libs.get(s['cell'])
        if text is None:
            bad[port] = 'no liberty for %s' % s['cell']
            continue
        key = (s['cell'], s['pin'])
        if key not in cache:
            cache[key] = (lib_arcs(text, s['pin']), lib_clock_pins(text))
        arcs, ckpins = cache[key]
        if not arcs:
            bad[port] = '%s/%s: no timing arc in the liberty' % key
            continue
        rel = {r for r, _ in arcs}
        types = {t for _, t in arcs}
        if len(rel) != 1 or types != {'setup_rising', 'hold_rising'} or not rel <= ckpins:
            bad[port] = '%s/%s: arcs %s are not exactly rising-edge setup / hold of one clock pin' % (key + (sorted(map(str, arcs)),))
            continue
        if rel != {'ck'}:
            bad[port] = '%s/%s: clock pin %s is not the pin whose net was traced (ck)' % (key + (sorted(rel),))
            continue
        hit = [n for n, p in same if s['ck_net'] in p]
        t = traces.get(s['ck_net']) or dict(verdict='FAIL', why='no trace of clock net %s' % s['ck_net'])
        if t['verdict'] != 'PASS' and enforce:
            bad[port] = '%s CLOCK-UNTRACED: %s' % (port, t['why'])
            continue
        ok[port] = '%s.%s -> %s/%s setup_rising+hold_rising(ck); clock trace %s -> %s: %s (SDC groups them under %s: evidence only)' % (
            s['inst'], s['pin'], s['cell'], s['pin'], latch_clock_port, s['ck_net'], t['verdict'], hit[0] if hit else 'nothing')
    return ok, bad


# ------------------------------------------------------------------------------------------------ the netlist rule
def _clock_root(nl, b):
    """(input-port name, bit index, parity) reached through buffers / inverters only; None = gated or not a port"""
    parity, seen = 0, set()
    while isinstance(b, int) and b not in seen:
        seen.add(b)
        d = nl.drv.get(b)
        if d is None:
            return None
        if d[0] == 'in':
            return d[1], d[2], parity
        if d[0] != 'gate':
            return None
        c = nl.cells[d[1]]
        if c['type'] in ('$_NOT_', '$not', '$logic_not'):
            parity ^= 1
        elif c['type'] != '$_BUF_':
            return None
        if len(c['conn']['A']) != 1:
            return None
        b = c['conn']['A'][0]
    return None


def _posedge(nl, cell):
    """(clock port, index) of a rising-edge flop clocked by a clean, non-inverted port; None otherwise"""
    c = nl.cells[cell]
    if not POSEDGE.match(c['type']):
        return None
    r = _clock_root(nl, c['conn']['C'][0])
    return None if r is None or r[2] else (r[0], r[1])


def check_latches(off, match, port_ok, port_bad):
    """-> (keys of provably bypassable latches, rows, errors).  rows: one per latch bit with its source and sink classes."""
    rx = re.compile(match)
    users = off.users()
    outbits = {}
    for pn, (d, bits) in off.ports.items():
        if d == 'output':
            for i, b in enumerate(bits):
                outbits.setdefault(b, []).append((pn, i))
    keys, rows, errs = [], [], []
    for key, cell in sorted(off.regs.items()):
        c = off.cells[cell]
        if not c['type'].startswith('$_DLATCH') or not rx.search(key):
            continue
        m = re.match(r'^\$_DLATCH_([NP])_$', c['type'])
        why = []
        ck = None
        if not m:
            why.append('latch type %s has set / reset' % c['type'])
        else:
            r = _clock_root(off, c['conn']['E'][0])
            if r is None:
                why.append('L1 gated or non-port clock')
            else:
                level = (1 if m.group(1) == 'P' else 0) ^ r[2]
                if level != 0:
                    why.append('L1 transparent while the clock is HIGH')
                ck = (r[0], r[1])
        src = off.drv.get(c['conn']['D'][0])
        if src is None or src[0] != 'reg':
            why.append('L2 D is not driven directly by a flop (%s)' % (src[0] if src else 'constant / undriven'))
        else:
            sck = _posedge(off, off.regs[src[1]])
            if sck is None:
                why.append('L2 source %s is not a rising-edge flop on a clean clock' % src[1])
            elif ck is not None and sck != ck:
                why.append('L2 source clock %s differs from the latch clock %s' % (sck[0], ck[0]))
        q = c['conn']['Q'][0]
        classes = []
        for cn, pin in users.get(q, []):
            u = off.cells[cn]
            if pin == 'D' and EN.FF_RE.match(u['type']) and _posedge(off, cn) == ck:
                classes.append(('flop', ''))
            else:
                why.append('L3 Q read by %s pin %s' % (u['type'], pin))
        for pn, i in outbits.get(q, []):
            if pn in port_ok:
                classes.append(('port', pn))
            else:
                why.append('L4 sink %s[%d]: %s' % (pn, i, port_bad.get(pn, 'output port without a sink contract')))
                classes.append(('port', pn))                    # the matrix row stays: an unproven sink is UNOBSERVED
        if why:
            errs.append('%s: %s' % (key, '; '.join(sorted(set(why))[:3])))
        else:
            keys.append(key)
        rows.append(dict(latch=key, clock=ck[0] if ck else None, sinks=classes, ok=not why))
    return keys, rows, errs


def matrix(rows):
    """latch instance x sink class -> bits; a latch bit with no reader is the UNOBSERVED class"""
    out = {}
    for r in rows:
        inst = re.sub(r'(\.q(_reg)?)?(\[\d+\])*$', '', r['latch'])
        for kind, name in (r['sinks'] or [('UNOBSERVED', '')]):
            k = '%s | %s' % (inst, name if kind == 'port' else kind)
            out[k] = out.get(k, 0) + 1
    return out


def prepare(spec, paths, out, text=lambda p: Path(p).read_text(errors='replace')):
    """build the two slices of x_structural.lockups from the REAL bound OFF netlist; -> (off .sv, on .sv, facts)
    spec: {bound, cells, sdc, libs {cell: path}, match, clock_port[, top, type, clock_trace, on_bound, on_cells]}"""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    off_text, sinks = slice_bound(text(paths(spec['bound'])), text(paths(spec['cells'])))
    if spec.get('on_bound'):
        on_text, on_sinks = slice_bound(text(paths(spec['on_bound'])), text(paths(spec.get('on_cells', spec['cells']))))
        if on_sinks != sinks:
            raise LockupError('ON hard-block pins differ from OFF: %s' % sorted(set(on_sinks.items() - sinks.items() if False else
                              [p for p in set(sinks) | set(on_sinks) if sinks.get(p) != on_sinks.get(p)]))[:4])
    else:
        on_text = wire_through(off_text)
    (out / 'slice_off.sv').write_text(off_text)
    (out / 'slice_on.sv').write_text(on_text)
    libs = {c: text(paths(p)) for c, p in spec['libs'].items()}
    latch_ck = spec.get('clock_port', 'clk')
    top = text(paths(spec['top'])) if spec.get('top') else None
    traces = {n: trace_pair(text(paths(spec['bound'])), text(paths(spec['cells'])), latch_ck, n, top, spec.get('type'))
              for n in sorted({x['ck_net'] for x in sinks.values() if x['ck_net']})}
    # clock_trace = 'report' (the post-gate netlist comparison only): the trace is recorded, the exactness step judges it
    ok, bad = contracts(sinks, libs, text(paths(spec['sdc'])), latch_ck, traces, spec.get('clock_trace') != 'report')
    facts = dict(sink_contracts=ok, sink_refusals=bad, sinks=sinks, clock_trace=traces,
                 on_netlist='really bound RTL' if spec.get('on_bound') else 'construct applied to the real OFF cone (the rebound RTL is checked after the row gate)',
                 hold='NOT PROVEN HERE: the latches exist for hold; FF internal hold >= 0 is decided by the rebuilt kit sign-off')
    return out / 'slice_off.sv', out / 'slice_on.sv', facts


def bypass_latches(off, spec, facts):
    """-> (OFF with the proven latches wired through, report, errors)"""
    keys, rows, errs = check_latches(off, spec['match'], facts['sink_contracts'], facts['sink_refusals'])
    if not rows:
        errs.append('no latch matches %r' % spec['match'])
    rep = dict(latches_bypassed=len(keys), latches_seen=len(rows), matrix=matrix(rows), sink_contracts=facts['sink_contracts'],
               sink_refusals=facts['sink_refusals'], clock_trace=facts['clock_trace'],
               on_netlist=facts['on_netlist'], hold=facts['hold'],
               unobserved=[r['latch'] for r in rows if not r['sinks']][:50])
    return (EN.bypass(off, keys) if not errs else off), rep, errs


def coverage_cells(off, spec, facts, resp):
    """one cell per latch instance x sink: OBSERVED when withdrawing that sink's contract makes exactly those latch bits
    unprovable (so the verdict really depends on it); a latch bit nobody reads is UNOBSERVED"""
    rows = check_latches(off, spec['match'], facts['sink_contracts'], facts['sink_refusals'])[1]
    scopes = sorted({l['scope'] for r in resp.get('results', []) for l in r.get('lag', [])}) or ['lockups']
    cells, probed = [], {}
    for key, bits in sorted(matrix(rows).items()):
        inst, sink = key.split(' | ')
        seen = []
        if sink in facts['sink_contracts']:
            if sink not in probed:
                less = {p: v for p, v in facts['sink_contracts'].items() if p != sink}
                probed[sink] = ' '.join(check_latches(off, spec['match'], less, facts['sink_refusals'])[2])
            if 'L4 sink %s[' % sink in probed[sink] and inst in probed[sink]:
                seen = ['structural: contract withdrawn']
        elif sink == 'flop':
            seen = ['structural: register identity']
        cells.append(dict(entry=scopes[0], member=inst, consumer=sink, fed=True, bits=bits, observed_by=seen))
    return cells


def mutations(off, spec, facts):
    """each violated condition applied to the real OFF netlist must be refused: yields (name, refused?, why)"""
    keys, rows, errs = check_latches(off, spec['match'], facts['sink_contracts'], facts['sink_refusals'])
    if errs or not keys:
        return
    k = keys[len(keys) // 2]
    cell = off.regs[k]
    row = next(r for r in rows if r['latch'] == k)

    def run(nl, ok=None):
        e = check_latches(nl, spec['match'], facts['sink_contracts'] if ok is None else ok, facts['sink_refusals'])[2]
        return bool(e), (e or [''])[0][:240]

    def edit(**conn):
        nl = off.copy()
        c = nl.cells[cell]
        t = conn.pop('type', c['type'])
        nl.cells[cell] = dict(c, type=t, conn=dict(c['conn'], **{p: [b] for p, b in conn.items()}))
        nl._reindex()
        return nl
    t = off.cells[cell]['type']
    yield ('latch-transparent-high',) + run(edit(type='$_DLATCH_P_' if t == '$_DLATCH_N_' else '$_DLATCH_N_'))
    other = next((b for pn, (d, bits) in sorted(off.ports.items()) if d == 'input' and pn != row['clock'] for b in bits
                  if isinstance(b, int)), None)
    if other is not None:
        yield ('latch-other-clock-net',) + run(edit(E=other))
        yield ('latch-fed-by-input-port',) + run(edit(D=other))
    ports = [n for kind, n in row['sinks'] if kind == 'port']
    if ports:
        yield ('sink-without-contract',) + run(off, {p: v for p, v in facts['sink_contracts'].items() if p != ports[0]})


def rebound(a):
    """the post-gate check: structural rule between the real OFF kit cone and the really bound ON cone"""
    import exact_check as XC
    libs = {}
    for p in a.lib:
        libs[re.sub(r'_(tt|ff|ss)$', '', Path(p).stem)] = str(Path(p).resolve())
    spec = dict(netlist_off={}, netlist_on={}, lockups=dict(clock_trace='report', bound=str(Path(a.off_bound).resolve()), cells=str(Path(a.cells).resolve()),
                on_bound=str(Path(a.on_bound).resolve()), on_cells=str(Path(a.on_cells or a.cells).resolve()),
                sdc=str(Path(a.sdc).resolve()), libs=libs, match=a.match, clock_port='clk'))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    resp = out / 'rebound_response.json'
    resp.write_text(json.dumps(dict(schema='autoloop.cut_response.v1', die='QC', type='rebound', iter=0, results=[], outputs=[],
                                    exact=dict(x_structural=spec))))
    ctx = XC.Ctx(str(resp), str(out), HERE, 'local')
    try:
        res, muts = XC.structural(ctx, {})
    except (XC.CheckError, LockupError, EN.NetError) as e:
        res, muts = dict(verdict='FAIL', errors=[str(e)[:1500]]), []
    blind = [m['name'] for m in muts if m['verdict'] != 'FAIL']
    res['mutations'] = muts
    if blind:
        res.update(verdict='CHECK-BLIND', blind=blind)
    (out / 'rebound.json').write_text(json.dumps(res, indent=1) + '\n')
    clocks = {n: t['verdict'] for n, t in ((res.get('lockups') or {}).get('clock_trace') or {}).items()}
    print('rebound netlist comparison %s: %s; clock trace (judged by the exactness step, not here): %s'
          % (res['verdict'], (res.get('errors') or [''])[:2], clocks))
    return 0 if res['verdict'] == 'PASS' else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('rebound')
    for x in ('--off-bound', '--on-bound', '--cells', '--sdc', '--out'):
        r.add_argument(x, required=True)
    r.add_argument('--on-cells')
    r.add_argument('--lib', action='append', required=True)
    r.add_argument('--match', default=r'u_lk_nk_')
    return rebound(ap.parse_args(argv))


if __name__ == '__main__':
    sys.exit(main())
