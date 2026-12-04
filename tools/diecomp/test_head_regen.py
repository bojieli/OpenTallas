"""HEAD lag consumer (head_regen.py): empty lag byte-identical, lagged regeneration, refusals, mutation table.
The latency writer (tools/die_plan/gen.py latency, which needs the full die plan) is replaced by a writer from the
reduced plan fixture; the real writer was run on the live plan by the lane (consumer_head_lag.steps.md)."""
import copy
import gzip
import json
import re
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import head_regen as R  # noqa: E402
import head_regen_mutations as MU  # noqa: E402
import head_sched_authority as H  # noqa: E402

AUTH = ROOT / R.AUTH


def reduced(name):
    return json.loads(gzip.decompress((HERE / 'testdata' / ('head_%s_reduced.json.gz' % name)).read_bytes()))


def fake_gen_latency(argv, check=True):
    plan, out = json.loads(Path(argv[argv.index('latency') + 1]).read_text()), Path(argv[argv.index('--out') + 1])
    lat = json.loads((ROOT / R.LAT / 's81_head_latency.json').read_text())
    pkg = (ROOT / R.LAT / 's81_head_lat_pkg.sv').read_text()
    for lid, v in plan['latency']['lanes'].items():
        lat['lanes'][lid]['cycles'] = v['cycles']
        pkg = re.sub(r'(localparam int %s = )\d+;' % v['param'], r'\g<1>%d;' % v['cycles'], pkg)
    (out / 's81_head_latency.json').write_text(json.dumps(lat))
    (out / 's81_head_lat_pkg.sv').write_text(pkg)


@pytest.fixture
def stub(monkeypatch):
    monkeypatch.setattr(H, 'subprocess', types.SimpleNamespace(run=fake_gen_latency))


def lag_file(tmp, *rows, rate=1, scope=None):
    es = [dict(type=t, scope=scope or 'lane:%s:%s' % (t, b), delta_cycles=d, rate=rate, access_cycles=1,
               request='%s/0/r%03d' % (t, i), generator_args=[]) for i, (t, b, d) in enumerate(rows)]
    p = tmp / 'lag.json'
    p.write_text(json.dumps(dict(schema='autoloop.lag.v1', die='HEAD', plan='w14a', entries=es)))
    return p


def plan_files(tmp, add=None, name='w14a'):
    raw = reduced(name)
    for lid, d in (add or {}).items():
        raw['latency']['lanes'][lid]['cycles'] += d
    p, s = tmp / 'source_plan.json', tmp / 'source_sidecar.json'
    p.write_text(json.dumps(raw))
    s.write_text(json.dumps(dict(count_aligned=dict(period_ps=raw['die']['period_ps']))))
    return p, s


SPINE = {'sp_x%d' % i: 1 for i in range(5)}


def run(tmp, lag, plan=None, extra=()):
    return R.main(['regen', '--lag', str(lag), '--out', str(tmp / 'out')] + (['--plan', str(plan)] if plan else []) + list(extra))


@pytest.mark.parametrize('kind', ['absent', 'empty', 'zero', 'latch'])
def test_no_lag_is_byte_identical(tmp_path, kind):
    lag = {'absent': tmp_path / 'none.json', 'empty': lag_file(tmp_path)}.get(kind)
    if kind == 'zero':
        lag = lag_file(tmp_path, ('hd_spn', 'x_i', 0))
    if kind == 'latch':
        lag = lag_file(tmp_path, ('hd_spn', 'x_i', 0), scope='latch:hd_spn')
    assert run(tmp_path, lag) == 0
    for rel in R.OUTPUTS:
        assert (tmp_path / 'out' / rel).read_bytes() == (ROOT / rel).read_bytes(), rel
    rec = json.loads((tmp_path / 'out/head_constants.json').read_text())
    assert rec['changed_outputs'] == [] and set(rec['checks'].values()) == {'PASS'}


def test_reduced_plan_reproduces_the_committed_authority():
    raw = reduced('w14a')
    a = json.loads(AUTH.read_text())
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p, s = plan_files(Path(d))
        new = H.derive(p, s, a['plan']['event'])
    assert {k for k in a if a[k] != new[k]} == {'plan'} and raw['x_reduced_from_sha256'] == a['plan']['plan_sha256']


