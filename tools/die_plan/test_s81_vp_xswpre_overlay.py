"""S81-VP-XSWPRE overlay: line-preserving, composes with SELREP's x_qd line, refuses a second run / a miss."""
import gzip
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s81_vp_xswpre_overlay as X  # noqa: E402

# the vp source before the overlay; the one of this tree carries XSWPRE since the as-built options are merged
SRC = Path(__file__).resolve().parent / "fixtures/s81_asbuilt_options/before" / (X.REL.replace("/", "__") + ".gz")


@pytest.mark.parametrize("with_selrep", [False, True])
def test_patch(with_selrep):
    s = gzip.decompress(SRC.read_bytes()).decode()
    if with_selrep:
        # the die tree carries S81-VP-SELREP's x_qd line (its other edits do not touch the anchors)
        s = s.replace(X.XQD_PLAIN, X.XQD_SELREP, 1)
    t = X.patch(s)
    assert t.count("\n") == s.count("\n") and X.TAG in t
    assert t.count("x_qd <= (XSWPRE != 0) ? xq_pre : ") == 1
    assert "wire [127:0] q1r = dodd ? q1 : q0;" not in t
    changed = [i for i, (a, b) in enumerate(zip(s.split("\n"), t.split("\n"))) if a != b]
    assert len(changed) == 3
    with pytest.raises(SystemExit):
        X.patch(t)
    with pytest.raises(SystemExit):
        X.patch(s.replace("xsw2 <= xsw1; end", "xsw2 <= xsw1; end //moved", 1).replace("q1r = dodd", "q1r = x"))
