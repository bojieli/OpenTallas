"""leaf_fixseat: seats on a macro halo move off it; seats on the comb's own lattice with the comb's halo / pitch do not move."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_fixseat as F  # noqa: E402


def _type(sites, halo_core=True):
    return {"outline_um": [300.0, 300.0],
            "hard_cores": [{"inst": "core", "origin_um": [100.0, 100.0], "outline_um": [50.0, 50.0]}] if halo_core else [],
            "clock": {"soft_reg_banks": [{"id": "b0", "bit_sites_um": [list(p) for p in sites]}]}}


def test_seat_inside_core_halo_is_moved_out():
    t = _type([[152.0, 120.0], [200.0, 200.0]])        # first seat 2 um beside the core: inside the 10 um halo
    n, far, _, _ = F.fix_seats(t, None, 10.0)
    assert n == 1 and far > 0
    x, y = t["clock"]["soft_reg_banks"][0]["bit_sites_um"][0]
    assert not (x < 150 + 10 and x + F.SW > 100 - 10 and y < 150 + 10 and y + F.SH > 100 - 10)


def test_comb_halo_and_pitch_leave_comb_seats_alone():
    """seats 8 um off a core on a 2.16 x 0.81 lattice: fine for a 6.48 um halo, flagged by the default 10 um halo / 1.08 lattice"""
    sites = [[round(158.0 + 2.16 * i, 3), round(0.81 * j + 100.0, 3)] for i in range(3) for j in range(3)]
    t1 = _type(sites)
    n1, _, _, _ = F.fix_seats(t1, None, 6.48, 2.16, 0.81)
    t2 = _type(sites)
    n2, _, _, _ = F.fix_seats(t2, None, 10.0, 2.16, 1.08)
    assert n1 == 0 and n2 > 0


def test_two_seats_on_one_slot_move_one():
    t = _type([[200.0, 200.0], [200.0, 200.0]], halo_core=False)
    n, _, _, _ = F.fix_seats(t, None, 10.0)
    assert n == 1
    pts = {tuple(p) for p in t["clock"]["soft_reg_banks"][0]["bit_sites_um"]}
    assert len(pts) == 2
