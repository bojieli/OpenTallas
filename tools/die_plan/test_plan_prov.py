"""plan_prov (PLAN-PROV 12-16): the plan note carries the input plan's sha256, the tool's git sha and argv, it keeps at
least three generations of that history, and -- COORD-RULE-VACUOUS-CHECK-1216 -- it FAILS rather than emitting a note
that silently lacks the input hash when the input plan is missing, zero bytes or unreadable.

"A check that cannot distinguish 'nothing to check' from 'the thing is missing' is a failing check."  The vacuous cases
below therefore assert PlanProvenanceError, not a benign default; the git-sha fallback is the one legitimate soft case
and is asserted to leave the EXPLICIT marker "@unknown" in the note rather than to omit the field.
"""
import hashlib
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1]))
import plan_prov as PROV  # noqa: E402

PRIOR = "S81 72-frame MU release die, plan v3 (PLAN-S81v3 10-23; v2 base)"
BODY = b'{"schema": "opentallas.die_plan.v1", "die": {"name": "s81"}}'
SHA = hashlib.sha256(BODY).hexdigest()


@pytest.fixture
def plan(tmp_path):
    p = tmp_path / "plan_s81_formG2g_nonsvc_1203.json"
    p.write_bytes(BODY)
    return p


def argv_of(plan, *flags):
    return [str(plan), str(plan.parent / "out.json"), str(plan.parent / "led.json"), *flags]


def no_git(monkeypatch):
    """The normal case on this fleet: the tool runs from an unversioned scratch copy."""
    monkeypatch.setattr(PROV, "_git", lambda *a, **k: None)


# ---------------------------------------------------------------- prefix format

def test_prefix_carries_input_sha_tool_sha_and_argv(plan, monkeypatch):
    no_git(monkeypatch)
    raw = {"note": PRIOR}
    n = PROV.stamp(raw, "S81-LEAF-PLAN", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan, "--grow-gaps"))
    assert n == raw["note"]                                     # stamp writes what it returns
    head, _, tail = n.partition(" <- ")
    assert head == ("S81-LEAF-PLAN ft_hop_fix@unknown in=%s argv=[.../plan_s81_formG2g_nonsvc_1203.json "
                    ".../out.json .../led.json --grow-gaps]" % SHA[:12])
    assert tail == PRIOR                                        # prior note kept verbatim behind the arrow
    assert SHA[:12] in head and len(SHA[:12]) == 12


def test_the_geometry_changing_flag_is_recorded(plan, monkeypatch):
    """--grow-gaps moves a die side, so it is the argument that most needs to survive into the note."""
    no_git(monkeypatch)
    with_flag = PROV.note("T", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan, "--grow-gaps"))
    without = PROV.note("T", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan))
    assert "--grow-gaps" in with_flag and "--grow-gaps" not in without


def test_absent_argv_falls_back_to_sys_argv(plan, monkeypatch):
    no_git(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["ft_nudge.py", str(plan), "--snap-only"])
    assert "--snap-only" in PROV.note("T", str(HERE / "ft_nudge.py"), plan)


def test_empty_prior_note_leaves_a_bare_arrow(plan, monkeypatch):
    no_git(monkeypatch)
    assert PROV.stamp({}, "T", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan)).endswith(" <- ")


# ---------------------------------------------------------------- truncation / eviction

def test_three_generations_survive_repeated_application(plan, monkeypatch):
    no_git(monkeypatch)
    raw = {"note": PRIOR}
    for tag, tool in (("S81-LEAF-PLAN", "ft_hop_fix.py"), ("FT-CHANNEL-ROUTE-1", "ft_channel_route.py"),
                      ("S81-LEAF-PLAN", "ft_hop_fix.py")):
        PROV.stamp(raw, tag, str(HERE / tool), plan, argv_of(plan, "--grow-gaps", "--passes", "3"))
    assert raw["note"].count(" <- ") == 3                       # three stamps, each with its own arrow
    assert raw["note"].endswith(PRIOR)                          # and the original plan's own note still there
    assert "ft_channel_route@" in raw["note"]


