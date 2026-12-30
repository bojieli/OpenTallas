#!/usr/bin/env python3
"""Clock edge of every port bit of one routed/synthesised unit, from its gate netlist (NEGEDGE-SEAM).

  unit_port_edges.py libs  --out macros.json A.lib B.lib ... [--fallback C.lib ...]
  unit_port_edges.py unit  --netlist 6_final.v [--macros macros.json] --unit TYPE --out TYPE.json

Labels per port bit (negedge_seam_gate.py reads them):
  R / F            captured (input) or launched (output) by a rising / falling edge flop, relative to
                   the port that roots its clock; a ':latch' or ':macro' suffix says what it was
  THRU:<port>      combinational feedthrough to / from another port of the unit
  CLK ASYNC CONST OPEN   clock pin, async set/reset pin, tie, no load: not a data edge
  UNK:<why>        no edge evidence (unlisted macro, combinational macro arc, gated clock, cut walk)
Latches: a capture is the closing edge, a launch the opening edge.
"""
import argparse, collections as C, hashlib, json, re, sys

INST = re.compile(r'\s*(\\\S+|[A-Za-z_][\w$]*)\s+(\\\S+\s|[A-Za-z_][\w$]*)\s*\((.*)\)\s*$', re.S)
PIN = re.compile(r'\.(\\\S+\s|\w+)\s*\(\s*((?:\{[^}]*\}|[^()])*?)\s*\)\s*(?:,|$)', re.S)
NET = re.compile(r'\d+\'[bhd]\w+|\\\S+\s*(?:\[\d+(?::\d+)?\])?|[A-Za-z_][\w$]*(?:\[\d+(?::\d+)?\])?')
ATTR = re.compile(r'\(\*.*?\*\)', re.S)
OUTP = {'Y', 'Q', 'QN', 'CON', 'SN', 'H', 'L', 'GCLK'}
CAP = 20000


def norm(n):
    return re.sub(r'\s+', '', n)


# ---------------------------------------------------------------- liberty
def lib_table(path):
    """{cell: {pin_base: {dir, clock, edges: [R,F], rel: [pins], comb, asyn}}}"""
    cells, stack = {}, []
    head = re.compile(r'(cell|bus|bundle|pin|timing)\s*\(\s*"?([^)"]*)"?\s*\)\s*\{')
    pieces = (x for line in open(path, errors='replace') for x in re.findall(r'[^{};]*[{;]|\}|[^{};]+', line))
    for piece in pieces:
        s = piece.strip()
        m = head.match(s)
        if m:
            stack.append((m.group(1), m.group(2)))
            if m.group(1) == 'cell':
                cells.setdefault(m.group(2), {})
            continue
        if s.endswith('{'):
            stack.append(('o', ''))
            continue
        if s.startswith('}'):
            if stack:
                stack.pop()
            continue
        cell = next((n for k, n in reversed(stack) if k == 'cell'), None)
        pin = next((n for k, n in reversed(stack) if k in ('pin', 'bus', 'bundle')), None)
        if cell is None or pin is None:
            continue
        p = cells[cell].setdefault(re.sub(r'\[\d+(:\d+)?\]$', '', pin),
                                   {'dir': None, 'clock': False, 'edges': [], 'rel': [], 'comb': False, 'asyn': False})
        m = re.match(r'(direction|clock|timing_type|related_pin)\s*:\s*"?([^";]*)"?', s)
        if not m:
            continue
        k, v = m.group(1), m.group(2).strip()
        if k == 'direction':
            p['dir'] = v
        elif k == 'clock':
            p['clock'] = p['clock'] or v == 'true'
        elif k == 'related_pin':
            p['rel'] += [x for x in v.split() if x not in p['rel']]
        else:
            e = None
            if v in ('rising_edge', 'setup_rising', 'hold_rising'):
                e = 'R'
            elif v in ('falling_edge', 'setup_falling', 'hold_falling'):
                e = 'F'
            elif v.startswith('combinational') or v.startswith('three_state'):
                p['comb'] = True
            elif v.split('_')[0] in ('recovery', 'removal', 'clear', 'preset'):
                p['asyn'] = True
            if e and e not in p['edges']:
                p['edges'].append(e)
    return cells


