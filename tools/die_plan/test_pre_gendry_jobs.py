"""GENDRY parallelism follows host load.   python3 -m pytest -q tools/die_plan/test_pre_gendry_jobs.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as P  # noqa: E402


def test_idle_host_keeps_32_and_a_loaded_host_drops_to_the_floor():
    assert P.gendry_jobs({}, ncpu=96, load=2.0) == 32
    assert P.gendry_jobs({}, ncpu=96, load=80.0) == 16
    assert P.gendry_jobs({}, ncpu=96, load=336.0) == 4
    assert P.gendry_jobs({}, ncpu=2, load=9.0) == 2


def test_explicit_setting_wins():
    assert P.gendry_jobs({"OT_PRE_GENDRY_J": "12"}, ncpu=96, load=336.0) == 12


def test_an_admitted_run_keeps_its_threads_on_a_loaded_host():
    """S81 publish gate 11-30: its own topology workers loaded the host, the one-time sample cut GENDRY to 4 workers for 374 types"""
    assert P.gendry_jobs({"OT_HEAVY_THREADS": "32"}, ncpu=96, load=96.0) == 32
    assert P.gendry_jobs({"OT_RUN_THREADS": "8"}, ncpu=96, load=336.0) == 8
    assert P.gendry_jobs({"OT_RUN_THREADS": "48"}, ncpu=96, load=336.0) == 32
    assert P.gendry_jobs({"OT_RUN_THREADS": "2"}, ncpu=96, load=336.0) == 4
    assert P.gendry_jobs({"OT_RUN_THREADS": "8"}, ncpu=96, load=2.0) == 32
