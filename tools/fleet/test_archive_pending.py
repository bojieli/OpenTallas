"""COORD 12-24: the host-held archive marker lanes/ARCHIVE-PENDING.tsv.  A counted unit whose database AGIdock cannot take yet counts as 'archive pending' when two
DIFFERENT hosts hold it, read back < 72 h ago; an INDEX row of the same database takes precedence; an expired marker is no longer a basis."""
import json
import pathlib
import sys
import time

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import archive_gate as AG  # noqa: E402
import archive_pending as AP  # noqa: E402

DIE, EL = "qwen_compute", "slw_x__clf1"
DB, REC, OTHER = "a" * 64, "d" * 64, "b" * 64
REF = "epyc2:/w/%s/signoff/signoff.json SIGNED-NO-TAG" % EL
NOW = 1_800_000_000.0


def stamp(ago_h):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(NOW - ago_h * 3600))


def mrow(**kw):
    d = dict(die=DIE, unit=EL, record_sha256=REC, db_sha256=DB, meta_sha256=REC, host1="epyc7", db_path1="/s/a/6_final.odb", db_sha1=DB, readback1_utc=stamp(1),
             host2="epyc9", db_path2="/s/b/6_final.odb", db_sha2=DB, readback2_utc=stamp(2), reason="agidock full")
    d.update(kw)
    return "\t".join(d[c] for c in AP.COLUMNS) + "\n"


HEAD = "# ledger\n" + "\t".join(AP.COLUMNS) + "\n"
IHEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"


def irow(sha, status="RTX-FULL-AGI-META", rec="e" * 64):
    return "\t".join([DIE, EL, "t", rec, "/archive/x/6_final.odb", "", "1", sha, "", "/archive/x/signoff.json", status, "AUTO-EXPORT"]) + "\n"


def run(tmp_path, markers=(), index=(), db=DB, rec=REC, now=NOW):
    (tmp_path / "lanes").mkdir(exist_ok=True)
    if markers is not None:
        (tmp_path / "lanes" / "ARCHIVE-PENDING.tsv").write_text(HEAD + "".join(markers))
    p = tmp_path / "idx.json"
    p.write_text(json.dumps({"agidock": [], "agidock_listed": now, "agidock_index_tsv": IHEAD + "".join(index)}))
    g = AG.Gate(listing=str(p), store=str(tmp_path / "nostore"), coord=str(tmp_path), now=now)
    c = dict(signed_records=[dict(path="/w/%s/signoff/signoff.json" % EL, scan_host="epyc2", odb_sha=db, store_id=rec)],
             plans={"p": dict(die=DIE, signed_types={EL: [REF]}, signed_cores={}, signed_designs={}, designs={}, plan_types={})})
    c = AG.apply(c, g)
    ent = c["plans"]["p"]
    return EL in ent["signed_types"], ent, c


def test_a_valid_marker_counts_the_unit_with_an_archive_pending_basis(tmp_path):
    ok, ent, c = run(tmp_path, [mrow()])
    assert ok and ent["archive_gate"]["basis"][EL].startswith("ARCHIVE-PENDING hosts epyc7 + epyc9 until ")
    assert c["archive_gate"]["archive_pending_warnings"] == []


def test_no_marker_file_or_no_row_leaves_the_unit_pending_archive(tmp_path):
    assert not run(tmp_path, None)[0]
    assert not run(tmp_path, [])[0]


@pytest.mark.parametrize("kw", [
    dict(record_sha256="d" * 63), dict(db_sha256="A" * 64), dict(meta_sha256="c" * 64), dict(db_sha1="b" * 64), dict(db_sha2="b" * 64),
    dict(host2="epyc7"), dict(host2="EPYC7"), dict(host1=""), dict(host2=""), dict(record_sha256="d" * 65, meta_sha256="d" * 65), dict(db_sha256=" " + DB[1:]), dict(db_path1="s/a"), dict(db_path2="rel"),
    dict(readback1_utc="2027-01-01 00:00"), dict(readback2_utc="soon"), dict(readback1_utc=stamp(73)), dict(readback2_utc=stamp(72.5)),
    dict(readback1_utc=stamp(-2)), dict(readback2_utc="2027-13-45T00:00:00Z"),
])
def test_each_broken_condition_refuses_the_marker(tmp_path, kw):
    ok, ent, _ = run(tmp_path, [mrow(**kw)])
    assert not ok and EL in ent["pending_archive_types"]


