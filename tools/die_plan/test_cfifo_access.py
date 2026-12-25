import hashlib
import os
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cfifo_access as f


def test_wrong_build(tmp_path):
    old, gds, dest = [tmp_path / n for n in ("old.lef", "wrong.gds", "overlay")]
    old.write_bytes(b"unknown")
    gds.write_bytes(b"unknown")
    with pytest.raises(ValueError, match="old.lef"):
        f.stage(old, gds, dest)
    assert not dest.exists()


def test_bridge_required():
    k = pytest.importorskip("klayout.db")
    layout = k.Layout()
    cell = layout.create_cell("probe")
    upper = k.Box(240, 0, 336, 96)
    lower = k.Box(0, 0, 96, 96)
    for r in (upper, lower):
        cell.shapes(layout.layer(50, 0)).insert(r)
    cell.shapes(layout.layer(40, 0)).insert(k.Box(0, 0, 336, 96))
    pieces = {50: k.Region([upper, lower])}
    cuts = cell.shapes(layout.layer(45, 0))
    cuts.insert(lower)
    assert not f.connected(layout, pieces)
    cuts.insert(upper)
    assert f.connected(layout, pieces)


def test_pilot(tmp_path):
    if not os.getenv("OT_CFIFO_PILOT"):
        pytest.skip("set OT_CFIFO_PILOT to the staged LEF and window directory")
    p = Path(os.environ["OT_CFIFO_PILOT"])
    old, gds = p / (f.MASTER + ".lef"), p / "macros_only_42.gds"
    bad = tmp_path / "other.gds"
    bad.write_bytes(b"stale")
    with pytest.raises(ValueError, match="other.gds"):
        f.stage(old, bad, tmp_path / "rejected")
    assert not (tmp_path / "rejected").exists()
    path = f.stage(old, gds, tmp_path / "new")
    assert hashlib.sha256(path.read_bytes()).hexdigest() == f.EXPECTED
    assert f.pins(path.read_text())[f.TARGET].count(" RECT ") == 1
    with pytest.raises(ValueError):
        f.stage(path, gds, tmp_path / "duplicate")
