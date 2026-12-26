"""STARTRAW: a START stage whose raw reset names a relay out of reach stops the bind.  python3 -m pytest -q tools/die_plan/test_startraw.py

The case is real: S81 T29 svc_hi t6 (fixtures/startraw_t6.json).  Its clock taps went from 318 to 1,079, 62 of 72 START stages kept the
old numbers.  RSTREACH saw it, but is report-only and not run in a bind."""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind_gate_scope as BS  # noqa: E402
import derived_drop as D  # noqa: E402
import gate_policy as GP  # noqa: E402
import plan_gate_pre as G  # noqa: E402
import reach_rules as R  # noqa: E402
import reset_tree as RT  # noqa: E402

F = json.loads((HERE / "fixtures/startraw_t6.json").read_text())
T6 = F["type"]


def _type(column):
    """the row's START stages; column 2 = the names of the T29 plan, 3 = the nearest taps"""
    return {"clock": {k: {"branches": {b: {"stages": [{"xy_um": s[:2], "raw_reset": f"rst_n_t{s[column]}"} for s in L]}
                                       for b, L in br.items()}} for k, br in F["stages"].items()}}


class Measured:
    """the solver of the check with the real measure (reach_rules.raw_hops) on the row's tap places"""
    def __init__(self, types, repaired=()):
        self.types, self.rep = types, set(repaired)

    def raw_hops(self, tn):
        return R.raw_hops(None, self.types[tn], tn)

    def start_tap_hops(self, tn, tap_type):
        return R.raw_hops(None, tap_type, tn)

    def repaired(self, tn):
        return self.rep


@pytest.fixture(autouse=True)
def places(monkeypatch):
    for k in ("OT_PRE_BUILD_TYPES", "OT_PRE_FINISHED_TYPES", "OT_BIND_ONLY_TYPES"):
        monkeypatch.delenv(k, raising=False)
    taps = [("clk_t%d" % i, *F["taps"].get(str(i), (-1e6, -1e6))) for i in range(F["n_taps"])]
    monkeypatch.setattr(RT, "consumer_taps", lambda P, tn: taps)
    monkeypatch.setattr(RT, "start_broadcast", lambda P: False)
    monkeypatch.setattr(R, "negedge_type", lambda P, tn: False)


def _run(types, classes=("STARTRAW",), **kw):
    return D.findings({"partition_types": types}, "/x/p.json", solver=Measured(types, **kw), classes=classes)


def test_the_62_stages_of_svc_hi_t6_fail():
    out = _run({T6: _type(2)})
    assert len(out) == 1 and out[0].startswith(f"FAIL STARTRAW {T6}: 62 of 72 START stage(s) on a tap"), out
    assert "62 too far, 0 not in the tap table" in out[0] and "3978 um, limit 405" in out[0]


def test_nearest_names_pass():
    assert _run({T6: _type(3)}) == []


def test_one_wrong_name_is_enough_and_a_missing_one_counts():
    t = _type(3)
    st = t["clock"]["landing_writer_start"]["branches"]["ft3_o"]["stages"]
    st[6]["raw_reset"] = "rst_n_t194"
    assert _run({T6: t})[0].startswith(f"FAIL STARTRAW {T6}: 1 of 72 ")
    st[6]["raw_reset"] = f"rst_n_t{F['n_taps']}"
    assert "0 too far, 1 not in the tap table; writer_start:ft3_o:6" in _run({T6: t})[0]


def test_names_the_bind_picks_again_are_not_judged():
    t = copy.deepcopy(_type(3))
    t["clock"]["landing_writer_start"]["branches"]["ft3_o"]["stages"][6]["raw_reset"] = "rst_n_t194"
    assert _run({T6: t}, repaired=[D.hop_path("writer_start:ft3_o:6", t)]) == []


def test_it_blocks_where_rstreach_only_reports():
    both = _run({T6: _type(2)}, classes=("RSTREACH", "STARTRAW"))
    after = GP.demote(both)
    assert [x.split()[1] for x in after if x.startswith("FAIL ")] == ["STARTRAW"]
    assert any(x.startswith("WARN REPORT-ONLY RSTREACH") for x in after)
    assert "STARTRAW" in G.CLASSES and "STARTRAW" in D.CLASSES and "STARTRAW" not in GP.SKIP_IN_BLOCK


