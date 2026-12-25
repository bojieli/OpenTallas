import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pin_wire_scan as P  # noqa: E402


class T(unittest.TestCase):
    def test_overlap(self):
        self.assertTrue(P.overlaps((0, 0, 10, 10), (5, 5, 15, 15)))
        self.assertFalse(P.overlaps((0, 0, 10, 10), (10, 0, 20, 10)))   # abut is not a short
        self.assertFalse(P.overlaps((0, 0, 10, 10), (0, 11, 10, 20)))

    def test_exempt(self):
        self.assertTrue(P.exempt("a", "a", ()))
        self.assertTrue(P.exempt("a", None, {"a"}))
        self.assertFalse(P.exempt("a", None, {"b"}))

    def test_bbox(self):
        a = ["x", "--bbox", "1,2,3.5,4", "y"]
        self.assertEqual(P.parse_bbox(a), (1.0, 2.0, 3.5, 4.0))
        self.assertEqual(a, ["x", "y"])
        self.assertIsNone(P.parse_bbox(["x"]))
        with self.assertRaises(ValueError):
            P.parse_bbox(["--bbox", "3,2,1,4"])


class Box:
    """an odb shape: a rectangle on a layer, or a point when it is empty"""
    def __init__(self, layer, *b): self.layer, self.b = layer, b
    def getTechLayer(self): return self
    def getName(self): return self.layer
    def xMin(self): return self.b[0]
    def yMin(self): return self.b[1]
    def xMax(self): return self.b[2]
    def yMax(self): return self.b[3]
    def isVia(self): return False


class Point:
    def __init__(self, x, y): self.x, self.y = x, y
    def getX(self): return self.x
    def getY(self): return self.y


class Xform:
    """R0, or MX (y mirrored), then the offset"""
    def __init__(self, orient, x, y): self.o, self.x, self.y = orient, x, y
    def getOffset(self): return [self.x, self.y]
    def apply(self, p): p.x, p.y = p.x + self.x, (-p.y if self.o == "MX" else p.y) + self.y


def ns(**kw):
    """object whose methods return the given values"""
    return types.SimpleNamespace(**{k: (lambda v=v: v) for k, v in kw.items()})


def run_scan(wires, insts, masters, grid):
    """main() of the scan on a fake database.  wires: (net, Box); insts: (name, master, orient, x, y, {pin: net or None});
    masters: name -> [(pin or None for OBS, Box)].  Returns {kind|layer: set of examples}."""
    ms = {n: ns(getName=n, getObstructions=[b for t, b in sh if t is None],
                getMTerms=[ns(getName=t, getMPins=[ns(getGeometry=[b])]) for t, b in sh if t]) for n, sh in masters.items()}
    def inst(n, m, o, x, y, pins):
        its = [ns(getMTerm=ns(getName=p), getNet=ns(getName=w) if w else None) for p, w in pins.items()]
        return ns(getName=n, getMaster=ms[m], getOrient=o, getTransform=Xform(o, x, y), getITerms=its)
    by_net = {}
    for n, b in wires:
        by_net.setdefault(n, []).append(b)
    nets = [ns(getName=n, getWire=ns(shapes=b, length=0)) for n, b in by_net.items()]
    blk = ns(getDbUnitsPerMicron=100, getNets=nets, getInsts=[inst(*i) for i in insts])

    class Itr:
        def begin(self, w): self.left, self.first = list(w.shapes()), True
        def getNextPath(self, path): f, self.first = self.first, False; return f
        def getNextShape(self, ps):
            if not self.left: return False
            ps.shape = self.left.pop(); return True

    class Dec:
        END_DECODE, RECT = 0, 1
        def begin(self, w): pass
        def next(self): return 0
    odb = types.SimpleNamespace(
        dbDatabase=types.SimpleNamespace(create=lambda: ns(getChip=ns(getBlock=blk))), read_db=lambda db, f: None,
        dbWirePathItr=Itr, dbWirePath=object, dbWirePathShape=lambda: types.SimpleNamespace(shape=None), dbWireDecoder=Dec, Point=Point)
    with tempfile.TemporaryDirectory() as d, mock.patch.dict(sys.modules, {"odb": odb}), \
            mock.patch.object(sys, "argv", ["x", "in.odb", d + "/o"]), mock.patch.object(P, "GRID_UM", grid), \
            mock.patch.object(P, "EXLIM", 10**6), mock.patch("builtins.print"):
        P.main()
        ex = json.load(open(d + "/o")); cnt = json.load(open(d + "/o.sum"))
    assert cnt == {k: len(v) for k, v in ex.items()}, (cnt, ex)
    out = {k: {json.dumps(e) for e in v} for k, v in ex.items()}
    assert all(len(out[k]) == len(v) for k, v in ex.items()), "an overlap is reported twice"
    return out


class Scan(unittest.TestCase):
    M = {"A": [("a", Box("M1", 10, 10, 30, 20)), ("y", Box("M1", 50, 40, 60, 90)), (None, Box("M1", 80, 0, 95, 100)),
               (None, Box("M2", 0, 0, 5, 5))]}

    def test_position_orientation_and_nets(self):
        """each instance is judged at its own place, in its own orientation, with its own nets, although masters are read once"""
        insts = [("i0", "A", "R0", 0, 0, {"a": "n0", "y": None}), ("i1", "A", "R0", 1000, 0, {"a": "n1", "y": "n9"}),
                 ("i2", "A", "MX", 2000, 500, {"a": "n0", "y": None})]
        wires = [("n0", Box("M1", 12, 12, 14, 14)),            # own net on i0/a: none
                 ("n0", Box("M1", 1012, 12, 1014, 14)),        # n0 on i1/a (n1): short
                 ("n1", Box("M1", 1085, 50, 1090, 60)),        # OBS of i1, n1 has a terminal there: none
                 ("nx", Box("M1", 1085, 50, 1090, 60)),        # OBS of i1, foreign net: short
                 ("nx", Box("M1", 2012, 482, 2014, 484)),      # i2/a mirrored to y 480..490: short
                 ("nz", Box("M1", 2012, 512, 2014, 514)),      # where i2/a would be without the mirror: none
                 ("nx", Box("M1", 30, 12, 40, 14))]            # abuts i0/a: none
        got = run_scan(wires, insts, self.M, 1.0)
        names = {k: sorted(tuple(json.loads(e)[:2]) for e in v) for k, v in got.items()}
        self.assertEqual(names, {"pin|M1": [("i1/a", "n0"), ("i2/a", "nx")], "obs|M1": [("i1", "nx")]})

    def test_bin_size_does_not_change_the_result(self):
        """a long wire over many bins and shapes is reported once per shape, whatever the bin size"""
        insts = [("i%d" % k, "A", "MX" if k % 2 else "R0", 130 * k, 100 * (k % 2), {"a": "n%d" % k, "y": None}) for k in range(12)]
        wires = [("long", Box("M1", -50, 5, 1700, 15)), ("tall", Box("M1", 52, -200, 58, 300)), ("n3", Box("M1", 0, 80, 1700, 88))]
        ref = run_scan(wires, insts, self.M, 20.0)
        self.assertGreater(sum(map(len, ref.values())), 20)
        for g in (0.05, 0.3, 1.0):
            self.assertEqual(run_scan(wires, insts, self.M, g), ref, g)


if __name__ == "__main__":
    unittest.main()
