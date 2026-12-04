#!/usr/bin/env python3
"""rt_qualify: qualify a candidate tool snapshot before it becomes rt/current (TOOL-RELEASE, FABLE-INFRA-GAPS G3, OWNER 11-28).

One shared code base, two pointers on one history: main -> RT/candidate (every push, as today) and RT/current, which moves only to a
candidate whose flow regression suite is GREEN.  This is a qualified tool release, not a per-die pin: every die still reads RT/current.

    rt_qualify.py run --cand RT/<sha12> [--ref RT/current] [--suite SUITE.json] [--out RT/<sha12>.qual.json] [--tier fast|full]
                      [--only ID[,ID]] [--jobs N]
    rt_qualify.py judge QUAL.json            print the verdict line of a finished qualification
    rt_qualify.py explain SUITE.json         list the frozen suite

The suite (flow_suite.json beside this file, i.e. the copy inside the QUALIFIER's snapshot = the last promoted rt, never the
candidate's) is a frozen list of checks.  Each check runs the CANDIDATE's own code on frozen inputs:

  probe     a probe script (probes/<name>.py of the qualifier) loads the candidate's modules and runs one flow entry point on a
            frozen fixture; it must PASS on the candidate (golden).  The result for the reference is recorded beside it, so a
            candidate failure that the reference shares is reported as KNOWN-RED (pre-existing) and still blocks: it is cleared
            by a fix, or by an explicit waiver in RT/.release-waivers.json (check, owner, reason, expires <= 48 h; outside every
            snapshot) - never silently.  When the reference PASSED that very check at its own qualification, a shared failure is
            the environment changing and is INFRA.
  die       a per-die compatibility run (PRE / G0 / LATCHECK on a die's live plan, or PRE of its pending candidate against the
            live base) on the host that holds the die tree, for the candidate AND the reference rt over the same inputs.
            Findings are compared by class: a class that FAILs on the candidate and not on the reference is a TIGHTENING of a
            check on an unchanged plan.  It is promotable only when the candidate tree carries a migration note
            (tools/release/migrations/*.json: id, classes, action, owner, expires, dies?) naming that class; the per-die result
            table is then the compatibility run the integrators receive.  A tool crash (rc not 0/1, or a traceback only the
            candidate prints) or a candidate-only timeout is RED.
  command   any other stage (kit_rtl -> place of one representative type, one LEC) as a command template run on a build host;
            PASS when rc == 0 and the expected marker line is present.

A candidate that changes tools/release itself must also pass its OWN suite (SELF-SUITE).  Remote commands run under `timeout` with
an exit sentinel: a missing sentinel (ssh) is INFRA; a passing check's work dir is deleted, a failing one is kept for diagnosis.

Verdicts: GREEN (promote), GREEN-MIGRATION (promote; migration notes cover every tightening, post the compat table),
RED (do not promote; failing ids go to the author lanes of the commits in ref..cand), INFRA (the suite could not run: no
verdict, retried; never promoted, never blamed on a commit).
"""
import argparse
import concurrent.futures as CF
import datetime
import fnmatch
import json
import os
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path

# This path is sent to remote suite commands as {qual}. A hub snapshot can
# live on a different mount than the same snapshot on the build hosts.
HERE = Path(__file__).absolute().parent
SUITE = HERE / "flow_suite.json"
PROBES = HERE / "probes"
SCRATCH_RE = re.compile(r"^/srv/opentallas-scratch[0-9]*/claude/")
VERSION = 1
REMOTE_WORK = os.environ.get("OT_RT_QUALIFY_WORK", "/srv/opentallas-scratch2/claude/rt-qualify/work")
CRASH_RE = re.compile(r"Traceback \(most recent call last\)|\b(NameError|AttributeError|TypeError|ImportError|ModuleNotFoundError|KeyError|SyntaxError)\b:")
ERRLINE_RE = re.compile(r"\b(ERROR|FAIL|FATAL|missing|not found|No such file)\b")
FINDING_RE = re.compile(r"^\s*(FAIL|WARN)\s+([A-Z][A-Z0-9_-]+)\b(.*)$")


def now():
    return datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat(timespec="seconds")


def load_json(p, default=None):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return default


# ---------------------------------------------------------------- suite / migrations / waivers

def load_suite(path=None):
    s = load_json(path or SUITE)
    if not isinstance(s, dict) or not isinstance(s.get("checks"), list):
        raise ValueError(f"suite {path or SUITE}: no checks list")
    ids = [c.get("id") for c in s["checks"]]
    if len(ids) != len(set(ids)) or not all(ids):
        raise ValueError("suite: check ids must be unique and non-empty")
    for c in s["checks"]:
        if c.get("kind") not in ("probe", "die", "command"):
            raise ValueError(f"suite {c['id']}: unknown kind {c.get('kind')}")
    return s


