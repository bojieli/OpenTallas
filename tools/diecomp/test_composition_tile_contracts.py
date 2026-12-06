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
