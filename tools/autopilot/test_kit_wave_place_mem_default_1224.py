"""FLEET-FIX 12-24 (COORD): PLACE memory default 64 GB, S81 / dsdv / svc / lepe / leaf units 110 GB, burst charge factor 1.25,
headroom_host admits the same GB the PLACE will request"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as K


def test_default_is_64_and_s81_is_110():
    assert K.DEFAULTS["place_mem_gb"] == 64
    assert K.place_mem_gb({}, "qwen_compute", "slw_su_l1") == 64
    assert K.place_mem_gb({}, "qwen_kvsys", "kv_x") == 64
    assert K.place_mem_gb({}, "s81", "slice_station__t1") == 110
    assert K.place_mem_gb({}, "qwen_kvsys", "dsdv_svc_lo") == 110
    assert K.place_mem_gb({}, "qwen_compute", "lepe_mu") == 110


def test_overrides_still_win():
    assert K.place_mem_gb({"place_mem_gb": 48}, "s81", "x") == 48
    assert K.place_mem_gb({"dies": {"s81": {"place_mem_gb": 80}}}, "s81", "x") == 80
    assert K.place_mem_gb({"place_mem_gb_by_item": {"small_*": 30}}, "s81", "small_a") == 30
    assert K.place_mem_gb({"_mem_x": {"qwen_compute|x": 2.0}}, "qwen_compute", "x") == 128    # the OOM multiplier stays


def test_burst_charge_is_at_most_1_25_times_the_request():
    for die, item in (("qwen_compute", "a"), ("s81", "b")):
        assert K.pick_charge_gb({}, die, item) <= 1.25 * max(K.place_mem_gb({}, die, item), 48) + 1


def test_private_kit_home_host_uses_place_memory():
    src = Path(K.__file__).read_text()
    assert re.search(r"headroom_host\(gen_hosts\(cfg, a\.die, a\.item\), _stt, hub, _dr2, mem_gb=place_mem_gb\(cfg, a\.die, a\.item\)\)", src)