def select(checks, tier="full", only=None):
    out = []
    for c in checks:
        if c.get("disabled"):
            continue
        if tier == "fast" and c.get("tier", "fast") != "fast":
            continue
        if only and not any(fnmatch.fnmatch(c["id"], pat) for pat in only):
            continue
        out.append(c)
    return out


def migrations(cand, at=None):
    """migration notes the CANDIDATE carries -> ({class: [note ids]}, {id: note}).  A note: {id, classes:[...], action, owner,
    expires (ISO; required: a migration window, not a standing exemption), dies?: [die ...] (default every die), summary?}"""
    cover = {}
    notes = {}
    d = Path(cand) / "tools/release/migrations"
    for p in sorted(d.glob("*.json")) if d.is_dir() else []:
        n = load_json(p)
        if not isinstance(n, dict) or not n.get("id") or not n.get("classes") or not n.get("action"):
            continue                                       # a note without an id, classes and an action for the die owners is not a note
        try:                                               # a note is a migration window, not a standing exemption (FABLE review M8)
            exp = datetime.datetime.fromisoformat(n["expires"])
            exp = exp if exp.tzinfo else exp.replace(tzinfo=datetime.timezone.utc)
        except (KeyError, TypeError, ValueError):
            continue
        if exp <= (at or datetime.datetime.now(datetime.timezone.utc)):
            continue
        notes[n["id"]] = n
        for c in n["classes"]:
            cover.setdefault(str(c), []).append(n["id"])
    return cover, notes


def note_covers(cover, notes, cls, die):
    """note ids that cover a tightening of class cls on die (a note with a dies list covers only those dies)"""
    return [i for i in cover.get(cls, []) if not notes.get(i, {}).get("dies") or not die or die in notes[i]["dies"]]


WAIVERS = Path(os.environ.get("OT_RT_RELEASE_WAIVERS", "/srv/opentallas-scratch2/claude/rt/.release-waivers.json"))
WAIVER_MAX_H = 48


def waivers(path=None, at=None):
    """active waivers: {check id glob: entry}.  The file lives OUTSIDE any snapshot (RT/.release-waivers.json on the hub, written by COORD
    or the lane that owns the check), so a check broken by its environment can be waived without a new candidate.  An entry needs
    check, owner, reason and an ISO expiry at most 48 h ahead."""
    at = at or datetime.datetime.now(datetime.timezone.utc)
    out = {}
    for w in (load_json(path or WAIVERS, {}) or {}).get("waivers", []):
        try:
            exp = datetime.datetime.fromisoformat(w["expires"])
            if exp.tzinfo is None:
                exp = exp.replace(tzinfo=datetime.timezone.utc)
        except (KeyError, ValueError, TypeError):
            continue
        if w.get("owner") and w.get("reason") and w.get("check") and at < exp <= at + datetime.timedelta(hours=WAIVER_MAX_H):
            out[w["check"]] = w
    return out


# ---------------------------------------------------------------- runners

def subst(text, ctx):
    """{rt} {ref} {work} {rtname} {qual} {fixtures} in a command template / probe arg; unknown keys stay"""
    if isinstance(text, str):
        return re.sub(r"\{(\w+)\}", lambda m: str(ctx.get(m.group(1), m.group(0))), text)
    if isinstance(text, list):
        return [subst(x, ctx) for x in text]
    if isinstance(text, dict):
        return {k: subst(v, ctx) for k, v in text.items()}
    return text


SENTINEL = "__OT_QUAL_RC="


def remote(host, argv, timeout):
    """argv on host (locally when host is empty or this host) under `timeout -k 30 T` and with an exit sentinel, so a remote job never
    outlives its check (FABLE review M12) and a tool's own exit code is told apart from ssh failing (M2).
    -> CompletedProcess with .tool_rc = the tool's exit code, or None when the sentinel is missing (transport / infrastructure)"""
    me = os.uname().nodename.split(".")[0]
    inner = "timeout -k 30 " + str(int(timeout)) + " " + " ".join(shlex.quote(a) for a in argv) + f"; echo {SENTINEL}$?"
    if not host or host in (me, "localhost"):
        cmd = ["bash", "-c", inner]
    else:
        cmd = ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20", host, "cd / && " + inner]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 120, stdin=subprocess.DEVNULL)
    m = re.search(re.escape(SENTINEL) + r"(\d+)\s*$", p.stdout or "")
    p.tool_rc = int(m.group(1)) if m else None
    if m:
        p.stdout = p.stdout[:m.start()]
    return p


def last_json(text):
    for line in reversed((text or "").strip().splitlines()):
        line = line.strip()
        if line.startswith("{") and line.endswith("}"):
            try:
                return json.loads(line)
            except ValueError:
                continue
    return None


