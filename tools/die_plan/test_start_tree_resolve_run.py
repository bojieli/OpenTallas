"""S81-START-PROVIDER (12-22): run() of start_tree_resolve end to end on the small ring fixture.  PR-REVIEW found nine
guards of run() / network() that could be removed without any test turning red; each test below names its guard and
was checked by breaking that guard in the source (the mutant must fail the test)."""
import argparse
import json
from pathlib import Path

import pytest

import landing_route as LR
import schema
import start_provider_plan as SP
import start_tree_resolve as R
from test_start_tree_resolve_ring import FakePlan, PINS, side


class RunPlan(FakePlan):
    def __init__(self, uses):
        super().__init__(uses)
        self.parts = {'grid': dict(type='g', origin_um=(0.0, -50.0))}
        self.types = {'g': dict(outline_um=(5000.0, 100.0))}

    def to_type(self, name, xy):
        return tuple(xy)


def arrival_doc(slope=0.05):
    taps = []
    for i in range(0, 4001, 50):
        t = 100 + slope * i
        taps.append(dict(part='grid', xy_um=[i, 0], late_ps=t, fall_late_ps=t, port=f'g{i}'))
    for n, p in PINS.items():
        t = 100 + slope * p[0]
        taps.append(dict(part=n, xy_um=list(p), late_ps=t, fall_late_ps=t, port=f't_{n}'))
    return dict(taps=taps)


def leaf_tree(xs):
    """a die clock tree whose leaf nodes sit on the strip at the given x"""
    nodes = {str(i): dict(x=float(x), y=0.0, kids=[]) for i, x in enumerate(xs)}
    return dict(nodes=nodes, taps=[dict(node=i, part='grid', tap='clk', xy=[x, 0]) for i, x in enumerate(xs)])


@pytest.fixture
def env(monkeypatch, tmp_path):
    s = side()
    A, _ = R.ring_origins(s)
    ex = [('a', f'rst_o_{i}', (i * 100.0, 5.0), 3 + i) for i in range(41)]
    nets = {(p, q): f'rstw_{p}_{q}' for p, q, _, _ in ex}
    uses = [dict(part=q, pin='cland_tstart_in', net='pst_' + q) for q in sorted(PINS)]
    P = RunPlan(uses)
    raw = dict(clock=dict(landing_network=dict(start_tree=dict(uses=uses, open=[]))))
    monkeypatch.setattr(schema, 'load', lambda path: json.loads(json.dumps(raw)))
    monkeypatch.setattr(schema, 'Plan', lambda r, path=None: P)
    xy = {(p, q): list(c) for p, q, c, _ in ex}
    monkeypatch.setattr(SP, 'wavefront_pin_rect', lambda P_, part, pin: xy[part, pin] + xy[part, pin])
    monkeypatch.setattr(SP, 'wavefront_nets', lambda P_: dict(nets))
    monkeypatch.setattr(R, 'wavefront_exports', lambda P_: ([(p, q, list(c) + list(c), rel) for p, q, c, rel in ex], dict(nets)))
    monkeypatch.setattr(R, 'SETTLE', 88)
    (tmp_path / 'side.json').write_text(json.dumps(s))
    (tmp_path / 'arr.json').write_text(json.dumps(arrival_doc()))

    def go(**kw):
        a = dict(plan=str(tmp_path / 'plan.json'), sidecar=str(tmp_path / 'side.json'), seed=True, stages=None, arr=[f'TT={tmp_path}/arr.json'],
                 stage_arr=None, no_sitemap=True, clock_leaves=None, clock_leaf_um=350.0, bays=None, bay_maps=None, keep_sites=None,
                 crossings=None, out=str(tmp_path / 'out'), origins='ring', reset_source='wavefront', root_settle='sidecar',
                 top_straps=None, strap_check_waive='fixture: synthetic sidecar has no bound top')
        a.update(kw)
        rc = R.run(argparse.Namespace(**a))
        out = Path(a['out'])
        return rc, json.loads((out / 'report.json').read_text()), json.loads((out / 'start_stages.json').read_text())
    go.tmp = tmp_path
    return go


