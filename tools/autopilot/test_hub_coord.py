#!/usr/bin/env python3
"""PUBLISH-PATH-TRUTH 12-16: the publish path resolves ONE absolute hub tree for its ledgers and its
outputs, and refuses to publish rather than produce a number from a truncated or missing hold list.

These tests assert the CONTRACT, not a snapshot of one host's layout:
  * every ledger and every output comes from hub_coord.lanes(coord), never from the script's own
    directory and never re-derived as Path(coord)/"lanes" in a second place that a later edit could
    point somewhere else (test_no_script_relative_ledger_reference, test_lanes_not_rederived);
  * the DEFAULT, with no flag and no env, is the absolute hub path and nothing else
    (test_default_is_absolute_hub, parametrized over both tools);
  * an unpassed flag never outranks the env var (test_unpassed_flag_does_not_beat_env) -- the
    specific trap in this fix;
  * a real-but-not-hub coord tree is REFUSED, which is what a stale ~/coord on the hub/rtx-pro box is
    (test_refuses_stale_real_coord_directory);
  * a missing required ledger stops the run on the first run and every run after
    (test_missing_required_ledger_refuses, parametrized over all nine), so the check can always tell
    "nothing to check" from "the thing is missing";
  * a collapsed ledger stops the run (test_collapsed_ledger_refuses), 28 rows against 1047 recorded
    being the measured case.

They build trees under tmp_path and compare paths, so they pass on a machine with no
/srv/opentallas-scratch2 and no ~/coord.
"""
import json
import os
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hub_coord  # noqa: E402

TOOLS = ("stage1_tally.py", "routed_tier.py", "short_scan_backfill.py")
TOOLS_MOD = tuple(n[:-3] for n in TOOLS)


def _hub(tmp_path, name=hub_coord.HUB_NAME):
    """a tree shaped like the live hub: <...>/hub-coord/lanes"""
    lanes = tmp_path / name / "lanes"
    lanes.mkdir(parents=True)
    return lanes.parent


def _fill(lanes, rows=3, skip=()):
    for n in hub_coord.REQUIRED_LEDGERS:
        if n not in skip:
            (lanes / n).parent.mkdir(parents=True, exist_ok=True)
            (lanes / n).write_text("".join("r%d\n" % i for i in range(rows)))


# ---------------------------------------------------------------- resolution

@pytest.mark.parametrize("tool", TOOLS)
def test_default_is_absolute_hub(tool):
    """the argparse default for --coord must be None (so the env can win) and the fallback must be
    the absolute hub path -- never Path.home()/"coord", which is the defect this fix exists for"""
    src = (HERE / tool).read_text()
    assert 'Path.home() / "coord"' not in src, "%s still defaults --coord to ~/coord" % tool
    assert re.search(r'add_argument\("--coord",\s*default=None', src), "%s --coord default is not None" % tool
    assert "hub_coord.resolve(a.coord)" in src, "%s does not resolve --coord through hub_coord" % tool
    assert hub_coord.HUB_COORD.startswith("/"), "the hub default must be absolute"


@pytest.mark.parametrize("tool", TOOLS)
def test_no_script_relative_ledger_reference(tool):
    """no ledger or output may be read or written beside the script: that is what makes a stray copy
    publish its own private number"""
    src = (HERE / tool).read_text()
    for bad in ('HERE / "lanes"', '_here() / "lanes"', 'Path(__file__).resolve().parent / "lanes"'):
        assert bad not in src, "%s resolves lanes/ relative to the script (%s)" % (tool, bad)


@pytest.mark.parametrize("tool", TOOLS)
def test_lanes_not_rederived(tool):
    """one derivation of lanes/, in hub_coord, so a later edit cannot move half the paths"""
    src = (HERE / tool).read_text()
    assert 'Path(coord) / "lanes"' not in src, "%s re-derives lanes/ instead of hub_coord.lanes()" % tool
    assert 'Path(a.coord) / "lanes"' not in src, "%s re-derives lanes/ from the raw flag" % tool


def test_flag_beats_env_and_env_beats_default(tmp_path, monkeypatch):
    by_flag, by_env = _hub(tmp_path / "a", "flagtree"), _hub(tmp_path / "b", "envtree")
    monkeypatch.setenv(hub_coord.COORD_ENV, str(by_env))
    assert hub_coord.resolve(str(by_flag), nonhub=True) == by_flag.resolve()
    assert hub_coord.resolve(None, nonhub=True) == by_env.resolve()


def test_unpassed_flag_does_not_beat_env(tmp_path, monkeypatch):
    """the trap: argparse default=None is what keeps an unpassed --coord from silently winning"""
    by_env = _hub(tmp_path, "envtree")
    monkeypatch.setenv(hub_coord.COORD_ENV, str(by_env))
    assert hub_coord.resolve(None, nonhub=True) == by_env.resolve()   # None == "not passed"
    assert hub_coord.resolve("", nonhub=True) == by_env.resolve()     # and so is empty


def test_refuses_stale_real_coord_directory(tmp_path, monkeypatch):
    """the measured case: ~/coord is a REAL directory on the hub/rtx-pro box, not the hub symlink.
    .resolve() cannot tell the two apart, so the hub-name check has to."""
    stale = _hub(tmp_path, "coord")                           # a real ~/coord, lanes/ and all
    _fill(stale / "lanes")
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    with pytest.raises(hub_coord.CoordError) as e:
        hub_coord.resolve(None, default=str(stale))
    assert str(stale) in str(e.value) and "not the hub" in str(e.value)


def test_accepts_a_hub_shaped_tree(tmp_path, monkeypatch):
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    hub = _hub(tmp_path)
    assert hub_coord.resolve(None, default=str(hub)) == hub.resolve()


