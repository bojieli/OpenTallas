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

if __name__ == "__main__":
    if sys.argv[1] == "contract":
        t, f = sys.argv[2], sys.argv[3]
        print(contract_of(t, f, FORMS[t][f]))
    else:
        print(hashlib.sha256(open(sys.argv[3], "rb").read()).hexdigest())