def test_east_split_authority_finds_the_moved_hub(tmp_path):
    p, s = plan_files(tmp_path, name='split855')
    a = H.derive(p, s, 'split')
    assert a['lep_stage_tuple'] == json.loads(AUTH.read_text())['lep_stage_tuple']


def test_spine_lag_moves_the_die_model(tmp_path, stub):
    p, _ = plan_files(tmp_path, SPINE)
    assert run(tmp_path, lag_file(tmp_path, ('hd_spn', 'x_i', 1)), p) == 0
    old = json.loads((ROOT / R.DIE_JSON).read_text())['latency']
    new = json.loads((tmp_path / 'out' / R.DIE_JSON).read_text())['latency']
    assert new['rows']['x_fill_and_return'] == old['rows']['x_fill_and_return'] + 5
    assert new['total'] == old['total'] + 5 and new['calendar_head_window'] == old['calendar_head_window']
    assert {k for k in old['rows'] if old['rows'][k] != new['rows'][k]} == {'x_fill_and_return'}
    rec = json.loads((tmp_path / 'out/head_constants.json').read_text())
    assert sorted(rec['moved_lanes']) == sorted(SPINE)
    assert rec['constants']['calendar_window']['margin_cycles'] == 1072 - 5


def test_loop_lag_moves_the_lep_die_tuple(tmp_path, stub):
    p, s = plan_files(tmp_path, {'L2': 1})
    assert run(tmp_path, lag_file(tmp_path, ('hd_lep0N_w', 'i_h2r1_p', 1)), p) == 0
    new = json.loads((tmp_path / 'out' / R.LOOPS).read_text())
    assert new['die_effective']['KRX'] == [0, 7, 6, 2] and new['die_effective']['TXI'] == [2, 5, 4, 2]
    assert new['kcred']['need'] == 25 and new['kcred']['value'] == 28
    assert R.main(['check', '--dir', str(tmp_path / 'out'), '--plan', str(p), '--sidecar', str(s)]) == 0
    # the same die against the committed (not regenerated) copies fails
    assert R.main(['check', '--plan', str(p), '--sidecar', str(s)]) == 1


def test_existing_authority_check_fails_without_regeneration(tmp_path):
    p, s = plan_files(tmp_path, {'L2': 1})
    assert H.check(types.SimpleNamespace(plan=p, sidecar=s)) == 1


def test_lag_larger_than_the_slack_fails(tmp_path, stub, capsys):
    p, _ = plan_files(tmp_path, {k: 300 for k in SPINE})
    assert run(tmp_path, lag_file(tmp_path, ('hd_spn', 'x_i', 300)), p) == 1
    assert 'calendar slack -428 cycles' in capsys.readouterr().out


@pytest.mark.parametrize('case', ['not-rebound', 'no-plan', 'rate', 'scope', 'period'])
def test_refusals(tmp_path, stub, case, capsys):
    p, _ = plan_files(tmp_path, {} if case == 'not-rebound' else SPINE)
    lag = lag_file(tmp_path, ('hd_spn', 'x_i', 1), rate=2 if case == 'rate' else 1,
                   scope='frame:x:station:y' if case == 'scope' else None)
    if case == 'period':
        raw = json.loads(p.read_text())
        raw['die']['period_ps'] = 839
        p.write_text(json.dumps(raw))
    assert run(tmp_path, lag, None if case == 'no-plan' else p) == 1
    assert 'HEAD_REGEN REFUSED' in capsys.readouterr().out
    assert not (tmp_path / 'out' / R.AUTH).exists()


UNOBSERVED = {
    ('calendar_window', 'system calendar moved, every copy equally stale'),
    ('lep_stage_tuple', 'history tuple NF15F edited (not live)'),
    ('adder_skew_sk', 'testbench literal SK stale'),
    ('kcred', 'RTL default KCRED=12 edited (every live piece overrides)'),
    ('kcred', 'measured RTT base stale (TX 15 -> 9)'),
    ('bq', 'worse replay stall than the bench point (input stale)'),
    ('die_model', 'xb_ingress source changes (lane into hd_ctl lw_i +5)'),
    ('die_model', 'bundle RTL latency changes, literal stale'),
    ('die_model', 'mtp_seq_token_former RTL changes, literal stale'),
    ('die_model', 'out_hop_issue: ctl->hop die lane +5'),
}