def test_the_budget_covers_three_worst_case_prefixes_and_the_old_200_covered_none(plan, monkeypatch):
    """Why KEEP is what it is.  Worst case per generation: a full-width tag and tool name, a dirty 12-hex sha, the
    input sha, the group (b) aggregate block, a full-width argv and the arrow -- which alone overruns the old 200."""
    no_git(monkeypatch)
    # argv and fields each render at most their cap plus their own "+<n>more" marker.
    widest_argv = PROV.ARGV_MAX + len("+9999999more")
    widest_fields = PROV.FIELDS_MAX + len("+9999999more")
    worst = len("%s %s@%s+dirty in=%s %s argv=[%s] <- " % (
        "T" * PROV.TAG_MAX, "t" * PROV.TOOL_MAX, "0" * 12, "0" * 12, "f" * widest_fields, "a" * widest_argv))
    assert len(PROV.render_argv(["z" * 10_000_000])) <= widest_argv
    assert len(PROV.render_fields(n="9" * 10_000, fields={"k": "v" * 10_000})) <= widest_fields
    assert worst > 200                                          # one generation did not fit the old budget
    assert PROV.WORST_CASE >= worst                             # the module's declared bound covers this arithmetic
    assert PROV.KEEP >= 3 * PROV.WORST_CASE                     # the invariant the module declares
    assert PROV.KEEP >= 3 * worst                               # and it holds against this independent arithmetic
    assert 3 * worst > 1000                                     # so the pre-group-(b) budget of 1000 is now too small


def test_a_maximal_real_note_fits_inside_one_worst_case_generation(plan, monkeypatch):
    """The derived WORST_CASE is not merely arithmetic: a real note built at full width must fit inside it."""
    no_git(monkeypatch)
    real = PROV.note("T" * PROV.TAG_MAX, str(HERE / "ft_hop_fix.py"), plan,
                     ["/very/long/scratch/path/" + "p" * 80 + "/plan.json"] * 12,
                     n=99999, fields={"slots": 9999, "limit_um": 400.0, "added_cycles": 0}).partition(" <- ")[0]
    assert len(real) <= PROV.WORST_CASE, (len(real), PROV.WORST_CASE)


# ------------------------------------------- group (b): fixed tag + runtime aggregate (n= and extra k=v fields)

def test_group_a_note_is_byte_identical_when_no_aggregate_is_reported(plan, monkeypatch):
    """The ten group (a) tools pass no n=/fields, so adding the block must not change a single byte of their notes."""
    no_git(monkeypatch)
    args = ("S81-LEAF-PLAN", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan, "--grow-gaps"))
    assert PROV.note(*args, prior=PRIOR) == (
        "S81-LEAF-PLAN ft_hop_fix@unknown in=%s argv=[.../plan_s81_formG2g_nonsvc_1203.json .../out.json "
        ".../led.json --grow-gaps] <- %s" % (SHA[:12], PRIOR))
    assert " n=" not in PROV.note(*args)


def test_primary_count_and_extra_fields_land_between_the_input_sha_and_argv(plan, monkeypatch):
    no_git(monkeypatch)
    head = PROV.note("DIE-QC-97 S1", str(HERE / "qc_s1_reach.py"), plan, argv_of(plan),
                     n=12, fields=dict(slots=3, limit_um=400.0, added_cycles=0)).partition(" <- ")[0]
    assert head.startswith("DIE-QC-97 S1 qc_s1_reach@unknown in=%s n=12 slots=3 limit_um=400.0 added_cycles=0 argv=["
                           % SHA[:12])


def test_a_zero_count_is_recorded_not_omitted(plan, monkeypatch):
    """n=0 is a real measurement ("this tool changed nothing"); omitting it is the vacuous-check failure."""
    no_git(monkeypatch)
    assert " n=0 " in PROV.note("T", str(HERE / "qc_s1_reach.py"), plan, argv_of(plan), n=0)


def test_every_token_after_the_tool_is_a_parseable_key_value_pair(plan, monkeypatch):
    """One parse shape across group (a) and (b): everything after "<TAG> <tool>@<sha>" is k=v, argv included."""
    no_git(monkeypatch)
    for kw in ({}, {"n": 7}, {"n": 7, "fields": dict(buses=2, types=3)}):
        head = PROV.note("DIE-HBM-90-ISTA", str(HERE / "drop_dead_istations.py"), plan, argv_of(plan),
                         **kw).partition(" <- ")[0]
        rest = head.split("@", 1)[1].split(" ", 1)[1]            # drop "<TAG> <tool>@<sha>"
        toks = rest.split(" argv=[")[0].split()
        assert toks and all("=" in t for t in toks), (kw, toks)


def test_a_field_value_containing_whitespace_cannot_break_the_token_shape(plan, monkeypatch):
    no_git(monkeypatch)
    head = PROV.note("T", str(HERE / "qc_s1_reach.py"), plan, argv_of(plan),
                     fields={"why": "no legal site within both hops"}).partition(" <- ")[0]
    assert "why=no_legal_site_within_both_hops" in head
    # the collapsed value stays ONE token, so the k=v block is still exactly "in=<sha>" + "why=<value>"
    assert [t for t in head.split(" argv=[")[0].split() if "=" in t] == [
        "in=%s" % SHA[:12], "why=no_legal_site_within_both_hops"]


