"""kv_boot_v36: the wait (DQ) of the V ports follows the bound of the built hardware; n30 lanes have no pads to take the rest."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_boot_v36 as B  # noqa: E402

N30 = dict(OT_KV_BOOT_WIDE="1", OT_KV_VPORT_DQ="104")
PORTS = [f"vport_{s}_{i}" for s in B.STACKS for i in range(4)]
LANES = {p: 84 + n for n, p in enumerate(PORTS)}


def ages(**kw):
    return dict(vport={p: dict(WP=kw.get(p, n), DQ=5 * i, W=207 - 5 * i, RT=133, sides=[124, 124]) for i, (p, n) in enumerate(LANES.items())})


def test_older_die_pads_above_15():
    assert B.vport_pads(dict(a=44, b=15, c=0), {}) == (15, dict(a=29, b=0, c=0))


def test_n30_takes_the_whole_wait_without_pads():
    assert B.vport_pads(dict(a=100, b=104), N30) == (104, dict(a=0, b=0))


@pytest.mark.parametrize("dq,env", [(105, N30), (44, dict(OT_KV_BOOT_WIDE="1")), (44, dict(N30, OT_KV_VPORT_DQ="15"))])
def test_n30_wait_above_the_bound_stops(dq, env):
    with pytest.raises(ValueError, match=rf"1 ports need more .* \(vport_x {dq}\)"):
        B.vport_pads(dict(vport_x=dq, b=3), env)


def test_ages_are_the_landed_lanes():
    B.check_vport(ages(), LANES, N30)
    B.check_vport(ages(vport_WS_0=999), LANES, {})                      # older definitions: pads allowed


@pytest.mark.parametrize("a,landed,text", [(ages(vport_ES_2=LANES["vport_ES_2"] + 29), LANES, "1 ports are not the landed"),
                                           (ages(), None, "--groups"), (ages(), {}, "0 ports"), (dict(vport={}), LANES, "16 ports")])
def test_other_ages_stop(a, landed, text):
    with pytest.raises(ValueError, match=text):
        B.check_vport(a, landed, N30)


def test_waits_cut_at_15_stop():
    a = ages()
    for v in a["vport"].values():
        v["DQ"] = min(15, v["DQ"])
    with pytest.raises(ValueError, match="not aligned, DQ . W . RT from 280"):
        B.check_vport(a, LANES, N30)


@pytest.mark.parametrize("sides", [[125, 124], [123, 124], [124, None], None])
def test_unequal_halves_stop(sides):
    """one RT serves both halves; DQ + W + RT stays equal here, so only the comparison of the halves can stop it"""
    a = ages()
    v = a["vport"]["vport_EN_0"]
    v["sides"] = sides
    if sides and sides[1] and max(sides) == 125:
        v.update(RT=134, W=v["W"] - 1)
    with pytest.raises(ValueError, match="two halves of 1 ports .*vport_EN_0"):
        B.check_vport(a, LANES, N30)


@pytest.mark.parametrize("port,text", [(PORTS[9], "from 339"), (None, "smallest DQ 1 ")])
def test_one_wrong_wait_stops(port, text):
    a = ages()
    for p in [port] if port else PORTS:
        a["vport"][p]["DQ"] += -1 if port else 1
    with pytest.raises(ValueError, match=text):
        B.check_vport(a, LANES, N30)


def test_lanes_come_from_the_table(tmp_path):
    land = [dict(sink=p, members=[dict(sink_port=q, sink_bits=[[0, 0]], source=f"pvw_{int(p[7] == 'N')}__u_ctl.req_" + q[3:], asbuilt_stages=1,
                                       landed_stages=n, lane="L1") for q in ("pr_t", "pr_valid")]) for p, n in LANES.items()]
    f = tmp_path / "bus_groups.json"
    f.write_text(json.dumps(dict(landing=land)))
    assert B.vport_lanes(f) == LANES


def test_compile_checks_before_anything_is_built(monkeypatch, tmp_path):
    f = tmp_path / "ages.json"
    f.write_text(json.dumps(dict(ages(vport_WS_1=1), qk=dict(k_rt_budget=31))))
    for k, v in dict(N30, OT_KV_K_RT="31").items():
        monkeypatch.setenv(k, v)
    monkeypatch.setattr(B, "vport_lanes", lambda g: LANES)
    a = type("A", (), dict(ages=f, groups=tmp_path, mu=None, qk=None, rs="x"))()
    with pytest.raises(ValueError, match="V port wait: request ages of 1 ports"):
        B.compile_(a)
