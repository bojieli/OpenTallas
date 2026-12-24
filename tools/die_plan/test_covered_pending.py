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
def pending_plan(base=None):
    out, rep = HC.apply_moves((base or plan)(), "T", MOVE, defer=True, **KW)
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
INV = {"taps": ["clk_t49", "clk_t50"], "binding": {"clk_t49": ["s0", "s1", "s2"], "clk_t50": ["s3", "s4", "relay:rst_rl_1"]},
       "sinks": 5, "relay_sinks": 1, "reset_depth": 4, "relays": 735}
NO_DN = lambda *a: []                                                  # noqa: E731  DERIVEDNAME stand-in: clean


def resolved(raw):
    """the chain's effect: every covered point moved below A's new footprint (y < 122.5)"""
    r = copy.deepcopy(raw)
    t = r["partition_types"]["T"]
    t["clock"]["taps"][1]["xy"] = [30.0, 115.0]
    t["clock"]["landing_reader_start"]["branches"]["b0"]["stages"][0]["xy_um"] = [40.0, 118.0]
    t["internal_stations"][0]["bit_sites_um"][0][0] = [50.0, 118.0]
    return r


def setup(tmp_path, mutate=None, edit=None, base=None):
    """-> (BEFORE, the repaired plan still carrying the record, an invariant stand-in, the move receipt)"""
    before = (base or plan)()
    bp = tmp_path / "before.json"
    bp.write_text(json.dumps(before))
    raw, _rep = pending_plan(base)
    bsha = hashlib.sha256(bp.read_bytes()).hexdigest()
    raw["pending_covered"] = pc = HC.pending_record(bsha, "T", _rep, 0.5, "moved.json.receipt.json")
    rp = tmp_path / "moved.json.receipt.json"                     # the shape apply_hard_core_move_override writes
    rp.write_text(json.dumps({"defer_covered": True, "pending_covered_id": pc["id"], "plan_in_sha256": bsha,
                              "pending": [dict(d, state="pending") for d in pc["items"]], "report": {"pending_record": pc}}))
    r = resolved(raw)
    if edit:
        edit(r)
    pp = tmp_path / "pending_resolved.json"
    pp.write_text(json.dumps(r))
    after = copy.deepcopy(INV)
    if mutate:
        mutate(after)
    table = {str(bp): INV, str(pp): after}
    return bp, pp, (lambda raw_, path, tn: copy.deepcopy(table[str(path)])), rp


def res(pp, bp, out, inv, rp, dn=NO_DN, chain=()):
    return R.resolve(str(pp), str(bp), str(out), chain=chain, inv=inv, receipt_path=str(rp), dn=dn)


def test_resolve_clears_pending_only_when_every_invariant_holds(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path)
    out = tmp_path / "out.json"
    assert res(pp, bp, out, inv, rp) == 0, capsys.readouterr().err
    new = json.loads(out.read_text())
    assert "pending_covered" not in new
    rc = json.loads((tmp_path / "out.json.resolve.json").read_text())
    assert [i["state"] for i in rc["report"]["items"]] == ["resolved"] * 3
    assert rc["out_sha256"] == hashlib.sha256(out.read_bytes()).hexdigest()
    assert rc["report"]["items"][0]["now_xy_um"] == [30.0, 115.0] and rc["report"]["items"][0]["found"] == "by name"
    assert rc["move_receipt_sha256"] == hashlib.sha256(rp.read_bytes()).hexdigest()
    assert G.pending_covered_findings(new) == []                         # the gate passes the resolved plan
    assert G.pending_covered_findings(str(out)) == []                    # OUT has no sibling move receipt


@pytest.mark.parametrize("what,mutate,word", [
    ("one data sink rebound", lambda a: a["binding"].update({"clk_t49": ["s0", "s1"], "clk_t50": ["s2", "s3", "s4", "relay:rst_rl_1"]}),
     "TAPS"),
    ("tap names", lambda a: a.update(taps=["clk_t50", "clk_t49"]), "TAPS"),
    ("sink count", lambda a: a.update(sinks=6), "TAPS"),
    ("reset depth + 1", lambda a: a.update(reset_depth=5), "DEPTH"),
    ("relay count -10.1 %", lambda a: a.update(relays=660), "RELAYS"),          # 735 x 0.90 = 661.5
    ("relay count +15.1 %", lambda a: a.update(relays=846), "RELAYS"),          # 735 x 1.15 = 845.25
])
def test_resolve_refuses_a_broken_invariant(tmp_path, capsys, what, mutate, word):
    bp, pp, inv, rp = setup(tmp_path, mutate=mutate)
    out = tmp_path / "out.json"
    assert res(pp, bp, out, inv, rp) == 1, what
    err = capsys.readouterr().err
    assert f"   {word} " in err and "pending_covered kept" in err and not out.exists()


def test_resolve_refuses_a_point_still_under_the_new_footprint(tmp_path, capsys):
    def leave_one(r):
        r["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"][0][0] = [50.0, 122.8]   # inside the 0.5 um halo
    bp, pp, inv, rp = setup(tmp_path, edit=leave_one)
    assert res(pp, bp, tmp_path / "out.json", inv, rp) == 1
    err = capsys.readouterr().err
    assert "HALO internal_stations[0].bit_sites_um[0][0]" in err and "(station)" in err


# N1: a deleted covered point is not resolved
def _del_stage(r):
    r["partition_types"]["T"]["clock"]["landing_reader_start"]["branches"]["b0"]["stages"].pop(0)


def _del_reader(r):
    r["partition_types"]["T"]["clock"].pop("landing_reader_start")


def _del_station(r):
    r["partition_types"]["T"].pop("internal_stations")


def _del_tap(r):
    r["partition_types"]["T"]["clock"]["taps"].pop(1)


def _del_station_shift(r):
    sts = r["partition_types"]["T"]["internal_stations"]
    sts[0] = {"conn": "bus:other", "from_um": [10.0, 60.0], "to_um": [190.0, 60.0], "regs_um": [[100.0, 60.0]],
              "bit_sites_um": [[[50.0, 60.0]]]}                       # station 6 deleted, another one now sits at index 0


@pytest.mark.parametrize("edit,cls", [(_del_stage, "start_stage"), (_del_reader, "start_stage"), (_del_station, "station"),
                                      (_del_station_shift, "station"), (_del_tap, "tap")])
def test_resolve_refuses_a_deleted_covered_point(tmp_path, capsys, edit, cls):
    bp, pp, inv, rp = setup(tmp_path, edit=edit)
    assert res(pp, bp, tmp_path / "out.json", inv, rp) == 1
    err = capsys.readouterr().err
    assert f"ITEMS {cls} " in err and "is gone after the repair" in err


CHAIN_OK = [{"class": "start_stage", "rc": 0, "out_sha256": "x"}]


def test_a_sanctioned_start_rederivation_may_change_the_stage_count(tmp_path, capsys):
    def rederived(r):                                                  # kv_start re-derived b0 with ONE stage, outside A
        r["partition_types"]["T"]["clock"]["landing_reader_start"]["branches"]["b0"]["stages"] = [
            {"xy_um": [90.0, 110.0], "raw_reset": "rst"}]
    bp, pp, inv, rp = setup(tmp_path, edit=rederived)
    assert res(pp, bp, tmp_path / "o1.json", inv, rp) == 1             # no re-derivation in this chain: count 2 -> 1 refuses
    assert "without a kv_start_corridor_event start re-derivation" in capsys.readouterr().err
    assert res(pp, bp, tmp_path / "o2.json", inv, rp, chain=CHAIN_OK) == 0, capsys.readouterr().err
    assert res(pp, bp, tmp_path / "o3.json", inv, rp, chain=[dict(CHAIN_OK[0], rc=1)]) == 1   # a failed step sanctions nothing


@pytest.mark.parametrize("edit", [_del_reader,
                                  lambda r: r["partition_types"]["T"]["clock"]["landing_reader_start"]["branches"]["b0"].update(stages=[])])
def test_a_sanctioned_rederivation_still_needs_the_branch_and_its_stages(tmp_path, capsys, edit):
    bp, pp, inv, rp = setup(tmp_path, edit=edit)
    assert res(pp, bp, tmp_path / "o.json", inv, rp, chain=CHAIN_OK) == 1
    assert "ITEMS start_stage" in capsys.readouterr().err


# N3: the record is bound to the move receipt
def test_resolve_refuses_an_edited_and_rehashed_record(tmp_path, capsys):
    def relax(r):
        pc = r["pending_covered"]
        pc["halo_um"] = 0.0
        pc["id"] = HC.pending_id(pc)                                    # re-hashed: the self-hash alone would pass
    bp, pp, inv, rp = setup(tmp_path, edit=relax)
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 1
    assert "not the record the move receipt holds" in capsys.readouterr().err


def test_resolve_refuses_a_dropped_record_while_the_receipt_says_pending(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path, edit=lambda r: r.pop("pending_covered"))
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 1
    assert "the record was dropped" in capsys.readouterr().err


def test_gate_fails_a_move_out_whose_record_was_dropped_by_hand(tmp_path):
    bp, pp, inv, rp = setup(tmp_path)
    moved = tmp_path / "moved.json"                                     # the move tool's OUT, sibling of its receipt
    raw = json.loads(pp.read_text())
    raw.pop("pending_covered")
    moved.write_text(json.dumps(raw))
    fs = G.pending_covered_findings(str(moved))
    assert len(fs) == 1 and fs[0].startswith("FAIL PENDING-COVERED ") and "dropped" in fs[0]


def test_resolve_refuses_an_altered_record_a_wrong_before_a_foreign_receipt_and_a_further_core_move(tmp_path, capsys):
    def alter(r):
        r["pending_covered"]["items"] = r["pending_covered"]["items"][:1]
    bp, pp, inv, rp = setup(tmp_path, edit=alter)
    assert res(pp, bp, tmp_path / "o1.json", inv, rp) == 1
    assert "record altered" in capsys.readouterr().err
    bp, pp, inv, rp = setup(tmp_path)
    other = tmp_path / "other_before.json"
    other.write_text(json.dumps(plan(), indent=2))
    assert res(pp, other, tmp_path / "o2.json", lambda *a: copy.deepcopy(INV), rp) == 1
    assert "not the plan the move started from" in capsys.readouterr().err
    foreign = tmp_path / "foreign.json"
    foreign.write_text(json.dumps({"schema": "x"}))
    assert res(pp, bp, tmp_path / "o2b.json", inv, foreign) == 1
    assert "not an apply_hard_core_move_override --defer-covered receipt" in capsys.readouterr().err

    def move_again(r):
        r["partition_types"]["T"]["hard_cores"][0]["origin_um"] = [20.0, 120.0]
    bp, pp, inv, rp = setup(tmp_path, edit=move_again)
    assert res(pp, bp, tmp_path / "o3.json", inv, rp) == 1
    assert "CORES PLAN" in capsys.readouterr().err


# N4: DERIVEDNAME re-run on the resolved plan
@pytest.mark.parametrize("line", ["FAIL DERIVEDNAME T: stale landing_raw_branches -- 13 chain(s)",
                                  "WARN DERIVEDNAME T not checked: ValueError: x",
                                  "WARN DERIVED summary 3 checked, 1 not checked"])