def lib_merge(paths):
    """One table over several libs; a cell whose views disagree on a pin's direction or edge is dropped."""
    table, seen, dropped = {}, {}, set()
    for path in paths:
        for cell, pins in lib_table(path).items():
            edges = {p: (v['dir'], sorted(v['edges'])) for p, v in pins.items()}
            if seen.setdefault(cell, edges) != edges:
                dropped.add(cell)
            table.setdefault(cell, pins)
    return {k: v for k, v in table.items() if k not in dropped}, dropped


# ---------------------------------------------------------------- netlist
def stmts(path):
    buf = []
    for line in open(path, errors='replace'):
        if line.lstrip().startswith('//'):
            continue
        buf.append(line)
        if line.rstrip().endswith(';') or line.strip() == 'endmodule':
            yield ''.join(buf)
            buf = []


def expand(tok, width):
    """One verilog net expression token -> its scalar net names, MSB first."""
    m = re.match(r"(\d+)'[bhd]", tok)
    if m:
        return [tok] * int(m.group(1))
    m = re.match(r'(.*)\[(\d+):(\d+)\]$', tok)
    if m:
        base, a, b = m.group(1), int(m.group(2)), int(m.group(3))
    elif tok in width:
        base, (a, b) = tok, width[tok]
    else:
        return [tok]
    return ['%s[%d]' % (base, i) for i in range(a, b + (-1 if a >= b else 1), -1 if a >= b else 1)]


def parse_modules(path):
    mods, cur = {}, None
    for s in stmts(path):
        s = ATTR.sub('', s).strip()
        if not s:
            continue
        w = s.split(None, 1)[0]
        if w == 'module':
            cur = {'ports': {}, 'width': {}, 'inst': [], 'alias': []}
            mods[re.split(r'[\s(;]+', s)[1].lstrip('\\')] = cur
        elif cur is None or w == 'endmodule':
            continue
        elif w in ('input', 'output', 'inout', 'wire', 'tri', 'supply0', 'supply1'):
            m = re.match(r'\w+\s*(?:wire\s+)?(?:\[(-?\d+):(-?\d+)\])?\s*(.*);', s, re.S)
            for n in m.group(3).split(','):
                n = norm(n)
                if not n:
                    continue
                if m.group(1) is not None:
                    cur['width'][n] = (int(m.group(1)), int(m.group(2)))
                if w in ('input', 'output', 'inout'):
                    cur['ports'][n] = w
        elif w == 'assign':
            m = re.match(r'assign\s+(.*?)=\s*(.*?);', s, re.S)
            if m:
                cur['alias'].append(([norm(x) for x in NET.findall(m.group(1))], [norm(x) for x in NET.findall(m.group(2))]))
        else:
            m = INST.match(s.rstrip(';'))
            if m:
                pins = {norm(p).lstrip('\\'): [norm(x) for x in NET.findall(v)] for p, v in PIN.findall(m.group(3))}
                cur['inst'].append((m.group(1).lstrip('\\'), norm(m.group(2)), pins))
    return mods


def parse(path):
    """Top module, flattened: {ports: {(name, index): (dir, net)}, inst: [(cell, {pin: [nets]})], alias}."""
    mods = parse_modules(path)
    used = {t for M in mods.values() for t, _, _ in M['inst']}
    top = max((n for n in mods if n not in used), key=lambda n: len(mods[n]['inst']))
    flat = {'ports': {}, 'inst': [], 'alias': []}
    T = mods[top]
    for n, d in T['ports'].items():
        name = n.lstrip('\\')
        if n in T['width']:
            for net in expand(n, T['width']):
                i = int(net[net.rindex('[') + 1:-1])
                flat['ports'][(name, i)] = (d, net)
        else:
            flat['ports'][(name, 0)] = (d, n)

    def emit(mod, prefix, bound):
        M = mods[mod]
        width = M['width']

        def nets(toks):
            out = []
            for tok in toks:
                for x in expand(tok, width):
                    out.append(x if x[:1].isdigit() else bound.get(x, prefix + x))
            return out
        for l, r in M['alias']:
            l, r = nets(l), nets(r)
            if len(l) != len(r):
                raise ValueError('assign width mismatch in %s' % mod)
            flat['alias'] += list(zip(l, r))
        for t, name, pins in M['inst']:
            conn = {p: nets(v) for p, v in pins.items()}
            if t not in mods:
                flat['inst'].append((t, conn))
                continue
            sub, child = mods[t], {}
            for p, v in conn.items():
                key = p if p in sub['ports'] else '\\' + p
                bits = expand(key, sub['width'])
                # a narrower connection binds the low bits
                for inner, outer in zip(reversed(bits), reversed(v)):
                    child[inner] = outer
            emit(t, prefix + name + '/', child)

    emit(top, '', {net: net for _, net in flat['ports'].values()})
    return top, flat


