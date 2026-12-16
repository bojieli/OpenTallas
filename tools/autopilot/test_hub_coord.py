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


def _hub(tmp_path, name=hub_coord.HUB_NAME):
    """a tree shaped like the live hub: <...>/hub-coord/lanes"""
    lanes = tmp_path / name / "lanes"
    lanes.mkdir(parents=True)
    return lanes.parent


def _fill(lanes, rows=3, skip=()):
    for n in hub_coord.REQUIRED_LEDGERS:
        if n not in skip:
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
    assert hub_coord.resolve(str(by_flag)) == by_flag.resolve()
    assert hub_coord.resolve(None) == by_env.resolve()


def test_unpassed_flag_does_not_beat_env(tmp_path, monkeypatch):
    """the trap: argparse default=None is what keeps an unpassed --coord from silently winning"""
    by_env = _hub(tmp_path, "envtree")
    monkeypatch.setenv(hub_coord.COORD_ENV, str(by_env))
    assert hub_coord.resolve(None) == by_env.resolve()        # None == "not passed"
    assert hub_coord.resolve("") == by_env.resolve()          # and so is empty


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
    assert gone in str(e.value) and "refusing to publish" in str(e.value)


def test_present_ledgers_with_no_record_report_rather_than_pass_silently(tmp_path, monkeypatch):
    """"nothing to compare" is said out loud; it is not the same as "nothing to check\""""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1047)
    notes = hub_coord.check_ledgers(hub)
    assert notes and "nothing to compare" in notes[0]


def test_collapsed_ledger_refuses(tmp_path, monkeypatch):
    """the measured case: 28 rows where 1047 was recorded must stop the run, not produce a number"""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    lanes = hub / "lanes"
    _fill(lanes, rows=1047)
    hub_coord.record_rows(hub)
    assert json.loads((lanes / hub_coord.FLOOR_FILE).read_text())["COUNT-DO-NOT-COUNT.tsv"] == 1047
    (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text("".join("r%d\n" % i for i in range(28)))
    with pytest.raises(hub_coord.CoordError) as e:
        hub_coord.check_ledgers(hub)
    assert "28 rows now, 1047 recorded" in str(e.value)


def test_small_drop_is_allowed(tmp_path, monkeypatch):
    """holds do get lifted in bulk: the floor guards collapse, not ordinary shrinkage"""
    monkeypatch.delenv(hub_coord.FLOOR_ENV, raising=False)
    hub = _hub(tmp_path)
    _fill(hub / "lanes", rows=1000)
    hub_coord.record_rows(hub)
    (hub / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text("".join("r%d\n" % i for i in range(900)))
    assert hub_coord.check_ledgers(hub) == []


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
    assert "SENTINEL_STRAY_UNIT" in (hub_coord.lanes(hub_coord.resolve(None)) / "COUNT-DO-NOT-COUNT.tsv").read_text()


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


def test_rate_row_does_not_swallow_a_refusal():
    """a CoordError raised while publishing is not logged as "stage1 tally skipped" and forgotten"""
    src = (HERE / "routed_tier.py").read_text()
    assert "except hub_coord.CoordError:" in src
    i, j = src.index("except hub_coord.CoordError:"), src.index("stage1 tally skipped")
    assert i < j, "the CoordError re-raise must come before the catch-all that swallows it"
