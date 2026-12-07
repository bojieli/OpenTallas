#!/usr/bin/env python3
"""AUTOLOOP rebuild launcher of the die_plan-family adapters (QC; HEAD refused until its prep path is wired).

  dieplan_rebuild.py --apply APPLYDIR [--dry]          (run on the hub from the repo root; APPLYDIR holds cut_response.json,
                                                        lag.json written by qc.py apply)
  dieplan_rebuild.py --chain CHAIN.json                (internal: the detached unit)

Contract: idempotent, non-blocking.  First call starts ONE detached hub unit and exits 0 printing
    AUTOLOOP_KIT <host> <kit dir>
    AUTOLOOP_UNIT <unit>
(the kit dir is chosen up front; its reports appear when the unit reaches them).  A later call with the unit alive or the
chain finished prints the same lines.  A chain that failed, a live job on the type, a hold row or anything not supported:
nonzero exit and one reason line.  The unit runs the existing paths only: row gate (tools/die_plan/row_gate.py, the
adapter's plan row on the die's live plan, strict scoped bind of the touched types), kit_wave.py private-spec --lane
AUTOLOOP --goal route (wave env captured by private-spec), kit_wave.py run-item, then one hub post line (collector).
Holds: <coord>/lanes/handoff/AUTOLOOP/rebuild-holds.tsv rows "die<TAB>type<TAB>reason" (remove the row to release).
$OUT (driver) set: rebuild.json {host, dir, unit} is written there too.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time

COORD = os.environ.get('OT_COORD', os.path.expanduser('~/coord'))
SCRATCH = os.environ.get('AUTOLOOP_REBUILD_ROOT', '/srv/opentallas-scratch2/claude/AUTOLOOP/rebuild')
RT = '/srv/opentallas-scratch2/claude/rt/current'
OTRUN = os.path.expanduser('~/.local/bin/ot-run')
LANE = 'AUTOLOOP'
ROW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'die_plan', 'rows_autoloop_lane.py')
RESEAT_LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reseat.py')    # imported by the row (staged beside it)
# per-die gate inputs the die lanes pass to row_gate that the wave config does not carry
GATE = {'QC': dict(die='qwen_compute',
                   r8_pin='physical/die_plan/qwen_compute/qc_start_1106/runtime/zz_r8_s29q101O_g0.json.gz',
                   r8_sha='c8c0a2072a54401534104bb70cf96acc1fb66ac37909ae091db9ec525c475b17',
                   env=['OT_SEAL_GATE=report', 'OT_PRE_GENDRY_TIMEOUT_S=14400', 'OT_RESETPUB_SOLVE=1', 'OT_BIND_EMIT_J=auto'],
                   mem=96, bind_mem=64, threads=24, disk=80,
                   # owner 12-03: unpowered macros get rebuilt POWERED.  Row C-PG-MACRO-UNPOWERED (PG-AUDIT, its gate
                   # READY 12-03 20:19) composes ahead of the construct until the live plan carries it (idempotent).
                   pre_rows=[(r'cb[fnx]_.*', '/srv/opentallas-scratch2/claude/qc-views-pgtop-1203/rows_qc_pgtop_views.py',
                              '--views /srv/opentallas-scratch2/claude/qc-views-pgtop-1203/VIEWS_PGTOP_1203.json')])}
AL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
AL_FILES = ('exact_lockup.py', 'exact_check.py', 'exact_netlist.py', 'coverage.py')
Q = shlex.quote


class Refuse(Exception):
    pass


def sh(argv, **kw):
    return subprocess.run(argv, capture_output=True, text=True, timeout=kw.pop('timeout', 600), **kw)


def load_inputs(apply_dir):
    resp = json.load(open(os.path.join(apply_dir, 'cut_response.json')))
    lag = os.path.join(apply_dir, 'lag.json')
    if not resp.get('outputs') or not os.path.exists(lag):
        raise Refuse('NOTHING-APPLIED: %s has no applied construct' % apply_dir)
    return resp, lag


def accumulated(lag, table_path, tn):
    """the lag document the row applies to the LIVE plan: every iteration's entries of the type.  The family table holds
    them when it contains all of this apply's request keys; otherwise (no table) this apply's own entries."""
    cur = json.load(open(lag))
    try:
        t = json.load(open(table_path))
    except OSError:
        return cur
    mine = [e for e in t['entries'] if e['type'] == tn]
    if {e['request'] for e in cur['entries']} <= {e['request'] for e in mine}:
        return dict(cur, entries=mine)
    return cur


# COORD / AUTOLOOP lead 12-04: NETPIPE's runs under .../claude/NETPIPE/ with a non-route goal are private measurement copies
# (never routed or published): they do not hold the type's rebuild.  Everything else does.
PRIVATE_LANE, PRIVATE_DIR = 'NETPIPE', '/claude/NETPIPE/'
PRIVATE_GOALS = ('synth', 'floorplan', 'place', 'cts', 'grt')
PROBE = r'''
import json, re, subprocess, sys
tn = sys.argv[1]
runs = []
for line in subprocess.run(['ps', '-eo', 'args'], capture_output=True, text=True, check=True).stdout.splitlines():
    w = line.split()
    i = next((i for i, x in enumerate(w) if re.search(r'(^|/)run_(kit|arm)\w*\.sh$', x)), None)
    if i is None or tn not in line:
        continue
    script, rest = w[i], w[i + 1:]
    goals = []
    if '/run_kit' in '/' + script:
        goals = rest[1:2]
    else:
        try:
            goals = re.findall(r'run_kit\w*\.sh\s+\S+\s+([A-Za-z_]+)', open(script).read())
        except OSError:
            pass
    runs.append(dict(paths=[x for x in [script] + rest if x.startswith('/')], goals=goals))
ids = subprocess.run(['docker', 'ps', '-q'], capture_output=True, text=True, check=True).stdout.split()
mounts = []
if ids:
    out = subprocess.run(['docker', 'inspect', '-f', '{{range .Mounts}}{{if .RW}}{{.Source}} {{end}}{{end}}'] + ids,
                         capture_output=True, text=True, check=True).stdout
    mounts = [m for m in out.split() if tn in m]
print(json.dumps(dict(runs=runs, mounts=mounts)))
'''


def probe_runs(host, tn, run=subprocess.run):
    """the flow runs and read-write container mounts of the type on host; None = could not tell"""
    try:
        r = run(['ssh', '-o', 'ControlPath=none', '-o', 'ConnectTimeout=10', host, 'python3 - %s' % Q(tn)], input=PROBE,
                capture_output=True, text=True, timeout=90)
        return json.loads(r.stdout) if r.returncode == 0 else None
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def private_only(found):
    """every run seen is NETPIPE's own, with a goal that cannot route; at least one is seen (nothing seen proves nothing)"""
    if not found or not found.get('runs'):
        return False
    for r in found['runs']:
        if not r['paths'] or not all(PRIVATE_DIR in p for p in r['paths']):
            return False
        if not r['goals'] or any(g not in PRIVATE_GOALS for g in r['goals']):
            return False
    return all(PRIVATE_DIR in m for m in found.get('mounts', []))


