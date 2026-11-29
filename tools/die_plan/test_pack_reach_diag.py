"""PACK-REACH-DIAG 11-29: the post-pack reach check names every broken leg instead of stopping at the first one."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def test_pack_reach_check_collects_every_broken_leg_before_raising():
    s = (HERE / "die_trial.py").read_text()
    a = s.index("pack_broken = []")
    b = s.index("pack_broken.append((round(hop, 1), i,")
    c = s.index("if pack_broken:")
    d = s.index('raise ValueError("body home allocation broke physical clock reach; re-plan before build: %d legs over %g um, "')
    assert a < b < c < d
    # the raise runs after the per-node loop (every leg measured), not inside it
    loop = s[b:c]
    assert 'nd["detour_um"] = round(' in loop
    assert s.count("body home allocation broke physical clock reach") == 1
