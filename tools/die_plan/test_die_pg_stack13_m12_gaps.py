"""PG_M12_GAPS: the M12 supply rows open where a die clock tap lands (S81 12-26: 14,446 taps cannot move clear of a row).  build() runs on a stand-in for odb
that records every rectangle and via; the checks read only that record."""
import json
import os
import sys
from pathlib import Path
from unittest import mock

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import die_pg_stack13 as PG  # noqa: E402

W, H = 216000, 86400
ROWS = PG.m14_rows(H, 1080)


def run(tmp, gaps=None, insts=(), **spec):
    rec = []
    odb, block, tech = mock.MagicMock(), mock.MagicMock(), mock.MagicMock()
    db = odb.dbDatabase.create.return_value
    db.getChip.return_value.getBlock.return_value, db.getTech.return_value = block, tech
    block.getDieArea.return_value = mock.Mock(xMax=lambda: W, yMax=lambda: H)
    tech.findLayer.side_effect = lambda n: None if n == "M14" else n
    tech.findVia.side_effect = lambda n: n
    block.findNet.side_effect = lambda n: mock.MagicMock(label=n)
    odb.dbSWire.create.side_effect = lambda net, kind: net.label
    odb.dbSBox_create.side_effect = lambda net, what, *xy: rec.append((net, what) + xy[:-1])
    block.getInsts.return_value = list(insts)
    env = {"PG_IN": "in", "PG_OUT": "out", "PG_STATS": str(tmp / "s.json"), "PG_ALLOW_UNLISTED": "1", "PG_K": "1"}
    if gaps is not None:
        (tmp / "g.json").write_text(json.dumps(dict(source="t", gaps=gaps, **spec)))
        env["PG_M12_GAPS"] = str(tmp / "g.json")
    with mock.patch.dict(sys.modules, odb=odb):
        PG.build(env)
    return rec, json.loads((tmp / "s.json").read_text())


def gap(k, x, **e):
    return dict(x_um=x / 1000, y_um=ROWS[k][0] / 1000, **e)


def m12(rec, k):
    return sorted((r[2], r[4]) for r in rec if r[1] == "M12" and r[3] < ROWS[k][0] < r[5])


def crossings(rec, k):
    return sorted({r[2] for r in rec if r[1] == "VIAM12_M13" and r[3] == ROWS[k][0]})


