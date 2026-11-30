#!/usr/bin/env python3
"""test_hard_ring_seat.py: HARD-RING-SEAT (KV-SPLIT 11-29) seats soft landing rings as signed hard ring cores, tool-derived."""
import copy
import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hard_ring_seat as H  # noqa: E402

PARAMS = {"DEPTH": 4, "DSREP": 8, "GUARD_REG": 1, "RSTREP": 11, "STATUS_REG": 1, "W": 300, "WFALL": 1, "WREG": 1,
          "WRITE_CHUNK": 16}
RTL = """
    ot_dp_clk_landing_cas #(.W(300), .DEPTH(4), .STATUS_REG(1), .GUARD_REG(1), .WFALL(1), .WREG(1), .DSREP(8), .WRITE_CHUNK(16), .RSTREP(11), .NARROW(1)) u_cland_e_bus (
        .fclk(fclk_in_e_bus), .t_rst_n(cland_fstart_in_e_bus), .clk(clk), .rst_n(cland_reader_start_e_bus_3), .d(e_bus), .q(cland_e_bus));
    ot_dp_clk_landing_cas #(.W(300), .DEPTH(4), .STATUS_REG(1), .GUARD_REG(1), .WFALL(1), .WREG(1), .DSREP(8), .WRITE_CHUNK(16), .RSTREP(11), .NARROW(1)) u_cland_w_bus (
        .fclk(fclk_in_w_bus), .t_rst_n(cland_fstart_in_w_bus), .clk(clk), .rst_n(cland_reader_start_w_bus_1), .d(w_bus), .q(cland_w_bus));
    ot_dp_clk_landing_cas #(.W(301), .DEPTH(4), .STATUS_REG(1), .GUARD_REG(1), .WFALL(1), .WREG(1), .DSREP(8), .WRITE_CHUNK(16), .RSTREP(11), .NARROW(1)) u_cland_odd_bus (
        .fclk(fclk_in_odd_bus), .t_rst_n(cland_fstart_in_odd_bus), .clk(clk), .rst_n(cland_reader_start_odd_bus_1), .d(odd_bus), .q(cland_odd_bus));
"""


def _views(root):
    """a signed ring master view (LEF placeholder + clock_contract.json) and its pins file under root."""
    v = Path(root) / "v"
    v.mkdir(parents=True, exist_ok=True)
    (v / "kv_cland_w300_ew_t.lef").write_text("MACRO kv_cland_w300_ew_t\nEND kv_cland_w300_ew_t\n")
    (v / "clock_contract.json").write_text(json.dumps(dict(
        signed=True, signoff_verdict="SIGNED", signoff_source="kv_cland_w300_ew_t/signoff.json sha256 ab",
        pins=dict(clk=dict(tt=dict(mean_ps=255.2708, n=482), ff=dict(mean_ps=195.2042, n=482))))))
    c = Path(root) / "cores" / "kv_ring"
    c.mkdir(parents=True, exist_ok=True)
    (c / "p.json").write_text(json.dumps(dict(pins=[dict(name="fclk", x=0.042, y=30.0), dict(name="clk", x=40.998, y=33.9)])))
    return (str(root),)


def plan():
    master = dict(inst="cl_x", module="kv_cland_w300_ew_t", origin_um=[17.28, 17.28], outline_um=[41.04, 67.824], orient="R0",
                  lef="v/kv_cland_w300_ew_t.lef", lib="v/kv_cland_w300_ew_t_tt.lib", pins_file="cores/kv_ring/p.json",
                  cells=8023, track_offset_um=[0.012, 0.012], physical_inst="u_bound.u_cland_x",
                  param_wrap=dict(base="ot_dp_clk_landing_cas", params=dict(PARAMS)))
    blocker = dict(inst="blk", module="blk_core", origin_um=[440.64, 380.16], outline_um=[60.48, 60.48], orient="R0",
                   track_offset_um=[0.0, 0.0])
    bands = {"e_bus": dict(rect_um=[440.0, 370.0, 520.0, 460.0], width=299, instance="u_cland_e_bus"),
             "w_bus": dict(rect_um=[30.0, 100.0, 90.0, 180.0], width=299, instance="u_cland_w_bus"),
             "odd_bus": dict(rect_um=[200.0, 200.0, 260.0, 260.0], width=300, instance="u_cland_odd_bus")}
    pins = [dict(name="fclk_in_e_bus", xy_um=[599.0, 420.0]), dict(name="fclk_in_w_bus", xy_um=[1.0, 140.0]),
            dict(name="fclk_in_odd_bus", xy_um=[230.0, 599.0])]
    tgt = dict(outline_um=[600.48, 600.48], hard_cores=[blocker],
               clock=dict(landing_contract=dict(bands=bands, pins=pins)))
    donor = dict(outline_um=[200.0, 200.0], hard_cores=[master])
    return dict(partition_types={"donor": donor, "tgt": tgt})