def test_an_empty_field_value_is_an_explicit_placeholder_not_a_dangling_key(plan, monkeypatch):
    no_git(monkeypatch)
    assert "why=_" in PROV.note("T", str(HERE / "qc_s1_reach.py"), plan, argv_of(plan), fields={"why": "   "})


def test_long_field_block_is_truncated_visibly_and_says_how_much_was_cut(plan):
    full = PROV.render_fields(n=1, fields={"k%d" % i: "v" * 20 for i in range(20)}, limit=10_000)
    s = PROV.render_fields(n=1, fields={"k%d" % i: "v" * 20 for i in range(20)})
    assert s == full[:PROV.FIELDS_MAX] + "+%dmore" % (len(full) - PROV.FIELDS_MAX)   # exact, and states the cut
    assert len(s) <= PROV.FIELDS_MAX + PROV.MARKER_MAX


def test_fields_keep_their_given_order(plan, monkeypatch):
    no_git(monkeypatch)
    head = PROV.note("T", str(HERE / "qc_s1_reach.py"), plan, argv_of(plan),
                     n=1, fields=[("b", 2), ("a", 1)]).partition(" <- ")[0]
    assert head.index("n=1") < head.index("b=2") < head.index("a=1")


def test_history_is_evicted_at_the_budget_not_before(plan, monkeypatch):
    no_git(monkeypatch)
    raw = {"note": "x" * (PROV.KEEP + 50)}
    tail = PROV.stamp(raw, "T", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan)).partition(" <- ")[2]
    assert tail == "x" * PROV.KEEP                              # truncated to exactly the budget, nothing more


def test_keep_is_honoured_when_passed_explicitly(plan, monkeypatch):
    no_git(monkeypatch)
    n = PROV.stamp({"note": "y" * 500}, "T", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan), keep=10)
    assert n.partition(" <- ")[2] == "y" * 10


# ---------------------------------------------------------------- missing git sha (the legitimate fallback)

def test_missing_git_sha_is_an_explicit_marker_not_an_omitted_field(plan, monkeypatch):
    no_git(monkeypatch)
    n = PROV.note("T", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan))
    assert "ft_hop_fix@unknown " in n                            # the marker is PRESENT, not dropped
    assert PROV.UNKNOWN == "unknown"
    assert "@ " not in n and "@in=" not in n                     # never a hole where the sha should be


def test_untracked_tool_copy_reports_unknown_not_the_surrounding_repo_head(plan, monkeypatch):
    """A scratch copy dropped inside some other checkout answers rev-parse happily; HEAD describes nothing about it."""
    monkeypatch.setattr(PROV, "_git", lambda cwd, *a, **k: "0" * 40 if a[0] == "rev-parse" else "?? ft_hop_fix.py")
    assert PROV.tool_sha(str(HERE / "ft_hop_fix.py")) == PROV.UNKNOWN


def test_dirty_tool_file_keeps_its_sha_with_an_explicit_marker(plan, monkeypatch):
    monkeypatch.setattr(PROV, "_git", lambda cwd, *a, **k: "a" * 40 if a[0] == "rev-parse" else " M ft_hop_fix.py")
    assert PROV.tool_sha(str(HERE / "ft_hop_fix.py")) == "a" * 12 + "+dirty"


def test_clean_tracked_tool_file_reports_a_bare_12_hex_sha(plan, monkeypatch):
    monkeypatch.setattr(PROV, "_git", lambda cwd, *a, **k: "b" * 40 if a[0] == "rev-parse" else "")
    assert PROV.tool_sha(str(HERE / "ft_hop_fix.py")) == "b" * 12


def test_a_short_or_absent_rev_parse_answer_is_unknown(monkeypatch):
    monkeypatch.setattr(PROV, "_git", lambda cwd, *a, **k: "abc")
    assert PROV.tool_sha(str(HERE / "ft_hop_fix.py")) == PROV.UNKNOWN


def test_git_absent_from_the_image_does_not_raise(plan, monkeypatch):
    def boom(*a, **k):
        raise OSError("no git")
    monkeypatch.setattr(PROV.subprocess, "run", boom)
    assert PROV.tool_sha(str(HERE / "ft_hop_fix.py")) == PROV.UNKNOWN
    assert "@unknown " in PROV.note("T", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan))


# ---------------------------------------------------------------- argv bounding

