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


def low(d, age, op='eng.hbm_read'):
    return E.lower(None, dict(op=op), dict(bound_eng=dict(return_age=age, bind=str(d))))


def test_round_trip_counts_every_hop(tmp_path):
    assert E.round_trip(bind(tmp_path)) == dict(lanes=480, tap_stages=90, service=375, total=945)
    assert E.round_trip(bind(tmp_path, unit__svc_4__svc_2=50))['total'] == 965
    assert E.round_trip(bind(tmp_path, attn__svc_4__svc_6=41))['total'] == 956      # a second lane of the hop: the longer one


@pytest.mark.parametrize('op', ['eng.lead_flit', 'eng.hash', 'eng.hbm_read'])
def test_lookup_must_wait_for_the_round_trip(tmp_path, op):
    r = low(bind(tmp_path), 945, op)
    assert r['status'] == 'PARTIAL' and r['events']
    for age in (640, 944):
        r = low(tmp_path, age, op)
        assert r['status'] == 'GAP' and not r['events'] and f'take up to 945 edges' in r['gap']['missing'] and f'waits {age}' in r['gap']['missing']


def test_unknown_round_trip_is_a_gap(tmp_path):
    r = low(bind(tmp_path, unit__svc_4__svc_2=None), 4096)
    assert r['status'] == 'GAP' and 'no lane svc_4 -> svc_2' in r['gap']['missing'] and not r['events']
    assert low(bind(tmp_path, unit__svc_4__svc_2='30'), 4096)['status'] == 'GAP'
    assert low(tmp_path / 'nix', 4096)['status'] == 'GAP'
    assert E.lower(None, dict(op='eng.hash'), dict(bound_eng=dict(return_age=4096)))['status'] == 'GAP'
    assert E.lower(None, dict(op='eng.hash'), {})['status'] == 'PARTIAL'            # no bind: planning only