def hanging(rec):
    """M12 pieces without a complete array of three M12-M13 cuts"""
    v = {}
    for r in rec:
        if r[1] == "VIAM12_M13":
            v.setdefault(r[3], []).append(r[2])
    return [r for r in rec if r[1] == "M12" and sum(r[2] + 200 <= x <= r[4] - 200 for x in v.get((r[3] + r[5]) // 2, [])) < 3]


def test_without_a_list_nothing_changes_and_an_empty_list_draws_the_same(tmp_path):
    a, s = run(tmp_path)
    b, t = run(tmp_path, [])
    assert a == b and "m12_gaps" not in s and t["m12_gaps"]["asked"] == 0 and not hanging(a)


def test_a_gap_opens_only_its_own_row_and_only_there(tmp_path):
    a, _ = run(tmp_path)
    b, s = run(tmp_path, [gap(4, 60000)])
    assert m12(b, 4) == [(0, 59460), (60540, W)]                   # 0.18 landing + 0.36 space on each side
    assert [r for r in a if r not in b] == [("VDD", "M12", 0, ROWS[4][0] - 540, W, ROWS[4][0] + 540)] and not hanging(b)
    assert s["m12_gaps"] == dict(asked=1, beside_a_gap_in_the_next_row=0, crossings_left_out=0, row_pieces_left_out=0, half_um=0.54)
    assert m12(run(tmp_path, [gap(4, 60000, half_um=1.0)])[0], 4) == [(0, 59000), (61000, W)]
    assert m12(run(tmp_path, [dict(x_um=60.0, y_um=ROWS[4][0] / 1000 + 0.5)])[0], 4) == [(0, 59460), (60540, W)]      # the tap need not sit on the row's middle


def test_a_gap_on_a_crossing_takes_the_whole_crossing_away(tmp_path):
    full = crossings(run(tmp_path)[0], 4)                         # VDD stripes at x = 10.8 + 43.2 i, three cuts each
    for x in (54000, 54000 + 1430, 54000 - 1430):
        b, s = run(tmp_path, [gap(4, x)])
        assert crossings(b, 4) == [v for v in full if abs(v - 54000) > 1000] and s["m12_gaps"]["crossings_left_out"] == 1 and not hanging(b)
    b, s = run(tmp_path, [gap(4, 54000 + 1440)])                  # just clear of the 1.80 um stripe
    assert crossings(b, 4) == full and s["m12_gaps"]["crossings_left_out"] == 0


def test_a_rest_without_a_crossing_is_left_out(tmp_path):
    b, s = run(tmp_path, [gap(4, 60000), gap(4, 80000)])          # between two VDD stripes (54.0 and 97.2)
    assert m12(b, 4) == [(0, 59460), (80540, W)] and s["m12_gaps"]["row_pieces_left_out"] == 1 and not hanging(b)
    b, s = run(tmp_path, [gap(4, 5000)])                          # die edge to the first stripe at 10.8
    assert m12(b, 4) == [(5540, W)] and s["m12_gaps"]["row_pieces_left_out"] == 1
    b, s = run(tmp_path, [gap(4, 40000), gap(4, 54000), gap(4, 70000)])       # its only crossing is itself in a gap
    assert m12(b, 4) == [(0, 39460), (70540, W)] and s["m12_gaps"]["row_pieces_left_out"] == 2 and not hanging(b)
    b, s = run(tmp_path, [gap(4, 40000), gap(4, 54000 + 1430)])                          # ends 10 nm short of the full stripe: not a whole crossing
    assert m12(b, 4) == [(0, 39460), (55970, W)] and s["m12_gaps"]["row_pieces_left_out"] == 1 and not hanging(b)


def test_overlapping_gaps_become_one(tmp_path):
    b, s = run(tmp_path, [gap(4, 60000), gap(4, 60800)])
    assert m12(b, 4) == [(0, 59460), (61340, W)] and s["m12_gaps"]["row_pieces_left_out"] == 0
    b, s = run(tmp_path, [gap(4, 60000, half_um=3.0), gap(4, 59000)])                    # the second inside the first
    assert m12(b, 4) == [(0, 57000), (63000, W)]


@pytest.mark.parametrize("off", [-1.072, 1.072, 0.72])
def test_a_landing_beside_a_row_but_closer_than_the_m12_space_opens_it(tmp_path, off):
    b, _ = run(tmp_path, [dict(x_um=60.0, y_um=ROWS[4][0] / 1000 + off)])
    assert m12(b, 4) == [(0, 59460), (60540, W)] and m12(b, 3) == [(0, W)] == m12(b, 5)


@pytest.mark.parametrize("bad", [dict(x_um=60.0, y_um=ROWS[4][0] / 1000 + 1.08), dict(x_um=W / 1000 + 1, y_um=ROWS[4][0] / 1000),
                                 dict(x_um=60.0, y_um=ROWS[4][0] / 1000, half_um=0.0)])
def test_a_gap_that_meets_no_row_is_refused(tmp_path, bad):
    with pytest.raises(ValueError, match="no M12 row within reach"):
        run(tmp_path, [bad])


def test_gaps_side_by_side_in_neighbouring_rows_of_a_net_are_refused_unless_that_pair_is_accepted(tmp_path):
    a, b, c = gap(4, 60000, name="blk/t1"), gap(6, 61000, name="blk/t2"), gap(8, 61000, name="blk/t3")
    with pytest.raises(ValueError, match=r"blk/t1 .* and blk/t2 .* side by side"):
        run(tmp_path, [a, b])
    r, s = run(tmp_path, [a, b], neighbours_ok=[[b, a]])                                 # either order
    assert s["m12_gaps"]["beside_a_gap_in_the_next_row"] == 1 and len(m12(r, 4)) == len(m12(r, 6)) == 2
    with pytest.raises(ValueError, match=r"1 entries refused: blk/t2 .* and blk/t3 .* side by side"):
        run(tmp_path, [a, b, c], neighbours_ok=[[a, b]])
    for other in (dict(a, name="blk/t9"), dict(a, x_um=60.001), dict(a, y_um=a["y_um"] + 0.001)):   # one accepted pair is no licence for another
        with pytest.raises(ValueError, match="2 entries refused"):
            run(tmp_path, [a, b], neighbours_ok=[[other, b]])
    with pytest.raises(ValueError, match="accepted as neighbours but not in the list"):
        run(tmp_path, [a], neighbours_ok=[[a, b]])
    assert run(tmp_path, [a, gap(6, 61100)]) and run(tmp_path, [a, gap(5, 60000)])       # clear in x, or the other net


def block_with_pin(x0, x1, y0, y1, net="VDD"):
    g = mock.Mock(xMin=lambda: x0, xMax=lambda: x1, yMin=lambda: y0, yMax=lambda: y1, getTechLayer=lambda: mock.Mock(getName=lambda: "M7"))
    term = mock.Mock(getName=lambda: net, getMPins=lambda: [mock.Mock(getGeometry=lambda: [g])])
    master = mock.Mock(isBlock=lambda: True, getMTerms=lambda: [term], getWidth=lambda: W, getHeight=lambda: H, getName=lambda: "blk")
    return mock.Mock(getMaster=lambda: master, getLocation=lambda: (0, 0), getOrient=lambda: "R0", getName=lambda: "i0")


def test_no_contact_lands_in_a_gap(tmp_path):
    land = lambda rec: sorted(r[3] for r in rec if r[1] == "VIAM11_M12")  # noqa: E731
    r4, r6 = ROWS[4][0], ROWS[6][0]
    long = [block_with_pin(59900, 60100, r4 - 1000, r6 + 1000)]                          # crosses two VDD rows
    assert land(run(tmp_path, insts=long)[0]) == [r4, r6]
    assert land(run(tmp_path, [gap(4, 60000)], insts=long)[0]) == [r6]
    assert land(run(tmp_path, [gap(4, 60710)], insts=long)[0]) == [r6]                   # only the edge of the M12 landing (180 nm from its middle) is over the gap
    assert land(run(tmp_path, [gap(4, 60720)], insts=long)[0]) == [r4, r6]
    mid = [block_with_pin(69900, 70100, r4 - 1000, r6 + 1000)]                           # over a rest that is left out between two gaps
    assert land(run(tmp_path, insts=mid)[0]) == [r4, r6] and land(run(tmp_path, [gap(4, 60000), gap(4, 80000)], insts=mid)[0]) == [r6]
    short = block_with_pin(59900, 60100, ROWS[5][0] - 300, ROWS[5][0] + 300)             # no VDD row over it: a jog to row 4 or 6
    first = land(run(tmp_path, insts=[short])[0])[0]
    other = {ROWS[4][0]: ROWS[6][0], ROWS[6][0]: ROWS[4][0]}[first]
    assert land(run(tmp_path, [gap(4 if first == ROWS[4][0] else 6, 60000)], insts=[short])[0]) == [other]
