"""S81-PLAN-1 11-10: Engram RETURN_AGE comes from the bound RTL (main constant 1536, candidate eng partition 640)."""
import sys
from pathlib import Path
import pytest
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import lower_eng as E  # noqa: E402

INST = '''module s81p_eng__t1(input clk);
    dsdv_eng_rr_e #(.HXL(0), .PCBASE(30'b0), .RETURN_AGE({ra}), .XQ_MUT(0)) u_u_e (
        .clk(clk));
endmodule
'''


def rtl(tmp, *ages, name='s81p_eng__t1.sv'):
    d = tmp / 'rtl'; d.mkdir(exist_ok=True)
    (d / name).write_text(''.join(INST.format(ra=a) for a in ages))
    return d


def test_bound_age_read(tmp_path):
    d = rtl(tmp_path, 640)
    assert E.bound_return_age(d)[0] == 640
    lat = E.lat_for(dict(bound_eng=dict(return_age=640)))
    assert lat['return_age'] == 640 and lat['first_fragment'] == 684 and lat['ii'] == 704


def test_programme_mismatch_fails(tmp_path):
    d = rtl(tmp_path, 640)
    E.check_programme(dict(latency=E.latency(640)), d)
    with pytest.raises(ValueError, match='differs'):
        E.check_programme(dict(latency=E.latency(1536)), d)        # main's constant on the candidate bind
    with pytest.raises(ValueError, match='differs'):
        E.check_programme(dict(latency=E.latency(641)), d)         # +1


def test_refusals(tmp_path):
    with pytest.raises(ValueError, match='no dsdv_eng_rr'):
        E.bound_return_age(tmp_path)
    d = rtl(tmp_path, 640, 1536)
    with pytest.raises(ValueError, match='disagree'):
        E.bound_return_age(d)
    (d / 's81p_eng__t1.sv').write_text("module m; dsdv_eng_rr_e #(.HXL(0)) u (.clk(c)); endmodule\n")
    with pytest.raises(ValueError, match='no explicit RETURN_AGE'):
        E.bound_return_age(d)


def test_env_bind(tmp_path, monkeypatch):
    rtl(tmp_path, 640)
    monkeypatch.setenv('OT_BOUND_DATA', str(tmp_path))
    assert E.lat_for()['return_age'] == 640
    monkeypatch.delenv('OT_BOUND_DATA')
    assert E.lat_for()['return_age'] == E.RETURN_AGE == 1536


def bind(d, step=30, **drop):
    """bind_latency.json with every chain hop at `step` edges; drop: lane=None removes it, lane=n sets it"""
    import json
    lanes = {'unit__eng__svc_14': step, 'unit__svc_14__eng': step}
    for i in range(0, 14, 2):
        lanes[f'idx__svc_{i}__svc_{i + 2}'] = lanes[f'unit__svc_{i + 2}__svc_{i}'] = step
    lanes.update(drop)
    (d / 'bind_latency.json').write_text(json.dumps(dict(buses=[dict(lane=k, bound_stages=v) for k, v in lanes.items() if v is not None])))
    return d


LIB = 'cores/e/e_tt.lib'


def core(d, age, hwait=12, **kw):
    """plan with one engine core and the table of waits built into the cores"""
    import hashlib
    import json
    (d / 'cores/e').mkdir(parents=True, exist_ok=True)
    (d / LIB).write_text('library')
    e = dict(module='dsdv_eng_rr_e', lib=LIB, lib_sha256=hashlib.sha256(b'library').hexdigest(), return_age=age, hash_wait=hwait, db_sha12='0123456789ab')
    e.update(kw)
    (d / 'waits.json').write_text(json.dumps(dict(cores=[{k: v for k, v in e.items() if v is not None}])))
    (d / 'plan.json').write_text(json.dumps(dict(partition_types=dict(eng__t1=dict(hard_cores=[dict(module='dsdv_eng_rr_e', lib=LIB)]), x={}))))
    return d


def low(d, age, op='eng.hbm_read'):
    return E.lower(None, dict(op=op), dict(bound_eng=dict(return_age=age, bind=str(d), plan=str(d / 'plan.json'), root=str(d),
                                                          core_waits=str(d / 'waits.json'))))


def gap(r):
    assert r['status'] == 'GAP' and not r['events']
    return r['gap']['missing']


def test_round_trip_counts_every_hop(tmp_path):
    assert E.round_trip(bind(tmp_path)) == dict(lanes=480, tap_stages=90, service=401, total=971)
    assert E.round_trip(bind(tmp_path), 20)['total'] == 975
    assert E.round_trip(bind(tmp_path, unit__svc_4__svc_2=50))['total'] == 991
    assert E.round_trip(bind(tmp_path, attn__svc_4__svc_6=41))['total'] == 982      # a second lane of the hop: the longer one


@pytest.mark.parametrize('op', ['eng.lead_flit', 'eng.hash', 'eng.hbm_read'])
def test_core_must_wait_for_the_round_trip(tmp_path, op):
    r = low(core(bind(tmp_path), 971), 971, op)
    assert r['status'] == 'PARTIAL' and r['events']
    for age in (640, 970):
        g = gap(low(core(tmp_path, age), age, op))
        assert 'take up to 971 edges' in g and f'finished core waits {age}' in g
    assert 'take up to 975' in gap(low(core(tmp_path, 971, 20), 971, op))               # hash wait of the same record


