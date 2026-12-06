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
            if k.startswith("col_h10_r2__"): assert t["contract"] == h10 and t["lef_sha256"] is None, k


def test_forms_differ_and_apply_is_idempotent():
    assert T.contract_of("ot_s81_bftile", "h9_r2", T.FORMS["ot_s81_bftile"]["h9_r2"]) != T.contract_of("ot_s81_bftile", "h10_r2", T.FORMS["ot_s81_bftile"]["h10_r2"])
    d = {"types": {"col_h9_r2__x": {"tiles": [{"module": "ot_s81_bftile", "count": 1, "contract": None, "lef_sha256": None}, {"module": "ot_s81_etile", "count": 4, "contract": None, "lef_sha256": None}]}}}
    C.apply(d); a = json.dumps(d); C.apply(d)
    assert json.dumps(d) == a and d["types"]["col_h9_r2__x"]["tiles"][1]["contract"] is None


def test_spine_contract_only_for_measured_type_names():
    f = T.SPINE_FORMS["ot_s81_spine_h10r2"]["h10_r2_n"]; c = T.spine_contract_of("ot_s81_spine_h10r2", "h10_r2_n", f["cut_class"])
    assert T.spine_form_of("ot_s81_spine_h10r2", f["members"][0]) == ("h10_r2_n", c)
    assert T.spine_form_of("ot_s81_spine_h10r2", "col_h10_r2__t1__cl1f5d6c2a__pvec003743") == (None, None)      # clock-landing variant: other cut class
    assert c != T.spine_contract_of("ot_s81_spine_h10r2", "h10_r2_n", "0" * 64) and c != T.spine_contract_of("ot_s81_spine_h9r2", "h10_r2_n", f["cut_class"])
    d = {"types": {f["members"][0]: {"tiles": [{"module": "ot_s81_spine_h10r2", "count": 1, "contract": None, "lef_sha256": None}]},
                   "col_h10_r2__t1__cl8b686b3e": {"tiles": [{"module": "ot_s81_spine_h10r2", "count": 1, "contract": "stale", "lef_sha256": None}]}}}
    assert C.apply_spines(d) == 1
    x = d["types"][f["members"][0]]["tiles"][0]
    assert {a: x[a] for a in ("module", "count", "contract", "lef_sha256", "form")} == {"module": "ot_s81_spine_h10r2", "count": 1, "contract": c, "lef_sha256": None, "form": "h10_r2_n"}
    assert x["label"] == "inherited spine, reset relay tree differs" and x["reset"]["reset_relays"] == 403 and x["reset"]["depth_differs"] == 0 and "stage 1" in x["reset"]["stage"]
    assert T.spine_label_of("ot_s81_spine_h10r2", f["reference"])[0] == "built spine (reference cut)"
    assert T.spine_label_of("ot_s81_spine_h10r2", "col_h10_r2__t1__cl1f5d6c2a__pv16277ca6")[0] == "inherited spine, netlist identical"
    assert set(f["reset"]) == set(f["members"]) and T.spine_label_of("ot_s81_spine_h10r2", "col_h10_r2__t1__cl8b686b3e") == (None, None)
    assert d["types"]["col_h10_r2__t1__cl8b686b3e"]["tiles"][0]["contract"] is None


def test_committed_composition_spine_contracts():
    if not COMP.exists(): return
    d = json.loads(COMP.read_text()); f = T.SPINE_FORMS["ot_s81_spine_h10r2"]["h10_r2_n"]; got = set()
    for k, v in d["types"].items():
        for t in v["tiles"]:
            if t["module"] == "ot_s81_spine_h10r2" and t["contract"]:
                assert t["contract"] == T.spine_form_of(t["module"], k)[1] and t["lef_sha256"] is None, k; got.add(k)
            elif t["module"].startswith("ot_s81_spine_"): assert t["contract"] is None, k
    assert got == set(f["members"])
