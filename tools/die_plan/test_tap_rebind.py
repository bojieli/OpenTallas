"""TAPREBIND-1216 (KV-PV-REBUILD 12-15): a plan edit that renumbers enumerated taps must not pass the pre-bind gate silently.

The kv3_pv_v4ne case: the vports moved 97.2 um south, a new density site appeared before clk_t120 and every later name shifted onto the
next site (clk_t112..clk_t121 rebound, up to 1847 um).  schema.tap_grid is monkeypatched to read the tap sites from the plan itself
(clock.view_taps), so the tests exercise the gate wiring, the base resolution and the remap rules, not the density solver."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plan_gate_pre as G  # noqa: E402
import schema  # noqa: E402
import tap_offset_cover as C  # noqa: E402
import tap_rebind as TRB  # noqa: E402

BASE_TAPS = {"clk": (10.0, 10.0), "clk_t118": (300.0, 1503.392), "clk_t119": (523.808, 1503.392),
             "clk_t120": (1657.824, 1503.392), "clk_t121": (1679.392, 1503.392)}
# a site inserted before clk_t119: every later name moves to the next site, one new name at the end
RENUM_TAPS = {"clk": (10.0, 10.0), "clk_t118": (300.0, 1503.392), "clk_t119": (415.776, 1503.392),
              "clk_t120": (523.808, 1503.392), "clk_t121": (1657.824, 1503.392), "clk_t122": (1679.392, 1503.392)}
CORE = {"inst": "u_vport_W", "origin_um": [800.0, 200.0], "outline_um": [100.0, 100.0], "orient": "R0"}


def _plan(taps, core_y=200.0, extra=None):
    t = {"outline_um": [2000.0, 2000.0], "hard_cores": [dict(CORE, origin_um=[800.0, core_y])],
         "clock": {"tap_mode": "density", "view_taps": [[n, x, y] for n, (x, y) in taps.items()]}}
    t.update(extra or {})
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["partition_types"]["kv3_pv_v4ne"] = t
    raw.setdefault("clock", {})["tap_offset"] = {"per_port_ps": {"kv3_pv_v4ne": {n: {"TT": 1.0 * i, "FF": 0.8 * i, "tol": 10.0}
                                                                             for i, n in enumerate(BASE_TAPS)}}, "source": "t"}
    return raw


def _sites(monkeypatch):
    """tap_grid reads clock.view_taps (schema already does that first); core taps none"""
    monkeypatch.setattr(schema, "core_taps", lambda P, tn: [])


def _write(path, raw):
    path.write_text(json.dumps(raw, indent=1))
    return path


def _gate(tmp_path, plan, base, monkeypatch, chain=True):
    """the plan_gate_pre TAPREBIND class as _check_unscoped runs it; base handed in as the remap base"""
    _sites(monkeypatch)
    monkeypatch.setattr(G, "fork_map", lambda fn, items, jobs=None: {x: fn(x) for x in items})
    return G.check_taprebind(str(plan), str(base))


def _fails(lines):
    return [x for x in lines if x.startswith("FAIL ")]


# ------------------------------------------------------------------------------------------------- the gate (plan_gate_pre)
def test_class_registered_and_blocking():
    import gate_policy as GP
    assert "TAPREBIND" in G.CLASSES
    assert GP.token_class("TAPREBIND") is None and GP.token_class("TAPREBIND-REMAP") is None


def test_v4ne_renumbering_fails_the_gate(tmp_path, monkeypatch):
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    plan = _write(tmp_path / "plan.json", _plan(RENUM_TAPS, core_y=102.8))   # vports -97.2 um
    f = _fails(_gate(tmp_path, plan, base, monkeypatch))
    assert len(f) == 1 and f[0].startswith("FAIL TAPREBIND kv3_pv_v4ne: 3 tap name(s) now name another site")
    assert "clk_t120 (1657.82,1503.39)->(523.808,1503.39) 1134.02 um" in f[0] and "added clk_t122" in f[0]


def test_edit_that_does_not_touch_tap_sites_passes(tmp_path, monkeypatch):
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    plan = _write(tmp_path / "plan.json", _plan(BASE_TAPS, core_y=102.8))     # core moved, taps where they were
    lines = _gate(tmp_path, plan, base, monkeypatch)
    assert _fails(lines) == [] and any(x.startswith("LIST TAPREBIND types 1 ") for x in lines)
    nudged = dict(BASE_TAPS, clk_t119=(523.858, 1503.392))                    # 0.05 um: inside the 0.1 um tolerance
    plan = _write(tmp_path / "plan2.json", _plan(nudged))
    assert _fails(_gate(tmp_path, plan, base, monkeypatch)) == []


def test_explicit_plan_remap_passes(tmp_path, monkeypatch):
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    remap = {"kv3_pv_v4ne": {n: {"to": TRB_next(n), "from_um": list(BASE_TAPS[n])} for n in ("clk_t119", "clk_t120", "clk_t121")}}
    raw = _plan(RENUM_TAPS, core_y=102.8)
    raw["tap_remap"] = remap
    plan = _write(tmp_path / "plan.json", raw)
    lines = _gate(tmp_path, plan, base, monkeypatch)
    assert _fails(lines) == [] and any("remapped 3" in x for x in lines)


def TRB_next(n):
    return f"clk_t{int(n[5:]) + 1}"


def test_stale_plan_remap_does_not_cover(tmp_path, monkeypatch):
    """a remap recorded for another base site (left over from an earlier edit) covers nothing"""
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    raw = _plan(RENUM_TAPS)
    raw["tap_remap"] = {"kv3_pv_v4ne": {n: {"to": TRB_next(n), "from_um": [1.0, 1.0]} for n in ("clk_t119", "clk_t120", "clk_t121")}}
    plan = _write(tmp_path / "plan.json", raw)
    assert len(_fails(_gate(tmp_path, plan, base, monkeypatch))) == 1


def test_remap_to_a_name_that_is_no_tap_fails(tmp_path, monkeypatch):
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    raw = _plan(RENUM_TAPS)
    raw["tap_remap"] = {"kv3_pv_v4ne": {n: {"to": "clk_t999", "from_um": list(BASE_TAPS[n])} for n in ("clk_t119", "clk_t120", "clk_t121")}}
    plan = _write(tmp_path / "plan.json", raw)
    f = _fails(_gate(tmp_path, plan, base, monkeypatch))
    assert len(f) == 3 and all(x.startswith("FAIL TAPREBIND-REMAP kv3_pv_v4ne: remap clk_t1") for x in f)


def test_vanished_tap_fails(tmp_path, monkeypatch):
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    gone = {k: v for k, v in BASE_TAPS.items() if k != "clk_t121"}
    plan = _write(tmp_path / "plan.json", _plan(gone))
    f = _fails(_gate(tmp_path, plan, base, monkeypatch))
    assert len(f) == 1 and "1 base tap name(s) vanished: clk_t121" in f[0]


def test_tap_riding_its_moved_core_passes(tmp_path, monkeypatch):
    base_taps = dict(BASE_TAPS, clk_t121=(850.0, 250.0))                       # inside u_vport_W (800..900 x 200..300)
    new_taps = dict(BASE_TAPS, clk_t121=(850.0, 152.8))                        # moved with it by -97.2
    base = _write(tmp_path / "base.json", _plan(base_taps))
    plan = _write(tmp_path / "plan.json", _plan(new_taps, core_y=102.8))
    lines = _gate(tmp_path, plan, base, monkeypatch)
    assert _fails(lines) == [] and any("rode-with-core 1" in x for x in lines)
    plan = _write(tmp_path / "plan2.json", _plan(dict(BASE_TAPS, clk_t121=(850.0, 140.0)), core_y=102.8))   # not by the core offset
    base = _write(tmp_path / "base2.json", _plan(base_taps))
    assert len(_fails(_gate(tmp_path, plan, base, monkeypatch))) == 1


def test_reshaped_type_warns_not_fails(tmp_path, monkeypatch):
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    plan = _write(tmp_path / "plan.json", _plan(RENUM_TAPS, extra={"outline_um": [2100.0, 2000.0]}))
    lines = _gate(tmp_path, plan, base, monkeypatch)
    assert _fails(lines) == [] and any(x.startswith("WARN TAPREBIND-RESHAPED kv3_pv_v4ne") for x in lines)
    monkeypatch.setenv("OT_PRE_TAPREBIND_RESHAPED_BLOCK", "1")
    assert len(_fails(_gate(tmp_path, plan, base, monkeypatch))) == 1


# ------------------------------------------------------------------------------------------------- override receipts
def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _receipt(plan, plan_in, remap=None, tn="kv3_pv_v4ne"):
    rc = {"plan_in": str(plan_in), "plan_in_sha256": _sha(plan_in), "out": str(plan), "out_sha256": _sha(plan),
          "report": {"type": tn, "tap_check": {"remap": remap} if remap else {}}}
    Path(str(plan) + ".receipt.json").write_text(json.dumps(rc))


def test_receipt_chain_root_is_the_base_and_its_remap_covers(tmp_path, monkeypatch):
    root = _write(tmp_path / "root.json", _plan(BASE_TAPS))
    hop1 = _write(tmp_path / "hop1.json", _plan(RENUM_TAPS, core_y=102.8))
    hop2 = _write(tmp_path / "hop2.json", dict(_plan(RENUM_TAPS, core_y=102.8), note_hop=2))
    elsewhere = _write(tmp_path / "plan_of_record.json", _plan(RENUM_TAPS, core_y=102.8))   # the remap base agrees with the plan
    _receipt(hop1, root)
    _receipt(hop2, hop1)
    lines = _gate(tmp_path, hop2, elsewhere, monkeypatch)
    assert any(x == f"LIST TAPREBIND-BASE {root} (override receipt chain)" for x in lines)
    assert len(_fails(lines)) == 1                                              # judged against the chain root, not the plan of record
    _receipt(hop1, root, remap={"clk_t119": "clk_t120", "clk_t120": "clk_t121", "clk_t121": "clk_t122"})
    lines = _gate(tmp_path, hop2, elsewhere, monkeypatch)
    assert _fails(lines) == [] and any("remapped 3" in x for x in lines)


def test_receipt_for_another_plan_is_ignored(tmp_path, monkeypatch):
    root = _write(tmp_path / "root.json", _plan(BASE_TAPS))
    plan = _write(tmp_path / "plan.json", _plan(RENUM_TAPS))
    _receipt(plan, root, remap={"clk_t119": "clk_t120", "clk_t120": "clk_t121", "clk_t121": "clk_t122"})
    raw = json.loads(plan.read_text())
    raw["edited_after"] = 1
    plan.write_text(json.dumps(raw))                                            # out_sha256 no longer matches: receipt not this plan's
    assert TRB.receipt_chain(plan) == []
    assert len(_fails(_gate(tmp_path, plan, root, monkeypatch))) == 1


def test_chain_remaps_compose_hops():
    chain = [(None, {"report": {"type": "T", "tap_check": {"remap": {"b": "c"}}}}),     # newest
             (None, {"report": {"type": "T", "tap_check": {"remap": {"a": "b"}}}})]     # oldest
    # hop 2's "b" is hop 1's target (the root's a), not the root's b: it composes a -> c and never covers the root's b
    assert TRB.chain_remaps(chain) == {"T": {"a": ("c", None)}}
    chain = [(None, {"report": {"type": "T", "tap_check": {"remap": {"x": "y"}}}}),
             (None, {"report": {"type": "T", "tap_check": {"remap": {"a": "b"}}}})]
    assert TRB.chain_remaps(chain) == {"T": {"a": ("b", None), "x": ("y", None)}}    # a root name hop 1 left alone


def test_remap_onto_a_tap_away_from_the_old_site_fails(tmp_path, monkeypatch):
    """off by one: clk_t119's base site (523.808) is now clk_t120; a remap onto clk_t121 (1657.8) points ~1134 um away"""
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    raw = _plan(RENUM_TAPS)
    to = {"clk_t119": "clk_t121", "clk_t120": "clk_t121", "clk_t121": "clk_t122"}
    raw["tap_remap"] = {"kv3_pv_v4ne": {n: {"to": to[n], "from_um": list(BASE_TAPS[n])} for n in to}}
    plan = _write(tmp_path / "plan.json", raw)
    f = _fails(_gate(tmp_path, plan, base, monkeypatch))
    assert len(f) == 1 and f[0].startswith("FAIL TAPREBIND-REMAP kv3_pv_v4ne: remap clk_t119 -> clk_t121 lands 1134.016 um")


