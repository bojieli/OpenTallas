#!/usr/bin/env python3
"""kit_link_same.py: replace byte-identical step databases inside ONE kit by hard links (COORD / FLEET 12-25: disk decides how many kits can route).

  kit_link_same.py KIT              dry run: list the pairs, their sha256 and the saving; changes nothing
  kit_link_same.py KIT --apply      link them; KIT/run/step_links.jsonl gets a line per pair before ("planned") and after ("linked" or "undone")
  kit_link_same.py KIT --split      give every linked copy a file of its own again

The flow copies the last database of four stages to the stage's name (ORFS Makefile, do-copy).  Only these pairs are linked, and only once the step that
reads the copy has finished:
  2_4_floorplan_pdn = 2_floorplan (after 3_3)   3_5_place_dp = 3_place (after 4_1)   4_1_cts = 4_cts (after 5_1)   5_3_fillcell = 5_route (after 6_final)
Why no third identical file (3_1, 3_2, 6_1): a step that writes with OpenROAD's Tcl write_db (or Design.writeDb) writes a new file and renames it (measured 12-25), so a
rerun step leaves the linked partner alone; the flow's copy steps are `cp`, which overwrites the file in place, and every other name of it changes too.  In a pair
the copy is only written after its source was replaced, when nothing else shares the file.  A 5_3 that is itself a copy of 5_2 is left alone for the same reason.
NOT safe on a linked kit: whatever writes into an existing file.  Python's odb.write_db does (measured in ot4, ot5, ot6; many repair tools in tools/die_plan use it), and
so do cp and open(.., "r+"): with 5_route they change 5_3_fillcell too.  Before such a tool writes over a step database of a linked kit, run --split.  The links
are not made read-only: the flow's own cp would then fail when a step is run again.
COUNT's keep list (keep_dbs.py, the copy ot-delete uses): a database on it is never linked, released or not, because two copies would become one.  Without a list, or with
one that is damaged or too old, --apply is refused.
Refused, the whole kit: a keep marker (.keep_stage_odbs too) or .fork.json over or in the results, a hold entry over or in them (paths.d), an eco input, a file of the kit open in any process, the kit named in a command line, the kit
(or a writable folder around it) mounted into a container, a job of ot-run.job.json still running, any of this unreadable.  A waiting process that names the kit
through a symbolic link is only recognised when this tool is called with that same name.  Refused, the pair: a symbolic
link, another file system, a file with further links, different sizes or sha256, the reading step not finished.
make must see no difference: `make -n finish` in the kit's image, before and after; if the output changes, the copy is restored as a file of its own.
Both files are hashed again directly before the link.  The new link gets a temporary name and is renamed over the copy, so the name never vanishes; nothing is
deleted otherwise, and no permission or time of the source changes.  The copy takes over the source's (earlier) time."""
import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import keep_dbs  # noqa: E402
import keep_markers  # noqa: E402

# (source, copy, the step's database that shows the copy was read, a database the source must differ from)
PAIRS = (("2_4_floorplan_pdn", "2_floorplan", "3_3_place_gp", None), ("3_5_place_dp", "3_place", "4_1_cts", None),
         ("4_1_cts", "4_cts", "5_1_grt", None), ("5_3_fillcell", "5_route", "6_final", "5_2_route"))
RECORD = "run/step_links.jsonl"
TMP = ".link_same_tmp"
SPARE = 5 << 30                                      # free space --split leaves on the disk
HOLDS = os.path.expanduser("~/.local/state/ot-input-holder/paths.d")
IMAGE = "openroad/orfs:asap7lock-ot6"


class Refused(Exception):
    pass


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 23), b""):
            h.update(b)
    return h.hexdigest()


def key(path):
    """what must not change while we look: file, size, times, number of names"""
    s = os.lstat(path)
    return s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_nlink


def inside(path, folder):
    return path == folder or path.startswith(folder.rstrip("/") + "/")


