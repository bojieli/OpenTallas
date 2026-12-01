"""C-RESERVE-SITE-ORIGIN (HEAD-TILE-R5 11-29): a physical-DME tree stores lower-left cell origins."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_cutout as AC
import die_trial as D


def test_tree_states_its_origin_convention(tmp_path):
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text(json.dumps({"meta": {"physical_dme": {"schema": "opentallas.physical_clock_homes.v1"}}, "sites": {}}))
    b.write_text(json.dumps({"meta": {}, "sites": {}}))
    assert AC.tree_native_origins(a) is True
    assert AC.tree_native_origins(b) is False


class P:
    parts = {"u": {"type": "t"}}
    types = {"t": {"outline_um": [100.0, 100.0]}}

    def rect(self, n):
        return (0.0, 0.0, 100.0, 100.0)

    def to_type(self, n, xy):
        return xy


def test_native_window_covers_the_whole_body():
    body = (10.8, 10.8, 10.8 + 1.62, 10.8 + 0.27)          # placed cell, origin = lower-left
    sites = [((10.8, 10.8), "s", (1.62, 0.27))]
    cover = lambda w: w[0] <= body[0] + 1e-6 and w[1] <= body[1] + 1e-6 and w[2] >= body[2] - 1e-6 and w[3] >= body[3] - 1e-6
    native, _ = D.island_windows(P(), sites, snap=0.0, margin=0.0, native_origins=True)
    centre, _ = D.island_windows(P(), sites, snap=0.0, margin=0.0)
    assert any(cover(w) for w in native["t"])
    assert not any(cover(w) for w in centre["t"])
