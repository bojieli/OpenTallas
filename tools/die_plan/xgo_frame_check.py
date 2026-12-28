#!/usr/bin/env python3
"""xgo_frame_check.py -- S81 column frames: do x and the command path (go / cfg) reach every element in step?   (S81-LINT 2026-12-25, COORD 23:47)

A column frame is three blocks r0 -> r1 -> r2.  The plan's relay rows (partition_types[T].relay_depth) add registers to single links.  bundle_depth_check
compares only <stem>_v / _d ports of one instance; it does not see that x (u_t*.xai/xbi, u_bs*.i_x0/i_x1) got a register more or less than the command path
(u_t*.cci, u_s*.lc) of the same element, nor that a block hands such a difference on to the blocks behind it.

What it does: every x / go / cfg / x2 input bit of every element of a frame is traced back through the three block modules (RTL named by the types) to the
column FIFO u_cf.  On the way it adds the D of every relay row (a copy of a relay inherits the relay's row; relay_branch copies[].D is the copy's own existing
stage and is not added) and it counts the RTL's own stages (relays, trunk stations, landings).  x minus go = rows on x minus rows on go.
Verdict per element: PASS (0) | TORN (parts of x, or of go/cfg, arrive on different edges: wrong values without a fault bit, no programme cures it) |
DATED (x whole, but n edges off go: right only with a programme that uses x's real dates; simulated by XS4-RTL 2026-12-26 for X_MINUS_GO, all 24 elements of both column kinds) |
RANGE (x whole but outside X_MINUS_GO: wrong values with every programme; at -2 and -3 the first segment of every row is lost without a fault bit) |
BF-TORN / BF-DATED (the same at a BF element) | BF-LATE (x whole but later than go at a BF element: go_bf is bit 0 of xb_meta, comes with x2 and is sampled at go; XS4-RTL 2026-12-26) |
BF-EARLY (x whole but earlier than BF_X_MINUS_GO allows: the first word has passed when the column starts) | UNKNOWN.  Frame: PASS all elements 0 | DATES x whole everywhere, some elements DATED: allowed, the programme must use the dates in --tsv | FAIL any TORN or RANGE | UNKNOWN.
COORD 2026-12-26: unequal parts of one word block, even differences are information for the compiler; --strict-equal blocks DATED too (cured rows).
BF elements are reported but do NOT block before the first plan with the cure (D2, T30; COORD 2026-12-26); --bf blocks BF-TORN, BF-LATE and BF-EARLY.  The unmodified RTL is taken as aligned (frame bench); that is an assumption of this check, not a result.
UNKNOWN if a link can't be traced, if bits of one word differ, if a frame has not exactly three blocks, or if the blocks are joined by anything but one
lane with one cycle count (UNKNOWN is never a pass).

  python3 -I xgo_frame_check.py PLAN.json [--root REPO] [--frame W2_p6 ...] [--type TYPE ...] [--rtl MODULE=FILE ...] [--tsv OUT] [--row-add TYPE:INST:PORT:N]
exit 0 all checked frames PASS or DATES, 1 FAIL or UNKNOWN, 2 nothing checked.
--type T checks every frame that holds T (kit check: the kit's own type); --row-add changes one row for the controls.
"""
import argparse, collections, json, re, sys
from pathlib import Path

X_MINUS_GO = (-1, 3)             # ROM element, x minus go in edges: the range XS4-RTL simulated (tools/s81_dv/frame_return_plan.py X_MINUS_GO; a test keeps both equal)
BF_X_MINUS_GO = (-1, 0)          # BF element (tools/s81_dv/frame_schedule_asb.py bf_input_faults)


def _par(n):
    """balanced parentheses, n deep"""
    r = r'[^()]*'
    for _ in range(n): r = r'(?:[^()]|\(' + r + r'\))*'
    return r


