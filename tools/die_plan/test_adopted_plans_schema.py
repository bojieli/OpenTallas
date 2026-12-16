"""TOOLS-CONVERGE-1116 (COORD): every die's adopted plan of record validates against THIS tree's schema (structure).
A key the die tree's private schema.py knew and main's did not made main reject plan B6gG3b ('plan invalid').

KV-BAND-CENSUS 12-16, COORD-RULE-VACUOUS-CHECK-1216: this gate used to read

    if not p.is_file():
        pytest.skip(f"{p} not on this host")

which made "nothing to check" and "the thing is missing" the same outcome.  All four adopted paths had gone stale --
naming files that exist on NO host -- and skipped on every host, forever, green.  The entries now carry the hosts the
plan is known to live on, so the gate can tell the two apart and FAIL on the second:

  * the record itself is validated on every host, for every entry, with no file needed (test_record_form);
  * a file present here must match its recorded sha256 as well as the schema (test_adopted_plan_is_valid_structure);
  * a file absent here while the entry names this host FAILS;
  * an entry with no hosts and no `lost` marker FAILS, because nothing can ever verify it anywhere;
  * the gate reports the size of what it examined and fails if no entry is verifiable on any host at all
    (test_gate_is_not_vacuous).

A host that legitimately holds none of the plans still skips the content checks -- that is the real case the old skip
existed for -- but it cannot skip the record checks, so such a run is never vacuous.
"""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import adopted_plans as AP  # noqa: E402
import schema  # noqa: E402

PLANS = AP.load()
REPO = HERE.parents[1]


def test_keys_every_adopted_plan_needs_are_in_the_schema():
    props = schema.SCHEMA["properties"]
    assert "relay_polylines" in props["partition_types"]["additionalProperties"]["properties"]
    for k in ("gutter_block_um", "gutter_block_min_span_um", "gutter_block_types"):
        assert k in props["budgets"]["properties"]
    assert "tap_offset" in props["clock"]["properties"]


def test_there_is_an_entry_per_die():
    assert PLANS, "adopted_plans.json names no die: a gate over an empty set is the vacuous check it exists to stop"


@pytest.mark.parametrize("die", sorted(PLANS))
def test_record_form(die):
    """Runs on every host, needs no plan file: a stale or malformed pointer fails here even where the plan is absent."""
    assert AP.check_record(die, PLANS[die]) == []


def test_gate_is_not_vacuous(request):
    """COORD-RULE-VACUOUS-CHECK-1216: report the size examined, and fail when nothing could ever be examined."""
    s = AP.summarise(PLANS)
    assert s["n_entries"] == len(PLANS)
    assert s["record_errors"] == {}, f"malformed entries: {s['record_errors']}"
    assert s["n_failed"] == 0, "entries whose plan is missing where the record says it should be: " + "; ".join(
        m for v, m in s["verdicts"].values() if v == AP.FAIL)
    live = s["n_entries"] - s["n_lost"]
    assert s["n_verifiable_somewhere"] == live, (
        f"{live - s['n_verifiable_somewhere']} of {live} live entries name no host, so no host can ever verify them "
        f"and they skip everywhere -- exactly how all four pointers went stale")
    # The two assertions above are both satisfied by an all-lost file: live would be 0, 0 == 0 passes, and the gate
    # would report success having examined nothing -- the very shape it exists to reject. Require a live entry.
    assert s["n_verifiable_somewhere"] >= 1, (
        f"all {s['n_entries']} entries are marked lost, so there is no plan of record left for any host to verify and "
        f"this gate would pass having examined nothing; a die whose plan is lost needs its plan of record re-established")
    line = (f"adopted_plans: {s['n_entries']} entries ({s['n_lost']} lost), {s['n_here']} readable on this host, "
            f"{s['n_skipped']} on other hosts, {s['n_verifiable_somewhere']} verifiable somewhere")
    # Report the size on a PASSING run too. A bare print is captured and swallowed on green, which is the same defect
    # as the sibling tool that "printed no count": the number exists but nobody sees it. The terminal reporter writes
    # outside capture, so the count is on screen without -s; print stays as the fallback under another runner.
    reporter = request.config.pluginmanager.getplugin("terminalreporter")
    if reporter is not None:
        reporter.write_line(line)
    else:
        print(line)


@pytest.mark.parametrize("die", sorted(PLANS))
def test_adopted_plan_is_valid_structure(die):
    """Where the plan is readable: it must match its recorded sha256 AND validate against this tree's schema."""
    entry = PLANS[die]
    verdict, msg = AP.check_presence(die, entry)
    if verdict == AP.FAIL:
        pytest.fail(msg)
    if verdict == AP.SKIP:
        pytest.skip(msg)
    p = Path(entry["path"])
    raw, sha = AP.read_plan(p)
    assert sha == entry["sha256"], (
        f"{die}: {p} is on this host but its content sha256 is {sha}, not the recorded {entry['sha256']} -- the plan of "
        f"record was changed in place, or the record was never updated")
    want = entry.get("canonical_sha256")
    if want:
        assert AP.canonical_sha(raw) == want, (
            f"{die}: canonical sha (sorted/compact json, type_overlay.plan_sha) is {AP.canonical_sha(raw)}, "
            f"not the recorded {want}")
    errs = schema.validate_structure(raw)
    assert errs == [], f"{die}: {len(errs)} schema errors, first: {errs[:3]}"


@pytest.mark.parametrize("die", sorted(PLANS))
def test_committed_copy_matches_the_record(die):
    """If an entry points at a committed .json/.json.gz, git verifies the pointer instead of a host's disk."""
    rel = PLANS[die].get("committed") if isinstance(PLANS[die], dict) else None
    if not rel:
        pytest.skip(f"{die}: no committed copy recorded (follow-up once the plan blobs land)")
    p = REPO / rel
    assert p.is_file(), f"{die}: committed {rel} is not in the tree"
    assert AP.file_sha(p) == PLANS[die]["sha256"], (
        f"{die}: committed {rel} does not hold the content the record names")


def test_json_is_sorted_and_parses_as_written():
    """The file is edited by hand as often as by tool; keep it diffable."""
    raw = json.loads((HERE / "adopted_plans.json").read_text())
    dies = [k for k in raw if not k.startswith("_")]
    assert dies == sorted(dies), f"die keys are not sorted: {dies}"
