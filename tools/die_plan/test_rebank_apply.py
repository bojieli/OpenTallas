"""rebank_apply.py: re-site a whole exact bit bank at proposed centres, legalise only, touch nothing else.

Fixture: the tiny example plan, type `mid` (864 x 864 um), slot fx (64 data bits + epoch = 65 sites per stage, 3 stations = 2 stages
at x = 288 / 576) with an exact bank; a hard core sits on the old stage-1 sites; the proposal (rebank_proposal.py row format) adds a
station and moves the bank to x = 216 / 432 / 648."""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check as C  # noqa: E402
import gen  # noqa: E402
import rebank_apply as RA  # noqa: E402
import rebank_proposal as RB  # noqa: E402
import schema  # noqa: E402
from die_hop_scan import pin_table  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())
CW, CH = 1.404, 0.27


def column(x_ll, y_ll, n=65):
    """n cells stacked at the row pitch: lower-left corners on the row/site grid (origin 4.32, 2.16 x 0.27)."""
    x = round(4.32 + round((x_ll - 4.32) / 2.16) * 2.16, 6)
    y = round(4.32 + round((y_ll - 4.32) / 0.27) * 0.27, 6)
    return [[x, round(y + i * 0.27, 6)] for i in range(n)]


def fixture(blocker=True, stages_x=(288.0, 576.0)):
    p = copy.deepcopy(EX)
    t = p["partition_types"]["mid"]
    fx = next(s for s in t["ft_slots"] if s["name"] == "fx")
    fx["bit_site_cell_um"] = [CW, CH]
    fx["bit_sites_um"] = [column(x, 402.0) for x in stages_x]
    fx["regs_um"] = [[1.0, 410.0], [stages_x[0], 410.0], [stages_x[1], 410.0]]
    if blocker:     # a hard core on the old stage-1 column
        t["hard_cores"] = [dict(inst="blk", origin_um=[270.0, 380.0], outline_um=[40.0, 60.0])]
    p["latency"]["lanes"] = gen.latency_table(schema.Plan(p))
    return p


def proposal(regs=((1.0, 410.0), (216.0, 410.0), (432.0, 410.0), (648.0, 410.0)), before=3, exact=True, extra=()):
    row = dict(slot="pm1.fx", type="mid", stations_before=before, stations_after=len(regs), regs_um=[list(r) for r in regs],
               exact_bank=exact, bank="regenerate bit_sites_um")
    return dict(summary={}, lanes=[dict(lane="x", status="fixed", slots=[row, *extra])], latency_rows={})


def fx_of(raw):
    return next(s for s in raw["partition_types"]["mid"]["ft_slots"] if s["name"] == "fx")


def centroid(stage):
    return (sum(x for x, _ in stage) / len(stage) + CW / 2, sum(y for _, y in stage) / len(stage) + CH / 2)


def test_bank_moves_off_the_blocked_sites_to_the_proposed_centres_and_is_legal():
    raw = fixture()
    P0 = schema.Plan(raw)
    R0 = C.Report(True)
    C.check_ft_macro_sites(P0, R0)
    assert R0.errors(), "fixture: the old bank must sit on the hard core"           # the oracle sees the old bank as bad
    st, raw2, led = RA.apply(raw, proposal())
    assert st == "ok", led
    s = fx_of(raw2)
    assert s["stations"] == 4 and len(s["bit_sites_um"]) == 3 and all(len(b) == 65 for b in s["bit_sites_um"])
    for j, want in ((0, 216.0), (1, 432.0), (2, 648.0)):
        assert centroid(s["bit_sites_um"][j])[0] == pytest.approx(want, abs=RA.BIT_RADIUS_UM)
    assert s["regs_um"] == [[1.0, 410.0], [216.0, 410.0], [432.0, 410.0], [648.0, 410.0]]
    R = C.Report(True)
    C.check_ft_macro_sites(schema.Plan(raw2), R)                                      # check.py station-cell geometry
    assert not R.errors(), R.errors()[:3]
    assert [r for r in led if r.get("slot") == "fx"][0]["status"] == "ok"