def test_retap_record_remap_makes_the_renumbering_declared(tmp_path, monkeypatch):
    import retap
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    raw = _plan(RENUM_TAPS)
    got = retap.record_remap(raw, "kv3_pv_v4ne", [(n, x, y) for n, (x, y) in BASE_TAPS.items()],
                             [(n, x, y) for n, (x, y) in RENUM_TAPS.items()])
    assert got == {"clk_t119": "clk_t120", "clk_t120": "clk_t121", "clk_t121": "clk_t122"}
    assert schema.validate({**json.loads((HERE / "examples/tiny_plan.json").read_text()), "tap_remap": raw["tap_remap"]}) == []
    plan = _write(tmp_path / "plan.json", raw)
    assert _fails(_gate(tmp_path, plan, base, monkeypatch)) == []


def test_retap_manhattan_pick_is_accepted_coord_repro():
    """COORD PR#42 review: old (0,0); A (3,3) is Euclid-nearer (4.24) but B (5.5,0) is Manhattan-nearer (5.5 < 6).  retap.tap_map
    records B; the gate must accept retap's own pick (A, the Euclidean-nearest, is accepted too); a far tap is refused."""
    import retap
    before, after = {"t": (0.0, 0.0)}, {"A": (3.0, 3.0), "B": (5.5, 0.0)}
    got = retap.record_remap({}, "T", [("t", 0.0, 0.0)], [(n, x, y) for n, (x, y) in after.items()])
    assert got == {"t": "B"}
    res = TRB.judge("T", before, after, [], {"t": ("B", (0.0, 0.0))})
    assert res["bad_remap"] == [] and res["remapped"] == [("t", "B")] and res["vanished"] == []
    far = dict(after, C=(50.0, 0.0))
    assert TRB.judge("T", before, far, [], {"t": ("C", (0.0, 0.0))})["bad_remap"][0][:2] == ("t", "C")


