import pytest

import three_numbers as tn

DRC = "KNOWN DEFECT 12-27 (COORD): real M1/V1 DRC markers"


def row(unit="u", die="QC", signed="yes", sha="a" * 64, **kw):
    r = dict(die=die, unit=unit, stage1="yes", signed=signed, odb_sha256=sha, drc_router="0.0",
             router_drc="", record_drc="", mdrc_recheck="")
    r.update(kw)
    return r


def lanes(tmp_path, results="a" * 12 + "\tclean\t\n", excl="", ack="", cores="", hold=""):
    for name, body in (("M1V1-RESULTS", results), ("SIGNED-EXCLUDE", excl), ("COUNT-DROP-ACK", ack),
                       ("PARENT-CORES", cores), ("TIMING-HOLD", hold)):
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
    assert tn.classify(row, *data, {("QC", "u", "a" * 12)})[1] == "pass"
    assert tn.classify(row, *data, {("QC", "u", "b" * 12)})[1] == "not-shown"
