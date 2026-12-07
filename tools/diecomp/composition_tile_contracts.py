"""COL-TILES 12-05 (COORD ruling): write the stage contract / abstract LEF sha of the BFTILE form into the s81 composition.json.
usage: composition_tile_contracts.py COMPOSITION.json   (in place; idempotent)
col_h9_r2 types: bftile h9_r2 contract + the signed export LEF sha; col_h10_r2: bftile h10_r2 contract, LEF null until a signed h10_r2 export exists.
Other tiles and families stay null (a null contract/LEF never credits in s81)."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tile_contract as T  # noqa: E402

LEF_H9R2 = "46578105a036d379a3e4e781fa34203def344f217878fa65184c17e1fc426673"   # CODEX2-BFT export e813e6db3769909a ot_s81_bftile__t1.lef
LEF_H10R2 = "73931c1a9674997b9b898ef4842092d155329a5a14355ffbcbc3f73578cc9803"   # TILES2 12-06: epyc13 export_gen2/f7a4a852d1e8bea4 ot_s81_bftile__t1.lef (CODEX3-COLREP bft10_repair_export, signoff.json 9aa71f42...)
FORMS = {"col_h9_r2__": ("h9_r2", LEF_H9R2), "col_h10_r2__": ("h10_r2", LEF_H10R2)}
# TILES2-BFT 12-06: LEF sha256 of the exported stage-1 record of each BFTILE cut form (tile_contract.BFTILE_CUT_FORMS); a form without an export stays null (null never credits)
LEF_BFTILE_CUT = {"h9_r1": "4ab093d80cc6853eb655d097975e820f1d908e75a6d5978a83bf97c6576f2cd5",     # BF00 export_gen2/eeaf01a18a480713
                  "h9_r0_a": "fa5f385b83b1901d577d56b41309bf62079bd2242518db4a248524448855bf6b",   # BF02 export_gen2/afc329296ff0e71c
                  "h9_r0_b": "ab9a8afcab3bbaf28579c0ba615ed2ef40b88371a12572b5b468ef44537e22f5",   # BF03 export_gen2/114c7b3b4fdda964
                  "h9_r0_c": "321fc1d8250d7883ec4624bf30f2f3319695bb7dc8b44633e1f7576a267a33f2"}   # BF04 export_gen2/15f453a3238f3c8f


LEF_ET00 = "8c8d9ae9f48e865bb8d404a3d19d70b3fdfc0e204ebdbef80aa97c9391a14f66"   # export_gen2/48c0486f7501b832 ot_s81_etile__t1.lef


# TILES2 12-06: abstract-LEF sha256 per ETILE variant, from the exported stage-1 record of that variant (TILE-CONTRACTS.tsv row); a variant without an
# export stays null (null never credits).
LEF_ETILE = {"ET00": LEF_ET00,
             "ET04": "6511fc56ff8189feb1a5af5878a74eb8bfcfa3ff8c65acded38b7fbaae6650cd",   # epyc7 export_routed/89d47a88e49fb6ca
             "ET01": "c3b3b2156483ce53882d37562b80170d4b6e4d973512779ffc90067bacb4a4ec",   # INDEX ot_s81_etile__t2__ax_8293cace77 / rerun base lef
             "ET02": "4ad79b41ad9430e76343404b3ac09a7551597883d3234fbca13425dae385877b",   # epyc8 export_gen2/f651c88718a47680
             "ET03": "70d940d619891641bf26e612a8b37ab55ee0ae74f4ac2642a9f1f5242a99515c"}   # epyc9 export_gen2/81d5ebb9bd3ed582 ot_s81_etile__t4.lef


def apply_etile(doc, rows):
    """rows = [(type, variant, count)] from etile_variants.tsv: every type's ot_s81_etile tile gets variants [{module, count, contract, lef_sha256}]"""
    by = {}
    for t, v, c in rows: by.setdefault(t, []).append((v, int(c)))
    n = 0
    for k, v in doc["types"].items():
        if k not in by: continue
        for t in v["tiles"]:
            if t["module"] == "ot_s81_etile":
                t["variants"] = [dict(module=T.ETILE_VARIANTS[x][0], count=c, contract=T.etile_contract(x), lef_sha256=LEF_ETILE.get(x)) for x, c in sorted(by[k])]
                assert sum(c for _, c in by[k]) == t["count"], k
                n += 1
    return n


def apply(doc):
    n = 0
    for k, v in doc["types"].items():
        for pre, (form, lef) in FORMS.items():
            if k.startswith(pre):
                for t in v["tiles"]:
                    if t["module"] == "ot_s81_bftile":
                        t["contract"] = T.contract_of("ot_s81_bftile", form, T.FORMS["ot_s81_bftile"][form]); t["lef_sha256"] = lef; n += 1
    n += apply_bftile_cut_forms(doc)
    apply_spines(doc)
    return n


def apply_bftile_cut_forms(doc):
    """TILES2-BFT 12-06: contract (cut class of the emitted tile, tile_contract.BFTILE_CUT_FORMS) and the exported LEF sha, if any, of the ot_s81_bftile tile of every h9_r1 / h9_r0_p* type.  -> tiles set"""
    n = 0
    for k, v in doc["types"].items():
        form = T.bftile_cut_form_of(k)
        if not form: continue
        for t in v["tiles"]:
            if t["module"] == "ot_s81_bftile":
                t["contract"] = T.bftile_cut_contract(form); t["lef_sha256"] = LEF_BFTILE_CUT.get(form); t["form"] = form; n += 1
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
                    t["lef_sha256"] = T.SPINE_FORMS[t["module"]][form].get("lef_sha256")       # null until that spine kind has a routed export
                    lab, rs = T.spine_label_of(t["module"], k)
                    if lab: t["label"] = lab; t["reset"] = dict(rs, stage="stage 1 only: reset-depth table required before a stage-2 timing claim")
                else:
                    for a in ("form", "label", "reset"): t.pop(a, None)
    return n


if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); n = apply(d)
    if len(sys.argv) > 2:
        import csv
        n += apply_etile(d, [(r["type"], r["variant"], r["count"]) for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")])
    open(sys.argv[1], "w").write(json.dumps(d, indent=1) + "\n"); print("bftile tiles set:", n, "spine tiles with a contract:", sum(1 for v in d["types"].values() for x in v["tiles"] if x["module"] in T.SPINE_FORMS and x["contract"]))
