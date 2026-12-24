"""OWNER 12-23 "up to M11 no longer an exception": one wildcard row per die (unit *, layer M11, counted (OWNER 12-23: M11 default)) grants M10+M11 to every unit
and database of that die and never M12+ (tally_marks.m10_m11_exceptions / granted / old_stack)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tally_marks as T  # noqa: E402

HEAD = "unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n"
ROW = "*\tM11\tOWNER 12-23\tCOUNT-AUDIT\tcounted (OWNER 12-23: M11 default)\ts81\t-\n"
SHA = "a" * 64


def lanes(tmp_path, text):
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(HEAD + text)
    return tmp_path


def test_the_wildcard_grants_m10_and_m11_to_any_unit_and_database_of_its_die(tmp_path):
    exc = T.m10_m11_exceptions(lanes(tmp_path, ROW))
    assert exc == [("*", "s81", 11, "")]
    for lay in (10, 11):
        assert T.granted(exc, "any_unit", "S81", SHA, lay) and T.granted(exc, "other", "s81", "b" * 64, lay)
    assert not T.granted(exc, "any_unit", "kv", SHA, 11)                    # another die
    assert not T.granted(exc, "any_unit", "", SHA, 11)                      # no die


def test_m12_and_m13_are_never_granted_by_any_row(tmp_path):
    exc = T.m10_m11_exceptions(lanes(tmp_path, ROW + "u\tM11\tr\tO\tcounted at stage 1 (cited db)\ts81\t%s\n" % SHA[:12]))
    for lay in (12, 13):
        assert not T.granted(exc, "u", "s81", SHA, lay) and not T.granted(exc, "x", "s81", SHA, lay)


def test_a_wildcard_without_die_or_layer_or_the_exact_basis_is_refused(tmp_path):
    for bad in ("*\tM11\tr\tO\tcounted (OWNER 12-23: M11 default)\t-\t-\n",          # no die
                "*\tM10\tr\tO\tcounted (OWNER 12-23: M11 default)\ts81\t-\n",         # layer M10
                "*\tM11\tr\tO\tcounted at stage 1 (cited db)\ts81\t-\n",              # other basis
                "*\tM11\tr\tO\tarm (not counted)\ts81\t-\n"):
        assert T.m10_m11_exceptions(lanes(tmp_path, bad)) == [], bad


def test_old_stack_drops_an_m11_database_with_no_row_and_keeps_m12(tmp_path):
    ln = lanes(tmp_path, ROW)
    (ln / "OLD-STACK.tsv").write_text("%s\ts81\tunit_a\tM11\n%s\ts81\tunit_b\tM13\n%s\tkv\tunit_c\tM11\n" % (SHA, "b" * 64, "c" * 64))
    assert T.old_stack(ln) == {"b" * 64, "c" * 64}                           # M13 stays marked; the other die's M11 stays marked