def exempt(entry, tn, probe):
    """a TYPE-STATUS live entry that does not hold the rebuild"""
    # the loop's own ledger row (type_status shows it when no run is seen): the die/type rebuild lock guards that case
    if entry.startswith('live: autoloop ') and entry.endswith('(AUTOLOOP)'):
        return True
    m = re.fullmatch(r'live: (.+)', entry)
    if not m or probe is None:
        return False
    parts = [re.fullmatch(r'(\S+) \S+ \((\S*)\)', p.strip()) for p in m.group(1).split(';')]
    if not all(p and p.group(2) == PRIVATE_LANE for p in parts):          # "+N" more runs, another lane, or unknown: held
        return False
    return all(private_only(probe(h, tn)) for h in sorted({p.group(1) for p in parts}))


def live_job(status_text, die, tn, probe=None):
    """a reason when TYPE-STATUS shows a running job on the type (never duplicate a paid run)"""
    for line in status_text.splitlines():
        c = line.split('\t')
        if len(c) > 2 and c[0] == die and c[1] == tn:
            live = [x for x in c if x == 'RUNNING' or x.startswith('live:') or x.startswith('RUNNING/')]
            live = [x for x in live if not exempt(x, tn, probe)]
            if live:
                return 'LIVE-JOB: %s %s has a running job (%s)' % (die, tn, '; '.join(live))
    return ''


