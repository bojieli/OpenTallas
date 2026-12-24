"""FLEET-FIX 12-24 (COORD): ADMIT_P90 - the admission charge of a new job uses the p90 of the class's finished peaks (floor 24 GB),
outlier commands are charged their request, default off.  Drives admit_size() and the SIMPLE_NEED_FACTOR gate branch."""
import contextlib
import importlib.machinery
import importlib.util
import io
import os
import pathlib
import tempfile
from unittest.mock import patch

P = str(pathlib.Path(__file__).with_name("ot-heavy-reconcile"))
loader = importlib.machinery.SourceFileLoader("ot_heavy_reconcile_ap", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_heavy_reconcile_ap", loader))
loader.exec_module(R)

CLS = "run_kit.sh:place"
T = {CLS: dict(n=14, live=0, proved=0, peak_gb=151.0, req_gb=300, p90_gb=30.0)}
PLAIN = ["bash", "/x/QC-IDLE-5/gen/run_kit.sh", "place"]
S81 = ["bash", "/x/S81-OVFSTOP-10/gen/run_kit.sh", "place"]


def charge(env, argv, mem=110, table=T):
    with patch.dict(os.environ, env):
        r = R.admit_size(mem, CLS, table, argv)
    return r[0] if r else mem


def test_default_off_unchanged():
    os.environ.pop("ADMIT_P90", None)
    base = charge({"REAL_ADMIT": "1"}, PLAIN)
    assert base == charge({"REAL_ADMIT": "1", "ADMIT_P90": "0"}, PLAIN)
    assert base == 110                    # max 151 x mult >= request: the request stands


def test_on_charges_p90_for_plain_job_and_request_for_outlier():
    env = {"REAL_ADMIT": "1", "ADMIT_P90": "1"}
    a = charge(env, PLAIN)
    assert a < 110 and a >= 30            # p90 30 -> ceil(max(mult*30, 30+pad))
    assert charge(env, S81) == 110        # outlier: its request


def test_waiter_path_without_argv_keeps_the_max():
    env = {"REAL_ADMIT": "1", "ADMIT_P90": "1"}
    assert charge(env, None) == charge({"REAL_ADMIT": "1"}, None)


def test_young_class_and_floor():
    env = {"REAL_ADMIT": "1", "ADMIT_P90": "1"}
    young = {CLS: dict(T[CLS], n=7)}
    assert charge(env, PLAIN, table=young) == charge({"REAL_ADMIT": "1"}, PLAIN, table=young)
    low = {CLS: dict(T[CLS], p90_gb=9.0)}
    with patch.dict(os.environ, env):
        assert R.admit_p90(low[CLS], PLAIN)[0]["peak_gb"] == 24.0


def test_gate_admits_plain_job_on_p90_and_holds_the_outlier():
    """drive gate_locked: 130 GB available, 48 headroom -> 82 free; a 110 GB request fits only when charged below ~82 GB"""
    def verdict(argv, on):
        env = {"SIMPLE_ADMIT": "1", "REAL_ADMIT": "1", "INV_HEADROOM_GB": "48", "SIMPLE_FRESH_S": "0", "SIMPLE_PEAK": "0",
               "ADMIT_P90": "1" if on else "0", "CHARGE_STATED": "0"}
        with patch.dict(os.environ, env), patch.object(R, "D", tempfile.mkdtemp()), patch.object(R, "classify", return_value=CLS), \
                patch.object(R, "sizes", return_value=T), patch.object(R, "meminfo", return_value=(1000.0, 130.0)), \
                patch.object(R, "peak_history", return_value={}), patch.object(R, "running_units_light", return_value=[]), \
                patch.object(R, "read_units", side_effect=AssertionError("books")):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                R.gate_locked(110, argv)
        return out.getvalue().split()[0]
    assert verdict(PLAIN, False) == "NO"
    assert verdict(PLAIN, True) == "OK"
    assert verdict(S81, True) == "NO"


def test_outlier_with_low_max_is_not_lowered_below_its_request():
    """an outlier whose class max is far under the request: REAL_ADMIT would lower it; ADMIT_P90 keeps the request"""
    low = {CLS: dict(n=14, live=0, proved=0, peak_gb=40.0, req_gb=110, p90_gb=20.0)}
    assert charge({"REAL_ADMIT": "1", "ADMIT_P90": "0"}, S81, table=low) < 110
    assert charge({"REAL_ADMIT": "1", "ADMIT_P90": "1"}, S81, table=low) == 110
    assert charge({"REAL_ADMIT": "1", "ADMIT_P90": "1"}, PLAIN, table=low) < charge({"REAL_ADMIT": "1", "ADMIT_P90": "0"}, PLAIN, table=low)


def test_admit_size_n7_n8_and_p90_above_max():
    env = {"REAL_ADMIT": "1", "ADMIT_P90": "1"}
    off = {"REAL_ADMIT": "1"}
    t7 = {CLS: dict(T[CLS], n=7)}
    t8 = {CLS: dict(T[CLS], n=8)}
    assert charge(env, PLAIN, table=t7) == charge(off, PLAIN, table=t7) == 110
    assert charge(env, PLAIN, table=t8) < 110
    hi = {CLS: dict(n=14, live=0, proved=0, peak_gb=40.0, req_gb=110, p90_gb=60.0)}       # a stale p90 above the max never raises the charge
    assert charge(env, PLAIN, table=hi) == charge(off, PLAIN, table=hi)
