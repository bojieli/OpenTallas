"""mkkind P table: the h10_r1 kind (COL-TILES 12-06; measured: proof rc 0 on col_h10_r1 cld01bb4ae and cl95b37463 pv6a7ae122, G2g strict-bind netlists)."""
import re
from pathlib import Path


def test_h10r1_kind_entry_is_present_with_the_measured_clusters():
    s = (Path(__file__).resolve().parent / "mkkind.py").read_text()
    m = re.search(r"'ot_s81_spine_h10r1':dict\(pfx='u_u_',ks=\[6,7,8,9\],bf=10,st=6\)", s)
    assert m
