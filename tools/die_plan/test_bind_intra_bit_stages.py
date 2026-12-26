"""budgets.intra_bit_stages: total depth per bit range of one kept intra-partition pipe.  The rows are the KV attention fan (WS)."""
import copy
import sys
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind  # noqa: E402

B = bind.Binder
WS = {"src": r"g_fan\[0\]\.u_fan$", "port": "^aq$", "sink": "^astk_WS", "native": 81, "width": 540,
      "bits": [[0, 255, 80], [256, 383, 48], [384, 511, 47], [512, 539, 81]]}


def run(rule=WS, native=81, bits=range(540), sink="astk_WS.u_ctl", rules=None):
    """the real _src_desc on every bit of the fan's aq; -> (depth per bit, errors, registers to emit)"""
    b = NS(plan=dict(partitions=[dict(name="hub_Wo", type="kv3_hub_Wo")], budgets=dict(intra_bit_stages=dict(kv3_hub_Wo=rules or [rule])) if rule else {}),
           F=NS(cells=[NS(path="seq.g_fan[0].u_fan"), NS(path=sink)]), cpart={0: "hub_Wo", 1: "hub_Wo"}, errors=[], warns=[],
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
    assert [got[i] for i in (0, 255, 256, 383, 384, 511, 512, 539)] == [80, 80, 48, 48, 47, 47, 81, 81]
    assert {x[2] for x in dly} == {80, 48, 47, 81}
    arrive = {0: 20, 1: 20, 2: 52, 3: 53, 4: 19}                       # slices 0..3 and the control field at the fan
    assert {arrive[i // 128] + n for i, n in got.items()} == {100}


@pytest.mark.parametrize("kw, text", [
    (dict(rule=ch(bits=[[0, 254, 80], [256, 539, 81]])), "gap or overlap"),
    (dict(rule=ch(bits=[[0, 256, 80], [256, 539, 81]])), "gap or overlap"),
    (dict(rule=ch(bits=[[0, 538, 80]])), "the width is 540"),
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
    assert bad({k: v for k, v in WS.items() if k != "native"}) and bad(ch(bits=[[0, 539]])) and bad(ch(depth=3))
