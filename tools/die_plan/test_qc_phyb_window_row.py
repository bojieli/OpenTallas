import copy, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import qc_phyb_window_row as R


def mk():
    def slot(name, regs, ow, **k):
        return {"name": name, "stations": len(regs), "out_window_um": ow, "regs_um": regs,
                "bit_sites_um": [[[0, 0]] * 2 for _ in regs[1:]], **k}
    tx = [[340.9, 0.0], [43.2, 8.6], [43.2, 328.3], [25.9, 630.7], [8.6, 2134.1]]
    rx = [[0.0, 2473.7], [8.6, 2185.9], [60.5, 397.4], [60.5, 77.8]]
    up = [[0.0, 2282.7], [8.6, 1935.4], [69.1, 155.5], [276.5, 43.2]]
    sl = [slot("serdes_tx_tx_flit", tx, [2284.272, 2409.04]), slot("serdes_tx_valid_tx_v", tx, [2281.168, 2281.568]),
          slot("rx_flit_serdes_rx", rx, [184.336, 287.648]), slot("rx_v_serdes_rx_valid", rx, [288.608, 288.992]),
          slot("tx_up_serdes_up", up, [394.656, 395.04])]
    bus = [{"name": n, "window_um": w} for n, w in (("rx_flit", [4.32, 128.8]), ("rx_v", [129.76, 130.16]), ("tx_up", [256.848, 257.632]), ("tx_flit", [131.12, 255.888]), ("tx_v", [258.592, 258.992]))]
    lanes = [{"id": i, "ports": ["p"]} for i in R.LANE_OF.values()]
    lat = {i: {"cycles": 27, "stations": 19, "fixed": 0, "natural": 27} for i in R.LANE_OF.values()}
    return {"lanes": lanes, "latency": {"lanes": lat}, "partition_types": {"phy_serdes_b": {"outline_um": [1563.84, 2324.16], "buses": bus, "reset": {"tap_um": [1555.2, 1157.76]}},
                                "cbf_q01_s2": {"ft_slots": sl}}}


def test_row():
    q = mk(); rep = R.apply(q)
    p = q["partition_types"]["phy_serdes_b"]
    assert max(b["window_um"][1] for b in p["buses"]) < 2324.16
    for s in q["partition_types"]["cbf_q01_s2"]["ft_slots"]:
        assert s["stations"] == len(s["regs_um"]) == len(s["bit_sites_um"]) + 1 and s["stations"] < 5
    assert abs(R.D - 2056.32) < 1e-9 and rep["slots"]["rx_flit_serdes_rx"]["stations_new"] == 3
    fc = {l["id"]: l.get("fixed_cycles", 0) for l in q["lanes"]}
    assert fc["coll_s__serdes_tx_tx_flit_2"] == 0 and fc["io_serdes_2__rx_flit_serdes_rx"] == 1
    lat = q["latency"]["lanes"]
    assert lat["coll_s__serdes_tx_tx_flit_2"] == {"cycles": 24, "stations": 16, "fixed": 0, "natural": 24}
    assert lat["io_serdes_2__rx_flit_serdes_rx"] == {"cycles": 27, "stations": 18, "fixed": 1, "natural": 27}
    assert lat["coll_s__serdes_tx_tx_flit_2"]["cycles"] == lat["coll_s__serdes_tx_valid_tx_v_2"]["cycles"]


def test_bank_taps_follow_the_chain():
    q = mk()
    t = q["partition_types"]["cbf_q01_s2"]
    banks = ["u_ft_%s_o_%d" % (s["name"], k) for s in t["ft_slots"] for k in range(s["stations"])]
    t["reset"] = {"bank_taps": [{"tap": 100 + i, "sinks": [b]} for i, b in enumerate(banks)] + [{"tap": 7, "sinks": ["u_bin_x"]}]}
    R.apply(q)
    got = [b for row in t["reset"]["bank_taps"] for b in row["sinks"]]
    assert sorted(got) == sorted(["u_ft_%s_o_%d" % (s["name"], k) for s in t["ft_slots"] for k in range(s["stations"])] + ["u_bin_x"])
    assert all(row["sinks"] for row in t["reset"]["bank_taps"])
    tap = {b: row["tap"] for row in t["reset"]["bank_taps"] for b in row["sinks"]}
    # tx keeps its first stations, so their taps; rx keeps its last stations under new names
    assert tap["u_ft_serdes_tx_tx_flit_o_0"] == 100 + banks.index("u_ft_serdes_tx_tx_flit_o_0")
    assert tap["u_ft_rx_flit_serdes_rx_o_2"] == 100 + banks.index("u_ft_rx_flit_serdes_rx_o_3")