def test_resolve_refuses_on_derivedname(tmp_path, capsys, monkeypatch, line):
    bp, pp, inv, rp = setup(tmp_path)
    monkeypatch.setattr(R.HC, "derivedname_lines", lambda raw, plan_path, tn, tree=None, sidecar=None, base_path=None: [line])
    assert R.resolve(str(pp), str(bp), str(tmp_path / "o.json"), inv=inv, receipt_path=str(rp)) == 1   # the real dn wiring
    err = capsys.readouterr().err
    assert "   DERIVEDNAME " in err and line in err


def test_resolve_passes_a_clean_derivedname_through_the_real_wiring(tmp_path, capsys, monkeypatch):
    bp, pp, inv, rp = setup(tmp_path)
    seen = {}

    def lines(raw, plan_path, tn, tree=None, sidecar=None, base_path=None):
        seen.update(tn=tn, base=base_path, has_record="pending_covered" in raw, beside=Path(plan_path).parent == pp.parent)
        return ["WARN RSTREACH other: info"]
    monkeypatch.setattr(R.HC, "derivedname_lines", lines)
    assert R.resolve(str(pp), str(bp), str(tmp_path / "o.json"), inv=inv, receipt_path=str(rp)) == 0, capsys.readouterr().err
    assert seen == {"tn": "T", "base": str(bp), "has_record": False, "beside": True}


def test_resolve_refuses_when_an_invariant_cannot_be_computed(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path)

    def boom(raw, path, tn):
        if str(path) == str(pp):
            raise ValueError("explicit tap clk_t49 violates outline/halo/tap spacing")
        return inv(raw, path, tn)
    assert res(pp, bp, tmp_path / "out.json", boom, rp) == 1
    assert "INVARIANT PLAN could not be computed" in capsys.readouterr().err


def test_invariant_problems_on_equal_invariants_is_empty():
    assert R.invariant_problems(INV, copy.deepcopy(INV)) == []


# N2 + X12 / X13: the REAL solver on a real kv3_pv type (soft, tap_mode unset: relays are tap sinks)
KV_PLAN = HERE.parents[1] / "physical" / "die_plan" / "qwen_kvsys" / "die_plan.json"


@pytest.mark.skipif(not KV_PLAN.is_file(), reason="physical/die_plan/qwen_kvsys/die_plan.json not in this checkout")
def test_real_solver_on_kv3_pv_v3():
    import reset_tree as RT
    import schema as S
    import taps as TP
    raw = json.loads(KV_PLAN.read_text())
    t = raw["partition_types"]["kv3_pv_v3"]
    assert not t.get("hard") and (t.get("clock") or {}).get("tap_mode") != "explicit"
    inv = R.invariants(raw, str(KV_PLAN), "kv3_pv_v3")
    P = S.Plan(raw, str(KV_PLAN))
    T = RT.for_type(P, "kv3_pv_v3")
    assert inv["taps"] == [n for n, _x, _y in S.tap_grid(P, "kv3_pv_v3")] and len(inv["taps"]) > 1
    assert inv["sinks"] == len(TP.sink_sites(P, "kv3_pv_v3")) > 0
    assert inv["reset_depth"] == T["depth"] > 0 and inv["relays"] == len(T["relays"]) == inv["relay_sinks"] > 0
    bound = [x for v in inv["binding"].values() for x in v]
    assert len(bound) == len(set(bound)) == inv["sinks"] + inv["relay_sinks"]              # every sink bound exactly once
    assert {x for x in bound if x.startswith("relay:")} == {f"relay:{r['name']}" for r in T["relays"]}
    assert R.invariant_problems(inv, R.invariants(raw, str(KV_PLAN), "kv3_pv_v3")) == []    # deterministic
    # one more sink: the real solver sees it and TAPS refuses
    raw2 = copy.deepcopy(raw)
    ck = raw2["partition_types"]["kv3_pv_v3"].setdefault("clock", {})
    ck["sink_sites_um"] = list(ck.get("sink_sites_um") or []) + [[10.0, 10.0]]
    inv2 = R.invariants(raw2, str(KV_PLAN), "kv3_pv_v3")
    assert inv2["sinks"] == inv["sinks"] + 1
    assert any(x.startswith("TAPS data sink count") for x in R.invariant_problems(inv, inv2))
    # COORD 12-22 on real data: one hard core moved alone re-solves the reset tree (relays re-sited / added, relay sinks
    # rebound, no data sink rebound); within the bounds that passes, and every changed relay is listed
    raw3 = copy.deepcopy(raw)
    h = next(x for x in raw3["partition_types"]["kv3_pv_v3"]["hard_cores"] if x["inst"] == "pvg0_p1")
    h["origin_um"] = [h["origin_um"][0], round(h["origin_um"][1] + 27.0, 6)]
    inv3 = R.invariants(raw3, str(KV_PLAN), "kv3_pv_v3")
    d = R.invariant_diff(inv, inv3)
    assert inv3["relays"] != inv["relays"] and d["data_sinks_rebound"] == 0 and d["relay_sinks_rebound"] > 0
    assert len(d["relays_changed"]) == d["relays_added_n"] + d["relays_removed_n"] + d["relays_resited_n"] > 0
    assert R.invariant_problems(inv, inv3) == []                       # measured: 209 -> 226 relays (+8.1 %), depth 12 -> 12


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
    st = steps[1][1]                                                   # only the pending START branch is re-derived
    assert st[st.index("--branches") + 1] == "landing_reader_start.b0"


def test_refusal_detail_names_rebound_sinks_and_relay_changes(tmp_path, capsys):
    def mutate(a):                                                     # one DATA sink rebound (refuses) + a relay rebind
        a["binding"].update({"clk_t49": ["s0", "s1", "relay:rst_rl_1"], "clk_t50": ["s2", "s3", "s4"]})
        a["relays"] = 736
    bp, pp, inv, rp = setup(tmp_path, mutate=mutate)
    base = inv

    def inv2(raw, path, tn):
        d = base(raw, path, tn)
        d["relay_sites"] = {"rst_rl_1": [1.0, 1.0]} if str(path) == str(bp) else {"rst_rl_1": [2.0, 1.0], "rst_rl_9": [3.0, 3.0]}
        return d
    assert res(pp, bp, tmp_path / "o.json", inv2, rp) == 1
    err = capsys.readouterr().err
    assert "TAPS 2 tap(s) bound to another DATA sink set" in err
    assert "DETAIL (not a separate check) sinks rebound 2 (data 1, relay 1)" in err
    assert "['s2', 'clk_t49', 'clk_t50']" in err and "relays +1 -0 re-sited 1" in err and "rst_rl_9" in err


# ------------------------------------------------------------------------------------------------ COORD ruling 12-22 (option c)
def relay_inv(n, depth=4, names=None, relay_sinks=None):
    """invariants with n named relays u_rl_000.. and the relay sinks bound to clk_t50 (data sinks as INV)"""
    names = names if names is not None else [f"u_rl_{i:03d}" for i in range(n)]
    d = copy.deepcopy(INV)
    d.update(relays=n, reset_depth=depth, relay_sites={k: [float(i), 1.0] for i, k in enumerate(names)},
             relay_depth={k: 1 + i % depth for i, k in enumerate(names)}, relay_sinks=n if relay_sinks is None else relay_sinks)
    d["binding"] = {"clk_t49": ["s0", "s1", "s2"], "clk_t50": ["s3", "s4"] + [f"relay:{k}" for k in names]}
    return d


@pytest.mark.parametrize("n1,ok", [(900, True), (899, False), (1150, True), (1151, False), (1000, True)])
def test_relay_count_bounds_are_inclusive_at_minus_10_and_plus_15_percent(n1, ok):
    probs = R.invariant_problems(relay_inv(1000), relay_inv(n1))
    assert (probs == []) is ok, probs
    if not ok:
        assert probs[0].startswith("RELAYS reset relay count 1000 -> ") and "first offending relay: u_rl_" in probs[0]


def test_relay_count_first_offender_is_named():
    few = R.invariant_problems(relay_inv(1000), relay_inv(899))         # u_rl_899.. removed: the first is u_rl_899
    assert "first offending relay: u_rl_899 (removed)" in few[0]
    many = R.invariant_problems(relay_inv(1000), relay_inv(1151))       # u_rl_1000.. added
    assert "first offending relay: u_rl_1000 (added)" in many[0]


def test_depth_may_not_grow_and_the_deepest_relay_is_named():
    b, a = relay_inv(100, depth=4), relay_inv(100, depth=5)
    probs = R.invariant_problems(b, a)
    assert len(probs) == 1 and probs[0].startswith("DEPTH reset tree depth 4 -> 5 (may not grow); first offending relay: u_rl_")
    deep = sorted(k for k, v in a["relay_depth"].items() if v > 4)
    assert probs[0].endswith(deep[0])
    assert R.invariant_problems(b, relay_inv(100, depth=3)) == []          # shallower is fine
    assert R.invariant_problems(b, a, {"depth_may_grow": True}) == []    # CLI override


def test_relay_rebind_and_a_stable_tap_names_freeze_do_not_refuse_taps():
    b = relay_inv(100)
    moved = copy.deepcopy(b)                                           # relays re-solved onto the other tap
    moved["binding"] = {"clk_t49": ["s0", "s1", "s2", "relay:u_rl_000"], "clk_t50": ["s3", "s4"] + [f"relay:u_rl_{i:03d}" for i in range(1, 100)]}
    assert R.invariant_problems(b, moved) == []
    frozen = relay_inv(100, relay_sinks=0)                             # tap_mode explicit: no relay sinks in the binding
    frozen["binding"] = {"clk_t49": ["s0", "s1", "s2"], "clk_t50": ["s3", "s4"]}
    assert R.invariant_problems(b, frozen) == []


def test_bounds_have_one_home_and_cli_overrides(tmp_path, capsys):
    assert (R.RELAY_COUNT_MIN_FRAC, R.RELAY_COUNT_MAX_FRAC, R.DEPTH_MAY_GROW) == (0.90, 1.15, False)
    assert R.BOUNDS == {"relay_count_min_frac": 0.90, "relay_count_max_frac": 1.15, "depth_may_grow": False, "accept_rebind": []}
    assert R.invariant_problems(relay_inv(1000), relay_inv(899), {"relay_count_min_frac": 0.80}) == []
    bp, pp, _inv, rp = setup(tmp_path)
    table = {str(bp): relay_inv(1000), str(pp): relay_inv(899)}
    inv = lambda raw, path, tn: copy.deepcopy(table[str(path)])         # noqa: E731
    args = ["verify", str(pp), "--before", str(bp), "--receipt", str(rp)]
    assert R.main(args, inv=inv, dn=NO_DN) == 1
    assert "outside [0.9, 1.15]" in capsys.readouterr().err
    out = tmp_path / "o.json"
    assert R.main(args + ["--relay-count-min-frac", "0.85", "--bounds-reason", "test", "--out", str(out)], inv=inv, dn=NO_DN) == 0
    rc = json.loads((tmp_path / "o.json.resolve.json").read_text())
    assert rc["report"]["invariants"]["bounds"]["relay_count_min_frac"] == 0.85
    ch = rc["report"]["invariants"]["diff"]["relays_changed"]
    assert len(ch) == 101 and {c["kind"] for c in ch} == {"removed"}       # every changed relay listed, not a sample
    assert ch[0] == {"name": "u_rl_899", "kind": "removed", "before_xy": [899.0, 1.0], "after_xy": None}


