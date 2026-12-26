"""clock_table_release.py: each of the four conditions of the die clock, the table and the plan refuse on their own."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_table_release as C  # noqa: E402

FEED, MAP = "a" * 64, "b" * 64


def make(d, **spine):
    s = {"topology": "link_htree", "feed": {"path": "f", "sha256": FEED}, "region_map": {"path": "m", "sha256": MAP}, **spine}
    (d / "plan.json").write_text(json.dumps({"clock": {"spine": s}}))
    (d / "off.json").write_text('{"per_port_ps": {}}')
    (d / "pad.json").write_text("{}")
    cond = {"table": C.sha256(d / "off.json"), "plans": {C.sha256(d / "plan.json"): "p"}, "delay_cells": C.sha256(d / "pad.json"),
            "spine": {"topology": "link_htree", "feed": FEED, "region_map": MAP}}
    (d / "off.release.json").write_text(json.dumps(cond))
    return cond


def run(d, use="die", cells="pad.json"):
    return C.main([str(d / "off.json"), "--plan", str(d / "plan.json"), "--for", use] + (["--delay-cells", str(d / cells)] if cells else []))


def test_all_conditions_hold(tmp_path):
    make(tmp_path)
    assert run(tmp_path) == 0 and run(tmp_path, "kit", None) == 0


@pytest.mark.parametrize("spine", [{"topology": "fishbone"}, {"feed": None}, {"feed": {"sha256": "c" * 64}}, {"region_map": None}, {"region_map": {"sha256": "c" * 64}}])
def test_each_tree_condition_refuses_the_die_not_the_kit(tmp_path, spine, capsys):
    make(tmp_path, **spine)
    assert run(tmp_path) == 1
    assert capsys.readouterr().out.count("REFUSED clock.spine.") == 1
    assert run(tmp_path, "kit", None) == 0
    assert "owed by the die clock" in capsys.readouterr().out


def test_delay_cells(tmp_path):
    make(tmp_path)
    (tmp_path / "other.json").write_text('{"x": 1}')
    assert run(tmp_path, cells="other.json") == 1 and run(tmp_path, cells=None) == 1 and run(tmp_path, cells="missing.json") == 1


@pytest.mark.parametrize("use", ["kit", "die"])
def test_other_table_or_plan(tmp_path, use):
    make(tmp_path)
    (tmp_path / "off.json").write_text('{"per_port_ps": {"t": {}}}')
    assert run(tmp_path, use) == 1
    make(tmp_path)
    (tmp_path / "plan.json").write_text((tmp_path / "plan.json").read_text() + "\n")
    assert run(tmp_path, use) == 1


@pytest.mark.parametrize("key", ["table", "plans", "spine", "delay_cells"])
def test_missing_condition_refuses(tmp_path, key):
    cond = make(tmp_path)
    del cond[key]
    (tmp_path / "off.release.json").write_text(json.dumps(cond))
    assert run(tmp_path, "kit") == 1 and run(tmp_path) == 1


def test_short_sha_and_no_conditions_file(tmp_path):
    cond = make(tmp_path)
    cond["delay_cells"] = cond["delay_cells"][:12]
    (tmp_path / "off.release.json").write_text(json.dumps(cond))
    assert run(tmp_path, "kit") == 1
    (tmp_path / "off.json").rename(tmp_path / "alone.json")
    assert C.main([str(tmp_path / "alone.json"), "--plan", str(tmp_path / "plan.json"), "--for", "kit"]) == 1
