import abstract_port_window_check as W


def port(pid, w):
    return dict(id=pid, face="E", window_um=w, src=dict(part="a", bus="o"), dst=dict(part="b", bus="i"))


def test_inside_and_outside():
    ports = [port("p1", [100.0, 340.0]), port("p2", [100.0, 340.0])]
    bands = {("a", "o"): (100.2, 339.9), ("b", "i"): (100.0, 340.0)}
    assert W.band_violations(ports, bands) == []
    bands[("a", "o")] = (-58.4, 181.6)       # pins in the other window: shifted 158.4 um
    bad = W.band_violations(ports[:1], bands)
    assert len(bad) == 1 and bad[0][1:4] == ("src", "a", "o") and bad[0][-1] == 158.4


def test_missing_band_and_no_window_ignored():
    p = port("p", None)
    assert W.band_violations([p], {}) == []
    assert W.band_violations([port("q", [0, 1])], {}) == []


def test_port_violations_on_placed_abstract():
    class AN:
        @staticmethod
        def place_rect(r, size, origin, orient):
            return (r[0], origin[0] + r[1], origin[1] + r[2], origin[0] + r[3], origin[1] + r[4])
    macros = {"m": dict(size=(1000, 1000), pins={"o[0]": dict(shapes=[("M6", 0, 0, 10, 10)]),
                                                 "o[1]": dict(shapes=[("M6", 0, 100000, 10, 100010)])})}
    inst = {"a": ("m", (0, 0), "R0"), "b": ("m", (0, 0), "R0")}
    ports = [dict(id="p", face="E", window_um=[0, 101], src=dict(part="a", bus="o"), dst=dict(part="b", bus="o"))]
    assert W.port_violations(AN, inst, macros, ports) == []
    ports[0]["window_um"] = [200, 300]
    assert len(W.port_violations(AN, inst, macros, ports)) == 2