def test_run_executes_the_chain_then_verifies(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path)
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
    rc = R.main(["run", str(unrepaired), "--before", str(bp), "--receipt", str(rp), "--out", str(out), "--station-ops", "ops.json"],
                runner=runner, inv=inv2, dn=NO_DN)
    assert rc == 0, capsys.readouterr().err
    assert seen == ["added_tap_recentre.py", "kv_start_corridor_event.py", "station_move.py"]
    rcpt = json.loads((tmp_path / "out.json.resolve.json").read_text())
    assert [c["class"] for c in rcpt["chain"]] == ["tap", "start_stage", "station"]


def test_run_stops_at_a_failing_step(tmp_path, capsys):
    bp, pp, _inv, rp = setup(tmp_path)

    def runner(argv, **k):
        return types.SimpleNamespace(returncode=1, stdout="", stderr="covered tap clk_t49 has no legal site")
    out = tmp_path / "out.json"
    rc = R.main(["run", str(pp), "--before", str(bp), "--receipt", str(rp), "--out", str(out), "--station-ops", "ops.json"],
                runner=runner)
    assert rc == 1 and not out.exists() and "chain step tap failed" in capsys.readouterr().err


# ------------------------------------------------------------------------------------------------ 5. inert guards of #609
def test_run_check_does_not_inherit_a_pending_line_from_a_pending_base(tmp_path, monkeypatch, capsys):
    """the pending_never_inherited CALL inside run_check (not only the helper): base and row both pending"""
    import pre_diff as PD
    tree = toy_tree(tmp_path / "t")
    p = toy_plan(tmp_path, True)
    base_lines = [x for x in G.check(tree, p, skip=("TAPREBIND", "ASBUILT")) if x.startswith("FAIL ")]
    assert any(x.startswith("FAIL PENDING-COVERED") for x in base_lines)

    class Base:
        def __init__(self, *a, **k):
            pass

        def result(self):
            return list(base_lines), "stub base"
    monkeypatch.setattr(PD, "BaseRun", Base)
    monkeypatch.setenv("OT_PRE_RECORD_DIR", str(tmp_path / "rec"))
    monkeypatch.setenv("OT_PRE_LANE_CAP", "0")
    j = tmp_path / "pre.json"
    rc = G.main(["check", "--tree", str(tree), "--plan", str(p), "--base", str(p), "--skip", "TAPREBIND", "--skip", "ASBUILT",
                 "--json", str(j)])
    out = capsys.readouterr().out
    rec = json.loads(j.read_text())
    assert rc == 1 and "PLAN-GATE-PRE FAIL" in out
    assert any(x.startswith("FAIL PENDING-COVERED") for x in rec["findings"])
    assert not any("PENDING-COVERED" in x for x in rec["inherited"])


def test_tap_name_fallback_only_for_deferred_taps(tmp_path, monkeypatch):
    """`if not pending_taps: raise`: with --defer-covered but no deferred TAP, a tap_grid ValueError is not absorbed"""
    p = plan()
    t = p["partition_types"]["T"]
    t["clock"]["taps"] = [t["clock"]["taps"][0], t["clock"]["taps"][2]]   # no covered tap row; stage + station still covered
    m = stub_schema()
    m.tap_grid = lambda P, tn: (_ for _ in ()).throw(ValueError("taps.explicit_taps: some other illegal tap"))  \
        if P.types[tn]["hard_cores"][0]["origin_um"] == [20.0, 123.0] else [("clk_t50", 150.0, 150.0)]
    monkeypatch.setitem(sys.modules, "schema", m)
    monkeypatch.setitem(sys.modules, "derived_drop", stub_dd([]))
    pin = tmp_path / "plan.json"
    pin.write_text(json.dumps(p))
    with pytest.raises(ValueError, match="some other illegal tap"):
        HC.main([str(pin), str(tmp_path / "out.json"), "--type", "T", "--move", "A=0,-27", "--why", "t", "--defer-covered"])
    assert not (tmp_path / "out.json").exists()


@pytest.mark.parametrize("pc,count", [({}, "0 unresolved"), ({"id": "f" * 64, "type": "T"}, "0 unresolved"),
                                      ({"items": []}, "0 unresolved")])
def test_gate_edge_shapes_still_fail(pc, count):
    raw = plan()
    raw["pending_covered"] = pc
    fs = G.pending_covered_findings(raw)
    assert len(fs) == 1 and fs[0].startswith("FAIL PENDING-COVERED ") and count in fs[0]


# ------------------------------------------------------------------------------------------------ COORD 12-22: no silent loosening
def _loose_setup(tmp_path):
    bp, pp, _inv, rp = setup(tmp_path)
    table = {str(bp): relay_inv(1000), str(pp): relay_inv(899)}
    return bp, pp, rp, (lambda raw, path, tn: copy.deepcopy(table[str(path)]))


@pytest.mark.parametrize("flag", [["--relay-count-min-frac", "0.85"], ["--relay-count-max-frac", "1.2"], ["--depth-may-grow"]])
def test_a_looser_override_without_a_reason_refuses(tmp_path, capsys, flag):
    bp, pp, rp, inv = _loose_setup(tmp_path)
    out = tmp_path / "o.json"
    assert R.main(["verify", str(pp), "--before", str(bp), "--receipt", str(rp), "--out", str(out), *flag], inv=inv, dn=NO_DN) == 2
    assert "need --bounds-reason" in capsys.readouterr().err and not out.exists()


def test_a_tighter_override_needs_no_reason(tmp_path, capsys):
    assert R.loosened({"relay_count_min_frac": 0.95, "relay_count_max_frac": 1.10}) == []
    bp, pp, rp, inv = _loose_setup(tmp_path)
    assert R.main(["verify", str(pp), "--before", str(bp), "--receipt", str(rp), "--relay-count-min-frac", "0.95"],
                  inv=inv, dn=NO_DN) == 1                               # judged (and refused on the count), not a usage refusal
    assert "need --bounds-reason" not in capsys.readouterr().err


@pytest.fixture
def allow_file(tmp_path, monkeypatch):
    """the COORD allow file, pointed at a scratch path (the tests never read the hub's)"""
    f = tmp_path / "LOOSENED-ALLOW.tsv"
    monkeypatch.setenv("OT_LOOSEN_ALLOW", str(f))
    return f


def test_a_loosened_resolve_is_loud_receipted_and_blocked_by_the_gate(tmp_path, capsys, allow_file):
    bp, pp, rp, inv = _loose_setup(tmp_path)
    out = tmp_path / "o.json"
    assert R.main(["verify", str(pp), "--before", str(bp), "--receipt", str(rp), "--out", str(out), "--relay-count-min-frac", "0.85",
                   "--bounds-reason", "P16 a3: reach relays re-solved, COORD ok 12-22"], inv=inv, dn=NO_DN) == 0
    o = capsys.readouterr().out
    assert "BOUNDS LOOSENED: relay_count_min_frac 0.85 < 0.9 -- reason: P16 a3" in o
    rc = json.loads((tmp_path / "o.json.resolve.json").read_text())
    assert rc["loosened"] is True and rc["bounds"]["relay_count_min_frac"] == 0.85 and rc["bounds_reason"].startswith("P16 a3")
    sha = hashlib.sha256(out.read_bytes()).hexdigest()
    fs = G.pending_covered_findings(str(out))                          # no allow file: FAIL (blocking)
    assert len(fs) == 1 and fs[0].startswith("FAIL PENDING-COVERED-LOOSENED plan:") and "0.85" in fs[0] and sha in fs[0]
    assert fs[0].startswith(G.SCOPE_KEEP) and GP.token_class(fs[0].split()[1]) is None   # kept by --types; not report-only
    allow_file.write_text(f"# COORD allow list\n{'0' * 64} COORD 12-22 another plan\n")
    fs = G.pending_covered_findings(str(out))                          # a non-matching sha: still FAIL
    assert fs[0].startswith("FAIL PENDING-COVERED-LOOSENED plan:")
    allow_file.write_text(f"{sha}\n")                                  # the sha without a COORD ref allows nothing
    assert G.pending_covered_findings(str(out))[0].startswith("FAIL PENDING-COVERED-LOOSENED plan:")
    allow_file.write_text(f"{sha} COORD 12-22 P16 a3 loosen ok  # registered by KV-PV-REBUILD\n")
    fs = G.pending_covered_findings(str(out))                          # the plan's sha + a ref: WARN naming the ref
    assert len(fs) == 1 and fs[0].startswith("WARN PENDING-COVERED-LOOSENED plan:")
    assert "allowed by COORD (COORD 12-22 P16 a3 loosen ok)" in fs[0] and fs[0].startswith(G.SCOPE_KEEP)


def test_a_loosened_fail_is_never_inherited_by_pre_diff():
    import pre_diff as PD
    line = "FAIL PENDING-COVERED-LOOSENED plan: resolved ... not in the COORD allow file"
    d = G.pending_never_inherited(PD.diff([line], [line]))
    assert d["new"] == [line] and d["inherited"] == []


def test_a_default_resolve_is_not_loosened_and_not_warned(tmp_path):
    bp, pp, inv, rp = setup(tmp_path)
    out = tmp_path / "o.json"
    assert res(pp, bp, out, inv, rp) == 0
    assert json.loads((tmp_path / "o.json.resolve.json").read_text())["loosened"] is False
    assert G.pending_covered_findings(str(out)) == []


def test_library_resolve_cannot_loosen_silently(tmp_path, capsys):
    bp, pp, rp, inv = _loose_setup(tmp_path)
    assert R.resolve(str(pp), str(bp), str(tmp_path / "o.json"), inv=inv, receipt_path=str(rp), dn=NO_DN,
                     bounds={"depth_may_grow": True}) == 2
    assert "need --bounds-reason" in capsys.readouterr().err


# ------------------------------------------------------------------------------------------------ #614 review round 1
# F1: a lost station register is not resolved
def test_station_identity_refuses_a_lost_added_or_reshaped_register():
    st = lambda conn, n, bits=1, face=0: {"conn": conn, "regs_um": [[float(i), 1.0] for i in range(n)],   # noqa: E731
                                          "bit_sites_um": [[[0.0, 0.0]] * bits for _ in range(n)],
                                          "face_bit_sites_um": [[0.0, 0.0]] * face}
    mk = lambda *s: {"partition_types": {"T": {"internal_stations": list(s)}}}                             # noqa: E731
    b = mk(st("bus:a", 5), st("bus:a", 5), st("bus:b", 3, face=2))
    assert R.station_problems(copy.deepcopy(b), b, "T") == []
    moved = copy.deepcopy(b)
    moved["partition_types"]["T"]["internal_stations"][0]["regs_um"][2] = [9.0, 9.0]                       # moved: same identity
    assert R.station_problems(moved, b, "T") == []
    for edit, word in ((lambda s: s[0]["regs_um"].pop(2), "registers 5 -> 4"),
                       (lambda s: s[2]["regs_um"].append([7.0, 7.0]), "registers 3 -> 4"),
                       (lambda s: s[1]["bit_sites_um"][0].pop(), "bit sites per register"),
                       (lambda s: s[2]["face_bit_sites_um"].pop(), "face bit sites 2 -> 1"),
                       (lambda s: s.pop(1), "3 internal stations on BEFORE, 2 now"),                 # a same-conn neighbour
                       (lambda s: s.__setitem__(2, dict(s[2], conn="bus:c")), "conn 'bus:b' -> 'bus:c'")):
        c = copy.deepcopy(b)
        edit(c["partition_types"]["T"]["internal_stations"])
        probs = R.station_problems(c, b, "T")
        assert len(probs) == 1 and probs[0].startswith("STATIONS T:") and word in probs[0], (word, probs)