INST = re.compile(r'(?m)(?:^|\*/|;)\s*((?:dsfd|ot)_\w+)\s+(?:#\(' + _par(6) + r'\)\s*)?(u_\w+)\s*\(\s*(\.' + _par(6) + r')\)\s*;')
PIN = re.compile(r'\.(\w+)\s*\((' + _par(4) + r')\)')
# pass-through masters: output pin -> input pin
PASS = [(re.compile(r'^dsfd_rly_|^ot_s81_rly|^dsfd_rstg$|^ot_s81_sstn_payload'), {'o': 'i'}),
        (re.compile(r'^ot_pl_pad$'), {'q': 'd'}), (re.compile(r'^ot_pl_seam_r_'), {'o': 'd', 'q': 'd'}),
        (re.compile(r'^ot_pl_seam_w_plr$'), {'q': 'ir'}), (re.compile(r'^ot_pl_seam_w_'), {'q': 'i'}),
        (re.compile(r'^ot_s81_sstn_base'), {'xa': 'xai', 'xb': 'xbi', 'cc': 'cci'}),
        (re.compile(r'^dsfd_qbank_S'), {'o_x0': 'i_x0', 'o_x1': 'i_x1', 'o_go': 'i_go', 'o_cfg': 'i_cfg'}),
        (re.compile(r'^ot_s81_cfg7_seq'), {'go_e': 'lc', 'cfg': 'lc', 'go_tag': 'lc'})]
# D2 station modules: registers on an input above the base module's (measured: tools/s81_dv/d2_core_depth_bench.py)
DEEPER = {'ot_s81_sstn_base566_d3': {'xai': (1, None), 'xbi': (1, None), 'cci': (1, None)},
          'ot_s81_sstn_base566_x2c3': {'cci': (1, None)},
          'ot_s81_sstn_payload536_d3': {'i': (1, None)}, 'ot_s81_sstn_payload536_d4': {'i': (2, None)},
          'ot_s81_sstn_payload536_d2m3': {'i': (1, (0, 43))}}


def deeper(mm, port, bit):
    d, bits = DEEPER.get(mm, {}).get(port, (0, None))
    return d if bits is None or bits[0] <= bit <= bits[1] else 0


ELEM = re.compile(r'^(ot_v41_rom_elem_\w+|dsfd_bf_front_\w+)$')
XP = re.compile(r'^(xs_\w+|x0|x1|xb_data|xb_meta)$')
GP = re.compile(r'^(go|cfg|cfg_v|cfg_a|cfg_d)$')


def expand(ex, width):
    """named connection -> list of bit names, LSB first"""
    ex = ex.strip()
    if ex.startswith('{'):
        d = 0; parts = []; cur = ''
        for ch in ex[1:-1]:
            if ch == ',' and d == 0: parts.append(cur); cur = ''; continue
            d += (ch in '{(') - (ch in '})'); cur += ch
        parts.append(cur); out = []
        for p in reversed(parts): out += expand(p, width)
        return out
    m = re.match(r'^(\w+)\[(\d+)(?::(\d+))?\]$', ex)
    if m:
        a, b = int(m[2]), int(m[3] if m[3] else m[2]); return [f'{m[1]}[{i}]' for i in range(min(a, b), max(a, b) + 1)]
    if re.match(r'^\w+$', ex): return [ex] if width.get(ex) is None else [f'{ex}[{i}]' for i in range(width[ex])]
    return [None if not ex else '?' + ex[:40]]


class Mod:
    def __init__(s, text, name):
        m = re.search(r'(?ms)^module ' + re.escape(name) + r'\b.*?^endmodule', text)
        if not m: raise ValueError('module not found: ' + name)
        t = m[0]; s.name = name; s.w = {}; s.inst = {}; s.drv = {}; s.port = {}
        for q in re.finditer(r'(?m)^\s*(input|output)?\s*(?:wire|reg|logic)\s*(?:\[(\d+):0\])?\s*(\w+)\s*(?:,|;|=|$)', t):
            s.w[q[3]] = int(q[2]) + 1 if q[2] else None
            if q[1]: s.port[q[3]] = q[1]
        for q in INST.finditer(t):
            c = {p: expand(e, s.w) for p, e in PIN.findall(q[3])}; s.inst[q[2]] = (q[1], c)
        for i, (mm, c) in s.inst.items():
            for o in next((x for r, x in PASS if r.match(mm)), {}) if not mm.startswith('dsfd_cfifo') else ('xa', 'xb', 'cc', 'x2'):
                for k, b in enumerate(c.get(o, [])):
                    if b: s.drv[b] = (i, o, k)
        s.alias = {}
        for q in re.finditer(r'(?m)^\s*(?:assign|wire(?:\s*\[\d+:0\])?)\s+(\w+(?:\[\d+(?::\d+)?\])?)\s*=\s*([^;?&|~^+]+);', t):
            a, b = expand(q[1], s.w), expand(q[2], s.w)
            if len(a) == len(b):
                for x, y in zip(a, b):
                    if x and y: s.alias.setdefault(x, y)