def test_run_baseline_ring_wavefront(env):
    rc, rep, doc = env()
    assert rc == 0 and rep['origins'] == 'ring' and rep['verify']['origin_errors'] == 0
    assert rep['root_settle'] == 1245 and doc['root_settle'] == 1245          # --root-settle sidecar reaches the manifest
    assert rep['clock_leaves'] is None and rep['reset_source'].startswith('die reset wavefront')


def test_clock_leaves_apply_to_the_placer_and_the_manifest_is_checked(env):
    """guards: legal wrapper with --clock-leaves in run(); the far-leaf refusal"""
    tree = env.tmp / 'leaves.json'
    tree.write_text(json.dumps(leaf_tree(range(0, 4001, 100))))
    rc, rep, doc = env(clock_leaves=str(tree))
    assert rc == 0 and rep['clock_leaves']['beyond'] == 0 and rep['clock_leaves']['leaves'] == 41
    L = R.ClockLeaves(json.loads(tree.read_text()), 350.0)
    assert all(L.near(s['clock_pin_xy_um']) for s in doc['stages'])


def test_placer_gets_the_clock_leaf_legality(env, monkeypatch):
    """guard: run() wraps the placer's legal() with ClockLeaves.near when --clock-leaves is given"""
    tree = env.tmp / 'leaves.json'
    tree.write_text(json.dumps(leaf_tree(range(0, 1500, 100))))
    seen = []
    real = R.Placer

    class Spy(real):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            seen.append(self.legal)
    monkeypatch.setattr(R, 'Placer', Spy)
    with pytest.raises(R.ResolveError):                       # leaves cover 1.5 mm of a 3.4 mm die: no site for the far stages
        env(clock_leaves=str(tree), clock_leaf_um=100.0)
    assert seen and all(f is not None and f((100.0, 0.0)) and not f((3000.0, 0.0)) for f in seen)
    seen.clear()
    env()
    assert all(f is None for f in seen)                       # no leaves: legality untouched (HEAD path)


def test_far_leaf_pins_in_the_manifest_are_refused(env, monkeypatch):
    """guard: run() refuses a manifest whose clock pin is beyond the leaf limit, whatever the placer did"""
    tree = env.tmp / 'leaves.json'
    tree.write_text(json.dumps(leaf_tree(range(0, 4001, 100))))
    monkeypatch.setattr(R.ClockLeaves, 'far', lambda self, doc: [('s1', 999.0)])
    with pytest.raises(R.ResolveError, match='more than 350 um from every clock leaf'):
        env(clock_leaves=str(tree))


def test_each_component_gets_its_own_boot_offset(env):
    """guard: solve() rebases the ring components (RingOrigins.rebase): the offsets are the earliest the tree allows"""
    rc, rep, doc = env()
    hist = rep['component_boot_shift_hist']
    assert sum(hist.values()) == 3 and len(hist) >= 2         # three components (a-b-c, d-e, lone f): more than one offset in use
    assert min(rep['part_boot_cycle_min_max']) >= 0


def test_root_settle_of_the_run_reaches_the_flop_count(env):
    """guard: flops_of / manifest use the run's SETTLE (sidecar 1245 -> 12 root flops; HEAD default 88 -> fewer)"""
    rc, rep, doc = env()
    assert next(s for s in doc['stages'] if s['root'])['flops'] == 12
    rc, rep, doc = env(root_settle='88', out=str(env.tmp / 'out88'))
    assert next(s for s in doc['stages'] if s['root'])['flops'] < 12


def test_stages_and_seed_are_exclusive(env):
    """guard: exactly one of --stages / --seed"""
    with pytest.raises(R.ResolveError, match='exactly one of --stages'):
        env(seed=True, stages=str(env.tmp / 'side.json'))
    with pytest.raises(R.ResolveError, match='exactly one of --stages'):
        env(seed=False, stages=None)


