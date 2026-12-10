"""S81-PLAN-1: plan_halves_bound books the BOUND cross-half lane ages; +-1 / as-built / missing lanes are caught."""
import copy
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pv_so_calendar as C
from pv_so_calendar_h8 import plan_halves_h8


def bind(e_w=20, w_e=20):
    mk = lambda a, b, n: dict(lane=f'attn__{a}__{b}', bound_stages=n, plan_cycles=n, asbuilt_stages=[26, 26])
    return dict(die='toy', buses=[mk('svc_11', 'svc_5', e_w), mk('svc_5', 'svc_11', w_e)])


def run(b):
    return C.plan_halves_bound(b, 'svc_11', 'svc_5', 18, 18, 100, 100, 50, 0)


def test_bound_ages_and_shift():
    r = run(bind())
    assert r['route_age'] == dict(E_E=18, W_W=18, E_W=20, W_E=20)
    for d in (1, -1):
        r2 = run(bind(e_w=20 + d))
        assert r2['route_age']['E_W'] == 20 + d and r2 != r


def test_fail_closed():
    b = bind()
    b['buses'][0]['plan_cycles'] = 26          # bind disagrees with the plan
    with pytest.raises(ValueError):
        run(b)
    b = bind()
    b['buses'].pop()
    with pytest.raises(ValueError):
        run(b)



def test_h8_generated_edges_include_the_private_q_decoder_register():
    ages = dict(E_E=0, E_W=20, W_E=21, W_W=0)
    r = plan_halves_h8([30, 730], [30, 730], ages, 0, 8)

    # Native east and west role harness edges relative to CFG capture.
    assert (r["launch_pin_edge"], r["first_generated_q"], r["last_generated_q"]) == (1392, 1395, 2478)
    assert not r["calendar_qualified"]


def test_h8_exact_entry_windows_preserve_departure_phase():
    route_ages = {"E_E": 18, "E_W": 24, "W_E": 25, "W_W": 18}
    dates = plan_halves_h8([4073, 5796], [4073, 5796], route_ages, 1888, 1900,
                          align_entry_arrivals=False, departure_step=2)

    assert dates["extra_padding"] == dict.fromkeys(route_ages, 0)
    assert dates["entry_E"] == dict(local_first=2203, peer_first=2538, local_first1=3926, peer_first1=4261)
    assert dates["entry_W"] == dict(local_first=2531, peer_first=2209, local_first1=4254, peer_first1=3932)
    assert [p["extra_source_edges"] for p in dates["passes"]] == [dict(E=0, W=328), dict(E=0, W=328)]
    assert dates["passes"][1]["arrival_by_entry"] == {"E": {"E": 5814, "W": 5820}, "W": {"E": 6149, "W": 6142}}
    assert dates["launch_pin_edge"] == 6470
