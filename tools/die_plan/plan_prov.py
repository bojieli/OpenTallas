#!/usr/bin/env python3
"""PLAN-PROV 12-16 (COORD): reproducible provenance in the plan-level `note` of every plan-transforming tool.

Before this, a transformed plan recorded only a chain of tool names:

    "S81-LEAF-PLAN ft_hop_fix <- S81-LEAF-PLAN ft_hop_fix <- FT-CHANNEL-ROUTE-1 ft_channel_route <- S81 72-frame ..."

which names the tools but not their versions, not the input plan, and not the arguments, so the file cannot be
rebuilt from what it records (ft_hop_fix --grow-gaps moves a die side).  `stamp` writes instead:

    "S81-LEAF-PLAN ft_hop_fix@9f3a1c2b4d5e in=7180415f8a94 argv=[.../plan.json .../out.json --grow-gaps] <- <prior>"

carrying the TOOL'S GIT SHA, the INPUT PLAN'S SHA256 and ARGV.  It stays in `note` on purpose: schema.SCHEMA has
"additionalProperties": False at the plan root, so a new top-level key is refused as an unknown key (schema.py
documents that incident for gen_phys.keep_duplicate_modules, "schema refused both as unknown keys, so no plan could
set it (KV Row G)").  `note` is {"type": "string"} free text with no length or pattern rule, and nothing parses the
plan-level note, so extending its content needs no schema change.

COORD-RULE-VACUOUS-CHECK-1216 -- "a check that cannot distinguish 'nothing to check' from 'the thing is missing' is a
failing check" -- binds this helper: it NEVER emits a note that looks complete but silently lacks the input hash.  A
missing, unreadable or zero-byte input plan raises PlanProvenanceError.  The one legitimate soft case is the tool's
git sha, because these tools normally run from an unversioned scratch copy; that degrades to the EXPLICIT marker
"@unknown" (or "@<sha>+dirty" when the tool file differs from HEAD), never to an omitted field.
"""
import hashlib, os, subprocess, sys
from pathlib import Path

ARGV_MAX = 200          # chars of rendered argv; truncation is marked, never silent
FIELDS_MAX = 64         # chars of rendered "n=.. k=v" aggregate fields; truncation is marked, never silent
SHA_HEX = 12            # prefix width, matching the plan_*_por_<12hex>.json.gz artefact naming
TAG_MAX = 24            # longest tag in the tree is "FT-CHANNEL-ROUTE-1" (18); 24 is the bound used for the budget
TOOL_MAX = 24           # longest stem is "drop_dead_istations" (19); same
_CHUNK = 4 << 20        # 4 MiB: plans run 100-300 MB, so the input is streamed, never read whole to hash it
UNKNOWN = "unknown"     # explicit marker for "this tool is not running out of a git checkout"

# Width of a "+<n>more" truncation marker.  n is a character count bounded in practice by the OS argument limit
# (~2 MB), so 8 digits is a generous ceiling; it is a named constant because WORST_CASE below depends on it.
MARKER_MAX = len("+99999999more")

# Worst-case width of ONE generation's prefix, derived from the parts rather than guessed, so that raising ARGV_MAX
# or FIELDS_MAX cannot silently invalidate the history budget below.  test_plan_prov asserts KEEP >= 3 * WORST_CASE,
# checks this arithmetic against an independently computed bound, and builds a real maximal note that must fit
# inside one WORST_CASE, so neither number can drift from the format.
WORST_CASE = (TAG_MAX + 1 + TOOL_MAX + 1 + SHA_HEX + len("+dirty")       # "<TAG> <tool>@<sha12>+dirty"
              + len(" in=") + SHA_HEX                                    # " in=<sha12>"
              + 1 + FIELDS_MAX + MARKER_MAX                              # " n=<count> k=v ..." + its marker
              + len(" argv=[") + ARGV_MAX + MARKER_MAX + len("]")        # " argv=[...]"
              + len(" <- "))

# Shortest prefix that keeps a plan's note readable: >= 3 generations of history even when every generation is at
# full worst-case width, and 6+ at the ~150-240 chars these tools actually produce.  Group (b) added " n=<count>"
# and extra "k=v" aggregates, which widened WORST_CASE, so this was re-derived rather than inherited -- the previous
# 1000 no longer cleared 3 * WORST_CASE.  The original budget was 200, which held none of these prefixes.
KEEP = 3 * WORST_CASE


class PlanProvenanceError(RuntimeError):
    """The provenance could not be established, so no note may be written."""


def input_sha256(plan_path):
    """(hexdigest, size) of the plan the tool actually read, streamed in chunks.

    Fails closed per COORD-RULE-VACUOUS-CHECK-1216: missing, unreadable, a directory, or zero bytes all raise
    instead of yielding a note that omits the hash.  A zero-byte plan is never a legitimate input -- every caller
    has already json.loads()ed the same path -- so it is the "nothing to check" case the rule forbids passing.
    """
    p = Path(plan_path)
    h = hashlib.sha256()
    size = 0
    try:
        with p.open("rb") as fh:
            while True:
                chunk = fh.read(_CHUNK)
                if not chunk:
                    break
                h.update(chunk)
                size += len(chunk)
    except OSError as e:
        raise PlanProvenanceError("cannot hash input plan %s: %s" % (p, e)) from e
    if size == 0:
        raise PlanProvenanceError("input plan %s is zero bytes: refusing to record a provenance without an input "
                                  "hash (COORD-RULE-VACUOUS-CHECK-1216)" % p)
    return h.hexdigest(), size


