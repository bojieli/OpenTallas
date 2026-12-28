#!/usr/bin/env python3
"""macro_edge_rules.py: generic fix for the macro-edge merged-DRC class (class B).

Problem: detailed-route min-area patch RECTs poke ~1 nm into a hard-macro box beside a different-net pin.  The tech LEF
lacks the 24 nm / prl<44 spacing and EOL keep-out rules, so DRT cannot see the violation; merged real-GDS DRC reports it
(M4.S.5, M5.S.5, Lef58EolKeepOut).

Two opt-in arms, both die/type agnostic (inputs: DEF with placed macros + macro LEFs):
  clip      post-route: trim every routing RECT that pokes <= --max-poke nm into a macro box on an edge, unless the RECT
            touches a pin shape of that macro on that layer (a landing on the pin itself stays).  Only RECT text in
            the DEF changes; every other line is byte-identical (verified by `verify`).
  edge-obs  pre-route kit knob: emit TCL that adds / removes temporary M4 (left/right edges) and M5 (top/bottom edges)
            route blockage strips outside each macro edge, keeping a GAP-wide hole around every pin of that layer,
            so DRT cannot end a wire on the free tracks next to a macro edge.
WARNING: clip is NOT sign-off clean.  drt::check_drc on col_h9_r2 pv858fb2ba (MDRC-RESID 12-05): original DEF 848 markers, clipped 1039
(+191 Corner Spacing, M4 141 / M5 50, none removed): a patch cut flush to the macro edge breaks the tech LEF 40 nm convex-corner rule against
the neighbouring pin.  Use it only with a check_drc multiset diff that shows 0 added; mdrc_resid.py plans edits that model this rule.

usage:
  macro_edge_rules.py clip     --def IN.def --out OUT.def --lef a.lef [--lef b.lef] [--layers M4,M5] [--max-poke 2] [--skip-master M] [--log J]
  macro_edge_rules.py verify   --before IN.def --after OUT.def     (only RECT geometry may differ; counts equal)
  macro_edge_rules.py edge-obs --def IN.def --lef ... --add add.tcl --del del.tcl [--depth-um 0.06] [--gap-um 0.024] [--config-mk config.mk --kit-add /work/add.tcl --kit-del /work/del.tcl]
"""
import argparse, json, re, sys

RECT_RE = re.compile(r'(?P<L>M\d+)(?P<a>\s+\(\s*)(?P<x>-?\d+)(?P<b>\s+)(?P<y>-?\d+)(?P<c>\s*(?:-?\d+\s*)?\)\s+RECT\s+\(\s*)'
                     r'(?P<x1>-?\d+)(?P<s1>\s+)(?P<y1>-?\d+)(?P<s2>\s+)(?P<x2>-?\d+)(?P<s3>\s+)(?P<y2>-?\d+)(?P<e>\s*\))')


def parse_lef(path):
    """-> {master: dict(W,H,pins=[(layer,[x1,y1,x2,y2]) in um])}"""
    out = {}; cur = None; pin = None; layer = None; inobs = False
    for ln in open(path):
        s = ln.replace(';', ' ').split()
        if not s: continue
        if s[0] == 'MACRO': cur = s[1]; out[cur] = dict(W=None, H=None, pins=[]); pin = None; inobs = False
        elif cur is None: continue
        elif s[0] == 'SIZE' and out[cur]['W'] is None: out[cur]['W'] = float(s[1]); out[cur]['H'] = float(s[3])
        elif s[0] == 'PIN': pin = s[1]; inobs = False; layer = None
        elif s[0] == 'OBS': pin = None; inobs = True
        elif s[0] == 'END' and len(s) > 1 and s[1] == pin: pin = None
        elif s[0] == 'END' and len(s) > 1 and s[1] == cur: cur = None
        elif s[0] == 'LAYER': layer = s[1]
        elif s[0] == 'RECT' and pin is not None and layer:
            out[cur]['pins'].append((layer, [float(v) for v in s[1:5]]))
    return out


