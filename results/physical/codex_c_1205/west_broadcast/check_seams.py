"""Match signal names and directions at every occupied pair of abutting port sites."""
import json
import re
import sys
from pathlib import Path


def face(source, side):
    manifest = json.loads(next(source.glob("pins*.json")).read_text())
    pins = [pin for pin in manifest["pins"] if pin["x"] == side]
    result = {(pin["layer"], pin["y"]): pin["name"] for pin in pins}
    assert len(result) == len(pins), source
    return result


def parse(name):
    bus, direction, bit = re.fullmatch(r"(.*)_([io])\[(\d+)\]", name).groups()
    if bus == "a_be1":
        bit = str(int(bit) + 16)
    return re.sub(r"a_be[01]$", "a_be", bus), bit, direction


def check(gen):
    source = ["kv3_hgcol_ea", "hgcol_o", "kv3_hgcol_ec", "hgcol_o"]
    seams = {}
    for i, label in enumerate(["A|B", "B|C", "C|D"]):
        left = face(gen / source[i], 319.68)
        right = face(gen / source[i+1], 0)
        assert left.keys() <= right.keys()
        extra = sorted(right[y] for y in right.keys() - left.keys())
        assert extra == (["rel_i", "strap_hid[0]", "strap_hid[1]"] if label == "B|C" else ["rel_i"])
        for site, name in left.items():
            pin = parse(name)
            facing = parse(right[site])
            assert pin[:2] == facing[:2] and pin[2] != facing[2], (label, site, name, right[site])
        seams[label] = dict(matching_port_sites=len(left), unmatched_west_face=extra)
    return seams


if __name__ == "__main__":
    print(json.dumps(check(Path(sys.argv[1])), indent=2))
