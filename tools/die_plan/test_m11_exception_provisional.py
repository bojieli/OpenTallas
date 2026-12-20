"""P9 12-18 (R84) + review 12-19: a PROVISIONAL M10-M11 exception row, written from the M9 fail cite before the M11 kit has run, is read by the admission hold
(tools/fleet/ot_m12_hold.py) AND by stack13_postgen, and is a SAFETY GATE, so it is narrow:
  - --unit is required and is exactly one of the kit's grantable tokens; `kit` (the live layout .../<arm>/kit/gen/<type>) is no token;
  - the row is BOUND to the one kit dir and its macro_place sha256 (`[bind kit= host= sha= expires=]`); a name match alone admits nothing else;
  - it expires 48 h after it was written; an unbound / unreadable-expiry row grants nothing;
  - the ledger stays APPEND-ONLY (a .bak first); the last row of a unit decides; confirm and strike are appended rows, the provisional record stays;
  - a struck unit cannot be re-added as provisional under any token of the kit; a provisional row is never renewed.
Every guard is proven by breaking it in the source (see the PR text).
    python3 -m pytest -q tools/die_plan/test_m11_exception_provisional.py"""
import os
import shutil
import time

import pytest

import stack13_postgen as PG
import test_m11_exception as T
from test_m11_exception import ARM, BUILD, FIX, H, UNIT, X, add, env, make_kit, refused  # noqa: F401  (env is a fixture)

PROV_RULES = ("# OWNER RULES\n- 2026-12-18 OWNER (via COORD, verbatim): \"yes, fix the abstracts at the source ... go with M11 immediately "
              "for all these types.\" COORD consequences: S81-OVFSTOP-10 owns the abstract.\n")
NEW = "c1x_t6.m11n"
HOUR = 3600


@pytest.fixture
def prov(env, monkeypatch):
    """an M11 kit that has NOT run (no GRT), its failed M9 pair, the real exceptions file, a hub with the 12-18 owner entry"""
    root, _m11_ran, m9, exc = env
    m11 = make_kit(root, NEW, (FIX / "m11_config.mk").read_text(), grt=False)
    hubd = root / "hub"
    hubd.mkdir()
    (hubd / "OWNER-RULES-1206.md").write_text(PROV_RULES)
    monkeypatch.setattr(X, "HUB_OWNER_RULES", (str(hubd / "OWNER-RULES-1206.md"),))
    monkeypatch.setattr(X, "HUB_HOST", "")
    monkeypatch.setattr(H, "EXCEPTIONS", str(exc))
    monkeypatch.delenv("OT_LAYER_PROBE", raising=False)
    return root, m11, m9, exc


def addp(m11, m9, exc, *extra, ref="OWNER 12-18", unit=NEW, write=True, **kw):
    u = ["--unit", unit] if unit else []
    return add(m11, m9, exc, "--provisional", ref, *u, *(["--write"] if write else []), *extra, **kw)


def last(exc):
    return exc.read_text().rstrip("\n").split("\n")[-1].split("\t")


def strike(exc, unit=NEW, why="M11 GRT 1,400", *extra):
    return X.main(["strike", "--unit", unit, "--why", why, "--file", str(exc), *extra])


def grants(m11, exc, now=None):
    return PG.exception_grant(m11, "M11", str(exc), now)[0]


