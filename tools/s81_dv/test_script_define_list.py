"""Every shell script that starts the S81 calendar compiler hands it the define list of the build it works on (selected_defines.sh).
The scripts run for real, past the compiler start, with recording stand-ins for python3 and verilator."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BIND = 'physical/die_plan/s81/bind/'
COMPILER = ('dv_layer_compile.py', 'check_seqhost.py', 'xs_place.py', 'lower_xs.py', 'prepare_frame_schedules.py', 'compile_headers.py')

PY = f'''#!{sys.executable} -I
import json, os, sys
a = sys.argv[1:]
if a[:2] == ['-I', '-']:                       # the reader inside selected_defines.sh is real
    os.execv({sys.executable!r}, [{sys.executable!r}] + a)
if a and a[0].endswith('.py'):
    open(os.environ['DEFINE_LIST_TEST_LOG'], 'a').write(json.dumps([os.path.basename(a[0]), os.environ.get('OT_S81_SELECTED_DEFINES'), a[1:]]) + '\\n')
if a[:1] == ['-']:
    sys.stdin.read()
'''
VL = f'''#!{sys.executable} -I
import json, os, sys
a = sys.argv[1:]
open(os.environ['DEFINE_LIST_TEST_LOG'], 'a').write(json.dumps(['verilator', [x for x in a if x.startswith(('+define+', '-D'))]]) + '\\n')
if '--top-module' in a:
    d = a[[i for i, x in enumerate(a) if x in ('-Mdir', '--Mdir')][0] + 1]
    f = os.path.join(d, a[a.index('-o') + 1] if '-o' in a else 'V' + a[a.index('--top-module') + 1])
    os.makedirs(d, exist_ok=True); open(f, 'w').write('#!/bin/sh\\nexit 0\\n'); os.chmod(f, 0o755)
'''


@pytest.fixture
def run(tmp_path):
    (tmp_path / 'bin').mkdir()
    vl = tmp_path / 'home/.local/opentallas-tools/verilator-5.050/bin'
    vl.mkdir(parents=True)
    for f, t in ((tmp_path / 'bin/python3', PY), (vl / 'verilator', VL), (tmp_path / 'bin/verilator', VL)):
        f.write_text(t)
        f.chmod(0o755)

    def go(script, *args, cwd=ROOT, **env):
        rec = tmp_path / 'rec'
        rec.write_text('')
        e = {k: v for k, v in os.environ.items() if not k.startswith(('OT_', 'GB_'))}
        e.update(PATH=f'{tmp_path}/bin:{os.environ["PATH"]}', HOME=str(tmp_path / 'home'), DEFINE_LIST_TEST_LOG=str(rec), **{k: str(v) for k, v in env.items()})
        r = subprocess.run(['bash', str(HERE / script), *map(str, args)], cwd=cwd, env=e, capture_output=True, text=True, timeout=120)
        calls = [json.loads(x) for x in rec.read_text().splitlines()]
        return r, [c for c in calls if c[0] in COMPILER], [c[1] for c in calls if c[0] == 'verilator' and c[1]]
    return go


def _prog(d, **kw):
    (d / 'prog').mkdir(parents=True)
    (d / 'prog/host_boot.memh').write_text('0\n')
    (d / 'manifest.json').write_text(json.dumps(kw))
    return d


def _case(name, t):
    """script, arguments, environment, the compiler starts that must happen, the list they must get"""
    vec = t / 'vec'
    vec.mkdir()
    (vec / 'ARGS').write_text('+OT_ROM_DIR=x\n')
    man = {k: json.loads((ROOT / BIND / f).read_text())['defines'] for k, f in dict(
        coll='asbuilt_b178_coll.json', gb='asbuilt_b178_gb_image_candidate_1450.json', tok17='asbuilt_b178_gb_image_candidate_tok17.json').items()}
    if name == 'boot':
        return 'layer_prog/run_bound_native_boot.sh', (), dict(BOUND=t, INVENTORY=t, ENTRY_PROGRAM=t, ENTRY_ROWS=t, LEAF_ROUTES=t / 'routes.json', OUT=t / 'o', RESET_AFTER_FAULT=t / 'reset.json'), {'dv_layer_compile.py'}, man['coll']
    if name == 'seqhost':
        return 'layer_prog/run_seqhost_prog.sh', (ROOT, _prog(t / 'p', selected_defines=['A', 'B']), t / 'o'), {}, {'check_seqhost.py'}, ['A', 'B']
    if name == 'seqhost_old':
        return 'layer_prog/run_seqhost_prog.sh', (ROOT, _prog(t / 'p'), t / 'o'), dict(OT_S81_SELECTED_DEFINES='C'), {'check_seqhost.py'}, ['C']
    if name == 'dense_gb':
        for v in ('vec_wrongimg', 'vec_pos'):
            (t / 'o' / v).mkdir(parents=True)
            (t / 'o' / v / 'f_x').write_text('')
        return 'tokfunc/gen_dense_gb_vectors.sh', (ROOT, t, t, t, t / 'o'), {}, {'lower_xs.py'}, man['gb']
    if name == 'tok17':
        (t / 'o/asb_sched/work').mkdir(parents=True)
        (t / 'o/asb_sched/.done').write_text('')
        return 'tokfunc/tok17_gb.sh', (ROOT, t / 'o'), {}, {'lower_xs.py'}, man['tok17']
    if name == 'bf_measure':
        return 'frame_bf_measure.sh', (t / 'o', 'h9', vec), {}, {'xs_place.py'}, ['DSFD_PQ_STATIC_X2']
    if name == 'seam':
        return 'frame_seam_bench.sh', (t / 'o', 'h9'), dict(MUTS='base', BFVEC=vec), {'xs_place.py'}, ['DSFD_PQ_STATIC_X2']
    if name == 'layers':
        return 'tokfunc/compile_layers.sh', (ROOT, t, t, t / 'o', 'L0'), dict(OT_S81_SELECTED_DEFINES='A,B'), {'dv_layer_compile.py', 'prepare_frame_schedules.py'}, ['A', 'B']
    if name == 'layers_bound':
        return 'tokfunc/compile_layers.sh', (ROOT, t, t, t / 'o', 'L0'), dict(OT_BOUND_DATA=t, OT_BOUND_DATA_MANIFEST=BIND + 'asbuilt_b178_coll.json', OT_LEAF_ROUTES=t / 'routes.json'), \
            {'dv_layer_compile.py', 'prepare_frame_schedules.py'}, man['coll']
    if name == 'qf':
        return 'layer_prog/qf_producer/run.sh', (t / 'o',), {}, {'compile_headers.py'}, ['none']
    raise KeyError(name)


def test_boot_hands_over_the_reset_length_and_stops_without_it(run, tmp_path):
    script, args, env, _, _ = _case('boot', tmp_path)
    r, calls, _ = run(script, *args, **env)
    a = calls[0][2]
    assert a[a.index('--native-reset-after-fault') + 1] == str(tmp_path / 'reset.json'), a
    del env['RESET_AFTER_FAULT']
    r, calls, _ = run(script, *args, **env)
    assert r.returncode != 0 and not calls and 'RESET_AFTER_FAULT' in r.stderr


def test_a_bound_plan_hands_its_svc_tables_to_layers_with_fixtures_only(run, tmp_path):
    script, args, env, _, _ = _case('layers_bound', tmp_path)
    (tmp_path / 'L0').mkdir()                                              # fixtures of L0, none for L2
    env.update(OT_SVC_CYCLES=tmp_path / 'cyc.json', OT_SVC_ARRIVAL=tmp_path / 'res.json')
    r, calls, _ = run(script, *args, 'L2', **env)
    a = {c[2][c[2].index('--layer') + 1]: c[2] for c in calls if c[0] == 'dv_layer_compile.py'}
    assert r.returncode == 0 and set(a) == {'L0', 'L2'} and '--fixtures' in a['L0'], a
    assert a['L0'][a['L0'].index('--svc-cycles') + 1] == str(tmp_path / 'cyc.json') and a['L0'][a['L0'].index('--svc-arrival') + 1] == str(tmp_path / 'res.json')
    assert not {'--fixtures', '--svc-cycles', '--svc-arrival'} & set(a['L2']), a['L2']
    del env['OT_SVC_ARRIVAL']                                              # a die without start offsets has only the table
    a = [c[2] for c in run(script, *args, **env)[1] if c[0] == 'dv_layer_compile.py'][0]
    assert '--svc-cycles' in a and '--svc-arrival' not in a, a


@pytest.mark.parametrize('var', ['OT_SVC_CYCLES', 'OT_SVC_ARRIVAL'])
def test_svc_tables_without_a_bind_stop(var, run, tmp_path):
    script, args, env, _, _ = _case('layers', tmp_path)
    r, calls, _ = run(script, *args, **env, **{var: tmp_path / 'x.json'})
    assert r.returncode == 2 and not calls and var in r.stderr


@pytest.mark.parametrize('name,var', [('boot', 'LEAF_ROUTES'), ('layers_bound', 'OT_LEAF_ROUTES')])
def test_a_bound_plan_hands_over_its_leaf_depths_and_stops_without_them(name, var, run, tmp_path):
    script, args, env, _, _ = _case(name, tmp_path)
    _, calls, _ = run(script, *args, **env)
    a = [c[2] for c in calls if c[0] == 'dv_layer_compile.py'][0]
    assert a[a.index('--leaf-routes') + 1] == str(tmp_path / 'routes.json'), a
    del env[var]
    r, calls, _ = run(script, *args, **env)
    assert r.returncode != 0 and 'dv_layer_compile.py' not in {c[0] for c in calls} and var in r.stderr


CASES = ['boot', 'seqhost', 'seqhost_old', 'dense_gb', 'tok17', 'bf_measure', 'seam', 'layers', 'layers_bound', 'qf']


@pytest.mark.parametrize('name', CASES)
def test_the_compiler_gets_the_list_of_the_build(name, run, tmp_path):
    script, args, env, starts, want = _case(name, tmp_path)
    r, calls, _ = run(script, *args, **env)
    assert {c[0] for c in calls} == starts, r.stdout[-800:] + r.stderr[-800:]
    for c in calls:
        assert c[1] is not None and sorted(c[1].split(',')) == sorted(want), c


@pytest.mark.parametrize('name', CASES)
def test_another_list_from_the_caller_stops_before_the_compiler(name, run, tmp_path):
    script, args, env, _, want = _case(name, tmp_path)
    if name in ('seqhost_old', 'layers'):       # here the caller's list is the only one: a missing one stops
        env.pop('OT_S81_SELECTED_DEFINES')
    else:
        env['OT_S81_SELECTED_DEFINES'] = 'OTHER'
    r, calls, _ = run(script, *args, **env)
    assert r.returncode == 2 and calls == [] and 'SELECTED_DEFINES' in r.stdout + r.stderr


def test_the_same_set_in_another_order_is_accepted(run, tmp_path):
    script, args, env, _, want = _case('boot', tmp_path)
    r, calls, _ = run(script, *args, OT_S81_SELECTED_DEFINES=','.join(reversed(want)), **env)
    assert calls and r.returncode == 0


@pytest.mark.parametrize('text', ['{}', '{"defines": "A"}', 'x', None])
def test_a_manifest_without_a_list_stops(run, tmp_path, text):
    script, args, env, _, _ = _case('boot', tmp_path)
    if text is not None:
        (tmp_path / 'm.json').write_text(text)
    r, calls, _ = run(script, *args, MANIFEST=tmp_path / 'm.json', **env)
    assert r.returncode == 2 and calls == [] and 'define list' in r.stderr


def test_an_empty_list_in_the_manifest_is_none(run, tmp_path):
    script, args, env, _, _ = _case('boot', tmp_path)
    (tmp_path / 'm.json').write_text('{"defines": []}')
    _, calls, _ = run(script, *args, MANIFEST=tmp_path / 'm.json', **env)
    assert [c[:2] for c in calls] == [['dv_layer_compile.py', 'none']]


def test_guprop_builds_the_rtl_with_the_list_of_the_vectors(run, tmp_path):
    """this script starts no compiler; its vectors come from one"""
    (tmp_path / 'v').mkdir()
    (tmp_path / 'v/params.txt').write_text('')
    a = ('layer_prog/vs/run_guprop_bench.sh', ROOT, tmp_path / 'o', 0, tmp_path / 'v')
    r, _, built = run(*a)
    assert r.returncode and not built and 'SELECTED_DEFINES' in r.stderr
    _, _, built = run(*a, OT_S81_SELECTED_DEFINES='A,B')
    assert built == [['+define+A', '+define+B']]
    r, _, built = run(*a, OT_S81_SELECTED_DEFINES='A')        # the old build must not be reused for another list
    assert r.returncode == 2 and not built


def test_the_frame_benches_name_the_define_frame_bench_builds():
    assert '-DDSFD_PQ_STATIC_X2' in (HERE / 'frame_bench.sh').read_text()
