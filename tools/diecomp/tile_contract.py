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
    "ot_s81_spine_h10r2": {
        "h10_r2_n": dict(
            cut_class="8010a3a9df5048b9de5a5e690336bf42e2503ea92f74fe055d8101f3c2ed0929",
            members=("col_h10_r2__t1__cl1f5d6c2a__pv0c1de895", "col_h10_r2__t1__cl1f5d6c2a__pv16277ca6", "col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0",
                     "col_h10_r2__t1__cl1f5d6c2a__pvcd889288", "col_h10_r2__t1__cl1f5d6c2a__pvf1512c16", "col_h10_r2__t1__cl99efd374__pv9ae398c2"),
            # COORD 12-06: 'equal except the reset relay tree' is accepted for STAGE 1 (routed / DRC / shorts / powered); every inherited record
            # carries the label and its measured reset difference.  A reset-depth table is required before any stage-2 TIMING claim.
            # reset_relays = ot_dp_rrelay instances in the type's own spine cut; depth_differs = reset sinks + reset output ports (18 in all,
            # depth 11 at the deepest) whose relay depth differs from the built spine (the reference cut).
            reference="col_h10_r2__t1__cl99efd374__pv9ae398c2",
            reset={"col_h10_r2__t1__cl99efd374__pv9ae398c2": dict(reset_relays=414, depth_differs=0, netlist_identical=True),
                   "col_h10_r2__t1__cl1f5d6c2a__pv16277ca6": dict(reset_relays=414, depth_differs=0, netlist_identical=True),
                   "col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0": dict(reset_relays=414, depth_differs=0, netlist_identical=False),
                   "col_h10_r2__t1__cl1f5d6c2a__pv0c1de895": dict(reset_relays=403, depth_differs=0, netlist_identical=False),
                   "col_h10_r2__t1__cl1f5d6c2a__pvcd889288": dict(reset_relays=400, depth_differs=0, netlist_identical=False),
                   "col_h10_r2__t1__cl1f5d6c2a__pvf1512c16": dict(reset_relays=400, depth_differs=0, netlist_identical=False)}),
    }
}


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
        if type_name == f["reference"]: return "built spine (reference cut)", r
        return ("inherited spine, netlist identical" if r["netlist_identical"] else "inherited spine, reset relay tree differs"), r
    return None, None


if __name__ == "__main__":
    if sys.argv[1] == "contract":
        t, f = sys.argv[2], sys.argv[3]
        print(spine_contract_of(t, f, SPINE_FORMS[t][f]["cut_class"]) if t in SPINE_FORMS else contract_of(t, f, FORMS[t][f]))
    else:
        print(hashlib.sha256(open(sys.argv[3], "rb").read()).hexdigest())