def hold_row(holds_text, die, tn):
    for line in holds_text.splitlines():
        c = line.rstrip('\n').split('\t')
        if len(c) >= 3 and c[0] == die and c[1] == tn:
            return 'HOLD: %s' % c[2]
    return ''


def read(path):
    try:
        return open(path).read()
    except OSError:
        return ''


def make_chain(resp, lag, lag_sha, cfg, host, rt, now_root=SCRATCH):
    """pure: every path and argv of the rebuild, from the response, the wave config and the picked gate / gen host"""
    die, tn = resp['die'], resp['type']
    if die not in GATE:
        raise Refuse('NOT-SUPPORTED: %s rebuild needs its prep / published-wrapper row path, not wired in this launcher' % die)
    g = GATE[die]
    d = cfg['dies'][g['die']]
    src, plan = d['src'], d['plan']
    if not plan.startswith(src.rstrip('/') + '/'):
        raise Refuse('NOT-SUPPORTED: live plan %s is not inside the die source %s' % (plan, src))
    asb = d['kit_rtl']['asbuilt']
    if not asb.startswith(src.rstrip('/') + '/'):
        raise Refuse('NOT-SUPPORTED: as-built manifest %s is not inside the die source' % asb)
    planrel, asrel = plan[len(src.rstrip('/')) + 1:], asb[len(src.rstrip('/')) + 1:]
    tag = '%s/%s/i%d-%s' % (die, tn, resp['iter'], lag_sha[:8])
    work = os.path.join(now_root, tag)
    types = resp['rebuild'].get('types') or [tn]
    if tn not in types:
        types = [tn] + types
    kit_work = '%s/%s/%s/private/%s/%s_i%d_%s' % (
        d.get('work_root') or cfg['work_root'], g['die'], d['event'], LANE, tn, resp['iter'], lag_sha[:8])
    unit = 'autoloop-rebuild-%s-i%d-%s' % (tn.replace('_', '-'), resp['iter'], lag_sha[:8])
    row = "script:%s/rows_autoloop_lane.py::{in} {out} {report} --die %s --lag %s/lag.json" % (work, die, work)
    cb, extra_stage = resp.get('x_cb16'), []
    if cb:                  # the row re-solves the CB16 table of the forked tree from the live bind (the consumer)
        if cb['bind'] != d['kit_rtl'].get('bind_out'):
            raise Refuse('STALE-BASE: the cut was solved on bind %s, the live bind is %s' % (cb['bind'], d['kit_rtl'].get('bind_out')))
        row += ' --cb16-bind %s --cb16-asbuilt %s' % (Q(cb['bind']), Q(asrel)) + (' --cb16-repair-base' if cb['repair_base'] else '')
        extra_stage = [os.path.join(os.path.dirname(ROW), 'qc_cb16_resolve.py')]
    extra_stage = extra_stage + [RESEAT_LIB]    # the row imports it for reseat: entries, which an earlier iteration may have left
    yosys = '$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys'
    env = ['OT_WIREPIPE=0', 'OT_PLAN_BASE_TREE=' + src] + g['env']
    gate = ['env'] + env + ['/usr/bin/python3', '-I', rt + '/tools/die_plan/row_gate.py', 'gate', '--local', '--die', g['die'],
                            '--src', src, '--base', planrel, '--asbuilt', asrel, '--out', work + '/gate', '--types', ','.join(types),
                            '--keep-fork', '--lane', LANE, '--ledger', work + '/ledger',
                            '--plan-name', 'plan_autoloop_%s_i%d.json' % (tn, resp['iter']),
                            '--mem', str(g['mem']), '--bind-mem', str(g['bind_mem']), '--rt', rt]
    for e in env[1:]:
        gate += ['--env', e]
    gate += ['--r8-pin-pre', g['r8_pin'], '--r8-pin-pre-sha256', g['r8_sha'], '--r8-pin-extra', '0']
    for rx, script, args in g.get('pre_rows', []):
        if any(re.fullmatch(rx, t) for t in types):
            gate += ['--row', 'script:%s::{in} {out} {report} %s' % (script, args)]
    gate += ['--row', row]
    # remote shell: yosys and the composed drop list are resolved on the gate host
    remote = ('set -e; export OT_BIND_YOSYS=%s; export OT_LANE=%s; DL=%s; [ -f "$DL" ] && export OT_COMPOSE_DROP_LIST="$DL"; '
              'exec %s --env OT_BIND_YOSYS="$OT_BIND_YOSYS" ${OT_COMPOSE_DROP_LIST:+--env OT_COMPOSE_DROP_LIST="$OT_COMPOSE_DROP_LIST"}'
              % (yosys, LANE, Q(plan + '.drop_list'), ' '.join(Q(a) for a in gate)))
    stage = [['ssh', '-o', 'ControlPath=none', host, 'mkdir -p %s/ledger' % Q(work)],
             ['scp', '-q', '-o', 'ControlPath=none', ROW, *extra_stage, lag, '%s:%s/' % (host, work)]]
    pre_dirs = sorted({os.path.dirname(script) for rx, script, _ in g.get('pre_rows', []) if any(re.fullmatch(rx, t) for t in types)})
    otrun = [OTRUN, '--die', '--mem', str(g['mem']), '--threads', str(g['threads']), '--disk', str(g['disk']),
             '--hosts', host, '--dir', work, '--stage', work, '--stage', src, '--stage', rt] + (['--stage', cb['bind']] if cb else []) + [x for p in pre_dirs for x in ('--stage', p)] + ['--no-spill', '--', 'bash', '-c', remote]
    specs = []
    for t in types:
        w = kit_work if t == tn else kit_work.replace('/%s_i' % tn, '/%s_i' % t)
        sd = '%s/lanes/handoff/AUTOLOOP/specs/%s/%s' % (COORD, unit, t)
        specs.append(dict(type=t, dir=sd, work=w, argv=[
            '/usr/bin/python3', '-I', rt + '/tools/autopilot/kit_wave.py', 'private-spec', g['die'], t,
            '--plan', '@GATE_PLAN@', '--tree', work + '/gate/tree', '--bind-out', work + '/gate/bind', '--host', host,
            '--lane', LANE, '--goal', 'route', '--work', w, '--out', sd],
            run=['/usr/bin/python3', '-I', rt + '/tools/autopilot/kit_wave.py', 'run-item', sd + '/spec.json']))
    return dict(die=die, type=tn, iter=resp['iter'], host=host, rt=rt, work=work, unit=unit, types=types,
                rebound=rebound_steps(os.path.join(os.path.dirname(os.path.dirname(lag)), 'off_kit'), host, work, tn, resp),
                kit_host=host, kit_dir=kit_work + '/gen/' + tn, stage=stage, gate=otrun,
                ready=work + '/gate/ROW-READY.json', specs=specs, state=os.path.join(os.path.dirname(os.path.dirname(lag)), 'rebuild'),
                post=COORD + '/lanes/posts/AUTOLOOP.md')


