#!/usr/bin/env python3
"""exact_check.py -- AUTOLOOP/EXACT: the automatic exactness check of one generator cut (INTERFACE.md step 5).

  exact_check.py --response cut_response.json --out DIR [--root REPO] [--runner ot-run|local|replay] [--jobs N]
      -> DIR/exact.json {"verdict":"PASS|FAIL|CHECK-BLIND","layers":{...},"mutations":[...]}; exit 0 on PASS, else 1
         (2 = usage / internal error).
  exact_check.py compare --golden G.jsonl --dut D.jsonl --response R.json      trace comparison modulo the lag table
  exact_check.py netlist --top T --out N.json file.sv...                      the netlist form the checker reads
  exact_check.py sim --off OFF.json --on ON.json --offsets 'port=n,..' [...]    lock-step of two small gate netlists

PASS needs all of: option-off identity; layer "structural" (exact_netlist.py: ON is a retiming of OFF with exactly the
declared boundary lags) with every generated mutation failing; layer "consumers": every lag entry that changes anything
is read by a calendar / schedule / latency table that moved by exactly that much and nothing else, and a shifted / stale
copy fails; layer "bench": bench_off and bench_on exit PASS and every declared mutation exits FAIL.  A mutation that
passes anywhere = CHECK-BLIND.  A run that did not happen or did not finish its comparison is ERROR, never a "FAIL".

cut_response "exact" block (v1 keys + x_ extensions); in every argv / path {root} {out} {python} {lag_table} expand:
  bench_off, bench_on   argv, or list of argv         exit 0 = PASS, 1 = FAIL, other = ERROR (or x_verdict regexes)
  mutations             [{"name","argv","expect":"FAIL", ["pass_re","fail_re","x_run"]}]
  lag_table             generated autoloop.lag.v1 table
  x_prepare             [argv,...] run first, in order (build netlists / bench trees)
  x_identity            [{"out":file made with the option absent,"ref":committed file}]
  x_structural          {"netlist_off": N, "netlist_on": N, nodes/static/loop_cut/access/reset/aux/independent ...}
                        N = {"yosys_json": path} | {"yosys": {"files":[..],"lib":[..],"incdirs":[..],"defines":[..],
                                                    "top":name,"sed":[[regex,repl]]}}
  x_consumers           [{"scope":regex over lag scopes,"type":"json_delta","off":f,"on":f,"keys":regex,"ignore":regex}
                         | {"scope":regex,"type":"argv","argv":[..],"mutation":[..]}]
  x_mcp                 [{"name","spec": exact_mcp.py spec}] multicycle exceptions (results with x_action mcp): layer
                        "mcp" runs the enable lint per spec; its mutations and coverage cells are taken over.  A response
                        whose applied results are ALL mcp has no stage: structural / consumers / bench / asbuilt do not
                        apply (netlist unchanged, off identity still required).
  x_unobserved          [{"member","consumer","why"}] cells the family knows no run observes: listed UNOBSERVED, so the
                        verdict is CHECK-BLIND at best, never PASS
  x_verdict             {"pass_re","fail_re"} for bench_off / bench_on logs;  x_run {"mem","threads","disk","hosts"}
  x_replay              {"off":log,"on":log,"<mutation name>":log}  (--runner replay: re-read finished logs; the
                        result is marked REPLAYED and says nothing about the current files)
--evidence E.json adopts another lane's finished benches instead of running them: only if every input they read equals
what this response generates here (sha / canonical JSON), each log shows its run finished and is newer than its inputs."""
import argparse
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exact_netlist as EN  # noqa: E402
import coverage as COV  # noqa: E402
# library surface: check_response, prove_structural, run_benches, compare_traces, json_delta

SCHEMA = 'autoloop.exact.v1'


class CheckError(Exception):
    pass


# ------------------------------------------------------------------------------------------------ helpers
class Ctx:
    def __init__(self, resp_path, out, root=None, runner=None, jobs=4, evidence=None, lag_v1=None):
        self.resp_path = Path(resp_path).resolve()
        self.resp = json.loads(self.resp_path.read_text())
        if self.resp.get('schema') != 'autoloop.cut_response.v1':
            raise CheckError('not an autoloop.cut_response.v1: %r' % self.resp.get('schema'))
        self.out = Path(out).resolve()
        self.out.mkdir(parents=True, exist_ok=True)
        r = root or self.resp.get('x_root') or Path(__file__).resolve().parents[2]
        self.root = Path(str(r)).resolve()
        self.exact = self.resp.get('exact') or {}
        self.runner = runner or ('ot-run' if find_otrun() else 'local')
        self.jobs, self.cover = jobs, {}
        self.evidence = json.loads(Path(evidence).read_text()) if evidence else None
        if self.evidence is not None:
            self.runner = 'evidence'
            if self.evidence.get('response_sha') != sha(self.resp_path):
                raise CheckError('evidence was assembled for another response (response_sha)')
        self.lag_v1 = Path(lag_v1).resolve() if lag_v1 else None
        self.lag_table = None
        if self.exact.get('lag_table'):
            self.lag_table = self.path(self.exact['lag_table'])
        self.completed_by = None

    def complete(self):
        """a family whose adapter emits only the v1 exact keys: its x_ blocks are derived here (after x_prepare)"""
        import exact_s81col
        if self.exact.get('x_instage'):
            self.exact = complete_instage(self)
            self.completed_by = 'exact_stage'
            return
        if exact_s81col.applies(self.resp) and not self.exact.get('x_structural'):
            self.exact = exact_s81col.complete(self)
            self.completed_by = 'exact_s81col'

    def table(self):
        """the autoloop.lag.v1 table: exact.x_lag_v1, else exact.lag_table when it is one (the v1 key may name the
        family calendar the bench reads), else the die's generated physical/die_plan/<die>/autoloop_lag.json"""
        c = [self.lag_v1] if self.lag_v1 else []
        if not c and self.exact.get('x_lag_v1'):
            c = [self.path(self.exact['x_lag_v1'])]
        if not c:
            c = [self.lag_table] if self.lag_table else []
            c.append(self.root / 'physical/die_plan' / str(self.resp.get('die', '')).lower() / 'autoloop_lag.json')
        for p in c:
            try:
                if p.exists() and json.loads(p.read_text()).get('schema') == 'autoloop.lag.v1':
                    return p
            except (ValueError, AttributeError):
                pass
        return None

    def x(self, s):
        for k, v in (('{root}', str(self.root)), ('{out}', str(self.out)), ('{python}', sys.executable),
                     ('{tool}', str(Path(__file__).resolve())), ('{lag_table}', str(self.lag_table))):
            s = s.replace(k, v)
        return s

    def path(self, s):
        p = Path(self.x(s))
        return p if p.is_absolute() else self.root / p

    def argv(self, a):
        return [self.x(str(s)) for s in a]


def tool_home(path):
    """[$HOME/path, the account's real home/path]: a caller (or a leaky test) that repoints HOME does not lose the tools"""
    import pwd
    return [os.path.expanduser('~/' + path), os.path.join(pwd.getpwuid(os.getuid()).pw_dir, path)]


