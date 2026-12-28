"""capture_delay.py -- capture_extra_edges of a bound die, read from the bind's emitted slice wrappers (XS4-COMPILE 12-28).

The programme dates the ops behind a capture by these edges.  Per slice: the cap master's own edges over ot_s81sl_capc2, plus the
ot_dp_dly depth on the return data (rt into u_cap), on the capture config (router to u_cap, single cell or relay_depth chain) and on
the capture writes (u_cap to the leaf buses or a leaf-down lane station).  The number is rt + master + config + writes: the writes end
after rt + master + writes; the config delay is added on top as margin, an upper bound for read-after-write (whether any date is a
not-later-than bound, and the config command's own date, are NOT covered here).  One programme drives the die: the largest slice
counts.  Every wire on these paths is followed to a known start (router config pin, return-lane pad) or end (leaf-down lane
station); any other cell or statement on the way is refused.
The return-lane pads (u_lpad_ret_*) model the lane itself, which the compiler dates by lane length, so they are not capture
edges; their depth is recorded (rt_pad_edges).
Master edges: XS4-DATES, iverilog, lane 0 FP32, word to leaf write capc2 / capc2_w3 48, capc5r / _w3 / _e6 54.
"""
import re
from pathlib import Path

MASTER_EDGES = {'capc2': 0, 'capc2_w3': 0, 'capc5r': 6, 'capc5r_w3': 6, 'capc5r_e6': 6}
LONGEST_SEEN = 14                    # XS4-DATES, 10 of 16 slices; only a diagnostic bind with unknown slices uses it
DELAYS = ('ot_dp_dly', 'ot_dp_dly_keep')
CFG = ('cfg_v', 'cfg_d')
CW = tuple(f'cw_{s}_{k}' for s in 'sn' for k in 'vad')
IDENT = re.compile(r"(?<![\w.'$])[A-Za-z_]\w*")
INST = re.compile(r'^(\w+)\s*(#\s*\((?:[^()]|\([^()]*\))*\))?\s*([A-Za-z_]\w*)\s*\((.*)\)$', re.S)
DECL = re.compile(r'^(?:wire|logic|reg|input|output|inout)\b')
KEYWORDS = {'assign', 'always', 'wire', 'logic', 'reg', 'input', 'output', 'inout', 'module', 'initial', 'if', 'for'}


def _ids(expr):
    return IDENT.findall(expr)


def _ports(text):
    # .name(expr) pairs with balanced parentheses; None if anything else stands between them
    out, i, n = {}, 0, len(text)
    while i < n:
        m = re.compile(r'\s*\.(\w+)\s*\(').match(text, i)
        if not m:
            return None
        depth, j = 1, m.end()
        while j < n and depth:
            depth += {'(': 1, ')': -1}.get(text[j], 0)
            j += 1
        if depth:
            return None
        out[m.group(1)] = text[m.end():j - 1].strip()
        k = re.compile(r'\s*(,|$)').match(text, j)
        if not k:
            return None
        i = k.end()
    return out


class Net:
    # one wrapper file as statements, indexed by the identifiers each one names
    def __init__(self, text):
        text = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
        text = re.sub(r'//[^\n]*', '', text)
        self.st, self.uses = [], {}
        for raw in text.split(';'):
            s = re.sub(r'^(\s*(endmodule|endgenerate|generate|end)\b)+', '', raw.strip()).strip()
            if not s or s.startswith('module'):
                continue
            st = dict(text=s, kind='other', ids=set(_ids(s)))
            if s.startswith('assign') or (DECL.match(s) and '=' in s):
                lhs, _, rhs = s.partition('=')
                lhs = re.sub(r'\[[^\]]*\]', '', re.sub(r'^\s*(assign|wire|logic|reg)\b', '', lhs))
                st.update(kind='assign', lhs=set(_ids(lhs)), rhs=set(_ids(rhs)))
            elif DECL.match(s):
                st['kind'] = 'decl'
            else:
                m = INST.match(s)
                if m and m.group(1) not in KEYWORDS:
                    ports = _ports(m.group(4))
                    if ports is not None:
                        st.update(kind='inst', cell=m.group(1), params=m.group(2) or '', name=m.group(3), ports=ports)
            self.st.append(st)
            for w in st['ids']:
                self.uses.setdefault(w, []).append(st)


def _depth(st, where):
    m = re.search(r'\.D\s*\(\s*(\d+)\s*\)', st['params'])
    if not m:
        raise ValueError(f'capture delay: {where}: delay cell {st["name"]} without a literal .D')
    return int(m.group(1))


def _one(values, what):
    if len(set(values)) != 1:
        raise ValueError(f'capture delay: {what}: depths differ {sorted(set(values))}')
    return values[0]


def _drivers(net, w):
    # statements known to drive w, and statements that might (anything that is not a known reader)
    found = []
    for st in net.uses.get(w, []):
        if st['kind'] == 'assign' and w in st['lhs']:
            found.append(st)
        elif st['kind'] == 'inst' and st['cell'] in DELAYS and w in _ids(st['ports'].get('q', '')):
            found.append(st)
        elif st['kind'] == 'other' and re.search(r'\b' + w + r'\b\s*(\[[^\]]*\]\s*)?<?=(?!=)', st['text']):
            found.append(st)
    return found


