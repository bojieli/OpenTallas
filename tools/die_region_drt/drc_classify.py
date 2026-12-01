#!/usr/bin/env python3
"""Classify the violations of a die (or window) detailed route run dir of region_drt.py.

    drc_classify.py --run RUN [--out DIR] [--kit KIT] [--report RPT]

Reads RUN/drt_drc.rpt (final) or the newest intermediate RUN/drt_drc.rpt-<N>.rpt (`-drc_report_iter_step`, written at
the end of iteration N), RUN/drt.log (iteration trace), RUN/ck/combo.v + combo.tcl (instance types and placements; the
clock cells) and the kit abstracts (outline, pins, OBS; `.lef.precut` = before die_plan/abstract_cutout).  Nothing in
RUN is changed.  Writes drc_class.tsv (one row per violation) and drc_class.json (ranked classes with top locations).
Plain python, no OpenROAD.

Per violation:
  type, layer    from the report
  source         net-net | net-self | net-instOBS | net-clockcell | net-pin | net-dieOBS | obs-only | other
  clock_net      a source net is a die clock net (ck_*, root, t_*)
  clock_cell     a source is a die clock cell, or the marker is within --cell-margin of one
  loc            inside | face (within --face-um of a block outline edge) | channel
  block          instance / abstract type holding the marker (face: the nearest)
  cutout         the marker touches, on its own M1-M7 layer(s), a window cut out of that abstract (the assumed hole
                 under a clock cell, defect 1; the cut is the coarsened window set, not only the cell bodies)
  abut_pin       a block pin at the marker touches another block's pin (abutted pair, defect 2); ft = a ft_ net or slot
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

CELL_W = {'BUFx24': 1.62, 'CKINVDCx16': 1.62, 'CKINVDCx20': 2.052, 'BUFx16f': 1.188, 'BUFx12f': 0.972,
          'BUFx8': 0.648, 'INVx8': 0.54}
CELL_H = 0.27
PG_NETS = {'VDD', 'VSS'}
MACRO_METALS = tuple(f'M{i}' for i in range(1, 8))


# ------------------------------------------------------------------------------------------------------------ inputs
def iter_report(path):
    """(type, [(kind, name)], (x0, y0, x1, y1), layer) per violation of a TritonRoute DRC report (streamed)"""
    vtype, srcs = None, []
    with open(path, errors='replace') as f:
        for line in f:
            s = line.strip()
            if s.startswith('violation type:'):
                vtype, srcs = s[len('violation type:'):].strip(), []
            elif s.startswith('srcs:'):
                srcs = re.findall(r'([A-Za-z_]+):(\S*)', s[len('srcs:'):])
            elif s.startswith('bbox') and vtype is not None:
                m = re.search(r'\(\s*([-\d.]+),\s*([-\d.]+)\s*\)\s*-\s*\(\s*([-\d.]+),\s*([-\d.]+)\s*\)\s*on Layer (\S+)', s)
                if m:
                    yield vtype, srcs, tuple(float(m.group(i)) for i in range(1, 5)), m.group(5)
                vtype = None


def pick_report(run, log):
    """(path, iteration or None, partial): the final report of a finished route, else the newest intermediate one"""
    final = run / 'drt_drc.rpt'
    done = bool(re.search(r'(?m)^OT_TIME step=drt ', log))
    if done and final.exists():
        return final, None, False
    steps = sorted((int(m.group(1)), p) for p in run.glob('drt_drc.rpt-*.rpt')
                   for m in [re.search(r'rpt-(\d+)\.rpt$', p.name)] if m)
    if final.exists() and (not steps or final.stat().st_mtime >= steps[-1][1].stat().st_mtime):
        return final, None, True
    if steps:
        return steps[-1][1], steps[-1][0], True
    return None, None, True


def iteration_trace(log):
    """[{iter, kind, violations, percent}] from drt.log; percent < 100 = the iteration is still running"""
    out = []
    for line in log.splitlines():
        m = re.search(r'Start (\d+)(?:st|nd|rd|th) (.*?)(?:iteration)\b', line)
        if m:
            out.append(dict(iter=int(m.group(1)), kind=m.group(2).strip(), violations=None, percent=0))
            continue
        if not out:
            continue
        m = re.search(r'Completing (\d+)% with (\d+) violations', line)
        if m:
            out[-1].update(percent=int(m.group(1)), partial_violations=int(m.group(2)))
        m = re.search(r'Number of violations = (\d+)', line)
        if m:
            out[-1].update(violations=int(m.group(1)), percent=100)
            out[-1].pop('partial_violations', None)
    return out


# ------------------------------------------------------------------------------------------------------- geometry
class Grid:
    """rects (x0, y0, x1, y1, payload) in a uniform hash grid"""

    def __init__(self, step):
        self.s, self.c = step, collections.defaultdict(list)

    def add(self, r):
        s = self.s
        for i in range(int(r[0] // s), int(r[2] // s) + 1):
            for j in range(int(r[1] // s), int(r[3] // s) + 1):
                self.c[i, j].append(r)

    def hits(self, x0, y0, x1, y1):
        """rects overlapping or touching the box"""
        s, seen = self.s, set()
        for i in range(int(x0 // s), int(x1 // s) + 1):
            for j in range(int(y0 // s), int(y1 // s) + 1):
                for r in self.c.get((i, j), ()):
                    if id(r) not in seen and r[0] <= x1 + 1e-6 and x0 <= r[2] + 1e-6 and \
                            r[1] <= y1 + 1e-6 and y0 <= r[3] + 1e-6:
                        seen.add(id(r))
                        yield r


def to_die(o, w, h, x, y):
    return {'R0': (x, y), 'MY': (w - x, y), 'MX': (x, h - y), 'R180': (w - x, h - y),
            'R90': (h - y, x), 'R270': (y, w - x), 'MXR90': (y, x), 'MYR90': (h - y, w - x)}[o]


def to_local(o, w, h, X, Y):
    return {'R0': (X, Y), 'MY': (w - X, Y), 'MX': (X, h - Y), 'R180': (w - X, h - Y),
            'R90': (Y, h - X), 'R270': (w - Y, X), 'MXR90': (Y, X), 'MYR90': (w - Y, h - X)}[o]


def box_map(fn, o, w, h, r):
    (ax, ay), (bx, by) = fn(o, w, h, r[0], r[1]), fn(o, w, h, r[2], r[3])
    return min(ax, bx), min(ay, by), max(ax, bx), max(ay, by)


def parse_lef(path, pins=True):
    """(w, h, {layer: Grid of signal/clock pin rects (.., pin)}, {layer: Grid of OBS rects})"""
    w = h = 0.0
    pg, ob = {}, {}
    ctx = layer = pin = use = None
    with open(path, errors='replace') as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            k = t[0]
            if k == 'RECT':
                if ctx == 'obs':
                    r = tuple(float(v) for v in t[-5:-1]) + (None,)
                    ob.setdefault(layer, Grid(25.0)).add(r)
                elif ctx == 'pin' and pins and use not in ('POWER', 'GROUND'):
                    pg.setdefault(layer, Grid(2.0)).add(tuple(float(v) for v in t[-5:-1]) + (pin,))
            elif k == 'SIZE':
                w, h = float(t[1]), float(t[3])
            elif k == 'OBS':
                ctx = 'obs'
            elif k == 'PIN':
                ctx, pin, use = 'pin', t[1], None
            elif k == 'USE' and ctx == 'pin':
                use = t[1]
            elif k == 'LAYER' and len(t) > 1:
                layer = t[1]
            elif k == 'END':
                if ctx == 'obs' and len(t) == 1:
                    ctx = None
                elif ctx == 'pin' and len(t) > 1 and t[1] == pin:
                    ctx = None
    return w, h, pg, ob


class Die:
    def __init__(self, run, kit):
        self.kit = kit
        ck = run / 'ck'
        tcl = (ck / 'combo.tcl') if (ck / 'combo.tcl').exists() else None
        self.lefs = {}
        if kit and (kit / 'abstracts').is_dir():
            for p in (kit / 'abstracts').glob('*.lef'):
                self.lefs[p.stem] = p
        self.macro_file = {}
        self.sizes = {}
        for stem, p in self.lefs.items():
            name = None
            with open(p, errors='replace') as f:
                for line in f:
                    t = line.split()
                    if t[:1] == ['MACRO']:
                        name = t[1]
                    elif t[:1] == ['SIZE'] and name:
                        self.macro_file[name] = p
                        self.sizes[name] = (float(t[1]), float(t[3]))
                        break
        module, cell = {}, {}
        if (ck / 'combo.v').exists():
            with open(ck / 'combo.v', errors='replace') as f:
                for line in f:
                    m = re.match(r'\s*([A-Za-z_]\w*)\s+(\\\S+|[A-Za-z_][\w$]*)\s*\(', line)
                    if m and m.group(1) != 'module':
                        n = m.group(2).lstrip('\\')
                        if m.group(1) in self.sizes:
                            module[n] = m.group(1)
                        elif n.startswith('ck_'):
                            cell[n] = m.group(1)
        self.inst = {}                       # name -> (module, x, y, orient, X1, Y1)
        self.outline = Grid(200.0)
        self.cells = Grid(20.0)
        self.n_cells = 0
        self.die = None
        if tcl:
            with open(tcl, errors='replace') as f:
                for line in f:
                    if line.startswith('ot_place '):
                        m = re.match(r'ot_place (\{[^}]*\}|\S+) (\S+) (\S+) (\S+)', line)
                        n = m.group(1).strip('{}').replace('\\', '')
                        mod = module.get(n)
                        if mod is None:
                            continue
                        x, y, o = float(m.group(2)), float(m.group(3)), m.group(4)
                        w, h = self.sizes[mod]
                        if o in ('R90', 'R270', 'MXR90', 'MYR90'):
                            w, h = h, w
                        self.inst[n] = (mod, x, y, o)
                        self.outline.add((x, y, x + w, y + h, n))
                    elif line.startswith('place_inst '):
                        m = re.search(r'-name (\{[^}]*\}|\S+) -location \{\s*(\S+)\s+(\S+?)\s*\}', line)
                        if not m:
                            continue
                        n = m.group(1).strip('{}')
                        if not n.startswith('ck_'):
                            continue
                        x, y = float(m.group(2)), float(m.group(3))
                        w = CELL_W.get(cell.get(n, '').split('_ASAP7')[0], 1.62)
                        self.cells.add((x, y, x + w, y + CELL_H, n))
                        self.n_cells += 1
                    elif line.startswith('initialize_floorplan'):
                        m = re.search(r'-die_area \{([^}]*)\}', line)
                        if m:
                            self.die = [float(v) for v in m.group(1).split()]
        self._cut, self._pre = {}, {}

    def macro(self, mod):
        if mod not in self._cut:
            self._cut[mod] = parse_lef(self.macro_file[mod])
        return self._cut[mod]

    def precut(self, mod):
        if mod not in self._pre:
            p = Path(str(self.macro_file[mod]) + '.precut')
            self._pre[mod] = parse_lef(p, pins=False)[3] if p.exists() else None
        return self._pre[mod]

    def local(self, name, r):
        mod, x, y, o = self.inst[name]
        w, h = self.sizes[mod]
        return box_map(to_local, o, w, h, (r[0] - x, r[1] - y, r[2] - x, r[3] - y))

    def to_die(self, name, r):
        mod, x, y, o = self.inst[name]
        w, h = self.sizes[mod]
        a = box_map(to_die, o, w, h, r)
        return a[0] + x, a[1] + y, a[2] + x, a[3] + y

    def locate(self, box, face_um):
        """(loc, instance): inside (deeper than face_um), face (within face_um of an outline edge) or channel"""
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        best = None
        for r in self.outline.hits(cx - face_um, cy - face_um, cx + face_um, cy + face_um):
            inside = r[0] <= cx <= r[2] and r[1] <= cy <= r[3]
            if inside:
                d = min(cx - r[0], r[2] - cx, cy - r[1], r[3] - cy)
                key = (0, -d)
            else:
                d = max(r[0] - cx, cx - r[2], r[1] - cy, cy - r[3])
                if d > face_um:
                    continue
                key = (1, d)
            if best is None or key < best[0]:
                best = (key, 'inside' if inside and d > face_um else 'face', r[4])
        return (best[1], best[2]) if best else ('channel', '')

    def in_cutout(self, name, box, layers, tol):
        """True when a point of the marker (grown by tol) lies, on one of its M1-M7 layers, where the uncut abstract had
        OBS and the cut one has none (M8 / M9 markers never do: abstracts block M1-M7 only)"""
        mod = self.inst[name][0]
        pre = self.precut(mod)
        if pre is None:
            return False
        cut = self.macro(mod)[3]
        a = self.local(name, (box[0] - tol, box[1] - tol, box[2] + tol, box[3] + tol))
        pts = [(a[0], a[1]), (a[2], a[1]), (a[0], a[3]), (a[2], a[3]), ((a[0] + a[2]) / 2, (a[1] + a[3]) / 2)]
        for lay in layers:
            if lay not in MACRO_METALS or lay not in pre:
                continue
            for x, y in pts:
                if next(pre[lay].hits(x, y, x, y), None) and not (lay in cut and next(cut[lay].hits(x, y, x, y), None)):
                    return True
        return False

    def pins_at(self, name, box, layers):
        pg = self.macro(self.inst[name][0])[2]
        a = self.local(name, box)
        for lay in layers:
            if lay in pg:
                for r in pg[lay].hits(*a):
                    yield lay, self.to_die(name, r[:4]), r[4]

    def abutted(self, box, layers, tol):
        """[(inst, pin, other inst, other pin)] of block pins at the marker that touch another block's pin"""
        g = (box[0] - tol, box[1] - tol, box[2] + tol, box[3] + tol)
        out = []
        for r in list(self.outline.hits(g[0] - .5, g[1] - .5, g[2] + .5, g[3] + .5)):
            for lay, pr, pin in self.pins_at(r[4], g, layers):
                for q in self.outline.hits(*pr):
                    if q[4] == r[4]:
                        continue
                    for _, _, other in self.pins_at(q[4], pr, (lay,)):
                        out.append((r[4], pin, q[4], other))
                        return out
        return out