def find_otrun():
    for c in (shutil.which('ot-run'), *tool_home('.local/bin/ot-run')):
        if c and os.access(c, os.X_OK):
            return c
    return None


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def judge(rc, text, pass_re=None, fail_re=None):
    """PASS / FAIL / ERROR of one finished bench log"""
    if pass_re or fail_re:
        f = bool(fail_re and re.search(fail_re, text, re.M))
        p = bool(pass_re and re.search(pass_re, text, re.M))
        if f:
            return 'FAIL'
        if p and rc == 0:
            return 'PASS'
        return 'ERROR'
    return {0: 'PASS', 1: 'FAIL'}.get(rc, 'ERROR')


def _canon(path, ignore, path_map=()):
    """bytes of a file, or for JSON the sorted leaves minus the ignored ones (paths / source-hash keys); path_map
    [[their directory, mine]] rewrites the run's own directory names, nothing else"""
    b = Path(path).read_bytes()
    for old, new in path_map:
        b = b.replace(old.encode(), new.encode())
    if ignore is None:
        return hashlib.sha256(b).hexdigest()
    rx = re.compile(ignore) if ignore else None
    l = sorted((k, repr(v)) for k, v in leaves(json.loads(b)) if not (rx and rx.search(k)))
    return hashlib.sha256(json.dumps(l).encode()).hexdigest()


def evidence_inputs(ctx, run=None):
    """EVIDENCE mode: every file the adopted runs read must equal the file this response generates here.  -> (rows,
    errors).  evidence.inputs: [{"theirs": abs path, "mine": path (file or directory), ["json_ignore": regex]}]"""
    own = (run or {}).get('inputs')                       # a run from another source brings its own input list
    cache = ctx.__dict__.setdefault('_evin', {})
    key = json.dumps(own, sort_keys=True)
    if key not in cache:
        rows, errs = [], []
        for it in (own if own is not None else ctx.evidence.get('inputs', [])):
            t, m = Path(ctx.x(it['theirs'])), ctx.path(it['mine'])
            if t.is_dir() or m.is_dir():
                names = sorted({str(f.relative_to(d)) for d in (t, m) if d.is_dir() for f in d.rglob('*') if f.is_file()})
                if not names:
                    errs.append('evidence input directories %s / %s are empty' % (t, m))
                pairs = [(t / n, m / n) for n in names]
            else:
                pairs = [(t, m)]
            for a, b in pairs:
                if not a.is_file() or not b.is_file():
                    errs.append('evidence input missing: %s / %s' % (a, b))
                    continue
                ig = it.get('json_ignore') if a.suffix == '.json' else None
                pm = [[ctx.x(o), ctx.x(n)] for o, n in ctx.evidence.get('path_map', [])]
                ha, hb = _canon(a, ig, pm), _canon(b, ig)
                rows.append(dict(theirs=str(a), mine=str(b), sha_theirs=sha(a), sha_mine=sha(b), equal=ha == hb,
                                 compared=('json minus %s' % ig if ig is not None else 'bytes') + (' after path_map' if pm and sha(a) != sha(b) else ''), mtime=a.stat().st_mtime))
                if ha != hb and it.get('accept_diff'):          # a named, recorded difference (never silent)
                    rows[-1]['accepted_difference'] = it['accept_diff']
                elif ha != hb:
                    errs.append('evidence input differs from this response: %s (%s) vs %s (%s)' % (a, sha(a)[:12], b, sha(b)[:12]))
        if not rows:
            errs.append('evidence names no inputs: a log alone says nothing about this response')
        cache[key] = (rows, errs)
    return cache[key]


def adopt(ctx, name, pass_re, fail_re):
    run = ctx.evidence.get('runs', {}).get(name)
    if not run:
        return dict(name=name, verdict='ERROR', detail='no adopted run for this bench', adopted=True)
    log = Path(ctx.x(run['log']))
    if not log.is_file():
        return dict(name=name, verdict='ERROR', detail='log %s absent' % log, adopted=True)
    text = log.read_text(errors='replace')
    out = dict(name=name, adopted=True, log=str(log), log_sha=sha(log))
    rows, errs = evidence_inputs(ctx, run)
    if run.get('inputs') is not None:
        out['inputs'] = rows
    if errs:
        return dict(out, verdict='ERROR', detail='REFUSED: ' + errs[0])
    if not run.get('done_re') or not re.search(run['done_re'], text, re.M):
        return dict(out, verdict='ERROR', detail='the run has not finished (done_re %r)' % run.get('done_re'))
    newer = [r['theirs'] for r in rows if r['mtime'] > log.stat().st_mtime]
    if newer:
        return dict(out, verdict='ERROR', detail='REFUSED: input %s was written after the log' % newer[0])
    v = judge(0, text, pass_re, fail_re) if (pass_re or fail_re) else 'ERROR'
    hit = [l for l in text.split('\n') if re.search('|'.join(x for x in (pass_re, fail_re) if x), l)]
    return dict(out, verdict=v, line=(hit or [''])[-1][:300])


