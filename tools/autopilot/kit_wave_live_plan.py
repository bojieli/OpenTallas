#!/usr/bin/env python3
"""kit_wave_live_plan.py: for a die, what file does its LIVE pipeline actually read right now, and how does that relate to
the git-tracked design-source files under physical/die_plan/<die>/ in this checkout?

WHY THIS EXISTS (R65/R66, KV3-PV-V4N-M9-GRANT lane, 2026-12-15): three same-day incidents where a physical/die_plan/**.json
PR merged cleanly, passed review, and had ZERO production effect, because kit_wave.json's dies.<die>.plan pointer names a
file somewhere else entirely:
  - PR #7 (S81 hdly-pad-seat) edited physical/die_plan/s81/die_plan.json; the live S81 pipeline read plan_h2_2249.json,
    then (a follow-up found) actually plan_s81_formG2g_nonsvc_1203.json -- a file that was never a git commit at all.
  - PR #9 (KV M9 grant) edited physical/die_plan/qwen_kvsys/plan_of_record/plan_c.json; the live KV pipeline read
    kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_REFLOOR-KV.json instead.

Root cause: a die's live plan/src (kit_wave.json dies.<die>.plan / .src) is a private, per-wave scratch tree, assembled
once (full immutable fork, partial sparse copy, or an ad hoc directory, depending on the lane) and never kept in sync with
origin/main afterward. It may not even correspond to any git commit of this repo (private-spec tooling writes some plan
variants straight to disk inside the scratch tree, bypassing git entirely). The git-tracked physical/die_plan/<die>/ files
are the design SOURCE; they are not necessarily what any running build reads, and there is no mechanical link from "PR
merged to main" to "a die's live pointer moved."

This tool does not fix that (see docs/FLEET.md "Live plan pointers vs. git-tracked design source" for why a full
unification was rejected). It answers the one question a PR author actually needs before believing their die-plan change
did anything: the live pointer's own recorded provenance (dies.<die>.src_sha / plan_sha256, FLEET-WATCH fields already
written by the wave tooling) compared against this checkout's git history.

    python3 -I tools/autopilot/kit_wave_live_plan.py s81 qwen_kvsys
    python3 -I tools/autopilot/kit_wave_live_plan.py --all
    python3 -I tools/autopilot/kit_wave_live_plan.py --all --json

Exit status: 0 when every named die's live plan is git-tracked at HEAD with zero commits behind origin/main on its own
die_plan directory; 1 when any named die is stale, untracked, or unverifiable; 2 on a usage / config-read error.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402  (reused only for CFG_REL-compatible live-config fetch: hub ssh / pushed-config fallback)

REPO_ROOT = Path(__file__).resolve().parents[2]
DIE_PLAN_REL = "physical/die_plan"
HISTORY_CAP = 2000  # cap on rev-list --count style walks so a pathological history can't hang this


def load_live_dies(cfg_text=None, fetch=None):
    """-> (dies_dict, error_or_None). cfg_text overrides for tests; otherwise KW.private_config_text(None), which already
    knows how to read the hub's committed kit_wave.json over ssh (or a host's pushed copy when it cannot ssh outward)."""
    if cfg_text is None:
        fetch = fetch or (lambda: KW.private_config_text(None))
        cfg_text = fetch()
    if not cfg_text or not cfg_text.strip():
        return {}, "could not read the live kit_wave.json (no hub checkout here, hub ssh failed, and no fresh pushed copy)"
    try:
        doc = json.loads(cfg_text)
    except ValueError as e:
        return {}, f"live kit_wave.json did not parse as JSON: {e}"
    dies = doc.get("dies")
    if not isinstance(dies, dict):
        return {}, "live kit_wave.json has no 'dies' object"
    return dies, None


def relpath_under_src(plan, src):
    """plan's path relative to src, or None when plan is not (simply) under src -- some private-spec overrides point a
    plan outside the die's own src tree entirely, which is itself worth flagging rather than guessing at."""
    plan, src = str(plan or ""), str(src or "").rstrip("/")
    if not plan or not src:
        return None
    if plan == src:
        return ""
    if plan.startswith(src + "/"):
        return plan[len(src) + 1:]
    return None


