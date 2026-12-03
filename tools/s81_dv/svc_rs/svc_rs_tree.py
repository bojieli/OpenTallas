#!/usr/bin/env python3
"""S81U-SVC4 2026-10-17 (S81-DV p4j): the q / host broadcast trees, the status reduce trees and the P.V return trees of
the 16 regional service slices dsdv_svc_rs (2 x 8 grid, sid = rsv_NN = 2 column + row, row 1 upper).

p4j (SPEC '#### p4j', dv_plan.py --p4j): q / P.V enter at the slice under the slice-column void of each half -- W rsv_05
(column 2), E rsv_11 (column 5) -- the ENTRY slices (host endpoint of the half: j / q / hw in, jd / hc / fault / pv out).
Each half's tree is rooted at its entry and runs neighbour-only along the upper row both ways (W: 05 -> 03 -> 01 and
05 -> 07 = tq_05_07; E: 11 -> 13 -> 15 and 11 -> 09 = tq_11_09) and down each column.  The q.k fold stays at the centre
chain roots rsv_07 / rsv_09 (score exchange, svc_rs_embed.py: the W-half partial 05 -> 07 -> 09 = tp_05_07 + fc_07_09,
the E-half partial 11 -> 09 = tp_11_09, fold node at 09; reduction order unchanged).  The status (up) tree and the P.V
return tree (`ri` in / `ro` out, 513 b + v a face) run the same edges child -> parent; the edge from the chain root to
its entry (07 -> 05, 09 -> 11) is the p4j result lane tr_07_05 / tr_09_11, the other edges are the plan's tp_* lanes.

Per slice: parent face (0 = the entry's host pins), child faces, depth, the compiled GO delay
    gd(s) = HOP * (DMAX - depth(s)) + sx_role_off(s) + G0
(every slice's engine share starts at the same absolute cycle shifted by its score-exchange leaf offset), and per die
strap ST the compiled P.V drain slot of the 4 owner slices (tiles 4 ST + k, k = 0..3, all in one half):
    pvslot(ST, s) = PVW * k + HOP * (DMAX - depth(s)) + (OFFMAX - sx_role_off(s))
so owner k's PVW = 40 words (8 beats x 5) reach the entry's pv pins in window k after the job's PVO: no two owners ever
share a return-lane cycle (a collision is a sticky fault, never arbitrated).  HOP = 5 cycles on every tree.
Output: rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_rs_roles.svh, results/arch/s81_dv_1016/svc_rs/tree.json.

SVC-SCHED (12-03): the ROM is an output of the bound plan.  With --lat svc_sched_lat.json (or env OT_SVC_SCHED_LAT;
needs --out DIR) every directed slice link has its own delta stages on top of HOP and every slice an attention
displacement A_in (dn lanes into the share) / A_out (every lane out of it):
    t_dn(s)  = sum over the GO path entry -> s of (HOP + delta_dn),  t_up(s) the same child -> parent on the P.V lanes
    off(s)   = leaf offsets solved on the gather tree with the per-link gather latency (svc_rs_embed.roles)
    gd(s)    = G0 + (TMAX - t_dn(s) - A_in(s) - A_out(s)) + off(s),   TMAX = max (t_dn + A_in + A_out)
    pvslot   = PVW * k + (UMAX - t_up(s)) + (OFFMAX - off(s)),        UMAX = max t_up
The share starts at t_dn + A_in + gd, so every share's OUTPUT pins are at TMAX + G0 + off(s) + share cycle: A_out has
cancelled before the drain slot, which therefore has no A_out term.  An owner's word i reaches its entry at
TMAX + G0 + PVO + UMAX + OFFMAX + PVW * k + i, independent of s.  All deltas 0 and A = 0: the formulas above.
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import svc_rs_embed as E

LINK_EXTRA = int(os.environ.get('OT_SVC_GROUP_LINK_LAT', '0'))
HOP, G0, PVW = 5 + LINK_EXTRA, 1, 40
FACES = ['N', 'E', 'S', 'W']
ENTRY = {'W': (1, 2), 'E': (1, 5)}              # rsv_05, rsv_11
CROOT = {'W': (1, 3), 'E': (1, 4)}              # chain roots rsv_07, rsv_09 (fold)


def half(c): return 'W' if c < 4 else 'E'


def tree():
    par, depth = {}, {}
    for c in range(8):
        h = half(c); ec = ENTRY[h][1]; r1 = (1, c)
        if c < ec: par[r1] = ((1, c + 1), 'E')      # child's face toward its parent
        elif c > ec: par[r1] = ((1, c - 1), 'W')
        depth[r1] = abs(c - ec)
        par[(0, c)] = ((1, c), 'N'); depth[(0, c)] = abs(c - ec) + 1
    return par, depth


def path_to_entry(par, rc):
    """[(from cell, to cell)] child -> parent up to the half's entry."""
    out = []
    while rc in par:
        out.append((rc, par[rc][0])); rc = par[rc][0]
    return out


