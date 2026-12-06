import json
from pathlib import Path

NETS = "net255867 net255888 net255849 net458863 net458859 net458866".split()

def signal_lengths(path):
    lengths = {}
    current = None
    with path.open() as stream:
        for line in stream:
            line = line.strip()
            if line == ")":
                current = None
            elif line in NETS:
                if line in lengths:
                    raise ValueError(f"Repeated signal net {line}")
                current = line
                lengths[line] = {}
            elif current and line != "(":
                x, y, lay, xx, yy, end_layer = line.split()
                if lay == end_layer:
                    length = abs(int(x)-int(xx)) + abs(int(y)-int(yy))
                    if length:
                        lengths[current][lay] = lengths[current].get(lay,0) + length
    if set(lengths) != set(NETS):
        raise ValueError(f"Incomplete named routing: {lengths}")
    for n, layers in lengths.items():
        if not any(layers.get(l,0)>0 for l in ("M6","M7","M8")):
            raise ValueError(f"{n} has no measurable route on its assigned layers: {layers}")
    return lengths

if __name__ == "__main__":
    import sys
    print(json.dumps(signal_lengths(Path(sys.argv[1])),sort_keys=True,indent=2))