def test_core_record_wins_over_the_bound_source(tmp_path):
    """the counted core of 8 November waits 640 while the source says 1536"""
    g = gap(low(core(bind(tmp_path), 640), 1536))
    assert 'bound source waits 1536' in g and g.endswith(LIB + ' 640')


def test_unknown_core_is_a_gap(tmp_path):
    bind(tmp_path)
    for kw in (dict(lib='other.lib'), dict(return_age=None), dict(hash_wait=None), dict(return_age='4096')):
        assert 'no record of the waits' in gap(low(core(tmp_path, 4096, **kw), 4096))
    assert 'not the recorded one' in gap(low(core(tmp_path, 4096, lib_sha256='0'), 4096))
    core(tmp_path, 4096)
    (tmp_path / LIB).unlink()
    assert 'timing view of engine core' in gap(low(tmp_path, 4096))                     # no file, no comparison
    core(tmp_path, 4096)
    (tmp_path / 'waits.json').unlink()
    assert 'waits.json' in gap(low(tmp_path, 4096))
    core(tmp_path, 4096)
    (tmp_path / 'plan.json').write_text('{"partition_types": {}}')
    assert 'names 0 timing views' in gap(low(tmp_path, 4096))


def test_unknown_round_trip_is_a_gap(tmp_path):
    core(tmp_path, 4096)
    assert 'no lane svc_4 -> svc_2' in gap(low(bind(tmp_path, unit__svc_4__svc_2=None), 4096))
    assert 'no bound_stages' in gap(low(bind(tmp_path, unit__svc_4__svc_2='30'), 4096))
    assert E.lower(None, dict(op='eng.hash'), dict(bound_eng=dict(return_age=4096)))['status'] == 'GAP'
    assert E.lower(None, dict(op='eng.hash'), {})['status'] == 'PARTIAL'            # no bind: planning only


COUNTED = 'physical/die_plan/s81/cores/views/engrr_vJ_eco1_1108/dsdv_eng_rr_e/dsdv_eng_rr_e_tt.lib'


def counted(d):
    """plan with the counted core, and the real table; the view is not in the repository, so a STAND-IN file and its sha256 take its place"""
    import hashlib
    import json
    from pathlib import Path
    table = json.loads((Path(__file__).resolve().parents[3] / E.CORE_WAITS).read_text())
    e, = [c for c in table['cores'] if c['db_sha12'] == 'e2eb598de76e']
    assert e['lib'] == COUNTED
    e['lib_sha256'] = hashlib.sha256(b'stand-in').hexdigest()
    (d / 'views' / COUNTED).parent.mkdir(parents=True)
    (d / 'views' / COUNTED).write_text('stand-in')
    (d / 'table.json').write_text(json.dumps(table))
    return dict(partition_types=dict(eng__t1=dict(hard_cores=[dict(module='dsdv_eng_rr_e', lib=COUNTED)])))


def test_the_view_can_lie_in_a_build_tree(tmp_path, monkeypatch):
    plan = counted(tmp_path)
    monkeypatch.delenv('OT_S81_VIEW_ROOT', raising=False)
    with pytest.raises(ValueError, match='e2eb598de76e, recorded wait 640. is neither in'):       # no file: refused, not skipped
        E.core_wait(plan, tmp_path, tmp_path / 'table.json')
    monkeypatch.setenv('OT_S81_VIEW_ROOT', str(tmp_path / 'views'))
    r = E.core_wait(plan, tmp_path, tmp_path / 'table.json')
    assert (r['return_age'], r['hash_wait'], r['db_sha12']) == (640, 12, 'e2eb598de76e')
    (tmp_path / 'views' / COUNTED).write_text('other')
    with pytest.raises(ValueError, match='not the recorded one'):
        E.core_wait(plan, tmp_path, tmp_path / 'table.json')


@pytest.mark.parametrize('sha', [None, '', '903c96ed1d2', 'not a sha256', 7])
def test_a_core_without_a_finished_database_is_a_gap(tmp_path, sha):
    bind(tmp_path)
    assert low(core(tmp_path, 4096, 16), 4096)['status'] == 'PARTIAL'
    assert 'names no finished database' in gap(low(core(tmp_path, 4096, 16, db_sha12=sha), 4096))


def test_the_counted_core_has_640_in_the_real_table(tmp_path):
    """e2eb598de76e bound under a source with the new default 4096: the core's own 640 counts, and it is too short for any die"""
    plan = counted(tmp_path)
    ctx = lambda age: dict(bound_eng=dict(return_age=age, bind=str(bind(tmp_path)), plan=plan, root=str(tmp_path / 'views'), core_waits=str(tmp_path / 'table.json')))
    assert 'bound source waits 4096' in gap(E.lower(None, dict(op='eng.hbm_read'), ctx(4096)))
    assert 'finished core waits 640' in gap(E.lower(None, dict(op='eng.hbm_read'), ctx(640)))
