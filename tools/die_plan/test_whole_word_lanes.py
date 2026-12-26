"""whole_word_lanes.py + its hook in bind.build_buses, on the measured S81 svc_8 -> svc_10 pair (T27 widths and cycles)."""
from collections import defaultdict
from pathlib import Path
import copy
import sys

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import schema  # noqa: E402
import whole_word_lanes as W  # noqa: E402
from bind import Binder  # noqa: E402

T4, T5 = "svc_lo_dsdv_svc_rs__t4", "svc_lo_dsdv_svc_rs__t5"
LANES = dict(attn__svc_8__svc_10=(1077, 33), idx__svc_8__svc_10=(789, 18), unit__svc_8__svc_10=(268, 18), vid_svc_8__svc_10=(1, 15))
PINS = {"u_etap_09.pco": 268, "u_frs_svc_8.fo": 1, "u_irg_04.$47.Y": 513, "u_irg_04.$50.Y": 276, "u_rsv_08.$22.Y": 1, "u_rsv_08.$23.Y": 1076}
RULES = [dict(lane="attn__svc_8__svc_10", pins=[r"u_rsv_08\..*"], rebuild=[T4, T5]),
         dict(lane="idx__svc_8__svc_10", pins=[r"u_irg_04\..*"], rebuild=[T4, T5]),
         dict(lane="unit__svc_8__svc_10", pins=[r"u_etap_09\.pco"], rebuild=[T4, T5]),
         dict(lane="vid_svc_8__svc_10", pins=[r"u_frs_svc_8\.fo"], rebuild=[T4, T5])]


class Cell:
    def __init__(self, path):
        self.path, self.module, self.kind, self.ytype, self.params, self.dirs, self.ports = path, "m", None, None, {}, {}, {}


def binder(monkeypatch, rules=None, pins=PINS):
    import native_istations
    import reset_carriers
    for n in ("annotate", "annotate_kit", "annotate_kit_dest", "annotate_soft_dest"):
        monkeypatch.setattr(native_istations, n, lambda b: None)
    monkeypatch.setattr(reset_carriers, "register", lambda b: None)
    b = Binder.__new__(Binder)
    b.F = type("F", (), {})()
    b.F.cells = [Cell(p.rpartition(".")[0]) for p in pins]
    b.parts = dict(svc_8=dict(type=T4), svc_10=dict(type=T5))
    b.cpart = {i: "svc_8" for i in range(len(pins))}
    b.plan, b.pc, b.ab, b.base = {"lanes": [1]}, None, {}, "."
    if rules is not None:
        b.plan[W.FIELD] = rules
    b.plan_lanes = lambda: {("svc_8", "svc_10"): [
        dict(id=k, src="svc_8", dst="svc_10", oname="o_" + k.split("_")[0], iname="i_" + k.split("_")[0], cap=w, sleaf="", dleaf="",
             ft=[], cycles=c) for k, (w, c) in LANES.items()]}
    b.cross, b.cross_sinks, b.cross_stages = defaultdict(dict), {}, {}
    for i, (p, n) in enumerate(pins.items()):
        key = ("svc_8", "svc_10", i, p.rpartition(".")[2])
        b.cross[key[:2]][key[2:]] = set(range(n))
        b.cross_sinks[key], b.cross_stages[key] = {("sink", "d")}, {0}
    b.rel_of = lambda ci: b.F.cells[ci].path
    b.die_port_name, b.cross_sink_alias, b.errors, b.root = {}, {}, [], {}
    b.members = {p: [0] for p in b.parts}
    b.head = []
    b._head_err = lambda msg, exc=None: b.head.append(msg)
    b.build_buses()
    return b


def spread(b, prefix):
    """lane -> bits, and the set of arrival cycles of all source pins below prefix"""
    lanes, cyc = defaultdict(int), set()
    for (_, _, sci, _, _), (L, _) in b.bitpos.items():
        if b.F.cells[sci].path.startswith(prefix):
            lanes[L["lane"]] += 1
            cyc.add(L["cycles"])
    return dict(lanes), cyc


def test_old_filling_tears_the_exchange_word_as_measured(monkeypatch):
    b = binder(monkeypatch)
    lanes, cyc = spread(b, "u_rsv_08.")
    assert lanes == {"attn__svc_8__svc_10": 19, "idx__svc_8__svc_10": 789, "unit__svc_8__svc_10": 268, "vid_svc_8__svc_10": 1}
    assert cyc == {33, 18, 15} and b.whole_word_lanes is None


