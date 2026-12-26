"""The odd service slices' source copies must equal what the common sources give; a change on one side only must fail."""
import shutil
from pathlib import Path

import pytest

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_svc_odd_sources as G  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def test_copies_are_current():
    assert G.stale(ROOT) == []


@pytest.mark.parametrize("side", [0, 1])
@pytest.mark.parametrize("rule", G.RULES, ids=lambda r: Path(r[1]).stem)
def test_divergence_is_found(tmp_path, rule, side):
    for src, dst, _ in G.RULES:
        for p in (src, dst):
            (tmp_path / p).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / p, tmp_path / p)
    f = tmp_path / rule[side]
    s = f.read_text()
    old = "input  wire"
    assert old in s
    f.write_text(s.replace(old, "input wire ", 1))
    assert G.stale(tmp_path) == [rule[1]]


def test_lost_seam_wrapper_is_refused():
    """a merge once dropped the OT_SVC_ATTCUT branch: the copies still matched the common file, but the odd slices had lost their seam registers"""
    s = (ROOT / G.RULES[0][0]).read_text()
    assert "    dsdv_svc_att_cut\n" in G.rs_c(s)
    with pytest.raises(SystemExit, match="dsdv_svc_att_cut"):
        G.rs_c(s.replace("`ifdef OT_SVC_ATTCUT\n    dsdv_svc_att_cut\n`else\n    dsdv_svc_att\n`endif", "    dsdv_svc_att"))
