"""station_pass: lock-driven ft station insertion.  Unit tests on synthetic data, plus an end-to-end test on the sealed
HEAD W14a plan (HEAD_W14A_SNAP, default the hub path).  The W14a tests FAIL, they do not skip, when it is missing."""
import copy
import gzip
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import station_pass as SP  # noqa: E402

SNAP = Path(os.environ.get("HEAD_W14A_SNAP", "/srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130"))
PREP = SNAP / "physical/die_plan/s81_head/prep/NF15f/prep_r18w14a_int_1130"
TOOLS = HERE.parent / "die_plan"


def relay(q, x, depth=2, role="raw", tap=None):
    return dict(q=q, xy=(x, 0.0), depth=depth, role=role, tap=tap)


# ------------------------------------------------------------------------------------------------ unit
def test_requests_only_ft_entries():
    lock = dict(entries={"t|ft:s": dict(min_stages=1), "t|ft:z": dict(min_stages=0), "t|lane:t:bus": dict(min_stages=2)})
    assert SP.requests(lock) == [("t", "s", 1, "t|ft:s")]
    assert SP.requests(None) == [] and SP.requests(dict(entries={})) == []


@pytest.mark.parametrize("slot,users,code", [
    (dict(stations=2), [("a", "p")], None),
    (dict(stations=3, bit_sites_um=[[1], [2]]), [("a", "p")], None),
    (dict(stations=2), [("a", "p"), ("b", "q")], "SHARED-SLOT"),
    (dict(stations=2), [("a", "p"), ("a", "q")], "SHARED-SLOT"),
    (dict(stations=2), [], "NO-LANE"),
    (dict(stations=2, regs_um=[[0, 0], [1, 1]]), [("a", "p")], "HAS-REGS-UM"),
    (dict(stations=2, explicit_stage0=True), [("a", "p")], "EXPLICIT-STAGE0"),
    (dict(stations=3, bit_sites_um=[[1]]), [("a", "p")], "BITSITE-FORM"),
])
def test_slot_reason(slot, users, code):
    got = SP.slot_reason(slot, users)
    assert (got and got[0]) == code


def test_relay_choice_by_reach_never_beyond_limit():
    old = [relay("rst_rl_1", 100.0)]
    # the same physical relay was renumbered
    assert SP.choose_relay("rst_rl_1", (90.0, 0.0), old, 5, [relay("rst_rl_9", 100.0), relay("rst_rl_1", 1500.0)], 5, 405.0) \
        == ("rst_rl_9", 10.0, "same site")
    # it is gone: the nearest of the same role and release offset to the ROW (not to the old relay)
    new = [relay("rst_rl_2", 400.0), relay("rst_rl_3", 40.0), relay("rst_rl_4", 91.0, depth=3), relay("rst_rl_5", 92.0, role="run")]
    assert SP.choose_relay("rst_rl_1", (90.0, 0.0), old, 5, new, 5, 405.0) == ("rst_rl_3", 50.0, "nearest by reach")
    with pytest.raises(OverflowError):
        SP.choose_relay("rst_rl_1", (90.0, 0.0), old, 5, [relay("rst_rl_2", 1517.0)], 5, 405.0)
    with pytest.raises(LookupError):
        SP.choose_relay("rst_rl_77", (90.0, 0.0), old, 5, new, 5, 405.0)


def test_tap_numbers_are_not_stable_across_a_resolve():
    old = [relay("rr_t1", 17.0, depth=5), relay("rst_n_t1", 17.0, depth=5, role="gated")]
    new = [relay("rr_t1", 1425.0, depth=5), relay("rst_n_t1", 1425.0, depth=5, role="gated"),
           relay("rst_n_t7", 17.0, depth=5, role="gated")]
    assert SP.choose_relay("rr_t1", (110.0, 0.0), old, 5, new, 5, 405.0) == ("rr_t7", 93.0, "same site")


def rows_plan(raw_name="rst_rl_1"):
    return dict(partition_types=dict(t=dict(clock=dict(
        landing_writer_start=dict(branches=dict(b=dict(stages=[dict(xy_um=[90.0, 0.0], raw_reset=raw_name)]))),
        landing_local_resets=[dict(name="k0", raw=raw_name, xy_um=[95.0, 0.0], consumers=["u"])]))))


