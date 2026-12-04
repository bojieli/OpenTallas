#!/usr/bin/env python3
"""NETPIPE kit-flow hook (NETPIPE/FLOW 2026-12-03).  Stdlib only; the insertion itself is netpipe_run.sh KITDIR MODE OUTDIR.

Opt-in OT_NETPIPE = 1 (post: after placement, before CTS, when the measured propagated post-place TT setup is below the target or
the type already failed setup) | pre (also before global placement); unset / 0 = nothing differs.  After a pass whose CTS / GRT /
routed TT setup is below the target the kit is run again from CTS on a new placed DB (mode iter), bounded by NP_MAXITER.  No gate
of its own: a tool failure keeps the original DB and the flow goes on.

No gain, no change: netpipe.odb is swapped in only if the kit's own measurement shows a better TNS or fewer failing
endpoints (post: on netpipe.odb before the swap; iter: against the previous pass at the same stage, else the previous DB is
restored and rebuilt).  Rows NO-GAIN in netpipe_iters.tsv carry both measurements.

Existing rules it keeps: a placed DB netpipe changed never enters detailed route without a rendered-review verdict naming its
sha256 (netpipe_odb=) in hub lanes/GEOM-REVIEW.md -- a route goal runs through GRT, then stops (WAIT-VISUAL-NETPIPE, exit 78).
The post-place setup stop: with netpipe on the kit enters post mode first; a netpiped DB still below the stop goes on to CTS only
if its failing set shrank, else the stop ends the kit with netpipe_residue.json.

Kit files: netpipe.conf (settings), np_tools/ (this tool and the die_plan files it uses), netpipe/ (tool outputs, run.json,
iter<N>/ = every earlier pass's reports and markers), netpipe_iters.tsv (measured wns / tns / failing count per stage and pass),
results base: <stage>.pre_netpipe.odb = the original DB, netpipe records; <stage>.sdc carries "# OT_NETPIPE_APPLIED".
"""
import argparse
import filecmp
import glob
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
MARK = "# NETPIPE-HOOK"
APPLIED = "# OT_NETPIPE_APPLIED"
STAGE_GOALS = ("place", "cts", "grt", "route", "finish")
ITER_GOALS = ("cts", "grt", "route", "finish")
RECORDS = ("netpipe_lag.json", "EQUIVALENCE_PENDING.json", "netpipe_report.json", "netpipe_residue.json", "cut_response.json", "cert.json")
DIE_PLAN_FILES = ("autoclose*", "tt_setup_repair.tcl", "tt_path_dump.tcl", "loop_strip.tcl", "postplace_setup_stop.py")
STAGE_DB = {"place": "3_place.odb", "cts": "4_cts.odb", "grt": "5_1_grt.odb"}
PATH_N = 20000
RESUME_ALIAS = {"finish": "route"}
VISUAL_ACCEPT = ("GOOD", "OK", "ISSUES-ACCEPT")                  # kit_wave.VISUAL_ACCEPT
DEFAULTS = {"mode": "post", "target_ps": -42.0, "maxiter": 3, "prior_fail": False, "guard_ps": None, "request": None}


def image():
    return os.environ.get("OT_ORFS_IMAGE") or "openroad/orfs:asap7lock"


def log(msg):
    print("NETPIPE " + msg, flush=True)


def mode_of(value):
    v = str(value if value is not None else "").strip().lower()
    if v in ("", "0", "off"):
        return "off"
    if v in ("1", "post"):
        return "post"
    if v == "pre":
        return "pre"
    raise ValueError("OT_NETPIPE=%r (0 | 1 | pre)" % value)


def read_json(path, default=None):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_text(path, text):
    """new inode, never in place: stage files of a resumed kit are hard links to an earlier attempt"""
    tmp = "%s.np_tmp" % path
    with open(tmp, "w") as f:
        f.write(text)
    os.replace(tmp, path)


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    write_text(path, json.dumps(obj, indent=1, sort_keys=True) + "\n")


