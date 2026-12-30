"""kv_tap_split.py on a synthetic die (REVIEW-KVLEAF-GUNIT 12-29).

One tap carries 3,000 registers in three clusters next to a hard core.  The tool must add taps until every non-early tap
carries at most 1,000 registers (checked here with the test's own L1 nearest-tap count), keep the old taps unchanged,
keep every new tap pad off the core halo, and fail (exit 1) when no tap may be added.
"""
import json
import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).with_name("kv_tap_split.py")
CORE = (400.0, 0.0, 600.0, 300.0)


def row(taps):
    return {"outline_um": [1200.0, 600.0], "hard_cores": [{"inst": "core", "origin_um": [CORE[0], CORE[1]],
            "outline_um": [CORE[2] - CORE[0], CORE[3] - CORE[1]]}], "taps": taps}


def seats():
    out = {}
    for c, (x0, y0) in enumerate(((300.0, 100.0), (650.0, 150.0), (500.0, 450.0))):
        for k in range(1000):
            out["c%d.r[%d]" % (c, k)] = [round(x0 + (k % 40) * 1.08, 3), round(y0 + (k // 40) * 0.54, 3)]
    return {"relay_sites": out}


TAPS = [{"name": "clk_a", "xy": [500.0, 350.0], "regs": 0}, {"name": "clk_e", "xy": [50.0, 50.0], "kind": "early"}]


def run(tmp_path, taps, *extra):
    (tmp_path / "row.json").write_text(json.dumps(row(taps)))
    (tmp_path / "s.json").write_text(json.dumps(seats()))
    r = subprocess.run([sys.executable, str(TOOL), str(tmp_path / "row.json"), str(tmp_path / "s.json"), str(tmp_path / "o.json"),
                        *extra], capture_output=True, text=True, timeout=600)
    return r, json.loads((tmp_path / "o.json").read_text())


def loads(o):
    live = [t for t in o["taps"] if t.get("kind") != "early"]
    n = {t["name"]: 0 for t in live}
    for p in seats()["relay_sites"].values():
        n[min(live, key=lambda t: abs(t["xy"][0] - p[0]) + abs(t["xy"][1] - p[1]))["name"]] += 1
    return n


def test_split_meets_limit_and_keeps_old_taps(tmp_path):
    r, o = run(tmp_path, TAPS)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "TAPSPLIT PASS" in r.stdout
    n = loads(o)
    assert max(n.values()) <= 1000, n
    assert len(n) >= 4
    assert o["taps"][0]["name"] == "clk_a" and o["taps"][0]["xy"] == [500.0, 350.0]
    assert o["taps"][1] == TAPS[1]
    for t in o["taps"][2:]:
        x, y = t["xy"]
        assert t["kind"] == "kv_split" and t["new"] is True
        assert not (CORE[0] - 8 < x < CORE[2] + 8 and CORE[1] - 4 < y < CORE[3] + 4), t   # pad clear of the core halo
    assert o["tap_split"]["over_after"] == 0 and o["tap_split"]["over_before"] == 1


def _pad(xy):
    return (xy[0] - 7.08, xy[1] - 3, xy[0] + 6, xy[1] + 3)


def _ov(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def test_new_pads_clear_early_tap_pads(tmp_path):
    # #1994 review: early taps were left out of the pad check, and 7 new pads landed on early pads in row_m3.json.
    # Put an early tap exactly where each split tap goes when there is none, then run again.
    r, o = run(tmp_path, TAPS)
    assert r.returncode == 0, r.stdout + r.stderr
    early = [{"name": "clk_e%d" % k, "xy": t["xy"], "kind": "early"} for k, t in enumerate(o["taps"][2:])]
    assert early
    r2, o2 = run(tmp_path, TAPS + early)
    assert r2.returncode == 0, r2.stdout + r2.stderr
    new = [t for t in o2["taps"] if t.get("new")]
    assert new
    for t in new:
        for e in TAPS[1:] + early:
            assert not _ov(_pad(t["xy"]), _pad(e["xy"])), (t, e)
            assert abs(t["xy"][0] - e["xy"][0]) + abs(t["xy"][1] - e["xy"][1]) >= 20, (t, e)
    assert o2["tap_split"]["pad_overlaps"] == 0


def test_no_room_fails(tmp_path):
    # a gap larger than the die: no tap may be added, so the limit stays broken and the tool must say so
    r, o = run(tmp_path, TAPS, "--gap", "5000")
    assert r.returncode == 1
    assert "TAPSPLIT FAIL" in r.stdout
    assert max(loads(o).values()) > 1000


def test_second_split_names_are_new(tmp_path):
    # a second run on its own output (more registers on the same tap) must not reuse a tap name: the seat tool and the
    # planner count load by name
    r, o = run(tmp_path, TAPS)
    assert r.returncode == 0
    taps2 = o["taps"] + [{"name": "clk_b", "xy": [1100.0, 550.0]}]
    (tmp_path / "row2.json").write_text(json.dumps(row(taps2)))
    s = seats()
    for k in range(2500):
        s["relay_sites"]["d.r[%d]" % k] = [round(1000.0 + (k % 50) * 1.08, 3), round(500.0 + (k // 50) * 0.54, 3)]
    (tmp_path / "s2.json").write_text(json.dumps(s))
    r2 = subprocess.run([sys.executable, str(TOOL), str(tmp_path / "row2.json"), str(tmp_path / "s2.json"), str(tmp_path / "o2.json")],
                        capture_output=True, text=True, timeout=600)
    assert r2.returncode == 0, r2.stdout + r2.stderr
    names = [t["name"] for t in json.loads((tmp_path / "o2.json").read_text())["taps"]]
    assert len(names) == len(set(names)) and len(names) > len(taps2)
