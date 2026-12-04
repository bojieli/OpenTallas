#!/usr/bin/env python3
"""exact_netlist.py -- AUTOLOOP/EXACT layer 1: generic lag-consistency proof of a generator cut, independent of benches.

Input: two gate netlists (yosys write_json after `proc; flatten; memory; opt_dff; techmap`), option OFF and option ON.
Claim proved: ON is a RETIMING of OFF whose boundary lags equal the declared ones, i.e.
  * every OFF register, hard block pin and output bit exists in ON with the SAME combinational function of the same
    sources (added registers are transparent) -- no rewiring, no logic change, no dropped or added signal;
  * the added registers admit ONE consistent lag per signal: every combinational gate sees all inputs equally late, an
    existing register emits as late as its D arrives, a hard block sees every data pin (all co-travelling streams)
    equally late.  A partial cut (one bit / bundle / path not staged, reconvergence with unequal depth, a stage inside a
    loop) makes the equations inconsistent;
  * every boundary object (output bit, hard block instance, reset pin) lags by exactly what the declaration says and by
    0 when nothing declares it.
Declared exceptions (all from cut_response "exact".x_structural, nothing is inferred from the ON netlist):
  nodes     [{"scope":<lag scope>,"match":regex over hard-block instance names / "<block>.<pin>" (a side of a block with
             its own time) / output port bits / register keys}]
  static    regex over input port names: quasi-static, no lag
  reset_sources  regex over "<block>.<output pin>" of hard blocks that generate a reset (besides the reset ports)
  loop_cut  [{"scope":.., "sinks":regex over register keys}]  loop made longer: register Q keeps its time, its D arrives k later
  access    [{"scope":.., "capture":regex, "hold":regex}]     multicycle / rate: those registers gain a phase enable
  reset     [{"scope":.., "match":regex over "<reg key>.R" / "<block>.<pin>"}]   registered reset tree +k
  follow    regexes over hard-block names (or "type:<module>") whose lag is derived (stateless w.r.t. the stream, e.g. a ROM behind a delayed
            sequencer) instead of declared; all their data pins must still be equally late
  aux       regex over names of NEW logic that is control of the construct (phase counter); its outputs only feed enables
  independent [{"pin":regex,"reason":..}]  gate / block input exempt from lag equality (must carry a reason)
A scope's k comes from the response lag table (delta_cycles; access/rate from access_cycles / rate), never from here.
Mutations (netlist edits of ON, or of the declaration) must all FAIL; a passing mutation = the check is blind.
Stdlib only."""
import hashlib
import json
import re
from collections import defaultdict, deque

FF_RE = re.compile(r'^\$_(DFF|DFFE|SDFF|SDFFE|SDFFCE|ALDFF|ALDFFE|DFFSR|DFFSRE|DLATCH|DLATCHSR|SR|FF)_([NP01]*)_?$')
COMMUT = ('$_AND_', '$_OR_', '$_XOR_', '$_NAND_', '$_NOR_', '$_XNOR_', '$add', '$mul', '$and', '$or', '$xor',
          '$xnor', '$eq', '$ne', '$logic_and', '$logic_or')          # A / B may be swapped by the elaborator
CLK_PIN = r'(?i)^(c|clk|ck|ck_\w+|clk_\w+|cr|cr_s|xk|io_clk|clock)$'
RST_PIN = r'(?i)^(rs|rst|rst_n|rstn|reset|reset_n|arst_n)$'
RST_PORT = r'(?i)^(rst|rst_n|rstn|reset|reset_n|arst_n)$'
CONST = ('0', '1', 'x', 'z')


class NetError(Exception):
    pass


def stable(name):
    """a hidden yosys name without its run-specific parts (source paths, line / auto numbers)"""
    if '$' not in name:
        return name
    return re.sub(r'\d+', 'N', re.sub(r'/[^$\s:]*/', '', name))


def _key_rank(name):
    return (name.count('.'), -len(name), name)


class Netlist:
    """one flat module of a yosys JSON netlist"""

    def __init__(self, j, top=None):
        mods = j['modules']
        if top is None:
            tops = [m for m, d in mods.items() if d.get('attributes', {}).get('top')]
            cand = tops or [m for m, d in mods.items() if not _is_bb(d)]
            if len(cand) != 1:
                raise NetError('netlist needs an explicit top: %s' % cand[:5])
            top = cand[0]
        m = mods[top]
        self.top = top
        self.netnames = [(n, d['bits']) for n, d in m.get('netnames', {}).items() if not d.get('hide_name')]
        self.ports = {n: (p['direction'], list(p['bits'])) for n, p in m['ports'].items()}
        self.cells = {}
        for n, c in m.get('cells', {}).items():
            if c['type'] == '$scopeinfo':
                continue
            ty = c['type']
            if ty.startswith('$paramod'):                 # a parameterised black box is a hard block, not a gate
                ty = 'paramod:' + ty
            self.cells[n] = dict(type=ty, dirs=c.get('port_directions', {}), params=c.get('parameters', {}),
                                 conn={p: list(b) for p, b in c['connections'].items()})
        names = {}
        for n, d in m.get('netnames', {}).items():
            hide = 1 if d.get('hide_name', 0) else (2 if n in self.ports else 0)
            for i, b in enumerate(d['bits']):
                if isinstance(b, int):
                    k = ((2, 0, 1)[hide],) + _key_rank(n)         # signal name, else port alias, else hidden
                    full = n if len(d['bits']) == 1 else '%s[%d]' % (n, i)
                    if b not in names or k > names[b][0]:
                        names[b] = (k, full)
        self.names = {b: v[1] for b, v in names.items()}
        self._reindex()

    def aliases(self):
        """{bit: every public name of it}"""
        out = {}
        for n, bits in self.netnames:
            for i, b in enumerate(bits):
                if isinstance(b, int):
                    out.setdefault(b, []).append(n if len(bits) == 1 else '%s[%d]' % (n, i))
        return out

    def users(self):
        """{bit: [(cell, pin)]} of every input pin"""
        out = {}
        for n, c in self.cells.items():
            for p, bits in c['conn'].items():
                if c['dirs'].get(p) != 'output' and not (p == 'Q' and FF_RE.match(c['type'])):
                    for b in set(bits):
                        if isinstance(b, int):
                            out.setdefault(b, []).append((n, p))
        return out

    def copy(self):
        n = object.__new__(Netlist)
        n.top = self.top
        n.ports = {k: (d, list(b)) for k, (d, b) in self.ports.items()}
        n.cells = {k: dict(c) for k, c in self.cells.items()}
        n.names, n.netnames = self.names, self.netnames
        n._reindex()
        return n

    def _reindex(self):
        """driver of every bit, and the register keys"""
        drv, regs = {}, {}
        for pn, (d, bits) in self.ports.items():
            if d in ('input', 'inout'):
                for i, b in enumerate(bits):
                    drv[b] = ('in', pn, i)
        for n, c in self.cells.items():
            t = c['type']
            if FF_RE.match(t):
                q = c['conn']['Q'][0]
                # `rename -wire` before flatten names a register cell after its own Q signal (hierarchical, stable even when
                # an added register takes over a downstream net's other names); a hidden cell name falls back to the net
                key = re.sub(r'_reg$', '', n) if not n.startswith('$') else self.names.get(q, n)
                if n.startswith('$'):
                    key = stable(key)
                while key in regs:
                    key += "'"
                regs[key] = n
                drv[q] = ('reg', key, 0)
                continue
            gate = t.startswith('$')
            for p, bits in c['conn'].items():
                if c['dirs'].get(p) == 'output':
                    for i, b in enumerate(bits):
                        if isinstance(b, int):
                            drv[b] = ('gate' if gate else 'block', n, (p, i))
        self.drv, self.regs = drv, regs


