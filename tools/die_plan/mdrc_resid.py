#!/usr/bin/env python3
"""mdrc_resid.py: classify and ECO-fix the merged-DRC markers that remain after macro_edge_rules.py clip (MDRC-RESID 12-05).

Input is marker_geom.json (mdrc_marker_geom.py, run inside the ORFS image on the parent ODB): per gating marker, the router (parent) shapes and the
signed-core shapes (global nm) around it.  Deck rules M4.S.5 / M5.S.5: two wires on ADJACENT tracks (edge gap < 25 nm) may run side by side for
0 nm or >= 44 nm, never for 1..43 nm; the tech LEF has no PARALLELRUNLENGTH table for it, so DRT cannot see the violation.
  classify  --geom G.json --out classes.json           one row per violation group with class code, cause and treatment
  plan      --geom G.json --out edits.json             pin-aware edits for the S.5 groups: 'trim' (retract a RECT patch to run 0) or 'extend' (add a
                                                      same-width stub so the run is >= 44), each checked against every foreign shape in the window
  apply     --def IN.def --edits edits.json --out OUT.def   rewrite RECTs / append 'NEW layer ( x y ) RECT' to the named nets only
  verify    --before IN.def --after OUT.def            netlist (COMPONENTS, net terminals) identical; only routing RECT lines of edited nets differ
"""
import argparse, collections, json, re, sys

PRL, SPC = 44, 25          # nm: run >= PRL or 0 is legal; edge gap < SPC makes it a 'near' pair
W = 24                     # M4/M5 wire width, nm


def ovl(a, b, t=0):
    return a[2] > b[0] - t and b[2] > a[0] - t and a[3] > b[1] - t and b[3] > a[1] - t


def to_global(rect, pose):
    x, y, o, w, h = [v / 4 for v in pose[:2]] + [pose[2]] + [v / 4 for v in pose[3:]]
    a, b, c, d = rect
    if o in ('FN', 'S'): a, c = w - c, w - a
    if o in ('FS', 'S'): b, d = h - d, h - b
    return [a + x, b + y, c + x, d + y]


def axis(layer):
    """-> (run axis index, perpendicular axis index): M4 runs in x, M5 in y"""
    return (0, 1) if layer == 'M4' else (1, 0)


def run_len(a, b, layer):
    """overlap of the projections on the run axis"""
    r, _ = axis(layer)
    return min(a[r + 2], b[r + 2]) - max(a[r], b[r])


def gap(a, b, layer):
    _, p = axis(layer)
    return max(a[p] - b[p + 2], b[p] - a[p + 2])


def s5_bad(a, b, layer):
    """deck M4.S.5/M5.S.5 plus the tech LEF CORNERSPACING (convex corner-only, 40 nm) between two shapes of different polygons.
    g = edge gap across the tracks, r = overlap along the run axis (negative = end-to-end gap).
      g < 24            illegal if they overlap in run or the corner distance is < 24
      24 <= g < 25      adjacent track: run must be 0 or >= 44 (S.5); with run <= 0 the corner distance hypot(g, r) must be >= 40
      25 <= g < 40      only the corner rule applies when run <= 0"""
    g = gap(a, b, layer)
    r = run_len(a, b, layer)
    if g <= 0: return False
    d = (g * g + r * r) ** 0.5
    if g < 24: return r > 0 or d < 24
    if g < SPC: return (0 < r < PRL) or (r <= 0 and d < 40)
    if g < 40: return r <= 0 and d < 40
    return False


def foreign_set(row, pnet, layer):
    out = []
    for n, k, l, rc in row['parent']:
        if l == layer and n != pnet: out.append((n, k, rc))
    for n, k, l, rc in row.get('core', []):
        if l == layer: out.append(('core:' + n, k, to_global(rc, row['pose'])))
    return out


def group_markers(rows):
    """pair the two edge markers (24 nm apart across the tracks) of one S.5 violation"""
    groups, used = [], set()
    for cat in ('M4.S.5', 'M5.S.5'):
        rs = [i for i, r in enumerate(rows) if r['category'] == cat]
        horiz = cat.startswith('M4')
        for i in rs:
            if i in used: continue
            a = [v / 4 for v in rows[i]['bbox_dbu']]
            for j in rs:
                if j <= i or j in used or rows[j]['master'] != rows[i]['master']: continue
                b = [v / 4 for v in rows[j]['bbox_dbu']]
                same = (abs(a[0] - b[0]) < 2 and abs(a[2] - b[2]) < 2) if horiz else (abs(a[1] - b[1]) < 2 and abs(a[3] - b[3]) < 2)
                d = abs(a[1] - b[1]) if horiz else abs(a[0] - b[0])
                if same and abs(d - 24) < 3:
                    used |= {i, j}; groups.append((cat, [i, j])); break
    for i, r in enumerate(rows):
        if i not in used: groups.append((r['category'], [i]))
    return groups


