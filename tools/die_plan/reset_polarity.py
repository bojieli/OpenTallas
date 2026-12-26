#!/usr/bin/env python3
"""Does every block of a die get its reset with the polarity its own port expects?

    reset_polarity.py --die s81|hbm|qc|kv [--tree REPO] [--netlist DIE.v[.gz]] [--root DIR ...] [--defines FILE] [--list]

For every reset pin of every block in the die source (columns, streets, leaves, relays, PHYs) the net is followed back, bit by bit, through
relays, landings, repeaters, buffers, inverters and wide buses (the transport table of the die's as-built file) to its origin: a die pin or a
reset output the as-built file declares.  All origins are active-low; the number of inversions on the way gives the polarity at the pin.
What the pin expects is read from the module's own source by evaluating it (reset_reader.py), never from a port's name.

--defines: the define list of one unit, an as-built form (its `defines`) or a text file.  The RTL is then read with exactly these, with and
without SYNTHESIS.  Without it every module is read with nothing and with everything defined.

rc 0  RESET-POLARITY GREEN   every reset pin is proven to fit
rc 1  RESET-POLARITY RED     at least one pin gets the wrong polarity
rc 2  RESET-POLARITY OPEN    no wrong pin found, but some are not proven: a use that cannot be decided, no source, an origin nobody declared.
                             Unknown is not good: they are listed and counted apart

Polarity only: no release order, no timing, no reset inside a bound partition (the bind builds its own tree there)."""
import argparse
import collections
import gzip
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reset_reader import TEST, Reader, derived                               # noqa: E402

P = 'physical/die_plan/'
DIES = {
    's81': dict(asbuilt=None, netlist=P + 's81/bind/asbuilt/die_j6_h8_gp1076.v', top='dv_die', roots=['rtl', P + 's81/bind/models', P + 's81/bind']),
    'hbm': dict(asbuilt=P + 'hbm/bind/asbuilt.json'),
    'qc': dict(asbuilt=P + 'qwen_compute/bind/asbuilt.json'),
    'kv': dict(asbuilt=P + 'qwen_kvsys/bind/asbuilt.json'),
}
# S81 has no transport table: cells that only pass a value on, module -> {output: input}.  The other dies' as-built files declare theirs.
TRANSPORT = {'s81': [(r'dsfd_\w*(?:rly|land)\w*|dsdv_svc_busland\w*', {'o': 'i'}, ())]}
CELLS = [(r'BUFx\w+', {'Y': 'A'}, 0), (r'INVx\w+', {'Y': 'A'}, 1)]
# nets where a reset starts, all active-low, besides the reset outputs the as-built file declares under `sources`.  Local resets that a block
# makes from the reset it gets were read in that block's source on 26 December 2026 (0 while its own reset is 0): name -> block
ORIGINS = {
    's81': {r'rst_n|die_rst_n': 's81b_ckrst'},
    'hbm': {r'hb_ckgen__por_\w+': 'hfd_ckgen_nolink', r'refcfg_\w+__pc_rst_n': 'ot_hbm_pc_refresh_cfg', r'subr_\w+__bridge_rst_n': 'ot_hbm_su_bridge_release_s',
            r'xl_\w+_ctl__rn_o': 'ot_hgi_sm_xload_cl2_ctlx', r'hc_\w+__rstb_[wnes]': 'ot_hbm_hc_qcen_static'},
    'qc': {},
    'kv': {r'n_head_\w+__lane_rst_n': 'ot_qkh_head_stin_native', r'n_head_\w+__kt_rst_n': 'ot_qkh_head_score4_native'},
}
WIRES = {'hbm': [(r'ot_hbm_hc_bankq_ft_static', {'(f[ab])_rst_n_o': r'\1_rst_n'}, ())]}                     # a block's plain feed-through of a reset
NAME = re.compile(r'(?!\w*(?:ck|clk))rst_\w+|(?!\w*(?:ck|clk))(?:\w*_)?(?:a?rst|reset|por|rs)(?:_?[a-z]?\d*)?(?:_?ni?|_in|_b)?$|rs[a-z]?\d*$', re.I)
CONST = re.compile(r"\d*'[sS]?[bBhHdDoO][0-9a-fA-FxXzZ_?]+$|\d+$")


def clean(t):
    return re.sub(r'/\*.*?\*/|\(\*(?!\s*\)).*?\*\)|//[^\n]*', ' ', t, flags=re.S)


def split_top(s):
    out, d, k = [], 0, 0
    for i, c in enumerate(s):
        d += (c in '({[') - (c in ')}]')
        if c == ',' and d == 0:
            out.append(s[k:i])
            k = i + 1
    return out + [s[k:]]