def _git(repo, *args, timeout=30):
    """git -C repo *args -> (rc, stdout, stderr); never raises (git missing / timeout -> rc=-1, stderr carries why)."""
    try:
        p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except (OSError, subprocess.SubprocessError) as e:
        return -1, "", str(e)


def _main_ref(repo, git=_git):
    """the ref this checkout compares staleness against: origin/main if it resolves, else local main, else HEAD's own
    upstream -- never invents a history, just tells the caller when neither exists."""
    for ref in ("origin/main", "main"):
        rc, _, _ = git(repo, "rev-parse", "--verify", "-q", ref)
        if rc == 0:
            return ref
    return None


def commit_info(repo, sha, die_dir=None, git=_git):
    """src_sha -> a dict describing it relative to this checkout's main: existence, ancestry, how many commits (overall
    and touching die_dir specifically) separate it from main, and its own date/subject. Every field is best-effort; a
    missing piece (no sha recorded, sha unreachable here, no main ref) is reported, never raised."""
    out = {"sha": sha, "exists_locally": None, "main_ref": None, "is_ancestor_of_main": None,
           "commits_behind_main": None, "commits_behind_main_on_die_dir": None, "date": None, "subject": None}
    if not sha:
        return out
    rc, _, _ = git(repo, "cat-file", "-e", f"{sha}^{{commit}}")
    out["exists_locally"] = rc == 0
    if rc != 0:
        return out
    rc, text, _ = git(repo, "log", "-1", "--format=%cI%x00%s", sha)
    if rc == 0 and "\x00" in text:
        out["date"], out["subject"] = text.rstrip("\n").split("\x00", 1)
    ref = _main_ref(repo, git)
    out["main_ref"] = ref
    if not ref:
        return out
    rc, _, _ = git(repo, "merge-base", "--is-ancestor", sha, ref)
    out["is_ancestor_of_main"] = rc == 0
    if not out["is_ancestor_of_main"]:
        return out
    rc, text, _ = git(repo, "rev-list", "--count", f"{sha}..{ref}")
    if rc == 0 and text.strip().isdigit():
        out["commits_behind_main"] = min(int(text.strip()), HISTORY_CAP)
    if die_dir:
        rc, text, _ = git(repo, "rev-list", "--count", f"{sha}..{ref}", "--", die_dir)
        if rc == 0 and text.strip().isdigit():
            out["commits_behind_main_on_die_dir"] = min(int(text.strip()), HISTORY_CAP)
    return out


def tracked_history(repo, relpath, git=_git):
    """relpath (repo-relative) -> whether git has ever tracked it (any branch), whether HEAD has it now, and its most
    recent touching commit. relpath=None/'' (plan not simply under src) reports ever_tracked=None rather than guessing."""
    out = {"relpath": relpath, "ever_tracked": None, "at_head": None, "latest_commit": None, "latest_subject": None}
    if relpath is None or relpath == "":
        return out
    rc, text, _ = git(repo, "log", "-1", "--all", "--format=%H%x00%s", "--", relpath)
    out["ever_tracked"] = rc == 0 and bool(text.strip())
    if out["ever_tracked"] and "\x00" in text:
        out["latest_commit"], out["latest_subject"] = text.rstrip("\n").split("\x00", 1)
    rc, _, _ = git(repo, "cat-file", "-e", f"HEAD:{relpath}")
    out["at_head"] = rc == 0
    return out


def tracked_at_src_sha(repo, relpath, sha, git=_git):
    """-> True/False/None: was relpath present in the tree at src_sha (content not compared -- see module docstring on
    why blob-level hashing was left out: some of these plan files are hundreds of MB)."""
    if not relpath or not sha:
        return None
    rc, _, _ = git(repo, "cat-file", "-e", f"{sha}:{relpath}")
    return rc == 0


def die_report(die, d, repo, git=_git):
    d = d or {}
    plan, src, gen_host = d.get("plan"), d.get("src"), d.get("gen_host")
    src_sha, plan_sha256 = d.get("src_sha"), d.get("plan_sha256")
    rel = relpath_under_src(plan, src)
    die_dir = f"{DIE_PLAN_REL}/{die}"
    rep = {
        "die": die, "live_plan": plan, "live_src": src, "gen_host": gen_host,
        "recorded_src_sha": src_sha, "recorded_plan_sha256": plan_sha256,
        "plan_relpath_under_src": rel,
        "commit": commit_info(repo, src_sha, die_dir=die_dir, git=git),
        "git_history": tracked_history(repo, rel, git=git),
    }
    rep["tracked_at_src_sha"] = tracked_at_src_sha(repo, rel, src_sha, git=git)
    rep["verdict"], rep["why"] = _verdict(rep)
    return rep


