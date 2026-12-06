"""Redistribute two adjacent v2/v3 north seam bundles across the available tracks."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools/die_plan"))
import schema
import gen_phys

WINDOWS = {
    "L2393_0": ("o_vport_W_N_vo", [5382.72, 5503.68]),
    "L2289_0": ("o_vport_E_N_vo", [5505.84, 5635.44]),
}


def pins(plan, typ):
    return {(bus, bit): (layer, x, y, face)
            for bus, bit, layer, x, y, face in gen_phys.type_pins(plan, typ)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    base = json.loads(args.plan.read_bytes())
    before = schema.Plan(base, args.plan)
    by_type = {t: pins(before, t) for t in ("kv3_pv_v2", "kv3_pv_v3")}
    notes = []
    for port in base["ports"]:
        if port["id"] not in WINDOWS:
            continue
        bus, window = WINDOWS[port["id"]]
        assert port["src"] == {"part":"pv_S_2", "bus":bus}
        assert port["dst"]["part"] == "pv_S_3" and port["face"] == "N"
        assert port["width"] == 671 and port["layers"] == ["M5","M7"]
        notes.append([port["id"], port["window_um"], window])
        port["window_um"] = window
    assert len(notes) == 2
    after = schema.Plan(base, args.plan)
    receipt = {"windows_um":notes, "types":{}}
    moves = []
    for typ, orig in by_type.items():
        new = pins(after, typ)
        assert new.keys() == orig.keys()
        geom = {}
        for key, (ly, x, y, face) in new.items():
            geom.setdefault((ly,x,y),set()).add(key)
        changes = [(key,orig[key],r) for key,r in new.items() if r!=orig[key]]
        for key,old,r in changes:
            assert r[0] == old[0] and r[2:] == old[2:]
            assert len(geom[r[:3]]) == 1
            moves.append([typ,key[0],key[1],r[0],old[1],r[1]])
        assert len(changes) >= 1330
        receipt["types"][typ] = {"changed_pins":len(changes),"max_dx_um":round(max(abs(r[1]-o[1]) for _,o,r in changes),4)}
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/"plan.json").write_text(json.dumps(base,separators=(",",":")))
    (args.output/"moves.json").write_text(json.dumps(moves))
    (args.output/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    print(receipt)


if __name__ == "__main__":
    main()