# ------------------------------------------------------------------------------------------------------ classify
def is_clock_net(n):
    return n.startswith('ck_') or n == 'root' or n.startswith('t_')


def metals_of(layer):
    m = re.match(r'V(\d+)$', layer)
    return (f'M{m.group(1)}', f'M{int(m.group(1)) + 1}') if m else (layer,)


def source_class(srcs):
    nets, insts, pins, obs, other = [], [], [], 0, []
    for kind, name in srcs:
        k = kind.lower()
        if k == 'net':
            nets.append(name)
        elif k in ('inst', 'instance'):
            (pins if '/' in name else insts).append(name)
        elif k in ('iterm', 'instterm', 'term', 'bterm', 'pin'):
            pins.append(name)
        elif k in ('obstruction', 'blockage'):
            obs += 1
        else:
            other.append(f'{kind}:{name}')
    u = list(dict.fromkeys(nets))
    if not u:
        c = 'obs-only' if (obs or insts) and not pins else ('net-pin' if pins else 'other')
    elif pins:
        c = 'net-pin'
    elif any(i.startswith('ck_') for i in insts):
        c = 'net-clockcell'
    elif insts:
        c = 'net-instOBS'
    elif obs:
        c = 'net-dieOBS'
    elif len(u) > 1:
        c = 'net-net'
    else:
        c = 'net-self'
    return c, u, insts, pins


