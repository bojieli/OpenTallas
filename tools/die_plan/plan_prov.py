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

# Shortest prefix that keeps a plan's note readable.  Worst case per generation is ~300 chars (tag 20 + " " + tool 20
# + "@" + sha 12 + "+dirty" 6 + " in=" + 12 + " argv=[" + ARGV_MAX 200 + truncation marker ~12 + "] <- "), so 1000
# keeps >= 3 generations of history even at full width, and 6+ at the ~150-220 chars these tools actually produce.
# The old budget was 200, which held several of the old name-only prefixes but would hold none of these.
KEEP = 1000
ARGV_MAX = 200          # chars of rendered argv; truncation is marked, never silent
SHA_HEX = 12            # prefix width, matching the plan_*_por_<12hex>.json.gz artefact naming
_CHUNK = 4 << 20        # 4 MiB: plans run 100-300 MB, so the input is streamed, never read whole to hash it
UNKNOWN = "unknown"     # explicit marker for "this tool is not running out of a git checkout"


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


def note(tag, tool_file, plan_path, argv=None, keep=KEEP, prior=""):
    """The full replacement note: "<TAG> <tool>@<sha12> in=<insha12> argv=[...] <- <prior, truncated to keep>"."""
    insha, _ = input_sha256(plan_path)
    head = "%s %s@%s in=%s argv=[%s]" % (tag, Path(tool_file).stem, tool_sha(tool_file), insha[:SHA_HEX],
                                         render_argv(argv))
    return head + " <- " + (prior or "")[:keep]


def stamp(raw, tag, tool_file, plan_path, argv=None, keep=KEEP):
    """Replace raw["note"] with the provenance-stamped note and return it.

    Raises PlanProvenanceError without touching raw when the input plan cannot be hashed, so a tool fails loudly
    rather than writing a plan whose note cannot be reproduced.
    """
    n = note(tag, tool_file, plan_path, argv, keep, raw.get("note", ""))
    raw["note"] = n
    return n
