"""MUTATION-CHECK-1221 follow-up (PR G): the still-green guards of #427 relay_final / --final-host and #431 legacy_m12_arm.  Each test names the condition it
holds; the mutation that turns it red is in the PR text.  Equivalent mutants are named as such at the end."""
import calendar
import hashlib
import json
import os
import time
from types import SimpleNamespace

import pytest

from test_m11_exception import env, X, refused  # noqa: F401
from test_m11_exception_provisional import prov  # noqa: F401
from test_m11_legacy_m12 import PIN, TYPE, pair, preview  # noqa: F401

# ---------------------------------------------------------------- #427 relay_final: the record / database evidence, on fakes that pass every digest
KIT = "/r/arm/gen/unit_a"
BASE = "/r/arm/gen/unit_a/run/results/asap7/dp_unit_a/base"
DB = "b" * 64


class Relay:
    """source, destination and hub in one: identical digests everywhere, the destination's record and the hub tally as given"""

    def __init__(self, host, raw=b"", tally=b"", final=DB):
        self.host, self.raw, self.tally, self.final = host, raw, tally, final

    def sha256(self, path):
        return self.final if path.endswith("6_final.odb") else "d" * 64

    def read(self, path):
        return self.tally if path == X.HUB_TALLY else self.raw


def relay(monkeypatch, record=None, tally_db=DB, final=DB):
    monkeypatch.setattr(X, "placed_db", lambda kit: BASE + "/3_place.odb")
    rec = dict(stage=1, name="dp_unit_a", max_layer_used="M11", inputs=dict(kit=KIT, odb=os.path.join(BASE, "6_final.odb"), odb_sha256=DB))
    rec.update(record or {})
    raw = json.dumps(rec).encode()
    tally = ("unit\tdie\tstage1\trecord\todb_sha256\nunit_a\tS81\tyes\t%s\t%s\n" % (hashlib.sha256(raw).hexdigest(), tally_db)).encode()
    return X.relay_final(Relay("src"), Relay("dest", raw, final=final), Relay("hub", tally=tally), KIT, "/log", "/mp", "unit_a", "S81")


def test_relay_positive_control(monkeypatch):
    assert relay(monkeypatch)[0] == DB


def test_relay_record_database_digest_must_equal_the_tally_digest(monkeypatch):
    """inputs.odb_sha256 of the record is a third witness besides the hub row and the destination file: a record naming another database is refused"""
    with pytest.raises(X.Refused) as e:
        relay(monkeypatch, record=dict(inputs=dict(kit=KIT, odb=os.path.join(BASE, "6_final.odb"), odb_sha256="c" * 64)))
    assert e.value.code == "RELAY" and "digest mismatch" in str(e.value)


@pytest.mark.parametrize("short", ["b" * 12, "B" * 64, "b" * 63 + "g", "b" * 65])
def test_relay_database_digest_must_be_a_full_lowercase_hex_sha256(monkeypatch, short):
    """the tally row, the record and the destination file all agree on the odd digest: only the 64-hex rule refuses it"""
    with pytest.raises(X.Refused) as e:
        relay(monkeypatch, record=dict(inputs=dict(kit=KIT, odb=os.path.join(BASE, "6_final.odb"), odb_sha256=short)), tally_db=short, final=short)
    assert e.value.code == "RELAY" and "digest mismatch" in str(e.value)


# ---------------------------------------------------------------- #427 --final-host in build_row
def args(**kw):
    base = dict(kit="/x", m9_kit="/y", host="", m9_host=None, launch_host=None, owner_waiver=None, final_host="dest", counted=True, provisional=None, unit="")
    base.update(kw)
    return SimpleNamespace(**base)


def test_final_host_with_counted_passes_the_relay_flag_check():
    with pytest.raises(X.Refused) as e:
        X.build_row(args())                       # "/x" is no kit dir: the UNIT refusal that follows shows the RELAY check was passed
    assert e.value.code == "UNIT"


@pytest.mark.parametrize("name,kw", [("final_host_without_counted", dict(counted=False)), ("final_host_with_provisional", dict(provisional="OWNER 12-18"))])
def test_final_host_needs_a_counted_full_row(name, kw):
    with pytest.raises(X.Refused) as e:
        X.build_row(args(**kw))
    assert e.value.code == "RELAY" and "--final-host requires a counted full row" in str(e.value)


