"""The layer compiler hands --svc-cycles / --svc-arrival to lower_svc.bound_inputs and refuses them where they cannot apply."""
import inspect
import json
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import dv_layer_compile as DC  # noqa: E402
import lower_svc as L  # noqa: E402

STAGES = {f'OT_SVC_{k}={v}' for k, v in L.STAGE_SET.items()}
CLOSING = {'OT_ATTN_HCORE', 'OT_S81C_HCORE_CTLA', 'OT_S81C_HCORE_RST_TIMED', 'OT_SVC_ALLQ', 'OT_SVC_ENG_XS', 'OT_SVC_NATIVE_RT2_CALENDAR'}


@pytest.mark.parametrize('kw', [dict(svc_cycles='t.json'), dict(svc_arrival='r.json'), dict(svc_cycles='t.json', bound_data=dict(dir='b', manifest='m')),
                                dict(svc_cycles='t.json', fixtures='f')])
def test_inputs_without_a_bind_or_a_programme_stop(tmp_path, monkeypatch, kw):
    monkeypatch.setattr(DC, 'LAYERS', ())                                 # the profile check is not the subject here
    with pytest.raises(ValueError, match='need --bound-data'):
        DC.compile_layer('L00', tmp_path / 'out', tmp_path, **kw)
    assert not (tmp_path / 'out').exists()


def test_stage_set_selects_its_profile(tmp_path, monkeypatch):
    run = lambda prof: DC.compile_layer('L00', tmp_path / 'out', tmp_path, fixtures=tmp_path, svc_timing_profile=prof, svc_cycles='t.json')
    monkeypatch.setattr(DC, 'LAYERS', ('L00',))
    monkeypatch.setattr(DC.XTIER, 'selected_defines', lambda: sorted(STAGES | CLOSING))
    with pytest.raises(ValueError, match='need --bound-data'):            # past the profile check
        run('closing_allq_stages1')
    with pytest.raises(ValueError, match='disagrees with selected source closing_allq_stages1'):
        run('closing_allq')
    monkeypatch.setattr(DC.XTIER, 'selected_defines', lambda: sorted((STAGES | CLOSING) - {'OT_SVC_ENG_XS'}))
    with pytest.raises(ValueError, match='has dates only with'):
        run('closing_allq_stages1')


def test_new_arguments_are_last_and_every_recompile_passes_them_on():
    assert list(inspect.signature(DC.compile_layer).parameters)[-2:] == ['svc_cycles', 'svc_arrival']
    src = inspect.getsource(DC.compile_layer)
    assert src.count('return compile_layer(') == src.count('svc_cycles=svc_cycles, svc_arrival=svc_arrival)') == 2


def _layer(tmp_path, monkeypatch, prof, die):
    """compile_layer up to the first step behind the profile check (Die), which die() replaces"""
    defs = CLOSING | STAGES if prof == 'closing_allq_stages1' else CLOSING - {'OT_SVC_ENG_XS', 'OT_SVC_NATIVE_RT2_CALENDAR'}
    monkeypatch.setattr(DC, 'LAYERS', ('L00',))
    monkeypatch.setattr(DC.XTIER, 'selected_defines', lambda: sorted(defs))
    monkeypatch.setattr(DC, 'Die', die)
    DC.compile_layer('L00', tmp_path / 'out', tmp_path, fixtures=tmp_path, svc_timing_profile=prof)


def _job(tmp_path, prof):
    """a real job of the profile: past its own profile check it reads the fixture, which this folder does not have"""
    return lambda tree: L.Job(tmp_path, timing_profile=prof, heads=8)


def test_job_refuses_the_dates_of_another_stage_set(tmp_path):
    assert L.SVC_STAGES == 0
    with pytest.raises(ValueError, match=r'closing_allq_stages1 needs set_stage_dates\(1\), active: 0'):
        L.Job(tmp_path, timing_profile='closing_allq_stages1', heads=8)
    L.set_stage_dates(1)
    try:
        with pytest.raises(ValueError, match=r'closing_allq needs set_stage_dates\(0\), active: 1'):
            L.Job(tmp_path, timing_profile='closing_allq', heads=8)
        with pytest.raises(FileNotFoundError, match='meta.json'):         # the matching pair gets past the check
            L.Job(tmp_path, timing_profile='closing_allq_stages1', heads=8)
    finally:
        L.set_stage_dates(0)