def classify(die, srcs, box, layer, a):
    cls, nets, insts, pins = source_class(srcs)
    pg = any(n in PG_NETS for n in nets)
    ck_net = any(is_clock_net(n) for n in nets) or any(p.startswith('ck_') for p in pins)
    m = a.cell_margin
    near = next(die.cells.hits(box[0] - m, box[1] - m, box[2] + m, box[3] + m), None)
    ck_cell = bool(near) or any(i.startswith('ck_') for i in insts + pins)
    loc, name = die.locate(box, a.face_um)
    cut = abut = ft = False
    named = [i for i in insts if i in die.inst]
    if named and not name:
        name = named[0]
    if name:
        cut = any(die.in_cutout(i, box, metals_of(layer), a.tol_um) for i in dict.fromkeys([name] + named))
    if loc != 'inside':
        layers = set(metals_of(layer))
        for l in list(layers):
            n = int(l[1:])
            layers |= {f'M{n - 1}', f'M{n + 1}'}
        hit = die.abutted(box, sorted(layers), a.tol_um)
        abut = bool(hit)
        ft = abut and (any(n.startswith('ft_') for n in nets) or
                       any(re.search(r'(^|_)ft(_|$|\[)', p) for p in (hit[0][1], hit[0][3])))
    return dict(source=cls, pg=pg, clock_net=ck_net, clock_cell=ck_cell, loc=loc, inst=name,
                block=die.inst[name][0] if name else '', cutout=cut, abut_pin=abut, abut_ft=ft,
                ft_net=any(n.startswith('ft_') for n in nets), nets=nets, insts=insts + pins)