# ---------------------------------------------------------------- #431 legacy_m12_arm
@pytest.fixture
def legacy(pair, capsys):
    f = preview(pair, capsys)
    row = f.read_text().removeprefix("DRY-RUN ").rstrip("\n").split("\t")
    path = str(pair[2])
    rows = X._rows_of(X._read(path))

    def call(rows=rows, row=row, dry=True, reviewed=None):
        return X.legacy_m12_arm(path, rows, list(row), PIN, dry, reviewed)
    call.rows, call.row, call.path = rows, row, path
    return call


def test_legacy_positive_control(legacy):
    assert legacy()[0] == legacy.row[0]


def test_the_historical_row_must_have_exactly_the_seven_columns(legacy):
    """a row of the type with an extra or a missing column is not the one unbound counted M12 row.  (Equivalent to the column compare below it:
    hits[0][4:] must be exactly three values; kept as the behavior contract.)"""
    typ_rows = [i for i, r in enumerate(legacy.rows) if r[0].strip() == TYPE]
    assert len(typ_rows) == 1
    for change in (lambda r: r + ["extra"], lambda r: r[:-1]):
        rows = [list(r) for r in legacy.rows]
        rows[typ_rows[0]] = change(rows[typ_rows[0]])
        with pytest.raises(X.Refused) as e:
            legacy(rows=rows)
        assert e.value.code == "LEGACY"


def test_old_stack_row_of_the_same_type_but_another_database_makes_it_ambiguous(legacy, pair):
    """the second OLD-STACK selector: a row of this TYPE under another database sha is a second candidate, not ignored"""
    stack = pair[2].with_name("OLD-STACK.tsv")
    stack.write_text(stack.read_text() + "%s\tKV\t%s\tM12\n" % ("e" * 64, TYPE))
    with pytest.raises(X.Refused) as e:
        legacy()
    assert e.value.code == "LEGACY" and "ambiguous or missing exact OLD-STACK" in str(e.value)


def test_old_stack_row_of_another_type_under_the_same_database_prefix_makes_it_ambiguous(legacy, pair):
    """the first OLD-STACK selector: a row whose database starts with this pin's 12 hex but is another sha (and another type) is a second candidate, not ignored"""
    stack = pair[2].with_name("OLD-STACK.tsv")
    stack.write_text(stack.read_text() + "%s\tKV\tother_type\tM12\n" % (PIN[:12] + "f" * 52))
    with pytest.raises(X.Refused) as e:
        legacy()
    assert e.value.code == "LEGACY" and "ambiguous or missing exact OLD-STACK" in str(e.value)


def write_review(tmp_path, text):
    f = tmp_path / "review.tsv"
    f.write_text(text)
    return str(f)


def test_the_write_needs_the_reviewed_expiry(legacy, tmp_path):
    dry = legacy()
    reviewed = write_review(tmp_path, "DRY-RUN " + "\t".join(dry).replace(" expires=", " noexpiry=") + "\n")
    with pytest.raises(X.Refused) as e:
        legacy(dry=False, reviewed=reviewed)
    assert e.value.code == "LEGACY" and "missing reviewed expiry" in str(e.value)


def _expiry_row(legacy, expiry):
    row = list(legacy.row)
    row[2] = row[2].rsplit(" expires=", 1)[0] + " expires=" + expiry + "]"
    return row


def test_a_non_canonical_expiry_is_refused_even_inside_the_lease(legacy, tmp_path, monkeypatch):
    """:60 seconds parse (strptime allows a leap second) and timegm normalises them into the next minute, inside the 48 h lease; the round trip catches it"""
    now = calendar.timegm(time.strptime("2026-12-23T10:00:00Z", "%Y-%m-%dT%H:%M:%SZ"))
    monkeypatch.setattr(X, "_now", lambda: now)
    for expiry, ok in (("2026-12-23T17:56:20Z", True), ("2026-12-23T17:56:60Z", False)):
        row = _expiry_row(legacy, expiry)
        dry = X.legacy_m12_arm(legacy.path, legacy.rows, row, PIN, True, None)
        reviewed = write_review(tmp_path, "DRY-RUN " + "\t".join(dry) + "\n")
        if ok:
            assert X.legacy_m12_arm(legacy.path, legacy.rows, row, PIN, False, reviewed)[2].endswith("expires=" + expiry + "]")
        else:
            with pytest.raises(X.Refused) as e:
                X.legacy_m12_arm(legacy.path, legacy.rows, row, PIN, False, reviewed)
            assert e.value.code == "LEGACY" and "expired or extended provisional lease" in str(e.value)