def test_field_keeps_every_word_whole(monkeypatch):
    b = binder(monkeypatch, RULES)
    assert not b.head and not b.errors
    assert spread(b, "u_rsv_08.") == ({"attn__svc_8__svc_10": 1077}, {33})
    assert spread(b, "u_irg_04.") == ({"idx__svc_8__svc_10": 789}, {18})
    assert spread(b, "u_etap_09") == ({"unit__svc_8__svc_10": 268}, {18})
    assert spread(b, "u_frs_svc_8") == ({"vid_svc_8__svc_10": 1}, {15})
    assert b.whole_word_lanes["bits"] == sum(PINS.values())


def test_one_listed_lane_is_enough_and_the_rest_packs_around_it(monkeypatch):
    b = binder(monkeypatch, RULES[:1])
    assert spread(b, "u_rsv_08.") == ({"attn__svc_8__svc_10": 1077}, {33}) and not b.errors
    assert len(b.bitpos) == sum(PINS.values())


def two_pairs(monkeypatch, rules):
    """the same widths a second time between two other blocks (stand-in for a counted neighbour), never named by the field"""
    real = Binder.build_buses

    def more(b):
        n = len(b.F.cells)
        b.F.cells += [Cell(p.rpartition(".")[0]) for p in PINS]
        b.parts.update(kept_a=dict(type="kept_a_t1"), kept_b=dict(type="kept_b_t1"))
        b.cpart.update({n + i: "kept_a" for i in range(len(PINS))})
        b.members = {p: [0] for p in b.parts}
        first = b.plan_lanes()
        first[("kept_a", "kept_b")] = [dict(L, id=L["id"].replace("svc_8", "ka").replace("svc_10", "kb"), src="kept_a", dst="kept_b")
                                       for L in first[("svc_8", "svc_10")]]
        b.plan_lanes = lambda: first
        for i, (p, w) in enumerate(PINS.items()):
            key = ("kept_a", "kept_b", n + i, p.rpartition(".")[2])
            b.cross[key[:2]][key[2:]] = set(range(w))
            b.cross_sinks[key], b.cross_stages[key] = {("sink", "d")}, {0}
        real(b)
    monkeypatch.setattr(Binder, "build_buses", more)
    b = binder(monkeypatch, rules)
    monkeypatch.setattr(Binder, "build_buses", real)
    assert not b.head and not b.errors
    pos = {k: (L["lane"], at) for k, (L, at) in b.bitpos.items()}
    kept = {k: v for k, v in pos.items() if "ka__kb" in v[0]}
    return kept, {k: v for k, v in pos.items() if k not in kept}


def test_a_pair_that_is_not_named_keeps_every_bit_on_its_pin(monkeypatch):
    old_kept, old = two_pairs(monkeypatch, None)
    new_kept, new = two_pairs(monkeypatch, RULES)
    assert len(old_kept) == sum(PINS.values()) and old_kept == new_kept
    assert old != new                                                      # control: the comparison sees the named pair move


def rule(**kw):
    r = copy.deepcopy(RULES[0])
    r.update(kw)
    return [r]


@pytest.mark.parametrize("rules,text", [
    (rule(lane="attn__svc_8__svc_99"), "0 plan lanes"),
    (rule(rebuild=[T4]), "rebuild must name exactly"),
    (rule(rebuild=[T4, "svc_lo_dsdv_svc_rs__t6"]), "rebuild must name exactly"),
    (rule(pins=[r"u_rsv_08\..*", r"u_gone\..*"]), "no crossing source pin"),
    (rule(pins=[r"u_rsv_08\..*", r"u_frs.*"]), "do not fit"),
    (rule(pins=["("]), "bad pattern"),
    (rule(note="x", typo=1), "a row needs"),
    (RULES[:1] + RULES[:1], "listed twice"),
    (RULES[1:2] + [dict(RULES[2], pins=[r"u_irg_04\.\$50.*"])], "already on lane"),
    ([], "non-empty list"),
])
def test_a_wrong_field_is_an_error_and_places_nothing(monkeypatch, rules, text):
    b = binder(monkeypatch, rules)
    assert len(b.head) == 1 and text in b.head[0] and b.whole_word_lanes is None
    assert spread(b, "u_rsv_08.")[0]["attn__svc_8__svc_10"] == 19          # the old filling, with the error standing


def test_schema_knows_the_field():
    p = schema.SCHEMA["properties"][W.FIELD]
    assert p["items"]["required"] == ["lane", "pins", "rebuild"] and set(p["items"]["properties"]) == W.KEYS
