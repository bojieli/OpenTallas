#!/usr/bin/env python3
"""QC-R3-PHYSB 11-29 row PHYB-WINDOW (class C-PHY-SPAN, RC-QC-36): phy_serdes_b data paths meet timing by moving the PHY
bus windows to the macro's pin band, with the S2 chain shortened by the same distance.

Cause (live 77f2 / D r002g plan bab67fe3e721): the hard macro ot_qfd_serdes_112g_x12_phy_s597 has all 1201 pins on its N edge
(y 2320, x 753..1034).  phy_serdes_b (io_serdes_2, tile 1563.84 x 2324.16 at the die SW corner) cannot use N (io_serdes_1 abuts),
so its buses sit on the E face at y 4..259, the farthest point from the pins: 2.9-3.1 mm pin -> port inside a tile whose macro leaves
a 4.1 um strip (no station can be seated), place WNS -2871 ps (3.45 periods).  The plan chain behind the E face (c_W5_bf_01 ft
slots serdes_* along its W edge, 10 stations over 2.1 mm) only carries the data back down to those windows.

Row: (1) phy_serdes_b bus windows += D (D = 238 grid steps = 2056.32 um; E face, same widths and order, top window ends at
2315.3 um < tile top 2324.16).  (2) cbf_q01_s2 (c_W5_bf_01, MX at y 0, local y = 2540.16 - die y) ft slots serdes_tx_tx_flit,
serdes_tx_valid_tx_v (out W) and rx_flit_serdes_rx, rx_v_serdes_rx_valid, tx_up_serdes_up (in W): the W window / in pin moves
by -D (local frame); the chain keeps only the stations nearest the new window (existing legal sites and bit sites, in order),
the fewest with every hop <= LIMIT (380 um).  (3, optional) phy_serdes_b reset.tap_um into the pin-face band.
Cycles: the 3 lanes INTO coll_s (rx_flit, rx_v, tx_up) keep their count: the dropped stations return as lanes[].fixed_cycles
(receiver pad).  The 2 lanes INTO the PHY (coll_s__serdes_tx_{tx_flit,tx_v}_2) end on the bare macro (registered_pins), which
has no flop for a pad (bind EMIT), so they drop the cycles (27 -> 19 on r002g, both equal).  The latency table rows (stations /
fixed / cycles / natural) move with them, so no row is left stale (ISTPRICE / FIXEDCYC / LANE_LATENCY).  --no-pad = drop all.
usage: qc_phyb_window_row.py IN OUT REPORT [--limit UM] [--no-reset-tap]"""
import argparse
import hashlib
import json
import re

D = 238 * 8.64
HY = 2540.16            # c_W5_bf_01 outline height (MX at die y 0): local y = HY - die y
TYPE, NB = "phy_serdes_b", "cbf_q01_s2"
LANE_OF = {"serdes_tx_tx_flit": "coll_s__serdes_tx_tx_flit_2", "serdes_tx_valid_tx_v": "coll_s__serdes_tx_valid_tx_v_2",
           "rx_flit_serdes_rx": "io_serdes_2__rx_flit_serdes_rx", "rx_v_serdes_rx_valid": "io_serdes_2__rx_v_serdes_rx_valid",
           "tx_up_serdes_up": "io_serdes_2__tx_up_serdes_up"}
SLOTS = {"serdes_tx_tx_flit": "tx", "serdes_tx_valid_tx_v": "tx", "rx_flit_serdes_rx": "rx",
         "rx_v_serdes_rx_valid": "rx", "tx_up_serdes_up": "rx"}
BUS_OF = {"serdes_tx_tx_flit": "tx_flit", "serdes_tx_valid_tx_v": "tx_v", "rx_flit_serdes_rx": "rx_flit",
          "rx_v_serdes_rx_valid": "rx_v", "tx_up_serdes_up": "tx_up"}
RESET_TAP_Y = 236 * 8.64


