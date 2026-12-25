#!/usr/bin/env python3
"""exact_mcp.py -- AUTOLOOP enable lint: is `set_multicycle_path -setup C -from F -to T` true of the bound netlist?

  exact_mcp.py lint --spec SPEC.json --out DIR [--yosys BIN] [--no-mutations] [--max-launch-mutants N]
      -> DIR/mcp.json; exit 0 PASS, 1 REFUSED, 3 CHECK-BLIND, 2 usage / internal error.

SPEC (JSON; relative paths are relative to the spec file):
  netlist [verilog]   the bound gate netlist (hierarchical or flat)     liberty [.lib/.lib.gz] cell functions, or
      "platform" ($OT_ASAP7_LIB, else copied from the flow image with docker)
  blackbox [verilog] / macro_liberty [.lib] of macros and hard cores      top     module
  clocks   [globs]    ports of the ONE clock domain                     from    [globs] launch register nets
  to       [globs]    capture register nets, or "inst/pin*" macro pins   c       claimed access cycles (>= 2)
  assume   {port: 0|1} constants (test mode ...)                         reset   {"port","active","cycles"} (optional)
  depth    sequential depth of the enable cone kept (default 6; registers beyond are free inputs)
  maxsteps k-induction bound (default 24)
  "json": FILE        use an existing yosys write_json netlist instead of netlist/liberty
Globs: '*' is the only wildcard (brackets are literal); '$_DFF..' cell suffixes are not part of a name.  The same strings
go into the SDC (tools/diecomp/constructs/emit.py kind mcp_paths), so the constraint and the proof name one set.

PROPERTY, per capture bit and every cycle n: if the capture samples in cycle n, its data (and its clock enable, always)
is determinate when every launch register that CHANGED on any of the last C-1 edges is treated as unknown (ternary
X propagation through the gates: glitch-safe, not just boolean insensitivity).  A flop samples when its integrated clock
gate is on (hold muxes are seen by the X propagation itself); a macro / hard-core pin samples EVERY cycle.  Proof:
yosys `sat -tempinduct` (base from the reset assumption + k-induction).  Registers of the enable logic beyond `depth`
and all other sequential / black-box outputs are free inputs (over-approximation: it can only lose a proof).
PASS: induction proven AND every generated mutation fails.  REFUSED: counterexample.  CHECK-BLIND: not proven (induction
did not converge; something the model does not cover: latch / negedge / foreign clock in the pair, path through a black
box or into an async pin) or a mutation that does not fail.  Unproven is never PASS.
MUTATIONS (all must fail): widen:<g>  an enable (capture's, else launch's) stays on one more cycle;
free:<flop>  that launch register toggles every cycle;  c-plus-1  the same hardware claimed as C+1.
Not checked: that the netlist is the one the kit routes (the spec names it; sha256 recorded), hold (the SDC pairs
setup C with hold C-1; FF hold stays the sign-off number), reset recovery."""
import argparse
import glob
import hashlib
import json
import os
import pwd
import re
import shutil
import subprocess
import sys

SCHEMA = 'autoloop.mcp_lint.v1'
COMB = {'$_BUF_': 'buf', '$_NOT_': 'not', '$_AND_': 'and', '$_NAND_': 'nand', '$_OR_': 'or', '$_NOR_': 'nor',
        '$_XOR_': 'xor', '$_XNOR_': 'xnor', '$_ANDNOT_': 'andnot', '$_ORNOT_': 'ornot', '$_MUX_': 'mux',
        '$not': 'not', '$and': 'and', '$or': 'or', '$xor': 'xor', '$xnor': 'xnor', '$mux': 'mux', '$pos': 'buf'}
ICG = re.compile(r'^ICG\w*')


class Blind(Exception):
    pass


class Usage(Exception):
    pass


def glob_re(g):
    return re.compile('^' + '.*'.join(re.escape(p) for p in g.split('*')) + '$')


def clean(name):
    return re.sub(r'\$_[A-Z0-9_]+_$', '', name.lstrip('\\'))


