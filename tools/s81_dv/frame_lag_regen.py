#!/usr/bin/env python3
"""frame_lag_regen.py -- AUTOLOOP/CONS-S81: the S81 die-level consumer of the autoloop lag record
(physical/die_plan/s81/autoloop_lag.json, schema autoloop.lag.v1).  DEFAULT OFF: bind_s81_current.sh calls it only
when FRAME_LAG is set; a record with no entry that changes anything writes nothing.

  regen   --lag L --manifest M --out DIR     (the one regeneration command, run before the die elaboration)
            column entries  scope frame:<master>:station:<station>   -> staged plan kit + flat twin calendar
                            (frame_band_plan.py --station-stage), DIR/frame_schedules/ (OT_XS_FRAME_SCHEDULE_DIR),
                            staged as-built manifest (the die elaborates the staged kit)
            svc entries     scope svc:*                               -> the same manifest gets the uniform defines
            DIR/frame_lag.json (record), DIR/manifest.path
          exit 0 regenerated, 10 nothing to do (nothing written), 1 refused
  check   --record DIR/frame_lag.json        per word member: the die source of the record's manifest still delays that
                                             member, and the calendar the compiler reads is the shifted one
  asb     --record DIR/frame_lag.json        as-built frame calendar of every staged master, unstaged and staged, and
                                             their difference = the cut (DIR/asb_schedule = OT_XS_ASB_SCHEDULE_DIR;
                                             yosys, ~32 GB, via ot-run)
  ages    --record R --ref-sinks A --sinks B --plan P   BoundDie ages: the sinks of every staged word member are one
                                             edge later than in the unstaged bind, no other column sink moved
  post    --record R --bind-dir D            what the bind runs after BIND: check, asb, ages, svc (one line each)
  svc     --record R --bind-dir D            post-bind: svc schedule table and ROM headers (svc_sched_from_bind.py,
                                             svc_rs_embed.py / svc_rs_tree.py --lat; lane SVC-SCHED's tools, called)
Nothing here is a gate of its own: each command's exit status goes into the bind's summary.
"""
import argparse
import collections
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / p) for p in ('tools', 'tools/autoloop', 'tools/s81_dv', 'tools/s81_dv/layer_prog',
                                        'tools/die_plan', 'tools/s81', 'tools/landed_parent')]
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
sys.dont_write_bytecode = True

SCHEMA = 'opentallas.s81.frame_lag_regen.v1'
COL_SCOPE = re.compile(r'^frame:(col_h\d+):station:(u_t\d+)$')
SVC_ROM_RUNS = (('svc_rs_embed', []), ('svc_rs_embed', ['--heads', '8']), ('svc_rs_tree', []))   # as SVC-SCHED runs them
SCHED_DIR = 'results/arch/s81_dv_1016/frame_l4_cluster/compiler'
ASB_DIR = 'results/arch/s81_dv_1016/frame_lp/asb_schedule'
NOTHING = 10


class Refused(Exception):
    pass


def need(c, msg):
    if not c:
        raise Refused(msg)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def dump(o, p):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(o, indent=1, sort_keys=True) + '\n')


def inroot(p):
    return str(Path(p).resolve().relative_to(ROOT))


