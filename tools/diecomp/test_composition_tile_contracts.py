import json, os, pathlib, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import composition_tile_contracts as C
import tile_contract as T

COMP = pathlib.Path(__file__).resolve().parents[2] / "physical/die_plan/s81/diecomp/composition.json"


def test_committed_composition_carries_the_contracts():
    if not COMP.exists(): return
    d = json.loads(COMP.read_text())
    h9 = T.contract_of("ot_s81_bftile", "h9_r2", T.FORMS["ot_s81_bftile"]["h9_r2"]); h10 = T.contract_of("ot_s81_bftile", "h10_r2", T.FORMS["ot_s81_bftile"]["h10_r2"])
    for k, v in d["types"].items():
        for t in v["tiles"]:
            if t["module"] != "ot_s81_bftile": continue
            if k.startswith("col_h9_r2__"): assert (t["contract"], t["lef_sha256"]) == (h9, C.LEF_H9R2), k
            if k.startswith("col_h10_r2__"): assert t["contract"] == h10 and t["lef_sha256"] == C.LEF_H10R2, k
            f = T.bftile_cut_form_of(k)
            if f: assert t["contract"] == T.bftile_cut_contract(f) and t["lef_sha256"] == C.LEF_BFTILE_CUT.get(f), k


def test_forms_differ_and_apply_is_idempotent():
    assert T.contract_of("ot_s81_bftile", "h9_r2", T.FORMS["ot_s81_bftile"]["h9_r2"]) != T.contract_of("ot_s81_bftile", "h10_r2", T.FORMS["ot_s81_bftile"]["h10_r2"])
    d = {"types": {"col_h9_r2__x": {"tiles": [{"module": "ot_s81_bftile", "count": 1, "contract": None, "lef_sha256": None}, {"module": "ot_s81_etile", "count": 4, "contract": None, "lef_sha256": None}]}}}
    C.apply(d); a = json.dumps(d); C.apply(d)
    assert json.dumps(d) == a and d["types"]["col_h9_r2__x"]["tiles"][1]["contract"] is None


def test_spine_contract_only_for_measured_type_names():
    f = T.SPINE_FORMS["ot_s81_spine_h10r2"]["h10_r2_n"]; c = T.spine_contract_of("ot_s81_spine_h10r2", "h10_r2_n", f["cut_class"])
    assert T.spine_form_of("ot_s81_spine_h10r2", f["members"][0]) == ("h10_r2_n", c)
    assert T.spine_form_of("ot_s81_spine_h10r2", "col_h10_r2__t1__cl1f5d6c2a__pvec003743") == (None, None)      # clock-landing variant: other cut class
    assert T.spine_form_of("ot_s81_spine_h10r2l1", "col_h10_r2__t1__cl1f5d6c2a__pvec003743")[0] == "h10_r2_l1"
    assert len(f["members"]) == 9 and len(T.SPINE_MODULE_OF) == 12 + 107 and len({v["cut_class"] for m in T.SPINE_FORMS.values() for v in m.values()}) == 4 + 7
    assert c != T.spine_contract_of("ot_s81_spine_h10r2", "h10_r2_n", "0" * 64) and c != T.spine_contract_of("ot_s81_spine_h9r2", "h10_r2_n", f["cut_class"])
    d = {"types": {f["members"][0]: {"tiles": [{"module": "ot_s81_spine_h10r2", "count": 1, "contract": None, "lef_sha256": None}]},
                   "col_h10_r2__t1__cl8b686b3e": {"tiles": [{"module": "ot_s81_spine_h10r2", "count": 1, "contract": "stale", "lef_sha256": None}]},
                   "col_h10_r2__t1__cl00000000": {"tiles": [{"module": "ot_s81_spine_h10r2", "count": 1, "contract": "stale", "lef_sha256": None}]}}}
    assert C.apply_spines(d) == 2 and d["types"]["col_h10_r2__t1__cl00000000"]["tiles"][0]["contract"] is None      # a name that was not measured gets no contract
    x = d["types"][f["members"][0]]["tiles"][0]
    assert {a: x[a] for a in ("module", "count", "contract", "lef_sha256", "form")} == {"module": "ot_s81_spine_h10r2", "count": 1, "contract": c, "lef_sha256": f["lef_sha256"], "form": "h10_r2_n"}
    assert x["label"] == "inherited spine, reset relay tree differs" and x["reset"]["reset_relays"] == 403 and x["reset"]["depth_differs"] == 0 and "stage 1" in x["reset"]["stage"]
    assert T.spine_label_of("ot_s81_spine_h10r2", f["reference"])[0] == "own spine (reference cut of its class)"
    assert T.spine_label_of("ot_s81_spine_h10r2", "col_h10_r2__t1__cl1f5d6c2a__pv16277ca6")[0] == "inherited spine, netlist identical"
    assert set(f["reset"]) == set(f["members"]) and T.spine_label_of("ot_s81_spine_h10r2", "col_h10_r2__t1__cl8b686b3e") == (None, None)
    assert T.spine_label_of("ot_s81_spine_h10r2", "col_h10_r2__t1__cl99efd374__pv1619ecc6")[0] == "inherited spine, netlist identical"
    y = d["types"]["col_h10_r2__t1__cl8b686b3e"]["tiles"][0]
    assert y["module"] == "ot_s81_spine_h10r2l2" and y["contract"] == T.spine_form_of("ot_s81_spine_h10r2l2", "col_h10_r2__t1__cl8b686b3e")[1] != c and y["label"] == "own spine (reference cut of its class)"