# ---------------------------------------------------------------------------------------------------------- netlist
class Net:
    """flattened gate netlist from yosys write_json.  Bits are ints or the constants '0' / '1' / 'x'."""

    def __init__(self, j, top, clock_globs):
        mod = j['modules'][top]
        self.ports = {n: p for n, p in mod['ports'].items()}
        self.names = {}                                       # bit -> [alias names]
        for n, v in mod.get('netnames', {}).items():
            bits = v['bits']
            off, up = v.get('offset', 0), v.get('upto', 0)
            for i, b in enumerate(bits):
                if isinstance(b, int):
                    idx = off + (len(bits) - 1 - i if up else i)
                    full = n if len(bits) == 1 and not off else '%s[%d]' % (n, idx)
                    self.names.setdefault(b, []).append(clean(full))
        self.inport = {}
        for n, p in self.ports.items():
            if p['direction'] == 'input':
                for i, b in enumerate(p['bits']):
                    self.inport[b] = n if len(p['bits']) == 1 else '%s[%d]' % (n, i)
        cg = [glob_re(g) for g in clock_globs]
        self.clockbits = {b for b, n in self.inport.items() if any(r.match(n) for r in cg)}
        self.comb = {}                                        # out bit -> (op, [in bits])
        self.ff = {}                                          # q bit -> dict
        self.latch = {}                                       # q bit -> dict
        self.bbout = {}                                       # out bit -> (cell, pin)
        self.bbin = {}                                        # cell -> {pin: [bits]}
        self.icg = {}                                         # gclk bit -> (clk, ena, se)
        self.bbtype = {}
        const = {}
        for cname, c in mod.get('cells', {}).items():
            t, con = c['type'], c['connections']
            if t in COMB:
                op = COMB[t]
                y = con['Y']
                for i, ob in enumerate(y):
                    pick = lambda p: con[p][i] if len(con[p]) > 1 else con[p][0]
                    if op in ('buf', 'not'):
                        self.comb[ob] = (op, [pick('A')])
                    elif op == 'mux':
                        self.comb[ob] = (op, [pick('A'), pick('B'), con['S'][0]])
                    else:
                        self.comb[ob] = (op, [pick('A'), pick('B')])
            elif t.startswith(('$_DFF', '$_SDFF', '$_ALDFF', '$_FF_', '$_DFFE')):
                m = re.match(r'^\$_(DFFE|DFFSR|DFF|SDFFE|SDFFCE|SDFF|DFFSRE|ALDFF|ALDFFE|FF)_([A-Z0-9]*)_?$', t)
                kind, pol = (m.group(1), m.group(2)) if m else ('?', '')
                q = con['Q'][0]
                f = dict(d=con['D'][0], clk=con.get('C', [None])[0], neg=pol[:1] == 'N', cell=clean(cname),
                         asyn=[con[p][0] for p in ('R', 'S', 'L') if p in con and isinstance(con[p][0], int)],
                         simple=(kind in ('DFF', 'DFFSR') and 'E' not in con))
                self.ff[q] = f
            elif t.startswith(('$_DLATCH', '$_SR_')):
                self.latch[con['Q'][0]] = dict(d=con.get('D', [None])[0], en=con.get('E', [None])[0], cell=clean(cname))
            elif ICG.match(t):
                self.icg[con['GCLK'][0]] = (con['CLK'][0], con['ENA'][0], con.get('SE', ['0'])[0])
            elif t == '$scopeinfo':
                continue
            else:
                dirs = c.get('port_directions') or {}
                if not dirs:
                    raise Blind('cell type %s has no port directions (no model and no blackbox stub)' % t)
                nm = clean(cname)
                self.bbtype[nm] = t
                self.bbin.setdefault(nm, {})
                for pin, bits in con.items():
                    if dirs.get(pin) == 'input':
                        self.bbin[nm][pin] = bits
                    else:
                        for i, b in enumerate(bits):
                            self.bbout[b] = (nm, pin if len(bits) == 1 else '%s[%d]' % (pin, i))
        del const

    def name(self, b):
        if not isinstance(b, int):
            return str(b)
        al = self.names.get(b) or []
        al = sorted(al, key=lambda n: (n.startswith('$'), '$' in n, len(n)))
        return al[0] if al else self.inport.get(b, 'n%d' % b)

    def matches(self, b, globs):
        al = (self.names.get(b) or []) + ([clean(self.ff[b]['cell'])] if b in self.ff else [])
        return any(g.match(a) for g in globs for a in al)

    def clock_of(self, bit):
        """-> ('main'|'other', parity, [(ena, se)]) of a clock net"""
        par, ens = 0, []
        for _ in range(10000):
            if bit in self.clockbits:
                return 'main', par, ens
            if bit in self.icg:
                clk, ena, se = self.icg[bit]
                ens.append((ena, se))
                bit = clk
                continue
            g = self.comb.get(bit)
            if g and g[0] in ('buf', 'not'):
                par ^= g[0] == 'not'
                bit = g[1][0]
                continue
            return 'other', par, ens
        raise Blind('clock trace does not end')

    def ff_clock(self, q):
        f = self.ff[q]
        dom, par, ens = self.clock_of(f['clk'])
        return dom, bool(f['neg']) ^ bool(par), ens

    def cone(self, roots):
        """combinational fan-in -> (ordered comb bits, source bits)"""
        order, src, seen = [], set(), set()
        stack = [(b, False) for b in roots]
        while stack:
            b, done = stack.pop()
            if not isinstance(b, int):
                continue
            if done:
                order.append(b)
                continue
            if b in seen:
                continue
            seen.add(b)
            g = self.comb.get(b)
            if g is None:
                src.add(b)
                continue
            stack.append((b, True))
            stack.extend((i, False) for i in g[1])
        return order, src


