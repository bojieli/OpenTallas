"""Disjoint supply regions for CORE VDD and declared PHY supplies.

Uses one die-phase pattern for all pieces. Same-net overlapping domain halos are
united before PDN generation; the CORE grid occupies their exact complement.
OpenROAD voltage regions: https://openroad.readthedocs.io/en/latest/main/src/pdn/README.html
"""
import json


PG_MODEL_ENV = "OT_DIE_PG_MODEL"


def no_die_m8m9(die):
    """True when the die PG model has no M8/M9 straps: the plan is a stack-13 die (schema.is_stack13_die: die_layers M12/M13), or the KIT switches the
    model with $OT_DIE_PG_MODEL=stack13 (a die whose FLOW is stack-13 -- die_stack13_grt.py / die_pg_stack13.py -- while its plan still lists M8/M9
    die layers: the HEAD plan; COORD 12-23: no plan field, the plan digest of every bound kit must not change).  Default (unset): today's behaviour."""
    import os
    import schema
    return schema.is_stack13_die(die.get('layer_budget')) or os.environ.get(PG_MODEL_ENV, '').strip().lower() == 'stack13'


def stack13_rows(die, rows):
    """the plan PG rows that exist on the die: a stack-13 die (schema.is_stack13_die) has NO die M8/M9 power straps
    (die_stack13_grt.py deletes every die M8/M9 obstruction, die_pg_stack13.py writes only M12/M13 stripes + the supply
    pins' pad stacks), so the model drops the plan rows on M8/M9.  Any other die: rows unchanged (same list object)."""
    if not no_die_m8m9(die):
        return rows
    return [g for g in rows if g.get('layer') not in ('M8', 'M9')]


def regions(die):
    w,h=die['outline_um']; ds=die.get('pg',{}).get('domains',[])
    xs=sorted({0.,w,*[max(0,min(w,d['rect_um'][i])) for d in ds for i in (0,2)]})
    ys=sorted({0.,h,*[max(0,min(h,d['rect_um'][i])) for d in ds for i in (1,3)]})
    strips=[]
    for y0,y1 in zip(ys,ys[1:]):
        row=[]
        for x0,x1 in zip(xs,xs[1:]):
            x,y=(x0+x1)/2,(y0+y1)/2
            hit=[d for d in ds if d['rect_um'][0]<=x<d['rect_um'][2] and d['rect_um'][1]<=y<d['rect_um'][3]]
            keys={(tuple(d['nets']),json.dumps(stack13_rows(die,d['grid']),sort_keys=True)) for d in hit}
            if len(keys)>1:raise ValueError('Overlapping PHY domains have different supplies or mesh contracts')
            if hit:power,ground=hit[0]['nets'];grid=stack13_rows(die,hit[0]['grid'])
            else:power,ground='VDD','VSS';grid=stack13_rows(die,die['pg']['grid'])
            key=(power,ground,json.dumps(grid,sort_keys=True))
            if row and row[-1][0]==key and row[-1][1][2]==x0:row[-1][1][2]=x1
            else:row.append((key,[x0,y0,x1,y1]))
        strips+=row
    out=[]
    for key,r in strips:
        prior=next((q for q in out if q['key']==key and q['rect_um'][0]==r[0] and q['rect_um'][2]==r[2] and q['rect_um'][3]==r[1]),None)
        if prior:prior['rect_um'][3]=r[3]
        else:out.append(dict(key=key,nets=list(key[:2]),grid=json.loads(key[2]),rect_um=r))
    return [{k:v for k,v in q.items() if k!='key'} for q in out]


# ------------------------------------------------------------------ ONE PDN RULE (COORD 10-26 13:13, lane PDN-ONE)
# The plan's PG rows (die.pg.grid / domain grids: layer, width, pitch, offset from the DIE origin, nets order) are the
# single source of every real PDN script (pdn_tcl, die_trial.psm_pdn_tcl, gen_phys.die_pdn_tcl) and of the die_infra
# PG model.  Stripe centres sit on the die lattice  offset + n * pitch/2, net = nets[n % 2], in every region; each
# region's add_pdn_stripe gets the first lattice stripe that fits inside the region as its -offset (from the region's
# lower edge, exact dbu) and that stripe's net as -starts_with, so no region drifts off phase or swaps parity.
# model_rects() reproduces pdngen (OpenROAD 26Q3) on those scripts, measured with pdn_model_match.py:
#   - a stripe is made only when it lies fully inside its region box;
#   - a stripe end on the core (= die) boundary stays at the boundary; an end on an inner region edge is trimmed to
#     the outer edge of the last same-net orthogonal stripe of the same grid it crosses (pdngen trims dangling
#     metal back to its last via); a stripe with an inner end and no same-net crossing is removed.
DBU = 1000
# preferred directions: M1-M9 as asap7_tech_1x_201209.lef; M10-M13 (the die's 13-layer stack) as DIRECTION in
# physical/common_flow/stack13/stack13.lef (M10 HORIZONTAL, M11 VERTICAL, M12 HORIZONTAL, M13 VERTICAL).  Only DIE power
# rows (die.pg.grid / die.pg.domains[].grid) may name M10-M13; a type kit never generates metal there.
DIRS = {'M1': 'V', 'M2': 'H', 'M3': 'V', 'M4': 'H', 'M5': 'V', 'M6': 'H', 'M7': 'V', 'M8': 'H', 'M9': 'V',
        'M10': 'H', 'M11': 'V', 'M12': 'H', 'M13': 'V'}


