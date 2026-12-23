"""QC-CB-GEN-1115 strap_sites.py: tile_id strap ports sited on the pin face of the tile they feed."""
import strap_sites as SS


def test_crosses_same_test_as_the_kit_check():
    tile = [(86.4, 69.1, 544.3, 1226.9)]
    assert SS.crosses((630.0, 1300.0), (86.5, 1970.0), [(86.4, 1304.6, 544.3, 2462.4)])      # port -> far W-face pin over t23
    assert not SS.crosses((630.0, 1300.0), (544.2, 700.0), [(86.4, 1304.6, 544.3, 2462.4)])  # near, off the tile
    assert not SS.crosses((100, 100), (200, 100), tile)                                       # short
    assert not SS.crosses((10, 640), (40, 640), tile)                                         # outside any macro


def test_placed_pin_uses_the_plan_orientation():
    core = dict(origin_um=[86.4, 1304.64], outline_um=[457.92, 1157.76], orient="MY", track_offset_um=[0.0, 0.012])
    x, y = SS._placed(core, dict(x=457.824, y=665.004))
    assert abs(x - (86.4 + 0.096)) < 1e-6 and abs(y - (1304.64 + 0.012 + 665.004)) < 1e-6      # E-face pin of an MY tile sits on its W face


def test_declared_interior_skips_tile_id_and_reads_other_pins():
    t = dict(count_straps=[dict(name="strap_u_t_2_3_tile_id", sites_um=[[1, 1]]), dict(name="strap_ca_pad", sites_um=[[5.0, 6.0]])],
             clock=dict(taps=[dict(xy=[7, 8])], landing_contract=dict(pins=[dict(xy_um=[9, 10])])))
    assert sorted(SS._declared_interior(t)) == [(5.0, 6.0), (7.0, 8.0), (9.0, 10.0)]


def test_native_count_sites_move_only_measured_opposite_bits():
    from types import SimpleNamespace

    name = "strap_ca_k_ft0_i"
    t = {"outline_um": [100, 100], "count_straps": [
        {"name": name, "width": 2, "layer": "M7", "sites_um": [[20, 4.32], [22.16, 4.32]]}],
        "clock": {"keepouts_um": [[18, 88, 22, 92]]}}
    P = SimpleNamespace(types={"io": t}, layers={})
    census = {f"{name}[0]": ((20, 4.32), [(20, 90)]), f"{name}[1]": ((22.16, 4.32), [(22.16, 20)])}
    rows, skipped = SS.site_placed_count_straps(P, "io", census)
    assert not skipped
    row = rows[name]
    assert row["moved_bits"] == [0]
    assert row["sites_um"][1] == [22.16, 4.32]
    x, y = row["sites_um"][0]
    assert not (18 <= x <= 22 and 88 <= y <= 92)
    assert row["max_after_um"] < 10
    assert t["count_straps"][0]["sites_um"][0] == [20, 4.32]


def test_landing_count_straps_move_next_to_the_ring_they_feed():
    """CB-STRAP-HOME-1203: a count strap tied at the die centre that feeds a ring behind a tile is re-sited; a near one stays"""
    from types import SimpleNamespace

    t = {"outline_um": [1235.52, 2540.16],
         "hard_cores": [dict(inst="u_t22", origin_um=[77.76, 69.12], outline_um=[457.92, 1157.76])],
         "count_straps": [{"name": "strap_ca_k_na_i22", "width": 2, "layer": "M5",
                           "sites_um": [[622.104, 1304.64], [613.464, 1308.96]]},
                          {"name": "strap_ca_k_up", "width": 1, "layer": "M5", "sites_um": [[600.0, 1320.0]]}],
         "clock": {"landing_contract": {"bands": {"na_i22": {"rect_um": [19.44, 17.28, 71.28, 106.128]},
                                                  "up": {"rect_um": [590.0, 1200.0, 640.0, 1290.0]}}}}}
    P = SimpleNamespace(types={"cb": t}, layers={})
    import landing_contract as LC
    snap, LC.on_track = LC.on_track, lambda P_, layer, x, y: (x, y)
    try:
        census = SS.landing_count_census(P, "cb")
        rows, skipped = SS.site_placed_count_straps(P, "cb", census, far_over_macro=True)
    finally:
        LC.on_track = snap
    assert not skipped
    assert list(rows) == ["strap_ca_k_na_i22"]
    assert rows["strap_ca_k_na_i22"]["moved_bits"] == [0, 1]
    assert rows["strap_ca_k_na_i22"]["max_before_um"] > 1700 and rows["strap_ca_k_na_i22"]["max_after_um"] < 100


def _with_core(P, tn):
    w, h = P.types[tn]["outline_um"]
    P.types[tn]["hard_cores"] = [dict(inst="u_core", origin_um=[0.0, 0.0], outline_um=[w, h / 2])]
    return w, h


def test_site_on_core_is_moved_clear_of_core_and_halo():
    # IDSTRAP-HALO: plan sites inside a core footprint + halo move to the nearest free point; clear sites keep their bytes
    P, tn = plan()
    w, h = _with_core(P, tn)
    P.types[tn]["id_straps"][0]["sites_um"] = [[10.0, 4.32], [20.0, h - 4.32], [30.0, h - 4.32]]
    sps = G.strap_pin_sites(P, tn)
    halo = S.TAP_CLEAR_UM
    for _, _, x, y in sps:
        assert y >= h / 2 + halo - 0.05 and 0 < x < w and 0 < y < h
    assert [round(v, 1) for v in sps[1][2:] + sps[2][2:]] == [round(v, 1) for v in (20.0, h - 4.32, 30.0, h - 4.32)]  # clear sites stay (track snap only)
    assert len({(x, y) for _, _, x, y in sps}) == 3
    io = G.io_tcl(P, tn, G.type_pins(P, tn))
    assert "strap_id[0]" in io


def test_no_free_site_is_an_error():
    P, tn = plan()
    w, h = P.types[tn]["outline_um"]
    P.types[tn]["hard_cores"] = [dict(inst="u_core", origin_um=[0.0, 0.0], outline_um=[w, h])]
    with pytest.raises(ValueError, match="no legal"):
        G.strap_pin_sites(P, tn)
