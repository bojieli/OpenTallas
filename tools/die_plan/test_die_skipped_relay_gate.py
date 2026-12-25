import pytest

import die_skipped_relay_gate as G


def test_cell_in_a_skipped_rect_fails_and_a_moved_one_passes():
    rows = [("t", (1000, 2000, 3000, 2270), "tap:x")]
    blocks = {"m": [("i0", (100000, 100000, 200000, 200000), "R0")]}
    bad, problems = G.check(rows, {"t": "m"}, blocks, [("ck_1", (101500, 102000, 101800, 102270))])
    assert not problems and bad[0]["cells"] == ["ck_1"]
    assert G.check(rows, {"t": "m"}, blocks, [("ck_1", (105000, 102000, 105300, 102270))]) == ([], [])


@pytest.mark.parametrize(("orient", "at"), [("MX", (1000, 97730, 3000, 98000)), ("MY", (97000, 2000, 99000, 2270)),
                                            ("R180", (97000, 97730, 99000, 98000))])
def test_orientations(orient, at):
    assert G.to_die((1000, 2000, 3000, 2270), (0, 0, 100000, 100000), orient) == at


def test_fails_closed(tmp_path):
    assert G.check([("t", (0, 0, 1, 1), "r")], {}, {}, [])[1]
    p = tmp_path / "s.tsv"
    p.write_text("type\tkind\tx0\ty0\tx1\ty1\treason\nt\tclock\t0\t0\t1\t1\tr\nt\trelay\t1\t2\t3\t4\tmacro:a\n")
    assert G.read_skipped([p]) == [("t", (1000, 2000, 3000, 4000), "macro:a")]
    p.write_text("t\trelay\t1\n")
    with pytest.raises(ValueError):
        G.read_skipped([p])