def schedule(lat=None):
    """-> (embed result, par, depth, per-slice terms, TMAX, UMAX, OFFMAX)"""
    base = E.roles(E.balanced(0, 15), E.NODE, 1, 5, LINK_EXTRA, lat)
    par, depth = tree()
    offmax = max(base['roles'][s].get('off', 0) for s in range(16))
    t = {}
    for rc in depth:
        s = E.sid(rc)
        p = path_to_entry(par, rc)
        sl = {} if lat is None else lat['slices'][str(s)]
        t[s] = dict(t_dn=sum(HOP + E.edge_delta(lat, 'dn', E.sid(b), E.sid(a)) for a, b in p),
                    t_up=sum(HOP + E.edge_delta(lat, 'pr', E.sid(a), E.sid(b)) for a, b in p),
                    A_in=int(sl.get('A_in', 0)), A_out=int(sl.get('A_out', 0)),
                    off=base['roles'][s].get('off', 0))
    tmax = max(v['t_dn'] + v['A_in'] + v['A_out'] for v in t.values())
    umax = max(v['t_up'] for v in t.values())
    return base, par, depth, t, tmax, umax, offmax


def pv_check(slots, own_t, words=PVW):
    """slots {sid: (k, slot)}: every owner's words reach its entry in window k; windows disjoint."""
    seen = {}
    for s, (k, v) in slots.items():
        seen[s] = v + own_t[s]['t_up'] + own_t[s]['off']
    c = {seen[s] - words * k for s, (k, _) in slots.items()}
    assert len(c) <= 1, f'P.V words do not reach the entry in their windows: {seen}'
    spans = sorted((a, a + words) for a in seen.values())
    assert all(x[1] <= y[0] for x, y in zip(spans, spans[1:])), f'P.V windows overlap: {spans}'


def scatter_lat(lat):
    """root -> leaf scatter link latency per tile (links only: the reversed gather paths)."""
    rootk, pos, edges, paths = E.build(E.balanced(0, 15), E.NODE)
    up = {ch: (par, path) for (ch, par, _), path in zip(edges, paths)}
    out = {}
    for tile in range(16):
        n, tot = tile, 0
        while n in up:
            n, path = up[n]
            for c, f in path:
                a = E.sid(c); b = a + E.FACE_STEP[f]
                tot += HOP + E.edge_delta(lat, 'scatter', b, a)
        out[E.sid(E.LEAF[tile])] = tot
    return out