def seams(spec):
    """(block, input port) -> (block, output port): r0.o0 -> r1.i1 -> r1.o0 -> r2.i0 (downward), upward for completeness"""
    return {(1, 'frame_int_i1'): (0, 'frame_int_o0'), (2, 'frame_int_i0'): (1, 'frame_int_o0'), (0, 'frame_int_i0'): (1, 'frame_int_o1'), (1, 'frame_int_i0'): (2, 'frame_int_o0')}


class Frame:
    def __init__(s, types, pt, mods, add):
        s.mod = []; s.rows = []; s.typ = types; s.memo = {}; s.lost = []
        for t in types:
            s.mod.append(mods(pt[t])); R = {}
            I = s.mod[-1].inst; pre = pt[t]['contents'][0].get('inst', '') + '_'
            def nm(i):                                          # flat plan names: u_r0_u_bs0 = u_bs0 of content u_r0; u_t0_payload = u_t0__payload
                for j in (i, i[len(pre):] if i.startswith(pre) else i):
                    for q in (j, j.replace('_payload', '__payload'), re.sub(r'_(?=u_[we]$)', '.', j)):
                        if q in I or q.split('.')[0] in I: return q
                return i
            for r in pt[t].get('relay_depth') or []:
                b = r.get('bits'); R.setdefault((nm(r['inst']), r['port']), []).append((b, int(r.get('D', 0))))
            for (tt, i, p, n) in add:
                if tt == t: R.setdefault((nm(i), p), []).append((None, n))
            s.rows.append(R); s.lost.append(sorted({f'{i}.{p}' for (i, p) in R if i.split('.')[0] not in I and re.match(r'^u_(t\d|bs\d|s\d|e\d|y_(xa|xb|x2|cc)|lpl)', i.removeprefix(pre))}))
        s.used = set(); s.idle = []

    def row(s, k, i, p, bit):
        n = 0
        for b, d in s.rows[k].get((i, p), []):
            if b is None or b[0] <= bit <= b[1]: n += d; s.used.add((k, i, p))
        return n

    def back(s, k, net):
        """-> (rows, rtl stages, source) of a bit in block k"""
        key = (k, net)
        if key in s.memo: return s.memo[key]
        s.memo[key] = (0, 0, 'LOOP ' + str(net)); M = s.mod[k]
        if net is None: r = (0, 0, 'OPEN')
        elif net in M.drv:
            i, o, b = M.drv[net]; mm, c = M.inst[i]
            if mm.startswith('dsfd_cfifo'): r = (0, 0, f'r{k}.{i}.{o}')
            else:
                p = next(x for q, x in PASS if q.match(mm))[o]
                r = s.pin(k, i, p, 0 if p == 'lc' else b); st = 0 if mm.startswith('ot_s81_cfg7') else 1
                r = (r[0] + s.row(k, i, o, b) + deeper(mm, p, b), r[1] + st, r[2])
        elif net in M.alias: r = s.back(k, M.alias[net])
        else:
            m = re.match(r'^(\w+)\[(\d+)\]$', net); j = seams(None).get((k, m[1])) if m else None
            if j and j[0] < len(s.mod): r = s.back(j[0], f'{j[1]}[{m[2]}]')
            else: r = (0, 0, f'r{k}.' + ('PORT ' if (m[1] if m else net) in M.port else 'UNDRIVEN ') + re.sub(r'\[.*', '', net))
        s.memo[key] = r; return r

    def pin(s, k, i, p, b):
        c = s.mod[k].inst[i][1].get(p)
        if not c or b >= len(c): return (0, 0, f'NOPIN {i}.{p}')
        r = s.back(k, c[b]); return (r[0] + s.row(k, i, p, b), r[1], r[2])

    def check(s):
        """-> [(element, {pin class: ...}, verdict)]"""
        out = []
        for k, M in enumerate(s.mod):
            for i, (mm, c) in sorted(M.inst.items(), key=lambda x: (len(x[0]), x[0])):
                if not ELEM.match(mm): continue
                halves = [h for h in ('.u_w', '.u_e') if any(a == i + h for a, _ in s.rows[k])] or ['']          # rows on the two halves of a split element
                X = collections.defaultdict(set); G = collections.defaultdict(set); bad = []
                for p, bits in c.items():
                    T = X if XP.match(p) else G if GP.match(p) else None
                    if T is None: continue
                    for b in range(len(bits)):
                        if bits[b] is None or re.match(r"^\?\s*\{?\d*'", bits[b]): continue          # open / constant
                        r = s.pin(k, i, p, b)
                        if '.u_cf.' not in r[2] and not re.search(r'u_\w*cf\.', r[2]): bad.append((p, b, r[2])); continue
                        for h in halves: T[p].add((r[0] + (s.row(k, i + h, p, b) if h else 0), r[1], h))
                xv = {(a, h) for v in X.values() for a, _, h in v}; gv = {(a, h) for v in G.values() for a, _, h in v}
                bf = mm.startswith('dsfd_bf')
                D = {h: {a - g for a, y in xv if y == h for g, z in gv if z == h} for h in halves}; d = sorted(set().union(*D.values()))
                torn = any(len({a for a, y in xv if y == h}) > 1 for h in halves); skew = any(len({g for g, z in gv if z == h}) > 1 for h in halves)
                v = 'UNKNOWN' if bad or not xv or not gv else 'TORN' if torn or skew or len(d) > 1 else 'PASS' if d == [0] else 'DATED'
                if bf and v in ('TORN', 'DATED'): v = 'BF-' + (v if v == 'TORN' else 'LATE' if d[0] > BF_X_MINUS_GO[1] else 'EARLY' if d[0] < BF_X_MINUS_GO[0] else v)          # go_bf rides on x2 but is sampled at go
                elif v == 'DATED' and not X_MINUS_GO[0] <= d[0] <= X_MINUS_GO[1]: v = 'RANGE'
                det = ' '.join(f'{p}:' + '/'.join(str(a) for a in sorted({z[0] for z in q})) for p, q in sorted({**X, **G}.items()))
                out.append((f'r{k}.{i}', d, v, det, bad[:2], bf, sorted({r for v in X.values() for _, r, _ in v}), sorted({r for v in G.values() for _, r, _ in v})))
        for k, R in enumerate(s.rows):                                   # 12-26 (PR-REVIEW): a row the trace never adds is named; on a port the module does not have it is a typing error
            for i, p in sorted(R):
                if (k, i, p) in s.used: continue
                c = s.mod[k].inst.get(i) or s.mod[k].inst.get(i.split('.')[0])
                if c is None: continue                                  # s.lost names those of the x / go chain
                if p not in c[1]: out.append((f'r{k}.{i}', [], 'UNKNOWN', f'plan row on port {p}, which {c[0]} does not connect', [], False, [], []))
                else: s.idle.append(f'r{k}.{i}.{p}')
        for k, l in enumerate(s.lost):
            if l: out.append((f'r{k}.rows', [], 'UNKNOWN', 'plan rows on instances the RTL does not have: ' + ' '.join(l[:6]), [], False, [], []))
        return out


