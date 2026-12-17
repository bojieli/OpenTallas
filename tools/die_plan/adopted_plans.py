"""The adopted plan of record per die: the record form, and a fail-closed validator for it.

Why this exists (KV-BAND-CENSUS 12-16).  `adopted_plans.json` is the only checked-in pointer to the plans of record, and
all four of its paths had gone stale -- they named files that exist on no host at all.  Nothing noticed, because the gate
that reads it did

    if not p.is_file():
        pytest.skip(f"{p} not on this host")

and a path that exists NOWHERE skips on EVERY host, forever.  "nothing to check" and "the thing is missing" were the same
outcome, so a dead pointer read as a pass.

COORD-RULE-VACUOUS-CHECK-1216: a check that cannot distinguish "nothing to check" from "the thing is missing" is a failing
check.  Every gate must report the size of what it examined and must FAIL -- not skip, not pass, not print zero -- when that
size is zero or unreadable.

So an entry now carries the hosts the plan is known to live on, which is exactly the information needed to tell the two
apart: absent here while this host is listed is a FAILURE, absent here while other hosts are listed is a legitimate skip,
and absent with no host listed at all is a stale pointer and also a FAILURE.  A plan that is genuinely gone is recorded
`lost`, deliberately and visibly, because omitting it would itself be a vacuous pass.

Record form ("adopted-plans-2"), one object per die:

    path              absolute path of the plan of record on the fleet
    sha256            sha256 of the plan's UNCOMPRESSED json bytes (the value kit_wave records as recorded_plan_sha256)
    canonical_sha256  optional; sha256 of json.dumps(raw, sort_keys=True, separators=(",", ":")) --
                      type_overlay.plan_sha, the value type_overlay.base_plan_sha256 is compared against.
                      It is NOT the file sha: a reformatted file keeps this one and changes the other.
    hosts             hostnames the file is known to live on.  Both the ssh alias and the real hostname may be listed,
                      because the gate can run under either name.
    committed         optional; repo-relative path of a committed .json or .json.gz holding the same content.  Git then
                      verifies the pointer instead of whichever host the gate happens to run on, which is strictly
                      better than a hosts list.
    lost              optional; true when the file exists on no host and cannot be restored from git
    adopted           optional date, note optional free text

A bare path string (the old form) is still parsed, so a half-landed change does not crash, but it is REJECTED by the
validator: there is no sha to verify it against and no host list to tell absence from loss.
"""
import gzip
import hashlib
import json
import os
import re
import socket
from pathlib import Path

HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "adopted_plans.json"
HEX64 = re.compile(r"\A[0-9a-f]{64}\Z")
OK, SKIP, FAIL = "OK", "SKIP", "FAIL"


def load(path=None):
    """{die: entry} with the _-prefixed documentation keys dropped."""
    raw = json.loads(Path(path or JSON_PATH).read_text())
    return {k: v for k, v in raw.items() if not k.startswith("_")}


def this_host():
    """The names this machine answers to.  OT_HOST overrides, for tests and for a gate run under an alias."""
    env = os.environ.get("OT_HOST")
    names = {env} if env else {socket.gethostname()}
    return {n for name in names if name for n in (name, name.split(".")[0])}


def read_plan(path):
    """The plan's json, transparently gunzipping a .gz, and the sha256 of its UNCOMPRESSED bytes."""
    p = Path(path)
    data = gzip.open(p, "rb").read() if p.suffix == ".gz" else p.read_bytes()
    return json.loads(data), hashlib.sha256(data).hexdigest()


