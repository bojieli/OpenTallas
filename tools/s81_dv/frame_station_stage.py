#!/usr/bin/env python3
"""frame_station_stage.py -- TIMING-FUNDAMENTAL (12-03): "one more register stage on a failing feed-forward hop" as a
default-off output of the S81 frame generator (frame_band_plan.py --station-stage).

For each named column station instance (and its paired payload station <inst>__payload, which carries the BF x2 half of
the same column word) every FORWARD output (tools/s81_dv/station_depth.step(master, pin) exists: base xa / xb / cc,
payload o; the status output so is not forward) is re-timed at the source:  .P(OLD) -> .P(NEW) and one new relay
u_y_stg_<inst>_<P> drives OLD from NEW.  Nothing else reads NEW, so every reader of OLD -- the plan relays and any copy
the binder adds later -- gets exactly one more edge.  The relay master is the master of a relay that already reads OLD
(same width, same reset style), ck / rs are the station's own.

Exactness is not assumed.  The same relays are put into the flat landed-parent spec twin of the frame
(results/arch/s81_dv_1016/frame_l4_cluster/compiler/<M>_spec.json) and
  (1) every consumer input bit fed (through pass-through stations / the cfg7 sequencer) by the column FIFO is traced in
      base and twin: all such bits of one consumer must gain the SAME number of edges, every other bit none
      (a cut that misses xb, cc or the x2 payload moves x / go / cfg / x2 apart and is refused here);
  (2) the frame schedule is re-extracted (frame_schedule.py) and priced (frame_return_plan.inband_shift): x / go /
      cfg_v of every q pair must move by exactly the traced value, the go_tag lead unchanged.
The twin schedule is the record the compiler / bench reads (FRAME_SCHED); map.json carries the emission delta.

The emission is LINE STABLE (check_stable): the binder names unnamed glue cells ($src_<hash>, asbuilt.glue_source_names)
from their source line.column, and the die plan seats them by that name (relay_sites).  The option therefore adds no
line; the new wires and relay of a station go on the station's own line, directly in front of it, so every statement
that was not cut keeps its line and column.

  frame_band_plan.py --master col_h9 --from IN.sv --station-stage u_t0 --twin-dir results/... --out OUT.sv --map MAP.json
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'tools/s81'), str(ROOT / 'tools/s81_dv'),
                str(ROOT / 'tools/landed_parent')]
import station_depth as SD  # noqa: E402

COMPILER = ROOT / 'results/arch/s81_dv_1016/frame_l4_cluster/compiler'
PREFIX = 'u_y_stg_'
KNOWN_TOP = {'x', 'xo', 'ret', 'xk', 'xok', 'lk', 'cr', 'cr_s', 'rst_n', 'clk'}     # top ports of the flat twin
ELEMENTS = ('ot_v41_rom_elem_q_qxpq_w10', 'dsfd_bf_front_roots', 'dsfd_bf_front_static')
_PAREN = r'\((?:[^()]|\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))*\)'


class StageError(AssertionError):
    pass


def need(c, *what):
    if not c:
        raise StageError(' '.join(str(w) for w in what))


# ------------------------------------------------------------------------------------------------ module / instance text
def _blank_comments(s):
    """comments replaced by blanks of the same length (offsets stay valid)"""
    return re.sub(r'//[^\n]*|/\*.*?\*/', lambda m: re.sub(r'[^\n]', ' ', m.group(0)), s, flags=re.S)


def _match_paren(s, i):
    d = 0
    for j in range(i, len(s)):
        if s[j] == '(':
            d += 1
        elif s[j] == ')':
            d -= 1
            if not d:
                return j
    raise StageError('unbalanced parenthesis')


def modules(text):
    """[(name, start, end)] of every module in text"""
    c = _blank_comments(text)
    return [(m.group(1), m.start(), m.end()) for m in re.finditer(r'^module\s+(\w+)\b.*?^endmodule\b', c, re.S | re.M)]


def instances(body):
    """{inst: dict(master, start, open, close, conns {pin: (expr, a, b)})} of a module body (offsets into body)"""
    c = _blank_comments(body)
    out = {}
    for m in re.finditer(r'\b([A-Za-z_]\w*)\s+(?:#\s*' + _PAREN + r'\s*)?(u_\w+)\s*\(', c):
        if m.group(1) in ('module', 'wire', 'reg', 'logic', 'assign'):
            continue
        o = m.end() - 1
        e = _match_paren(c, o)
        conns, j = {}, o + 1
        while True:
            p = re.compile(r'\.(\w+)\s*\(').search(c, j, e)
            if not p:
                break
            po = p.end() - 1
            pe = _match_paren(c, po)
            conns[p.group(1)] = (body[po + 1:pe].strip(), po + 1, pe)
            j = pe + 1
        need(m.group(2) not in out, 'duplicate instance', m.group(2))
        out[m.group(2)] = dict(master=m.group(1), start=m.start(), open=o, close=e, conns=conns)
    return out


def bits_of(expr):
    return re.findall(r'\b[A-Za-z_]\w*(?:\[\d+\])?', expr)


def relay_width(master):
    m = re.match(r'dsfd_(?:dv)?rly_(\d+)_', master)
    return int(m.group(1)) if m else None


def forward_ports(master, conns):
    return [p for p in conns if SD.step(master, p) is not None]


def targets(ins, names, auto_companion=True):
    out = []
    for n in names:
        need(n in ins, 'no station instance', n)
        for t in [n] + ([n + '__payload'] if auto_companion and not n.endswith('__payload') else []):
            if t in ins and t not in out:
                out.append(t)
    return out


# ------------------------------------------------------------------------------------------------ the transform
def stage_module(body, stations, ports=None, allow_partial=False, next_net=None, comps=None):
    """one module body -> (new body, [edit records]).  ports / allow_partial: bench mutants only (an incomplete cut);
    the generator CLI never passes them."""
    ins = instances(body)
    need(ports is None or allow_partial, 'a port subset is an incomplete cut: refused')
    tg = targets(ins, stations, auto_companion=not allow_partial)
    if next_net is None:
        next_net = [max([int(x) for x in re.findall(r'\bn(\d+)\b', body)] or [0]) + 1]
    edits, adds, log = [], {}, []
    for t in tg:
        it = ins[t]
        mst, c = it['master'], it['conns']
        need(not t.startswith(PREFIX) and (PREFIX + t[2:] + '_') not in body, 'station already staged', t)
        fw = forward_ports(mst, c)
        need(fw, 'instance has no forward station output', t, mst)
        if ports is not None:
            fw = [p for p in fw if (t, p) in ports]
        need('ck' in c and 'rs' in c, 'station without ck / rs', t)
        eol = body.find('\n', it['close'])
        tail = _blank_comments(body)[it['close'] + 1:eol if eol >= 0 else len(body)]
        need(tail.strip() == ';', 'a statement follows the station on its line: its source column would move', t)
        for p in fw:
            expr, a, b = c[p]
            bits = bits_of(expr)
            need(bits and len(set(bits)) == len(bits) and re.fullmatch(r'\{[^{}]*\}|[A-Za-z_]\w*(\[\d+\])?', expr),
                 'unsupported output expression', t, p, expr[:80])
            if len(bits) == 1:
                d = re.search(r'\bwire\s+\[(\d+):0\]\s+%s\s*;' % re.escape(bits[0]), body)
                need(not d, 'vector-named station output is not supported', t, p, expr)
            w = len(bits)
            sinks = {}
            for n, o in ins.items():
                if n == t:
                    continue
                for q, (e, _, _) in o['conns'].items():
                    k = set(bits) & set(bits_of(e))
                    if k:
                        sinks[f'{n}.{q}'] = len(k)
            need(sinks, 'forward output without any instance sink', t, p)
            like = sorted(n for n, o in ins.items() if relay_width(o['master']) == w and 'i' in o['conns']
                          and bits_of(o['conns']['i'][0]) == bits)
            rname = PREFIX + t[2:] + '_' + p
            need(rname not in ins, 'relay name taken', rname)
            if like:
                rm, rparam = ins[like[0]]['master'], ''
            else:
                rm, rparam = 'ot_s81_rly', f' #(.W({w}), .RSREG(1))'
            new = [f'n{next_net[0] + k}' for k in range(w)]
            next_net[0] += w
            ne = new[0] if w == 1 and not expr.startswith('{') else '{' + ', '.join(new) + '}'
            edits.append((a, b, ne + '\n' * body[a:b].count('\n')))
            one = ' '.join(expr.split())
            adds.setdefault(t, []).append(
                f'/* station stage (frame_station_stage.py): {t}.{p} {w} b +1 edge at the source */ wire {", ".join(new)}; '
                f'{rm}{rparam} {rname} (.ck({" ".join(c["ck"][0].split())}), .rs({" ".join(c["rs"][0].split())}), '
                f'.i({ne}), .o({one})); ')
            log.append(dict(station=t, port=p, width=w, relay=rname, master=rm, master_of=like[0] if like else None,
                            sinks=dict(sorted(sinks.items())), ck=c['ck'][0], rs=c['rs'][0], new_first=new[0]))
    clog = []
    for el, pins in sorted((comps or {}).items()):        # control compensation: see compensation()
        if el not in ins:
            continue
        it = ins[el]
        c = it['conns']
        need('ck' in c and 'rs' in c, 'element without ck / rs', el)
        eol = body.find('\n', it['close'])
        need(_blank_comments(body)[it['close'] + 1:eol if eol >= 0 else len(body)].strip() == ';',
             'a statement follows the element on its line: its source column would move', el)
        for pin, k in sorted(pins.items()):
            expr, a, b = c[pin]
            bits = bits_of(expr)
            need(bits and len(set(bits)) == len(bits) and re.fullmatch(r'\{[^{}]*\}|[A-Za-z_]\w*(\[\d+\])?', expr),
                 'unsupported control expression', el, pin, expr[:80])
            for n, o in ins.items():
                for q, (e, _, _) in o['conns'].items():
                    if (n, q) != (el, pin) and set(bits) & set(bits_of(e)):
                        need(q in ('o', 'q') or q.startswith('o'), 'control net has a second reader', el, pin, n, q)
            w = len(bits)
            chain, src = [], ' '.join(expr.split())
            for j in range(k):
                new = [f'n{next_net[0] + m}' for m in range(w)]
                next_net[0] += w
                ne = '{' + ', '.join(new) + '}' if (w > 1 or expr.startswith('{')) else new[0]
                rname = f'{PREFIX}{el[2:]}_{pin}_c{j}'
                need(rname not in ins, 'relay name taken', rname)
                adds.setdefault(el, []).append(
                    f'/* station stage control comp (frame_station_stage.py): {el}.{pin} {w} b +1 edge */ wire {", ".join(new)}; '
                    f'ot_s81_rly #(.W({w}), .RSREG(1)) {rname} (.ck({" ".join(c["ck"][0].split())}), '
                    f'.rs({" ".join(c["rs"][0].split())}), .i({src}), .o({ne})); ')
                clog.append(dict(station=el, port=pin, width=w, relay=rname, master='ot_s81_rly', master_of=None, sinks={},
                                 ck=c['ck'][0], rs=c['rs'][0], new_first=new[0], comp=True))
                src = ne
            edits.append((a, b, src + '\n' * body[a:b].count('\n')))
    for t, chunks in adds.items():
        edits.append((ins[t]['start'], ins[t]['start'], ''.join(chunks)))
    old_body = body
    for a, b, s in sorted(edits, reverse=True):
        body = body[:a] + s + body[b:]
    check_cut(body, log)
    check_stable(old_body, body, log + clog)
    return body, log + clog


def check_stable(before, after, log):
    """source positions (the input of the binder's $src_ glue names) are unchanged: same number of lines, only station
    lines differ, and on such a line the text in front of the station is byte identical"""
    a, b = before.split('\n'), after.split('\n')
    need(len(a) == len(b), 'line count changed', len(a), len(b))
    ins = instances(before)
    first = {}
    for t in {r['station'] for r in log}:
        st = ins[t]['start']
        first[before.count('\n', 0, st)] = st - (before.rfind('\n', 0, st) + 1)
    spans = set()
    for t in {r['station'] for r in log}:
        spans |= set(range(before.count('\n', 0, ins[t]['start']), before.count('\n', 0, ins[t]['close']) + 1))
    for n, (x, y) in enumerate(zip(a, b)):
        if x == y:
            continue
        need(n in spans, 'a line outside the cut stations changed', n + 1)
        if n in first:
            need(x[:first[n]] == y[:first[n]], 'text in front of the station moved', n + 1)


def check_cut(body, log):
    """mechanical cut check on the emitted text: NEW is read / driven only by the station pin and the new relay; the old
    nets are no longer on the station pin and have exactly the new relay as that source; widths agree"""
    ins = instances(body)
    for r in log:
        st, rl = ins[r['station']], ins[r['relay']]
        new = bits_of(st['conns'][r['port']][0])
        old = bits_of(rl['conns']['o'][0])
        need(len(new) == len(old) == r['width'], 'width', r['relay'], len(new), len(old))
        need(bits_of(rl['conns']['i'][0]) == new, 'relay input is not the station pin', r['relay'])
        need(not (set(new) & set(old)), 'old net still on the station pin', r['relay'])
        users = {}
        for n, o in ins.items():
            for q, (e, _, _) in o['conns'].items():
                for b in set(bits_of(e)) & set(new):
                    users.setdefault(b, []).append(f'{n}.{q}')
        need(all(sorted(users.get(b, [])) == sorted([f"{r['station']}.{r['port']}", f"{r['relay']}.i"]) for b in new),
             'a sink would be left undelayed (reads the station pin net)', r['station'], r['port'])
        c = _blank_comments(body)
        for b in (new[0], new[-1]):
            need(len(re.findall(r'(?<![\w])%s(?![\w\[])' % re.escape(b), c)) == 3, 'new net used outside the cut', b)
        for n, o in ins.items():
            if n == r['relay']:
                continue
            for q, (e, _, _) in o['conns'].items():
                if set(bits_of(e)) & set(old):
                    need(f'{n}.{q}' in r['sinks'], 'unexpected new reader of the old net', n, q)
        for s in r['sinks']:
            n, q = s.split('.')
            need(set(bits_of(ins[n]['conns'][q][0])) & set(old), 'sink lost', s)


def add_header(text, note):
    """the generator note, without adding a line (check_stable): at the end of the first comment line, else at the end"""
    first, sep, rest = text.partition('\n')
    if first.startswith('//'):
        return f'{first} | {note}{sep}{rest}'
    return f'{text}// {note}\n'


def stage_sv(text, module_re, stations, ports=None, allow_partial=False, comps=None):
    """apply stage_module to every module of text whose name matches module_re and holds the stations"""
    nxt = [max([int(x) for x in re.findall(r'\bn(\d+)\b', text)] or [0]) + 1]
    out, log, done = text, [], []
    for name, a, b in reversed(modules(text)):
        if not re.fullmatch(module_re, name):
            continue
        body = text[a:b]
        ins = instances(body)
        have = [s for s in stations if s in ins]
        if not have:
            continue
        need(have == list(stations), 'module holds only part of the named stations', name, have)
        nb, lg = stage_module(body, stations, ports, allow_partial, nxt, comps)
        out = out[:a] + nb + out[b:]
        log = [dict(module=name, **r) for r in lg] + log
        done.append(name)
    need(done, 'no module matching', module_re, 'holds', stations)
    return out, log


# ------------------------------------------------------------------------------------------------ exactness on the netlist
def column_paths(spec_path):
    """{(consumer inst, pin, bit): (terminal, register edges)} of every input bit of every non-pass-through instance of a
    landed-parent spec netlist, walked back through the pass-through stations (station_depth) and, once, through a cfg7
    sequencer (its outputs are timed by its lc input); and the module of each consumer"""
    import lp
    spec = lp.load(str(spec_path))
    p = lp.Parent(spec)
    p.plan()
    kids = {i['inst']: i for i in p.insts}

    net_re = r'\b(?:sk_n\d+_\d+|n\d+|ga_e\d+_\w+)\b'      # ga_e<k>_{cfg,go,f_prog}<j>_<b>: the BF fronts' own sequencer nets

    def bits(ex):
        return re.findall(net_re, ex)
    for i in p.insts:                  # a net spelled in a way the trace does not know would silently be "not column fed"
        for pin, ex in i['conns'].items():
            rest = [t for t in re.findall(r"(?<![\w'])[A-Za-z_]\w*", ex)
                    if not re.fullmatch(net_re.replace(r'\b', ''), t) and t not in KNOWN_TOP]
            need(not rest, 'unknown net spelling in the flat twin (the trace would skip it)', i['inst'], pin, rest[:3])
    drv = {}
    for i in p.insts:
        for pin, ex in i['conns'].items():
            if p.cports[i['module']][pin] == 'out':
                for k, net in enumerate(bits(ex)):
                    need(net not in drv, 'multiple drivers', net)
                    drv[net] = (i['inst'], pin, k)
    memo = {}

    def back(net, reader, seq):
        key = (net, reader, seq)
        if key in memo:
            return memo[key]
        if net not in drv:
            r = ('top:' + net, 0)
        else:
            i, pin, k = drv[net]
            m = kids[i]['module']
            cross = p.A if p.region[i] != p.region[reader] else 0
            st = SD.step(m, pin)
            if m.startswith('ot_s81_cfg7_seq') and not seq:
                up = {back(b, i, True) for b in bits(kids[i]['conns']['lc'])}
                need(len(up) == 1, 'sequencer lc is not one aligned word', i, up)
                t, e = up.pop()
                r = (t, e + cross)
            elif st:
                t, e = back(bits(kids[i]['conns'][st[0]])[k], i, seq)
                r = (t, e + st[1] + cross)
            else:
                r = (i + '.' + pin, cross)
        memo[key] = r
        return r
    sys.setrecursionlimit(10000)
    skip = set(spec['reset_pins']) | set(spec['clock_pins'])
    out, mods = {}, {}
    for i in p.insts:
        if all(SD.step(i['module'], q) is None for q in i['conns'] if p.cports[i['module']][q] == 'out'):
            mods[i['inst']] = i['module']
            for pin, ex in i['conns'].items():
                if p.cports[i['module']][pin] != 'out' and pin not in skip:      # reset / clock pins are not data
                    for k, b in enumerate(bits(ex)):
                        out[(i['inst'], pin, k)] = back(b, i['inst'], False)
    return out, mods


def check_delta(base, twin, mods, source='u_cf.'):
    """{consumer: added edges}.  Refused unless every bit keeps its source, every column-fed bit of a consumer gains the
    same number of edges, every other bit none, and every element has column-fed bits"""
    need(set(base) == set(twin), 'consumer pin set changed')
    col, oth = {}, []
    for k, (t, e) in base.items():
        t2, e2 = twin[k]
        need(t == t2, 'source of a consumer bit changed', k, t, t2)
        if t.startswith(source):
            col.setdefault(k[0], {}).setdefault(e2 - e, []).append(k[1])
        elif e2 != e:
            oth.append((k, e2 - e))
    need(not oth, 'a bit not fed by the column FIFO moved', oth[:4])
    bad = {i: {d: sorted(set(v)) for d, v in m.items()} for i, m in col.items() if len(m) != 1}
    need(not bad, 'x / go / cfg / x2 of a consumer moved by different amounts (incomplete cut):',
         dict(sorted(bad.items())[:4]))
    d = {i: next(iter(m)) for i, m in col.items()}
    for i, m in mods.items():
        if m in ELEMENTS:
            need(i in d, 'element without a column-fed input', i)
    need(all(v >= 0 for v in d.values()) and any(d.values()), 'no consumer moved', d)
    return d


CONTROL_PINS = ('cfg', 'go', 'f_prog', 'cfg_a', 'cfg_d', 'cfg_v', 'go_tag')


def compensation(master, stations, twin_dir):
    """{element: {control pin: edges}}: the traced extra edges of an element's configuration / go / programme inputs (they come
    from its own sequencer, timed by the column word, and are not cut by the station stage) against its data inputs
    (x / xb, behind the cut stations).  A BF front behind u_t6 -> u_t7 -> u_t8 gets +3 on data and only +2 on cfg: the missing edge
    is added at the element's control pins, so every input of every element moves by the same number of edges."""
    spec_p = COMPILER / f'{master}_spec.json'
    r = twin(master, stations, twin_dir, check=False)
    base, mods = column_paths(spec_p)
    new, _ = column_paths(ROOT / r['spec'])
    per = {}
    for (inst, pin, _), (t, e) in base.items():
        if t.startswith('u_cf.'):
            per.setdefault(inst, {}).setdefault(pin, set()).add(new[(inst, pin, _)][1] - e)
    comps = {}
    for inst, pins in per.items():
        need(all(len(v) == 1 for v in pins.values()), 'one pin of an element moved by different amounts', inst)
        d = {p: next(iter(v)) for p, v in pins.items()}
        top = max(d.values())
        low = {p: top - v for p, v in d.items() if v < top}
        need(all(p in CONTROL_PINS for p in low), 'a non-control pin is behind the data inputs of its element', inst,
             sorted(low))
        if low:
            comps[inst] = low
    return comps