def _verdict(rep):
    gh, ci = rep["git_history"], rep["commit"]
    if rep["plan_relpath_under_src"] is None:
        return "UNVERIFIABLE", "live plan is not under live src (not a simple prefix); inspect by hand"
    if gh["ever_tracked"] is False:
        return "NOT-GIT-TRACKED", (
            "the live plan file was never a git commit in this repo at any point -- a physical/die_plan PR cannot reach "
            "it by any amount of merging; it was written directly into the scratch tree by private-spec/refloor tooling")
    if not rep["recorded_src_sha"]:
        return "NO-PROVENANCE", "kit_wave.json records no src_sha for this die; staleness cannot be assessed at all"
    if ci["exists_locally"] is False:
        return "SHA-UNREACHABLE", f"src_sha {rep['recorded_src_sha']} is not reachable from this checkout (shallow clone, or a commit never merged to main)"
    if ci["is_ancestor_of_main"] is False:
        return "SHA-OFF-MAIN", f"src_sha {rep['recorded_src_sha']} exists here but is not an ancestor of {ci['main_ref']} (built from a side branch)"
    behind = ci.get("commits_behind_main_on_die_dir")
    if behind:
        return "STALE", (f"{behind} commit(s) touching {DIE_PLAN_REL}/{rep['die']}/ have landed on {ci['main_ref']} since "
                          f"this die's live src was pinned at {rep['recorded_src_sha'][:12]} ({ci.get('date', '?')}); "
                          f"none of them can have reached the live pipeline yet")
    if gh["at_head"] is False:
        return "RENAMED-OR-REMOVED", "tracked historically but not present at HEAD under this path; the live pointer outlived the file's git path"
    return "OK", "live plan is git-tracked, present at HEAD, and no die_plan commits have landed since its src_sha was pinned"


def format_report(rep, verbose=False):
    lines = [f"DIE {rep['die']}: {rep['verdict']} -- {rep['why']}",
             f"  live plan : {rep['live_plan']}  (gen_host {rep['gen_host']})",
             f"  live src  : {rep['live_src']}"]
    rel = rep["plan_relpath_under_src"]
    if rel is not None:
        lines.append(f"  git path  : {DIE_PLAN_REL}/{rep['die']}/... -> {rel!r} "
                      f"(ever tracked: {rep['git_history']['ever_tracked']}, at HEAD: {rep['git_history']['at_head']})")
    ci = rep["commit"]
    if rep["recorded_src_sha"]:
        lines.append(f"  src_sha   : {rep['recorded_src_sha']} ({ci.get('date') or 'date unknown'}) "
                      f"ancestor-of-{ci.get('main_ref') or '?'}: {ci.get('is_ancestor_of_main')}")
    if verbose and rep["recorded_plan_sha256"]:
        lines.append(f"  plan sha256 (as last read live): {rep['recorded_plan_sha256']}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dies", nargs="*", help="die name(s) to check; default is every die in the live config")
    ap.add_argument("--all", action="store_true", help="explicit alias for 'every die' (same as passing none)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("-v", "--verbose", action="store_true")
    ap.add_argument("--repo", default=str(REPO_ROOT), help="git checkout to compare against (default: this repo)")
    a = ap.parse_args(argv)

    dies, err = load_live_dies()
    if err:
        print(f"kit_wave_live_plan: {err}", file=sys.stderr)
        return 2
    names = a.dies or sorted(dies)
    missing = [n for n in names if n not in dies]
    if missing:
        print(f"kit_wave_live_plan: not in the live config: {', '.join(missing)} (live dies: {', '.join(sorted(dies))})",
              file=sys.stderr)
        return 2

    reports = [die_report(n, dies[n], a.repo) for n in names]
    if a.json:
        print(json.dumps(reports, indent=2, sort_keys=True))
    else:
        print("\n\n".join(format_report(r, verbose=a.verbose) for r in reports))
    return 1 if any(r["verdict"] != "OK" for r in reports) else 0


if __name__ == "__main__":
    sys.exit(main())