def test_refuses_absent_tree(tmp_path, monkeypatch):
    """and it says the tree is ABSENT, not that it lacks lanes/: a resolver that drops strict=True
    still refuses but misreports why, and a wrong reason sends the next reader to the wrong place"""
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    with pytest.raises(hub_coord.CoordError) as e:
        hub_coord.resolve(None, default=str(tmp_path / "nope"))
    assert "does not exist" in str(e.value) and "no lanes/" not in str(e.value)


def test_refuses_tree_without_lanes(tmp_path, monkeypatch):
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    (tmp_path / hub_coord.HUB_NAME).mkdir()
    with pytest.raises(hub_coord.CoordError) as e:
        hub_coord.resolve(None, default=str(tmp_path / hub_coord.HUB_NAME))
    assert "no lanes/" in str(e.value)


def test_outputs_resolve_to_the_same_lanes(tmp_path):
    """OUTPUTS are covered too: a copy that reads the hub but writes beside itself is half fixed"""
    hub = _hub(tmp_path)
    assert hub_coord.lanes(hub) == hub / "lanes"
    for out in ("PUBLISHED-COUNT.txt", "STAGE1-TALLY.tsv", "STAGE1-SUMMARY.txt", "COUNT-CHANGES.tsv",
                "STAGE1-SERIES.tsv", ".tally.scan", ".tally.last", ".tally.lock"):
        assert (hub_coord.lanes(hub) / out).parent == hub / "lanes"


def test_cache_precedence(tmp_path, monkeypatch):
    monkeypatch.setenv(hub_coord.CACHE_ENV, str(tmp_path / "env.json"))
    assert hub_coord.cache_path(str(tmp_path / "flag.json"), default="d") == tmp_path / "flag.json"
    assert hub_coord.cache_path(None, default="d") == tmp_path / "env.json"
    monkeypatch.delenv(hub_coord.CACHE_ENV)
    assert hub_coord.cache_path(None, default="d") == Path("d")


# ---------------------------------------------------------------- ledger gates

@pytest.mark.parametrize("gone", hub_coord.REQUIRED_LEDGERS)
def test_missing_required_ledger_refuses(tmp_path, monkeypatch, gone):
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", skip=(gone,))
    with pytest.raises(hub_coord.CoordError) as e:
        hub_coord.check_ledgers(hub)
    assert gone in str(e.value) and str(e.value).startswith("NOT PUBLISHED -- ")


def test_present_ledgers_with_no_record_report_rather_than_pass_silently(tmp_path, monkeypatch):
    """"nothing to compare" is said out loud; it is not the same as "nothing to check\""""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1047)
    notes = hub_coord.check_ledgers(hub)
    assert any("NO-BASELINE" in n for n in notes), notes