def run_bench(ctx, name, argv, pass_re=None, fail_re=None, res=None):
    if ctx.runner == 'evidence':
        return adopt(ctx, name, pass_re, fail_re)
    tag = re.sub(r'[^\w.-]+', '_', name)[:80]
    log = ctx.out / ('bench_%s.log' % tag)
    if ctx.runner == 'replay':
        src = (ctx.exact.get('x_replay') or {}).get(name)
        if not src or not ctx.path(src).exists():
            return dict(name=name, verdict='ERROR', detail='no replay log', replayed=True)
        text = ctx.path(src).read_text(errors='replace')
        # a replayed log has no exit status of its own: only the declared regexes can judge it
        v = judge(0, text, pass_re, fail_re) if (pass_re or fail_re) else 'ERROR'
        return dict(name=name, verdict=v, log=str(ctx.path(src)), replayed=True, tail=text.strip().split('\n')[-1][:300])
    cmd = ctx.argv(argv)
    if ctx.runner == 'ot-run':
        r = dict(mem=8, threads=4, disk=10)
        r.update(ctx.exact.get('x_run') or {})
        r.update(res or {})
        pre = [find_otrun() or 'ot-run', '--mem', str(r['mem']), '--threads', str(r['threads']), '--disk', str(r['disk']),
               '--dir', str(ctx.root)]
        if r.get('hosts'):
            pre += ['--hosts', r['hosts']]
        cmd = pre + ['--'] + cmd
    with open(log, 'w') as f:
        try:
            rc = subprocess.run(cmd, cwd=str(ctx.root), stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode
        except OSError as e:
            return dict(name=name, verdict='ERROR', detail=str(e), argv=cmd)
    text = log.read_text(errors='replace')
    if ctx.runner == 'ot-run' and not re.search(r'^ot-run: RAN on \S+: exit %d\s*$' % rc, text, re.M):
        return dict(name=name, verdict='ERROR', detail='ot-run did not report a completed run (exit %d)' % rc, log=str(log))
    return dict(name=name, verdict=judge(rc, text, pass_re, fail_re), exit=rc, log=str(log), argv=cmd,
                tail=(text.strip().split('\n') or [''])[-1][:300])


# ------------------------------------------------------------------------------------------------ lag table
def lag_entries(resp):
    out = {}
    for r in resp.get('results', []):
        if r.get('status') in ('APPLIED', 'WIDENED'):
            for e in r.get('lag', []):
                s = e['scope']
                v = dict(delta_cycles=int(e.get('delta_cycles', 0) or 0), rate=int(e.get('rate', 1) or 1),
                         access_cycles=int(e.get('access_cycles', 1) or 1))
                if s in out and out[s] != v:
                    raise CheckError('two different lag entries for scope %r' % s)
                out[s] = v
    return out


def changes(e):
    return e['delta_cycles'] != 0 or e['rate'] > 1 or e['access_cycles'] > 1


def check_table(ctx, lags):
    """the generated table file carries every response entry, with the same numbers"""
    errs = []
    p = ctx.table()
    if not p:
        return ['no autoloop.lag.v1 table (exact.lag_table %s, nor the die table)' % ctx.exact.get('lag_table')]
    t = json.loads(p.read_text())
    typ = ctx.resp.get('type')
    have = {}
    for e in t.get('entries', []):
        if e.get('type') == typ:
            have[e['scope']] = dict(delta_cycles=int(e.get('delta_cycles', 0) or 0), rate=int(e.get('rate', 1) or 1),
                                    access_cycles=int(e.get('access_cycles', 1) or 1))
    for s, v in lags.items():
        if have.get(s) != v:
            errs.append('lag table entry %r is %s, response says %s' % (s, have.get(s), v))
    for s, v in have.items():
        if s not in lags and changes(v):
            errs.append('lag table has entry %r for this type that the response does not declare' % s)
    return errs


# ------------------------------------------------------------------------------------------------ off identity
def off_identity(ctx):
    items, errs, refs = [], [], []
    for o in ctx.resp.get('outputs', []):                # the declared preimage is the file the generator started from
        if o.get('sha_before') and ctx.path(o['path']).exists() and not sha(ctx.path(o['path'])).startswith(o['sha_before']):
            errs.append('%s is not the declared preimage %s' % (o['path'], o['sha_before']))
    for r in ctx.exact.get('x_identity') or []:
        if r.get('regen'):                               # the generator run with the option absent
            p = subprocess.run(ctx.argv(r['regen']), cwd=str(ctx.root), capture_output=True, text=True)
            if p.returncode:
                errs.append('option-off regeneration failed: %s' % (p.stdout + p.stderr)[-400:])
        if r.get('ref_sha'):                             # a committed record of the golden output
            items.append((ctx.path(r['out']), None, r['ref_sha']))
            refs.append(dict(out=r['out'], ref_sha=r['ref_sha'], ref_from=r.get('ref_from')))
        else:
            items.append((ctx.path(r['out']), ctx.path(r['ref']), None))
    for o in ctx.resp.get('outputs', []):
        if o.get('x_off') and o.get('sha_before'):
            items.append((ctx.path(o['x_off']), None, o['sha_before']))
    if not items:
        return dict(verdict='FAIL', errors=errs + ['NO-OFF-IDENTITY: no exact.x_identity / outputs[].x_off: option-off output not compared'])
    for out, ref, want in items:
        if not out.exists() or (ref and not ref.exists()):
            errs.append('missing %s / %s' % (out, ref))
            continue
        want = want or sha(ref)
        if not sha(out).startswith(want):
            errs.append('option-off output %s differs from the reference %s' % (out, ref or 'sha_before'))
    return dict(verdict='FAIL' if errs else 'PASS', errors=errs, compared=len(items), recorded_references=refs)


# ------------------------------------------------------------------------------------------------ structural
def find_yosys():
    for c in (os.environ.get('OT_YOSYS'), *tool_home('.local/opentallas-tools/yosys-0.68/bin/yosys'),
              shutil.which('yosys')):
        if c and os.access(c, os.X_OK):
            return c
    raise CheckError('no yosys (set OT_YOSYS)')


def yosys_script(ctx, y, outj, work, gates=False):
    """gates: map arithmetic to gates too (the simulator needs it).  The structural netlist keeps word operators: their
    gate mapping depends on operand order, which an added register changes."""
    q = ['-D%s' % d for d in y.get('defines', [])] + ['-I%s' % ctx.path(i) for i in y.get('incdirs', [])]
    files = []
    for i, f in enumerate(y['files']):
        p = ctx.path(f)
        if y.get('sed'):
            t = p.read_text()
            for rx, rep in y['sed']:
                t = re.sub(rx, rep, t)
            p = work / ('%02d_%s' % (i, p.name))
            p.write_text(t)
        files.append(str(p))
    lines = []
    if y.get('lib'):
        lines.append(' '.join(['read_verilog -sv -lib'] + q + [str(ctx.path(f)) for f in y['lib']]))
    lines.append(' '.join(['read_verilog -sv'] + q + files))
    par = ''.join(' -chparam %s %d' % (k, v) for k, v in sorted((y.get('params') or {}).items()))
    lines.append('hierarchy -top %s%s -check' % (y['top'], par))
    lines += ['proc', 'setattr -mod -unset keep_hierarchy', 'setattr -unset keep_hierarchy', 'memory', 'opt_dff -keepdc',
              'techmap' if gates else 'simplemap',
              'rename -wire -suffix _reg t:$_*FF*_ t:$_*LATCH*_',       # per module: registers keep their own signal name
              'flatten', 'opt_clean', 'write_json %s' % outj]
    return '\n'.join(lines) + '\n'


def cmd_netlist(a):
    ctx = argparse.Namespace(path=lambda s: Path(s).resolve())
    work = Path(a.out).resolve().parent
    work.mkdir(parents=True, exist_ok=True)
    scr = work / (Path(a.out).stem + '.ys')
    scr.write_text(yosys_script(ctx, dict(files=a.files, top=a.top), Path(a.out).resolve(), work, gates=True))
    return subprocess.run([find_yosys(), '-q', '-s', str(scr)]).returncode


def netlist(ctx, n, side):
    if 'yosys_json' in n:
        return EN.load(str(ctx.path(n['yosys_json'])), n.get('top'))
    y = n['yosys']
    work = ctx.out / ('yosys_%s' % side)
    work.mkdir(exist_ok=True)
    outj = work / 'netlist.json'
    scr = work / 'run.ys'
    scr.write_text(yosys_script(ctx, y, outj, work))
    with open(work / 'yosys.log', 'w') as f:
        rc = subprocess.run([find_yosys(), '-q', '-s', str(scr)], cwd=str(ctx.root), stdout=f, stderr=subprocess.STDOUT).returncode
    if rc or not outj.exists():
        raise CheckError('yosys failed for the %s netlist: %s' % (side, (work / 'yosys.log').read_text()[-800:]))
    j = json.loads(outj.read_text())
    top = next((m for m, d in j['modules'].items() if d.get('attributes', {}).get('top')), y['top'])
    return EN.load(j, top)


def prove_structural(off, on, spec, lags, resp=None, cover=None):
    """LIBRARY: the structural lag-consistency proof of two netlists (paths or exact_netlist.Netlist) under one
    x_structural declaration and {scope: lag entry}.  -> (result dict with verdict, [generated mutation results])"""
    off = off if isinstance(off, EN.Netlist) else EN.load(str(off))
    on = on if isinstance(on, EN.Netlist) else EN.load(str(on))
    base = EN.Structural(off, on, spec, lags)
    res = base.run()
    errs = res['errors']
    for s, e in lags.items():
        if changes(e) and s not in res['scopes_used']:
            errs.append('LAG-NOT-IN-NETLIST: lag entry %r is not tied to any netlist object by x_structural' % s)
    if any(changes(e) for e in lags.values()) and not (res['stats']['has_cut'] or spec.get('access')):
        errs.append('NO-CUT: the lag table declares a change but ON adds no register or enable')
    res['verdict'] = 'PASS' if not errs else 'FAIL'
    muts = []
    if resp is not None and cover is not None and res['verdict'] == 'PASS':
        cover['cells'], cover['members'] = COV.structural_cells(off, on, resp, spec, lags, base)

    def add(name, r):
        muts.append(dict(layer='structural', name=name, expect='FAIL', verdict=r['verdict'], why=(r['errors'] or [''])[0][:240]))
    if res['verdict'] == 'PASS':
        for name, r in EN.netlist_mutations(off, on, spec, lags, base):
            add(name, r)
        if any(changes(e) for e in lags.values()):       # identical netlists against a passing declaration
            add('option-ignored-netlist', EN.Structural(off, off, spec, lags).run())
        if not muts:
            res['verdict'] = 'FAIL'
            res['errors'].append('NO-MUTATION: no structural mutation could be generated')
    return res, muts


def structural(ctx, lags):
    spec = ctx.exact.get('x_structural')
    if not spec:
        return dict(verdict='FAIL', errors=['NO-STRUCTURAL: exact.x_structural absent: no netlist proof']), []
    nl, shas = {}, {}
    lk, facts = spec.get('lockups'), None
    if lk:                              # exact_lockup.py: both netlists are cut from the real bound RTL by this checker
        import exact_lockup as EL
        poff, pon, facts = EL.prepare(lk, ctx.path, ctx.out / 'lockup')
        spec = dict(spec, netlist_off=dict(yosys=dict(files=[str(poff)], top='lk_slice')),
                    netlist_on=dict(yosys=dict(files=[str(pon)], top='lk_slice')))
    for side in ('off', 'on'):
        n = spec['netlist_' + side]
        nl[side] = netlist(ctx, n, side)
        if 'yosys' in n:
            p = ctx.out / ('yosys_%s' % side) / 'netlist.json'
            shas[side] = dict(netlist_sha=sha(p), sources={f: sha(ctx.path(f)) for f in n['yosys']['files'][-2:]})
            if not os.environ.get('OT_EXACT_KEEP'):
                p.unlink()                                   # hundreds of MB; rebuilt from the pinned sources
    if ctx.exact.get('x_instage'):
        import exact_stage as ST
        res, muts = prove_structural(nl['off'], nl['on'], spec, lags)
        if res['verdict'] == 'PASS':
            scope = spec['nodes'][-1]['scope']
            ctx.cover['instage'] = ST.structural_cells(nl['off'], nl['on'], spec, lags, scope)
        res['netlists'] = shas
        return res, muts
    if not lk:
        res, muts = prove_structural(nl['off'], nl['on'], spec, lags, ctx.resp, ctx.cover)
        res['netlists'] = shas
        return res, muts
    off, rep, lerr = EL.bypass_latches(nl['off'], lk, facts)
    if lerr:
        ctx.cover.update(cells=EL.coverage_cells(nl['off'], lk, facts, ctx.resp), members={})
        untraced = any(t['verdict'] != 'PASS' for t in facts['clock_trace'].values())
        return dict(verdict='FAIL', errors=['LOCKUP: ' + e for e in lerr[:40]], lockups=rep, netlists=shas,
                    x_clock_untraced=untraced), []
    res, muts = prove_structural(off, nl['on'], spec, lags)
    res.update(netlists=shas, lockups=rep)
    ctx.cover.update(cells=EL.coverage_cells(nl['off'], lk, facts, ctx.resp), members={})
    if res['verdict'] == 'PASS':
        for name, refused, why in EL.mutations(nl['off'], lk, facts):
            muts.append(dict(layer='structural', name=name, expect='FAIL', verdict='FAIL' if refused else 'PASS', why=why))
        flops = sorted(k for k in nl['on'].regs if nl['on'].cells[nl['on'].regs[k]]['type'].startswith('$_DFF'))
        r = EN.Structural(off, EN.bypass(nl['on'], [flops[len(flops) // 2]]), spec, lags).run()
        muts.append(dict(layer='structural', name='unlisted-register-dropped', expect='FAIL', verdict=r['verdict'],
                         why=(r['errors'] or [''])[0][:240]))
    return res, muts


# ------------------------------------------------------------------------------------------------ in-partition stage
def complete_instage(ctx):
    """exact_stage family: generate the netlists, mutants, testbenches and the exact block's layers from x_instage"""
    import exact_stage as ST
    ex = dict(ctx.exact)
    cfg = ex['x_instage']
    lags = lag_entries(ctx.resp)
    rel = ST.relations(cfg, lags)
    step = cfg['on'] - cfg['off']
    for s_ in {s for _, _, s in rel.values() if s}:
        if lags[s_]['delta_cycles'] != step:
            raise CheckError('lag entry %r says %+d, the parameter step is %+d (stale lag table)' % (s_, lags[s_]['delta_cycles'], step))
    work = ctx.out / 'instage'
    work.mkdir(parents=True, exist_ok=True)

    def ydict(v):
        return dict(files=cfg['files'], lib=cfg['core_bb'], top=cfg['top'], params={cfg['param']: v})
    nls, raws = {}, {}
    for side, v in (('off', cfg['off']), ('on', cfg['on']), ('over', cfg['on'] + 1)):
        nls[side] = netlist(ctx, dict(yosys=ydict(v)), 'instage_' + side)
        p = ctx.out / ('yosys_instage_%s' % side) / 'netlist.json'
        raws[side] = (p, json.loads(p.read_text()))
    off, on = nls['off'], nls['on']
    core = sorted(n for n, c in on.cells.items() if not c['type'].startswith('$'))
    spec = ST.spec_for(cfg, core, rel)
    mem = ST.members(off, on)
    if not mem:
        raise CheckError('no added register feeds a core pin: the parameter does not stage the word')
    ex['x_structural'] = dict(spec, netlist_off=dict(yosys_json=str(raws['off'][0])), netlist_on=dict(yosys_json=str(raws['on'][0])))
    ks = {p: k for p, (_, k, _) in rel.items()}

    def tb(name, dut, par, k):
        f = work / ('tb_%s.sv' % name)
        f.write_text(ST.testbench(off, cfg, rel, dut, par, k))
        return str(f)

    def argv(name, tbf, extra=()):
        return ['{python}', str(Path(ST.__file__).resolve()), 'sim', '--tb', tbf, '--out', str(work / ('sim_' + name))] + \
            [str(ctx.path(f)) for f in cfg['files'] + cfg['core_sim']] + list(extra)
    top = cfg['top']
    ex['bench_off'] = argv('off', tb('off', top, cfg['off'], {p: 0 for p in ks}))
    ex['bench_on'] = argv('on', tb('on', top, cfg['on'], ks))
    muts = []
    onraw = raws['on'][1]
    topname = next((m for m, d in onraw['modules'].items() if d.get('attributes', {}).get('top')), top)
    todo = [('member-not-staged:%s' % pin, mem[pin]) for pin in sorted(mem)]
    cov = ST.cover_registers(off, on, spec, lags)
    if cov:
        todo.append(('cover-not-extended:%s' % ','.join(cov)[:60], cov))
    for i, (label, keys) in enumerate(todo):
        name = '%s_mut%d' % (top, i)
        vf = work / (name + '.v')
        ST.write_verilog(find_yosys(), ST.drop_member(onraw, topname, on, keys, name), name, vf)
        muts.append(dict(name=label, argv=argv('mut%d' % i, tb('mut%d' % i, name, None, ks), [str(vf)]), expect='FAIL'))
    muts.append(dict(name='stage-count-off-by-one', argv=argv('over', tb('over', top, cfg['on'] + 1, ks)), expect='FAIL'))
    muts.append(dict(name='stale-lag-table', argv=argv('stale', tb('stale', top, cfg['on'], {p: 0 for p in ks})), expect='FAIL'))
    ex['mutations'] = muts + list(ex.get('mutations') or [])
    ex['x_verdict'] = dict(pass_re=ST.PASS_RE, fail_re=ST.FAIL_RE)
    ex.setdefault('x_run', dict(mem=12, threads=8, disk=10))
    # option absent: the OFF bound netlist is the one the kit built, and the leaf's default is the off value
    ex.setdefault('x_identity', [])
    return ex


def instage_boundary(ctx, lags):
    import exact_stage as ST
    cfg = ctx.exact['x_instage']
    if not cfg.get('bound_off') or not cfg.get('bound_on'):
        return dict(verdict='FAIL', errors=['NO-BOUNDARY: x_instage.bound_off / bound_on absent']), []
    off, on = ctx.path(cfg['bound_off']), ctx.path(cfg['bound_on'])
    errs, rows = ST.boundary(off.read_text(), on.read_text(), cfg, ST.relations(cfg, lags))
    return dict(verdict='FAIL' if errs else 'PASS', errors=errs, readers=rows,
                bound=dict(off=sha(off), on=sha(on))), []


# ------------------------------------------------------------------------------------------------ consumers
def leaves(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from leaves(v, p + '/' + str(k) if p else str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from leaves(v, '%s/%d' % (p, i) if p else str(i))
    else:
        yield p, o


def json_delta(off, on, keys, delta, ignore=None):
    a, b = dict(leaves(off)), dict(leaves(on))
    ig = re.compile(ignore) if ignore else None
    kr = re.compile(keys)
    errs, moved = [], []
    for k in sorted(set(a) | set(b)):
        if ig and ig.search(k):
            continue
        if k not in a or k not in b:
            errs.append('leaf %s exists on one side only' % k)
        elif kr.fullmatch(k):
            x, y = a[k], b[k]
            if isinstance(x, bool) or not isinstance(x, (int, float)) or not isinstance(y, (int, float)) or y - x != delta:
                errs.append('%s: %r -> %r, expected %+d' % (k, x, y, delta))
            else:
                moved.append(k)
        elif a[k] != b[k]:
            errs.append('%s changed outside the declared keys: %r -> %r' % (k, a[k], b[k]))
    if not moved and not errs:
        errs.append('keys %r match no leaf' % keys)
    return errs, moved


def consumers(ctx, lags):
    cons = ctx.exact.get('x_consumers') or []
    errs, muts, covered, detail, marks = [], [], set(), [], []
    for i, c in enumerate(cons):
        marks.append((len(errs), len(muts)))
        ss = [s for s in lags if re.fullmatch(c['scope'], s)]
        if not ss:
            errs.append('consumer %d: scope %r matches no lag entry' % (i, c['scope']))
            continue
        if c.get('type') == 'json_delta':
            if 'delta' in c:
                ds = {c['delta']}
            else:
                f = c.get('field', 'delta_cycles')
                ds = {lags[s][f] - (0 if f == 'delta_cycles' else 1) for s in ss}
            if len(ds) != 1:
                errs.append('consumer %d: scopes %s do not share one delta' % (i, ss))
                continue
            d = ds.pop()
            off = json.loads(ctx.path(c['off']).read_text())
            on = json.loads(ctx.path(c['on']).read_text())
            e, moved = json_delta(off, on, c['keys'], d, c.get('ignore'))
            errs += ['consumer %d (%s): %s' % (i, c['on'], x) for x in e[:6]]
            detail.append(dict(file=c['on'], delta=d, moved_leaves=len(moved), scopes=ss))
            if not e:
                covered.update(ss)
                if d:
                    m = json.loads(json.dumps(on))
                    parts = moved[len(moved) // 2].split('/')
                    o = m
                    for p in parts[:-1]:
                        o = o[int(p)] if isinstance(o, list) else o[p]
                    k = int(parts[-1]) if isinstance(o, list) else parts[-1]
                    o[k] += 1
                    muts.append(dict(layer='consumers', name='shift-one-calendar-entry:%s' % '/'.join(parts), expect='FAIL',
                                     verdict='FAIL' if json_delta(off, m, c['keys'], d, c.get('ignore'))[0] else 'PASS'))
                    muts.append(dict(layer='consumers', name='stale-calendar:%d' % i, expect='FAIL',
                                     verdict='FAIL' if json_delta(off, off, c['keys'], d, c.get('ignore'))[0] else 'PASS'))
        elif c.get('type') == 'argv':
            r = run_bench(ctx, 'consumer%d' % i, c['argv'], c.get('pass_re'), c.get('fail_re'))
            if r['verdict'] != 'PASS':
                errs.append('consumer %d: %s' % (i, r))
            else:
                covered.update(ss)
            if c.get('mutation'):
                m = run_bench(ctx, 'consumer%d_mutation' % i, c['mutation'], c.get('pass_re'), c.get('fail_re'))
                muts.append(dict(layer='consumers', name='consumer%d-mutation' % i, expect='FAIL', verdict=m['verdict']))
            else:
                errs.append('consumer %d: an argv consumer needs a failing "mutation" argv' % i)
        else:
            errs.append('consumer %d: unknown type %r' % (i, c.get('type')))
    marks.append((len(errs), len(muts)))
    # consumers that raised no error and whose own mutant failed (they may claim coverage cells through "covers")
    ctx.consumer_ok = {i for i in range(len(cons)) if marks[i + 1][0] == marks[i][0]
                       and any(m['verdict'] == 'FAIL' for m in muts[marks[i][1]:marks[i + 1][1]])}
    for s, e in lags.items():
        if changes(e) and s not in covered:
            errs.append('NO-CONSUMER: lag entry %r is read by no verified calendar / schedule / latency table' % s)
    return dict(verdict='FAIL' if errs else 'PASS', errors=errs[:40], consumers=detail), muts


# ------------------------------------------------------------------------------------------------ bench layer
def argv_list(v):
    if not v:
        return []
    return v if isinstance(v[0], list) else [v]


def bench(ctx):
    x = ctx.exact
    vr = x.get('x_verdict') or {}
    jobs = []
    for side in ('off', 'on'):
        l = argv_list(x.get('bench_' + side))
        for i, a in enumerate(l):
            nm = side if len(l) == 1 else '%s%d' % (side, i)
            jobs.append((side, nm, a, vr.get('pass_re'), vr.get('fail_re'), None))
    extra = (ctx.evidence or {}).get('extra_mutations') or []    # finished must-fail runs beyond the adapter's list
    for m in list(x.get('mutations') or []) + [dict(m, argv=[]) for m in extra]:
        jobs.append(('mut', m['name'], m['argv'], m.get('pass_re', vr.get('pass_re')), m.get('fail_re', vr.get('fail_re')),
                     m.get('x_run')))
    errs = []
    for side in ('off', 'on'):
        if not any(j[0] == side for j in jobs):
            errs.append('NO-BENCH: exact.bench_%s is empty' % side)
    if not any(j[0] == 'mut' for j in jobs):
        errs.append('NO-BENCH-MUTATION: exact.mutations is empty')
    if any(m.get('expect', 'FAIL') != 'FAIL' for m in x.get('mutations') or []):
        errs.append('BAD-SPEC: a mutation must expect FAIL')
    if errs:
        return dict(verdict='FAIL', errors=errs), []
    go = lambda j: (j[0], run_bench(ctx, j[1], j[2], j[3], j[4], j[5]))
    with ThreadPoolExecutor(max_workers=max(1, ctx.jobs)) as ex:
        first = list(ex.map(go, [j for j in jobs if j[0] != 'mut']))
        bad = [r for s, r in first if r['verdict'] != 'PASS']
        if bad:
            return dict(verdict='FAIL', errors=['bench %s: %s' % (r['name'], r['verdict']) for r in bad],
                        runs=[r for _, r in first], skipped='mutations not run'), []
        rest = list(ex.map(go, [j for j in jobs if j[0] == 'mut']))
    muts = [dict(layer='bench', expect='FAIL', **r) for _, r in rest]
    return dict(verdict='PASS', errors=[], runs=[r for _, r in first]), muts


def instage_cells(ctx, lags, layers, muts):
    """coverage of an in-partition stage: (entry, word member) at the core pins (structure) and at the leaf outputs
    (lock-step bench), and (entry, moved output, die reader) for every reader of the bound netlist"""
    import exact_stage as ST
    cells = list(ctx.cover['instage'])
    bench = {m.get('name'): m['verdict'] for m in muts if m['layer'] == 'bench'}
    for c in list(cells):
        v = bench.get('member-not-staged:%s' % c['member'])
        cells.append(dict(entry=c['entry'], member=c['member'], consumer='leaf:outputs (lock-step, real core)', fed=True,
                          observed_by=['bench member-not-staged'] if v == 'FAIL' else [], mutant=v))
    scope = cells[0]['entry'] if cells else ''
    for name, v in bench.items():
        if name.startswith('cover-not-extended:'):
            cells.append(dict(entry=scope, member=name.split(':', 1)[1], consumer='leaf:cover-output (lock-step)', fed=True,
                              observed_by=['bench cover-not-extended'] if v == 'FAIL' else [], mutant=v))
    for c in cells:
        c['status'] = 'OBSERVED' if c['observed_by'] else 'UNOBSERVED'
    rows = layers.get('boundary', {}).get('readers') or []
    cfg = ctx.exact['x_instage']
    cells += ST.consumer_cells(rows, ST.relations(cfg, lags), ctx.exact.get('x_consumers') or [], getattr(ctx, 'consumer_ok', set()))
    return cells


def run_benches(response, out, root=None, runner=None, jobs=4):
    """LIBRARY: the bench layer alone (bench_off, bench_on, declared mutations) of a cut_response.json.
    -> (layer dict with verdict PASS|FAIL, [mutation results]); mutation verdict PASS = blind, ERROR = did not run"""
    ctx = Ctx(response, out, root, runner, jobs)
    ctx.complete()
    return bench(ctx)


def check_response(response, out, root=None, runner=None, jobs=4, evidence=None, lag_v1=None):
    """LIBRARY: the whole check; writes OUT/exact.json and returns it"""
    return check(Ctx(response, out, root, runner, jobs, evidence, lag_v1))


# ------------------------------------------------------------------------------------------------ multicycle
def mcp_layer(ctx):
    """-> (layer, mutations, coverage cells).  PASS only if every spec's lint says PASS; a counterexample is FAIL; anything
    else (not proven, not run) is CHECK-BLIND."""
    import exact_mcp as MC
    runs, muts, cells, errs, verdicts = [], [], [], [], []
    for item in ctx.exact['x_mcp']:
        out = ctx.out / 'mcp' / re.sub(r'[^\w.-]+', '_', item['name'])
        r = run_bench(ctx, 'mcp:%s' % item['name'],
                      ['{python}', str(Path(MC.__file__).resolve()), 'lint', '--spec', item['spec'], '--out', str(out)],
                      res=dict(mem=48, disk=10))
        runs.append(r)
        f = out / 'mcp.json'
        j = json.loads(f.read_text()) if f.is_file() else None
        if j is None:
            verdicts.append('CHECK-BLIND')
            errs.append('%s: the lint did not run (%s)' % (item['name'], r.get('tail') or r.get('detail')))
            continue
        verdicts.append({'PASS': 'PASS', 'REFUSED': 'FAIL'}.get(j['verdict'], 'CHECK-BLIND'))
        errs += ['%s: %s: %s' % (item['name'], j['verdict'], x) for x in j['reasons']]
        muts += [dict(layer='mcp', name='%s:%s' % (item['name'], m['name']), expect='FAIL', verdict=m['verdict'] if
                      m['verdict'] in ('PASS', 'FAIL') else 'ERROR', log=m['log']) for m in j['mutations']]
        cells += [dict(entry='mcp:%s' % item['name'], member=c['member'], consumer=c['mutation'], fed=True,
                       observed_by=[c['mutation']] if c['status'] == 'OBSERVED' else [], status=c['status'])
                  for c in j['coverage']]
    worst = 'FAIL' if 'FAIL' in verdicts else 'CHECK-BLIND' if 'CHECK-BLIND' in verdicts or not verdicts else 'PASS'
    return dict(verdict=worst, errors=errs, runs=runs), muts, cells


# ------------------------------------------------------------------------------------------------ the check
def check(ctx, only=None):
    layers, muts = {}, []
    want = only or ['off_identity', 'structural', 'consumers', 'bench']
    instage = bool(ctx.exact.get('x_instage'))
    applied = [r for r in ctx.resp.get('results', []) if r.get('status') in ('APPLIED', 'WIDENED')]
    mcp_only = bool(applied) and all(r.get('x_action') == 'mcp' for r in applied)
    mcp_cells = []
    if mcp_only and not only:
        want = ['off_identity']
    errs = []
    if not applied:
        errs.append('NOTHING-APPLIED: no result with status APPLIED / WIDENED')
    lags = lag_entries(ctx.resp)
    prep = list(ctx.exact.get('x_prepare') or [])
    if ctx.runner != 'replay':                          # x_prep builds the bench trees: nothing to build when re-reading logs
        prep += argv_list(ctx.exact.get('x_prep'))
    for a in prep:
        r = subprocess.run(ctx.argv(a), cwd=str(ctx.root), capture_output=True, text=True)
        (ctx.out / 'prepare.log').open('a').write(r.stdout + r.stderr)
        if r.returncode:
            errs.append('PREPARE-FAILED: %s: %s' % (ctx.argv(a)[:3], (r.stdout + r.stderr)[-600:]))
            break
    if not errs:
        try:
            ctx.complete()
            if ctx.evidence is not None:                 # this checker's own inputs are compared with the adopted runs'
                evidence_inputs(ctx)
        except Exception as e:
            errs.append('FAMILY-COMPLETE-FAILED: %s: %s' % (type(e).__name__, e))
    if not errs:
        te = check_table(ctx, lags)
        layers['lag_table'] = dict(verdict='FAIL' if te else 'PASS', errors=te, entries=len(lags))

        def guard(name, fn):
            try:
                return fn()
            except Exception as e:                       # a layer that cannot run never passes
                return dict(verdict='FAIL', errors=['ERROR: %s: %s' % (type(e).__name__, str(e)[:900])]), []
        if 'off_identity' in want:
            layers['off_identity'] = guard('off', lambda: (off_identity(ctx), []))[0]
        reseat_only = bool(ctx.exact.get('x_reseat')) and not any(changes(e) for e in lags.values()) and ctx.resp.get('x_action') == 'reseat'
        if ctx.exact.get('x_reseat'):                    # re-seat: netlist unchanged + legal seats (exact_reseat.py)
            import exact_reseat as RX
            for name, v, m in RX.layers(ctx):
                layers[name] = v
                muts += m
        if reseat_only:                                  # nothing is added or delayed: no netlist retiming / consumer / bench
            want = []
        for name, fn in (('structural', lambda: structural(ctx, lags)), ('consumers', lambda: consumers(ctx, lags))):
            if name in want:
                layers[name], m = guard(name, fn)
                muts += m
        if any(r.get('x_action') == 'mcp' for r in applied) and not only:
            if not ctx.exact.get('x_mcp'):
                layers['mcp'] = dict(verdict='FAIL', errors=['NO-MCP-SPEC: a multicycle result without an x_mcp lint spec'])
            else:
                try:
                    layers['mcp'], m, mcp_cells = mcp_layer(ctx)
                    muts += m
                except Exception as e:                       # a layer that cannot run never passes
                    layers['mcp'] = dict(verdict='FAIL', errors=['ERROR: %s: %s' % (type(e).__name__, str(e)[:900])])
        if instage:
            layers['boundary'] = guard('boundary', lambda: instage_boundary(ctx, lags))[0]
            if not ctx.exact.get('x_identity'):          # the knob absent IS the leaf default: BOUND-DIFF guards that
                bad = [e for e in layers['boundary']['errors']
                       if e.startswith(('BOUND-DIFF', 'INSTANCES', 'ERROR', 'NO-BOUNDARY'))]
                layers['off_identity'] = dict(verdict='FAIL' if bad else 'PASS', errors=bad,
                                              note='option absent = leaf parameter default; the OFF bound netlist has no override')
        if 'bench' in want:
            # a run not made yet is not paid for after a failed layer; finished (adopted / replayed) runs cost nothing and
            # are always judged, or a blind mutant would hide behind another layer's FAIL
            hold = [v for k_, v in layers.items() if not (instage and k_ in ('boundary', 'consumers'))]
            if ctx.runner not in ('evidence', 'replay') and any(v['verdict'] != 'PASS' for v in hold):
                layers['bench'] = dict(verdict='SKIPPED', errors=['an earlier layer failed'])
            else:
                layers['bench'], m = guard('bench', lambda: bench(ctx))
                muts += m
    cells = []
    if ctx.cover.get('cells') is not None:
        spec_muts = list(ctx.exact.get('mutations') or []) + list((ctx.evidence or {}).get('extra_mutations') or [])
        bm = [m for m in muts if m['layer'] == 'bench']
        logs = {}
        for m in bm:
            ev = ((ctx.evidence or {}).get('runs', {}).get(m['name']) or {})
            files = [m.get('log')] + [ctx.x(f) for f in ev.get('detail', [])]
            logs[m['name']] = '\n'.join(Path(f).read_text(errors='replace') for f in files if f and Path(f).is_file())
        cells = COV.finish(ctx.cover['cells'], ctx.cover['members'], lags, layers.get('consumers', {}).get('consumers'),
                           [m for m in muts if m['layer'] == 'consumers'], bm, spec_muts, logs)
    elif any(m['layer'] == 'bench' for m in muts):           # no netlist proof: the matrix still lists every cut member
        bm = [m for m in muts if m['layer'] == 'bench']
        spec_muts = list(ctx.exact.get('mutations') or []) + list((ctx.evidence or {}).get('extra_mutations') or [])
        cells = COV.without_netlist(resp_lags=ctx.resp, bench_muts=bm, spec_muts=spec_muts)
    if instage and ctx.cover.get('instage') is not None:
        cells = instage_cells(ctx, lags, layers, muts)
    cells = list(cells) + mcp_cells
    if not errs and not only and not mcp_only:              # DIECOMP v1.4: lag is measured, not predicted
        import exact_asbuilt
        layers['asbuilt'], more = exact_asbuilt.judge(ctx, lags, layers, muts, run_bench)
        cells = list(cells) + more
    for u in ctx.exact.get('x_unobserved') or []:                  # declared by the family: never observed, never PASS
        cells.append(dict(entry=u.get('entry', '*'), member=u['member'], consumer=u['consumer'], fed=True, observed_by=[],
                          status='UNOBSERVED', note=u.get('why', '')))
    unobserved = [c for c in cells if c['status'] == 'UNOBSERVED']
    blind = [m for m in muts if m['verdict'] == 'PASS']
    merr = [m for m in muts if m['verdict'] not in ('PASS', 'FAIL')]
    ok = not errs and layers and all(v['verdict'] == 'PASS' for v in layers.values()) and not merr
    verdict = 'CHECK-BLIND' if (blind or (ok and unobserved)) and not errs else ('PASS' if ok else 'FAIL')
    if (verdict == 'FAIL' and not errs and not merr and not blind and layers.get('reseat_netlist', {}).get('verdict') == 'PENDING'
            and all(v['verdict'] == 'PASS' for k, v in layers.items() if k != 'reseat_netlist')):
        verdict = 'PENDING'                              # a check not run yet: never PASS, not a defect (DIECOMP v1.7)
    if layers.get('mcp', {}).get('verdict') == 'CHECK-BLIND' and not errs:
        verdict = 'CHECK-BLIND'                          # an enable lint that proved nothing: never PASS
    if layers.get('structural', {}).get('x_clock_untraced') and not errs:
        verdict = 'CHECK-BLIND'                          # a sink clock not proven to be the latch clock: nothing to judge by
    if only and verdict == 'PASS':
        verdict = 'FAIL'
        errs.append('PARTIAL: only layers %s were run' % only)
    out = dict(schema=SCHEMA, verdict=verdict, die=ctx.resp.get('die'), type=ctx.resp.get('type'), iter=ctx.resp.get('iter'),
               response=str(ctx.resp_path), response_sha=sha(ctx.resp_path), runner=ctx.runner,
               evidence={'replay': 'REPLAYED', 'evidence': 'ADOPTED'}.get(ctx.runner, 'RUN'), completed_by=ctx.completed_by,
               adopted=None if ctx.evidence is None else dict(source=ctx.evidence.get('from'), inputs=evidence_inputs(ctx)[0],
                                                              errors=evidence_inputs(ctx)[1], measured_here=['off_identity', 'structural', 'consumers', 'lag_table'],
                                                              adopted_layers=['bench']), errors=errs, layers=layers, mutations=muts,
               coverage=cells, unobserved=['%s | %s | %s' % (c['entry'], c['member'], c['consumer']) for c in unobserved],
               blind=[m['name'] for m in blind], mutation_errors=[m['name'] for m in merr])
    p = ctx.out / 'exact.json'
    if p.exists():                                       # failed verdicts are never overwritten
        n = 1
        while (ctx.out / ('exact.%d.json' % n)).exists():
            n += 1
        p.rename(ctx.out / ('exact.%d.json' % n))
    p.write_text(json.dumps(out, indent=1) + '\n')
    return out


# ------------------------------------------------------------------------------------------------ trace compare
def read_trace(p):
    s = {}
    for line in open(p):
        if line.strip():
            r = json.loads(line)
            s.setdefault(r['s'], []).append((int(r['c']), r['v']))
    return s


def compare_traces(golden, dut, lags, streams=None):
    """golden / dut: {stream: [(cycle, value)]}.  Stream lag = entry streams[stream] (default the scope equal to the
    stream name, else none).  delta only: every sample exactly delta later; rate / access > 1: the streams list the
    enabled ticks only: same values, same order, nothing dropped or duplicated.  -> errors"""
    errs = []
    if set(golden) != set(dut) or not golden:
        errs.append('stream sets differ or are empty: %s vs %s' % (sorted(golden)[:5], sorted(dut)[:5]))
    for s in sorted(set(golden) & set(dut)):
        scope = (streams or {}).get(s, s)
        e = lags.get(scope, dict(delta_cycles=0, rate=1, access_cycles=1))
        g, d = sorted(golden[s], key=lambda t: t[0]), sorted(dut[s], key=lambda t: t[0])
        if len(g) != len(d):
            errs.append('%s: %d golden samples, %d dut samples (dropped / duplicated)' % (s, len(g), len(d)))
        timed = e['rate'] <= 1 and e['access_cycles'] <= 1
        for (cg, vg), (cd, vd) in zip(g, d):
            if vg != vd or (timed and cd != cg + e['delta_cycles']):
                errs.append('%s: golden (%d, %r) -> dut (%d, %r), declared lag %+d' % (s, cg, vg, cd, vd, e['delta_cycles']))
                break
    return errs


def cmd_compare(a):
    resp = json.loads(Path(a.response).read_text())
    streams = (resp.get('exact') or {}).get('x_streams')
    errs = compare_traces(read_trace(a.golden), read_trace(a.dut), lag_entries(resp), streams)
    print('TRACE_COMPARE', 'FAIL' if errs else 'PASS')
    for e in errs[:10]:
        print(' ', e)
    return 1 if errs else 0


def lockstep(off, on, offsets, cycles=200, hold=1, fill=None, warm=8, seed=1, reset=None):
    """random-input lock-step of two block-free gate netlists.  ON receives input sample k at cycle hold*k (and holds it,
    or drives zero in between when fill == 'zero'); output port p of ON at cycle hold*k + offsets[p] must equal OFF's at
    cycle k.  -> (errors, compared samples)"""
    rng = random.Random(seed)
    rst = reset or [p for p, (d, b) in off.ports.items() if d == 'input' and re.search(EN.RST_PORT, p)]
    clk = [p for p, (d, b) in off.ports.items() if d == 'input' and re.search(EN.CLK_PIN, p)]
    ins = [p for p, (d, b) in off.ports.items() if d == 'input' and p not in rst + clk]
    outs = [p for p, (d, b) in off.ports.items() if d == 'output']
    stim = [{p: rng.getrandbits(len(off.ports[p][1])) for p in ins} for _ in range(cycles)]

    def run(nl, h, n):
        s = EN.Sim(nl)
        rv = lambda on_: {p: (0 if on_ == bool(re.search(r'n$', p)) else 1) for p in rst}
        for _ in range(4):
            s.settle(dict(rv(True), **{p: 0 for p in ins}))
            s.clock()
        got = []
        for t in range(n):
            k, ph = divmod(t, h)
            v = stim[k] if k < len(stim) else {p: 0 for p in ins}
            if ph and fill == 'zero':
                v = {p: 0 for p in ins}
            s.settle(dict(rv(False), **v))
            got.append({p: sum(s.get(b) << i for i, b in enumerate(nl.ports[p][1])) for p in outs})
            s.clock()
        return got
    top = max(list(offsets.values()) + [0])
    a, b = run(off, 1, cycles), run(on, hold, hold * cycles + top + 1)
    errs, n, seen = [], 0, {p: set() for p in outs}
    for p in outs:
        o, first = offsets.get(p, 0), None
        for k in range(warm, cycles - 1):
            seen[p].add(a[k][p])
            n += 1
            if first is None and b[hold * k + o][p] != a[k][p]:
                first = '%s: sample %d: off %x, on(cycle %d) %x' % (p, k, a[k][p], hold * k + o, b[hold * k + o][p])
        if first:
            errs.append(first)
    quiet = [p for p in outs if len(seen[p]) < 2]
    if quiet:
        errs.append('outputs never toggle (blind): %s' % quiet)
    return errs, n


def cmd_sim(a):
    off, on = EN.load(a.off), EN.load(a.on)
    offs = {k: int(v) for k, v in (x.split('=') for x in a.offsets.split(',') if x)}
    errs, n = lockstep(off, on, offs, a.cycles, a.hold, a.fill, a.warm, a.seed)
    quiet = len(errs) == 1 and 'blind' in errs[0]          # a quiet bench that matches proves nothing
    print('SIM_LOCKSTEP', 'FAIL' if errs else 'PASS', 'samples=%d' % n)
    for e in errs[:10]:
        print(' ', e)
    return 2 if quiet else (1 if errs else 0)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    if argv[:1] == ['compare']:
        ap.add_argument('cmd')
        for f in ('golden', 'dut', 'response'):
            ap.add_argument('--' + f, required=True)
        return cmd_compare(ap.parse_args(argv))
    if argv[:1] == ['netlist']:
        ap.add_argument('cmd')
        ap.add_argument('--top', required=True)
        ap.add_argument('--out', required=True)
        ap.add_argument('files', nargs='+')
        return cmd_netlist(ap.parse_args(argv))
    if argv[:1] == ['sim']:
        ap.add_argument('cmd')
        ap.add_argument('--off', required=True)
        ap.add_argument('--on', required=True)
        ap.add_argument('--offsets', default='')
        ap.add_argument('--cycles', type=int, default=200)
        ap.add_argument('--hold', type=int, default=1)
        ap.add_argument('--fill', choices=['zero'])
        ap.add_argument('--warm', type=int, default=8)
        ap.add_argument('--seed', type=int, default=1)
        return cmd_sim(ap.parse_args(argv))
    ap.add_argument('--response', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--root')
    ap.add_argument('--runner', choices=['ot-run', 'local', 'replay'])
    ap.add_argument('--evidence', help='adopt finished bench logs of another lane (never re-run them): JSON with response_sha, '
                    'inputs [{theirs,mine}] that must be equal, runs {bench name: {log, done_re}}')
    ap.add_argument('--lag-table', help='the autoloop.lag.v1 table, when it is not in the response / the die directory')
    ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--layers', help='debug: subset of off_identity,structural,consumers,bench (verdict then never PASS)')
    a = ap.parse_args(argv)
    try:
        ctx = Ctx(a.response, a.out, a.root, a.runner, a.jobs, a.evidence, a.lag_table)
        res = check(ctx, a.layers.split(',') if a.layers else None)
    except (CheckError, OSError, ValueError, KeyError) as e:
        print('exact_check: %s: %s' % (type(e).__name__, e), file=sys.stderr)
        return 2
    print('EXACT', res['verdict'], ' '.join('%s=%s' % (k, v['verdict']) for k, v in res['layers'].items()),
          'mutations=%d blind=%d cells=%d unobserved=%d' % (len(res['mutations']), len(res['blind']),
          sum(c['status'] != 'NOT-FED' for c in res['coverage']), len(res['unobserved'])), res['evidence'])
    for e in res['errors'] + [e for v in res['layers'].values() for e in v.get('errors', [])][:20]:
        print(' ', e[:300])
    return 0 if res['verdict'] == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main())