def canonical_sha(raw):
    """type_overlay.plan_sha: the sha of the canonical (sorted, compact) json, not of the file."""
    return hashlib.sha256(json.dumps(raw, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def file_sha(path):
    p = Path(path)
    h = hashlib.sha256()
    with (gzip.open(p, "rb") if p.suffix == ".gz" else open(p, "rb")) as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def check_record(die, entry):
    """Structural check of one entry.  Always runs, on every host: it needs no file.  -> [] or [error, ...]"""
    if isinstance(entry, str):
        return [f"{die}: bare path string (the pre-2026-12-16 form) -- no sha256 to verify it against and no hosts to "
                f"tell 'absent here' from 'absent everywhere'; convert it with adopted_plans_record.py"]
    if not isinstance(entry, dict):
        return [f"{die}: entry is {type(entry).__name__}, expected an object"]
    errs = []
    path = entry.get("path")
    if not isinstance(path, str) or not path.strip():
        errs.append(f"{die}: no path")
    elif not path.startswith("/"):
        errs.append(f"{die}: path {path!r} is not absolute")
    lost_flag = entry.get("lost") is True
    for key, required in (("sha256", not lost_flag), ("canonical_sha256", False)):
        v = entry.get(key)
        if v is None:
            if required:
                errs.append(f"{die}: no {key} (of the plan's uncompressed json bytes)")
        elif not (isinstance(v, str) and HEX64.match(v)):
            errs.append(f"{die}: {key} {v!r} is not 64 lowercase hex digits")
    # A lost plan may carry no sha256 at all: nobody has the file to hash it.  What it must NOT carry is a padded or
    # invented one, so the prefix form is the only substitute allowed and a full sha is still checked if given.
    pre = entry.get("sha256_prefix")
    if pre is not None and not (isinstance(pre, str) and re.fullmatch(r"[0-9a-f]{4,63}", pre)):
        errs.append(f"{die}: sha256_prefix {pre!r} must be 4-63 lowercase hex digits")
    if pre is not None and not lost_flag:
        errs.append(f"{die}: sha256_prefix is only for a lost plan; a readable plan records the full sha256")
    hosts = entry.get("hosts", [])
    if not isinstance(hosts, list) or any(not isinstance(h, str) or not h.strip() for h in hosts):
        errs.append(f"{die}: hosts must be a list of hostnames, got {hosts!r}")
        hosts = []
    lost = entry.get("lost", False)
    if not isinstance(lost, bool):  # noqa: SIM108
        errs.append(f"{die}: lost must be true or false, got {lost!r}")
    elif lost and hosts:
        errs.append(f"{die}: recorded lost but also claims hosts {hosts}; a lost plan lists no hosts")
    elif not lost and not hosts:
        # The whole point of the rule: an entry nobody can verify anywhere is a stale pointer, not a skip.
        errs.append(f"{die}: no hosts recorded -- then no host can ever verify this pointer and it skips everywhere, "
                    f"which is how all four pointers went stale unnoticed; record the hosts, or mark it lost")
    committed = entry.get("committed")
    if committed is not None:
        if not isinstance(committed, str) or committed.startswith("/"):
            errs.append(f"{die}: committed {committed!r} must be a repo-relative path")
        elif not (committed.endswith(".json") or committed.endswith(".json.gz")):
            errs.append(f"{die}: committed {committed!r} must be a .json or .json.gz file")
    return errs


def check_presence(die, entry, host_names=None, exists=None):
    """Is the plan supposed to be readable here?  -> (verdict, message).  `exists` lets a test say so without a file.

    OK   verify the file: the caller compares the sha and validates the structure
    SKIP legitimately not here (another host holds it), or recorded lost
    FAIL this host is listed and the file is not here
    """
    if isinstance(entry, str):
        return FAIL, f"{die}: bare path string, not verifiable"
    path = entry.get("path") or ""
    names = host_names if host_names is not None else this_host()
    here = [h for h in entry.get("hosts", []) if h in names]
    if exists is None:
        exists = bool(path) and Path(path).is_file()
    if exists:
        return OK, f"{die}: present here ({path})"
    if entry.get("lost"):
        return SKIP, (f"{die}: recorded LOST -- {path} exists on no host and git cannot restore it"
                      f"{'; ' + entry['note'] if entry.get('note') else ''}")
    if here:
        return FAIL, (f"{die}: adopted_plans.json lists this host ({', '.join(here)}) for {path}, and the file is not "
                      f"here; either the plan moved or the record is stale -- this is the case that used to skip")
    return SKIP, f"{die}: not on this host; recorded on {', '.join(entry.get('hosts', [])) or '(nowhere)'}"


def summarise(plans, host_names=None, exists=None):
    """Everything a gate needs to report the SIZE of what it examined (COORD-RULE-VACUOUS-CHECK-1216).

    exists: optional {die: bool} to override filesystem probing, for tests.
    """
    rec_errs, verdicts = {}, {}
    for die, entry in sorted(plans.items()):
        rec_errs[die] = check_record(die, entry)
        verdicts[die] = check_presence(die, entry, host_names,
                                      None if exists is None else exists.get(die))
    verifiable = [d for d, e in plans.items() if isinstance(e, dict) and e.get("hosts")]
    return dict(
        dies=sorted(plans),
        n_entries=len(plans),
        record_errors={d: e for d, e in rec_errs.items() if e},
        verdicts=verdicts,
        n_here=sum(1 for v, _ in verdicts.values() if v == OK),
        n_skipped=sum(1 for v, _ in verdicts.values() if v == SKIP),
        n_failed=sum(1 for v, _ in verdicts.values() if v == FAIL),
        n_verifiable_somewhere=len(verifiable),
        n_lost=sum(1 for e in plans.values() if isinstance(e, dict) and e.get("lost")),
    )


# Minimum live entries for this gate to be examining anything at all. Named, not inlined, so a test can state the
# threshold it expects and so there is one place to change it.
MIN_VERIFIABLE = 1


def vacuous_errors(s):
    """Why this gate would report success having examined nothing. Empty list means the run was not vacuous.

    The gate asserts on this and so do its tests, deliberately: a test that re-derived the condition from
    summarise()'s counters would pass unchanged while the gate's own threshold was broken, which is the very defect
    COORD-RULE-VACUOUS-CHECK-1216 is about. Calling the same predicate means mutating a bound here turns the suite red.
    """
    errs = []
    live = s["n_entries"] - s["n_lost"]
    if s["n_verifiable_somewhere"] != live:
        errs.append(
            f"{live - s['n_verifiable_somewhere']} of {live} live entries name no host, so no host can ever verify "
            f"them and they skip everywhere -- exactly how all four pointers went stale")
    # An all-lost file satisfies the check above as 0 == 0, so it needs its own: every plan of record gone is a fleet
    # problem to escalate, not a green gate.
    if s["n_verifiable_somewhere"] < MIN_VERIFIABLE:
        errs.append(
            f"all {s['n_entries']} entries are marked lost, so there is no plan of record left for any host to verify "
            f"and this gate would pass having examined nothing; a die whose plan is lost needs its plan of record "
            f"re-established")
    return errs