# ---------------------------------------------------------------------------------------------------------- the pair
def select(net, spec):
    fg = [glob_re(g) for g in spec['from']]
    launch = sorted(q for q in net.ff if net.matches(q, fg))
    if not launch:
        extra = [net.name(q) for q in net.latch if net.matches(q, fg)]
        raise Blind('launch set selects latches %s: not modelled' % extra[:3] if extra else
                    'launch set %s selects no register (the SDC would select nothing)' % spec['from'])
    caps = []                                                    # (name, data bit, [(ena, se)], is_macro_pin)
    for g in spec['to']:
        hit = 0
        if '/' in g:
            inst, pin = g.rsplit('/', 1)
            ir, pr = glob_re(inst), glob_re(pin)
            for nm, pins in sorted(net.bbin.items()):
                if not ir.match(nm):
                    continue
                for p, bits in sorted(pins.items()):
                    for i, b in enumerate(bits):
                        full = p if len(bits) == 1 else '%s[%d]' % (p, i)
                        if pr.match(full) or pr.match(p):
                            caps.append(('%s/%s' % (nm, full), b, [], True))
                            hit += 1
        else:
            r = [glob_re(g)]
            for q in sorted(net.ff):
                if net.matches(q, r):
                    dom, neg, ens = net.ff_clock(q)
                    if dom != 'main' or neg:
                        raise Blind('capture %s is clocked on %s' % (net.name(q), 'the falling edge' if neg else 'a foreign clock'))
                    if not net.ff[q]['simple']:
                        raise Blind('capture %s: flop type with its own enable / sync reset is not modelled' % net.name(q))
                    caps.append((net.name(q), net.ff[q]['d'], ens, False))
                    hit += 1
            for q in net.latch:
                if net.matches(q, r):
                    raise Blind('capture %s is a latch: not modelled' % net.name(q))
        if not hit:
            raise Blind('capture glob %r selects nothing (the SDC would select nothing)' % g)
    for q in launch:
        dom, neg, _ = net.ff_clock(q)
        if dom != 'main' or neg:
            raise Blind('launch %s is clocked on %s' % (net.name(q), 'the falling edge' if neg else 'a foreign clock'))
        if net.ff[q]['asyn']:
            for b in net.ff[q]['asyn']:
                if net.cone([b])[1] & set(launch):
                    raise Blind('launch set feeds an async pin of %s' % net.name(q))
    return launch, caps


def taint(net, launch, caps):
    """which captures have a combinational path from a launch register; refuses paths the model cannot judge"""
    lset = set(launch)
    paired, roots = [], []
    for c in caps:
        _, d, ens, _m = c
        order, src = net.cone([d] + [b for e in ens for b in e if isinstance(b, int)])
        for s in src:
            if s in net.latch:
                lorder, lsrc = net.cone([x for x in (net.latch[s]['d'], net.latch[s]['en']) if isinstance(x, int)])
                if lsrc & lset:
                    raise Blind('path from the launch set through latch %s to %s: latches are not modelled' % (net.name(s), c[0]))
            if s in net.bbout:
                inst = net.bbout[s][0]
                bits = [b for v in net.bbin[inst].values() for b in v]
                if net.cone(bits)[1] & lset:
                    raise Blind('%s reads black box %s whose inputs depend on the launch set: path through a black box is not '
                                'modelled' % (c[0], inst))
            if s in net.icg:
                raise Blind('a gated clock is used as data towards %s' % c[0])
        if src & lset:
            paired.append(c)
    if not paired:
        raise Blind('no combinational path from the launch set to the capture set (the exception would time nothing)')
    return paired