def users(kit, proc="/proc", me=None, name=None):
    """[why] processes that have something of the kit open, sit in it or name it; processes of other users show their command line only"""
    out, mine = [], {os.getpid(), os.getppid()} if me is None else set(me)
    word = re.compile("(?:" + "|".join(re.escape(n) for n in sorted({kit, name or kit})) + r")(?![\w.-])")
    for p in os.listdir(proc):
        if not p.isdigit() or int(p) in mine:
            continue
        d = os.path.join(proc, p)
        try:
            with open(d + "/cmdline", "rb") as f:
                cmd = f.read().replace(b"\0", b" ").decode(errors="replace")
        except (FileNotFoundError, ProcessLookupError):
            continue
        if word.search(cmd):
            out.append("process %s names the kit: %s" % (p, cmd[:120]))
            continue
        names = [d + "/cwd", d + "/root"]
        try:
            names += [d + "/fd/" + x for x in os.listdir(d + "/fd")]
        except (PermissionError, FileNotFoundError, ProcessLookupError):
            pass
        for n in names:
            try:
                t = os.readlink(n)
            except OSError:
                continue
            if inside(t.replace(" (deleted)", ""), kit):
                out.append("process %s has %s open: %s" % (p, t, cmd[:80]))
                break
        else:
            try:
                with open(d + "/maps", errors="replace") as f:
                    if any(kit + "/" in ln for ln in f):
                        out.append("process %s maps a file of the kit: %s" % (p, cmd[:80]))
            except OSError:
                pass
    return out


def run(cmd, timeout=300):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=timeout)


def mounts(kit, run=run):
    """[why] running containers with the kit, a part of it or a writable folder around it"""
    p = run(["docker", "ps", "-q"])
    if p.returncode:
        raise Refused("docker cannot be asked for its containers: " + p.stderr.strip()[:200])
    ids, out = p.stdout.split(), []
    if not ids:
        return out
    p = run(["docker", "inspect", "--format", '{{.Name}}\t{{.State.Running}}\t{{json .Mounts}}', *ids])
    rows = [ln.split("\t", 2) for ln in p.stdout.splitlines() if ln.strip()]
    if len(rows) != len(ids):                           # one ended meanwhile: ask once more, then give up
        alive = run(["docker", "ps", "-q"]).stdout.split()
        if set(alive) - {i for i in ids} or len(rows) < len(set(alive) & set(ids)):
            raise Refused("the containers changed while they were read, repeat")
    for name, _on, js in rows:
        for m in json.loads(js):
            s = os.path.realpath(m.get("Source") or "/nonexistent")
            if inside(s, kit) or (m.get("RW", True) and inside(kit, s)):
                out.append("container %s has %s mounted" % (name.strip("/"), s))
    return out


def job(kit, run=run):
    """[why] the kit's ot-run job if it is not over"""
    f = Path(kit) / "ot-run.job.json"
    if not f.exists():
        return []
    j = json.loads(f.read_text())
    unit = str(j.get("unit") or "")
    if not re.fullmatch(r"[\w.@-]+", unit):
        raise Refused("ot-run.job.json names no readable unit")
    p = run(["systemctl", "--user", "is-active", unit])
    state = p.stdout.strip()
    if state not in ("inactive", "failed", "unknown"):
        return ["job %s is %s" % (unit, state or "not readable: " + p.stderr.strip()[:120])]
    return []


def held(kit, results, holds=HOLDS):
    """[why] a keep marker over the results or in them, a line of the input holder's lists over or in them, an eco input"""
    out = []
    for hits, err in (keep_markers.above(str(results)), keep_markers.below(str(results))):
        if err:
            raise Refused("keep markers cannot be told: " + str(err)[:200])
        out += ["keep marker " + h for h in hits]
    if "/eco/in/" in str(results) + "/":
        out.append("the kit is an eco input")
    lists = sorted(Path(holds).glob("*.txt"))
    if not lists:
        raise Refused("no hold list in %s: what is held here cannot be told" % holds)
    for f in lists:
        for ln in f.read_text(errors="replace").splitlines():
            x = ln.partition("\t")[0].strip().rstrip("/")
            if x.startswith("/") and any(inside(str(results), y) or inside(y, str(results)) for y in {x, os.path.realpath(x)}):
                out.append("hold entry %s (%s)" % (x, f.name))
    return out


def busy(kit, results, run=run, proc="/proc", me=None, holds=HOLDS, name=None):
    return held(kit, results, holds) + users(kit, proc, me, name) + job(kit, run) + mounts(kit, run)


def keep_list():
    """({sha: unit} of COUNT's keep list or None, why it can't be used or None).  Releases don't count: they are for single paths, and the database stays on the list"""
    rows, _released, bad = keep_dbs.load()
    if bad or not rows:
        return None, bad or "the keep list is empty"
    return {x: u for x, (_size, u) in rows.items()}, None


def record(kit, state, a, b, **more):
    with open(os.path.join(kit, RECORD), "a") as g:
        g.write(json.dumps(dict(at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), host=os.uname().nodename, state=state, source=str(a), copy=str(b), **more)) + "\n")
        g.flush()
        os.fsync(g.fileno())


