import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count_hourly as C  # noqa: E402
import kit_wave as KW  # noqa: E402


def test_composed_type_is_not_counted_by_the_wave(tmp_path):
    for signed in ({"a": ["r"]}, {"a": ["r"], "col": ["tile"]}):                  # new cache shape and the older one
        p = tmp_path / "c.json"
        p.write_text(json.dumps({"plans": {"x": {"die": "s81", "signed_types": signed, "abutment_credited": {"col": ["tile"]}}}}))
        assert KW.load_counter_signed({"counter_cache": str(p)}) == {"s81": {"a"}}
        cfg = {"_counter_signed": {"s81": {"a"}}}
        assert not KW.counted_now(cfg, {}, "s81", "col")
        e = json.loads(p.read_text())["plans"]["x"]
        assert C.provisional(e) == {"col"} and set(e["signed_types"]) - C.provisional(e) == {"a"}
