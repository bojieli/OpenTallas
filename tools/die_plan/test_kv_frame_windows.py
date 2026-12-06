import copy
from types import SimpleNamespace

import pytest
import kv_frame_windows as frames


def test_reproject_sidecar_window_and_bound_without_moving_collector(monkeypatch):
    source = dict(name="ring", xy_um=[90,20], pin_xy_um=[90,20], band=dict(rect_um=[75,17,79,22]))
    group = dict(rect_um=[74,17,78,22])
    lc = dict(collector_local_sources=[copy.deepcopy(source)], bands={"ring": group})
    t = dict(outline_um=[100,40], clock=dict(landing_contract=lc))
    side_info = dict(local_sources=[copy.deepcopy(source)], bands={"ring":copy.deepcopy(source["band"])},
                     bus_geometry={"ring":dict(face="E",window_um=[18,22])})
    side = dict(collector=dict(types={"t":side_info}))
    P = SimpleNamespace(parts={"u":{"type":"t"}}, rect=lambda n:(100,200,200,240),
                        type_face=lambda n,f:f, to_type=lambda n,xy:(xy[0]-100,xy[1]-200),
                        ports={"p":{"src":{"part":"@die","bus":"unused"},"dst":{"part":"u","bus":"ring"},
                                    "face":"E","window_um":[219,225]}})
    monkeypatch.setattr(frames.schema,"Plan",lambda raw,path:P)
    frames.refresh(dict(partition_types={"t":t}),"plan.json",side,{"t"})
    assert side_info["bus_geometry"]["ring"]["window_um"] == [19,25]
    assert group["max_pin_to_band_hop_um"] == 31
    for row in (lc["collector_local_sources"][0],side_info["local_sources"][0]):
        assert row["xy_um"] == [90,20]
        assert row["pin_xy_um"] == [100,22]
        assert row["band"] == group
    assert side_info["bands"]["ring"] == group