# ---------------------------------------------------------------------------------------------------------- the model
def ternary(op, v, u):
    if op == 'buf':
        return v[0], u[0]
    if op == 'not':
        return '~%s' % v[0], u[0]
    if op in ('andnot', 'ornot'):
        v = [v[0], '~%s' % v[1]]
        op = op[:-3]
    if op in ('and', 'nand'):
        ov = '%s & %s' % (v[0], v[1])
        ou = None if u == ['0', '0'] else '(%s | %s) & (%s | %s) & (%s | %s)' % (u[0], u[1], v[0], u[0], v[1], u[1])
    elif op in ('or', 'nor'):
        ov = '%s | %s' % (v[0], v[1])
        ou = None if u == ['0', '0'] else '(%s | %s) & (~%s | %s) & (~%s | %s)' % (u[0], u[1], v[0], u[0], v[1], u[1])
    elif op in ('xor', 'xnor'):
        ov = '%s ^ %s' % (v[0], v[1])
        ou = None if u == ['0', '0'] else '%s | %s' % (u[0], u[1])
    elif op == 'mux':                                            # A when S=0, B when S=1
        ov = '%s ? %s : %s' % (v[2], v[1], v[0])
        ou = None if u == ['0', '0', '0'] else '%s ? (%s | %s | (%s ^ %s)) : (%s ? %s : %s)' % (
            u[2], u[0], u[1], v[0], v[1], v[2], u[1], u[0])
        return ov, ou or '0'
    else:
        raise Blind('gate %s not modelled' % op)
    if op in ('nand', 'nor', 'xnor'):
        ov = '~(%s)' % ov
    return ov, ou or '0'


def model(net, spec, launch, caps, mut=None):
    """verilog miter of the cone: output `ok` is the property.  mut = None | ('widen', ena bit) | ('free', q bit)"""
    c, depth = spec['c'], spec.get('depth', 6)
    roots = []
    for _, d, ens, _m in caps:
        roots += [d] + [b for e in ens for b in e]
    reg_level, comb_order, frees, regs = {}, [], set(), []
    gates_seen = set()

    def walk(bits, level):
        order, src = net.cone([b for b in bits if isinstance(b, int)])
        for b in order:
            if b not in gates_seen:
                gates_seen.add(b)
                comb_order.append(b)
        nxt = []
        for s in src:
            if s in reg_level:
                continue
            f = net.ff.get(s)
            if f is not None and (s in launch or level < depth):
                dom, neg, ens = net.ff_clock(s)
                if dom == 'main' and not neg and f['simple'] and not f['asyn']:
                    reg_level[s] = level
                    regs.append(s)
                    nxt.append((s, ens))
                    continue
                if s in launch:
                    raise Blind('launch %s: flop with async / own enable pins is not modelled' % net.name(s))
            frees.add(s)
        return nxt

    work = walk(roots, 0)
    level = 0
    while work:
        level += 1
        bits = []
        for s, ens in work:
            bits += [net.ff[s]['d']] + [b for e in ens for b in e]
        work = walk(bits, level)
    frees -= set(reg_level)
    rst = spec.get('reset')
    assume = dict(spec.get('assume') or {})
    n = lambda b: ("1'b%s" % (b if b in ('0', '1') else '0')) if not isinstance(b, int) else 'n%d' % b
    un = {}                                                      # bit -> unknown expression name or '0'
    decl, body, inputs = [], [], []
    for b in sorted(frees):
        pname = net.inport.get(b)
        if pname in assume:
            decl.append("wire n%d = 1'b%d;" % (b, assume[pname]))
        elif rst and pname == rst['port']:
            decl.append('wire n%d = rcnt < %d ? 1\'b%d : 1\'b%d;' % (b, rst['cycles'], rst['active'], 1 - rst['active']))
        else:
            inputs.append('i%d' % b)
            decl.append('wire n%d = i%d;' % (b, b))
    for b in regs:
        decl.append('reg n%d;' % b)
    for b in comb_order:
        decl.append('wire n%d;' % b)
    decl.append("reg [7:0] rcnt = 8'd0;")
    seq = ["rcnt <= rcnt == 8'hff ? rcnt : rcnt + 8'd1;"]
    # launch history: unknown = changed on one of the last c-1 edges
    for q in launch:
        if q not in reg_level:
            continue
        terms = []
        prev = 'n%d' % q
        for j in range(c - 1):
            h = 'h%d_%d' % (q, j)
            decl.append('reg %s;' % h)
            seq.append('%s <= %s;' % (h, prev))
            terms.append('(%s ^ %s)' % (prev, h))
            prev = h
        decl.append('wire x%d = %s;' % (q, ' | '.join(terms) or "1'b0"))
        un[q] = 'x%d' % q
    U = lambda b: un.get(b, "1'b0") if isinstance(b, int) else "1'b0"
    for b in comb_order:                                         # cone() returns fan-ins first, per walk
        op, ins = net.comb[b]
        us = [U(i) if U(i) != "1'b0" else '0' for i in ins]
        ov, ou = ternary(op, [n(i) for i in ins], us)
        body.append('assign n%d = %s;' % (b, ov))
        if ou != '0' and any(x != '0' for x in us):
            decl.append('wire u%d;' % b)
            body.append('assign u%d = %s;' % (b, re.sub(r'(?<![\w\'])0(?![\w\'])', "1'b0", ou)))
            un[b] = 'u%d' % b

    widen_expr = {}

    def enable(ens):
        return ' & '.join('(%s | %s)' % (widen_expr.get(a, n(a)), n(s)) for a, s in ens) or "1'b1"

    if mut and mut[0] == 'widen':
        e = mut[1]
        decl.append('reg wz; wire we = %s | wz;' % n(e))
        seq.append('wz <= %s;' % n(e))
        widen_expr[e] = 'we'
    for q in regs:
        d, (_, _, ens) = net.ff[q]['d'], net.ff_clock(q)
        nxt = n(d)
        if mut and mut[0] == 'free' and mut[1] == q:
            seq.append('n%d <= ~n%d;' % (q, q))
            continue
        if ens:
            seq.append('if (%s) n%d <= %s;' % (enable(ens), q, nxt))
        else:
            seq.append('n%d <= %s;' % (q, nxt))
    props = []
    for _, d, ens, _m in caps:
        for a, s in ens:
            for b in (a, s):
                if U(b) != "1'b0":
                    props.append('~%s' % U(b))
        if U(d) != "1'b0":
            props.append('(~%s | ~(%s))' % (U(d), enable(ens)))
    warm = (rst['cycles'] if rst else 0) + c
    props = sorted(set(props))
    body.append('assign ok = (rcnt < %d) | (%s);' % (warm, ' &\n  '.join(props) or "1'b1"))
    v = ['module mcp_miter(input wire ck%s, output wire ok);' % ''.join(', input wire %s' % i for i in inputs)]
    v += decl + body + ['always @(posedge ck) begin'] + ['  ' + s for s in seq] + ['end', 'endmodule']
    info = dict(registers=len(regs), free_inputs=len(inputs), gates=len(comb_order), properties=len(props),
                cut_at_depth=sum(1 for s in frees if s in net.ff))
    # a widen mutation on a hold-mux select (no clock gate) rewrites the select inside the cone
    return '\n'.join(v) + '\n', info