def classify(rows):
    out = []
    for cat, idx in group_markers(rows):
        rs = [rows[i] for i in idx]; r0 = rs[0]
        layer = cat[:2] if cat[:2] in ('M4', 'M5') else None
        kinds = collections.Counter(k for r in rs for n, k, l, rc in r['parent'] if layer and l == layer and any(
            ovl(rc, [v / 4 for v in r['bbox_dbu']], 1.5) for _ in (0,)))
        cls, cause, treat = None, None, None
        if cat in ('M4.S.5', 'M5.S.5'):
            if 'rect_patch' in kinds:
                cls, cause, treat = 'PRL-PATCH', 'router min-area/EOL patch RECT on adjacent track of a foreign macro pin or hidden core via; run 1..43 nm', 'ECO trim/extend (this tool); router defect'
            else:
                cls, cause, treat = 'PRL-PIN-ACCESS', 'router own-pin landing (via enclosure / wire end) within 24 nm of a foreign pin stub, run 1..43 nm; LEF has no PRL table', 'ECO extend (this tool) else reroute with tech rule; tech-rule artifact'
        elif cat == 'M5.S.2':
            cls, cause, treat = 'TIP-TIP-HIDDEN', 'router M5 via enclosure tip vs core M5 via-enclosure tip < 40 nm; core via not in the LEF abstract', 'abstract fidelity (LEF OBS) or reroute; macro/LEF artifact'
        elif cat in ('V4.S.1-2-3', 'V4.M5.AUX.2', 'SHORT.V4'):
            cls, cause, treat = 'V4-HIDDEN', 'router V4 landed 24 nm from a V4/M5 stack inside the core that the abstract omits (or on a clock pin with a width mismatch)', 'abstract fidelity or reroute; macro/LEF artifact'
        elif cat == 'SHORT.M5':
            cls, cause, treat = 'SHORT-HIDDEN-M5', 'router M5 enters the macro bottom edge on a column where the core has M5 metal absent from the LEF OBS (pin is M3-only in LEF)', 'abstract fidelity (OBS) or reroute; macro/LEF artifact'
        elif cat == 'M4.W.3':
            cls, cause, treat = 'CORE-INTERNAL-W3', 'core pin M4 144 nm tall wide shape (even multiple of width) inside the signed core; no router shape involved', 'core/view defect or owner waiver'
        else:
            cls, cause, treat = 'OTHER', cat, 'review'
        out.append(dict(cat=cat, cls=cls, master=r0['master'], inst=r0['inst'], bbox_nm=[v / 4 for v in r0['bbox_dbu']], n_markers=len(idx),
                        parent_nets=sorted({n for r in rs for n, k, l, rc in r['parent']} & set(sum((list(r['p_nets_pins']) for r in rs), []))),
                        cause=cause, treatment=treat, idx=idx))
    return out


