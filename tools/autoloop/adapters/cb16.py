#!/usr/bin/env python3
"""AUTOLOOP/CONS-QC: the CB16 consumer of the QC adapter (dieplan.py).  A lane stage into a cb* partition is a leg of
the reduction tree; tools/die_plan/qc_cb16_resolve.py re-solves the phase table from the die's finished live bind.

The base is the die's LIVE plan and bind (what the rebuild applies the lag to), not the plan of the measured kit.
Inputs come from the die's wave config ($OT_COORD/autopilot/kit_wave.json, dies.qwen_compute: kit_rtl.bind_out,
kit_rtl.asbuilt, src, gen_host), or from AUTOLOOP_CB16_CONFIG.  No config on this host, or AUTOLOOP_CB16=off = no
consumer (the adapter refuses as before).  The tables are copied into <apply out>/cb16_src; everything the checks read
later is under the apply out directory.  AUTOLOOP_CB16_REPAIR_BASE=1 is passed to the resolver as --repair-base.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'die_plan'))
import bind_files as BF  # noqa: E402  (asbuilt.json / bind_sinks.json: plain, .zst or .gz)

SELF = 'tools/autoloop/adapters/cb16.py'
TOOL = 'tools/die_plan/qc_cb16_resolve.py'
PRE = 'physical/die_plan/qwen_compute/qc_start_1106/runtime/zz_r8_s29q101O_g0.json.gz'      # r8_refresh.PIN_PRE_DEFAULT
MUTATIONS = ('stale-phase-table', 'one-leg-not-shifted', 'one-lane-missed', 'half-word')


class NoConsumer(Exception):
    pass


def configured(env=None):
    """-> the die's wave config entry, or None (no consumer on this host: adapter behaviour unchanged)"""
    env = os.environ if env is None else env
    if env.get('AUTOLOOP_CB16') == 'off':
        return None
    p = env.get('AUTOLOOP_CB16_CONFIG') or os.path.join(env.get('OT_COORD') or os.path.expanduser('~/coord'),
                                                        'autopilot/kit_wave.json')
    try:
        d = json.load(open(p))['dies']['qwen_compute']
        d['kit_rtl']['bind_out'], d['kit_rtl']['asbuilt'], d['src'], d['plan']
    except (OSError, ValueError, KeyError, TypeError):
        return None
    return d


def fetch(d, rel, dst, run=subprocess.run):
    """copy <die src>/rel (this host, else the config's gen_host) to dst/rel"""
    out = os.path.join(dst, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    local = os.path.join(d['src'], rel)
    if os.path.isfile(local):
        shutil.copyfile(local, out)
        return out
    host = d.get('gen_host')
    if not host or run(['scp', '-q', '-o', 'ControlPath=none', '%s:%s' % (host, local), out]).returncode:
        raise NoConsumer('cannot read %s (not on this host, nor on %s)' % (local, host))
    return out


def prepare(d, out):
    """-> dict(bind, tree, plan, asbuilt, r8, extras): the live plan and as-built tables copied under out/cb16_src"""
    src = d['src'].rstrip('/') + '/'
    asb = d['kit_rtl']['asbuilt']
    if not asb.startswith(src):
        raise NoConsumer('as-built %s is not inside the die source' % asb)
    asrel, bind = asb[len(src):], d['kit_rtl']['bind_out']
    if not d['plan'].startswith(src):
        raise NoConsumer('live plan %s is not inside the die source' % d['plan'])
    for f in ('bus_groups.json', 'bind_sinks.json', 'bind_names.json', 'provenance_bind.json'):
        if not BF.exists(os.path.join(bind, f)):
            raise NoConsumer('live bind %s has no %s on this host' % (bind, f))
    tree = os.path.join(os.path.abspath(out), 'cb16_src')
    ab = json.load(open(fetch(d, asrel, tree)))
    rels = [ab['land_r8']] + list(ab.get('land_r8_extra') or [])
    if any(os.path.isabs(r) for r in rels):
        raise NoConsumer('as-built names absolute R8 tables')
    for r in rels:
        fetch(d, r, tree)
    if 'pin_r8_v2.py' in str(json.load(open(os.path.join(tree, ab['land_r8']))).get('note', '')):
        fetch(d, PRE, tree)
    plan = fetch(d, d['plan'][len(src):], tree)
    return dict(bind=bind, tree=tree, plan=plan, asbuilt=asrel, r8=ab['land_r8'], extras=rels[1:])


def check_base(inp):
    """the live bind must be of the very plan the lag is applied to -> that plan's sha256"""
    h = hashlib.sha256()
    with open(inp['plan'], 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''):
            h.update(c)
    plan_sha256 = h.hexdigest()
    prov = json.load(open(os.path.join(inp['bind'], 'provenance_bind.json')))['provenance']
    if prov.get('plan_sha256') != plan_sha256:
        raise NoConsumer('STALE-BASE: live bind is of plan %s, the live plan is %s' %
                         (str(prov.get('plan_sha256'))[:12], plan_sha256[:12]))
    return plan_sha256


def resolve(root, inp, lag_path, outdir, repair, run=subprocess.run):
    argv = [sys.executable, '-B', os.path.join(root, TOOL), 'regen', '--bind', inp['bind'], '--tree', inp['tree'],
            '--asbuilt', inp['asbuilt'], '--plan', inp['plan'], '--lag', lag_path, '--out', outdir]
    r = run(argv + (['--repair-base'] if repair else []), capture_output=True, text=True, cwd=root)
    if r.returncode:
        tail = [x for x in (r.stdout + r.stderr).strip().splitlines() if x] or ['resolver rc %s' % r.returncode]
        raise NoConsumer(tail[-1][:600])
    rep = json.load(open(os.path.join(outdir, 'resolve.json')))
    if rep['verdict'] != 'RESOLVED':
        raise NoConsumer('resolver found no CB16 leg in the lag (verdict %s)' % rep['verdict'])
    return rep


def both(first, second):
    """ONE bench argv that runs two: PASS (0) only if both pass, FAIL (1) if either fails, else 2 (cut_response takes a
    flat argv)"""
    return ['python3', SELF, 'bench', json.dumps(first), json.dumps(second)]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) < 2 or argv[0] != 'bench':
        raise SystemExit(__doc__)
    rcs = [subprocess.run(json.loads(a)).returncode for a in argv[1:]]
    return 0 if not any(rcs) else (1 if all(r in (0, 1) for r in rcs) else 2)