def test_a_row_with_a_missing_field_is_refused(tmp_path):
    assert not run(tmp_path, [mrow().rstrip("\n").rsplit("\t", 1)[0] + "\n"])[0]


def test_the_marker_must_name_a_counted_record_and_database(tmp_path):
    assert not run(tmp_path, [mrow(record_sha256="f" * 64, meta_sha256="f" * 64)])[0]       # a record the unit does not count
    assert not run(tmp_path, [mrow(db_sha256=OTHER, db_sha1=OTHER, db_sha2=OTHER)])[0]      # a database the counted record did not judge
    assert not run(tmp_path, [mrow(unit="other_unit")])[0]                                    # another unit
    assert not run(tmp_path, [mrow(die="s81")])[0]                                            # another die


def test_the_age_is_the_older_read_back_not_the_newer(tmp_path):
    assert run(tmp_path, [mrow(readback1_utc=stamp(71), readback2_utc=stamp(0))])[0]
    assert not run(tmp_path, [mrow(readback1_utc=stamp(0), readback2_utc=stamp(73))])[0]


def test_an_expired_marker_is_no_longer_signed_and_says_why(tmp_path):
    ok, ent, _ = run(tmp_path, [mrow(readback1_utc=stamp(80))])
    assert not ok and "72 h" in ent["archive_gate"]["why"][EL]["archive_pending"]


def test_a_marker_within_24_h_of_its_end_counts_and_warns(tmp_path):
    ok, _, c = run(tmp_path, [mrow(readback1_utc=stamp(50))])
    assert ok and len(c["archive_gate"]["archive_pending_warnings"]) == 1
    ok2, _, c2 = run(tmp_path, [mrow(readback1_utc=stamp(40))])
    assert ok2 and c2["archive_gate"]["archive_pending_warnings"] == []


def test_the_newest_row_of_a_unit_and_database_decides(tmp_path):
    assert run(tmp_path, [mrow(readback1_utc=stamp(80)), mrow()])[0]                       # a fresh read-back replaces the old one
    assert not run(tmp_path, [mrow(), mrow(host2="epyc7")])[0]                              # a bad later row does not fall back to the older good row


def test_an_index_row_of_the_same_database_takes_precedence(tmp_path):
    ok, ent, _ = run(tmp_path, [mrow()], [irow(DB)])
    assert ok and ent["archive_gate"]["basis"][EL].startswith("INDEX.tsv")


def test_an_index_row_of_another_database_does_not_hide_or_replace_the_marker(tmp_path):
    ok, ent, _ = run(tmp_path, [mrow()], [irow(OTHER, "ARCHIVED-STREAM")])
    assert ok and ent["archive_gate"]["basis"][EL].startswith("ARCHIVE-PENDING")


def test_a_marker_never_makes_a_record_less_counted(tmp_path):
    ok, ent, _ = run(tmp_path, [mrow(host2="epyc7")], [irow(DB)])                           # bad marker, good INDEX row
    assert ok and ent["archive_gate"]["basis"][EL].startswith("INDEX.tsv")


def test_for_record_is_the_same_rule_for_the_table(tmp_path):
    rows = AP.read_rows(_write(tmp_path, [mrow()]))
    basis, warn = AP.for_record(rows, REC, DB, NOW)
    assert basis.startswith("ARCHIVE-PENDING hosts") and warn is None
    assert AP.for_record(rows, REC, OTHER, NOW)[0] is None
    assert AP.for_record(rows, "f" * 64, DB, NOW)[0] is None
    assert AP.for_record(rows, REC, DB, NOW, {DB})[0] is None                               # an INDEX row of this database
    assert AP.for_record(rows, REC, DB, NOW + 80 * 3600)[0] is None                         # expired
    assert AP.for_record(rows, REC, DB, NOW + 50 * 3600)[1]                                 # the 24 h warning


def _write(tmp_path, rows):
    p = tmp_path / "AP.tsv"
    p.write_text(HEAD + "".join(rows))
    return p


def test_accepted_itself_defers_to_an_index_row_of_the_database():
    rows = [dict(zip(AP.COLUMNS, mrow().rstrip("\n").split("\t")), _cells=len(AP.COLUMNS))]
    assert AP.accepted(rows, DIE, [EL], {(REC, DB)}, set(), NOW)[0]
    assert AP.accepted(rows, DIE, [EL], {(REC, DB)}, {DB}, NOW)[0] is None


