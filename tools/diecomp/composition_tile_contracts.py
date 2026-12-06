"""COL-TILES 12-05 (COORD ruling): write the stage contract / abstract LEF sha of the BFTILE form into the s81 composition.json.
usage: composition_tile_contracts.py COMPOSITION.json   (in place; idempotent)
col_h9_r2 types: bftile h9_r2 contract + the signed export LEF sha; col_h10_r2: bftile h10_r2 contract, LEF null until a signed h10_r2 export exists.
Other tiles and families stay null (a null contract/LEF never credits in s81)."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tile_contract as T  # noqa: E402

LEF_H9R2 = "46578105a036d379a3e4e781fa34203def344f217878fa65184c17e1fc426673"   # CODEX2-BFT export e813e6db3769909a ot_s81_bftile__t1.lef
FORMS = {"col_h9_r2__": ("h9_r2", LEF_H9R2), "col_h10_r2__": ("h10_r2", None)}


def apply(doc):
    n = 0
    for k, v in doc["types"].items():
        for pre, (form, lef) in FORMS.items():
            if k.startswith(pre):
                for t in v["tiles"]:
                    if t["module"] == "ot_s81_bftile":
                        t["contract"] = T.contract_of("ot_s81_bftile", form, T.FORMS["ot_s81_bftile"][form]); t["lef_sha256"] = lef; n += 1
    apply_spines(doc)
    return n


def apply_spines(doc):
    """SPINE-H10 12-06: spine contract for the type names measured into a spine form (tile_contract.SPINE_FORMS); LEF stays as it is (null
    until a signed spine export exists), every other spine keeps a null contract.  -> number of spine tiles set"""
    n = 0
    for k, v in doc["types"].items():
        for t in v["tiles"]:
            if t["module"].startswith("ot_s81_spine_") and k in T.SPINE_MODULE_OF: t["module"] = T.SPINE_MODULE_OF[k]      # the type's own spine kind
            if t["module"] in T.SPINE_FORMS:
                form, c = T.spine_form_of(t["module"], k)
                t["contract"] = c
                if c:
                    t["form"] = form; n += 1
                    lab, rs = T.spine_label_of(t["module"], k)
                    if lab: t["label"] = lab; t["reset"] = dict(rs, stage="stage 1 only: reset-depth table required before a stage-2 timing claim")
                else:
                    for a in ("form", "label", "reset"): t.pop(a, None)
    return n


if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); n = apply(d)
    open(sys.argv[1], "w").write(json.dumps(d, indent=1) + "\n"); print("bftile tiles set:", n, "spine tiles with a contract:", sum(1 for v in d["types"].values() for x in v["tiles"] if x["module"] in T.SPINE_FORMS and x["contract"]))