def widen_hold(net, caps, e, pol):
    """mutant of a hold-mux enable: captures take data(e forced active) while e is active or was active last cycle,
    else keep.  Returns a netlist overlay (new bits) and the new capture list."""
    top = [10 ** 9]

    def new(op, ins):
        top[0] += 1
        net.comb[top[0]] = (op, ins)
        return top[0]

    act = e if pol else new('not', [e])
    # previous value: a pseudo flop on the main clock
    top[0] += 1
    zq = top[0]
    clk = min(net.clockbits)
    net.ff[zq] = dict(d=act, clk=clk, neg=False, cell='mcp_widen_z', asyn=[], simple=True)
    wide = new('or', [act, zq])
    new_caps, new_regs = [], []
    owners = {(net.name(q), f['d']): q for q, f in net.ff.items()}
    for name, d, ens, macro in caps:
        owner = None if macro else owners.get((name, d))
        if owner is None or ens:
            new_caps.append((name, d, ens, macro))
            continue
        order, _ = net.cone([d])
        if e not in order and e not in net.cone([d])[1]:
            new_caps.append((name, d, ens, macro))
            continue
        copy = {e: '1' if pol else '0'}
        for b in order:
            if b == e:
                continue
            op, ins = net.comb[b]
            if any(i in copy for i in ins):
                copy[b] = new(op, [copy.get(i, i) for i in ins])
        taken = copy.get(d, d)
        nd = new('mux', [owner, taken, wide])
        new_regs.append((owner, net.ff[owner]['d']))
        net.ff[owner] = dict(net.ff[owner], d=nd)
        new_caps.append((name, nd, ens, macro))
    return new_caps, new_regs, zq


