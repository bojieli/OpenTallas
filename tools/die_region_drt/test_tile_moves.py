from types import SimpleNamespace

import pytest

import tiles as T


class Inst:
    def __init__(self):
        self.log = []

    def getPlacementStatus(self):
        return "FIRM"

    def setPlacementStatus(self, s):
        self.log.append(s)

    def setOrient(self, o):
        self.orient = o

    def setLocation(self, x, y):
        self.at = (x, y)


def test_moves_read_from_done_tiles_and_applied(tmp_path):
    (tmp_path / "t0_0").mkdir()
    (tmp_path / "t0_0" / "moves.tsv").write_text("name\told_x\told_y\tnew_x\tnew_y\torient\nck_b1\t1\t2\t30\t40\tMX\n")
    (tmp_path / "t0_1").mkdir()
    moves = T.tile_moves(tmp_path, {"t0_0", "t0_1"})
    assert moves == [("ck_b1", 30, 40, "MX")]
    inst = Inst()
    assert T.apply_moves(SimpleNamespace(findInst=lambda n: inst), moves) == 1
    assert inst.at == (30, 40) and inst.orient == "MX" and inst.log == ["PLACED", "FIRM"]


def test_unknown_cell_fails_closed():
    with pytest.raises(SystemExit):
        T.apply_moves(SimpleNamespace(findInst=lambda n: None), [("ck_x", 0, 0, "R0")])
