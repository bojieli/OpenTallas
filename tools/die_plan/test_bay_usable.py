"""bay_usable: a planted real-metal rectangle inside the halo makes a bay unusable; the nearest usable bay is measured"""
import clock_bay_openings as O
import bay_usable as U
from test_clock_bay_openings import wires


def test_halo_makes_a_bay_unusable_and_the_distance_is_measured(tmp_path):
    m = wires(tmp_path)
    xs = [x for x in (0, 1620, 3780, 5994) if m.free(x, 270)]
    x = xs[0]
    # two bands 10 nm below / above the bay (columns y 270..540): every column is within 72 nm of one, none is touched
    metal = {"M5": [(x - 100, 250, x + 1720, 260), (x - 100, 550, x + 1720, 560)]}
    off = U.usable_stats(m, metal, [(x, 270)], halo=False)
    on = U.usable_stats(m, metal, [(x, 270)], halo=True)
    assert off["usable"] == 1 and off["unusable_distance_um"] == []
    assert on["usable"] == 0 and on["bays"] == 1 and len(on["unusable_distance_um"]) == 1
    s = U.summarize(on)
    assert s["unusable"] == 1 and s["distance_max_um"] != 0
    assert O.HALO_NM is None                                                              # the switch is left off


class FakeMap:
    """a bay map with scripted clear columns per bay: {(x, y): number of clear columns}; nearest() answers like BayMap (Manhattan, accept filter, max_um)"""
    def __init__(self, ncols, type="t", source_sha="s"):
        self.n, self.type, self.d = ncols, type, {"source": {"sha256": source_sha}}

    def columns(self, x, y):
        return [(x + 300 * k, y, x + 300 * k + 162, y + 180) for k in range(self.n.get((x, y), 0))]

    two_columns = columns

    def nearest(self, x, y, accept=None, max_um=None, orient=None):
        best = None
        for (bx, by), k in self.n.items():
            if (bx, by) != (x, y) and (accept is None or accept(bx, by)):
                d = abs(bx - x) + abs(by - y)
                if d <= (max_um * 1000 if max_um else 1e18) and (best is None or d < best[0]):
                    best = (d, bx, by)
        return None if best is None else (best[1], best[2])


A, B, C, D = (0, 0), (5000, 0), (10000, 0), (11000, 2000)          # two columns, ONE column, none, two columns (diagonal to C: dx 1000, dy 2000)


def test_two_columns_are_needed_and_one_is_counted_separately():
    m = FakeMap({A: 2, B: 1, C: 0, D: 2})
    r = U.usable_stats(m, {}, [A, B, C], halo=False)
    assert r["usable"] == 1 and r["one_or_more"] == 2 and r["bays"] == 3          # kills: need 1, usable counted at >= 1
    assert len(r["unusable_distance_um"]) == 2


def test_distance_is_manhattan_in_x_and_y_and_none_when_out_of_reach():
    m = FakeMap({C: 0, D: 2})
    r = U.usable_stats(m, {}, [C], halo=False)
    assert r["unusable_distance_um"] == [3.0]                                        # |1000| + |2000| nm: x only would say 1.0
    far = U.usable_stats(m, {}, [C], halo=False, search_um=2.5)
    assert far["unusable_distance_um"] == [None]


def test_duplicate_bays_count_once():
    m = FakeMap({A: 2, B: 0, D: 2})
    r = U.usable_stats(m, {}, [A, A, B, B, B], halo=False)
    assert r["bays"] == 2 and r["usable"] == 1 and len(r["unusable_distance_um"]) == 1


def test_summarize_unusable_median_max_and_no_usable_count():
    s = U.summarize(dict(bays=5, usable=1, one_or_more=2, unusable_distance_um=[1.0, None, 3.0, 2.0]))
    assert s["unusable"] == 4 and s["no_usable_within_search"] == 1 and s["distance_median_um"] == 2.0 and s["distance_max_um"] == 3.0
    e = U.summarize(dict(bays=2, usable=2, one_or_more=2, unusable_distance_um=[]))
    assert e["unusable"] == 0 and e["distance_median_um"] is None and e["distance_max_um"] is None


def _fake_modules(monkeypatch, tmp_path, maps, metal_of, sites):
    """main() with scripted collaborators: schema.Plan / clock_bay_legal.Parts / clock_free_bays.load_maps / block_metal"""
    import json, sys, types
    part = {"n0": {"type": "ta"}, "n1": {"type": "tb"}, "n2": {"type": "tc"}}
    schema = types.SimpleNamespace(Plan=lambda d, p: types.SimpleNamespace(parts=part))
    class Parts:
        def __init__(self, P): pass
        def at(self, x, y): return {1: "n0", 2: "n1", 3: "n2"}.get(round(x))
        def to_type_ll(self, n, x, y): return (x, y)
    BL = types.SimpleNamespace(Parts=Parts)
    FB = types.SimpleNamespace(load_maps=lambda d: maps)
    class BM:
        LAYERS = ("M4",)
        find_map = staticmethod(lambda d, tn: tn if tn in metal_of else None)
        load_map = staticmethod(lambda f: {"odb_sha256": metal_of[f]})
        layer_rects = staticmethod(lambda d, L: [])
    for name, mod in (("schema", schema), ("clock_bay_legal", BL), ("clock_free_bays", FB), ("block_metal", BM)):
        monkeypatch.setitem(sys.modules, name, mod)
    kit = tmp_path / "kit" / "clock"; kit.mkdir(parents=True)
    (kit / "tree.json").write_text(json.dumps({"sites": sites}))
    (tmp_path / "plan.json").write_text("{}")
    return ["--plan", str(tmp_path / "plan.json"), "--kit", str(tmp_path / "kit"), "--maps", "m", "--block-metal", "b", "--json", str(tmp_path / "o.json")]


def test_main_lists_types_without_map_flags_database_mismatch_and_reports_usable(monkeypatch, tmp_path, capsys):
    import json
    maps = {"ta": FakeMap({(1000, 0): 2, (1000, 5000): 0, (1500, 5000): 2}, "ta", "shaA"), "tb": FakeMap({(2000, 0): 2}, "tb", "shaB-map"), "tc": FakeMap({(3000, 0): 2}, "tc", "x")}
    sites = {"c1": [1, 0], "c2": [1, 5], "c3": [2, 0], "c4": [3, 0]}          # um (the tool takes nm = round(um * 1000))
    # ta: ok; tb: bay map sha != block-metal map sha; tc: no block-metal map
    argv = _fake_modules(monkeypatch, tmp_path, maps, {"ta": "shaA", "tb": "shaB-bm"}, sites)
    assert U.main(argv) == 0
    out = json.loads((tmp_path / "o.json").read_text())
    assert out["no_block_metal_map"] == ["tc"]                                         # a type without map is LISTED, not silently dropped
    assert "error" in out["types"]["tb"] and "different databases" in out["types"]["tb"]["error"]
    ta = out["types"]["ta"]
    assert ta["halo"]["bays"] == 2 and ta["halo"]["usable"] == 1 and ta["halo"]["unusable"] == 1
    txt = capsys.readouterr().out
    assert "1 without (not counted)" in txt and "['tc']" in txt