def test_rows_rederived_and_refused():
    old = dict(depth=5, relays=[relay("rst_rl_1", 100.0)])
    new = dict(depth=5, relays=[relay("rst_rl_8", 100.0)])
    raw = rows_plan()
    out = SP.rederive_rows(raw, "t", old, new, lambda T: T["relays"], lambda r: (), 405.0)
    assert [x["now"] for x in out] == ["rst_rl_8", "rst_rl_8"]
    c = raw["partition_types"]["t"]["clock"]
    assert c["landing_writer_start"]["branches"]["b"]["stages"][0]["raw_reset"] == "rst_rl_8" == c["landing_local_resets"][0]["raw"]
    for tree, code in ((dict(depth=6, relays=new["relays"]), "RESET-DEPTH"),
                       (dict(depth=5, relays=[relay("rst_rl_8", 2000.0)]), "RESET-REACH")):
        with pytest.raises(SP.Refuse) as e:
            SP.rederive_rows(rows_plan(), "t", old, tree, lambda T: T["relays"], lambda r: (), 405.0)
        assert e.value.code == code
    stray = rows_plan()
    stray["partition_types"]["t"]["clock"]["landing_raw_branches"] = [dict(net="rst_rl_1")]
    with pytest.raises(SP.Refuse) as e:
        SP.rederive_rows(stray, "t", old, new, lambda T: T["relays"], lambda r: (), 405.0)
    assert e.value.code == "RESET-UNHANDLED-REF"


def test_credit_budget_refuses_the_east_split_loop_lanes():
    import head_loops as HL
    raw = json.loads(gzip.decompress((HERE / "testdata/head_split855_reduced.json.gz").read_bytes()))
    rec = HL.derive(raw, HL.lane_table(raw))
    assert rec["kcred"]["station_budget_cycles"]["1"] == 0 == rec["kcred"]["station_budget_cycles"]["2"]
    for k in (1, 2):
        lane = sorted({**rec["loops"][k]["return_lanes"], **rec["loops"][k]["forward_lanes"]})[0]
        with pytest.raises(SP.Refuse) as e:
            SP.credit_check(rec, {lane: 1})
        assert e.value.code == "CREDIT-BUDGET" and lane in e.value.where
    free = sorted({**rec["loops"][0]["return_lanes"], **rec["loops"][0]["forward_lanes"]})
    assert SP.credit_check(rec, {"not_a_loop_lane": 3}) == []
    if free:
        assert SP.credit_check(rec, {free[0]: 1})[0]["budget_after"] == rec["kcred"]["station_budget_cycles"]["0"] - 1


def test_no_entry_is_a_byte_copy(tmp_path):
    plan = tmp_path / "p.json"
    plan.write_text('{ "odd":   "formatting" }')
    side = tmp_path / "s.json"
    side.write_text("[1,2 ]")
    for lock in (None, dict(entries={}), dict(entries={"t|lane:t:b": dict(min_stages=1)})):
        lp = None
        if lock is not None:
            lp = tmp_path / "lock.json"
            lp.write_text(json.dumps(lock))
        out = tmp_path / ("o%d" % len(list(tmp_path.iterdir())))
        assert SP.run(plan, lp, out, side) == 0
        assert sorted(p.name for p in out.iterdir()) == ["plan.json", "sidecar.json"]
        assert (out / "plan.json").read_bytes() == plan.read_bytes() and (out / "sidecar.json").read_bytes() == side.read_bytes()


# ------------------------------------------------------------------------------------------------ sealed HEAD W14a
def w14a():
    if not (PREP / "source_plan.json").is_file():
        pytest.fail(f"sealed HEAD W14a plan not found at {PREP} (set HEAD_W14A_SNAP); this test does not skip")
    os.environ["OT_PLAN_ROOT"] = f"{PREP}:{SNAP}"
    os.environ["OT_REPO_ROOT"] = str(SNAP)
    return PREP / "source_plan.json", json.loads((PREP / "source_plan.json").read_text())


def row_defects(raw, tn, path):
    """per landing row of the type on its solved reset tree: name not a relay / relay beyond reach of the row, and the
    release offset (tree depth - relay depth) of each resolved row"""
    S = SP.modules(TOOLS)
    RT, tree, relays_of, limit = SP.reset_tools(S)
    T = SP.quiet(tree, raw, tn, str(path))
    relays = relays_of(T)
    bad, offsets = [], {}
    for _, _, name, xy, label, _ in SP.type_rows(raw["partition_types"][tn]["clock"]):
        r = SP.relay_info(relays, name)
        if r is None or SP.MAN(r["xy"], xy) > limit:
            bad.append(label)
        else:
            offsets[label] = T["depth"] - r["depth"]
    return bad, offsets