def _is_bb(d):
    a = d.get('attributes', {})
    return bool(a.get('blackbox') or a.get('whitebox'))


def load(path_or_obj, top=None):
    if isinstance(path_or_obj, dict):
        return Netlist(path_or_obj, top)
    with open(path_or_obj) as f:
        return Netlist(json.load(f), top)


class DSU:
    """weighted union-find: x(a) = x(root) + off"""

    def __init__(self):
        self.p, self.o = {}, {}

    def find(self, a):
        p, o = self.p, self.o
        if a not in p:
            p[a], o[a] = a, 0
            return a, 0
        path = []
        while p[a] != a:
            path.append(a)
            a = p[a]
        acc = 0
        for n in reversed(path):
            acc += o[n]
            p[n], o[n] = a, acc
        return a, (o[path[0]] if path else 0)

    def eq(self, a, b, k):
        """add x(a) = x(b) + k; returns None, or the contradiction (x(a)-x(b) already known)"""
        ra, oa = self.find(a)
        rb, ob = self.find(b)
        if ra == rb:
            return None if oa - ob == k else oa - ob
        self.p[ra], self.o[ra] = rb, ob + k - oa
        return None


ZERO = ('zero',)


def reset_class(nl, rst_port_re, sources=None):
    """bits that carry (a registered copy of) a reset port: quasi-static in data, timed as reset at R / S pins"""
    rc = set()
    for pn, (d, bits) in nl.ports.items():
        if d == 'input' and re.search(rst_port_re, pn):
            rc.update(b for b in bits if isinstance(b, int))
    if sources:                                          # a hard block that generates a partition reset: "inst.pin"
        for n, c in nl.cells.items():
            if c['type'].startswith('$'):
                continue
            for p, bits in c['conn'].items():
                if c['dirs'].get(p) == 'output' and re.search(sources, '%s.%s' % (n, p)):
                    rc.update(b for b in bits if isinstance(b, int))
    if not rc:
        return rc
    users = defaultdict(list)
    for n, c in nl.cells.items():
        if not c['type'].startswith('$'):
            continue
        for p, bits in c['conn'].items():
            if c['dirs'].get(p) != 'output' and p != 'C':
                for b in bits:
                    if isinstance(b, int):
                        users[b].append(n)

    def good(b):
        return b in CONST or b in rc
    work = deque(rc)
    while work:
        b = work.popleft()
        for n in users.get(b, ()):
            c = nl.cells[n]
            ins = [x for p, bits in c['conn'].items() if c['dirs'].get(p) != 'output' and p != 'C' for x in bits]
            m = FF_RE.match(c['type'])
            if m:
                # a reset synchroniser register: D constant / reset-class, any async R reset-class
                if not all(good(x) for x in ins):
                    continue
                outs = c['conn']['Q']
            else:
                if not all(good(x) for x in ins):
                    continue
                outs = [x for p, bits in c['conn'].items() if c['dirs'].get(p) == 'output' for x in bits]
            for o in outs:
                if isinstance(o, int) and o not in rc:
                    rc.add(o)
                    work.append(o)
    return rc


def static_class(nl, static_re):
    st = set()
    if static_re:
        for pn, (d, bits) in nl.ports.items():
            if d == 'input' and re.search(static_re, pn):
                st.update(b for b in bits if isinstance(b, int))
    return st


