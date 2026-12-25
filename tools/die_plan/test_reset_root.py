"""RESETROOT: a named reset root, a stored tree that hangs from it, and a bind that agrees (S81 T28: leaf t11 became the root unseen)."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G
import reset_root as R

STREET, T11 = "st__s_1S_L2__s_2S_L2__jog", "s_1S_L4"


def plan(**reset):
    r = {"release": "wavefront", "root_part": STREET,
         "parent_pins": {"jog": [STREET, 3], "s_3S_L3": [STREET, 13], "s_1S_L2": ["s_3S_L3", 1], T11: ["s_1S_L2", 3], "loose": "s_1S_L2"},
         "die_relays": {"jog": {"parent": STREET, "site": 3, "sites_um": [[1, 1]]}}}
    r.update(reset)
    return {"die": {"name": "s81"}, "reset": {k: v for k, v in r.items() if v is not None}, "partitions": [{"name": n} for n in (STREET, "jog", "s_3S_L3", "s_1S_L2", T11, "loose")],
            "partition_types": {"t11": {"clock": {"landing_contract": {"collector_tree": {"entry": "relayed"}}}}, "st": {}}}


def test_named_root_with_its_own_tree_is_green():
    assert R.plan_findings(plan(), plan()) == []


def test_no_root_stops_a_plan_with_a_stored_tree_and_only_warns_without():
    assert R.plan_findings(plan(root_part=None))[0].startswith("FAIL RESETROOT")
    assert R.plan_findings(plan(root_part=None, parent_pins=None))[0].startswith("WARN RESETROOT")
    assert R.plan_findings(plan(root_part=None, parent_pins=None), plan())[0].startswith("FAIL RESETROOT")
    assert R.plan_findings(plan(root_part=None, release="tree")) == []
    kv = dict(plan(root_part=None), die="qwen_kvsys")
    assert R.plan_findings(kv)[0].startswith("WARN RESETROOT") and R.plan_findings(kv, plan())[0].startswith("FAIL RESETROOT")


def test_t28_case_root_named_but_the_tree_hangs_from_t11():
    p = plan()
    p["reset"]["parent_pins"].update({STREET: ["jog", 6], "jog": [T11, 13], "s_3S_L3": ["jog", 13]})
    out = "\n".join(R.plan_findings(p))
    assert "has a stored parent" in out and "4 stored reset parent(s) run in a circle" in out


def test_relay_row_of_another_parent_and_unknown_root_and_changed_root():
    p = plan()
    p["reset"]["die_relays"]["jog"]["site"] = 4
    assert "name another parent or site" in R.plan_findings(p)[0]
    assert "is not a partition" in R.plan_findings(plan(root_part="gone"))[0]
    assert R.plan_findings(plan(), plan(root_part="jog"))[0].startswith("WARN RESETROOT the reset root changed")


def test_bind_with_t11_as_root_is_red():
    ok = {"root": STREET, "types": {"t11": {"entry": "relayed"}, "st": {"entry": "sync"}}}
    assert R.bind_errors(plan(), ok) == []
    bad = copy.deepcopy(ok)
    bad.update(root=T11)
    bad["types"]["t11"]["entry"] = "sync"
    out = R.bind_errors(plan(), bad)
    assert len(out) == 2 and "the plan names " + STREET in out[0] and "t11 (plan relayed, bind sync)" in out[1]


def test_the_gate_runs_the_class(tmp_path):
    f, b = tmp_path / "p.json", tmp_path / "b.json"
    f.write_text(json.dumps(plan(root_part=None)))
    b.write_text(json.dumps(plan()))
    assert "RESETROOT" in G.CLASSES
    assert G.check_resetroot(str(f), str(b))[0].startswith("FAIL RESETROOT")
    assert G.check_resetroot(str(b), str(b)) == []


def test_the_whole_gate_reports_it(tmp_path):
    """runs the call inside plan_gate_pre._check_unscoped, not only the helper"""
    f = tmp_path / "p.json"
    f.write_text(json.dumps(plan(root_part=None)))
    fs = G.check(tmp_path, str(f), skip=tuple(c for c in G.CLASSES if c != "RESETROOT"))
    assert [x for x in fs if x.startswith("FAIL RESETROOT")]


def test_the_raw_bind_stops_on_another_root(tmp_path):
    """runs the call inside bind._emit_body on the fixture of test_bind_wavefront"""
    import test_bind_wavefront as F
    raw = F.plan()
    good = F.emitter(copy.deepcopy(raw))
    good.errors = []
    good.emit(tmp_path / "a")
    assert not [e for e in good.errors if "RESETROOT" in e]
    root = json.loads((tmp_path / "a" / "bind_reset.json").read_text())["root"]
    rtype = next(p["type"] for p in raw["partitions"] if p["name"] == root)
    b = F.emitter(copy.deepcopy(raw))
    b.errors = []
    b.plan["partition_types"][rtype].setdefault("clock", {})["landing_contract"] = {"collector_tree": {"entry": "relayed"}}
    b.emit(tmp_path / "b")
    assert [e for e in b.errors if "another reset entry" in e], b.errors
