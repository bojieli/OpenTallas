"""GENDRY parallelism follows host load.   python3 -m pytest -q tools/die_plan/test_pre_gendry_jobs.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as P  # noqa: E402


def test_idle_host_keeps_48_and_a_loaded_host_drops_to_the_floor():
    assert P.gendry_jobs({}, ncpu=96, load=2.0) == 48
    assert P.gendry_jobs({}, ncpu=96, load=80.0) == 16
    assert P.gendry_jobs({}, ncpu=96, load=336.0) == 4
    assert P.gendry_jobs({}, ncpu=2, load=9.0) == 2


def test_explicit_setting_wins():
    assert P.gendry_jobs({"OT_PRE_GENDRY_J": "12"}, ncpu=96, load=336.0) == 12


def test_an_admitted_run_keeps_its_threads_on_a_loaded_host():
    """S81 publish gate 11-30: its own topology workers loaded the host, the one-time sample cut GENDRY to 4 workers for 374 types"""
    assert P.gendry_jobs({"OT_HEAVY_THREADS": "32"}, ncpu=96, load=96.0) == 32
    assert P.gendry_jobs({"OT_RUN_THREADS": "8"}, ncpu=96, load=336.0) == 8
    assert P.gendry_jobs({"OT_RUN_THREADS": "48"}, ncpu=96, load=336.0) == 48
    assert P.gendry_jobs({"OT_RUN_THREADS": "2"}, ncpu=96, load=336.0) == 2
    assert P.gendry_jobs({"OT_RUN_THREADS": "8"}, ncpu=96, load=2.0) == 8


def test_gendry_sample():
    ts = ["col_h9_r1__t1__cl1111111a__pv22222222", "col_h9_r1__t1__cl1111111a__pv33333333", "col_h9_r1__t2__cl4444444b__pv55555555", "slice_station__t18", "slice_station__t3"]
    assert P.gendry_sample(ts, "family")[0] == ["col_h9_r1__t1__cl1111111a__pv22222222", "slice_station__t18"] and len(P.gendry_sample(ts, "family")[1]) == 3
    assert [t for t in P.gendry_sample(ts, "type")[0]] == ["col_h9_r1__t1__cl1111111a__pv22222222", "col_h9_r1__t2__cl4444444b__pv55555555", "slice_station__t18", "slice_station__t3"]
    assert P.gendry_sample(ts, "") == (ts, [])


def test_admitted_limit_caps_explicit_and_automatic_jobs():
    env = {"OT_HEAVY_THREADS": "6", "OT_RUN_THREADS": "8"}
    assert P.gendry_jobs(env, ncpu=96, load=1) == 6
    assert P.gendry_jobs(dict(env, OT_PRE_GENDRY_J="48"), ncpu=96) == 6
    assert P.gendry_jobs(dict(env, OT_PRE_GENDRY_J="2"), ncpu=96) == 2
    assert P.gendry_jobs(dict(env, OT_RUN_THREADS="1"), ncpu=96) == 1
    assert P.gendry_jobs(dict(env, OT_HEAVY_THREADS=""), ncpu=96) == 8