class Structural:
    """one OFF / ON comparison under one declaration"""

    def __init__(self, off, on, spec, lags, cone=None, only=None, classify=None):
        """off / on: Netlist; spec: x_structural dict; lags: {scope: lag entry}.  only + cone: coverage probe of one consumer
        class: only the equations of the logic in `cone` (the class's fan-in) are written, and of the declared objects only
        those of class `only` (classify(label)) are pinned"""
        self.off, self.on, self.spec, self.lags = off, on, spec, lags
        self.cone, self.only, self.classify, self.declared = cone, only, classify, {}
        self.errors = []
        self.clk_re = spec.get('clock_pin_re', CLK_PIN)
        self.rst_re = spec.get('reset_pin_re', RST_PIN)
        self.rport_re = spec.get('reset_port_re', RST_PORT)
        self.aux_re = re.compile(spec['aux']) if spec.get('aux') else None
        self.indep = [re.compile(i['pin']) for i in spec.get('independent', []) if i.get('reason')]
        if len(self.indep) != len(spec.get('independent', [])):
            self.err('BAD-SPEC', 'every independent entry needs a reason')
        self.used_scopes = set()
        self.unstructured = [re.compile(u['match']) for u in spec.get('unstructured', []) if u.get('why')]
        if len(self.unstructured) != len(spec.get('unstructured', [])):
            self.err('BAD-SPEC', 'every unstructured entry needs a reason')

    def _is_unstructured(self, label):
        return any(r.search(label) for r in self.unstructured)

    def unstructured_registers(self, keys):
        """of the registers `keys` of ON, those whose Q reaches only unstructured outputs (through gates)"""
        if not self.unstructured:
            return set()
        nl = self.on
        skip, users = self._exclusive(nl), nl.users()
        ports = {}
        for pn, (d, bits) in nl.ports.items():
            if d in ('output', 'inout'):
                for i, b in enumerate(bits):
                    ports.setdefault(b, []).append('%s[%d]' % (pn, i))
        out = set()
        for k in keys:
            q = nl.cells[nl.regs[k]]['conn']['Q'][0]
            use = users.get(q, [])
            if all(n in skip for n, _ in use) and all(self._is_unstructured(l) for l in ports.get(q, [])) \
                    and (use or ports.get(q)):
                out.add(k)
        return out

    def _exclusive(self, nl):
        """gate cells whose every fanout ends in an unstructured output: left to the bench, like the output itself"""
        if not self.unstructured:
            return set()
        users, ports = nl.users(), {}
        for pn, (d, bits) in nl.ports.items():
            if d in ('output', 'inout'):
                for i, b in enumerate(bits):
                    ports.setdefault(b, []).append('%s[%d]' % (pn, i))
        memo = {}

        def dead(b):
            work, seen = [b], set()
            while work:
                x = work.pop()
                if x in seen:
                    continue
                seen.add(x)
                if any(not self._is_unstructured(l) for l in ports.get(x, ())):
                    return False
                for n, p in users.get(x, ()):
                    c = nl.cells[n]
                    if not c['type'].startswith('$') or FF_RE.match(c['type']):
                        return False
                    work.extend(o for q, bits in c['conn'].items() if c['dirs'].get(q) == 'output' for o in bits)
            return any(x in ports for x in seen)
        return {n for n, c in nl.cells.items() if c['type'].startswith('$') and not FF_RE.match(c['type'])
                and all(dead(o) for q, bits in c['conn'].items() if c['dirs'].get(q) == 'output' for o in bits)}

    def err(self, code, msg):
        if len(self.errors) < 4000:
            self.errors.append('%s: %s' % (code, msg))

    def k(self, scope, field='delta_cycles'):
        e = self.lags.get(scope)
        if e is None:
            self.err('LAG-SCOPE', 'declaration names scope %r that is not in the lag table' % scope)
            return 0
        self.used_scopes.add(scope)
        if field == 'access':
            c = max(int(e.get('access_cycles', 1) or 1), int(e.get('rate', 1) or 1))
            return c
        return int(e.get(field, 0) or 0)

    def _rules(self, name, key):
        out = [(re.compile(r[key]), r) for r in self.spec.get(name, [])]
        return out

    # ---------------------------------------------------------------- matching
    def match_registers(self):
        off, on = self.off, self.on
        removed = sorted(set(off.regs) - set(on.regs))
        added = sorted(set(on.regs) - set(off.regs))
        if removed:
            self.err('REG-REMOVED', '%d registers of OFF are absent in ON, e.g. %s' % (len(removed), removed[:4]))
        self.common = set(off.regs) & set(on.regs)
        self.new = set(k for k in added if not (self.aux_re and self.aux_re.search(k)))
        self.aux = set(added) - self.new
        for side, nl in (('OFF', off), ('ON', on)):
            nl.blocks = {n: c for n, c in nl.cells.items() if not c['type'].startswith('$')}
        bo, bn = set(off.blocks), set(on.blocks)
        extra = set(n for n in bn - bo if not (self.aux_re and self.aux_re.search(n)))
        if bo - bn or extra:
            self.err('BLOCK-SET', 'hard block instances differ: removed %s added %s' % (sorted(bo - bn)[:4], sorted(extra)[:4]))
        for n in bo & bn:
            if off.blocks[n]['type'] != on.blocks[n]['type']:
                self.err('BLOCK-TYPE', '%s: %s -> %s' % (n, off.blocks[n]['type'], on.blocks[n]['type']))
        if {k: (d, len(b)) for k, (d, b) in off.ports.items()} != {k: (d, len(b)) for k, (d, b) in on.ports.items()}:
            self.err('PORTS', 'port list / widths differ')

    # ---------------------------------------------------------------- function identity
    def _hasher(self, nl, new_regs):
        memo = {}
        names = nl.names

        def leaf(b):
            if not isinstance(b, int):
                return 'c' + str(b)
            d = nl.drv.get(b)
            if d is None:
                return 'u:' + stable(names.get(b, '?'))
            kind, n, x = d
            if kind == 'in':
                return 'P:%s[%d]' % (n, x)
            if kind == 'block':
                return 'B:%s.%s[%d]' % (n, x[0], x[1])
            if kind == 'reg':
                if n in new_regs:
                    return None
                return ('A:' if n in self.aux else 'R:') + n
            return None

        opened = set()                                   # bits on the current path (expanded, not yet finished)

        def h(bit):
            stack = [bit]
            while stack:
                b = stack[-1]
                if b in memo:
                    stack.pop()
                    continue
                lf = leaf(b)
                if lf is not None:
                    memo[b] = lf.encode()
                    stack.pop()
                    continue
                kind, n, x = nl.drv[b]
                if kind == 'reg':                       # new register: transparent
                    kids = [nl.cells[nl.regs[n]]['conn']['D'][0]]
                else:
                    c = nl.cells[n]
                    ins = sorted(p for p in c['conn'] if c['dirs'].get(p) != 'output')
                    kids = [i for p in ins for i in c['conn'][p]]
                todo = [i for i in kids if i not in memo]
                if todo:
                    opened.add(b)
                    if any(i in opened for i in todo):
                        raise NetError('combinational or new-register-only loop at %s' % nl.names.get(b, b))
                    stack.extend(todo)
                    continue
                opened.discard(b)
                if kind == 'reg':
                    memo[b] = memo[kids[0]]
                else:
                    c = nl.cells[n]
                    parts, j = [], 0
                    for p in sorted(p for p in c['conn'] if c['dirs'].get(p) != 'output'):
                        w = len(c['conn'][p])
                        parts.append(b''.join(memo[i] + b',' for i in kids[j:j + w]))
                        j += w
                    pa = c.get('params') or {}
                    if c['type'] in COMMUT:                      # operand order (with its width / sign) is free
                        parts = sorted(parts)
                        pa = sorted((re.sub(r'^[AB]_', '', k), str(v)) for k, v in pa.items())
                    else:
                        pa = sorted((k, str(v)) for k, v in pa.items())
                    m = hashlib.blake2b(digest_size=12)
                    m.update(('%s|%s|%d|%s|' % (c['type'], x[0], x[1], pa)).encode())
                    for q in parts:
                        m.update(q + b';')
                    memo[b] = b'G' + m.digest()
                stack.pop()
            return memo[bit]
        return h

    def sinks(self, nl, key_set):
        """{sink label: bit} of the objects both netlists must compute identically"""
        out = {}
        for pn, (d, bits) in nl.ports.items():
            if d in ('output', 'inout'):
                for i, b in enumerate(bits):
                    out['O:%s[%d]' % (pn, i)] = b
        for k in key_set:
            c = nl.cells[nl.regs[k]]
            for p in ('C', 'D', 'R', 'S', 'AD', 'L', 'E'):
                if p in c['conn'] and not (p == 'E' and k in self.access_regs):
                    out['R:%s.%s' % (k, p)] = c['conn'][p][0]
        for n, c in nl.blocks.items():
            if n in self.off.cells and n in self.on.cells:
                for p, bits in c['conn'].items():
                    if c['dirs'].get(p) != 'output' and not re.search(self.clk_re, p):
                        for i, b in enumerate(bits):
                            out['B:%s.%s[%d]' % (n, p, i)] = b
        return out

    def check_function(self):
        ho, hn = self._hasher(self.off, set()), self._hasher(self.on, self.new)
        so, sn = self.sinks(self.off, self.common), self.sinks(self.on, self.common)
        for d in (so, sn):
            for k in [k for k in d if k.startswith('O:') and self._is_unstructured(k[2:])]:
                del d[k]
        self._new_clocks()
        miss = sorted(set(so) ^ set(sn))
        if miss:
            self.err('SINK-SET', '%d sinks exist on one side only, e.g. %s' % (len(miss), miss[:4]))
        bad = [k for k in sorted(set(so) & set(sn)) if ho(so[k]) != hn(sn[k])]
        for k in bad[:8]:
            self.err('FUNCTION', 'logic or source of %s changed (not a pure retiming)' % k)
        if bad:
            self.err('FUNCTION', '%d sinks changed in total' % len(bad))
        for k in self.common:
            to, tn = self.off.cells[self.off.regs[k]]['type'], self.on.cells[self.on.regs[k]]['type']
            if to != tn and k not in self.access_regs:
                self.err('REG-TYPE', '%s: %s -> %s' % (k, to, tn))
        return len(set(so) & set(sn))

    def _new_clocks(self):
        """an added register is clocked on the same edge of a clock that pre-existing registers use; no latches"""
        on = self.on

        def root(b):
            seen = set()
            while isinstance(b, int) and b not in seen:
                seen.add(b)
                d = on.drv.get(b)
                if not d or d[0] != 'gate':
                    break
                c = on.cells[d[1]]
                ins = [i for p, bits in c['conn'].items() if c['dirs'].get(p) != 'output' for i in bits if isinstance(i, int)]
                if len(ins) != 1:
                    break
                b = ins[0]
            return b

        def edge(c):
            m = FF_RE.match(c['type'])
            return m.group(1), m.group(2)[:1]
        have = set()
        for k in self.common:
            c = on.cells[on.regs[k]]
            if 'C' in c['conn']:
                have.add((root(c['conn']['C'][0]), edge(c)[1]))
        for k in sorted(self.new | self.aux):
            c = on.cells[on.regs[k]]
            if 'LATCH' in edge(c)[0] or 'C' not in c['conn']:
                self.err('NEW-CLOCK', 'added storage %s is not an edge register' % k)
            elif (root(c['conn']['C'][0]), edge(c)[1]) not in have:
                self.err('NEW-CLOCK', 'added register %s uses a clock / edge no existing register uses' % k)

    # ---------------------------------------------------------------- lags
    def solve(self):
        on = self.on
        rc = reset_class(on, self.rport_re, self.spec.get('reset_sources'))
        st = static_class(on, self.spec.get('static'))
        nodes = self._rules('nodes', 'match')
        resets = self._rules('reset', 'match')
        loops = self._rules('loop_cut', 'sinks')
        acc = self._rules('access', 'capture')
        hold = [(re.compile(r['hold']), r) for r in self.spec.get('access', []) if r.get('hold')]
        dsu = DSU()
        hits = defaultdict(int)

        def pick(rules, label, tag):
            found = None
            for i, (rx, r) in enumerate(rules):
                if rx.search(label):
                    if found is not None:
                        self.err('BAD-SPEC', '%s matched by two %s rules' % (label, tag))
                    hits[(tag, i)] += 1
                    found = r
            return found

        def free(b):
            return not isinstance(b, int) or b in st or b in rc or on.drv.get(b, ('',))[0] == 'reg' and on.drv[b][1] in self.aux

        def eq(a, b, k, label):
            if any(rx.search(label) for rx in self.indep):
                return
            c = dsu.eq(a, b, k)
            if c is not None:
                self.err('LAG', '%s: needs lag difference %+d, the netlist gives %+d (partial cut / unequal reconvergent '
                         'paths / stage in a loop)' % (label, k, c))

        def name(b):
            return on.names.get(b, str(b))
        new_n = 0
        cone = self.cone
        skip = self._exclusive(on)
        for n, c in on.cells.items():
            if n in skip or (cone is not None and n not in cone):
                continue
            t = c['type']
            if FF_RE.match(t):
                q = c['conn']['Q'][0]
                key = on.drv[q][1]
                d = c['conn'].get('D', [None])[0]
                if key in self.aux:
                    continue
                if key in self.new:
                    new_n += 1
                    if 'E' in c['conn'] and not self.spec.get('new_enable_ok') and not isinstance(c['conn']['E'][0], str):
                        e = c['conn']['E'][0]
                        if e not in rc:
                            self.err('NEW-ENABLE', 'added register %s has an enable (cadence change not declared)' % key)
                    for p in ('R', 'S', 'L', 'AD'):
                        if p in c['conn'] and isinstance(c['conn'][p][0], int) and c['conn'][p][0] not in rc:
                            self.err('NEW-RESET', 'set / clear pin %s of added register %s is not driven by a reset' % (p, key))
                    if q in rc:
                        continue                          # reset-tree stage: counted at the reset pins
                    if isinstance(d, int) and d not in st:
                        eq(q, d, 1, key + '.D')
                    continue
                k = 0
                r = pick(loops, key, 'loop_cut')
                if r:
                    k -= self.k(r['scope'])
                a = pick(acc, key, 'access')
                if a:                                     # capture on the C-th edge: C-1 later; a pure rate adds none
                    self.k(a['scope'])
                    k += max(int(self.lags.get(a['scope'], {}).get('access_cycles', 1) or 1), 1) - 1
                if q not in rc and not free(d):
                    eq(q, d, k, key + '.D')
                if 'E' in c['conn'] and key not in self.access_regs:
                    e = c['conn']['E'][0]
                    if not free(e):
                        eq(c['conn']['Q'][0], e, 0, key + '.E')
                for p in ('R', 'S', 'L', 'AD'):
                    if p in c['conn']:
                        s = c['conn'][p][0]
                        if not isinstance(s, int):
                            continue
                        if s in rc:
                            continue                      # reset pin: handled below
                        if not free(s):
                            eq(q, s, 0, '%s.%s' % (key, p))   # synchronous clear fed by data: travels with the data
            elif t.startswith('$'):
                outs = [b for p, bits in c['conn'].items() if c['dirs'].get(p) == 'output' for b in bits if isinstance(b, int)]
                for p, bits in c['conn'].items():
                    if c['dirs'].get(p) == 'output':
                        continue
                    for b in bits:
                        if free(b):
                            continue
                        for o in outs:
                            if o not in rc:
                                eq(o, b, 0, 'gate input %s -> %s' % (name(b), name(o)))
        for pn, (dr, bits) in on.ports.items():
            if dr == 'input' and not re.search(self.rport_re, pn) and not re.search(self.clk_re, pn):
                for b in bits:
                    if isinstance(b, int) and b not in st:
                        eq(b, ZERO, 0, 'input port ' + pn)
        observed = {}
        pins, followers, grouped = [], [], set()          # boundary pins last: contradictions name them
        for n, c in on.blocks.items():
            if self.aux_re and self.aux_re.search(n):
                continue
            r = pick(nodes, n, 'nodes')
            fol = any(re.search(f, n) or re.search(f, 'type:' + c['type']) for f in self.spec.get('follow', []))
            if r and fol:
                self.err('BAD-SPEC', 'block %s is both declared and follow' % n)
            k = self.k(r['scope']) if r else 0
            var = ('block', n)
            sink = cone is None or (r is not None and self.classify(n) == self.only)
            if cone is not None and not sink and n not in cone and not any(
                    self.classify('%s.%s' % (n, p)) == self.only and any(rx.search('%s.%s' % (n, p)) for rx, _ in nodes)
                    for p in c['conn']):
                continue
            for p, bits in sorted(c['conn'].items()):
                if re.search(self.clk_re, p) or re.search(self.rst_re, p):
                    continue
                if cone is not None and c['dirs'].get(p) != 'output' and not sink and not (
                        self.classify('%s.%s' % (n, p)) == self.only and any(rx.search('%s.%s' % (n, p)) for rx, _ in nodes)):
                    continue                              # a block that only feeds the class: its output side
                pv, pr = var, pick(nodes, '%s.%s' % (n, p), 'nodes')
                if pr:                                    # a side of the block with its own time (e.g. a FIFO's return side)
                    pv = ('pins', n, pr['scope'])
                    free_ = self._free_declared('%s.%s' % (n, p), pr)
                    if (pv, p) not in grouped:
                        grouped.add((pv, p))
                        if not free_:
                            pins.append((pv, self.k(pr['scope']), 'block pins %s.%s (%s)' % (n, p, pr['scope'])))
                for i, b in enumerate(bits):
                    if isinstance(b, int) and (c['dirs'].get(p) == 'output' or not free(b)):
                        eq(b, pv, 0, '%s.%s[%d]' % (n, p, i))
            if fol:
                followers.append(var)
            elif not (r and self._free_declared(n, r)):
                pins.append((var, k, 'block %s' % n))
        for k_ in sorted(self.common):
            if cone is not None and on.regs[k_] not in cone:
                continue
            r = None
            for i, (rx, rr) in enumerate(nodes):
                if rx.search(k_):
                    hits[('nodes', i)] += 1
                    r = rr
            if r and not self._free_declared(k_, r):
                pins.append((on.cells[on.regs[k_]]['conn']['Q'][0], self.k(r['scope']), 'register ' + k_))
        for pn, (dr, bits) in on.ports.items():
            if dr in ('output', 'inout'):
                for i, b in enumerate(bits):
                    label = '%s[%d]' % (pn, i)
                    if self._is_unstructured(label):
                        continue
                    if cone is not None and not (self.classify(label) == self.only):
                        continue
                    r = pick(nodes, label, 'nodes')
                    if not isinstance(b, int) or b in st or b in rc or any(x.search(label) for x in self.indep):
                        if r:
                            self.err('LAG', 'output %s is constant / static but declared to lag' % label)
                        continue
                    if not (r and self._free_declared(label, r)):
                        pins.append((b, self.k(r['scope']) if r else 0, 'output ' + label))
        for var, k, label in pins:
            c = dsu.eq(var, ZERO, k)
            if c is not None:
                self.err('LAG', '%s: declared lag %+d, netlist gives %+d' % (label, k, c))
            observed[label] = k
        zr, zo = dsu.find(ZERO)
        self.follow_lags = {}
        for var in followers:
            r_, o_ = dsu.find(var)
            self.follow_lags[var[1]] = o_ - zo if r_ == zr else None
        if cone is not None:
            return new_n, observed
        self._resets(rc, resets, pick)
        # every rule must have bitten
        for tag, rules in (('nodes', nodes), ('reset', resets), ('loop_cut', loops), ('access', acc)):
            for i, (rx, r) in enumerate(rules):
                if not hits[(tag, i)]:
                    self.err('BAD-SPEC', '%s rule %r matches nothing' % (tag, rx.pattern))
        self._access(on, rc, hold)
        return new_n, observed

    def _resets(self, rc, resets, pick):
        """each reset sink: number of ADDED registers between it and its pre-existing source equals the declared one,
        and every sink of one source gets the same number (balanced release) unless declared split"""
        on = self.on

        def back(b):
            n, seen = 0, set()
            while isinstance(b, int) and b in on.drv:
                kind, nm, x = on.drv[b]
                if kind == 'reg' and nm in self.new:
                    if nm in seen:
                        break
                    seen.add(nm)
                    n += 1
                    b = on.cells[on.regs[nm]]['conn']['D'][0]
                    continue
                if kind == 'gate':
                    c = on.cells[nm]
                    ins = [i for p, bits in c['conn'].items() if c['dirs'].get(p) != 'output' for i in bits
                           if isinstance(i, int)]
                    if len(set(ins)) == 1:
                        b = ins[0]
                        continue
                    sub = [back(i) for i in ins]
                    ds = {s[0] for s in sub}
                    if len(ds) > 1:
                        self.err('RESET', 'reset gate %s combines unequal stage counts %s' % (on.names.get(b, b), sorted(ds)))
                    return n + max(ds, default=0), tuple(sorted(str(s[1]) for s in sub))
                break
            return n, b
        pins = []
        for key in sorted(self.common):
            c = on.cells[on.regs[key]]
            for p in ('R', 'S', 'L'):
                if p in c['conn'] and c['conn'][p][0] in rc:
                    pins.append(('%s.%s' % (key, p), c['conn'][p][0]))
            if on.cells[on.regs[key]]['conn']['Q'][0] in rc and 'D' in c['conn'] and c['conn']['D'][0] in rc:
                pins.append(('%s.D' % key, c['conn']['D'][0]))
        for n, c in on.blocks.items():
            for p, bits in c['conn'].items():
                if c['dirs'].get(p) != 'output' and re.search(self.rst_re, p):
                    for i, b in enumerate(bits):
                        if isinstance(b, int):
                            pins.append(('%s.%s' % (n, p), b))
        by_src = defaultdict(dict)
        bad = 0
        for label, b in pins:
            got, src = back(b)
            r = pick(resets, label, 'reset')
            want = self.k(r['scope']) if r else 0
            if got != want:
                bad += 1
                if bad <= 6:
                    self.err('RESET', '%s: declared %d added reset stages, netlist has %d' % (label, want, got))
            by_src[str(src)][label] = got
        if bad > 6:
            self.err('RESET', '%d reset pins differ in total' % bad)
        if not self.spec.get('reset_split_ok'):
            for src, m in by_src.items():
                if len(set(m.values())) > 1:
                    self.err('RESET', 'pins fed from one reset source released on different edges (unbalanced tree): %s'
                             % sorted(m.items(), key=lambda kv: kv[1])[:3])

    # ---------------------------------------------------------------- phase enables
    @property
    def access_regs(self):
        if not hasattr(self, '_acc'):
            self._acc = set()
            for r in self.spec.get('access', []):
                for f in ('capture', 'hold'):
                    if r.get(f):
                        self._acc.update(k for k in self.common if re.search(r[f], k))
        return self._acc

    def _access(self, on, rc, hold):
        """every capture register (and held address register) of a C-cycle access has an enable; the enable cone is
        autonomous (aux logic from reset) and pulses exactly once every C cycles, the same edge for capture and hold"""
        for r in self.spec.get('access', []):
            c = self.k(r['scope'], 'access')
            if c < 2:
                self.err('ACCESS', 'scope %s declares access but rate / access_cycles < 2' % r['scope'])
                continue
            trains = {}
            for f in ('capture', 'hold'):
                if not r.get(f):
                    continue
                keys = [k for k in sorted(self.common) if re.search(r[f], k)]
                if not keys:
                    self.err('BAD-SPEC', 'access %s rule matches no register' % f)
                ens = set()
                for k in keys:
                    cell = on.cells[on.regs[k]]
                    if 'E' in self.off.cells[self.off.regs[k]]['conn'] and r.get('enable_proof') != 'bench':
                        self.err('ACCESS', '%s register %s had its own enable in OFF: the combined enable is not provable here' % (f, k))
                    if 'E' not in cell['conn'] or not isinstance(cell['conn']['E'][0], int):
                        self.err('ACCESS', '%s register %s has no enable in ON: the value is not held %d cycles' % (f, k, c))
                        continue
                    m = FF_RE.match(cell['type'])
                    pol = _en_pol(m.group(1), m.group(2))
                    ens.add((cell['conn']['E'][0], pol))
                for e, pol in sorted(ens):
                    tr = enable_train(on, e, pol, self.aux, rc, 8 * c + 16)
                    if tr is None:
                        if r.get('enable_proof') != 'bench':
                            self.err('ACCESS', 'enable of %s is not an autonomous phase (cannot prove every %d cycles)' % (r['scope'], c))
                        continue
                    tail = tr[4:]
                    edges = [i for i, v in enumerate(tail) if v]
                    gaps = {b - a for a, b in zip(edges, edges[1:])}
                    if len(edges) < 3 or gaps != {c}:
                        self.err('ACCESS', 'enable of %s pulses with gaps %s, declared one pulse per %d cycles' % (r['scope'], sorted(gaps) or 'none', c))
                    trains.setdefault(f, set()).add(tuple(tail))
            if len({t for s in trains.values() for t in s}) > 1:
                self.err('ACCESS', 'capture and hold enables of %s are different phases' % r['scope'])

    def _free_declared(self, label, rule):
        """record a declared object; True when a coverage probe leaves it unpinned"""
        self.declared[label] = rule['scope']
        return self.only is not None and self.classify(label) != self.only

    def run(self, functions=True):
        self.match_registers()
        sinks = self.check_function() if functions else 0
        new_n, observed = self.solve()
        moved = {k: v for k, v in observed.items() if v}
        want_reg = bool(self.new)
        fl = defaultdict(int)
        for v in getattr(self, 'follow_lags', {}).values():
            fl[str(v)] += 1
        stats = dict(follow_blocks_by_lag=dict(fl), common_registers=len(self.common), new_registers=len(self.new), aux_registers=len(self.aux),
                     hard_blocks=len(self.on.blocks), sinks_compared=sinks, boundary_objects=len(observed),
                     boundary_moved=len(moved), moved_examples=dict(sorted(moved.items())[:12]), has_cut=want_reg)
        return dict(verdict='PASS' if not self.errors else 'FAIL', errors=self.errors[:60], n_errors=len(self.errors),
                    stats=stats, scopes_used=sorted(self.used_scopes))


