#!/usr/bin/env python3
"""stale_kit_tools.py -- STALE-KIT-TOOL (FLEET-FIX 12-17, COORD): a kit keeps its OWN copy of flow tools (grt183_make.sh, failfast_rules.py, ...)
copied when the kit was generated.  run_kit.sh only copies a tool that is MISSING, never one that is STALE, so a kit built from an older source
kit keeps running the old copy: S81-DSDV-PREFLOOR's t3 / t4 / t6 / lepe_nh_mus kits carry the 11-12 grt183_make.sh (19,202 B) while
rt/current has 45,043 B with the 11-21 GRT-0116 retry (epyc8 12-16: a GRT that ended GRT-0116 with a residual of 17 failed instead of retrying).

  stale_kit_tools.py check KIT [KIT ...]     one line per kit-local tool whose md5 differs from the rt copy of the same name:
        STALE-KIT-TOOL grt183_make.sh md5 <kit> != rt <rt> (kit 19202 B, rt 45043 B)
      ADVISORY ONLY: exit 0 whatever it finds; it changes nothing.  Only a file whose NAME also exists in the rt reference directory is compared
      (the reference is <rt>/physical/common_flow beside this script, or $OT_STALE_KIT_REF); a kit-only file is never touched or reported.

  Standalone check on an inactive stage 1 kit before preflight only. The run_kit hook always warns only.
  OT_STALE_KIT_TOOLS=replace   (explicit opt-in, the exact word; anything else = warn only) replaces each stale file ATOMICALLY (a temporary copy in the
      kit dir, then os.replace) and keeps the old one beside it as <name>.stale-<YYYYMMDD> (<name>.stale-<YYYYMMDD>-<HHMMSS> if that exists).
      OT_STALE_KIT_TOOLS_ONLY=a.sh,b.py limits both the report and the replacement to those names.
A kit being changed in the middle of an experiment is the risk this default avoids: it warns loudly, the owner decides.
"""
import hashlib
import os
import re
import shutil
import sys
import time
import tempfile
from pathlib import Path


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def reference_dir(env=None):
    env = os.environ if env is None else env
    given = env.get("OT_STALE_KIT_REF")
    if given:
        return Path(given)
    return Path(__file__).resolve().parents[2] / "physical" / "common_flow"


def resume_reference(env=None):
    """STALE-KIT-TOOL 12-18 (S81-DSDV-PREFLOOR t3: a kit-local kit_resume.py from before #182 made run_kit.sh's in-run `auto` discard a good checkpoint that the rt copy keeps):
    kit_resume.py is shipped from tools/autopilot, not physical/common_flow.  $OT_STALE_KIT_RESUME_REF, else <rt>/tools/autopilot beside this script (not when a test or caller names
    its own OT_STALE_KIT_REF).  Warn only: never replaced.  -> Path | None"""
    env = os.environ if env is None else env
    given = env.get("OT_STALE_KIT_RESUME_REF")
    if given:
        return Path(given)
    if env.get("OT_STALE_KIT_REF"):
        return None
    return Path(__file__).resolve().parent.parent / "autopilot" / "kit_resume.py"


def only_names(env=None):
    env = os.environ if env is None else env
    v = env.get("OT_STALE_KIT_TOOLS_ONLY", "").strip()
    return {n for n in v.split(",") if n} or None


def abc_script(kit, reference):
    """Mirror gen_phys._abc_install for the generated kit recipe. Never execute Make."""
    config = kit / "config.mk"
    if config.is_symlink() or not config.is_file():
        raise OSError("no regular config.mk for ABC recipe")
    try:
        lines = config.read_text().splitlines()
        text = reference.read_text()
    except UnicodeError as exc:
        raise OSError("unreadable ABC recipe or configuration") from exc
    # gen_phys emits flat assignments. Do not infer the effective target in
    # hand-edited Make programs with includes, conditionals or continuations.
    assignment = re.compile(r" *(?:override +)?(?:export +)?[a-zA-Z0-9_]+ *[:+?]?=")
    for line in lines:
        if line.rstrip().endswith(chr(92)):
            raise OSError("continued config.mk line")
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not assignment.match(line) or re.search(r"\$[({]\s*eval\b", line):
            raise OSError("not a flat generated config.mk")
    values = {}
    for key, pattern in (("OT_ABC_RECIPE", "kit"), ("OT_ABC_TARGET_PS", r"[0-9]+(?:\.[0-9]+)?(?:e[+-]?[0-9]+)?")):
        rows = [line for line in lines if key in line and not line.lstrip().startswith("#")]
        match = len(rows) == 1 and re.fullmatch(r"\s*export\s+" + key + r"\s*=\s*(" + pattern + r")\s*", rows[0])
        if not match:
            raise OSError("missing or ambiguous " + key)
        values[key] = match[1]
    target = values["OT_ABC_TARGET_PS"]
    if not 0 < float(target) < float("inf"):
        raise OSError("invalid OT_ABC_TARGET_PS")
    number = float(target)
    if str(int(number) if number.is_integer() else number) != target:
        raise OSError("noncanonical OT_ABC_TARGET_PS")
    text = text.replace("@D@", target)
    return "".join(line for line in text.splitlines(True) if not line.lstrip().startswith("#")).encode()


