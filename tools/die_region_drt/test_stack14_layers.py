import region_drt as R
import tiles as T


class Tech:
    def __init__(self, names):
        self.names = names

    def findLayer(self, n):
        return n if n in self.names else None


NINE = {f"M{i}": 1 for i in range(1, 10)}
FOURTEEN = {f"M{i}": 1 for i in range(1, 15)}
THIRTEEN = {f"M{i}": 1 for i in range(1, 14)}


def test_top_and_layer_list():
    assert R.top_layer(NINE) == "M9" and R.top_layer(FOURTEEN) == "M14"
    assert R.die_layer_names(NINE) == ["M4", "M5", "M6", "M7", "M8", "M9"]
    assert R.die_layer_names(FOURTEEN)[-5:] == ["M10", "M11", "M12", "M13", "M14"]


def test_thirteen_layer_die():
    assert R.top_layer(THIRTEEN) == "M13" and R.die_layer_names(THIRTEEN)[-1] == "M13"
    assert R.stack_ndr(Tech(set(THIRTEEN)), "footprint") == "none"
    edges = T.seam_edges([("M13", 0, 0, 10, 200), ("M12", 0, 0, 200, 10)], [0, 100, 200], [0, 100, 200])
    assert {lay for v in edges.values() for lay, _, _ in v} == {"M10", "M11"}


def test_directions_alternate_to_m14():
    assert [T.HORIZ[f"M{i}"] for i in range(8, 15)] == [True, False, True, False, True, False, True]


def test_clock_rule_dropped_only_on_14_layers():
    assert R.stack_ndr(Tech(set(FOURTEEN)), "footprint") == "none"
    assert R.stack_ndr(Tech(set(NINE)), "footprint") == "footprint"


def test_router_range_in_scripts():
    assert "-signal M2-M14" in T.TILE_TCL.format(threads=1, iters=1, top="M14")
    assert "-signal M2-M14" in R.full_tcl(1, 1, False, "M14") and "-signal M2-M9" in R.full_tcl(1, 1, False)


def test_no_seam_terminal_on_a_thick_layer():
    edges = T.seam_edges([("M14", 0, 0, 200, 10), ("M13", 0, 0, 10, 200)], [0, 100, 200], [0, 100, 200])
    layers = {lay for v in edges.values() for lay, _, _ in v}
    assert layers and not layers & {"M13", "M14"}
    assert "M12" in layers and "M11" in layers