def test_layer_of_the_stage_set_builds_its_job_with_the_stage_dates(tmp_path, monkeypatch):
    prof = 'closing_allq_stages1'
    with pytest.raises(FileNotFoundError, match='meta.json'):
        _layer(tmp_path, monkeypatch, prof, _job(tmp_path, prof))
    assert L.SVC_STAGES == 0


def test_stage_dates_do_not_outlive_a_layer_that_stops(tmp_path, monkeypatch):
    dates = lambda: (L.SVC_STAGES,) + tuple(getattr(L, k) for k in L.stage_moves() if k not in ('PIO', 'KPV'))
    before, seen = dates(), []

    def stop(tree):
        seen.append(dates())
        raise RuntimeError('first layer stops')
    with pytest.raises(RuntimeError, match='first layer stops'):
        _layer(tmp_path, monkeypatch, 'closing_allq_stages1', stop)
    assert seen[0][0] == 1 and seen[0] != before and dates() == before
    with pytest.raises(FileNotFoundError, match='meta.json'):             # the next layer, without stages, in the same process
        _layer(tmp_path, monkeypatch, 'closing_allq', _job(tmp_path, 'closing_allq'))
    L.set_stage_dates(1)                                                  # dates a caller had set stay his
    try:
        with pytest.raises(RuntimeError):
            _layer(tmp_path, monkeypatch, 'closing_allq_stages1', stop)
        assert L.SVC_STAGES == 1
    finally:
        L.set_stage_dates(0)


def test_command_line_takes_the_new_options_only_for_a_layer_programme():
    assert {'svc_cycles', 'svc_arrival'} <= set(DC.MODE_OPTIONS['a layer programme'])
    assert not {'svc_cycles', 'svc_arrival'} & {o for m, v in DC.MODE_OPTIONS.items() if m != 'a layer programme' for o in v}


@pytest.mark.skipif(not hasattr(L, 'STAGE_T291'), reason='lower_svc without the T29.1 stage set')
def test_t291_stages_get_their_own_profile_and_dates(tmp_path, monkeypatch):
    """a die with the T29.1 stages must never be compiled with the dates of the frozen set alone"""
    monkeypatch.setattr(DC, 'LAYERS', ('L00',))
    monkeypatch.setattr(DC.XTIER, 'selected_defines', lambda: sorted(STAGES | CLOSING | {f'OT_SVC_{k}={v}' for k, v in L.STAGE_T291.items()}))
    seen = []
    monkeypatch.setattr(DC, 'Die', lambda tree: seen.append(L.SVC_STAGES) or L.Job(tmp_path, timing_profile='closing_allq_stages2', heads=8))
    run = lambda prof: DC.compile_layer('L00', tmp_path / 'out', tmp_path, fixtures=tmp_path, svc_timing_profile=prof)
    with pytest.raises(ValueError, match='closing_allq_stages1 disagrees with selected source closing_allq_stages2'):
        run('closing_allq_stages1')
    with pytest.raises(FileNotFoundError, match='meta.json'):
        run('closing_allq_stages2')
    assert seen == [2] and L.SVC_STAGES == 0


