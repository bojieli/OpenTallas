"""KV-STREET pv re-seat targets: join centred in its band, the pair column at the outline edge moved 21.6 um inward, an outward-facing
pair core mirrored; nothing re-shaped."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvreseat as R  # noqa: E402


def _core(inst, mod, x, y, w, h, orient="R0"):
    return dict(inst=inst, module=mod, origin_um=[x, y], outline_um=[w, h], orient=orient)


def test_targets():
    t = dict(outline_um=[1080.0, 1520.64], hard_cores=[
        _core("a0", "kv3_pv_pair", 14.736, 43.2, 380.16, 190.08, "R180"), _core("a1", "kv3_pv_pair", 14.736, 336.96, 380.16, 190.08, "R180"),
        _core("a2", "kv3_pv_pair", 14.736, 803.52, 380.16, 190.08, "R180"), _core("a3", "kv3_pv_pair", 14.736, 1097.28, 380.16, 190.08, "MY"),
        _core("j", "ot_qwen_tp8_pv_join_t", 103.68, 604.8, 172.8, 172.8, "MX"),
        _core("ring", "kv_cland_w288", 400.0, 112.32, 50.544, 50.976)])
    move, flip = R.targets(t)
    assert move["j"] == [103.68, 578.88]
    assert all(move[f"a{i}"] == [36.336, t["hard_cores"][i]["origin_um"][1]] for i in range(4))
    assert flip == {"a2": "MX"}                      # R180 above the join faces up, away from it
    assert move["ring"] == [421.6, 112.32]           # covered by the moved column: same dx
