#!/usr/bin/env python3
"""require_written_ports (die_trial.py) writes <kit dir>/tap_port_pin_bad.tsv with every failing tap port BEFORE it stops (DIE-HEAD private patch v2b, log only).
No report_dir = no file; no bad port = no file; the stop itself is unchanged."""
import ast
from pathlib import Path
import pytest

SRC = Path(__file__).with_name("die_trial.py")
tree = ast.parse(SRC.read_text())
BAD = []


def ns_for():
    ns = {"PORT_CHECK_VIEWS": {"T": "x.lef"}, "WRITTEN_PORTS": [("tpA", "M9", 1.0, 2.0, 0.98, 1.84, 1.02, 2.16)], "TAP_PORT_REPORT": {}, "TAP_PORT_NEAR_X_UM": 0.01,
          "Path": Path, "check_written_ports": lambda *a: ({"T": {"OVERLAP": 1, "NEAR": 0}}, [], list(BAD))}
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name == "require_written_ports":
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
    return ns


def test_the_bad_ports_are_logged_before_the_stop(tmp_path):
    BAD[:] = [("T", "p1", "tpA", "0.004 um from the pin"), ("T", "p2", "tpZ", "no pin in view")]
    with pytest.raises(SystemExit) as e:
        ns_for()["require_written_ports"](object(), [], report_dir=str(tmp_path))
    rows = (tmp_path / "tap_port_pin_bad.tsv").read_text().splitlines()
    assert rows[0].startswith("type\tpart\ttap") and rows[1] == "T\tp1\ttpA\tM9\t0.98,1.84,1.02,2.16\t0.004 um from the pin" and rows[2] == "T\tp2\ttpZ\t-\t-\tno pin in view"
    assert "TAP_PORT_PIN: 2 written tap ports" in str(e.value)


def test_no_report_dir_or_no_bad_port_writes_nothing(tmp_path):
    BAD[:] = [("T", "p1", "tpA", "x")]
    with pytest.raises(SystemExit):
        ns_for()["require_written_ports"](object(), [])
    BAD[:] = []
    ns_for()["require_written_ports"](object(), [], report_dir=str(tmp_path))
    assert not list(tmp_path.glob("*"))


def test_the_kit_passes_its_out_dir():
    assert "require_written_ports(P, tap_ports, NO_VIEW_TAPS_WAIVER, {e[\"part\"] for e in extra}, report_dir=out)" in SRC.read_text()
