"""Check the saved R/H seam against requested sites and the hl1 register arcs."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

from rs0_translation import collect

PORT = re.compile(r"[io]_rs0_p\[(\d+)\]")
MOVE = re.compile(r"move_bit \{([^}]+)\} \{[^}]+\} (\w+) (\S+) (\S+) (\S+)")


def pins(path):
    result = {}
    with path.open() as stream:
        for line in stream:
            if not line.startswith("P\t"):
                continue
            _, _, name, _, _, layer, x, y = line.split()
            match = PORT.fullmatch(name)
            if match:
                result[int(match[1])] = (layer, float(x), float(y))
    return result


def summarize(arcs):
    lengths = [dx + abs(dy) for dx, dy, *_ in arcs]
    return dict(arcs=len(arcs), max_um=round(max(lengths), 3),
                over_405=sum(v > 405.000001 for v in lengths),
                over_580=sum(v > 580.000001 for v in lengths))


def verify(root):
    results = {}
    seam = {}
    for side, suffix, group in (("R", "1204213520", "u_bin_i_rs0_p"),
                                ("H", "1204213514", "u_bout_o_rs0_p")):
        original = root / side / "before.tsv"
        saved = root / side / "seated.tsv"
        old, new = pins(original), pins(saved)
        assert old.keys() == new.keys() == set(range(124))
        expected = old.copy()
        moves = (root / side / "moves.tcl").read_text().splitlines()
        for line in moves:
            name, layer, x, y, _ = MOVE.fullmatch(line).groups()
            bit = int(PORT.fullmatch(name)[1])
            expected[bit] = (layer, float(x), float(y))
        if expected != new:
            raise ValueError(f"{side} physical pin site differs from requested site")
        seam[side] = {bit: (layer, y) for bit, (layer, _, y) in new.items()}
        before, after = (collect(path, group, side) for path in (original, saved))
        if Counter(a[3:] for a in before) != Counter(a[3:] for a in after):
            raise ValueError(f"{side} boundary register endpoints changed")
        results[side] = dict(pins=len(new), moved=len(moves), before=summarize(before),
                             after=summarize(after), saved_sha256=hashlib.sha256(saved.read_bytes()).hexdigest())
    if seam["R"] != seam["H"]:
        raise ValueError("R/H face pin layer or Y mismatch")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    print(json.dumps(verify(parser.parse_args().root), indent=2))