def run_tool(argv, log):
    r = subprocess.run([sys.executable] + argv, cwd=ROOT, capture_output=True, text=True,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
    Path(log).parent.mkdir(parents=True, exist_ok=True)
    Path(log).write_text('$ ' + ' '.join(argv) + '\n' + r.stdout + r.stderr)
    tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or ['']
    need(r.returncode == 0, '%s rc %d: %s (log %s)' % (argv[0], r.returncode, tail[0][:300], log))


# ------------------------------------------------------------------------------------------------ the lag record
def classify(lag_path):
    """-> dict(col={master: [stations]}, svc={define: value|None}, entries, unconsumed, zero) of one lag table"""
    import cutreq
    need(Path(lag_path).is_file(), 'lag record %s does not exist' % lag_path)
    t = cutreq.load_lag(str(lag_path))
    need(t['die'] == 'S81', 'lag record is for die %s' % t['die'])
    tot = collections.OrderedDict()
    for e in t['entries']:
        k = (e['type'], e['scope'])
        d, r, a, args = tot.get(k, (0, 1, 1, []))
        tot[k] = (d + e['delta_cycles'], max(r, e['rate']), max(a, e['access_cycles']), args + [e.get('generator_args', [])])
    col, svc, un, zero, used = collections.defaultdict(set), {}, [], [], []
    for (typ, scope), (d, r, a, args) in tot.items():
        defs = svc_defines(args) if scope.startswith('svc:') else {}
        if (d, r, a) == (0, 1, 1) and not defs:
            zero.append(dict(type=typ, scope=scope))
            continue
        m = COL_SCOPE.match(scope)
        if m:
            master, st = m.groups()
            need(re.match(master + r'(_|$)', typ), 'type %s does not belong to the master of scope %s' % (typ, scope))
            need((d, r, a) == (1, 1, 1), '%s %s: the station-stage generator makes exactly +1 stage at rate 1 / access 1; '
                 'asked delta %d rate %d access %d (NO-GENERATOR-KNOB)' % (typ, scope, d, r, a))
            col[master].add(st)
        elif scope.startswith('svc:') and defs:
            need(typ.startswith('svc_'), 'svc scope on a non-svc type %s' % typ)
            for k, v in defs.items():
                svc[k] = v if v is None else max(v, svc.get(k) or 0)
        else:
            un.append(dict(type=typ, scope=scope, delta_cycles=d, rate=r, access_cycles=a))
            continue
        used.append(dict(type=typ, scope=scope, delta_cycles=d, rate=r, access_cycles=a))
    return dict(col={k: sorted(v) for k, v in sorted(col.items())}, svc=dict(sorted(svc.items())), entries=used,
                unconsumed=un, zero=zero, active=bool(used or un))


def svc_defines(arglists):
    """{define: depth|None} named by '--define NAME[=N]' of the svc generator args (uniform over all 16 slices)"""
    out = {}
    for args in arglists:
        for i, a in enumerate(args):
            if a == '--define' and i + 1 < len(args):
                k, _, v = args[i + 1].partition('=')
                out[k] = max(int(v), out.get(k) or 0) if v else None
    return out


# ------------------------------------------------------------------------------------------------ regen
def manifest_base(mpath, ab):
    b = ab.get('base')
    if b is None:
        return ROOT
    return (Path(b) if Path(b).is_absolute() else mpath.parent / b).resolve()


def plan_kit(ab, master):
    hit = sorted({f for f in ab.get('files', []) if f.endswith('/%s_l4_lp_plan_kit.sv' % master)})
    need(len(hit) == 1, 'the manifest does not name exactly one %s plan kit: %s' % (master, hit))
    return hit[0]


def staged_manifest(ab, mpath, work, replace, defines):
    """a copy of the manifest under work/ with the staged sources and the extra defines; every path stays relative"""
    m = json.loads(json.dumps(ab))
    for k, v in m.items():
        if isinstance(v, list):
            m[k] = [replace.get(x, x) if isinstance(x, str) else x for x in v]
    m['base'] = os.path.relpath(ROOT, work)
    if isinstance(m.get('map_file'), str):
        m['map_file'] = os.path.relpath((mpath.parent / ab['map_file']).resolve(), work)
    if defines:
        import rows_s81_svc_defines as ROW
        m['defines'] = ROW.merge_defines(m.get('defines', []),
                                         [k if v is None else '%s=%d' % (k, v) for k, v in defines.items()])[0]
    m['note'] = 'AUTOLOOP/CONS-S81 lag regeneration of %s. %s' % (inroot(mpath), m.get('note', ''))
    p = work / 'asbuilt_lag.json'
    dump(m, p)
    return p


def regen(lag, manifest, out):
    c = classify(lag)
    if not c['active']:
        return NOTHING
    out = Path(out).resolve()
    mpath = Path(manifest)
    mpath = (mpath if mpath.is_absolute() else ROOT / mpath).resolve()
    ab = json.loads(mpath.read_text())
    need(manifest_base(mpath, ab) == ROOT, 'the manifest base is not this checkout: run the tool of that source tree')
    kits = {m: plan_kit(ab, m) for m in c['col']}
    key = hashlib.sha256(json.dumps([c['col'], c['svc'], sha(mpath), {m: sha(ROOT / k) for m, k in kits.items()}],
                                    sort_keys=True).encode()).hexdigest()[:12]
    work = ROOT / 'work' / 'frame_lag' / key            # inside the checkout: the twin spec is a repository path
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    shutil.rmtree(out / 'frame_schedules', ignore_errors=True)
    masters, replace = {}, {}
    for master, stations in c['col'].items():
        d = work / master
        d.mkdir()
        kit = d / ('%s_l4_lp_plan_kit.sv' % master)
        run_tool(['tools/s81_dv/frame_band_plan.py', '--master', master, '--from', kits[master], '--station-stage',
                  ','.join(stations), '--twin-dir', inroot(d / 'twin'), '--out', inroot(kit), '--map',
                  inroot(d / 'map.json')], out / ('frame_lag_%s.log' % master))
        mp = json.loads((d / 'map.json').read_text())
        em = mp['emission_delta'][master]
        masters[master] = dict(
            stations=stations, members=sorted({'%s.%s' % (e['station'], e['port']) for e in mp['plan_edits']}),
            kit_from=kits[master], kit_from_sha256=sha(ROOT / kits[master]), kit=inroot(kit), kit_sha256=sha(kit),
            map=inroot(d / 'map.json'), spec=mp['twin']['spec'], schedule=em['schedule'],
            base_schedule=mp['twin']['base_schedule'], element_added_edges=em['elements'], pair_off=em['pair_off'])
        replace[kits[master]] = inroot(kit)
    sdir = out / 'frame_schedules'
    if masters:
        sdir.mkdir(parents=True)
        for f in sorted((ROOT / SCHED_DIR).glob('*_schedule.json')):
            shutil.copyfile(f, sdir / f.name)
        for master, r in masters.items():
            shutil.copyfile(ROOT / r['schedule'], sdir / ('%s_schedule.json' % master))
            r['consumer_schedule_sha256'] = sha(sdir / ('%s_schedule.json' % master))
    man = staged_manifest(ab, mpath, work, replace, c['svc'])
    rec = dict(schema=SCHEMA, lag=str(Path(lag).resolve()), lag_sha256=sha(lag), manifest_from=str(mpath),
               manifest=str(man), manifest_sha256=sha(man), work=str(work), frame_schedules=str(sdir) if masters else None,
               masters=masters, svc_defines=c['svc'], consumed=c['entries'], unconsumed=c['unconsumed'], zero=c['zero'])
    dump(rec, out / 'frame_lag.json')
    (out / 'manifest.path').write_text(str(man) + '\n')
    return 0


# ------------------------------------------------------------------------------------------------ check
def load_record(p):
    r = json.loads(Path(p).read_text())
    need(r.get('schema') == SCHEMA, '%s is not a %s record' % (p, SCHEMA))
    r['_dir'] = str(Path(p).resolve().parent)
    return r


def check_source(master, stations, text):
    """per word member of the staged stations: is it delayed in this die source? -> (members, problems)"""
    import frame_station_stage as FSS
    members, bad, found = set(), [], set()
    for name, a, b in FSS.modules(text):
        if not re.fullmatch(r'%s_l4_lp_r\d\w*' % master, name):
            continue
        ins = FSS.instances(text[a:b])
        for st in FSS.targets(ins, [s for s in stations if s in ins]):
            found.add(st)
            for p in FSS.forward_ports(ins[st]['master'], ins[st]['conns']):
                mem = '%s.%s' % (st, p)
                members.add(mem)
                rl = ins.get(FSS.PREFIX + st[2:] + '_' + p)
                pin = FSS.bits_of(ins[st]['conns'][p][0])
                if rl is None or FSS.bits_of(rl['conns']['i'][0]) != pin:
                    bad.append('member %s not shifted in module %s' % (mem, name))
    for s in stations:
        if s not in found:
            bad.append('station %s not found in any %s band module' % (s, master))
    return sorted(members), bad


def check_calendar(master, r, sched_file):
    """the calendar the compiler reads == a fresh extraction of the staged twin, shifted by pair_off against the base"""
    import frame_schedule as FS
    import frame_return_plan as RP
    bad = []
    if not Path(sched_file).is_file():
        return ['no consumer calendar %s' % sched_file]
    got = json.loads(Path(sched_file).read_text())
    base = json.loads((ROOT / r['base_schedule']).read_text())
    fresh = FS.extract(ROOT / r['spec'])
    for k in ('station_inputs', 'topology', 'station_depth', 'source_sha256'):
        if got.get(k) != fresh.get(k):
            bad.append('%s calendar is stale: %s differs from a fresh extraction of the staged frame' % (master, k))
    a0, a1 = RP.schedule_paths(base), RP.schedule_paths(got)
    for pair, k in sorted(r['pair_off'].items(), key=lambda kv: int(kv[0])):
        p = int(pair)
        d = {q: a1[p][q] - a0[p][q] for q in ('x', 'go', 'cfg_v', 'go_tag') if a0[p][q] is not None}
        if set(d.values()) != {k}:
            bad.append('%s calendar: pair %d moved by %s, the cut moved it by %d' % (master, p, d, k))
            break
    return bad


def check(record, lag=None, mutate=None):
    """mutate (must-fail controls, nothing is written): 'stale' = the compiler reads the unshifted calendar;
    'drop:<inst.port>' = the die source delays every member of the column word but that one"""
    r = load_record(record)
    drop = mutate[5:] if mutate and mutate.startswith('drop:') else None
    need(mutate in (None, 'stale') or drop, 'unknown mutation %s' % mutate)
    need(drop is None or any(drop in m['members'] for m in r['masters'].values()), 'no such member %s' % drop)
    bad = []
    if sha(lag or r['lag']) != r['lag_sha256']:
        bad.append('the lag record changed since the regeneration: regenerate')
    if sha(r['manifest']) != r['manifest_sha256']:
        bad.append('the staged manifest changed since the regeneration')
    man = json.loads(Path(r['manifest']).read_text())
    members = {}
    for master, m in r['masters'].items():
        kit = plan_kit(man, master)
        text = (ROOT / kit).read_text()
        if drop in m['members']:
            text = drop_member(master, m, drop)
        members[master], b = check_source(master, m['stations'], text)
        bad += b
        if sha(ROOT / kit) != m['kit_sha256']:
            bad.append('%s: the die source %s is not the regenerated plan kit' % (master, kit))
        sched = Path(r['frame_schedules']) / ('%s_schedule.json' % master)
        if mutate == 'stale':
            sched = ROOT / m['base_schedule']
        bad += check_calendar(master, m, sched)
    return dict(members=members, problems=bad)


def drop_member(master, m, member):
    """the plan kit with the stage on every member of the column word except `member` (frame_station_stage mutant path)"""
    import frame_station_stage as FSS
    ports = {tuple(q.split('.')) for q in m['members'] if q != member}
    insts = sorted({q[0] for q in ports} | {q[0].replace('__payload', '') for q in ports})
    return FSS.stage_sv((ROOT / m['kit_from']).read_text(), r'%s_l4_lp_r\d\w*' % master, insts, ports,
                        allow_partial=True)[0]


# ------------------------------------------------------------------------------------------------ as-built calendar
def asb_run(master, variant, manifest, out, mem_gb):
    run_tool(['tools/s81_dv/frame_schedule_asb.py', '--master', master, '--var', variant, '--out', str(out), '--work',
              str(out / 'work' / (master + '_' + variant)), '--mem-gb', str(mem_gb), '--manifest', inroot(manifest)],
             out / ('%s_%s.log' % (master, variant)))
    return json.loads((out / ('%s_l4_lp_asb_%s_schedule.json' % (master, variant))).read_text())


def asb_compare(base, got, pair_off):
    """as-built calendars carry a station delta in added_edges (x paths and go / cfg / tag control): every pair must be
    later by exactly the recorded cut, the return links unchanged"""
    bad = []
    for e, st in sorted(base['station_inputs'].items(), key=lambda kv: int(kv[0][1:])):
        want, now = pair_off.get(e[1:], 0), got['station_inputs'][e]
        d = collections.defaultdict(set)
        for pin, v in st['inputs'].items():
            d[now['inputs'][pin]['paths'][0]['added_edges'] - v['paths'][0]['added_edges']].add(pin)
        for pin, v in st['control'].items():
            d[now['control'][pin]['added_edges'] - v['added_edges']].add(pin)
        if set(d) != {want}:
            bad.append('%s: as-built calendar moved %s, the cut moved the pair by %d'
                       % (e, {k: sorted(x)[:4] for k, x in sorted(d.items())}, want))
    links = lambda s: ([(n, v['link_a'], v['link_b']) for n, v in sorted(s['topology']['nodes'].items())],
                       s['topology']['root_link'])
    if links(base) != links(got):
        bad.append('as-built return links moved')
    return bad


def asb(record, mem_gb=24, variants=('x', 'nx'), mutate=None):
    """-> (out dir, problems).  Both sides are extracted: the unstaged frame from the manifest the record started from,
    the staged one from the record's manifest.  mutate (must FAIL): 'stale' = the unstaged calendar is the one read;
    'drop:<inst.port>' = the die source delays every member but that one"""
    r = load_record(record)
    out = Path(r['_dir']) / ('asb_schedule' if not mutate else 'asb_mut_' + re.sub(r'\W', '_', mutate))
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    for f in sorted((ROOT / ASB_DIR).glob('*.json')):          # unstaged masters keep their committed records
        if not any(f.name.startswith(m + '_') for m in r['masters']):
            shutil.copyfile(f, out / f.name)
    manifest, bad = Path(r['manifest']), []
    base_man = Path(r['manifest_from'])
    for master, m in r['masters'].items():
        drop = mutate[5:] if mutate and mutate.startswith('drop:') else None
        if drop in m['members']:
            work = Path(r['work']) / ('mut_' + re.sub(r'\W', '_', drop))
            work.mkdir(exist_ok=True)
            kit = work / ('%s_l4_lp_plan_kit.sv' % master)
            kit.write_text(drop_member(master, m, drop))
            ab = json.loads(base_man.read_text())
            manifest = staged_manifest(ab, base_man, work, {m['kit_from']: inroot(kit)}, r['svc_defines'])
        for v in variants:
            base = asb_run(master, v, base_man, out / 'base', mem_gb)
            if mutate == 'stale':
                got = base
            else:
                try:
                    got = asb_run(master, v, manifest, out, mem_gb)
                except Refused as e:          # the extractor itself refuses a misaligned frame
                    if not drop:
                        raise
                    bad.append('%s %s: extraction refused: %s' % (master, v, str(e)[:200]))
                    continue
            bad += ['%s %s %s' % (master, v, x) for x in asb_compare(base, got, m['pair_off'])]
    return out, bad


# ------------------------------------------------------------------------------------------------ BoundDie ages
SRC_PIN = re.compile(r'^(?P<frame>[^.]+)\.u_r\d\.u_(?P<inst>t\d+(?:__payload)?|cf|y_stg_\w+)\.(?P<port>\w+)(?:\[(?P<bit>\d+)\])?$')
STAGE_IN = re.compile(r'^(?P<relay>.*\.u_y_stg_\w+)\.i(?P<bit>\[\d+\])?$')


def master_frames(master, plan, manifest):
    """die frame instances whose r0 band is a <master> type (binder map + plan partition types)"""
    mpath = Path(manifest)
    ab = json.loads(mpath.read_text())
    ab = ab.get('asbuilt', ab)
    parts = json.loads((mpath.parent / ab['map_file']).read_text())['parts']
    types = {p['name']: p['type'] for p in json.loads(Path(plan).read_text())['partitions']}
    out = {k.split('.')[0] for k, v in parts.items()
           if k.endswith('.u_r0') and re.match(master + r'_r0(_|$)', types.get(v, ''))}
    need(out, 'no %s frame instance in %s / %s' % (master, plan, manifest))
    return out


def column_sinks(path, frames):
    """{sink pin: (source pin, age)} of the bound sinks fed by a column station or the column FIFO of those frames, with
    the station-stage relays folded in: they are leaf instances of the frame (a sink behind one names the relay, not
    the station), so the age is the relay's input age + 1 edge + the age behind it, from the original source"""
    from bound_die import object_items
    out = {}
    for k, v in object_items(path):
        if isinstance(v, list) and len(v) == 4 and v[0] == 'pin':
            m = SRC_PIN.match(v[1])
            if m and m.group('frame') in frames and m.group('port') not in ('rs', 'ck'):
                out[k] = (v[1], v[2])
    stage = {}
    for k in list(out):
        m = STAGE_IN.match(k)
        if m:
            stage['%s.o%s' % (m.group('relay'), m.group('bit') or '')] = out.pop(k)
    for k, (src, age) in list(out.items()):
        if '.u_y_stg_' in src and src in stage:
            s0, a0 = stage[src]
            out[k] = (s0, age + a0 + 1 if isinstance(age, int) and isinstance(a0, int) else None)
    return out


def ages(record, ref_sinks, sinks, plan, manifest=None, frames=None):
    """BoundDie reads every transport age from bind_sinks: the sinks fed by each staged word member must be exactly one
    edge later than in the unstaged bind, in every instance of the master; every other column sink unchanged"""
    r = load_record(record)
    mm = {}                                           # frame -> staged members
    for master, m in r['masters'].items():
        fr = frames or master_frames(master, plan, manifest or r['manifest_from'])
        for f in fr:
            mm[f] = set(m['members'])
    need(mm, 'the record stages no column member')
    a, b = column_sinks(ref_sinks, set(mm)), column_sinks(sinks, set(mm))
    bad, hit, other, ex = collections.Counter(), collections.Counter(), collections.Counter(), {}

    def fail(what, row):
        bad[what] += 1
        ex.setdefault(what, row)
    for key in sorted(set(a) | set(b)):
        if key not in a or key not in b or a[key][0] != b[key][0]:
            fail('sink set / source differs', [key, a.get(key), b.get(key)])
            continue
        m = SRC_PIN.match(a[key][0])
        member = 'u_%s.%s' % (m.group('inst'), m.group('port'))
        if not (isinstance(a[key][1], int) and isinstance(b[key][1], int)):
            fail('%s: unmeasured age' % member, [key, a[key], b[key]])
            continue
        d = b[key][1] - a[key][1]
        if member in mm[m.group('frame')]:
            hit[member] += 1
            if d != 1:
                fail('%s: %s' % (member, 'age_edges not updated' if d == 0 else 'age moved by %d' % d),
                     [key, a[key], b[key]])
        else:
            other[d] += 1
            if d:
                fail('unstaged column source %s moved by %d' % (member, d), [key, a[key], b[key]])
    for mem in sorted(set().union(*mm.values())):
        if not hit[mem]:
            bad['%s: UNOBSERVED (no bound sink is fed by it)' % mem] += 1
    return dict(frames=sorted(mm), checked_sinks=dict(sorted(hit.items())), other_column_sinks_by_delta=dict(other),
                problems=['%s (%d bits)' % (k, n) for k, n in sorted(bad.items())], examples=ex)


# ------------------------------------------------------------------------------------------------ svc ROM
def rom_stale(rom, tree=None):
    """generated ROM headers whose content (comments aside) differs from the header of the same name the die elaborates"""
    tree = Path(tree or ROOT / 'rtl/dsrom_sys')
    strip = lambda p: [x for x in (re.sub(r'//.*', '', l).strip() for l in Path(p).read_text().splitlines()) if x]
    out = []
    for f in sorted(Path(rom).rglob('*.svh')):
        have = sorted(tree.rglob(f.name))
        if not have or any(strip(h) != strip(f) for h in have):
            out.append(f.name)
    return out


def svc(record, bind_dir):
    r = load_record(record)
    if not r['svc_defines']:
        return None
    out = Path(r['_dir']) / 'svc_sched'
    out.mkdir(parents=True, exist_ok=True)
    table = out / 'svc_sched_lat.json'
    run_tool(['tools/s81_dv/svc_rs/svc_sched_from_bind.py', str(Path(bind_dir).resolve()), '--out', str(table)],
             out / 'svc_sched_from_bind.log')
    t = json.loads(table.read_text())
    need(not t.get('hypothetical') and not t.get('torn'), 'svc schedule table is hypothetical / torn')
    for i, (tool, extra) in enumerate(SVC_ROM_RUNS):
        run_tool(['tools/s81_dv/svc_rs/%s.py' % tool, '--lat', str(table), '--out', str(out / 'rom')] + extra,
                 out / ('%s_%d.log' % (tool, i)))
    return dict(table=str(table), table_sha256=sha(table), rom=str(out / 'rom'), stale_in_tree=rom_stale(out / 'rom'),
                files={str(f.relative_to(out / 'rom')): sha(f) for f in sorted((out / 'rom').rglob('*')) if f.is_file()})


def post(record, bind_dir, ref_sinks=None, mem_gb=24, do_asb=True, plan=None):
    """the bind's step after BIND: -> (rows [(name, 'PASS'|'FAIL'|'NOT RUN', text)])"""
    r = load_record(record)
    d, rows = Path(r['_dir']), []

    def step(name, fn):
        try:
            rows.append((name,) + fn())
        except Refused as e:
            rows.append((name, 'FAIL', str(e)))
    if r['masters']:
        def c():
            res = check(record)
            dump(res, d / 'check.json')
            return ('FAIL' if res['problems'] else 'PASS',
                    '; '.join(res['problems'])[:300] or 'members %s' % res['members'])
        step('CHECK', c)
        if do_asb:
            def s():
                out, bad = asb(record, mem_gb)
                return ('FAIL' if bad else 'PASS', '; '.join(bad)[:300] or str(out))
            step('ASB', s)
        else:
            rows.append(('ASB', 'NOT RUN', 'as-built frame calendar skipped by request'))
        if ref_sinks and plan:
            def g():
                res = ages(record, ref_sinks, Path(bind_dir) / 'bind_sinks.json', plan)
                dump(res, d / 'ages.json')
                return ('FAIL' if res['problems'] else 'PASS', '; '.join(res['problems'])[:300] or
                        '%d sink bits of the staged members one edge later' % sum(res['checked_sinks'].values()))
            step('AGES', g)
        else:
            rows.append(('AGES', 'NOT RUN', 'needs the plan and a reference bind_sinks.json (FRAME_LAG_REF_SINKS)'))
        env = {'OT_XS_FRAME_SCHEDULE_DIR': r['frame_schedules']}
        if do_asb:
            env['OT_XS_ASB_SCHEDULE_DIR'] = str(d / 'asb_schedule')
        (d / 'calendar.env').write_text(''.join('export %s=%s\n' % kv for kv in env.items()))
    if r['svc_defines']:
        def v():
            res = svc(record, bind_dir)
            dump(res, d / 'svc.json')
            text = 'table %s, ROM in %s' % (res['table_sha256'][:12], res['rom'])
            if res['stale_in_tree']:           # the die elaborated the former ROM: install, then bind again
                return ('NOT RUN', 'this bind holds a stale schedule ROM (%s): install %s and re-bind'
                        % (', '.join(res['stale_in_tree']), text))
            return ('PASS', text + ', equal to the ROM this bind elaborated')
        step('SVC', v)
    for u in r['unconsumed']:
        rows.append(('UNCONSUMED', 'NOT RUN', 'NO-CONSUMER %s %s delta %d' % (u['type'], u['scope'], u['delta_cycles'])))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('regen')
    p.add_argument('--lag', required=True); p.add_argument('--manifest', required=True); p.add_argument('--out', required=True)
    p = sub.add_parser('check'); p.add_argument('--record', required=True); p.add_argument('--lag')
    p.add_argument('--mutate', help='stale | drop:<inst.port> (must FAIL)')
    p = sub.add_parser('asb'); p.add_argument('--record', required=True); p.add_argument('--mem-gb', type=int, default=24)
    p.add_argument('--var', action='append', choices=('x', 'nx'))
    p.add_argument('--mutate', help='stale | drop:<inst.port> (must FAIL)')
    p = sub.add_parser('ages'); p.add_argument('--record', required=True); p.add_argument('--ref-sinks', required=True)
    p.add_argument('--sinks'); p.add_argument('--out'); p.add_argument('--plan', required=True)
    p.add_argument('--manifest', help='manifest whose map_file names the frames (default: the record\'s source one)')
    p.add_argument('--mutate', choices=('not-updated',), help='must FAIL: the ages of the reference are read')
    p = sub.add_parser('post'); p.add_argument('--record', required=True); p.add_argument('--bind-dir', required=True)
    p.add_argument('--ref-sinks'); p.add_argument('--mem-gb', type=int, default=24); p.add_argument('--plan')
    p.add_argument('--no-asb', action='store_true')
    p = sub.add_parser('svc'); p.add_argument('--record', required=True); p.add_argument('--bind-dir', required=True)
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'regen':
            rc = regen(a.lag, a.manifest, a.out)
            if rc == 0:
                r = load_record(Path(a.out) / 'frame_lag.json')
                print('FRAME_LAG regenerated: column %s, svc %s, not consumed %d -> %s'
                      % ({m: v['stations'] for m, v in r['masters'].items()}, r['svc_defines'], len(r['unconsumed']),
                         r['manifest']))
                for u in r['unconsumed']:
                    print('FRAME_LAG NO-CONSUMER %s %s delta %d' % (u['type'], u['scope'], u['delta_cycles']))
            return rc
        if a.cmd == 'check':
            res = check(a.record, a.lag, a.mutate)
            for x in res['problems']:
                print('FRAME_LAG_CHECK FAIL ' + x)
            print('FRAME_LAG_CHECK %s members %s' % ('FAIL' if res['problems'] else 'PASS', res['members']))
            return 1 if res['problems'] else 0
        if a.cmd == 'asb':
            out, bad = asb(a.record, a.mem_gb, a.var or ['x', 'nx'], a.mutate)
            for x in bad:
                print('FRAME_LAG_ASB FAIL ' + x)
            print('FRAME_LAG_ASB %s %s' % ('FAIL' if bad else 'PASS', out))
            return 1 if bad else 0
        if a.cmd == 'post':
            rows = post(a.record, a.bind_dir, a.ref_sinks, a.mem_gb, not a.no_asb, a.plan)
            for x in rows:
                print('FRAME_LAG_POST %s %s %s' % x)
            st = {x[1] for x in rows}
            return 1 if 'FAIL' in st else 3 if 'NOT RUN' in st else 0
        if a.cmd == 'ages':
            new = a.ref_sinks if a.mutate else a.sinks
            need(new, 'ages needs --sinks')
            res = ages(a.record, a.ref_sinks, new, a.plan, a.manifest)
            if a.out:
                dump(res, a.out)
            for x in res['problems']:
                print('FRAME_LAG_AGES FAIL ' + x)
            print('FRAME_LAG_AGES %s staged-member sinks %s, other column sinks by delta %s'
                  % ('FAIL' if res['problems'] else 'PASS', res['checked_sinks'], res['other_column_sinks_by_delta']))
            return 1 if res['problems'] else 0
        res = svc(a.record, a.bind_dir)
        print('FRAME_LAG_SVC %s' % (json.dumps(res) if res else 'no svc entry'))
        return 0
    except Refused as e:
        print('FRAME_LAG REFUSED %s' % e)
        return 1


if __name__ == '__main__':
    sys.exit(main())