def test_the_gate_itself_runs_it(monkeypatch, tmp_path):
    """plan_gate_pre.check without RSTREACH, as a bind calls it, still asks for STARTRAW"""
    seen = []
    monkeypatch.setattr(D, "findings", lambda raw, plan, tree=None, classes=(), **kw: seen.append(list(classes)) or ["FAIL STARTRAW x: 1 of 1"])
    p = tmp_path / "plan.json"
    p.write_text(json.dumps({"partition_types": {}, "partitions": []}))
    skip = [c for c in G.CLASSES if c != "STARTRAW"]
    rc = G.main(["check", "--tier", "block", "--tree", str(HERE.parents[1]), "--plan", str(p), *[a for c in skip for a in ("--skip", c)],
                 "--json", str(tmp_path / "g.json")])
    assert seen == [["STARTRAW"]] and rc == 1


def test_a_bind_of_other_types_lists_it():
    line = _run({T6: _type(2)})[0]
    import re
    assert re.match(BS.SUBJECT["STARTRAW"], line.split("STARTRAW ", 1)[1]).group(1) == T6
    assert "reach_rules.py fix --rules 1" in BS.fix(line)


def test_solver_numbered_relays_are_left_to_rstreach(monkeypatch):
    """rst_rl_<k> needs the solved tree: STARTRAW neither judges it nor solves for it, and keeps the numbers of the other stages"""
    monkeypatch.setattr(RT, "for_type", lambda P, tn: pytest.fail("STARTRAW solved a reset tree"))
    t = _type(3)
    st = t["clock"]["landing_writer_start"]["branches"]["ft3_o"]["stages"]
    st[5]["raw_reset"] = "rst_rl_58"
    assert _run({T6: t}) == []
    st[6]["raw_reset"] = "rst_n_t194"
    out = _run({T6: t})
    assert "1 of 71 START" in out[0] and "writer_start:ft3_o:6 <- rst_n_t194" in out[0]
    assert D.start_taps({"clock": {}}) is None


# ---------------------------------------------------------------- built types stop, finished ones are reported
T3 = "ot_s81sl_leaf__t3"          # finished; one stage 470 um from its tap in T28 and T29


def _t3():
    t = _type(3)
    st = t["clock"]["landing_writer_start"]["branches"]["ft3_o"]["stages"][6]
    x, y = F["taps"][st["raw_reset"][7:]]
    st["xy_um"] = [x + 300.0, y + 170.0]
    return t


def test_finished_and_not_built_is_reported_finished_but_built_stops_unfinished_stops(monkeypatch, tmp_path):
    types = {T3: _t3(), T6: _type(3)}
    fin = tmp_path / "finished.txt"
    fin.write_text(f"{T3}\nsome_type_of_another_plan\n")
    monkeypatch.setenv("OT_PRE_FINISHED_TYPES", str(fin))
    monkeypatch.setenv("OT_PRE_BUILD_TYPES", T6)
    out = _run(types)                                                       # finished, not on the build list
    assert len(out) == 1 and out[0].startswith(f"WARN STARTRAW {T3}: 1 of 72") and "470 um, limit 405" in out[0] and "stops nothing" in out[0]
    monkeypatch.setenv("OT_PRE_BUILD_TYPES", f"{T3},{T6}")                  # finished, on the build list
    assert _run(types)[0].startswith(f"FAIL STARTRAW {T3}: 1 of 72")
    fin.write_text(T6)                                                      # not finished, not on the build list
    monkeypatch.setenv("OT_PRE_BUILD_TYPES", T6)
    assert _run(types)[0].startswith(f"FAIL STARTRAW {T3}: 1 of 72")


