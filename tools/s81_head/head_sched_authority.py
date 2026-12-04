#!/usr/bin/env python3
"""HEAD die schedule / period authority (HEAD-FULL-DIE/FUNC 2026-12-03).

One generated record of every plan-derived cycle number of the S81 HEAD die, and the static check that the committed
copies still agree with it.  Source of truth = the live HEAD plan event (source_plan.json + source_sidecar.json).

  head_sched_authority.py gen   PLAN SIDECAR --event NAME   (writes physical/die_plan/s81_head/lat/{s81_head_authority.json,
                                                             s81_head_latency.json, s81_head_lat_pkg.sv, PROVENANCE.json})
  head_sched_authority.py check                             committed copies only (CI): lat json / pkg, adder skew SK in
                                                             RTL and image tools, LEP calendar live tuple, die model, tile straps
  head_sched_authority.py check --plan PLAN --sidecar SC    (plan gate) the plan being gated must equal the committed authority
Exit 0 = all equal; 1 = divergence (each printed).  Never edit the generated files by hand."""
import argparse, hashlib, json, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LAT = ROOT / 'physical/die_plan/s81_head/lat'
AUTH = LAT / 's81_head_authority.json'
LEP_KEYS = ('CH_B', 'PAIR', 'KTX', 'KRX', 'TXI', 'PIN', 'POUT', 'PLW', 'COL0', 'RXH', 'KCRED', 'KTR')
# rack wiring of the TP4 mesh (results/arch/release_rack_1021/connections_s81.csv): ES<i> -> next rank WS<i>, EN<i> -> rank d+2 EN<i>
PEER = {'ES': 'WS', 'WS': 'ES', 'EN': 'EN'}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def jsha(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True).encode()).hexdigest()


def mesh_paths(plan, cyc):
    ports = {p['id']: p for p in plan['ports']}
    tx_lane, rx_lane, down, up = {}, {}, {}, {}
    for l in plan['lanes']:
        s, d = ports[l['ports'][0]]['src'], ports[l['ports'][-1]]['dst']
        i = l['id']
        if s['part'] == 'ctl' and d['part'].startswith('mesh'):
            tx_lane[d['part']] = i
        if d['part'] == 'ctl' and s['part'].startswith('mesh'):
            rx_lane[s['part']] = i
        if i.startswith('coll_') and s['part'].startswith('mesh') and d['part'].startswith('lk_'):
            down[d['part'][3:]] = (s['part'], i)
        if i.startswith('coll_') and d['part'].startswith('mesh') and s['part'].startswith('lk_'):
            up[s['part'][3:]] = (d['part'], i)
    paths = []
    for lk, (m, dl) in sorted(down.items()):
        peer = PEER[lk[:2]] + lk[2:]
        pm, ul = up[peer]
        c = cyc[tx_lane[m]] + cyc[dl] + cyc[ul] + cyc[rx_lane[pm]]
        paths.append(dict(out_link=lk, in_link=peer, lanes=[tx_lane[m], dl, ul, rx_lane[pm]], on_die_cycles=c))
    return paths


def spine_paths(cyc):
    out = {}
    for r in range(6):
        for side in 'EW':
            p = f'ch{side}{r}_'
            x = sum(cyc[f'sp_x{i}'] for i in range(r + 1)); b = sum(cyc[f'sp_b{i}'] for i in range(r + 1))
            chain = cyc[p + 'h'] + cyc[p + 't'] + cyc[p + 'r'] + sum(v for k, v in cyc.items() if re.fullmatch(p + r'[ob]\d+', k))
            out[f'row{r}{side}'] = x + chain + b
    return out


def rtl_sk(root):
    h = root / 'rtl/dsrom_sys/s81_head'
    vals = {}
    for f, mod in (('ot_s81hd_ctl_core.sv', 'ot_s81hd_ctl_core'), ('ot_s81hd_ctl_hsf0_static.sv', 'ot_s81hd_ctl_hsf0_static')):
        m = re.search(r'module\s+%s\s+#\(parameter integer SK\s*=\s*(\d+)' % mod, (h / f).read_text())
        vals[f] = int(m[1]) if m else None
    t = (h / 'ot_s81hd_tile_native.sv').read_text()
    cut = re.search(r"parameter \[8:0\] CUT\s*=\s*9'b([01_]+)", t); sp = re.search(r'parameter integer SPLIT9\s*=\s*(\d+)', t)
    vals['ot_s81hd_tile_native.sv'] = 1 + cut[1].count('1') + int(sp[1]) if cut and sp else None
    m = re.search(r'^SK_CLOSED\s*=\s*(\d+)', (root / 'tools/s81_head/head_native_fullweight.py').read_text(), re.M)
    vals['head_native_fullweight.py'] = int(m[1]) if m else None
    return vals


