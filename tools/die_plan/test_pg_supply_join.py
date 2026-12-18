"""PG-SUPPLY-JOIN 12-18: a macro supply-join receipt (opentallas.macro_supply_join.v1) lets one die tie discharge every pin
box the receipt proves to be one conductor inside the macro.

testdata/pg_supply_join/ holds the real lepw_mus_base record (pg_connectivity: 62 die obligations, one per M7 supply stripe
of ot_s81sl_capc5r) and its FILE-DERIVED die evidence (54 TIED, 8 NOT_TIED: 8 VSS stripes).  The receipt is the committed
physical/die_plan/supply_join/ot_s81sl_capc5r.json (proof on the macro's own routed database)."""
import copy
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_connectivity as PGC  # noqa: E402

DATA = HERE / "testdata" / "pg_supply_join"
RECEIPT_FILE = HERE.parents[1] / "physical" / "die_plan" / "supply_join" / "ot_s81sl_capc5r.json"
MASTER = "ot_s81sl_capc5r"
LEF_SHA = "c26c50e80e4a4a00642bc4670a5638a7d4c073bf445f8fa8cc83eb5a60b4dd11"


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    for k in ("OT_PG_SUPPLY_JOIN", "OT_PG_DIE_OBLIGATION"):
        monkeypatch.delenv(k, raising=False)


def load(name):
    return json.loads((DATA / name).read_text())


def real():
    pg = load("lepw_mus_base_pg_connectivity.json")
    return pg["die_obligations"], pg["die_obligation_binding"], load("lepw_mus_base_pg_die_obligation.json")


def receipt(**over):
    r = json.loads(RECEIPT_FILE.read_text())
    r.update(over)
    return r


def judge(receipts, lef_sha=None, obligations=None, evidence=None):
    obl, binding, ev = real()
    obl = obligations if obligations is not None else obl
    groups = PGC.join_groups(obl, receipts, {MASTER: LEF_SHA} if lef_sha is None else lef_sha)
    return PGC.judge_evidence(evidence or ev, obl, binding, groups=groups), groups


def untied_count(bad):
    return int(next(x for x in bad if "not TIED" in x).split()[0])


def test_receipt_is_the_committed_proof():
    r = receipt()
    assert r["schema"] == PGC.RECEIPT_SCHEMA and r["master"] == MASTER and r["lef_sha256"] == LEF_SHA
    assert r["odb_sha256"].startswith("9a862cf9") and r["proof"]["result"] == {
        "VSS": {"components": 1, "pin_rects_in_component": 31}, "VDD": {"components": 1, "pin_rects_in_component": 31}}
    assert {n["net"]: len(n["pins"]) for n in r["nets"]} == {"VDD": 31, "VSS": 31}


def test_real_data_without_receipt_fails_on_the_8_untied():
    obl, binding, ev = real()
    assert len(obl) == 62
    bad = PGC.judge_evidence(ev, obl, binding)
    assert bad and untied_count(bad) == 8
    assert PGC.judge_evidence(ev, obl, binding, groups=[]) == bad
    bad2, groups = judge({})
    assert groups == [] and bad2 == bad


def test_real_data_with_receipt_passes():
    bad, groups = judge({MASTER: [receipt()]})
    assert bad == []
    assert sorted(len(g) for g in groups) == [31, 31]       # every stripe of each net joins: T maps all 31 boxes
    details = PGC.join_details(real()[0], {MASTER: [receipt()]}, {MASTER: LEF_SHA})
    assert {d["net"] for d in details} == {"VDD", "VSS"} and all(d["inst"] == "u_bound.u_u_s_0S_u_sl_u_cap" for d in details)


def test_wrong_lef_sha_does_not_pass():
    bad, groups = judge({MASTER: [receipt(lef_sha256="0" * 64)]})
    assert groups == [] and untied_count(bad) == 8
    bad, groups = judge({MASTER: [receipt()]}, lef_sha={MASTER: "1" * 64})   # the kit's LEF is another LEF
    assert groups == [] and untied_count(bad) == 8
    bad, groups = judge({MASTER: [receipt()]}, lef_sha={})                    # no LEF in the kit
    assert groups == [] and untied_count(bad) == 8