def test_unknown_state_stops(monkeypatch, tmp_path):
    types = {T3: _t3(), T6: _type(3)}
    stop = f"FAIL STARTRAW {T3}: 1 of 72"
    assert _run(types)[0].startswith(stop)                                  # no list at all
    monkeypatch.setenv("OT_PRE_FINISHED_TYPES", T3)
    assert _run(types)[0].startswith(stop)                                  # finished, but nobody says what is built
    monkeypatch.delenv("OT_PRE_FINISHED_TYPES")
    monkeypatch.setenv("OT_PRE_BUILD_TYPES", T6)
    assert _run(types)[0].startswith(stop)                                  # nobody says what is finished
    monkeypatch.setenv("OT_PRE_FINISHED_TYPES", str(tmp_path / "none.txt"))
    out = _run(types)                                                       # finished list not readable
    assert out[0].startswith("FAIL STARTRAW type list: OT_PRE_FINISHED_TYPES") and out[1].startswith(stop)
    (tmp_path / "empty.txt").write_text("\n")
    monkeypatch.setenv("OT_PRE_FINISHED_TYPES", str(tmp_path / "empty.txt"))
    assert "names no type" in _run(types)[0] and _run(types)[1].startswith(stop)
    monkeypatch.setenv("OT_PRE_FINISHED_TYPES", T3)
    monkeypatch.setenv("OT_PRE_BUILD_TYPES", T6 + "x")                      # a misspelt build list
    out = _run(types)
    assert out[0].startswith("FAIL STARTRAW type list: 1 name(s)") and T6 + "x" in out[0]


def test_the_binds_own_types_stop_whatever_the_lists_say(monkeypatch):
    monkeypatch.setenv("OT_PRE_FINISHED_TYPES", T3)
    monkeypatch.setenv("OT_PRE_BUILD_TYPES", T6)
    types = {T3: _t3(), T6: _type(3)}
    for sel in (T3, f"^{T3}$", "other, ot_s81sl_leaf__*"):
        monkeypatch.setenv("OT_BIND_ONLY_TYPES", sel)
        assert _run(types)[0].startswith(f"FAIL STARTRAW {T3}"), sel
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", T6)
    assert _run(types)[0].startswith(f"WARN STARTRAW {T3}")
    monkeypatch.delenv("OT_BIND_ONLY_TYPES")
    out = D.findings({"partition_types": types}, "/x/p.json", solver=Measured(types), classes=("STARTRAW",), scope={T3})
    assert out[0].startswith(f"FAIL STARTRAW {T3}")


def test_a_gate_record_made_under_other_lists_is_not_reused(monkeypatch):
    sigs = [G.gate_levels_sig()]
    for var, val in (("OT_PRE_BUILD_TYPES", "a,b"), ("OT_PRE_FINISHED_TYPES", "c"), ("OT_BIND_ONLY_TYPES", "d")):
        monkeypatch.setenv(var, val)
        sigs.append(G.gate_levels_sig())
    assert len(set(sigs)) == 4
    monkeypatch.setenv("OT_PRE_BUILD_TYPES", "b a")
    assert G.gate_levels_sig() == sigs[-1]


def test_limited_bind_with_a_faulty_neighbour(monkeypatch):
    """a bind of ta: STARTRAW on its neighbour tb is listed only when tb is finished and not on the build list; on ta it always stops"""
    from test_bind_gate_scope import RAW
    ln = "FAIL STARTRAW {}: 1 of 144 START stage(s) on a tap take their reset from the wrong relay (writer_start:ft8_o:4 <- rst_n_t22 470 um)"
    lines = [ln.format("tb"), ln.format("ta"), "FAIL TAPNAME tb: x"]
    assert BS.Scope(RAW, ("ta",)).split(lines) == (lines, {})
    monkeypatch.setenv("OT_PRE_FINISHED_TYPES", "ta,tb")
    assert BS.Scope(RAW, ("ta",)).split(lines) == (lines[1:], {"tb": lines[:1]})
    monkeypatch.setenv("OT_PRE_BUILD_TYPES", "tb")
    assert BS.Scope(RAW, ("ta",)).split(lines) == (lines, {})
    far = ln.format("tz")                                                   # neither bound nor a neighbour: listed, unless it is being built
    assert BS.Scope(RAW, ("ta",)).split([far]) == ([], {"tz": [far]})
    assert BS.listing({"tz": [far]}) == [f"NOT JUDGED HERE (tz, not bound, and no neighbour or finished and not built): {far}"]
    monkeypatch.setenv("OT_PRE_BUILD_TYPES", "tz")
    assert BS.Scope(RAW, ("ta",)).split([far]) == ([far], {})
