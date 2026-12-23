"""COORD 12-22 (COUNT-AUDIT audit): the tally never applied a latest merged-DRC FAIL on the counted database, nor a HOLD keyed only by directory.  Now they are a named WARN block in
PUBLISHED-COUNT with a ledger (COUNT-MDRC-WARN.tsv); no number changes unless OT_COUNT_WITHHOLD_MDRC_WARN=1 (default off).  Full publish path (stage1_tally.write)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage1_tally as S
from test_stage1_tally import CACHE, item, seed_required_ledgers

DB = "b" * 64
REC = "c" * 64
SRC = "epyc9:/srv/opentallas-scratch2/claude/L/a/signoff/"
FAIL = "1304 new markers at hard cores {'SHORT.M5': 151, 'SHORT.M4': 1035, 'M4.S.5': 108, 'M5.S.5': 10}"
DECK = "244 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}; " + S.merged_drc_gate.DECK_CLEAN_LANDING


def mrow(verdict="FAIL", text=FAIL, odb=DB, rec=REC):
    return "\t".join([odb, rec, SRC, "QC", "a", verdict, text, "2026-12-22"]) + "\n"


def publish(tmp_path, name, src=SRC):
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    rows = S.write([item("a", odb_sha256=DB, record=REC, src=src)], cache, tmp_path, name)
    return rows, (tmp_path / "lanes" / "PUBLISHED-COUNT.txt").read_text()


def numbers(text):
    return [ln for ln in text.splitlines() if not ln.startswith(("run ", "inputs:", "TOOLS", "WARN MERGED-DRC"))]


def setup(tmp_path, merged=None, dnc=None):
    lanes = seed_required_ledgers(tmp_path)
    if merged is not None:
        (lanes / "MERGED-DRC.tsv").write_text("# odb\trecord\tdir\tdie\telement\tverdict\tdetail\tdate\n" + merged)
    if dnc is not None:
        (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text("# k\tv\twhy\tdate\n" + dnc)
    return lanes


def test_a_latest_merged_fail_on_the_counted_database_is_a_named_warn_and_changes_no_number(tmp_path, monkeypatch):
    monkeypatch.delenv(S.WITHHOLD_ENV, raising=False)
    lanes = setup(tmp_path)
    rows0, base = publish(tmp_path, "now")
    assert "WARN MERGED-DRC" not in base
    unit = rows0[0]
    assert rows0[0]["signed"] == "yes"
    (lanes / "MERGED-DRC.tsv").write_text(mrow())
    rows, text = publish(tmp_path, "now2")
    warn = [ln for ln in text.splitlines() if ln.startswith("WARN MERGED-DRC FAIL")]
    assert len(warn) == 1 and "the count is NOT changed" in warn[0] and "1 counted units" in warn[0] and "signed 1" in warn[0] and S.WITHHOLD_ENV in warn[0]
    assert numbers(text) == numbers(base) and rows[0]["signed"] == "yes"
    led = (lanes / "COUNT-MDRC-WARN.tsv").read_text()
    assert "SHORT.M5" in led and DB[:12] in led and "withheld=no" in led


def test_switch_on_withholds_signed_only(tmp_path, monkeypatch):
    lanes = setup(tmp_path, merged=mrow())
    monkeypatch.setenv(S.WITHHOLD_ENV, "1")
    rows, text = publish(tmp_path, "now")
    assert rows[0]["signed"] == "no" and rows[0]["stage1"] == "yes" and "WITHHELD from signed" in text and "withheld" in (lanes / "COUNT-MDRC-WARN.tsv").read_text()


@pytest.mark.parametrize("m", [mrow("PASS"), mrow(text=DECK), mrow("UNVERIFIABLE"), mrow(odb="f" * 64, rec="e" * 64)])
def test_pass_deck_only_undecided_or_other_database_is_not_listed(tmp_path, monkeypatch, m):
    monkeypatch.delenv(S.WITHHOLD_ENV, raising=False)
    setup(tmp_path, merged=m)
    assert "WARN MERGED-DRC" not in publish(tmp_path, "now")[1]


def test_a_later_pass_of_the_same_database_ends_the_warn(tmp_path, monkeypatch):
    monkeypatch.delenv(S.WITHHOLD_ENV, raising=False)
    setup(tmp_path, merged=mrow() + mrow("PASS", "clean"))
    assert "WARN MERGED-DRC" not in publish(tmp_path, "now")[1]


def test_a_directory_only_hold_resolved_through_the_index_src_is_listed(tmp_path, monkeypatch):
    monkeypatch.delenv(S.WITHHOLD_ENV, raising=False)
    hold = "epyc9:/srv/opentallas-scratch2/claude/L/a/signoff/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC] full merged-layout DRC of its own DEF FAILS (1304 new markers)\t2026-11-30\n"
    lanes = setup(tmp_path, dnc=hold)
    rows, text = publish(tmp_path, "now")
    assert "WARN MERGED-DRC" in text and "HOLD keyed by directory only" in (lanes / "COUNT-MDRC-WARN.tsv").read_text()
    rows2, text2 = publish(tmp_path, "now2", src="epyc9:/srv/opentallas-scratch2/claude/L/other/")
    assert "WARN MERGED-DRC" not in text2                      # another directory: not this unit's database


def test_a_hold_that_names_a_record_id_is_not_dir_only(tmp_path, monkeypatch):
    monkeypatch.delenv(S.WITHHOLD_ENV, raising=False)
    hold = "epyc9:/srv/opentallas-scratch2/claude/L/a/signoff/\tHOLD\tKNOWN-DEFECT[C-X] record %s is bad\t2026-11-30\n" % REC[:16]
    setup(tmp_path, dnc=hold)
    assert "WARN MERGED-DRC" not in publish(tmp_path, "now")[1]      # hold_identities applies it by id: not this block's job


def test_a_waived_row_in_force_is_not_listed_and_a_superseded_hold_is_not_listed(tmp_path, monkeypatch):
    from test_merged_drc_waived_1222 import allow_line, ruled_of, row as wrow
    monkeypatch.delenv(S.WITHHOLD_ENV, raising=False)
    lanes = setup(tmp_path, merged=mrow() + wrow(where=SRC, el="a"))
    allow = allow_line(odb=DB, unit="a", rec12=REC[:12])
    (lanes / "MDRC-WAIVER-ALLOW.tsv").write_text("# odb\tunit\tcoord_ref\tregistered_by\trecord12\n" + allow)
    (lanes / "MDRC-WAIVER-RULED.tsv").write_text("# odb\tdie\tnote\n" + ruled_of(allow))
    assert S.merged_drc_gate.load_waived(lanes / "MERGED-DRC.tsv")                       # the waiver is in force
    assert "WARN MERGED-DRC" not in publish(tmp_path, "now")[1]
    (lanes / "MDRC-WAIVER-ALLOW.tsv").write_text("")
    assert "WARN MERGED-DRC" in publish(tmp_path, "now2")[1]                              # without the allowlist the FAIL stands


def test_a_c_merged_drc_hold_whose_database_has_a_later_pass_is_not_listed(tmp_path, monkeypatch):
    monkeypatch.delenv(S.WITHHOLD_ENV, raising=False)
    hold = "epyc9:/srv/opentallas-scratch2/claude/L/a/signoff/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC] full merged-layout DRC of its own DEF FAILS\t2026-11-30\n"
    setup(tmp_path, merged=mrow() + mrow("PASS", "clean"), dnc=hold)
    assert "WARN MERGED-DRC" not in publish(tmp_path, "now")[1]
