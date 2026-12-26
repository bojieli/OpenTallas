"""Arrival edges of host frames from the lane ku_s_0N of the bound plan (host_arrivals.py)."""
import copy
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import host_arrivals as A  # noqa: E402
import host_ring_quiet as H  # noqa: E402

N, LAT = 3, 11                              # ku_s_0N: 11 in T29.1, 9 before


def plan(cycles=LAT):
    return dict(latency=dict(lanes=dict(ku_s_0N=dict(cycles=cycles))))


def raw_booking():
    """two dies passed, then the destination; only the edges at the link are stated"""
    link = [dict(adapter_id=a, load_edges=[t, t + 4, t + 40], word_edges=[[t + 100 + 16 * k, t + 104 + 16 * k] for k in range(N)], ks_edge=t + 400)
            for a, t in (('d1', 10000), ('d2', 20000), (A.DESTINATION, 5000))]
    return dict(transit_route=[dict(adapter_id=a) for a in ('d1', 'd2')], host_link=link, hbc_book={}, ks_slots=dict(transit=[{}, {}]),
                host_slots=[dict(transit=[{}, {}]) for _ in range(N)])


def files(tmp_path, cycles=LAT):
    (tmp_path / 'plan.json').write_text(json.dumps(plan(cycles)))
    sha = hashlib.sha256((tmp_path / 'plan.json').read_bytes()).hexdigest()
    return dict(selected_physical_plan_fingerprint=sha, host_arrival_plan=dict(path='plan.json', sha256=sha))


def test_written_edges_are_link_plus_lane_and_pass(tmp_path):
    raw = raw_booking()
    b = A.write(raw, plan())
    assert raw == raw_booking()                             # the input stays as it is
    assert b['hbc_book'] == dict(boot_header_edge=5011, boot_commit_edge=5051) and b['ks_slots']['receiver_edge'] == 5411
    assert b['host_slots'][2]['receiver_body_capture_edge'] == 5000 + 104 + 32 + 11
    assert b['host_slots'][1]['transit'][1] == dict(receiver_header_edge=20127, transit_body_edge=20131)
    assert b['host_way'][0] == dict(adapter_id='d1', first_frame_edge=10011, last_frame_edge=10411, frames=3 + 2 * N + 1, load_edges=[10011, 10015, 10051])
    assert A.check(files(tmp_path), b, tmp_path) == []
    rows, why = H.dates_at_merge(b, 'd2')                   # what the order check of the ring gets
    assert why == [] and rows[0]['at'] == 20000 + 11 + 3 and rows[-1]['at'] == 20400 + 11 + 3


PLACES = [
    lambda b, d: b['hbc_book'].update(boot_header_edge=b['hbc_book']['boot_header_edge'] + d),
    lambda b, d: b['hbc_book'].update(boot_commit_edge=b['hbc_book']['boot_commit_edge'] + d),
    lambda b, d: b['ks_slots'].update(receiver_edge=b['ks_slots']['receiver_edge'] + d),
    lambda b, d: b['ks_slots']['transit'][1].update(receiver_header_edge=b['ks_slots']['transit'][1]['receiver_header_edge'] + d),
    *(lambda b, d, k=k: b['host_slots'][1].update({k: b['host_slots'][1][k] + d}) for k in ('receiver_header_edge', 'receiver_body_capture_edge')),
    *(lambda b, d, k=k: b['host_slots'][N - 1]['transit'][0].update({k: b['host_slots'][N - 1]['transit'][0][k] + d}) for k in ('receiver_header_edge', 'transit_body_edge')),
    *(lambda b, d, i=i: b['host_way'][1]['load_edges'].__setitem__(i, b['host_way'][1]['load_edges'][i] + d) for i in range(3))]


@pytest.mark.parametrize('off', [-2, -1, 1])
@pytest.mark.parametrize('place', range(len(PLACES)))
def test_one_edge_off_stops(place, off, tmp_path):
    b = A.write(raw_booking(), plan())
    PLACES[place](b, off)
    with pytest.raises(ValueError, match='HOST_ARRIVAL_DIFFERS'):
        A.check(files(tmp_path), b, tmp_path)


def test_booking_of_the_plan_before_stops(tmp_path):
    """9 clocks instead of 11: every date 2 too early"""
    with pytest.raises(ValueError, match=r'HOST_ARRIVAL_DIFFERS: load header at d1 is booked for 10009, the plan gives 10000 \+ 11'):
        A.check(files(tmp_path), A.write(raw_booking(), plan(9)), tmp_path)


@pytest.mark.parametrize('bad', [{}, dict(latency={}), dict(latency=dict(lanes={})), plan(None), plan(0), plan(11.0)])
def test_plan_without_the_lane_stops(bad, tmp_path):
    with pytest.raises(ValueError, match='HOST_ARRIVAL_LANE'):
        A.write(raw_booking(), bad)
    b = A.write(raw_booking(), plan())
    (tmp_path / 'plan.json').write_text(json.dumps(bad))
    sha = hashlib.sha256((tmp_path / 'plan.json').read_bytes()).hexdigest()
    with pytest.raises(ValueError, match='HOST_ARRIVAL_LANE'):
        A.check(dict(selected_physical_plan_fingerprint=sha, host_arrival_plan=dict(path='plan.json', sha256=sha)), b, tmp_path)


@pytest.mark.parametrize('key', ['ref', 'selected'])
def test_another_plan_stops(key, tmp_path):
    f = files(tmp_path)
    if key == 'ref':
        f['host_arrival_plan']['sha256'] = '0' * 64
    else:
        f['selected_physical_plan_fingerprint'] = '0' * 64
    with pytest.raises(ValueError, match='HOST_ARRIVAL_PLAN'):
        A.check(f, A.write(raw_booking(), plan()), tmp_path)


def test_missing_statements_are_gaps(tmp_path):
    b = A.write(raw_booking(), plan())
    f = files(tmp_path)
    assert A.check({}, b, tmp_path) == [dict(cause='host_arrival_plan_missing')]
    del b['host_link']
    assert A.check(f, b, tmp_path) == [dict(cause='host_arrival_link_dates_missing')]


@pytest.mark.parametrize('change', [
    lambda b: b['host_link'].reverse(), lambda b: b['host_link'].pop(), lambda b: b['host_link'].pop(0), lambda b: b['host_link'][0].pop('ks_edge'),
    lambda b: b['host_link'][1]['word_edges'].pop(), lambda b: b['host_link'][1]['load_edges'].append(1), lambda b: b['host_link'][2].update(ks_edge=-1),
    lambda b: b['host_link'][2]['load_edges'].__setitem__(1, 5005)])
def test_incomplete_link_statement_stops(change):
    b = raw_booking()
    change(b)
    with pytest.raises(ValueError, match='HOST_ARRIVAL_LINK'):
        A.write(b, plan())


def test_unbooked_load_edges_stop(tmp_path):
    b = A.write(raw_booking(), plan())
    del b['host_way'][0]['load_edges']
    with pytest.raises(ValueError, match='HOST_ARRIVAL_DIFFERS'):
        A.check(files(tmp_path), b, tmp_path)
