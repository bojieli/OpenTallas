"""unit tests for street_lanes.py (C-STREET-LANES, QC-R3-STREET 11-29): pure-geometry parts, no plan file."""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import street_lanes as SL  # noqa: E402


def _chain(conn, bits, leaf, frm=(0.0, 100.0), to=None, regs=2, **kw):
    e = dict(conn=conn, bits=bits, bit_route="per_bit", leaf_um=list(leaf), from_um=list(frm), to_um=list(to or leaf),
             regs_um=[[10.0 * k, 10.0] for k in range(regs)])
    e.update(kw)
    return e


def _pins(buses):
    """pins_by_bus shape: {bus: {bit: (x, y, face)}}, W-face pins at x=0 spread in y"""
    return {b: {i: (0.0, y0 + i * 0.1, "W") for i in range(n)} for b, (n, y0) in buses.items()}


def test_spine_clusters_nearby_leaves_and_needs_heavy_bits():
    t = dict(outline_um=[600, 1800], buses=[dict(name=f"b{i}", face="W", dir="in") for i in range(4)],
             internal_stations=[_chain(f"bus:b{i}", 2000, (300 + 10 * i, 900)) for i in range(4)])
    at = _pins({f"b{i}": (50, 100 + 300 * i) for i in range(4)})
    sp = SL.spines(t, at)
    assert len(sp) == 1 and sp[0][4] == 8000 and sp[0][2] == "x"
    assert SL.spines(t, at, heavy=9000) == []
    t["internal_stations"][0]["leg_order"] = "channel"       # a channel chain no longer stacks
    assert SL.spines(t, at)[0][4] == 6000


def test_street_bands_cover_corners():
    t = dict(outline_um=[600, 1800], hard_cores=[dict(origin_um=[300, 1000], outline_um=[200, 500])])
    bands = dict(SL.street_bands(t))
    n = bands["street:core0.N"]
    assert n[0] == 300 - SL.EDGE_D and n[2] == 500 + SL.EDGE_D and n[1] == 1500
    w = bands["street:core0.W"]
    assert w[1] == 1000 - SL.EDGE_D and w[3] == 1500 + SL.EDGE_D


def test_sibling_form_exact_key_same_family_only():
    a = _chain("bus:x", 512, (300, 900))
    b = dict(a, leg_order="channel", channel_um=[200.0, 251.2])
    c = dict(a, leg_order="channel", channel_um=[10.0, 61.2])
    d = dict(a, regs_um=a["regs_um"] + [[1, 1]], leg_order="channel", channel_um=[1.0, 2.0])   # other station count
    P = SimpleNamespace(types={"sle_fw_v2__clA": dict(internal_stations=[a]),
                               "sle_fw_v2__clB": dict(internal_stations=[b]),
                               "slw_fw_v2__clC": dict(internal_stations=[c]),
                               "sle_fw_v1__clD": dict(internal_stations=[d])})
    sib, form = SL.sibling_form(P, "sle_fw_v2__clA")
    assert sib == "sle_fw_v2__clB" and list(form.values())[0]["channel_um"] == [200.0, 251.2]


def test_entry_ops_whole_entry_replace():
    before = dict(internal_stations=[dict(conn="bus:x", bits=4)], ft_slots=[dict(name="s", regs_um=[[0, 0]])])
    after = dict(internal_stations=[dict(conn="bus:x", bits=4, leg_order="channel", channel_um=[1, 2])],
                 ft_slots=[dict(name="s", regs_um=[[0, 0]])])
    ops = SL.entry_ops("T", before, after)
    assert len(ops) == 1 and ops[0]["path"] == "/partition_types/T/internal_stations/0"
    assert ops[0]["old"] == before["internal_stations"][0] and ops[0]["value"]["leg_order"] == "channel"


