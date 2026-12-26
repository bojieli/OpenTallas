"""budgets.intra_bit_stages: total depth per bit range of one kept intra-partition pipe.  The rows are the KV attention fans."""
import copy
import sys
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind  # noqa: E402

B = bind.Binder
LANES = dict(L2031=44, L2032=44, L2033=38, L2034=39, L2035=20, L2036=19, L2040=20, L2041=12)
# slices 0/1 are read by s_qpop west (L2040), 2/3 by s_qpop east (L2041 + 7 landing cycles); two of them then cross to the other hub
W01, E23 = [["L2040"], 0], [["L2041"], 7]
IN_W = [W01, W01, [["L2041", "L2033"], 7], [["L2041", "L2034"], 7], [["L2036"], 0]]
IN_E = [[["L2040", "L2031"], 0], [["L2040", "L2032"], 0], E23, E23, [["L2035"], 0]]


def fan(n, sink, native, d, arrive, total):
    return {"src": rf"g_fan\[{n}\]\.u_fan$", "port": "^aq$", "sink": f"^astk_{sink}", "native": native, "width": 540,
            "bits": [[128 * i, 128 * i + (27 if i == 4 else 127), x] for i, x in enumerate(d)], "arrive": arrive, "total": total}


WS = fan(0, "WS", 81, (80, 80, 43, 42, 81), IN_W, 100)
FANS = [WS, fan(1, "WN", 20, (46, 46, 9, 8, 47), IN_W, 66), fan(2, "ES", 75, (31, 31, 76, 76, 75), IN_E, 95), fan(3, "EN", 15, (6, 6, 51, 51, 50), IN_E, 70)]


def run(rule=WS, native=81, bits=range(540), sink="astk_WS.u_ctl", rules=None, lanes=LANES, typ="kv3_hub_Wo", n=0):
    """the real _src_desc on every bit of the fan's aq; -> (depth per bit, errors, registers to emit)"""
    b = NS(plan=dict(partitions=[dict(name="hub_Wo", type="kv3_hub_Wo")], budgets=dict(intra_bit_stages={typ: rules or [rule]}) if rule else {},
                     latency=dict(lanes={k: dict(cycles=v) for k, v in lanes.items()})),
           F=NS(cells=[NS(path=f"seq.g_fan[{n}].u_fan"), NS(path=sink)]), cpart={0: "hub_Wo", 1: "hub_Wo"}, errors=[], warns=[],
           intra_dly=defaultdict(set), intra_bit_hit={})
    b._intra_extra_stages = lambda *a: B._intra_extra_stages(b, *a)
    b._intra_bit_stages = lambda *a: B._intra_bit_stages(b, *a)
    cnt = defaultdict(int)
    got = {i: B._src_desc(b, "hub_Wo", ("pin", 0, "aq", i, native), cnt, 1, "aq", i)[4] for i in bits}
    B.intra_bit_audit(b)
    return got, b.errors, b.intra_dly["hub_Wo"]


def ch(**kw):
    return {**copy.deepcopy(WS), **kw}


def test_no_rule_keeps_the_netlist_depth():
    got, err, dly = run(rule=None)
    assert set(got.values()) == {81} and not err and dly == {(0, "aq", 81)}


def test_each_slice_gets_its_own_depth():
    got, err, dly = run()
    assert not err
    assert [got[i] for i in (0, 255, 256, 383, 384, 511, 512, 539)] == [80, 80, 43, 43, 42, 42, 81, 81]
    assert {x[2] for x in dly} == {80, 43, 42, 81}


@pytest.mark.parametrize("n", range(4))
def test_all_four_fans_and_each_single_change(n):
    r = FANS[n]
    kw = dict(native=r["native"], sink=r["sink"][1:] + ".u_ctl", n=n)
    assert not run(r, **kw)[1]
    for i in range(5):                                                  # one delay off by one
        bad = copy.deepcopy(r)
        bad["bits"][i][2] += 1
        assert sum("the rule needs" in e for e in run(bad, **kw)[1]) == 1
    for lane in sorted({x for ids, _m in r["arrive"] for x in ids}):    # one lane of the plan off by one
        assert any("the rule needs" in e for e in run(r, lanes={**LANES, lane: LANES[lane] + 1}, **kw)[1]), lane


@pytest.mark.parametrize("kw, text", [
    (dict(rule=ch(bits=[[0, 126, 80]] + WS["bits"][1:])), "gap or overlap"),
    (dict(rule=ch(bits=[[0, 128, 80]] + WS["bits"][1:])), "gap or overlap"),
    (dict(rule=ch(width=541)), "the width is 541"),
    (dict(rule=ch(arrive=WS["arrive"][:4])), "5 bit ranges but 4 arrivals"),
    (dict(lanes={k: v for k, v in LANES.items() if k != "L2033"}), "['L2033'] are not in the plan"),
    (dict(typ="kv3_hub_Wo__r0123"), "no partition of the plan has this type"),
    (dict(native=80), "the netlist has 80 stages, the rule expects 81"),
    (dict(sink="astk_WN.u_ctl"), "0 buses match"),
    (dict(bits=range(539)), "539 of 540 bits"),
    (dict(rules=[WS, WS]), "more than one rule matches"),
])
def test_each_mistake_stops_the_bind(kw, text):
    _got, err, _dly = run(**kw)
    assert any(text in e for e in err), err[:3]


def test_schema():
    jsonschema = pytest.importorskip("jsonschema")
    import schema as S
    s = S.SCHEMA["properties"]["budgets"]["properties"]["intra_bit_stages"]
    bad = lambda r: list(jsonschema.Draft202012Validator(s).iter_errors({"kv3_hub_Wo": [r]}))
    assert not bad(WS)
    assert all(bad({k: v for k, v in WS.items() if k != x}) for x in ("native", "arrive", "total")) and bad(ch(bits=[[0, 539]])) and bad(ch(depth=3))