def read_text(path):
    try:
        with open(path, errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def conf_from_env(env, base=None):
    c = dict(DEFAULTS, **(base or {}))
    if env.get("OT_NETPIPE", "").strip():
        c["mode"] = mode_of(env["OT_NETPIPE"])
    for key, name, cast in (("target_ps", "NP_TARGET_PS", float), ("guard_ps", "NP_GUARD_PS", float), ("maxiter", "NP_MAXITER", int)):
        if env.get(name, "").strip():
            c[key] = cast(env[name])
    if env.get("OT_NETPIPE_PRIOR_FAIL", "").strip() == "1":
        c["prior_fail"] = True
    return c


# ------------------------------------------------------------------------------------------------ opt-in: runner patch, install
def patch_runner(text):
    """run_kit.sh text -> the same runner with two NETPIPE blocks, both host level (the netpipe tool starts its own containers):
    after the arguments are read (place, insert, then the runner restarts itself), and before the final exit (records, iteration).
    Idempotent; both blocks test K/netpipe.conf, so a kit beside it without that file runs as before."""
    if MARK in text:
        return text
    lines = text.splitlines(True)
    head = [i for i, ln in enumerate(lines) if ln.startswith('K=$(cd "$1" && pwd); GOAL=')]
    ends = [i for i, ln in enumerate(lines) if ln.rstrip("\n") == "exit $rc"]
    if len(head) != 1 or not ends or head[0] >= ends[-1]:
        raise ValueError("netpipe: runner not recognised (argument line 'K=...; GOAL=' / final 'exit $rc')")
    again = 'exec env -u NP_ROUTE_GOAL OT_RESUME=0 bash "$0" "$K" "%s" "$MEM" "$CPUS"'
    guard = 'if [ -f "$K/netpipe.conf" ] && [ -z "${OT_NETPIPE_INNER:-}" ]; then bash "$K/np_tools/netpipe/netpipe_kit_hook.sh" '
    lines[ends[-1]:ends[-1]] = [
        MARK + " end: records; exit 100 = run again (iteration, or route after review); 102 = WAIT-VISUAL before detailed route\n",
        guard + 'end "$K" "$GOAL" "$rc" "${SO:-}"; npe=$?; [ $npe != 100 ] || ' + again % "${NP_ROUTE_GOAL:-$GOAL}" + '; [ $npe != 102 ] || exit 78; fi\n']
    lines[head[0] + 1:head[0] + 1] = [
        MARK + " pre-run: place if needed, insert before CTS (100 = restart); 101 = placed DB changed and not reviewed: stop after GRT\n",
        guard + 'pre-run "$K" "$GOAL" "$MEM" "$CPUS" "$0"; npr=$?; [ $npr != 100 ] || ' + again % "$GOAL" +
        '; if [ $npr = 101 ]; then export NP_ROUTE_GOAL=$GOAL; GOAL=grt; npr=0; else unset NP_ROUTE_GOAL; fi; [ $npr = 0 ] || exit $npr; fi\n']
    return "".join(lines)


def install(kit, conf, src=HERE):
    """tools + netpipe.conf into the kit.  Raises when the inserter is not there (an opt-in must not silently do nothing)."""
    if not os.path.isfile(os.path.join(src, "netpipe_run.sh")):
        raise ValueError("netpipe: %s/netpipe_run.sh is missing" % src)
    dst = os.path.join(kit, "np_tools", "netpipe")
    shutil.copytree(src, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "test_*"))
    dp = os.path.join(kit, "np_tools", "die_plan")
    os.makedirs(dp, exist_ok=True)
    for pat in DIE_PLAN_FILES:
        for f in glob.glob(os.path.join(src, "..", "die_plan", pat)):
            shutil.copy(f, dp)
    for f in ("tt_setup_repair.tcl", "tt_path_dump.tcl", "loop_strip.tcl"):       # the measure step; no flow flag is added
        if os.path.isfile(os.path.join(dp, f)) and not os.path.exists(os.path.join(kit, f)):
            shutil.copy(os.path.join(dp, f), os.path.join(kit, f))
    write_json(os.path.join(os.path.abspath(kit), "netpipe.conf"), conf)
    open(os.path.join(kit, ".keep_stage_odbs"), "a").close()                      # iteration restarts need the stage DBs


def install_generated(out, kits, env=None, src=HERE):
    """gen_phys, only when OT_NETPIPE is set and not 0: out/run_kit.sh patched, every generated kit opted in"""
    env = os.environ if env is None else env
    conf = conf_from_env(env, {"mode": "off"})
    if conf["mode"] == "off":
        return
    runner = os.path.join(str(out), "run_kit.sh")
    write_text(runner, patch_runner(read_text(runner)))
    os.chmod(runner, 0o755)
    for k in kits:
        install(str(k), conf, src)


def enable(kit, runner, conf, src=HERE):
    kit = os.path.abspath(kit)
    install(kit, conf, src)
    out = os.path.join(kit, "run_kit_netpipe.sh")
    write_text(out, patch_runner(read_text(runner)))
    os.chmod(out, 0o755)
    return out


# ------------------------------------------------------------------------------------------------ DBs
def base_dir(kit):
    hits = sorted(glob.glob(os.path.join(kit, "run", "results", "asap7", "*", "base")))
    return hits[0] if hits else None


def run_state(kit):
    s = read_json(os.path.join(kit, "netpipe", "run.json"))
    return s if s else dict(read_json(os.path.join(kit, "netpipe.conf"), {}) or {}, mem=16, cpus=8, kit_host=kit)


def conf_of(kit):
    return dict(DEFAULTS, **run_state(kit))


def applied(sdc, which):
    return "%s %s " % (APPLIED, which) in read_text(sdc)


def iters_row(kit, stage, m, action):
    path = os.path.join(kit, "netpipe_iters.tsv")
    new = not os.path.exists(path)
    with open(path, "a") as f:
        if new:
            f.write("time\tpass\tstage\twns_ps\ttns_ps\tnfail\taction\tdb\n")
        f.write("\t".join(str(x) for x in (time.strftime("%Y-%m-%dT%H:%M:%S"), iter_state(kit)["pass"], stage,
                                          *("?" if m.get(k) is None else m.get(k) for k in ("wns", "tns", "nfail")),
                                          action, m.get("db", "?"))) + "\n")


def iter_state(kit):
    return read_json(os.path.join(kit, "netpipe", "iter_state.json"), None) or {"pass": 0, "prev": None}