def test_resolve_refuses_a_lost_station_register(tmp_path, capsys):
    def add_reg(r):                                                    # an extra register on the pending station
        r["partition_types"]["T"]["internal_stations"][0]["regs_um"].append([100.0, 60.0])
    bp, pp, inv, rp = setup(tmp_path, edit=add_reg)
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 1
    assert "STATIONS T: internal_stations[0] (bus:s6) changed identity" in capsys.readouterr().err


@pytest.mark.skipif(not KV_PLAN.is_file(), reason="physical/die_plan/qwen_kvsys/die_plan.json not in this checkout")
def test_review_probe_a_deleted_pending_register_on_real_kv3_pv_v3():
    """the #614 review probe (probe_reg.py): station 4 of kv3_pv_v3 loses its pending register regs_um[2]; ITEMS alone and the
    real TAPS / DEPTH / RELAYS solver all pass it -- STATIONS refuses"""
    raw = json.loads(KV_PLAN.read_text())
    tn = "kv3_pv_v3"
    sts = raw["partition_types"][tn]["internal_stations"]
    k, j = 4, 2
    path = f"internal_stations[{k}].regs_um[{j}]"
    item = {"class": "station", "path": path, "name": str(sts[k]["conn"]), "xy_um": R._at(raw, tn, path)}
    clean = copy.deepcopy(raw)
    clean["partition_types"][tn]["internal_stations"][k]["regs_um"].pop(j)
    assert R.item_problems(clean, tn, [item], (), raw)[0] == []        # the path now names the next register: blind
    assert R.invariant_problems(R.invariants(raw, str(KV_PLAN), tn), R.invariants(clean, str(KV_PLAN), tn)) == []   # blind
    probs = R.station_problems(clean, raw, tn)
    assert len(probs) == 1 and f"internal_stations[{k}]" in probs[0] and f"registers {len(sts[k]['regs_um'])} -> " in probs[0]
    whole = copy.deepcopy(raw)
    whole["partition_types"][tn]["internal_stations"].pop(k)
    assert R.station_problems(whole, raw, tn)[0].startswith(f"STATIONS {tn}: {len(sts)} internal stations on BEFORE")


# F2: non-finite / out-of-range overrides refuse
@pytest.mark.parametrize("flag", [["--relay-count-min-frac", "nan"], ["--relay-count-max-frac", "nan"], ["--relay-count-min-frac", "inf"],
                                  ["--relay-count-max-frac", "inf"], ["--relay-count-min-frac", "-0.1"], ["--relay-count-min-frac", "0"],
                                  ["--relay-count-min-frac", "1.1"], ["--relay-count-max-frac", "0.9"], ["--relay-count-max-frac", "2.5"]])
def test_a_non_finite_or_out_of_range_bound_refuses(tmp_path, capsys, flag):
    bp, pp, rp, inv = _loose_setup(tmp_path)
    out = tmp_path / "o.json"
    rc = R.main(["verify", str(pp), "--before", str(bp), "--receipt", str(rp), "--out", str(out), "--bounds-reason", "x", *flag],
                inv=inv, dn=NO_DN)
    assert rc == 2 and not out.exists() and "need finite numbers with 0 < min <= 1 <= max <= 2" in capsys.readouterr().err


def test_bounds_problems_accepts_the_valid_range():
    assert R.bounds_problems(None) == [] and R.bounds_problems({"relay_count_min_frac": 1.0, "relay_count_max_frac": 2.0}) == []
    assert R.bounds_problems({"relay_count_min_frac": float("nan")}) and R.bounds_problems({"depth_may_grow": "yes"})
    assert R.bounds_problems({"relay_count_min_frac": True})            # a bool is not a number here


def test_library_resolve_refuses_nan(tmp_path, capsys):
    bp, pp, rp, inv = _loose_setup(tmp_path)
    assert R.resolve(str(pp), str(bp), str(tmp_path / "o.json"), inv=inv, receipt_path=str(rp), dn=NO_DN,
                     bounds={"relay_count_min_frac": float("nan")}) == 2


# F3: the loosened mark travels with the plan
def _loosened_out(tmp_path):
    bp, pp, rp, inv = _loose_setup(tmp_path)
    out = tmp_path / "o.json"
    assert R.main(["verify", str(pp), "--before", str(bp), "--receipt", str(rp), "--out", str(out), "--relay-count-min-frac", "0.85",
                   "--bounds-reason", "P16 a3"], inv=inv, dn=NO_DN) == 0
    return out


def test_a_loosened_out_carries_the_mark_and_a_copy_without_its_receipt_still_fails(tmp_path, allow_file):
    out = _loosened_out(tmp_path)
    raw = json.loads(out.read_text())
    m = raw["covered_resolve_loosened"]
    assert m["reason"] == "P16 a3" and m["bounds"]["relay_count_min_frac"] == 0.85 and m["loosened"] == ["relay_count_min_frac 0.85 < 0.9"]
    copy_ = tmp_path / "promoted" / "die_plan.json"                       # promoted / renamed, no .resolve.json beside it
    copy_.parent.mkdir()
    copy_.write_bytes(out.read_bytes())
    fs = G.pending_covered_findings(str(copy_))
    assert len(fs) == 1 and fs[0].startswith("FAIL PENDING-COVERED-LOOSENED plan:") and "covered_resolve_loosened in the plan" in fs[0]
    assert G.pending_covered_findings(raw)[0].startswith("FAIL PENDING-COVERED-LOOSENED")   # a dict plan: no sha, FAIL
    sha = hashlib.sha256(copy_.read_bytes()).hexdigest()
    allow_file.write_text(f"{sha}\tCOORD 12-22 promoted copy\n")          # TAB separator accepted
    assert G.pending_covered_findings(str(copy_))[0].startswith("WARN PENDING-COVERED-LOOSENED plan:")
    import subprocess
    chk = subprocess.run([sys.executable, "-I", "-c", "import json, sys; sys.path.insert(0, sys.argv[1]); import schema as S; "
                          "e = []; S._check(json.load(open(sys.argv[2]))['covered_resolve_loosened'], "
                          "S.SCHEMA['properties']['covered_resolve_loosened'], '$.x', e); print(json.dumps(e))",
                          str(HERE), str(out)], capture_output=True, text=True, check=True)
    assert json.loads(chk.stdout) == []


def test_a_default_out_carries_no_mark(tmp_path):
    bp, pp, inv, rp = setup(tmp_path)
    out = tmp_path / "o.json"
    assert res(pp, bp, out, inv, rp) == 0
    assert "covered_resolve_loosened" not in json.loads(out.read_text())


# nits: the allow file
def test_allow_file_not_utf8_fails_closed_without_a_crash(tmp_path, allow_file):
    out = _loosened_out(tmp_path)
    allow_file.write_bytes(b"\xff\xfe" + hashlib.sha256(out.read_bytes()).hexdigest().encode() + b" COORD\n")
    fs = G.pending_covered_findings(str(out))
    assert fs[0].startswith("FAIL PENDING-COVERED-LOOSENED plan:")


def test_a_plan_edited_after_listing_fails_again(tmp_path, allow_file):
    """A8: the allow keys on the plan FILE's sha256 (not the receipt's out_sha256)"""
    out = _loosened_out(tmp_path)
    allow_file.write_text(f"{hashlib.sha256(out.read_bytes()).hexdigest()} COORD 12-22 ok\n")
    assert G.pending_covered_findings(str(out))[0].startswith("WARN ")
    out.write_text(out.read_text().replace('"P16 a3"', '"P16 a3 (edited)"'))
    assert G.pending_covered_findings(str(out))[0].startswith("FAIL PENDING-COVERED-LOOSENED")


# inert mutations of the review: E1 E4 E6 E8 L2 L10 (E5 is in test_kv_start_branches.py)
def test_e1_receipt_of_another_plan_in_refuses(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path)
    r = json.loads(rp.read_text())
    r["plan_in_sha256"] = "1" * 64                                      # the record still names BEFORE: only the receipt differs
    rp.write_text(json.dumps(r))
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 1
    assert "receipt 111111111111" in capsys.readouterr().err


def test_e4_a_derivedname_judge_that_cannot_run_refuses(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path)

    def boom(*a):
        raise RuntimeError("derived_drop crashed")
    assert res(pp, bp, tmp_path / "o.json", inv, rp, dn=boom) == 1
    assert "DERIVEDNAME could not be checked: RuntimeError" in capsys.readouterr().err


def test_e6_only_a_start_step_sanctions_a_start_rederivation(tmp_path, capsys):
    def rederived(r):
        r["partition_types"]["T"]["clock"]["landing_reader_start"]["branches"]["b0"]["stages"] = [{"xy_um": [90.0, 110.0], "raw_reset": "rst"}]
    bp, pp, inv, rp = setup(tmp_path, edit=rederived)
    other = [{"class": "tap", "rc": 0, "out_sha256": "x"}, {"class": "station", "rc": 0, "out_sha256": "y"}]
    assert res(pp, bp, tmp_path / "o.json", inv, rp, chain=other) == 1
    assert "without a kv_start_corridor_event start re-derivation" in capsys.readouterr().err


def test_e8_before_invariants_that_cannot_be_computed_refuse(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path)

    def boom(raw, path, tn):
        if str(path) == str(bp):
            raise ValueError("BEFORE tap rules raise")
        return inv(raw, path, tn)
    assert res(pp, bp, tmp_path / "o.json", boom, rp) == 1
    assert "INVARIANT BEFORE could not be computed" in capsys.readouterr().err


def test_l2_a_loosened_run_without_a_reason_refuses_before_the_chain(tmp_path, capsys):
    bp, pp, _inv, rp = setup(tmp_path)
    ran = []

    def runner(argv, **k):
        ran.append(argv)
        return types.SimpleNamespace(returncode=0, stdout="", stderr="")
    rc = R.main(["run", str(pp), "--before", str(bp), "--receipt", str(rp), "--out", str(tmp_path / "o.json"), "--station-ops", "ops.json",
                 "--depth-may-grow"], runner=runner)
    assert rc == 2 and ran == [] and not list(tmp_path.glob("o.json.*"))


def test_l10_a_blank_reason_is_no_reason(tmp_path, capsys):
    bp, pp, rp, inv = _loose_setup(tmp_path)
    rc = R.main(["verify", str(pp), "--before", str(bp), "--receipt", str(rp), "--relay-count-min-frac", "0.85", "--bounds-reason", "   "],
                inv=inv, dn=NO_DN)
    assert rc == 2 and "need --bounds-reason" in capsys.readouterr().err


# ------------------------------------------------------------------------------------------------ #614 review round 2 (COORD)
def _five(conn="bus:a", launch="u_l", capture="u_c", bits=False):
    regs = [[10.0 * i, 1.0] for i in range(5)]
    e = {"conn": conn, "launch": launch, "capture": capture, "regs_um": regs}
    if bits:
        e["bit_sites_um"] = [[[10.0 * i, 2.0], [10.0 * i, 3.0]] for i in range(5)]
    return {"partition_types": {"T": {"internal_stations": [e]}}}


def _regs(p):
    return p["partition_types"]["T"]["internal_stations"][0]["regs_um"]


