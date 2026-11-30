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