def measure(kit, stage, name=None):
    """TT setup of a stage DB in the kit's own frame (tt_setup_repair.tcl measure mode, read only). -> dict(wns, tns, nfail, db)"""
    conf = conf_of(kit)
    db = os.path.join(base_dir(kit), name or STAGE_DB[stage])
    res = {"stage": stage, "db": os.path.basename(db), "wns": None, "tns": None, "nfail": None}
    tcl = os.path.join(kit, "tt_setup_repair.tcl")
    if "OT_TT_PATH_DUMP" not in read_text(tcl):          # an older kit copy cannot list endpoints: one frame for wns and count
        tcl = os.path.join(kit, "np_tools", "die_plan", "tt_setup_repair.tcl")
    if not os.path.isfile(db) or not os.path.isfile(tcl):
        return res
    out = os.path.join(kit, "netpipe")
    os.makedirs(out, exist_ok=True)
    tag = stage if not name else os.path.splitext(name)[0]
    dump = os.path.join(out, "meas_%s.tsv" % tag)
    if os.path.exists(dump):
        os.remove(dump)
    env = dict(os.environ, OT_TT_SETUP_MEASURE="1", ODB=db, OT_TT_PATH_DUMP=dump, OT_TT_PATH_N=str(PATH_N))
    if stage == "place":
        env["OT_POSTPLACE_WORST"] = "1"
    if stage == "grt":
        env["OT_TT_SETUP_RC"] = "grt"
    logf = os.path.join(out, "meas_%s.log" % tag)
    with open(logf, "w") as f:
        subprocess.run(["openroad", "-exit", tcl], env=env, stdout=f, stderr=subprocess.STDOUT)
    m = re.findall(r"OT_TT_SETUP_REPAIR\s+measure\s+TT setup wns\s+(-?[0-9.eE+]+)(?:\s+tns\s+(-?[0-9.eE+]+))?", read_text(logf))
    if m:
        res["wns"] = float(m[-1][0])
        res["tns"] = float(m[-1][1]) if m[-1][1] else None
    rows = [ln.split("\t") for ln in read_text(dump).splitlines() if ln.startswith("E\t")]
    if rows:
        n = sum(float(r[2]) < conf["target_ps"] for r in rows)
        res["nfail"] = n
    return res


def publish(kit, signoff_dir=None):
    """lag / marker / report of what is in the kit's DB: netpipe/, the kit root, the results base, the sign-off record dir"""
    np_dir = os.path.join(kit, "netpipe")
    found = {}
    for sub in ("pre", "np"):
        for name in RECORDS:
            p = os.path.join(np_dir, sub, name)
            if os.path.isfile(p) and os.path.exists(os.path.join(np_dir, "swapped_%s" % sub)):
                found.setdefault(name, []).append((sub, p))
    base = base_dir(kit)
    carried = []
    if base:
        carried = [ln for ln in read_text(os.path.join(base, "3_place.sdc")).splitlines() if ln.startswith(APPLIED)]
    swapped = [s for s in ("pre", "np") if os.path.exists(os.path.join(np_dir, "swapped_%s" % s))]
    if not swapped and not carried:
        return
    out = {}
    for name, hits in found.items():
        docs = {sub: read_json(p) for sub, p in hits}
        top = docs["np"] if "np" in docs else docs["pre"]
        if name == "EQUIVALENCE_PENDING.json" and len(docs) == 2 and all(isinstance(d, dict) for d in docs.values()):
            top = dict(docs["np"], changes=list(docs["pre"].get("changes", [])) + list(docs["np"].get("changes", [])))
        if name == "netpipe_lag.json" and len(docs) == 2:
            out["netpipe_lag_pre.json"] = docs["pre"]          # total lag = pre + post
        out[name] = top
    if not out.get("EQUIVALENCE_PENDING.json"):
        out["EQUIVALENCE_PENDING.json"] = {
            "equivalence": "PENDING", "lane": "NETPIPE", "plan_sha": "",
            "changes": [{"kind": "stage", "where": "; ".join(carried) or "netpipe state of this kit", "cycles": None}],
            "lag_consumers_missing": ["all"], "note": "written by the kit hook: no tool marker found"}
    dirs = [np_dir, kit] + ([base] if base else []) + ([signoff_dir] if signoff_dir and os.path.isdir(signoff_dir) else [])
    for d in dirs:
        os.makedirs(d, exist_ok=True)
        for name, doc in out.items():
            if doc is not None:
                write_json(os.path.join(os.path.abspath(d), name), doc)


def set_aside(out, before, why):
    """the records and state a rejected tool run wrote move to out/<why>_<n>/; the ones of the DB in the kit stay in force"""
    dst = os.path.join(out, "%s_%d" % (why, time.time_ns()))
    for name in RECORDS + ("netpipe_state.json",):
        path = os.path.join(out, name)
        if os.path.isfile(path):
            os.makedirs(dst, exist_ok=True)
            os.replace(path, os.path.join(dst, name))
        if name in before:
            with open(path, "wb") as f:
                f.write(before[name])


def snapshot(out):
    got = {}
    for name in RECORDS + ("netpipe_state.json",):
        if os.path.isfile(os.path.join(out, name)):
            with open(os.path.join(out, name), "rb") as f:
                got[name] = f.read()
    return got


