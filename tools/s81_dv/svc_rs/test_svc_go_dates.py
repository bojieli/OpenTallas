import json
import os
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import svc_go_dates as G


def bus(w=24, e=31, wsrc='u_s_3S.u_bs.o_s', torn=False):
    ld = [dict(sink='u_rsv_05.u.u_program', members=[dict(source=wsrc, landed_stages=w)]),
          dict(sink='u_rsv_11.u.u_program', members=[dict(source='u_s_4S.u_lp.u_xr.bo', landed_stages=e)])]
    if torn:
        ld[1]['members'].append(dict(source='u_s_4S.u_lp.u_xr.bo', landed_stages=e + 2))
    return dict(landing=ld)


def check(bg):
    r = G.report(bg)
    p, off = r['paths'], r['send_before_q_pin']
    t = 1000
    arr = G.arrivals(p, {h: t - off[h] for h in off})
    assert arr['W'] == arr['E'] == t
    # mutation: one producer one cycle late must be seen
    bad = G.arrivals(p, {'W': t - off['W'] + 1, 'E': t - off['E']})
    assert bad['W'] != bad['E']
    return r


def test_model():
    r = check(bus())
    assert r['lane_only_w_after_e'] == 7 and r['w_send_after_e'] == 6


def test_without_split():
    assert check(bus(wsrc='u_s_3S.u_lp.u_xr.bo'))['w_send_after_e'] == 7


def test_torn_refused():
    with pytest.raises(ValueError):
        G.report(bus(torn=True))


@pytest.mark.skipif(not os.environ.get('SVC_GO_BUS_GROUPS'), reason='no bind')
def test_bind():
    r = check(json.loads(Path(os.environ['SVC_GO_BUS_GROUPS']).read_text()))
    print(r)