def _back(net, w, start, where, seen=()):
    # (capture edges, lane pad edges) from a known start up to wire w
    if w in seen:
        raise ValueError(f'capture delay: {where}: loop at {w}')
    drv = _drivers(net, w)
    if not drv:
        if start == 'cfg' and any(st['kind'] == 'inst' and re.fullmatch(r'ot_s81sl_xr\w*', st['cell'])
                                  and any(w in _ids(st['ports'].get(p, '')) for p in CFG) for st in net.uses.get(w, [])):
            return 0, 0
        raise ValueError(f'capture delay: {where}: {w} is driven by no known cell')
    if len(drv) != 1 or drv[0]['kind'] == 'other':
        raise ValueError(f'capture delay: {where}: {w} has an unknown or second driver')
    st = drv[0]
    if st['kind'] == 'assign':
        add, srcs = 0, st['rhs']
    else:
        d = _depth(st, where)
        if start == 'rt' and re.fullmatch(r'u_lpad_ret_i\d+', st['name']):
            return 0, d
        add, srcs = d, set(_ids(st['ports'].get('d', '')))
        if not srcs:
            raise ValueError(f'capture delay: {where}: delay cell {st["name"]} has no input wire')
    got = [_back(net, x, start, where, seen + (w,)) for x in sorted(srcs)]
    if not got:                                       # assign of a constant
        return add, 0
    return add + _one([g[0] for g in got], f'{where} at {w}'), max(g[1] for g in got)


def _forward(net, w, cap, where, seen=()):
    # edges from wire w to the leaf-down lane stations; every reader of w must be known
    if w in seen:
        raise ValueError(f'capture delay: {where}: loop at {w}')
    ends = []
    drivers = _drivers(net, w)
    for st in net.uses.get(w, []):
        if st is cap or st['kind'] == 'decl' or st in drivers:
            continue
        if st['kind'] == 'assign' and w in st['rhs']:
            ends += [_forward(net, x, cap, where, seen + (w,)) for x in sorted(st['lhs'])]
        elif st['kind'] == 'inst' and st['cell'] in DELAYS and w in _ids(st['ports'].get('d', '')):
            d = _depth(st, where)
            ends += [d + _forward(net, x, cap, where, seen + (w,)) for x in _ids(st['ports'].get('q', ''))]
        elif st['kind'] == 'inst' and st['cell'] == 'ot_dp_st' and st['name'].startswith('u_ist_leafdn_') \
                and w in _ids(st['ports'].get('d', '')):
            ends.append(0)
        else:
            raise ValueError(f'capture delay: {where}: {w} goes into an unknown cell or statement')
    if not ends:
        raise ValueError(f'capture delay: {where}: {w} reaches no lane station')
    return _one(ends, f'{where} after {w}')


def caps(net):
    # (master, prefix, statement) of every cap instance
    out = []
    for st in net.st:
        if st['kind'] == 'inst':
            m, p = re.fullmatch(r'ot_s81sl_(capc\w+)', st['cell']), re.fullmatch(r'u_(\w+?)_u_cap', st['name'])
            if m and p:
                out.append((m.group(1), p.group(1), st))
    return out


def slice_edges(net, master, prefix, cap):
    # (master, data, config, write, lane pad) edges of one cap instance
    if master not in MASTER_EDGES:
        raise ValueError(f'capture delay: {prefix}: cap master ot_s81sl_{master} has no measured edges')

    def expr(port):
        if port not in cap['ports']:
            raise ValueError(f'capture delay: {prefix}: no port {port}')
        return cap['ports'][port]

    def wire(port):
        m = re.fullmatch(r'(\w+)\s*(?:\[[\d:]+\])?', expr(port))
        if not m:
            raise ValueError(f'capture delay: {prefix}: port {port} is not one wire')
        return m.group(1)
    rt = [_back(net, x, 'rt', f'{prefix} {port}') for port in ('rt_w', 'rt_e') for x in _ids(expr(port))]
    cfg = [_back(net, wire(port), 'cfg', f'{prefix} {port}')[0] for port in CFG]
    cw = [_forward(net, wire(port), cap, f'{prefix} {port}') for port in CW]
    return (MASTER_EDGES[master], max((r[0] for r in rt), default=0), _one(cfg, f'{prefix} config'),
            _one(cw, f'{prefix} writes'), max((r[1] for r in rt), default=0))


def derive(slices, bound_rtl):
    # slices: die slice instance names -> (edges, {slice: record}); every slice needs exactly one recognised cap
    found = {}
    for f in sorted(Path(bound_rtl).glob('*.sv')):
        net = Net(f.read_text())
        for master, prefix, cap in caps(net):
            for s in slices:
                if re.fullmatch(re.escape(s) + r'(_u_(lp|sl|slice))?', prefix):
                    if s in found:
                        raise ValueError(f'capture delay: {s}: two cap instances ({found[s]["file"]}, {f.name})')
                    m, rt, c, w, pad = slice_edges(net, master, prefix, cap)
                    found[s] = dict(file=f.name, master=f'ot_s81sl_{master}', master_edges=m, rt_edges=rt, rt_pad_edges=pad,
                                    cfg_edges=c, cw_edges=w, write_edges=rt + m + w, edges=rt + m + c + w)
    missing = sorted(set(slices) - set(found))
    if missing or not found:
        raise ValueError(f'capture delay unknown: no cap instance in {bound_rtl} for {len(missing)} of {len(set(slices))} slices: '
                         + ', '.join(missing))
    return max(r['edges'] for r in found.values()), found


def for_compile(slices, bound_rtl, env, diagnostic=False):
    # the compiler's number for a bound die; OT_S81_CAP5_C (env) does not set it.  A diagnostic bind with unknown slices
    # takes the longest form seen, only when the env asks for the capture dates at all
    try:
        if bound_rtl is None:
            raise ValueError('capture delay unknown: the bind names no netlist / slice wrappers')
        edges, rec = derive(slices, bound_rtl)
    except ValueError as e:
        if diagnostic and env == '1':
            return LONGEST_SEEN, dict(source='longest form seen, diagnostic bind, NOT derived', not_derived=str(e))
        raise
    return edges, dict(source='bound netlist', OT_S81_CAP5_C_ignored=env, slices=rec)