class Die:
    def __init__(self, text, top):
        i = re.search(rf'\bmodule\s+{top}\b', text).start()
        body = clean(text[i:text.index('endmodule', i)])
        self.range, self.pending, self.inst, self.drv, self.end = {}, [], [], {}, {}
        self.unnamed = set()                                              # instances with a connection that is not .port(net)
        for st in body.split(';'):
            s = ' '.join(st.split())
            m = re.match(r'(?:wire|input|output|inout|logic)\b(?: wire| logic)?\s*(?:\[(\d+):(\d+)\])?\s*(.*)$', s)
            if m:
                for n in split_top(m[3]):
                    q = re.match(r'\s*(\w+)\s*(?:=\s*(.+))?$', n)
                    if q:
                        self.range[q[1]] = (int(m[1] or 0), int(m[2] or 0))
                        if q[2]:
                            self.assign(q[1], q[2])
                continue
            m = re.match(r'assign (.+?) = (.+)$', s)
            if m:
                self.assign(m[1], m[2])
                continue
            m = re.match(r'([A-Za-z_]\w*)\s*(#\s*\()?', s)
            if not m or m[1] in ('module', 'parameter', 'localparam', 'genvar', 'generate', 'initial', 'always', 'reg', 'endgenerate'):
                continue
            j = m.end()
            if m[2]:
                d = 1
                while d and j < len(s):
                    d += (s[j] == '(') - (s[j] == ')')
                    j += 1
            n = re.match(r'\s*(\\\S+|\w+)\s*\(', s[j:])
            if n:
                rest = s[j + n.end():].rstrip()
                rest = rest[:-1] if rest.endswith(')') else rest
                if any(x.strip() and not re.match(r'\s*\.\w+\s*\(.*\)\s*$', x, re.S) for x in split_top(rest)):
                    self.unnamed.add(n[1])                                  # by position, .name or .*: not read
                self.inst.append((m[1], n[1], dict(re.findall(r'\.(\w+)\s*\(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)\)', rest))))

    def connect(self, transport):
        tab = [(re.compile(m), mp, 0) for m, mp, _ in transport] + [(re.compile(m), mp, i) for m, mp, i in CELLS]
        kind = {}
        for mod, name, c in self.inst:
            if mod not in kind:
                kind[mod] = next(((mp, i) for rx, mp, i in tab if rx.fullmatch(mod)), None)
            if not kind[mod]:
                continue
            for y, e in c.items():
                for out, a in kind[mod][0].items():
                    m = re.fullmatch(out, y)
                    if m:
                        for o, x in zip(self.bits(e), self.bits(c.get(m.expand(a), ''))):
                            if o and x:
                                self.drv[o] = (x, kind[mod][1], name)
        for lhs, r, inv in self.pending:
            for o, x in zip(self.bits(lhs), self.bits(r)):
                if o and x:
                    self.drv.setdefault(o, (x, inv, 'assign'))

    def assign(self, lhs, rhs):
        inv = 0
        r = rhs.strip()
        while r[:1] in '~!':
            r, inv = r[1:].strip(), inv ^ 1
        self.pending.append((lhs, r, inv))

    def bits(self, e):
        """expression -> [(net, index)] from bit 0 up; a constant bit is None; an unknown form gives []"""
        e = e.strip()
        if not e or CONST.fullmatch(e):
            m = re.match(r"(\d+)'", e)
            return [None] * (int(m[1]) if m else 1) if e else []
        if e[0] == '{' and e[-1] == '}':
            m = re.fullmatch(r'\{\s*(\d+)\s*\{(.*)\}\s*\}', e, re.S)
            if m:
                return self.bits(m[2] if len(split_top(m[2])) == 1 else '{' + m[2] + '}') * int(m[1])
            out = []
            for x in reversed(split_top(e[1:-1])):
                out += self.bits(x)
            return out
        m = re.fullmatch(r'(\w+)\s*(?:\[\s*(\d+)\s*(?::\s*(\d+)\s*)?\])?', e)
        if not m:
            return []
        hi, lo = self.range.get(m[1], (0, 0))
        if m[2]:
            hi, lo = int(m[2]), int(m[3] or m[2])
        return [(m[1], k) for k in (range(lo, hi + 1) if hi >= lo else range(lo, hi - 1, -1))]

    def back(self, b):
        """-> (origin bit, inversions modulo 2), remembered for every bit on the way"""
        way = []
        while b in self.drv and b not in self.end:
            self.end[b] = (b, 0)                                           # stops a loop
            way.append(b)
            b = self.drv[b][0]
        net, inv = self.end.get(b, (b, 0))
        for w in reversed(way):
            inv ^= self.drv[w][1]
            self.end[w] = (net, inv)
        return net, inv


