"""FLEET-FIX 12-24: the built-in PLACE memory default must cover the measured class peak, not the old 48 GB"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as K


def test_default_place_mem_is_110():
    assert K.DEFAULTS["place_mem_gb"] == 110
    assert K.place_mem_gb({}, "s81", "any_item") == 110


def test_overrides_still_win():
    assert K.place_mem_gb({"place_mem_gb": 64}, "s81", "x") == 64
    assert K.place_mem_gb({"place_mem_gb_by_item": {"small_*": 30}}, "s81", "small_a") == 30
    assert K.place_mem_gb({"_mem_x": {"s81|x": 1.5}}, "s81", "x") == 165