class Unit:
    def __init__(self, M, macros):
        self.macros = macros
        self.I = M['inst']
        al = {}

        def f(x):
            while x in al:
                x = al[x]
            return x
        self.f = f
        ports = M['ports']
        for a, b in M['alias']:
            a, b = f(a), f(b)
            if a != b:
                al[a] = b
        self.drv, self.load = {}, C.defaultdict(list)
        for i, (t, pins) in enumerate(self.I):
            std = '_ASAP7_' in t
            table = None if std else macros.get(t)
            for p, v in pins.items():
                base = re.sub(r'\[\d+\]$', '', p)
                out = p in OUTP if std else bool(table and table.get(base, {}).get('dir') == 'output')
                for x in v:
                    if out:
                        self.drv[f(x)] = (i, p)
                    else:
                        self.load[f(x)].append((i, p))
        self.pin_in, self.pin_out = {}, C.defaultdict(list)
        for (base, idx), (d, name) in ports.items():
            net = f(name)
            if d == 'input':
                self.pin_in[net] = name
            elif d == 'output':
                self.pin_out[net].append(name)
        self.ports = ports
        self.par = {}
        self.clock_ports = set()
        for i, (t, pins) in enumerate(self.I):
            if t.startswith(('DFF', 'SDF', 'DHL', 'DLL', 'ICG')) and 'CLK' in pins:
                self.clock_ports.add(self.clock(pins['CLK'][0])[0])

    def clock(self, net):
        """(root port name or None, inverted) of a clock net; None when a non-buffer gate drives it."""
        f = self.f
        x, inv, seen = f(net), 0, set()
        while x in self.drv and x not in seen:
            seen.add(x)
            i, _ = self.drv[x]
            t, pins = self.I[i]
            if t.startswith(('BUF', 'HB')):
                x = f(pins['A'][0])
            elif t.startswith(('INV', 'CKINV')):
                x, inv = f(pins['A'][0]), inv ^ 1
            elif t.startswith('ICG'):
                x = f(pins['CLK'][0])
            else:
                return None, inv
        return self.pin_in.get(x), inv

    def edge(self, i, kind, capture):
        """Label of a std sequential cell; kind from the cell name."""
        t, pins = self.I[i]
        root, inv = self.clock(pins['CLK'][0])
        if root is None:
            return 'UNK:clock-not-from-a-port', None
        suffix = ''
        if kind == 'flop':
            neg = bool(re.match(r'(DFFASR|DFF|SDF)L', t))
        elif kind == 'latch':
            # DHL: transparent high (opens rise, closes fall); DLL: transparent low
            neg = t.startswith('DHL') if capture else t.startswith('DLL')
            suffix = ':latch'
        else:  # ICG enable
            neg = False
        return ('F' if neg ^ bool(inv) else 'R') + suffix, root

    def macro_edge(self, i, pin, is_out):
        t, pins = self.I[i]
        base = re.sub(r'\[\d+\]$', '', pin)
        p = self.macros.get(t, {}).get(base)
        if p is None:
            return [('UNK:macro-unlisted:' + t, None)]
        if not is_out and p['clock']:
            return [('CLK', None)]
        if not p['edges']:
            if p['asyn'] and not is_out:
                return [('ASYNC', None)]
            return [('UNK:macro-no-edge-arc:%s.%s' % (t, base), None)]
        out = []
        if p['comb']:
            out.append(('UNK:macro-comb-arc:%s.%s' % (t, base), None))
        for rel in p['rel'] or ['?']:
            nets = pins.get(rel) or pins.get(rel + '[0]')
            root, inv = self.clock(nets[0]) if nets else (None, 0)
            for e in p['edges']:
                if root is None:
                    out.append(('UNK:macro-clock-not-from-a-port', None))
                else:
                    out.append((('FR'['FR'.index(e) ^ inv]) + ':macro', root))
        return out

    def walk(self, net, capture):
        """capture=True: forward from an input bit; False: backward from an output bit."""
        f, lab, seen, st = self.f, set(), set(), [net]
        while st:
            x = st.pop()
            if x in seen:
                continue
            if len(seen) >= CAP:
                lab.add(('UNK:walk-cut', None))
                break
            seen.add(x)
            if capture:
                for name in self.pin_out.get(x, ()):
                    lab.add(('THRU:' + name, None))
                for i, p in self.load.get(x, ()):
                    t, pins = self.I[i]
                    if '_ASAP7_' not in t:
                        lab.update(self.macro_edge(i, p, False))
                    elif t.startswith(('DFF', 'SDF', 'DHL', 'DLL')):
                        if p == 'CLK':
                            lab.add(('CLK', None))
                        elif p in ('D', 'SI', 'SE'):
                            lab.add(self.edge(i, 'latch' if t[1] in 'HL' and t.startswith(('DHL', 'DLL')) else 'flop', True))
                        else:
                            lab.add(('ASYNC', None))
                    elif t.startswith('ICG'):
                        lab.add(('CLK', None) if p == 'CLK' else self.edge(i, 'icg', True))
                    else:
                        for q, v in pins.items():
                            if q in OUTP:
                                st += [f(y) for y in v]
            else:
                if re.match(r'\d+\'', x):
                    lab.add(('CONST', None))
                elif x not in self.drv:
                    name = self.pin_in.get(x)
                    lab.add(('THRU:' + name, None) if name else ('UNK:undriven', None))
                else:
                    i, p = self.drv[x]
                    t, pins = self.I[i]
                    if '_ASAP7_' not in t:
                        lab.update(self.macro_edge(i, p, True))
                    elif t.startswith(('DFF', 'SDF')):
                        lab.add(self.edge(i, 'flop', False))
                    elif t.startswith(('DHL', 'DLL')):
                        lab.add(self.edge(i, 'latch', False))
                    elif t.startswith('ICG'):
                        lab.add(('CLK', None))
                    else:
                        ins = [f(y) for q, v in pins.items() if q not in OUTP for y in v]
                        if ins:
                            st += ins
                        else:
                            lab.add(('CONST', None))
        return lab

    def table(self):
        res = {}
        for (base, idx), (d, name) in sorted(self.ports.items()):
            ent = res.setdefault(base, {'dir': d, 'bits': {}, 'clocks': set()})
            if d == 'inout':
                lab = {('UNK:inout', None)}
            elif d == 'input':
                if name in self.clock_ports:
                    lab = {('CLK', None)}
                else:
                    lab = self.walk(self.f(name), True) or {('OPEN', None)}
            else:
                lab = self.walk(self.f(name), False)
            ent['bits'][str(idx)] = '|'.join(sorted({a for a, _ in lab}))
            ent['clocks'] |= {r for _, r in lab if r}
        for ent in res.values():
            ent['clocks'] = sorted(ent['clocks'])
        return res