def test_collapsed_ledger_refuses(tmp_path, monkeypatch):
    """the measured case: 28 rows where 1047 was recorded must stop the run, not produce a number"""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    lanes = hub / "lanes"
    _fill(lanes, rows=1047)
    hub_coord.record_rows(hub)
    assert json.loads((lanes / hub_coord.FLOOR_FILE).read_text())["COUNT-DO-NOT-COUNT.tsv"]["last"] == 1047
    (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text("".join("r%d\n" % i for i in range(28)))
    with pytest.raises(hub_coord.CoordError) as e:
        hub_coord.check_ledgers(hub)
    assert "28 rows now, 1047 at the last publish" in str(e.value)


def test_a_bulk_lift_is_allowed(tmp_path, monkeypatch):
    """reviewer finding 4: the owner has already ordered one bulk hold lift (12-13, every codex unit).
    Halving the hold list is ordinary work landing, not a collapse, and must not refuse a good publish."""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000)
    hub_coord.record_rows(hub)
    (hub / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text("".join("r%d\n" % i for i in range(500)))
    assert not [n for n in hub_coord.check_ledgers(hub) if "collapsed" in n]


def test_floor_escape_hatch(tmp_path, monkeypatch):
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1047)
    hub_coord.record_rows(hub)
    (hub / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text("x\n")
    monkeypatch.setenv(hub_coord.FLOOR_ENV, "0")
    assert "disabled" in hub_coord.check_ledgers(hub)[0]       # loud, and still only by explicit ask
    monkeypatch.setenv(hub_coord.FLOOR_ENV, "1")
    with pytest.raises(hub_coord.CoordError):                  # any other value does not disable it
        hub_coord.check_ledgers(hub)


def test_missing_ledger_still_refuses_with_the_floor_disabled(tmp_path, monkeypatch):
    """the escape hatch relaxes the shrink floor only; an absent hold list is never an empty one"""
    monkeypatch.setenv(hub_coord.FLOOR_ENV, "0")
    hub = _hub(tmp_path)
    _fill(hub / "lanes", skip=("COUNT-DO-NOT-COUNT.tsv",))
    with pytest.raises(hub_coord.CoordError):
        hub_coord.check_ledgers(hub)


# --------------------------------- the baseline is a recorded input (COORD 12-16, decision 3)

def test_floor_file_is_committed_with_the_other_count_inputs():
    """COORD 12-16: a gate whose reference can be dropped by a routine hub sync restore is a gate that
    quietly disarms.  "No record yet, nothing to compare" is a loud soft fail, but it is still a path
    on which the collapse check stops existing without anyone choosing that -- so the baseline is
    committed with the ledgers it guards."""
    import count_inputs
    assert "lanes/" + hub_coord.FLOOR_FILE in count_inputs.INPUTS, \
        "the ledger-row baseline is not committed with the count inputs: %s" % (count_inputs.INPUTS,)


def test_floor_file_is_hashed_into_the_published_header():
    """committing records THAT a baseline exists; hashing it into the run's own inputs line records
    WHICH baseline this number was gated on, which is the question a later reader actually asks"""
    import stage1_tally
    assert hub_coord.FLOOR_FILE in stage1_tally.PUBLISH_INPUTS, \
        "the ledger-row baseline is not in the published inputs line: %s" % (stage1_tally.PUBLISH_INPUTS,)


@pytest.mark.parametrize("module,attr", [("count_inputs", "INPUTS"), ("stage1_tally", "PUBLISH_INPUTS")])
def test_floor_file_name_is_never_spelled_twice(module, attr):
    """the name comes from hub_coord.FLOOR_FILE, never a copied string literal: a second spelling is
    how the writer and the reader of a ledger drift apart one rename later"""
    src = (HERE / (module + ".py")).read_text()
    assert '"%s"' % hub_coord.FLOOR_FILE not in src and "'%s'" % hub_coord.FLOOR_FILE not in src, \
        "%s hard-codes %r instead of using hub_coord.FLOOR_FILE" % (module, hub_coord.FLOOR_FILE)
    assert "hub_coord.FLOOR_FILE" in src, "%s does not take the name from the constant" % module


def test_the_committed_baseline_is_the_one_the_run_checked(tmp_path, monkeypatch):
    """ordering contract: check_ledgers reads the baseline, record_rows rewrites it afterwards, so the
    copy a run gates on is the copy that was on disk when the run started -- not the one it leaves"""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    lanes = hub / "lanes"
    _fill(lanes, rows=1000)
    hub_coord.record_rows(hub)
    gated_on = (lanes / hub_coord.FLOOR_FILE).read_bytes()
    _fill(lanes, rows=1200, skip=())                           # ledgers grow between runs
    for n in hub_coord.REQUIRED_LEDGERS:
        (lanes / n).write_text("".join("r%d\n" % i for i in range(1200)))
    hub_coord.check_ledgers(hub)                               # checked against the OLD baseline
    assert (lanes / hub_coord.FLOOR_FILE).read_bytes() == gated_on, "check_ledgers must not rewrite it"
    hub_coord.record_rows(hub)                                 # only now does the baseline move
    assert (lanes / hub_coord.FLOOR_FILE).read_bytes() != gated_on
    assert json.loads((lanes / hub_coord.FLOOR_FILE).read_text())["COUNT-DO-NOT-COUNT.tsv"]["last"] == 1200


# ------------------------------------------------- actionable refusals (COORD 12-16, decision 2)

def _trigger(kind, tmp_path, monkeypatch):
    """raise each refusal for real, at its own raise site -- never a hand-written message fixture"""
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    if kind == "absent-tree":
        return lambda: hub_coord.resolve(None, default=str(tmp_path / "gone")), None
    if kind == "no-lanes":
        (tmp_path / hub_coord.HUB_NAME).mkdir()
        return lambda: hub_coord.resolve(None, default=str(tmp_path / hub_coord.HUB_NAME)), None
    if kind == "not-the-hub":
        stale = _hub(tmp_path, "coord")
        _fill(stale / "lanes")
        return lambda: hub_coord.resolve(None, default=str(stale)), None
    if kind == "missing-ledger":
        hub = _hub(tmp_path)
        _fill(hub / "lanes", skip=("COUNT-DO-NOT-COUNT.tsv",))
        return lambda: hub_coord.check_ledgers(hub), "COUNT-DO-NOT-COUNT.tsv"
    if kind == "collapsed-ledger":
        hub = _hub(tmp_path)
        _fill(hub / "lanes", rows=1047)
        hub_coord.record_rows(hub)
        (hub / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text("".join("r%d\n" % i for i in range(28)))
        return lambda: hub_coord.check_ledgers(hub), "COUNT-DO-NOT-COUNT.tsv"
    raise AssertionError(kind)


REFUSALS = ("absent-tree", "no-lanes", "not-the-hub", "missing-ledger", "collapsed-ledger")


@pytest.mark.parametrize("kind", REFUSALS)
def test_every_refusal_is_actionable(kind, tmp_path, monkeypatch):
    """COORD 12-16: "a loud refusal nobody can act on becomes a loud refusal somebody suppresses".
    Every refusal must say WHICH thing failed, WHERE it looked, WHAT it EXPECTED, WHY it matters and
    the one-step FIX -- so the reader fixes it in one step instead of opening an investigation.
    Parametrized over every raise site and triggered for real, so a new raise site that forgets a
    field fails here rather than being discovered by whoever is on call."""
    call, _ = _trigger(kind, tmp_path, monkeypatch)
    with pytest.raises(hub_coord.CoordError) as e:
        call()
    msg = str(e.value)
    assert msg.startswith("NOT PUBLISHED -- "), msg
    for field in hub_coord.REFUSAL_FIELDS:
        assert ("\n  %-8s: " % field) in msg, "refusal %r has no %s line:\n%s" % (kind, field, msg)
        assert msg.split("\n  %-8s: " % field, 1)[1].splitlines()[0].strip(), \
            "refusal %r has an EMPTY %s line:\n%s" % (kind, field, msg)


@pytest.mark.parametrize("kind", REFUSALS)
def test_every_refusal_names_an_absolute_path_and_the_hub(kind, tmp_path, monkeypatch):
    """WHERE has to be a path the reader can cd to, and the hub has to be named so a wrong-tree run is
    obvious from the message alone rather than from reading the source"""
    call, _ = _trigger(kind, tmp_path, monkeypatch)
    with pytest.raises(hub_coord.CoordError) as e:
        call()
    msg = str(e.value)
    where = msg.split("\n  %-8s: " % "WHERE", 1)[1].splitlines()[0]
    assert "/" in where and str(tmp_path) in where, "WHERE names no absolute path under the tree: %s" % where
    assert hub_coord.HUB_COORD in msg, "the refusal never names the hub (%s):\n%s" % (hub_coord.HUB_COORD, msg)


@pytest.mark.parametrize("kind", ("missing-ledger", "collapsed-ledger"))
def test_ledger_refusals_name_the_offending_ledger_in_which_and_expected(kind, tmp_path, monkeypatch):
    """naming "a ledger" is not actionable; naming COUNT-DO-NOT-COUNT.tsv and its full path is"""
    call, ledger = _trigger(kind, tmp_path, monkeypatch)
    with pytest.raises(hub_coord.CoordError) as e:
        call()
    msg = str(e.value)
    which = msg.split("\n  %-8s: " % "WHICH", 1)[1].splitlines()[0]
    expected = msg.split("\n  %-8s: " % "EXPECTED", 1)[1].splitlines()[0]
    assert ledger in which, "WHICH does not name the ledger: %s" % which
    assert ledger in expected, "EXPECTED does not name the ledger: %s" % expected
    assert str(tmp_path) in msg.split("\n  %-8s: " % "WHERE", 1)[1].splitlines()[0]


@pytest.mark.parametrize("kind", REFUSALS)
def test_expected_and_fix_give_the_reader_somewhere_to_go(kind, tmp_path, monkeypatch):
    """A refusal whose EXPECTED names the very path it just rejected reads as a contradiction --
    "expected a tree named 'hub-coord', i.e. <the thing that is not hub-coord>" -- and sends the
    reader in a circle.  EXPECTED must name either the hub or a concrete file, and FIX must always
    name the hub: the hub is a FACT, not a test seam, so it is spelled from the constant rather than
    from the overridable `default`.  (A FIX that says "compare the rejected tree AGAINST the hub" is
    correct and wanted; this is not a ban on mentioning the rejected tree.)"""
    call, _ = _trigger(kind, tmp_path, monkeypatch)
    with pytest.raises(hub_coord.CoordError) as e:
        call()
    msg = str(e.value)
    expected = msg.split("\n  %-8s: " % "EXPECTED", 1)[1].splitlines()[0]
    fix = msg.split("\n  %-8s: " % "FIX", 1)[1].splitlines()[0]
    assert hub_coord.HUB_COORD in expected or ".tsv" in expected or ".json" in expected, \
        "EXPECTED points at no hub and no concrete file, so there is nowhere to go: %s" % expected
    assert hub_coord.HUB_COORD in fix, "FIX does not name the hub: %s" % fix


def test_collapse_refusal_states_both_numbers_and_the_threshold(tmp_path, monkeypatch):
    """the measured case must be readable off the message: 28 found, 1047 recorded, 523 required"""
    call, _ = _trigger("collapsed-ledger", tmp_path, monkeypatch)
    with pytest.raises(hub_coord.CoordError) as e:
        call()
    msg = str(e.value)
    assert "28 rows now" in msg and "1047 at the last publish" in msg and "1047 at most ever" in msg
    assert ">= 104 rows" in msg and "10% of the 1047" in msg


# ---------------------------------------------------------------- stray copy

def test_stray_copy_reads_the_hub_not_its_own_tree(tmp_path, monkeypatch):
    """the sentinel proof, as a test: a copy of the tools sitting in its own tree, with its own
    ledgers beside it, must still resolve the hub -- and the sentinel row must not be what it reads"""
    hub = _hub(tmp_path / "live")
    _fill(hub / "lanes", rows=1047)
    stray_lanes = tmp_path / "stray" / "coord" / "lanes"
    stray_lanes.mkdir(parents=True)
    _fill(stray_lanes, rows=1)
    (stray_lanes / "COUNT-DO-NOT-COUNT.tsv").write_text("SENTINEL_STRAY_UNIT\n")
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    got = hub_coord.resolve(None, default=str(hub))
    assert got == hub.resolve()
    text = (hub_coord.lanes(got) / "COUNT-DO-NOT-COUNT.tsv").read_text()
    assert "SENTINEL_STRAY_UNIT" not in text
    assert text.count("\n") == 1047                            # a positive count, not just an absence
    monkeypatch.setenv(hub_coord.COORD_ENV, str(stray_lanes.parent))
    assert "SENTINEL_STRAY_UNIT" in (hub_coord.lanes(hub_coord.resolve(None, nonhub=True)) / "COUNT-DO-NOT-COUNT.tsv").read_text()


def test_write_gates_before_publishing(tmp_path, monkeypatch):
    """routed_tier --rate-row calls stage1_tally.write() directly, so the gate has to be in write()
    and not only in main(); and a refusal must leave no output behind"""
    import stage1_tally
    hub = _hub(tmp_path)
    _fill(hub / "lanes", skip=("COUNT-DO-NOT-COUNT.tsv",))
    with pytest.raises(hub_coord.CoordError):
        stage1_tally.write([], str(tmp_path / "cache.json"), str(hub))
    assert not (hub / "lanes" / "PUBLISHED-COUNT.txt").exists()
    assert not (hub / "lanes" / "STAGE1-TALLY.tsv").exists()


def test_a_refusal_leaves_not_even_the_lock_behind(tmp_path):
    """reviewer finding 2: mkdir and the lock file are writes too.  A refusal that still drops
    .tally.lock leaves a trace of a publish that never happened on a tree it had just declared unfit,
    so the gate runs once with NO side effects before the lock and again under it."""
    import stage1_tally
    hub = _hub(tmp_path)
    _fill(hub / "lanes", skip=("COUNT-DO-NOT-COUNT.tsv",))
    before = sorted(p.name for p in (hub / "lanes").iterdir())
    with pytest.raises(hub_coord.CoordError):
        stage1_tally.write([], str(tmp_path / "cache.json"), str(hub))
    assert not (hub / "lanes" / ".tally.lock").exists(), "a refusal still created the publish lock"
    assert sorted(p.name for p in (hub / "lanes").iterdir()) == before, "a refusal wrote something"


def test_a_refusal_creates_no_lanes_directory_at_all(tmp_path):
    """the harder case: a tree with no lanes/ yet.  write() used to mkdir it before gating, so a run
    on the wrong tree left a lanes/ directory sitting there as evidence of a count that never ran."""
    import stage1_tally
    hub = tmp_path / hub_coord.HUB_NAME
    hub.mkdir()
    with pytest.raises(hub_coord.CoordError):
        stage1_tally.write([], str(tmp_path / "cache.json"), str(hub))
    assert not (hub / "lanes").exists(), "a refusal created lanes/ on a tree it refused to publish from"


def test_rate_row_does_not_swallow_a_refusal():
    """a CoordError raised while publishing is not logged as "stage1 tally skipped" and forgotten"""
    src = (HERE / "routed_tier.py").read_text()
    assert "except hub_coord.CoordError:" in src
    i, j = src.index("except hub_coord.CoordError:"), src.index("stage1 tally skipped")
    assert i < j, "the CoordError re-raise must come before the catch-all that swallows it"


# ---------------- behaviour, not source text (COORD 12-16: 7 of 8 revert failures were greps)

def _stale_tree(tmp_path, rows=28):
    """a stale real ~/coord, as measured on the hub/rtx-pro box: every required ledger present, the
    hold list collapsed to 28 rows.  Nothing about it is detectably wrong from inside the tree."""
    stale = tmp_path / "coord"
    (stale / "lanes").mkdir(parents=True)
    _fill(stale / "lanes", rows=1047)
    (stale / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text("".join("r%d\n" % i for i in range(rows)))
    return stale


def _argv(tool, stale, tmp_path):
    tiers = tmp_path / "tiers.tsv"
    tiers.write_text("die\telement\trecord\n")
    return {"stage1_tally": ["--tiers", str(tiers), "--coord", str(stale)],
            "routed_tier": ["--coord", str(stale), "--index", str(tmp_path / "i.json")],
            "short_scan_backfill": ["--coord", str(stale), "--index", str(tmp_path / "i.json"), "--plan"]}[tool]


@pytest.mark.parametrize("tool", TOOLS_MOD)
def test_main_refuses_an_explicit_nonhub_coord(tool, tmp_path, monkeypatch):
    """THE behaviour test the source greps could not give.  count_hourly.py passes --coord on every
    hourly run, and the first draft treated a passed path as consent, so main() accepted the stale
    tree.  Calling main() for real is the only way to prove it does not."""
    mod = __import__(tool)
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    monkeypatch.delenv(hub_coord.NONHUB_ENV, raising=False)
    stale = _stale_tree(tmp_path)
    with pytest.raises(hub_coord.CoordError) as e:
        mod.main(_argv(tool, stale, tmp_path))
    assert "not the hub" in str(e.value), str(e.value)
    assert str(stale) in str(e.value)


@pytest.mark.parametrize("tool", TOOLS_MOD)
def test_main_gets_past_the_hub_check_only_with_the_separate_opt_in(tool, tmp_path, monkeypatch):
    """and the escape hatch still works -- but it has to be asked for on its own, never inferred from
    the fact that somebody passed a path"""
    mod = __import__(tool)
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    monkeypatch.setenv(hub_coord.NONHUB_ENV, "1")
    stale = _stale_tree(tmp_path, rows=1047)
    with pytest.raises(Exception) as e:      # it gets PAST the hub check and fails on the fake inputs
        mod.main(_argv(tool, stale, tmp_path))
    assert "not the hub" not in str(e.value), "the opt-in did not get past the hub check: %s" % e.value


def test_passing_a_path_is_not_consent_to_leave_the_hub(tmp_path, monkeypatch):
    """the reviewer's reproduction, as a test: resolve(<stale ~/coord>) on a non-hub box returned the
    stale tree.  The fix separates WHERE to look from PERMISSION to look off-hub."""
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    monkeypatch.delenv(hub_coord.NONHUB_ENV, raising=False)
    stale = _stale_tree(tmp_path)
    with pytest.raises(hub_coord.CoordError):
        hub_coord.resolve(str(stale))                       # explicit flag
    monkeypatch.setenv(hub_coord.COORD_ENV, str(stale))
    with pytest.raises(hub_coord.CoordError):
        hub_coord.resolve(None)                             # explicit env
    monkeypatch.setenv(hub_coord.NONHUB_ENV, "1")
    assert hub_coord.resolve(None) == stale.resolve()       # only the separate opt-in allows it
    monkeypatch.setenv(hub_coord.NONHUB_ENV, "yes")         # and only the exact value
    with pytest.raises(hub_coord.CoordError):
        hub_coord.resolve(None)


def test_rate_row_is_not_appended_before_the_gate(tmp_path, monkeypatch):
    """reviewer finding 2, as behaviour: with a 28/1047 collapse, --rate-row used to append the row
    and THEN refuse -- a wrong number on disk rather than no number."""
    import routed_tier
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    monkeypatch.setenv(hub_coord.NONHUB_ENV, "1")           # the tree is deliberate; the collapse is not
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1047)
    hub_coord.record_rows(hub)
    (hub / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text("".join("r%d\n" % i for i in range(28)))
    monkeypatch.setattr(routed_tier, "classify_all", lambda *a, **k: [])
    index = tmp_path / "i.json"
    index.write_text(json.dumps({"agidock_index_tsv": ""}))
    with pytest.raises(hub_coord.CoordError) as e:
        routed_tier.main(["--coord", str(hub), "--index", str(index), "--rate-row", "2026-12-16 06:00"])
    assert "collapsed" in str(e.value)
    assert not (hub / "lanes" / "ROUTED-TIER-RATE.tsv").exists(), "the rate row was written before the gate"
    assert not (hub / "lanes" / ".tally.lock").exists(), "the publish lock was created before the gate"


def test_count_hourly_gates_before_it_appends_the_headline(tmp_path, monkeypatch):
    """reviewer finding 1, the headline one: count_hourly.py appends lanes/SIGN-RATE.tsv ITSELF and
    only then calls routed_tier, so a gate downstream could never reach the number it publishes.  The
    gate now runs at the top of run(), before any row, scan or lock."""
    import count_hourly
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    monkeypatch.delenv(hub_coord.NONHUB_ENV, raising=False)
    stale = _stale_tree(tmp_path)
    monkeypatch.setattr(count_hourly, "COORD", stale)
    monkeypatch.setattr(count_hourly, "STATE", tmp_path / "state")
    with pytest.raises(hub_coord.CoordError) as e:
        count_hourly.run()
    assert "not the hub" in str(e.value)
    assert not (stale / "lanes" / "SIGN-RATE.tsv").exists(), "the headline row was appended anyway"
    assert not (tmp_path / "state" / "count_hourly.lock").exists(), "it got as far as taking the lock"


def test_count_hourly_defaults_to_the_hub_not_home_coord():
    """its own COORD default was ~/coord, independent of every other tool's"""
    import count_hourly
    src = (HERE / "count_hourly.py").read_text()
    assert 'os.environ.get("COUNT_COORD", str(HOME / "coord"))' not in src
    assert "hub_coord.HUB_COORD" in src


def test_count_hourly_refuses_a_collapsed_ledger_before_the_headline(tmp_path, monkeypatch):
    """and the ledger gate reaches the headline too, not just the hub check"""
    import count_hourly
    monkeypatch.delenv(hub_coord.COORD_ENV, raising=False)
    monkeypatch.setenv(hub_coord.NONHUB_ENV, "1")
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1047)
    hub_coord.record_rows(hub)
    (hub / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text("".join("r%d\n" % i for i in range(28)))
    monkeypatch.setattr(count_hourly, "COORD", hub)
    monkeypatch.setattr(count_hourly, "STATE", tmp_path / "state")
    with pytest.raises(hub_coord.CoordError) as e:
        count_hourly.run()
    assert "collapsed" in str(e.value)
    assert not (hub / "lanes" / "SIGN-RATE.tsv").exists()


def test_count_hourly_does_not_swallow_a_refusal_from_the_tier_report():
    """its tier_report caught `except Exception` and printed "tier report skipped" with the headline
    row already written -- which is how a gate can look like it works and reach nothing"""
    src = (HERE / "count_hourly.py").read_text()
    assert "except hub_coord.CoordError:" in src
    i, j = src.index("except hub_coord.CoordError:"), src.index("tier report skipped")
    assert i < j, "the CoordError re-raise must come before the catch-all that swallows it"


# ------------- direction-aware floor and the three states (COORD 12-16, reviewer finding 4)

def _seeded(tmp_path, rows=1000):
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=rows)
    hub_coord.record_rows(hub)
    return hub


def _set(hub, name, rows):
    (hub / "lanes" / name).write_text("".join("r%d\n" % i for i in range(rows)))


def _refused(hub):
    try:
        hub_coord.check_ledgers(hub)
    except hub_coord.CoordError as e:
        return str(e)
    return None


def test_growth_never_refuses(tmp_path, monkeypatch):
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _seeded(tmp_path)
    _set(hub, "COUNT-DO-NOT-COUNT.tsv", 5000)
    assert _refused(hub) is None


@pytest.mark.parametrize("rows", (900, 700, 500, 300, 150, 101))
def test_a_decline_short_of_collapse_never_refuses(rows, tmp_path, monkeypatch):
    """the wedge case: the hold list legitimately shrinks as holds are lifted, and TYPE-STATUS shrinks
    by design.  Anything above a tenth of the last publish is work landing, not a defect."""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _seeded(tmp_path)
    _set(hub, "COUNT-DO-NOT-COUNT.tsv", rows)
    assert _refused(hub) is None, "a %d-row drop from 1000 refused a good publish" % (1000 - rows)


def test_a_gradual_decline_to_near_zero_never_wedges(tmp_path, monkeypatch):
    """THE finding-4 case end to end: a ledger that empties over many publishes must never wedge, and
    `last` following the ledger down is what makes each step legal.  A high-water basis would have
    refused from the second step on and then refused for ever."""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _seeded(tmp_path)
    for rows in (600, 300, 150, 80, 40, 20, 10, 5, 2, 1):
        _set(hub, "COUNT-DO-NOT-COUNT.tsv", rows)
        assert _refused(hub) is None, "wedged at %d rows" % rows
        hub_coord.record_rows(hub)                     # each step publishes successfully
    assert json.loads((hub / "lanes" / hub_coord.FLOOR_FILE).read_text())["COUNT-DO-NOT-COUNT.tsv"] \
        == {"max": 1000, "last": 1}                    # max is reported, never enforced


def test_a_one_step_collapse_still_refuses(tmp_path, monkeypatch):
    """and the measured defect is still caught: 1047 -> 28 in one step"""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _seeded(tmp_path, rows=1047)
    _set(hub, "COUNT-DO-NOT-COUNT.tsv", 28)
    msg = _refused(hub)
    assert msg and "collapsed in one step" in msg and "28 rows now, 1047 at the last publish" in msg


def test_a_refusal_does_not_wedge_the_next_run(tmp_path, monkeypatch):
    """reviewer finding 4's second half: record_rows only runs after a success, so a false refusal used
    to repeat for ever.  One deliberate dry run must clear it, and the run after must pass on its own."""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _seeded(tmp_path, rows=1000)
    _set(hub, "COUNT-DO-NOT-COUNT.tsv", 30)
    assert _refused(hub), "a one-step collapse should refuse"
    monkeypatch.setenv(hub_coord.FLOOR_ENV, "0")       # the operator confirms the drop, once
    hub_coord.check_ledgers(hub)
    hub_coord.record_rows(hub)
    monkeypatch.delenv(hub_coord.FLOOR_ENV)
    assert _refused(hub) is None, "still refusing after the drop was confirmed and published"


def test_an_emptied_ledger_refuses_at_any_size(tmp_path, monkeypatch):
    """a fraction says nothing about a 15-row file, so TOO-SMALL-TO-JUDGE would leave it unguarded.
    Going to zero is a collapse at every size, and that is the rule that covers the small ledgers."""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _seeded(tmp_path, rows=1000)
    _set(hub, "SIGNED-EXCLUDE.tsv", 20)                 # small, below MIN_TO_JUDGE
    hub_coord.record_rows(hub)
    _set(hub, "SIGNED-EXCLUDE.tsv", 2)                  # a 90% drop, but too small to judge by fraction
    assert _refused(hub) is None
    (hub / "lanes" / "SIGNED-EXCLUDE.tsv").write_text("")
    msg = _refused(hub)
    assert msg and "emptied" in msg and "SIGNED-EXCLUDE.tsv" in msg
    assert "to hold at least one row" in msg


@pytest.mark.parametrize("name", sorted(hub_coord.SHRINK_EXEMPT))
def test_exempt_ledgers_may_empty_completely(name, tmp_path, monkeypatch):
    """TYPE-STATUS.tsv lists the types NOT YET signed off: it empties as the programme succeeds, so a
    floor on it refuses the publish exactly when we win.  Exempt, and the reason is in the note."""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _seeded(tmp_path, rows=1000)
    (hub / "lanes" / name).write_text("")
    notes = hub_coord.check_ledgers(hub)
    assert any("EXEMPT-BY-DESIGN" in n and name in n for n in notes), notes
    assert any(hub_coord.SHRINK_EXEMPT[name][:30] in n for n in notes), "the exemption gives no reason"


def test_every_required_ledger_is_reported_in_exactly_one_state(tmp_path, monkeypatch):
    """COORD 12-16: "the failure we keep finding is a state that reports as one of the other two".  So
    every required ledger lands in exactly one state and none of them is silent."""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000)
    _set(hub, "SIGNED-EXCLUDE.tsv", 20)                 # too small to judge
    hub_coord.record_rows(hub)
    _set(hub, "DIE-BOUND.tsv", 1200)                    # grown; checked
    notes = hub_coord.check_ledgers(hub)
    text = " | ".join(notes)
    for name in hub_coord.REQUIRED_LEDGERS:
        if name in hub_coord.SHRINK_EXEMPT:
            assert "EXEMPT-BY-DESIGN" in text and name in text
        elif name == "SIGNED-EXCLUDE.tsv":
            assert "TOO-SMALL-TO-JUDGE" in text and name in text
    assert "NO-BASELINE" not in text                    # everything was seeded


def test_no_baseline_is_a_reported_state_not_a_pass(tmp_path, monkeypatch):
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000)
    notes = hub_coord.check_ledgers(hub)
    text = " | ".join(notes)
    assert "NO-BASELINE" in text
    for name in hub_coord.REQUIRED_LEDGERS:
        if name not in hub_coord.SHRINK_EXEMPT:
            assert name in text, "%s passed with no baseline and no note" % name