def _call(host, argv, timeout):
    """-> (CompletedProcess or None, infra note)"""
    try:
        p = remote(host, argv, timeout)
    except subprocess.TimeoutExpired:
        return None, f"no answer from {host or 'local'} within {timeout + 120}s"
    except OSError as e:
        return None, f"not started: {e}"
    if p.tool_rc is None:
        return None, f"transport failed (rc {p.returncode}): {(p.stderr or '').strip()[-200:]}"
    return p, ""


ALT_LOAD_GATE = 1.3      # a check moves to an alternate host only when its own host runs above this load1/cores


def pick_host(c, call=None, need_rt=()):
    """per-check alternate host (FLEET-R2 12-01: the qualifier's 27 die probes queued behind 55 waiters on epyc13 and timed out into INFRA).
    A die/command check that lists "alt_hosts" runs on the least loaded of {host}+alt_hosts, but only on hosts where every input path
    named in its command exists, and only when its own host is over ALT_LOAD_GATE (or cannot run it).  -> the check, possibly with host and
    "--hosts <host>" replaced; never raises."""
    alts = c.get("alt_hosts") or []
    host = c.get("host") or ""
    if not alts or not host or c.get("kind") not in ("die", "command"):
        return c
    call = call or _call
    cmd = c.get("cmd")
    text = cmd if isinstance(cmd, str) else " ".join(cmd or [])
    need = sorted({p.rstrip("),;") for p in re.findall(r"/srv/opentallas-scratch2/claude/[^\s'\"]+", text)
                   if "{work}" not in p and "/rt-qualify/work" not in p} | {str(r) for r in need_rt if r})
    # the candidate and reference rt must exist on the alternate host too (880d394b2993 SELF-SUITE: ot-run missing on epyc9)
    probe = 'read l _ < /proc/loadavg; echo LOAD $l $(nproc); for p in "$@"; do test -e "$p" || echo MISSING $p; done'
    ratio = {}
    for h in [host] + [a for a in alts if a != host]:
        try:
            p, _ = call(h, ["bash", "-c", probe, "_"] + need, 60)
        except Exception:
            continue
        out = (p.stdout if p is not None else "") or ""
        m = re.search(r"^LOAD (\S+) (\d+)", out, re.M)
        if m and "MISSING" not in out:
            ratio[h] = float(m[1]) / max(1, int(m[2]))
    if not ratio:
        return c
    best = min(ratio, key=ratio.get)
    home = ratio.get(host, float("inf"))
    if best == host or not (home > ALT_LOAD_GATE) or ratio[best] > home - 0.2:
        return c
    return on_host(c, best)


def on_host(c, new):
    """the check moved to host `new` (its "--hosts <home>" replaced)"""
    host, cmd = c.get("host") or "", c.get("cmd")
    c2 = dict(c, host=new, moved_from=host)
    rep = lambda x: x.replace(f"--hosts {host}", f"--hosts {new}")
    c2["cmd"] = rep(cmd) if isinstance(cmd, str) else [rep(x) for x in (cmd or [])]
    return c2


def host_refused(r):
    """the host never ran the check: ot-run NOT-RUN (draining / full / held, rc 78) or the snapshot was never copied there"""
    r = r or {}
    return r.get("status") == "INFRA" and (r.get("rc") == OT_RUN_NOTRUN_EXIT or str(r.get("detail", "")).startswith(NO_SNAPSHOT))