def rebound_steps(off_kit, host, work, tn, resp):
    """lockup construct only: after the gate, exact_lockup.py compares the kit's real bound cone (latches wired through)
    with the REALLY bound ON RTL of the gate; a mismatch stops the chain.  -> list of argv (empty for other constructs)"""
    if not any(l.get('scope', '').startswith('latch:') for r in resp.get('results', []) for l in r.get('lag', [])):
        return []
    ssh = ['ssh', '-o', 'ControlPath=none', host]
    d = work + '/rebound'
    libs = sorted(glob.glob(os.path.join(off_kit, 'macros', '*_tt.lib')))
    send = [os.path.join(AL, f) for f in AL_FILES] + [
        os.path.join(off_kit, 'rtl', tn + '_bound.sv'), os.path.join(off_kit, 'rtl', 'bind_cells.sv'),
        os.path.join(off_kit, 'constraint.sdc')] + libs
    check = [OTRUN, '--mem', '24', '--threads', '4', '--disk', '4', '--hosts', host, '--dir', work, '--', 'python3', '-B',
             d + '/exact_lockup.py', 'rebound', '--off-bound', d + '/' + tn + '_bound.sv', '--cells', d + '/bind_cells.sv',
             '--on-bound', work + '/gate/bind/rtl/' + tn + '.sv', '--on-cells', work + '/gate/bind/rtl/bind_cells.sv',
             '--sdc', d + '/constraint.sdc', '--out', d + '/out']
    for l in libs:
        check += ['--lib', d + '/' + os.path.basename(l)]
    return [ssh + ['mkdir -p %s/out' % Q(d)], ['scp', '-q', '-o', 'ControlPath=none'] + send + ['%s:%s/' % (host, d)], check]