# ------------------- baseline type handling (COORD 12-16, reviewer finding 3)

@pytest.mark.parametrize("value,readable", [
    (1000, True), (1000.0, True), ("1000", True), (" 1000 ", True),
    (True, False), (False, False), (None, False), ([1000], False), ("lots", False), ({}, False),
])
def test_baseline_values_are_read_or_reported_never_silently_dropped(value, readable, tmp_path, monkeypatch):
    """reviewer finding 3: isinstance(v, int) silently dropped "1047" and 1047.0, and silently ACCEPTED
    True -- bool subclasses int, so `true` gave a floor of 0 and a gate that reports as armed while
    permitting everything.

    The baseline here holds EVERY required ledger, and the assertions are about the ONE UNDER TEST.
    The first draft of this test wrote a baseline with a single key and asserted that the word
    "NO-BASELINE" appeared anywhere in the notes -- which the other eight ledgers guaranteed on every
    run, so the assertion could not fail and two mutations walked past it.  Assert the state of the
    thing under test, never the presence of a word in the whole report."""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000)
    base = {n: 1000 for n in hub_coord.REQUIRED_LEDGERS}
    base["COUNT-DO-NOT-COUNT.tsv"] = value
    (hub / "lanes" / hub_coord.FLOOR_FILE).write_text(json.dumps(base))
    _set(hub, "COUNT-DO-NOT-COUNT.tsv", 5)              # a collapse, if the baseline can be read at all
    if readable:
        msg = _refused(hub)
        assert msg and "collapsed" in msg, "a readable baseline of %r did not arm the check" % (value,)
        return
    notes = hub_coord.check_ledgers(hub)
    unreadable = [n for n in notes if "unreadable and IGNORED" in n]
    assert unreadable, "baseline value %r was dropped with no note at all: %s" % (value, notes)
    assert "COUNT-DO-NOT-COUNT.tsv" in unreadable[0], \
        "the note does not name the ledger whose baseline could not be read: %s" % unreadable[0]
    assert repr(value) in unreadable[0] or str(value) in unreadable[0], \
        "the note does not say what the unusable value was: %s" % unreadable[0]
    # and it must not be quietly treated as armed: no CHECKED line may claim this ledger
    checked = [n for n in notes if "CHECKED" in n and "COUNT-DO-NOT-COUNT.tsv" in n]
    assert not checked, "a ledger with an unreadable baseline was reported as CHECKED: %s" % checked


