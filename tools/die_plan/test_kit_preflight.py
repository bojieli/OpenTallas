"""DIE-QC2 12-22 kit_preflight: all failures at once; a hard partition without reset tree is not a failure."""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_preflight as KP  # noqa: E402


def _P():
    ent = lambda: dict(hard_cores=[dict(clock_entry_access=dict(pin="clk"))])
    return SimpleNamespace(types={"a": ent(), "b": ent(), "c": dict(hard_cores=[]), "h": dict(hard_cores=[])})


def _boom(msg):
    def f(*a):
        raise ValueError(msg)
    return f


def test_every_entry_type_is_tried_and_all_failures_are_listed():
    seen = []

    def cpp(P, tn):
        seen.append(tn)
        raise ValueError("entry footprint differs from actual emitted utility pin")

    out = KP.run(_P(), core_tap_pins=cpp, landing_check=lambda P: {"errors": ["e1", "e2"]}, reset_for_type=lambda P, tn: None)
    assert seen == ["a", "b"]                                    # the first failure does not stop the loop
    assert [o[:2] for o in out] == [("ENTRY", "a"), ("ENTRY", "b"), ("LANDING_CONTRACT", "-"), ("LANDING_CONTRACT", "-")]


def test_reset_tree_failures_listed_but_hard_partition_is_not_one():
    def rt(P, tn):
        if tn == "h":
            raise ValueError("type h: hard partitions carry no generated reset tree")
        if tn == "c":
            raise ValueError("type c: cannot uniquely resolve hard-core pin table")

    out = KP.run(_P(), core_tap_pins=lambda P, tn: None, landing_check=lambda P: {"errors": []}, reset_for_type=rt)
    assert [o[:2] for o in out] == [("RESET_TREE", "c")]


def test_clean_plan_has_no_failures():
    assert KP.run(_P(), core_tap_pins=lambda P, tn: None, landing_check=lambda P: {"errors": []}, reset_for_type=lambda P, tn: None) == []


def test_a_crashing_landing_check_is_reported_not_raised():
    out = KP.run(_P(), core_tap_pins=lambda P, tn: None, landing_check=_boom("boom"), reset_for_type=lambda P, tn: None)
    assert out == [("LANDING_CONTRACT", "-", "boom")]


def test_disabled_checks_are_not_run():
    def boom(*a):
        raise AssertionError("must not run")
    assert KP.run(_P(), core_tap_pins=lambda P, tn: None, landing_check=boom, reset_for_type=boom, reset=False, landing=False) == []


def test_die_trial_kit_runs_the_preflight_and_has_the_switch():
    import die_trial as DT
    assert DT.KIT_PREFLIGHT is True
    import inspect
    src = inspect.getsource(DT.write_kit)
    assert "kit_preflight.run(P, reset=bool(reset_infra), landing=bool(landing_infra))" in src
    assert "--no-kit-preflight" in inspect.getsource(DT.main) or "no_kit_preflight" in inspect.getsource(DT)