def test_retap_pick_through_the_gate_and_under_a_frame_shift(tmp_path, monkeypatch):
    import retap
    base_taps = {"clk": (10.0, 10.0), "clk_t1": (1000.0, 1000.0)}
    new_taps = {"clk": (10.0, 10.0), "clk_t2": (1003.0, 1003.0), "clk_t3": (1005.5, 1000.0)}
    base = _write(tmp_path / "base.json", _plan(base_taps))
    raw = _plan(new_taps)
    retap.record_remap(raw, "kv3_pv_v4ne", [(n, x, y) for n, (x, y) in base_taps.items()],
                       [(n, x, y) for n, (x, y) in new_taps.items()])
    assert raw["tap_remap"]["kv3_pv_v4ne"]["clk_t1"]["to"] == "clk_t3"
    assert _fails(_gate(tmp_path, _write(tmp_path / "plan.json", raw), base, monkeypatch)) == []
    # frame shift dx: retap ran on the unshifted base, the gate reads the base shifted by dx; both frames give retap's pick
    res = TRB.judge("T", {"t": (10.0, 0.0)}, {"A": (13.0, 3.0), "B": (15.5, 0.0)}, [], {"t": ("B", (0.0, 0.0))}, frame_dx=10.0)
    assert res["bad_remap"] == [] and res["remapped"] == [("t", "B")]


