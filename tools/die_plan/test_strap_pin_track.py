"""QC-STRAP-TRACK 11-14 (TYPE-QCCOLLN): ID/count strap pin sites are written on their layer track grid.
sle_fw_v1 straps sat half an M5 pitch off track (x 302.4000 vs track 302.424/302.376): DRT-0206 route collapse."""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402
import pytest  # noqa: E402
import schema as S  # noqa: E402

M5 = {"dir": "V", "pitch_um": 0.048, "offset_um": 0.024}


def _plan(sites, layer="M5", layers=None):
    t = {"id_straps": [dict(name="strap_ca_k_rsn_i", width=len(sites), layer=layer, sites_um=sites)]}
    return SimpleNamespace(types={"t": t}, layers={"M5": M5} if layers is None else layers), "t"


def test_half_pitch_off_strap_sites_snap_to_the_m5_track():
    P, tn = _plan([[302.4, 939.4746], [315.36, 939.4746], [319.68, 892.2054]])
    for name, ln, x, y in G.strap_pin_sites(P, tn):
        k = (x - 0.024) / 0.048
        assert abs(k - round(k)) < 1e-6, (name, x)        # on a track
        assert abs(x - {"strap_ca_k_rsn_i[0]": 302.4, "strap_ca_k_rsn_i[1]": 315.36,
                        "strap_ca_k_rsn_i[2]": 319.68}[name]) <= 0.024 + 1e-9   # moved by at most half a pitch
    assert [s[3] for s in G.strap_pin_sites(P, tn)] == [939.4746, 939.4746, 892.2054]   # along-track coordinate kept


def test_on_track_strap_sites_keep_their_bytes():
    P, tn = _plan([[302.424, 10.0], [315.384, 11.5]])
    assert [(s[2], s[3]) for s in G.strap_pin_sites(P, tn)] == [(302.424, 10.0), (315.384, 11.5)]


def test_horizontal_layer_snaps_y_and_unknown_layer_is_unchanged():
    P, tn = _plan([[5.0, 10.02]], layer="M4", layers={"M4": {"dir": "H", "pitch_um": 0.048, "offset_um": 0.024}})
    (_, _, x, y), = G.strap_pin_sites(P, tn)
    assert x == 5.0 and abs((y - 0.024) / 0.048 - round((y - 0.024) / 0.048)) < 1e-6
    P, tn = _plan([[302.4, 9.0]], layers={})
    assert [(s[2], s[3]) for s in G.strap_pin_sites(P, tn)] == [(302.4, 9.0)]


def _core_plan(sites, core_h, w=100.0, h=100.0, halo=S.TAP_CLEAR_UM):
    """A type with one hard core over the bottom `core_h` um of the outline; unknown layer -> no track snap."""
    P, tn = _plan(sites, layers={})
    P.types[tn].update(outline_um=[w, h], hard_cores=[dict(inst="u_core", origin_um=[0.0, 0.0], outline_um=[w, core_h])], idstrap_halo_um=halo)
    return P, tn


def test_site_on_core_is_moved_clear_of_core_and_halo():
    # IDSTRAP-HALO: plan sites inside a core footprint + halo move to the nearest free point; clear sites keep their bytes
    P, tn = _core_plan([[10.0, 4.32], [20.0, 95.68], [30.0, 95.68]], 50.0)
    sps = G.strap_pin_sites(P, tn)
    assert [s[0] for s in sps] == [f"strap_ca_k_rsn_i[{i}]" for i in range(3)]
    for _, _, x, y in sps:
        assert y >= 50.0 + S.TAP_CLEAR_UM - 0.05 and 0 < x < 100.0 and 0 < y < 100.0
    assert [(s[2], s[3]) for s in sps[1:]] == [(20.0, 95.68), (30.0, 95.68)]      # clear sites stay
    assert len({(x, y) for _, _, x, y in sps}) == 3                                # moved site does not collide


def test_no_free_site_is_an_error():
    P, tn = _core_plan([[10.0, 4.32]], 100.0)
    with pytest.raises(ValueError, match="no legal"):
        G.strap_pin_sites(P, tn)


def test_two_blocked_sites_on_the_same_spot_come_out_distinct():
    # IDSTRAP-HALO: the guard records each moved site as taken, so a second blocked site on the same spot cannot reuse it
    P, tn = _core_plan([[10.0, 4.32], [10.0, 4.32], [10.0, 4.32]], 50.0)
    sps = G.strap_pin_sites(P, tn)
    xy = [(x, y) for _, _, x, y in sps]
    assert len(set(xy)) == 3
    for (ax, ay), (bx, by) in ((a, b) for i, a in enumerate(xy) for b in xy[i + 1:]):
        assert abs(ax - bx) >= G.STRAP_STEP_UM - 1e-6 or abs(ay - by) >= G.STRAP_STEP_UM - 1e-6