class Source:
    """module texts below the roots; the first root that has a module wins"""

    def __init__(self, roots):
        self.file, self.text, self.macros, self.defines = {}, {}, {}, None
        for r in roots:
            r = Path(r)
            files = [r] if r.is_file() else sorted(Path(d) / f for d, _, fs in os.walk(r) for f in fs if f.endswith(('.v', '.sv')))
            for f in files:
                text = f.read_text(errors='replace')
                for m, d in re.findall(r'^\s*`define\s+(\w+)(?:\(\w+\))?(?:[ \t]+(.*))?$', text, re.M) if '`define' in text else ():
                    d = re.sub(r'\s*//.*', '', d).strip()
                    self.macros.setdefault(m, set()).add('or negedge' if re.fullmatch(r'or negedge \w+', d) else d)
                for m in re.findall(r'^[ \t]*(?:\(\*.*?\*\)\s*)?module\s+(?:automatic\s+)?(\w+)', text, re.M):
                    self.file.setdefault(m, f)
        self.cache = {}

    def get(self, module):
        if module not in self.text:
            f = self.file.get(module)
            t = None
            if f:
                if f not in self.cache:
                    self.cache[f] = clean(f.read_text(errors='replace'))
                m = re.search(rf'\bmodule\s+(?:automatic\s+)?{module}\b.*?\bendmodule\b', self.cache[f], re.S)
                t = m and m[0]
            self.text[module] = t
        return self.text[module]

    def variants(self, module):
        """the define sets a module is read with under --defines: the list, what its file derives from it, with and without SYNTHESIS.  A tested
        name that only another file defines may or may not reach this one (compile order), so the module is read both ways"""
        f, out = self.file[module], []
        for extra in ((), ('SYNTHESIS',)):
            base = derived(self.cache[f], self.defines | set(extra))
            loose = {x for x in TEST.findall(self.text[module]) if x not in base and x != 'SYNTHESIS' and 'MUT' not in x and x in self.macros
                     and not re.search(rf'`define\s+{x}\b', self.cache[f])}
            out += [base, base | loose]
        return out

    def is_output(self, module, port):
        t = self.get(module) or ''
        m = re.search(rf'\b{re.escape(port)}\b', t)
        words = re.findall(r'\b(input|output|inout)\b', t[:m.start()]) if m else []
        return bool(words) and words[-1] == 'output'


def passing(tab):
    """(module, port) -> is it an input or output that only passes a value on?"""
    rx = [(re.compile(m), [re.compile(p) for p in mp], [re.compile(re.sub(r'\\\d', r'\\w+', p)) for p in mp.values()]) for m, mp, _ in tab]
    memo = {}

    def f(mod, port):
        if (mod, port) not in memo:
            memo[mod, port] = any(m.fullmatch(mod) and any(p.fullmatch(port) for p in a + b) for m, a, b in rx)
        return memo[mod, port]
    return f