def test_unreceipted_edit_before_a_receipted_override_is_judged_against_the_remap_base(tmp_path, monkeypatch):
    p0 = _write(tmp_path / "plan_of_record.json", _plan(BASE_TAPS))
    p1 = _write(tmp_path / "p1.json", _plan(RENUM_TAPS))                       # renumbered, no receipt
    p2 = _write(tmp_path / "p2.json", dict(_plan(RENUM_TAPS), note_hop=2))     # receipted override of p1, taps unchanged
    _receipt(p2, p1)
    lines = _gate(tmp_path, p2, p0, monkeypatch)
    assert [x.split()[1] for x in _fails(lines)] == ["TAPREBIND"]
    assert sum(x.startswith("LIST TAPREBIND-BASE ") for x in lines) == 2


def test_malformed_receipt_and_relative_paths_do_not_crash(tmp_path, monkeypatch):
    root = _write(tmp_path / "root.json", _plan(BASE_TAPS))
    plan = _write(tmp_path / "plan.json", _plan(RENUM_TAPS))
    rc = {"plan_in": str(root), "plan_in_sha256": _sha(root), "out_sha256": _sha(plan), "tap_remap": {"kv3_pv_v4ne": ["x"]},
          "report": "not a dict"}
    Path(str(plan) + ".receipt.json").write_text(json.dumps(rc))
    lines = _gate(tmp_path, plan, root, monkeypatch)
    assert [x.split()[1] for x in _fails(lines)] == ["TAPREBIND"]              # judged; malformed remaps cover nothing
    monkeypatch.chdir(tmp_path)
    assert G.check_taprebind("plan.json", "root.json")[-1].startswith("LIST TAPREBIND-BASE ")


