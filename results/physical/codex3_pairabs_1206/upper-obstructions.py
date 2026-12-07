"""Read upper geometry from real routed hg children and audit signal layers."""
import re
from decimal import Decimal
from pathlib import Path

UPPER = ("M6", "M7", "M8")
ROUTE = re.compile(r"(?:\+\s+(?:ROUTED|FIXED|COVER|SHIELD)|\bNEW)\s+(M\d+)\b")
RECT = re.compile(r"^RECT\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s*;")


def audit_signal_layers(def_path: Path) -> dict[str, int]:
    layers = {}
    in_nets = False
    found = False
    with def_path.open() as stream:
        for line in stream:
            if line.startswith("NETS "):
                in_nets = found = True
            elif line.startswith("END NETS"):
                break
            if in_nets:
                for layer in ROUTE.findall(line):
                    layers[layer] = layers.get(layer, 0) + 1
    if not found or not layers:
        raise ValueError(f"{def_path} contains no routed NETS")
    if any(int(layer[1:]) > 5 for layer in layers):
        raise ValueError(f"{def_path} has ordinary route metal above M5: {layers}")
    return layers


def upper_shapes(path: Path):
    name = ""
    size = ()
    layer = None
    in_obs = False
    boxes = {layer: [] for layer in UPPER}
    with path.open() as stream:
        for line in stream:
            text = line.strip()
            if text.startswith("MACRO "):
                if name:
                    raise ValueError(f"Multiple macros in {path}")
                name = text.split()[1]
            elif text.startswith("SIZE "):
                size = tuple(map(Decimal, text.rstrip(";").split()[1::2]))
            elif text == "OBS":
                in_obs = True
            elif text == "END":
                in_obs = False
                layer = None
            elif in_obs and text.startswith("LAYER "):
                layer = text.split()[1]
            elif in_obs and layer in UPPER:
                shape = RECT.match(text)
                if not shape:
                    if text:
                        raise ValueError(f"Unsupported upper OBS syntax: {text}")
                    continue
                nm = tuple(Decimal(value) * 1000 for value in shape.groups())
                if any(value != int(value) for value in nm):
                    raise ValueError(f"Fractional DBU in {path}: {text}")
                boxes[layer].append(tuple(map(int, nm)))
    if not name or len(size) != 2:
        raise ValueError(f"Unknown macro ABI in {path}")
    return name, size, boxes


if __name__ == "__main__":
    for number in (0, 1, 2, 5, 6):
        name = f"kv3_head_eighth_e{number}"
        out = Path("hg-reharden" if not number else f"hg-reharden-e{number}")
        resumed = out.with_name(f"{out.name}-resume")
        retry = out.with_name(f"{out.name}-retry")
        if (retry / "5_2_route.odb").exists():
            out = retry
        elif (resumed / "5_2_route.odb").exists():
            out = resumed
        audit_signal_layers(out / "5_2_route.def")
        original = Path(f"input/{name}.lef")
        new_lef = out / ("e0.reharden.exact.lef" if not number else f"{name}.reharden.exact.lef")
        base_name, base_size, _ = upper_shapes(original)
        new_name, new_size, shapes = upper_shapes(new_lef)
        if (base_name, base_size) != (new_name, new_size):
            raise ValueError(f"MACRO or SIZE mismatch between {original} and {new_lef}")
        for layer, boxes in shapes.items():
            print(name, layer, "RESET", sep="\t")
            for box in boxes:
                print(name, layer, *box, sep="\t")
