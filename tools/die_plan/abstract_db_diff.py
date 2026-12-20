#!/usr/bin/env python3
"""Compare a die's rectangular abstract to a fresh OpenROAD block export."""
import argparse
from collections import defaultdict
from decimal import Decimal, InvalidOperation
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import block_metal as BM

EXPORT = """
read_db $::env(DIFF_ODB)
set b [ord::get_db_block]
set die [$b getDieArea]
if {[$die xMin] != 0 || [$die yMin] != 0} {error "nonzero die origin"}
set wired 0
foreach net [$b getNets] {
    set wire [$net getWire]
    if {$wire ne "NULL" && [$wire length] > 0 && [$net getSigType] ni {POWER GROUND}} {
        set wired 1
        break
    }
}
if {!$wired} {error "no routed signal wire"}
write_abstract_lef -bloat_factor 0 $::env(DIFF_EXPORT)
"""


def nm(s):
    if not re.fullmatch(r"-?\d+(?:\.\d+)?", s):
        raise ValueError(f"invalid coordinate {s}")
    n = Decimal(s) * 1000
    if n != int(n):
        raise ValueError("off nm grid")
    return int(n)


def parse(path, name):
    pins = defaultdict(list)
    metal = defaultdict(list)
    names = set()
    size = layer = pin = None
    macro = obs = ended = False
    with path.open() as stream:
        for i, line in enumerate(stream, 1):
            fields = line.partition("#")[0].split()
            if not fields:
                continue
            key, *args = fields
            if key == "MACRO":
                if macro or args != [name]:
                    raise ValueError(f"expected a single MACRO {name}")
                macro = True
            elif not macro or ended:
                continue
            elif key == "SIZE" and len(args) == 4 and args[1::2] == ["BY", ";"] and not size:
                size = (nm(args[0]), nm(args[2]))
            elif key == "ORIGIN" and len(args) == 3 and args[-1] == ";":
                if any(map(nm, args[:2])):
                    raise ValueError("nonzero LEF origin")
            elif key == "PIN" and len(args) == 1 and not pin and not obs:
                pin, layer = args[0], None
                if pin in names:
                    raise ValueError("duplicate pin")
                names.add(pin)
            elif fields == ["OBS"] and not pin and not obs:
                obs, layer = True, None
            elif key == "LAYER" and len(args) >= 2 and args[-1] == ";" and (pin or obs):
                layer = args[0]
            elif key == "RECT" and layer and len(args) == 5 and args[-1] == ";":
                r = tuple(map(nm, args[:4]))
                if r[0] >= r[2] or r[1] >= r[3]:
                    raise ValueError(f"empty RECT at {path}:{i}")
                metal[layer].append(r)
                if pin:
                    pins[pin, layer].append(r)
            elif key == "END" and not args and (pin or obs):
                layer, obs = None, False
            elif key == "END" and pin and args == [pin]:
                pin, layer = None, None
            elif key == "END" and not pin and not obs and args == [name]:
                ended = True
            elif key not in {"CLASS", "FOREIGN", "SYMMETRY", "PORT", "DIRECTION", "USE",
                             "SHAPE", "ANTENNAGATEAREA", "ANTENNADIFFAREA", "ANTENNAMODEL",
                             "ANTENNAPARTIALMETALAREA", "ANTENNAPARTIALMETALSIDEAREA",
                             "ANTENNAPARTIALCUTAREA", "PROPERTY", "SITE"}:
                raise ValueError(f"unsupported LEF at {path}:{i}: {key}")
    if names != {key[0] for key in pins}:
        raise ValueError("pin without geometry")
    if not ended or not size or min(size) <= 0 or not pins:
        raise ValueError(f"incomplete LEF {path}")
    return size, pins, metal


def compare(actual, view):
    size, pins, metal = actual
    other, advertised, cover = view
    gaps = {}
    for layer, shapes in metal.items():
        if not re.fullmatch(r"M[1-9]\d*", layer):
            continue
        left = BM.subtract(shapes, cover.get(layer, []))
        if left:
            gaps[layer] = dict(fragments=len(left), examples_nm=left[:5])
    changes = []
    for pin in sorted(pins.keys() | advertised.keys()):
        missing = BM.subtract(pins.get(pin, []), advertised.get(pin, []))
        extra = BM.subtract(advertised.get(pin, []), pins.get(pin, []))
        if missing or extra:
            changes.append(dict(pin=pin[0], layer=pin[1], missing_nm=missing[:5], extra_nm=extra[:5]))
    layers = sorted(k for k in metal if re.fullmatch(r"M[1-9]\d*", k))
    if not layers:
        raise ValueError("no routing metal")
    return dict(status="DIFF" if size != other or changes or gaps else "MATCH",
                odb_size_nm=size, lef_size_nm=other, layers=layers, uncovered=gaps,
                pin_layer_changes=len(changes), examples=changes[:20])


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(4194304), b""):
            h.update(chunk)
    return h.hexdigest()


def run(a):
    if digest(a.odb) != a.sha256:
        raise ValueError("counted ODB digest mismatch")
    lef_hash = digest(a.lef)
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "export.tcl"
        script.write_text(EXPORT)
        exact = Path(tmp) / "exact.lef"
        env = dict(os.environ, DIFF_ODB=str(a.odb.resolve()), DIFF_EXPORT=str(exact))
        subprocess.run(["openroad", "-no_init", "-no_splash", "-exit", str(script)],
                       env=env, stdout=sys.stderr, check=True)
        result = compare(parse(exact, a.design), parse(a.lef, a.macro or a.design))
        if digest(a.odb) != a.sha256 or digest(a.lef) != lef_hash:
            raise ValueError("inputs changed during comparison")
        return dict(result, odb_sha256=a.sha256, lef_sha256=lef_hash, export_sha256=digest(exact),
                    design=a.design, macro=a.macro or a.design)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--odb", type=Path, required=True)
    p.add_argument("--sha256", required=True)
    p.add_argument("--design", required=True)
    p.add_argument("--macro")
    p.add_argument("--lef", type=Path, required=True)
    try:
        report = run(p.parse_args(argv))
    except (OSError, ValueError, InvalidOperation, subprocess.CalledProcessError) as e:
        print(json.dumps(dict(status="UNVERIFIED", error=str(e))))
        return 2
    print(json.dumps(report, sort_keys=True))
    return int(report["status"] != "MATCH")


if __name__ == "__main__":
    sys.exit(main())