def post(ch, kind, text):
    line = '- %s %s [AUTOLOOP/rebuild -> AUTOLOOP, CORE] %s %s: %s\n' % (time.strftime('%Y-%m-%d %H:%M PST'), kind, ch['die'], ch['type'], text)
    with open(ch['post'], 'a') as f:
        f.write(line)


def run_chain(ch, run=subprocess.run, poster=post):
    """the detached unit: stage -> row gate -> private-spec per type -> run-item -> collector line.  -> exit code"""
    def fail(why):
        open(os.path.join(ch['state'], 'FAILED'), 'w').write(why + '\n')
        poster(ch, 'FAILED', why)
        return 1
    for argv in ch['stage']:
        if run(argv).returncode:
            return fail('staging the row on %s failed: %s' % (ch['host'], ' '.join(argv[:2])))
    run(ch['gate'])
    r = run(['ssh', '-o', 'ControlPath=none', ch['host'], 'cat %s' % Q(ch['ready'])], capture_output=True, text=True)
    if r.returncode:
        return fail('row gate ended without ROW-READY (%s:%s/gate)' % (ch['host'], ch['work']))
    got = json.loads(r.stdout)
    if got.get('verdict', 'READY') != 'READY':
        return fail('row gate %s: %s' % (got.get('verdict'), str(got.get('why'))[:300]))
    plan = got['plan']['path']
    for argv in ch.get('rebound', []):
        if run(argv).returncode:
            return fail('rebound exactness check on the really bound ON RTL did not pass (%s:%s/rebound)' % (ch['host'], ch['work']))
    if ch.get('rebound'):
        poster(ch, 'EXACT', 'rebound check PASS on the gate-bound ON RTL (%s:%s/rebound/out/rebound.json)' % (ch['host'], ch['work']))
    procs = []
    for s in ch['specs']:
        if run([plan if a == '@GATE_PLAN@' else a for a in s['argv']]).returncode:
            return fail('private-spec refused %s' % s['type'])
        procs.append(s)
    rcs = {}
    if len(procs) == 1:
        rcs[procs[0]['type']] = run(procs[0]['run']).returncode
    else:
        live = {s['type']: subprocess.Popen(s['run']) for s in procs}
        rcs = {t: p.wait() for t, p in live.items()}
    open(os.path.join(ch['state'], 'DONE'), 'w').write(json.dumps(rcs) + '\n')
    poster(ch, 'RESULT', 'run-item ended, rc %s; kit %s:%s (result.json next to each spec); driver measures it next' % (rcs, ch['kit_host'], ch['kit_dir']))
    return 0 if all(v == 0 for v in rcs.values()) else 1


