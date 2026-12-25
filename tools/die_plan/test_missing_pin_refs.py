"""a plan that references a pins file / connectivity file that cannot be found must stop, naming the path (never an empty list)"""
import json

import pytest

import route_supply as RS


def core(**kw):
    return dict(inst="u0", origin_um=[10, 20], outline_um=[100, 50], orient="R0", **kw)


def tree(tmp_path, where="plan_of_record"):
    die = tmp_path / "physical" / "die_plan" / "d"
    (die / where / "pins").mkdir(parents=True)
    (die / where / "pins" / "a.json").write_text(json.dumps({"pins": [{"name": "q[0]", "x": 1, "y": 2}]}))
    return die


def test_core_without_pins_reference_stays_empty(tmp_path):
    RS.REF_DIRS[:] = []
    assert RS.core_pins(core(), tmp_path, tmp_path) == []


def test_plan_in_a_work_dir_finds_pins_in_the_declared_root(tmp_path):
    die = tree(tmp_path)
    RS.REF_DIRS[:] = [str(tmp_path / "work")]
    assert RS.core_pins(core(pins_file="pins/a.json"), die, tmp_path) == [("q", 11.0, 22.0)]


def test_referenced_pins_file_missing_raises_with_the_path(tmp_path):
    die = tree(tmp_path)
    RS.REF_DIRS[:] = []
    with pytest.raises(RS.MissingRef, match="pins/gone.json"):
        RS.core_pins(core(pins_file="pins/gone.json"), die, tmp_path)
    (die / "plan_of_record" / "pins" / "bad.json").write_text("{")
    with pytest.raises(RS.MissingRef, match="not readable"):
        RS.core_pins(core(pins_file="pins/bad.json"), die, tmp_path)


def test_connectivity_in_the_declared_root_is_seen_and_a_bad_file_raises(tmp_path):
    die = tree(tmp_path)
    (die / "plan_of_record" / "core_conns.json").write_text(json.dumps({"T": {"a": {"q": ["core:b"]}}}))
    assert "T" in RS.load_conns(die, None, tmp_path / "work", ())
    with pytest.raises(RS.MissingRef, match="nope.json"):
        RS.load_conns(die, str(tmp_path / "nope.json"))
    (die / "core_conns.json").write_text("not json")
    with pytest.raises(RS.MissingRef):
        RS.load_conns(die, None, None, ())


def test_siblings_raise_too(tmp_path):
    import bind_pad_tail_split as B
    import head_wgate as H
    c = core(pins_file="pins/gone.json")
    with pytest.raises(ValueError, match="pins/gone.json"):
        B.pin_table([c], tmp_path)
    with pytest.raises(FileNotFoundError, match="pins/gone.json"):
        H.load_pins(dict(hard_cores=[c]), str(tmp_path))
    assert B.pin_table([core()], tmp_path) == {} and H.load_pins(dict(hard_cores=[core()]), str(tmp_path)) == {}