def twin(master, stations, twin_dir, ports=None, allow_partial=False, check=True, comps=None):
    """flat landed-parent twin of the frame with the same stage: source + spec + schedule under twin_dir (inside the
    repository), traced (check_delta) and priced (inband_shift).  check=False: bench mutants (write only)."""
    od = Path(twin_dir)
    od = (od if od.is_absolute() else ROOT / od).resolve()
    need(od.is_relative_to(ROOT), 'twin dir must be inside the repository', od)
    od.mkdir(parents=True, exist_ok=True)
    spec_p = COMPILER / f'{master}_spec.json'
    spec = json.loads(spec_p.read_text())
    src, = spec['sources']
    text, log = stage_sv((ROOT / src).read_text(), re.escape(spec['top']), stations, ports, allow_partial, comps)
    sv = od / f'{spec["top"]}_stg.sv'
    sv.write_text(add_header(text, f'GENERATED by tools/s81_dv/frame_station_stage.py (--station-stage '
                                   f'{",".join(stations)}) from {src}'))
    s2 = dict(spec, sources=[str(sv.relative_to(ROOT))])
    if 'rtl/dsrom_sys/s81_glue/ot_s81_rly.sv' not in s2['child_sources']:
        s2['child_sources'] = s2['child_sources'] + ['rtl/dsrom_sys/s81_glue/ot_s81_rly.sv']
    regs = []
    for r in spec['regions']:
        add = [x['relay'] for x in log if x['station'] in r['insts']]
        regs.append(dict(r, insts=list(r['insts']) + add))
    s2['regions'] = regs
    sp = od / f'{master}_stg_spec.json'
    sp.write_text(json.dumps(s2, indent=1) + '\n')
    res = dict(flat_source=str(sv.relative_to(ROOT)), spec=str(sp.relative_to(ROOT)), edits=log)
    if not check:
        return res
    base, mods = column_paths(spec_p)
    new, mods2 = column_paths(sp)
    need({k: v for k, v in mods2.items() if not k.startswith(PREFIX)} == mods, 'consumer set changed')
    d = check_delta(base, new, mods)
    import frame_schedule as FS
    import frame_return_plan as RP
    s0 = FS.extract(spec_p)                    # the unstaged frame on the SAME RTL (the committed record may be stale)
    cm = json.loads((COMPILER / f'{master}_schedule.json').read_text())
    stale = sorted(f for f, h in cm['source_sha256'].items() if s0['source_sha256'].get(f) != h)
    need(all(s0[k] == cm[k] for k in ('station_inputs', 'topology', 'station_depth')),
         'the committed frame schedule differs from a fresh extraction in more than source hashes')
    bsch = od / f'{master}_base_schedule.json'
    bsch.write_text(json.dumps(s0, indent=1) + '\n')
    s1 = FS.extract(sp)
    sch = od / f'{master}_schedule.json'
    sch.write_text(json.dumps(s1, indent=1) + '\n')
    a0, a1 = RP.schedule_paths(s0), RP.schedule_paths(s1)
    want = {}
    for pair in a0:
        k = d.get(f'u_e{pair}', 0)
        want[pair] = k
        got = {q: a1[pair][q] - a0[pair][q] for q in ('x', 'go', 'cfg_v', 'go_tag') if a0[pair][q] is not None}
        need(set(got.values()) == {k}, 'twin schedule does not move pair', pair, 'by', k, got)
    p0, p1 = RP.inband_shift(master, s0), RP.inband_shift(master, s1)
    need({k: p1[k] - p0[k] for k in p0} == want, 'priced in-band shift differs from the traced delta', p0, p1, want)
    need(s1['topology'] == s0['topology'], 'return topology changed')
    el = {i[2:]: d[i] for i, m in mods.items() if m in ELEMENTS}
    res.update(schedule=str(sch.relative_to(ROOT)), base_schedule=str(bsch.relative_to(ROOT)),
               committed_schedule_stale_hashes=stale, element_added_edges=dict(sorted(el.items(), key=lambda kv: int(kv[0][1:]))),
               consumer_added_edges={i: v for i, v in sorted(d.items()) if v},
               pair_off={str(k): v for k, v in sorted(want.items())},
               traced_input_bits=len(base))
    return res