def _d(x):
    return int(round(float(x) * DBU))


def _u(v):
    """exact um text of an integer dbu value (never %g: 6 significant digits moved 13328.36 to 13328.4)."""
    t = f"{v / DBU:.3f}".rstrip('0').rstrip('.')
    return t if t not in ('', '-0') else '0'


def row_spec(s, rect, nets):
    """one plan PG row in one region rect (dbu) -> dict(layer, V, w, pitch, half, lo, hi, offset (from lo), start, other)
    or None when no lattice stripe fits.  nets = the row's own order (s['nets'], else the region's (power, ground))."""
    nets = list(s.get('nets') or nets)
    if len(nets) != 2:
        raise ValueError(f"PG row {s['layer']}: pdngen stripes alternate exactly one power and one ground net, got {nets}")
    if s['layer'] not in DIRS:
        raise ValueError(f"PG row {s['layer']}: no preferred direction known (pg_regions.DIRS has {sorted(DIRS, key=lambda k: int(k[1:]))}); "
                         f"add the layer's DIRECTION from the stack LEF, or remove the row")
    V = DIRS[s['layer']] == 'V'
    lo, hi = (rect[0], rect[2]) if V else (rect[1], rect[3])
    w, pitch, off = _d(s['width_um']), _d(s['pitch_um']), _d(s['offset_um'])
    if pitch % 2:
        raise ValueError(f"PG row {s['layer']}: pitch {s['pitch_um']} is not an even number of dbu")
    half = pitch // 2
    n0 = -(-(2 * lo + w - 2 * off) // pitch)          # first lattice index with centre - w/2 >= lo
    c0 = off + n0 * half
    if 2 * c0 + w > 2 * hi:
        return None
    return dict(layer=s['layer'], V=V, w=w, pitch=pitch, half=half, lo=lo, hi=hi, offset=c0 - lo,
                start=nets[n0 % 2], other=nets[(n0 + 1) % 2])


def plan_regions(die, grid=None):
    """[(name, rect_dbu, (power, ground), [row_spec ...], layers)] -- the regions pdn_tcl emits, in order.  A plan
    without domains is one region = the die.  grid overrides die.pg.grid (infra_pg sized grid)."""
    if grid is not None:
        die = dict(die, pg=dict(die.get('pg', {}), grid=grid))
    out = []
    for k, r in enumerate(regions(die)):
        rect = [_d(x) for x in r['rect_um']]
        specs = [row_spec(s, rect, r['nets']) for s in r['grid']]
        out.append((f'ot_pg_{k}', rect, tuple(r['nets']), specs, [s['layer'] for s in r['grid']]))
    return out


def stripe_tcl(grid_name, spec):
    """add_pdn_stripe for one row_spec (offset from the region / core lower edge, exact dbu, explicit parity)."""
    typ = 'GROUND' if spec['start'] == 'VSS' else 'POWER'
    return (f"add_pdn_stripe -grid {grid_name} -layer {spec['layer']} -width {_u(spec['w'])} -pitch {_u(spec['pitch'])} "
            f"-offset {_u(spec['offset'])} -spacing {_u(spec['half'] - spec['w'])} -starts_with {typ}")


def core_stripes_tcl(die, grid_name, grid=None):
    """the add_pdn_stripe lines of a plain CORE grid over the whole die (plans without domains): same lattice rule."""
    W, H = die['outline_um']
    g = stack13_rows(die, grid if grid is not None else die.get('pg', {}).get('grid', []))
    rect = [0, 0, _d(W), _d(H)]
    return [stripe_tcl(grid_name, sp) for sp in (row_spec(s, rect, ('VDD', 'VSS')) for s in g) if sp]


def _lattice(sp):
    """[(net, centre)] of the stripes pdngen makes for one row_spec (fully inside lo..hi)."""
    out, c, j = [], sp['lo'] + sp['offset'], 0
    while 2 * c + sp['w'] <= 2 * sp['hi']:
        out.append((sp['start'] if j % 2 == 0 else sp['other'], c))
        c += sp['half']
        j += 1
    return out


def model_rects(die, grid=None, core=None):
    """[(net, layer, x0, y0, x1, y1)] in dbu: the exact pdngen result of pdn_tcl(die) (see the ONE PDN RULE note)."""
    W, H = die['outline_um']
    return apply_gaps(die, region_model(plan_regions(die, grid), core or (0, 0, _d(W), _d(H))))


def rows_regions(rows):
    """plan_regions tuples back from die_infra.pg_grid region rows (row['region'], row['rect_um'], row['nets'])."""
    out, by = [], {}
    for g in rows:
        k = g['region']
        if k not in by:
            by[k] = (k, [_d(x) for x in g['rect_um']], tuple(g['region_nets']), [], [])
            out.append(by[k])
        _k, rect, nets, specs, layers = by[k]
        specs.append(row_spec(g, rect, nets))
        layers.append(g['layer'])
    return out


def halo(w):
    """pdngen's spacing halo (dbu) for a long M8/M9 stripe of width w (dbu): asap7_tech_1x_201209.lef SPACINGTABLE,
    last parallel-run column (same table as die_infra.pg_spacing)."""
    return 1000 if w >= 999.75 else 500 if w >= 499.75 else 40


def _pieces(sp, rect, others, core):
    """pieces of every lattice stripe of row_spec sp in region rect after pdngen's cut against the other regions'
    grid obstructions (each region box, bloated by this stripe's own spacing halo; a cut that leaves less than the
    full width drops that run).  -> [dict(net, c, lo, hi, blo, bhi)] (blo/bhi: end lies on the core boundary)."""
    V, w = sp['V'], sp['w']
    h = halo(w)
    A0, A1 = (rect[1], rect[3]) if V else (rect[0], rect[2])
    C0, C1 = (core[1], core[3]) if V else (core[0], core[2])
    out = []
    for net, c in _lattice(sp):
        a, b = c - w / 2, c + w / 2
        cuts = []
        for q in others:
            q0, q1, p0, p1 = (q[0], q[2], q[1], q[3]) if V else (q[1], q[3], q[0], q[2])
            if q0 - h < b and a < q1 + h and p0 - h < A1 and A0 < p1 + h:
                cuts.append((p0 - h, p1 + h))
        lo = A0
        for c0, c1 in sorted(cuts):
            if c1 <= lo:
                continue
            if c0 > lo:
                out.append(dict(net=net, c=c, lo=lo, hi=min(c0, A1)))
            lo = max(lo, c1)
            if lo >= A1:
                break
        if lo < A1:
            out.append(dict(net=net, c=c, lo=lo, hi=A1))
    for q in out:
        q['blo'], q['bhi'] = q['lo'] == C0, q['hi'] == C1
    return [q for q in out if q['hi'] > q['lo']]


def region_model(regs, core):
    """pdngen model of plan_regions tuples on core box core (dbu) -> [(net, layer, x0, y0, x1, y1)] in dbu.
    (1) lattice stripes fully inside the region; (2) cut by the other regions' boxes + spacing halo; (3) vias where
    same-net pieces of consecutive layers of the same grid overlap; (4) trim: a piece with < 2 vias is removed, the
    others are cut back to their outermost via on every end that is not on the core boundary; (5) a piece left
    without a via to a surviving piece is not written (pdngen writes only shapes with DB connectivity)."""
    import bisect
    out = []
    boxes = [r[1] for r in regs]
    for ri, (_name, rect, _nets, specs, layers) in enumerate(regs):
        others = [b for k, b in enumerate(boxes) if k != ri]
        rows = [(sp, _pieces(sp, rect, others, core)) for sp in specs if sp]
        for sp, ps in rows:
            for q in ps:
                q['w'] = sp['w']
        # orthogonal neighbours per row (add_pdn_connect between consecutive rows of the grid)
        nb = [[j for j in (i - 1, i + 1) if 0 <= j < len(rows) and rows[j][0]['V'] != rows[i][0]['V']
               and abs(layers.index(rows[j][0]['layer']) - layers.index(rows[i][0]['layer'])) == 1]
              for i in range(len(rows))]
        index = {}
        for i, (sp, ps) in enumerate(rows):
            for net in {q['net'] for q in ps}:
                lst = sorted((q for q in ps if q['net'] == net), key=lambda q: q['c'])
                index[(i, net)] = ([q['c'] for q in lst], lst)

        def crossings(i, p, alive=None):
            """[(along_lo, along_hi)] via spans of piece p of row i (with surviving pieces only when alive)."""
            res = []
            for j in nb[i]:
                cs, lst = index.get((j, p['net']), ([], []))
                wq = rows[j][0]['w']
                k0 = bisect.bisect_left(cs, p['lo'] - wq / 2)
                k1 = bisect.bisect_right(cs, p['hi'] + wq / 2)
                pa, pb = p['c'] - p['w'] / 2, p['c'] + p['w'] / 2
                for q in lst[k0:k1]:
                    if alive is not None and id(q) not in alive:
                        continue
                    s0, s1 = max(p['lo'], q['c'] - wq / 2), min(p['hi'], q['c'] + wq / 2)
                    if s0 < s1 and q['lo'] < pb and pa < q['hi']:
                        res.append((s0, s1))
            return res
        new = {}
        for i, (sp, ps) in enumerate(rows):
            for p in ps:
                v = crossings(i, p)
                if len(set(v)) < 2:
                    continue
                new[id(p)] = (p['lo'] if p['blo'] else min(x for x, _ in v), p['hi'] if p['bhi'] else max(x for _, x in v))
        alive = set(new)
        for i, (sp, ps) in enumerate(rows):
            for p in ps:
                if id(p) not in alive or not crossings(i, p, alive):
                    continue
                lo, hi = new[id(p)]
                a, b = p['c'] - sp['w'] / 2, p['c'] + sp['w'] / 2
                out.append((p['net'], sp['layer']) + ((a, lo, b, hi) if sp['V'] else (lo, a, hi, b)))
    return out


# ------------------------------------------------------------------ PG GAPS (die.pg.domains[].gaps_um)
# A gap {layer: M8|M9, rect_um: [x0, y0, x1, y1]} (die um) removes the stripes of that domain's own grid on that layer inside the
# rect over the FULL stripe width (the rect's extent ALONG the stripe is cut out; the stripe's cross-extent need only touch it).
# pdngen has no such switch, so pdn_tcl appends a wrapper that runs the cut right after pdngen (gaps_tcl); the die_m8_stripes
# model and model_rects apply the same cut.  A gap must leave both stripe pieces on a same-net crossing of the other layer
# (M9 for M8, M8 for M9): otherwise the cut would isolate a piece from the vias that power it (gap_errors).
GAP_LAYERS = ('M8', 'M9')
GAP_OTHER = {'M8': 'M9', 'M9': 'M8'}


def cut_span(lo, hi, g0, g1):
    """[(lo, hi)] pieces of the span lo..hi left after removing g0..g1 (the span is kept whole when the gap does not overlap it)."""
    if g1 <= lo or g0 >= hi:
        return [(lo, hi)]
    return ([(lo, g0)] if g0 > lo else []) + ([(g1, hi)] if hi > g1 else [])


def domain_gaps(die):
    """[(domain, index, layer, rect_um)] of every die.pg.domains[].gaps_um entry in plan order ([] when none)."""
    out = []
    for d in die.get('pg', {}).get('domains', []) or []:
        for j, g in enumerate(d.get('gaps_um') or []):
            out.append((d, j, g.get('layer'), g.get('rect_um')))
    return out


def gap_errors(die):
    """[str] errors of die.pg.domains[].gaps_um: bad layer / rect, rect not inside the domain rect, no grid row of the layer in the
    domain, or a stripe the gap cuts that has no same-net stripe of the other layer on one side of the gap (named by side).
    A stack-13 die has no die M8/M9 stripes: nothing to cut, nothing to check."""
    errs = []
    gaps = domain_gaps(die)
    if not gaps or no_die_m8m9(die):
        return errs
    for d, j, layer, r in gaps:
        tag = f"die.pg.domains[{d['name']}].gaps_um[{j}]"
        if layer not in GAP_LAYERS:
            errs.append(f"{tag}: layer {layer!r} must be one of {list(GAP_LAYERS)}")
            continue
        if not (isinstance(r, (list, tuple)) and len(r) == 4) or not r[0] < r[2] or not r[1] < r[3]:
            errs.append(f"{tag}: rect_um {r} must be [x0, y0, x1, y1] with x0 < x1 and y0 < y1")
            continue
        dr = d['rect_um']
        if r[0] < dr[0] or r[1] < dr[1] or r[2] > dr[2] or r[3] > dr[3]:
            errs.append(f"{tag}: {layer} rect {list(r)} is not inside the domain rect {list(dr)}")
            continue
        rows = {s['layer']: s for s in d['grid']}
        if layer not in rows:
            errs.append(f"{tag}: domain grid has no {layer} row, nothing to cut")
            continue
        rect = [_d(x) for x in dr]
        sp = row_spec(rows[layer], rect, d['nets'])
        other = GAP_OTHER[layer]
        sp2 = row_spec(rows[other], rect, d['nets']) if other in rows else None
        V = DIRS[layer] == 'V'                               # stripes run along y when V: the cut is along y
        a0, a1 = (_d(r[1]), _d(r[3])) if V else (_d(r[0]), _d(r[2]))        # gap extent along the stripe
        c0, c1 = (_d(r[0]), _d(r[2])) if V else (_d(r[1]), _d(r[3]))        # gap extent across the stripe
        lo = rect[1] if V else rect[0]
        hi = rect[3] if V else rect[2]
        side = ('bottom', 'top') if V else ('left', 'right')
        crossings = _lattice(sp2) if sp2 else []
        w2 = sp2['w'] if sp2 else 0
        for net, c in (_lattice(sp) if sp else []):
            if not (c + sp['w'] / 2 > c0 and c - sp['w'] / 2 < c1):
                continue                                   # this stripe does not touch the gap
            lowok = any(n == net and q - w2 / 2 >= lo and q + w2 / 2 <= a0 for n, q in crossings)
            highok = any(n == net and q + w2 / 2 <= hi and q - w2 / 2 >= a1 for n, q in crossings)
            for ok, sd in ((lowok, side[0]), (highok, side[1])):
                if not ok:
                    errs.append(f"{tag}: {layer} rect {list(r)} cuts the {net} stripe at {_u(c)} um (die lattice) but no same-net "
                                f"{other} crossing of domain {d['name']} lies on its {sd} side (inside the domain, clear of the gap)")
    return errs


def gap_cuts(die):
    """[(layer, nets, domain_rect_dbu, gap_rect_dbu)] of the gaps that act on this die (empty for a stack-13 die)."""
    if no_die_m8m9(die):
        return []
    return [(layer, list(d['nets']), [_d(x) for x in d['rect_um']], [_d(x) for x in r])
            for d, _j, layer, r in domain_gaps(die)]


def apply_gaps(die, rects):
    """region_model output with every gap cut out of the domain stripes it overlaps."""
    cuts = gap_cuts(die)
    if not cuts:
        return rects
    out = []
    for net, layer, x0, y0, x1, y1 in rects:
        pieces = [(x0, y0, x1, y1)]
        for gl, nets, _dr, g in cuts:
            if gl != layer or net not in nets:
                continue
            V = DIRS[layer] == 'V'
            nxt = []
            for p in pieces:
                if not (p[0] < g[2] and g[0] < p[2] and p[1] < g[3] and g[1] < p[3]):   # a stripe over the gap is the domain's own (merged same-supply regions run on)
                    nxt.append(p)
                elif V:
                    nxt += [(p[0], a, p[2], b) for a, b in cut_span(p[1], p[3], g[1], g[3])]
                else:
                    nxt += [(a, p[1], b, p[3]) for a, b in cut_span(p[0], p[2], g[0], g[2])]
            pieces = nxt
        out += [(net, layer) + p for p in pieces]
    return out


GAPS_PROC_TCL = """# OT_PG_GAPS: die.pg.domains[].gaps_um (pg_regions.gap_cuts).  pdngen has no gap switch: the cut runs right after pdngen.
if {[llength [info commands ot_pdngen_pre_gaps]] == 0} { rename pdngen ot_pdngen_pre_gaps }
proc ot_pg_gaps_cut {} {
  global ot_pg_gaps
  set b [ord::get_db_block]
  set n_cut 0
  foreach gap $ot_pg_gaps {
    lassign $gap layer nets X0 Y0 X1 Y1
    set vert [expr {$layer in {M1 M3 M5 M7 M9 M11 M13}}]
    foreach net $nets {
      set nn [$b findNet $net]
      if {$nn eq "NULL" || $nn eq ""} continue
      foreach sw [$nn getSWires] {
        foreach s [$sw getWires] {
          if {[$s xMax] <= $X0 || [$s xMin] >= $X1 || [$s yMax] <= $Y0 || [$s yMin] >= $Y1} continue
          if {[$s isVia]} {
            set hit 0
            foreach v [list [$s getTechVia] [$s getBlockVia]] {
              if {$v eq "NULL" || $v eq ""} continue
              if {$layer in [list [[$v getTopLayer] getName] [[$v getBottomLayer] getName]]} { set hit 1 }
            }
            if {$hit} { odb::dbSBox_destroy $s; incr n_cut }
            continue
          }
          if {[[$s getTechLayer] getName] ne $layer} continue
          set a [$s xMin]; set bb [$s yMin]; set c [$s xMax]; set d [$s yMax]
          set lay [$s getTechLayer]; set st [$s getWireShapeType]
          odb::dbSBox_destroy $s
          incr n_cut
          if {$vert} {
            if {$bb < $Y0} { odb::dbSBox_create $sw $lay $a $bb $c $Y0 $st }
            if {$d > $Y1} { odb::dbSBox_create $sw $lay $a $Y1 $c $d $st }
          } else {
            if {$a < $X0} { odb::dbSBox_create $sw $lay $a $bb $X0 $d $st }
            if {$c > $X1} { odb::dbSBox_create $sw $lay $X1 $bb $c $d $st }
          }
        }
      }
    }
  }
  puts "OT_PG_GAPS shapes_cut=$n_cut"
}
proc pdngen {args} {
  uplevel 1 [list ot_pdngen_pre_gaps {*}$args]
  ot_pg_gaps_cut
}
"""


def gaps_tcl(die):
    """the PDN script tail of the plan's gaps ('' when it has none): the gap list in dbu + the pdngen wrapper that cuts after it."""
    cuts = gap_cuts(die)
    if not cuts:
        return ''
    rows = ['  {' + ' '.join([layer, '{' + ' '.join(nets) + '}'] + [str(v) for v in g]) + '}' for layer, nets, _dr, g in cuts]
    return 'set ot_pg_gaps {\n' + '\n'.join(rows) + '\n}\n' + GAPS_PROC_TCL


def region_class(die, parts=None, grid=None):
    """GENBUG-3 (FABLE-TRIAGE-HEADKV s12): per region (name, rect_dbu, n_parts, has_H, has_V, verdict).  A region forms a
    crossing when its own stripe specs hold >= 1 horizontal and >= 1 vertical stripe (row_spec is None when none fits).
    verdict: 'emit' (crossing), 'skip' (no crossing, 0 partition centres in the box), 'fail' (no crossing, holds a partition).
    parts = [(x0, y0, x1, y1) um] of every partition instance; None = no partition info -> every region 'emit'."""
    out = []
    for name, rect, nets, specs, layers in plan_regions(die, grid):
        hv = {True: False, False: False}
        for sp in specs:
            if sp:
                hv[sp['V']] = True
        n = None
        if parts is not None:
            n = 0
            for p in parts:
                cx, cy = _d((p[0] + p[2]) / 2), _d((p[1] + p[3]) / 2)
                if rect[0] <= cx < rect[2] and rect[1] <= cy < rect[3]:
                    n += 1
        ok = hv[True] and hv[False]
        verdict = 'emit' if (ok or n is None) else ('skip' if n == 0 else 'fail')
        out.append((name, rect, n, hv[False], hv[True], verdict))
    return out


def pdn_tcl(die,loads=(),parts=None):
    """Emit top meshes and optional (instance, power_net) abstract M7 connections.  parts = partition rects (um): regions
    that cannot hold an H and a V stripe are skipped when they hold no partition (OT_PG_REGION_SKIP) and are a plan error
    when they do (GENBUG-3)."""
    rs=regions(die)
    skip=set()
    if parts is not None:
        for name,rect,n,h,v,verdict in region_class(die,parts):
            if verdict=='fail':
                raise ValueError(f"PG region {name} {rect} holds {n} partition(s) but cannot form an H and V stripe crossing")
            if verdict=='skip':
                skip.add(name)
                import sys
                print(f"OT_PG_REGION_SKIP {name} {(rect[2]-rect[0])/DBU:g} {(rect[3]-rect[1])/DBU:g} no_crossing",file=sys.stderr)
    loads=[q if isinstance(q,dict) else dict(inst=q[0],net=q[1],pin='VDD',rects=[[q[2][0],q[2][1],q[2][0]+1e-6,q[2][1]+1e-6]]) for q in loads]
    t=['set b [ord::get_db_block]', 'set dbu [[ord::get_db_tech] getDbUnitsPerMicron]']
    for net in sorted({n for r in rs for n in r['nets']}):
        typ='GROUND' if net=='VSS' else 'POWER'
        t += [f'set n [$b findNet {net}]',f'if {{$n eq "NULL"}} {{ set n [odb::dbNet_create $b {net}] }}',f'$n setSigType {typ}; $n setSpecial']
    for q in loads:
        inst,net,pin=q['inst'],q['net'],q['pin']
        flag='ground' if net=='VSS' else 'power'
        t += [f'add_global_connection -net {{{net}}} -inst_pattern {{^{inst}$}} -pin_pattern {{^{pin}$}} -{flag}',f'add_global_connection -net {{VSS}} -inst_pattern {{^{inst}$}} -pin_pattern {{^VSS$}} -ground']
    secondary=sorted({r['nets'][0]for r in rs}-{'VDD'})
    t += ['global_connect', 'set_voltage_domain -name Core -power VDD -ground VSS'+(' -secondary_power {'+' '.join(secondary)+'}' if secondary else '')]
    # ONE PDN RULE: exact dbu region boxes, per-row offset + parity from the die lattice (plan_regions / row_spec)
    for name,rect,(p,g),specs,layers in plan_regions(die):
        if name in skip:
            t.append(f'# OT_PG_REGION_SKIP {name} no_crossing'); continue
        t += [f'set region [odb::dbRegion_create $b {name}]',f'odb::dbBox_create $region '+' '.join(f'[expr {{round({_u(x)}*$dbu)}}]' for x in rect),f'set_voltage_domain -name {name} -region {name} -power {p} -ground {g}',f'define_pdn_grid -name {name} -voltage_domains {{{name}}}']
        t += [stripe_tcl(name,sp) for sp in specs if sp]
        for a,b in zip(layers,layers[1:]):t.append(f"add_pdn_connect -grid {name} -layers {{{a} {b}}}")
    if loads:
        t += ['set ot_pg_pin_rects {']
        for q in loads:
            for r in q['rects']:
                t.append('  {'+q['net']+' '+' '.join(f'{x:.4f}'for x in r)+'}')
        t += ['}']
        t += [PIN_VIAS_TCL]
    gt=gaps_tcl(die)
    if gt:t.append(gt.rstrip('\n'))
    return '\n'.join(t)+'\n'


def overlap(a,b):
    return a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]