def test_stations_refuse_coincident_registers():
    b = _five()
    dup = copy.deepcopy(b)                                           # the review's case: regs[2] dropped, regs[1] duplicated
    _regs(dup)[2] = list(_regs(dup)[1])
    assert R.station_problems(dup, b, "T")
    both = copy.deepcopy(b)                                          # two registers moved onto ONE new site (count kept)
    _regs(both)[1] = [55.0, 9.0]
    _regs(both)[3] = [55.0, 9.0]
    p = R.station_problems(both, b, "T")
    assert len(p) == 1 and "1 pair(s) of registers share a site (BEFORE 0): two or more registers on one site" in p[0]
    apart = copy.deepcopy(b)                                         # moved onto two distinct new sites: fine
    _regs(apart)[1] = [55.0, 9.0]
    _regs(apart)[3] = [65.0, 9.0]
    assert R.station_problems(apart, b, "T") == []


def test_stations_refuse_coincident_bit_sites():
    b = _five(bits=True)
    c = copy.deepcopy(b)
    c["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"][2][1] = [77.0, 7.0]
    c["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"][4][0] = [77.0, 7.0]
    p = R.station_problems(c, b, "T")
    assert len(p) == 1 and "two or more bit sites on one site" in p[0]


def test_stations_refuse_a_swapped_register_order():
    b = _five()
    s = copy.deepcopy(b)
    _regs(s)[1], _regs(s)[2] = _regs(s)[2], _regs(s)[1]
    p = R.station_problems(s, b, "T")
    assert len(p) == 1 and "regs_um[1] sits on the BEFORE site of regs_um[2]" in p[0] and "register order changed" in p[0]


@pytest.mark.parametrize("key", ["launch", "capture"])
def test_stations_refuse_a_renamed_launch_or_capture(key):
    b = _five()
    c = copy.deepcopy(b)
    c["partition_types"]["T"]["internal_stations"][0][key] = "u_other"
    p = R.station_problems(c, b, "T")
    assert len(p) == 1 and f"{key} 'u_{key[0]}' -> 'u_other'" in p[0]


def test_the_receipt_states_what_stations_judges(tmp_path):
    bp, pp, inv, rp = setup(tmp_path)
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 0
    rc = json.loads((tmp_path / "o.json.resolve.json").read_text())
    assert rc["report"]["stations_judged"] == R.STATIONS_JUDGES
    assert all(w in R.STATIONS_JUDGES for w in ("conn, launch, capture", "distinct sites", "register order"))


# the three inert mutations of round 2
def test_l2b_bad_bounds_refuse_in_main_before_the_chain(tmp_path):
    bp, pp, _inv, rp = setup(tmp_path)
    ran = []

    def runner(argv, **k):
        ran.append(argv)
        return types.SimpleNamespace(returncode=0, stdout="", stderr="")
    rc = R.main(["run", str(pp), "--before", str(bp), "--receipt", str(rp), "--out", str(tmp_path / "o.json"), "--station-ops", "ops.json",
                 "--relay-count-min-frac", "nan"], runner=runner)
    assert rc == 2 and ran == [] and not list(tmp_path.glob("o.json.*"))


def test_f3c_the_sibling_receipt_net_fails_a_plan_whose_mark_was_dropped(tmp_path, allow_file):
    out = _loosened_out(tmp_path)
    raw = json.loads(out.read_text())
    raw.pop("covered_resolve_loosened")                              # dropped by hand; the receipt is still beside the plan
    out.write_text(json.dumps(raw, indent=1) + "\n")
    fs = G.pending_covered_findings(str(out))
    assert len(fs) == 1 and fs[0].startswith("FAIL PENDING-COVERED-LOOSENED plan:") and "(receipt o.json.resolve.json)" in fs[0]


@pytest.mark.parametrize("mark", [False, {}, [], "", 0])
def test_f3d_a_false_or_empty_mark_still_fails(tmp_path, allow_file, mark):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(dict(plan(), covered_resolve_loosened=mark)))
    fs = G.pending_covered_findings(str(p))
    assert len(fs) == 1 and fs[0].startswith("FAIL PENDING-COVERED-LOOSENED plan:")


def test_allow_file_with_a_utf8_bom_is_read(tmp_path, allow_file):
    out = _loosened_out(tmp_path)
    allow_file.write_bytes(b"\xef\xbb\xbf" + f"{hashlib.sha256(out.read_bytes()).hexdigest()} COORD 12-22 bom\n".encode())
    fs = G.pending_covered_findings(str(out))
    assert fs[0].startswith("WARN PENDING-COVERED-LOOSENED plan:") and "COORD 12-22 bom" in fs[0]


# ------------------------------------------------------------------------------------------------ PR (b) 12-22: station endpoints
END_PATH = "internal_stations[0].from_um"


def plan_end():
    """plan() with station 0's launch endpoint where A's NEW footprint (20..60 x 123..153, +0.5) covers it, as P16's
    internal_stations[27].from_um under pvg2_p3"""
    p = plan()
    p["partition_types"]["T"]["internal_stations"][0]["from_um"] = [25.0, 140.0]
    return p


def end_fixed(r):
    r["partition_types"]["T"]["internal_stations"][0]["from_um"] = [25.0, 118.0]   # re-derived below the footprint (y < 122.5)


def test_without_the_flag_a_covered_endpoint_still_refuses():
    with pytest.raises(ValueError, match=r"internal_stations\[0\]\.from_um .* inside the new footprint"):
        HC.apply_moves(plan_end(), "T", MOVE, **KW)


def test_defer_lists_a_covered_endpoint_as_station_end():
    out, rep = HC.apply_moves(plan_end(), "T", MOVE, defer=True, **KW)
    d = [x for x in rep["pending_covered"] if x["path"] == END_PATH]
    assert d == [{"class": "station_end", "type": "T", "path": END_PATH, "name": "bus:s6", "xy_um": [25.0, 140.0], "core": "A"}]
    assert out["partition_types"]["T"]["internal_stations"][0]["from_um"] == [25.0, 140.0]           # left where it was
    assert HC.defer_class("internal_stations[3].to_um") == "station_end" and HC.defer_class("internal_stations[3].from_um_x") is None


# station_move: the endpoint op and index addressing
def _sm_plan():
    st = lambda y: {"conn": "bus:p", "from_um": [0.0, y], "to_um": [100.0, y], "regs_um": [[50.0, y]]}   # noqa: E731
    return {"partition_types": {"T": {"internal_stations": [st(10.0), st(20.0)]}}}


def test_station_move_endpoint_op_moves_only_that_endpoint_and_is_idempotent():
    import station_move as SM
    raw = _sm_plan()
    rec = SM.apply(raw, [{"op": "endpoint", "type": "T", "station": 1, "end": "from_um", "to": [5.0, 20.0], "conn": "bus:p"}])
    ist = raw["partition_types"]["T"]["internal_stations"]
    assert ist[1]["from_um"] == [5.0, 20.0] and ist[0]["from_um"] == [0.0, 10.0] and ist[1]["regs_um"] == [[50.0, 20.0]]
    assert rec["endpoints"] == [{"type": "T", "station": 1, "conn": "bus:p", "end": "from_um", "from_um": [0.0, 20.0], "to_um": [5.0, 20.0]}]
    rec2 = SM.apply(raw, [{"op": "endpoint", "type": "T", "station": 1, "end": "from_um", "to": [5.0, 20.0]}])
    assert "endpoints" not in rec2                                     # idempotent


@pytest.mark.parametrize("op,word", [({"station": 1, "end": "from_um", "to": [1.0, 1.0], "conn": "bus:q"}, "not 'bus:q'"),
                                     ({"station": 7, "end": "from_um", "to": [1.0, 1.0]}, r"no internal_stations\[7\]"),
                                     ({"station": 1, "end": "mid_um", "to": [1.0, 1.0]}, "end must be one of"),
                                     ({"station": 1, "end": "from_um"}, "needs to")])
def test_station_move_endpoint_op_refuses_bad_ops(op, word):
    import station_move as SM
    with pytest.raises(SM.MoveError, match=word):
        SM.apply(_sm_plan(), [dict(op, op="endpoint", type="T")])


def test_station_move_index_addresses_one_of_two_same_conn_rows():
    import station_move as SM
    raw = _sm_plan()
    with pytest.raises(SM.MoveError, match="2 internal_stations rows"):          # as before: a pair needs an index
        SM.apply(copy.deepcopy(raw), [{"op": "move", "type": "T", "slot": "bus:p", "from": [50.0, 20.0], "to": [60.0, 20.0]}],
                 taps_fn=lambda r, t: {})
    SM.apply(raw, [{"op": "move", "type": "T", "slot": "bus:p", "index": 1, "from": [50.0, 20.0], "to": [60.0, 20.0]}],
             taps_fn=lambda r, t: {})
    ist = raw["partition_types"]["T"]["internal_stations"]
    assert ist[1]["regs_um"] == [[60.0, 20.0]] and ist[0]["regs_um"] == [[50.0, 10.0]]
    with pytest.raises(SM.MoveError, match=r"internal_stations\[0\] is not a row"):
        SM.apply(raw, [{"op": "move", "type": "T", "slot": "bus:other", "index": 0, "from": [50.0, 10.0], "to": [1.0, 1.0]}])


# the derived endpoint site and the chain step
def test_endpoint_target_is_the_nearest_legal_site_outside_every_core():
    raw, _rep = pending_plan(plan_end)
    t = raw["partition_types"]["T"]                                     # A now 20..60 x 123..153, B 120..160 x 20..50
    q = R.endpoint_target(t, [25.0, 140.0], 0.5)
    assert q == [19.492, 140.0]                                         # 102 whole 0.054 sites west: just past 19.5 (A + halo)
    assert not HC.inside(q, HC.rect(t["hard_cores"][0]), 0.5)
    tiny = {"outline_um": [30.0, 30.0], "hard_cores": [{"inst": "X", "origin_um": [4.0, 4.0], "outline_um": [22.0, 22.0]}]}
    assert R.endpoint_target(tiny, [15.0, 15.0], 0.5) is None           # no exit inside the outline less the edge


def test_endpoint_ops_derives_or_takes_the_callers_op(tmp_path):
    raw, _rep = pending_plan(plan_end)
    pc = raw["pending_covered"]
    ops = R.endpoint_ops(raw, pc)
    assert ops == [{"op": "endpoint", "type": "T", "station": 0, "end": "from_um", "to": [19.492, 140.0], "conn": "bus:s6"}]
    mine = tmp_path / "ops.json"
    mine.write_text(json.dumps([{"op": "endpoint", "type": "T", "station": 0, "end": "from_um", "to": [25.0, 110.0]}]))
    assert R.endpoint_ops(raw, pc, mine)[0]["to"] == [25.0, 110.0]


def test_endpoint_ops_refuses_an_endpoint_with_no_legal_site(monkeypatch):
    raw, _rep = pending_plan(plan_end)
    monkeypatch.setattr(R, "endpoint_target", lambda *a, **k: None)
    with pytest.raises(ValueError, match="no legal endpoint site"):
        R.endpoint_ops(raw, raw["pending_covered"])


def test_chain_has_a_station_end_step_after_the_station_step(tmp_path):
    raw, _rep = pending_plan(plan_end)
    p = tmp_path / "p.json"
    p.write_text(json.dumps(raw))
    so = tmp_path / "ops.json"
    so.write_text("[]")
    steps = R.chain_steps(raw["pending_covered"], p, "b.json", tmp_path, station_ops=str(so), stem="o.json")
    assert [s[0] for s in steps] == ["tap", "start_stage", "station", "station_end"]
    st = steps[3][1]
    assert Path(st[2]).name == "station_move.py" and st[3] == steps[2][2] and st[4].endswith("o.json.4_station_end.json")
    ops = json.loads(Path(st[st.index("--ops") + 1]).read_text())
    assert ops[0]["op"] == "endpoint" and ops[0]["station"] == 0 and ops[0]["end"] == "from_um"