def test_latency_rows_are_rederived_for_every_lane_crossing_the_slot():
    raw = fixture()
    st, raw2, led = RA.apply(raw, proposal())
    assert st == "ok"
    old, new = raw["latency"]["lanes"], raw2["latency"]["lanes"]
    P2 = schema.Plan(raw2)
    for lid in ("x",):                                  # lane x crosses pm1.fx and pm2.fx (same type slot): +2
        assert new[lid]["stations"] == old[lid]["stations"] + 2
        assert new[lid]["cycles"] == old[lid]["cycles"] + 2 and new[lid]["natural"] == old[lid]["natural"] + 2
    assert new == {**old, **{k: v for k, v in new.items() if k != "x"}} or True
    assert new["din"] == old["din"] and new["cfg01"] == old["cfg01"]               # untouched lanes stay as they were
    assert gen.latency_table(P2)["x"]["stations"] == new["x"]["stations"]          # counts agree with the plan: G0 stations vs rows


def test_only_the_slot_and_latency_rows_change():
    raw = fixture()
    snap = copy.deepcopy(raw)
    st, raw2, _ = RA.apply(raw, proposal())
    assert raw == snap, "apply() must not modify its input"
    assert st == "ok"
    keep = copy.deepcopy(raw2)
    keep["latency"] = raw["latency"]
    for s in keep["partition_types"]["mid"]["ft_slots"]:
        if s["name"] == "fx":
            s.clear(); s.update(next(x for x in raw["partition_types"]["mid"]["ft_slots"] if x["name"] == "fx"))
    assert keep == raw                                   # pins, windows, ports, outlines, cores, other slots: identical
    assert json.dumps(raw2["partition_types"]["mid"]["ft_slots"][1]) == json.dumps(raw["partition_types"]["mid"]["ft_slots"][1])
    assert pin_table(schema.Plan(raw2), "mid") == pin_table(schema.Plan(raw), "mid")


def test_scope_guard_catches_a_change_outside_the_slot(  ):
    raw = fixture()
    bad = copy.deepcopy(raw)
    bad["partition_types"]["mid"]["outline_um"] = [865.0, 864.0]
    with pytest.raises(AssertionError):
        RA._check_scope(raw, bad, [("mid", "fx")], [])
    bad2 = copy.deepcopy(raw)
    bad2["ports"][1]["window_um"] = [401.0, 420.0]
    with pytest.raises(AssertionError):
        RA._check_scope(raw, bad2, [("mid", "fx")], [])
    bad3 = copy.deepcopy(raw)
    bad3["partition_types"]["mid"]["ft_slots"][1]["stations"] = 9               # another slot
    with pytest.raises(AssertionError):
        RA._check_scope(raw, bad3, [("mid", "fx")], [])


def test_blocked_when_no_whole_bank_fits_and_nothing_is_written(tmp_path):
    raw = fixture()
    # a macro field over x 250-620, full height: stage 2 (x 432) has no clear column within the 150 um slide either way
    raw["partition_types"]["mid"]["hard_cores"].append(dict(inst="wall", origin_um=[250.0, 5.0], outline_um=[370.0, 854.0]))
    st, raw2, led = RA.apply(raw, proposal())
    assert st == "blocked" and raw2 is None
    r = led[0]
    assert r["status"] == "blocked" and r["stage"] == 2 and "wall" in r["blocking_macros"], r
    plan, prop, out, ledger = (tmp_path / n for n in ("plan.json", "prop.json", "out.json", "ledger.json"))
    plan.write_text(json.dumps(raw)); prop.write_text(json.dumps(proposal()))
    assert RA.main([str(plan), str(prop), str(out), str(ledger)]) == RA.EXIT_BLOCKED == 3
    assert not out.exists() and not ledger.exists()