def _en_pol(kind, letters):
    letters = letters.rstrip('_')
    if kind == 'DFFE':
        return letters[-1] == 'P'                       # $_DFFE_PP_ / $_DFFE_PN0P_
    if kind in ('SDFFE', 'SDFFCE'):
        return letters[-1] == 'P'
    return letters[-1:] != 'N'


# ------------------------------------------------------------------------------------------------ tiny evaluation
def eval_gate(t, v):
    a, b = v.get('A', 0), v.get('B', 0)
    if t == '$_AND_':
        return a & b
    if t == '$_OR_':
        return a | b
    if t == '$_XOR_':
        return a ^ b
    if t == '$_NOT_':
        return a ^ 1
    if t == '$_NAND_':
        return (a & b) ^ 1
    if t == '$_NOR_':
        return (a | b) ^ 1
    if t == '$_XNOR_':
        return a ^ b ^ 1
    if t == '$_MUX_':
        return b if v['S'] else a
    if t == '$_NMUX_':
        return (b if v['S'] else a) ^ 1
    if t == '$_ANDNOT_':
        return a & (b ^ 1)
    if t == '$_ORNOT_':
        return a | (b ^ 1)
    if t == '$_BUF_':
        return a
    raise NetError('cannot evaluate cell type %s' % t)