def load(plan, root, rtl):
    cache = {}; txt = {}
    def mods(t):
        c = t.get('contents') or []
        if len(c) != 1: raise ValueError('type has not one content module')
        n = c[0]['module']
        if n not in cache:
            f = [rtl[n]] if n in rtl else [root / x for x in t.get('sources') or [] if 'frame_lp/plan/' in x or n in x]
            for q in f:
                q = Path(q); txt.setdefault(q, q.read_text(errors='replace') if q.is_file() else '')
                if re.search(r'(?m)^module ' + re.escape(n) + r'\b', txt[q]): cache[n] = Mod(txt[q], n); break
            else: raise ValueError(f'no RTL for {n} in {[str(x) for x in f]}')
        return cache[n]
    return mods


def frames(plan):
    F = collections.defaultdict(dict)
    for p in plan['partitions']:
        m = re.match(r'^f([WE]\d+_p\d+)_b(\d)$', p.get('name') or p.get('id') or '')
        if m and re.match(r'^col_h(9|10)_r\d', p['type']): F[m[1]][int(m[2])] = p['type']
    return dict(F)


def run(plan, root, rtl=None, only=None, types=None, add=()):
    mods = load(plan, root, rtl or {}); L = {l['id']: l for l in plan.get('lanes') or [] if str(l.get('id', '')).startswith('fi_')}; res = {}
    for f, b in sorted(frames(plan).items()):
        if only and f not in only: continue
        if types and not set(types) & set(b.values()): continue
        if sorted(b) != [0, 1, 2]: res[f] = (b, [('frame', [], 'UNKNOWN', f'blocks {sorted(b)}', [], False, [], [])]); continue
        ln = [L.get(f'fi_{f}_r{i}r{i+1}') for i in (0, 1)]
        bad = [f'fi_{f}_r{i}r{i+1}' for i in (0, 1) if not ln[i] or not isinstance(ln[i].get('fixed_cycles'), int) or len([p for p in ln[i].get('ports') or [] if not str(p).endswith('_sr')]) != 1]          # _sr = the reset bit's own port, same lane
        try: r = Frame([b[0], b[1], b[2]], plan['partition_types'], mods, add).check()
        except (ValueError, KeyError) as e: r = [('frame', [], 'UNKNOWN', repr(e)[:200], [], False, [], [])]
        if bad: r.append(('lanes', [], 'UNKNOWN', 'no single lane with one cycle count: ' + ' '.join(bad), [], False, [], []))
        if not any(ELEM and x[0].startswith('r') for x in r): r.append(('frame', [], 'UNKNOWN', 'no element found', [], False, [], []))
        res[f] = (b, r)
    return res


