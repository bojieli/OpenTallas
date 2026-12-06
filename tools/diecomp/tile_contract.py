"""COL-TILES 12-05: stage contract of an S81 column tile.  contract = sha256 of the canonical JSON of the tile boundary stage table
({tile, form, station_in: {word: registers}}); instance names are left out.  Source of the h9_r2 / h10_r2 station_in rows: REDESIGN-COL-H10
stage_table_h10.json (h10_r2 rows, as-built) and composition_facts_h10.txt (h9_r2: xa 2, others as h10_r2); NOT re-measured on the h9_r2 netlist.
usage: tile_contract.py contract TILE FORM cc xa xb payload | file sha256 PATH"""
import hashlib, json, sys


def canonical(tile, form, station_in):
    return json.dumps({"tile": tile, "form": form, "station_in": {k: int(station_in[k]) for k in sorted(station_in)}}, sort_keys=True, separators=(",", ":"))


def contract_of(tile, form, station_in):
    return hashlib.sha256(canonical(tile, form, station_in).encode()).hexdigest()


FORMS = {
    "ot_s81_bftile": {
        "h9_r2": dict(cc=1, xa=2, xb=1, payload=1),
        "h10_r2": dict(cc=1, xa=1, xb=1, payload=1),
    }
}

# SPINE-H10 12-06: spine tiles.  A spine has no station_in table; its contract is the cut class of tools/s81_col/spine_cut_class.py (bus
# widths + the bound netlist with the reset relay tree removed), so type names whose cuts differ only in the reset relay tree share a spine.
# Measured members only (plan 485bc8164f bound netlists, cut + recompose proof rc 0 on each); a type name not listed keeps a null contract.
SPINE_FORMS = {
    # Measured 12-06 on the CURRENT plan strict bind (G2g 33aebeb712, bind errors 0, kit-store snap 9e39e5ef): tools/s81_col/mkkind.py cut +
    # recompose proof rc 0 on all 12 col_h10_r2 type names; 9 fall in one cut class, the 3 clock-landing regions are one class each.
    # COORD 12-06: 'equal except the reset relay tree' is accepted for STAGE 1 (routed / DRC / shorts / powered); every inherited record
    # carries the label and its measured reset difference.  A reset-depth table is required before any stage-2 TIMING claim.
    # reset_relays = ot_dp_rrelay instances in the type's own spine cut; depth_differs = reset sinks + reset output ports (18 in the
    # h10_r2_n class, deepest 11) whose relay depth differs from the built spine (the reference cut).
    "ot_s81_spine_h10r2": {
        "h10_r2_n": dict(
            cut_class="8010a3a9df5048b9de5a5e690336bf42e2503ea92f74fe055d8101f3c2ed0929",
            reference="col_h10_r2__t1__cl99efd374__pv9ae398c2",
            reset={"col_h10_r2__t1__cl99efd374__pv9ae398c2": dict(reset_relays=414, depth_differs=0, netlist_identical=True),
                   "col_h10_r2__t1__cl1f5d6c2a__pv16277ca6": dict(reset_relays=414, depth_differs=0, netlist_identical=True),
                   "col_h10_r2__t1__cl99efd374__pv1619ecc6": dict(reset_relays=414, depth_differs=0, netlist_identical=True),
                   "col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0": dict(reset_relays=414, depth_differs=0, netlist_identical=False),
                   "col_h10_r2__t1__cl99efd374__pv7a8a5452": dict(reset_relays=414, depth_differs=0, netlist_identical=False),
                   "col_h10_r2__t1__cl99efd374__pv4c1f67ff": dict(reset_relays=407, depth_differs=0, netlist_identical=False),
                   "col_h10_r2__t1__cl1f5d6c2a__pv0c1de895": dict(reset_relays=403, depth_differs=0, netlist_identical=False),
                   "col_h10_r2__t1__cl1f5d6c2a__pvcd889288": dict(reset_relays=400, depth_differs=0, netlist_identical=False),
                   "col_h10_r2__t1__cl1f5d6c2a__pvf1512c16": dict(reset_relays=400, depth_differs=0, netlist_identical=False)}),
    },
    # clock-landing regions: the landing monitor + collect chain sit in the spine (misc_in 13 / 13 / 19 bits, 1 / 1 / 3 landings)
    "ot_s81_spine_h10r2l1": {"h10_r2_l1": dict(cut_class="189b389b143260aedf2165b7f4cd8860f63d849dea7a1ec1bb540c30990e3d32", reference="col_h10_r2__t1__cl1f5d6c2a__pvec003743",
                                               reset={"col_h10_r2__t1__cl1f5d6c2a__pvec003743": dict(reset_relays=431, depth_differs=0, netlist_identical=True)})},
    "ot_s81_spine_h10r2l2": {"h10_r2_l2": dict(cut_class="4eb0ce45b47d9cddf3df074bede7557014704207dfde6c59050349682cce0426", reference="col_h10_r2__t1__cl8b686b3e",
                                               reset={"col_h10_r2__t1__cl8b686b3e": dict(reset_relays=423, depth_differs=0, netlist_identical=True)})},
    "ot_s81_spine_h10r2l3": {"h10_r2_l3": dict(cut_class="c8846f13ab471a29d7b65e146d3b75335a24089daf7d17140dc28d6c49a4f411", reference="col_h10_r2__t1__clac068e56",
                                               reset={"col_h10_r2__t1__clac068e56": dict(reset_relays=439, depth_differs=0, netlist_identical=True)})},
}
for _f in SPINE_FORMS.values():
    for _v in _f.values(): _v["members"] = tuple(sorted(_v["reset"]))