def tile_straps(plan):
    return jsha(sorted((p['name'], p['id_straps']['strap_row0'], p['id_straps']['strap_ten'])
                       for p in plan['partitions'] if p['type'] == 'hd_tile'))


def derive(plan_path, sidecar_path, event):
    plan = json.loads(Path(plan_path).read_text())
    sidecar = json.loads(Path(sidecar_path).read_text())
    period_ps = plan['die']['period_ps']
    if period_ps <= 0 or sidecar['count_aligned']['period_ps'] != period_ps:
        raise SystemExit('die period and count-aligned sidecar period differ or are invalid')
    cyc = {k: v['cycles'] for k, v in plan['latency']['lanes'].items()}
    types = plan['partition_types']
    # the hub core by module, not by type name: the East split moves it to hd_lep0N_h
    lep = next(c for t in types.values() for c in t.get('contents', []) if 'hubc' in str(c.get('module')))['params']
    for t in ('hd_ctl', 'hd_tile'):
        for c in types[t]['contents']:
            bad = [k for k in ('SK', 'CUT', 'SPLIT9', 'FADD_L4') if k in c.get('params', {})]
            if bad:
                raise SystemExit(f'plan overrides the adder skew ({t} {bad}): extend rtl_sk() before accepting')
    paths = mesh_paths(plan, cyc)
    sp = spine_paths(cyc)
    sk = set(rtl_sk(ROOT).values())
    if len(sk) != 1:
        raise SystemExit(f'adder skew copies differ: {rtl_sk(ROOT)}')
    return dict(schema='opentallas.s81_head.sched_authority.v1',
                generated_by='tools/s81_head/head_sched_authority.py gen; do not edit',
                plan=dict(event=event, plan_sha256=sha(plan_path), sidecar_sha256=sha(sidecar_path), period_ps=period_ps),
                lanes=cyc, lane_count=len(cyc), lanes_sha256=jsha(cyc),
                adder_skew_sk=sk.pop(),
                live_contents={t: {c['inst']: dict(module=c.get('module'), params=c.get('params', {})) for c in v.get('contents', [])}
                               for t, v in sorted(types.items()) if v.get('contents')},
                lep_stage_tuple={k: str(lep[k]) for k in LEP_KEYS if k in lep},
                tile_straps_sha256=tile_straps(plan),
                mesh_paths=paths, mesh_worst_on_die_cycles=max(p['on_die_cycles'] for p in paths),
                spine_lane_cycles_by_row=sp, spine_lane_cycles_worst=max(sp.values()))