def parse_def_components(path):
    """-> (dbu_per_um, [(inst, master, x_nm, y_nm, orient)]) using COMPONENTS PLACED/FIXED entries."""
    dbu = 1000; comps = []; inc = False; buf = ''
    for ln in open(path):
        if ln.startswith('UNITS DISTANCE MICRONS'): dbu = int(ln.split()[3])
        if ln.startswith('COMPONENTS'): inc = True; continue
        if ln.startswith('END COMPONENTS'): break
        if inc:
            buf += ' ' + ln.strip()
            if buf.rstrip().endswith(';'):
                m = re.match(r'\s*-\s+(\S+)\s+(\S+).*?\(\s*(-?\d+)\s+(-?\d+)\s*\)\s+(\w+)', buf)
                if m and re.search(r'\+\s*(PLACED|FIXED|COVER)', buf):
                    comps.append((m[1], m[2], int(m[3]) * 1000 // dbu, int(m[4]) * 1000 // dbu, m[5]))
                buf = ''
    return dbu, comps


def xform(rect_um, W, H, orient, ox_nm, oy_nm):
    """LEF-frame rect (um) -> absolute rect (nm) for a DEF orientation."""
    x1, y1, x2, y2 = rect_um
    if orient in ('FN', 'MY'): x1, x2 = W - x2, W - x1
    elif orient in ('FS', 'MX'): y1, y2 = H - y2, H - y1
    elif orient in ('S', 'R180'): x1, x2, y1, y2 = W - x2, W - x1, H - y2, H - y1
    elif orient != 'N': raise SystemExit('unsupported orientation %s' % orient)
    return [round(ox_nm + x1 * 1000), round(oy_nm + y1 * 1000), round(ox_nm + x2 * 1000), round(oy_nm + y2 * 1000)]


def macro_geometry(def_path, lefs, skip_masters=()):
    """-> list of dict(inst, master, box[nm], pins=[(layer, rect nm)])"""
    lib = {}
    for p in lefs: lib.update(parse_lef(p))
    _, comps = parse_def_components(def_path)
    res = []
    for inst, master, x, y, o in comps:
        if master not in lib or master in skip_masters: continue
        g = lib[master]
        if g['W'] is None or not g['pins']: continue   # std cells have no LEF here; blocks with pins only
        box = xform([0, 0, g['W'], g['H']], g['W'], g['H'], o, x, y)
        pins = [(L, xform(r, g['W'], g['H'], o, x, y)) for L, r in g['pins']]
        res.append(dict(inst=inst, master=master, box=box, pins=pins))
    return res


def _ovl(a, b):
    return a[2] > b[0] and b[2] > a[0] and a[3] > b[1] and b[3] > a[1]


def _touch(a, b):
    return a[2] >= b[0] and b[2] >= a[0] and a[3] >= b[1] and b[3] >= a[1]


def _near(a, b, d):
    return a[2] + d > b[0] and b[2] + d > a[0] and a[3] + d > b[1] and b[3] + d > a[1]


def clip_line(ln, macros, layers, max_poke, log, dbu, pin_reach=None):
    k = dbu // 1000 if dbu >= 1000 else 1

    def fix(m):
        L = m['L']
        if L not in layers: return m.group(0)
        x = int(m['x']); y = int(m['y'])
        r = [x + int(m['x1']), y + int(m['y1']), x + int(m['x2']), y + int(m['y2'])]
        rn = [v * 1000 // dbu for v in r]
        for mc in macros:
            bx = mc['box']
            if not _ovl(rn, bx): continue
            if any(l == L and _touch(rn, p) for l, p in mc['pins']): continue   # landing on a pin of this macro
            ov = {'L': rn[2] - bx[0] if rn[0] < bx[0] < rn[2] else None,
                  'R': bx[2] - rn[0] if rn[0] < bx[2] < rn[2] else None,
                  'B': rn[3] - bx[1] if rn[1] < bx[1] < rn[3] else None,
                  'T': bx[3] - rn[1] if rn[1] < bx[3] < rn[3] else None}
            ov = {s: v for s, v in ov.items() if v is not None}
            if pin_reach is not None and not any(l == L and _near(rn, p, pin_reach) for l, p in mc['pins']): continue
            if len(ov) != 1: continue            # fully inside / corner / spanning: not an edge poke
            s, v = next(iter(ov.items()))
            if v > max_poke: continue
            n = list(rn)
            if s == 'L': n[2] = bx[0]
            elif s == 'R': n[0] = bx[2]
            elif s == 'B': n[3] = bx[1]
            else: n[1] = bx[3]
            if n[2] <= n[0] or n[3] <= n[1]: continue
            log.append(dict(layer=L, at=[x, y], old=rn, new=n, edge=s, poke_nm=v, inst=mc['inst']))
            d = dbu / 1000.0
            return '%s%s%d%s%d%s%d%s%d%s%d%s%d%s' % (L, m['a'], x, m['b'], y, m['c'], round(n[0] * d) - x, m['s1'],
                                                     round(n[1] * d) - y, m['s2'], round(n[2] * d) - x, m['s3'], round(n[3] * d) - y, m['e'])
        return m.group(0)
    return RECT_RE.sub(fix, ln)


def cmd_clip(a):
    layers = set(a.layers.split(','))
    macros = macro_geometry(a.def_, a.lef, set(a.skip_master or []))
    dbu, _ = parse_def_components(a.def_)
    log = []
    with open(a.out, 'w') as o:
        for ln in open(a.def_):
            o.write(clip_line(ln, macros, layers, a.max_poke, log, dbu, a.pin_reach) if 'RECT' in ln else ln)
    if a.log: json.dump(log, open(a.log, 'w'))
    print('macros', len(macros), 'patches clipped', len(log))
    if log: print('WARNING clip is not sign-off clean (adds router Corner Spacing markers): require a drt::check_drc diff with 0 added', file=sys.stderr)
    return 0


def _norm(ln):
    return RECT_RE.sub(lambda m: m['L'] + ' RECT', ln)


def cmd_verify(a):
    A = open(a.before).read().splitlines(); B = open(a.after).read().splitlines()
    if len(A) != len(B): print('FAIL line count', len(A), len(B)); return 1
    ch = 0
    for i, (x, y) in enumerate(zip(A, B)):
        if x != y:
            ch += 1
            if _norm(x) != _norm(y): print('FAIL non-RECT difference line', i + 1); return 1
    print('OK lines changed', ch, '(RECT geometry only)'); return 0


def subtract(lo, hi, holes):
    out = [(lo, hi)]
    for p, q in sorted(holes):
        n = []
        for x, y in out:
            if q <= x or p >= y: n.append((x, y)); continue
            if p > x: n.append((x, p))
            if q < y: n.append((q, y))
        out = n
    return [(x, y) for x, y in out if y - x > 1]


def edge_rects(macros, depth_nm, gap_nm, skip_prefix=('ot_rom',)):
    rs = []
    for mc in macros:
        if mc['master'].startswith(skip_prefix): continue
        b = mc['box']; P = mc['pins']
        for side, xa, xb in (('L', b[0] - depth_nm, b[0]), ('R', b[2], b[2] + depth_nm)):
            holes = [(q[1] - gap_nm, q[3] + gap_nm) for l, q in P if l == 'M4' and (q[0] <= b[0] + 50 if side == 'L' else q[2] >= b[2] - 50)]
            rs += [('M4', xa, ya, xb, yb) for ya, yb in subtract(b[1], b[3], holes)]
        for side, ya, yb in (('B', b[1] - depth_nm, b[1]), ('T', b[3], b[3] + depth_nm)):
            holes = [(q[0] - gap_nm, q[2] + gap_nm) for l, q in P if l == 'M5' and (q[1] <= b[1] + 50 if side == 'B' else q[3] >= b[3] - 50)]
            rs += [('M5', xa, ya, xb, yb) for xa, xb in subtract(b[0], b[2], holes)]
    return rs


def cmd_edge_obs(a):
    macros = macro_geometry(a.def_, a.lef)
    rs = edge_rects(macros, round(a.depth_um * 1000), round(a.gap_um * 1000))
    body = ''.join('  lappend ::ot_edge_obs {%s %d %d %d %d}\n' % r for r in rs)
    open(a.add, 'w').write('# GENERATED by macro_edge_rules.py edge-obs: temporary blockages outside macro edges, off pin tracks\n'
        'set ::ot_edge_obs {}\n%sset blk [ord::get_db_block]; set tech [ord::get_db_tech]; set n 0\n'
        'foreach r $::ot_edge_obs { lassign $r L x1 y1 x2 y2; odb::dbObstruction_create $blk [$tech findLayer $L] $x1 $y1 $x2 $y2; incr n }\n'
        'puts "OT_EDGE_OBS added $n blockages"\n' % body)
    open(a.del_, 'w').write('# GENERATED by macro_edge_rules.py edge-obs: remove exactly the temporary blockages before the route DB is written\n'
        'set ::ot_edge_obs {}\n%sset blk [ord::get_db_block]; set want {}\nforeach r $::ot_edge_obs { dict set want $r 1 }\nset n 0\n'
        'foreach ob [$blk getObstructions] {\n  if {[$ob getInstance] ne "NULL"} continue\n  set bb [$ob getBBox]\n'
        '  set key [list [[$bb getTechLayer] getName] [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]]\n'
        '  if {[dict exists $want $key]} { odb::dbObstruction_destroy $ob; incr n }\n}\n'
        'puts "OT_EDGE_OBS removed $n of [llength $::ot_edge_obs]"\n'
        'if {$n != [llength $::ot_edge_obs]} { error "OT_EDGE_OBS: removed $n of [llength $::ot_edge_obs]" }\n' % body)
    if a.config_mk:
        cfg = open(a.config_mk).read()
        # m1v1_wire's own PRE_DETAIL_ROUTE_TCL line does not count; the override below replaces it, so the add file sources the
        # rules itself (they must run at detail route, not only at global route)
        if any('PRE_DETAIL_ROUTE_TCL' in l and 'm1v1_route_rules.tcl' in l for l in cfg.splitlines()):
            text = open(a.add).read()
            open(a.add, 'w').write('source /work/m1v1_route_rules.tcl\n' + text)
        if not any('PRE_DETAIL_ROUTE_TCL' in l and 'm1v1_route_rules.tcl' not in l for l in cfg.splitlines()):
            open(a.config_mk, 'a').write('\n# macro_edge_rules.py edge-obs (opt-in kit knob): temporary M4/M5 blockages outside macro edges during detailed route only\n'
                                        'export PRE_DETAIL_ROUTE_TCL = %s\nexport POST_DETAIL_ROUTE_TCL = %s\n' % (a.kit_add or a.add, a.kit_del or a.del_))
    print('edge-obs rectangles', len(rs)); return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest='cmd', required=True)
    c = sp.add_parser('clip'); c.add_argument('--def', dest='def_', required=True); c.add_argument('--out', required=True)
    c.add_argument('--lef', action='append', required=True); c.add_argument('--layers', default='M4,M5')
    c.add_argument('--max-poke', type=int, default=2); c.add_argument('--pin-reach', type=int, default=None, help='only clip when a foreign pin of that macro on that layer is within N nm (rule distance, 24-48)'); c.add_argument('--skip-master', action='append'); c.add_argument('--log')
    v = sp.add_parser('verify'); v.add_argument('--before', required=True); v.add_argument('--after', required=True)
    e = sp.add_parser('edge-obs'); e.add_argument('--def', dest='def_', required=True); e.add_argument('--lef', action='append', required=True)
    e.add_argument('--add', required=True); e.add_argument('--del', dest='del_', required=True)
    e.add_argument('--config-mk', help='kit config.mk: append PRE/POST_DETAIL_ROUTE_TCL once (opt-in knob)'); e.add_argument('--kit-add'); e.add_argument('--kit-del')
    e.add_argument('--depth-um', type=float, default=0.060); e.add_argument('--gap-um', type=float, default=0.024)
    a = p.parse_args(argv)
    return {'clip': cmd_clip, 'verify': cmd_verify, 'edge-obs': cmd_edge_obs}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