def test_no_base_fails_unless_demoted(tmp_path, monkeypatch):
    """PRE-UNRESOLVED-FAIL-1216 (KV-HUBC: a plan outside its tree has no bind_of_record): no base = not compared = FAIL"""
    plan = _write(tmp_path / "plan.json", _plan(RENUM_TAPS))
    _sites(monkeypatch)
    monkeypatch.delenv("OT_PRE_TAPREBIND_UNCHECKED", raising=False)
    f = _fails(G.check_taprebind(str(plan), None))
    assert len(f) == 1 and f[0].startswith("FAIL TAPREBIND-UNCHECKED plan ") and "no base" in f[0]
    monkeypatch.setenv("OT_PRE_TAPREBIND_UNCHECKED", "warn")
    assert _fails(G.check_taprebind(str(plan), None)) == []


def test_plan_remap_schema():
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["tap_remap"] = {"src": {"clk_t3": {"to": "clk_t4", "from_um": [1.0, 2.0]}}}
    assert schema.validate(raw) == []
    raw["tap_remap"] = {"src": {"clk_t3": {"to": "clk_t4"}}}                    # from_um is required: a remap pins its base site
    assert schema.validate(raw) != []


# ------------------------------------------------------------------------------------------------- tap_offset_cover fill
def test_fill_warns_on_rows_for_rebound_names(tmp_path, monkeypatch, capsys):
    _sites(monkeypatch)
    base_raw = _plan(BASE_TAPS)
    base = _write(tmp_path / "base.json", base_raw)
    raw = _plan(RENUM_TAPS, core_y=102.8)
    out = {}
    C.fill(raw, tmp_path / "plan.json", base=(base_raw, base), rebind_out=out)
    txt = capsys.readouterr().out
    assert "WARN TAPOFF-REBIND kv3_pv_v4ne: 3 kept row(s) are keyed by a tap name now at another site" in txt
    assert sorted(out["kv3_pv_v4ne"]["kept"]) == ["clk_t119", "clk_t120", "clk_t121"]
    assert "clk_t122" in raw["clock"]["tap_offset"]["per_port_ps"]["kv3_pv_v4ne"]          # the fill still runs