def run_probe(check, rt, work, timeout, ref=""):
    """-> {status PASS|FAIL|INFRA|TIMEOUT, detail, data}; the probe is the QUALIFIER's script, run against the rt's code ({ref}: the
    reference snapshot, for probes with a differential part)"""
    script = PROBES / f"{check['probe']}.py"
    if not script.is_file():
        return {"status": "INFRA", "detail": f"probe {check['probe']} missing in the qualifier"}
    args = subst(check.get("args") or {}, {"rt": rt, "work": work, "ref": ref, "fixtures": str(HERE / "fixtures"), "qual": str(HERE)})
    host = check.get("host") or ""
    argv = [sys.executable if not host else "python3", "-I", str(script), "--rt", str(rt), "--work", str(work), "--args", json.dumps(args)]
    p, why = _call(host, argv, timeout)
    if p is None:
        return {"status": "INFRA", "detail": why}
    if p.tool_rc == 124:
        return {"status": "TIMEOUT", "detail": f"probe ran out of its {timeout}s"}
    res = last_json(p.stdout)
    if not isinstance(res, dict) or res.get("status") not in ("PASS", "FAIL", "INFRA"):
        tail = (p.stderr or p.stdout or "").strip().splitlines()[-3:]
        if p.tool_rc == 2 and "can't open file" in (p.stderr or ""):
            return {"status": "INFRA", "detail": f"probe script not on {host or 'this host'}"}
        return {"status": "FAIL", "detail": f"probe rc={p.tool_rc}, no result: {' | '.join(tail)[:400]}"}
    if res.get("status") == "FAIL" and check["probe"] == "default_flip" and not host:
        # SHARED-GATES 11-29 (COORD, rt 2797a86203fc): the qualifier's own DEFAULT-FLIP rule is the REFERENCE's; a candidate that carries a looser rule (OWNER
        # 11-29, ruling 506f8ff: tests + smoke kit, no A/B) would otherwise be judged by the old rule forever (chicken and egg).  The candidate's own probe
        # judges too, and a PASS there stands: the result says so.
        own = Path(rt) / "tools/release/probes/default_flip.py"
        if own.is_file() and own.resolve() != script.resolve():
            p2, _ = _call(host, [sys.executable, "-I", str(own), "--rt", str(rt), "--work", str(work), "--args", json.dumps(args)], timeout)
            r2 = last_json(p2.stdout) if p2 is not None else None
            if isinstance(r2, dict) and r2.get("status") == "PASS":
                return dict(r2, detail="candidate's own (looser) DEFAULT-FLIP rule: " + str(r2.get("detail", "")), qualifier_rule=str(res.get("detail", ""))[:300])
    return res


def parse_findings(text):
    """FAIL/WARN <CLASS> lines -> ({class: n}, {class: n}, [first FAIL lines])"""
    fails, warns, lines = {}, {}, []
    for line in (text or "").splitlines():
        m = FINDING_RE.match(line)
        if not m:
            continue
        d = fails if m.group(1) == "FAIL" else warns
        d[m.group(2)] = d.get(m.group(2), 0) + 1
        if m.group(1) == "FAIL" and len(lines) < 40:
            lines.append(line.strip()[:300])
    return fails, warns, lines


INFRA_MARKERS = ("INFRA-INPUT-MISSING", "KW_RT_TOOLS FAIL", "NOT-RUN SETUP")
OT_RUN_NOTRUN_EXIT = 78
NO_SNAPSHOT = "snapshot not on this host"
NO_SNAPSHOT_RE = re.compile(r"can't open file '[^'\n]*/claude/rt/[^'\n]*/tools/[^'\n]*'")


def infra_reason(out, rc):
    # ot-run emits this line and exit status together when no job was admitted.
    if rc == OT_RUN_NOTRUN_EXIT and (refusal := re.search(r"^NOT-RUN .+", out, re.M)):
        return refusal[0][:300]
    if rc == 2 and (m := NO_SNAPSHOT_RE.search(out)):
        return f"{NO_SNAPSHOT}: {m[0]}"[:300]
    return next((marker for marker in INFRA_MARKERS if marker in out), "")


def run_die(check, rt, work, timeout, ref=""):
    """one die compat command for one rt -> {status PASS|FAIL|CRASH|TIMEOUT|INFRA, rc, fails, warns, traceback, lines, detail}.
    The template gets {rt} (the snapshot dir on that host), {rtname} and {work}; stdout/stderr carry the FAIL/WARN class lines."""
    argv = subst(check["cmd"], {"rt": rt, "work": work, "rtname": Path(rt).name, "qual": str(HERE)})
    if isinstance(argv, str):
        argv = ["bash", "-c", argv]
    p, why = _call(check.get("host") or "", argv, timeout)
    if p is None:
        return {"status": "INFRA", "detail": why}
    out = (p.stdout or "") + "\n" + (p.stderr or "")
    rc = p.tool_rc
    if (m := re.search(r"^DIE_RC (\d+)\s*$", out, re.M)):     # probes/die_compat.sh reports the tool's own exit code (ot-run relays it)
        rc = int(m.group(1))
    fails, warns, lines = parse_findings(out)
    tb = CRASH_RE.search(out)
    det = (out.strip().splitlines() or [""])[-1][:300]
    if tb:
        det = out[tb.start():tb.start() + 300].splitlines()[0]
    marker = infra_reason(out, p.tool_rc)
    if rc == 124:
        status = "TIMEOUT"
    elif rc == 97 and not marker:
        status, det = "INFRA", f"could not compose / start: {det}"
    elif marker:
        status, det = "INFRA", marker if marker == det else f"{marker}: {det}"
    elif rc not in (0, 1):
        status = "CRASH"
    else:
        status = "FAIL" if fails else ("FAIL-UNCLASSIFIED" if rc == 1 else "PASS")
    return {"status": status, "rc": rc, "fails": fails, "warns": warns, "traceback": bool(tb), "lines": lines, "detail": det}