def test_destackable_excludes_core_and_explicit_sites():
    assert SL._destackable(_chain("bus:x", 64, (1, 1)))
    assert not SL._destackable(_chain("bus:x", 64, (1, 1), core="u_core"))
    assert not SL._destackable(_chain("bus:x", 64, (1, 1), bit_sites_um=[[[0, 0]]]))
    assert not SL._destackable(_chain("bus:x", 8, (1, 1)))


def test_band_paths_spread_shared_leaf_leg():
    """LEAFLEG band: every bit gets its own row on the leaf leg, rows span bits / BAND_BITS_PER_UM, pins and leaf kept"""
    nb = 1088
    t = dict(outline_um=[622.08, 1831.68])
    e = dict(conn="bus:st_eo", leaf_um=[609.0, 1458.0], leg_order="channel", channel_um=[8.0, 116.7], regs_um=[[0, 0]] * 6)
    bat = {b: (0.0, 735.0 + b * 0.17, "W") for b in range(nb)}
    paths, hb = SL.band_paths(t, e, bat, "W")
    rows = sorted(p[2][1] for p in paths.values())
    assert abs(hb - nb / SL.BAND_BITS_PER_UM) < 1e-6
    assert len(set(round(r, 6) for r in rows)) == nb and rows[-1] - rows[0] <= hb
    assert all(p[0] == (0.0, bat[b][1]) and p[-1] == (609.0, 1458.0) for b, p in paths.items())


def test_thin_ranks_needs_heavy_slot():
    assert SL.thin_ranks(dict(ft_slots=[dict(name="s", width=100, bit_sites_um=[[[0, 0]] * 101])]), {}) == []


def test_move_cores_refuses_overlap():
    t = dict(outline_um=[600, 600], hard_cores=[dict(inst="a", origin_um=[100, 100], outline_um=[100, 100], halo_um=4.32),
                                                 dict(inst="b", origin_um=[230, 100], outline_um=[100, 100], halo_um=4.32)])
    try:
        SL.move_cores(None, "T", t, "^a$", 4.32 * 6, [])
    except SystemExit as ex:
        assert "meets" in str(ex)
    else:
        raise AssertionError("overlap not refused")
    t["hard_cores"][1]["origin_um"] = [300, 100]
    log = []
    SL.move_cores(None, "T", t, "^a$", 4.32 * 6, log)
    assert t["hard_cores"][0]["origin_um"] == [125.92, 100] and log[0]["rule"] == "MOVE"


def test_move_cores_sweeps_own_halo_ring():
    """B1: a relay in the moved core's own old east keep-off ring moves with the core, never ends inside its body"""
    t = dict(outline_um=[600, 600], hard_cores=[dict(inst="a", origin_um=[100, 100], outline_um=[100, 100], halo_um=4.32)],
             relay_sites={"r_ring": [206.0, 150.0], "r_far": [400.0, 150.0]})
    SL.move_cores(None, "T", t, "^a$", 4.32 * 6, [])
    x = t["relay_sites"]["r_ring"][0]
    assert x > 100 + 25.92 + 100 + 4.32 and t["relay_sites"]["r_far"] == [400.0, 150.0]


def test_move_cores_refuses_long_relay_hop():
    """B2: a swept relay that ends > max(base hop, KIT_LIMIT - 3) from its chain neighbour refuses the move"""
    t = dict(outline_um=[1200, 600], hard_cores=[dict(inst="a", origin_um=[100, 100], outline_um=[100, 100], halo_um=4.32)],
             relay_sites={"u_x.r[0][0]": [206.0, 150.0], "u_x.r[1][0]": [-190.0, 150.0]})   # 396 um apart before; the swept r[0] moves +25.92 east
    try:
        SL.move_cores(None, "T", t, "^a$", 4.32 * 6, [])
    except SystemExit as ex:
        assert "hops past" in str(ex) and t["hard_cores"][0]["origin_um"] == [100, 100]
    else:
        raise AssertionError("long relay hop not refused")