def test_fill_warns_when_it_adds_a_row_for_a_name_the_base_had_elsewhere(tmp_path, monkeypatch, capsys):
    _sites(monkeypatch)
    base_raw = _plan(BASE_TAPS)
    base = _write(tmp_path / "base.json", base_raw)
    raw = _plan(RENUM_TAPS)
    del raw["clock"]["tap_offset"]["per_port_ps"]["kv3_pv_v4ne"]["clk_t121"]                # its row was dropped as stale
    out = {}
    C.fill(raw, tmp_path / "plan.json", base=(base_raw, base), rebind_out=out)
    txt = capsys.readouterr().out
    assert "WARN TAPOFF-REBIND kv3_pv_v4ne: fill adds a row for 1 tap name(s) the base had at another site: clk_t121" in txt
    assert out["kv3_pv_v4ne"]["added"] == ["clk_t121"]


def test_fill_is_quiet_without_a_rebind(tmp_path, monkeypatch, capsys):
    _sites(monkeypatch)
    base_raw = _plan(BASE_TAPS)
    base = _write(tmp_path / "base.json", base_raw)
    out = {}
    C.fill(_plan(BASE_TAPS, core_y=102.8), tmp_path / "plan.json", base=(base_raw, base), rebind_out=out)
    assert "TAPOFF-REBIND" not in capsys.readouterr().out and out == {}


# ------------------------------------------------------------------------------------------------- TAPREBIND-UNLOADABLE-1216
def _goal_table_missing(*_a, **_k):
    """what mis-staged tools raise (KV-PV-REBUILD: gen_phys imports autopilot/goal_table, not staged next to die_plan)"""
    raise ModuleNotFoundError("No module named 'goal_table'", name="goal_table")


def _changed(tmp_path):
    base = _write(tmp_path / "base.json", _plan(BASE_TAPS))
    plan = _write(tmp_path / "plan.json", _plan(RENUM_TAPS, core_y=102.8))
    return plan, base


def test_unloadable_plan_fails_naming_the_module(tmp_path, monkeypatch):
    plan, base = _changed(tmp_path)
    monkeypatch.setattr(TRB, "solve_sites", _goal_table_missing)
    monkeypatch.delenv("OT_PRE_TAPREBIND_UNCHECKED", raising=False)
    f = _fails(G.check_taprebind(str(plan), str(base)))
    assert len(f) == 1 and f[0].startswith("FAIL TAPREBIND-UNCHECKED plan ") and "missing module 'goal_table'" in f[0]
    import gate_policy as GP
    assert GP.demote(f) == f                                                   # blocking, not report-only
    monkeypatch.setenv("OT_PRE_TAPREBIND_UNCHECKED", "warn")                  # the explicit override demotes it
    lines = G.check_taprebind(str(plan), str(base))
    assert _fails(lines) == [] and any(x.startswith("WARN TAPREBIND-UNCHECKED plan ") for x in lines)


def test_type_whose_solver_cannot_import_fails(tmp_path, monkeypatch):
    plan, base = _changed(tmp_path)
    monkeypatch.delenv("OT_PRE_TAPREBIND_UNCHECKED", raising=False)
    why = ({}, set(), "ModuleNotFoundError: No module named 'goal_table'")
    lines = TRB.findings(str(plan), str(base), solve=lambda raw, path, tns: {tn: why for tn in tns})
    assert [x.split()[1] for x in _fails(lines)] == ["TAPREBIND-UNCHECKED"]
    refuse = ({}, set(), "ValueError: added tap clk_t5 violates spacing")      # a solver refusal stays TAPOFF's finding
    assert _fails(TRB.findings(str(plan), str(base), solve=lambda raw, path, tns: {tn: refuse for tn in tns})) == []


def test_unreadable_base_fails(tmp_path, monkeypatch):
    plan, base = _changed(tmp_path)
    base.write_text("{ not json")
    monkeypatch.delenv("OT_PRE_TAPREBIND_UNCHECKED", raising=False)
    _sites(monkeypatch)
    assert [x.split()[1] for x in _fails(G.check_taprebind(str(plan), str(base)))] == ["TAPREBIND-UNCHECKED"]