# ---- (1) the row is bound to one kit; --unit required; `kit` is no token -------------------------------------------------------------------
def test_provisional_row_is_read_by_the_hold_and_by_postgen_for_that_kit_only(prov, capsys):
    root, m11, m9, exc = prov
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and grants(m11, exc) is None     # before: no probe file, no env, no row
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err                                         # the M11 kit has no GRT at all
    row = last(exc)
    assert row[0] == NEW and row[1] == "M11" and row[4] == X.PROVISIONAL_COUNTED and len(row) == 7
    assert "basis=PROVISIONAL ref=OWNER 12-18" in row[2] and "5_1_grt.log:358" in row[2]
    b = H.parse_bind(row[2])
    assert b["kit"] == str(m11) and len(b["sha"]) == 64 and b["expires"].endswith("Z")
    assert H.refusal(str(m11), BUILD, env={}) == ""                                                 # the hold admits it
    assert H.refusal(str(root / NEW), BUILD, env={}) == ""                                          # launched by the arm root that holds exactly this kit
    got = grants(m11, exc)
    assert got and got["unit"] == NEW and got["counted"] == X.PROVISIONAL_COUNTED and got["file_sha256"] and got["file"] == str(exc)
    assert PG.exception_grant(m11, "M10", str(exc))[0] is None                                      # the row's layer is the kit's layer
    # the same token on ANOTHER kit (other lane dir, other path) is neither admitted by the hold nor granted by postgen
    other = make_kit(root / "ANOTHER-LANE" / "t5", NEW, (FIX / "m11_config.mk").read_text(), grt=False)
    assert H.refusal(str(other), BUILD, env={}).startswith("HELD") and grants(other, exc) is None
    # ...nor a sibling kit of the same type in another arm
    sib = make_kit(root, "c1x_t6.m11x", (FIX / "m11_config.mk").read_text(), grt=False)
    assert H.refusal(str(sib), BUILD, env={}).startswith("HELD") and grants(sib, exc) is None


def test_the_type_token_does_not_admit_other_arms(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc, unit=UNIT) == 0, capsys.readouterr().err                              # the type-name token (what the 4 live rows use)
    sib = make_kit(root, "c1x_t6.m11x", (FIX / "m11_config.mk").read_text(), grt=False)
    assert H.refusal(str(m11), BUILD, env={}) == ""
    assert H.refusal(str(sib), BUILD, env={}).startswith("HELD") and grants(sib, exc) is None


def test_unit_is_required_and_exact(prov, capsys):
    root, m11, m9, exc = prov
    before = exc.read_bytes()
    refused(capsys, "UNIT", addp(m11, m9, exc, unit=""))                                            # no default to the arm dir
    refused(capsys, "UNIT", addp(m11, m9, exc, unit="gen"))
    refused(capsys, "UNIT", addp(m11, m9, exc, unit="not_a_component"))
    assert exc.read_bytes() == before


def test_the_live_kit_layout_arm_dir_token_is_refused(env, monkeypatch, capsys):
    """.../<arm>/kit/gen/<type>: the arm dir is literally `kit`, which would admit every */kit/gen/* kit of the fleet"""
    root, _ran, m9, exc = env
    m11 = make_kit(root, "ot_s81sl_leaf__t29p/kit", (FIX / "m11_config.mk").read_text(), grt=False)
    hubd = root / "hub"
    hubd.mkdir()
    (hubd / "OWNER-RULES-1206.md").write_text(PROV_RULES)
    monkeypatch.setattr(X, "HUB_OWNER_RULES", (str(hubd / "OWNER-RULES-1206.md"),))
    monkeypatch.setattr(X, "HUB_HOST", "")
    monkeypatch.setattr(H, "EXCEPTIONS", str(exc))
    assert not H.grantable("kit") and X.unit_tokens(str(m11)) == [UNIT]
    refused(capsys, "UNIT", addp(m11, m9, exc, unit="kit"))
    refused(capsys, "UNIT", addp(m11, m9, exc, unit=""))
    assert addp(m11, m9, exc, unit=UNIT) == 0, capsys.readouterr().err
    other = make_kit(root / "ANOTHER-LANE" / "t5" / "kit", "x", (FIX / "m11_config.mk").read_text().replace(UNIT, "some_other_type"), grt=False)
    assert H.refusal(str(other), BUILD, env={}).startswith("HELD") and grants(other, exc) is None