def test_root_settle_below_one_is_refused(env):
    with pytest.raises(R.ResolveError, match='SETTLE must be >= 1'):
        env(root_settle='0')


def test_broken_ring_identity_after_the_solve_fails_the_run(env, monkeypatch):
    """guard: the result of ring_verify is not ignored"""
    monkeypatch.setattr(R, 'ring_verify', lambda side, got: ['ab'])
    with pytest.raises(R.ResolveError, match='break 1 ring identities'):
        env()


def test_wavefront_without_any_output_is_refused(env, monkeypatch):
    """guard: --reset-source wavefront on a die with no registered wavefront output"""
    monkeypatch.setattr(R, 'wavefront_exports', lambda P_: ([], {}))
    with pytest.raises(R.ResolveError, match='no registered wavefront output'):
        env()


def test_wavefront_reset_wire_is_bound_on_the_stage_anchor():
    """guard: network() keeps the stage's reset wire (rst_i on an existing rstw_* net) in the anchor's bindings"""
    anchor = dict(stage='s0', reset_wires=dict(rst_i='rstw_a_rst_o_3'))
    LR._bind_anchor(anchor, dict(start_i='landing_start_s0'))
    assert anchor['bindings'] == dict(start_i='landing_start_s0', rst_i='rstw_a_rst_o_3') and 'reset_wires' not in anchor
    plain = dict(stage='s1')
    LR._bind_anchor(plain, {})
    assert plain['bindings'] == {}


def test_real_cell_rows_are_the_default_and_the_manifest_says_so(env):
    import start_cell_geom as G
    rc, rep, doc = env()                                   # no cell_model in the namespace: the module default
    assert rc == 0 and doc['cell_model'] == 'real' and doc['flop_w_um'] == pytest.approx(1.296)
    for s in doc['stages']:
        r, fr = s['rect_um'], s['flop_rects_um']
        assert r[2] - r[0] >= G.row_width_um(min(s['flops'], R.ROW_FLOPS), s['flops']) - 1e-3
        assert all(abs((f[2] - f[0]) - 1.296) < 1e-3 for f in fr) and len(fr) == s['flops']
        assert all(r[0] - 1e-3 <= f[0] and f[2] <= r[2] + 1e-3 for f in fr)             # every flop inside the reserved rectangle


def test_legacy_cell_model_is_still_selectable_and_marked(env):
    rc, rep, doc = env(cell_model='legacy')
    assert rc == 0 and doc['cell_model'] == 'legacy' and doc['flop_w_um'] == 1.08


def _keep(env, tmp_path, model, drop_field=False):
    rc, rep, doc = env(cell_model=model)
    assert rc == 0
    if drop_field:
        doc.pop('cell_model'); doc.pop('flop_w_um')
    f = tmp_path / 'kept.json'
    f.write_text(json.dumps(doc))
    return f


def test_keep_sites_refuses_a_manifest_of_another_cell_model(env):
    f = _keep(env, env.tmp, 'legacy')
    with pytest.raises(R.ResolveError, match=r"cell model 'legacy' but this run uses 'real'.*cannot be stamped 'real'.*--cell-model legacy"):
        env(cell_model='real', keep_sites=str(f), out=str(env.tmp / 'o2'))


def test_keep_sites_manifest_without_the_field_counts_as_legacy(env):
    f = _keep(env, env.tmp, 'legacy', drop_field=True)
    with pytest.raises(R.ResolveError, match=r"cell model 'legacy' but this run uses 'real'"):
        env(cell_model='real', keep_sites=str(f), out=str(env.tmp / 'o2'))


def test_keep_sites_same_model_is_kept_and_labelled_truthfully(env):
    f = _keep(env, env.tmp, 'real')
    rc, rep, doc = env(cell_model='real', keep_sites=str(f), out=str(env.tmp / 'o2'))
    assert rc == 0 and doc['cell_model'] == 'real'


