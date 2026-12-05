import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("macro_pg_contact", Path(__file__).with_name("macro_pg_contact.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


class _Box:
    def xMin(self): return 1000
    def yMin(self): return 2000
    def xMax(self): return 1100
    def yMax(self): return 2200


class _Master:
    def getWidth(self): return 100
    def getHeight(self): return 200


class _Inst:
    def __init__(self, o): self.o = o
    def getMaster(self): return _Master()
    def getOrient(self): return self.o
    def getBBox(self): return _Box()
    def getName(self): return "u"


def test_pin_rect_follows_orientation():
    pin = (10, 20, 30, 40)
    assert M.place(_Inst("R0"), *pin) == (1010, 2020, 1030, 2040)
    assert M.place(_Inst("R180"), *pin) == (1070, 2160, 1090, 2180)
    assert M.place(_Inst("MX"), *pin) == (1010, 2160, 1030, 2180)
    assert M.place(_Inst("MY"), *pin) == (1070, 2020, 1090, 2040)