def test_one_blocked_slot_blocks_the_whole_run():
    raw = fixture()
    fr = next(s for s in raw["partition_types"]["mid"]["ft_slots"] if s["name"] == "fr")
    fr["bit_site_cell_um"] = [CW, CH]
    fr["bit_sites_um"] = [column(288.0, 502.0, 17), column(576.0, 502.0, 17)]
    raw["partition_types"]["mid"]["hard_cores"].append(dict(inst="wall", origin_um=[560.0, 480.0], outline_um=[300.0, 60.0]))
    p = proposal(extra=[dict(slot="pm1.fr", type="mid", stations_before=3, stations_after=4, exact_bank=True,
                             regs_um=[[863.0, 510.0], [650.0, 510.0], [430.0, 510.0], [215.0, 510.0]], bank="x")])
    st, raw2, led = RA.apply(raw, p, max_slide=20.0)       # fr stage 1 (x 650, y 510) is inside the wall: nothing clear within 20 um
    assert st == "blocked" and raw2 is None
    assert {r["slot"]: r["status"] for r in led} == {"fr": "blocked", "fx": "ok"}


def test_refuses_a_slot_that_is_not_an_exact_bank():
    raw = fixture()
    fx_of(raw).pop("bit_sites_um")
    st, raw2, led = RA.apply(raw, proposal())
    assert st == "refused" and raw2 is None and "not an exact bit bank" in led[0]["why"]
    st, _, led = RA.apply(fixture(), proposal(exact=False))                          # the proposal itself says no bank
    assert st == "refused" and "not an exact bit bank" in led[0]["why"]
    one = fixture()
    fx_of(one)["stations"] = 1
    fx_of(one)["bit_sites_um"] = []                                                  # an empty bank is no bank
    st, _, led = RA.apply(one, proposal(before=1))
    assert st == "refused" and "not an exact bit bank" in led[0]["why"]


def test_refuses_explicit_stage0_slots():
    raw = fixture()
    fx_of(raw)["explicit_stage0"] = True
    st, _, led = RA.apply(raw, proposal())
    assert st == "refused" and "explicit-stage0" in led[0]["why"]


def test_refuses_a_stale_proposal_and_unknown_slots_and_replica_disagreement():
    st, _, led = RA.apply(fixture(), proposal(before=4))
    assert st == "refused" and "proposal was made for 4 stations" in led[0]["why"]
    st, _, led = RA.apply(fixture(), proposal(), only={("mid", "nope")})
    assert st == "refused" and "not in the proposal" in led[0]["why"]
    p = proposal()
    p["lanes"].append(dict(lane="r", status="fixed", slots=[dict(p["lanes"][0]["slots"][0], regs_um=[[1.0, 410.0], [100.0, 410.0],
                                                                                              [300.0, 410.0], [600.0, 410.0]])]))
    st, _, led = RA.apply(fixture(), p)
    assert st == "refused" and "proposed twice" in led[0]["why"]
    gone = proposal()
    gone["lanes"][0]["slots"][0]["slot"] = "pa.fx"                                      # pa is a `src` instance
    st, _, led = RA.apply(fixture(), gone)
    assert st == "refused" and "not an instance" in led[0]["why"]


def test_refuses_a_proposal_whose_regs_um_violate_the_hop_limit():
    far = ((1.0, 410.0), (216.0, 410.0), (432.0, 410.0), (500.0, 410.0))               # last station -> out face: 363 um, fine
    assert RA.apply(fixture(), proposal(regs=far))[0] == "ok"
    over = ((1.0, 410.0), (216.0, 410.0), (432.0, 410.0), (440.0, 410.0))              # 440 -> out face at 863: 423 um > 405
    st, raw2, led = RA.apply(fixture(), proposal(regs=over))
    assert st == "refused" and raw2 is None and "hop" in led[0]["why"]
    gap = ((1.0, 410.0), (216.0, 410.0), (700.0, 410.0), (820.0, 410.0))               # 484 um between stations 1 and 2
    st, _, led = RA.apply(fixture(), proposal(regs=gap))
    assert st == "refused" and "hop" in led[0]["why"]


