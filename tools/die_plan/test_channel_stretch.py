import channel_stretch as C


def core(inst, x, y, w=100.0, h=100.0):
    return {"inst": inst, "origin_um": [x, y], "outline_um": [w, h], "orient": "R0"}


def plan():
    return {"partition_types": {"t": {"outline_um": [400.0, 300.0],
            "hard_cores": [core("a", 0, 0), core("b", 100, 0), core("c", 0, 100), core("d", 300, 200)],
            "clock": {"taps": [{"name": "t0", "xy": [150.0, 50.0]}], "added_taps": [{"name": "clk_t1", "xy": [350.0, 250.0]}], "tap_um": [10.0, 10.0]},
            "relay_sites": {"r": [250.0, 50.0]},
            "buses": [{"name": "x", "face": "S", "window_um": [0.0, 300.0]}]}}}


def test_every_facing_pair_reaches_the_gap_and_rows_follow():
    p = plan()
    rep = C.apply(p, "^t$", 50.0, 50.0, None, 10.0)
    t = p["partition_types"]["t"]
    a, b, c, d = (C.box(x) for x in t["hard_cores"])
    assert b[0] - a[2] >= 50 - 1e-6 and c[1] - a[3] >= 50 - 1e-6
    assert t["outline_um"] == [400.0 + rep["t"]["dx"], 300.0 + rep["t"]["dy"]] and rep["t"]["dx"] >= 50
    assert t["clock"]["taps"][0]["xy"][0] >= 150.0 + 50           # tap right of the first cut moved with the core
    assert t["clock"]["tap_um"] == [10.0, 10.0]                   # left of every cut: unchanged
    assert t["buses"][0]["window_um"][1] > 300.0
    assert t["relay_sites"]["r"][0] > 250.0


def test_seam_gap_applies_to_matching_instances():
    p = plan()
    C.apply(p, "^t$", 20.0, 80.0, "^b$", 10.0)
    t = p["partition_types"]["t"]
    a, b = C.box(t["hard_cores"][0]), C.box(t["hard_cores"][1])
    assert b[0] - a[2] >= 80 - 1e-6


def test_subst_follows_tap_indices_in_names_and_tap_keys():
    o = {"reset": {"bank_taps": [{"tap": 3, "sinks": ["x"]}]}, "a": "rst_n_t3 clk_t10 u_clk_t3x", "k": {"clk_t3": 1}}
    r = C._subst(o, {3: 7, 10: 12})
    assert r["reset"]["bank_taps"][0]["tap"] == 7 and r["a"] == "rst_n_t7 clk_t12 u_clk_t3x" and "clk_t7" in r["k"]
