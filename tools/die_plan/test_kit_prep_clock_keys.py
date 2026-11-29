import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_topology as KT  # noqa: E402


def _raw(clock):
    return {"reset": {"r": 1}, "partition_types": {"t": {"reset": {"x": 1}, "hard": [], "clock": clock}}}


def test_kit_prep_only_clock_keys_do_not_change_the_bind_context():
    base = KT.selected_reset_context(_raw({"tap_landing_seam": True}), "t")
    for k in ("soft_reg_banks", "tap_landing_seam_before_reset", "tap_relay_cohort"):
        assert KT.selected_reset_context(_raw({"tap_landing_seam": True, k: True}), "t") == base, k


def test_a_binder_clock_key_still_changes_the_bind_context():
    base = KT.selected_reset_context(_raw({"tap_landing_seam": True}), "t")
    assert KT.selected_reset_context(_raw({"tap_landing_seam": False}), "t") != base


def test_prep_keys_are_not_read_by_the_binder():
    here = Path(__file__).resolve().parent
    for f in sorted(here.glob("bind*.py")):
        txt = f.read_text()
        for k in ("tap_landing_seam_before_reset", "tap_relay_cohort"):
            assert k not in txt, (f.name, k)