def extract(netlist, macros, unit):
    h = hashlib.sha256()
    with open(netlist, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b''):
            h.update(chunk)
    top, M = parse(netlist)
    return {'unit': unit, 'top': top, 'netlist': netlist, 'sha256': h.hexdigest(), 'ports': Unit(M, macros).table()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('libs')
    a.add_argument('--out', required=True)
    a.add_argument('lib', nargs='+', help='the views the die is bound with')
    a.add_argument('--fallback', nargs='*', default=[], help='used only for cells the positional libs do not define')
    b = sub.add_parser('unit')
    b.add_argument('--netlist', required=True)
    b.add_argument('--macros')
    b.add_argument('--unit', required=True)
    b.add_argument('--out', required=True)
    args = ap.parse_args(argv)
    if args.cmd == 'libs':
        table, dropped = lib_merge(args.lib)
        more, _ = lib_merge(args.fallback)
        for cell, pins in more.items():
            if cell not in table and cell not in dropped:
                table[cell] = pins
        json.dump(table, open(args.out, 'w'))
        print('%d macro cells, %d dropped for disagreeing views %s' % (len(table), len(dropped), sorted(dropped)))
        return 0
    macros = json.load(open(args.macros)) if args.macros else {}
    json.dump(extract(args.netlist, macros, args.unit), open(args.out, 'w'), separators=(',', ':'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
