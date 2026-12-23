"""FSTART-DEPTH-CLASS: fstart_depth_fix.py pure parts (classify / pick / repick_type / type_ops / apply_ops) on synthetic
types, plus the generator rule it asks (clock_landings._local_resets 'release edge would move') parsed by MISMATCH."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fstart_depth_fix as F  # noqa: E402


def _c(ok, old=None, od=None, cd=None, raw="rst_rl_1", red=None, err=None):
    return dict(ok=ok, old=old, old_depth=od, copy_depth=cd, raw=raw, rederived_from=red, error=err)


def _tree():
    rel = [dict(q="rst_rl_1", depth=7, xy=[100.0, 100.0]),
           dict(q="rst_rl_2", depth=8, xy=[150.0, 100.0]),     # 50 um from the leaf
           dict(q="rst_rl_3", depth=8, xy=[110.0, 100.0]),     # 10 um, but ported
           dict(q="rst_rl_4", depth=8, xy=[120.0, 100.0]),     # 20 um, name collides with an anchor row of another depth
           dict(q="rst_rl_5", depth=8, xy=[600.0, 100.0]),
           dict(q="rst_n_t3", depth=9, xy=[100.0, 100.0])]
    return dict(relays=rel)


def _type():
    return dict(clock=dict(
        landing_local_resets=[dict(name="fstart_1", raw="rst_rl_1", xy_um=[100.0, 100.0], consumers=["u_cland_origin"]),
                              dict(name="fstart_0", raw="rst_rl_9", xy_um=[0.0, 0.0], consumers=["u_cland_fstart_ft0_o"])],
        reset_tree_anchor=dict(inputs=dict(taps="x"), tol_um=300.0,
                               relays=dict(rst_rl_1=dict(depth=7, xy=[100.0, 100.0]), rst_rl_9=dict(depth=8, xy=[0.0, 0.0]),
                                           rst_rl_4=dict(depth=6, xy=[1.0, 1.0])))))


def test_mismatch_regex_matches_the_generator_message():
    msg = ("col_h9_r0_p5__t1__pvbca8d846: landing_local_resets.fstart_1: consumer u_cland_origin reset rst_n_t38 depth 9 != "
           "copy depth 8 (raw rst_rl_24): release edge would move")
    m = F.MISMATCH.search(msg)
    assert m and m.groups() == ("fstart_1", "u_cland_origin", "rst_n_t38", "9", "8", "rst_rl_24")


def test_generator_message_format_unchanged():
    src = (Path(__file__).resolve().parent / "clock_landings.py").read_text()
    assert 'f"copy depth {depth(raw) + 1} (raw {raw}): release edge would move"' in src
    assert 'consumer {c} reset {old} depth {depth(old)} != "' in src


def test_classify():
    probe = {
        "a": dict(raw="r", plan_raw="r", consumers={"c1": _c(True, cd=9)}),
        "b": dict(raw="r", plan_raw="r", consumers={"c1": _c(False, "rst_n_t38", 9, 8)}),
        "c": dict(raw="r", plan_raw="r", consumers={"c1": _c(False, "x", 9, 8), "c2": _c(False, "y", 10, 8)}),
        "d": dict(raw="r", plan_raw="r", consumers={"c1": _c(False, err="raw 'r' has no registered wavefront driver")}),
        "e": dict(raw="r2", plan_raw="r", consumers={"c1": _c(True, cd=9)}),
        "f": dict(raw="r", plan_raw="r", consumers={"c1": _c(True, cd=9, red="r0")}),
        "g": dict(raw="r", plan_raw="r", consumers={"c1": _c(False, "x", 9, 8), "c2": _c(True, cd=8)}),
    }
    rows = F.classify(probe)
    assert rows["a"]["cls"] == "OK"
    assert rows["b"]["cls"] == "MISMATCH" and rows["b"]["need_depth"] == 8
    assert rows["c"]["cls"] == "SPLIT" and rows["c"]["need_depths"] == [8, 9]
    assert rows["d"]["cls"] == "OTHER"
    assert rows["e"]["cls"] == "SAME-DEPTH" and rows["f"]["cls"] == "SAME-DEPTH"
    assert rows["g"]["cls"] == "SPLIT"           # an OK consumer pins the current depth: no single raw serves both


def test_pick_skips_ported_colliding_and_far():
    t = _tree()
    anc = _type()["clock"]["reset_tree_anchor"]["relays"]
    q, r, d = F.pick([100.0, 100.0], 8, t["relays"], {"rst_rl_3"}, 300.0, anc)
    assert q == "rst_rl_2" and d == 50.0
    q, r, d = F.pick([100.0, 100.0], 8, t["relays"], {"rst_rl_3", "rst_rl_2"}, 300.0, anc)
    assert q is None and r["q"] == "rst_rl_5" and d == 500.0
    q, _r, _d = F.pick([100.0, 100.0], 9, t["relays"], set(), 300.0, anc)
    assert q is None                              # rst_n_t<k> is never a raw (rst_rl_<k> only)


def test_repick_type_ops_roundtrip_and_idempotent():
    tn, t, tree = "col_x", _type(), _tree()
    rows = F.classify({"fstart_1": dict(raw="rst_rl_1", plan_raw="rst_rl_1", xy_um=[100.0, 100.0],
                                        consumers={"u_cland_origin": _c(False, "rst_n_t38", 9, 8, raw="rst_rl_1")}),
                       "fstart_0": dict(raw="rst_rl_9", plan_raw="rst_rl_9", xy_um=[0.0, 0.0],
                                        consumers={"u_cland_fstart_ft0_o": _c(True, cd=9, raw="rst_rl_9")})})
    ck, reps, unfixed = F.repick_type(tn, t, rows, tree, {"rst_rl_3"}, 300.0)
    assert not unfixed and len(reps) == 1
    x = reps[0]
    assert (x["cls"], x["old_raw"], x["new_raw"], x["new_depth"], x["copy_depth"]) == ("DEPTH-CHANGE", "rst_rl_1", "rst_rl_2", 8, 9)
    assert x["start_release_ok"] and x["consumers"]["u_cland_origin"]["reset_depth"] == 9
    rel = ck["reset_tree_anchor"]["relays"]
    assert "rst_rl_1" not in rel and rel["rst_rl_2"] == dict(depth=8, xy=[150.0, 100.0]) and "rst_rl_9" in rel
    assert rel["rst_rl_4"] == dict(depth=6, xy=[1.0, 1.0])    # unrelated rows untouched
    assert ck["reset_tree_anchor"]["inputs"] == dict(taps="x")
    ops = F.type_ops(tn, t["clock"], ck)
    paths = {o["path"]: o for o in ops}
    assert paths[f"/partition_types/{tn}/clock/landing_local_resets/0/raw"]["old"] == "rst_rl_1"
    assert paths[f"/partition_types/{tn}/clock/reset_tree_anchor/relays/rst_rl_1"]["op"] == "remove"
    assert paths[f"/partition_types/{tn}/clock/reset_tree_anchor/relays/rst_rl_2"]["op"] == "add"
    plan = dict(partition_types={tn: copy.deepcopy(t)})
    n, noop, conf = F.apply_ops(plan, ops)
    assert (n, noop, conf) == (3, 0, [])
    assert plan["partition_types"][tn]["clock"] == ck
    n, noop, conf = F.apply_ops(plan, ops)       # second apply: all no-ops
    assert (n, noop, conf) == (0, 3, [])


def test_apply_refuses_a_changed_old_value():
    tn, t = "col_x", _type()
    ops = [dict(op="replace", path=f"/partition_types/{tn}/clock/landing_local_resets/0/raw", old="rst_rl_77", value="rst_rl_2")]
    plan = dict(partition_types={tn: copy.deepcopy(t)})
    n, noop, conf = F.apply_ops(plan, ops)
    assert n == 0 and conf and conf[0]["why"] == "old-value mismatch"
    assert plan["partition_types"][tn] == t


def test_old_anchor_row_kept_while_still_referenced():
    tn, t, tree = "col_x", _type(), _tree()
    t["clock"]["landing_reader_start"] = dict(branches=dict(ft0_i=dict(stages=[dict(raw_reset="rst_rl_1")])))
    rows = F.classify({"fstart_1": dict(raw="rst_rl_1", plan_raw="rst_rl_1", xy_um=[100.0, 100.0],
                                        consumers={"u_cland_origin": _c(False, "rst_n_t38", 9, 8)})})
    ck, reps, _u = F.repick_type(tn, t, rows, tree, set(), 300.0)
    assert reps[0]["new_raw"] == "rst_rl_3"
    assert "rst_rl_1" in ck["reset_tree_anchor"]["relays"]       # the START stage still names it


def test_split_and_no_candidate_are_unfixed():
    tn, t, tree = "col_x", _type(), _tree()
    rows = F.classify({"fstart_1": dict(raw="rst_rl_1", plan_raw="rst_rl_1", xy_um=[100.0, 100.0],
                                        consumers={"a": _c(False, "x", 9, 8), "b": _c(False, "y", 11, 8)}),
                       "fstart_0": dict(raw="rst_rl_9", plan_raw="rst_rl_9", xy_um=[0.0, 0.0],
                                        consumers={"c": _c(False, "z", 13, 9)})})
    ck, reps, unfixed = F.repick_type(tn, t, rows, tree, set(), 300.0)
    assert not reps and {u["cls"] for u in unfixed} == {"SPLIT", "NO-CANDIDATE"}
    assert ck == t["clock"]


def test_probe_replays_full_emitter_for_native_bank(tmp_path, monkeypatch):
    import json

    import reset_tree
    import reset_anchor
    import schema
    import taps
    from test_clock_landings import vehicle
    from test_native_capture_local_reset import CAPTURE, RAW

    plan, table = vehicle()
    bank = "u_bin_i_hp_fault_N_q_d1"
    plan["partition_types"]["B"]["clock"] = {"landing_local_resets": [
        dict(name="bank_copy", raw="rst_rl_378", xy_um=[1.0, 2.0], consumers=[bank])
    ]}
    plan_path = tmp_path / "plan.json"
    table_path = tmp_path / "landings.json"
    asbuilt_path = tmp_path / "asbuilt.json"
    plan_path.write_text(json.dumps(plan))
    table_path.write_text(json.dumps(table))
    asbuilt_path.write_text(json.dumps({"clock_landing_table": str(table_path)}))
    monkeypatch.setattr(F, "CTX", F._Ctx())
    monkeypatch.setattr(sys, "path", sys.path[:])
    monkeypatch.setattr(taps, "PLAN_DIR", taps.PLAN_DIR)
    monkeypatch.setattr(schema, "Plan", lambda raw, _path: raw)
    monkeypatch.setattr(reset_tree, "for_type", lambda *_: {"relays": []})
    monkeypatch.setattr(reset_anchor, "ported", lambda *_: set())
    rtl = RAW + CAPTURE + """
    wire rst_n_t0, rr_parent, run;
    ot_dp_rgate u_rrl_0 (.clk(clk), .d(rr_parent), .run(run), .q(rst_n_t0));
    """
    monkeypatch.setattr(reset_tree, "rtl_lines", lambda _: rtl.splitlines())
    F.setup(plan_path, asbuilt_path, None, Path(__file__).parent)
    probe = F.probe_type("B")
    assert "error" not in probe, probe
    assert probe["probe"]["bank_copy"]["consumers"][bank]["copy_depth"] == 8

    # The per-consumer replay must use the real validator, not the capture override.
    rtl = rtl.replace("raw wire depth 7", "raw wire depth 6")
    mutant = F.probe_type("B")
    verdict = F.classify(mutant["probe"])["bank_copy"]
    assert verdict["cls"] == "MISMATCH" and verdict["need_depth"] == 7, verdict


def test_relax_um_pins_a_relay_past_the_reach():
    """DIE-S81-KV chain q NO-CANDIDATE: nearest relay of the needed depth 327 um away, reach 300: only --relax-um takes it, with the distance listed"""
    tree = {"relays": [{"q": "rst_rl_408", "depth": 9, "xy": [327.0, 0.0]}]}
    t = {"clock": {"landing_local_resets": [{"name": "fstart_3", "raw": "rst_rl_5", "xy_um": [0.0, 0.0]}]}}
    rows = {"fstart_3": {"cls": "MISMATCH", "need_depth": 9, "consumers": {"c": {"old": "r", "old_depth": 10}}}}
    ck, reps, unfixed = F.repick_type("t", t, rows, tree, set(), 300.0)
    assert not reps and unfixed[0]["cls"] == "NO-CANDIDATE" and unfixed[0]["nearest_um"] == 327.0
    ck, reps, unfixed = F.repick_type("t", t, rows, tree, set(), 300.0, relax_um=30.0)
    assert not unfixed and reps[0]["relaxed"] is True and reps[0]["over_reach_um"] == 27.0
    assert ck["landing_local_resets"][0]["raw"] == "rst_rl_408"
    ck, reps, unfixed = F.repick_type("t", t, rows, tree, set(), 300.0, relax_um=20.0)
    assert unfixed and not reps          # 327 > 320


# ---- --standins: a declared stand-in relay instead of NO-CANDIDATE (COORD 12-23: kv512U fstart_4, depth 11, nearest relay 325.7 um)

def _st_tree():
    rl = lambda n, d, depth, xy: dict(name=f"u_rrl_{n}", xy=list(xy), d=d, q=f"rst_rl_{n}", depth=depth, tap=None, kind="wire")
    return dict(root=(0.0, 0.0), depth=3, relays=[rl(0, "rst_root_n", 1, (100.0, 0.0)), rl(1, "rst_rl_0", 2, (200.0, 0.0)), rl(2, "rst_rl_1", 3, (300.0, 0.0))],
                max_hop_um=100.0, n_tree=3, n_pad=0, taps=[], reach_um=300.0)


def _st_args():
    return dict(outline=(1000.0, 1000.0), clear=8.64, boxes=(), root_xy=(0.0, 0.0), root_net="rst_root_n")


def _st_type(*sites):
    return {"clock": {"landing_local_resets": [{"name": f"fstart_{i}", "raw": "rst_rl_99", "xy_um": list(xy)} for i, xy in enumerate(sites)]}}


def _st_rows(n, depth=3):
    return {f"fstart_{i}": {"cls": "MISMATCH", "need_depth": depth, "consumers": {"c": {"old": "r", "old_depth": depth + 1}}} for i in range(n)}


def test_standin_sits_exactly_at_the_needed_depth_with_every_hop_within_reach_and_is_counted_like_any_relay():
    import reset_tree as RT
    tree, t = _st_tree(), _st_type((650.0, 0.0))                 # the nearest depth-3 relay is 350 um away: NO-CANDIDATE without --standins
    ck, reps, unf = F.repick_type("t", t, _st_rows(1), tree, set(), 300.0)
    assert unf[0]["cls"] == "NO-CANDIDATE" and not reps
    nr = []
    ck, reps, unf = F.repick_type("t", t, _st_rows(1), tree, set(), 300.0, standin=_st_args(), new_rows=nr)
    assert not unf and len(reps) == 1 and reps[0]["new_depth"] == 3 and reps[0]["copy_depth"] == 4 and reps[0]["standin"] == [x["name"] for x in nr]
    assert ck["landing_local_resets"][0]["raw"] == nr[-1]["name"] and nr[-1]["depth"] == 3          # exactly the needed raw depth
    assert abs(nr[-1]["xy"][0] - 650.0) + abs(nr[-1]["xy"][1]) <= 50.0
    tree2 = RT.apply_extra_relays(tree, nr, 300.0, (1000.0, 1000.0), 8.64)         # the bind's own rule: parent depth-1, hop <= reach, name beyond the generated ones
    assert tree2["n_tree"] == tree["n_tree"] + len(nr) and RT.verify(tree2) == []   # counted in the tree like any other relay
    assert tree2["max_hop_um"] <= 300.0 + 1e-6
    assert [x["depth"] for x in nr] == sorted(x["depth"] for x in nr) and nr[0]["parent"] == "rst_rl_0"


def test_standin_never_takes_a_ported_relay_as_parent():
    import reset_tree as RT
    tree, t = _st_tree(), _st_type((650.0, 0.0))                  # reach 500: rst_rl_1 (depth 2, 450 um) would be the parent unless it is ported
    tree["relays"][2]["xy"] = [0.0, 900.0]                          # the depth-3 relay is far: NO-CANDIDATE
    nr = []
    F.repick_type("t", t, _st_rows(1), tree, set(), 500.0, standin=_st_args(), new_rows=nr)
    assert nr[0]["parent"] == "rst_rl_1"
    nr = []
    F.repick_type("t", t, _st_rows(1), tree, {"rst_rl_1"}, 500.0, standin=_st_args(), new_rows=nr)
    assert "rst_rl_1" not in [x["parent"] for x in nr] and nr[0]["parent"] == "rst_rl_0"
    RT.apply_extra_relays(tree, nr, 500.0, (1000.0, 1000.0), 8.64)


def test_two_far_entries_get_distinct_names_beyond_the_tree_and_a_near_second_entry_reuses_the_first_stand_in():
    import reset_tree as RT
    tree, t = _st_tree(), _st_type((650.0, 0.0), (650.0, 600.0))
    tree["relays"][2]["xy"] = [0.0, 900.0]                          # no depth-3 relay in reach of either site: two stand-in chains
    nr = []
    ck, reps, unf = F.repick_type("t", t, _st_rows(2), tree, set(), 500.0, standin=_st_args(), new_rows=nr)
    names = [x["name"] for x in nr]
    assert not unf and len(names) > 2 and len(names) == len(set(names)) and min(int(n.rsplit("_", 1)[1]) for n in names) >= 3
    assert len({e["raw"] for e in ck["landing_local_resets"]}) == 2
    RT.apply_extra_relays(tree, nr, 500.0, (1000.0, 1000.0), 8.64)
    t2, nr2 = _st_type((650.0, 0.0), (650.0, 40.0)), []
    ck2, _r, unf2 = F.repick_type("t", t2, _st_rows(2), tree, set(), 300.0, standin=_st_args(), new_rows=nr2)
    assert not unf2 and ck2["landing_local_resets"][0]["raw"] == ck2["landing_local_resets"][1]["raw"] == nr2[-1]["name"] and len(nr2) == 2


def test_standin_that_depth_cannot_reach_stays_unfixed_with_the_reason():
    tree, t = _st_tree(), _st_type((900.0, 900.0))
    nr = []
    ck, reps, unf = F.repick_type("t", t, _st_rows(1, depth=2), tree, set(), 300.0, standin=_st_args(), new_rows=nr)
    assert not reps and not nr and unf[0]["cls"] == "NO-CANDIDATE" and "cannot be met" in unf[0]["standin_error"]
    assert ck == t["clock"]


def test_standin_is_not_used_when_a_relay_is_in_reach_or_the_option_is_off():
    tree, t = _st_tree(), _st_type((450.0, 0.0))                  # rst_rl_2 (depth 3) is 150 um away
    nr = []
    ck, reps, unf = F.repick_type("t", t, _st_rows(1), tree, set(), 300.0, standin=_st_args(), new_rows=nr)
    assert reps[0]["new_raw"] == "rst_rl_2" and not nr and reps[0]["standin"] is None


def test_extra_relays_op_applies_checks_the_old_value_and_keeps_existing_rows_in_front():
    old = [dict(name="rst_rl_50", xy=[1.0, 1.0], depth=1, parent="rst_root_n", reason="old")]
    new = [dict(name="rst_rl_51", xy=[2.0, 2.0], depth=1, parent="rst_root_n", reason="new")]
    raw = {"partition_types": {"t": {"reset": {"extra_relays": copy.deepcopy(old)}}, "u": {"reset": {}}}}
    op = F.extra_relays_op("t", raw["partition_types"]["t"], new)
    assert op["op"] == "replace" and op["old"] == old and op["value"] == old + new
    n, noop, conf = F.apply_ops(raw, [op]); assert (n, conf) == (1, []) and raw["partition_types"]["t"]["reset"]["extra_relays"] == old + new
    raw["partition_types"]["t"]["reset"]["extra_relays"] = []
    assert F.apply_ops(raw, [op])[2]                                # the plan changed under the ops file: refused
    op2 = F.extra_relays_op("u", raw["partition_types"]["u"], new); assert op2["op"] == "add" and "old" not in op2
    assert F.apply_ops(raw, [op2])[0] == 1


# ---- main(['fix', '--standins']) end to end on a real wavefront plan (examples/tiny_plan.json), the generator probe replaced by a depth rule

def _tiny_main_plan(d):
    import json
    p = json.loads((Path(__file__).parent / "examples/tiny_plan.json").read_text())
    p["reset"].update(release="wavefront", start="broadcast")
    for ty in p["partition_types"].values():
        ty.pop("sources", None)
    ck = p["partition_types"]["mid"]["clock"]
    ck["landing_local_resets"] = [dict(name="fstart_0", raw="rst_rl_12", xy_um=[100.0, 100.0], consumers=["u_c0"])]
    ck["reset_tree_anchor"] = dict(inputs={}, tol_um=300.0, relays={"rst_rl_12": dict(depth=2, xy=[100.0, 100.0])})
    src = Path(d) / "plan.json"
    src.write_text(json.dumps(p))
    ab = Path(d) / "asbuilt.json"
    ab.write_text("{}")
    return src, ab


def _fake_env(monkeypatch, need=5):
    import reset_tree as RT, reset_anchor as RA, schema as S, json

    def setup(plan_path, asbuilt, tree, tools):
        F.CTX.RT, F.CTX.RA = RT, RA
        F.CTX.plan_path = Path(plan_path).resolve()
        F.CTX.raw = json.loads(F.CTX.plan_path.read_text())
        F.CTX.P = S.Plan(json.loads(json.dumps(F.CTX.raw)), F.CTX.plan_path)

    def scan(types, jobs, release=True):
        out = []
        for tn in types:
            tree = RT.for_type(S.Plan(json.loads(json.dumps(F.CTX.raw)), F.CTX.plan_path), tn)
            by = {r["q"]: r for r in tree["relays"]}
            e = F.CTX.raw["partition_types"][tn]["clock"]["landing_local_resets"][0]
            ok = e["raw"] in by and by[e["raw"]]["depth"] == need
            v = dict(ok=ok, raw=e["raw"], old="r", old_depth=None if ok else need + 1, copy_depth=need + 1, rederived_from=None, error=None)
            out.append(dict(type=tn, probe={"fstart_0": dict(raw=e["raw"], plan_raw=e["raw"], xy_um=e["xy_um"], consumers={"u_c0": v})},
                            resolved={}, tree=dict(relays=tree["relays"], root=tree["root"]), ported=sorted(RA.ported(tree))))
        return out, None
    monkeypatch.setattr(F, "setup", setup)
    monkeypatch.setattr(F, "scan", scan)


def test_main_fix_standins_end_to_end_writes_the_plan_the_ops_and_a_clean_rescan(tmp_path, monkeypatch, capsys):
    import json
    import reset_tree as RT, schema as S
    src, ab = _tiny_main_plan(tmp_path)
    _fake_env(monkeypatch)
    out, ops, rep = tmp_path / "o.json", tmp_path / "ops.json", tmp_path / "r.json"
    args = ["fix", str(src), str(out), "--ops", str(ops), "--asbuilt", str(ab), "--types", "mid", "--json", str(rep)]
    assert F.main(args) == 1                                           # without --standins: NO-CANDIDATE stays unfixed
    assert "NO-CANDIDATE" in capsys.readouterr().out and "extra_relays" not in json.loads(out.read_text())["partition_types"]["mid"].get("reset", {})
    assert F.main(args + ["--standins"]) == 0, capsys.readouterr().out
    o = json.loads(out.read_text())["partition_types"]["mid"]
    rows = o["reset"]["extra_relays"]
    assert rows and rows[-1]["depth"] == 5 and o["clock"]["landing_local_resets"][0]["raw"] == rows[-1]["name"]
    assert abs(rows[-1]["xy"][0] - 100.0) + abs(rows[-1]["xy"][1] - 100.0) <= 50.0
    od = json.loads(ops.read_text())
    op = next(x for x in od["ops"] if x["path"].endswith("/reset/extra_relays"))
    assert op["op"] == "add" and op["value"] == rows and od["standin_rows"] == rows and od["unfixed"] == []
    assert any(x["path"].endswith("/landing_local_resets/0/raw") for x in od["ops"])
    r = json.loads(rep.read_text()); assert r["rescan_left"] == [] and r["repicks"][0]["standin"] == [x["name"] for x in rows]
    tr = RT.for_type(S.Plan(json.loads(json.dumps(json.loads(out.read_text()))), out), "mid")      # the bind's tree from the written plan
    assert [x["q"] for x in tr["relays"] if x["kind"] == "stand_in"] == [x["name"] for x in rows] and RT.verify(tr) == []
    plan2 = tmp_path / "p2.json"                                       # the ops file applied to the ORIGINAL plan gives the same plan
    assert F.main(["apply", str(src), str(ops), str(plan2)]) == 0
    assert json.loads(plan2.read_text()) == json.loads(out.read_text())


def test_standin_args_take_the_trees_own_root_and_a_chain_from_depth_0_hangs_on_it():
    import reset_tree as RT
    tree = _st_tree(); tree["root"] = (400.0, 0.0)               # a root that is NOT the origin
    a = F.standin_args({"outline_um": [1000.0, 1000.0]}, tree, 8.64, ())
    assert a["root_xy"] == (400.0, 0.0) and a["root_net"] == "rst_root_n" and a["outline"] == (1000.0, 1000.0)
    tree["relays"] = [dict(r, xy=[900.0, 900.0]) for r in tree["relays"]]      # no relay near: the chain must start at the root
    nr = []
    ck, reps, unf = F.repick_type("t", _st_type((650.0, 0.0)), _st_rows(1, depth=2), tree, set(), 300.0, standin=a, new_rows=nr)
    assert not unf and nr[0]["parent"] == "rst_root_n" and abs(nr[0]["xy"][0] - 400.0) + abs(nr[0]["xy"][1]) <= 300.0
    RT.apply_extra_relays(tree, nr, 300.0, (1000.0, 1000.0), 8.64)


def test_depth_zero_needs_no_standin_and_says_nothing_of_one():
    tree, t = _st_tree(), _st_type((650.0, 0.0))
    ck, reps, unf = F.repick_type("t", t, _st_rows(1, depth=0), tree, set(), 300.0, standin=_st_args(), new_rows=[])
    assert unf and "standin_error" not in unf[0] and not reps


def test_toward_root_candidates_start_at_the_site_and_stay_within_reach_of_it():
    pts = list(F._toward_root((1000.0, 500.0), (0.0, 0.0), 100.0))
    assert pts[0] == (1000.0, 500.0) and pts[1] == (975.0, 500.0) and pts[-1] == (900.0, 500.0) and len(pts) == 5
    assert all(abs(p[0] - 1000.0) + abs(p[1] - 500.0) <= 100.0 + 1e-6 for p in pts)
    near = list(F._toward_root((10.0, 10.0), (0.0, 0.0), 300.0))                  # the root is closer than reach: stops there, no overshoot
    assert near[-1] == (0.0, 0.0) and all(p[0] >= 0 and p[1] >= 0 for p in near)


def test_standin_moves_toward_the_root_within_reach_when_the_exact_site_cannot_have_that_depth():
    import reset_tree as RT
    tree = _st_tree(); tree["relays"][2]["xy"] = [0.0, 900.0]
    t = _st_type((2200.0, 0.0)); a = _st_args(); a["outline"] = (3000.0, 1000.0)
    nr = []
    ck, reps, unf = F.repick_type("t", t, _st_rows(1, depth=3), tree, set(), 300.0, standin=a, new_rows=nr)
    assert unf and "cannot be met" in unf[0]["standin_error"]                          # 2200 um from the root needs > 300 um hops at depth 3, and 300 um toward it does not help
    t2 = _st_type((1000.0, 0.0)); nr = []                                                # 1000 um: 333 um hops at depth 3 at the site, 300 um hops once 100 um nearer
    ck, reps, unf = F.repick_type("t", t2, _st_rows(1, depth=3), tree, set(), 300.0, standin=a, new_rows=nr)
    assert not unf and nr[-1]["depth"] == 3 and nr[-1]["xy"][0] < 1000.0 - 50.0            # beyond the 50 um nudge: it really moved toward the root
    assert abs(nr[-1]["xy"][0] - 1000.0) + abs(nr[-1]["xy"][1]) <= 300.0 + 1e-6
    RT.apply_extra_relays(tree, nr, 300.0, (3000.0, 1000.0), 8.64)


def test_toward_root_goes_either_way_in_x_and_y():
    assert list(F._toward_root((0.0, 0.0), (100.0, 0.0), 50.0))[-1] == (50.0, 0.0)
    assert list(F._toward_root((0.0, 100.0), (0.0, 0.0), 50.0))[-1] == (0.0, 50.0)
    assert list(F._toward_root((0.0, 0.0), (10.0, 100.0), 30.0))[-1] == (10.0, 20.0)       # x first, then y


def test_a_standin_nudged_past_the_reach_of_its_consumer_is_refused_and_the_next_candidate_tried(monkeypatch):
    import reanchor_grown as RG
    tree, t = _st_tree(), _st_type((1000.0, 100.0))
    calls = []

    def fake(target, depth, relays, root_xy, root_net, ported, reach, outline, clear, boxes, next_n, why, shift=[20.0]):
        calls.append(target)
        if target[0] > 700.0 + 1e-6:
            return None, "cannot be met"
        return [dict(name=f"rst_rl_{next_n}", xy=[target[0] - shift[0], target[1]], depth=depth, parent="rst_rl_0", reason=why)], None
    monkeypatch.setattr(RG, "plan_standin", fake)
    nr = []
    ck, reps, unf = F.repick_type("t", t, _st_rows(1), tree, set(), 300.0, standin=_st_args(), new_rows=nr)
    assert calls[-1] == (700.0, 100.0)                                         # the last candidate is exactly reach (300 um) from the consumer
    assert not reps and not nr and unf[0]["cls"] == "NO-CANDIDATE" and "over the reach 300" in unf[0]["standin_error"]     # nudged to 680 = 320 um: refused
    monkeypatch.setattr(RG, "plan_standin", lambda *a: fake(*a[:12], shift=[0.0]))
    nr = []
    ck, reps, unf = F.repick_type("t", t, _st_rows(1), tree, set(), 300.0, standin=_st_args(), new_rows=nr)
    assert not unf and reps and abs(nr[-1]["xy"][0] - 1000.0) <= 300.0 + 1e-6                # exactly at reach is accepted
