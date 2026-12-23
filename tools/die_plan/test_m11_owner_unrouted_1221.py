"""OWNER 12-21 "go with M11 for all unrouted types": `m11_exception.py add --owner-unrouted "OWNER 12-21" --unit U --die D` writes an ARM row (counts nothing) for an M11 kit of a type with NO
stage-1 record in the hub tally and no M9 kit, so the admission hold (ot_m12_hold) lets the arm start.  Each check is proven by breaking it in the source (the PR text lists the mutations)."""
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "autopilot"))
import test_m11_exception as T                       # noqa: E402
from test_m11_exception import BUILD, FIX, H, X, make_kit   # noqa: E402,F401
from test_m11_exception_provisional import NEW, PROV_RULES, env, grants, last, prov   # noqa: E402,F401  (fixtures)

PLAIN = "- 2026-12-21 OWNER go with M11 for all unrouted types.\n"
USE_NOW = ("- 2026-12-21 OWNER (via COORD, verbatim): \"use M11 immediately for all unrouted types, no prior M9 GRT-only pair is required\" "
           "COORD consequences: arm rows only.\n")
HEAD = "unit\tdie\tstage1\trecord\todb_sha256\n"
TYPE = "dsdv_slice_c1x_C__t6"                       # the kit dir name = the tally unit; NEW (the arm dir) is the other token
UNROUTED_ROW = "%s\tKV\tno\t-\t-\n" % TYPE


@pytest.fixture
def unrouted(prov, monkeypatch):
    """prov: an M11 kit that has not run, the real exceptions file, a hub OWNER-RULES file; plus the 12-21 plain line and an empty hub tally"""
    root, m11, m9, exc = prov
    rules = root / "hub" / "OWNER-RULES-1206.md"
    rules.write_text("# OWNER RULES\n" + PLAIN)
    tally = root / "hub" / "STAGE1-TALLY.tsv"
    tally.write_text(HEAD + UNROUTED_ROW + "other_unit\tS81\tyes\t%s\t%s\n" % ("a" * 64, "b" * 64))      # a tally that spells KV and S81 and has the unit with stage1 no
    monkeypatch.setattr(X, "HUB_TALLY", str(tally))
    return root, m11, exc, rules, tally


def run(m11, exc, *extra, ref="OWNER 12-21", unit=NEW, die="KV", write=True, drop=()):
    argv = ["add", "--kit", str(m11), "--coord-ref", "COORD-12-21-UNROUTED", "--owner", "TF", "--file", str(exc), "--owner-unrouted", ref]
    argv += ["--unit", unit] if unit else []
    argv += ["--die", die] if die else []
    argv += ["--write"] if write else []
    return X.main(argv + list(extra))