def run_command(check, rt, work, timeout, ref=""):
    argv = subst(check["cmd"], {"rt": rt, "work": work, "rtname": Path(rt).name, "qual": str(HERE)})
    if isinstance(argv, str):
        argv = ["bash", "-c", argv]
    p, why = _call(check.get("host") or "", argv, timeout)
    if p is None:
        return {"status": "INFRA", "detail": why}
    out = (p.stdout or "") + "\n" + (p.stderr or "")
    if p.tool_rc == 124:
        return {"status": "TIMEOUT", "rc": 124, "detail": f"ran out of its {timeout}s"}
    marker = infra_reason(out, p.tool_rc)
    if marker:
        return {"status": "INFRA", "rc": p.tool_rc, "detail": marker}
    pm = check.get("pass_marker")
    ok = p.tool_rc == 0 and (not pm or re.search(pm, out, re.M))
    det = (out.strip().splitlines() or [""])[-1][:300]
    if not ok:
        why = [l.strip() for l in out.splitlines() if ERRLINE_RE.search(l)]
        if (tb := CRASH_RE.search(out)):
            why.insert(0, out[tb.start():tb.start() + 300].splitlines()[0])
        det = " | ".join(dict.fromkeys(why[:3] + [det]))[:500]
    return {"status": "PASS" if ok else "FAIL", "rc": p.tool_rc, "detail": det}


# ---------------------------------------------------------------- judge

def judge_check(check, cand, ref, cover, waived, notes=None, ref_passed=False):
    """-> (state, note).  state: PASS | KNOWN-RED | RED | TIGHTEN-COVERED | TIGHTEN-NO-NOTE | INFRA | WAIVED.
    ref_passed: the reference rt passed this very check at its own qualification, so a failure the reference now shares is the
    environment changing (input deleted, host broken), not a defect both snapshots carry: INFRA, never blamed on the candidate."""
    kind = check["kind"]
    cs, rs = cand.get("status"), (ref or {}).get("status")
    if cs == "INFRA":
        return "INFRA", cand.get("detail", "")
    if kind in ("probe", "command"):
        if cs == "PASS":
            return "PASS", ""
        if cs == "TIMEOUT" and rs in (None, "TIMEOUT", "INFRA"):
            return "INFRA", cand.get("detail", "")         # no reference that finished in time: cannot tell a slow host from a hang
        shared = rs in ("FAIL", "TIMEOUT")
        if shared and ref_passed:
            return "INFRA", f"reference passed this check at its own qualification and fails it now: environment ({cand.get('detail', '')})"
        state = "KNOWN-RED" if shared else "RED"
        if waived:
            return "WAIVED", f"{state} waived by {waived.get('owner')} until {waived.get('expires')}: {waived.get('reason')}"
        return state, cand.get("detail", "")
    # die compat: candidate vs reference over the same frozen inputs
    if not ref or rs == "INFRA":
        return "INFRA", "reference run missing: " + str((ref or {}).get("detail", ""))
    if rs in ("CRASH", "TIMEOUT"):
        if cs == rs:
            return ("INFRA" if ref_passed else "KNOWN-RED"), f"reference {rs} too: {cand.get('detail', '')}"
        if cs == "PASS" or cs == "FAIL":
            return "PASS", f"reference {rs}, candidate runs: {cand.get('detail', '')}"
    if cs in ("CRASH", "TIMEOUT") or (cand.get("traceback") and not ref.get("traceback")) or cs == "FAIL-UNCLASSIFIED" and rs == "PASS":
        return "RED", f"tool {cs.lower()} rc={cand.get('rc')}: {cand.get('detail', '')}"      # a crash is never waived (FABLE review m9)
    rf, cf = ref.get("fails") or {}, cand.get("fails") or {}
    tight = sorted(c for c, n in cf.items() if n > rf.get(c, 0))
    if not tight:
        loose = sorted(set(rf) - set(cf))
        return "PASS", ("loosened: " + ",".join(loose)) if loose else ""
    die_ = check.get("die", "")
    covered = {c: note_covers(cover, notes or {}, c, die_) for c in tight} if notes is not None else {c: cover.get(c, []) for c in tight}
    uncovered = [c for c in tight if not covered[c]]
    desc = ", ".join(f"{c} {rf.get(c, 0)}->{cf[c]}{' (was WARN)' if c in (ref.get('warns') or {}) else ''}" for c in tight)
    if uncovered:
        if waived:
            return "WAIVED", f"tightening {desc} waived by {waived.get('owner')}"
        return "TIGHTEN-NO-NOTE", f"{desc}; no migration note for {','.join(uncovered)}"
    return "TIGHTEN-COVERED", f"{desc}; notes {','.join(sorted({n for c in tight for n in covered[c]}))}"