def test_mutation_table():
    rows = MU.run()
    assert [r for r in rows if r[2] != r[3]] == []
    assert {(c, n) for c, n, _, got, _ in rows if got == 'UNOBSERVED'} == UNOBSERVED
    assert {c for c, _, _, got, _ in rows if got == 'FAIL'} == {n for n, _ in R.CHECKS}


# ---------------------------------------------------------------- per-lane scope: the nine count-align crossings (+1)
LOCK = HERE / 'testdata/head_plus1_nine.lock.json'
WANT = HERE / 'testdata/head_plus1_calendar.json'
NINE = {'host_rx': 1, 'host_tx': 1, 'm0S_rx': 1, 'm0S_tx': 1, 'm7S_rx': 2, 'm7S_tx': 1, 'sp_b5': 1, 'sp_x3': 1}


def calendar_of(out):
    lat = json.loads((out / R.DIE_JSON).read_text())['latency']
    return dict(window=lat['calendar_head_window'], total=lat['total'], slack=lat['calendar_head_window'] - lat['total'],
                vs_calendar=lat['vs_calendar'], rows=lat['rows'])


def test_lock_through_the_public_command_reproduces_calign(tmp_path, stub):
    p, _ = plan_files(tmp_path, NINE)
    assert run(tmp_path, LOCK, p) == 0
    want = json.loads(WANT.read_text())
    assert calendar_of(tmp_path / 'out') == want['p9']
    rec = json.loads((tmp_path / 'out/head_constants.json').read_text())
    assert {k: v['after'] - v['before'] for k, v in rec['moved_lanes'].items()} == NINE
    assert rec['checks'] == want['checks']


def test_bus_scope_over_selects_on_the_shared_buses(tmp_path, stub, capsys):
    p, _ = plan_files(tmp_path, NINE)
    assert run(tmp_path, lag_file(tmp_path, ('hd_mesh', 'm_tx_i', 1)), p) == 1          # m7N_tx did not move
    assert 'm7N_tx' in capsys.readouterr().out


@pytest.mark.parametrize('lane,sibling,calendar_differs', [
    ('m0S_tx', 'm7N_tx', False), ('m7S_tx', 'm7N_tx', True), ('sp_b5', 'sp_b4', False), ('sp_x3', 'sp_x4', False)])
def test_plus_one_on_a_sibling_lane_is_observed(tmp_path, stub, lane, sibling, calendar_differs):
    moved = dict(NINE)
    moved[sibling] = moved.get(sibling, 0) + moved.pop(lane)
    p, _ = plan_files(tmp_path, moved)
    assert run(tmp_path, LOCK, p) == 1                      # the lock names `lane`, the die moved its sibling: refused
    lock = json.loads(LOCK.read_text())
    lock.pop('lag_delta_per_lane')
    for e in lock['entries'].values():
        if e['lane'] == lane:
            e['lane'] = sibling
    f = tmp_path / 'sib.lock.json'
    f.write_text(json.dumps(lock))
    assert run(tmp_path, f, p) == 0
    out = tmp_path / 'out'
    assert (out / R.LAT / 's81_head_latency.json').read_bytes() != (ROOT / R.LAT / 's81_head_latency.json').read_bytes()
    moved_rec = json.loads((out / 'head_constants.json').read_text())['moved_lanes']
    assert sibling in moved_rec and lane not in moved_rec
    # spine siblings lie on the same worst path, so the calendar numbers are physically equal there
    assert (calendar_of(out) != json.loads(WANT.read_text())['p9']) == calendar_differs


def test_lane_not_on_the_bus_is_refused(tmp_path, stub, capsys):
    p, _ = plan_files(tmp_path, {'sp_x3': 1})
    assert run(tmp_path, lag_file(tmp_path, ('hd_mesh', 'm_tx_i', 1), scope='lane:hd_mesh:m_tx_i:sp_x3'), p) == 1
    assert 'does not land on that bus' in capsys.readouterr().out


def test_one_lane_scope_in_an_ordinary_lag_file(tmp_path, stub):
    p, _ = plan_files(tmp_path, {'sp_x3': 1})
    assert run(tmp_path, lag_file(tmp_path, ('hd_spn', 'x_i', 1), scope='lane:hd_spn:x_i:sp_x3'), p) == 0
