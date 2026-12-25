#!/usr/bin/env python3
"""PreToolUse hook (FLEET-OPS-R, COORD 11-17): refuse a raw recursive rm / find -delete / rmtree on /srv/opentallas-scratch*.
Deletion goes through ot-delete (ot_delete_guard).  Exit 2 + message = blocked; anything else passes.  Install in ~/.claude/settings.json next to block-pkill.py."""
import json, os, re, sys

SCRATCH = r"/srv/opentallas-scratch[0-9]*"
RM_R = re.compile(r"(?:^|[;&|(`\x27\x22\s])(?:sudo\s+)?(?:/bin/|/usr/bin/)?rm\s+(?:[^;&|\n]*?\s)?(?:-[a-zA-Z]*[rR][a-zA-Z]*|--recursive)(?=\s)[^;&|\n]*" + SCRATCH)
FIND_DEL = re.compile(r"\bfind\s+[^;&|\n]*" + SCRATCH + r"[^;&|\n]*\s-delete\b")
RMTREE = re.compile(r"rmtree\([^)]*" + SCRATCH)


GIT_CLONE = re.compile(r"\bgit\s+(?:-C\s+\S+\s+)?clone\b[^;&|\n]*" + SCRATCH)
GIT_WT = re.compile(r"\bgit\s+(?:-C\s+\S+\s+)?worktree\s+add\b[^;&|\n]*" + SCRATCH)
SAFE_FLAGS = re.compile(r"--filter|--sparse|--depth|--no-checkout|--bare|--mirror|--reference|ot-lane-clone")


def raw_full_checkout(cmd):
    """a `git clone` / `git worktree add` into scratch that is not sparse / filtered / shallow / bare = a raw ~49 GB checkout (COORD FABLE-FLOW-0700 (3))"""
    return any((rx.search(seg) and not SAFE_FLAGS.search(seg)) for seg in re.split(r"[;&|\n]", cmd) for rx in (GIT_CLONE, GIT_WT))


DOCKER_PRUNE_ALL = re.compile(r"\bdocker\s+(?:image|system)\s+prune\b[^;&|\n]*\s(?:-[a-zA-Z]*a[a-zA-Z]*|--all)\b")


# COORD 12-04 (a lane's `cd /srv/opentallas-scratch.../x && rm -r out` passed: no scratch root in the rm itself): relative operands of `rm -r` / `find -delete`
# are resolved against the hook's cwd and any literal `cd` earlier in the command.  A cd / operand with a variable or glob-led value stays unknown (passes, as before).
PREFIX_WORDS = {"sudo", "-n", "then", "do", "else", "nice", "env", "command", "exec", "time"}


def _join(cur, path):
    if not path or path[0] in "$~*?{" or "$(" in path:
        return None
    if path.startswith("/"):
        return os.path.normpath(path)
    return os.path.normpath(os.path.join(cur, path)) if cur else None


def _in_scratch(path):
    return bool(path) and re.match(SCRATCH + r"(/|$)", path) is not None


def relative_delete(cmd, cwd=""):
    """True when a recursive rm / find -delete with a RELATIVE operand resolves into a scratch root"""
    cur, stack = cwd or None, []
    for seg in re.split(r"(\|\||&&|[;&|\n()`])", cmd):
        if seg == "(":
            stack.append(cur)
        elif seg == ")":
            cur = stack.pop() if stack else cur
        raw = seg.split()
        words = [w.strip("\x27\x22") for w in raw]
        for i, w in enumerate(words):
            # a command word: first of the segment, after a prefix word, or opening a quoted remote / sh -c string
            if not (i == 0 or words[i - 1] in PREFIX_WORDS or raw[i][:1] in "\x27\x22"):
                continue
            rest = words[i + 1:]
            if w == "cd":
                args = [a for a in rest if not a.startswith("-")]
                cur = _join(cur, args[0]) if args else None
            elif w in ("rm", "/bin/rm", "/usr/bin/rm"):
                flags = [a for a in rest if a.startswith("-")]
                if any(a == "--recursive" or re.match(r"-[a-zA-Z]*[rR]", a) for a in flags):
                    if any(_in_scratch(_join(cur, a)) for a in rest if a and not a.startswith(("-", "/", ">", "2>"))):
                        return True
            elif w == "find" and "-delete" in rest:
                starts = []
                for a in rest:
                    if a.startswith(("-", "!", "\\")):
                        break
                    starts.append(a)
                if any(_in_scratch(_join(cur, a)) for a in (starts or ["."]) if not a.startswith("/")):
                    return True
    return False


def blocked(cmd, cwd=""):
    if DOCKER_PRUNE_ALL.search(cmd):
        return True
    if raw_full_checkout(cmd):
        return True
    if relative_delete(cmd, cwd):
        return True
    if "ot-delete" in cmd.split() and not RM_R.search(cmd):
        return False
    return bool(RM_R.search(cmd) or FIND_DEL.search(cmd) or RMTREE.search(cmd))


def main():
    try:
        d = json.load(sys.stdin)
    except Exception:
        return 0
    cmd = str((d.get("tool_input") or {}).get("command", ""))
    if blocked(cmd, str(d.get("cwd", ""))):
        if DOCKER_PRUNE_ALL.search(cmd):
            print("BLOCKED: `docker image/system prune -a` removes flow images (epyc7 lost asap7lock-grtoff). Use tools/fleet/ot-docker-prune.", file=sys.stderr)
            return 2
        print("BLOCKED: raw recursive delete on /srv/opentallas-scratch*. Use `ot-delete TREE...` (ot_delete_guard: protected / live trees are skipped, "
              "whole trees only, df before/after).", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