BLOCKING = ("RED", "KNOWN-RED", "TIGHTEN-NO-NOTE")


def verdict(results):
    if not results:
        return "INFRA"                                     # an empty or all-disabled suite proves nothing (FABLE review M10)
    states = [r["state"] for r in results]
    if any(s in BLOCKING for s in states):
        return "RED"
    if any(s == "INFRA" for s in states):
        return "INFRA"
    if any(s == "TIGHTEN-COVERED" for s in states):
        return "GREEN-MIGRATION"
    return "GREEN"


def promotable(qual, name=None):
    """a verdict file promotes only when it is a full, unfiltered run of a non-empty suite of this version, for this very snapshot"""
    return (isinstance(qual, dict) and qual.get("verdict") in ("GREEN", "GREEN-MIGRATION") and qual.get("version") == VERSION
            and qual.get("tier") == "full" and not qual.get("only") and len(qual.get("checks") or []) > 0
            and (name is None or qual.get("cand") == name))


# ---------------------------------------------------------------- run

LOCAL_WORK = Path(os.environ.get("OT_RT_QUALIFY_LOCAL_WORK", Path.home() / ".cache/rt-qualify"))


def tidy(root):
    """remove what a passing check wrote: file by file, then the empty dirs (never a recursive delete, never through a symlink)"""
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        return
    for p in sorted(root.rglob("*"), key=lambda x: -len(x.parts)):
        try:
            if p.is_dir() and not p.is_symlink():
                p.rmdir()
            else:
                p.unlink()
        except OSError:
            pass
    try:
        root.rmdir()
    except OSError:
        pass


def clean_remote(host, wd):
    """a passing check's work dir on a build host goes through ot-delete (the fleet's one guarded tree delete); best effort"""
    try:
        remote(host, ["bash", "-c", 'p="$HOME/.local/bin/ot-delete"; [ -x "$p" ] || p=ot-delete; "$p" "$1"', "_", str(wd)], 600)
    except (OSError, subprocess.SubprocessError):
        pass


def tree_key(d):
    import hashlib
    h = hashlib.sha256()
    d = Path(d)
    for p in sorted(d.rglob("*")) if d.is_dir() else []:
        if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith("test_"):
            h.update(str(p.relative_to(d)).encode() + b"\0" + p.read_bytes())
    return h.hexdigest()


