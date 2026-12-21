"""Signed CFG7 cut overlay unit tests and optional original-pair replay."""
import hashlib
import json
import os
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cfg7_cut_view as cfg


def test_no_mixed_donor(tmp_path, monkeypatch):
    old, gds, out = (tmp_path / f for f in ("old.lef", "child.gds", "out"))
    old.write_bytes(b"unrelated overlay")
    gds.write_bytes(b"unrelated layout")
    with pytest.raises(ValueError, match="child.gds"):
        cfg.stage(old, gds, out)
    monkeypatch.setattr(cfg, "GDS", hashlib.sha256(gds.read_bytes()).hexdigest())
    with pytest.raises(ValueError, match="old.lef"):
        cfg.stage(old, gds, out)
    assert not out.exists()


def test_v4_exact_grid():
    k = pytest.importorskip("klayout.db")
    layout = k.Layout()
    layout.dbu = .00025
    top = layout.create_cell(cfg.MASTER)
    with pytest.raises(ValueError, match="V4 layer"):
        cfg.v4_cuts(layout)
    layer = layout.layer(45, 0)
    sub = layout.create_cell("via")
    sub.shapes(layer).insert(k.Box(0, 0, 96, 96))
    top.insert(k.CellInstArray(sub.cell_index(), k.Trans(576, 167808)))
    assert json.loads(cfg.v4_cuts(layout)) == {"V4": [[144, 41952, 168, 41976]]}
    top.shapes(layer).insert(k.Box(1, 1, 97, 97))
    with pytest.raises(ValueError, match="off-nm"):
        cfg.v4_cuts(layout)


def test_original_pair(tmp_path):
    if not os.getenv("OT_CFG7_ORIGINAL_DIR"):
        pytest.skip("supply the original COREGDS pair for native replay")
    root = Path(os.environ["OT_CFG7_ORIGINAL_DIR"])
    previous, gds = (root / (cfg.MASTER + ext) for ext in (".lef", ".gds"))
    dest = tmp_path / "dest"
    view = cfg.stage(previous, gds, dest)
    assert hashlib.sha256(view.read_bytes()).hexdigest() == cfg.VIEW
    assert view.read_bytes().split(b"  OBS")[0] == previous.read_bytes().split(b"  OBS")[0]
    from abstract_exact import existing_cut_obs

    cuts = existing_cut_obs(view.read_text().splitlines())["V4"]
    assert len(cuts) == 110
    for x, y in ((144, 41952), (4608, 51696), (5472, 51696)):
        assert (x, y, x + 24, y + 24) in cuts
    with pytest.raises(ValueError):
        cfg.stage(view, gds, tmp_path / "mixed")
    with pytest.raises(FileExistsError):
        cfg.stage(previous, gds, dest)