def render_tail(es, base, dmax, offmax, rows, allq):
    params = [f'localparam integer RS_ENTRY_W = {es["W"]}, RS_ENTRY_E = {es["E"]}, RS_CROOT_W = {E.sid(CROOT["W"])}, '
              f'RS_CROOT_E = {E.sid(CROOT["E"])}, RS_FOLD = {base["root"]};',
              f'localparam integer RS_HOP = {HOP}, RS_DMAX = {dmax}, RS_G0 = {G0}, RS_PVW = {PVW}, RS_OFFMAX = {offmax};']
    # Preserve the current PPATH face contract in both regional role headers.
    pface = ([] if LINK_EXTRA else ['// P path faces (TOK-S81-GAPS/SVCP): {pin 4, pout 4}, bit = face N / E / S / W']) + [
             'function automatic [7:0] rs_pface(input [3:0] sid);', '    case (sid)',
             "        4'd7: rs_pface = 8'h20;   // pin 0010 pout 0000",
             "        4'd9: rs_pface = 8'h08;   // pin 0000 pout 1000",
             "        default: rs_pface = 8'h00;", '    endcase', 'endfunction']
    # RTLGAP-SO all-owner P.V drain slot (die define OT_SVC_ALLQ)
    q = ['`ifdef OT_SVC_ALLQ',
         '// RTLGAP-SO (10-21, svc_rs_tree.py --allq): all-owner P.V drain slot (CFG [54] ALLQ: every slice drains its tile;',
         '// per half the 8 tiles in tile order, window k = 40 k: PVW * k + HOP * (DMAX - depth) + (OFFMAX - sx_off))',
         'function automatic [9:0] rs_pvslot_all(input [3:0] sid);', '    case (sid)']
    mut = not LINK_EXTRA                              # the swapped-window mutant exists in the default header only
    for s in range(16):
        line = f"        4'd{s}: rs_pvslot_all = 10'd{allq[s]};   // tile {rows[s]['tile']} {rows[s]['half']}"
        if mut and s in (10, 12):
            if s == 10:
                q += ['`ifdef RTLGAP_MUT_ALLQ_SLOT',
                      f"        4'd10: rs_pvslot_all = 10'd{allq[12]};   // RTL MUTANT: tiles 0 / 1 drain windows swapped",
                      f"        4'd12: rs_pvslot_all = 10'd{allq[10]};", '`else', line,
                      f"        4'd12: rs_pvslot_all = 10'd{allq[12]};   // tile {rows[12]['tile']} {rows[12]['half']}",
                      '`endif']
            continue
        q.append(line)
    q += ["        default: rs_pvslot_all = 10'd1023;", '    endcase', 'endfunction', '`endif']
    return (params + [''] + pface + q) if LINK_EXTRA else (pface + params + q)