class Sim:
    """cycle simulator of a gate netlist without hard blocks (test benches and phase-enable proofs)"""

    def __init__(self, nl, cone=None):
        self.nl = nl
        gates = [n for n, c in nl.cells.items() if c['type'].startswith('$') and not FF_RE.match(c['type'])
                 and (cone is None or n in cone)]
        self.regs = [n for n in nl.regs.values() if cone is None or n in cone]
        if cone is None and any(not c['type'].startswith('$') for c in nl.cells.values()):
            raise NetError('simulation needs a netlist without hard blocks')
        dep = {}
        for n in gates:
            c = nl.cells[n]
            dep[n] = [nl.drv[b][1] for p, bits in c['conn'].items() if c['dirs'].get(p) != 'output' for b in bits
                      if isinstance(b, int) and nl.drv.get(b, ('',))[0] == 'gate']
        order, mark = [], {}
        for s in gates:
            st = [s]
            while st:
                n = st[-1]
                if mark.get(n) == 2:
                    st.pop()
                elif mark.get(n) == 1:
                    mark[n] = 2
                    order.append(n)
                    st.pop()
                else:
                    mark[n] = 1
                    for d in dep.get(n, []):
                        if mark.get(d) == 1:
                            raise NetError('combinational loop')
                        if d not in mark:
                            st.append(d)
        self.order = order
        self.state = {n: 0 for n in self.regs}
        self.v = {}

    def get(self, b):
        if not isinstance(b, int):
            return 1 if b == '1' else 0
        return self.v.get(b, 0)

    def settle(self, inputs):
        v = self.v = {}
        for pn, val in inputs.items():
            for i, b in enumerate(self.nl.ports[pn][1]):
                v[b] = (val >> i) & 1
        for n in self.regs:
            v[self.nl.cells[n]['conn']['Q'][0]] = self.state[n]
        for _ in range(2):                              # second pass: async set / reset
            for n in self.order:
                c = self.nl.cells[n]
                iv = {p: self.get(bits[0]) for p, bits in c['conn'].items() if c['dirs'].get(p) != 'output'}
                for p, bits in c['conn'].items():
                    if c['dirs'].get(p) == 'output':
                        v[bits[0]] = eval_gate(c['type'], iv)
            for n in self.regs:
                c = self.nl.cells[n]
                m = FF_RE.match(c['type'])
                kind, let = m.group(1), m.group(2).rstrip('_')
                if kind in ('DFF', 'DFFE') and len(let) >= 3:
                    if self.get(c['conn']['R'][0]) == (1 if let[1] == 'P' else 0):
                        self.state[n] = v[c['conn']['Q'][0]] = int(let[2])

    def clock(self):
        nxt = {}
        for n in self.regs:
            c = self.nl.cells[n]
            m = FF_RE.match(c['type'])
            kind, let = m.group(1), m.group(2).rstrip('_')
            cur = self.state[n]
            val = self.get(c['conn']['D'][0])
            if 'E' in c['conn'] and self.get(c['conn']['E'][0]) != (1 if _en_pol(kind, let) else 0):
                val = cur
            if kind in ('SDFF', 'SDFFE', 'SDFFCE'):
                rst = self.get(c['conn']['R'][0]) == (1 if let[1] == 'P' else 0)
                en_ok = 'E' not in c['conn'] or self.get(c['conn']['E'][0]) == (1 if _en_pol(kind, let) else 0)
                if rst and (kind != 'SDFFCE' or en_ok):
                    val = int(let[2])
            elif kind in ('DFF', 'DFFE') and len(let) >= 3:
                if self.get(c['conn']['R'][0]) == (1 if let[1] == 'P' else 0):
                    val = int(let[2])
            elif kind not in ('DFF', 'DFFE'):
                raise NetError('cannot simulate %s' % c['type'])
            nxt[n] = val
        self.state = nxt


