#!/usr/bin/env python3
"""OWNER 12-08 (OWNER-RULES-1206.md): 13-layer stack, M10 / M11 now at 124 nm, M12 / M13 die PG / clock / reset.  Until the new tech is
promoted, ot-run and the autopilot admit no new or restarted block build whose kit routes up to M10 or above.  The first layer held is
HOLD_FROM, or the number in ~/.config/ot-run/signal_layer_hold (raise it to 12 once the 124 nm tech is the kits' tech).
Running jobs are untouched; record, sign-off and die-level steps are not builds."""
import glob
import os
import re
import shlex
import subprocess

LAYER = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?MAX_ROUTING_LAYER\s*[:?]?=\s*M(\d+)\s*$", re.M)
BUILD = re.compile(r"run_kit\.sh|stage1_fast|stage1_resume|autobf|run_route|\bmake\b")
NOT_BUILD = re.compile(r"signoff|stage1_bf|backfill|short_scan|pg_connectivity|export|merged_gds|\.lyrdb")


HOLD_FROM = 10
HOLD_FILE = os.path.expanduser("~/.config/ot-run/signal_layer_hold")


def hold_from(path=None):
    try:
        with open(path or HOLD_FILE) as f:
            return int(f.read().split()[0])
    except (OSError, ValueError, IndexError):
        return HOLD_FROM


def top_layer(text):
    """the last MAX_ROUTING_LAYER assignment of a config.mk, as a number (0 = none)"""
    found = LAYER.findall(text or "")
    return int(found[-1]) if found else 0


def is_build(cmd):
    s = " ".join(cmd)
    return bool(BUILD.search(s)) and not NOT_BUILD.search(s)


def kit_dirs(d, cmd):
    """directories whose config.mk can be this job's: --dir and every absolute path the command names"""
    out = [d] if d else []
    for tok in " ".join(cmd).split():
        tok = tok.strip("'\";()")
        if tok.startswith("/"):
            out.append(tok if not os.path.splitext(tok)[1] else os.path.dirname(tok))
    return list(dict.fromkeys(out))[:8]


def read_config(path, hosts, run=subprocess.run):
    """config.mk text of the kit at path: here, else on the first named build host that has it"""
    pats = [os.path.join(path, "config.mk"), os.path.join(path, "gen", "*", "config.mk")]
    for p in pats:
        for f in sorted(glob.glob(p)):
            try:
                with open(f, errors="replace") as fh:
                    return fh.read()
            except OSError:
                pass
    for h in (hosts or [])[:2]:
        if h == "localhost":
            continue
        try:
            r = run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", h, "cat %s/config.mk %s/gen/*/config.mk 2>/dev/null" % (
                shlex.quote(path), shlex.quote(path))], capture_output=True, text=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            continue
        if r.stdout:
            return r.stdout
    return ""


def refusal(d, cmd, hosts=(), die=False, run=subprocess.run):
    """-> why this job is not admitted, or ''"""
    if die or not is_build(cmd):
        return ""
    for k in kit_dirs(d, cmd):
        n = top_layer(read_config(k, hosts, run))
        if n >= hold_from():
            return ("HELD (OWNER 12-08, 124 nm M10/M11): MAX_ROUTING_LAYER = M%d in %s; no new block build up to M%d or above until "
                    "the new tech is promoted. Use M9 or lower, or wait" % (n, k, hold_from()))
    return ""
