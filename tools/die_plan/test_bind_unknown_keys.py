"""bind refuses a plan with keys the tool's schema does not know, by name (an old tool + a new key must stop, not solve something else)."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind  # noqa: E402
import schema  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def test_known_plan_has_no_unknown_keys():
    assert bind.unknown_plan_keys(copy.deepcopy(EX)) == []


def test_new_key_stops_by_name():
    p = copy.deepcopy(EX)
    t = next(iter(p["partition_types"]))
    p["partition_types"][t].setdefault("clock", {})["invented_by_a_newer_tool"] = 1
    got = bind.unknown_plan_keys(p)
    assert [k for k, _, _ in got] == ["invented_by_a_newer_tool"]


def test_old_tool_with_a_new_reset_key_stops_by_name():
    """simulates rt 395038ab57c8: the schema of the tool lacks reset.far_parent_pins, the plan carries it"""
    p = copy.deepcopy(EX)
    p.setdefault("reset", {})["far_parent_pins"] = True
    props = schema.SCHEMA["properties"]["reset"]["properties"]
    saved = props.pop("far_parent_pins")
    try:
        got = bind.unknown_plan_keys(p)
    finally:
        props["far_parent_pins"] = saved
    assert [k for k, _, _ in got] == ["far_parent_pins"]
    assert bind.unknown_plan_keys(p) == []          # the current tool knows it


def _run_bind(tmp_path, edit):
    from test_bind import plan_copy, run
    return run(plan_copy(tmp_path, "die_plan_lanes.json", edit), tmp_path / "o", "elab", "bind")


def _unknown(p):
    t = next(iter(p["partition_types"]))
    p["partition_types"][t].setdefault("clock", {})["invented_by_a_newer_tool"] = 1


def test_cmd_bind_refuses_an_unknown_plan_key_by_name(tmp_path, capsys, monkeypatch):
    """the refusal itself (not only the helper): rc 4, the key named, nothing bound"""
    monkeypatch.delenv("OT_UNKNOWN_KEYS", raising=False)
    assert _run_bind(tmp_path, _unknown) == 4
    out = capsys.readouterr().out
    assert "bind: REFUSED: the plan has keys this tool does not know" in out and "invented_by_a_newer_tool" in out
    assert not (tmp_path / "o" / "bus_groups.json").exists()


def test_cmd_bind_unknown_key_goes_on_with_warn(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("OT_UNKNOWN_KEYS", "warn")
    assert _run_bind(tmp_path, _unknown) == 0
    assert "REFUSED" not in capsys.readouterr().out
    assert (tmp_path / "o" / "bus_groups.json").exists()


def test_cmd_bind_known_plan_is_not_refused(tmp_path, capsys, monkeypatch):
    monkeypatch.delenv("OT_UNKNOWN_KEYS", raising=False)
    assert _run_bind(tmp_path, lambda p: None) == 0
    assert "REFUSED" not in capsys.readouterr().out


def test_asbuilt_is_skipped_only_at_the_plan_root(tmp_path, capsys, monkeypatch):
    """cmd_bind puts raw["asbuilt"] in itself, so the root key is not the plan's; a key of that name anywhere else is still unknown"""
    monkeypatch.delenv("OT_UNKNOWN_KEYS", raising=False)

    def nested(p):
        t = next(iter(p["partition_types"]))
        p["partition_types"][t].setdefault("clock", {})["asbuilt"] = 1
    assert _run_bind(tmp_path, nested) == 4
    assert "asbuilt x1 at $.partition_types" in capsys.readouterr().out