def make_plan(kit, variant, run=run, image=IMAGE):
    """what make would do to finish the kit, read only"""
    p = run(["docker", "run", "--rm", "--network", "none", "--user", "%d:%d" % (os.getuid(), os.getgid()), "-e", "HOME=/tmp", "-v", kit + ":/work:ro",
             "-w", "/OpenROAD-flow-scripts/flow", image, "bash", "-c",
             "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; make -n --no-print-directory DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run "
             "FLOW_VARIANT=%s finish" % variant])
    if p.returncode or "Error" in p.stderr:
        raise Refused("make -n gives no answer for this kit: " + (p.stderr or p.stdout).strip()[-300:])
    return p.stdout


def results_of(kit):
    d = [p for p in Path(kit).glob("run/results/*/*/*") if p.is_dir()]
    if len(d) != 1:
        raise Refused("%d result folders in run/results, expected one" % len(d))
    return d[0]


def candidates(results):
    """[(source, copy)] that may be linked, [note] for the rest"""
    out, notes = [], []
    for s, c, read_by, other in PAIRS:
        a, b, r = (results / (x + ".odb") for x in (s, c, read_by))
        if not (os.path.lexists(a) and os.path.lexists(b)):
            continue
        ka, kb = os.lstat(a), os.lstat(b)
        if not (stat.S_ISREG(ka.st_mode) and stat.S_ISREG(kb.st_mode)):
            notes.append("%s: not two plain files" % c)
        elif (ka.st_dev, ka.st_ino) == (kb.st_dev, kb.st_ino):
            notes.append("%s: already the same file as %s" % (c, s))
        elif ka.st_dev != kb.st_dev:
            notes.append("%s: another file system than %s" % (c, s))
        elif ka.st_nlink != 1 or kb.st_nlink != 1:
            notes.append("%s: one of the two has further links" % c)
        elif not ka.st_size or ka.st_size != kb.st_size:
            notes.append("%s: not the same size as %s" % (c, s))
        elif not r.is_file() or not r.stat().st_size or r.stat().st_mtime_ns < kb.st_mtime_ns:
            notes.append("%s: %s, the step that reads it, has not finished" % (c, read_by))
        elif ka.st_mtime_ns > kb.st_mtime_ns:
            notes.append("%s: older than %s, make would copy it again" % (c, s))
        else:
            x = results / (other + ".odb") if other else None
            if x is not None and (not x.is_file() or (x.stat().st_size == ka.st_size and sha(x) == sha(a))):
                notes.append("%s: %s is itself a copy of %s, or that can't be told" % (c, s, other))
            else:
                out.append((a, b))
    return out, notes


def link(a, b):
    """b becomes a second name of a; b's name never vanishes.  -> what is needed to undo it"""
    old = os.lstat(b)
    tmp = b.with_name(b.name + TMP)
    if os.path.lexists(tmp):
        if not os.path.samestat(os.lstat(tmp), os.lstat(a)):
            raise Refused("%s exists and is not ours" % tmp)
    else:
        os.link(a, tmp, follow_symlinks=False)
    if not os.path.samestat(os.lstat(tmp), os.lstat(a)):
        raise Refused("%s is not the file it should be" % tmp)
    os.replace(tmp, b)
    return old


def undo(a, b, old):
    """b as a file of its own again, with its old times and rights"""
    tmp = b.with_name(b.name + TMP)
    shutil.copyfile(a, tmp)
    os.chmod(tmp, stat.S_IMODE(old.st_mode))
    os.utime(tmp, ns=(old.st_atime_ns, old.st_mtime_ns))
    os.replace(tmp, b)


def opened(kit, run, proc, me, holds):
    """(real path, given path, result folder) of an idle kit"""
    name, kit = os.path.abspath(kit), os.path.realpath(kit)
    if not os.path.isfile(kit + "/config.mk"):
        raise Refused("no config.mk in %s: not a kit" % kit)
    results = results_of(kit)
    if results.is_symlink() or os.path.realpath(results) != str(results):
        raise Refused("the result folder is reached through a symbolic link")
    why = busy(kit, results, run, proc, me, holds, name)
    if why:
        raise Refused("; ".join(why[:5]) + (" (and %d more)" % (len(why) - 5) if len(why) > 5 else ""))
    return kit, name, results