def apply_stage(kit, which, tool_mode, report=None, judge=None):
    """run the inserter on the ORIGINAL DB of stage `which` (pre: 2_floorplan, post/iter: 3_place) and swap the result in.
    -> True when the kit's DB changed.  Any failure leaves the DB as it was."""
    conf = conf_of(kit)
    base = base_dir(kit)
    stem = "2_floorplan" if which == "pre" else "3_place"
    db, sdc = os.path.join(base, stem + ".odb"), os.path.join(base, stem + ".sdc")
    orig, orig_sdc = os.path.join(base, stem + ".pre_netpipe.odb"), os.path.join(base, stem + ".pre_netpipe.sdc")
    if not os.path.isfile(db):
        log("ERROR %s missing: nothing inserted" % db)
        return False
    sub = "pre" if which == "pre" else "np"
    out = os.path.join(kit, "netpipe", sub)
    if not applied(sdc, which):                          # a fresh original (first time, or make rebuilt the stage)
        if os.path.exists(orig) and not filecmp.cmp(orig, db, shallow=False):
            os.replace(orig, "%s.old.%d" % (orig, time.time_ns()))
            if os.path.isdir(out):
                os.replace(out, "%s.old.%d" % (out, time.time_ns()))   # its cuts belong to the earlier original
        if not os.path.exists(orig):
            shutil.copy2(db, orig)
        if os.path.isfile(sdc):
            shutil.copy2(sdc, orig_sdc)
        marker = os.path.join(kit, "netpipe", "swapped_%s" % sub)
        if os.path.exists(marker):
            os.remove(marker)
    elif not os.path.isfile(orig):
        log("ERROR %s carries netpipe stages but %s is not in this kit: nothing inserted (stages are never stacked)" % (db, orig))
        return False
    os.makedirs(out, exist_ok=True)
    before = snapshot(out)                               # the records and state of the DB now in the kit
    new = os.path.join(out, "netpipe.odb")
    if os.path.exists(new):
        os.replace(new, new + ".prev")
    env = dict(os.environ, NP_DB=orig, NP_TARGET_PS="%g" % conf["target_ps"], NP_MEM=str(conf.get("mem", 16)),
               NP_THREADS=str(conf.get("cpus", 8)), NP_IMAGE=image())
    env.pop("NP_MAXITER", None)                          # here it bounds the kit iterations; the tool keeps its own default
    frame = os.path.join(kit, "tt_setup_repair.tcl")     # time in the kit's own frame when it has the dump hook point
    if "return [list $max_hop $length $span $stages]" in read_text(frame):
        env["WP_TT_FRAME"] = frame
    for name, val in (("NP_GUARD_PS", conf.get("guard_ps")), ("NP_REPORT", report),
                      ("NP_REQUEST", os.path.join(kit, conf["request"]) if conf.get("request") else None)):
        env.pop(name, None)
        if val is not None:
            env[name] = str(val)
    tool = os.path.join(kit, "np_tools", "netpipe", "netpipe_run.sh")
    logf = os.path.join(kit, "netpipe", "%s_p%d.log" % (tool_mode, iter_state(kit)["pass"]))
    with open(logf, "w") as f:
        rc = subprocess.run(["bash", tool, kit, tool_mode, out], env=env, stdout=f, stderr=subprocess.STDOUT).returncode
    if rc not in (0, 3):                                 # includes a failed self-check of the tool (clock / reset reached)
        set_aside(out, before, "failed")
        log("ERROR netpipe_run.sh %s rc %d (%s): %s kept, flow continues" % (tool_mode, rc, logf, os.path.basename(db)))
        return False
    if not os.path.isfile(new) or filecmp.cmp(new, db, shallow=False) or filecmp.cmp(new, orig, shallow=False):
        log("%s: nothing to do (rc %d, %s)" % (tool_mode, rc, logf))
        return False
    if judge and not judge(new):                         # added latency with no measured gain is not kept
        residue = os.path.join(out, "netpipe_residue.json")
        if os.path.isfile(residue):
            shutil.copy(residue, os.path.join(kit, "netpipe_residue.json"))
        set_aside(out, before, "nogain")
        log("%s: NO-GAIN, %s kept" % (tool_mode, os.path.basename(db)))
        return False
    text = read_text(sdc)
    if not applied(sdc, which):
        text += "%s%s %s kit=%s\n" % ("" if not text or text.endswith("\n") else "\n", APPLIED, which, conf.get("kit_host", kit))
    write_text(sdc, text)                                # newer than its make prerequisite: never regenerated
    shutil.copyfile(new, db + ".np_tmp")
    os.replace(db + ".np_tmp", db)
    open(os.path.join(kit, "netpipe", "swapped_%s" % sub), "a").close()
    publish(kit)
    log("%s: %s replaced by netpipe.odb (original %s; rc %d%s)" % (
        tool_mode, os.path.basename(db), os.path.basename(orig), rc, ", residue left" if rc == 3 else ""))
    return True


# ------------------------------------------------------------------------------------------------ flow steps
def host_setup(kit, goal, mem, cpus):
    base = read_json(os.path.join(kit, "netpipe.conf"), {}) or {}
    c = conf_from_env(os.environ, base)
    c.update(mem=int(mem), cpus=int(cpus), kit_host=os.path.abspath(kit), goal=goal)
    write_json(os.path.join(os.path.abspath(kit), "netpipe", "run.json"), c)
    log("mode %s target %g ps maxiter %d prior_fail %s" % (c["mode"], c["target_ps"], c["maxiter"], c["prior_fail"]))


def resume_at(kit, start, **extra):
    """the runner's stage resume (resume.json, read at its start): the steps before `start` are not made again"""
    rj = os.path.join(kit, "resume.json")
    keep = os.path.join(kit, "netpipe", "resume.orig.json")
    if os.path.exists(rj) and not os.path.exists(keep):
        os.makedirs(os.path.dirname(keep), exist_ok=True)
        shutil.copy2(rj, keep)
    steps = ["synth", "floorplan", "place", "cts", "grt", "route"]
    write_json(rj, dict({"start": start, "reused_steps": steps[:steps.index(start)],
                         "source": {"host": os.uname().nodename, "kit": kit}}, **extra))