def kit_lines(ch):
    return ['AUTOLOOP_KIT %s %s' % (ch['kit_host'], ch['kit_dir']), 'AUTOLOOP_UNIT %s' % ch['unit']]


def finish(ch):
    out = os.environ.get('OUT')
    if out:
        json.dump({'host': ch['kit_host'], 'dir': ch['kit_dir'], 'unit': ch['unit']}, open(os.path.join(out, 'rebuild.json'), 'w'))
    print('\n'.join(kit_lines(ch)))
    return 0


TREE_GB = 70                                   # the kept gate fork (59.6 GB measured 12-03) plus its bind
SCRATCH_ROOTS = ('/srv/opentallas-scratch3', '/srv/opentallas-scratch2', '/srv/opentallas-scratch')


def fork_guard_gb(size_gb):
    """ot-tree-fork's destination disk floor (its documented formula, defaults): never overridden here"""
    return max(150.0, min(0.10 * size_gb, 300.0))


def pick_place(probes):
    """pure.  probes: {host: [(root, size_gb, avail_gb)]} of hosts that hold the die source (and the pre-row files).
    -> (host, root) with the largest room left above the fork floor; None when no disk can take the tree"""
    best = None
    for host, rows in sorted(probes.items()):
        for root, size, avail in rows:
            margin = avail - TREE_GB - fork_guard_gb(size)
            if margin >= 0 and (best is None or margin > best[0]):
                best = (margin, host, root)
    return None if best is None else best[1:]


def probe_hosts(cfg, die, types):
    g = GATE[die]
    d = cfg['dies'][g['die']]
    need = [d['src']] + [script for rx, script, _ in g.get('pre_rows', []) if any(re.fullmatch(rx, t) for t in types)]
    test = ' && '.join('test -e %s' % Q(p) for p in need)
    cmd = '%s && for r in %s; do test -d $r/claude && df -BG --output=size,avail $r | tail -1 | sed "s|^|$r |"; done' % (test, ' '.join(SCRATCH_ROOTS))
    out = {}
    for host in sorted(set(d.get('gen_hosts') or []) | set(d.get('hosts') or [])):
        try:
            r = sh(['ssh', '-o', 'ControlPath=none', '-o', 'ConnectTimeout=8', host, cmd], timeout=60)
        except subprocess.SubprocessError:
            continue
        rows = [(p[0], float(p[1].rstrip('G')), float(p[2].rstrip('G'))) for p in (l.split() for l in r.stdout.splitlines()) if len(p) == 3]
        if rows:
            out[host] = rows
    return out


def pick_host(cfg, die, types):
    """-> (host, scratch root): memory is admitted by ot-run (it queues); the disk floor of the tree fork decides where"""
    got = pick_place(probe_hosts(cfg, die, types))
    if got is None:
        raise Refuse('NO-HOST: no host with the die source has a disk that takes a %d-GB tree fork above its floor' % TREE_GB)
    return got