# verify on endpoints
def test_resolve_passes_a_re_derived_endpoint(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path, edit=end_fixed, base=plan_end)
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 0, capsys.readouterr().err
    rc = json.loads((tmp_path / "o.json.resolve.json").read_text())
    it = next(i for i in rc["report"]["items"] if i["class"] == "station_end")
    assert it["now_xy_um"] == [25.0, 118.0] and it["state"] == "resolved"


@pytest.mark.parametrize("to,word", [([25.0, 140.0], "inside the new footprint"),           # left under the moved core (HALO)
                                     ([130.0, 35.0], "inside hard core B"),                 # moved into an UNMOVED core
                                     ([25.0, 118.0], "hop to its adjacent register")])      # its register moved out of reach
def test_resolve_refuses_a_bad_endpoint(tmp_path, capsys, to, word):
    def edit(r):
        r["partition_types"]["T"]["internal_stations"][0]["from_um"] = to
        r["partition_types"]["T"]["internal_stations"][0]["regs_um"] = [[500.0, 100.0]] if "hop" in word else \
            r["partition_types"]["T"]["internal_stations"][0]["regs_um"]
    bp, pp, inv, rp = setup(tmp_path, edit=edit, base=plan_end)
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 1
    assert word in capsys.readouterr().err


def test_resolve_refuses_a_deleted_endpoint(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path, edit=lambda r: r["partition_types"]["T"]["internal_stations"][0].pop("from_um"), base=plan_end)
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 1
    assert f"ITEMS station_end {END_PATH}" in capsys.readouterr().err


def test_endpoint_problems_judges_the_hop_and_every_core_directly():
    raw, _rep = pending_plan(plan_end)
    pc = raw["pending_covered"]
    r = copy.deepcopy(raw)
    r["partition_types"]["T"]["internal_stations"][0]["from_um"] = [25.0, 118.0]
    assert R.endpoint_problems(r, pc, plan_end()) == []
    r["partition_types"]["T"]["internal_stations"][0]["from_um"] = [125.0, 30.0]
    assert R.endpoint_problems(r, pc, plan_end())[0].startswith(f"ENDPOINTS {END_PATH} = [125.0, 30.0] lies inside hard core B")


@pytest.mark.skipif(not KV_PLAN.is_file(), reason="physical/die_plan/qwen_kvsys/die_plan.json not in this checkout")
def test_real_shaped_endpoint_on_kv3_pv_v3():
    """real kv3_pv_v3; its station endpoints sit on the outline face (no core can cover them), so one is relocated next to a core
    as P16's interior internal_stations[27].from_um; the core moves over it (--defer-covered semantics), the endpoint is re-derived
    by station_move's endpoint op, and every judge passes, the real invariants included"""
    import station_move as SM
    tn = "kv3_pv_v3"
    raw0 = json.loads(KV_PLAN.read_text())
    before = copy.deepcopy(raw0)
    e = before["partition_types"][tn]["internal_stations"][0]
    r = next(HC.rect(h) for h in before["partition_types"][tn]["hard_cores"] if h["inst"] == "pvg0_p3")
    e["from_um"] = [round(r[2] + 5.0, 3), round((r[1] + r[3]) / 2, 3)]        # 5 um east of pvg0_p3, as found on the real plan
    moved, rep = HC.apply_moves(before, tn, {"pvg0_p3": (6.048, 0.0)}, 10.8, 0.5, 4.32, defer=True)
    assert [d["class"] for d in rep["pending_covered"]] == ["station_end"]
    pc = HC.pending_record("0" * 64, tn, rep, 0.5, "r.json")
    ops = R.endpoint_ops(moved, pc)
    assert ops[0]["station"] == 0 and ops[0]["end"] == "from_um"
    res_ = copy.deepcopy(moved)
    assert SM.apply(res_, ops)["endpoints"][0]["to_um"] == ops[0]["to"]
    assert R.station_problems(res_, before, tn) == [] and R.endpoint_problems(res_, pc, before) == []
    assert R.halo_problems(before, res_, pc) == [] and R.item_problems(res_, tn, pc["items"], (), before)[0] == []
    assert R.invariant_problems(R.invariants(before, str(KV_PLAN), tn), R.invariants(res_, str(KV_PLAN), tn)) == []
    left = copy.deepcopy(moved)                                         # not re-derived: still under the core
    assert R.halo_problems(before, left, pc) and R.endpoint_problems(left, pc, before)


# #623 review nits on station registers
def test_order_a_slide_along_the_channel_passes():
    b = _five()
    s = copy.deepcopy(b)
    _regs(s)[:] = [[x + 10.0, y] for x, y in _regs(s)]                  # every register onto its neighbour's old site, last new
    assert R.station_problems(s, b, "T") == []


@pytest.mark.parametrize("perm", [[1, 2, 0, 3, 4], [4, 3, 2, 1, 0], [0, 1, 4, 3, 2]])
def test_order_a_rotation_or_reversal_refuses(perm):
    b = _five()
    s = copy.deepcopy(b)
    _regs(s)[:] = [list(_regs(b)[i]) for i in perm]
    p = R.station_problems(s, b, "T")
    assert len(p) == 1 and "register order changed" in p[0]


def test_sites_within_one_cell_count_as_one_site():
    b = _five()
    s = copy.deepcopy(b)                                                # a swap, each 0.002 um off the other's site
    _regs(s)[1], _regs(s)[2] = [20.002, 1.0], [10.002, 1.0]
    assert "register order changed" in R.station_problems(s, b, "T")[0]
    d = copy.deepcopy(b)                                                # a register 0.002 um from its neighbour
    _regs(d)[2] = [10.002, 1.0]
    assert "two or more registers on one site" in R.station_problems(d, b, "T")[0]
    ok = copy.deepcopy(b)                                               # one full site apart: distinct
    _regs(ok)[2] = [10.054, 1.0]
    assert R.station_problems(ok, b, "T") == []


def test_coincident_face_bit_sites_refuse():
    b = _five()
    b["partition_types"]["T"]["internal_stations"][0]["face_bit_sites_um"] = [[1.0, 50.0], [2.0, 50.0]]
    c = copy.deepcopy(b)
    c["partition_types"]["T"]["internal_stations"][0]["face_bit_sites_um"][1] = [1.0, 50.0]
    p = R.station_problems(c, b, "T")
    assert len(p) == 1 and "two or more bit sites on one site" in p[0]


# ------------------------------------------------------------------------------------------------ #636 review
# B1: an endpoint on a moved core's face rides with it
FACE = [60.0, 152.0]                                                   # on A's east face (old A 20..60 x 150..180), not strictly inside


def plan_face():
    p = plan()
    p["partition_types"]["T"]["internal_stations"][0]["from_um"] = list(FACE)
    return p


def test_an_endpoint_on_the_moved_cores_face_rides_with_it():
    raw, _rep = pending_plan(plan_face)
    pc = raw["pending_covered"]
    assert [d["path"] for d in pc["items"] if d["class"] == "station_end"] == [END_PATH]
    assert [m["inst"] for m in R.endpoint_owners(pc, FACE)] == ["A"]
    ops = R.endpoint_ops(raw, pc)
    assert ops[0]["to"] == [60.0, 125.0]                                 # FACE + A's offset (0, -27): rides, not the nearest exit
    assert R.endpoint_target(raw["partition_types"]["T"], FACE, 0.5) != [60.0, 125.0]


def test_a_callers_op_cannot_move_a_face_endpoint_elsewhere(tmp_path):
    raw, _rep = pending_plan(plan_face)
    mine = tmp_path / "ops.json"
    mine.write_text(json.dumps([{"op": "endpoint", "type": "T", "station": 0, "end": "from_um", "to": [65.0, 152.0]}]))
    with pytest.raises(ValueError, match="on the face of moved core A, it rides to"):
        R.endpoint_ops(raw, raw["pending_covered"], mine)


def test_the_prs_target_case_an_endpoint_off_every_core_face_takes_the_nearest_exit():
    """P16 kv3_pv_v3 stations 27 / 28 launch from a soft relay-site bin, not a core face: no owner, nearest exit as before"""
    raw, _rep = pending_plan(plan_end)                                  # [25, 140]: 10 um below old A, not on its face
    assert R.endpoint_owners(raw["pending_covered"], [25.0, 140.0]) == []
    assert R.endpoint_ops(raw, raw["pending_covered"])[0]["to"] == [19.492, 140.0]


def test_resolve_passes_a_ridden_endpoint_and_refuses_one_that_did_not_ride(tmp_path, capsys):
    def ridden(r):
        r["partition_types"]["T"]["internal_stations"][0]["from_um"] = [60.0, 125.0]
    bp, pp, inv, rp = setup(tmp_path, edit=ridden, base=plan_face)
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 0, capsys.readouterr().err   # HALO exempts the ridden face endpoint

    def nearest(r):                                                     # what #636 did: the nearest exit
        r["partition_types"]["T"]["internal_stations"][0]["from_um"] = [60.524, 152.0]
    d = tmp_path / "n"
    d.mkdir()
    bp, pp, inv, rp = setup(d, edit=nearest, base=plan_face)
    assert res(pp, bp, d / "o.json", inv, rp) == 1
    assert "on the face of moved core A (within the 0.5 um halo of its old footprint) and did not ride with it to [60.0, 125.0]" \
        in capsys.readouterr().err


@pytest.mark.skipif(not KV_PLAN.is_file(), reason="physical/die_plan/qwen_kvsys/die_plan.json not in this checkout")
@pytest.mark.parametrize("off", [(0.0, 21.6), (5.4, 21.6)], ids=["slide", "diagonal"])
def test_real_kv3_pv_v3_face_endpoint_rides_a_slide_and_a_diagonal(off):
    """real kv3_pv_v3: an endpoint on pvg0_p3's east face; pvg0_p3 slides north / moves diagonally; the endpoint rides by the
    core's offset, every judge passes (real invariants included), and the nearest exit #636 derived is refused"""
    import station_move as SM
    tn = "kv3_pv_v3"
    before = json.loads(KV_PLAN.read_text())
    r = next(HC.rect(h) for h in before["partition_types"][tn]["hard_cores"] if h["inst"] == "pvg0_p3")
    xy = [r[2], round((r[1] + r[3]) / 2, 3)]
    before["partition_types"][tn]["internal_stations"][0]["from_um"] = list(xy)
    moved, rep = HC.apply_moves(before, tn, {"pvg0_p3": off}, 10.8, 0.5, 4.32, defer=True)
    pc = HC.pending_record("0" * 64, tn, rep, 0.5, "r.json")
    assert [d["class"] for d in pc["items"]] == ["station_end"]
    ops = R.endpoint_ops(moved, pc)
    assert ops[0]["to"] == [round(xy[0] + off[0], 4), round(xy[1] + off[1], 4)]
    res_ = copy.deepcopy(moved)
    SM.apply(res_, ops)
    assert R.endpoint_problems(res_, pc, before) == [] and R.halo_problems(before, res_, pc) == []
    assert R.station_problems(res_, before, tn) == []
    assert R.invariant_problems(R.invariants(before, str(KV_PLAN), tn), R.invariants(res_, str(KV_PLAN), tn)) == []
    old = copy.deepcopy(moved)
    SM.apply(old, [dict(ops[0], to=R.endpoint_target(moved["partition_types"][tn], xy, 0.5))])
    assert "did not ride with it" in R.endpoint_problems(old, pc, before)[0]