def run(master, from_sv, stations, twin_dir, out, map_out):
    """the generator option: re-time the plan contents file and record the schedule shift (refuses unless exact)"""
    text = Path(from_sv).read_text()
    comps = compensation(master, stations, Path(twin_dir) / 'pre')
    new, log = stage_sv(text, rf'{master}_l4_lp_r\d\w*', stations, comps=comps)
    res = twin(master, stations, twin_dir, comps=comps)

    def sig(lg):
        return sorted({(r['station'], r['port'], r['width'], r['master']) for r in lg})
    need(sig(log) == sig(res['edits']), 'plan contents and flat twin were cut differently', sig(log), sig(res['edits']))
    rel = Path(from_sv).resolve()
    rel = rel.relative_to(ROOT) if rel.is_relative_to(ROOT) else Path(from_sv)
    Path(out).write_text(add_header(new, f'GENERATED by tools/s81_dv/frame_band_plan.py --station-stage '
                                    f'{",".join(stations)} --from {rel}: one relay stage on every forward output of the '
                                    'named column station(s).'))
    el = res['element_added_edges']
    m = dict(schema='opentallas.s81.station_stage.v1', source=str(rel), station_stage=list(stations),
             plan_edits=[{k: v for k, v in r.items() if k != 'new_first'} for r in log], control_comp=comps,
             flop_bits=sum(r['width'] for r in log if r['module'] == log[0]['module'] and not r.get('comp')),
             emission_delta={master: dict(elements=el, pair_off=res['pair_off'], schedule=res['schedule'],
                                          note='every listed element emits `added` edges later; compile / bench with '
                                               'this frame schedule (FRAME_SCHED)')},
             twin={k: v for k, v in res.items() if k != 'edits'})
    Path(map_out).write_text(json.dumps(m, indent=1) + '\n')
    return m


