"""COL-CREDIT 12-06: the archive gate never parks a tile-composed type (OWNER: archive never blocks a count); an own-record type still needs its archive."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import archive_gate as A


class G:
    error = None; listed = 0; ent = {}; rows = set(); index = {}; store = set()
    def check(self, die, names): return None, dict(missing=["db", "metadata"])
    def view_pack(self, die, names): return False


def test_composed_type_counts_without_archive_and_plain_type_does_not():
    c = dict(plans=dict(p=dict(die="s81", signed_types={"col_a": ["r"], "flat_b": ["r"]}, abutment_credited={"col_a": ["ot_s81_etile"]})))
    e = A.apply(c, G())["plans"]["p"]
    assert list(e["signed_types"]) == ["col_a"] and list(e["pending_archive_types"]) == ["flat_b"]
    assert "pending" in e["archive_gate"]["basis"]["col_a"] and e["archive_gate"]["no_view_pack"] == ["col_a"]
