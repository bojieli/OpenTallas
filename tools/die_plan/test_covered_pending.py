"""tests for DEFER-COVERED 12-22 (KV-PV-REBUILD): apply_hard_core_move_override.py --defer-covered, plan_gate_pre PENDING-COVERED and
covered_pending_resolve.py (chain order, CORES / HALO / TAPS / DEPTH / RELAYS)."""
import copy
import hashlib
import importlib.util
import json
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def _mod(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


HC = _mod("hcmo_defer", "apply_hard_core_move_override.py")
R = _mod("cpr_defer", "covered_pending_resolve.py")
import gate_policy as GP  # noqa: E402
import plan_gate_pre as G  # noqa: E402
from test_plan_gate_pre import SCHEMA_PY  # noqa: E402

MOVE = {"A": (0.0, -27.0)}          # A: (20..60, 150..180) -> (20..60, 123..153)
KW = dict(min_gap=10.8, halo=0.5, edge=4.32)


def plan():
    """T: an explicit tap, a reader START stage and a station bit site under A's NEW footprint (not its old one)"""
    return {"partition_types": {"T": {
        "outline_um": [200.0, 200.0],
        "hard_cores": [{"inst": "A", "origin_um": [20.0, 150.0], "outline_um": [40.0, 30.0], "orient": "R0"},
                       {"inst": "B", "origin_um": [120.0, 20.0], "outline_um": [40.0, 30.0], "orient": "R0"}],
        "clock": {"tap_mode": "explicit",
                  "taps": [{"name": "clk_c0", "kind": "core", "xy": [30.0, 160.0]},      # inside A: rides
                           {"name": "clk_t49", "xy": [30.0, 135.0]},                     # covered after the move
                           {"name": "clk_t50", "xy": [150.0, 150.0]}],
                  "landing_reader_start": {"depth": 1, "branches": {"b0": {"stages": [{"xy_um": [40.0, 130.0], "raw_reset": "rst"},
                                                                                      {"xy_um": [90.0, 130.0], "raw_reset": "rst"}]}}}},
        "internal_stations": [{"conn": "bus:s6", "from_um": [10.0, 100.0], "to_um": [190.0, 100.0], "regs_um": [[100.0, 100.0]],
                               "bit_sites_um": [[[50.0, 140.0]]]}],
        "relay_sites": {"r0": [100.0, 100.0]}}}}


PATHS = {"tap": "clock.taps[1].xy", "start_stage": "clock.landing_reader_start.branches.b0.stages[0].xy_um",
         "station": "internal_stations[0].bit_sites_um[0][0]"}


# ------------------------------------------------------------------------------------------------ 1. default behaviour unchanged
@pytest.mark.parametrize("cls", sorted(PATHS))
def test_without_the_flag_each_covered_class_still_refuses(cls):
    with pytest.raises(ValueError, match="inside the new footprint") as e:
        HC.apply_moves(plan(), "T", MOVE, **KW)
    assert PATHS[cls] in str(e.value)


def test_without_the_flag_the_report_has_no_pending_key():
    p = plan()
    t = p["partition_types"]["T"]
    t["clock"]["taps"] = t["clock"]["taps"][:1]
    t["clock"].pop("landing_reader_start")
    t.pop("internal_stations")
    _out, rep = HC.apply_moves(p, "T", MOVE, **KW)
    assert "pending_covered" not in rep


# ------------------------------------------------------------------------------------------------ 2. --defer-covered writes + lists
def test_defer_lists_every_covered_point_and_moves_the_core():
    out, rep = HC.apply_moves(plan(), "T", MOVE, defer=True, **KW)
    assert out["partition_types"]["T"]["hard_cores"][0]["origin_um"] == [20.0, 123.0]
    got = [(d["class"], d["path"], d["name"], d["xy_um"], d["core"]) for d in rep["pending_covered"]]
    assert got == [("tap", PATHS["tap"], "clk_t49", [30.0, 135.0], "A"),
                   ("start_stage", PATHS["start_stage"], "b0/0", [40.0, 130.0], "A"),
                   ("station", PATHS["station"], "bus:s6", [50.0, 140.0], "A")]
    t = out["partition_types"]["T"]                   # deferred points stay where they were; the attached core tap rode
    assert t["clock"]["taps"][1]["xy"] == [30.0, 135.0] and t["clock"]["taps"][0]["xy"] == [30.0, 133.0]


def test_defer_keeps_every_other_refusal():
    with pytest.raises(ValueError, match="min-gap"):
        HC.apply_moves(plan(), "T", {"B": (-54.54, 135.0)}, defer=True, **KW)
    p = plan()
    p["partition_types"]["T"]["reach_sites"] = {"x": [30.0, 140.0]}       # not a deferrable class
    with pytest.raises(ValueError, match=r"reach_sites\.x"):
        HC.apply_moves(p, "T", MOVE, defer=True, **KW)


def test_defer_with_displace_still_displaces_rider_classes():
    p = plan()
    p["partition_types"]["T"]["relay_sites"]["r1"] = [45.0, 140.0]
    _out, rep = HC.apply_moves(p, "T", MOVE, defer=True, displace=(0.0, -27.0), max_unmodeled=100.0, **KW)
    assert [d["path"] for d in rep["riders_displaced"]] == ["relay_sites.r1"]
    assert "relay_sites.r1" not in [d["path"] for d in rep["pending_covered"]]


def test_defer_refuses_a_plan_that_is_already_pending():
    p = plan()
    p["pending_covered"] = {"id": "x" * 64}
    with pytest.raises(ValueError, match="already carries pending_covered"):
        HC.apply_moves(p, "T", MOVE, defer=True, **KW)


def stub_schema():
    """schema stand-in: tap_grid = the plan's tap rows, raising (as taps.explicit_taps does) when one lies in a hard core"""
    m = types.ModuleType("schema")

    class Plan:
        def __init__(self, raw, path=None):
            self.raw, self.types = raw, raw["partition_types"]
    m.Plan = Plan

    def tap_grid(P, tn):
        t = P.types[tn]
        rows = [r for r in t["clock"]["taps"] if r.get("kind") != "core"]
        for r in rows:
            if any(HC.inside(r["xy"], HC.rect(h)) for h in t["hard_cores"]):
                raise ValueError(f"{tn}: explicit tap {r['name']} violates outline/halo/tap spacing")
        return [(r["name"], float(r["xy"][0]), float(r["xy"][1])) for r in rows]
    m.tap_grid = tap_grid
    return m


def stub_dd(lines):
    m = types.ModuleType("derived_drop")
    m.findings = lambda raw, plan_path, tree=None, classes=(), **k: list(lines) if k.get("base") else []   # PLAN_IN: clean
    return m


def run_main(tmp_path, monkeypatch, extra=(), dd=()):
    monkeypatch.setitem(sys.modules, "schema", stub_schema())
    monkeypatch.setitem(sys.modules, "derived_drop", stub_dd(dd))
    pin = tmp_path / "plan.json"
    pin.write_text(json.dumps(plan()))
    out = tmp_path / "out.json"
    rc = HC.main([str(pin), str(out), "--type", "T", "--move", "A=0,-27", "--why", "test", *extra])
    return rc, pin, out


def test_main_without_the_flag_refuses_and_writes_nothing(tmp_path, monkeypatch, capsys):
    rc, _pin, out = run_main(tmp_path, monkeypatch)
    assert rc == 2 and not out.exists() and "inside the new footprint" in capsys.readouterr().err


def test_main_defer_writes_the_marked_plan_and_receipt(tmp_path, monkeypatch, capsys):
    rc, pin, out = run_main(tmp_path, monkeypatch, ["--defer-covered"],
                            dd=["WARN DERIVEDNAME T not checked: ValueError: explicit tap clk_t49 violates"])
    assert rc == 0, capsys.readouterr().err
    new = json.loads(out.read_text())
    pc = new["pending_covered"]
    assert pc["before_sha256"] == hashlib.sha256(pin.read_bytes()).hexdigest() and pc["type"] == "T"
    assert [d["class"] for d in pc["items"]] == ["tap", "start_stage", "station"]
    assert pc["id"] == HC.pending_id(pc) and pc["moves"][0]["new_rect_um"] == [20.0, 123.0, 60.0, 153.0]
    rc_ = json.loads((tmp_path / "out.json.receipt.json").read_text())
    assert rc_["pending_covered_id"] == pc["id"] and [d["state"] for d in rc_["pending"]] == ["pending"] * 3
    assert rc_["out_sha256"] == hashlib.sha256(out.read_bytes()).hexdigest()
    assert rc_["report"]["derivedname"]["deferred_unchecked"]           # recorded, not refusing
    assert "tap_check_rows" in rc_["report"]                             # tap_grid raised on clk_t49: plan rows judged
    # the record is schema-legal under the REAL schema.py (validated in a child: the stub stays in this session)
    import subprocess
    chk = subprocess.run([sys.executable, "-I", "-c", "import json, sys; sys.path.insert(0, sys.argv[1]); import schema as S; "
                          "e = []; S._check(json.load(open(sys.argv[2]))['pending_covered'], "
                          "S.SCHEMA['properties']['pending_covered'], '$.pending_covered', e); print(json.dumps(e))",
                          str(HERE), str(out)], capture_output=True, text=True, check=True)
    assert json.loads(chk.stdout) == []


def test_main_defer_still_refuses_a_real_derivedname_fail(tmp_path, monkeypatch):
    rc, _pin, out = run_main(tmp_path, monkeypatch, ["--defer-covered"], dd=["FAIL DERIVEDNAME T: stale landing_raw_branches"])
    assert rc == 2 and not out.exists()


# ------------------------------------------------------------------------------------------------ 3. the gate
def pending_plan():
    out, rep = HC.apply_moves(plan(), "T", MOVE, defer=True, **KW)
    out["pending_covered"] = HC.pending_record("0" * 64, "T", rep, 0.5, "out.json.receipt.json")
    return out, rep


def test_gate_fails_with_one_pending_item_and_names_it():
    raw, rep = pending_plan()
    raw["pending_covered"]["items"] = raw["pending_covered"]["items"][:1]
    fs = G.pending_covered_findings(raw)
    assert len(fs) == 1 and fs[0].startswith("FAIL PENDING-COVERED ") and "1 unresolved" in fs[0]
    assert PATHS["tap"] in fs[0] and "clk_t49" in fs[0] and "under A" in fs[0]
    assert GP.token_class("PENDING-COVERED") is None and "PENDING-COVERED" not in GP.SKIP_IN_BLOCK   # blocks, every tier


def test_gate_is_silent_on_a_plan_without_the_record():
    assert G.pending_covered_findings(plan()) == []


TOY_SCHEMA_EXTRA = 'SCHEMA["properties"]["pending_covered"] = {"type": "object"}\n'


def toy_tree(root):
    import subprocess
    d = Path(root) / "tools" / "die_plan"
    d.mkdir(parents=True)
    (d / "schema.py").write_text(SCHEMA_PY % ("", TOY_SCHEMA_EXTRA))
    (d / "reset_tree.py").write_text("def pin_root_copies(a, b):\n    return a\n")
    out = subprocess.run([sys.executable, "-I", "-c", "import json, sys; sys.path.insert(0, sys.argv[1]); import schema; "
                          "print(json.dumps(schema.SCHEMA, indent=1))", str(d)], capture_output=True, text=True, check=True).stdout
    (d / "die_plan.schema.json").write_text(out)
    return Path(root)


def toy_plan(tmp, pending):
    p = {"die": "x", "partition_types": {"ty1": {"clock": {"tap": 1.0}}, "ty2": {"clock": {"tap": 1.0}}}}
    if pending:
        p["pending_covered"] = {"id": "f" * 64, "type": "ty1",
                                "items": [{"class": "tap", "type": "ty1", "path": "clock.taps[3].xy", "name": "clk_t61",
                                           "xy_um": [1.0, 2.0], "core": "pv_join_1"}]}
    f = Path(tmp) / "plan.json"
    f.write_text(json.dumps(p))
    return f


def test_gate_through_check_no_skip_and_kept_by_the_scope(tmp_path):
    tree = toy_tree(tmp_path / "t")
    sk = ("TAPREBIND", "ASBUILT")
    assert not [x for x in G.check(tree, toy_plan(tmp_path, False), skip=sk) if "PENDING" in x]
    p = toy_plan(tmp_path, True)
    fs = G.check(tree, p, skip=sk)
    assert [x.split()[1] for x in fs if x.startswith("FAIL PENDING")] == ["PENDING-COVERED"]
    fs = G.check(tree, p, skip=sk + ("PENDING-COVERED",))                 # a --skip is ignored and said so
    assert any(x.startswith("FAIL PENDING-COVERED") for x in fs) and any("not skippable" in x for x in fs)
    fs = G.check(tree, p, skip=sk, types="ty2")                            # the item names ty1 only: still kept
    assert any(x.startswith("FAIL PENDING-COVERED") and "clk_t61" in x for x in fs)
    fs = G.check(tree, p, skip=sk, tier="block")
    assert any(x.startswith("FAIL PENDING-COVERED") for x in fs)


def test_gate_line_is_never_inherited_by_pre_diff():
    import pre_diff as PD
    line = "FAIL PENDING-COVERED plan: 1 unresolved covered point(s) ..."
    d = G.pending_never_inherited(PD.diff([line, "FAIL GEOM a b"], [line, "FAIL GEOM a b"]))
    assert d["new"] == [line] and d["inherited"] == ["FAIL GEOM a b"]


# ------------------------------------------------------------------------------------------------ 4. resolve / verify
INV = {"taps": ["clk_t49", "clk_t50"], "binding": {"clk_t49": [0, 1, 2], "clk_t50": [3, 4]}, "sinks": 5,
       "reset_depth": 4, "relays": 735}


def resolved(raw):
    """the chain's effect: every covered point moved below A's new footprint (y < 122.5)"""
    r = copy.deepcopy(raw)
    t = r["partition_types"]["T"]
    t["clock"]["taps"][1]["xy"] = [30.0, 115.0]
    t["clock"]["landing_reader_start"]["branches"]["b0"]["stages"][0]["xy_um"] = [40.0, 118.0]
    t["internal_stations"][0]["bit_sites_um"][0][0] = [50.0, 118.0]
    return r


def setup(tmp_path, mutate=None, edit=None):
    before = plan()
    bp = tmp_path / "before.json"
    bp.write_text(json.dumps(before))
    raw, _rep = pending_plan()
    raw["pending_covered"] = HC.pending_record(hashlib.sha256(bp.read_bytes()).hexdigest(), "T", _rep, 0.5, "r.json")
    r = resolved(raw)
    if edit:
        edit(r)
    pp = tmp_path / "pending_resolved.json"
    pp.write_text(json.dumps(r))
    after = copy.deepcopy(INV)
    if mutate:
        mutate(after)
    table = {str(bp): INV, str(pp): after}
    return bp, pp, (lambda raw_, path, tn: copy.deepcopy(table[str(path)]))


def test_resolve_clears_pending_only_when_every_invariant_holds(tmp_path, capsys):
    bp, pp, inv = setup(tmp_path)
    out = tmp_path / "out.json"
    assert R.resolve(str(pp), str(bp), str(out), inv=inv) == 0, capsys.readouterr().err
    new = json.loads(out.read_text())
    assert "pending_covered" not in new
    rc = json.loads((tmp_path / "out.json.resolve.json").read_text())
    assert [i["state"] for i in rc["report"]["items"]] == ["resolved"] * 3
    assert rc["out_sha256"] == hashlib.sha256(out.read_bytes()).hexdigest()
    assert rc["report"]["items"][0]["now_xy_um"] == [30.0, 115.0]
    assert G.pending_covered_findings(new) == []                         # the gate passes the resolved plan


@pytest.mark.parametrize("what,mutate,word", [
    ("tap binding", lambda a: a["binding"].update({"clk_t49": [0, 1], "clk_t50": [2, 3, 4]}), "TAPS"),
    ("tap names", lambda a: a.update(taps=["clk_t50", "clk_t49"]), "TAPS"),
    ("sink count", lambda a: a.update(sinks=6), "TAPS"),
    ("reset depth", lambda a: a.update(reset_depth=5), "DEPTH"),
    ("relay count", lambda a: a.update(relays=734), "RELAYS"),
])
def test_resolve_refuses_a_broken_invariant(tmp_path, capsys, what, mutate, word):
    bp, pp, inv = setup(tmp_path, mutate=mutate)
    out = tmp_path / "out.json"
    assert R.resolve(str(pp), str(bp), str(out), inv=inv) == 1, what
    err = capsys.readouterr().err
    assert f"   {word} " in err and "pending_covered kept" in err and not out.exists()


def test_resolve_refuses_a_point_still_under_the_new_footprint(tmp_path, capsys):
    def leave_one(r):
        r["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"][0][0] = [50.0, 122.8]   # inside the 0.5 um halo
    bp, pp, inv = setup(tmp_path, edit=leave_one)
    assert R.resolve(str(pp), str(bp), str(tmp_path / "out.json"), inv=inv) == 1
    err = capsys.readouterr().err
    assert "HALO internal_stations[0].bit_sites_um[0][0]" in err and "(station)" in err


def test_resolve_refuses_an_altered_record_a_wrong_before_and_a_further_core_move(tmp_path, capsys):
    def alter(r):
        r["pending_covered"]["items"] = r["pending_covered"]["items"][:1]
    bp, pp, inv = setup(tmp_path, edit=alter)
    assert R.resolve(str(pp), str(bp), str(tmp_path / "o1.json"), inv=inv) == 1
    assert "record altered" in capsys.readouterr().err
    bp, pp, inv = setup(tmp_path)
    other = tmp_path / "other_before.json"
    other.write_text(json.dumps(plan(), indent=2))
    assert R.resolve(str(pp), str(other), str(tmp_path / "o2.json"), inv=lambda *a: copy.deepcopy(INV)) == 1
    assert "not the plan the move started from" in capsys.readouterr().err

    def move_again(r):
        r["partition_types"]["T"]["hard_cores"][0]["origin_um"] = [20.0, 120.0]
    bp, pp, inv = setup(tmp_path, edit=move_again)
    assert R.resolve(str(pp), str(bp), str(tmp_path / "o3.json"), inv=inv) == 1
    assert "CORES PLAN" in capsys.readouterr().err


def test_resolve_refuses_when_an_invariant_cannot_be_computed(tmp_path, capsys):
    bp, pp, inv = setup(tmp_path)

    def boom(raw, path, tn):
        if str(path) == str(pp):
            raise ValueError("explicit tap clk_t49 violates outline/halo/tap spacing")
        return inv(raw, path, tn)
    assert R.resolve(str(pp), str(bp), str(tmp_path / "out.json"), inv=boom) == 1
    assert "INVARIANT PLAN could not be computed" in capsys.readouterr().err


def test_invariant_problems_on_equal_invariants_is_empty():
    assert R.invariant_problems(INV, copy.deepcopy(INV)) == []


def test_chain_order_and_station_ops(tmp_path):
    raw, _rep = pending_plan()
    pc = raw["pending_covered"]
    with pytest.raises(ValueError, match="--station-ops"):
        R.chain_steps(pc, "p.json", "b.json", tmp_path)
    steps = R.chain_steps(pc, "p.json", "b.json", tmp_path, station_ops="ops.json", stem="o.json")
    assert [s[0] for s in steps] == ["tap", "start_stage", "station"]
    assert [Path(s[1][2]).name for s in steps] == ["added_tap_recentre.py", "kv_start_corridor_event.py", "station_move.py"]
    assert "--covered-from" in steps[0][1] and steps[1][1][3:5] == ["start", steps[0][2]]
    assert steps[2][1][3] == steps[1][2] and steps[2][2].endswith("o.json.3_station.json")


def test_run_executes_the_chain_then_verifies(tmp_path, capsys):
    bp, pp, inv = setup(tmp_path)
    pend = json.loads(pp.read_text())
    unrepaired = tmp_path / "pending.json"
    raw, _rep = pending_plan()
    raw["pending_covered"] = pend["pending_covered"]
    unrepaired.write_text(json.dumps(raw))
    seen = []

    def runner(argv, **k):
        seen.append(Path(argv[2]).name)
        nxt = argv[argv.index("--out") + 1] if "--out" in argv else (argv[5] if argv[3] == "start" else argv[4])
        Path(nxt).write_text(json.dumps(pend))                         # every step: the repaired plan (stand-in)
        return types.SimpleNamespace(returncode=0, stdout="", stderr="")
    out = tmp_path / "out.json"
    inv2 = lambda raw_, path, tn: copy.deepcopy(INV)                  # noqa: E731
    rc = R.main(["run", str(unrepaired), "--before", str(bp), "--out", str(out), "--station-ops", "ops.json"],
                runner=runner, inv=inv2)
    assert rc == 0, capsys.readouterr().err
    assert seen == ["added_tap_recentre.py", "kv_start_corridor_event.py", "station_move.py"]
    rcpt = json.loads((tmp_path / "out.json.resolve.json").read_text())
    assert [c["class"] for c in rcpt["chain"]] == ["tap", "start_stage", "station"]


def test_run_stops_at_a_failing_step(tmp_path, capsys):
    bp, pp, _inv = setup(tmp_path)

    def runner(argv, **k):
        return types.SimpleNamespace(returncode=1, stdout="", stderr="covered tap clk_t49 has no legal site")
    out = tmp_path / "out.json"
    rc = R.main(["run", str(pp), "--before", str(bp), "--out", str(out), "--station-ops", "ops.json"], runner=runner)
    assert rc == 1 and not out.exists() and "chain step tap failed" in capsys.readouterr().err
