#!/usr/bin/env python3
"""propagate.py -- DIECOMP experiment E2 (change propagation) on one type fragment. Stdlib only; adds no gate.

  propagate.py run    --input F --lock L --out DIR  [--plan P --plan-root R] [--view-store DIR ...]
                      [--bench] [--adopt NAME=LOG=ODIR=TWINDIR[=N] ...] [--par N] [--jobs J]
  propagate.py check  --input F --lock L --out DIR  [--no-regen] [same view options]
  propagate.py shadow --input F --out DIR          (+1 on every station of the fragment; find unlisted consumers)

One fact changes in die_lock.json; this runs generator -> lag.json -> consumers -> netlist checks -> exactness benches
-> manifest. Every output records the input / lock / source hashes it was made from. `check` regenerates what is out of
date and says STALE only for what it cannot regenerate. --out must be inside the repository (the twin spec is a
repository path). Everything family specific is in the input fragment; the generator, consumers and benches are the
existing tools, called, not copied. Nothing here knows the vehicle: generator argv, knobs, lag scopes, consumers,
bench argv / verdict patterns and the netlist plugin all come from the input fragment.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
sys.dont_write_bytecode = True


class Refused(Exception):
    pass


def shaf(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def sha_obj(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def dump(o, p):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(o, indent=1, sort_keys=True) + '\n')


def rel(p):
    return str(Path(p).resolve().relative_to(ROOT))


def sub(argv, v):
    out = []
    for a in argv:
        for k, x in v.items():
            a = a.replace('{%s}' % k, x)
        out.append(a)
    return out


class Ctx:
    def __init__(self, a):
        self.a = a
        self.inp = json.loads(Path(a.input).read_text())
        self.lock = json.loads(Path(a.lock).read_text()) if getattr(a, 'lock', None) else \
            dict(schema='diecomp.lock.v0', die=self.inp['die'], input_sha=None, entries={})
        self.out = Path(a.out).resolve()
        self.orel = rel(self.out)
        self.input_sha, self.lock_sha = sha_obj(self.inp), sha_obj(self.lock)
        src = list(self.inp['generator']['sources']) + ['tools/diecomp/propagate.py', self.inp['netcheck']['plugin']]
        self.sources = {f: shaf(ROOT / f) for f in sorted(set(src))}
        self.outputs = {}
        self.steps = []

    def run(self, argv, step, log=None, env=None):
        argv = [sys.executable if x == 'python3' else x for x in argv]
        t = time.time()
        r = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, env=env)
        if log:
            Path(log).parent.mkdir(parents=True, exist_ok=True)
            Path(log).write_text(r.stdout + r.stderr)
        self.steps.append(dict(step=step, argv=[x if x != sys.executable else 'python3' for x in argv],
                               rc=r.returncode, seconds=round(time.time() - t, 1)))
        return r

    def must(self, argv, step, log=None):
        r = self.run(argv, step, log)
        if r.returncode:
            raise Refused('%s: rc %d: %s' % (step, r.returncode, ' | '.join((r.stdout + r.stderr).strip().splitlines()[-3:])))
        return r

    def record(self, path, step):
        p = Path(path)
        self.outputs[rel(p)] = dict(sha256=shaf(p), step=step, input_sha=self.input_sha, lock_sha=self.lock_sha,
                                    source_sha=sha_obj(self.sources))


def plugin(c):
    """the vehicle's netlist reader named by the input fragment: depth(module, port) and run(inp, dataflows, outdir)"""
    spec = importlib.util.spec_from_file_location('diecomp_netcheck', ROOT / c.inp['netcheck']['plugin'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ------------------------------------------------------------------------------------------- lock -> generator knobs
def knobs(c):
    """-> {dataflow id: added stages}. Every lock entry must map to a dataflow word and to an existing knob."""
    typ, mx = c.inp['type'], c.inp['generator']['knobs'][c.inp['generator']['knob']]['max_stages']
    by = {d['lag_scope']: d for d in c.inp['dataflow']}
    add = {}
    for k, e in c.lock['entries'].items():
        if e['type'] != typ:
            continue
        d = by.get(e['lag_scope'])
        if d is None:
            raise Refused('lock entry %s: no dataflow word with lag_scope %s' % (k, e['lag_scope']))
        if e['rate'] != 1 or e['access_cycles'] != 1 or e['reset_stages'] or e['reseat']:
            raise Refused('lock entry %s: NO-GENERATOR-KNOB (rate / access / reset / reseat)' % k)
        if e['min_stages'] > mx:
            raise Refused('lock entry %s: NO-GENERATOR-KNOB min_stages %d > %d' % (k, e['min_stages'], mx))
        if e['min_stages']:
            add[d['id']] = e['min_stages']
    return add


def words(c, ids=None):
    return [dict(w, dataflow=d['id'], knob_value=d['knob_value'], lag_scope=d['lag_scope'])
            for d in c.inp['dataflow'] if ids is None or d['id'] in ids for w in d['words']]


def generate(c, add):
    g = c.inp['generator']
    gd = c.out / 'gen'
    knob = g['knob']
    res = dict(knob_state={knob: []}, byte_identity=[])
    if not add:
        keep = gd / 'regen'
        shutil.rmtree(keep, ignore_errors=True)
        with tempfile.TemporaryDirectory(prefix='diecomp_off.') as t:   # outside the tree: headers embed paths inside it
            c.must(sub(g['off']['argv'], dict(keep=t)), 'generator.off', gd / 'off.log')
            shutil.copytree(t, keep)
        for made, committed in g['off']['compare']:
            p = keep / made
            same = p.read_bytes() == (ROOT / committed).read_bytes()
            res['byte_identity'].append(dict(committed=committed, identical=same, sha256=shaf(p)))
            c.record(p, 'generator.off')
        res['twin_spec'] = g['off']['spec']
        res['schedule_ref'] = g['off']['schedule']
        res['plan'] = {t['name']: str(ROOT / t['from']) for t in g['on']['targets']}
        res['map'] = None
        return res
    values = [d['knob_value'] for d in c.inp['dataflow'] if d['id'] in add]
    res['knob_state'][knob] = values
    gd.mkdir(parents=True, exist_ok=True)
    kf = gd / 'knobs.json'                 # for a table knob (value = rows) the generator reads this file
    dump({d['knob_value']: add[d['id']] for d in c.inp['dataflow'] if d['id'] in add}, kf)
    c.record(kf, 'generator.knobs')
    res['plan'] = {}
    for t in g['on']['targets']:
        td = gd / t['name']
        shutil.rmtree(td, ignore_errors=True)
        td.mkdir(parents=True)
        v = dict(knob_values=','.join(values), knobs_file=rel(kf), source=t['from'],
                 out=rel(td) + '/' + Path(t['from']).name, map=rel(td) + '/map.json', twin_dir=rel(td) + '/twin')
        c.must(sub(g['on']['argv'], v), 'generator.on.' + t['name'], td / 'generator.log')
        for f in sorted(td.rglob('*')):
            if f.is_file() and f.suffix != '.log':
                c.record(f, 'generator.on.' + t['name'])
        res['plan'][t['name']] = str(ROOT / v['out'])
        if t.get('lag_source'):
            res['map'] = json.loads((ROOT / v['map']).read_text())
            res['twin_spec'] = sub([g['on']['twin_spec']], v)[0]
            res['schedule_ref'] = sub([g['on']['schedule']], v)[0]
        if t.get('record'):
            body = lambda p: Path(p).read_text().split('\n', 1)[1]
            res['byte_identity'].append(dict(committed=t['record'], identical=body(ROOT / v['out']) == body(ROOT / t['record']),
                                             note='header line (names the --from path) excluded'))
    # declared word == generated cut, member by member (a declaration is a hint that is checked)
    mp = g['on']['map_cut']                # where the generator says what it cut
    cut = {(e[mp['inst']], e[mp['port']], e[mp['width']]) for e in res['map'][mp['list']]}
    dec = {(w['inst'], w['port'], w['width']) for w in words(c, set(add))}
    if cut != dec:
        raise Refused('WORD-DIFFERS: generator cut minus declared %s; declared minus cut %s' % (sorted(cut - dec), sorted(dec - cut)))
    res['word_check'] = 'declared word == generated cut (%d members)' % len(cut)
    return res


def lag_table(c, add, gen):
    P = plugin(c)
    inst = {i['id']: i for i in c.inp['instances']}
    mods = {k['id']: k['module'] for k in c.inp['cores']}
    out = {}
    for w in words(c):
        full = c.inp['scope_prefix'] + w['inst']
        mod = mods[inst[full]['core']]
        depth = P.depth(mod, w['port'])                 # extracted from the core source, never typed
        k = add.get(w['dataflow'], 0)
        out['%s.%s' % (full, w['port'])] = dict(bits=w['width'], module=mod, core_depth=depth, added=k, cycles=depth + k,
                                              lag_scope=w['lag_scope'], dataflow=w['dataflow'])
    t = dict(schema='diecomp.lag.v0', die=c.inp['die'], type=c.inp['type'], input_sha=c.input_sha, lock_sha=c.lock_sha,
             words=out, generator_delta={},
             types={c.inp['type']: [dict(scope=d['lag_scope'], delta_cycles=add[d['id']], rate=1, access_cycles=1)
                                    for d in c.inp['dataflow'] if d['id'] in add]})
    if gen['map']:
        d = gen['map']
        for k in c.inp['generator']['on']['map_delta']:       # path into the generator's own lag record
            d = d[k]
        t['generator_delta'] = d
    p = c.out / 'diecomp' / 'lag.json'
    dump(t, p)
    c.record(p, 'lag')
    return t


def consumers(c, add, gen):
    res = []
    sched = None
    for k in c.inp['consumers']:
        if not k.get('regen'):
            res.append(dict(id=k['id'], kind=k['kind'], status='NO-CONSUMER', why=k['why'], gets_lag=bool(add)))
            continue
        cd = c.out / 'consumers' / k['id']
        shutil.rmtree(cd, ignore_errors=True)
        cd.mkdir(parents=True)
        v = dict(out=rel(cd), spec=gen['twin_spec'], schedule=sched or gen['schedule_ref'])
        c.must(sub(k['regen'], v), 'consumer.' + k['id'], cd.parent / (k['id'] + '.log'))
        r = dict(id=k['id'], kind=k['kind'], status='REGENERATED', files=0)
        for f in sorted(cd.rglob('*')):
            if f.is_file():
                c.record(f, 'consumer.' + k['id'])
                r['files'] += 1
        if k.get('is_schedule'):
            made = cd / k['is_schedule']
            sched = rel(made)
            ref = ROOT / gen['schedule_ref']
            r['equals'] = dict(ref=gen['schedule_ref'], identical=made.read_bytes() == ref.read_bytes())
            if not r['equals']['identical']:
                raise Refused('consumer %s: independent regeneration differs from %s' % (k['id'], gen['schedule_ref']))
        res.append(r)
    return res, sched


# ------------------------------------------------------------------------------------------- views by content hash
def views(c):
    out = []
    plan, proot = c.a.plan, Path(c.a.plan_root or ROOT)
    if not plan:
        return [dict(status='NOT-CHECKED', why='no --plan given')]
    hc = json.loads(Path(plan).read_text())['partition_types'][c.inp['type']]['hard_cores']
    bound = {}
    for h in hc:
        e = bound.setdefault(h['module'], dict(lef=h.get('lef'), lib_tt=h.get('lib'), n=0))
        e['n'] += 1
    for core in c.inp['cores']:
        b = bound.get(core['module'])
        if b is None:
            continue
        paths = dict(lef=b['lef'], lib_tt=b['lib_tt'])
        for cn in ('ff', 'ss'):
            if b['lib_tt'] and b['lib_tt'].endswith('_tt.lib'):
                paths['lib_' + cn] = b['lib_tt'][:-7] + '_%s.lib' % cn
        for key, want in sorted((core.get('views') or {}).items()):
            p = paths.get(key)
            if not p or not (proot / p).is_file():
                continue
            have = shaf(proot / p)
            r = dict(module=core['module'], instances=b['n'], view=key, bound_path=p, bound_sha=have, signed_sha=want,
                     record=core.get('record'))
            if have == want:
                r['status'] = 'MATCH' if core.get('record') else 'BOUND-ONLY'      # no signed record resolved
            else:
                hit = None
                for st in c.a.view_store or []:
                    for f in Path(st).rglob('*' + Path(p).suffix):
                        if f.name.startswith(core['module']) and shaf(f) == want:
                            hit = str(f)
                            break
                    if hit:
                        break
                if hit:
                    dst = c.out / 'views' / core['module'] / Path(p).name
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(hit, dst)
                    c.record(dst, 'view.rebind')
                    r.update(status='STALE-BOUND-REGENERATED', from_store=hit, compiled_view=rel(dst))
                else:
                    r['status'] = 'STALE'
                    r['why'] = 'no file with the signed hash in any view store; the parent ODB is needed to export it'
            out.append(r)
    return out


# ------------------------------------------------------------------------------------------- netlist: closure + coverage
def netlist(c, add):
    """the plugin computes the word closure on the netlist and, per lag scope x member x consumer, the pins fed"""
    flows = [d for d in c.inp['dataflow'] if d['id'] in add]
    nd = c.out / 'netcheck'
    shutil.rmtree(nd, ignore_errors=True)
    res = plugin(c).run(c.inp, flows, nd)
    for f in res.pop('files', []):
        c.record(f, 'netcheck')
    dump(res, c.out / 'diecomp' / 'netlist_checks.json')
    c.record(c.out / 'diecomp' / 'netlist_checks.json', 'netcheck')
    return res


# ------------------------------------------------------------------------------------------- exactness
def verdict(spec, n, text):
    """spec = the input's pass / fail patterns of one bench mode; neither matching = ERROR (never a caught mutant)"""
    last = lambda t: ([x[:260] for x in re.findall('(?:%s)' % spec['evidence_re'], t, re.M)] or ['no result line'])[-1]
    for k, name in (('pass_re', 'PASS'), ('fail_re', 'FAIL')):
        m = re.search(spec[k].replace('{n}', n), text, re.M | re.S)
        if m:
            return name, last(m.group(0))
    return 'ERROR', last(text)


def norm(p, how):
    """comparison form of a bench input: 'bytes', 'body' (first line names a path) or 'schedule' (paths dropped)"""
    if how == 'body':
        return hashlib.sha256(Path(p).read_bytes().split(b'\n', 1)[1]).hexdigest()
    if how == 'schedule':
        j = json.loads(Path(p).read_text())
        j.pop('source_sha256', None)
        return sha_obj(json.loads(re.sub(r'"[^"]*results/[^"]*?/twin/|"[^"]*work/[^"]*?/twin/', '"TWIN/', json.dumps(j))))
    return shaf(p)


def exact(c, add, gen, net):
    x = c.inp['exact']
    bd = c.out / 'bench'
    bo, td = bd / 'out', bd / 'td'
    shutil.rmtree(bd, ignore_errors=True)
    bo.mkdir(parents=True)
    ports = {(w['inst'], w['port']) for w in words(c, set(add))}
    values = gen['knob_state'][c.inp['generator']['knob']]
    v = dict(twin_dir=rel(td), bo=rel(bo), knob_value0=values[0], knob_values=','.join(values))
    for k, flt in x.get('port_sets', {}).items():
        v[k] = ','.join('%s.%s' % p for p in sorted(ports) if not re.search(flt['drop_re'], p[0]))
    env = sub(x['env'], v)
    cmd = lambda tmpl, **kw: env + sub(tmpl, dict(v, **kw))
    c.must(cmd(x['prep']), 'bench.prep', bd / 'prep.log')
    binding = []                                            # the bench's own twins must be what the generator just wrote
    for b in x['binding']:
        mine = ROOT / sub([b['bench']], v)[0]
        ref = Path(gen['plan'][b['plan']]) if 'plan' in b else ROOT / gen['schedule_ref']
        binding.append(dict(bench=rel(mine), generator=rel(ref), equal=norm(mine, b['compare']) == norm(ref, b['compare'])))
    if not all(b['equal'] for b in binding):
        raise Refused('bench inputs differ from the generator outputs: %s' % binding)
    runs = [dict(b) for b in x['benches']]
    mm = x['member_mutant']
    for w in words(c, set(add)):                            # one drop-one mutant per word member
        name = 'drop_%s_%s' % (w['inst'], w['port'])
        kw = dict(n=name, ports=','.join('%s.%s' % p for p in sorted(ports - {(w['inst'], w['port'])})))
        for i, step in enumerate(mm['steps']):
            if 'concat' in step:
                (ROOT / sub([step['to']], dict(v, **kw))[0]).write_text(
                    ''.join((ROOT / sub([f], dict(v, **kw))[0]).read_text() for f in step['concat']))
            else:
                c.must(sub(step['argv'], dict(v, **kw)), 'bench.mutant.%s.%d' % (name, i))
        runs.append(dict(name='%s_%s' % (mm['mode'], name), mode=mm['mode'], n=name, role='mutation-member', expect='FAIL',
                         member='%s|%s.%s' % (w['lag_scope'], w['inst'], w['port'])))
    adopt = {}
    for s in c.a.adopt or []:
        nm, log, odir, atd, *alias = s.split('=')             # N = the same cut under another mutant name over there
        adopt[nm] = (Path(log), Path(odir), Path(atd), alias[0] if alias else None)

    def one(r):
        n, mode = r['n'], r['mode']
        md = x['modes'][mode]
        at = lambda t, o, tdir, name=None: sub([t], dict(v, n=md.get('alias', {}).get(name or n, name or n), bo=str(o),
                                twin_dir=str(tdir), sched=md.get('schedule_of', {}).get(n, md.get('schedule_default', ''))))[0]
        r['inputs_sha256'] = {t: shaf(ROOT / at(t, v['bo'], v['twin_dir'])) for t in md['inputs']}
        if r['name'] in adopt:                              # a run made elsewhere counts only if every input is equal
            log, od, atd, other = adopt[r['name']]
            same = {}
            for t in md['inputs']:
                o = Path(at(t, od, atd, other))
                same[t] = o.is_file() and shaf(o) == r['inputs_sha256'][t]
            if 'schedule_input' in md:
                mine, o = ROOT / at(md['schedule_input'], v['bo'], v['twin_dir']), Path(at(md['schedule_input'], od, atd))
                same['schedule'] = o.is_file() and norm(o, 'schedule') == norm(mine, 'schedule')
            if all(same.values()) and log.is_file():
                r['got'], r['evidence'] = verdict(md, n, log.read_text(errors='replace'))
                r.update(source='ADOPTED', log=str(log), log_sha256=shaf(log), inputs_equal=same)
                if 'run_log' in x.get('member_mutant', {}) and r.get('role') == 'mutation-member':
                    r['run_log'] = sub([x['member_mutant']['run_log']], dict(v, bo=str(od), n=other or n))[0]
                return r
            r['adopt_refused'] = same
        if not c.a.bench:
            r.update(got='NOT-RUN', source='-', evidence='')
            return r
        if 'obj_from' in r and (ROOT / sub([r['obj_from'][0]], v)[0]).is_dir():
            shutil.copytree(ROOT / sub([r['obj_from'][0]], v)[0], ROOT / sub([r['obj_from'][1]], v)[0], dirs_exist_ok=True)
        log = bd / (r['name'] + '.log')
        res = c.run(cmd(x['run'], mode=mode, n=n), 'bench.' + r['name'], log, dict(os.environ, J=str(c.a.jobs)))
        r['got'], r['evidence'] = verdict(md, n, res.stdout)
        r.update(source='RUN', log=rel(log), log_sha256=shaf(log))
        return r

    with ThreadPoolExecutor(max_workers=c.a.par) as ex:
        list(ex.map(one, [r for r in runs if 'obj_from' not in r]))
    for r in runs:
        if 'obj_from' in r:
            one(r)
    cov = {}                                                # lag entry x member x consumer
    for r in runs:
        if r.get('role') != 'mutation-member':
            continue
        mism = set()
        lg = ROOT / r.get('run_log', sub([mm['run_log']], dict(v, n=r['n']))[0])
        ran = r['got'] in ('PASS', 'FAIL')
        if lg.is_file():
            shutil.copyfile(lg, bd / (r['name'] + '.run.log'))
            mism = set(re.findall(mm['mismatch_re'], lg.read_text(errors='replace'), re.M))
        cells = {}
        for i, e in net['coverage_expected'][r['member']].items():
            if not e['observable']:
                cells[i] = dict(verdict='UNOBSERVED', why='the bench has no probe on its pins', pins_fed=len(e['pins']))
                continue
            seen = [q for q in e['pins'] if mm['pin_key'].format(consumer=i, pin=q) in mism]
            cells[i] = dict(verdict=('FAIL' if seen else 'UNOBSERVED') if ran else 'NOT-RUN', pins_fed=len(e['pins']),
                            pins_failing=len(seen), pins_silent=sorted(set(e['pins']) - set(seen)))
        cov[r['member']] = cells
    for t in x.get('record', []):
        c.record(ROOT / sub([t], v)[0], 'bench.prep')
    for pat in x.get('cleanup', []):
        for d in bo.glob(pat):
            shutil.rmtree(d, ignore_errors=True)
    out = dict(binding=binding, runs=runs, coverage=cov)
    dump(out, c.out / 'diecomp' / 'exact.json')
    c.record(c.out / 'diecomp' / 'exact.json', 'exact')
    return out


def manifest(c, extra):
    man = dict(schema='diecomp.manifest.v0', die=c.inp['die'], type=c.inp['type'], input=rel(c.a.input),
               input_sha=c.input_sha, lock=rel(c.a.lock) if c.a.lock else None, lock_sha=c.lock_sha,
               sources=c.sources, outputs=c.outputs, steps=c.steps,
               lock_state=dict(form='SUM (provisional)', request_sha=sorted({s['request_sha'] for e in c.lock['entries'].values()
                                                                           for s in e['sources']}),
                               report_sha=None, note='diecomp.lock.v0 carries no measured-report sha'), **extra)
    dump(man, c.out / 'manifest.json')


def do_run(a):
    c = Ctx(a)
    c.out.mkdir(parents=True, exist_ok=True)
    add = knobs(c)
    gen = generate(c, add)
    lag = lag_table(c, add, gen)
    cons, sched = consumers(c, add, gen)
    vw = views(c)
    net = netlist(c, add)
    ex = exact(c, add, gen, net) if add and (a.bench or a.adopt) else None
    manifest(c, dict(knob_state=gen['knob_state'], byte_identity=gen['byte_identity'], word_check=gen.get('word_check'),
                     consumers=cons, views=vw))
    bad = [b for b in gen['byte_identity'] if not b['identical']]
    print('RUN added=%s outputs=%d byte_identity=%d/%d consumers=%s views=%s'
          % (add or '{}', len(c.outputs), len(gen['byte_identity']) - len(bad), len(gen['byte_identity']),
             ','.join('%s:%s' % (k['id'], k['status']) for k in cons),
             ','.join(sorted({'%s' % r['status'] for r in vw}))))
    if ex:
        for r in ex['runs']:
            print('BENCH %-28s %-16s expect %-4s got %-8s %s' % (r['name'], r['role'], r['expect'], r['got'], r['source']))
    wrong = bool(bad) or (ex is not None and any(r['got'] != r['expect'] for r in ex['runs']))
    return 1 if wrong else 0


def do_check(a):
    c = Ctx(a)
    man = json.loads((c.out / 'manifest.json').read_text())
    stale = {}
    for f, e in sorted(man['outputs'].items()):
        why = [n for n, v in (('input', c.input_sha), ('lock', c.lock_sha), ('source', sha_obj(c.sources)))
               if e[n + '_sha'] != v]
        if not (ROOT / f).is_file():
            why.append('missing')
        elif shaf(ROOT / f) != e['sha256']:
            why.append('edited')
        if why:
            stale[f] = why
    vw = [r for r in views(c) if r['status'].startswith('STALE')]
    print('CHECK %d outputs, %d out of date (%s)' % (len(man['outputs']), len(stale),
          ','.join(sorted({w for v in stale.values() for w in v})) or '-'))
    for r in vw:
        print('VIEW %s %s %s bound %s signed %s x%d' % (r['status'], r['module'], r['view'], r['bound_sha'][:12],
                                                      r['signed_sha'][:12], r['instances']))
    if not stale:
        return 1 if any(r['status'] == 'STALE' for r in vw) else 0
    if a.no_regen:
        for f, w in list(stale.items())[:400]:
            print('STALE', ','.join(w), f)
        return 1
    do_run(a)
    now = json.loads((c.out / 'manifest.json').read_text())['outputs']
    retired = [f for f in stale if f not in now]            # the new lock does not produce them: remove, never leave behind
    for f in retired:
        (ROOT / f).unlink(missing_ok=True)
    left = [f for f in stale if f in now and (now[f]['lock_sha'] != c.lock_sha or now[f]['input_sha'] != c.input_sha)]
    print('REGENERATED %d, RETIRED %d of %d; STALE (cannot regenerate with these options) %d'
          % (len(stale) - len(left) - len(retired), len(retired), len(stale), len(left)))
    for f in left:
        print('STALE', f)
    return 1 if left else 0


def do_shadow(a):
    """+1 on every station lane of the fragment; every committed file that holds a latency / period derived constant of
    this column family and is not the product of a listed consumer is reported"""
    c = Ctx(a)
    add = {d['id']: 1 for d in c.inp['dataflow']}
    c.out.mkdir(parents=True, exist_ok=True)
    res = dict(added=add)
    try:
        gen = generate(c, add)
        lag = lag_table(c, add, gen)
        cons, sched = consumers(c, add, gen)
        res.update(element_added_edges=lag['element_added_edges'], consumers=cons)
    except (Refused, AssertionError) as e:
        res['generator_refused'] = str(e)[:600]
    s = c.inp['consumer_scan']
    key = re.compile(s['key_re'])
    listed = set(s['listed'])
    tools = {}
    for f in (ROOT / 'tools').rglob('*.py'):
        tools[rel(f)] = f.read_text(errors='replace')
    found = []
    for top in s['roots']:
        for f in sorted((ROOT / top).rglob('*')):
            r = str(f.relative_to(ROOT))
            if not f.is_file() or f.suffix not in ('.json', '.sv', '.svh', '.tsv', '.py') or f.stat().st_size > 30e6 \
                    or r in listed or r.startswith(c.orel) or '/test_' in r:
                continue
            t = f.read_text(errors='replace')
            if s['family'] not in t and s['family'] not in r:
                continue
            ks = sorted(set(key.findall(t)))
            if ks:
                users = [u for u, x in tools.items() if f.name in x and u != r and '/test_' not in u]
                found.append(dict(path=r, keys=ks[:8], named_by_tools=users[:4], n_named=len(users)))
    res['unchanged_latency_holders'] = len(found)
    res['named_by_a_tool'] = sum(1 for x in found if x['n_named'])
    res['holders'] = found
    dump(res, c.out / 'diecomp' / 'shadow.json')
    print('SHADOW stations=%d generator=%s unchanged latency-constant holders=%d (named by a tool: %d)'
          % (len(add), res.get('generator_refused', 'OK')[:200], len(found), res['named_by_a_tool']))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    for n in ('run', 'check', 'shadow'):
        p = sp.add_parser(n)
        p.add_argument('--input', required=True)
        p.add_argument('--out', required=True)
        if n != 'shadow':
            p.add_argument('--lock', required=True)
            p.add_argument('--plan')
            p.add_argument('--plan-root')
            p.add_argument('--view-store', action='append')
            p.add_argument('--bench', action='store_true')
            p.add_argument('--adopt', action='append')
            p.add_argument('--par', type=int, default=4)
            p.add_argument('--jobs', type=int, default=8)
        if n == 'check':
            p.add_argument('--no-regen', action='store_true')
    a = ap.parse_args(argv)
    for k in ('input', 'lock', 'out', 'plan', 'plan_root'):
        if getattr(a, k, None):
            setattr(a, k, os.path.abspath(getattr(a, k)))
    os.chdir(ROOT)
    try:
        return dict(run=do_run, check=do_check, shadow=do_shadow)[a.cmd](a)
    except Refused as e:
        print('REFUSED', e)
        return 3


if __name__ == '__main__':
    sys.exit(main())