# ------------------------------------------------------------------------------------------------ bench pieces
def lockstep_tb(master, base_sv, deltas):
    """(tb text, renamed base twin text): the plan-contents bench twin under test (module <M>_l4_lp as `dut`) against the
    unmodified one (renamed <M>_l4_lp*_base) on the same random x stream.  Every pin of every element (q and BF) must
    equal the reference `deltas[element]` edges later, ret likewise (one common delta), xo not delayed.  Prints
    STAGE_LOCKSTEP PASS only if there is no mismatch and every element's pins and ret toggled."""
    top = f'{master}_l4_lp'
    text = Path(base_sv).read_text()
    names = [n for n, _, _ in modules(text)]
    ref = text
    for n in sorted(names, key=len, reverse=True):
        ref = re.sub(r'\b%s\b' % n, n + '_base', ref)
    pins = []
    for n, a, b in modules(text):
        m = re.fullmatch(rf'{top}_(r\d)', n)
        if not m:
            continue
        for inst, o in instances(text[a:b]).items():
            if o['master'] in ELEMENTS:
                need(inst[2:] in deltas, 'element without a recorded delta', inst)
                ps = [p for p in o['conns'] if p not in ('clk', 'ck', 'rst_n', 'rst', 'rs', 'io_clk', 'io_n', 'io_w',
                                                         'io_e') and o['conns'][p][0]]
                pins += [(m.group(1), inst, p, deltas[inst[2:]]) for p in ps]
    need(len({i for _, i, _, _ in pins}) == len(deltas), 'element set differs from the delta record')
    common = set(deltas.values())
    need(len(common) == 1, 'ret comparison needs one common delta', deltas)
    L = ['// GENERATED by tools/s81_dv/frame_station_stage.py lockstep_tb', '`timescale 1ns/1ps', '`ifndef LK',
         '`define LK 2', '`endif', 'module tb_s81_station_stage;', '    reg clk = 0; always #0.5 clk = ~clk;',
         '    reg rst_n = 0; reg [1103:0] x = 0;', '    wire [1103:0] xo, rxo; wire [3:0] xok, rxok; wire [69:0] ret, rret;']
    for nm, mod, a, b, c in (('dut', top, 'xo', 'xok', 'ret'), ('ref0', top + '_base', 'rxo', 'rxok', 'rret')):
        L.append(f'    {mod} #(.INSTANCE("f"), .MUT(0)) {nm} (.ck_r0(clk), .ck_r1(clk), .ck_r2(clk), .rst_n(rst_n), .x(x), '
                 f".xk({{4{{clk}}}}), .lk({{4{{3'd`LK}}}}), .xo({a}), .xok({b}), .ret({c}));")
    L += ['    integer edges = 0, bad = 0, i, N = 1500, T0 = 24;', '    initial void\'($value$plusargs("HOP_N=%d", N));']
    sig = [(f'{b}_{i}_{p}', f'dut.{b.replace("r", "u_r", 1)}.{i}.{p}', f'ref0.{b.replace("r", "u_r", 1)}.{i}.{p}', d)
           for b, i, p, d in pins] + [('ret', 'ret[68:0]', 'rret[68:0]', next(iter(common))),
                                      # ret[69] = station status bit 1 OR the column FIFO's own lane fault (dsfd_cfifo_crs4
                                      # rr[67] = sti[1] | flt): the fault is made at the FIFO, in front of the stage, so
                                      # under random (faulting) words it rises on the SAME edge.  ret[68] = sti[0] and
                                      # the return word ret[67:0] are behind the stage and move by the delta.
                                      ('retflt', 'ret[69]', 'rret[69]', 0), ('xo', 'xo', 'rxo', 0)]
    for k, dp, rp, d in sig:
        L.append(f'    logic [$bits({rp})-1:0] h_{k} [0:{max(d, 1) - 1}]; logic [$bits({rp})-1:0] p_{k};')
        L.append(f'    integer m_{k} = 0, t_{k} = 0;')
    L.append('    always @(negedge clk) if (rst_n) begin')
    for k, dp, rp, d in sig:
        want = f'h_{k}[{d - 1}]' if d else rp
        L.append(f'        if (edges >= T0 && {dp} !== {want}) begin m_{k} = m_{k} + 1; bad = bad + 1; '
                 f'if (m_{k} == 1) $display("STAGE_MISMATCH {k} first at edge %0d", edges); end')
        L.append(f'        if (edges >= T0 && {rp} !== p_{k}) t_{k} = t_{k} + 1; p_{k} = {rp};')
        L.append(f'        for (i = {max(d, 1) - 1}; i > 0; i = i - 1) h_{k}[i] = h_{k}[i - 1];')
        L.append(f'        h_{k}[0] = {rp};')
    L += ['        if (edges >= T0 && ret[69:68] !== ps_dut) $display("RETSTAT dut edge %0d %b", edges, ret[69:68]);',
          '        if (edges >= T0 && rret[69:68] !== ps_ref) $display("RETSTAT ref edge %0d %b", edges, rret[69:68]);',
          '        ps_dut = ret[69:68]; ps_ref = rret[69:68];']
    L += ['        edges = edges + 1;', '    end', '    reg [1:0] ps_dut = 0, ps_ref = 0;',
          '    integer w;',
          '    always @(posedge clk)       // random column words after the reset forest has settled, zero before and at the end',
          '        if (rst_n && edges > 80 && edges < N - 80) begin',
          '            for (w = 0; w < 34; w = w + 1) x[32*w +: 32] <= $urandom;',
          '            x[1103:1088] <= $urandom;',
          '        end else x <= 0;',
          '    integer quiet;',
          '    initial begin', '        #5.2 rst_n = 1;', '        wait (edges >= N);', '        quiet = 0;']
    for b in sorted({i for _, i, _, _ in pins}, key=lambda s: int(s[3:])):
        ks = [f't_{bb}_{i}_{p}' for bb, i, p, _ in pins if i == b]
        L.append(f'        $display("STAGE_ACT {b} pin_toggles %0d", {" + ".join(ks)});')
        L.append(f'        if ({" + ".join(ks)} == 0) quiet = quiet + 1;')
    for bb, i, p, _ in pins:
        if p in ('x0', 'x1', 'xb_data', 'xb_meta', 'go', 'xs_q0'):
            L.append(f'        $display("STAGE_PIN {i}.{p} toggles %0d mismatches %0d", t_{bb}_{i}_{p}, m_{bb}_{i}_{p});')
            if p in ('x0', 'xb_data', 'xb_meta'):
                L.append(f'        if (t_{bb}_{i}_{p} == 0) quiet = quiet + 1;')
    L.append('        $display("STAGE_PIN ret[68:0] (shifted) toggles %0d mismatches %0d", t_ret, m_ret);')
    L.append('        $display("STAGE_PIN ret[69] (column FIFO fault, compared unshifted) toggles %0d mismatches %0d", '
             't_retflt, m_retflt);')
    L.append(f'        $display("STAGE_LOCKSTEP %s edges=%0d compared_pins={len(sig)} mismatch_samples=%0d quiet=%0d", '
             '(bad == 0 && quiet == 0) ? "PASS" : "FAIL", edges, bad, quiet);')
    L += ['        $finish;', '    end', 'endmodule']
    return '\n'.join(x for x in L if x) + '\n', ref


