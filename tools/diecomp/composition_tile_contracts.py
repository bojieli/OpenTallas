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
    return n


if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); n = apply(d)
    open(sys.argv[1], "w").write(json.dumps(d, indent=1) + "\n"); print("bftile tiles set:", n)