SPINE_MODULE_OF = {n: m for m, f in SPINE_FORMS.items() for v in f.values() for n in v["members"]}


def spine_contract_of(tile, form, cut_class):
    return hashlib.sha256(json.dumps({"tile": tile, "form": form, "cut_class": cut_class}, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def spine_form_of(tile, type_name):
    """-> (form, contract) of the spine tile for one type name, or (None, None) when the type was not measured into a form"""
    for form, f in SPINE_FORMS.get(tile, {}).items():
        if type_name in f["members"]:
            return form, spine_contract_of(tile, form, f["cut_class"])
    return None, None


def spine_label_of(tile, type_name):
    """-> (label, reset dict) for the record a type name inherits from the built spine, or (None, None)"""
    for f in SPINE_FORMS.get(tile, {}).values():
        r = f.get("reset", {}).get(type_name)
        if r is None: continue
        if type_name == f["reference"]: return "own spine (reference cut of its class)", r
        return ("inherited spine, netlist identical" if r["netlist_identical"] else "inherited spine, reset relay tree differs"), r
    return None, None


if __name__ == "__main__":
    if sys.argv[1] == "contract":
        t, f = sys.argv[2], sys.argv[3]
        print(spine_contract_of(t, f, SPINE_FORMS[t][f]["cut_class"]) if t in SPINE_FORMS else contract_of(t, f, FORMS[t][f]))
    else:
        print(hashlib.sha256(open(sys.argv[3], "rb").read()).hexdigest())


ETILE_VARIANTS = {   # REDESIGN-COL-H10 unique_blocks.tsv: census id -> (record module name, interior_hash, port_hash)
    "ET00": ("ot_s81_etile__t1", "85d4219e4d88b336", "393d75d421424d5e"),
    "ET01": ("ot_s81_etile__t2", "f2f1dc57bf30f6a2", "bcc4c4627ce26fbe"),
    "ET02": ("ot_s81_etile__t3", "1b6777829fb83b84", "c5f09baf7723c6ad"),
    "ET03": ("ot_s81_etile__t4", "0f32e9d2bdfc3855", "d9e7de2a28f55ca2"),
    "ET04": ("ot_s81_etile__t5", "efa322c358dfcae4", "d61ef6301783103b"),
}


def etile_contract(variant):
    """sha256 of the canonical census identity of one ETILE design (same json as lanes/TILE-CONTRACTS.tsv ET00 row)"""
    _, interior, port = ETILE_VARIANTS[variant]
    return hashlib.sha256(json.dumps({"tile": "ot_s81_etile", "variant": variant, "interior_hash": interior, "port_hash": port,
                                      "source": "REDESIGN-COL-H10 unique_blocks.tsv"}, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