def verdict(r, strict=False, bf=False):
    V = {x[2] for x in r}
    if 'UNKNOWN' in V: return 'UNKNOWN'
    if V & {'TORN', 'RANGE'} or (bf and V & {'BF-TORN', 'BF-LATE', 'BF-EARLY'}) or (strict and V & {'DATED', 'BF-DATED', 'BF-LATE', 'BF-EARLY'}): return 'FAIL'
    return 'DATES' if V & {'DATED'} else 'PASS'


def gate(plan, root, types=None, **kw):
    """bind / kit hook -> (errors, summary): errors block; every frame that holds one of `types` (None: all) is checked"""
    col = [t for t in (types or []) if re.match(r'^col_h(9|10)_r\d', t)]
    if types and not col: return [], dict(gate='no column type', frames=0)
    R = run(plan, Path(root), types=col or None); E = []; info = {}
    for f, (b, r) in R.items():
        w = verdict(r, **kw); info[f] = w
        if w in ('FAIL', 'UNKNOWN'):
            E += [f'XGO-FRAME {f} {b.get(int(x[0][1]), "") if x[0][1:2].isdigit() else ""} {x[0]} {x[2]}: ' + (f'x minus go {x[1]} ({x[3][:160]})' if x[2] != 'UNKNOWN' else f'{x[3][:120]} {x[4]}') for x in r if x[2] in ('TORN', 'RANGE', 'UNKNOWN') or (w == 'FAIL' and kw and x[2] != 'PASS')]
    if types and not R: E.append(f'XGO-FRAME {col}: type in no frame of the plan')
    return E, dict(gate='BLOCKING', frames=len(R), verdicts=info, errors=len(E))