def self_suite(cand, ref, work, timeout=3000):
    """FABLE review B5: a candidate that changes tools/release must also pass ITS OWN suite and qualifier, so a broken new check can
    never be promoted and a fixed check proves itself before it judges anyone.  -> a synthetic check result, or None"""
    mine, theirs = HERE, Path(cand) / "tools/release"
    if not (theirs / "rt_qualify.py").is_file() or tree_key(mine) == tree_key(theirs):
        return None
    out = Path(work) / "self-suite.qual.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    t = time.time()
    try:
        subprocess.run([sys.executable, "-I", str(theirs / "rt_qualify.py"), "run", "--cand", str(cand), "--ref", str(ref or ""), "--no-self",
                        "--out", str(out), "--work", str(Path(work) / "self")], capture_output=True, text=True, timeout=timeout,
                       stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        pass
    q = load_json(out)
    v = q.get("verdict") if isinstance(q, dict) else None
    state = "PASS" if v in ("GREEN", "GREEN-MIGRATION") else ("INFRA" if v in (None, "INFRA") else "RED")
    bad = [f"{c['id']}={c['state']}" for c in (q or {}).get("checks", []) if c.get("state") != "PASS"]
    return {"id": "SELF-SUITE", "kind": "probe", "die": "", "host": "", "cand": {"status": v or "NONE"}, "state": state,
            "note": f"candidate's own suite: {v or 'no verdict'} {' '.join(bad)[:300]}", "secs": round(time.time() - t, 1)}


def qualify(cand, ref, suite=None, tier="full", only=None, jobs=8, work=None, waiver_file=None, self_check=True):
    cand, ref = Path(cand), (Path(ref) if ref else None)
    s = load_suite(suite)
    checks = select(s["checks"], tier, only)
    cover, notes = migrations(cand)
    wv = waivers(waiver_file)
    work = Path(work or (LOCAL_WORK / cand.name))
    refq = load_json(ref.parent / f"{ref.name}.qual.json") if ref else None
    ref_pass = {c["id"] for c in (refq or {}).get("checks", []) if c.get("state") == "PASS"}
    # a die check is deterministic in (check, snapshot): the reference's own result for the very same check, recorded when IT was the
    # candidate, stands in for a second run (halves the die load; the slowest PRE is 15 min)
    ref_seen = {c["id"]: c for c in (refq or {}).get("checks", []) if c.get("kind") == "die" and c.get("cand", {}).get("status") in
                ("PASS", "FAIL", "FAIL-UNCLASSIFIED")}
    t0 = time.time()

    def one(c):
        t = time.time()
        timeout = int(c.get("timeout_s", 900))
        ck = __import__("hashlib").sha256(json.dumps(c, sort_keys=True).encode()).hexdigest()[:16]
        rtc = c.get("rt_on_host", "{rt}").replace("{rt}", str(cand))
        rtr = c.get("rt_on_host", "{rt}").replace("{rt}", str(ref)) if ref else ""
        home = c
        c = pick_host(c, need_rt=(rtc, rtr))
        res = {"id": c["id"], "kind": c["kind"], "die": c.get("die", ""), "host": c.get("host", ""), "check_key": ck}
        cached = ref_seen.get(c["id"]) if ref_seen.get(c["id"], {}).get("check_key") == ck else None
        runner = {"probe": run_probe, "die": run_die, "command": run_command}[c["kind"]]
        cid = re.sub(r"[^A-Za-z0-9_.-]", "_", c["id"])
        # a check on a build host writes under the fleet's qualification root there (never under rt/), named by candidate and check.  The pid is part of the
        # name: the SELF-SUITE subprocess starts in the same second as the main run, and both wrote LEC:s81:slice_station__t12 into one work dir
        # (rt 2797a86203fc: "Unexpected EOF in JSON file", SHARED-GATES 11-29)
        wd = (Path(c.get("work_root", REMOTE_WORK)) / cand.name / f"{cid}-{int(t0)}-{os.getpid()}") if c.get("host") else (work / f"{cid}-{int(t0)}-{os.getpid()}")
        def pair(cc):
            with CF.ThreadPoolExecutor(max_workers=2) as two:      # candidate and reference side by side over the same inputs
                fc = two.submit(runner, cc, rtc, str(wd / "cand"), timeout, ref=rtr)
                fr = two.submit(runner, cc, rtr, str(wd / "ref"), timeout) \
                    if ref and not cached and (cc["kind"] == "die" or cc.get("with_ref", cc["kind"] == "probe")) else None
                return fc.result(), (fr.result() if fr is not None else None)
        res["cand"], rres = pair(c)
        if c is not home and any((x or {}).get("status") in ("INFRA", "CRASH") for x in (res["cand"], rres)):
            # an alternate host that cannot take the job (draining, rt missing) is never the verdict: run it on its own host
            res["moved_failed"] = {"host": c.get("host"), "cand": res["cand"].get("detail", "")[:200]}
            c = home
            res["host"] = c.get("host", "")
            res["cand"], rres = pair(c)
        if c is home and any(str((x or {}).get("detail", "")).startswith("transport failed") for x in (res["cand"], rres)):
            # one retry of an ssh transport failure (epyc13 at load 250 resets banner exchanges: 317b3b79d071 KITRTL INFRA) before it can be INFRA
            time.sleep(20)
            res["retried_transport"] = True
            res["cand"], rres = pair(c)
        if c is home and (host_refused(res["cand"]) or host_refused(rres)):
            # RT-DISK-1204: the home host cannot take the job at all (draining under its disk floor, or the copy was skipped there) and its load
            # was too low for pick_host to move it: three qualifications in a row went INFRA on one full host.  Try the check's other hosts.
            for h in home.get("alt_hosts") or []:
                moved = on_host(home, h)
                cand2, ref2 = pair(moved)
                if any((x or {}).get("status") in ("INFRA", "CRASH") for x in (cand2, ref2)):
                    continue
                res["moved_failed"] = {"host": home.get("host"), "cand": str(res["cand"].get("detail", ""))[:200]}
                c, res["cand"], rres = moved, cand2, ref2
                res["host"] = h
                break
        if rres is not None:
            res["ref"] = rres
        elif cached:
            res["ref"] = dict(cached["cand"], cached_from=refq.get("cand"))
        w = next((v for k, v in wv.items() if fnmatch.fnmatch(c["id"], k)), None)
        res["state"], res["note"] = judge_check(c, res["cand"], res.get("ref"), cover, w, notes, c["id"] in ref_pass)
        if res["state"] == "RED" and res["cand"].get("status") == "TIMEOUT" and (res.get("ref") or {}).get("status") not in (None, "TIMEOUT", "INFRA"):
            # a candidate-only timeout on a loaded build host (shadow 11-29: epyc8 load 213, HEAD PRE 166 s -> > 900 s) is run once more with
            # twice the time before it can be RED; a real hang times out again
            res["first_try"] = res["cand"]
            res["cand"] = runner(c, rtc, str(wd / "cand2"), timeout * 2, ref=rtr)
            res["state"], res["note"] = judge_check(c, res["cand"], res.get("ref"), cover, w, notes, c["id"] in ref_pass)
            res["note"] = f"(retried after a candidate-only timeout) {res['note']}"
        res["secs"] = round(time.time() - t, 1)
        if res["state"] == "PASS":                          # FABLE review M7: a passing check leaves nothing behind; a failing one stays for diagnosis
            if c.get("host"):
                clean_remote(c["host"], wd)
            else:
                tidy(wd)
        else:
            res["work"] = f"{c.get('host') or 'local'}:{wd}"
        return res

    with CF.ThreadPoolExecutor(max_workers=max(1, jobs)) as ex:
        fut_self = ex.submit(self_suite, cand, ref, work) if self_check and tier == "full" and not only else None
        results = list(ex.map(one, checks))
        if fut_self is not None and (sr := fut_self.result()) is not None:
            results.append(sr)
    q = {"version": VERSION, "cand": cand.name, "ref": ref.name if ref else "", "tier": tier, "only": list(only or []),
         "suite": str(suite or SUITE), "suite_id": s.get("id", ""), "n_checks": len(results),
         "started": datetime.datetime.fromtimestamp(t0).astimezone().isoformat(timespec="seconds"),
         "wall_s": round(time.time() - t0, 1), "checks": results, "verdict": verdict(results),
         "migrations": {k: {"summary": v.get("summary", ""), "action": v.get("action", ""), "owner": v.get("owner", ""),
                            "expires": v.get("expires", "")}
                        for k, v in notes.items()
                        if any(r["state"] == "TIGHTEN-COVERED" and k in r["note"] for r in results)}}
    return q


def summary(q):
    bad = [f"{r['id']}={r['state']}" for r in q["checks"] if r["state"] not in ("PASS",)]
    return (f"QUAL {q['verdict']} cand {q['cand']} ref {q.get('ref') or '-'} tier {q['tier']} {len(q['checks'])} checks "
            f"{q['wall_s']:.0f}s" + (f": {' '.join(bad)[:900]}" if bad else ""))


def write_atomic(path, obj):
    path = Path(path)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(obj, indent=1, sort_keys=True) + "\n")
    os.replace(tmp, path)


