"""exclude_autolift: a row lifts only when a signed record of the unit sits on a database that was not signed when it was excluded."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exclude_autolift as X

ROWS = ["# h", "QC\ta\tstale AUTOLIFT:aaaaaaaaaaaa,bbbbbbbbbbbb", "QC\tb\tstale AUTOLIFT:cccccccccccc", "QC\tc\tno marker", "QC\td\tx AUTOLIFT:dddddddddddd"]


def test_lift_only_on_a_new_database():
    new, gone = X.lift(ROWS, {"a": {"aaaaaaaaaaaa"}, "b": {"cccccccccccc", "eeeeeeeeeeee"}, "c": {"ffffffffffff"}})
    assert gone == [("QC", "b")] and "QC\tb\tstale AUTOLIFT:cccccccccccc" not in new and len(new) == 4
    assert X.lift(ROWS, {})[1] == []