@pytest.mark.parametrize("over", [dict(odb_sha256="9a862cf9"), dict(odb_sha256=None), dict(odb_sha256="G" * 64)])
def test_bad_odb_sha_does_not_pass(over):
    bad, groups = judge({MASTER: [receipt(**over)]})
    assert groups == [] and untied_count(bad) == 8


def test_bad_tool_sha_does_not_pass():
    r = receipt()
    r["proof"]["tool_sha256"] = "abc"
    bad, groups = judge({MASTER: [r]})
    assert groups == [] and untied_count(bad) == 8


def test_proof_not_one_component_does_not_join_that_net():
    r = receipt()
    r["proof"]["result"]["VSS"]["components"] = 2
    bad, groups = judge({MASTER: [r]})
    assert len(groups) == 1 and untied_count(bad) == 8      # VDD still joins (all TIED anyway); VSS does not


def test_pin_box_outside_the_receipt_keeps_its_own_tie():
    obl, binding, ev = real()
    obl, ev = copy.deepcopy(obl), copy.deepcopy(ev)
    o = next(x for x in obl if x["net"] == "VSS")
    extra = [o["bbox_um"][0] + 1.0, o["bbox_um"][1], o["bbox_um"][2] + 1.0, o["bbox_um"][3]]   # maps onto no receipt rect
    obl.append(dict(o, island=len(obl), bbox_um=extra, boxes=[dict(layer="M7", bbox_um=extra)]))
    next(n for n in ev["nets"] if n["net"] == "VSS")["boxes"].append(dict(layer="M7", bbox_um=extra, result="NOT_TIED"))
    bad, groups = judge({MASTER: [receipt()]}, obligations=obl, evidence=ev)
    assert (len(obl) - 1, 0) not in {tuple(m) for g in groups for m in g}
    assert len(bad) == 1 and untied_count(bad) == 1 and str(extra[0]) in bad[0]


def test_non_supply_net_is_not_joined():
    obl, binding, ev = real()
    obl, ev = copy.deepcopy(obl), copy.deepcopy(ev)
    vss = [o for o in obl if o["net"] == "VSS"]
    r = receipt()
    r["nets"].append(dict(net="clk", pins=next(n for n in r["nets"] if n["net"] == "VSS")["pins"]))
    r["proof"]["result"]["clk"] = dict(components=1, pin_rects_in_component=31)
    clk = [dict(o, net="clk") for o in vss]
    ev["nets"].append(dict(net="clk", boxes=[dict(y, result=y2["result"]) for y, y2 in zip(
        (dict(layer="M7", bbox_um=o["bbox_um"]) for o in vss),
        (next(b for b in next(n for n in ev["nets"] if n["net"] == "VSS")["boxes"] if b["bbox_um"] == o["bbox_um"]) for o in vss))]))
    obl2 = [o for o in obl if o["net"] == "VDD"] + clk
    bad, groups = judge({MASTER: [r]}, obligations=obl2, evidence=ev)
    assert all(obl2[g[0][0]]["net"] == "VDD" for g in groups)
    assert untied_count(bad) == 8 and "clk" in bad[0]
    assert set(PGC._receipt_nets(r, LEF_SHA)) == {"VDD", "VSS"}     # the receipt side drops the signal net on its own too


def test_group_without_any_tied_box_fails():
    obl, binding, ev = real()
    ev = copy.deepcopy(ev)
    for n in ev["nets"]:
        if n["net"] == "VSS":
            for b in n["boxes"]:
                b["result"] = "NOT_TIED"
    bad, groups = judge({MASTER: [receipt()]}, evidence=ev)
    assert len(groups) == 2 and untied_count(bad) == 31


def test_group_of_one_is_not_a_group():
    obl, binding, ev = real()
    vss = [o for o in obl if o["net"] == "VSS"]
    one_untied = next(o for o in vss if any(b["bbox_um"] == o["boxes"][0]["bbox_um"] and b["result"] != "TIED"
                                            for n in ev["nets"] for b in n["boxes"]))
    assert PGC.join_groups([one_untied], {MASTER: [receipt()]}, {MASTER: LEF_SHA}) == []
    two = [one_untied, next(o for o in vss if o is not one_untied)]
    assert len(PGC.join_groups(two, {MASTER: [receipt()]}, {MASTER: LEF_SHA})) == 1


def test_two_macro_island_is_not_joined():
    obl, _, _ = real()
    obl = copy.deepcopy(obl)
    for o in obl:
        o["macro_instances"] = o["macro_instances"] + [dict(inst="u_other", master=MASTER)]
    assert PGC.join_groups(obl, {MASTER: [receipt()]}, {MASTER: LEF_SHA}) == []