def test_long_argv_is_truncated_visibly_and_says_how_much_was_cut(plan):
    s = PROV.render_argv(["--why", "z" * 400])
    assert len(s) <= PROV.ARGV_MAX + len("+9999more")
    assert s.endswith("more") and "+" in s
    cut = int(s.rpartition("+")[2][:-4])
    assert cut == len("--why " + "z" * 400) - PROV.ARGV_MAX     # the marker's count is the real number of chars cut


def test_short_argv_is_not_marked_as_truncated(plan):
    assert PROV.render_argv(["--passes", "3"]) == "--passes 3"


def test_scratch_paths_are_abbreviated_but_no_token_is_dropped_or_reordered(plan):
    s = PROV.render_argv(["/srv/opentallas-scratch2/claude/S81-INT-R3/formG/plan.json", "--grow-gaps", "--passes", "3"])
    assert s == ".../plan.json --grow-gaps --passes 3"
    assert s.split() == [".../plan.json", "--grow-gaps", "--passes", "3"]


def test_argv_bound_keeps_the_note_bounded_even_with_many_long_paths(plan, monkeypatch):
    no_git(monkeypatch)
    n = PROV.note("T", str(HERE / "ft_hop_fix.py"), plan, ["/a/b/c/" + "p" * 80 + ".json"] * 20)
    assert len(n) < 400


# ------------------------------------------- vacuous inputs: these MUST fail (COORD-RULE-VACUOUS-CHECK-1216)

def test_missing_input_plan_fails_closed(tmp_path):
    with pytest.raises(PROV.PlanProvenanceError):
        PROV.input_sha256(tmp_path / "does_not_exist.json")


def test_zero_byte_input_plan_fails_closed(tmp_path):
    p = tmp_path / "empty.json"
    p.write_bytes(b"")
    assert p.stat().st_size == 0                                 # the case really is the vacuous one
    with pytest.raises(PROV.PlanProvenanceError) as e:
        PROV.input_sha256(p)
    assert "zero bytes" in str(e.value)


def test_unreadable_input_plan_fails_closed(tmp_path):
    p = tmp_path / "locked.json"
    p.write_bytes(BODY)
    os.chmod(p, 0o000)
    try:
        # Assert the file really is unreadable rather than skipping: a test that cannot create the condition it
        # checks must fail loudly, not pass (this is the rule itself).  Running as root defeats the chmod.
        assert not os.access(p, os.R_OK), "chmod did not make the file unreadable (running as root?)"
        with pytest.raises(PROV.PlanProvenanceError):
            PROV.input_sha256(p)
    finally:
        os.chmod(p, 0o600)


def test_a_directory_in_place_of_the_input_plan_fails_closed(tmp_path):
    with pytest.raises(PROV.PlanProvenanceError):
        PROV.input_sha256(tmp_path)


def test_stamp_raises_and_leaves_the_note_untouched_when_the_input_cannot_be_hashed(tmp_path):
    raw = {"note": PRIOR}
    with pytest.raises(PROV.PlanProvenanceError):
        PROV.stamp(raw, "T", str(HERE / "ft_hop_fix.py"), tmp_path / "gone.json", [])
    assert raw["note"] == PRIOR                                  # no half-written, unreproducible note


def test_note_never_reports_a_placeholder_input_hash(plan, monkeypatch):
    """The defect this guards: a note that looks complete but carries no real input hash."""
    no_git(monkeypatch)
    n = PROV.note("T", str(HERE / "ft_hop_fix.py"), plan, argv_of(plan))
    assert "in=%s" % SHA[:12] in n
    assert "in=unknown" not in n and "in=" + "0" * 12 not in n
    assert "in=%s" % hashlib.sha256(b"").hexdigest()[:12] not in n   # not the sha256 of nothing


# ---------------------------------------------------------------- the hash itself

def test_input_sha256_matches_hashlib_and_reports_the_size_it_examined(plan):
    sha, size = PROV.input_sha256(plan)
    assert sha == SHA and size == len(BODY) and size > 0

def test_input_sha256_streams_across_chunk_boundaries(tmp_path, monkeypatch):
    """Plans run 100-300 MB and are never read whole; the chunk loop must still hash them exactly."""
    body = bytes(range(256)) * 500                               # 128,000 B
    p = tmp_path / "big.json"
    p.write_bytes(body)
    monkeypatch.setattr(PROV, "_CHUNK", 7)                       # force many partial reads
    sha, size = PROV.input_sha256(p)
    assert size == len(body) and sha == hashlib.sha256(body).hexdigest()


def test_the_real_chunk_size_is_big_enough_not_to_crawl_on_a_300_mb_plan():
    assert PROV._CHUNK >= 1 << 20