# ------------------------------------------------------------------------------------------------ rendered review before route
def placed_changed(kit):
    """does the kit's placed DB carry netpipe stages (first insertion, iteration, or a pre-mode floorplan)?"""
    b = base_dir(kit)
    return bool(b) and APPLIED in read_text(os.path.join(b, "3_place.sdc"))


def odb_sha(kit):
    h = hashlib.sha256()
    with open(os.path.join(base_dir(kit), "3_place.odb"), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def geom_lines(sha):
    """the GEOM VERDICT lines naming this placed DB in the flow's verdict file, hub lanes/GEOM-REVIEW.md (NP_REVIEW_FILE: tests)"""
    path = os.environ.get("NP_REVIEW_FILE")
    if not path:
        hub = os.environ.get("OT_HUB_NAME") or "intel2"
        try:
            r = subprocess.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=15", hub,
                                "grep -F netpipe_odb=%s coord/lanes/GEOM-REVIEW.md" % sha], capture_output=True, text=True, timeout=60)
            if r.returncode in (0, 1):
                return r.stdout.splitlines()
        except (OSError, subprocess.SubprocessError):
            pass
        path = os.path.expanduser("~/coord/lanes/GEOM-REVIEW.md")      # on the hub itself
    return [ln for ln in read_text(path).splitlines() if "netpipe_odb=" + sha in ln]


def review_verdict(sha):
    """GOOD | OK | ISSUES-ACCEPT | ISSUES | BAD of the last GEOM VERDICT line for this DB, "" when there is none.  The word is
    read as kit_wave reads it: the first ':' outside parentheses that a verdict word follows."""
    verdict = ""
    for ln in geom_lines(sha):
        m = re.search(r"GEOM VERDICT \[[^\]]*\]", ln)
        if not m or "netpipe_odb=" + sha not in ln:
            continue
        depth = 0
        for i in range(m.end(), len(ln)):
            if ln[i] == "(":
                depth += 1
            elif ln[i] == ")":
                depth = max(0, depth - 1)
            elif ln[i] == ":" and depth == 0:
                w = re.match(r"\s*(ISSUES-ACCEPT|GOOD|OK|BAD|ISSUES)\b", ln[i + 1:])
                if w:
                    verdict = w.group(1)
                    break
    return verdict


def route_held(kit):
    """True when detailed route must wait (WAIT-VISUAL): netpipe changed the placed DB and no accepting verdict names its sha.
    Fails closed.  Writes / removes KIT/WAIT-VISUAL-NETPIPE."""
    marker = os.path.join(kit, "WAIT-VISUAL-NETPIPE")
    if not placed_changed(kit):
        return False
    sha, verdict = "?", ""
    try:
        sha = odb_sha(kit)
        verdict = review_verdict(sha)
    except Exception as exc:
        log("ERROR review lookup: %s: %s" % (type(exc).__name__, exc))
    if verdict in VISUAL_ACCEPT:
        if os.path.exists(marker):
            os.remove(marker)
        log("rendered review %s for netpipe_odb=%s: detailed route may run" % (verdict, sha))
        return False
    where = "%s:%s" % (os.uname().nodename, conf_of(kit).get("kit_host", kit))
    write_text(marker,
               "WAIT-VISUAL%s: netpipe changed the placed DB; detailed route needs an independent rendered review of it.\n"
               "netpipe_odb=%s\nDB %s/3_place.odb on %s\n"
               "The reviewer (never the builder) appends to hub lanes/GEOM-REVIEW.md, then the same run_kit command is run again:\n"
               "- <date time> PST GEOM VERDICT [<reviewer> viewed <what>] <die>/<item> attempt_<n>: GOOD|OK|ISSUES-ACCEPT kit=%s netpipe_odb=%s\n"
               % (" (verdict %s)" % verdict if verdict else "", sha, base_dir(kit), where, where, sha))
    log("WAIT-VISUAL netpipe_odb=%s verdict %s: CTS / GRT run, detailed route does not (%s)" % (sha, verdict or "none", marker))
    return True


# ------------------------------------------------------------------------------------------------ post-place stop
def stop_ps(kit):
    try:
        return float(read_text(os.path.join(kit, "postplace_setup_stop.on")).split()[0])
    except (ValueError, IndexError):
        return None


def restore_stop(kit):
    keep = os.path.join(kit, "netpipe", "postplace_setup_stop.on.orig")
    if os.path.exists(keep):
        write_text(os.path.join(kit, "postplace_setup_stop.on"), read_text(keep))
        os.remove(keep)


def gain(new, old):
    """in the kit's own measurement: TNS better or fewer failing endpoints (a better WNS alone is not a gain)"""
    return any(None not in (new.get(k), old.get(k)) and better(new[k], old[k])
               for k, better in (("tns", lambda a, b: a > b), ("nfail", lambda a, b: a < b)))


def text_of(m):
    return "wns=%s tns=%s nfail=%s" % tuple("?" if m.get(k) is None else m[k] for k in ("wns", "tns", "nfail"))


