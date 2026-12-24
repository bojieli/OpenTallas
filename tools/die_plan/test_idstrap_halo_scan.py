import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import idstrap_halo_scan as H  # noqa: E402
import test_strap_pin_track as TP  # noqa: E402


def test_scan_separates_in_core_from_halo_only():
    P, tn = TP._core_plan([[10.0, 53.0], [20.0, 47.0], [30.0, 95.0]], 50.0, halo=None)
    assert H.scan(P, tn) == (3, 1, 1)           # 47 inside the core, 53 inside the 8.64 halo only, 95 clear


def test_scan_of_a_type_without_sites():
    P, tn = TP._core_plan([], 50.0)
    assert H.scan(P, tn)[0] == 0
