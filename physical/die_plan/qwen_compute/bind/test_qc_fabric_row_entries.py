"""qc_fabric_transport.start_shifts counts the b_d entry of EVERY row of the column chain.

The start runs up a column row by row.  The hook read only the entries of rows 0 and 2 (partition crossings); a landing table that
re-sizes the partition-internal entry of row 1 or 3 was missed, so derive() balanced a tree that is not the bound one."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qc_fabric_transport as QFT  # noqa: E402
from test_qc_fabric_hi_pad_hold import View  # noqa: E402

NEAR, FAR = QFT.NEAR["S"], QFT.FAR["S"]


def entry(k, c, r, s="W5"):
    return (f"c16_{s}_{k}.u_fab.u_x_{c}_{r}", "b_d")


@pytest.mark.parametrize("row", range(4))
def test_near_cluster_entry_moves_its_row_and_all_rows_behind(row):
    T = QFT.start_shifts(View({entry(NEAR, 0, row): 3}), "W5", NEAR, [0] * 4)
    assert T == {(c, r): 3 if c == 0 and r >= row else 0 for c in range(4) for r in range(4)}


@pytest.mark.parametrize("row", range(4))
def test_near_cluster_entry_moves_the_whole_far_column(row):
    T = QFT.start_shifts(View({entry(NEAR, 1, row): 2}), "W5", FAR, [0] * 4)
    assert T == {(c, r): 2 if c == 1 else 0 for c in range(4) for r in range(4)}


def test_inner_row_that_cancels_the_entry_shift_leaves_the_rows_behind_unmoved():
    """The W5 case: the crossing gets +2, the inner row 1 entry -2; only row 0 moves."""
    T = QFT.start_shifts(View({entry(FAR, 0, 0): 2, entry(FAR, 0, 1): -2}), "W5", FAR, [0] * 4)
    assert T == {(c, r): 2 if (c, r) == (0, 0) else 0 for c in range(4) for r in range(4)}