def lef_pg_pins(text):
    import re
    pins={}
    for match in re.finditer(r'(?ms)^[ \t]*PIN[ \t]+(\S+)[ \t]*\n(.*?)^[ \t]*END[ \t]+\1[ \t]*$',text):
        name=match[1];body=match[2]
        use=re.search(r'\bUSE\s+(POWER|GROUND)\s*;',body)
        if not use:continue
        layer=None;rects=[]
        for line in body.splitlines():
            lm=re.search(r'\bLAYER\s+(\S+)\s*;',line)
            if lm:layer=lm[1]
            rm=re.search(r'\bRECT\s+([-\d.eE+]+)\s+([-\d.eE+]+)\s+([-\d.eE+]+)\s+([-\d.eE+]+)\s*;',line)
            if rm and layer:rects.append((layer,[float(rm[i])for i in range(1,5)]))
        pins[name]=dict(use=use[1],rects=rects)
    return pins


def resolve_loads(P,views,mapping):
    """Map real exposed PG pins. Never turn a mixed partition's entire VDD into PHY."""
    from pathlib import Path
    overrides=mapping.get('instances',{})
    unknown=set(overrides)-set(P.parts)
    if unknown:raise ValueError('PG map has unknown instances: '+', '.join(sorted(unknown)))
    loads=[];pgcache={}
    allowed={'VDD','VSS'}|{n for d in P.die.get('pg',{}).get('domains',[])for n in d['nets']}
    for inst in sorted(P.parts):
        tn=P.parts[inst]['type'];module=P.types[tn]['module']
        f=Path(views)/tn/(module+'.lef')
        if not f.is_file():raise ValueError(f'PG map requires actual abstract: {f}')
        if f not in pgcache:pgcache[f]=lef_pg_pins(f.read_text())
        pins=pgcache[f]
        nets={n:n for n in ['VDD','VSS','VDDPHY'] if n in pins}
        nets.update(overrides.get(inst,{}))
        for pin,net in nets.items():
            if net not in allowed:raise ValueError(f'{inst}/{pin}: undeclared supply net {net}')
            if pin not in pins:raise ValueError(f'{inst}: mapped supply pin {pin} absent from {f}; regenerate a truthful power interface before regional assembly')
            if pins[pin]['use']!=('GROUND' if net=='VSS' else 'POWER'):
                raise ValueError(f'{inst}/{pin}: PG USE incompatible with net {net}')
            rects=[]
            for layer,r in pins[pin]['rects']:
                if layer!='M7':continue
                a=P.to_die(inst,r[:2]);b=P.to_die(inst,r[2:]);rects.append([min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])])
            if not rects:raise ValueError(f'{inst}/{pin}: no exposed M7 PG geometry for the M8/M9 assembly mesh')
            loads.append(dict(inst=inst,pin=pin,net=net,rects=rects))
    for d in P.die.get('pg',{}).get('domains',[]):
        if not any(q['net']==d['nets'][0] and any(overlap(r,d['rect_um'])for r in q['rects'])for q in loads):
            raise ValueError(f"{d['name']}: no exposed {d['nets'][0]} power pin intersects its declared PHY region; existing CORE VDD pins cannot stand in for it")
    for q in loads:
        if q['net']!='VDD':continue
        for d in P.die.get('pg',{}).get('domains',[]):
            if d['nets'][0]!='VDD' and any(overlap(r,d['rect_um'])for r in q['rects']):
                raise ValueError(f"{q['inst']}/{q['pin']}: CORE VDD pin metal enters {d['name']} PHY region; use a truthful split PG abstract")
    return loads


