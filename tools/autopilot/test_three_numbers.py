import pytest

import three_numbers as tn

DRC = "KNOWN DEFECT 12-27 (COORD): real M1/V1 DRC markers; database " + "a" * 64


def row(unit="u", die="QC", signed="yes", sha="a" * 64, **kw):
    r = dict(die=die, unit=unit, stage1="yes", signed=signed, odb_sha256=sha, drc_router="0.0",
             router_drc="", record_drc="", mdrc_recheck="")
    r.update(kw)
    return r


def mid_row(sha="a" * 12, verdict="clean", control="PASS planted M2.S.1", deck="d" * 12):
    return "\t".join((sha, verdict, deck, control, "")) + "\n"


def lanes(tmp_path, results="a" * 12 + "\tclean\t\n", excl="", ack="", cores="", hold="", mid=mid_row() + mid_row("c" * 12)):
    for name, body in (("M1V1-RESULTS", results), ("SIGNED-EXCLUDE", excl), ("COUNT-DROP-ACK", ack),
                       ("PARENT-CORES", cores), ("TIMING-HOLD", hold), ("TIMING-PASS", ""), ("MID-RESULTS", mid)):
        (tmp_path / (name + ".tsv")).write_text("# x\n" + body)
    return tmp_path


def one(tmp_path, r, **kw):
    return tn.table([r], lanes(tmp_path, **kw))[0][1]


def test_clean_needs_a_result(tmp_path):
    assert one(tmp_path, row()) == ("clean", "pass", "clean")
    assert one(tmp_path, row(sha="b" * 64))[2] == "unknown"


def test_drc_only_removal_keeps_timing_and_is_a_drc_error(tmp_path):
    got = one(tmp_path, row(signed="no"), excl="QC\tu\t%s\n" % DRC, ack="p\tsigned_designs\tu\td\twhy\n")
    assert got == ("clean", "pass", "errors")


@pytest.mark.parametrize("reason", ["LOGIC DEFECT: M1/V1 too", DRC + "; supply voltage drop"])
def test_other_grounds_do_not_restore_timing(tmp_path, reason):
    got = one(tmp_path, row(signed="no"), excl="QC\tu\t%s\n" % reason, ack="p\tsigned_designs\tu\td\twhy\n")
    assert got[1] == "not-shown"


def test_timing_hold_and_never_signed(tmp_path):
    kw = dict(excl="QC\tu\t%s\n" % DRC, ack="p\tsigned_designs\tu\td\twhy\n")
    assert one(tmp_path, row(signed="no"), hold="QC\tu\tNOT SIGNED record\n", **kw)[1] == "not-shown"
    assert one(tmp_path, row(signed="no"), excl="QC\tu\t%s\n" % DRC)[1] == "not-shown"


def test_parent_follows_its_core(tmp_path):
    cores = "QC\tu\t" + "c" * 12 + "\n"
    assert one(tmp_path, row(), cores=cores)[2] == "unknown"
    res = "a" * 12 + "\tclean\t\n" + "c" * 12 + "\tdirty\t\n"
    assert one(tmp_path, row(), cores=cores, results=res)[2] == "errors"


def test_router_and_missing_results(tmp_path):
    assert one(tmp_path, row(drc_router="3.0"))[0] == "errors"
    assert one(tmp_path, row(drc_router=""))[0] == "unknown"
    with pytest.raises(ValueError):
        tn.table([row()], lanes(tmp_path, results=""))


def test_text_counts(tmp_path):
    out = tn.text([row(), row(die="die", unit="x"), row(die="KV", unit="k", sha="b" * 64)], lanes(tmp_path))
    assert "of 2 routed" in out and "1 (S81 0, HEAD 0, QC 1, KV 0); DRC errors 0" in out


def test_published_text_marks_old_headline_superseded():
    import stage1_tally as S
    rows = [dict(die="QC", stage1="yes", signed="no")]
    txt = S.published_text(rows, "t", "r", {}, "s", three="THREE NUMBERS (x)\n")
    lines = txt.split("\n")
    assert lines.index("THREE NUMBERS (x)") < next(i for i, x in enumerate(lines) if x.startswith("HEADLINE (superseded"))
    assert "HEADLINE (use this one)" not in txt
    assert "HEADLINE (use this one)" in S.published_text(rows, "t", "r", {}, "s")


def test_three_block_missing_input_does_not_stop_the_count(tmp_path):
    import stage1_tally as S
    assert S.three_block([], tmp_path).startswith("THREE NUMBERS: NOT COMPUTED")


def test_verified_timing_pass_counts_only_on_its_database():
    row = dict(die="QC", unit="u", odb_sha256="a" * 64, signed="no", drc_router="0")
    data = ({}, {}, set(), {}, set())
    assert tn.classify(row, *data, {("QC", "u", "a" * 12): ""})[1] == "pass"
    assert tn.classify(row, *data, {("QC", "u", "b" * 12): ""})[1] == "not-shown"


ROW = dict(die="QC", unit="u", odb_sha256="a" * 64, signed="no", drc_router="0")
LOGIC = {("QC", "u"): ["FAULT PROVEN x; database " + "a" * 64]}


def test_hold_or_non_drc_exclusion_beats_timing_pass():
    ok = {("QC", "u", "a" * 12): ""}
    assert tn.classify(ROW, {}, LOGIC, set(), {}, set(), ok)[1] == "not-shown"
    assert tn.classify(ROW, {}, {}, set(), {}, {("QC", "u")}, ok)[1] == "not-shown"