def test_committed_composition_spine_contracts():
    if not COMP.exists(): return
    d = json.loads(COMP.read_text()); f = T.SPINE_FORMS["ot_s81_spine_h10r2"]["h10_r2_n"]; got = set()
    for k, v in d["types"].items():
        for t in v["tiles"]:
            if t["module"] in T.SPINE_FORMS and t["contract"]:
                assert t["module"] == T.SPINE_MODULE_OF[k] and t["contract"] == T.spine_form_of(t["module"], k)[1], k; got.add(k)
                assert t["lef_sha256"] == T.SPINE_FORMS[t["module"]][t["form"]].get("lef_sha256"), k
                if k.startswith("col_h10_r2__"): assert t["lef_sha256"], k            # all four h10_r2 spines (n, l1, l2, l3) have a routed export
            elif t["module"].startswith("ot_s81_spine_"): assert t["contract"] is None, k
    assert got == set(T.SPINE_MODULE_OF) and len(got) == 119


def test_etile_variants_are_written_per_type_and_add_up():
    d = {"types": {"col_h9_r2__x": {"tiles": [{"module": "ot_s81_etile", "count": 4, "contract": None, "lef_sha256": None}]}}}
    assert C.apply_etile(d, [("col_h9_r2__x", "ET00", "3"), ("col_h9_r2__x", "ET01", "1")]) == 1
    vs = d["types"]["col_h9_r2__x"]["tiles"][0]["variants"]
    assert [v["module"] for v in vs] == ["ot_s81_etile__t1", "ot_s81_etile__t2"] and [v["count"] for v in vs] == [3, 1]
    assert vs[0]["lef_sha256"] == C.LEF_ET00 and vs[1]["lef_sha256"] == C.LEF_ETILE["ET01"] and vs[0]["contract"] != vs[1]["contract"]
    import pytest
    with pytest.raises(AssertionError):
        C.apply_etile(d, [("col_h9_r2__x", "ET00", "3")])


def test_etile_lef_shas_come_from_exported_variant_records_only():
    """TILES2 12-06: a variant carries a LEF sha only when its stage-1 record is exported (LEF_ETILE); the others stay null and never credit"""
    d = {"types": {"col_h9_r0_p2__x": {"tiles": [{"module": "ot_s81_etile", "count": 4, "contract": None, "lef_sha256": None}]}}}
    C.apply_etile(d, [("col_h9_r0_p2__x", "ET00", "1"), ("col_h9_r0_p2__x", "ET03", "3")])
    vs = {v["module"]: v for v in d["types"]["col_h9_r0_p2__x"]["tiles"][0]["variants"]}
    assert vs["ot_s81_etile__t4"]["lef_sha256"] == C.LEF_ETILE["ET03"] and len(C.LEF_ETILE["ET03"]) == 64
    assert set(C.LEF_ETILE) <= {"ET00", "ET01", "ET02", "ET03", "ET04"}


def test_bftile_cut_forms_cover_the_132_types_with_four_distinct_contracts():
    assert len({T.bftile_cut_contract(f) for f in T.BFTILE_CUT_FORMS}) == 4 == len({v["cut_class"] for v in T.BFTILE_CUT_FORMS.values()})
    assert T.bftile_cut_form_of("col_h9_r1__t1__cl49d7a23e__pv047ea3b3") == "h9_r1" and T.bftile_cut_form_of("col_h9_r0_p6__t1__pv0012ba28") == "h9_r0_b"
    assert T.bftile_cut_form_of("col_h9_r2__t1__x") is None and T.bftile_cut_form_of("col_h10_r2__t1__x") is None
    for c in (T.bftile_cut_contract(f) for f in T.BFTILE_CUT_FORMS): assert c not in {T.contract_of("ot_s81_bftile", f, T.FORMS["ot_s81_bftile"][f]) for f in T.FORMS["ot_s81_bftile"]}
    d = {"types": {"col_h9_r1__t1__a": {"tiles": [{"module": "ot_s81_bftile", "count": 1, "contract": None, "lef_sha256": None}]},
                   "col_h9_r2__t1__a": {"tiles": [{"module": "ot_s81_bftile", "count": 1, "contract": None, "lef_sha256": None}]}}}
    assert C.apply_bftile_cut_forms(d) == 1 and d["types"]["col_h9_r2__t1__a"]["tiles"][0]["contract"] is None
    t = d["types"]["col_h9_r1__t1__a"]["tiles"][0]
    assert t["contract"] == T.bftile_cut_contract("h9_r1") and t["lef_sha256"] == C.LEF_BFTILE_CUT["h9_r1"] and t["form"] == "h9_r1"
    a = json.dumps(d); C.apply_bftile_cut_forms(d); assert json.dumps(d) == a