def build_gate(plan, root, types, out=None, trial=False, env=None):
    """bind.py bind / kit-rtl and bindfresh.py -> findings that stop the build of the column types among `types` (none: no other type is looked at).
    OUT/xgo_dates.tsv keeps every element with its date: a programme for a DATED frame must use it.  A BF element whose x is torn or outside BF_X_MINUS_GO stops only with
    OT_XGO_BF=1.  A trial (its result never counts) gets the findings printed and goes on."""
    import os
    env = os.environ if env is None else env
    col = sorted({t for t in types or [] if re.match(r'^col_h(9|10)_r\d', t)})
    if not col: return []
    if env.get('OT_XGO_BF', '0') not in ('0', '1'): return [f"XGO-FRAME OT_XGO_BF must be 0 or 1, not {env['OT_XGO_BF']!r}"]
    kw = dict(bf=True) if env.get('OT_XGO_BF') == '1' else {}
    R = run(plan, Path(root), types=col); E, info = gate(plan, root, col, **kw)
    seen = {t for b, _ in R.values() for t in b.values()}
    if R: E += [f'XGO-FRAME {t}: type in no frame of the plan' for t in col if t not in seen]
    print('XGO-FRAME ' + ' '.join(f'{f}:{v}' for f, v in info['verdicts'].items()) + (f' BF counted {bool(kw)}' if R else ''), flush=True)
    if not kw:                                                          # XS4-RTL's rule (COORD 12-26): a warning until the plan rows hold the cure (T30), with frame, column and element
        for f, (b, r) in R.items():
            for x in r:
                if x[2] in ('BF-TORN', 'BF-LATE', 'BF-EARLY'): print(f'XGO-FRAME WARN {f} {b.get(int(x[0][1]), "")} {x[0]} {x[2]}: x minus go {x[1]}', flush=True)
    if out is not None:
        rows = [[f, b.get(int(x[0][1]), '') if re.match(r'^r\d\.', x[0]) else '', x[0], x[2], ','.join(f'{d:+d}' for d in x[1]), x[3]] for f, (b, r) in R.items() for x in r]
        Path(out).mkdir(parents=True, exist_ok=True)
        (Path(out) / 'xgo_dates.tsv').write_text('frame\ttype\telement\tverdict\tx_minus_go\trows per pin\n' + ''.join('\t'.join(map(str, t)) + '\n' for t in rows))
    if trial:
        for e in E: print('XGO-FRAME TRIAL, would stop: ' + e, flush=True)
        return []
    return E


def main(a=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('plan'); ap.add_argument('--root', default=str(Path(__file__).resolve().parents[2] if len(Path(__file__).resolve().parents) > 2 else '.')); ap.add_argument('--frame', nargs='*'); ap.add_argument('--type', nargs='*')
    ap.add_argument('--rtl', nargs='*', default=[]); ap.add_argument('--tsv'); ap.add_argument('--row-add', nargs='*', default=[]); ap.add_argument('--strict-equal', action='store_true'); ap.add_argument('--bf', action='store_true'); ap.add_argument('-v', action='store_true')
    a = ap.parse_args(a); add = [(t, i, p, int(n)) for t, i, p, n in (x.split(':') for x in a.row_add)]
    plan = json.loads(Path(a.plan).read_text()); R = run(plan, Path(a.root), dict(x.split('=', 1) for x in a.rtl), a.frame, a.type, add)
    n = collections.Counter(); T = []
    for f, (b, r) in R.items():
        w = verdict(r, a.strict_equal, a.bf); n[w] += 1
        print(f'XGO {f} {w} ' + ' '.join(f'{x[0]}:{x[2]}:{",".join(f"{d:+d}" for d in x[1])}' for x in r if x[2] != 'PASS')[:900])
        for x in r:
            T.append([f, b.get(int(x[0][1]), '') if re.match(r'^r\d\.', x[0]) else '', x[0], x[2], ','.join(f'{d:+d}' for d in x[1]), x[3]])
            if x[2] == 'UNKNOWN' or a.v: print('   ', x)
    if a.tsv: Path(a.tsv).write_text('frame\ttype\telement\tverdict\tx_minus_go\trows per pin\n' + ''.join('\t'.join(map(str, t)) + '\n' for t in T))
    print(f'XGO_FRAME_CHECK frames {len(R)} pass {n["PASS"]} dates {n["DATES"]} fail {n["FAIL"]} unknown {n["UNKNOWN"]}')
    return 2 if not R else 0 if n['PASS'] + n['DATES'] == len(R) else 1


if __name__ == '__main__': sys.exit(main())