def test_seed_run_goes_through_the_strap_agree_gate(env):
    """guard: run() calls strap_agree_gate before the --stages/--seed branch, so --seed is gated like --stages"""
    rc, rep, doc = env()
    assert rc == 0 and rep['strap_sidecar_check']['status'] == 'WAIVED'
    with pytest.raises(R.ResolveError, match='STRAP-AGREE'):
        env(strap_check_waive=None)                                           # no --top-straps and no waiver: stop, also with --seed


# --- #799 (PR-REVIEW-4): the halo-column option and --free-stage through run(), so that they cannot be disconnected unnoticed ---

def test_run_bay_columns_not_a_directory_refuses(env):
    """guard: run() refuses --bay-columns that is not a directory"""
    with pytest.raises(R.ResolveError, match='not a directory'):
        env(bay_columns=str(env.tmp / 'nope'))


def test_run_passes_bay_columns_to_the_placer_and_reports_the_types(env, monkeypatch):
    """guards: run() builds BayColumns from --bay-columns, hands it to every Placer, reports status and the types without a map"""
    made, got = [], []
    real_bc, real_pl = R.BayColumns, R.Placer

    class SpyBC(real_bc):
        def __init__(self, d):
            super().__init__(d)
            made.append(d)

    class SpyPl(real_pl):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            got.append(self.columns)
    monkeypatch.setattr(R, 'BayColumns', SpyBC)
    monkeypatch.setattr(R, 'Placer', SpyPl)
    (env.tmp / 'bm').mkdir()
    rc, rep, doc = env(bay_columns=str(env.tmp / 'bm'))
    assert made == [str(env.tmp / 'bm')] and got and all(isinstance(c, SpyBC) for c in got)
    assert rep['bay_columns']['status'] == 'CHECKED' and rep['bay_columns']['types_without_map'] == []


def test_run_with_bay_maps_needs_bay_columns_or_a_waiver(env):
    """guard: bay maps without --bay-columns refuse; --bay-columns-waive REASON runs and is recorded"""
    (env.tmp / 'maps').mkdir()
    with pytest.raises(R.ResolveError, match='--bay-columns DIR is required'):
        env(bay_maps=str(env.tmp / 'maps'))
    rc, rep, doc = env(bay_maps=str(env.tmp / 'maps'), bay_columns_waive='fixture: no block-metal maps')
    assert rep['bay_columns'] == {'status': 'WAIVED', 'reason': 'fixture: no block-metal maps'}


def test_run_free_stage_needs_keep_sites_and_known_ids(env):
    """guards: --free-stage without --keep-sites refuses; an unknown id refuses, with or without --free-part"""
    with pytest.raises(R.ResolveError, match='need --keep-sites'):
        env(free_stage=['x'])
    rc, rep, doc = env()
    keep = str(env.tmp / 'out' / 'start_stages.json')
    with pytest.raises(R.ResolveError, match='not stages of the kept manifest'):
        env(keep_sites=keep, free_stage=['no_such_stage'])
    with pytest.raises(R.ResolveError, match='not stages of the kept manifest'):
        env(keep_sites=keep, free_part=['a'], free_stage=['no_such_stage'])


def test_run_free_stage_fails_when_the_reseat_touches_stages_outside_or_adds_stages(env, monkeypatch):
    """guard: a --free-stage run raises when site_changes reports sites changed outside the freed set or new stages"""
    rc, rep, doc = env()
    keep = str(env.tmp / 'out' / 'start_stages.json')
    sid = doc['stages'][-1]['id']
    real = R.site_changes
    rc, rep, doc2 = env(keep_sites=keep, free_stage=[sid])                                    # clean re-seat: passes
    assert rep['partial_freeze']['site_changed_outside'] == 0 and rep['partial_freeze']['new_stages'] == 0
    for key in ('site_changed_outside', 'new_stages'):
        monkeypatch.setattr(R, 'site_changes', lambda *a, _k=key, **k: dict(real(*a, **k), **{_k: 1}))
        with pytest.raises(R.ResolveError, match='touched stages outside the freed set'):
            env(keep_sites=keep, free_stage=[sid])