def test_base_rejected_by_schema_warns_plan_fails_import_fails(tmp_path, monkeypatch):
    """review PR#50: a BASE the current schema rejects (an older plan of record) is WARN; the same on the PLAN, or an import failure
    on either side, is FAIL"""
    plan, base = _changed(tmp_path)
    monkeypatch.delenv("OT_PRE_TAPREBIND_UNCHECKED", raising=False)

    def solve_on(bad_path, exc):
        def solve(raw, path, tns):
            if str(path) == str(bad_path):
                raise exc
            return {tn: ({}, set(), None) for tn in tns}
        return solve
    lines = TRB.findings(str(plan), str(base), solve=solve_on(base, TRB.SchemaLoadError("schema: unknown key 'old_key'")))
    assert _fails(lines) == [] and lines[0].startswith("WARN TAPREBIND-UNCHECKED base ")
    lines = TRB.findings(str(plan), str(base), solve=solve_on(plan, TRB.SchemaLoadError("schema: unknown key 'k'")))
    assert _fails(lines)[0].startswith("FAIL TAPREBIND-UNCHECKED plan ")
    lines = TRB.findings(str(plan), str(base), solve=solve_on(base, ModuleNotFoundError("No module named 'goal_table'", name="goal_table")))
    assert _fails(lines)[0].startswith("FAIL TAPREBIND-UNCHECKED base ") and "missing module 'goal_table'" in lines[0]


def test_base_side_checker_crash_fails(tmp_path, monkeypatch):
    """COORD PR#50 follow-up: only a schema.Plan refusal (SchemaLoadError) or an unreadable input of the BASE is WARN; a checker bug
    while solving the base (TypeError / KeyError / AttributeError / a bare ValueError) is FAIL, also with $OT_PRE_TAPREBIND_UNCHECKED=warn"""
    plan, base = _changed(tmp_path)

    def solve_on_base(exc):
        def solve(raw, path, tns):
            if str(path) == str(base):
                raise exc
            return {tn: ({}, set(), None) for tn in tns}
        return solve
    for env in ({}, {"OT_PRE_TAPREBIND_UNCHECKED": "warn"}):
        for exc in (TypeError("string indices must be integers"), KeyError("outline_um"), AttributeError("x"),
                    ValueError("too many values to unpack")):
            lines = TRB.findings(str(plan), str(base), solve=solve_on_base(exc), env=env)
            assert lines[0].startswith("FAIL TAPREBIND-UNCHECKED base "), (env, exc, lines[0])
            assert "checker crash" in lines[0] and "OT_PRE_TAPREBIND_UNCHECKED" not in lines[0]     # no env hint that cannot help
        lines = TRB.findings(str(plan), str(base), solve=solve_on_base(TRB.SchemaLoadError("schema: unknown key")), env=env)
        assert lines[0].startswith("WARN TAPREBIND-UNCHECKED base ")
    assert TRB.load_level(OSError("x"), "base", {}) == "WARN"                    # a base input the candidate cannot fix
    assert TRB.load_level(OSError("x"), "plan", {}) == "FAIL"
    assert TRB.load_level(OSError("x"), "plan", {"OT_PRE_TAPREBIND_UNCHECKED": "warn"}) == "WARN"
    assert TRB.load_level(TRB.SchemaLoadError("x"), "plan", {"OT_PRE_TAPREBIND_UNCHECKED": "warn"}) == "WARN"   # plan refusal demotable