def test_a_row_is_written_without_any_m9_kit_and_the_hold_admits_exactly_that_kit(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")
    assert run(m11, exc) == 0, capsys.readouterr().err
    row = last(exc)
    assert row[0] == NEW and row[1] == "M11" and row[4] == X.UNROUTED_COUNTED == "arm (not counted; basis=OWNER-M11-UNROUTED)" and row[5] == "KV" and len(row) == 7
    assert "basis=OWNER-M11-UNROUTED ref=OWNER 12-21" in row[2] and "no routed stage-1 record" in row[2] and "M9 pair and M9 failure cite not required" in row[2]
    b = H.parse_bind(row[2])
    assert b["kit"] == str(m11) and len(b["sha"]) == 64 and b["expires"].endswith("Z")
    assert H.refusal(str(m11), BUILD, env={}) == ""                                                 # the admission hold grants the bound kit
    other = make_kit(root / "ANOTHER-LANE" / "t5", NEW, (FIX / "m11_config.mk").read_text(), grt=False)
    assert H.refusal(str(other), BUILD, env={}).startswith("HELD")                                  # the same token on another kit: not granted (bound by the hold)
    assert grants(m11, exc) and grants(other, exc) is None                                          # and stack13_postgen reads it the same way


def test_the_dry_run_is_the_default_and_writes_nothing(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    before = exc.read_bytes()
    assert run(m11, exc, write=False) == 0 and exc.read_bytes() == before
    assert capsys.readouterr().out.startswith("DRY-RUN ") and H.refusal(str(m11), BUILD, env={}).startswith("HELD")


def test_the_row_expires_after_48_hours_and_a_forged_longer_expiry_grants_nothing(unrouted):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    b = H.parse_bind(last(exc)[2])
    t0 = time.time()
    exp = __import__("calendar").timegm(time.strptime(b["expires"], "%Y-%m-%dT%H:%M:%SZ"))
    assert 47.5 * 3600 < exp - t0 <= 48 * 3600 + 120                                                # written with now + 48 h
    assert grants(m11, exc, t0) and grants(m11, exc, exp + 1) is None                                  # past the expiry: nothing
    forged = exc.read_text().replace(b["expires"], "2099-01-01T00:00:00Z")
    exc.write_text(forged)
    assert grants(m11, exc, t0) is None                                                                # a row far beyond the 48 h cap is no grant (the hold's own rule)


def test_a_unit_with_a_stage1_record_in_the_hub_tally_is_refused(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    tally.write_text(HEAD + "%s\tKV\tyes\t%s\t%s\n" % (TYPE, "a" * 64, "b" * 64))
    before = exc.read_bytes()
    assert run(m11, exc) == 2 and exc.read_bytes() == before
    err = capsys.readouterr().err
    assert "REFUSED (UNROUTED)" in err and "already has a stage-1 record" in err


def test_other_dies_and_other_units_do_not_block(unrouted):
    root, m11, exc, rules, tally = unrouted
    tally.write_text(HEAD + UNROUTED_ROW + "%s\tHEAD\tyes\t%s\t%s\n" % (TYPE, "a" * 64, "b" * 64) + "other_unit\tKV\tyes\t%s\t%s\n" % ("a" * 64, "b" * 64))
    assert run(m11, exc) == 0                                                    # a routed unit of ANOTHER die with the same name, and another unit of the die: no matter


YES = "%s\tKV\tyes\t%s\t%s\n" % (TYPE, "a" * 64, "b" * 64)


@pytest.mark.parametrize("why,die,rows,msg", [
    ("die spelled in lower case", "kv", UNROUTED_ROW, "is no die of the hub tally"),
    ("die with a leading blank", " KV", UNROUTED_ROW, "is no die of the hub tally"),
    ("the long die name", "qwen_kvsys", UNROUTED_ROW, "is no die of the hub tally"),
    ("a die the tally does not know", "XYZ", UNROUTED_ROW, "is no die of the hub tally"),
    ("a header-only tally", "KV", "", "tally has no rows"),
    ("the unit is not a tally unit", "KV", "some_other_unit\tKV\tno\t-\t-\n", "has no KV row for"),
    ("the unit's row says nothing about stage1", "KV", "%s\tKV\t\t-\t-\n" % TYPE, "not 'no'"),
    ("the unit's row says stage1 maybe", "KV", "%s\tKV\tmaybe\t-\t-\n" % TYPE, "not 'no'"),
    ("one row no, one row yes (yes second)", "KV", UNROUTED_ROW + YES, "already has a stage-1 record"),
    ("one row yes, one row no (yes first)", "KV", YES + UNROUTED_ROW, "already has a stage-1 record"),
    ("one row no, one row blank", "KV", UNROUTED_ROW + "%s\tKV\t \t-\t-\n" % TYPE, "not 'no'"),
])
def test_the_tally_must_positively_say_stage1_no_for_the_unit_under_this_die_spelling(unrouted, capsys, why, die, rows, msg):
    root, m11, exc, rules, tally = unrouted
    tally.write_text(HEAD + rows)
    before = exc.read_bytes()
    assert run(m11, exc, die=die) == 2 and exc.read_bytes() == before, why
    err = capsys.readouterr().err
    assert "REFUSED (UNROUTED)" in err and msg in err, err


def test_a_short_tally_row_without_a_stage1_value_refuses(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    tally.write_text(HEAD + "%s\tKV\n" % TYPE)
    assert run(m11, exc) == 2 and "REFUSED (UNROUTED)" in capsys.readouterr().err


def test_the_arm_dir_token_alone_is_enough_when_the_tally_names_it(unrouted):
    root, m11, exc, rules, tally = unrouted
    tally.write_text(HEAD + "%s\tKV\tno\t-\t-\n" % NEW)
    assert run(m11, exc) == 0


@pytest.mark.parametrize("content", [None, "", "no header here\n", "unit\tdie\n"])
def test_an_unreadable_or_malformed_tally_fails_closed(unrouted, capsys, content):
    root, m11, exc, rules, tally = unrouted
    tally.unlink() if content is None else tally.write_text(content)
    assert run(m11, exc) == 2 and "REFUSED (UNROUTED)" in capsys.readouterr().err


def test_the_owner_rules_reference_must_exist_and_allow_m11(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    rules.write_text("# OWNER RULES\n" + USE_NOW)                                                    # the 12-21 line that matches no ALLOW form and holds negations: fails closed
    assert run(m11, exc) == 2 and "REFUSED (UNROUTED)" in capsys.readouterr().err
    rules.write_text("# OWNER RULES\n- 2026-12-20 OWNER go with M11 for all unrouted types.\n")      # another date
    assert run(m11, exc) == 2
    rules.write_text("# OWNER RULES\n")
    assert run(m11, exc) == 2
    assert run(m11, exc, ref="12-21") == 2 and run(m11, exc, ref="owner 12-21") == 2                 # not the pinned form
    rules.write_text("# OWNER RULES\n" + USE_NOW + PLAIN)                                            # the plain line is enough: its own sentence allows, the others are not read for it
    assert run(m11, exc) == 0


def test_the_plain_line_wording_passes_the_reference_check(unrouted):
    import subprocess
    out = X.check_owner_ref(X.hub_fs(subprocess.run), "OWNER 12-21")
    assert "OWNER-RULES-1206.md entry '- 2026-12-21 OWNER go with M11" in out


def test_only_an_m11_stack13_kit_is_accepted(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    cfg = (FIX / "m11_config.mk").read_text()
    m10 = make_kit(root, "t_m10_arm", cfg.replace("MAX_ROUTING_LAYER = M11", "MAX_ROUTING_LAYER = M10"), grt=False)
    assert run(m10, exc, unit="t_m10_arm") == 2 and "M11 arms only" in capsys.readouterr().err
    m9 = make_kit(root, "t_m9_arm", cfg.replace("MAX_ROUTING_LAYER = M11", "MAX_ROUTING_LAYER = M9"), grt=False)
    assert run(m9, exc, unit="t_m9_arm") == 2 and "REFUSED (STACK13)" in capsys.readouterr().err
    plain = make_kit(root, "t_plain_arm", "export MAX_ROUTING_LAYER = M11\n", grt=False)             # M11 but no stack13 block
    assert run(plain, exc, unit="t_plain_arm") == 2 and "REFUSED (STACK13)" in capsys.readouterr().err


def test_unit_and_die_are_required_and_the_unit_must_be_a_token_of_the_kit(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc, unit="") == 2 and run(m11, exc, die="") == 2 and run(m11, exc, unit="not_a_token") == 2
    assert not exc.read_text().endswith("%s\tM11" % NEW) and NEW not in {r.split("\t")[0] for r in exc.read_text().splitlines()}


@pytest.mark.parametrize("flag", [["--provisional", "OWNER 12-18"], ["--owner-waiver", "OWNER 12-18"], ["--counted"], ["--supersede"], ["--m9-fail-cite", "/x:1"],
                                  ["--final-host", "h"], ["--launch-host", "intel3"]])
def test_it_does_not_combine_with_the_m9_waiver_or_counted_paths(unrouted, capsys, flag):
    root, m11, exc, rules, tally = unrouted
    before = exc.read_bytes()
    assert run(m11, exc, *flag) == 2 and exc.read_bytes() == before and "does not combine" in capsys.readouterr().err


def test_a_unit_that_already_has_a_row_gets_no_second_one(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    before = exc.read_bytes()
    assert run(m11, exc) == 2 and exc.read_bytes() == before


def test_the_row_counts_nothing_in_the_tally(unrouted):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import tally_marks
    assert NEW not in {u for u, *_ in tally_marks.m10_m11_exceptions(exc.parent)}


def test_the_m9_kit_is_still_required_without_the_flag(unrouted):
    root, m11, exc, rules, tally = unrouted
    with pytest.raises(SystemExit) as e:
        X.main(["add", "--kit", str(m11), "--coord-ref", "C", "--file", str(exc), "--provisional", "OWNER 12-18", "--unit", NEW])
    assert e.value.code == 2


def test_an_unrouted_row_is_a_provisional_class_row_it_can_be_struck_and_then_grants_nothing(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0 and H.refusal(str(m11), BUILD, env={}) == ""
    assert X.main(["strike", "--unit", NEW, "--why", "arm abandoned", "--file", str(exc), "--write"]) == 0, capsys.readouterr().err
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and last(exc)[4] == X.STRUCK_COUNTED and "STRUCK: arm abandoned" in last(exc)[2]
    assert run(m11, exc) == 2                                                                      # a struck unit is not re-added under the flag either


def test_a_copy_of_the_kit_in_another_arm_dir_is_its_own_arm(unrouted):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    copy = make_kit(root / "copy_arm", NEW, (FIX / "m11_config.mk").read_text(), grt=False)
    assert run(copy, exc) == 0                                                                      # same unit and placement, other kit dir: its own bound row


# ---- N1: the reference is specific to the unrouted order, with its own refusal text
def test_the_12_18_entry_does_not_pass_for_the_unrouted_order(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    rules.write_text(PROV_RULES)                                                                    # "go with M11 immediately for all these types": did not waive the M9 pair
    before = exc.read_bytes()
    assert run(m11, exc, ref="OWNER 12-18") == 2 and exc.read_bytes() == before
    err = capsys.readouterr().err
    assert "REFUSED (UNROUTED)" in err and "--owner-unrouted" in err and "--owner-waiver" not in err and "unrouted" in err


def test_the_refusal_text_of_the_other_paths_is_unchanged(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    with pytest.raises(X.Refused) as e:
        X.check_owner_ref(X.hub_fs(__import__("subprocess").run), "OWNER 99-99")
    assert e.value.code == "OWNER-WAIVER" and "--owner-waiver" in str(e.value)
    assert "go with M11" in X.check_owner_ref(X.hub_fs(__import__("subprocess").run), "OWNER 12-21")      # the plain `go with M11` line passes where nothing more is required


# ---- F2: renewal
def renew(m11, exc, **kw):
    return run(m11, exc, "--renew", **kw)


def expire(exc):
    """rewrite the row's expiry to the past (a copy of the row 49 h later): the hold then grants nothing"""
    b = H.parse_bind(last(exc)[2])
    exc.write_text(exc.read_text().replace(b["expires"], "2020-01-01T00:00:00Z"))


def test_a_renewal_after_48_h_binds_the_same_kit_again_and_stays_uncounted(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    old_bind = H.parse_bind(last(exc)[2])
    expire(exc)
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and run(m11, exc) == 2          # the first row is spent and a second plain add is a DUP
    assert renew(m11, exc) == 0, capsys.readouterr().err
    row = last(exc)
    nb = H.parse_bind(row[2])
    assert H.refusal(str(m11), BUILD, env={}) == "" and nb["kit"] == old_bind["kit"] and nb["sha"] == old_bind["sha"] and nb["expires"] > "2026"
    assert row[4] == X.UNROUTED_COUNTED and "RENEWAL" in row[2] and "renews row sha256 " in row[2]
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import tally_marks
    assert NEW not in {u for u, *_ in tally_marks.m10_m11_exceptions(exc.parent)}                  # never counted
    assert exc.read_text().count(NEW + "\tM11") == 2                                                # append-only: both rows are in the file


def test_a_renewal_is_a_dry_run_by_default(unrouted):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    expire(exc)
    before = exc.read_bytes()
    assert renew(m11, exc, write=False) == 0 and exc.read_bytes() == before and H.refusal(str(m11), BUILD, env={}).startswith("HELD")


def test_a_renewal_needs_the_tally_to_still_say_stage1_no(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    expire(exc)
    tally.write_text(HEAD + "%s\tKV\tyes\t%s\t%s\n" % (TYPE, "a" * 64, "b" * 64))               # the type routed meanwhile
    before = exc.read_bytes()
    assert renew(m11, exc) == 2 and exc.read_bytes() == before and "already has a stage-1 record" in capsys.readouterr().err


def test_a_renewal_runs_every_check_of_the_first_row_again(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    expire(exc)
    rules.write_text("# OWNER RULES\n")
    assert renew(m11, exc) == 2                                                                     # the OWNER-RULES entry is gone
    rules.write_text("# OWNER RULES\n" + PLAIN)
    tally.unlink()
    assert renew(m11, exc) == 2                                                                     # the tally is unreadable
    tally.write_text(HEAD + UNROUTED_ROW)
    assert renew(m11, exc, die="kv") == 2                                                           # another die spelling


def test_only_an_existing_unrouted_row_renews(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert renew(m11, exc) == 2 and "no live unrouted arm row" in capsys.readouterr().err             # no row at all
    assert run(m11, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--why", "abandoned", "--file", str(exc), "--write"]) == 0
    assert renew(m11, exc) == 2 and "no live unrouted arm row" in capsys.readouterr().err             # a struck unit stays struck


def test_a_renewal_of_another_kit_or_placement_is_refused(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    expire(exc)
    other = make_kit(root / "other_arm", NEW, (FIX / "m11_config.mk").read_text(), grt=False)
    assert renew(other, exc) == 2 and "keeps the same kit" in capsys.readouterr().err                   # another kit dir (same name, other path)
    (Path(str(m11)) / "macro_place.tcl").write_text("# another placement\n")
    assert renew(m11, exc) == 2 and "keeps the same kit" in capsys.readouterr().err                     # the same dir, another macro_place sha256: a new arm


def test_renew_needs_the_unrouted_flag(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    rc = X.main(["add", "--kit", str(m11), "--m9-kit", str(m11), "--coord-ref", "C", "--file", str(exc), "--renew", "--unit", NEW])
    assert rc == 2 and "--renew goes with --owner-unrouted" in capsys.readouterr().err


# ---- OWNER 12-21 (review of #608, O1): several bound arms per unit, one per (kit dir, macro_place sha256)
def grown(root, name, cfg=None, placement="# grown outline\n"):
    """another arm of the same unit: its own kit dir and its own macro placement (a regenerated kit with a grown outline)"""
    k = make_kit(root / name, NEW, cfg or (FIX / "m11_config.mk").read_text(), grt=False)
    (Path(str(k)) / "macro_place.tcl").write_text(placement)
    return k


def rows_of(exc):
    return [ln.split("\t") for ln in exc.read_text().splitlines() if ln.startswith(NEW + "\t")]


def test_a_second_arm_of_the_unit_on_another_placement_is_accepted_and_both_grant_their_own_kit(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    other = grown(root, "growth_x_only")
    third = grown(root, "growth_two_axis", placement="# two axes\n")
    assert run(m11, exc) == 0 and run(other, exc) == 0 and run(third, exc) == 0, capsys.readouterr().err
    assert len(rows_of(exc)) == 3
    binds = [H.parse_bind(r[2]) for r in rows_of(exc)]
    assert len({b["kit"] for b in binds}) == 3 and len({b["sha"] for b in binds}) == 3
    for k in (m11, other, third):
        assert H.refusal(str(k), BUILD, env={}) == ""                                                # the hold grants each kit by its own row
    assert H.refusal(str(make_kit(root / "stranger", NEW, (FIX / "m11_config.mk").read_text(), grt=False)), BUILD, env={}).startswith("HELD")


def test_the_same_kit_and_placement_twice_is_refused(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    before = exc.read_bytes()
    assert run(m11, exc) == 2 and exc.read_bytes() == before and "DUP" in capsys.readouterr().err


def test_the_same_kit_path_regenerated_with_another_placement_is_a_new_arm(unrouted):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    (Path(str(m11)) / "macro_place.tcl").write_text("# the kit was regenerated with a grown outline\n")
    assert run(m11, exc) == 0 and len(rows_of(exc)) == 2                                            # new (kit, sha): no renewal needed, no strike needed


def test_a_strike_names_its_arm_and_leaves_the_other_arms_granting(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    other = grown(root, "growth_x_only")
    assert run(m11, exc) == 0 and run(other, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--why", "x", "--file", str(exc), "--write"]) == 2          # two live arms: name one
    assert "name the one to strike with --kit" in capsys.readouterr().err
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--why", "plan of record dead", "--file", str(exc), "--write"]) == 0, capsys.readouterr().err
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")                                       # that arm is struck
    assert H.refusal(str(other), BUILD, env={}) == ""                                                  # the other still grants
    third = grown(root, "growth_two_axis", placement="# two axes\n")
    assert run(third, exc) == 0                                                                        # and a strike forbids no NEW kit of the unit
    assert run(m11, exc) == 2                                                                          # the struck arm itself stays struck


def test_strike_of_a_kit_that_has_no_live_arm_is_refused(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--kit", "/no/such/kit", "--why", "x", "--file", str(exc), "--write"]) == 2 and "0 live bound arm" in capsys.readouterr().err


def test_a_single_arm_strikes_without_naming_the_kit(unrouted):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--why", "x", "--file", str(exc), "--write"]) == 0 and H.refusal(str(m11), BUILD, env={}).startswith("HELD")


def test_a_renewal_renews_its_own_arm_only(unrouted):
    root, m11, exc, rules, tally = unrouted
    other = grown(root, "growth_x_only")
    assert run(m11, exc) == 0 and run(other, exc) == 0
    lines = exc.read_text().replace(H.parse_bind(rows_of(exc)[0][2])["expires"], "2020-01-01T00:00:00Z", 1)      # the first arm's 48 h are spent (first occurrence: both rows may share a second)
    exc.write_text(lines)
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and H.refusal(str(other), BUILD, env={}) == ""
    assert renew(m11, exc) == 0
    assert H.refusal(str(m11), BUILD, env={}) == "" and H.refusal(str(other), BUILD, env={}) == ""
    assert len(rows_of(exc)) == 3 and "RENEWAL" in rows_of(exc)[-1][2] and H.parse_bind(rows_of(exc)[-1][2])["kit"] == str(m11)


def test_the_hold_decides_by_unit_kit_and_placement_not_by_unit_alone(tmp_path, monkeypatch):
    """ot_m12_hold.exception_rows: the last row of each (unit, kit, sha) decides; a struck row of one kit supersedes only that kit's row"""
    import time as t
    now = t.time()
    exp = t.strftime("%Y-%m-%dT%H:%M:%SZ", t.gmtime(now + 3600))
    f = tmp_path / "exc.tsv"

    def row(kit, sha, counted="arm (not counted; basis=OWNER-M11-UNROUTED)"):
        return "u\tM11\tbasis=OWNER-M11-UNROUTED x [bind kit=%s sha=%s expires=%s]\tTF\t%s\tKV\t-\n" % (kit, sha, exp, counted)
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n" + row("/k/a", "a" * 64) + row("/k/b", "b" * 64) + row("/k/a", "a" * 64, "struck (not counted; basis=PROVISIONAL-STRUCK)"))
    got = {r["bind"]["kit"] for r in H.exception_rows(str(f), now)}
    assert got == {"/k/b"}                                                                            # a's strike removed a only; b still grants
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n" + row("/k/a", "a" * 64) + row("/k/a", "c" * 64))
    assert [r["bind"]["sha"][0] for r in H.exception_rows(str(f), now)] == ["a", "c"]                    # the same kit path under two placements: two rows


# ---- T1: renew over a row that is not an unrouted arm row; N2: the entry's year; N2: the unrouted wording
def test_renew_over_a_provisional_m9_row_is_refused(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    unit_row = "%s\tM11\tbasis=PROVISIONAL ref=OWNER 12-18 x [bind kit=%s sha=%s expires=2099-01-01T00:00:00Z]\tTF\tarm (not counted; basis=PROVISIONAL)\tKV\t-\n" % (
        NEW, m11, X.macro_sha(X.Fs(""), str(m11), (Path(str(m11)) / "config.mk").read_text())[0])
    exc.write_text(exc.read_text() + unit_row)
    assert renew(m11, exc) == 2 and "no live unrouted arm row" in capsys.readouterr().err


@pytest.mark.parametrize("entry,ok", [
    ("- 2026-12-21 OWNER go with M11 for all unrouted types.", True),
    ("- 2025-12-21 OWNER go with M11 for all unrouted types.", True),                                   # last year: a 12-xx order used in January
    ("- 2023-12-21 OWNER go with M11 for all unrouted types.", False),
    ("- 2099-12-21 OWNER go with M11 for all unrouted types.", False),
    ("- 2026-12-21 OWNER go with M11 for unrouted-looking things.", False),
    ("- 2026-12-21 OWNER go with M11 for all unrouted.", False),
])
def test_the_entry_must_be_of_this_or_last_year_and_name_unrouted_types(unrouted, entry, ok):
    root, m11, exc, rules, tally = unrouted
    rules.write_text("# OWNER RULES\n" + entry + "\n")
    assert (run(m11, exc, write=False) == 0) is ok


def test_a_strike_of_one_arm_works_after_another_arm_of_the_unit_was_struck(unrouted, capsys):
    """the unit's LAST row is the other arm's strike: the arm named by --kit is judged by its own last row"""
    root, m11, exc, rules, tally = unrouted
    other = grown(root, "growth_x_only")
    assert run(m11, exc) == 0 and run(other, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--kit", str(other), "--why", "b first", "--file", str(exc), "--write"]) == 0
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--why", "then a", "--file", str(exc), "--write"]) == 0, capsys.readouterr().err
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and H.refusal(str(other), BUILD, env={}).startswith("HELD")


def test_two_kits_with_the_same_placement_are_two_arms_in_the_hold_and_in_a_snapshot(tmp_path, monkeypatch):
    import time as t
    now = t.time()
    exp = t.strftime("%Y-%m-%dT%H:%M:%SZ", t.gmtime(now + 3600))
    f = tmp_path / "exc.tsv"
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n" + "".join(
        "u\tM11\tbasis=OWNER-M11-UNROUTED x [bind kit=%s sha=%s expires=%s]\tTF\tarm (not counted; basis=OWNER-M11-UNROUTED)\tKV\t-\n" % (k, "a" * 64, exp) for k in ("/k/a", "/k/b")))
    assert sorted(r["bind"]["kit"] for r in H.exception_rows(str(f), now)) == ["/k/a", "/k/b"]
    monkeypatch.setattr(H, "SNAPSHOT", str(f))                                                      # a build host reads the verified snapshot: bound rows only, same keys
    assert sorted(r["bind"]["kit"] for r in H.exception_rows(str(f), now)) == ["/k/a", "/k/b"]


# ---- review of #610 (REVIEW-PR610): M1 / M2 / L1 / L2 / T1 / N3
def _stamp(hours=48):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + hours * 3600))


def full_row(unit, m9, sha="c" * 64, kit="/k/plan"):
    reason = "M11 GRT cite; macro_place sha256 %s; M9 kit %s (cite); coord-ref COORD-1 [bind kit=%s sha=%s]" % (sha, m9, kit, sha)
    return [unit, "M11", reason, "TF", "no", "KV", "-"]


def put_row(exc, row):
    with open(exc, "a") as f:
        f.write("\t".join(row) + "\n")


def test_m1_an_unrouted_arm_under_the_units_name_never_blocks_the_supersede_of_its_full_row(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    put_row(exc, full_row(NEW, "/m9/a"))                                                              # the unit's own FULL row (plan of record)
    assert run(m11, exc) == 0, capsys.readouterr().err                                                # the growth arm under the SAME name: accepted (as #610 made it)
    X.append_row(str(exc), full_row(NEW, "/m9/b"), mode="supersede")                                  # the counted path of the full row stays open
    assert "supersedes row sha256" in exc.read_text().splitlines()[-1]
    assert X.main(["strike", "--unit", NEW, "--why", "growth abandoned", "--file", str(exc), "--write"]) == 0
    X.append_row(str(exc), full_row(NEW, "/m9/c"), mode="supersede")                                  # and after the arm is struck
    assert exc.read_text().splitlines()[-1].count("supersedes row sha256") == 1
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")                                      # the struck arm grants nothing


def test_m1_a_plain_full_add_is_judged_on_the_full_row_not_on_the_arm(unrouted):
    root, m11, exc, rules, tally = unrouted
    put_row(exc, full_row(NEW, "/m9/a"))
    assert run(m11, exc) == 0
    with pytest.raises(X.Refused) as e:
        X.append_row(str(exc), full_row(NEW, "/m9/b", sha="d" * 64, kit="/k/other"), mode="full")
    assert "already has a row for unit" in str(e.value)                                                # not CONFIRM on the arm's placement


def test_m1_last_unit_skips_arm_rows_and_only_them(unrouted):
    root, m11, exc, rules, tally = unrouted
    f = full_row(NEW, "/m9/a")
    assert run(m11, exc) == 0
    arm = [r for r in X._rows_of(exc.read_bytes()) if r[0] == NEW][-1]
    assert X._is_arm(arm) and not X._is_arm(f)
    assert X._last_unit([f, arm], NEW) == f and X._last_unit([arm], NEW) is None and X._last([f, arm], NEW) == arm


def test_m2_a_kit_regenerated_in_place_is_struck_by_its_placement_sha(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    first = X._rows_of(exc.read_bytes())[-1]
    (Path(str(m11)) / "macro_place.tcl").write_text("# regenerated in place\n")
    assert run(m11, exc) == 0                                                                         # a new placement of the same path is a new arm
    sha_a = X._key(first)[2]
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--why", "x", "--file", str(exc), "--write"]) == 2
    assert "--sha" in capsys.readouterr().err                                                         # refused, and it says how
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--sha", "0" * 12, "--why", "x", "--file", str(exc), "--write"]) == 2
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--sha", "zz", "--why", "x", "--file", str(exc), "--write"]) == 2
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--sha", sha_a[:12], "--why", "old placement", "--file", str(exc), "--write"]) == 0, capsys.readouterr().err
    assert H.refusal(str(m11), BUILD, env={}) == ""                                                   # the current placement still grants
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--why", "current", "--file", str(exc), "--write"]) == 0     # now ONE live arm on the path: no --sha needed
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")


def test_m2_an_expired_row_on_the_path_can_be_struck_too(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    first = X._rows_of(exc.read_bytes())[-1]
    old_exp = H.parse_bind(first[2])["expires"]
    exc.write_text(exc.read_text().replace(old_exp, "2020-01-01T00:00:00Z"))                         # the first placement's 48 h are long gone
    (Path(str(m11)) / "macro_place.tcl").write_text("# regenerated in place\n")
    assert run(m11, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--sha", X._key(first)[2][:8], "--why", "expired twin", "--file", str(exc), "--write"]) == 0, capsys.readouterr().err
    assert H.refusal(str(m11), BUILD, env={}) == ""


def test_m2_a_relative_kit_path_is_made_absolute(unrouted, monkeypatch):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    monkeypatch.chdir(Path(str(m11)).parent)
    assert X.main(["strike", "--unit", NEW, "--kit", Path(str(m11)).name, "--why", "rel", "--file", str(exc), "--write"]) == 0


def test_t1_after_one_arm_is_struck_the_remaining_live_arm_strikes_without_kit(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    other = grown(root, "growth_x_only")
    assert run(m11, exc) == 0 and run(other, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--why", "a", "--file", str(exc), "--write"]) == 0
    assert X.main(["strike", "--unit", NEW, "--why", "b", "--file", str(exc), "--write"]) == 0, capsys.readouterr().err       # the struck arm is not live: one live arm left
    assert H.refusal(str(other), BUILD, env={}).startswith("HELD")


def test_l1_a_struck_arm_stays_struck_under_the_kits_other_token(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--why", "dead", "--file", str(exc), "--write"]) == 0
    assert run(m11, exc, unit=TYPE) == 2                                                              # the same kit and placement under the type token: refused
    err = capsys.readouterr().err
    assert "same kit and placement is one arm whatever its token" in err and NEW in err
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")


def test_l1_the_same_arm_is_not_written_twice_under_two_tokens(unrouted):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    before = exc.read_bytes()
    assert run(m11, exc, unit=TYPE) == 2 and exc.read_bytes() == before                                # a twin row would survive a strike of the first
    other = grown(root, "growth_x_only")
    assert run(other, exc, unit=TYPE) == 0                                                            # another kit under the type token is a different arm


def test_l2_a_full_confirm_of_another_kit_ends_an_earlier_provisional_row_of_the_unit(tmp_path):
    prov_row = ["u", "M11", "basis=PROVISIONAL x [bind kit=/k/1 sha=%s expires=%s]" % ("a" * 64, _stamp()), "TF", "arm (not counted; basis=PROVISIONAL)", "KV", "-"]
    full = ["u", "M11", "M9 pair; macro_place sha256 %s [bind kit=/k/2 sha=%s]" % ("b" * 64, "b" * 64), "TF", "no", "KV", "-"]
    f = tmp_path / "exc.tsv"
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n" + "\t".join(prov_row) + "\n")
    assert [r["bind"]["kit"] for r in H.exception_rows(str(f))] == ["/k/1"]
    f.write_text(f.read_text() + "\t".join(full) + "\n")
    assert H.exception_rows(str(f)) == []                                                             # the full row decides the unit: K1's provisional row no longer grants


def test_l2_unrouted_arm_rows_keep_their_own_key_beside_the_units_full_row(tmp_path):
    arm = ["u", "M11", "basis=OWNER-M11-UNROUTED x [bind kit=/k/1 sha=%s expires=%s]" % ("a" * 64, _stamp()), "TF", X.UNROUTED_COUNTED, "KV", "-"]
    full = ["u", "M11", "M9 pair; macro_place sha256 %s [bind kit=/k/2 sha=%s]" % ("b" * 64, "b" * 64), "TF", "no", "KV", "-"]
    f = tmp_path / "exc.tsv"
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n" + "\t".join(arm) + "\n" + "\t".join(full) + "\n")
    assert [r["bind"]["kit"] for r in H.exception_rows(str(f))] == ["/k/1"]                          # the arm keeps granting; the full row does not remove it


def test_l1_only_the_same_kit_AND_placement_is_a_twin(unrouted):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    copy = grown(root, "copy_of_the_kit", placement=(Path(str(m11)) / "macro_place.tcl").read_text())      # same placement, another dir: its own arm (by design, #610)
    assert run(copy, exc, unit=TYPE) == 0
    (Path(str(m11)) / "macro_place.tcl").write_text("# regenerated in place\n")                           # same dir, another placement under the other token: a new arm
    assert run(m11, exc, unit=TYPE) == 0


def test_m2_a_sha_that_is_not_hex_is_named(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--sha", "zz", "--why", "x", "--file", str(exc), "--write"]) == 2
    assert "not a hex prefix" in capsys.readouterr().err


# ---- REVIEW-PR615 F1-F3 and nits
def test_f1_free_text_with_the_unrouted_basis_in_why_does_not_turn_a_provisional_row_into_an_arm(prov, capsys):
    from test_m11_exception_provisional import addp, strike
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    assert H.refusal(str(m11), BUILD, env={}) == ""
    assert strike(exc, NEW, "abandoned; see basis=OWNER-M11-UNROUTED notes", "--write") == 0, capsys.readouterr().err
    assert last(exc)[4] == X.STRUCK_COUNTED
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")                       # the strike revokes it (before: the hold kept granting to expiry)
    assert grants(m11, exc) is None


def test_f1_arm_detection_by_prefix_only_in_both_places():
    basis = "basis=OWNER-M11-UNROUTED"
    arm = ["u", "M11", basis + " ref=OWNER 12-21 [bind kit=/k sha=%s expires=2099-01-01T00:00:00Z]" % ("a" * 64), "TF", X.UNROUTED_COUNTED, "KV", "-"]
    prov_row = ["u", "M11", "basis=PROVISIONAL x " + basis + " [bind kit=/k sha=%s expires=2099-01-01T00:00:00Z]" % ("a" * 64), "TF", "arm (not counted; basis=PROVISIONAL)", "KV", "-"]
    struck_arm = list(arm[:2]) + [arm[2].replace(" [bind", " | STRUCK: x [bind")] + ["TF", X.STRUCK_COUNTED, "KV", "-"]
    assert X._is_arm(arm) and X._is_arm(struck_arm) and not X._is_arm(prov_row)
    assert H.row_key(arm)[1] == "/k" and H.row_key(prov_row) == ("u", "", "") and H.row_key(struck_arm)[1] == "/k"


def test_f2_strike_sha_without_kit_is_refused_not_ignored(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    assert run(m11, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--sha", "abcdef", "--why", "x", "--file", str(exc), "--write"]) == 2
    assert "--sha names a placement of ONE kit" in capsys.readouterr().err
    assert H.refusal(str(m11), BUILD, env={}) == ""                                    # nothing struck


def test_nit_sha_is_case_insensitive_and_the_refusal_lists_each_arm_with_its_sha(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    other = grown(root, "growth_x_only")
    assert run(m11, exc) == 0 and run(other, exc) == 0
    assert X.main(["strike", "--unit", NEW, "--why", "x", "--file", str(exc), "--write"]) == 2
    err = capsys.readouterr().err
    assert "sha " + X._key(X._rows_of(exc.read_bytes())[-1])[2][:12] in err
    sha_a = X._key([r for r in X._rows_of(exc.read_bytes()) if r[0] == NEW and X._bind_of(r) and X._bind_of(r)["kit"] == str(m11)][0])[2]
    assert X.main(["strike", "--unit", NEW, "--kit", str(m11), "--sha", sha_a[:10].upper(), "--why", "x", "--file", str(exc), "--write"]) == 0, capsys.readouterr().err
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and H.refusal(str(other), BUILD, env={}) == ""


# ---- OWNER 12-23: M11 is the default for remaining fixes, also for a type that already has a stage-1 record ----
REPAIR = ("- 2026-12-23 OWNER (direct message to COORD, verbatim): \"you need to do all of the remaining fixes in parallel, using up to M11 (no longer an exception) and "
          "aggressive area expansion\". COORD consequences: M12/M13 stay reserved.\n")


def test_a_routed_type_is_accepted_with_the_12_23_ref_and_still_an_arm_row(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    rules.write_text("# OWNER RULES\n" + REPAIR)
    tally.write_text(HEAD + YES)
    assert run(m11, exc, ref="OWNER 12-23") == 0, capsys.readouterr().err
    row = last(exc)
    assert row[4] == X.UNROUTED_COUNTED and "ref=OWNER 12-23" in row[2] and H.parse_bind(row[2])["kit"] == str(m11)         # bound to kit + placement + 48 h, counts nothing
    assert H.refusal(str(m11), BUILD, env={}) == ""


def test_the_12_21_ref_still_refuses_a_routed_type(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    rules.write_text("# OWNER RULES\n" + PLAIN + REPAIR)
    tally.write_text(HEAD + YES)
    assert run(m11, exc, ref="OWNER 12-21") == 2 and "already has a stage-1 record" in capsys.readouterr().err


@pytest.mark.parametrize("ref", ["OWNER 12-22", "OWNER 12-24", "12-23", "owner 12-23"])
def test_an_unknown_ref_is_refused(unrouted, capsys, ref):
    root, m11, exc, rules, tally = unrouted
    rules.write_text("# OWNER RULES\n" + PLAIN + REPAIR + REPAIR.replace("12-23", "12-22") + REPAIR.replace("12-23", "12-24"))      # even an entry that says it: only the pinned ref counts
    tally.write_text(HEAD + YES)
    assert run(m11, exc, ref=ref) == 2 and "REFUSED (UNROUTED)" in capsys.readouterr().err


def test_the_12_23_ref_needs_its_entry_and_a_tally_row_and_m11_only(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    tally.write_text(HEAD + YES)
    rules.write_text("# OWNER RULES\n" + PLAIN)                                                       # no 12-23 entry
    assert run(m11, exc, ref="OWNER 12-23") == 2
    rules.write_text("# OWNER RULES\n- 2026-12-23 OWNER something else.\n")                           # entry without 'up to M11'
    assert run(m11, exc, ref="OWNER 12-23") == 2
    rules.write_text("# OWNER RULES\n" + REPAIR)
    tally.write_text(HEAD + "other\tKV\tyes\t-\t-\n")                                                 # unit not in the tally: fail closed
    assert run(m11, exc, ref="OWNER 12-23") == 2
    tally.write_text(HEAD + YES)
    cfg = (FIX / "m11_config.mk").read_text()
    m10 = make_kit(root, "t_m10_arm", cfg.replace("MAX_ROUTING_LAYER = M11", "MAX_ROUTING_LAYER = M10"), grt=False)
    tally.write_text(HEAD + "t_m10_arm\tKV\tyes\t-\t-\n")
    assert run(m10, exc, ref="OWNER 12-23", unit="t_m10_arm") == 2 and "M11 arms only" in capsys.readouterr().err


# ---- COORD 12-23: kv3_hgi_v1__cl42bc8b12 / kv3_hgi_v8: the type ALSO has an old M12 'counted at stage 1' row in the hub ledger ----
OLD_M12 = "%s\tM12\tsignal metal above M9 on the superseded 13-layer-stack plan\tKV-DISPATCH\tcounted at stage 1 (cited db)\tKV\t24e8c83f5139\n"


def test_a_type_with_an_old_m12_counted_row_still_takes_the_12_23_m11_arm(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    rules.write_text("# OWNER RULES\n" + REPAIR)
    tally.write_text(HEAD + YES)
    exc.write_text(exc.read_text() + OLD_M12 % NEW)
    assert run(m11, exc, ref="OWNER 12-23") == 0, capsys.readouterr().err
    assert last(exc)[1] == "M11" and last(exc)[4] == X.UNROUTED_COUNTED
    assert H.refusal(str(m11), BUILD, env={}) == ""


def test_the_row_carries_the_owner_quote_verbatim(unrouted, capsys):
    root, m11, exc, rules, tally = unrouted
    rules.write_text("# OWNER RULES\n" + REPAIR)
    tally.write_text(HEAD + YES)
    assert run(m11, exc, ref="OWNER 12-23") == 0, capsys.readouterr().err
    assert 'quote "you need to do all of the remaining fixes in parallel, using up to M11 (no longer an exception) and aggressive area expansion"' in last(exc)[2]