def enable_train(nl, bit, pol, aux, rc, cycles):
    """values of enable `bit` (active level pol) over `cycles` cycles after reset release, if its cone holds only aux
    registers, gates, constants and reset ports; else None"""
    cone, work = set(), [bit]
    inputs = set()
    while work:
        b = work.pop()
        if not isinstance(b, int):
            continue
        d = nl.drv.get(b)
        if d is None:
            return None
        kind, n, x = d
        if kind == 'in':
            if b not in rc:
                return None
            inputs.add(n)
            continue
        if kind == 'block':
            return None
        if kind == 'reg':
            if n not in aux and b not in rc:
                return None
            n = nl.regs[n]
        if n in cone:
            continue
        cone.add(n)
        c = nl.cells[n]
        for p, bits in c['conn'].items():
            if c['dirs'].get(p) != 'output' and p != 'C':
                work.extend(bits)
    try:
        s = Sim(nl, cone)
        act = {pn: (0 if re.search(r'_n$|n$', pn) else (1 << len(nl.ports[pn][1])) - 1) for pn in inputs}
        rel = {pn: ((1 << len(nl.ports[pn][1])) - 1 if re.search(r'_n$|n$', pn) else 0) for pn in inputs}
        out = []
        for _ in range(3):
            s.settle(act)
            s.clock()
        for _ in range(cycles):
            s.settle(rel)
            out.append(1 if s.get(bit) == (1 if pol else 0) else 0)
            s.clock()
        return out
    except NetError:
        return None


