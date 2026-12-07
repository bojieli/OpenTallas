"""COL-TILES 12-05: stage contract of an S81 column tile.  contract = sha256 of the canonical JSON of the tile boundary stage table
({tile, form, station_in: {word: registers}}); instance names are left out.  Source of the h9_r2 / h10_r2 station_in rows: REDESIGN-COL-H10
stage_table_h10.json (h10_r2 rows, as-built) and composition_facts_h10.txt (h9_r2: xa 2, others as h10_r2); NOT re-measured on the h9_r2 netlist.
usage: tile_contract.py contract TILE FORM cc xa xb payload | file sha256 PATH"""
import hashlib, json, os, sys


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
        "h10_r2_n": dict(lef_sha256="015e003d0d6f3565a9c566f2b1bd8d7c729591fbeb9c972c86a2e43a18edd355", 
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
    # COL-CREDIT 12-06 LEFs (routed exports, router DRC 0, all-layer short scan 0, pg PASS): n = CODEX3-COLREP spine10_repair_export odb 5d2ab64b3761
    # record 6f3630ec9891; l2 = SPINE-H10 L2 odb a345827571cd record c62739a92b03; l3 = SPINE-H10 L3 odb ff513614fcd1 record 3900f3f872c8.
    # clock-landing regions: the landing monitor + collect chain sit in the spine (misc_in 13 / 13 / 19 bits, 1 / 1 / 3 landings)
    # l1 LEF: abstract of the routed export ot_s81_spine_h10r2l1__t1__ax_f902fe57b3 (record bac7262d89c2..., router DRC 0, short scan 0, pg PASS,
    # NOT SIGNED: merged GDS DRC not run), lanes/TILE-CONTRACTS.tsv row of 12-06.
    "ot_s81_spine_h10r2l1": {"h10_r2_l1": dict(lef_sha256="8554b9509e5dd09363b64661373aad7bf9fc55a3e434f342535d3a713c7fe3ad", cut_class="189b389b143260aedf2165b7f4cd8860f63d849dea7a1ec1bb540c30990e3d32", reference="col_h10_r2__t1__cl1f5d6c2a__pvec003743",
                                               reset={"col_h10_r2__t1__cl1f5d6c2a__pvec003743": dict(reset_relays=431, depth_differs=0, netlist_identical=True)})},
    "ot_s81_spine_h10r2l2": {"h10_r2_l2": dict(lef_sha256="79e702b83d7cd780b53b9d1ebdf14c0f83406c0bfc290ead10bb0e8ad7147915", cut_class="4eb0ce45b47d9cddf3df074bede7557014704207dfde6c59050349682cce0426", reference="col_h10_r2__t1__cl8b686b3e",
                                               reset={"col_h10_r2__t1__cl8b686b3e": dict(reset_relays=423, depth_differs=0, netlist_identical=True)})},
    "ot_s81_spine_h10r2l3": {"h10_r2_l3": dict(lef_sha256="8152681bd2bf4e424808923c382e261d104f3f1695e47da167433891ad8a6634", cut_class="c8846f13ab471a29d7b65e146d3b75335a24089daf7d17140dc28d6c49a4f411", reference="col_h10_r2__t1__clac068e56",
                                               reset={"col_h10_r2__t1__clac068e56": dict(reset_relays=439, depth_differs=0, netlist_identical=True)})},
}
# COL-CREDIT 12-06: h9_r1 / h9_r2 spine cut classes measured on all 120 current-bind netlists (mkkind recompose proof rc 0 on each,
# spine_cut_class.py).  One form per class; lef_sha256 stays null until that class's representative spine has a routed export.  depth_differs is
# null: reset depth per sink was NOT compared (stage 2 needs the table).
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spine_forms_h9.json")) as _fh:
    SPINE_FORMS.update(json.load(_fh))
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


# TILES2-BFT 12-06: BFTILE forms of the families without a signed BFTILE (h9_r1, h9_r0_p1..p6).  Measured on the CURRENT strict bind (G2g 33aebeb712, kit-store snap 9e39e5ef): tools/s81_col/mkkind.py
# + bftile_cut.py cut of the BFTILE (13 hard cores + owned relays) of 11 sampled regions, recompose proof rc 0 with mutation rejection on each, then bftile_wrap.py emitted the kit form
# (proof rc 0 again).  cut_class = sha256 of the emitted tile text with instance / net names and numbers normalised; the census forms (REDESIGN-COL-H10 unique_blocks.tsv BF00 BF02 BF03
# BF04) are reproduced exactly: h9_r1 (BF00) 2 netlists, h9_r0_p1/p4/p5 (BF02) 4, h9_r0_p3/p6 (BF03) 3, h9_r0_p2 (BF04) 2.  The other pv of a cl group are ASSUMED equal (census statement).
BFTILE_CUT_FORMS = {
    "h9_r1": dict(cut_class="8e7b82be8f453ca16586734d9668911893c6195a0db00da5f6ba252b37dc8a84", census="BF00", prefixes=("col_h9_r1__",)),
    "h9_r0_a": dict(cut_class="c6403ac2cbd50f5d8132eea8301cfbf91514ec1804ad9b1d57ecd7057551317b", census="BF02", prefixes=("col_h9_r0_p1__", "col_h9_r0_p4__", "col_h9_r0_p5__")),
    "h9_r0_b": dict(cut_class="d1178ce6f6d634df94ebba1259019312971e68bd1cbfaeb3395d9c76de99f2fd", census="BF03", prefixes=("col_h9_r0_p3__", "col_h9_r0_p6__")),
    "h9_r0_c": dict(cut_class="60f0bdb9c8f02878a531bc808245f61b20559b2d03a17b06439504af21f15977", census="BF04", prefixes=("col_h9_r0_p2__",)),
}


def bftile_cut_contract(form):
    return hashlib.sha256(json.dumps({"tile": "ot_s81_bftile", "form": form, "cut_class": BFTILE_CUT_FORMS[form]["cut_class"]}, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def bftile_cut_form_of(type_name):
    """-> form name of a column type name measured into a BFTILE cut form, else None"""
    for form, f in BFTILE_CUT_FORMS.items():
        if type_name.startswith(f["prefixes"]): return form
    return None