def split_phy_pins(P,tn,text,io):
    """-> (text, type-frame PHY boxes): a planned abstract of a type that holds a declared PHY supply window publishes
    that supply as its own VDDPHY pin (the M7 VDD stripes inside the window) instead of core VDD everywhere.  Without
    it the die's VDDPHY net has NO macro terminal (HEAD whole-die extraction 12-04: 4 VDDPHY components, 0 pins).
    Types without a window come back unchanged with no boxes."""
    import re,json
    domains=P.die.get('pg',{}).get('domains',[])
    io_by_name={q['name']:q for q in io}
    per=[]
    for inst,p in P.parts.items():
        if p['type']!=tn:continue
        boxes=[]
        for d in domains:
            for name in d.get('io',[]):
                win=io_by_name.get(name)
                if not win or win.get('part')!=inst:continue
                # The containing partition's PG pin is split at the declared
                # domain boundary; the physical PHY body remains explicit in IO.
                a=P.rect(inst);b=d['rect_um'];r=[max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3])]
                if r[0]>=r[2]or r[1]>=r[3]:continue
                u=P.to_type(inst,r[:2]);v=P.to_type(inst,r[2:]);boxes.append([min(u[0],v[0]),min(u[1],v[1]),max(u[0],v[0]),max(u[1],v[1])])
        per.append((inst,sorted([[round(x,4)for x in b]for b in boxes])))
    if not per or not any(boxes for _,boxes in per):return text,[]
    sigs={json.dumps(boxes)for _,boxes in per}
    if len(sigs)!=1:raise ValueError(f'{tn}: per-instance PHY PG regions differ; cannot invent variants of a hardened type')
    boxes=per[0][1];pins=lef_pg_pins(text);vdd=pins.get('VDD')
    if not vdd:raise ValueError(f'{tn}: prototype needs existing CORE VDD interface')
    def subtract(r,b):
        if not overlap(r,b):return[r]
        x0,y0,x1,y1=r;u0,v0,u1,v1=b;out=[]
        if x0<u0:out.append([x0,y0,min(u0,x1),y1])
        if x1>u1:out.append([max(u1,x0),y0,x1,y1])
        a,c=max(x0,u0),min(x1,u1)
        if a<c and y0<v0:out.append([a,y0,c,min(v0,y1)])
        if a<c and y1>v1:out.append([a,max(v1,y0),c,y1])
        return[q for q in out if q[0]<q[2]and q[1]<q[3]]
    core=[];phy=[]
    for layer,r in vdd['rects']:
        cuts=[r]
        for b in boxes:
            # Keep a physical PG isolation gap between unrelated power pins.
            cuts=[a for q in cuts for a in subtract(q,[b[0]-.096,b[1]-.096,b[2]+.096,b[3]+.096])]
            if layer=='M7' and overlap(r,b):phy.append([layer,[max(r[0],b[0]),max(r[1],b[1]),min(r[2],b[2]),min(r[3],b[3])]])
        core +=[(layer,q)for q in cuts]
    if not core:
        raise ValueError(f'{tn}: declared PHY domain covers the entire containing partition and would erase its CORE VDD interface; specify a truthful smaller PHY footprint or a separately typed PHY-only macro')
    def pin(name,rects,use="POWER"):
        return '\n'.join([f'  PIN {name}','    DIRECTION INOUT ;',f'    USE {use} ;','    PORT']+[f'      LAYER {layer} ;\n        RECT '+ ' '.join(f'{x:.4f}'for x in r)+' ;'for layer,r in rects]+['    END',f'  END {name}'])
    text=re.sub(r'(?ms)^\s*PIN VDD\s*$.*?^\s*END VDD\s*$',lambda _:pin('VDD',[(layer,r)for layer,r in core if layer=='M7'])+'\n'+pin('VDDPHY',phy),text,count=1)
    # Only the external M7 PG interface is exported. The internal M5/M6
    # grid belongs inside the hardened block, not a collection of independent
    # die-level power terminals for PDNSim. No released view is changed.
    text=re.sub(r'(?ms)^\s*PIN VSS\s*$.*?^\s*END VSS\s*$',lambda _:pin('VSS',[(layer,r)for layer,r in pins['VSS']['rects']if layer=='M7'],'GROUND'),text,count=1)
    return text,boxes