def test_reach_flag_reaches_the_tree_and_the_verification_and_cannot_relax(env, monkeypatch):
    seen = []
    orig = R.Tree.__init__
    monkeypatch.setattr(R.Tree, '__init__', lambda self, *a, **k: (seen.append(k.get('reach')), orig(self, *a, **k))[1])
    env()
    env(reach=295.0, out=str(env.tmp / 'o2'))
    assert seen == [R.REACH, 295.0]
    for bad in (406.0, -1.0, 0.0):
        with pytest.raises(R.ResolveError, match='--reach'):
            env(reach=bad, out=str(env.tmp / 'o3'))


def test_the_verification_uses_the_given_reach(env, monkeypatch):
    orig = R.verify

    def seen(*a, **k):
        ver, n, got = orig(*a, **k)
        return dict(ver, max_start_hop_um=300.5), n, got            # a final walk that finds a 300.5 um hop
    monkeypatch.setattr(R, 'verify', seen)
    rc, rep, doc = env(reach=405.0, out=str(env.tmp / 'o_405'))        # within 405: passes
    assert rc == 0
    with pytest.raises(R.ResolveError, match='verification failed'):
        env(reach=300.0, out=str(env.tmp / 'o_300'))                   # over 300: the run fails (it was `> REACH`, the registered 405, before)


# --- real START cells on bay maps: the clock bay of a stage (PR-REVIEW-4 on the clock-bay PR) ------------------------------------
def test_legacy_manifest_has_no_clock_bay_key(env):
    """guard: clock_bay_um is written only when set, so a legacy solve stays byte-identical to the one before the clock bays"""
    rc, rep, doc = env(cell_model='legacy')
    assert rc == 0 and all('clock_bay_um' not in s for s in doc['stages'])


def test_seat_clock_bays_refuses_a_manifest_that_is_not_legacy_or_a_run_that_is_not_real(env):
    """guard: --seat-clock-bays needs a LEGACY kept manifest and --cell-model real"""
    f = _keep(env, env.tmp, 'legacy')
    with pytest.raises(R.ResolveError, match='must be a legacy-model solve and the run --cell-model real'):
        env(cell_model='legacy', keep_sites=str(f), seat_clock_bays=True, out=str(env.tmp / 'o2'))
    g = _keep(env, env.tmp, 'real')
    with pytest.raises(R.ResolveError, match='must be a legacy-model solve and the run --cell-model real'):
        env(cell_model='real', keep_sites=str(g), seat_clock_bays=True, out=str(env.tmp / 'o3'))


def test_the_clock_bay_of_a_kept_stage_is_held_in_every_placer(env, monkeypatch):
    """guards: a stage's clock bay joins the frozen held set of legalise (--keep-sites --free-stage) and the final held set before the
    reset feed: the placers take it together with the flops"""
    f = _keep(env, env.tmp, 'legacy')
    doc = json.loads(f.read_text())
    clock = [4000.0, 40.0, 4001.62, 40.27]                       # nowhere near any site of the fixture
    doc['stages'][1]['clock_bay_um'] = clock
    f.write_text(json.dumps(doc))
    taken, made = [], []
    real = R.Placer

    class Spy(real):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            self.mine = []
            made.append(self)

        def take(self, r):
            self.mine.append(list(r))
            return super().take(r)
    monkeypatch.setattr(R, 'Placer', Spy)
    free = doc['stages'][0]['id']
    rc, rep, out = env(cell_model='legacy', keep_sites=str(f), free_stage=[free], out=str(env.tmp / 'o4'))
    assert rc == 0
    holders = [p for p in made if clock in p.mine]
    assert made[-1] in holders                                   # the final placer (reset feed) holds it
    assert len(holders) >= 2                                     # and so does a placer of legalise (frozen stage)