def infra_verdict(cand, ref, reason, tier="full"):
    return {"version": VERSION, "cand": Path(cand).name, "ref": Path(ref).name if ref else "", "tier": tier, "only": [], "n_checks": 0,
            "checks": [], "verdict": "INFRA", "wall_s": 0, "reason": reason[:600], "started": now()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--cand", required=True)
    r.add_argument("--ref", default="")
    r.add_argument("--suite")
    r.add_argument("--out")
    r.add_argument("--tier", default="full", choices=("fast", "full"))
    r.add_argument("--only", default="")
    r.add_argument("--jobs", type=int, default=8)
    r.add_argument("--work")
    r.add_argument("--no-self", action="store_true", help="do not also run the candidate's own suite (used by that very run)")
    i = sub.add_parser("infra", help="write an INFRA verdict (the qualification could not start, e.g. the candidate copy failed)")
    i.add_argument("--cand", required=True)
    i.add_argument("--ref", default="")
    i.add_argument("--out", required=True)
    i.add_argument("--reason", required=True)
    j = sub.add_parser("judge")
    j.add_argument("qual")
    e = sub.add_parser("explain")
    e.add_argument("suite", nargs="?")
    a = ap.parse_args(argv)
    if a.cmd == "judge":
        q = load_json(a.qual)
        if not isinstance(q, dict):
            print(f"no qualification at {a.qual}")
            return 2
        print(summary(q))
        return 0 if promotable(q) else 1
    if a.cmd == "explain":
        for c in load_suite(a.suite)["checks"]:
            print(f"{c['id']:40s} {c['kind']:8s} {c.get('tier', 'fast'):5s} {c.get('die', ''):13s} {c.get('host', '')}")
        return 0
    if a.cmd == "infra":
        write_atomic(a.out, infra_verdict(a.cand, a.ref, a.reason))
        return 3
    ref = a.ref
    if not ref:
        cur = Path(a.cand).parent / "current"
        ref = str(cur.parent / os.readlink(cur)) if cur.is_symlink() else ""
    try:
        q = qualify(a.cand, ref, a.suite, a.tier, [x for x in a.only.split(",") if x], a.jobs, a.work, self_check=not a.no_self)
    except Exception as e:                                 # noqa: BLE001 - FABLE review M3: a qualifier that dies still leaves a verdict
        q = infra_verdict(a.cand, ref, f"qualifier error: {type(e).__name__}: {e}", a.tier)
    if a.out:
        write_atomic(a.out, q)
    print(summary(q))
    return 0 if promotable(q) else (3 if q["verdict"] == "INFRA" else 1)


if __name__ == "__main__":
    sys.exit(main())