def test_a_marker_naming_the_record_of_another_unit_does_not_count(tmp_path):
    (tmp_path / "lanes").mkdir()
    r2, d2, el2 = "9" * 64, "8" * 64, "other_unit"
    (tmp_path / "lanes" / "ARCHIVE-PENDING.tsv").write_text(HEAD + mrow(record_sha256=r2, meta_sha256=r2, db_sha256=d2, db_sha1=d2, db_sha2=d2))
    p = tmp_path / "idx.json"
    p.write_text(json.dumps({"agidock": [], "agidock_listed": NOW, "agidock_index_tsv": IHEAD}))
    g = AG.Gate(listing=str(p), store=str(tmp_path / "nostore"), coord=str(tmp_path), now=NOW)
    ref2 = "epyc2:/w/%s/signoff/signoff.json SIGNED-NO-TAG" % el2
    c = dict(signed_records=[dict(path="/w/%s/signoff/signoff.json" % EL, scan_host="epyc2", odb_sha=DB, store_id=REC),
                             dict(path="/w/%s/signoff/signoff.json" % el2, scan_host="epyc2", odb_sha=d2, store_id=r2)],
             plans={"p": dict(die=DIE, signed_types={EL: [REF], el2: [ref2]}, signed_cores={}, signed_designs={}, designs={}, plan_types={})})
    ent = AG.apply(c, g)["plans"]["p"]
    assert EL in ent["pending_archive_types"] and EL not in ent["signed_types"]


@pytest.mark.parametrize("k", ["record_sha256", "meta_sha256", "db_sha256", "db_sha1", "db_sha2"])
def test_row_state_wants_exactly_64_hex_in_every_sha_field(k):
    def st(**kw):
        r = dict(zip(AP.COLUMNS, mrow(**kw).rstrip("\n").split("\t")), _cells=len(AP.COLUMNS))
        return AP.row_state(r, NOW)[0]
    assert st() == "ok"
    kw = {k: "d" * 65}
    if k == "record_sha256": kw["meta_sha256"] = "d" * 65
    if k == "meta_sha256": kw["record_sha256"] = "d" * 65
    if k in ("db_sha256", "db_sha1", "db_sha2"): kw.update(db_sha256="d" * 65, db_sha1="d" * 65, db_sha2="d" * 65)
    assert st(**kw) == "refused"


def _r(**kw):
    return dict(zip(AP.COLUMNS, mrow(**kw).rstrip("\n").split("\t")), _cells=len(AP.COLUMNS))


def test_both_read_back_shas_equal_to_each_other_but_not_to_the_counted_db_are_refused():
    assert AP.row_state(_r(db_sha1=OTHER, db_sha2=OTHER), NOW)[0] == "refused"


def test_for_record_takes_the_newest_row_not_the_first(tmp_path):
    old, new = mrow(host2="epyc7"), mrow()                                  # old row is bad (same host), the newer one good
    assert AP.for_record(AP.read_rows(_write(tmp_path, [old, new])), REC, DB, NOW)[0]
    assert AP.for_record(AP.read_rows(_write(tmp_path, [new, old])), REC, DB, NOW)[0] is None


def test_exactly_72_hours_is_expired_and_just_under_is_not():
    assert AP.row_state(_r(readback1_utc=stamp(72), readback2_utc=stamp(1)), NOW)[0] == "expired"
    assert AP.row_state(_r(readback1_utc=stamp(71.99), readback2_utc=stamp(1)), NOW)[0] == "expiring"


@pytest.mark.parametrize("tag,die", [("S81", "s81"), ("HEAD", "s81_head"), ("QC", "qwen_compute"), ("KV", "qwen_kvsys"), ("HBM", "hbm")])
def test_the_ledger_die_tag_matches_its_plan_die_and_no_other(tag, die):
    rows = [dict(zip(AP.COLUMNS, mrow(die=tag).rstrip("\n").split("\t")), _cells=len(AP.COLUMNS))]
    for other in ("s81", "s81_head", "qwen_compute", "qwen_kvsys", "hbm"):
        basis = AP.accepted(rows, other, [EL], {(REC, DB)}, (), NOW)[0]
        assert bool(basis) == (other == die), (tag, other, basis)


def test_a_newer_bad_row_under_the_other_spelling_of_the_die_is_not_bypassed(tmp_path):
    ok, ent, _ = run(tmp_path, [mrow(die="QC"), mrow(die="qwen_compute", host2="epyc7")])
    assert not ok
