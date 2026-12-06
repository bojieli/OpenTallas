"""leaf_tap_repair row: refuses a type regex that matches nothing; hands the matched soft types to street_rule.tap_repair and writes its record."""
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_tap_repair as LT


def test_no_match_refuses():
    with pytest.raises(ValueError):
        LT.run({"partition_types": {"a": {}}}, "^zzz$", "p.json")


def test_matched_types_go_to_tap_repair(monkeypatch):
    import street_rule as SR
    seen = {}
    monkeypatch.setattr(SR, "tap_repair", lambda Q, names, path, log=print: seen.setdefault("n", names) and {n: {"mode": "grid+explicit", "legal_moves": []} for n in names})
    Q = {"partition_types": {"ot_a": {}, "ot_b": {}, "hard1": {"hard": True}}}
    rep = LT.run(Q, "^(ot_a|hard1)$", "p.json")
    assert seen["n"] == ["ot_a"] and list(rep) == ["ot_a"]