def tool_sha(tool_file):
    """The git sha of the repo the tool is running out of, or the explicit marker UNKNOWN.

    Degrades to UNKNOWN -- never to an omitted field -- when the tool sits in an unversioned scratch copy, which is
    the normal case on this fleet.  `status --porcelain` on the tool file also catches the trap that makes a bare
    rev-parse lie: a scratch copy dropped inside some *other* checkout answers rev-parse happily, but reports the
    file as untracked ("?? ..."), and HEAD then describes nothing about this tool.  A tracked-but-modified file
    keeps its sha with an explicit "+dirty".
    """
    f = Path(tool_file).resolve()
    d = str(f.parent)
    sha = _git(d, "rev-parse", "HEAD")
    if not sha or len(sha) < SHA_HEX:
        return UNKNOWN
    st = _git(d, "status", "--porcelain", "--", str(f), allow_empty=True)
    if st is None:                       # the status call itself failed; do not claim clean or dirty
        return UNKNOWN
    if st.startswith("??"):              # untracked: HEAD says nothing about this file
        return UNKNOWN
    return sha[:SHA_HEX] + ("+dirty" if st else "")


def _git(cwd, *args, allow_empty=False):
    """Stripped stdout of `git -C cwd <args>`, or None when git is absent, fails, or (unless allow_empty) is silent."""
    try:
        r = subprocess.run(("git", "-C", cwd) + args, capture_output=True, text=True, timeout=30,
                           env=dict(os.environ, GIT_OPTIONAL_LOCKS="0"))
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode != 0:
        return None
    out = r.stdout.strip()
    return out if (out or allow_empty) else None


def render_argv(argv=None, limit=ARGV_MAX):
    """argv as one bounded string, with visible truncation.

    Path-like tokens keep only ".../<basename>".  The scratch paths are 100+ chars each and are exactly the part
    this PR exists because it is NOT durable, while the input is already pinned by its sha256; abbreviating them is
    what keeps the geometry-changing flags (--grow-gaps) inside the budget instead of truncated off the end.  No
    token is dropped or reordered, and the "..." marks each abbreviation.
    """
    if argv is None:
        argv = sys.argv[1:]
    s = " ".join("..." + "/" + Path(t).name if "/" in t else t for t in (str(x) for x in argv))
    if len(s) > limit:
        s = s[:limit] + "+%dmore" % (len(s) - limit)      # visible, and says how much was cut
    return s


def render_fields(n=None, fields=None, limit=FIELDS_MAX):
    """The aggregate counts as bounded "n=<count> k=v ..." tokens, or "" when the tool reports no aggregate.

    Group (b) tools (qc_s1_reach, fit_phy_pg_domains, drop_dead_istations) carry a fixed tag AND a runtime aggregate
    -- "12 bits re-sited in 3 type slots", "7 PHY PG domain rects fitted", "5 dead entries on 2 type buses".  The
    COUNTS are data and are preserved here; the surrounding prose is boilerplate, identical on every run, and is
    identified by the tool name plus git sha with the wording kept in each tool's docstring (the same reasoning that
    dropped the two parentheticals from core_pins_orient and core_face_repin).

    `n` is the tool's PRIMARY count, named identically across tools so one parse shape covers group (a) and (b)
    alike -- a tool with no aggregate simply omits it.  `fields` carries any further aggregates in order.  Values
    are rendered with whitespace collapsed, because a space inside a value would break the token shape.
    """
    out = []
    if n is not None:
        out.append("n=%s" % _val(n))
    for k, v in (fields.items() if hasattr(fields, "items") else (fields or ())):
        out.append("%s=%s" % (k, _val(v)))
    s = " ".join(out)
    if len(s) > limit:
        s = s[:limit] + "+%dmore" % (len(s) - limit)       # visible, and says how much was cut
    return s


def _val(v):
    """One field value as a single token: whitespace collapsed so it cannot break the "k=v k=v" shape."""
    return "_".join(str(v).split()) or "_"


def note(tag, tool_file, plan_path, argv=None, keep=KEEP, prior="", n=None, fields=None):
    """The full replacement note.

    "<TAG> <tool>@<sha12> in=<insha12> [n=<count> [k=v ...]] argv=[...] <- <prior, truncated to keep>"

    The aggregate block is present only for a tool that reports one, so group (a) notes are byte-identical to what
    they were before group (b) existed.
    """
    insha, _ = input_sha256(plan_path)
    parts = ["%s %s@%s" % (tag, Path(tool_file).stem, tool_sha(tool_file)), "in=%s" % insha[:SHA_HEX]]
    agg = render_fields(n, fields)
    if agg:
        parts.append(agg)
    parts.append("argv=[%s]" % render_argv(argv))
    return " ".join(parts) + " <- " + (prior or "")[:keep]


def stamp(raw, tag, tool_file, plan_path, argv=None, keep=KEEP, n=None, fields=None):
    """Replace raw["note"] with the provenance-stamped note and return it.

    Raises PlanProvenanceError without touching raw when the input plan cannot be hashed, so a tool fails loudly
    rather than writing a plan whose note cannot be reproduced.  When the destination dict is NOT the one holding
    the prior note (fit_phy_pg_domains builds its output separately from the plan it read), call `note` directly
    with an explicit `prior=` instead of this helper.
    """
    nt = note(tag, tool_file, plan_path, argv, keep, raw.get("note", ""), n, fields)
    raw["note"] = nt
    return nt