def prototype_lef(P,tn,text,io):
    """Add PLANNED PHY PG interface only to a new mock abstract, never a signed view."""
    import re
    text,boxes=split_phy_pins(P,tn,text,io)
    if not boxes:return text
    # The legacy mock has full M7 OBS, including over its PG pins. A planned
    # pin must have a real via landing window; retain the rest of the obstruction.
    def subtract(r,b):
        if not overlap(r,b):return[r]
        x0,y0,x1,y1=r;u0,v0,u1,v1=b;out=[]
        if x0<u0:out.append([x0,y0,min(u0,x1),y1])
        if x1>u1:out.append([max(u1,x0),y0,x1,y1])
        a,c=max(x0,u0),min(x1,u1)
        if a<c and y0<v0:out.append([a,y0,c,min(v0,y1)])
        if a<c and y1>v1:out.append([a,max(v1,y0),c,y1])
        return[q for q in out if q[0]<q[2]and q[1]<q[3]]
    allpins=lef_pg_pins(text)
    opening=[r for q in allpins.values()for layer,r in q['rects']if layer=='M7']
    width,height=P.types[tn]['outline_um'];obs=[[0,0,width,height]]
    for r in opening:obs=[a for q in obs for a in subtract(q,r)]
    def fixobs(match):
        body=match[0]
        replacement='    LAYER M7 ;\n'+'\n'.join('      RECT '+' '.join(f'{x:.4f}'for x in r)+' ;'for r in obs)
        return re.sub(r'(?ms)    LAYER M7 ;\s*RECT[^;]+;',lambda _:replacement,body,count=1)
    text=re.sub(r'(?ms)^  OBS\s*$.*?^  END\s*$',fixobs,text,count=1)
    return '# PLANNED PHY PG PROTOTYPE ONLY: no signoff or released-view claim\n'+text