# ---- the evidence the provisional path keeps ------------------------------------------------------------------------------------------------
def test_provisional_keeps_every_evidence_it_needs(prov, capsys):
    root, m11, m9, exc = prov
    before = exc.read_bytes()
    refused(capsys, "M9-FAIL", addp(m11, m9, exc, cite=False))               # no M9 fail cite
    refused(capsys, "OWNER-WAIVER", addp(m11, m9, exc, ref="OWNER 12-17"))   # no such owner entry on the hub
    refused(capsys, "OWNER-WAIVER", addp(m11, m9, exc, ref="12-18"))         # not the pinned form
    refused(capsys, "PROVISIONAL", addp(m11, m9, exc, "--owner-waiver", "OWNER 12-18"))     # waiver and provisional are exclusive
    (m11 / "macro_place.tcl").write_bytes(b"place_macro u0 9 9 R0\n")        # the kit's placement is not the M9 kit's: the pair rule
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    (m11 / "macro_place.tcl").unlink()                                       # no macro placement file at all
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    (m11 / "macro_place.tcl").write_bytes(b"place_macro u0 1 2 R0\n")
    (m11 / "config.mk").write_text((m11 / "config.mk").read_text().replace("MAX_ROUTING_LAYER = M11", "MAX_ROUTING_LAYER = M9"))
    assert addp(m11, m9, exc) == 2 and capsys.readouterr().err               # not an M10 / M11 stack13 kit
    assert exc.read_bytes() == before and not list(exc.parent.glob("*.bak*"))      # every refusal wrote nothing


def test_the_pair_density_is_checked_on_the_provisional_path(prov, capsys):
    root, m11, m9, exc = prov
    (m9 / "config.mk").write_text((m9 / "config.mk").read_text().replace("PLACE_DENSITY = 0.5", "PLACE_DENSITY = 0.2"))
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))


# ---- (2) expiry ----------------------------------------------------------------------------------------------------------------------------
def test_a_provisional_row_expires_after_48_hours_at_both_readers(prov, monkeypatch, capsys):
    root, m11, m9, exc = prov
    t0 = time.time()
    monkeypatch.setattr(X, "_now", lambda: t0)
    assert addp(m11, m9, exc) == 0
    assert H.parse_bind(last(exc)[2])["expires"] == time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t0 + 48 * HOUR))
    for now, ok in ((t0 + HOUR, True), (t0 + 47 * HOUR, True), (t0 + 48 * HOUR + 2, False), (t0 + 400 * 24 * HOUR, False)):
        assert bool(H.exceptions(str(exc), now).bound) == ok, now
        assert bool(grants(m11, exc, now)) == ok, now
    monkeypatch.setattr(time, "time", lambda: t0 + 49 * HOUR)               # the hold's own entry point reads the clock itself
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")


