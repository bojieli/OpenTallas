"""LEDGER-COLUMNS 12-16: a .tsv ledger written before a column was added keeps its narrower header while the current writer appends wider
rows underneath, so every reader that indexes positionally is silently off by the difference.

Measured on the hub 2026-12-16: ~/coord/lanes/NEXT-ITERATION.tsv declares 9 columns and 92 of its 106 data rows carry 11
(field-count histogram {9: 14, 11: 92}), because cong_class and fix were added to record_next_iteration() after the file existed and the
writer only ever emits a header for a file that is not there yet.  29 of those rows are the ones that record NOT-CONGESTED / fix:none
beside their own overflow column at 1136-55007 -- and a positional reader never reaches those two fields at all.
    python3 -m pytest -q tools/autopilot/test_tsv_reheader.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "fleet"))
sys.path.insert(0, str(HERE.parents[1] / "physical/common_flow"))
import autopilot as AP  # noqa: E402

OLD9 = "time\ttype\thost\toverflow\tstopped_at\thotspot_um\tkept_db\towner\tsource\n"
ROW11 = "2026-12-07 13:46:19\tot_s81sl_leaf__t43\tepyc8\t55007\tGRT ITER_OVERFLOW\t(1118,301)-(1161,344)um\tepyc8:/k\tKIT-WAVE-3\tautopilot f598725b64df\tNOT-CONGESTED\tnone\n"
ROW9 = "2026-12-06 20:15 PST\tcoll_core\tepyc9\tunread\tDRT 132890\tunread\tnone\tQC-WIDEN\tCodex\n"


def hdr():
    return AP.NEXT_ITERATION_HEADER


def widths(text):
    return [len(ln.split("\t")) for ln in text.splitlines()]


def test_the_header_names_every_column_the_writer_emits():
    """The writer's header and its row must have the same width, or the file it creates is born mismatched."""
    assert len(AP.NEXT_ITERATION_COLS) == 11
    assert AP.NEXT_ITERATION_COLS[-2:] == ("cong_class", "fix")
    assert hdr().rstrip("\n").split("\t") == list(AP.NEXT_ITERATION_COLS)


def test_a_narrow_header_over_wide_rows_is_reheaded_not_appended_to():
    """The real hub shape: 9-column header, 11-field rows."""
    out, padded, wider = AP.tsv_reheader(OLD9 + ROW11 + ROW9, hdr())
    assert widths(out) == [11, 11, 11]            # header and every row now agree
    assert padded == 1 and wider == 0             # the 9-field row was padded; nothing was wider than the header
    assert out.splitlines()[0] == hdr().rstrip("\n")
    assert out.splitlines()[1].split("\t")[-2:] == ["NOT-CONGESTED", "none"]      # the wide row kept its two fields
    assert out.splitlines()[2].split("\t")[-2:] == ["", ""]                        # the narrow row was padded, not dropped


def test_a_row_wider_than_the_header_is_counted_never_truncated():
    """Truncating a row would destroy the evidence the row exists to carry, so it is reported instead."""
    wide = ROW11.rstrip("\n") + "\textra\n"
    out, padded, wider = AP.tsv_reheader(OLD9 + wide, hdr())
    assert wider == 1 and padded == 0
    assert out.splitlines()[1].split("\t")[-1] == "extra" and widths(out)[1] == 12


def test_a_matching_header_is_left_exactly_alone():
    """Byte-identical, not merely equivalent: a correct ledger must never be rewritten.  The blank line is the witness -- the
    pad/rebuild path would normalise it into a row of empty fields, so returning early is what preserves the file as it stands."""
    same = hdr() + ROW11
    out, padded, wider = AP.tsv_reheader(same, hdr())
    assert out == same and (padded, wider) == (0, 0)
    odd = hdr() + ROW11 + "\n" + ROW11            # a blank line between two rows
    out2, padded2, wider2 = AP.tsv_reheader(odd, hdr())
    assert out2 == odd and (padded2, wider2) == (0, 0)
    assert "\n\n" in out2                          # the blank line survived verbatim; it was not padded into 11 empty fields


def test_a_file_with_no_header_keeps_every_row():
    """The first line counts as a header only when its first field is the header's first column name."""
    out, padded, wider = AP.tsv_reheader(ROW11, hdr())
    assert len(out.splitlines()) == 2 and out.splitlines()[0] == hdr().rstrip("\n")
    assert out.splitlines()[1] == ROW11.rstrip("\n") and (padded, wider) == (0, 0)
    assert AP.tsv_reheader("", hdr()) == (hdr(), 0, 0)


def test_the_writer_reheads_an_existing_narrow_ledger_before_appending(tmp_path):
    """End to end: record_next_iteration must not append an 11-field row under a 9-column header."""
    out = tmp_path / "NEXT-ITERATION.tsv"
    out.write_text(OLD9 + ROW9)
    line = ("OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=dsdv_slice_kv512_C__t1 rule=ITER_OVERFLOW overflow=139997 "
            "hot=(387,387)-(430,430)um share=7% cong_total=139997 cong_class=OVER-MACRO fix=m9-grant; iteration 10; "
            "NEXT-ITERATION record NEXT_ITERATION.json (OVERFLOW-STOP)")
    assert AP.record_next_iteration(dict(host="epyc7", path="/k", lane="CONGCLASS", id="j1"), line, out)
    text = out.read_text()
    assert set(widths(text)) == {11}, widths(text)          # NOT {9, 11}: no row is left under the wrong header
    assert text.splitlines()[0] == hdr().rstrip("\n")
    assert text.splitlines()[-1].split("\t")[-2:] == ["OVER-MACRO", "m9-grant"]
    assert text.splitlines()[1].split("\t")[1] == "coll_core"    # the pre-existing row survived, padded


def test_a_fresh_ledger_is_born_with_the_full_header(tmp_path):
    out = tmp_path / "NEXT-ITERATION.tsv"
    line = ("OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=t rule=ITER_OVERFLOW overflow=5000 "
            "hot=(1,2)-(3,4)um share=9% cong_class=CHANNEL fix=widen-channel; x; NEXT-ITERATION record NEXT_ITERATION.json (OVERFLOW-STOP)")
    assert AP.record_next_iteration(dict(host="epyc7", path="/k", id="j2"), line, out)
    assert set(widths(out.read_text())) == {11}