def test_real_schema_plan_refusal_is_a_schema_load_error(tmp_path, monkeypatch):
    """schema.Plan refuses an old / malformed plan with KeyError / TypeError: solve_sites reports it as SchemaLoadError, so a base of
    that kind is WARN and the same candidate plan is FAIL (env-demotable), never an undemotable crash"""
    plan, base = _changed(tmp_path)
    old = json.loads(base.read_text())
    old["die"] = "x"                                                           # TypeError: string indices must be integers
    base.write_text(json.dumps(old))
    _sites(monkeypatch)
    monkeypatch.delenv("OT_PRE_TAPREBIND_UNCHECKED", raising=False)
    try:
        TRB.solve_sites(old, base, ["kv3_pv_v4ne"])
        raise AssertionError("schema.Plan accepted die 'x'")
    except TRB.SchemaLoadError as e:
        assert "TypeError" in str(e)
    lines = TRB.findings(str(plan), str(base))
    assert lines[0].startswith("WARN TAPREBIND-UNCHECKED base ") and _fails(lines) == []
    lines = TRB.findings(str(base), str(plan))                                 # the refused plan as the candidate
    assert lines[0].startswith("FAIL TAPREBIND-UNCHECKED plan ") and "not loadable" in lines[0]


def test_checker_crash_fails_even_with_the_override(tmp_path, monkeypatch):
    plan, base = _changed(tmp_path)
    monkeypatch.setenv("OT_PRE_TAPREBIND_UNCHECKED", "warn")

    def boom(*_a, **_k):
        raise KeyError("judge bug")
    monkeypatch.setattr(TRB, "findings", boom)
    f = _fails(G.check_taprebind(str(plan), str(base)))
    assert len(f) == 1 and "checker crash KeyError" in f[0]


def test_whole_plan_unchecked_line_survives_the_scope():
    names = {"kv3_pv_v4ne", "other"}
    line = "FAIL TAPREBIND-UNCHECKED plan /p.json not loadable (ValueError: partition type other: bad); tap names not compared"
    assert G.scope_lines([line], {"kv3_pv_v4ne"}, names) == [line]
    per_type = "WARN TAPREBIND-UNCHECKED other: tap grid not solved (plan: ValueError: x)"
    assert G.scope_lines([per_type], {"kv3_pv_v4ne"}, names) == []


def test_import_error_messages():
    assert "missing module 'goal_table'" in TRB.describe_error(ModuleNotFoundError("No module named 'goal_table'", name="goal_table"))
    msg = TRB.describe_error(ImportError("cannot import name 'foo' from 'schema'", name="schema"))
    assert "missing module" not in msg and "version skew" in msg


def test_unchecked_line_names_the_importing_side(tmp_path, monkeypatch):
    plan, base = _changed(tmp_path)
    monkeypatch.delenv("OT_PRE_TAPREBIND_UNCHECKED", raising=False)

    def solve(raw, path, tns):
        why = "ValueError: added tap violates spacing" if str(path) == str(plan) else "ModuleNotFoundError: No module named 'goal_table'"
        return {tn: ({}, set(), why) for tn in tns}
    f = _fails(TRB.findings(str(plan), str(base), solve=solve))
    assert len(f) == 1 and "base: ModuleNotFoundError" in f[0]


def test_unloadable_plan_through_the_pre_and_skip(tmp_path, monkeypatch):
    """the PRE as the bind runs it: FAIL TAPREBIND-UNCHECKED; --skip TAPREBIND passes the class"""
    plan, base = _changed(tmp_path)
    monkeypatch.setattr(TRB, "solve_sites", _goal_table_missing)
    monkeypatch.delenv("OT_PRE_TAPREBIND_UNCHECKED", raising=False)
    monkeypatch.setattr(G, "fork_map", lambda fn, items, jobs=None: {x: fn(x) for x in items})
    others = [c for c in G.CLASSES if c != "TAPREBIND"]

    def tb(fs):
        return [x for x in fs if x.startswith(("FAIL ", "WARN ")) and "TAPREBIND" in x.split()[1]]
    got = tb(G.check(str(tmp_path), str(plan), skip=others, remap=str(base)))
    assert len(got) == 1 and got[0].startswith("FAIL TAPREBIND-UNCHECKED plan ") and "goal_table" in got[0]
    assert tb(G.check(str(tmp_path), str(plan), skip=others + ["TAPREBIND"], remap=str(base))) == []
