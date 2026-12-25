"""a clock / reset crossing with no free signal-layer track retries on the thick layer of its direction (M12 across a vertical seam, M13 across a horizontal one);
signals never do; the die power stripes of that layer block it; a kit that needs no retry plans the same seams as before"""
import types
import tiles as T


class Box:
    def __init__(s, b): s.b = b
    def xMin(s): return s.b[0]
    def yMin(s): return s.b[1]
    def xMax(s): return s.b[2]
    def yMax(s): return s.b[3]


class Lay:
    def __init__(s, n): s.n = n
    def getName(s): return s.n
    def getWidth(s): return 100
    def getSpacing(s): return 100
    def getPitch(s): return 200


class Grid:
    def __init__(s, n): s.n = n
    def getGridX(s): return list(range(100, 20000, 200))
    getGridY = getGridX


class Obs:
    def __init__(s, layer, b): s.layer, s.b = layer, b
    def getBBox(s):
        o = types.SimpleNamespace(getTechLayer=lambda: Lay(s.layer))
        o.xMin, o.yMin, o.xMax, o.yMax = (lambda i=i: s.b[i] for i in range(4))
        return o


class SW:
    def __init__(s, layer, b): s.layer, s.b = layer, b
    def getWires(s): return [types.SimpleNamespace(getTechLayer=lambda: Lay(s.layer), xMin=lambda: s.b[0], yMin=lambda: s.b[1], xMax=lambda: s.b[2], yMax=lambda: s.b[3])]    # like a real dbSBox: the corners, no getBox()


class Net:
    def __init__(s, name, sig="SIGNAL", special=False, swires=()):
        s.name, s.sig, s.special, s.sw = name, sig, special, list(swires)
    def getName(s): return s.name
    def getSigType(s): return s.sig
    def isSpecial(s): return s.special
    def getITerms(s): return []
    def getBTerms(s): return [1, 2]
    def getGuides(s): return []
    def isConnectedByAbutment(s): return False
    def getNonDefaultRule(s): return None
    def getSWires(s): return s.sw


class Block:
    def __init__(s, nets, obs): s.nets, s.obs = nets, obs
    def getNets(s): return s.nets
    def getObstructions(s): return s.obs
    def getInsts(s): return []
    def getDbUnitsPerMicron(s): return 1000
    def findTrackGrid(s, lay): return Grid(lay.n)


LAYERS = {f"M{i}": Lay(f"M{i}") for i in range(2, 14)}
XS, YS = [0, 10000, 20000], [0, 10000]
WALL = [Obs("M8", (9000, 0, 11000, 10000)), Obs("M9", (0, 0, 20000, 10000))]     # no free M8 / M9 track at the seam


def plan(nets, obs, monkeypatch, layers=LAYERS):
    pts = iter([(2000, 5000)] * 99)
    monkeypatch.setattr(T, "bterm_boxes", lambda bt: [("M9", (2000, 5000, 2000, 5000) if bt == 1 else (15000, 5000, 15000, 5000))])
    monkeypatch.setattr(T, "precache_obstructions", lambda *a, **k: None)
    return T.plan_seams(Block(nets, obs), layers, XS, YS)


def test_helpers():
    assert T.thick_seam_layer("ck_rn3", "SIGNAL", 0, LAYERS) == "M12" and T.thick_seam_layer("ck_rn3", "SIGNAL", 1, LAYERS) == "M13"
    assert T.thick_seam_layer("x", "CLOCK", 0, LAYERS) == "M12" and T.thick_seam_layer("arst_n", "SIGNAL", 1, LAYERS) == "M13"
    assert T.thick_seam_layer("w_data[3]", "SIGNAL", 0, LAYERS) is None and T.thick_seam_layer("landing_start_x", "SIGNAL", 0, LAYERS) is None   # a signal / a start net never
    assert T.thick_seam_layer("ck_rn3", "SIGNAL", 0, {k: v for k, v in LAYERS.items() if k != "M12"}) is None
    assert T.stripe_intervals([(0, 100, 50, 300), (9500, 4000, 9900, 4200), (200, 0, 300, 9)], 0, 10000, 1000) == [(4000, 4200)]


def test_a_clock_crossing_without_a_free_track_retries_on_m12(monkeypatch):
    terms, seams, st, work, thin = plan([Net("ck_rn1")], WALL, monkeypatch)
    assert [(n, ax, ly) for n, ax, s, ly, t in seams] == [("ck_rn1", 0, "M12")] and st["thick_seam_terminals"] == 1 and not thin and "seam_without_track" not in st


def test_a_signal_with_no_free_track_stays_without(monkeypatch):
    terms, seams, st, work, thin = plan([Net("w_data[1]")], WALL, monkeypatch)
    assert seams == [] and st["seam_without_track"] == 1


def test_the_power_stripes_of_the_thick_layer_block_the_retry(monkeypatch):
    stripe = Net("VDD", "POWER", True, [SW("M12", (0, 0, 20000, 10000))])               # a stripe over the whole span
    terms, seams, st, work, thin = plan([Net("ck_rn1"), stripe], WALL, monkeypatch)
    assert seams == [] and st["seam_without_track"] == 1
    away = Net("VDD", "POWER", True, [SW("M12", (0, 0, 20000, 1000))])                 # a stripe at the south edge only: tracks above it stay usable
    seams = plan([Net("ck_rn1"), away], WALL, monkeypatch)[1]
    assert [x[3] for x in seams] == ["M12"] and seams[0][4] > 1000 + 100 + 100


def test_a_crossing_that_finds_a_track_plans_the_same_seams_with_or_without_the_retry(monkeypatch):
    plain = plan([Net("ck_rn1"), Net("w_data[1]")], [], monkeypatch)
    assert [x[3] for x in plain[1]] == ["M8", "M8"] and "thick_seam_terminals" not in plain[2]
    monkeypatch.setattr(T, "thick_seam_layer", lambda *a: None)
    assert plan([Net("ck_rn1"), Net("w_data[1]")], [], monkeypatch)[1:] == plain[1:]


def test_special_layer_boxes_reads_every_stripe_of_the_layer_from_a_real_shaped_sbox():
    """the reader returns one box per M12 / M13 stripe wire (via boxes have no tech layer and are skipped), power nets only"""
    class Via:
        def getTechLayer(s): return None
    stripes = [("M13", (i * 21600, 0, i * 21600 + 1800, 9000)) for i in range(7)] + [("M12", (0, j * 4320, 9000, j * 4320 + 1080)) for j in range(5)]

    class Net:
        def __init__(s, special, sws): s.sp, s.sws = special, sws
        def isSpecial(s): return s.sp
        def getSWires(s): return s.sws

    class SWV(SW):
        def getWires(s): return SW.getWires(s) + [Via()]
    nets = [Net(True, [SWV(l, b) for l, b in stripes]), Net(False, [SWV("M13", (1, 1, 2, 2))])]
    blk = types.SimpleNamespace(getNets=lambda: nets)
    assert sorted(T.special_layer_boxes(blk, "M13")) == sorted(b for l, b in stripes if l == "M13")
    assert len(T.special_layer_boxes(blk, "M12")) == 5
