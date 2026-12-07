import argparse
import re
from decimal import Decimal
from pathlib import Path


def guard(base: Path, candidate: Path) -> list[str]:
    pattern = re.compile(r"(?ms)^\s+OBS\s*\n(.*?)^\s+END\s*\n")
    before = base.read_text()
    after = candidate.read_text()
    old_obs = pattern.search(before)
    new_obs = pattern.search(after)
    if not old_obs or not new_obs:
        raise ValueError("Both LEFs need an OBS section")
    if before[old_obs.end():] != after[new_obs.end():]:
        raise ValueError("Macro suffix changed")

    def pin_records(text: str) -> tuple[list[str], dict[tuple[int, str], set[tuple[Decimal, ...]]]]:
        declarations = []
        shapes = {}
        group = 0
        layer = ""
        for line in text.splitlines():
            parts = line.split()
            if len(parts) == 6 and parts[0] == "RECT" and parts[-1] == ";":
                shapes.setdefault((group, layer), set()).add(tuple(map(Decimal, parts[1:5])))
                continue
            declarations.append(line)
            if parts and parts[0] == "PORT":
                group += 1
            if parts and parts[0] == "LAYER":
                layer = parts[1]
        return declarations, shapes

    old_text, old_pins = pin_records(before[:old_obs.start()])
    new_text, new_pins = pin_records(after[:new_obs.start()])
    if old_text != new_text or old_pins.keys() != new_pins.keys():
        raise ValueError("MACRO/PIN/PORT metadata changed")
    extra_metal = {}
    for key, originals in old_pins.items():
        revised = new_pins[key]
        if not originals <= revised:
            raise ValueError(f"Original PIN rectangles changed in {key}")
        for rect in revised - originals:
            # Treat extensions of the signed terminal shape as obstructions
            # while retaining the original DB's exact terminal rectangles.
            rectangles = [rect]
            for a, b, c, d in originals:
                remaining = []
                for x0, y0, x1, y1 in rectangles:
                    ux, uy, vx, vy = max(x0, a), max(y0, b), min(x1, c), min(y1, d)
                    if ux >= vx or uy >= vy:
                        remaining.append((x0, y0, x1, y1))
                        continue
                    parts = [(x0, y0, ux, y1), (vx, y0, x1, y1),
                             (ux, y0, vx, uy), (ux, vy, vx, y1)]
                    remaining.extend((x, y, u, v) for x, y, u, v in parts if x < u and y < v)
                rectangles = remaining
            if rectangles:
                extra_metal.setdefault(key[1], set()).update(rectangles)

    def layers(section: str) -> dict[str, list[tuple[int, ...]]]:
        result = {}
        for line in section.splitlines():
            parts = line.split()
            if not parts:
                continue
            if parts[0] == "LAYER":
                layer = parts[1]
                result[layer] = []
            elif len(parts) == 6 and parts[0] == "RECT" and parts[-1] == ";":
                scaled = tuple(Decimal(value) * 1000 for value in parts[1:5])
                if any(value != int(value) for value in scaled):
                    raise ValueError(f"Non-integral DBU in {line}")
                result[layer].append(tuple(map(int, scaled)))
            else:
                raise ValueError(f"Unsupported OBS syntax {line}")
        return result

    old = layers(old_obs.group(1))
    new = layers(new_obs.group(1))
    name = re.search(r"(?m)^MACRO\s+(\S+)", before)[1]
    if old.keys() != new.keys():
        raise ValueError("OBS layer set changed")
    changed = []
    for layer, old_rects in old.items():
        if old_rects == new[layer]:
            continue
        if layer not in {"M4", "M5", "M6"} or len(old_rects) != 1 or len(new[layer]) <= 1:
            raise ValueError(f"Unexpected obstruction change {layer}")
        extensions = [tuple(int(v * 1000) for v in box) for box in sorted(extra_metal.pop(layer, set()))]
        changed.extend(f"{name}\t{layer}\t" + "\t".join(map(str, coords)) for coords in new[layer] + extensions)
    if extra_metal:
        raise ValueError(f"PIN extensions on unchanged OBS layers: {sorted(extra_metal)}")
    if not changed:
        raise ValueError("No blanket obstruction re-cut")
    return changed


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="+", type=Path)
    options = parser.parse_args()
    if len(options.pairs) % 2:
        parser.error("Supply base/candidate pairs")
    for base, candidate in zip(options.pairs[::2], options.pairs[1::2]):
        print("\n".join(guard(base, candidate)))