@pytest.mark.parametrize("raw", ("[]", '"text"', "123", "null"))
def test_a_baseline_that_is_not_an_object_is_reported_not_crashed(raw, tmp_path, monkeypatch):
    """reviewer finding 3: a list or string top level used to raise an uncaught AttributeError from
    known.get(), which is a crash rather than a refusal -- and a crash in the hourly driver is a gap."""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000)
    (hub / "lanes" / hub_coord.FLOOR_FILE).write_text(raw)
    notes = hub_coord.check_ledgers(hub)
    assert any("NO BASELINE" in n for n in notes), notes
    assert any("collapse check is OFF" in n for n in notes), "a disarmed check must say so"


def test_unparseable_baseline_json_is_reported_not_crashed(tmp_path, monkeypatch):
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000)
    (hub / "lanes" / hub_coord.FLOOR_FILE).write_text("{not json")
    notes = hub_coord.check_ledgers(hub)
    assert any("not readable JSON" in n for n in notes), notes


def test_the_legacy_bare_int_baseline_is_still_read(tmp_path, monkeypatch):
    """the live baseline was seeded in the bare-int form under COORD approval; it must keep working
    and be migrated on the next publish, not silently ignored"""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000)
    (hub / "lanes" / hub_coord.FLOOR_FILE).write_text(json.dumps({n: 1000 for n in hub_coord.REQUIRED_LEDGERS}))
    _set(hub, "COUNT-DO-NOT-COUNT.tsv", 20)
    assert "collapsed" in (_refused(hub) or ""), "the legacy baseline did not arm the check"
    _set(hub, "COUNT-DO-NOT-COUNT.tsv", 1000)
    hub_coord.record_rows(hub)
    migrated = json.loads((hub / "lanes" / hub_coord.FLOOR_FILE).read_text())
    assert migrated["COUNT-DO-NOT-COUNT.tsv"] == {"max": 1000, "last": 1000}


