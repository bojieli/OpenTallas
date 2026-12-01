"""PAD-SPREAD-TYPES 11-29 (HEAD-EAST-R5; reset_tree.pad_spread): reset.relay_pad_spread true | {"types": regex}.
python3 -m pytest -q tools/die_plan/test_reset_pad_spread_types.py"""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reset_tree as RT  # noqa: E402
import schema  # noqa: E402

PAIR = json.loads((HERE / "examples" / "s81_pair" / "s81_pair_plan.json").read_text())
TINY = json.loads((HERE / "examples" / "tiny_plan.json").read_text())
BAD = [{"types": ""}, {"types": 3}, {}, {"types": "a", "x": 1}, {"types": "("},
       "x", "false", "", 1, 0, [], ["a"]]


class _P:
    def __init__(self, v=None, absent=False, types=("a",)):
        self.reset = {} if absent else {"relay_pad_spread": v}
        self.types = {t: {} for t in types}


def test_flag_forms():
    assert RT.pad_spread(_P(absent=True), "a") is False
    assert RT.pad_spread(_P(None), "a") is False
    assert RT.pad_spread(_P(False), "a") is False
    assert RT.pad_spread(_P(True), "a") is True
    assert RT.pad_spread(_P({"types": "^hd_lep0N(_w)?$"}), "hd_lep0N") is True
    assert RT.pad_spread(_P({"types": "^hd_lep0N(_w)?$"}), "hd_lep0N_w") is True
    assert RT.pad_spread(_P({"types": "^hd_lep0N(_w)?$"}), "hd_lep0N_x") is False
    assert RT.pad_spread(_P({"types": "lep"}), "hd_lep0N") is True          # re.search, as gpl_td.types


@pytest.mark.parametrize("bad", BAD, ids=repr)
def test_bad_scope_refused(bad):
    """junk is refused, never coerced: a bare string / 1 / ["x"] must not turn the spread on, 0 / "" / [] not off"""
    with pytest.raises(RT.ResetError):
        RT.pad_spread(_P(bad), "a")
    errs, _ = RT.pad_spread_check(_P(bad))
    assert errs and "relay_pad_spread" in errs[0]
    raw = copy.deepcopy(PAIR)
    raw.setdefault("reset", {})["relay_pad_spread"] = bad
    if bad != {"types": "("}:                    # the schema checks the form; the regex itself is pad_spread_scope's
        assert schema.validate(raw) != []


def test_schema_valid_forms():
    raw = copy.deepcopy(PAIR)
    for v in (True, False, {"types": "x"}):
        raw.setdefault("reset", {})["relay_pad_spread"] = v
        assert schema.validate(raw) == []


def test_plan_check_scope_matching_no_type_warns():
    assert RT.pad_spread_check(_P({"types": "^zz$"}, types=("a", "b"))) == \
        ([], ["reset.relay_pad_spread.types '^zz$' matches no partition type (no effect)"])
    assert RT.pad_spread_check(_P({"types": "^a$"}, types=("a", "b"))) == ([], [])
    assert RT.pad_spread_check(_P(True)) == ([], []) and RT.pad_spread_check(_P(absent=True)) == ([], [])


def _plan(base, release, v):
    raw = copy.deepcopy(base)
    raw.setdefault("reset", {})["release"] = release
    if v is not None:
        raw["reset"]["relay_pad_spread"] = v
    assert schema.validate(raw) == []
    return schema.Plan(raw)


def _trees(base, release, v):
    P = _plan(base, release, v)
    return {tn: json.dumps(RT.for_type(P, tn), sort_keys=True, default=str) for tn in sorted(P.types)}


@pytest.mark.parametrize("base,release", [(PAIR, "pipelined"), (TINY, "wavefront")], ids=["pipelined", "wavefront"])
def test_scope_matches_die_wide_or_absent_per_type(base, release):
    """pipelined (_type_tree00) and wavefront (_wf_type_tree0): a matching type gets exactly the die-wide (true) tree, a
    non-matching type is byte-identical to absent; a regex matching every type equals true."""
    off, on = _trees(base, release, None), _trees(base, release, True)
    assert _trees(base, release, False) == off
    names = sorted(off)
    assert len(names) >= 2
    pick = names[0]
    assert on[pick] != off[pick]                 # the flag has an effect on this fixture
    scoped = _trees(base, release, {"types": f"^{pick}$"})
    assert scoped[pick] == on[pick]
    for tn in names[1:]:
        assert scoped[tn] == off[tn]
    assert _trees(base, release, {"types": "|".join(f"^{n}$" for n in names)}) == on
    assert _trees(base, release, {"types": "^no_such_type$"}) == off


def test_wavefront_fixture_uses_wf_tree(monkeypatch):
    seen = []
    orig = RT._wf_type_tree0
    monkeypatch.setattr(RT, "_wf_type_tree0", lambda *a, **k: (seen.append(a[1]), orig(*a, **k))[1])
    P = _plan(TINY, "wavefront", {"types": "."})
    RT.for_type_uncached(P, sorted(P.types)[0])
    assert seen