def check(die, src, origin, gone, passes):
    """-> wrong pins, pins by kind of doubt, pins from an unknown origin, number that fit, number set aside by reason"""
    reader = Reader(src.get, src.macros, None if src.defines is None else src.variants)
    bad, doubt, unknown, good, aside = [], collections.defaultdict(list), collections.defaultdict(list), collections.Counter(), collections.Counter()
    for mod, name, c in die.inst:
        short = re.sub(r'\d+', 'N', mod)
        if name in die.unnamed:
            doubt[short, '*', 'positional or implicit connections'].append(name)
        else:
            m = None if reader.LIB.fullmatch(mod) else reader.module(mod)
            for port, way in getattr(m, 'dir', {}).items():                 # a reset input the instance leaves out
                if way == 'input' and port not in c and NAME.fullmatch(port):
                    if gone(mod, port):
                        aside['on relays the bind replaces'] += 1
                    else:
                        doubt[short, port, 'not connected'].append(name)
        for port, e in c.items():
            if passes(mod, port) or src.is_output(mod, port):
                continue
            named = bool(NAME.fullmatch(port))
            if not named and len(e) > 400:
                continue
            bits = set(die.bits(e))
            ends = {die.back(b) for b in bits if b}
            low = {bool(origin(net)) for net, _ in ends}
            if not named and (low != {True} or len(bits) > 64):
                continue                                                   # data
            if not ends:
                if bits:
                    aside['tied to a constant'] += 1
                else:
                    doubt[short, port, 'the connection is not readable'].append(name)
                continue
            if low != {True}:
                net = next(n for n, _ in ends if not origin(n))
                got = reader.port(mod, port)
                if any(x in (0, 1) or isinstance(x, tuple) for x in got) or low == {False, True}:   # a use nobody could read is not "resets nothing"
                    unknown[re.sub(r'\d+', 'N', net[0])].append((mod, name, port, net[0]))
                else:
                    aside['named like a reset, from elsewhere, resetting nothing'] += 1
                continue
            got = reader.port(mod, port)
            pol, why = {x for x in got if x in (0, 1)}, sorted(x[1] for x in got if isinstance(x, tuple))
            have = {inv for _, inv in ends}                                # 0: arrives active-low
            if not named and pol and pol != have and 'edge' not in got:
                doubt[short, port, 'not named like a reset, but clears registers at the other level'].append(name)
            elif not pol and not why and not named:
                aside['used as data or enable'] += 1
            elif None in bits or len(have) > 1:
                doubt[short, port, 'bits of the bus differ'].append(name)
            elif len(pol) == 1 and pol != have:
                bad.append((mod, name, port, next(iter(ends))[0][0], ('low', 'high')[have.pop()], bool(why)))
            elif len(pol) == 1 and not why:
                good[mod] += 1
            elif not pol and gone(mod, port):
                aside['on relays the bind replaces'] += 1
            else:
                doubt[short, port, 'used with both polarities' if len(pol) > 1 else why[0] if why else 'resets nothing' if src.get(mod) else 'no source'].append(name)
    return bad, doubt, unknown, sum(good.values()), aside


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--die', choices=DIES, required=True)
    ap.add_argument('--tree', type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument('--netlist', type=Path)
    ap.add_argument('--root', action='append', default=[])
    ap.add_argument('--list', action='store_true', help='all findings instead of the first of each kind')
    ap.add_argument('--defines', type=Path)
    a = ap.parse_args(argv)
    d = dict(DIES[a.die])
    transport, sources = TRANSPORT.get(a.die, []), []
    if d['asbuilt']:
        j = json.loads((a.tree / d['asbuilt']).read_text())
        transport = [(x['module'], x['map'], x.get('drop_in', ())) for x in j['transport']]
        transport += [(x['module'], {}, x.get('drop_in', ())) for x in j.get('reducers') or []]
        sources = [(re.compile(x['module']), re.compile(p)) for x in j['sources'] for p, v in x['outputs'].items()
                   if (v.get('kind', x.get('kind')) if isinstance(v, dict) else x.get('kind')) == 'reset'
                   and (v.get('value', v.get('polarity')) if isinstance(v, dict) else v) == 'low']
        d.update(netlist=j['netlist'][0], top=j['top'], roots=list(j.get('prefer') or []) + j['files'] + j['rtl_roots'])
    f = a.netlist or a.tree / d['netlist']
    text = (gzip.open(f, 'rt') if f.suffix == '.gz' else open(f)).read()
    die = Die(text, d['top'])
    src = Source([a.tree / r for r in a.root + d['roots'] if (a.tree / r).exists()])
    if a.defines:
        t = a.defines.read_text()
        src.defines = {x.split('=')[0] for x in (json.loads(t)['defines'] if t.lstrip()[:1] == '{' else t.split())}
    die.connect(transport + WIRES.get(a.die, []))
    declared = {b for mod, _, c in die.inst for m, p in sources if m.fullmatch(mod) for port, e in c.items() if p.fullmatch(port) for b in die.bits(e)}
    named = re.compile('|'.join(ORIGINS[a.die]) or '(?!)')
    transport = transport + WIRES.get(a.die, [])
    drop = [(re.compile(m), x) for m, _, x in transport]
    bad, open_, unknown, good, aside = check(die, src, lambda b: b in declared or named.fullmatch(b[0]),
                                                 lambda mod, port: any(port in x and m.fullmatch(mod) for m, x in drop),
                                                 passing(transport + CELLS))
    n = None if a.list else 12
    for x in bad[:n]:
        print(f'WRONG  {x[1]} ({x[0]}.{x[2]}): gets active-{x[4]} from {x[3]}' + ', and has a use that is not readable' * x[5])
    for k, v in sorted(unknown.items(), key=lambda x: -len(x[1])):
        print(f'ORIGIN {k}: {len(v)} pins, e.g. {v[0][1]} ({v[0][0]}.{v[0][2]}) from {v[0][3]}')
    for k, v in sorted(open_.items(), key=lambda x: -len(x[1])):
        print(f'OPEN   {k[0]}.{k[1]}: {len(v)} pins, {k[2]}, ' + (' '.join(v) if a.list else f'e.g. {v[0]}'))
    rc = 1 if bad else 2 if unknown or open_ else 0
    print(f'RESET-POLARITY {("GREEN", "RED", "OPEN")[rc]} {a.die} {f.name}: {len(die.inst)} blocks, {good} reset pins fit, {len(bad)} wrong, '
          f'{sum(map(len, unknown.values()))} from {len(unknown)} unknown origins, {sum(map(len, open_.values()))} unknown'
          + ''.join(f', {v} {k}' for k, v in aside.items()))
    return rc


if __name__ == '__main__':
    sys.exit(main())