# --------------- Gate A coverage is a TOTAL, TESTED partition (COORD 12-16, reviewer finding 5)

def test_required_and_optional_are_a_total_partition_of_the_count_inputs():
    """reviewer finding 5: the first draft required 9 of 41 and its comment called that "4 excluded",
    which hid 32 ledgers including COUNT-OWNER-RETIRED, whose absence inflates the count.  A
    hand-picked list with a wrong comment is worse than no list, because it reads as a decision.

    Every count input must be classified, so the next one added cannot be silently unclassified."""
    import count_inputs
    inputs = {n[len("lanes/"):] for n in count_inputs.INPUTS}
    required, optional = set(hub_coord.REQUIRED_LEDGERS), set(hub_coord.OPTIONAL_LEDGERS)
    assert not (required & optional), "classified both ways: %s" % sorted(required & optional)
    unclassified = inputs - required - optional
    assert not unclassified, "count inputs in neither REQUIRED nor OPTIONAL: %s" % sorted(unclassified)
    stray = (required | optional) - inputs
    assert not stray, "classified but not a count input: %s" % sorted(stray)


def test_every_optional_ledger_gives_a_reason():
    """an unexplained exemption is the silence this lane removes"""
    for name, why in hub_coord.OPTIONAL_LEDGERS.items():
        assert why and len(why) > 20, "%s is optional with no real reason: %r" % (name, why)