def run_classify(a):
    run = Path(a.run)
    out = Path(a.out) if a.out else run / 'drc_class'
    out.mkdir(parents=True, exist_ok=True)
    log = (run / 'drt.log').read_text(errors='replace') if (run / 'drt.log').exists() else ''
    trace = iteration_trace(log)
    if a.report:
        rpt, it, partial = Path(a.report), None, True
    else:
        rpt, it, partial = pick_report(run, log)
    head = dict(run=str(run), report=str(rpt) if rpt else None, report_iteration=it, partial=partial,
                flow_done=bool(re.search(r'(?m)^OT_FLOW_DONE$', log)), iterations=trace)
    step = re.search(r'-drc_report_iter_step (\d+)', (run / 'drt.tcl').read_text()) if (run / 'drt.tcl').exists() else None
    head['drc_report_iter_step'] = int(step.group(1)) if step else None
    if rpt is None:
        head.update(total=None, note='no DRC report yet' +
                    (f' (drt.tcl writes one every {step.group(1)} iterations and at the end)' if step else
                     ' (drt.tcl asks for no intermediate report)'))
        (out / 'drc_class.json').write_text(json.dumps(head, indent=1))
        return head
    kit = Path(a.kit) if a.kit else None
    if kit is None:
        if (run / 'kit' / 'abstracts').is_dir():
            kit = run / 'kit'
        elif (run / 'run.json').exists():
            kit = Path(json.loads((run / 'run.json').read_text())['kit'])
        elif (run / 'region.json').exists():
            kit = None
    die = Die(run, kit)
    head.update(kit=str(kit) if kit else None, block_instances=len(die.inst), clock_cells=die.n_cells)
    cnt = collections.Counter
    tl, src, flags, blocks, bins = cnt(), cnt(), cnt(), cnt(), cnt()
    classes = {}
    total = 0
    cols = ['type', 'layer', 'source', 'x0', 'y0', 'x1', 'y1', 'clock_net', 'clock_cell', 'loc', 'inst', 'block',
            'cutout', 'abut_pin', 'abut_ft', 'ft_net', 'pg', 'nets', 'src_insts']
    with open(out / 'drc_class.tsv', 'w') as f:
        f.write('\t'.join(cols) + '\n')
        for vtype, srcs, box, layer in iter_report(rpt):
            total += 1
            r = classify(die, srcs, box, layer, a)
            r.update(type=vtype, layer=layer, x0=box[0], y0=box[1], x1=box[2], y1=box[3],
                     nets=','.join(r['nets']), src_insts=','.join(r.pop('insts')))
            f.write('\t'.join(str(int(r[c])) if isinstance(r[c], bool) else str(r[c]) for c in cols) + '\n')
            tl[f'{vtype}@{layer}'] += 1
            src[r['source']] += 1
            for k in ('clock_net', 'clock_cell', 'cutout', 'abut_pin', 'abut_ft', 'ft_net', 'pg'):
                flags[k] += r[k]
            flags['any_of_clock_cutout_abut'] += bool(r['clock_net'] or r['clock_cell'] or r['cutout'] or r['abut_pin'])
            flags[f'loc_{r["loc"]}'] += 1
            if r['block']:
                blocks[r['block'], r['loc']] += 1
            where = (int(box[0] // a.bin_um), int(box[1] // a.bin_um))
            bins[where] += 1
            key = (f'{vtype}@{layer}', r['source'], r['clock_net'], r['clock_cell'], r['loc'], r['block'], r['cutout'],
                   r['abut_pin'])
            c = classes.get(key)
            if c is None:
                c = classes[key] = [0, cnt(), {}]
            c[0] += 1
            c[1][where] += 1
            c[2].setdefault(where, dict(bbox=list(box), inst=r['inst'], nets=r['nets'][:200]))
    names = ('type_layer', 'source', 'clock_net', 'clock_cell', 'loc', 'block', 'cutout', 'abut_pin')
    ranked = [dict(zip(names, k), count=v[0],
                   top_locations=[dict(count=n, **v[2][w]) for w, n in v[1].most_common(3)])
              for k, v in sorted(classes.items(), key=lambda kv: -kv[1][0])]
    head.update(total=total, by_type_layer=dict(tl.most_common()), by_source=dict(src.most_common()),
                flags=dict(flags), by_block=[dict(block=b, loc=l, count=n) for (b, l), n in blocks.most_common(60)],
                top_bins=[dict(x_um=w[0] * a.bin_um, y_um=w[1] * a.bin_um, size_um=a.bin_um, count=n)
                          for w, n in bins.most_common(30)],
                n_classes=len(ranked), classes=ranked[:a.top])
    (out / 'drc_class.json').write_text(json.dumps(head, indent=1))
    return head


def parser():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--run', required=True)
    p.add_argument('--out', help='output dir (default RUN/drc_class)')
    p.add_argument('--kit', help='kit dir with abstracts/ (default RUN/kit, else run.json kit)')
    p.add_argument('--report', help='a specific DRC report')
    p.add_argument('--face-um', type=float, default=1.0)
    p.add_argument('--tol-um', type=float, default=0.1)
    p.add_argument('--cell-margin', type=float, default=0.25)
    p.add_argument('--bin-um', type=float, default=20.0)
    p.add_argument('--top', type=int, default=200, help='classes kept in the json')
    return p


def main(argv=None):
    a = parser().parse_args(argv)
    h = run_classify(a)
    brief = {k: h.get(k) for k in ('report', 'report_iteration', 'partial', 'total', 'by_type_layer', 'by_source',
                                   'flags', 'note')}
    if brief.get('by_type_layer'):
        brief['by_type_layer'] = dict(list(brief['by_type_layer'].items())[:15])
    print(json.dumps(brief, indent=1))
    for c in h.get('classes', [])[:15]:
        print(c['count'], c['type_layer'], c['source'], f"ck={int(c['clock_net'])}/{int(c['clock_cell'])}", c['loc'],
              c['block'] or '-', f"cut={int(c['cutout'])} abut={int(c['abut_pin'])}",
              c['top_locations'][0]['bbox'])
    print('iterations', [(i['iter'], i['violations'] if i['violations'] is not None else
                          f"{i.get('partial_violations')}@{i['percent']}%") for i in h['iterations']])
    return 0


if __name__ == '__main__':
    sys.exit(main())