def sim3(net, order, e, ev, q, qv):
    """ternary value (0,1,None) of the cone with only net e and net q known"""
    val = {e: ev, q: qv}

    def g(b):
        if not isinstance(b, int):
            return {'0': 0, '1': 1}.get(b)
        return val.get(b)

    for b in order:
        if b == e or b == q:
            continue
        op, ins = net.comb[b]
        a = [g(i) for i in ins]
        if op == 'buf':
            r = a[0]
        elif op == 'not':
            r = None if a[0] is None else 1 - a[0]
        elif op in ('and', 'nand', 'andnot', 'or', 'nor', 'ornot'):
            x, y = a
            if op in ('andnot', 'ornot'):
                y = None if y is None else 1 - y
            ctrl = 0 if op in ('and', 'nand', 'andnot') else 1
            r = ctrl if ctrl in (x, y) else (None if None in (x, y) else 1 - ctrl)
            if r is not None and op in ('nand', 'nor'):
                r = 1 - r
        elif op in ('xor', 'xnor'):
            r = None if None in a else a[0] ^ a[1] ^ (op == 'xnor')
        else:
            r = a[1] if a[2] == 1 else a[0] if a[2] == 0 else (a[0] if a[0] == a[1] else None)
        val[b] = r
    return val


def hold_controls(net, q, limit=4000):
    """nets s with polarity such that s = inactive makes the flop keep its value (D == Q for Q = 0 and 1), read from the
    netlist -> [(bit, active_polarity)]"""
    d = net.ff[q]['d']
    order, src = net.cone([d])
    if q not in src or len(order) > limit:
        return []
    out = []
    for s in list(order) + sorted(src):
        if s == q or s == d:
            continue
        for inactive in (0, 1):
            if all(sim3(net, order, s, inactive, q, qv).get(d) == qv for qv in (0, 1)):
                out.append((s, 1 - inactive))
                break
    return out


def enables(net, launch, caps):
    """the existing qualifiers, read from the netlist: [(who, kind, bit, polarity, registers)]"""
    found = {}
    names = {c[0] for c in caps if not c[3]}
    for side, regs in (('capture', [q for q in net.ff if net.name(q) in names]), ('launch', launch)):
        for q in regs:
            _, _, ens = net.ff_clock(q)
            if ens:
                found.setdefault((side, 'icg', ens[0][0], 1), []).append(q)
                continue
            hc = hold_controls(net, q)
            if hc:
                order, _ = net.cone([net.ff[q]['d']])
                pos = {b: i for i, b in enumerate(order)}
                s, pol = max(hc, key=lambda x: pos.get(x[0], -1))    # the select nearest the flop
                found.setdefault((side, 'hold', s, pol), []).append(q)
    return [dict(side=k[0], kind=k[1], bit=k[2], polarity=k[3], net=net.name(k[2]), registers=v)
            for k, v in sorted(found.items(), key=lambda kv: (kv[0][0], kv[0][2]))]


# ---------------------------------------------------------------------------------------------------------- run
def find_yosys(x=None):
    tool = '.local/opentallas-tools/yosys-0.68/bin/yosys'
    for c in (x, os.environ.get('OT_YOSYS'), os.path.expanduser('~/' + tool),
              os.path.join(pwd.getpwuid(os.getuid()).pw_dir, tool), shutil.which('yosys')):     # a caller may repoint HOME
        if c and os.access(c, os.X_OK):
            return c
    raise Usage('no yosys (--yosys or OT_YOSYS)')


def load_netlist(spec, base, out, yosys):
    path = lambda p: os.path.normpath(os.path.join(base, os.path.expandvars(p)))

    def paths(key):                                              # entries may use $VARS and globs
        out_ = []
        for p in spec.get(key, []):
            hit = sorted(glob.glob(path(p))) if any(c in p for c in '*?[') else [path(p)]
            if not hit:
                raise Usage('%s: %s matches no file' % (key, p))
            out_ += hit
        return out_
    def platform_libs():                                          # "liberty": "platform": the flow image's ASAP7 TT libs
        d = os.environ.get('OT_ASAP7_LIB')
        if not d:
            d = os.path.join(out, 'lib')
            os.makedirs(d, exist_ok=True)
            r = subprocess.run(['docker', 'run', '--rm', '--user', '%d:%d' % (os.getuid(), os.getgid()), '-v', '%s:/o' % d,
                                os.environ.get('OT_ORFS_IMAGE', 'openroad/orfs:asap7lock'), 'bash', '-c',
                                'cp /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/*VT_TT_nldm_2* /o/'],
                               capture_output=True, text=True)
            if r.returncode:
                raise Usage('cannot copy the platform liberty from the flow image: %s' % r.stderr[-600:])
        return sorted(glob.glob(os.path.join(d, '*VT_TT_nldm_2*.lib*')))
    if spec.get('json'):
        return path(spec['json'])
    outj = os.path.join(out, 'netlist.json')
    lines = []
    libs = platform_libs() if spec.get('liberty') == 'platform' else paths('liberty')
    if spec.get('liberty') == 'platform' and not libs:
        raise Usage('no platform liberty found')
    for p in libs:
        if p.endswith('.gz'):
            import gzip
            q = os.path.join(out, os.path.basename(p)[:-3])
            with gzip.open(p) as a, open(q, 'wb') as b:
                shutil.copyfileobj(a, b)
            p = q
        lines.append('read_liberty -ignore_miss_func %s' % p)
    for f in paths('macro_liberty'):                             # macros / hard cores: pins and directions only
        lines.append('read_liberty -lib -ignore_miss_func %s' % f)
    for f in spec.get('blackbox', []):
        lines.append('read_verilog -sv -lib %s' % path(f))
    for f in spec['netlist']:
        lines.append('read_verilog -sv %s' % path(f))
    lines += ['hierarchy -top %s -check' % spec['top'], 'proc', 'setattr -mod -unset keep_hierarchy',
              'setattr -unset keep_hierarchy', 'flatten', 'simplemap', 'dffunmap',
              'write_json %s' % outj]              # no opt_clean / memory: they drop a macro without used outputs
    scr = os.path.join(out, 'netlist.ys')
    open(scr, 'w').write('\n'.join(lines) + '\n')
    r = subprocess.run([yosys, '-q', '-s', scr], capture_output=True, text=True)
    if r.returncode:
        raise Usage('yosys could not read the netlist: %s' % (r.stdout + r.stderr)[-1500:])
    return outj