def stale_tools(kit, ref, only=None, extra=None):
    """-> [(name, kit_md5, rt_md5, kit_bytes, rt_bytes)] for kit-local files whose name exists in ref and whose bytes differ"""
    out = []
    kit, ref = Path(kit), Path(ref)
    try:
        names = sorted(p.name for p in kit.iterdir() if p.is_file() and not p.is_symlink())
    except OSError:
        return out
    for name in names:
        if only is not None and name not in only:
            continue
        r = (extra or {}).get(name) or ref / name
        try:
            if r.is_symlink() or not r.is_file():
                continue
            km, rm = md5(kit / name), md5(r)
            size = r.stat().st_size
            if name == "abc_kit.script":
                try:
                    expected = abc_script(kit, r)
                except OSError:
                    # An unresolved kit still needs attention, even for a raw template copy.
                    out.append((name, km, rm, (kit / name).stat().st_size, size))
                    continue
                rm, size = hashlib.md5(expected).hexdigest(), len(expected)
            if km != rm:
                out.append((name, km, rm, (kit / name).stat().st_size, size))
        except OSError:
            continue
    return out


def replace_atomic(kit, ref, name, now=None):
    """tmp copy of the rt file in the kit dir -> keep the old file as <name>.stale-<date> (hard link, same inode) -> os.replace over the name.
    Returns the kept path.  Raises OSError before the kit file changes if anything before the final os.replace fails."""
    kit, ref = Path(kit), Path(ref)
    now = now or time.localtime()
    keep = kit / ("%s.stale-%s" % (name, time.strftime("%Y%m%d", now)))
    if keep.exists():
        keep = kit / ("%s.stale-%s-%s" % (name, time.strftime("%Y%m%d", now), time.strftime("%H%M%S", now)))
    fd, filename = tempfile.mkstemp(dir=kit, prefix=".%s.stalekit." % name)
    tmp = Path(filename)
    try:
        with os.fdopen(fd, "wb") as dst, (ref / name).open("rb") as src:
            if name == "abc_kit.script":
                dst.write(abc_script(kit, ref / name))
            else:
                shutil.copyfileobj(src, dst)
        shutil.copymode(kit / name, tmp)
        os.link(kit / name, keep)
        os.replace(tmp, kit / name)
    finally:
        if tmp.exists():
            tmp.unlink()
    return keep


def check(kits, env=None, out=print):
    env = os.environ if env is None else env
    ref = reference_dir(env)
    only = only_names(env)
    replace = env.get("OT_STALE_KIT_TOOLS", "") == "replace"
    if not ref.is_dir():
        out("STALE-KIT-TOOL not checked: no rt reference directory %s" % ref)
        return 0
    try:
        empty = not any(ref.iterdir())
    except OSError:
        empty = True
    if empty:      # PR-REVIEW-170: an empty reference directory compared nothing and read as clean
        out("STALE-KIT-TOOL not checked: the rt reference directory %s is empty or unreadable" % ref)
        return 0
    rr = resume_reference(env)
    extra = {"kit_resume.py": rr} if rr else None
    for kit in kits:
        if not Path(kit).is_dir():      # PR-REVIEW-170: a kit path that does not exist (a typo, a moved kit) read as clean
            out("STALE-KIT-TOOL not checked: %s is not a directory" % kit)
            continue
        for name, km, rm, kb, rb in stale_tools(kit, ref, only, extra):
            if name == "abc_kit.script" and km == rm:
                out("STALE-KIT-TOOL abc_kit.script unresolved raw template in %s" % kit)
                continue
            out("STALE-KIT-TOOL %s md5 %s != rt %s (kit %d B, rt %d B) in %s%s" % (name, km, rm, kb, rb, kit,
                                                                                  " (differs from rt; the kit copy may be newer)" if name in (extra or {}) else ""))
            if replace and name in (extra or {}):
                out("STALE-KIT-TOOL %s NOT replaced: warn only (copy it from rt by hand)" % name)
            elif replace:
                try:
                    stage = Path(kit) / "stage"
                    if (env.get("OT_STAGE", "1") != "1" or os.path.lexists(Path(kit) / "signed_parent_source.json")
                            or (os.path.lexists(stage) and (stage.is_symlink() or not stage.is_file() or stage.read_bytes().strip() != b"1"))):
                        out("STALE-KIT-TOOL %s NOT replaced: requires an unsigned stage 1 kit" % name)
                        continue
                    keep = replace_atomic(kit, ref, name)
                    out("STALE-KIT-TOOL %s REPLACED from rt (OT_STALE_KIT_TOOLS=replace); the old copy is kept as %s" % (name, keep))
                except OSError as e:
                    out("STALE-KIT-TOOL %s NOT replaced: %s: %s" % (name, type(e).__name__, e))
    return 0


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if len(a) < 2 or a[0] != "check":
        print(__doc__, file=sys.stderr)
        return 2
    return check(a[1:])


if __name__ == "__main__":
    sys.exit(main())