def exact_block(inp, rep, outdir, lags, root_rel=TOOL):
    """additions to the cut_response exact block.  lags = {scope: delta}.  This consumer speaks only for the lane
    scopes: a lockup form (latch:<type>) in the same response gets no rule, no consumer view and no coverage claim here,
    so its cell stays unobserved (CHECK-BLIND, never PASS: no netlist proof in the combined form)."""
    name = lambda s: re.sub(r'[^A-Za-z0-9_]', '_', s)
    lags = {s: v for s, v in lags.items() if s.startswith('lane:')}
    members = '^(%s)$' % '|'.join(sorted(re.escape('%s.%s' % tuple(s.split(':')[1:3])) for s in lags))
    tool = ['python3', root_rel]
    chk = tool + ['check', '--dir', outdir]
    empty = os.path.join(outdir, 'lag_empty.json')
    json.dump({'schema': 'autoloop.lag.v1', 'die': 'QC', 'plan': '', 'entries': []}, open(empty, 'w'))
    ident = [{'regen': tool + ['regen', '--bind', inp['bind'], '--tree', inp['tree'], '--asbuilt', inp['asbuilt'], '--plan',
                               'unused', '--lag', empty, '--out', '{out}/cb16_off'],
              'out': '{out}/cb16_off/tables/%s' % r, 'ref': os.path.join(inp['tree'], r)} for r in inp['extras']]
    cons = [{'scope': re.escape(s), 'type': 'json_delta', 'off': os.path.join(outdir, 'view_%s_off.json' % name(s)),
             'on': os.path.join(outdir, 'view_%s_on.json' % name(s)), 'keys': 'bound/.*'} for s in sorted(lags)]
    cons.append({'scope': 'lane:.*', 'type': 'argv', 'argv': chk, 'mutation': chk + ['--mutate', 'stale-phase-table']})
    nodes = [{'scope': s, 'match': r'^probe_%s\[0\]$' % name(s)} for s in sorted(lags)]
    by = {}
    for c, v in rep['root_added'].items():
        if v:
            by.setdefault(v, []).append(c)
    structural, unstated = True, []
    for v, cl in sorted(by.items()):
        s = next((s for s in sorted(lags) if lags[s] == v), None)
        if s is None:
            structural, unstated = False, unstated + [v]
            continue
        nodes.append({'scope': s, 'match': r'^(%s)\[0\]$' % '|'.join('root_' + c for c in sorted(cl))})
    blk = dict(x_identity=ident, x_consumers=cons,
               bench_off=chk + ['--side', 'ref'], bench_on=chk,       # chained after the plan bench (both())
               mutations=[{'name': 'cb16-' + m, 'argv': chk + ['--mutate', m], 'expect': 'FAIL',
                           'x_covers': [{'member': members, 'consumer': '.'}]} for m in MUTATIONS])
    if structural:
        blk['x_structural'] = {'netlist_off': {'yosys_json': os.path.join(outdir, 'off.json')},
                               'netlist_on': {'yosys_json': os.path.join(outdir, 'on.json')}, 'nodes': nodes}
    else:
        blk['x_structural_missing'] = 'cluster root added %s matches no single lag entry' % unstated
    return blk


if __name__ == '__main__':
    sys.exit(main())