def check(a):
    bad = []
    A = json.loads(AUTH.read_text())
    cyc = A['lanes']
    def eq(what, got, want):
        if got != want:
            bad.append(f'{what}: {got!r} != authority {want!r}')
    L = json.loads((LAT / 's81_head_latency.json').read_text())['lanes']
    d = sorted(k for k in set(L) | set(cyc) if L.get(k, {}).get('cycles') != cyc.get(k))
    eq('lat/s81_head_latency.json lanes differing', d[:6], [])
    pkg = {m[1]: int(m[2]) for m in re.finditer(r'localparam int (LAT_\w+) = (\d+);', (LAT / 's81_head_lat_pkg.sv').read_text())}
    want = {v['param']: v['cycles'] for v in L.values()}
    eq('lat/s81_head_lat_pkg.sv params differing from lat json', sorted(k for k in set(pkg) | set(want) if pkg.get(k) != want.get(k))[:6], [])
    eq('lanes_sha256', jsha(cyc), A['lanes_sha256'])
    for f, v in rtl_sk(ROOT).items():
        eq(f'adder skew SK in {f}', v, A['adder_skew_sk'])
    sys.path.insert(0, str(ROOT / 'tools'))
    from s81_head.lep_calendar_1113 import lep_calendar as C
    live = {k: str(v) for k, v in C.live_stages().params().items()}
    eq('lep_calendar.live_stages() tuple', live, A['lep_stage_tuple'])
    import s81_head_die_model as M
    rows = M.model()['latency']['rows']
    eq('die model rank_merge', rows['rank_merge'], M.HOP_D['tp_mesh'] + A['mesh_worst_on_die_cycles'] + M.RANK_RETURN_CYCLES)
    rec = ROOT / 'results/uarch/s81_head_die.json'
    if rec.exists():
        eq('results/uarch/s81_head_die.json latency rows (regenerate: tools/s81_head_die_model.py)', json.loads(rec.read_text())['latency']['rows'], rows)
    eq('die_plan.json tile row straps', tile_straps(json.loads((ROOT / 'physical/die_plan/s81_head/die_plan.json').read_text())), A['tile_straps_sha256'])
    # report only: die_plan.json is gen_plan.py's base plan, not the live event; its module/param entries are NOT the die.
    base = json.loads((ROOT / 'physical/die_plan/s81_head/die_plan.json').read_text())['partition_types']
    stale = sorted(t for t, v in A['live_contents'].items()
                   if {c['inst']: dict(module=c.get('module'), params=c.get('params', {})) for c in base.get(t, {}).get('contents', [])} != v)
    if stale:
        print('HEAD_SCHED_AUTHORITY REPORT die_plan.json (base plan) contents differ from the live plan in %d types: %s' % (len(stale), ' '.join(stale)))
    if a.plan:
        if not a.sidecar:
            raise SystemExit('check --plan needs --sidecar')
        new = derive(a.plan, a.sidecar, A['plan']['event'])
        for k in sorted(set(new) | set(A)):
            if k == 'plan':
                for s in ('plan_sha256', 'sidecar_sha256', 'period_ps'):
                    eq('gated plan ' + s, new[k][s], A[k][s])
            elif k == 'lanes':
                eq('gated plan lanes differing', sorted(x for x in set(new[k]) | set(A[k]) if new[k].get(x) != A[k].get(x))[:8], [])
            elif k != 'generated_by':
                eq('gated plan ' + k, new.get(k), A.get(k))
    for b in bad:
        print('HEAD_SCHED_AUTHORITY DIVERGE', b)
    print('HEAD_SCHED_AUTHORITY %s plan %s findings %d' % ('FAIL' if bad else 'PASS', A['plan']['plan_sha256'][:12], len(bad)))
    return 1 if bad else 0


def gen(a):
    A = derive(a.plan, a.sidecar, a.event)
    subprocess.run([sys.executable, str(ROOT / 'tools/die_plan/gen.py'), 'latency', str(a.plan), '--out', str(LAT)], check=True)
    L = json.loads((LAT / 's81_head_latency.json').read_text())
    assert {k: v['cycles'] for k, v in L['lanes'].items()} == A['lanes'], 'gen.py latency differs from the plan lane table'
    AUTH.write_text(json.dumps(A, indent=1) + '\n')
    (LAT / 'PROVENANCE.json').write_text(json.dumps(dict(
        schema='opentallas.s81_head.lat_provenance.v2',
        generated_by='tools/s81_head/head_sched_authority.py gen (calls tools/die_plan/gen.py latency)',
        plan=a.event, plan_sha256=A['plan']['plan_sha256'], sidecar_sha256=A['plan']['sidecar_sha256'],
        plan_digest=L['plan_digest'], lat_params=A['lane_count'],
        lat_pkg_sha256=sha(LAT / 's81_head_lat_pkg.sv'), latency_json_sha256=sha(LAT / 's81_head_latency.json'),
        authority_sha256=sha(AUTH)), indent=1) + '\n')
    print('HEAD_SCHED_AUTHORITY written lanes', A['lane_count'], 'mesh worst', A['mesh_worst_on_die_cycles'], 'spine worst', A['spine_lane_cycles_worst'])
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    g = sub.add_parser('gen'); g.add_argument('plan', type=Path); g.add_argument('sidecar', type=Path); g.add_argument('--event', required=True)
    c = sub.add_parser('check'); c.add_argument('--plan', type=Path); c.add_argument('--sidecar', type=Path)
    a = ap.parse_args(argv)
    return gen(a) if a.cmd == 'gen' else check(a)


if __name__ == '__main__':
    raise SystemExit(main())