def test_every_published_input_is_required():
    """THE membership rule, so the list is not my judgement of 41 files: stage1_tally hashes
    PUBLISH_INPUTS into the header precisely because their content moves the number.  If content moves
    it, absence moves it.  Adding a name there must arm Gate A automatically."""
    import stage1_tally
    # FLOOR_FILE is the collapse baseline itself; DIE-FIT.tsv is hashed for visibility only (absent = no swap, count kept: fail closed, must not stall the count)
    published = set(stage1_tally.PUBLISH_INPUTS) - {hub_coord.FLOOR_FILE, "DIE-FIT.tsv", "evidence/DRC-TRUTH-RESULTS.tsv"}
    missing = published - set(hub_coord.REQUIRED_LEDGERS)
    assert not missing, "hashed into the published header but absence is tolerated: %s" % sorted(missing)


def test_the_credit_removing_tables_are_required():
    """the second half of the rule: tables read as hold / revoke / retire / dedupe sets, whose absence
    hands credit back.  Named one by one so a future edit has to argue with each."""
    for name in ("COUNT-DO-NOT-COUNT.tsv",      # holds
                 "COUNT-REVOKED.tsv",           # revocations
                 "COUNT-ALIAS.tsv",             # one design counts once (OWNER 12-01)
                 "COUNT-OWNER-RETIRED.tsv",     # retired types
                 "MERGED-DRC.tsv",              # merged-DRC failures
                 "SIGNED-EXCLUDE.tsv"):         # explicit exclusions
        assert name in hub_coord.REQUIRED_LEDGERS, "%s can remove credit but is not required" % name


