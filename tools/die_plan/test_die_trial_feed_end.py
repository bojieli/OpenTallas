"""DIE-FEED-END: a one-partition region whose type declares clock.die_feed_end_um ends its feed there (type frame,
orientation applied); other regions keep the bbox centre."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import die_trial as D  # noqa: E402


class _P:
    W, H = 600.0, 200.0
    die = {}

    def __init__(self, fe):
        self.types = {"t": {"outline_um": [200.0, 200.0], "clock": ({"die_feed_end_um": fe} if fe else {})},
                      "u": {"outline_um": [200.0, 200.0]}}
        self.parts = {"a": {"type": "t", "origin_um": [0.0, 0.0], "orient": "R0"},
                      "b": {"type": "t", "origin_um": [200.0, 0.0], "orient": "MY"},
                      "c": {"type": "u", "origin_um": [400.0, 0.0], "orient": "R0"}}

    def to_die(self, n, q):
        p = self.parts[n]
        x, y = q
        if p["orient"] == "MY":
            x = self.types[p["type"]]["outline_um"][0] - x
        return p["origin_um"][0] + x, p["origin_um"][1] + y


def _ends(fe):
    taps = [("a", "clk", 50.0, 50.0), ("b", "clk", 250.0, 50.0), ("c", "clk", 450.0, 50.0)]
    regions = {"a": "ra", "b": "rb", "c": "rc"}
    feed = {"root": "ra", "parent": {"ra": None, "rb": "ra", "rc": "rb"},
            "tap": {"ra->rb": [200.0, 180.0], "rb->rc": [400.0, 180.0]}}
    nodes = D.build_link_fishbone(_P(fe), taps, regions, feed, local="none")
    return {v["region_root"]: (v["x"], v["y"]) for v in nodes.values() if v.get("region_root")}


def test_feed_end_override_type_frame_and_orientation():
    e = _ends([150.0, 180.0])
    assert e["ra"] == (150.0, 180.0)
    assert e["rb"] == (250.0, 180.0)          # MY: type x 150 -> die 200 + (200 - 150)
    assert e["rc"] == (500.0, 100.0)          # no key: bbox centre


def test_no_key_unchanged():
    e = _ends(None)
    assert e["ra"] == (100.0, 100.0) and e["rb"] == (300.0, 100.0)