def post_insert(kit, before):
    """post mode: netpipe.odb is measured as the kit measures its placed DB BEFORE it is swapped in -> True when swapped.
    Post-place stop (flag file read by run_kit.sh): a gaining DB still below it goes on to CTS (the flag value is set aside,
    kept in netpipe/); with nothing kept the stop ends the kit, residue in netpipe_residue.json."""
    after = {}

    def judge(candidate):
        stem = os.path.join(base_dir(kit), "3_place.np_candidate")
        shutil.copyfile(candidate, stem + ".odb")
        shutil.copyfile(os.path.join(base_dir(kit), "3_place.sdc"), stem + ".sdc")
        try:
            after.update(in_container(kit, "measure", ["place", "3_place.np_candidate.odb"]) or {})
        finally:
            os.remove(stem + ".odb")
            os.remove(stem + ".sdc")
        if gain(after, before):
            return True
        iters_row(kit, "place", after, "post:NO-GAIN netpipe.odb rejected, original kept (before %s; netpipe %s)" % (text_of(before), text_of(after)))
        with open(os.path.join(kit, "netpipe", "post_nogain"), "w") as f:
            f.write(odb_sha(kit))
        return False
    changed = apply_stage(kit, "post", "post", judge=judge)
    stop = stop_ps(kit)
    if changed:
        iters_row(kit, "place", after, "post:inserted (before %s)" % text_of(before))
        if stop is not None and after.get("wns") is not None and after["wns"] < stop:
            os.makedirs(os.path.join(kit, "netpipe"), exist_ok=True)
            shutil.copy2(os.path.join(kit, "postplace_setup_stop.on"), os.path.join(kit, "netpipe", "postplace_setup_stop.on.orig"))
            write_text(os.path.join(kit, "postplace_setup_stop.on"), "-1000000000\n")
            iters_row(kit, "place", after, "post:below stop %g, residue shrank: on to CTS" % stop)
    elif stop is not None and before.get("wns") is not None and before["wns"] < stop:
        iters_row(kit, "place", before, "stop:below stop %g, residue not shrunk (netpipe_residue.json)" % stop)
    return changed


def pre_run(kit, goal, mem, cpus, runner):
    """host, before the runner's own work.  -> 0 go on | 100 a new placed DB is in, restart the runner | the rc of a failed
    place run (the kit's own failure).  The insertion itself never stops a kit."""
    kit = os.path.abspath(kit)
    host_setup(kit, goal, mem, cpus)
    conf = conf_of(kit)
    if conf["mode"] == "off":
        restore_stop(kit)
    if conf["mode"] == "off" or RESUME_ALIAS.get(goal, goal) not in STAGE_GOALS:
        return 0

    def have(name):
        b = base_dir(kit)
        return bool(b) and os.path.isfile(os.path.join(b, name)) and os.path.getsize(os.path.join(b, name)) > 0

    def inner(g):
        return subprocess.run(["bash", runner, kit, g, str(mem), str(cpus)], env=dict(os.environ, OT_NETPIPE_INNER="1")).returncode
    if conf["mode"] == "pre" and not have("3_place.odb"):
        if not have("2_floorplan.odb"):
            rc = inner("floorplan")
            if rc:
                return rc
        try:
            if have("2_floorplan.odb") and not applied(os.path.join(base_dir(kit), "2_floorplan.sdc"), "pre") and apply_stage(kit, "pre", "pre"):
                resume_at(kit, "place")                  # synth and floorplan are not made again over the netpipe floorplan
        except Exception as exc:                         # never a new stop
            log("ERROR pre step: %s: %s (flow continues)" % (type(exc).__name__, exc))
    if not have("3_place.odb"):
        rc = inner("place")
        if rc:
            return rc
    try:
        if not have("3_place.odb"):
            return 0
        base = base_dir(kit)
        if applied(os.path.join(base, "3_place.sdc"), "post"):
            log("post: 3_place.odb already carries netpipe stages")
            return 0
        if read_text(os.path.join(kit, "netpipe", "post_nogain")) == odb_sha(kit):
            log("post: this placed DB already had NO-GAIN, kept as it is")
            return 0
        why = "previous setup failure" if conf["prior_fail"] or conf.get("request") else None
        m = in_container(kit, "measure", ["place"]) or {}
        if why is None and m.get("wns") is not None and m["wns"] < conf["target_ps"]:
            why = "post-place TT setup %.2f < %g ps" % (m["wns"], conf["target_ps"])
        iters_row(kit, "place", m, "post:" + why if why else "keep")
        if why is None:
            log("post: not entered (post-place TT setup %s, target %g ps)" % (
                "not measured" if m.get("wns") is None else "%.2f" % m["wns"], conf["target_ps"]))
            return 0
        log("post: entered, " + why)
        restore_stop(kit)
        if post_insert(kit, m):
            resume_at(kit, "cts")
            return 100
    except Exception as exc:
        log("ERROR post step: %s: %s (flow continues)" % (type(exc).__name__, exc))
    return 0


def in_container(kit, sub, args):
    """run one of the subcommands below where openroad is (NP_LOCAL=1: here, for the tests) -> its JSON result"""
    conf = conf_of(kit)
    res = os.path.join(kit, "netpipe", "last_%s.json" % sub)
    if os.path.exists(res):
        os.remove(res)
    if os.environ.get("NP_LOCAL") == "1":
        argv = [sys.executable, "-I", os.path.join(HERE, "netpipe_kit.py"), sub, kit] + args
    else:
        inner = "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; python3 -I /work/np_tools/netpipe/netpipe_kit.py %s; rc=$?; chown -R %d:%d /work; exit $rc" % (
            " ".join(shlex.quote(a) for a in [sub, "/work"] + args), os.getuid(), os.getgid())
        argv = [os.environ.get("OT_DOCKER", "docker"), "run", "--rm", "--name", "npkit-%s-%d" % (os.path.basename(kit), os.getpid()),
                "--cpus=%s" % conf.get("cpus", 8), "--memory=%sg" % conf.get("mem", 16), "--memory-swap=%sg" % conf.get("mem", 16),
                "-v", "%s:/work" % kit, "-w", "/OpenROAD-flow-scripts/flow", image(), "bash", "-lc", inner]
    os.makedirs(os.path.join(kit, "netpipe"), exist_ok=True)
    rc = subprocess.run(argv).returncode
    out = read_json(res)
    if out is None:
        log("ERROR %s step rc %d wrote no result" % (sub, rc))
    return out


