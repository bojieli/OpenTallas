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