# ------------------------------------------------------------------------------------------------ mutations
def _replace_bit(nl, old, new):
    for n, c in list(nl.cells.items()):
        if any(old in bits for p, bits in c['conn'].items() if c['dirs'].get(p) != 'output'
               and not (FF_RE.match(c['type']) and p == 'Q')):
            nl.cells[n] = dict(c, conn={p: ([new if (b == old and c['dirs'].get(p) != 'output') else b for b in bits])
                                        for p, bits in c['conn'].items()})
    for pn, (d, bits) in nl.ports.items():
        if d == 'output' and old in bits:
            nl.ports[pn] = (d, [new if b == old else b for b in bits])


def bypass(on, keys):
    """ON with the added registers `keys` removed (their readers see D)"""
    nl = on.copy()
    sub = {}
    for k in keys:
        c = on.cells[on.regs[k]]
        sub[c['conn']['Q'][0]] = c['conn']['D'][0]
        del nl.cells[on.regs[k]]

    def res(b):
        seen = set()
        while b in sub and b not in seen:
            seen.add(b)
            b = sub[b]
        return b
    for n, c in list(nl.cells.items()):
        if any(b in sub for p, bits in c['conn'].items() if c['dirs'].get(p) != 'output' for b in bits):
            nl.cells[n] = dict(c, conn={p: (bits if c['dirs'].get(p) == 'output' else [res(b) for b in bits])
                                        for p, bits in c['conn'].items()})
    for pn, (d, bits) in nl.ports.items():
        if d == 'output':
            nl.ports[pn] = (d, [res(b) for b in bits])
    nl._reindex()
    return nl