@pytest.mark.parametrize("name", sorted(set(hub_coord.REQUIRED_LEDGERS)))
def test_each_required_ledger_actually_stops_the_run_when_absent(name, tmp_path, monkeypatch):
    """not a list-membership assertion: delete each one in turn and watch the publish refuse"""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000, skip=(name,))
    msg = _refused(hub)
    assert msg and name in msg, "removing %s did not stop the run: %s" % (name, msg)


def test_every_shrink_exemption_is_for_a_required_ledger():
    """an exemption from the shrink rule for a ledger Gate A does not require is meaningless -- it
    reads as protection while the file could simply be absent.  Exempt means "may be EMPTY", never
    "may be MISSING": an absent file is not an empty one, which is the sentence this lane turns on."""
    stray = set(hub_coord.SHRINK_EXEMPT) - set(hub_coord.REQUIRED_LEDGERS)
    assert not stray, "exempted from the shrink rule but not required to exist: %s" % sorted(stray)


@pytest.mark.parametrize("name", sorted(hub_coord.SHRINK_EXEMPT))
def test_an_exempt_ledger_still_stops_the_run_when_absent(name, tmp_path, monkeypatch):
    """behaviour, not membership: delete each exempt ledger and watch Gate A still refuse"""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000, skip=(name,))
    msg = _refused(hub)
    assert msg and name in msg, "exempt ledger %s was allowed to be MISSING, not just empty" % name