# ---- end to end through apply_obligation and load_receipts ----------------------------------------------------------
def kit_with(tmp_path, lef=b"MACRO ot_s81sl_capc5r\nEND LIBRARY\n", receipt_lef=None, place="kit"):
    """a kit whose macros/<master>.lef is a synthetic LEF; the receipt (copied, its lef_sha256 bound to that LEF) sits in
    <kit>/supply_join/ (place=kit) or behind env OT_PG_SUPPLY_JOIN (place=env)"""
    k = tmp_path / "kit"
    (k / "macros").mkdir(parents=True)
    if lef is not None:
        (k / "macros" / f"{MASTER}.lef").write_bytes(lef)
    r = receipt(lef_sha256=receipt_lef or hashlib.sha256(lef or b"").hexdigest())
    d = k / "supply_join" if place == "kit" else tmp_path / "env_receipts"
    d.mkdir()
    (d / "r.json").write_text(json.dumps(r))
    (k / PGC.OBLIGATION_NAME).write_text((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    return k, d


def apply(kit):
    return PGC.apply_obligation(load("lepw_mus_base_pg_connectivity.json"), kit)


def test_apply_obligation_kit_receipt_passes(tmp_path):
    k, _ = kit_with(tmp_path)
    r = apply(k)
    assert r["verdict"] == PGC.PASS_DIE and r["reason"] is None and "die_obligation_problems" not in r
    assert len(r["die_obligation_evidence"]["sha256"]) == 64
    assert sorted((j["net"], j["boxes"]) for j in r["die_obligation_joined"]) == [("VDD", 31), ("VSS", 31)]
    assert all(j["master"] == MASTER and j["receipt_odb_sha256"].startswith("9a862cf9") for j in r["die_obligation_joined"])


def test_apply_obligation_env_receipt_passes(tmp_path, monkeypatch):
    k, d = kit_with(tmp_path, place="env")
    monkeypatch.setenv("OT_PG_SUPPLY_JOIN", str(d / "r.json"))
    assert apply(k)["verdict"] == PGC.PASS_DIE
    monkeypatch.setenv("OT_PG_SUPPLY_JOIN", str(d))
    assert apply(k)["verdict"] == PGC.PASS_DIE


def test_apply_obligation_other_lef_fails(tmp_path):
    k, _ = kit_with(tmp_path, receipt_lef="0" * 64)
    r = apply(k)
    assert r["verdict"] == "FAIL" and "die_obligation_joined" not in r and "8 box(es) not TIED" in r["reason"]


def test_apply_obligation_without_lef_or_kit_is_unchanged(tmp_path, monkeypatch):
    """no usable receipt: the same keys and reasons as the plain per-box judgement (no new field on the result)"""
    obl, binding, ev = real()
    plain = PGC.judge_evidence(ev, obl, binding)
    base = load("lepw_mus_base_pg_connectivity.json")
    k, _ = kit_with(tmp_path, lef=None)                                   # receipt present, LEF absent
    monkeypatch.setenv("OT_PG_DIE_OBLIGATION", str(k / PGC.OBLIGATION_NAME))
    for kit in (k, None):
        r = PGC.apply_obligation(base, kit)
        assert r["verdict"] == "FAIL" and set(r) == set(base) and r["die_obligation_problems"] == plain


def test_load_receipts_sources(tmp_path, monkeypatch):
    got = PGC.load_receipts()
    assert [x["odb_sha256"] for x in got[MASTER]] == [receipt()["odb_sha256"]]        # the committed receipt
    (tmp_path / "junk.json").write_text("{not json")
    (tmp_path / "other.json").write_text(json.dumps(dict(schema="x", master=MASTER)))
    (tmp_path / "dup.json").write_text(RECEIPT_FILE.read_text())
    monkeypatch.setenv("OT_PG_SUPPLY_JOIN", str(tmp_path))
    assert len(PGC.load_receipts()[MASTER]) == 1                                        # duplicates fold, junk skipped


# ---- review conditions 12-18: pin count, layer match, database binding ----------------------------------------------
def test_proof_with_fewer_pins_in_the_component_than_listed_is_refused_for_that_net():
    r = receipt()
    r["proof"]["result"]["VSS"]["pin_rects_in_component"] = 30          # lists 31 VSS pins, proves only 30 are one conductor
    bad, groups = judge({MASTER: [r]})
    assert len(groups) == 1 and untied_count(bad) == 8
    assert set(PGC._receipt_nets(r, LEF_SHA)) == {"VDD"}


def test_layer_must_match():
    """the receipt lists VSS rects on M7 and, for ONE stripe, an M5 rect at the same xy.  An M5 obligation box over that
    stripe joins (positive control); an M5 box over another stripe, where the receipt has only M7, stays unjoined."""
    obl, binding, ev = real()
    obl, ev = copy.deepcopy(obl), copy.deepcopy(ev)
    r = receipt()
    vss = next(n for n in r["nets"] if n["net"] == "VSS")
    pins = sorted(vss["pins"], key=lambda p: p["rect_um"][0])
    boxes = sorted((o["boxes"][0]["bbox_um"] for o in obl if o["net"] == "VSS"), key=lambda b: b[0])
    t = (boxes[0][0] - pins[0]["rect_um"][0], boxes[0][1] - pins[0]["rect_um"][1])     # 31 stripes, same order
    at = lambda p: [round(p["rect_um"][0] + t[0], 4), round(p["rect_um"][1] + t[1], 4),
                    round(p["rect_um"][2] + t[0], 4), round(p["rect_um"][3] + t[1], 4)]
    assert all(abs(a - b) <= 0.001 for p, bx in zip(pins, boxes) for a, b in zip(at(p), bx))
    vss["pins"].append(dict(pins[0], layer="M5"))
    r["proof"]["result"]["VSS"]["pin_rects_in_component"] = len(vss["pins"])
    on_m5, off_m5 = at(pins[0]), at(pins[5])
    o = next(x for x in obl if x["net"] == "VSS")
    evss = next(n for n in ev["nets"] if n["net"] == "VSS")
    for bb in (on_m5, off_m5):
        obl.append(dict(o, island=len(obl), bbox_um=bb, boxes=[dict(layer="M5", bbox_um=bb)]))
        evss["boxes"].append(dict(layer="M5", bbox_um=bb, result="NOT_TIED"))
    bad, groups = judge({MASTER: [r]}, obligations=obl, evidence=ev)
    joined = {tuple(m) for g in groups for m in g}
    assert (len(obl) - 2, 0) in joined                                  # M5 box on the receipt's M5 rect: joined
    assert (len(obl) - 1, 0) not in joined                              # M5 box where the receipt has only M7: not
    assert len(bad) == 1 and untied_count(bad) == 1 and "M5" in bad[0] and str(off_m5[0]) in bad[0]


def test_evidence_for_another_database_is_refused(tmp_path):
    k, _ = kit_with(tmp_path)
    base = load("lepw_mus_base_pg_connectivity.json")
    good = PGC.apply_obligation(base, k)
    assert good["verdict"] == PGC.PASS_DIE and good["odb_sha256"] == base["odb_sha256"]
    for key in ("record_odb_sha256", "odb_sha256"):
        e = json.loads((k / PGC.OBLIGATION_NAME).read_text())
        e[key] = "e" * 64
        (k / PGC.OBLIGATION_NAME).write_text(json.dumps(e))
        r = PGC.apply_obligation(base, k)
        assert r["verdict"] == "FAIL" and "evidence is for another database" in r["reason"]
        assert r["odb_sha256"] == base["odb_sha256"] and "die_obligation_evidence" not in r
        (k / PGC.OBLIGATION_NAME).write_text((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    other = dict(base, odb_sha256="e" * 64)                             # the result judged another database
    assert "evidence is for another database" in PGC.apply_obligation(other, k)["reason"]


def test_rejudgement_of_embedded_evidence_keeps_the_database_sha(tmp_path):
    k, _ = kit_with(tmp_path)
    once = PGC.apply_obligation(load("lepw_mus_base_pg_connectivity.json"), k)
    (k / PGC.OBLIGATION_NAME).unlink()                                  # re-judged from the embedded evidence only
    twice = PGC.apply_obligation(once, k)
    assert twice["verdict"] == PGC.PASS_DIE and twice["odb_sha256"] == once["odb_sha256"]
    assert twice["die_obligation_evidence"]["sha256"] == once["die_obligation_evidence"]["sha256"]