def test_blocked_site_moves_to_the_nearest_free_lattice_point():
    # IDSTRAP-HALO: independent oracle - brute-force every lattice point around the site, keep the free ones, take the
    # minimum distance; the guard must land at exactly that distance (not a farther free point)
    step, x0, y0, core_h = G.STRAP_STEP_UM, 10.0, 49.0, 50.0
    P, tn = _core_plan([[x0, y0]], core_h)
    (_, _, x, y), = G.strap_pin_sites(P, tn)
    free = [(i, j) for i in range(-40, 41) for j in range(-40, 41)
            if 0 < x0 + i * step < 100.0 and 0 < y0 + j * step < 100.0 and y0 + j * step >= core_h + S.TAP_CLEAR_UM]
    best = min(i * i + j * j for i, j in free)
    assert best > 1                                            # the nearest point is not trivially adjacent
    got = ((x - x0) / step) ** 2 + ((y - y0) / step) ** 2
    assert got == pytest.approx(best, abs=1e-3)
    assert y >= core_h + S.TAP_CLEAR_UM - 0.05


def test_default_halo_is_zero_only_a_site_inside_a_core_moves():
    # COORD 12-24: the counted QC dbs keep sites 0-8.64 um off a core; without the plan key the ports stay byte-identical to them
    P, tn = _core_plan([[10.0, 53.0], [20.0, 47.0]], 50.0, halo=None)
    del P.types[tn]["idstrap_halo_um"]
    sps = G.strap_pin_sites(P, tn)
    assert (sps[0][2], sps[0][3]) == (10.0, 53.0)          # 3 um above the core edge: inside the 8.64 um halo only -> kept
    assert sps[1][3] >= 50.0                                 # 3 um inside the core -> moved out


def test_plan_key_sets_the_halo_per_type():
    P, tn = _core_plan([[10.0, 53.0]], 50.0, halo=S.TAP_CLEAR_UM)
    assert G.strap_halo_um(P, tn) == S.TAP_CLEAR_UM
    assert G.strap_pin_sites(P, tn)[0][3] >= 50.0 + S.TAP_CLEAR_UM - 0.05
    P, tn = _core_plan([[10.0, 53.0]], 50.0, halo=0)
    assert G.strap_pin_sites(P, tn)[0][3] == 53.0


def test_schema_accepts_the_key():
    assert S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["idstrap_halo_um"]["minimum"] == 0


def test_incore_keep_leaves_every_site_where_the_plan_puts_it_and_needs_a_reason():
    P, tn = _core_plan([[10.0, 47.0], [20.0, 53.0]], 50.0, halo=S.TAP_CLEAR_UM)
    P.types[tn]["idstrap_incore"] = "keep"
    with pytest.raises(ValueError, match="idstrap_incore_reason"):
        G.strap_pin_sites(P, tn)
    P.types[tn]["idstrap_incore_reason"] = "counted db built with the plan sites"
    assert [(s[2], s[3]) for s in G.strap_pin_sites(P, tn)] == [(10.0, 47.0), (20.0, 53.0)]
    P.types[tn]["idstrap_incore"] = "move"
    assert G.strap_pin_sites(P, tn)[0][3] >= 50.0 + S.TAP_CLEAR_UM - 0.05          # move = the safe default
    del P.types[tn]["idstrap_incore"]
    assert G.strap_pin_sites(P, tn)[0][3] >= 50.0 + S.TAP_CLEAR_UM - 0.05


def _two_types(halo_t, halo_u):
    P, _ = _core_plan([[10.0, 53.0]], 50.0, halo=halo_t)
    P2, _ = _core_plan([[10.0, 53.0]], 50.0, halo=halo_u)
    P.types["u"] = P2.types["t"]
    return P


def test_each_type_follows_its_own_halo_and_incore_key():
    for ht, hu in ((S.TAP_CLEAR_UM, 0), (0, S.TAP_CLEAR_UM)):
        P = _two_types(ht, hu)
        for tn, h in (("t", ht), ("u", hu)):
            y = G.strap_pin_sites(P, tn)[0][3]
            assert (y >= 50.0 + S.TAP_CLEAR_UM - 0.05) if h else (y == 53.0), (tn, ht, hu, y)
    P = _two_types(0, 0)
    P.types["u"]["hard_cores"][0]["outline_um"] = [100.0, 60.0]       # site 53 inside u's core
    P.types["t"]["idstrap_incore"], P.types["t"]["idstrap_incore_reason"] = "keep", "counted"
    assert G.strap_pin_sites(P, "t")[0][3] == 53.0 and G.strap_pin_sites(P, "u")[0][3] >= 60.0 - 0.05
    P.types["u"]["idstrap_incore"], P.types["u"]["idstrap_incore_reason"] = "keep", "counted"
    P.types["t"]["idstrap_incore"] = "move"
    assert G.strap_pin_sites(P, "u")[0][3] == 53.0


def test_incore_keep_with_a_blank_reason_is_refused():
    P, tn = _core_plan([[10.0, 47.0]], 50.0)
    P.types[tn]["idstrap_incore"] = "keep"
    for bad in ("", "   ", "\t\n", None):
        P.types[tn]["idstrap_incore_reason"] = bad
        with pytest.raises(ValueError, match="idstrap_incore_reason"):
            G.strap_pin_sites(P, tn)
