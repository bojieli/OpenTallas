from copy import deepcopy

from pv_landing_geometry import sync


def test_move_updates_the_four_band_copies_and_preserves_boundary_pins():
    hard = dict(hard_core="cl_ring", rect_um=[40, 30, 50, 40])
    soft = dict(rect_um=[34, 24, 49, 33], max_pin_to_band_hop_um=80)
    bands = {"ring": hard, "soft": soft}
    sources = [dict(name=n, pin_xy_um=[40, 0], xy_um=[40, 0], band=deepcopy(b)) for n,b in bands.items()]
    contract = dict(bands=bands, collector_local_sources=sources)
    t = dict(outline_um=[100, 100], hard_cores=[dict(inst="cl_ring", origin_um=[35, 30], outline_um=[10, 10])],
             clock=dict(landing_contract=contract))
    side = dict(bands=deepcopy(bands), local_sources=deepcopy(sources))
    record = sync(t, ["cl_ring"], side)
    assert set(record) == {"ring", "soft"}
    assert hard["rect_um"] == [35, 30, 45, 40]
    assert soft["rect_um"] != [34, 24, 49, 33]
    from landing_band_core import inter
    assert inter(soft["rect_um"],hard["rect_um"]) == 0
    assert hard["max_pin_to_band_hop_um"] == 45
    from clock_landing_plan import _hop
    assert soft["max_pin_to_band_hop_um"] == round(_hop(soft["rect_um"],40,0),3)
    for src, copy in zip(sources,side["local_sources"],strict=True):
        name = src["name"]
        assert src["band"] == copy["band"] == side["bands"][name] == bands[name]
        assert src["pin_xy_um"] == copy["pin_xy_um"] == [40, 0]
