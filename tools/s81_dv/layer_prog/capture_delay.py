"""capture_delay.py -- capture_extra_edges of a bound die, read from the bind's emitted slice wrappers (XS4-COMPILE 12-28).

The programme dates the ops behind a capture by these edges.  Per slice: the cap master's own edges over ot_s81sl_capc2, plus the
ot_dp_dly depth on the return data (rt into u_cap), on the capture config (router to u_cap, single cell or relay_depth chain) and on
the capture writes (u_cap to the leaf buses or a leaf-down lane station).  The number is rt + master + config + writes: the writes end
after rt + master + writes; the config delay is added on top as margin, an upper bound for read-after-write (whether any date is a
not-later-than bound, and the config command's own date, are NOT covered here).  One programme drives the die: the largest slice
counts.  Anything not recognised is refused.
Master edges: XS4-DATES, iverilog, lane 0 FP32, word to leaf write capc2 / capc2_w3 48, capc5r / _w3 / _e6 54.
"""
import re
from pathlib import Path

MASTER_EDGES = {'capc2': 0, 'capc2_w3': 0, 'capc5r': 6, 'capc5r_w3': 6, 'capc5r_e6': 6}
LONGEST_SEEN = 14                    # XS4-DATES, 10 of 16 slices; only a diagnostic bind with unknown slices uses it
PAR = r'(?:#\s*\((?:[^()]|\([^()]*\))*\))?'
CAP = re.compile(r'^\s*ot_s81sl_(capc\w+)\s*' + PAR + r'\s*u_(\w+?)_u_cap\s*\((.*?)\);', re.M | re.S)
DLY = re.compile(r'^\s*ot_dp_dly\s*#\(\.W\(\d+\),\s*\.D\((\d+)\)\)\s*\w+\s*\(\.clk\(\w+\),\s*\.d\((\w+)(?:\[[\d:]+\])?\),'
                 r'\s*\.q\((\w+)\)\);', re.M)
CFG = ('cfg_v', 'cfg_d')
CW = tuple(f'cw_{s}_{k}' for s in 'sn' for k in 'vad')


def _expr(body, port, where):
    m = re.search(r'\.' + port + r'\s*\((.*?)\)\s*(?:,\s*(?://[^\n]*)?\s*\.|\s*$)', body, re.S)
    if not m:
        raise ValueError(f'capture delay: {where}: no port {port}')
    return m.group(1).strip()


def _wire(body, port, where):
    m = re.fullmatch(r'(\w+)\s*(?:\[[\d:]+\])?', _expr(body, port, where))
    if not m:
        raise ValueError(f'capture delay: {where}: port {port} is not one wire')
    return m.group(1)


def _one(values, what):
    if len(set(values)) != 1:
        raise ValueError(f'capture delay: {what}: depths differ {sorted(set(values))}')
    return values[0]


def _back(w, by_q, where):
    # follow delay cells from a cap input back to their source
    edges, seen = 0, set()
    while w in by_q:
        if len(by_q[w]) != 1 or w in seen:
            raise ValueError(f'capture delay: {where}: two drivers or a loop at {w}')
        seen.add(w)
        d, w = by_q[w][0]
        edges += d
    return edges, w


def _forward(w, by_d, lines, where):
    # follow a capture write wire to the assigns / leaf-down lane stations that take it
    edges, seen = 0, set()
    while True:
        rest = [ln for ln in lines.get(w, []) if not re.match(r'\s*(wire\b|\.\w+\s*\()', ln)
                and not re.search(r'\.q\(' + w + r'\)', ln)]                  # not the cell that drives it
        if w in by_d:
            if len(by_d[w]) != 1 or len(rest) != 1 or w in seen:
                raise ValueError(f'capture delay: {where}: {w} has a second consumer')
            seen.add(w)
            d, w = by_d[w][0]
            edges += d
            continue
        if rest and all(re.match(r'\s*(assign\b|ot_dp_st\b.*\bu_ist_leafdn_)', ln) for ln in rest):
            return edges
        raise ValueError(f'capture delay: {where}: {w} goes into an unknown cell')


def parse(text):
    by_d, by_q, lines = {}, {}, {}
    for d, src, dst in DLY.findall(text):
        by_d.setdefault(src, []).append((int(d), dst))
        by_q.setdefault(dst, []).append((int(d), src))
    for ln in text.splitlines():
        code = ln.split('//')[0]
        for w in set(re.findall(r'\b\w+_u_cap_cw_[sn]_[vad]\b', code)):
            lines.setdefault(w, []).append(code)
    return by_d, by_q, lines


def slice_edges(nets, master, prefix, body):
    # (master, data, config, write) edges of one cap instance
    if master not in MASTER_EDGES:
        raise ValueError(f'capture delay: {prefix}: cap master ot_s81sl_{master} has no measured edges')
    by_d, by_q, lines = nets
    rt = []
    for port in ('rt_w', 'rt_e'):
        names = re.findall(r'(?<![\'\w])[A-Za-z_]\w*', _expr(body, port, prefix))
        rt.append(max([_back(n, by_q, f'{prefix} {port}')[0] for n in names], default=0))
    cfg = []
    for port in CFG:
        edges, src = _back(_wire(body, port, prefix), by_q, f'{prefix} {port}')
        if not re.search(r'_u_xr_' + port + r'$', src):
            raise ValueError(f'capture delay: {prefix}: {port} is not reached from the router (ends at {src})')
        cfg.append(edges)
    cw = [_forward(_wire(body, port, prefix), by_d, lines, f'{prefix} {port}') for port in CW]
    return MASTER_EDGES[master], max(rt), _one(cfg, f'{prefix} config'), _one(cw, f'{prefix} writes')


def derive(slices, bound_rtl):
    # slices: die slice instance names -> (edges, {slice: record}); every slice needs exactly one recognised cap
    found = {}
    for f in sorted(Path(bound_rtl).glob('*.sv')):
        text = f.read_text()
        nets = None
        for master, prefix, body in CAP.findall(text):
            for s in slices:
                if re.fullmatch(re.escape(s) + r'(_u_(lp|sl|slice))?', prefix):
                    if s in found:
                        raise ValueError(f'capture delay: {s}: two cap instances ({found[s]["file"]}, {f.name})')
                    nets = nets or parse(text)
                    m, rt, c, w = slice_edges(nets, master, prefix, body)
                    found[s] = dict(file=f.name, master=f'ot_s81sl_{master}', master_edges=m, rt_edges=rt, cfg_edges=c,
                                    cw_edges=w, write_edges=rt + m + w, edges=rt + m + c + w)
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