def plan_group(rows, idx, cat):
    """-> dict(op, net, layer, old, new) or dict(op='none', why)"""
    layer = cat[:2]; ra, pa = axis(layer)
    rs = [rows[i] for i in idx]; r0 = rs[0]
    mk = [[v / 4 for v in r['bbox_dbu']] for r in rs]
    near = lambda rc: any(ovl(rc, m, 1.5) for m in mk)
    ptouch = [(n, k, rc) for r in rs for n, k, l, rc in r['parent'] if l == layer and near(rc)]
    if not ptouch: return dict(op='none', why='no router shape on the marker edge')
    pnet = collections.Counter(n for n, k, rc in ptouch).most_common(1)[0][0]
    mine = [rc for n, k, l, rc in r0['parent'] if l == layer and n == pnet]
    fo = foreign_set(r0, pnet, layer)
    bad = [(n, rc) for n, k, rc in fo for m in mine if s5_bad(m, rc, layer)]
    if not bad: return dict(op='none', why='no S.5 pair found in the window')
    def merge(shapes):
        """union of same-track shapes that touch along the run axis (one polygon on the deck)"""
        out = []
        for sh in sorted(shapes, key=lambda q: (q[pa], q[pa + 2], q[ra])):
            for o in out:
                if o[pa] == sh[pa] and o[pa + 2] == sh[pa + 2] and sh[ra] <= o[ra + 2] and o[ra] <= sh[ra + 2]:
                    o[ra] = min(o[ra], sh[ra]); o[ra + 2] = max(o[ra + 2], sh[ra + 2]); break
            else: out.append(list(sh))
        return out

    def viol(shapes):
        shapes = merge(shapes)
        return [(m, f) for m in shapes for _, _, f in fo if s5_bad(m, f, layer)]

    def clean(shapes, ext=None):
        if ext is not None and any(ovl(ext, g) or (0 < gap(ext, g, layer) < 24 and run_len(ext, g, layer) > 0) for _, _, g in fo): return False
        return not viol(shapes)
    # (a) trim a RECT patch so its run with the foreign shape is 0 (anchor kept by apply)
    for n, k, rc in ptouch:
        if k != 'rect_patch' or n != pnet: continue
        F = [f for _, f in bad]
        for side in (0, 1):
            new = list(rc)
            off = lambda g: int(-(-(max(0, 40 ** 2 - g * g) ** 0.5) // 1))     # end gap that clears the 40 nm corner rule at edge gap g
            if side == 0: new[ra] = max(f[ra + 2] + off(gap(rc, f, layer)) for f in F)
            else: new[ra + 2] = min(f[ra] - off(gap(rc, f, layer)) for f in F)
            if new[ra + 2] - new[ra] < 1: continue
            if any(m != rc and ovl(m, new, 0.5) for m in mine) and clean([m for m in mine if m != rc] + [new]):   # still touches the net's other metal
                return dict(op='trim', net=pnet, layer=layer, old=[round(v) for v in rc], new=[round(v) for v in new])
    # (b) extend a wire end by a same-width stub so the run with the foreign shape is >= PRL
    for m in sorted(mine, key=lambda s: -(s[ra + 2] - s[ra])):
        for n, f in bad:
            if not s5_bad(m, f, layer): continue
            need = PRL - run_len(m, f, layer)
            for side in (0, 1):
                ext = list(m)
                if side == 0: ext[ra + 2] = m[ra]; ext[ra] = m[ra] - need - 1
                else: ext[ra] = m[ra + 2]; ext[ra + 2] = m[ra + 2] + need + 1
                u = list(m); u[ra] = min(m[ra], ext[ra]); u[ra + 2] = max(m[ra + 2], ext[ra + 2])
                if clean([x for x in mine if x != m] + [u], ext):
                    return dict(op='extend', net=pnet, layer=layer, old=[round(v) for v in m], new=[round(v) for v in ext], anchor=[round(v) for v in m])
    return dict(op='none', why='no legal trim/extend (every candidate violates a foreign shape)')


def cmd_classify(a):
    rows = json.load(open(a.geom)); cl = classify(rows)
    json.dump(cl, open(a.out, 'w'), indent=1)
    c = collections.Counter((x['cat'], x['cls']) for x in cl)
    for k, v in sorted(c.items()): print(v, k)
    return 0


def cmd_plan(a):
    rows = json.load(open(a.geom)); out = []
    for cat, idx in group_markers(rows):
        if cat not in ('M4.S.5', 'M5.S.5'): continue
        p = plan_group(rows, idx, cat); p['cat'] = cat; p['idx'] = idx; out.append(p)
    json.dump(out, open(a.out, 'w'), indent=1)
    print(dict(collections.Counter(p['op'] for p in out)))
    for p in out:
        if p['op'] == 'none': print('  none:', p['cat'], p['why'])
    return 0


NET_START = re.compile(r'^\s*-\s+(\S+)')
RECT_RE = re.compile(r'(M\d+)(\s+\(\s*)(-?\d+)(\s+)(-?\d+)(\s*(?:-?\d+\s*)?\)\s+RECT\s+\(\s*)(-?\d+)(\s+)(-?\d+)(\s+)(-?\d+)(\s+)(-?\d+)(\s*\))')


def cmd_apply(a):
    edits = [e for e in json.load(open(a.edits)) if e['op'] in ('trim', 'extend')]
    byn = collections.defaultdict(list)
    for e in edits: byn[e['net']].append(e)
    dbu = 1000
    done = collections.Counter(); inets = False; cur = None; refused = []
    with open(a.def_) as f, open(a.out, 'w') as o:
        for ln in f:
            if ln.startswith('UNITS DISTANCE MICRONS'): dbu = int(ln.split()[3])
            if ln.startswith('NETS '): inets = True
            if ln.startswith('END NETS'): inets = False
            if inets:
                m = NET_START.match(ln)
                if m: cur = m.group(1)
                if cur in byn:
                    k = dbu / 1000.0
                    for e in byn[cur]:
                        if e['op'] != 'trim' or e.get('done'): continue
                        def fix(mm, e=e):
                            if mm.group(1) != e['layer']: return mm.group(0)
                            x, y = int(mm.group(3)), int(mm.group(5))
                            r = [round((x + int(mm.group(g))) / k) for g in (7, 9, 11, 13)]
                            r = [int(round((x + int(mm.group(7))) / k)), int(round((y + int(mm.group(9))) / k)), int(round((x + int(mm.group(11))) / k)), int(round((y + int(mm.group(13))) / k))]
                            if r != e['old']: return mm.group(0)
                            n = e['new']
                            e['done'] = 1; done['trim'] += 1
                            g = mm.groups()
                            return '%s%s%d%s%d%s%d%s%d%s%d%s%d%s' % (g[0], g[1], x, g[3], y, g[5], round(n[0] * k) - x, g[7], round(n[1] * k) - y, g[9], round(n[2] * k) - x, g[11], round(n[3] * k) - y, g[13])
                        ln = RECT_RE.sub(fix, ln)
                    if ln.rstrip().endswith(';') and not ln.lstrip().startswith('-'):
                        add = [e for e in byn[cur] if e['op'] == 'extend' and not e.get('done')]
                        if add:
                            body = ln.rstrip()[:-1].rstrip()
                            for e in add:
                                n = e['new']; ax, ay = round(n[0] * k), round(n[1] * k)
                                body += '\n      NEW %s ( %d %d ) RECT ( 0 0 %d %d )' % (e['layer'], ax, ay, round(n[2] * k) - ax, round(n[3] * k) - ay)
                                e['done'] = 1; done['extend'] += 1
                            ln = body + ' ;\n'
            o.write(ln)
    print('applied', dict(done), 'refused', refused, 'unapplied', [e['net'] for e in edits if not e.get('done')])
    return 0 if not refused and all(e.get('done') for e in edits) else 1


def _skel(path):
    """DEF with every routing RECT / NEW-RECT stub removed, per net: terminals + header; for the netlist-equality check"""
    comps, nets, cur = [], {}, None; sect = None
    for ln in open(path):
        if ln.startswith('COMPONENTS'): sect = 'c'
        elif ln.startswith('NETS ') : sect = 'n'
        elif ln.startswith('END '): sect = None
        if sect == 'c': comps.append(ln)
        elif sect == 'n':
            m = NET_START.match(ln)
            if m: cur = m.group(1); nets[cur] = []
            if cur and '(' in ln and not re.search(r'(ROUTED|NEW|\+)', ln): nets[cur].append(ln.strip())
    return comps, nets


def cmd_verify(a):
    ca, na = _skel(a.before); cb, nb = _skel(a.after)
    if ca != cb or na.keys() != nb.keys(): print('FAIL components/net set differ'); return 1
    bad = [n for n in na if na[n] != nb[n]]
    if bad: print('FAIL terminal lists differ', bad[:5]); return 1
    print('OK netlist identical:', len(ca), 'component lines,', len(na), 'nets'); return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest='cmd', required=True)
    c = sp.add_parser('classify'); c.add_argument('--geom', required=True); c.add_argument('--out', required=True)
    c = sp.add_parser('plan'); c.add_argument('--geom', required=True); c.add_argument('--out', required=True)
    c = sp.add_parser('apply'); c.add_argument('--def', dest='def_', required=True); c.add_argument('--edits', required=True); c.add_argument('--out', required=True)
    c = sp.add_parser('verify'); c.add_argument('--before', required=True); c.add_argument('--after', required=True)
    a = p.parse_args(argv)
    return {'classify': cmd_classify, 'plan': cmd_plan, 'apply': cmd_apply, 'verify': cmd_verify}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
