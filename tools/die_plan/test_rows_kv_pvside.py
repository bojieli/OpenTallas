"""KV-AREA-PVTILE side-by-side targets on a small synthetic type: pairs in two rows beside each other with the pin faces towards the
join, the join-face W pair west and E pair east, landing cores off every pin face, nothing overlapping or outside the outline."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvside as R  # noqa: E402


def _core(inst, mod, x, y, w, h, orient="R0"):
    return dict(inst=inst, module=mod, origin_um=[x, y], outline_um=[w, h], orient=orient)


def _type(W=2160.0):
    cores, links = [], {}
    for g, (x, jx) in dict(g1=(51.84, 164.16), g3=(1765.104, 1883.52)).items():
        for i, (y, o, f) in enumerate(((43.2, "R180", "S"), (336.96, "R180", "W"), (1097.28, "R180", "N"), (803.52, "MY", "E"))):
            cores.append(_core(f"{g}_p{i}", "kv3_pv_pair", x, y, 380.16, 190.08, o))
            links[f"{g}_p{i}"] = (f"{g}_j", f)
        cores.append(_core(f"{g}_j", "ot_qwen_tp8_pv_join_t", jx, 604.8, 172.8, 172.8))
    cores.append(_core("cl_join", "kv_cland_w257_ew", 1831.68, 604.8, 41.04, 59.616, "MY"))
    cores.append(_core("cl_face", "kv_cland_w259_ns", 8.64, 241.92, 46.656, 49.68))
    cores.append(_core("cl_pair", "kv_cland_w259_ns", 440.64, 103.68, 46.656, 49.68))
    return dict(outline_um=[W, 1520.64], hard_cores=cores), links


def _apply(t, move, flip):
    out = {}
    for h in t["hard_cores"]:
        o = h.get("orient", "R0")
        out[h["inst"]] = (R._box(h, move.get(h["inst"])), R._orient_after(h, flip), h)
        assert o
    return out


def test_side_by_side():
    t, links = _type()
    move, flip, _ = R.targets(t, links)
    got = _apply(t, move, flip)
    assert move["g1_p1"] == [95.04, 172.8] and move["g1_p0"] == [596.16, 172.8]      # W-face pair west
    assert move["g1_p2"] == [95.04, 1019.52] and move["g1_p3"] == [596.16, 1019.52]  # E-face pair east
    assert move["g1_j"] == [449.28, 604.8] and move["g3_j"] == [1537.92, 604.8]
    assert got["g3_p3"][0][2] == pytest.approx(2064.96)
    assert flip == {"g1_p2": "MX", "g3_p2": "MX"}                                      # upper pairs that faced up
    for i, (box, o, h) in got.items():
        if h["module"] != "kv3_pv_pair":
            continue
        assert R.pin_faces(h, o) == ("N" if box[1] < 604.8 else "S")
    names = list(got)
    for i, a in enumerate(names):
        box, o, h = got[a]
        assert 0 <= box[0] and box[2] <= 2160.0 and 0 <= box[1] and box[3] <= 1520.64, a
        for b in names[i + 1:]:
            assert not R._hit(box, got[b][0]), (a, b)
        if h["module"] == "kv3_pv_pair" or "join" in h["module"]:
            ko = R.keepout(box, R.pin_faces(h, o), side=0.0)
            for b in names:
                if b != a:
                    assert not R._hit(ko, got[b][0]), (a, b)


def test_not_widened():
    t, links = _type(W=1080.0)
    with pytest.raises(SystemExit):
        R.targets(t, links)


def test_groups_without_links():
    t, _ = _type()
    assert [(j["inst"], len(p)) for j, p in R.groups_of(t["hard_cores"])] == [("g1_j", 4), ("g3_j", 4)]


def test_ft_cells_pins_and_windows():
    t, _ = _type()
    t["ft_slots"] = [dict(name="ft0", in_face="S", out_face="N", out_window_um=None, bit_site_cell_um=[1.404, 0.27],
                          bit_sites_um=[[[51.0, 100.0]]], regs_um=[[51.0, 0.0], [51.0, 100.0]])]
    assert R.clear_ft_cells(t) == 1                       # the cell's right end reached into g1_p0 (x 51.84)
    q = t["ft_slots"][0]["bit_sites_um"][0][0]
    assert q[0] + 1.404 <= 51.84 and t["ft_slots"][0]["regs_um"][1][0] == pytest.approx(q[0])
    raw = dict(partition_types=dict(x=t))
    filled = R.fill_windows(raw, ["x"])
    assert [(k, had) for _n, _i, k, had in filled] == [("in_window_um", False), ("out_window_um", True)]
    t0 = dict(clock=dict(landing_contract=dict(pins=[dict(name="cland_rstart_out", xy_um=[1000.0, 756.0])])))
    t1 = dict(outline_um=[2160.0, 1520.64], hard_cores=[],
              clock=dict(landing_contract=dict(pins=[dict(name="cland_rstart_out", xy_um=[800.0, 700.0])])))
    assert R.restore_collector_pins(t0, t1) == 1 and t1["clock"]["landing_contract"]["pins"][0]["xy_um"] == [1000.0, 756.0]


def test_selpipe_install_refuses(tmp_path):
    f = tmp_path / "x.sv"
    f.write_text("not the drop-in")
    with pytest.raises(SystemExit):
        R.selpipe_install(tmp_path, f)


def _grid(v, step):
    return abs((v - 4.32) / step - round((v - 4.32) / step)) < 1e-3


def test_ft_sites_snap_to_grid_without_overlap():
    t, _ = _type()
    t["ft_slots"] = [dict(name="ft0", bit_site_cell_um=[1.404, 0.27],
                          bit_sites_um=[[[20.0, 100.0]], [[20.01, 100.02]], [[21.0, 100.0]]])]
    assert R.snap_ft_sites(t) == (3, 3)
    q = [st[0] for st in t["ft_slots"][0]["bit_sites_um"]]
    assert all(_grid(x, 0.054) and _grid(y, 0.27) for x, y in q)
    for i, a in enumerate(q):
        for b in q[i + 1:]:
            assert abs(a[0] - b[0]) >= 1.404 - 1e-6 or abs(a[1] - b[1]) >= 0.27 - 1e-6
    assert R.snap_ft_sites(t) == (0, 3)


def test_pinface_bands_carved_around_landing_bands():
    t, links = _type()
    move, flip, _ = R.targets(t, links)
    for h in t["hard_cores"]:
        h["orient"] = R._orient_after(h, flip)
        h["origin_um"] = move.get(h["inst"], h["origin_um"])
    land = [200.0, 362.0, 230.0, 380.0]                      # on the top (pin) face of g1_p1
    t["clock"] = dict(landing_contract=dict(bands=dict(ft0_i=dict(rect_um=land))))
    bands = R.pinface_bands(t)
    assert bands and all(not R._hit(b[:4], land) for b in bands) and all(b[4] == 35 for b in bands)
    y = [b for b in bands if b[1] == pytest.approx(362.88) and b[0] < 480]
    assert sorted((b[0], b[2]) for b in y) == [(95.04, 199.0), (231.0, 475.2)]


def test_row_emits_no_repeater_bays():
    """die repeater bays are the die's deliverable (die_bays.py, OT_GEN_DIE_BAYS): the row's own M2-M9 keep-outs cost GRT overflow
    and failed the placed-in-rows check on the v12e probe"""
    src = (Path(__file__).resolve().parent / "rows_kv_pvside.py").read_text()
    assert not hasattr(R, "reserve_bays") and "reserved_sites_um" not in src