def unit_alive(unit):
    return bool(_fd_host(unit)) or sh(['systemctl', '--user', 'is-active', unit]).stdout.strip() in ('active', 'activating')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--apply'); ap.add_argument('--chain'); ap.add_argument('--dry', action='store_true')
    ap.add_argument('--config', default=os.path.join(COORD, 'autopilot/kit_wave.json'))
    ap.add_argument('--host', help='gate / gen host (default: ot-run --pick among hosts holding the die source)')
    a = ap.parse_args(argv)
    if a.chain:
        return run_chain(json.load(open(a.chain)))
    try:
        if not a.apply:
            raise Refuse('USAGE: --apply or --chain')
        apply_dir = os.path.abspath(a.apply)
        resp, lag = load_inputs(apply_dir)
        state = os.path.join(apply_dir, 'rebuild')
        saved = os.path.join(state, 'chain.json')
        if os.path.exists(saved) and not a.dry:
            ch = json.load(open(saved))
            if os.path.exists(os.path.join(state, 'FAILED')):
                raise Refuse('CHAIN-FAILED: ' + read(os.path.join(state, 'FAILED')).strip())
            if os.path.exists(os.path.join(state, 'DONE')) or unit_alive(ch['unit']):
                return finish(ch)
            raise Refuse('CHAIN-LOST: unit %s is gone without a result; inspect %s' % (ch['unit'], state))
        die, tn = resp['die'], resp['type']
        blocks = [x for x in (hold_row(read(os.path.join(COORD, 'lanes/handoff/AUTOLOOP/rebuild-holds.tsv')), die, tn),
                              live_job(read(os.path.join(COORD, 'lanes/TYPE-STATUS.tsv')), die, tn, probe_runs)) if x]
        if blocks and not a.dry:
            raise Refuse(blocks[0])
        cfg = json.load(open(a.config))
        if die not in GATE:
            raise Refuse('NOT-SUPPORTED: %s rebuild needs its prep / published-wrapper row path, not wired in this launcher' % die)
        host, root = (a.host, '/srv/opentallas-scratch2') if a.host else pick_host(cfg, die, resp['rebuild'].get('types') or [tn])
        sub_dir = {'QC': 'qwen_compute', 'HEAD': 's81_head'}[die]
        doc = accumulated(lag, os.path.join('physical/die_plan', sub_dir, 'autoloop_lag.json'), tn)
        text = json.dumps(doc, indent=1, sort_keys=True) + '\n'
        sha = hashlib.sha256(text.encode()).hexdigest()
        lag = os.path.join(apply_dir, 'rebuild_lag', 'lag.json')
        if not a.dry:
            os.makedirs(os.path.dirname(lag), exist_ok=True)
            open(lag, 'w').write(text)
        ch = make_chain(resp, lag, sha, cfg, host, os.path.realpath(RT),
                        os.environ.get('AUTOLOOP_REBUILD_ROOT') or root + '/claude/AUTOLOOP/rebuild')
        unit = ['systemd-run', '--user', '--collect', '--unit', ch['unit'], '/usr/bin/python3', '-I',
                os.path.abspath(__file__), '--chain', saved]
        if a.dry:
            for b in blocks:
                print('DRY would refuse: ' + b)
            for argv_ in ch['stage'] + [ch['gate']] + ch['rebound'] + [x for s in ch['specs'] for x in (s['argv'], s['run'])] + [unit]:
                print('DRY ' + ' '.join(Q(v) for v in argv_))
            for line in kit_lines(ch):
                print('DRY ' + line)
            return 0
        os.makedirs(state, exist_ok=True)
        json.dump(ch, open(saved, 'w'), indent=1)
        r = sh(unit)
        if r.returncode:
            os.unlink(saved)
            raise Refuse('UNIT-START: %s' % (r.stderr.strip().splitlines() or ['?'])[-1])
        post(ch, 'LAUNCH', 'unit %s, gate+gen host %s, kit %s' % (ch['unit'], host, ch['kit_dir']))
        return finish(ch)
    except Refuse as e:
        print(str(e))
        return 2
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as e:
        print('TOOL-ERROR: %s: %s' % (type(e).__name__, e))
        return 1


if __name__ == '__main__':
    sys.exit(main())


def _fd_host(unit):
    """COORD-MOVE 12-06: the host a unit still runs on when the hub moved away from it (tools/autopilot/foreign_drivers.py), else None"""
    import os as _os
    import sys as _sys
    _p = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "autopilot")
    if _p not in _sys.path:
        _sys.path.insert(0, _p)
    import foreign_drivers as _FD
    return _FD.unit_host(unit)