def prove(verilog, out, tag, yosys, maxsteps, timeout=3600):
    """-> ('proven'|'cex'|'open', log path)"""
    vf = os.path.join(out, 'miter_%s.v' % tag)
    with open(vf, 'w') as f:
        f.write(verilog)
    log = os.path.join(out, 'sat_%s.log' % tag)
    scr = ('read_verilog -sv %s; hierarchy -top mcp_miter; proc; flatten; opt_clean; async2sync; dffunmap; opt_clean; '
           'sat -tempinduct -prove ok 1 -maxsteps %d -timeout %d mcp_miter' % (vf, maxsteps, timeout))
    r = subprocess.run([yosys, '-p', scr], capture_output=True, text=True)
    text = r.stdout + r.stderr
    with open(log, 'w') as f:
        f.write(text)
    if 'Induction step proven: SUCCESS' in text:
        return 'proven', log
    if 'model found for base case: FAIL' in text:
        return 'cex', log
    if r.returncode == 0 or 'proof failed' in text.lower() or 'Reached maximum' in text:
        return 'open', log
    raise Usage('yosys sat failed: %s' % text[-1500:])


def tag_of(s):
    return re.sub(r'[^A-Za-z0-9_.-]+', '_', s)[:60]


def lint(spec, base, out, yosys=None, mutations=True, max_free=64):
    os.makedirs(out, exist_ok=True)
    yosys = find_yosys(yosys)
    c = spec.get('c')
    if not isinstance(c, int) or c < 2:
        raise Usage('c must be an integer >= 2')
    res = dict(schema=SCHEMA, verdict='CHECK-BLIND', c=c, reasons=[], mutations=[], coverage=[], enables=[],
               spec={k: spec[k] for k in ('from', 'to', 'top') if k in spec},
               netlist_sha256={f: hashlib.sha256(open(os.path.join(base, f), 'rb').read()).hexdigest()
                               for f in spec.get('netlist', [])})
    try:
        j = json.load(open(load_netlist(spec, base, out, yosys)))
        fresh = lambda: Net(j, spec['top'], spec['clocks'])
        net = fresh()
        if not net.clockbits:
            raise Usage('clocks %s match no input port' % spec['clocks'])
        launch, caps = select(net, spec)
        paired = taint(net, launch, caps)
        res.update(launch_registers=len(launch), capture_bits=len(caps), capture_bits_with_a_path=len(paired))
        en = enables(net, launch, paired)
        res['enables'] = [dict(side=e['side'], kind=e['kind'], net=e['net'], active=e['polarity'],
                               registers=len(e['registers'])) for e in en]
        free_run = dict(launch=len(set(launch) - {q for e in en if e['side'] == 'launch' for q in e['registers']}))
        res['launch_registers_without_enable'] = free_run['launch']
        v, info = model(net, spec, launch, paired)
        res['model'] = info
        got, log = prove(v, out, 'base', yosys, spec.get('maxsteps', 24))
        res['proof'] = dict(result=got, log=log)
        if got == 'cex':
            res['verdict'] = 'REFUSED'
            res['reasons'].append('counterexample: a capture samples while a launch register changed fewer than %d edges '
                                  'before%s' % (c, ' (enable cone cut at depth: may be spurious)' if info['cut_at_depth'] else ''))
            return res
        if got == 'open':
            res['reasons'].append('k-induction did not converge within %d steps (base case clean to that bound only)'
                                  % spec.get('maxsteps', 24))
            return res
        if not mutations:
            res['reasons'].append('mutations not run')
            return res

        def run(name, member, net_, caps_, spec_, mut):
            try:
                v_, _ = model(net_, spec_, launch, caps_, mut)
                g, lg = prove(v_, out, tag_of(name), yosys, spec_.get('maxsteps', 24))
                verdict = {'cex': 'FAIL', 'proven': 'PASS', 'open': 'OPEN'}[g]
            except Blind as exc:
                verdict, lg = 'ERROR', str(exc)
            res['mutations'].append(dict(name=name, expect='FAIL', verdict=verdict, log=lg))
            res['coverage'].append(dict(member=member, mutation=name,
                                        status='OBSERVED' if verdict == 'FAIL' else 'UNOBSERVED'))

        # 1 enable widened by one cycle: the capture's own qualifier, else the launch's
        cap_en = [e for e in en if e['side'] == 'capture'] or [e for e in en if e['side'] == 'launch']
        if not cap_en:
            res['coverage'].append(dict(member='enable', mutation='widen', status='UNOBSERVED'))
        for e in cap_en[:8]:
            name = 'widen:%s' % e['net']
            n2 = fresh()
            if e['kind'] == 'icg':
                run(name, e['net'], n2, paired, spec, ('widen', e['bit']))
            else:
                targets = [(n2.name(q), n2.ff[q]['d'], [], False) for q in e['registers']]
                new_caps, changed, _ = widen_hold(n2, targets, e['bit'], e['polarity'])
                if not changed:
                    run(name, e['net'], n2, paired, spec, None)
                    continue
                repl = {x[0]: x for x in new_caps}
                run(name, e['net'], n2, [repl.get(x[0], x) for x in paired], spec, None)
        for e in cap_en[8:]:
            res['coverage'].append(dict(member=e['net'], mutation='widen', status='UNOBSERVED'))
        # 2 one launch register free-running, every launch register in turn
        reach = set()
        for x in paired:
            reach |= net.cone([x[1]])[1]
        members = [q for q in launch if q in reach]
        for q in members[:max_free]:
            run('free:%s' % net.name(q), net.name(q), net, paired, spec, ('free', q))
        for q in members[max_free:]:
            res['coverage'].append(dict(member=net.name(q), mutation='free', status='UNOBSERVED'))
        # 3 C+1 claimed on the same hardware
        run('c-plus-1', 'c', net, paired, dict(spec, c=c + 1), None)
        blind = [m['name'] for m in res['mutations'] if m['verdict'] != 'FAIL']
        unobs = [x for x in res['coverage'] if x['status'] != 'OBSERVED']
        if blind or unobs:
            res['reasons'].append('mutation not observed to fail: %s%s' % (blind[:6], '; %d cell(s) UNOBSERVED' % len(unobs)))
            return res
        res['verdict'] = 'PASS'
        return res
    except Blind as exc:
        res['reasons'].append(str(exc))
        return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('lint')
    p.add_argument('--spec', required=True)
    p.add_argument('--out', required=True)
    p.add_argument('--yosys')
    p.add_argument('--no-mutations', action='store_true')
    p.add_argument('--max-launch-mutants', type=int, default=64)
    a = ap.parse_args(argv)
    try:
        spec = json.load(open(a.spec))
        res = lint(spec, os.path.dirname(os.path.abspath(a.spec)), os.path.abspath(a.out), a.yosys,
                   not a.no_mutations, a.max_launch_mutants)
    except (Usage, OSError, ValueError, KeyError) as e:
        print('exact_mcp: %s: %s' % (type(e).__name__, e), file=sys.stderr)
        return 2
    path = os.path.join(a.out, 'mcp.json')
    n = 0
    while os.path.exists(path):                                   # failed verdicts are never overwritten
        n += 1
        os.replace(path, os.path.join(a.out, 'mcp.%d.json' % n))
    open(path, 'w').write(json.dumps(res, indent=1) + '\n')
    print('exact_mcp: %s c=%d mutations=%d failing=%d %s' % (
        res['verdict'], res['c'], len(res['mutations']), sum(m['verdict'] == 'FAIL' for m in res['mutations']),
        '; '.join(res['reasons'])[:600]))
    return {'PASS': 0, 'REFUSED': 1}.get(res['verdict'], 3)


if __name__ == '__main__':
    sys.exit(main())
