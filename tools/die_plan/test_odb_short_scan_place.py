import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("odb_short_scan", Path(__file__).with_name("odb_short_scan.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


class _B:
    def xMin(self): return 1000
    def yMin(self): return 2000


class _M:
    def getWidth(self): return 100
    def getHeight(self): return 200


class _I:
    def __init__(self, o): self.o = o
    def getMaster(self): return _M()
    def getOrient(self): return self.o
    def getBBox(self): return _B()


def test_place_rect_follows_orientation():
    assert M.place_rect(_I("R0"), 10, 20, 30, 40) == (1010, 2020, 1030, 2040)
    assert M.place_rect(_I("R180"), 10, 20, 30, 40) == (1070, 2160, 1090, 2180)
    assert M.place_rect(_I("MX"), 10, 20, 30, 40) == (1010, 2160, 1030, 2180)
    assert M.place_rect(_I("MY"), 10, 20, 30, 40) == (1070, 2020, 1090, 2040)