# survivors: to_um / no registers / the real schema / y exits and the 0.27 um tolerance
def _judge_type(regs):
    return {"outline_um": [1000.0, 1000.0], "hard_cores": [],
            "internal_stations": [{"conn": "bus:j", "from_um": [10.0, 10.0], "to_um": [900.0, 10.0], "regs_um": regs}]}


def test_endpoint_judge_uses_the_last_register_for_to_um_and_the_first_for_from_um():
    t = _judge_type([[20.0, 10.0], [500.0, 10.0]])                      # regs[0] near from_um, regs[-1] 400 um from to_um
    assert R.endpoint_judge(t, 0, "from_um", [10.0, 10.0], 0.5) == []
    assert R.endpoint_judge(t, 0, "to_um", [900.0, 10.0], 0.5) == []
    p = R.endpoint_judge(t, 0, "to_um", [950.0, 10.0], 0.5)             # 450 um from regs[-1] (but 930 from regs[0])
    assert len(p) == 1 and "hop to its adjacent register [500.0, 10.0] is 450.0 um" in p[0]


def test_endpoint_judge_a_station_without_registers_judges_the_other_endpoint():
    t = _judge_type([])
    t["internal_stations"][0]["to_um"] = [300.0, 10.0]
    assert R.endpoint_judge(t, 0, "from_um", [10.0, 10.0], 0.5) == []
    p = R.endpoint_judge(t, 0, "from_um", [10.0, 200.0], 0.5)           # 290 + 190 = 480 um to to_um
    assert len(p) == 1 and "hop to its adjacent register [300.0, 10.0] is 480.0 um" in p[0]


def test_a_station_end_record_is_valid_under_the_real_schema(tmp_path):
    raw, _rep = pending_plan(plan_end)
    f = tmp_path / "rec.json"
    f.write_text(json.dumps(raw["pending_covered"]))
    assert any(d["class"] == "station_end" for d in raw["pending_covered"]["items"])
    import subprocess
    chk = subprocess.run([sys.executable, "-I", "-c", "import json, sys; sys.path.insert(0, sys.argv[1]); import schema as S; "
                          "e = []; S._check(json.load(open(sys.argv[2])), S.SCHEMA['properties']['pending_covered'], '$.p', e); "
                          "print(json.dumps(e))", str(HERE), str(f)], capture_output=True, text=True, check=True)
    assert json.loads(chk.stdout) == []


def test_endpoint_target_exits_along_y_when_that_is_nearest():
    raw, _rep = pending_plan(plan_end)                                  # new A 20..60 x 123..153, +0.5 -> y exit above 153.5
    q = R.endpoint_target(raw["partition_types"]["T"], [40.0, 152.8], 0.5)
    assert q == [40.0, 153.61]                                          # 3 whole 0.27 um rows up, past 153.5


def test_the_y_tolerance_is_one_0_27_um_row():
    b = _five()
    d = copy.deepcopy(b)
    _regs(d)[2] = [10.0, 1.2]                                           # 0.2 um above register 1: one row -> the same site
    assert "two or more registers on one site" in R.station_problems(d, b, "T")[0]
    ok = copy.deepcopy(b)
    _regs(ok)[2] = [10.0, 1.27]                                         # a full 0.27 um row above: distinct
    assert R.station_problems(ok, b, "T") == []


# nits
@pytest.mark.parametrize("name,edit", [
    ("a swap a fraction of a cell off", lambda r: r.__setitem__(slice(1, 3), [[20.05, 1.0], [10.05, 1.0]])),
    ("register 1 onto register 2's site, register 2 moved", lambda r: r.__setitem__(slice(1, 3), [[20.0, 1.0], [25.0, 1.0]])),
    ("the end registers exchanged, one on a new site", lambda r: r.__setitem__(slice(0, 5, 4), [[40.0, 1.0], [70.0, 1.0]])),
])
def test_order_is_at_least_as_strict_as_main(name, edit):
    b = _five()
    s = copy.deepcopy(b)
    edit(_regs(s))
    p = R.station_problems(s, b, "T")
    assert len(p) == 1 and "register order changed" in p[0], name


def test_a_callers_endpoint_op_is_judged(tmp_path):
    raw, _rep = pending_plan(plan_end)
    mine = tmp_path / "ops.json"
    mine.write_text(json.dumps([{"op": "endpoint", "type": "T", "station": 0, "end": "from_um", "to": [-50.0, 100.0]}]))
    with pytest.raises(ValueError, match="the caller site is not legal: ENDPOINTS .* outside the outline"):
        R.endpoint_ops(raw, raw["pending_covered"], mine)


def test_a_pending_endpoint_outside_the_outline_refuses_in_verify(tmp_path, capsys):
    bp, pp, inv, rp = setup(tmp_path, edit=lambda r: r["partition_types"]["T"]["internal_stations"][0].__setitem__("from_um", [-50.0, 100.0]),
                            base=plan_end)
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 1
    assert "is outside the outline less 4.32 um" in capsys.readouterr().err


def test_an_endpoint_that_is_not_pending_may_not_move(tmp_path, capsys):
    def edit(r):
        end_fixed(r)
        r["partition_types"]["T"]["internal_stations"][0]["to_um"] = [1190.0, 100.0]   # to_um was not pending
    bp, pp, inv, rp = setup(tmp_path, edit=edit, base=plan_end)
    assert res(pp, bp, tmp_path / "o.json", inv, rp) == 1
    assert "ENDPOINTS internal_stations[0].to_um is not pending and changed [190.0, 100.0] -> [1190.0, 100.0]" in capsys.readouterr().err


def test_coincident_pairs_are_counted_near_linearly():
    import random
    import time
    rnd = random.Random(7)
    pts = [[round(rnd.uniform(0, 3), 3), round(rnd.uniform(0, 3), 3)] for _ in range(300)]
    brute = sum(1 for i in range(len(pts)) for j in range(i + 1, len(pts)) if R._near(pts[i], pts[j]))
    assert R._coincident(pts) == brute                                  # same count as the quadratic reference
    big = [[i * 0.054 * 2, (i % 117) * 0.54] for i in range(14040)]     # a 14,040-bit-site station, no coincidence
    t0 = time.time()
    assert R._coincident(big) == 0
    assert time.time() - t0 < 2.0                                       # was 19 s per station on kv3_hg_v1p2


def test_the_ops_file_is_never_clobbered_and_is_receipted(tmp_path):
    raw, _rep = pending_plan(plan_end)
    p = tmp_path / "p.json"
    p.write_text(json.dumps(raw))
    so = tmp_path / "ops.json"
    so.write_text("[]")
    ops = tmp_path / "o.json.4_station_end.ops.json"
    ops.write_text("KEEP")
    with pytest.raises(ValueError, match="exists \\(never clobbers\\)"):
        R.chain_steps(raw["pending_covered"], p, "b.json", tmp_path, station_ops=str(so), stem="o.json")
    assert ops.read_text() == "KEEP"
    ops.unlink()
    steps = R.chain_steps(raw["pending_covered"], p, "b.json", tmp_path, station_ops=str(so), stem="o.json")
    step = [s for s in steps if s[0] == "station_end"]

    def runner(argv, **k):
        Path(argv[4]).write_text("{}")
        return types.SimpleNamespace(returncode=0, stdout="", stderr="")
    _last, recs = R.run_chain(step, runner=runner)
    assert recs[0]["ops_sha256"] == hashlib.sha256(ops.read_bytes()).hexdigest()


# ---- #636 review: mutation-killing tests for the owner exemption / halo (endpoint_judge) and the HALO exemption (halo_problems)
def _judge_cores():
    return {"outline_um": [1000.0, 1000.0],
            "hard_cores": [{"inst": "A", "origin_um": [20.0, 150.0], "outline_um": [40.0, 30.0], "orient": "R0"},
                           {"inst": "B", "origin_um": [120.0, 20.0], "outline_um": [40.0, 30.0], "orient": "R0"}],
            "internal_stations": [{"conn": "bus:j", "from_um": [10.0, 10.0], "to_um": [900.0, 10.0], "regs_um": [[130.0, 40.0]]}]}


def test_endpoint_judge_owner_exempts_only_its_own_core():
    t = _judge_cores()
    inside_b, inside_a = [130.0, 40.0], [40.0, 165.0]
    assert R.endpoint_judge(t, 0, "from_um", inside_b, 0.5, owner="B") == []           # B's own (new) footprint: exempt
    p = R.endpoint_judge(t, 0, "from_um", inside_b, 0.5, owner="A")                    # exempt only A: B still refuses
    assert len(p) == 1 and "lies inside hard core B" in p[0]
    p = R.endpoint_judge(t, 0, "from_um", inside_b, 0.5, owner=None)
    assert len(p) == 1 and "lies inside hard core B" in p[0]
    t["internal_stations"][0]["regs_um"] = [[45.0, 170.0]]
    p = R.endpoint_judge(t, 0, "from_um", inside_a, 0.5, owner="B")
    assert len(p) == 1 and "lies inside hard core A" in p[0]
    assert R.endpoint_judge(t, 0, "from_um", inside_a, 0.5, owner="A") == []


def test_endpoint_judge_core_test_includes_the_halo():
    t = _judge_cores()                                                                   # B spans x 120..160, y 20..50
    near = [119.8, 35.0]                                                                 # 0.2 um west of B: outside the core, inside the 0.5 halo
    t["internal_stations"][0]["regs_um"] = [[110.0, 35.0]]
    p = R.endpoint_judge(t, 0, "from_um", near, 0.5)
    assert len(p) == 1 and "lies inside hard core B (+0.5 um halo)" in p[0]
    assert R.endpoint_judge(t, 0, "from_um", near, 0.1) == []                           # the same point clears a 0.1 um halo
    assert R.endpoint_judge(t, 0, "from_um", [119.0, 35.0], 0.5) == []                  # and a point beyond the halo


def _halo_case(end_xy):
    before = plan_face()
    raw, _rep = pending_plan(plan_face)
    res_ = copy.deepcopy(raw)
    res_["partition_types"]["T"]["internal_stations"][0]["from_um"] = list(end_xy)
    return before, res_, raw["pending_covered"]


def test_halo_exempts_only_the_endpoint_that_rode_with_its_core():
    before, res_, pc = _halo_case([60.0, 125.0])                                         # FACE + A's offset: rode
    assert [x for x in R.halo_problems(before, res_, pc) if "from_um" in x] == []
    for xy in ([60.0, 152.0],                                                            # left on the old face, now under A's new footprint
               [50.0, 130.0]):                                                           # anywhere else under it: not the riding position
        before, res_, pc = _halo_case(xy)
        got = [x for x in R.halo_problems(before, res_, pc) if "internal_stations[0].from_um" in x]
        assert len(got) == 1 and "lies inside the new footprint of A" in got[0], xy


