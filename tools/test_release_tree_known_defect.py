"""OWNER 11-29 ~22:40: a record with a recorded known defect does not count; the defect is a visible field of the retired record."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import release_tree_plan as p  # noqa: E402

REC = {"verdict": "SIGNED"}


def test_known_defect_field_never_counts():
    judge = p._PROV_NS["counts_signed"]
    assert judge(dict(REC)) and not judge(dict(REC, known_defect="C-X"))


def test_defect_hold_keeps_the_class_on_the_retired_record():
    recs = [dict(name="n", top="t", generated="g", scan_host="h", path="/d/signoff.json")]
    rows = [dict(host="h", dir="/d/", state="HOLD", reason="KNOWN-DEFECT[C-X]: why", date="11-29")]
    kept, gone = p.split_dnc(recs, rows)
    assert not kept and gone[0]["known_defect"] == "C-X"


def test_auto_export_defect_field_is_held(tmp_path):
    led = tmp_path / "ledger.json"
    led.write_text('{"units": {"a": {"host": "h", "signoff": "/d/signoff.json", "known_defect": "C-PG-OPEN-SUPPLY"}, "b": {"host": "h", "signoff": "/e/signoff.json"}}}')
    rows = p.ledger_defect_rows(led)
    assert len(rows) == 1 and rows[0]["dir"] == "/d/" and rows[0]["state"] == "HOLD" and rows[0]["reason"].startswith("KNOWN-DEFECT[C-PG-OPEN-SUPPLY]")
