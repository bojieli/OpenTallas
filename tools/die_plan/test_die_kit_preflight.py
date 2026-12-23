"""DIE-QC2 12-22 kit_preflight: all failures at once; a hard partition without reset tree is not a failure."""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_kit_preflight as KP  # noqa: E402


def _P():
    ent = lambda: dict(hard_cores=[dict(clock_entry_access=dict(pin="clk"))])
    return SimpleNamespace(types={"a": ent(), "b": ent(), "c": dict(hard_cores=[]), "h": dict(hard_cores=[], hard=True)})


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
    assert "die_kit_preflight.run(P, reset=bool(reset_infra), landing=bool(landing_infra))" in src
    assert "--no-kit-preflight" in inspect.getsource(DT.main) or "no_kit_preflight" in inspect.getsource(DT)


def test_clk_c2_entry_footprint_off_its_pin_is_an_ENTRY_failure():
    """minimal fixture of the cbf_q00_s2 stop: declared footprint of the plan position, emitted pin box 43 um away"""
    import lef_clock_entry as L
    top = 7
    access = {"pin": "x", "footprints_um": {f"M{top-2}": [[0, 0, 1, 1]], f"M{top-1}": [[0, 0, 1, 1]], f"M{top}": [[0, 0, 1, 1]]}}

    def cpp(P, tn):
        L.validate_access("", "m", access, top, None, (43.0, 0, 44.0, 1))      # raises before touching the LEF text
    P = SimpleNamespace(types={"cbf": {"hard_cores": [{"clock_entry_access": access}]}})
    out = KP.run(P, core_tap_pins=cpp, landing_check=lambda P: {"errors": []}, reset_for_type=lambda P, t: None)
    assert [o[:2] for o in out] == [("ENTRY", "cbf")] and "entry footprint differs" in out[0][2]


def test_landing_check_shape_change_is_a_failure_not_silence():
    P = SimpleNamespace(types={})
    out = KP.run(P, core_tap_pins=lambda *a: None, landing_check=lambda P: {"problems": []}, reset_for_type=lambda P, t: None)
    assert out and out[0][0] == "LANDING_CONTRACT"


def test_missing_reset_tree_is_allowed_only_for_a_hard_type():
    def rt(P, tn):
        raise RuntimeError(f"type {tn}: hard partitions carry no generated reset tree")
    P = SimpleNamespace(types={"h": {"hard": True}, "s": {}})
    out = KP.run(P, core_tap_pins=lambda *a: None, landing_check=lambda P: {"errors": []}, reset_for_type=rt)
    assert [o[:2] for o in out] == [("RESET_TREE", "s")]


def test_resolve_as_changes_the_plan_path_used_for_sidecars(monkeypatch, tmp_path):
    import schema, plan_inputs
    seen = {}
    monkeypatch.setattr(schema, "load", lambda p: {"x": 1})
    monkeypatch.setattr(schema, "Plan", lambda raw, path: seen.setdefault("path", path) or SimpleNamespace(types={}))
    monkeypatch.setattr(plan_inputs, "set_roots", lambda r: None)
    monkeypatch.setattr(KP, "run", lambda P: [])
    monkeypatch.setattr(KP, "entry_types", lambda P: [])
    KP.main(["a.json", "--resolve-as", str(tmp_path / "plan_of_record" / "p.json")])
    assert seen["path"] == tmp_path / "plan_of_record" / "p.json"