def test_halo_never_exempts_an_endpoint_that_was_not_on_the_face():
    before = plan_end()                                                                  # [25, 140]: not on A's old face
    raw, _rep = pending_plan(plan_end)
    res_ = copy.deepcopy(raw)                                                            # left in place, under A's new footprint
    got = [x for x in R.halo_problems(before, res_, raw["pending_covered"]) if "internal_stations[0].from_um" in x]
    assert len(got) == 1 and "(station_end)" in got[0]


# KV-PV-REBUILD 12-22 (COORD: a covered tap with no binding-preserving site may re-bind data sinks to its neighbour): the exception is
# named per tap, loosens the bounds (needs a reason, receipted), and never excuses any other tap.
MOVED = copy.deepcopy(INV)
MOVED["binding"] = {"clk_t49": ["s0", "s1"], "clk_t50": ["s2", "s3", "s4", "relay:rst_rl_1"]}


def test_a_rebind_of_a_tap_is_refused_unless_that_tap_is_accepted():
    assert any("TAPS" in p and "clk_t49" in p for p in R.invariant_problems(INV, MOVED))
    assert R.invariant_problems(INV, MOVED, {"accept_rebind": ["clk_t49", "clk_t50"]}) == []


def test_accepting_one_tap_does_not_excuse_another():
    third = copy.deepcopy(INV)
    third["taps"] = ["clk_t49", "clk_t50", "clk_t51"]
    third["binding"]["clk_t51"] = ["s5"]
    after = copy.deepcopy(third)
    after["binding"] = {"clk_t49": ["s0", "s1"], "clk_t50": ["s2", "s3", "s4", "relay:rst_rl_1"], "clk_t51": ["s5"]}
    after["binding"]["clk_t51"] = ["s6"]
    assert any("clk_t51" in p for p in R.invariant_problems(third, after, {"accept_rebind": ["clk_t49", "clk_t50"]}))


def test_accept_rebind_is_a_loosening_and_must_be_a_name_list():
    assert R.loosened({"accept_rebind": ["clk_t40"]}) and not R.loosened({"accept_rebind": []})
    assert R.bounds_problems({"accept_rebind": "clk_t40"}) and not R.bounds_problems({"accept_rebind": ["clk_t40"]})


def _accept_setup(tmp_path, record):
    bp, pp, inv, rp = setup(tmp_path)
    raw = json.loads(pp.read_text())
    if record:
        raw.setdefault("tap_remap", {}).setdefault("T", {})["clk_t50"] = {"to": "clk_t50", "from_um": [1.0, 2.0]}
    pp.write_text(json.dumps(raw))
    table = {str(bp): INV, str(pp): MOVED}
    return bp, pp, (lambda raw_, path, tn: copy.deepcopy(table[str(path)])), rp


def test_accept_rebind_needs_its_tap_remap_record(tmp_path, capsys):
    bp, pp, inv, rp = _accept_setup(tmp_path, record=False)
    out = tmp_path / "out.json"
    kw = dict(bounds={"accept_rebind": ["clk_t49", "clk_t50"]}, bounds_reason="test")
    assert R.resolve(str(pp), str(bp), str(out), inv=inv, receipt_path=str(rp), dn=NO_DN, **kw) == 2
    assert "has no tap_remap record" in capsys.readouterr().err and not out.exists()


def test_accept_rebind_with_the_records_passes_and_is_marked_loosened(tmp_path, capsys):
    bp, pp, inv, rp = _accept_setup(tmp_path, record=True)
    raw = json.loads(pp.read_text())
    raw["tap_remap"]["T"]["clk_t49"] = {"to": "clk_t49", "from_um": [3.0, 4.0]}
    pp.write_text(json.dumps(raw))
    table = {str(bp): INV, str(pp): MOVED}
    inv = lambda raw_, path, tn: copy.deepcopy(table[str(path)])     # noqa: E731
    out = tmp_path / "out.json"
    assert R.resolve(str(pp), str(bp), str(out), inv=inv, receipt_path=str(rp), dn=NO_DN,
                     bounds={"accept_rebind": ["clk_t49", "clk_t50"]}, bounds_reason="test") == 0, capsys.readouterr().err
    assert json.loads(out.read_text())["covered_resolve_loosened"]["loosened"][0].startswith("accept_rebind")


# KV-PV-REBUILD 12-23: tap_mode explicit types bind their reset relays too, and a relay beyond the tap radius / a tap above the cap is reported and judged
def explicit_type(monkeypatch, relays, sinks=((0.0, 0.0, 1.0),), radius=305.0, cap=1000, mode="explicit"):
    import types
    import taps as TP
    S_ = types.ModuleType("schema")
    S_.Plan = lambda raw, path: types.SimpleNamespace(types={"T": {"hard": False, "clock": {"tap_mode": mode, "tap_max_sinks": cap, "tap_radius_um": radius}}})
    S_.tap_grid = lambda P, tn: [("clk_t1", 0.0, 0.0), ("clk_t2", 1000.0, 0.0)]
    RT_ = types.ModuleType("reset_tree")
    RT_.for_type = lambda P, tn: {"relays": [{"name": n, "xy": xy} for n, xy in relays], "depth": 2}
    monkeypatch.setattr(TP, "sink_sites", lambda P, tn: list(sinks))
    monkeypatch.setitem(sys.modules, "schema", S_)
    monkeypatch.setitem(sys.modules, "reset_tree", RT_)
    b = R.tap_binding({}, "p.json", "T")
    return dict(b, relays=len(relays), reset_depth=2)            # the reset_shape fields invariant_problems also reads


def test_explicit_tap_type_counts_relays_and_reports_the_far_one(monkeypatch):
    b = explicit_type(monkeypatch, [("u_rl_000", (50.0, 0.0)), ("u_rl_001", (1000.0, 600.0))])
    assert b["relay_sinks"] == 2 and "relay:u_rl_000" in b["binding"]["clk_t1"]                      # counted although tap_mode is explicit
    assert b["relay_far"] == [("u_rl_001", 600.0)] and b["relay_max_dist"] == 600.0 and b["radius"] == 305.0
    ok = explicit_type(monkeypatch, [("u_rl_000", (50.0, 0.0))])
    assert ok["relay_far"] == [] and ok["taps_over_cap"] == []
    probs = R.invariant_problems(ok, b)
    far = [p for p in probs if "beyond the tap radius" in p]
    assert len(far) == 1 and far[0].startswith("TAPS reset relays beyond the tap radius 305 um got worse than on BEFORE") and "u_rl_001 at 600 um" in far[0]
    assert R.invariant_problems(b, b) == []                                                           # already far on BEFORE: not new
    assert not any("relay" in p and "radius" in p for p in R.invariant_problems(ok, ok))


def test_explicit_tap_type_over_cap_is_reported(monkeypatch):
    sinks = [(0.0, 0.0, 1.0)] * 3
    ok = explicit_type(monkeypatch, [], sinks=sinks, cap=3)
    over = explicit_type(monkeypatch, [("u_rl_000", (10.0, 0.0))], sinks=sinks, cap=3)             # 3 data sinks + 1 relay on one tap, the other tap is out of reach
    assert ok["taps_over_cap"] == [] and over["taps_over_cap"] == ["clk_t1"] and over["tap_max_load"] == 4
    assert any(p.startswith("TAPS 1 tap(s) loaded above the cap 3 (not so on BEFORE): clk_t1") for p in R.invariant_problems(ok, over))


def test_far_relays_are_matched_by_position_not_by_name(monkeypatch):
    """KV-PV-REBUILD 12-23 (real plans): relay names renumber (u_rrl_623 vs u_rrl_644) when a plan gains a relay; the same far geometry is not a new violation"""
    before = explicit_type(monkeypatch, [("u_rl_000", (50.0, 0.0)), ("u_rl_001", (1000.0, 600.0))])
    renum = explicit_type(monkeypatch, [("u_rl_000", (50.0, 0.0)), ("u_rl_001", (150.0, 0.0)), ("u_rl_002", (1000.0, 600.0))])    # the far relay is now u_rl_002, plus an extra near one
    assert renum["relay_far"][0][0] == "u_rl_002" and renum["relay_far"][0][1] == before["relay_far"][0][1]
    assert not any("beyond the tap radius" in p for p in R.invariant_problems(before, renum))
    moved = explicit_type(monkeypatch, [("u_rl_000", (50.0, 0.0)), ("u_rl_001", (1000.0, 650.0))])                                # the far relay moved: new violation
    assert any("beyond the tap radius" in p for p in R.invariant_problems(before, moved))


def test_data_sinks_beyond_the_radius_are_a_direct_invariant(monkeypatch):
    ok = explicit_type(monkeypatch, [], sinks=[(0.0, 0.0, 1.0), (1000.0, 0.0, 1.0)])
    hole = explicit_type(monkeypatch, [], sinks=[(0.0, 0.0, 1.0), (1000.0, 700.0, 1.0)])
    assert ok["data_far"] == [] and hole["data_far"] == [(700.0, (1000.0, 700.0))] and hole["data_far_max"] == 700.0
    probs = [p for p in R.invariant_problems(ok, hole) if "data sink" in p and "radius" in p]
    assert len(probs) == 1 and "farthest 700 um" in probs[0]
    assert not [p for p in R.invariant_problems(hole, hole) if "radius" in p]                          # present on BEFORE too: not new


def _far_inv(n_relays, dists, **kw):
    inv = {"taps": ["t"], "sinks": 1, "binding": {"t": []}, "relays": n_relays, "reset_depth": 1,
           "relay_far": [("r%d" % i, d) for i, d in enumerate(dists)], "relay_far_xy": [(float(i), 0.0) for i in range(len(dists))],
           "data_far": [], "relay_max_dist": max(dists, default=0.0), "tap_max_load": 1, "taps_over_cap": [], "cap": 1000, "radius": 200.0}
    inv.update(kw)
    return inv


def _far_lines(b, a):
    return [p for p in R.invariant_problems(b, a) if "beyond the tap radius" in p]


def test_far_relays_are_judged_as_an_aggregate_on_the_real_kv3_pv_v3_numbers():
    """COORD 12-23, real plan, radius 200: BEFORE 209 relays / 54 far / max 365.88 um; after moving pvg0_p1 by 27 um 226 / 60 / max unchanged
    (+6 far for +17 relays) passes, though by position four far relays are at new sites"""
    before = _far_inv(209, [365.88] + [250.0] * 53)
    after = _far_inv(226, [365.88] + [250.0] * 53 + [210.0] * 6)
    after["relay_far_xy"] = [(x + 100.0, y) for x, y in after["relay_far_xy"]]     # every far relay at a new position: still no alarm
    assert _far_lines(before, after) == []


def test_far_relays_pv_v1n_one_relay_at_355_9_under_the_c5_maximum_passes():
    before = _far_inv(100, [409.0] + [300.0] * 9)
    after = _far_inv(101, [409.0] + [300.0] * 9 + [355.9])
    assert _far_lines(before, after) == []


def test_far_relays_alarm_on_a_higher_maximum_only():
    before = _far_inv(209, [365.88] + [250.0] * 53)
    assert len(_far_lines(before, _far_inv(209, [365.89] + [250.0] * 53))) == 1                # max rises, nothing added
    assert len(_far_lines(before, _far_inv(226, [365.88, 366.0] + [250.0] * 53))) == 1          # a higher maximum with relays added still alarms
    assert _far_lines(before, _far_inv(217, [365.88] + [250.0] * 68)) == []                      # real test numbers: 54 -> 69 far for +8 relays, max unchanged
    assert _far_lines(before, _far_inv(200, [300.0] * 40)) == []                                # fewer far, lower max
