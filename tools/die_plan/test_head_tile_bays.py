"""The reviewed location changes are indexed in the original HEAD spot order."""
import hashlib
from pathlib import Path

import pytest

import head_tile_bays as bays

SOURCE = Path(__file__).with_name("die_spots") / "s81_head/hd_tile.tsv"


def sites(data):
    return list(map(bays.rect, data.decode().splitlines()[1:]))


def test_real_six_tap_geometry():
    original = SOURCE.read_bytes()
    result = bays.replay(original, bays.obstacles(b""))
    old, new = sites(original), sites(result)
    assert len(set(new)) == len(old) == 3756
    distances = [abs(a-x) + abs(b-y) for (a, b, *_), (x, y, *_) in zip(old, new)]
    assert sum(bool(d) for d in distances) == 643
    assert max(distances) == 6426
    assert all((r[1] - s[1]) % 540 == 0 for r, s in zip(old, new))
    assert new[24] == (362232, 7560, 363852, 7830)
    assert len(bays.GENERIC.read_text().splitlines()[1:]) == 82
    with pytest.raises(ValueError, match="die_spots.tsv"):
        bays.replay(result, [])


@pytest.mark.parametrize("problem", ["grid", "bounds", "parity", "spacing", "obstruction"])
def test_geometry_rejects(problem):
    original = sites(SOURCE.read_bytes())
    moved = sites(bays.replay(SOURCE.read_bytes(), []))
    a, b, c, d = moved[0]
    moved[0] = {
        "grid": (a+1, b, c+1, d),
        "bounds": (0, b, 1620, d),
        "parity": (a, b+270, c, d+270),
        "spacing": (a+54, b, c+54, d),
        "obstruction": (a, b, c, d),
    }[problem]
    if problem == "spacing":
        # First two sites lie on different rows. Duplicate a same-parity site.
        moved[0] = moved[2]
    with pytest.raises(ValueError, match=problem):
        bays.validate(original, moved, [(c-1, b, c, d)] if problem == "obstruction" else [])


@pytest.mark.parametrize("drift", ["duplicate index", "permutation", "live"])
def test_order_and_live_identity(monkeypatch, tmp_path, drift):
    delta = tmp_path / "delta.tsv"
    if drift == "live":
        delta.write_bytes(bays.GENERIC.read_bytes().replace(b"\tM9\t", b"\tM8\t", 1))
        monkeypatch.setattr(bays, "GENERIC", delta)
    else:
        data = bays.MOVES.read_text().splitlines()
        if drift == "duplicate index":
            data[2] = data[1]
        else:
            # Swap two same-parity locations while keeping valid site geometry.
            data[1], data[2] = "24\t337284\t16200", "26\t362232\t7560"
        delta.write_text("\n".join(data) + "\n")
        monkeypatch.setattr(bays, "MOVES", delta)
    with pytest.raises(ValueError, match="site index|candidate sites|post-PDN"):
        bays.replay(SOURCE.read_bytes(), [])


def make_kit(root, monkeypatch):
    kit = root / "hd_tile"
    (kit / "rtl").mkdir(parents=True)
    (root / "_rtl").mkdir()
    for path, key in [("run_kit.sh", "RUNNER"), ("orfs_image", "IMAGE")]:
        data = b"#!/bin/bash\nexit 0\n"
        (root / path).write_bytes(data)
        monkeypatch.setattr(bays, key, hashlib.sha256(data).hexdigest())
    for name in bays.REVIEWED:
        target = kit / name
        target.parent.mkdir(exist_ok=True)
        data = SOURCE.read_bytes() if name == "die_spots.tsv" else name.encode()
        target.write_bytes(data)
        monkeypatch.setitem(bays.REVIEWED, name, hashlib.sha256(data).hexdigest())
    (kit / "preflight.json").write_text("old")
    return kit


def test_private_copy(tmp_path, monkeypatch):
    root, out = tmp_path / "original", tmp_path / "trial"
    kit = make_kit(root, monkeypatch)
    bays.stage(root, out)
    dest = out / "hd_tile"
    assert (dest / "DO_NOT_COUNT").exists() and (dest / ".no_stage2").exists()
    assert not (dest / "preflight.json").exists()
    assert (kit / "die_spots.tsv").read_bytes() == SOURCE.read_bytes()
    assert hashlib.sha256((dest / "die_spots.tsv").read_bytes()).hexdigest() == bays.TRIAL
    assert "export OT_AUTO_EXPORT=0 OT_STAGE2_CLOSE=0" in (out / "run_kit.sh").read_text()
    assert "export" not in (root / "run_kit.sh").read_text()
    with pytest.raises(FileExistsError):
        bays.stage(root, out)
    with pytest.raises(ValueError, match="inside source"):
        bays.stage(root, kit / "dest")


@pytest.mark.parametrize("bad", ["io.tcl", "macro_place.tcl", "config.mk", "die_spots.tsv",
                                  "die_bays.tcl", "stack13.lef", "run", "symlink"])
def test_stale_input(tmp_path, monkeypatch, bad):
    root, out = tmp_path / "original", tmp_path / "trial"
    kit = make_kit(root, monkeypatch)
    if bad == "symlink":
        (kit / bad).symlink_to(SOURCE)
    else:
        (kit / bad).write_text("changed")
    with pytest.raises(ValueError):
        bays.stage(root, out)
    assert not out.exists()