def test_rebuilt_database_lifts_only_the_old_database_exclusion():
    ok = {("QC", "u", "a" * 12): "c" * 12}
    assert tn.classify(ROW, {}, LOGIC, set(), {}, set(), ok)[1] == "pass"
    other = {("QC", "u"): LOGIC[("QC", "u")] + ["KNOWN DEFECT: supply voltage drop"]}
    assert tn.classify(ROW, {}, other, set(), {}, set(), ok)[1] == "not-shown"


def test_drc_removal_is_bound_to_its_database():
    why = "KNOWN DEFECT 12-27: M1/V1 DRC markers; database "
    args = lambda sha: ({}, {("QC", "u"): [why + sha * 64]}, {"u"}, {}, set())
    assert tn.classify(ROW, *args("a"))[1] == "pass"
    assert tn.classify(ROW, *args("b"))[1] == "not-shown"


@pytest.mark.parametrize("gone", ["M1V1-RESULTS", "SIGNED-EXCLUDE", "COUNT-DROP-ACK", "PARENT-CORES", "TIMING-HOLD", "TIMING-PASS"])
def test_any_missing_input_gives_no_numbers(tmp_path, gone):
    for n in ["M1V1-RESULTS", "SIGNED-EXCLUDE", "COUNT-DROP-ACK", "PARENT-CORES", "TIMING-HOLD", "TIMING-PASS"]:
        if n != gone:
            (tmp_path / (n + ".tsv")).write_text("a\tdirty\tx\n")
    with pytest.raises(OSError):
        tn.inputs(tmp_path)


def test_not_computed_keeps_the_old_headline_label():
    import stage1_tally as S
    rows = [dict(die="QC", stage1="yes", signed="no")]
    txt = S.published_text(rows, "t", "r", {}, "s", three="THREE NUMBERS: NOT COMPUTED this run (x)\n")
    assert "HEADLINE (use this one)" in txt


def test_published_file_leads_with_three_numbers_and_labels_old_table():
    import stage1_tally as S
    three = "THREE NUMBERS (x)\n  1 ROUTED\n"
    body = "skipped\nrun 1\n" + three + "HEADLINE\nTHREE-NUMBER TABLE (strict, per die)\nnumber\n"
    out = S.three_first(three, body)
    assert out.startswith(three) and out.count("THREE NUMBERS (x)") == 1
    assert "SUPERSEDED by THREE NUMBERS at the top (old definition, kept for tools): THREE-NUMBER TABLE" in out
    assert S.three_first("THREE NUMBERS: NOT COMPUTED this run (x)\n", body) == body


DECK = ["KNOWN DEFECT 12-28 (COORD): real full-deck markers M4.S.3=63 M4.S.4=35 (DECK-CENSUS batch 3); database " + "a" * 64,
        "KNOWN DEFECT 12-28 (COORD): proven unwaived deck markers (M4.S.3=4); db " + "a" * 12]


@pytest.mark.parametrize("reason", DECK)
def test_deck_marker_removal_keeps_timing_and_is_a_drc_error(tmp_path, reason):
    got = one(tmp_path, row(signed="no"), excl="QC\tu\t%s\n" % reason, ack="p\tsigned_designs\tu\td\twhy\n")
    assert got == ("clean", "pass", "errors")


@pytest.mark.parametrize("extra", ["; supply voltage drop", "; LOGIC DEFECT"])
def test_deck_marker_row_with_another_ground_does_not_pass_timing(tmp_path, extra):
    got = one(tmp_path, row(signed="no"), excl="QC\tu\t%s\n" % (DECK[0] + extra), ack="p\tsigned_designs\tu\td\twhy\n")
    assert got[1] == "not-shown"


def test_no_mid_result_is_not_clean(tmp_path):
    assert one(tmp_path, row())[2] == "clean"
    assert one(tmp_path, row(), mid="")[2] == "unknown"                                  # the mutation: the result removed
    assert one(tmp_path, row(), mid=mid_row("b" * 12))[2] == "unknown"                  # a result on another database
    (tmp_path / "MID-RESULTS.tsv").unlink()
    assert tn.table([row()], tmp_path)[0][1] == ("clean", "pass", "unknown")            # no file: published, nothing clean


@pytest.mark.parametrize("bad", [mid_row(control=""), mid_row(control="FAIL planted not seen"), mid_row(control="not run"),
                                 mid_row(deck=""), "a" * 12 + "\tclean\n"])
def test_mid_clean_needs_a_passed_planted_control(tmp_path, bad):
    assert one(tmp_path, row(), mid=bad)[2] == "unknown"


def test_mid_dirty_is_a_drc_error_and_wins(tmp_path):
    assert one(tmp_path, row(), mid=mid_row(verdict="dirty", control="") )[2] == "errors"
    assert one(tmp_path, row(), mid=mid_row() + mid_row(verdict="dirty"))[2] == "errors"
    assert one(tmp_path, row(), mid=mid_row(verdict="dirty") + mid_row())[2] == "errors"


def test_parent_needs_the_core_mid_result(tmp_path):
    cores, res = "QC\tu\t" + "c" * 12 + "\n", "a" * 12 + "\tclean\t\n" + "c" * 12 + "\tclean\t\n"
    assert one(tmp_path, row(), cores=cores, results=res)[2] == "clean"
    assert one(tmp_path, row(), cores=cores, results=res, mid=mid_row())[2] == "unknown"
    assert one(tmp_path, row(), cores=cores, results=res, mid=mid_row() + mid_row("c" * 12, "dirty"))[2] == "errors"


def test_headline_text_follows_the_mid_results(tmp_path):
    assert "proven): 1 (S81 0, HEAD 0, QC 1, KV 0)" in tn.text([row()], lanes(tmp_path))
    assert "proven): 0 (S81 0, HEAD 0, QC 0, KV 0)" in tn.text([row()], lanes(tmp_path, mid=""))