def main(argv=None):
    """bench helpers:  mutant (an incomplete cut, never reachable from the generator) / lockstep (tb + renamed base)"""
    import argparse
    ap = argparse.ArgumentParser(description=main.__doc__)
    sub = ap.add_subparsers(dest='cmd', required=True)
    m = sub.add_parser('mutant')
    m.add_argument('--master', default='col_h9'); m.add_argument('--from', dest='src', required=True)
    m.add_argument('--ports', required=True, help='inst.port,...'); m.add_argument('--out', required=True)
    l = sub.add_parser('lockstep')
    l.add_argument('--master', default='col_h9'); l.add_argument('--base', required=True)
    l.add_argument('--map', required=True); l.add_argument('--out-tb', required=True); l.add_argument('--out-base', required=True)
    a = ap.parse_args(argv)
    if a.cmd == 'mutant':
        ports = {tuple(q.split('.')) for q in a.ports.split(',')}
        st = sorted({q[0].replace('__payload', '') for q in ports})
        all_st = sorted({q[0] for q in ports} | set(st))
        new, log = stage_sv(Path(a.src).read_text(), rf'{a.master}_l4_lp_r\d\w*', all_st, ports, allow_partial=True)
        Path(a.out).write_text('// MUTANT (incomplete station stage) -- bench only\n' + new)
        print('MUTANT', sorted({(r['station'], r['port']) for r in log}))
    else:
        d = json.loads(Path(a.map).read_text())['emission_delta'][a.master]['elements']
        tb, ref = lockstep_tb(a.master, a.base, d)
        Path(a.out_tb).write_text(tb)
        Path(a.out_base).write_text(ref)
        print('lockstep tb', a.out_tb)


if __name__ == '__main__':
    main()