def test_w14a_bare_station_leaves_stale_reset_rows_and_the_pass_does_not():
    path, raw = w14a()
    bare = copy.deepcopy(raw)
    next(s for s in bare["partition_types"]["hd_host_n"]["ft_slots"] if s["name"] == "h_tx_ft")["stations"] = 3
    base_bad, base_off = row_defects(raw, "hd_host_n", path)
    assert base_bad == [] and base_off
    bare_bad, bare_off = row_defects(bare, "hd_host_n", path)
    assert bare_bad or bare_off != base_off, "negative control: stations+1 alone must leave stale rows"
    new, rep = SP.apply(raw, [("hd_host_n", "h_tx_ft", 1, "hd_host_n|ft:h_tx_ft")], path, TOOLS)
    assert rep["status"] == "APPLIED", rep["refused"]
    assert row_defects(new, "hd_host_n", path) == ([], base_off)          # every row on a relay in reach, same release edge
    assert rep["lag_delta_cycles"] == {"host_tx": 1} and rep["resign_types"] == ["hd_host_n"]
    assert max(r["reach_um"] for r in rep["reset_rows"]["hd_host_n"]) <= 405.0
    assert json.loads(path.read_text()) == raw                                      # input untouched


@pytest.mark.parametrize("tn,sn,lane", [("hd_st_n3_transit", "u2", "coll_WN2_u"), ("hd_ctl_n", "unit_ft", "unit_lep")])
def test_w14a_other_forms_apply_with_rows_in_reach(tn, sn, lane):
    path, raw = w14a()
    _, base_off = row_defects(raw, tn, path)
    new, rep = SP.apply(raw, [(tn, sn, 1, f"{tn}|ft:{sn}")], path, TOOLS)
    assert rep["status"] == "APPLIED", rep["refused"]
    assert row_defects(new, tn, path) == ([], base_off) and rep["lag_delta_cycles"] == {lane: 1}


def test_w14a_shared_slot_is_refused_by_name():
    path, raw = w14a()
    new, rep = SP.apply(raw, [("hd_st_str", "u", 1, "hd_st_str|ft:u")], path, TOOLS)
    assert new is None and rep["status"] == "REFUSED"
    assert (rep["refused"][0]["code"], rep["refused"][0]["slot"]) == ("SHARED-SLOT", "hd_st_str.u")
    assert rep["slots_total"] == 53


def test_w14a_gen_rtl_old_form_fails_and_pass_output_generates(tmp_path):
    """the real generator: a bare +1 is refused by clock_landings; the pass output elaborates its wrappers"""
    path, raw = w14a()
    bare = copy.deepcopy(raw)
    next(s for s in bare["partition_types"]["hd_host_n"]["ft_slots"] if s["name"] == "h_tx_ft")["stations"] = 3
    lock = tmp_path / "die_lock.json"
    lock.write_text(json.dumps(dict(entries={"hd_host_n|ft:h_tx_ft": dict(min_stages=1)})))
    assert SP.run(path, lock, tmp_path / "pass", PREP / "source_sidecar.json", TOOLS, path) == 0
    assert (tmp_path / "pass/EQUIVALENCE_PENDING.json").is_file()
    results = {}
    for name, plan in (("bare", bare), ("pass", json.loads((tmp_path / "pass/plan.json").read_text()))):
        d = tmp_path / (name + "_gen")
        d.mkdir()
        for e in os.scandir(PREP):
            if e.name != "plan.json":
                os.symlink(e.path, d / e.name)
        (d / "plan.json").write_text(json.dumps(plan))
        r = subprocess.run([sys.executable, "-B", str(TOOLS / "gen.py"), "rtl", str(d / "plan.json"), "--clock-landing",
                            str(PREP / "source_sidecar.json"), "--rtl-root", str(SNAP), "--out", str(d / "out")],
                           capture_output=True, text=True)
        results[name] = (r.returncode, "\n".join(x for x in (r.stdout + r.stderr).splitlines() if "ERROR" in x), d / "out")
    assert results["bare"][0] != 0 and "no registered wavefront driver" in results["bare"][1]
    assert results["pass"][0] == 0, results["pass"][1]
    assert "u_ft_h_tx_ft_s2" in (results["pass"][2] / "ot_s81hd_host_nstrip.sv").read_text()