def archive(kit, n, goal):
    """every report and marker of the pass that just failed moves to netpipe/iter<n>/ (never overwritten)"""
    dst = os.path.join(kit, "netpipe", "iter%d" % n)
    while os.path.exists(dst):
        dst += "_again"
    os.makedirs(dst)
    base = base_dir(kit)
    for sub in ("logs", "reports"):
        src = os.path.join(kit, "run", sub)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(dst, sub), symlinks=True)
    move = [p for p in glob.glob(os.path.join(base, "*")) if re.match(r"[456]_", os.path.basename(p)) or p.endswith((".lef", ".lib", ".gds"))]
    for pat in ("FAIL_POSTCTS", "FAIL_route", "FAIL_GRT_MODE", "PROBE_STOPS.log", "PROBE.json", "signoff", "signoff_*", "postcts_*", "tt_paths*",
                "tt_setup_*.log", "tt_corr*", "hold_gate.log", "pregrt_ff_hold*.log", "grt_policy.json", "HOLD_SKIPPED_SETUP",
                "place_setup_stop.json", "postplace_setup.log"):
        move += [p for p in glob.glob(os.path.join(kit, pat)) if not p.endswith((".tcl", ".py", ".on", ".sh"))]
    for p in move:
        shutil.move(p, os.path.join(dst, os.path.basename(p)))
    log_ = os.path.join(kit, "run_%s.log" % goal)
    if os.path.isfile(log_):
        shutil.copy2(log_, dst)
    return dst


def latest_stage(kit, goal, rc, signoff_dir):
    """-> measurement of the furthest stage this pass produced, or None"""
    base = base_dir(kit)
    if not base:
        return None
    if signoff_dir:
        c = ((read_json(os.path.join(signoff_dir, "signoff.json")) or {}).get("checks") or {}).get("setup_tt") or {}
        if c.get("wns_ps") is not None:
            dbs = [d for d in ("6_final.odb", "5_route.odb") if os.path.isfile(os.path.join(base, d))]
            return {"stage": "route", "db": dbs[0] if dbs else "?", "wns": c["wns_ps"], "tns": c.get("tns_ps"), "nfail": c.get("violators")}
    placed = os.path.getmtime(os.path.join(base, "3_place.odb")) if os.path.isfile(os.path.join(base, "3_place.odb")) else None
    for stage in ("grt", "cts"):
        db = os.path.join(base, STAGE_DB[stage])
        if placed is not None and os.path.isfile(db) and os.path.getsize(db) and os.path.getmtime(db) >= placed:
            return {"stage": stage, "db": STAGE_DB[stage], "measure": True}
    return None


def save_before_iteration(kit):
    base, np_dir = base_dir(kit), os.path.join(kit, "netpipe")
    for ext in (".odb", ".sdc"):
        shutil.copy2(os.path.join(base, "3_place" + ext), os.path.join(base, "3_place.iter_prev" + ext))
    keep = os.path.join(np_dir, "iter_prev")
    os.makedirs(keep, exist_ok=True)
    got = snapshot(os.path.join(np_dir, "np"))
    for name in RECORDS + ("netpipe_state.json",):
        if os.path.exists(os.path.join(keep, name)):
            os.remove(os.path.join(keep, name))
        if name in got:
            with open(os.path.join(keep, name), "wb") as f:
                f.write(got[name])


def revert_iteration(kit):
    """the DB, records and state of the pass before the iteration that gained nothing"""
    base, np_dir = base_dir(kit), os.path.join(kit, "netpipe")
    for ext in (".sdc", ".odb"):
        shutil.copyfile(os.path.join(base, "3_place.iter_prev" + ext), os.path.join(base, "3_place%s.np_tmp" % ext))
        os.replace(os.path.join(base, "3_place%s.np_tmp" % ext), os.path.join(base, "3_place" + ext))
    out = os.path.join(np_dir, "np")
    set_aside(out, snapshot(os.path.join(np_dir, "iter_prev")), "nogain")
    if not placed_changed(kit):                          # the iteration was the first insertion: nothing is netpiped now
        if os.path.exists(os.path.join(np_dir, "swapped_np")):
            os.remove(os.path.join(np_dir, "swapped_np"))
        for d in (np_dir, kit, base):
            for name in RECORDS:
                if os.path.isfile(os.path.join(d, name)):
                    os.replace(os.path.join(d, name), os.path.join(d, name + ".reverted"))
    publish(kit)