def test_command_line_starts_in_a_new_process(tmp_path):
    """nothing of this test file helps: no path, no module already imported.  The tree is empty, so Die is as far as it gets"""
    env = {k: v for k, v in os.environ.items() if k != 'PYTHONPATH'}
    env['OT_S81_SELECTED_DEFINES'] = 'none'
    r = subprocess.run([sys.executable, str(HERE.parent / 'dv_layer_compile.py'), '--layer', 'L0', '--out', str(tmp_path / 'out'), '--die-src', str(tmp_path)],
                       env=env, cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode and 'die.v.gz' in r.stderr.splitlines()[-1] and 'ModuleNotFoundError' not in r.stderr, r.stderr[-2000:]


def test_the_lowering_of_a_layer_has_the_stage_dates(tmp_path, monkeypatch):
    """the module that lowers the service (family_lowerings) is the one the dates are set on, and the only one of the process"""
    fams = dict(DC.family_lowerings())
    assert fams['svc'] is L and dict(DC.family_lowerings())['svc'] is L
    prof = 'closing_allq_stages1'
    with pytest.raises(FileNotFoundError, match='meta.json'):
        _layer(tmp_path, monkeypatch, prof, lambda tree: dict(DC.family_lowerings())['svc'].Job(tmp_path, timing_profile=prof, heads=8))


@pytest.mark.parametrize('given', [dict(table='t.json'), None])
def test_bound_inputs_reach_the_lowering_context(tmp_path, monkeypatch, given):
    """what lower_svc.bound_inputs returns for this bind is ctx['svc_cycles'] of the service lowering"""
    from layer_prog import bound_data as BD
    from layer_prog import capture_delay                                 # not the subject here: the stand-in die has no slices
    monkeypatch.setattr(capture_delay, 'for_compile', lambda *a, **k: (0, {}))
    die = SimpleNamespace(die_source={}, timing_contract={}, links={}, xfin=None, slices=dict)
    bind = dict(netlist_sha256='n', bound=str(tmp_path / 'bind'), provenance=dict(plan='p.json', plan_sha256='sha of the plan'), image_selectors={})
    calls = []
    monkeypatch.setattr(DC, 'LAYERS', ())                                 # the profile check is not the subject here
    monkeypatch.delenv('OT_S81_SELECTED_SOURCE_ROOT', raising=False)
    monkeypatch.setenv('OT_S81_FRAME_ASBUILT_MANIFEST', str(tmp_path / 'm'))
    monkeypatch.setattr(DC, 'manifest_content', lambda f: 'same')
    monkeypatch.setattr(BD, 'load_bind', lambda *a, **k: bind)
    monkeypatch.setattr(BD, 'rebind_links', lambda *a, **k: {})
    monkeypatch.setattr(DC, 'Die', lambda *a, **k: die)
    monkeypatch.setattr(DC, 'Prog', lambda d: SimpleNamespace())
    monkeypatch.setattr(DC, 'bound_frame_plan', lambda p: None)
    monkeypatch.setattr(DC, 'bound_rstop_xmid', lambda *a: ((), tmp_path / 'plan.json'))
    monkeypatch.setattr(DC, 'xfin_added', lambda c: (0, 0))
    monkeypatch.setattr(DC, 'layer_schedule', lambda *a, **k: dict(ops=[], deps=[]))
    monkeypatch.setattr(L, 'bound_inputs', lambda *a: calls.append(a) or given)

    def stop(*a):
        raise RuntimeError('the context is complete')
    monkeypatch.setattr(DC, 'bound_control_ctx', stop)
    with pytest.raises(RuntimeError, match='the context is complete') as e:
        DC.compile_layer('L0', tmp_path / 'out', tmp_path, fixtures=tmp_path, svc_cycles='t.json', svc_arrival='r.json',
                         bound_data=dict(dir=str(tmp_path / 'bind'), manifest='m', diagnostic=True))
    ctx = next(f.frame.f_locals['ctx'] for f in e.traceback if 'ctx' in f.frame.f_locals)
    assert ctx.get('svc_cycles') == given and ('svc_cycles' in ctx) == (given is not None)
    (out, defines, cycles, arrival, plan, sha, bind_dir, diagnostic), = calls
    assert (cycles, arrival, plan, sha, bind_dir, diagnostic) == ('t.json', 'r.json', tmp_path / 'plan.json', 'sha of the plan', str(tmp_path / 'bind'), True)


def test_command_line_passes_both_options_on(tmp_path, monkeypatch):
    seen = {}

    def stop(*a, **k):
        seen.update(k)
        raise RuntimeError('called')
    monkeypatch.setattr(DC, 'compile_layer', stop)
    monkeypatch.setattr(DC, 'die_tree', lambda *a, **k: tmp_path)
    with pytest.raises(RuntimeError, match='called'):
        DC.main(['--layer', 'L0', '--out', str(tmp_path / 'o'), '--die-src', str(tmp_path), '--fixtures', str(tmp_path), '--svc-timing-profile', 'closing_allq',
                 '--svc-cycles', 't.json', '--svc-arrival', 'r.json'])
    assert (str(seen['svc_cycles']), str(seen['svc_arrival'])) == ('t.json', 'r.json')


@pytest.mark.parametrize('prof', ['closing_allq_stages1'])
def test_a_layer_with_the_stage_set_on_the_placed_die(tmp_path, monkeypatch, prof):
    """L0 through compile_layer on the repository's die, to the written programme (about a minute).  Every module is
    the one the compiler loads itself.  Not real here: the numbers of the job (no fixtures in the repository) and the G-unit's weights"""
    import test_lower_svc_h8 as H8
    monkeypatch.setenv('OT_S81_SLICE_ARRIVALS', 'none')
    monkeypatch.delenv('OT_S81_SELECTED_SOURCE_ROOT', raising=False)
    monkeypatch.setattr(DC.XTIER, 'selected_defines', lambda *a, **k: tuple(sorted(CLOSING | STAGES)))
    fams, made = DC.family_lowerings, []

    def synthetic(m):
        real = m.Job.__init__

        def init(self, fx, **kw):
            try:
                real(self, fx, **kw)                                      # its checks of profile, stages and dates run first
            except FileNotFoundError as x:
                assert x.filename.endswith('meta.json')
                own = {k: self.__dict__[k] for k in ('timing_profile', 'timing', 'hs', 'npass', 'pio_extra', 'so_input_profile')}
                self.__dict__.update(H8.synth(8, mod=m).__dict__, **own)
                self.fx, self.anchor, self.sc, self.sink = tmp_path, {}, self.pv[:, :0], self.sinkw
                self.tag = kw.get('tag', 0)                               # the number the compiler gave the job, not the one of synth,
                self.frames = self._frames()                              # in the headers too
                made.append((m.SVC_STAGES, self.timing_profile))
        monkeypatch.setattr(m.Job, '__init__', init)
        monkeypatch.setattr(m, 'SVC_H', 8)                                # read from the environment when the module is loaded
        monkeypatch.setattr(m, 'ALLQ', True)

    done = set()

    def families():
        out = []
        for k, m in fams():
            if k == 'svc':
                if id(m) not in done:
                    synthetic(m)
                    done.add(id(m))
                out.append((k, m))
            elif k == 'gu':
                g = SimpleNamespace(**{n: v for n, v in vars(m).items() if not n.startswith('__')})
                g.lower = lambda *a: dict(status='GAP', gap=dict(module='test', port='-', missing='no weights'))
                out.append((k, g))
        return out
    monkeypatch.setattr(DC, 'family_lowerings', families)

    real, progs = DC.vq_mode_check, []
    monkeypatch.setattr(DC, 'vq_mode_check', lambda die, prog, *a: progs.append(prog) or real(die, prog, *a))
    r = DC.compile_layer('L0', tmp_path / 'out', DC.ROOT, smoke=False, fixtures=tmp_path, svc_timing_profile=prof)
    svc, = json.loads((tmp_path / 'out/prog/calendar.json').read_text())['svc_rows']
    assert svc['headers'] == [svc['row']] and svc['end'] > svc['issue']
    prog = progs[-1]                                                      # lowered again after a clash on the control lines
    assert set(made) == {(1, prof)} and [r for r in prog.rows if r['eng'] == DC.ENG['SVC']]
    assert L.SVC_STAGES == 0


@pytest.mark.parametrize('second,bad', [(150, True), (1000, False)])
def test_mode_check_passes_a_service_row_and_still_judges_the_rest(monkeypatch, second, bad):
    """the service job's row has no template.  Two VS commands of one leaf behind it: the second may not come while the first is still sending"""
    vs = 9 << 26 | 1 << 21 | 1                                            # quant, leaf 0, slice 0
    rows = [dict(eng=DC.ENG['SVC'], issue=90, arg=5, what='svc')] + [dict(eng=DC.ENG['VS'], issue=i, arg=0, tix=0, what=f'vs {i}') for i in (100, second)]
    ev = [dict(kind='VS', inst='u_s_0S.leaf0.vs', issue=i, payload=f'busy until {i + 100}') for i in (100, second)]
    die = SimpleNamespace(slices=lambda: dict(u_s_0S=dict(sid=0)))
    monkeypatch.setattr(DC, 'ctl_path', lambda *a: dict(edges=10))

    def check(rows):
        return DC.vq_mode_check(die, SimpleNamespace(rows=rows, templates=[vs], events=ev), None, {})
    for r in (rows, rows[1:], rows[1:] + rows[:1]):                       # the service row before, absent, after
        if bad:
            with pytest.raises(ValueError, match='u_vq mode conflicts'):
                check(r)
        else:
            assert check(r)['vectors'] == 2
    assert check(rows[:1]) == dict(leaves=0, vectors=0, edges={})
