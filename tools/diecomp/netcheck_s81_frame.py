"""netcheck_s81_frame.py -- netlist plugin of tools/diecomp/propagate.py for the S81 column frame vehicle.
Reads the flat landed-parent spec netlist through the existing tools (frame_station_stage / station_depth / lp):
  depth(module, port)        register depth of a station output, from station_depth (reads the core RTL)
  run(inp, dataflows, dir)   (a) word closure COMPUTED: every output of the cut station group, its sinks, and whether its
                             full fan-out cone meets the declared word's cone (side-band / status taps included);
                             (b) per lag scope x declared member x consumer: the consumer pins whose edge count changes
                             when that member alone is left out of the cut (drop-one flat twins)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / p) for p in ('tools/s81_dv', 'tools', 'tools/s81', 'tools/landed_parent')]
import station_depth as SD  # noqa: E402


def depth(module, port):
    return SD.step(module, port)[1]


def run(inp, flows, outdir):
    import frame_station_stage as F
    import lp
    m = inp['netcheck']['master']
    spec = F.COMPILER / (m + '_spec.json')
    p = lp.Parent(lp.load(str(spec)))
    p.plan()
    kids = {i['inst']: i for i in p.insts}
    bits = lambda ex: re.findall(r'\b(?:sk_n\d+_\d+|n\d+)\b', ex)
    isout = lambda i, q: p.cports[kids[i]['module']][q] == 'out'
    rd = {}
    for i in p.insts:
        for q, ex in i['conns'].items():
            if not isout(i['inst'], q):
                for k, n in enumerate(bits(ex)):
                    rd.setdefault(n, []).append((i['inst'], q, k))
    outs = lambda i: [q for q in kids[i]['conns'] if isout(i, q)]
    fwdin = lambda mod, o: (SD.step(mod, o) or [None])[0]

    def walk(i, q, transparent):
        seen, todo, sinks = set(), list(bits(kids[i]['conns'][q])), set()
        while todo:
            n = todo.pop()
            if n in seen:
                continue
            seen.add(n)
            for j, pin, k in rd.get(n, []):
                mod = kids[j]['module']
                fwd = [o for o in outs(j) if fwdin(mod, o) == pin]
                if fwd:
                    for o in fwd:
                        b = bits(kids[j]['conns'][o])
                        todo += [b[k]] if k < len(b) else b
                elif '_sstn_' in mod:                      # status input of a station: continues in its status outputs
                    sinks.add((j, pin))
                    for o in outs(j):
                        if SD.step(mod, o) is None:
                            todo += bits(kids[j]['conns'][o])
                else:
                    sinks.add((j, pin))
                    if transparent:
                        for o in outs(j):
                            todo += bits(kids[j]['conns'][o])
        return sinks

    res = dict(netlist='flat landed-parent spec netlist %s (not the die-bound netlist)' % spec.relative_to(ROOT),
               closure={}, coverage_expected={})
    for d in flows:
        st = d['knob_value']
        decl = {(w['inst'], w['port']) for w in d['words']}
        grp = [x for x in (st, st + '__payload') if x in kids]
        cones = {(i, q): walk(i, q, True) for i in grp for q in outs(i)}
        dc = set().union(*[cones[k] for k in decl if k in cones])
        rows = []
        for (i, q), cone in sorted(cones.items()):
            common = cone & dc
            rows.append(dict(output='%s.%s' % (i, q), declared=(i, q) in decl, width=len(bits(kids[i]['conns'][q])),
                             forward=SD.step(kids[i]['module'], q) is not None,
                             first_sinks=sorted({'%s.%s' % s for s in walk(i, q, False)})[:40],
                             sinks_shared_with_declared_cone=len(common),
                             shared_cfifo_pins=sorted('%s.%s' % s for s in common if s[0] == 'u_cf')))
        res['closure'][d['lag_scope']] = dict(
            outputs=rows,
            computed_not_declared=[r['output'] for r in rows if not r['declared'] and r['sinks_shared_with_declared_cone']],
            declared_not_computed=sorted('%s.%s' % k for k in decl if k not in cones),
            side_inputs=sorted('%s.%s' % (i, q) for i in grp for q in kids[i]['conns']
                               if not isout(i, q) and q not in ('ck', 'rs') and q not in {fwdin(kids[i]['module'], o) for o in outs(i)}))
    if not flows:
        return dict(res, files=[])
    sts = [d['knob_value'] for d in flows]
    full = F.twin(m, sts, str(outdir / 'full'))
    fp, mods = F.column_paths(ROOT / full['spec'])
    allports = {(w['inst'], w['port']) for d in flows for w in d['words']}
    allst = sorted({i for i, _ in allports})
    for d in flows:
        for w in d['words']:
            r = F.twin(m, allst, str(outdir / ('drop_%s_%s' % (w['inst'], w['port']))),
                       ports=allports - {(w['inst'], w['port'])}, allow_partial=True, check=False)
            dp, _ = F.column_paths(ROOT / r['spec'])
            fed = {}
            for k in fp:
                if fp[k] != dp[k]:
                    fed.setdefault(k[0], set()).add(k[1])
            res['coverage_expected']['%s|%s.%s' % (d['lag_scope'], w['inst'], w['port'])] = \
                {i: dict(observable=mods[i] in F.ELEMENTS, module=mods[i], pins=sorted(v)) for i, v in sorted(fed.items())}
    res['files'] = sorted(str(f) for f in outdir.rglob('*.json'))
    return res