PIN_VIAS_TCL = r'''
# Explicit same-net PG contacts for a containing macro spanning supply regions.
# Native macro grids select one voltage domain per instance and cannot represent
# this mixed macro. Use the technology's fixed VIA78 in a 2x2 array: 80nm pitch
# exceeds V7 cut32nm+spacing46nm and satisfies the wide-strap multi-cut rule.
proc ot_pg_connect_pins {} {
  global ot_pg_pin_rects
  set block [ord::get_db_block]
  set tech [ord::get_db_tech]
  set dbu [$tech getDbUnitsPerMicron]
  set via [$tech findVia VIA78]
  if {$via eq "NULL"} { error "regional PG needs actual technology VIA78" }
  set metal {}; set wires {}; set done {}; set count 0
  foreach q $ot_pg_pin_rects {
    lassign $q netname ux0 uy0 ux1 uy1
    if {![dict exists $metal $netname]} {
      set boxes {};set net [$block findNet $netname]
      foreach w [$net getSWires] {
        foreach s [$w getWires] {
          if {[$s isVia] || [[$s getTechLayer] getName] ne "M8"} continue
          lappend boxes [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]]
        }
      }
      dict set metal $netname $boxes
      dict set wires $netname [odb::dbSWire_create $net ROUTED]
    }
    set x0 [expr {round($ux0*$dbu)}];set y0 [expr {round($uy0*$dbu)}]
    set x1 [expr {round($ux1*$dbu)}];set y1 [expr {round($uy1*$dbu)}]
    foreach r [dict get $metal $netname] {
      lassign $r a b c d
      set x [expr {round(($x0+$x1)/2.0)}];set y [expr {round(($b+$d)/2.0)}]
      # Entire four-via enclosure must fit real M7 pin and actual same-net M8.
      set vx [expr {round(.056*$dbu)}];set vy [expr {round(.067*$dbu)}]
      set tx [expr {round(.067*$dbu)}];set ty [expr {round(.060*$dbu)}]
      if {$x-$vx<$x0 || $x+$vx>$x1 || $y-$vy<$y0 || $y+$vy>$y1 || $x-$tx<$a || $x+$tx>$c || $y-$ty<$b || $y+$ty>$d} continue
      set key [list $netname $x $y]
      if {[dict exists $done $key]} continue
      dict set done $key 1
      foreach dx {-0.040 0.040} {
        foreach dy {-0.040 0.040} {
          odb::dbSBox_create [dict get $wires $netname] $via [expr {round($x+$dx*$dbu)}] [expr {round($y+$dy*$dbu)}] STRIPE
          incr count
        }
      }
    }
  }
  puts "OT_PG_PIN_VIAS $count"
  if {!$count} {error "regional PG made no actual pin-to-mesh contacts"}
}
'''