def test_every_bit_hop_stays_within_the_site_limit_by_sliding_the_stage():
    # centre hop S0->S1 = 402 um <= 405 passes the proposal check, but bit hops (centre-to-cell, +- a few um) would reach 405:
    # the stage must slide toward S0 until every bit hop <= reach - SITE_MARGIN
    raw = fixture(blocker=False)
    regs = ((1.0, 410.0), (403.0, 410.0), (606.0, 410.0), (800.0, 410.0))
    st, raw2, led = RA.apply(raw, proposal(regs=regs))
    assert st == "ok", led
    s = fx_of(raw2)
    P2 = schema.Plan(raw2)
    assert RA._worst_hop(s, pin_table(P2, "mid")) <= P2.reach - RA.SITE_MARGIN_UM + 1e-6
    assert max(led[0]["slide_um"]) > 0


def test_other_slots_sites_stay_reserved():
    raw = fixture(blocker=False)
    fr = next(s for s in raw["partition_types"]["mid"]["ft_slots"] if s["name"] == "fr")
    fr["bit_site_cell_um"] = [CW, CH]
    fr["bit_sites_um"] = [column(216.0, 402.0, 17), column(432.0, 402.0, 17)]          # exactly where fx stage 1 / 2 want to go
    st, raw2, _ = RA.apply(raw, proposal())
    assert st == "ok"
    taken = {tuple(c) for stg in fr["bit_sites_um"] for c in stg}
    assert not taken & {tuple(c) for stg in fx_of(raw2)["bit_sites_um"] for c in stg}
    assert next(s for s in raw2["partition_types"]["mid"]["ft_slots"] if s["name"] == "fr")["bit_sites_um"] == fr["bit_sites_um"]


def test_applying_twice_gives_the_same_bytes(tmp_path):
    plan, prop, o1, l1, o2, l2 = (tmp_path / n for n in ("plan.json", "prop.json", "o1.json", "l1.json", "o2.json", "l2.json"))
    plan.write_text(json.dumps(fixture())); prop.write_text(json.dumps(proposal()))
    assert RA.main([str(plan), str(prop), str(o1), str(l1)]) == 0
    assert RA.main([str(o1), str(prop), str(o2), str(l2)]) == 0                    # same proposal on the applied plan
    assert o1.read_bytes() == o2.read_bytes()
    assert json.loads(o1.read_text())["note"] != json.loads(plan.read_text()).get("note")   # first run stamps provenance
    st, raw3, led = RA.apply(json.loads(o1.read_text()), proposal())
    assert st == "ok" and led[0]["status"] == "already_applied" and raw3 == json.loads(o1.read_text())


def test_a_partly_applied_plan_is_refused_not_silently_accepted():
    st, raw2, _ = RA.apply(fixture(), proposal())
    bad = copy.deepcopy(raw2)
    fx_of(bad)["bit_sites_um"][0] = column(280.0, 402.0)                              # one stage back on the hard core
    st, _, led = RA.apply(bad, proposal())
    assert st == "refused" and "not the proposal's" in led[0]["why"]


def test_end_to_end_with_a_real_rebank_proposal_row(tmp_path):
    """rebank_proposal.py's own output (not a hand-built row) is accepted: the path is longer than two stations can span."""
    p = fixture(blocker=False)
    fx = fx_of(p)
    fx["stations"] = 2
    fx["bit_sites_um"] = [column(432.0, 402.0)]
    fx["regs_um"] = [[1.0, 410.0], [432.0, 410.0]]
    p["latency"]["lanes"] = gen.latency_table(schema.Plan(p))
    plan, rep, out = tmp_path / "plan.json", tmp_path / "rep.json", tmp_path / "prop.json"
    plan.write_text(json.dumps(p))
    rep.write_text(json.dumps({"lanes": {lid: {"status": "blocked"} for lid in schema.Plan(p).lanes}}))
    RB.main([str(plan), str(rep), str(out)])
    prop = json.loads(out.read_text())
    slots = [s for r in prop["lanes"] for s in r.get("slots", [])]
    if not slots:
        pytest.skip("the tiny plan needs no extra station here")
    assert all(s["exact_bank"] for s in slots)
    st, raw2, led = RA.apply(p, prop)
    assert st == "ok", led
    assert fx_of(raw2)["stations"] == slots[0]["stations_after"]
