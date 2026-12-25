"""CHARGE_STATED: admission charges max(class estimate, stated --mem).  Negative control: with CHARGE_STATED=0 the collapse
case (a 100 GB request charged 16 GB and admitted with 70 GB free) is admitted again."""
import contextlib
import importlib.machinery
import importlib.util
import io
import os
import pathlib
import tempfile
from unittest.mock import patch

P = str(pathlib.Path(__file__).with_name("ot-heavy-reconcile"))
loader = importlib.machinery.SourceFileLoader("ot_heavy_reconcile_cs", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_heavy_reconcile_cs", loader))
loader.exec_module(R)
T = {"run_sim.sh:sim": dict(n=3, live=0, proved=0, peak_gb=30.0, req_gb=96)}
BASE = {"SIMPLE_ADMIT": "1", "INV_HEADROOM_GB": "48", "SIMPLE_FRESH_S": "0"}


def gate(avail, mem, cls="never.sh:x", env=None, hist=None, d=None):
    with patch.dict(os.environ, dict(BASE, **(env or {}))), patch.object(R, "D", d or tempfile.mkdtemp()), \
            patch.object(R, "classify", return_value=cls), patch.object(R, "sizes", return_value=T), \
            patch.object(R, "meminfo", return_value=(1000.0, float(avail))), patch.object(R, "peak_history", return_value=hist or {}), \
            patch.object(R, "running_units_light", return_value=[]), patch.object(R, "read_units", side_effect=AssertionError("books")):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            R.gate_locked(mem, ["x"])
    return out.getvalue()


def test_default_is_on():
    assert R.conf("CHARGE_STATED") == 1


def test_unknown_class_is_charged_the_stated_size():
    assert gate(70, 100).startswith("NO 100 ")
    assert gate(148, 100).startswith("OK 100 ")
    assert gate(147, 100).startswith("NO 100 ")


def test_negative_control_old_rule_admits_the_collapse_case():
    assert gate(70, 100, env={"CHARGE_STATED": "0"}).startswith("OK 16 ")


def test_class_estimate_never_lowers_the_stated_size():
    assert gate(200, 96, cls="run_sim.sh:sim").startswith("OK 96 ")
    assert gate(200, 96, cls="run_sim.sh:sim", env={"CHARGE_STATED": "0"}).startswith("OK 30 ")
    assert gate(200, 12, cls="run_sim.sh:sim", env={"SMALL_JOB_GB": "0"}).startswith("OK 12 ")


def test_peak_history_path_charges_the_stated_size():
    hist = {"route": [5.0, 6.0, 7.0, 8.0]}
    env = {"SIMPLE_PEAK": "1", "PEAK_GROWTH_FRAC": "0"}
    assert gate(120, 80, cls="route", env=env, hist=hist).startswith("NO 80 ")
    assert gate(128, 80, cls="route", env=env, hist=hist).startswith("OK 80 ")


def test_a_young_reservation_counts_at_its_full_size():
    d = tempfile.mkdtemp()
    open(d + "/res.u1", "w").write("u1 100\n")
    env = {"SIMPLE_FRESH_S": "60"}
    assert gate(48 + 100 + 47, 48, env=env, d=d).startswith("NO 48 ")
    assert gate(48 + 100 + 48, 48, env=env, d=d).startswith("OK 48 ")