def extra_stage(on, key_or_port):
    """ON with one more register in front of one boundary bit / one common register D"""
    nl = on.copy()
    new = max((b for b in nl.drv if isinstance(b, int)), default=1) + 10 ** 7
    clk = next((c['conn']['C'][0] for c in nl.cells.values() if FF_RE.match(c['type']) and 'C' in c['conn']), '0')
    kind, name = key_or_port
    if kind == 'reg':
        cn = nl.regs[name]
        c = nl.cells[cn]
        old = c['conn']['D'][0]
        nl.cells[cn] = dict(c, conn=dict(c['conn'], D=[new]))
    else:
        pn, i = name
        d, bits = nl.ports[pn]
        old = bits[i]
        nl.ports[pn] = (d, bits[:i] + [new] + bits[i + 1:])
    nl.cells['__mut_stage'] = dict(type='$_DFF_P_', dirs={'C': 'input', 'D': 'input', 'Q': 'output'},
                                   conn={'C': [clk], 'D': [old], 'Q': [new]})
    nl.names = dict(nl.names)
    nl.names[new] = '__mut_stage.q'
    nl._reindex()
    return nl


def const_enable(on, keys):
    """ON with the phase enable of `keys` stuck active (hold flipped)"""
    nl = on.copy()
    for k in keys:
        cn = nl.regs[k]
        c = nl.cells[cn]
        if 'E' in c['conn']:
            m = FF_RE.match(c['type'])
            nl.cells[cn] = dict(c, conn=dict(c['conn'], E=['1' if _en_pol(m.group(1), m.group(2)) else '0']))
    nl._reindex()
    return nl


def group_of(key):
    """co-travelling stream of an added register: its instance / signal name without the bit index"""
    k = re.sub(r'(\[\d+\])+\'*$', '', key)
    return k.rsplit('.', 1)[0] if '.' in k else k


def netlist_mutations(off, on, spec, lags, base, max_groups=6):
    """yield (name, result) for generated mutations of a passing structural check `base` (a Structural already run)"""
    # data stages of the cut; a replicated reset register inside an added bank is not a stream (dropping it only moves
    # the bank's initialisation release).  A pure reset construct has only reset registers: those are then the cut.
    rc = reset_class(on, base.rport_re, spec.get('reset_sources'))
    new = sorted(k for k in base.new if on.cells[on.regs[k]]['conn']['Q'][0] not in rc) or sorted(base.new)
    new = sorted(set(new) - base.unstructured_registers(new))          # cover-only logic: mutated by its bench
    muts = []
    if new:
        muts.append(('drop-stage-one-bit:%s' % new[len(new) // 2], lambda: (bypass(on, [new[len(new) // 2]]), lags)))
        groups = defaultdict(list)
        for k in new:
            groups[group_of(k)].append(k)
        if len(groups) > 1:
            names = sorted(groups, key=lambda g: (-len(groups[g]), g))
            for g in names[:max_groups]:
                muts.append(('drop-cotravelling-stream:%s(%d bits)' % (g, len(groups[g])),
                             lambda g=g: (bypass(on, groups[g]), lags)))
    acc = sorted(k for r in spec.get('access', []) for k in base.common if re.search(r['capture'], k))
    if acc:
        muts.append(('flip-multicycle-hold:%s' % acc[0], lambda: (const_enable(on, [acc[0]]), lags)))
    port = next((('port', (pn, 0)) for pn, (d, b) in sorted(on.ports.items()) if d == 'output' and isinstance(b[0], int)
                 and not base._is_unstructured('%s[0]' % pn)), None)
    reg = next((('reg', k) for k in sorted(base.common) if isinstance(on.cells[on.regs[k]]['conn']['D'][0], int)), None)
    target = reg or port
    blk = sorted(on.blocks)
    if port:
        muts.append(('extra-stage-one-output:%s[0]' % port[1][0], lambda: (extra_stage(on, port), lags)))
    elif target:
        muts.append(('extra-stage-one-register', lambda: (extra_stage(on, target), lags)))
    used = sorted(base.used_scopes)
    if used:
        s = used[0]
        f = 'access_cycles' if any(r['scope'] == s for r in spec.get('access', [])) else 'delta_cycles'

        def shifted(s=s, f=f):
            e = dict(lags[s])
            if f == 'access_cycles':
                c = max(int(e.get('access_cycles', 1) or 1), int(e.get('rate', 1) or 1)) + 1
                e.update(access_cycles=c, rate=c if int(e.get('rate', 1) or 1) > 1 else 1)
            else:
                e['delta_cycles'] = int(e.get('delta_cycles', 0)) + 1
            return on, dict(lags, **{s: e})
        muts.append(('shift-lag-entry-by-one:%s' % s, shifted))
    for nm, mk in muts:
        m_on, m_lags = mk()
        yield nm, Structural(off, m_on, spec, m_lags).run()
