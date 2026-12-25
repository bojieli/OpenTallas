import hashlib
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eco_die_bays as eco
from test_eol_ripset import route_fragment

HEADER = "x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind\n"
CLOCK = "24.300\t38.880\t27.540\t39.690\tM11\tclock\n"
RELAY = "33.001\t20.045\t34.815\t20.225\tM2\trelay\n"


def prepare(tmp_path, text, top="M11", sha=None):
    path = tmp_path / "die_bays.tsv"
    path.write_text(text)
    return eco.reservations(path, sha or hashlib.sha256(text.encode()).hexdigest(), top)


@pytest.mark.parametrize("level", [9, 10, 11])
def test_bays(tmp_path, level):
    top = f"M{level}"
    layers = prepare(tmp_path, HEADER + CLOCK.replace("M11", top) + RELAY, top)
    assert set(layers) == set(range(1, level + 1))
    assert layers[1] == layers[2] == [(24300, 38925, 27540, 39105), (24300, 39195, 27540, 39375),
                                     (24300, 39465, 27540, 39645), (33001, 20045, 34815, 20225)]
    for layer in range(3, level + 1):
        assert layers[layer] == [(24300, 38880, 27540, 39690)]
    directory = tmp_path / "blocks"
    eco.emit(layers, directory)
    with pytest.raises(FileExistsError):
        eco.emit(layers, directory)
    r = route_fragment(tmp_path, f"set ::env(OT_HEI_BLOCK_DIR) {{{directory}}}\n")
    assert r.returncode == 0, r.stderr
    assert f"obstructions base 3 written 3 temporary {level+6}" in r.stdout
    for layer, rects in layers.items():
        for rect in rects:
            assert f"M{layer} " + " ".join(map(str, rect)) in r.stdout


@pytest.mark.parametrize("row", ["", CLOCK.replace("M11", "M9"), CLOCK.replace("clock", "die_clock"),
                                  CLOCK.replace("27.540", "27.541"), RELAY.replace("M2", "M1"),
                                  RELAY.replace("33.001", "NaN"), RELAY.replace("33.001", "33.0001"),
                                  RELAY.replace("33.001", "34.815")])
def test_bad_row(tmp_path, row):
    with pytest.raises(ValueError):
        prepare(tmp_path, HEADER + row)


def test_digest_and_header(tmp_path):
    with pytest.raises(ValueError, match="digest"):
        prepare(tmp_path, HEADER + CLOCK, sha="0" * 64)
    with pytest.raises(ValueError, match="header"):
        prepare(tmp_path, CLOCK)


def test_checkpoint():
    box = (1, 2, 3, 4)
    orig = "top", [("M1", 1, *box)], [(2, *box)]
    expected = {1: [box], 2: [box]}
    additions = [("M1", 2, *box), ("M2", 3, *box), ("M8", 4, *box)]
    eco.verify_checkpoint(orig, ("top", orig[1] + additions, orig[2]), expected)
    for rows in (orig[1] + additions[1:], orig[1] + additions[:1], additions):
        with pytest.raises(ValueError):
            eco.verify_checkpoint(orig, ("top", rows, orig[2]), expected)
    with pytest.raises(ValueError):
        eco.verify_checkpoint(orig, ("top", orig[1] + additions, []), expected)


@pytest.mark.parametrize("separator", ["\v", "\f", "\x1c", "\x1d", "\x1e", "\r", "\x00", "\x7f"])
def test_only_canonical_separators(tmp_path, separator):
    with pytest.raises(ValueError, match="control"):
        prepare(tmp_path, HEADER + CLOCK.rstrip("\n") + separator + RELAY)


def test_crlf(tmp_path):
    text = HEADER + CLOCK + RELAY
    assert prepare(tmp_path, text.replace("\n", "\r\n")) == prepare(tmp_path, text)