def compiler_terms(lat):
    """the path sums a compiled (job-global) date has to cover; svc dates of the uniform tree + (live - uniform)"""
    base, par, depth, t, tmax, umax, offmax = schedule(lat)
    sc = scatter_lat(lat)
    pr = lambda a, b: HOP + E.edge_delta(lat, 'pr', a, b)
    # P frame: fold root rsv_09 -> its entry on the return lanes (E: 09 -> 11; W: 09 -> 07 P face -> 05)
    pframe = {'E': pr(9, 11), 'W': pr(9, 7) + pr(7, 5)}
    status = {}
    for rc in depth:
        status[E.sid(rc)] = sum(HOP + E.edge_delta(lat, 'up', E.sid(a), E.sid(b)) for a, b in path_to_entry(par, rc))
    h = lambda s: 'W' if s < 8 else 'E'
    return dict(
        pv_pin=tmax + umax + offmax,                                                     # GO + PVO -> P.V word 0
        p_frame=max(base['t_root'] + pframe[h(s)] + t[s]['t_dn'] + t[s]['A_in'] + t[s]['A_out'] - t[s]['off']
                    for s in t),                                                         # PIO -> p rows at the share
        score_tap=max(base['t_root'] + sc[s] - t[s]['off'] for s in t),                  # leaf beat -> SE tap (share time)
        status_after_pv=max(0, max(status[s] - t[s]['t_up'] for s in t)),                # last P.V word -> jd
        p_frame_to_entry=pframe, t_status=status)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--lat', help='svc_sched_lat.json of a bound plan (or env OT_SVC_SCHED_LAT); needs --out')
    ap.add_argument('--out', help='write every output into this directory instead of the tree')
    ap.add_argument('--allq', action='store_true', help='no-op: the OT_SVC_ALLQ block is always emitted')
    a = ap.parse_args(argv)
    lat = E.load_lat(a.lat)
    if lat is not None and not a.out: raise SystemExit('a plan-specific ROM needs --out (it never replaces the tree headers)')
    root = os.path.join(os.path.dirname(__file__), '..', '..', '..')
    base, par, depth, t, tmax, umax, offmax = schedule(lat)
    dmax = max(depth.values())
    ch = {E.sid(rc): 0 for rc in depth}
    for rc, (p, f) in par.items():
        ch[E.sid(p)] |= 1 << FACES.index(E.OPP[f])
    rows = {}
    for rc in depth:
        s = E.sid(rc)
        off = t[s]['off']
        tile = base['roles'][s]['head']
        entry = rc in ENTRY.values()
        pf = 0 if entry else 1 + FACES.index(par[rc][1])
        gd = G0 + (tmax - t[s]['t_dn'] - t[s]['A_in'] - t[s]['A_out']) + off
        assert 0 <= gd < 256, f'gd {gd} of slice {s} does not fit the 8-bit role field (a width change is an RTL change)'
        rows[s] = dict(tile=tile, half=half(rc[1]), entry=entry, parent=pf, children=ch[s], depth=depth[rc], gd=gd,
                       sx_off=off)
    pvslot = {}
    for st in range(4):
        own = sorted((s for s in range(16) if rows[s]['tile'] // 4 == st), key=lambda s: rows[s]['tile'])
        assert len({rows[s]['half'] for s in own}) == 1, 'a P.V quarter spans both halves'
        for s in own:
            k = rows[s]['tile'] % 4
            pvslot[(st, s)] = PVW * k + (umax - t[s]['t_up']) + (offmax - rows[s]['sx_off'])
            assert 0 <= pvslot[(st, s)] < 255, f'rs_pvslot {pvslot[(st, s)]} of slice {s} does not fit 8 bits (RTL width change)'
        pv_check({s: (rows[s]['tile'] % 4, pvslot[(st, s)]) for s in own}, t)
    allq = {}
    for h in 'WE':
        own = {s: (rows[s]['tile'] % 8, PVW * (rows[s]['tile'] % 8) + (umax - t[s]['t_up']) + (offmax - rows[s]['sx_off']))
               for s in range(16) if rows[s]['half'] == h}
        assert sorted(k for k, _ in own.values()) == list(range(8))
        pv_check(own, t)
        allq.update({s: v for s, (_, v) in own.items()})
    assert all(0 <= v < 1023 for v in allq.values()), 'rs_pvslot_all does not fit 10 bits'
    assert E.sid(CROOT['E']) == base['root'] == 9          # the fold node sits on the E chain root
    es = {h: E.sid(rc) for h, rc in ENTRY.items()}
    L = ['// generated by tools/s81_dv/svc_rs/svc_rs_tree.py (S81U-SVC4 2026-10-17, S81-DV p4j) -- do not edit',
         '// role word: {gd 8, depth 3, parent 3 (0 entry host pins, 1 + face N/E/S/W), children 4 (face mask, bit = face), tile 4}',
         '// trees rooted at the p4j entry slices (W rsv_05, E rsv_11); the q.k fold stays at rsv_09 (chain roots 07 / 09)',
         'function automatic [21:0] rs_role(input [3:0] sid);', '    case (sid)']
    for s in range(16):
        r = rows[s]
        v = (r['gd'] << 14) | (r['depth'] << 11) | (r['parent'] << 8) | (r['children'] << 4) | r['tile']
        L.append(f"        4'd{s}: rs_role = 22'h{v:06x};   // {r['half']}{' ENTRY' if r['entry'] else ''} tile {r['tile']} "
                 f"depth {r['depth']} parent {r['parent']} children {r['children']:04b} gd {r['gd']}")
    L += ["        default: rs_role = '0;", '    endcase', 'endfunction',
          '// P.V drain slot (cycles after the job PVO) of the owner slices of quarter st; 255 = not an owner',
          'function automatic [7:0] rs_pvslot(input [1:0] st, input [3:0] sid);', '    case ({st, sid})']
    for (st, s), v in sorted(pvslot.items()):
        L.append(f"        6'd{16 * st + s}: rs_pvslot = 8'd{v};   // st {st} slice {s} tile {rows[s]['tile']}")
    L += ["        default: rs_pvslot = 8'd255;", '    endcase', 'endfunction']
    L += render_tail(es, base, dmax, offmax, rows, allq)
    suffix = '_group72' if LINK_EXTRA else ''
    rd = os.path.join(root, 'rtl/dsrom_sys/s81_dv/svc_rs'); od = os.path.join(root, 'results/arch/s81_dv_1016/svc_rs')
    if a.out:
        rd = od = a.out; os.makedirs(a.out, exist_ok=True)
    if lat is not None:
        L.insert(1, f"// PLAN-SPECIFIC schedule: plan {lat['plan_sha256']} bus_groups {lat['bus_groups_sha256']}"
                    f"{'  HYPOTHETICAL (torn words taken at their max)' if lat['hypothetical'] else ''}")
    open(os.path.join(rd, f'dsdv_svc_rs_roles{suffix}.svh'), 'w').write('\n'.join(L) + '\n')
    rec = dict(generator='tools/s81_dv/svc_rs/svc_rs_tree.py', plan='S81-DV p4j', hop=HOP, g0=G0, dmax=dmax,
                   entries=es, chain_roots={h: E.sid(rc) for h, rc in CROOT.items()}, fold=base['root'], pv_words=PVW,
                   offmax=offmax, rsv_map='rsv_NN = sid NN = 2 column + row (row 1 upper), as dv_plan.py rsv_links',
                   plan_edges=dict(tq='dn stream, parent -> child', tp='up + P.V return, child -> parent (non-root edges)',
                                   tr='up + P.V return on the chain-root -> entry edge: tr_07_05 (07 W face -> 05 E face), '
                                      'tr_09_11 (09 E face -> 11 W face) = ro on 07 / 09, ri on 05 / 11',
                                   fc='score exchange gather 07 -> 09 / scatter 09 -> 07 (fold)',
                                   tp_entry_root='score exchange gather 05 -> 07, 11 -> 09; scatter 09 -> 11, 07 -> 05'),
                   slices={s: rows[s] for s in range(16)},
                   pvslot={f'st{st}_s{s}': v for (st, s), v in sorted(pvslot.items())})
    if lat is not None:
        sc, sc0 = scatter_lat(lat), scatter_lat(None)
        base0, _, _, t0, tmax0, umax0, offmax0 = schedule(None)
        he = lat['host_entry']
        skew = he['E']['q'] - he['W']['q']
        for s in range(16):
            rec['slices'][s].update(t[s], scatter=sc[s], pvslot_all=allq[s])
        now, uni = compiler_terms(lat), compiler_terms(None)
        for sid in range(16):
            rec['slices'][sid]['t_status'] = now['t_status'][sid]
        rec['compiler'] = dict(
            live={k: v for k, v in now.items() if k != 't_status'}, uniform={k: v for k, v in uni.items() if k != 't_status'},
            excess={k: now[k] - uni[k] for k in ('pv_pin', 'p_frame', 'score_tap', 'status_after_pv')},
            sot_w_lat_extra_by_head={rows[s]['tile']: t[s]['A_in'] + t[s]['A_out'] for s in range(16)})
        print(json.dumps(rec['compiler']))
        rec['bound'] = dict(
            plan_sha256=lat['plan_sha256'], bus_groups_sha256=lat['bus_groups_sha256'], hypothetical=lat['hypothetical'],
            TMAX=tmax, UMAX=umax, OFFMAX=offmax, t_root=base['t_root'],
            max_t_dn=max(v['t_dn'] for v in t.values()), max_t_up=umax,
            gather_to_root=base['t_root'], max_root_to_leaf_scatter=max(sc.values()),
            uniform=dict(TMAX=tmax0, UMAX=umax0, OFFMAX=offmax0, t_root=base0['t_root'], max_root_to_leaf_scatter=max(sc0.values())),
            excess=dict(TMAX=tmax - tmax0, UMAX=umax - umax0, OFFMAX=offmax - offmax0,
                        t_root=base['t_root'] - base0['t_root'],
                        max_scatter=max(sc.values()) - max(sc0.values()),
                        max_scatter_minus_off=max(sc[s] - t[s]['off'] for s in sc) - max(sc0[s] - t0[s]['off'] for s in sc)),
            # GO must reach both entry slices in the same cycle (the fold at sid 9 adds both halves' partials):
            # the host issues the half with the shorter host -> entry lane this many cycles later
            entry_start_offset=dict(W_issue_delay=max(skew, 0), E_issue_delay=max(-skew, 0), host_entry_stages=he))
        print(json.dumps(rec['bound'], indent=1))
    json.dump(rec, open(os.path.join(od, f'tree{suffix}.json'), 'w'), indent=1)
    print(json.dumps({s: (rows[s]['tile'], rows[s]['half'], rows[s]['depth'], rows[s]['gd']) for s in range(16)}))
    print(json.dumps({f'{st}/{s}': v for (st, s), v in sorted(pvslot.items())}))


if __name__ == '__main__':
    main()