def l1(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def r3(v):
    return round(v, 3)


def slot_geom(s, limit):
    regs = [list(p) for p in s["regs_um"]]
    rows = s["bit_sites_um"]
    assert len(rows) == len(regs) - 1, (s["name"], len(rows), len(regs))
    old_n = len(regs)
    if SLOTS[s["name"]] == "tx":
        ow = s["out_window_um"]
        new_w = [r3(ow[0] - D), r3(ow[1] - D)]
        mid = (0.0, (new_w[0] + new_w[1]) / 2)
        for m in range(1, old_n):
            ch = regs[:m + 1]
            hops = [l1(a, b) for a, b in zip(ch, ch[1:])] + [l1(ch[-1], mid)]
            if max(hops) <= limit:
                break
        else:
            raise AssertionError((s["name"], "no chain within limit"))
        s["out_window_um"] = new_w
        s["regs_um"] = ch
        s["bit_sites_um"] = rows[:m]
    else:
        assert abs(regs[0][0]) < 1e-6, (s["name"], regs[0])
        pin = [0.0, r3(regs[0][1] - D)]
        outw = s["out_window_um"]
        mid = ((outw[0] + outw[1]) / 2, 0.0)
        for n in range(1, old_n):
            ch = [pin] + regs[old_n - n:]
            hops = [l1(a, b) for a, b in zip(ch, ch[1:])] + [l1(ch[-1], mid)]
            if max(hops) <= limit:
                break
        else:
            raise AssertionError((s["name"], "no chain within limit"))
        s["regs_um"] = ch
        s["bit_sites_um"] = rows[old_n - n - 1:]
    s["stations"] = len(s["regs_um"])
    return old_n, s["stations"], round(max(hops), 1)


def price(q, lid, dropped, pad):
    """move the lane and its latency row by `dropped` removed ft stations: padded = fixed += dropped (cycles unchanged),
    else cycles / natural -= dropped"""
    ln = [x for x in q["lanes"] if x["id"] == lid]
    assert len(ln) == 1, lid
    r = q["latency"]["lanes"][lid]
    r["stations"] -= dropped
    if pad:
        ln[0]["fixed_cycles"] = int(ln[0].get("fixed_cycles", 0)) + dropped
        r["fixed"] = int(r.get("fixed", 0)) + dropped
    else:
        r["cycles"] -= dropped
        r["natural"] -= dropped
    assert r["stations"] >= 0, (lid, r)
    return {k: r[k] for k in ("cycles", "stations", "fixed", "natural")}


def retap_banks(t, old_regs):
    """reset.bank_taps names one bank per ft station (u_ft_<slot>_o_<k> at regs_um[k]); the shortened chains rename and drop
    stations.  Every new station takes the tap of the nearest old station of its slot (a kept station keeps its own tap).
    -> (banks before, banks after)"""
    rows = t["reset"].get("bank_taps") or []
    new_regs = {x["name"]: x["regs_um"] for x in t["ft_slots"] if x["name"] in old_regs}
    old_tap = {}
    for row in rows:
        keep = []
        for sink in row["sinks"]:
            m = re.fullmatch(r"u_ft_(\w+?)_o_(\d+)", sink)
            if m and m.group(1) in old_regs:
                old_tap[(m.group(1), int(m.group(2)))] = row["tap"]
            else:
                keep.append(sink)
        row["sinks"] = keep
    bytap = {row["tap"]: row for row in rows}
    n = 0
    for name, regs in new_regs.items():
        have = [k for sl, k in old_tap if sl == name]
        if not have:
            continue
        for j, xy in enumerate(regs):
            i = min(have, key=lambda k: (l1(old_regs[name][k], xy), k))
            bytap[old_tap[(name, i)]]["sinks"].append("u_ft_%s_o_%d" % (name, j))
            n += 1
    if rows:
        t["reset"]["bank_taps"] = [row for row in rows if row["sinks"]]
    return len(old_tap), n


def apply(q, limit=380.0, reset_tap=True, pad=True):
    pt = q["partition_types"]
    rep = {"D_um": D, "limit_um": limit, "slots": {}, "buses": {}}
    p = pt[TYPE]
    for b in p["buses"]:
        w = b["window_um"]
        b["window_um"] = [r3(w[0] + D), r3(w[1] + D)]
        assert b["window_um"][1] < p["outline_um"][1] - 4.0, b["name"]
        rep["buses"][b["name"]] = {"old": w, "new": b["window_um"]}
    if reset_tap:
        old = list(p["reset"]["tap_um"])
        p["reset"]["tap_um"] = [old[0], r3(RESET_TAP_Y)]
        rep["reset_tap"] = {"old": old, "new": p["reset"]["tap_um"]}
    got = set()
    rep["latency"] = {}
    old_regs = {s["name"]: [list(x) for x in s["regs_um"]] for s in pt[NB]["ft_slots"] if s["name"] in SLOTS}
    for s in pt[NB]["ft_slots"]:
        if s["name"] in SLOTS:
            got.add(s["name"])
            o, n, wh = slot_geom(s, limit)
            rep["latency"][LANE_OF[s["name"]]] = price(q, LANE_OF[s["name"]], o - n, pad and SLOTS[s["name"]] == "rx")
            rep["slots"][s["name"]] = {"stations_old": o, "stations_new": n, "worst_hop_um": wh,
                                       "out_window_um": s["out_window_um"], "in_pin": s["regs_um"][0]}
    assert got == set(SLOTS), got
    if "reset" in pt[NB]:
        rep["bank_taps_old_new"] = retap_banks(pt[NB], old_regs)
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("rep")
    ap.add_argument("--limit", type=float, default=380.0)
    ap.add_argument("--no-reset-tap", action="store_true")
    ap.add_argument("--no-pad", action="store_true")
    a = ap.parse_args()
    raw = open(a.src, "rb").read()
    q = json.loads(raw)
    rep = {"row": "PHYB-WINDOW", "base_sha256": hashlib.sha256(raw).hexdigest()}
    rep.update(apply(q, a.limit, not a.no_reset_tap, not a.no_pad))
    json.dump(q, open(a.dst, "w"), indent=1, ensure_ascii=False)
    open(a.dst, "a").write("\n")
    json.dump(rep, open(a.rep, "w"), indent=1)
    print("PHYB-WINDOW", {k: (v["stations_old"], v["stations_new"]) for k, v in rep["slots"].items()})


if __name__ == "__main__":
    main()