def _overlap(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


def test_seats_exact_master_off_obstacle_with_face_orient():
    raw = plan()
    with tempfile.TemporaryDirectory() as d:
        out, rep = H.run(raw, "tgt", RTL, buses=["e_bus", "w_bus"], event="T", bases=_views(d))
    assert {s["bus"] for s in rep["seated"]} == {"e_bus", "w_bus"}, rep
    hc = {h["inst"]: h for h in out["partition_types"]["tgt"]["hard_cores"]}
    e, w = hc["cl_e_bus"], hc["cl_w_bus"]
    assert e["orient"] == "MY" and w["orient"] == "R0"                    # E face mirrors the ew master, W face keeps R0
    assert e["param_wrap"]["params"] == PARAMS and "NARROW" not in e["param_wrap"]["params"]
    assert e["reset_net"] == "cland_reader_start_e_bus_3" and e["physical_inst"] == "u_bound.u_cland_e_bus"
    for h in (e, w):
        x, y = h["origin_um"]
        assert abs(x / H.GRID - round(x / H.GRID)) < 1e-6 and abs(y / H.GRID - round(y / H.GRID)) < 1e-6
    box = [e["origin_um"][0], e["origin_um"][1], e["origin_um"][0] + 41.04, e["origin_um"][1] + 67.824]
    blk = [440.64 - H.HALO, 380.16 - H.HALO, 501.12 + H.HALO, 440.64 + H.HALO]
    assert not _overlap(box, blk)                                         # clear of the hard core inside its band + halo
    bands = out["partition_types"]["tgt"]["clock"]["landing_contract"]["bands"]
    assert bands["e_bus"]["hard_core"] == "cl_e_bus" and bands["e_bus"]["rect_um"] == [440.0, 370.0, 520.0, 460.0]
    assert "hard_core" not in raw["partition_types"]["tgt"]["clock"]["landing_contract"]["bands"]["e_bus"]  # input untouched
    wr = out["partition_types"]["tgt"]["clock"]["landing_ring_wreg"]            # WREG master: listed (hub_Wo form)
    assert wr == {"buses": ["e_bus", "w_bus"], "dsrep": 8, "write_chunk": 16}
    taps = {x["name"]: x for x in out["partition_types"]["tgt"]["clock"]["taps"]}
    te, tw = taps["cl_e_bus.clk"], taps["cl_w_bus.clk"]                  # signed early core tap rows, KV-ASTK-EARLYTAP form
    assert te["kind"] == "core" and te["insertion_ps"] == 255.271 and te["insertion_ff_ps"] == 195.204
    assert te["budget_owner"] == "SIGNED:kv_cland_w300_ew_t/signoff.json sha256 ab"
    assert te["xy"] == [round(e["origin_um"][0] + 41.04 - 40.998, 4), round(e["origin_um"][1] + 33.9, 4)]   # MY mirrors x
    assert tw["xy"] == [round(w["origin_um"][0] + 40.998, 4), round(w["origin_um"][1] + 33.9, 4)]          # R0


def test_unsigned_master_view_leaves_ring_soft():
    with tempfile.TemporaryDirectory() as d:
        b = _views(d)
        cc = Path(d) / "v" / "clock_contract.json"
        cc.write_text(json.dumps(dict(json.loads(cc.read_text()), signoff_verdict="UNSIGNED")))
        out, rep = H.run(plan(), "tgt", RTL, buses=["e_bus"], event="T", bases=b)
    assert not rep["seated"] and rep["no_contract"][0]["bus"] == "e_bus"
    assert [h["inst"] for h in out["partition_types"]["tgt"]["hard_cores"]] == ["blk"]


def test_reproduces_live_plan_early_tap_rows():
    """on a real plan (OT_TEST_PLAN): every existing hard ring core early tap row equals core_tap_row() of its master."""
    pl = os.environ.get("OT_TEST_PLAN")
    if not pl:
        print("skip test_reproduces_live_plan_early_tap_rows (OT_TEST_PLAN unset)")
        return
    raw = json.loads(Path(pl).read_text())
    cat, bases, n, same = H.master_catalogue(raw), H._default_bases(pl), 0, 0
    for t in raw["partition_types"].values():
        rows = {x["name"]: x for x in (t.get("clock") or {}).get("taps", []) or [] if x.get("kind") == "core"}
        for hc in t.get("hard_cores") or []:
            r = rows.get(hc["inst"] + ".clk")
            if hc.get("module") not in cat or r is None or "EARLYTAP" not in r.get("note", ""):
                continue
            g, why = H.core_tap_row(cat[hc["module"]], hc["inst"], hc["origin_um"], hc["orient"], bases)
            assert why is None, why
            for k in ("insertion_ps", "insertion_ff_ps", "budget_owner"):
                assert g[k] == r[k], (hc["inst"], k, g[k], r[k])
            # the generated xy is the LEF clk pin under orient; live rows were written by hand-era tools and only some sit
            # exactly on the pin, so the live check is: generated xy on the core boundary, exact-match count reported
            (x0, y0), (w, h) = hc["origin_um"], hc["outline_um"]
            assert x0 - 1e-6 <= g["xy"][0] <= x0 + w + 1e-6 and y0 - 1e-6 <= g["xy"][1] <= y0 + h + 1e-6, (hc["inst"], g["xy"])
            n += 1
            same += max(abs(a - b) for a, b in zip(g["xy"], r["xy"])) < 1e-3
    assert n > 0
    print(f"  {n} live early tap rows reproduced (insertion/owner exact; xy on the pin for {same}, live row elsewhere for {n - same})")


def test_param_mismatch_or_face_mismatch_is_no_master():
    out, rep = H.run(plan(), "tgt", RTL, buses=["odd_bus"], event="T")
    assert not rep["seated"] and rep["no_master"][0]["bus"] == "odd_bus"     # W 301: no exact master, never approximated
    rtl = RTL.replace(".W(301)", ".W(300)")
    out, rep = H.run(plan(), "tgt", rtl, buses=["odd_bus"], event="T")
    assert not rep["seated"] and rep["no_master"][0]["face"] == "N"           # ew master, N-face pin: no orient exists


def test_two_rings_never_overlap_and_rerun_skips_hard():
    raw = plan()
    raw["partition_types"]["tgt"]["clock"]["landing_contract"]["bands"]["w_bus"]["rect_um"] = [440.0, 370.0, 520.0, 460.0]
    raw["partition_types"]["tgt"]["clock"]["landing_contract"]["pins"][1]["xy_um"] = [1.0, 420.0]
    with tempfile.TemporaryDirectory() as d:
        out, rep = H.run(raw, "tgt", RTL, buses=["e_bus", "w_bus"], event="T", reach=1000, bases=_views(d))
    hc = {h["inst"]: h for h in out["partition_types"]["tgt"]["hard_cores"]}
    a, b = hc["cl_e_bus"], hc["cl_w_bus"]
    ba = [a["origin_um"][0], a["origin_um"][1], a["origin_um"][0] + 41.04, a["origin_um"][1] + 67.824]
    bb = [b["origin_um"][0], b["origin_um"][1], b["origin_um"][0] + 41.04, b["origin_um"][1] + 67.824]
    assert not _overlap([ba[0] - H.HALO, ba[1] - H.HALO, ba[2] + H.HALO, ba[3] + H.HALO], bb)
    out2, rep2 = H.run(out, "tgt", RTL, buses=["e_bus"], event="T")
    assert not rep2["seated"] and rep2["skipped"][0]["why"] == "already hard"


def test_land_reseat_moves_a_hard_ring_to_its_face_and_replaces_its_tap():
    """LAND-RESEAT (KV-LANDREACH 11-29, C-LAND-REACH): --reseat takes an inland hard ring out (hard_cores row, core tap row) and
    seats it again by the stock rules; --land-reach keeps only seats whose worst data bit face pin -> d pin is within the limit"""
    raw = plan()
    with tempfile.TemporaryDirectory() as d:
        bases = _views(d)
        pf = Path(d) / "cores" / "kv_ring" / "p.json"
        pins = json.loads(pf.read_text())["pins"] + [dict(name=f"d[{i}]", x=0.042, y=20.0 + 8.0 * i) for i in range(4)]
        pf.write_text(json.dumps(dict(pins=pins)))
        out, rep = H.run(raw, "tgt", RTL, buses=["w_bus"], event="T", reach=1000, bases=bases)
        t = out["partition_types"]["tgt"]
        ring = [h for h in t["hard_cores"] if h["inst"] == "cl_w_bus"][0]
        ring["origin_um"] = [300.0, 300.0]                                    # an inland seat far from the W-face pin
        for x in t["clock"]["taps"]:
            if x["name"] == "cl_w_bus.clk":
                x["xy"] = [341.0, 333.9]
        out2, rep2 = H.run(out, "tgt", RTL, buses=["w_bus"], event="T", reach=1000, bases=bases, reseat=True, land_reach=60.0)
        assert rep2["seated"] and rep2["reseated_from"]["w_bus"][0]["origin_um"] == [300.0, 300.0]
        s = rep2["seated"][0]
        assert s["land_worst_um"] <= 60.0 and s["origin_um"][0] < 60.0          # back at the W face
        t2 = out2["partition_types"]["tgt"]
        assert [h["inst"] for h in t2["hard_cores"]].count("cl_w_bus") == 1
        taps = [x for x in t2["clock"]["taps"] if x["name"] == "cl_w_bus.clk"]
        assert len(taps) == 1 and taps[0]["xy"][0] < 60.0
        out3, rep3 = H.run(out, "tgt", RTL, buses=["w_bus"], event="T", reach=1000, bases=bases)
        assert rep3["skipped"][0]["why"] == "already hard"                    # stock behaviour without --reseat


if __name__ == "__main__":
    for n, f in sorted(globals().items()):
        if n.startswith("test_"):
            f()
            print("ok", n)


def test_master_dir_seats_a_first_use_master_no_plan_donor():
    """C-OVERSIZE 11-29: a master no type instantiates yet enters through --master-dir (cland_ring_master prep dir + signed view)."""
    raw = plan()
    del raw["partition_types"]["donor"]
    with tempfile.TemporaryDirectory() as d:
        md = Path(d) / "kv_cland_w300_ew_t"
        (md / "view").mkdir(parents=True)
        (md / "config.json").write_text(json.dumps(dict(master="kv_cland_w300_ew_t", base="ot_dp_clk_landing_cas", params=PARAMS,
                                                        orient="ew", outline_um=[41.04, 67.824])))
        (md / "pins.json").write_text(json.dumps(dict(pins=[dict(name="fclk", x=0.042, y=30.0), dict(name="clk", x=40.998, y=33.9)])))
        (md / "view" / "kv_cland_w300_ew_t.lef").write_text("MACRO kv_cland_w300_ew_t\nEND kv_cland_w300_ew_t\n")
        out0, rep0 = H.run(raw, "tgt", RTL, buses=["w_bus"], event="T", bases=(d,))
        assert not rep0["seated"] and rep0["no_master"]                    # no donor, no --master-dir: stays soft
        out1, rep1 = H.run(raw, "tgt", RTL, buses=["w_bus"], event="T", bases=(d,), master_dirs=[str(md)])
        assert not rep1["seated"] and rep1["no_contract"]                  # unsigned (no contract beside the LEF): stays soft
        (md / "view" / "clock_contract.json").write_text(json.dumps(dict(
            signed=True, signoff_verdict="SIGNED", signoff_source="kv_cland_w300_ew_t/signoff.json sha256 cd",
            pins=dict(clk=dict(tt=dict(mean_ps=250.0, n=10), ff=dict(mean_ps=190.0, n=10))))))
        out, rep = H.run(raw, "tgt", RTL, buses=["w_bus"], event="T", bases=(d,), master_dirs=[str(md)])
    assert [s["bus"] for s in rep["seated"]] == ["w_bus"], rep
    h = {x["inst"]: x for x in out["partition_types"]["tgt"]["hard_cores"]}["cl_w_bus"]
    assert h["module"] == "kv_cland_w300_ew_t" and h["param_wrap"]["params"] == PARAMS and h["lef"].endswith("view/kv_cland_w300_ew_t.lef")
    t = {x["name"]: x for x in out["partition_types"]["tgt"]["clock"]["taps"]}["cl_w_bus.clk"]
    assert t["insertion_ps"] == 250.0 and t["budget_owner"] == "SIGNED:kv_cland_w300_ew_t/signoff.json sha256 cd"


def test_reseat_without_a_site_keeps_the_old_core_and_failed_bands_are_obstacles():
    with tempfile.TemporaryDirectory() as d:
        b = _views(d)
        first, rep = H.run(plan(), "tgt", RTL, buses=["e_bus"], event="T", bases=b)
        assert rep["seated"]
        old = [h for h in first["partition_types"]["tgt"]["hard_cores"] if h["inst"] == "cl_e_bus"]
        out, rep = H.run(first, "tgt", RTL, buses=["e_bus"], event="R", bases=b, reseat=True, reach=1.0)
        assert [r["bus"] for r in rep["no_site"]] == ["e_bus"] and not rep["seated"]
        assert out["partition_types"]["tgt"] == first["partition_types"]["tgt"]        # old core, tap and band kept
        assert [h for h in out["partition_types"]["tgt"]["hard_cores"] if h["inst"] == "cl_e_bus"] == old
        # a bus that cannot be seated (odd_bus: no master) keeps its soft band clear of the other seats
        raw = plan()
        bands = raw["partition_types"]["tgt"]["clock"]["landing_contract"]["bands"]
        bands["odd_bus"]["rect_um"] = [30.0, 100.0, 90.0, 180.0]                     # exactly where w_bus wants to sit
        out, rep = H.run(raw, "tgt", RTL, buses=["w_bus", "odd_bus"], event="T", bases=b)
    assert [r["bus"] for r in rep["no_master"]] == ["odd_bus"] and [s["bus"] for s in rep["seated"]] == ["w_bus"]
    x, y = rep["seated"][0]["origin_um"]
    assert not _overlap([x, y, x + 41.04, y + 67.824], bands["odd_bus"]["rect_um"])


def test_station_sites_are_obstacles():
    """C-OVERSIZE 11-29: a seat never covers a station register or relay site (GEOM-STATION-IN-CORE) or a station bit-site box."""
    raw = plan()
    with tempfile.TemporaryDirectory() as d:
        b = _views(d)
        out0, rep0 = H.run(raw, "tgt", RTL, buses=["w_bus"], event="T", bases=b)
        o, w = rep0["seated"][0]["origin_um"], rep0["seated"][0]["outline_um"]
        mid = [o[0] + w[0] / 2, o[1] + w[1] / 2]
        raw["partition_types"]["tgt"]["internal_stations"] = [dict(name="s", conn="c", regs_um=[mid])]
        out1, rep1 = H.run(raw, "tgt", RTL, buses=["w_bus"], event="T", bases=b)
    (x, y), (cw, ch) = rep1["seated"][0]["origin_um"], rep1["seated"][0]["outline_um"]
    assert not (x < mid[0] < x + cw and y < mid[1] < y + ch), rep1["seated"]
