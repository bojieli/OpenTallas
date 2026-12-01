"""unit tests for firm_src_seat.py (P-PLAN-RELAY-SOURCE-MISATTRIB, QC-R3-SUL1ST 11-29): pure geometry, no plan file."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import firm_src_seat as F  # noqa: E402


def _type(sites):
    # su_c-like frame: a south macro row with a gap, the out pin on N
    return dict(outline_um=[1226.88, 1399.68], hard_cores=[
        dict(inst="va", origin_um=[43.2, 60.5], outline_um=[250.6, 216.0]),
        dict(inst="vb", origin_um=[319.7, 60.5], outline_um=[250.5, 216.0]),
        dict(inst="pg", origin_um=[43.2, 557.3], outline_um=[259.2, 354.2])], relay_sites=sites)


def test_minimax_centre_is_manhattan_centre():
    c = F.minimax_centre([(0.0, 0.0), (400.0, 0.0), (200.0, 300.0)])
    r = max(F.man(c, p) for p in [(0.0, 0.0), (400.0, 0.0), (200.0, 300.0)])
    assert r <= 350.0 + 1e-6


def test_route_avoids_cores():
    t = _type({})
    boxes = F.core_boxes(t, F.HALO)
    poly = F.route(1226.88, 1399.68, boxes, (306.0, 150.0), (210.0, 1399.68))
    assert poly is not None
    for p, q in zip(poly, poly[1:]):
        for k in range(21):
            x, y = p[0] + (q[0] - p[0]) * k / 20, p[1] + (q[1] - p[1]) * k / 20
            assert not any(b[0] + 1 < x < b[2] - 1 and b[1] + 1 < y < b[3] - 1 for b in boxes), (x, y)


def test_reseat_moves_misattributed_chain_to_its_cone_and_keeps_count():
    # bit 0 planned next to pg (wrong source), its cone sits in the va|vb gap; bit 1 is already right
    sites = {f"u_ist_x_o_{k}.q[0]": [316.0, 640.0 + 150 * k] for k in range(5)}
    sites.update({f"u_ist_x_o_{k}.q[1]": [306.0, 300.0 + 200 * k] for k in range(5)})
    t = _type(sites)
    cone = [dict(bus="x_o", bit=0, srcs=[["a", 300.0, 40.0], ["b", 310.0, 280.0]]),
            dict(bus="x_o", bit=1, srcs=[["c", 306.0, 290.0]])]
    pins = {0: (210.0, 1399.68), 1: (215.0, 1399.68)}
    rs, rows = F.reseat(t, pins, cone, {"x_o"}, 405.0)
    r = {x["bit"]: x for x in rows}
    assert r[0]["result"] == "RESEATED" and 1 not in r
    new = [rs[f"u_ist_x_o_{k}.q[0]"] for k in range(5)]
    assert F.man(new[0], (305.0, 160.0)) < 40.0
    assert len(new) == 5 and r[0]["worst_hop_um"] <= 405.0
    for x, y in new:
        assert not any(b[0] < x < b[2] and b[1] < y < b[3] for b in F.core_boxes(t, 0.0))
    assert rs["u_ist_x_o_0.q[1]"] == [306.0, 300.0]


def test_cone_wider_than_reach_is_kept_unless_src_reach_allows():
    sites = {f"u_ist_x_o_{k}.q[0]": [316.0, 640.0 + 150 * k] for k in range(5)}
    t = _type(sites)
    cone = [dict(bus="x_o", bit=0, srcs=[["a", 20.0, 30.0], ["b", 880.0, 30.0]])]
    pins = {0: (600.0, 1399.68)}
    _, rows = F.reseat(t, pins, cone, {"x_o"}, 405.0)
    assert rows[0]["result"] == "KEPT"
    _, rows = F.reseat(t, pins, cone, {"x_o"}, 405.0, src_reach=450.0)
    assert rows[0]["result"] == "RESEATED"


def test_reseated_sites_are_unique():
    sites = {}
    cone = []
    for b in range(40):
        sites.update({f"u_ist_x_o_{k}.q[{b}]": [316.0, 640.0 + 150 * k] for k in range(5)})
        cone.append(dict(bus="x_o", bit=b, srcs=[["s", 306.0, 160.0]]))
    t = _type(sites)
    pins = {b: (200.0 + b * 0.5, 1399.68) for b in range(40)}
    rs, rows = F.reseat(t, pins, cone, {"x_o"}, 405.0)
    assert sum(r["result"] == "RESEATED" for r in rows) == 40
    pts = [tuple(v) for v in rs.values()]
    assert len(set(pts)) == len(pts)


def test_stations_option_adds_a_station_to_every_bit():
    sites = {}
    cone = []
    for b in range(3):
        sites.update({f"u_ist_x_o_{k}.q[{b}]": [306.0, 300.0 + 300 * k] for k in range(3)})
        cone.append(dict(bus="x_o", bit=b, srcs=[["s", 306.0, 290.0]]))
    t = _type(sites)
    pins = {b: (305.0 + b, 1399.68) for b in range(3)}
    rs, rows = F.reseat(t, pins, cone, {"x_o"}, 405.0, stations={"x_o": 4})
    assert [r["result"] for r in rows] == ["RESEATED"] * 3
    for b in range(3):
        assert all(f"u_ist_x_o_{k}.q[{b}]" in rs for k in range(4))


def test_sites_stay_inside_core_area_less_face_band():
    # a cone at the E edge (soft source next to the E pin window) must not pull station 0 into the face band
    sites = {f"u_ist_x_o_{k}.q[0]": [316.0, 640.0 + 150 * k] for k in range(5)}
    t = _type(sites)
    cone = [dict(bus="x_o", bit=0, srcs=[["s", 1225.0, 450.0]])]
    pins = {0: (1226.88, 1300.0)}
    rs, rows = F.reseat(t, pins, cone, {"x_o"}, 405.0)
    assert rows[0]["result"] == "RESEATED"
    W, H = t["outline_um"]
    for k in range(5):
        x, y = rs[f"u_ist_x_o_{k}.q[0]"]
        assert F.FACE_KEEP - 1e-6 <= x <= W - F.FACE_KEEP + 1e-6 and F.FACE_KEEP - 1e-6 <= y <= H - F.FACE_KEEP + 1e-6


def test_truncated_cone_is_skipped():
    sites = {f"u_ist_x_o_{k}.q[0]": [316.0, 640.0 + 150 * k] for k in range(5)}
    t = _type(sites)
    cone = [dict(bus="x_o", bit=0, truncated=True, srcs=[["s", 306.0, 160.0]])]
    rs, rows = F.reseat(t, {0: (210.0, 1399.68)}, cone, {"x_o"}, 405.0)
    assert rows == [] and rs == sites


def test_station0_scans_for_a_site_within_reach_when_centre_is_blocked():
    # sources around vb: the minimax centre falls inside vb + halo; a legal site within 405 of all exists beside it
    sites = {f"u_ist_x_o_{k}.q[0]": [700.0, 640.0 + 150 * k] for k in range(4)}
    t = _type(sites)
    cone = [dict(bus="x_o", bit=0, srcs=[["a", 330.0, 40.0], ["b", 560.0, 300.0], ["c", 330.0, 300.0]])]
    rs, rows = F.reseat(t, {0: (700.0, 1399.68)}, cone, {"x_o"}, 405.0, fix_hops=True)
    s0 = rs["u_ist_x_o_0.q[0]"]
    assert max(F.man(s0, s[1:]) for s in cone[0]["srcs"]) <= 405.0
    assert not any(b[0] < s0[0] < b[2] and b[1] < s0[1] < b[3] for b in F.core_boxes(t, F.HALO))


def test_alloc_reserves_bank_sites_and_landing_bands():
    t = _type({})
    t["internal_stations"] = [dict(conn="bus:y", bit_sites_um=[[[600.0, 700.0]]], bit_site_cell_um=[1.404, 0.27])]
    t["clock"] = dict(landing_contract=dict(bands=dict(z=dict(rect_um=[800.0, 800.0, 840.0, 840.0]))))
    a = F.make_alloc(t, {})
    q = F.seat_one(a, (600.3, 700.1))
    assert not (600.0 - 0.6 < q[0] < 601.404 + 0.6 and abs(q[1] - 700.135) < 0.2)
    q = F.seat_one(a, (820.0, 820.0))
    assert not (800.0 <= q[0] <= 840.0 and 800.0 <= q[1] <= 840.0)