def end(kit, goal, rc, signoff_dir):
    """-> 100: a new placed DB is in and the runner must run again from CTS; else 0"""
    kit = os.path.abspath(kit)
    conf = conf_of(kit)
    if conf["mode"] == "off":
        return 0
    publish(kit, signoff_dir or None)
    if goal not in ITER_GOALS:
        return 0
    st = iter_state(kit)

    def stop(why, m=None):
        iters_row(kit, (m or {}).get("stage", "-"), m or {}, "stop:" + why)
        log("iteration ends: %s (pass %d, rc %s)" % (why, st["pass"], rc))
        return 0
    if st.get("final"):
        return stop("NO-SHRINK of the failing set: previous DB restored and rebuilt, residue in netpipe_residue.json")
    if int(rc) in (130, 137, 143):
        return stop("run killed")
    m = latest_stage(kit, goal, int(rc), signoff_dir)
    if m is None:
        return stop("no CTS / GRT / route stage of this pass to measure")
    if m.get("measure"):
        m = in_container(kit, "measure", [m["stage"]]) or m
    if m.get("wns") is None:
        return stop("%s TT setup not measured" % m["stage"], m)
    if m["wns"] >= conf["target_ps"]:
        return stop("setup at target", m)
    p = st["prev"]
    if p and p["stage"] == m["stage"] and not gain(m, p):
        iters_row(kit, m["stage"], m, "iter:NO-GAIN (previous pass %s; this pass %s): previous DB restored" % (text_of(p), text_of(m)))
        revert_iteration(kit)
        d = archive(kit, st["pass"], goal)
        write_json(os.path.join(kit, "netpipe", "iter_state.json"), dict(st, **{"pass": st["pass"] + 1, "final": True}))
        resume_at(kit, "cts", netpipe_pass=st["pass"] + 1)
        log("iteration without gain: rerun from CTS on the previous placed DB; evidence in %s" % d)
        return 100
    if st["pass"] >= conf["maxiter"]:
        return stop("NP_MAXITER %d reached, residue in netpipe/np/netpipe_residue.json" % conf["maxiter"], m)
    if m["db"] == "?":
        return stop("no routed DB for the tool", m)
    save_before_iteration(kit)
    if not apply_stage(kit, "post", "iter", report=os.path.join(base_dir(kit), m["db"])):
        return stop("netpipe iter added nothing", m)
    iters_row(kit, m["stage"], m, "iter")
    d = archive(kit, st["pass"], goal)
    write_json(os.path.join(kit, "netpipe", "iter_state.json"), {"pass": st["pass"] + 1, "prev": m})
    rj = os.path.join(kit, "resume.json")
    if os.path.exists(rj):
        shutil.copy2(rj, os.path.join(d, "resume.json"))
    resume_at(kit, "cts", netpipe_pass=st["pass"] + 1)   # netpipe_pass renews the resume's done list
    log("iteration %d: rerun from CTS on the new placed DB; pass %d evidence in %s" % (st["pass"] + 1, st["pass"], d))
    return 100


def finish(kit, goal, rc, signoff_dir):
    """end of a runner pass -> 100 run again | 102 WAIT-VISUAL | 0.  NP_ROUTE_GOAL = the route goal this pass ran as grt."""
    kit = os.path.abspath(kit)
    try:
        r = end(kit, goal, rc, signoff_dir)
    except Exception as exc:
        log("ERROR end step: %s: %s (kit verdict unchanged)" % (type(exc).__name__, exc))
        r = 0
    if r == 100 or not os.environ.get("NP_ROUTE_GOAL") or int(rc) != 0:
        return r
    resume_at(kit, "route")                              # CTS and GRT of this DB are done: the next run is the route
    return 102 if route_held(kit) else 100


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        raise SystemExit(__doc__)
    cmd, a = argv[0], argv[1:]
    if cmd == "host-setup":
        host_setup(a[0], a[1], a[2], a[3])
        return 0
    if cmd == "pre-run":
        try:
            rc = pre_run(a[0], a[1], a[2], a[3], a[4])
        except Exception as exc:
            log("ERROR pre-run: %s: %s (flow continues)" % (type(exc).__name__, exc))
            rc = 0
        if rc == 0 and RESUME_ALIAS.get(a[1], a[1]) == "route" and route_held(os.path.abspath(a[0])):
            return 101
        return rc
    if cmd == "end":
        return finish(a[0], a[1], a[2], a[3] if len(a) > 3 else "")
    if cmd == "measure":
        write_json(os.path.join(os.path.abspath(a[0]), "netpipe", "last_measure.json"), measure(a[0], a[1], a[2] if len(a) > 2 else None))
        return 0
    if cmd == "patch-runner":
        sys.stdout.write(patch_runner(read_text(a[0])))
        return 0
    if cmd == "enable":
        p = argparse.ArgumentParser(prog="netpipe_kit_hook.sh enable")
        p.add_argument("kit"); p.add_argument("runner")
        p.add_argument("--mode", default="post", choices=("post", "pre"))
        p.add_argument("--prior-fail", action="store_true")
        p.add_argument("--request", help="cut_request.json (autoloop) to force the bundles")
        p.add_argument("--target-ps", type=float); p.add_argument("--maxiter", type=int); p.add_argument("--guard-ps", type=float)
        o = p.parse_args(a)
        conf = conf_from_env(os.environ, {"mode": o.mode})
        conf["mode"] = o.mode
        conf["prior_fail"] = conf["prior_fail"] or o.prior_fail
        for k in ("target_ps", "maxiter", "guard_ps"):
            if getattr(o, k) is not None:
                conf[k] = getattr(o, k)
        if o.request:
            os.makedirs(os.path.join(o.kit, "netpipe"), exist_ok=True)
            shutil.copyfile(o.request, os.path.join(o.kit, "netpipe", "cut_request.json"))
            conf["request"] = "netpipe/cut_request.json"
        print(enable(o.kit, o.runner, conf))
        return 0
    raise SystemExit("netpipe: unknown command %s" % cmd)


if __name__ == "__main__":
    sys.exit(main())