def split(kit, run=run, proc="/proc", me=None, say=print, holds=HOLDS):
    """every linked copy is a file of its own again, with the time it had"""
    kit, _name, results = opened(kit, run, proc, me, holds)
    times, f, n = {}, Path(kit) / RECORD, 0
    for ln in f.read_text().splitlines() if f.exists() else []:
        q = json.loads(ln)
        if "copy_mtime_ns_before" in q:
            times[os.path.basename(q["copy"])] = q["copy_mtime_ns_before"]
    for s, c, _read_by, _other in PAIRS:
        a, b = results / (s + ".odb"), results / (c + ".odb")
        if not (a.is_file() and b.is_file() and not b.is_symlink() and os.path.samefile(a, b)):
            continue
        old = os.lstat(b)
        if shutil.disk_usage(results).free < old.st_size + SPARE:
            raise Refused("not enough free space for a second %s" % b.name)
        undo(a, b, SimpleNamespace(st_mode=old.st_mode, st_atime_ns=old.st_atime_ns, st_mtime_ns=times.get(b.name, old.st_mtime_ns)))
        if sha(a) != sha(b):
            raise Refused("%s differs from %s after the copy" % (b.name, a.name))
        record(kit, "split", a, b)
        n += 1
    say("SPLIT %s: %d copy(ies) are files of their own again" % (kit, n))
    return n


def work(kit, apply=False, image=IMAGE, run=run, proc="/proc", me=None, say=print, holds=HOLDS, keep=keep_list):
    kit, name, results = opened(kit, run, proc, me, holds)
    kept, bad = keep()
    if bad:
        if apply:
            raise Refused("COUNT's keep list can't be used: " + bad)
        say("  note        COUNT's keep list can't be used (%s): --apply would be refused, and pairs on the list aren't marked here" % bad)
    pairs, notes = candidates(results)
    for n in notes:
        say("  left alone  " + n)
    todo = []
    for a, b in pairs:
        ka, kb = key(a), key(b)
        x, y = sha(a), sha(b)
        if (key(a), key(b)) != (ka, kb):
            raise Refused("%s or %s changed while it was read" % (a.name, b.name))
        if x != y:
            say("  left alone  %s: same size as %s, different content" % (b.name, a.name))
            continue
        if kept and x in kept:
            say("  left alone  %s: on COUNT's keep list (%s, %s)" % (b.name, kept[x] or "?", x[:12]))
            continue
        say("  identical   %s = %s  %.2f GB  %s" % (b.name, a.name, ka[2] / 1e9, x))
        todo.append((a, b, ka, kb, x))
    saved = sum(t[2][2] for t in todo)
    if not apply:
        say("DRY-RUN %s: %d pair(s), %.2f GB could be saved" % (kit, len(todo), saved / 1e9))
        return dict(kit=kit, pairs=len(todo), bytes=saved, linked=0)
    if not todo:
        say("NOTHING-TO-LINK %s" % kit)
        return dict(kit=kit, pairs=0, bytes=0, linked=0)
    variant = results.name
    before, done = make_plan(kit, variant, run, image), []
    try:
        for a, b, ka, kb, x in todo:
            if sha(a) != x or sha(b) != x or (key(a), key(b)) != (ka, kb):
                raise Refused("%s or %s changed before the link" % (a.name, b.name))
            why = busy(kit, results, run, proc, me, holds, name)
            if why:
                raise Refused("; ".join(why[:3]))
            kept, bad = keep()                             # the list is written every few minutes: ask again
            if bad or x in kept:
                raise Refused("COUNT's keep list: " + (bad or "%s has come onto it" % x[:12]))
            old = os.lstat(b)
            record(kit, "planned", a, b, size=old.st_size, sha256=x, inode_before=old.st_ino, copy_mtime_ns_before=old.st_mtime_ns)
            done.append((a, b, link(a, b), x))
        if make_plan(kit, variant, run, image) != before:
            raise Refused("make would do something else after the links")
    except BaseException as e:
        for a, b, old, _x in reversed(done):
            undo(a, b, old)
        for a, b, _old, x in done:                         # only now: a full disk must not keep a link from being taken back
            record(kit, "undone", a, b, sha256=x)
        say("UNDONE %s: %d link(s) taken back (%s)" % (kit, len(done), e))
        raise
    for a, b, old, x in done:
        record(kit, "linked", a, b, size=old.st_size, sha256=x, inode_before=old.st_ino, inode_now=os.lstat(b).st_ino, copy_mtime_ns_before=old.st_mtime_ns)
    say("LINKED %s: %d pair(s), %.2f GB saved" % (kit, len(done), saved / 1e9))
    return dict(kit=kit, pairs=len(todo), bytes=saved, linked=len(done))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("kit")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--apply", action="store_true")
    g.add_argument("--split", action="store_true", help="give every linked copy a file of its own again")
    p.add_argument("--image", default=IMAGE, help="the image this kit's flow runs in (for make -n)")
    a = p.parse_args(argv)
    try:
        split(a.kit) if a.split else work(a.kit, a.apply, a.image)
    except (Refused, OSError, ValueError, subprocess.SubprocessError) as e:
        print("REFUSED %s: %s" % (a.kit, e))
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