def test_an_unbound_or_unreadable_provisional_row_grants_nothing(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    good = exc.read_text()
    ln = last(exc)
    for bad in (ln[2].replace(" expires=", " xexpires="), ln[2][:ln[2].index("[bind")], ln[2].replace("expires=2", "expires=garbage2")):
        exc.write_text(good.replace(ln[2], bad))
        assert not H.exceptions(str(exc)).bound and grants(m11, exc) is None and H.refusal(str(m11), BUILD, env={}).startswith("HELD"), bad
    exc.write_text(good)
    assert H.refusal(str(m11), BUILD, env={}) == ""


def test_the_reader_grants_nothing_from_an_unreadable_file(prov, tmp_path):
    root, m11, m9, exc = prov
    assert H.exception_rows(str(tmp_path / "nope.tsv")) == [] and PG.exception_grant(m11, "M11", str(tmp_path / "nope.tsv"))[0] is None


def test_postgen_binds_the_macro_placement_sha(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and grants(m11, exc)
    (m11 / "macro_place.tcl").write_bytes(b"place_macro u0 5 5 R0\n")        # the kit was re-placed after the row was written
    got, why = PG.exception_grant(m11, "M11", str(exc))
    assert got is None and "bound to macro_place sha256" in why


def test_old_unbound_rows_grant_the_hold_only_never_postgen(prov):
    root, m11, m9, exc = prov
    exc.write_text(exc.read_text() + "%s\tM11\told row, no bind\tS81\tarm (not counted)\tS81\t-\n" % NEW)
    assert H.refusal(str(m11), BUILD, env={}) == ""                         # the hold as before
    got, why = PG.exception_grant(m11, "M11", str(exc))
    assert got is None and "no bound arm row" in why


def test_a_postgen_import_failure_grants_nothing(prov, monkeypatch):
    root, m11, m9, exc = prov
    monkeypatch.setitem(__import__("sys").modules, "m11_exception", None)
    got, why = PG.exception_grant(m11, "M11", str(exc))
    assert got is None and "could not be loaded" in why


# ---- (8) append-only writer; confirm; (3) strike durable -----------------------------------------------------------------------------------
def test_the_writer_is_dry_by_default_and_appends_after_a_backup(prov, capsys):
    root, m11, m9, exc = prov
    old = exc.read_bytes()
    assert addp(m11, m9, exc, write=False) == 0 and "DRY-RUN" in capsys.readouterr().out
    assert exc.read_bytes() == old and not list(exc.parent.glob("*.bak*"))
    assert addp(m11, m9, exc) == 0
    baks = list(exc.parent.glob("M10-M11-EXCEPTIONS.tsv.bak-m11exc-*"))
    assert len(baks) == 1 and baks[0].read_bytes() == old and exc.read_bytes().startswith(old)       # a backup of the old bytes; they are the prefix


def test_confirm_appends_keeps_the_provisional_record_and_replaces_the_grant(prov, monkeypatch, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    refused(capsys, "DUP", addp(m11, m9, exc))                               # never renewed
    after_prov = exc.read_bytes()
    shutil.rmtree(root / NEW)
    ran = make_kit(root, NEW, (FIX / "m11_config.mk").read_text())            # the same arm, now with its own GRT
    assert add(ran, m9, exc) == 0, capsys.readouterr().err
    data = exc.read_bytes()
    assert data.startswith(after_prov) and b"basis=PROVISIONAL" in data       # appended: the provisional record is still there
    rows = [ln.split("\t") for ln in data.decode().splitlines() if ln.startswith(NEW + "\t")]
    assert len(rows) == 2 and rows[-1][4] == "arm (not counted)" and "[bind kit=%s" % ran in rows[-1][2] and "expires" not in rows[-1][2]
    assert NEW in T.granted(exc) and not H.exceptions(str(exc)) & {NEW}      # the full row is bound to its kit too: it grants no name
    far = time.time() + 400 * 24 * HOUR
    assert grants(ran, exc, far)                                              # confirmed: no expiry
    refused(capsys, "DUP", add(ran, m9, exc))                                # a full row is final


def test_a_full_row_does_not_duplicate_a_full_row(prov, capsys):
    root, m11, m9, exc = prov
    ran = make_kit(root, "c1x_t6.m11o", (FIX / "m11_config.mk").read_text())
    assert add(ran, m9, exc) == 0
    refused(capsys, "DUP", add(ran, m9, exc))


def test_strike_appends_and_removes_the_grant(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    assert H.refusal(str(m11), BUILD, env={}) == ""
    pre = exc.read_bytes()
    assert strike(exc, NEW, "M11 GRT 1,400", "--dry-run") == 0 and exc.read_bytes() == pre
    assert strike(exc) == 0 and exc.read_bytes() == pre                       # no --write: a dry run
    assert strike(exc, NEW, "M11 GRT 1,400", "--write") == 0
    assert exc.read_bytes().startswith(pre)                                    # appended, nothing erased
    row = last(exc)
    assert row[0] == NEW and row[4] == X.STRUCK_COUNTED and "STRUCK: M11 GRT 1,400" in row[2] and "basis=PROVISIONAL ref" in row[2] and len(row) == 7
    assert len(list(exc.parent.glob("*.bak-m11exc-*"))) >= 1
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and grants(m11, exc) is None


def test_a_struck_token_is_never_re_added_as_provisional_under_any_token(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and strike(exc, NEW, "x", "--write") == 0
    refused(capsys, "DUP", addp(m11, m9, exc))                                # the same token
    refused(capsys, "DUP", addp(m11, m9, exc, unit=UNIT))                     # the OTHER token of the same kit (review: this re-opened it)
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")


def test_a_struck_unit_is_reopened_only_by_a_full_row_with_its_own_grt(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and strike(exc, NEW, "x", "--write") == 0
    shutil.rmtree(root / NEW)
    ran = make_kit(root, NEW, (FIX / "m11_config.mk").read_text())
    assert add(ran, m9, exc) == 0, capsys.readouterr().err
    assert H.refusal(str(ran), BUILD, env={}) == ""


def test_strike_refuses_what_is_not_a_provisional_row(prov, capsys):
    root, m11, m9, exc = prov
    assert strike(exc, NEW) == 2 and "STRIKE" in capsys.readouterr().err                       # no row
    assert addp(m11, m9, exc) == 0
    assert strike(exc, "kv3_hgi_v5", "x", "--write") == 2 and "only a provisional row" in capsys.readouterr().err   # an old row
    assert strike(exc, NEW, " ", "--write") == 2 and "--why is empty" in capsys.readouterr().err
    assert strike(exc, NEW, "x", "--write") == 0
    assert strike(exc, NEW, "again", "--write") == 2 and "is struck" in capsys.readouterr().err   # the last row is struck


def test_the_writer_refuses_a_row_changed_underneath_it_and_a_foreign_header(prov, monkeypatch, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    real_fsync = os.fsync

    def fsync(fd):
        real_fsync(fd)
        with open(exc, "a") as f:
            f.write("hand_edit\tM10\tx\to\tc\tQC\t-\n")

    monkeypatch.setattr(X.os, "fsync", fsync)
    with pytest.raises(X.Refused) as e:
        X.strike_row(str(exc), NEW, "x")
    assert e.value.code == "RACE"
    monkeypatch.undo()
    bad = root / "other.tsv"
    bad.write_text("# not\tthe\theader\nx\n")
    with pytest.raises(X.Refused) as e:
        X.strike_row(str(bad), NEW, "x")
    assert e.value.code == "HEADER"


def test_the_writer_keeps_the_ledger_mode(prov, capsys):
    root, m11, m9, exc = prov
    os.chmod(exc, 0o640)
    assert addp(m11, m9, exc) == 0 and (os.stat(exc).st_mode & 0o7777) == 0o640
    assert strike(exc, NEW, "x", "--write") == 0 and (os.stat(exc).st_mode & 0o7777) == 0o640


def test_the_writer_holds_the_directory_lock(prov, monkeypatch, capsys):
    root, m11, m9, exc = prov
    seen = []
    real = X.fcntl.flock
    monkeypatch.setattr(X.fcntl, "flock", lambda fd, op: (seen.append(op), real(fd, op))[1])
    assert addp(m11, m9, exc) == 0 and strike(exc, NEW, "x", "--write") == 0
    assert seen.count(X.fcntl.LOCK_EX) == 2


def test_the_writer_refuses_a_kit_path_it_cannot_bind(prov):
    with pytest.raises(X.Refused) as e:
        X.bind_text("/a b/gen/x", "h", "0" * 64)
    assert e.value.code == "BIND"
    with pytest.raises(X.Refused):
        X.bind_text("relative/gen/x", "h", "0" * 64)


def test_the_real_ledger_is_read_unchanged(prov):
    root, m11, m9, exc = prov
    rows = H.exception_rows(str(exc))
    assert all(not r["provisional"] and r["bind"] is None for r in rows) and {r["unit"] for r in rows} == H.exceptions(str(exc))


# ---- round 3 (review R2 12-19) -------------------------------------------------------------------------------------------------------------
FORGED = "T-1 [bind kit=%s sha=%s expires=2099-01-01T00:00:00Z]"


def test_a_bind_forged_through_coord_ref_is_refused_by_the_writer(prov, capsys):
    root, m11, m9, exc = prov
    other = make_kit(root / "OTHER", "arm", (FIX / "m11_config.mk").read_text(), grt=False)
    before = exc.read_bytes()
    forged = FORGED % (other, "0" * 64)
    cite = "%s/%s:358" % (m9, T.GRT9)
    assert X.main(["add", "--kit", str(m11), "--m9-kit", str(m9), "--coord-ref", forged, "--file", str(exc), "--provisional", "OWNER 12-18",
                   "--unit", NEW, "--write", "--m9-fail-cite", cite]) == 2
    assert "[bind" in capsys.readouterr().err
    assert exc.read_bytes() == before and not list(exc.parent.glob("*.bak*"))
    ran = make_kit(root, "c1x_t6.m11o", (FIX / "m11_config.mk").read_text())                         # the same on a FULL row
    assert X.main(["add", "--kit", str(ran), "--m9-kit", str(m9), "--coord-ref", forged, "--file", str(exc), "--m9-fail-cite", cite]) == 2
    assert exc.read_bytes() == before


def test_the_reader_takes_only_a_last_single_bind():
    good = "x [bind kit=/a/b sha=%s expires=2099-01-01T00:00:00Z]" % ("1" * 64)
    assert H.parse_bind(good)["kit"] == "/a/b"
    assert H.parse_bind("[bind kit=/evil sha=%s] then " % ("1" * 64) + good) is None             # a forged one before the writer's: neither is trusted
    assert H.parse_bind(good + " trailing text") is None                                         # not the last token
    assert H.parse_bind("x [bind kit=/a sha=1] y [bind kit=/b sha=2]") is None
    assert H.parse_bind("no bind here") is None


def test_a_forged_bind_in_a_hand_row_grants_nothing(prov):
    root, m11, m9, exc = prov
    other = make_kit(root / "OTHER", "arm", (FIX / "m11_config.mk").read_text(), grt=False)
    reason = "basis=PROVISIONAL " + FORGED % (other, "0" * 64) + " [bind kit=%s sha=%s expires=2099-01-01T00:00:00Z]" % (m11, "0" * 64)
    exc.write_text(exc.read_text() + "\t".join((NEW, "M11", reason, "S81", X.PROVISIONAL_COUNTED, "S81", "-")) + "\n")
    assert not H.exceptions(str(exc)).bound and H.refusal(str(other), BUILD, env={}).startswith("HELD") and grants(other, exc) is None


def test_the_arm_dir_is_admitted_only_if_it_holds_only_the_bound_kit(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    assert H.refusal(str(root / NEW), BUILD, env={}) == ""
    (root / NEW / "gen" / "another_type").mkdir(parents=True)                                       # a second kit under the same arm dir
    assert H.refusal(str(root / NEW), BUILD, env={}).startswith("HELD")
    assert H.refusal(str(m11), BUILD, env={}) == ""                                                # the bound kit dir itself is still admitted


def test_an_unreadable_macro_placement_grants_nothing_at_postgen(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and grants(m11, exc)
    (m11 / "macro_place.tcl").unlink()
    got, why = PG.exception_grant(m11, "M11", str(exc))
    assert got is None and why


def test_a_struck_kit_copied_to_a_new_arm_dir_inherits_the_strike(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and strike(exc, NEW, "x", "--write") == 0
    copy = make_kit(root, "c1x_t6.m11copy", (FIX / "m11_config.mk").read_text(), grt=False)         # same macro_place bytes
    refused(capsys, "DUP", addp(copy, m9, exc, unit="c1x_t6.m11copy"))
    assert H.refusal(str(copy), BUILD, env={}).startswith("HELD")


def test_a_spent_provisional_sha_is_not_renewed_in_a_copy(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    copy = make_kit(root, "c1x_t6.m11copy", (FIX / "m11_config.mk").read_text(), grt=False)
    refused(capsys, "DUP", addp(copy, m9, exc, unit="c1x_t6.m11copy"))


def test_a_full_row_from_another_placement_does_not_confirm_or_reopen(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and strike(exc, NEW, "x", "--write") == 0
    shutil.rmtree(root / NEW)
    ran = make_kit(root, NEW, (FIX / "m11_config.mk").read_text(), macro=b"place_macro u0 7 7 R0\n")      # another placement, own GRT
    (m9 / "macro_place.tcl").write_bytes(b"place_macro u0 7 7 R0\n")                                      # keep the M9 pair rule satisfied
    os.utime(m9 / "macro_place.tcl", (1_000_000, 1_000_000))
    refused(capsys, "CONFIRM", add(ran, m9, exc))
    assert H.refusal(str(ran), BUILD, env={}).startswith("HELD")


def test_the_struck_row_keeps_the_bind_last(prov):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and strike(exc, NEW, "M11 GRT 1,400", "--write") == 0
    r = last(exc)[2]
    assert r.rstrip().endswith("]") and r.index("STRUCK:") < r.index("[bind") and H.parse_bind(r)["sha"]


def test_strike_refuses_a_forged_bind_in_why(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    capsys.readouterr()
    before = exc.read_bytes()
    assert X.main(["strike", "--unit", NEW, "--why", "x [bind kit=/a sha=1]", "--file", str(exc), "--write"]) == 2 and "[bind" in capsys.readouterr().err
    assert exc.read_bytes() == before


def test_bind_text_refuses_brackets_and_a_bind_needs_a_sha(monkeypatch, prov):
    with pytest.raises(X.Refused):
        X.bind_text("/a[b/gen/x", "0" * 64)
    with pytest.raises(X.Refused):
        X.bind_text("/a]b/gen/x", "0" * 64)
    assert H.parse_bind("x [bind kit=/a/b expires=2099-01-01T00:00:00Z]") is None


def test_an_unlistable_arm_dir_admits_nothing(prov, monkeypatch):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0

    def boom(p):
        raise OSError("no")
    # Restore the process-wide os.listdir before the test harness scans /proc at teardown.
    with monkeypatch.context() as scoped:
        scoped.setattr(H.os, "listdir", boom)
        assert H.refusal(str(root / NEW), BUILD, env={}).startswith("HELD")


def test_a_bind_without_a_sha_and_an_unreadable_placement_never_grants(prov):
    root, m11, m9, exc = prov
    exc.write_text(exc.read_text() + "\t".join((NEW, "M11", "basis=PROVISIONAL [bind kit=%s expires=2099-01-01T00:00:00Z]" % m11, "S81", X.PROVISIONAL_COUNTED, "S81", "-")) + "\n")
    (m11 / "macro_place.tcl").unlink()
    assert grants(m11, exc) is None


def test_the_bind_has_no_host_field(prov):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and " host=" not in last(exc)[2]


# ---- follow-up (review of round 3, 12-19) --------------------------------------------------------------------------------------------------
def _edit_both(m11, m9, t=3_000_000):
    """append a comment to macro_place.tcl in BOTH kits: the same new sha256, newer than every log"""
    for k in (m11, m9):
        with open(k / "macro_place.tcl", "ab") as fh:
            fh.write(b"# nudge\n")
        os.utime(k / "macro_place.tcl", (t, t))


def test_a_macro_placement_edited_in_a_copy_of_the_kit_and_its_m9_pair_gets_no_fresh_row(prov, capsys):
    """the struck kit copied with a comment appended to macro_place.tcl in both kits has a NEW sha256 that passes the pair rule: the cited M9 log
    predates that file, so the failure was not measured on this placement"""
    root, m11, m9, exc = prov
    _edit_both(m11, m9)
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "newer than the evidence of its failure" in err
    assert exc.read_bytes() == before


def test_the_unedited_pair_still_passes_the_age_check(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err


def test_the_age_check_also_guards_a_full_row(prov, capsys):
    root, m11, m9, exc = prov
    ran = make_kit(root, "c1x_t6.m11o", (FIX / "m11_config.mk").read_text())
    _edit_both(ran, m9)
    os.utime(ran / "macro_place.tcl", (1_000_000, 1_000_000))                               # the M11 side stays older than its own GRT: only the M9 side is wrong
    refused(capsys, "M9-PAIR", add(ran, m9, exc))


# ---- a full row is bound to its kit at the hold too ----------------------------------------------------------------------------------------
def test_a_same_placement_confirm_from_another_kit_re_admits_no_struck_kit(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and strike(exc, NEW, "x", "--write") == 0
    other = make_kit(root / "ANOTHER", NEW, (FIX / "m11_config.mk").read_text())            # same token, same placement bytes, its own GRT
    assert add(other, m9, exc) == 0, capsys.readouterr().err                                  # confirms the unit (same sha) ...
    assert H.refusal(str(other), BUILD, env={}) == ""
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and grants(m11, exc) is None  # ... and re-admits the struck kit by NOTHING


def test_only_rows_with_no_bind_grant_by_name(prov):
    root, m11, m9, exc = prov
    assert not H.exceptions(str(exc)).bound and NEW not in H.exceptions(str(exc))
    exc.write_text(exc.read_text() + "%s\tM11\told row\tS81\tarm (not counted)\tS81\t-\n" % NEW)
    g = H.exceptions(str(exc))
    assert NEW in g and not g.bound                                                           # a legacy row: by name, as before


# ---- the count path ----------------------------------------------------------------------------------------------------------------------
def test_a_record_under_an_unconfirmed_struck_or_expired_row_keeps_the_old_stack_mark(prov, tmp_path, capsys):
    """tally_marks.old_stack (the one count-side reader, used by stage1_tally) excepts only `counted` rows: an M11 database under a provisional, struck,
    expired or confirmed arm row keeps its old-stack mark, so no such row can make a record count as a granted exception"""
    import sys
    sys.path.insert(0, str(T.HERE.parent / "autopilot"))
    import tally_marks as TM
    root, m11, m9, exc = prov
    lanes = tmp_path / "countlanes"
    lanes.mkdir()
    sha = "ab" * 32
    (lanes / "OLD-STACK.tsv").write_text("%s\tS81\t%s\tM11\n" % (sha, NEW))
    assert addp(m11, m9, exc) == 0
    for state in ("provisional", "struck", "expired", "confirmed"):
        if state == "struck":
            assert strike(exc, NEW, "x", "--write") == 0
        if state == "expired":
            exc.write_text(exc.read_text().replace(" expires=", " expires=2000-01-01T00:00:00Z #"))
        shutil.copy(exc, lanes / "M10-M11-EXCEPTIONS.tsv")
        assert sha in TM.old_stack(str(lanes)), state                                              # still marked: not a granted exception
    (lanes / "M10-M11-EXCEPTIONS.tsv").write_text(exc.read_text() + "%s\tM11\tcounted\tS81\tcounted (baseline)\tS81\t-\n" % NEW)
    assert sha in TM.old_stack(str(lanes))                                                        # a counted M11 row with a blank sha excepts nothing (#379: M11 needs a bound database)
    (lanes / "M10-M11-EXCEPTIONS.tsv").write_text(exc.read_text() + "%s\tM11\tcounted\tS81\tcounted (baseline)\tS81\t%s\n" % (NEW, sha[:12]))
    assert sha not in TM.old_stack(str(lanes))                                                    # the control: a `counted` row bound to the record's database does except it
    (lanes / "M10-M11-EXCEPTIONS.tsv").write_text(exc.read_text() + "%s\tM11\tcounted\tS81\tcounted (baseline)\tS81\t%s\n" % (NEW, "cd" * 6))
    assert sha in TM.old_stack(str(lanes))                                                        # bound to ANOTHER database: still marked


# ---- postgen fail-closed branches ---------------------------------------------------------------------------------------------------------
def test_postgen_grants_nothing_when_the_exceptions_file_cannot_be_hashed(prov, monkeypatch):
    import pathlib
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0 and grants(m11, exc)
    real = pathlib.Path.read_bytes

    def rb(self):
        if str(self) == str(exc):
            raise OSError("gone")
        return real(self)
    monkeypatch.setattr(pathlib.Path, "read_bytes", rb)
    got, why = PG.exception_grant(m11, "M11", str(exc))
    assert got is None and "unreadable" in why


def test_the_cited_log_not_the_config_is_the_evidence_time(prov, capsys):
    """the macro placement may be newer than the M9 config.mk (re-placed after the config was written) as long as the cited M9 log is newer still"""
    root, m11, m9, exc = prov
    os.utime(m9 / "macro_place.tcl", (1_500_000, 1_500_000))                  # config.mk 1,000,000 < macro 1,500,000 < the M9 GRT log 2,000,000
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
