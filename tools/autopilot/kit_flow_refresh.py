#!/usr/bin/env python3
"""kit_flow_refresh.py -- TOOLS-DECOUPLE class fix (COORD 11-18): a flow script fixed on main reaches every not-yet-run stage of a live kit.

gen_phys copies flow Tcl / python / shell files from tools/die_plan and physical/common_flow into the kit; until now a live kit kept
those copies for its whole life (QC vclk_measured_hold.tcl, e1ce3e0b234: 12 kits died after the fix had landed).  At the start of
every stage job (autopilot submit -> this script on the worker, before run_kit.sh) each top-level kit file that is a VERBATIM copy of
some main version of tools/die_plan/<f> or physical/common_flow/<f> is replaced by the current rt/<sha> file.  "Verbatim" is decided by
the git blob id: rt/<sha>/tools/.flow_blobs.json (written by ot-tools-sync materialize) lists every blob id those paths had on main in
the last weeks.  A generated or edited kit file matches no blob and is never touched.  Writes are copy + rename (a running process keeps
its inode).  Every call appends one record to K/flow_refresh.jsonl {stage, rt, sha, host, replaced, kept}.

  kit_flow_refresh.py --kit K --stage GOAL [--rt /srv/opentallas-scratch2/claude/rt/current] [--dry]
  kit_flow_refresh.py --kit K --stage gen --die-src SRC     (TOOLS-DECOUPLE-2, see below)
  kit_flow_refresh.py --kit K --stage GOAL --index FILE --src tools/die_plan=DIR --src physical/common_flow=DIR --sha SHA
      (a staged copy instead of an rt tree: the autopilot admission bundle, visible inside the sealed stage job)
TOOLS-DECOUPLE-2 (COORD 11-19): --die-src SRC (the die source tree; the wave passes it at the gen stage) closes what the blob index cannot:
a top-level kit script whose bytes equal the die tree's copy of tools/** or physical/common_flow/** but differ from the rt copy of the
same path is a copy that gen took from the die tree; it is replaced by the rt file whatever main history says.  Plan data and RTL
are never touched (only .tcl/.py/.sh files that exist in BOTH trees).  The call also writes K/tools_rev.json, the tools rev of the kit:
rt sha, host, the files taken from rt (sha1) and the files that exist only in the die tree (kept).  tools_rev.json carries no timestamp
that changes between identical calls other than "t".
A skipped refresh always prints one KIT_FLOW_REFRESH SKIPPED line (FABLE-FLOW-1000: it used to return silently).
Opt-out: K/.no_flow_refresh or OT_FLOW_REFRESH=0.
RUN-BIND (TOOL-RELEASE 11-29, COORD: REVIEW-NOW-QC lost two probes when rt/current moved between their place and CTS stages and the CTS
refresh changed ot_keep_regs.tcl / tt_setup_repair.tcl, so the stage fingerprint of the reviewed placement no longer matched): one run uses
ONE tool version from start to finish, new runs take the latest (qualified) rt/current.  The first refresh of a run writes K/.rt_pin_run.json
{rt: "rt/<sha12>", ...}; every later refresh of that kit -- later stages, the sealed signoff_chain stages, resumes -- refreshes from that
snapshot (RT_ROOT/<sha12>) whatever rt/current or the admission bundle is by then, or, when the snapshot is not visible (a sealed job),
changes nothing (the kit already holds that snapshot's files from the run's first stage).  A run starts at --run-bind new (the wave passes
it at gen and at a non-resume place launch) or when the kit has no bind yet; --run-bind keep (default) never moves a bound kit.  A bound
snapshot gone from the host (pruned: the stamp keeps it for OT_RT_KIT_DAYS) rebinds to this refresh's rt with one KIT_RT_BIND LOST line.
The stamp is rewritten at every stage (prune reads stamps of the last days).  OT_RT_RUN_BIND=0 restores the per-stage refresh.
FLOW-PROC-A 11-21 (FABLE-FLOW-0800 class e: 5 KV rows ran 6-9 attempts on a cts.tcl defect fixed on main, because the route-stage refresh
hit EBUSY on the sealed job's read-only runner bind, threw, and left every later file -- the die-tree cts.tcl among them -- stale):
the refresh is ALL OR NOTHING.  Every pass only computes its writes (a transaction); the commit then applies them, retrying EBUSY / ETXTBSY,
rewriting a bind-mounted target in place (rename onto a mount point is EBUSY), and putting a refreshed runner that the job sees read-only
at K/.flow_runner/<name> (record "runner_override"; signoff_chain runs that copy).  When any write still fails, every write already made
is rolled back and the call exits 75 with one line "KIT_FLOW_REFRESH FAIL FLOW-REFRESH-PARTIAL: ..." -- the caller defers the stage
(autopilot class CRASH infra-flow-refresh, wave class INFRA: no design attempt is counted) instead of launching on mixed flow files.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time

RT = os.path.realpath(os.environ.get("OT_RT_CURRENT", "/srv/opentallas-scratch2/claude/rt/current"))   # FLOW-NOADV-R3: pinned sha dir
RT_ROOT = os.environ.get("OT_RT_ROOT", "/srv/opentallas-scratch2/claude/rt")
RUN_BIND = ".rt_pin_run.json"                            # matched by ot-tools-sync prune KIT_STAMP_RE (rt_pin*): the bound snapshot is kept
INDEX = "tools/.flow_blobs.json"
DIRS = ("tools/die_plan", "physical/common_flow")
EXT = (".tcl", ".py", ".sh")
NEVER = {"run_kit.sh", "run_kit_kv.sh", "run_kit_hbm.sh", "kwrs_make.sh", "kwrs_busfit.py", "lec_async.sh"}   # generated by gen / run_kit.sh


def blob_id(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


PARTIAL_RC = 75                                          # EX_TEMPFAIL: the stage is deferred, nothing in the kit changed
RUNNER_OVERRIDE_DIR = ".flow_runner"
_TXN = None                                              # the open transaction of refresh(): [(path, new bytes, mode, kind)]


class PartialRefresh(Exception):
    pass


def _cur(p):
    """the bytes of kit file p as this transaction will leave it (a later pass sees an earlier pass's staged write)"""
    for q, data, _m, _k in reversed(_TXN or []):
        if q == p:
            return data
    with open(p, "rb") as f:
        return f.read()


SRC_LINE = re.compile(rb"^[ \t]*source[ \t]+/work/([A-Za-z0-9_.\-]+\.tcl)[ \t]*$", re.M)


def keep_kit_sources(p, data):
    """CLOCK-TAPS-COPY-TRAP (COORD 11-25, S81-SERDES: every serdes kit whose clock_taps.tcl was replaced by main's file died CTS-0114): gen writes
    `source /work/<f>.tcl` lines into a kit's own copy of a flow script (vpw_bank_clock.tcl at the top, landing_exports.tcl at the end).  A refresh that
    puts the main / rt file over the kit file must not drop them. Existing targets and explicitly required targets are kept. A required target
    may be generated after refresh, as VPW writes its clock record during placement. Preserve its guard and source together. Only .tcl kit files;
    unchanged data comes back identical. Pure apart from reading p and the kit dir."""
    if not p.endswith(".tcl") or not os.path.isfile(p):
        return data
    try:
        with open(p, "rb") as f:
            old = f.read()
    except OSError:
        return data
    have = {m.group(1) for m in SRC_LINE.finditer(data)}
    lines = old.split(b"\n")
    top, tail = [], []
    for i, ln in enumerate(lines):
        m = SRC_LINE.match(ln)
        if not m or m.group(1) in have:
            continue
        name = m.group(1)
        guard = lines[i - 1] if i and lines[i - 1].lstrip().startswith(
            b"if {![file exists /work/" + name + b"]}") else None
        if guard is None and not os.path.isfile(os.path.join(os.path.dirname(p), name.decode())):
            continue
        have.add(name)
        target = top if i < len(lines) / 2 else tail
        if guard is not None:
            target.append(guard)
        target.append(ln)
    if not top and not tail:
        return data
    body = data if data.endswith(b"\n") or not data else data + b"\n"
    return (b"\n".join(top) + b"\n" if top else b"") + body + (b"\n" + b"\n".join(tail) + b"\n" if tail else b"")


def _put(p, data, mode=None, kind="kit"):
    """stage one write; outside a transaction (direct helper calls) it is applied at once with the same commit rules"""
    if kind == "kit":
        data = keep_kit_sources(p, data)
    if mode is None:
        mode = (os.stat(p).st_mode & 0o7777 | 0o200) if os.path.isfile(p) else 0o644
    if _TXN is None:
        commit([(p, data, mode, kind)], {})
        return
    _TXN[:] = [t for t in _TXN if t[0] != p] + [(p, data, mode, kind)]


def _write_one(p, data, mode, retries=3, wait=0.5):
    """copy + rename (a running process keeps its inode); EBUSY / ETXTBSY retried; a bind-mounted target (rename EBUSY / EXDEV after the
    retries) is rewritten in place.  Raises OSError when the target cannot be written at all (read-only bind, EACCES)."""
    import errno
    tmp = os.path.join(os.path.dirname(p), f".{os.path.basename(p)}.kfr.{os.getpid()}")
    last = None
    for i in range(retries):
        try:
            with open(tmp, "wb") as f:
                f.write(data)
            os.chmod(tmp, mode)
            os.replace(tmp, p)
            return "replaced"
        except OSError as e:
            last = e
            try:
                os.unlink(tmp)                           # our own temp file only
            except OSError:
                pass
            if e.errno not in (errno.EBUSY, errno.ETXTBSY, errno.EXDEV):
                raise
            if i + 1 < retries:
                time.sleep(wait * (i + 1))
    try:                                                 # a mount point (bwrap file bind): the inode is the mount, write through it
        with open(p, "r+b") as f:
            f.write(data)
            f.truncate()
        return "in-place"
    except OSError as e:
        raise OSError(e.errno, f"{e.strerror} (after rename {last.strerror if last else '?'} x{retries})", p) from e


def commit(txn, rec):
    """apply every staged write or none: on a failure the files already written get their old bytes back (a file this call created is
    unlinked) and PartialRefresh is raised.  A 'runner' write the job cannot make (read-only bind) goes to K/.flow_runner/<name>."""
    done = []                                            # (path, old bytes or None, old mode)
    try:
        for p, data, mode, kind in txn:
            old = None
            if os.path.isfile(p):
                with open(p, "rb") as f:
                    old = f.read()
            om = os.stat(p).st_mode & 0o7777 if old is not None else None
            try:
                how = _write_one(p, data, mode)
            except OSError as e:
                if kind != "runner" or not rec.get("_kit"):
                    raise
                alt_dir = os.path.join(rec["_kit"], RUNNER_OVERRIDE_DIR)
                os.makedirs(alt_dir, exist_ok=True)
                alt = os.path.join(alt_dir, os.path.basename(p))
                aold = None
                if os.path.isfile(alt):
                    with open(alt, "rb") as f:
                        aold = f.read()
                _write_one(alt, data, mode)
                done.append((alt, aold, 0o755 if aold is not None else None))
                rec["runner_override"] = alt
                rec.setdefault("commit_notes", []).append(f"{os.path.basename(p)}: {e.strerror or e} -> runner override {alt}")
                continue
            if how != "replaced":
                rec.setdefault("commit_notes", []).append(f"{os.path.basename(p)}: {how}")
            done.append((p, old, om))
    except OSError as e:
        bad = []
        for q, old, om in reversed(done):
            try:
                if old is None:
                    os.unlink(q)                         # created by this call
                else:
                    _write_one(q, old, om if om is not None else 0o644)
            except OSError as e2:
                bad.append(f"{q}: {e2}")
        raise PartialRefresh(f"{type(e).__name__}: {e}; rolled back {len(done)} write(s)" + (f"; ROLLBACK FAILED {bad}" if bad else "")) from e


DIE_ROOTS = ("tools/die_plan", "tools/autopilot", "tools", "physical/common_flow")   # where a gen copy of a die-tree script can come from


def die_tree_copies(kit, rt, die_src, dry=False):
    """TOOLS-DECOUPLE-2: replace kit scripts that are byte copies of the die tree's tool file with the rt file of the same path.
    -> (replaced [{file, src, old, new}], rt_files {name: rel}, die_only [name])"""
    replaced, rt_files, die_only = [], {}, []
    rtr = os.path.realpath(rt)
    try:                                                 # a composed launch tree (rt_launch_tree.sh) lists the tool files only the die tree has
        filled = {ln.strip() for ln in open(os.path.join(rtr, ".rt_launch_filled")) if ln.strip()}
    except OSError:
        filled = set()
    for name in sorted(os.listdir(kit)):
        p = os.path.join(kit, name)
        if name in NEVER or not name.endswith(EXT) or os.path.islink(p) or not os.path.isfile(p):
            continue
        data = _cur(p)
        hit = None
        for d in DIE_ROOTS:
            dp, rp = os.path.join(die_src, d, name), os.path.join(rtr, d, name)
            if os.path.isfile(dp) and open(dp, "rb").read() == data:       # the kit file is the die tree's copy
                hit = (f"{d}/{name}", os.path.isfile(rp) and f"{d}/{name}" not in filled, rp)
                break
        if hit is None:
            for d in DIE_ROOTS:                                            # not a die tree copy: is it a verbatim rt file?
                rp = os.path.join(rtr, d, name)
                if os.path.isfile(rp) and f"{d}/{name}" not in filled and open(rp, "rb").read() == data:
                    rt_files[name] = f"{d}/{name}"
                    break
            continue
        rel, in_rt, rp = hit
        if not in_rt:
            die_only.append(name)
            continue
        new = open(rp, "rb").read()
        if new == data:
            rt_files[name] = rel
            continue
        replaced.append({"file": name, "src": rel, "old": blob_id(data)[:12], "new": blob_id(new)[:12], "from": "die_tree"})
        rt_files[name] = rel
        if dry:
            continue
        _put(p, new)
    return replaced, rt_files, die_only


def write_tools_rev(kit, rec, rt_files, die_only):
    """K/tools_rev.json: the tools rev of this kit (the kit manifest line the wave and the post-mortems read)"""
    doc = {"tools_sha": rec.get("sha", ""), "rt": rec.get("rt", ""), "host": rec.get("host", ""), "stage": rec.get("stage", ""), "t": rec.get("t", ""),
           "rt_files": {n: rt_files[n] for n in sorted(rt_files)}, "die_tree_only": sorted(die_only),
           "die_tree_copies_replaced": [r["file"] for r in rec.get("replaced", []) if r.get("from") == "die_tree"]}
    tmp = os.path.join(kit, f".tools_rev.json.{os.getpid()}")
    with open(tmp, "w") as f:
        json.dump(doc, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, os.path.join(kit, "tools_rev.json"))


# FLOW-FIX-2045 (COORD, FABLE-FLOW-0035): flow files a kit takes from rt/current at EVERY stage start, whatever blob index / die tree says: a kit copies them at gen or launch (from the die's pinned snapshot, or
# from the rt of that moment) and 41 watchers started after the fix still ran the old script.  (where, name, rt path); where "kit" = <kit>/<name>, "runner" = <kit>/../<name> (the generated run_kit.sh of
# the work dir); the runner's source is gen_phys.RUN_KIT of the rt tree.  Present files only, copy to a tmp name then rename (a new inode: a running shell / watcher keeps the old one), mode kept.
ALWAYS = (("kit", "stage_odb_cap.py", "tools/die_plan/stage_odb_cap.py"),
          ("kit", "tt_setup_repair.tcl", "tools/die_plan/tt_setup_repair.tcl"),
          ("kit", "hold_cap.tcl", "physical/die_plan/hbm_arch_cores/hold_cap.tcl"),
          ("runner", "run_kit.sh", "gen_phys.RUN_KIT"),
          ("kit", "subtree_balance.tcl", "tools/die_plan/subtree_balance.tcl"),        # DIE-CORETAP-1119 (7109ee911ef): sourced by cts_post.tcl, standalone (sources nothing)
          ("kit", "failfast_rules.py", "physical/common_flow/failfast_rules.py"),      # DRT_STALL rule (the judge is run from the kit copy at each poll of the NEXT route stage)
          ("kit+", "repair_bound.tcl", "physical/common_flow/repair_bound.tcl"),      # post-GRT repair_timing_helper chunk + stall + wall-time bound, hooked below
          ("kit+", "kit_resume.py", "tools/autopilot/kit_resume.py"),                 # in-place restart: run_kit.sh calls it (auto resume)
          ("kit+", "env_provenance.py", "tools/autopilot/env_provenance.py"),         # FLOW-PROC-A: run_kit.sh ENV-PROVENANCE check before place
          ("kit+", "kit_reports.py", "tools/die_plan/kit_reports.py"),      # "kit+" = created when missing, so legacy kits get the helper the refreshed run_kit.sh calls
          ("kit+", "reset_chain_hold.tcl", "tools/die_plan/reset_chain_hold.tcl"),  # sourced by refreshed clock_taps.tcl
          # FLOW-OPS-1000 (FLOW-OBS-GCELL-R2, main f56d99cf55): the sliver-gcell GRT cap reaches kits generated before it (43 KV + 5 HEAD exposed
          # types, lanes/OBS-GCELL-EXPOSURE-1121.tsv); patch_obs_hook below sources it from the kit's grt_pre.tcl when that file predates it
          ("kit+", "obs_gcell_cap.tcl", "tools/die_plan/obs_gcell_cap.tcl"),
          # TOOL-RCCAL 11-29: TT path dump / report (sourced by tt_setup_repair.tcl measure mode and postcts_gate.tcl) and the CTS-vs-GRT
          # correlation the refreshed run_kit.sh runs after the post-CTS gate
          ("kit+", "tt_path_dump.tcl", "tools/die_plan/tt_path_dump.tcl"),
          ("kit+", "tt_corr.py", "tools/die_plan/tt_corr.py"))


# VCLK-SET 12-27 (S81-LINK: serdes__t12 FAIL_POSTCTS "invalid command name ot_vclk_tt_bind"): tt_setup_repair.tcl (ALWAYS) calls procs of vclk_measured_hold.tcl, which runs vclk_ref.py; a kit that
# holds a helper too old for it (no ot_vclk_tt_bind, or a vclk_ref.py without --tt) takes the whole set from the same rt as the script.  Any other kit is left to the blob pass: an edited helper
# that fits the script is never touched, and a kit without vclk_measured_hold.tcl gets none (the script marks "NOT MEASURED").
VCLK_SET = (("kit", "vclk_measured_hold.tcl", "tools/die_plan/vclk_measured_hold.tcl"),
            ("kit+", "vclk_ref.py", "tools/die_plan/vclk_ref.py"),
            ("kit+", "hold_sdc_guard.tcl", "tools/die_plan/hold_sdc_guard.tcl"),
            ("kit+", "clock_family.tcl", "physical/common_flow/clock_family.tcl"))


def vclk_set_stale(kit):
    def has(name, mark):
        p = os.path.join(kit, name)
        return os.path.isfile(p) and mark in _cur(p)

    return (os.path.isfile(os.path.join(kit, "tt_setup_repair.tcl")) and os.path.isfile(os.path.join(kit, "vclk_measured_hold.tcl"))
            and not (has("vclk_measured_hold.tcl", b"proc ot_vclk_tt_bind") and has("vclk_ref.py", b"--tt")))


def src_file(rtr, rel, roots=None):
    """FLOW-FIX-2045: path of an rt file by its repo-relative path.  In a stage job the refresher runs from an admission BUNDLE (die_plan/ + __flow__/), not from an rt tree: roots {rel dir: directory
    holding its current files} (the --src arguments) say where each repo dir lives, rt/<rel> otherwise"""
    for d in sorted((roots or {}), key=len, reverse=True):
        if rel == d or rel.startswith(d + "/"):
            return os.path.join(roots[d], rel[len(d) + 1:]) if rel != d else roots[d]
    return os.path.join(rtr, rel)


def _rt_run_kit_text(rtr, roots=None):
    import importlib.util
    dd = src_file(rtr, "tools/die_plan", roots)
    gp = os.path.join(dd, "gen_phys.py")
    if not os.path.isfile(gp):
        return None
    if dd not in sys.path:
        sys.path.insert(0, dd)
    mod = sys.modules.get("gen_phys")
    if mod is None or os.path.dirname(os.path.abspath(getattr(mod, "__file__", "") or "")) != os.path.abspath(dd):
        spec = importlib.util.spec_from_file_location("gen_phys_rt", gp)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    return getattr(mod, "RUN_KIT", None)


TAP_LINE = "uplevel #0 [list source [file join $cp_dir tap_balance.tcl]]\n"
STB_MARK = "# DIE-CORETAP-1119 (FABLE-CLOSURE lever 1, kit side)"


def patch_cts_post(kit, rtr, rec, dry=False, roots=None):
    """FLOW-FIX-2045 (COORD, DIE-CORETAP 7109ee911ef): a kit's cts_post.tcl is a PER-KIT edit of tools/die_plan/cts_post.tcl (gen inserts hook lines: clock_edge_balance, the cland_fclk_target hook ...), so it is never
    replaced whole.  A kit whose cts_post.tcl does not source subtree_balance.tcl yet gets rt's subtree-balance block (from the DIE-CORETAP comment to the line before the tap_balance source) inserted
    right before that line; every other line of the kit's file stays.  Needs exactly one tap_balance source line in the kit; idempotent.  -> True when patched"""
    p = os.path.join(kit, "cts_post.tcl")
    sp = src_file(rtr, "tools/die_plan/cts_post.tcl", roots)
    if os.path.islink(p) or not os.path.isfile(p) or not os.path.isfile(sp):
        return False
    old, new = _cur(p).decode(), open(sp).read()
    if "subtree_balance.tcl" in old or new.count(TAP_LINE) != 1 or STB_MARK not in new or old.count(TAP_LINE) != 1:
        return False
    a, b = new.index(STB_MARK), new.index(TAP_LINE)
    if a > b:
        return False
    block = new[a:b]
    rec["replaced"].append({"file": "cts_post.tcl", "src": "tools/die_plan/cts_post.tcl (subtree-balance block)", "old": blob_id(old.encode())[:12], "new": "patched", "from": "always-patch"})
    if dry:
        return True
    out = old.replace(TAP_LINE, block + TAP_LINE)
    _put(p, out.encode())
    return True


# CLAND-FCLK-SLEW 12-03: a partition kit generated before the post-CTS forwarded-clock slew check gets it while its CTS is still to be built: rt's
# cts_post.tcl check block and cland_fclk_slew.tcl.  Only kits whose land_slots.json has a hard clock-landing child.  OT_CLAND_FCLK_SLEW_CHECK=0 in
# this env keeps the old kit.
CFS_CHK = ("# CLAND-FCLK-SLEW 12-03 (begin check)", "# CLAND-FCLK-SLEW (end check)\n", "# VSN6-B 11-11 S7:")


def _hard_cland(kit):
    try:
        doc = json.load(open(os.path.join(kit, "land_slots.json")))
        return any(isinstance(v, dict) and v.get("form") == "hard_child" and str(v.get("clock_port", "")).startswith("fclk_in")
                   for v in (doc.get("buses") or {}).values())
    except (OSError, ValueError, AttributeError):
        return False


def patch_cland_slew(kit, rtr, rec, dry=False, roots=None):
    """-> True when the check is added to the kit's cts_post.tcl.  Every other line of the kit's file stays; idempotent."""
    if os.environ.get("OT_CLAND_FCLK_SLEW_CHECK", "").strip() == "0" or not _hard_cland(kit) or not _cts_to_build(kit):
        return False
    p = os.path.join(kit, "cts_post.tcl")
    sp = src_file(rtr, "tools/die_plan/cts_post.tcl", roots)
    hp = src_file(rtr, "tools/die_plan/cland_fclk_slew.tcl", roots)
    if os.path.islink(p) or not all(os.path.isfile(f) for f in (p, sp, hp)):
        return False
    old, new = _cur(p).decode(), open(sp).read()
    begin, end, anchor = CFS_CHK
    if begin in old or new.count(begin) != 1 or new.count(end) != 1:
        return False
    block = new[new.index(begin):new.index(end) + len(end)]
    if old.count(anchor) == 1:
        out = old.replace(anchor, block + anchor)
    else:
        out = old + ("" if old.endswith("\n") else "\n") + block          # a kit without the census block: check at the very end
    hook = open(hp, "rb").read()
    rec["replaced"].append({"file": "cts_post.tcl", "src": "tools/die_plan/cts_post.tcl (cland fclk slew check)", "old": blob_id(old.encode())[:12], "new": blob_id(out.encode())[:12], "from": "always-patch"})
    rec["replaced"].append({"file": "cland_fclk_slew.tcl", "src": "tools/die_plan/cland_fclk_slew.tcl", "old": "", "new": blob_id(hook)[:12], "from": "always-patch"})
    if not dry:
        _put(os.path.join(kit, "cland_fclk_slew.tcl"), hook)
        _put(p, out.encode())
    return True


BOUND_LINE = "uplevel #0 [list source /work/repair_bound.tcl]"


# BLK-CTSGRT 11-29 (C-CTS-TT-OPTIMISTIC-VS-GRT residual): the calibrated placement wire RC (rc_wire_cal.json) is installed by gen only, so a kit generated
# before it (wave items re-run or resumed, private forks, restarts at CTS) still timed CTS on the uncalibrated set_wire_rc and lost about 100 ps at the GRT
# gate (median loss without / with the overlay: QC 109 / 2.5, S81 43 / 4, HEAD 90 / 35 ps).  A gen_phys partition kit whose CTS is still to be built gets
# /work/rc_wire_cal.tcl here; tt_setup_repair.tcl sources it.
GEN_DIE_RE = re.compile(r"^# GENERATED by tools/die_plan/gen\.py phys: partition type \S+ of die_plan ([A-Za-z0-9_]+)\.")


def _cts_to_build(kit):
    """False once the kit holds a built CTS checkpoint that no recorded resume rebuilds (a routed or signed DB is never re-timed on a new basis)"""
    built = any(os.path.getsize(p) for p in glob.glob(os.path.join(glob.escape(kit), "run/results/asap7/*/*/4_cts.odb")))
    if not built:
        return True
    try:
        with open(os.path.join(kit, "resume.json")) as fh:
            return json.load(fh).get("start") in ("synth", "floorplan", "place", "cts")
    except (OSError, ValueError, AttributeError):
        return False


def _rc_cal_off(kit):
    """an explicit OT_RC_WIRE_CAL=0 (this run, or the env gen recorded in kit_env_provenance.json) is kept"""
    if os.environ.get("OT_RC_WIRE_CAL", "").strip() == "0":
        return True
    try:
        with open(os.path.join(kit, "kit_env_provenance.json")) as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return False
    return any(isinstance(doc.get(k), dict) and str(doc[k].get("OT_RC_WIRE_CAL", "")).strip() == "0" for k in ("env", "wave_env", "config_ot"))


def patch_rc_wire_cal(kit, rtr, rec, dry=False, roots=None):
    """-> True when rc_wire_cal.tcl is added.  Never replaces a file; only a die whose rc_wire_cal.json entry is "default": true"""
    out = os.path.join(kit, "rc_wire_cal.tcl")
    rc_kit = os.path.join(kit, "setRC_rcx.tcl")
    if os.path.lexists(out) or not os.path.isfile(rc_kit):
        return False
    try:
        with open(os.path.join(kit, "config.mk"), errors="replace") as fh:
            m = GEN_DIE_RE.match(fh.readline())
    except OSError:
        return False
    mod, cal = (src_file(rtr, f"tools/die_plan/{n}", roots) for n in ("rc_wire_cal.py", "rc_wire_cal.json"))
    if not m or not os.path.isfile(mod) or not os.path.isfile(cal) or _rc_cal_off(kit) or not _cts_to_build(kit):
        return False
    try:
        with open(cal) as fh:
            doc = json.load(fh)
        die = m.group(1)
        e = doc.get("dies", {}).get(die)
        if not e or not e.get("default"):
            return False
        # emit to a scratch file (the CLI also prints a status line, which must never land in the Tcl)
        with tempfile.TemporaryDirectory() as tmp:
            f = os.path.join(tmp, "rc_wire_cal.tcl")
            r = subprocess.run([sys.executable, "-I", "-B", mod, "emit", "--cal", cal, "--die", die, "--kit-rc", rc_kit, "--out", f],
                               capture_output=True, timeout=120)
            if r.returncode or not os.path.isfile(f):
                raise ValueError((r.stderr or r.stdout).decode(errors="replace").strip()[-200:])
            with open(f, "rb") as fh:
                new = fh.read()
        if b"set_wire_rc -signal" not in new:
            raise ValueError("emit wrote no set_wire_rc")
    except Exception as exc:                             # noqa: BLE001 - never stops a stage; the kit keeps its table
        rec.setdefault("kept_old", []).append(f"rc_wire_cal.tcl: {type(exc).__name__}: {exc}")
        return False
    rec["replaced"].append({"file": "rc_wire_cal.tcl", "src": f"tools/die_plan/rc_wire_cal.json v{doc.get('version')} die {die}", "old": "", "new": blob_id(new)[:12], "from": "always-patch"})
    if not dry:
        _put(out, new)
    return True


def patch_grt_hook(kit, rec, dry=False):
    """FLOW-FIX-2045: the kit's PRE_GLOBAL_ROUTE_TCL file (named in config.mk; grt_pre.tcl, cons_grt_pre.tcl, grt_pre_core.tcl, macro_ff_pre_grt.tcl ...) gets one guarded line at its END that sources
    /work/repair_bound.tcl, so the bound wraps the repair_timing_helper every earlier hook has already wrapped.  Missing config line / hook file / repair_bound.tcl in the kit = nothing.  Idempotent.  -> True when patched"""
    cfg = os.path.join(kit, "config.mk")
    try:
        txt = open(cfg).read()
    except OSError:
        return False
    ms = re.findall(r"(?m)^(?:override\s+)?export\s+PRE_GLOBAL_ROUTE_TCL\s*(?::=|=)\s*(/work/\S+\.tcl)\s*$", txt)
    # all-or-nothing refresh (FLOW-PROC-A) stages its writes: a repair_bound.tcl this same refresh creates is not on disk yet, but it is in rec["replaced"]
    staged = any(r.get("file") == "repair_bound.tcl" and r.get("from") == "always" for r in rec.get("replaced") or [])
    if not ms or not (staged or os.path.isfile(os.path.join(kit, "repair_bound.tcl"))):
        return False
    p = os.path.join(kit, ms[-1][len("/work/"):])
    if os.path.islink(p) or not os.path.isfile(p):
        return False
    body = _cur(p).decode()
    if "repair_bound.tcl" in body:
        return False
    rec["replaced"].append({"file": os.path.basename(p), "src": "repair_bound hook line", "old": blob_id(body.encode())[:12], "new": "patched", "from": "always-patch"})
    if dry:
        return True
    out = body + ("" if body.endswith("\n") else "\n") + "# FLOW-FIX-2045: bound the post-GRT repair_timing_helper (chunk + stall + wall time)\nif {[file exists /work/repair_bound.tcl]} { " + BOUND_LINE + " }\n"
    _put(p, out.encode())
    return True


OBS_LINE = "if {[file exists /work/obs_gcell_cap.tcl]} { source /work/obs_gcell_cap.tcl; ot_obsgc_add }"


def patch_post_drt(kit, rtr, rec, dry=False, roots=None, stage=None):
    """_patch_post_drt, never deferring a stage: the wrapper only helps a later re-measurement"""
    try:
        return _patch_post_drt(kit, rtr, rec, dry, roots, stage)
    except Exception as e:                               # noqa: BLE001
        rec.pop("_wrap", None)
        print(f"KIT_FLOW_REFRESH OT_PREHOOK not applied: {type(e).__name__}: {e}", flush=True)
        return False


def _patch_post_drt(kit, rtr, rec, dry=False, roots=None, stage=None):
    """SIGNOFF-INTEG A: before a kit reaches detail route, its post-route hook is wrapped so the router's database is saved first
    (tools/die_plan/route_prehook.py).  A routed kit is wrapped only for a route-stage job (it routes again).  refresh() calls this
    after the consumed-input filter: the change concerns the route step alone, so config.mk keeps its time and the kit its resume
    plan (settle_wrap).  Not wrapped = a sign-off of a database edited by that hook cannot compare it with the router's."""
    import importlib.util
    p = src_file(rtr, "tools/die_plan/route_prehook.py", roots)      # the SOURCE rt's copy only: a run bound to an older rt is not changed
    if not os.path.isfile(p):
        print("KIT_FLOW_REFRESH OT_PREHOOK not in this run's tools (no route_prehook.py): post-route hook left as is", flush=True)
        return False
    spec = importlib.util.spec_from_file_location("route_prehook_kfr", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    writes = {}
    info = mod.wrap(kit, write=writes.__setitem__, read=_cur, force=str(stage) == "route")
    if not info or info["status"] == "already":
        return False
    mod.announce(kit, info)
    if info["status"] != "wrapped":
        return False
    rec["replaced"].append({"file": "config.mk", "src": "tools/die_plan/route_prehook.py", "old": info["original"],
                            "new": mod.NAME, "from": "always-patch"})
    if dry:
        return True
    cfg, wrapper = os.path.join(str(kit), "config.mk"), os.path.join(str(kit), mod.NAME)
    staged = {t[0] for t in (_TXN or [])}
    old_cfg = os.stat(cfg).st_mtime_ns
    hook = info["original"]
    hook = os.path.join(str(kit), hook[len("/work/"):] if hook.startswith("/work/") else hook.lstrip("/"))
    times = {wrapper: os.stat(hook).st_mtime_ns if os.path.isfile(hook) else old_cfg}
    for p in writes:                                      # a file no other pass rewrites keeps its time
        if p != wrapper and p not in staged and os.path.isfile(p):
            times[p] = os.stat(p).st_mtime_ns
    with open(cfg, "rb") as f:
        before = hashlib.sha256(f.read()).hexdigest()
    rec["_wrap"] = dict(times=times, config_before=None if cfg in staged else before,
                        config_after=hashlib.sha256(writes[cfg]).hexdigest(), wrapper=hashlib.sha256(writes[wrapper]).hexdigest(),
                        name=mod.NAME)
    for p, data in writes.items():                        # one transaction: all three writes or none
        _put(p, data)
    return True


def settle_wrap(kit, w):
    """after the commit of a wrapper: give the written files their times and move the resume content baselines (the dot file and an
    automatic resume.json) from the old config.mk to the new one, so that no earlier step looks changed"""
    for p, ns in w["times"].items():
        try:
            os.utime(p, ns=(ns, ns))
        except OSError:
            pass
    for name, key in ((".kit_resume_inputs.json", None), ("resume.json", "input_sha")):
        p = os.path.join(str(kit), name)
        try:
            with open(p) as f:
                d = json.load(f)
            base = d if key is None else (d.get(key) if d.get("auto") else None)
            if not isinstance(base, dict) or not w["config_before"] or base.get("config.mk") != w["config_before"]:
                continue
            base["config.mk"], base[w["name"]] = w["config_after"], w["wrapper"]
            with open(p + ".tmp", "w") as f:
                json.dump(d, f, indent=1)
            os.replace(p + ".tmp", p)
        except (OSError, ValueError, AttributeError):
            continue


def signoff_bundle_names(data):
    """the SIGNOFF_BUNDLE list a signoff.py declares, read without running it; () when it has none"""
    import ast
    try:
        for node in ast.parse(data).body:
            if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "SIGNOFF_BUNDLE" for t in node.targets):
                return tuple(n for n in ast.literal_eval(node.value) if isinstance(n, str) and os.path.basename(n) == n)
    except (SyntaxError, ValueError, TypeError):
        pass
    return ()


def add_missing_bundle_files(kit, rtr, rec, dry=False, roots=None):
    """files of the sign-off bundle list that the kit lacks are added: the passes only replace files a kit already has, so a refreshed
    signoff.py would otherwise arrive without the modules it newly needs.  The list is the one of the signoff.py the kit will have, the
    files come from the same source tools.  An added file takes signoff.py's earlier time (no resume plan changes).  -> names added"""
    p = os.path.join(kit, "signoff.py")
    if os.path.islink(p) or not os.path.isfile(p):
        return []
    added, paths = [], []
    for name in signoff_bundle_names(_cur(p)):
        q = os.path.join(kit, name)
        if os.path.lexists(q) or any(t[0] == q for t in (_TXN or [])):
            continue
        for d in DIRS:
            sp = src_file(rtr, f"{d}/{name}", roots)
            if os.path.isfile(sp):
                break
        else:
            rec.setdefault("kept_old", []).append(f"{name}: named by the sign-off bundle list but not in the source tools")
            continue
        with open(sp, "rb") as f:
            data = f.read()
        rec["replaced"].append({"file": name, "src": f"{d}/{name}", "old": "", "new": blob_id(data)[:12], "from": "bundle-add"})
        added.append(name)
        if not dry:
            _put(q, data)
            paths.append(q)
    if paths:
        rec["_added_times"] = (paths, os.stat(p).st_mtime_ns)
    return added


def patch_obs_hook(kit, rec, dry=False):
    """FLOW-OPS-1000: a kit grt_pre.tcl from before f56d99cf55 (it holds the PG-track-truth hook, ot_pgtt_add, but no obs_gcell_cap source) gets the
    obs_gcell_cap line at its END, which is where rt's grt_pre.tcl has it (after PG-track-truth, before global_route).  OT_OBS_GCELL_CAP=0 still turns
    it off inside the helper.  Missing grt_pre.tcl / helper, a symlink, or a file that already names the helper = nothing.  Idempotent.  -> True when patched"""
    p = os.path.join(kit, "grt_pre.tcl")
    h = os.path.join(kit, "obs_gcell_cap.tcl")
    if os.path.islink(p) or not os.path.isfile(p) or not (os.path.isfile(h) or any(t[0] == h for t in (_TXN or []))):
        return False
    body = _cur(p).decode()
    if "obs_gcell_cap" in body or "ot_pgtt_add" not in body:
        return False
    rec["replaced"].append({"file": "grt_pre.tcl", "src": "obs_gcell_cap hook line", "old": blob_id(body.encode())[:12], "new": "patched", "from": "always-patch"})
    if dry:
        return True
    out = body + ("" if body.endswith("\n") else "\n") + "# FLOW-OPS-1000: sliver-gcell GRT cap (FLOW-OBS-GCELL, main f56d99cf55) for a kit generated before it\n" + OBS_LINE + "\n"
    _put(p, out.encode())
    return True


def always_pass(kit, rtr, rec, dry=False, roots=None):
    """replace the ALWAYS files present in the kit by rt's copy when they differ.  -> list of replaced names (also appended to rec['replaced'] with from='always')"""
    out = []
    vclk = VCLK_SET if vclk_set_stale(kit) else ()
    for where, name, srcrel in ALWAYS + vclk:
        p = os.path.join(kit, name) if where in ("kit", "kit+") else os.path.join(os.path.dirname(kit.rstrip("/")), name)
        if os.path.islink(p) or (not os.path.isfile(p) and where != "kit+"):
            continue
        try:
            if srcrel == "gen_phys.RUN_KIT":
                txt = _rt_run_kit_text(rtr, roots)
                new = txt.encode() if txt else None
            else:
                sp = src_file(rtr, srcrel, roots)
                new = open(sp, "rb").read() if os.path.isfile(sp) else None
        except Exception as e:                       # noqa: BLE001 - a missing / broken rt file never stops a stage
            rec.setdefault("kept_old", []).append(f"{name}: {type(e).__name__}: {e}")
            continue
        if not new:
            continue
        data = _cur(p) if os.path.isfile(p) else b""
        if new == data and os.path.isfile(p):
            continue
        rec["replaced"].append({"file": name, "src": srcrel, "old": blob_id(data)[:12], "new": blob_id(new)[:12], "from": "always"})
        out.append(name)
        if dry:
            continue
        _put(p, new, kind="runner" if where == "runner" else "kit")
    if patch_cts_post(kit, rtr, rec, dry, roots):
        out.append("cts_post.tcl")
    if patch_cland_slew(kit, rtr, rec, dry, roots):
        out.append("cland_fclk_slew")
    if patch_grt_hook(kit, rec, dry):
        out.append("grt_hook")
    if patch_obs_hook(kit, rec, dry):
        out.append("obs_hook")
    if patch_rc_wire_cal(kit, rtr, rec, dry, roots):
        out.append("rc_wire_cal.tcl")
    return out


LATE_STAGES = {"cts": "cts", "grt": "grt", "route": "route", "finish": "route"}


def _kit_resume(kit):
    """the copy beside this script (the launching tool), else the kit's own kit_resume.py; None when neither loads"""
    import importlib.util
    # P-RESUME-GATE-FROM-LAUNCHER 11-29: the launching tool's copy first (a kit on an old rt carries that rt's check; see signoff_chain.prepare_reviewed_place)
    mine, own = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit_resume.py"), os.path.join(kit, "kit_resume.py")
    for p in ((own, mine) if os.environ.get("OT_KIT_RESUME_FROM_KIT") == "1" else (mine, own)):
        try:
            if os.path.isfile(p):
                spec = importlib.util.spec_from_file_location("_kfr_kit_resume", p)
                mod = importlib.util.module_from_spec(spec)
                was, sys.dont_write_bytecode = sys.dont_write_bytecode, True     # never write a __pycache__ into the kit
                try:
                    spec.loader.exec_module(mod)
                finally:
                    sys.dont_write_bytecode = was
                return mod
        except Exception:                                # noqa: BLE001 - no guard rather than no refresh
            continue
    return None


def consumed_inputs(kit, stage):
    """P-PRIVATE-CONT-VISUAL-REGATE (COORD 11-29, REVIEW-NOW-QC: 'REVIEWED PLACE REFUSED: stock resume cannot reuse the reviewed detailed
    placement'): a cts/grt/route refresh replaced ot_keep_regs.tcl (SYNTH_CANONICALIZE_TCL, read at synth) after place, so kit_resume saw a
    synth input newer than the placed checkpoint and every reviewed or stock resume had to redo synth and place.  A top-level kit file that
    kit_resume classifies as read at a step BEFORE this stage, where that step is complete in K/run, was already consumed by the checkpoint
    the stage continues from: it is kept (record kept_consumed).  -> {file: step}"""
    late = LATE_STAGES.get(str(stage))
    kr = _kit_resume(kit) if late else None
    if kr is None:
        return {}
    try:
        ck = kr.checkpoint(kit)
        files, _ = kr.input_files(kit)
        texts = {}
        for rel in files:
            p = os.path.join(kit, rel)
            if os.path.getsize(p) <= kr.TEXT_MAX and not rel.endswith((".odb", ".lef", ".lib", ".gz")):
                with open(p, errors="replace") as fh:
                    texts[rel] = fh.read()
        with open(os.path.join(kit, "config.mk")) as fh:
            config = kr.parse_config(fh.read())
        texts.pop("config.mk", None)
        stage_of = kr.classify(texts, files, config)
    except Exception:                                    # noqa: BLE001 - an unreadable kit keeps the old behaviour
        return {}
    done = {s for s, st in (ck.get("steps") or {}).items() if st.get("complete") and st.get("passed")}
    return {rel: st for rel, st in stage_of.items()
            if "/" not in rel and st in kr.IDX and st in done and kr.IDX[st] < kr.IDX[late]}


def refresh(kit, stage, rt=RT, dry=False, index=None, src=None, sha=None, die_src=None, gen_tools=None):
    """all or nothing (FLOW-PROC-A): the passes stage their writes, commit() applies all of them or none (PartialRefresh)"""
    global _TXN
    outer, _TXN = _TXN, []
    try:
        rec = _plan(kit, stage, rt, dry, index, src, sha, die_src)
        if gen_tools:
            edited_copies(kit, os.path.realpath(rt), gen_tools, rec, dry, dict(src or {}))
        if not dry and os.path.isfile(os.path.join(kit, "ft_polarity_local_sites.tsv")):
            hook = os.path.join(kit, "ft_polarity_local.tcl")
            if not os.path.isfile(hook) or b"proc fpl_load_exact_sites" not in _cur(hook):
                raise PartialRefresh("authored FT polarity sites require a compatible placement hook")
        txn = list(_TXN)
    finally:
        _TXN = outer
    cons = consumed_inputs(kit, stage)
    if cons:
        keep = {os.path.join(kit, n) for n in cons}
        kept = sorted(os.path.basename(p) for p, *_ in txn if p in keep)
        if kept:
            txn = [t for t in txn if t[0] not in keep]
            rec["kept_consumed"] = [f"{n} (read at {cons[n]}, already run)" for n in kept]
            rec["replaced"] = [r for r in rec.get("replaced") or [] if not (isinstance(r, dict) and r.get("file") in kept)]
    outer, _TXN = _TXN, txn                              # the route wrapper joins the same transaction, past the consumed filter
    try:
        try:                                             # protective only: never a deferred stage
            add_missing_bundle_files(kit, os.path.realpath(rt), rec, dry, dict(src or {}))
        except Exception as e:                           # noqa: BLE001
            rec.pop("_added_times", None)
            print(f"KIT_FLOW_REFRESH sign-off bundle files not added: {type(e).__name__}: {e}", flush=True)
        patch_post_drt(kit, os.path.realpath(rt), rec, dry, dict(src or {}), stage)
        txn = list(_TXN)
    finally:
        _TXN = outer
    rec["_kit"] = kit
    wrapped, new_files = rec.pop("_wrap", None), rec.pop("_added_times", None)
    try:
        if not dry:
            commit(txn, rec)
            if wrapped:
                settle_wrap(kit, wrapped)
            for q in (new_files or ((), 0))[0]:
                try:
                    os.utime(q, ns=(new_files[1],) * 2)
                except OSError:
                    pass
    finally:
        rec.pop("_kit", None)
    tr = rec.pop("_tools_rev", None)
    if tr and not dry:
        write_tools_rev(kit, rec, *tr)
    return rec


# a flow tool that imports another travels with it: the index pass only replaces files a kit already has, so a refreshed tool whose
# new version imports a NEW file would die at its first stage (12-03: refreshed merged_gds_drc.py without view_sources.py -> every
# kit with macro LEFs would sign merged_gds_drc NOT RUN)
IMPORTED = {"merged_gds_drc.py": ("view_sources.py",), "merged_drc_record.py": ("view_sources.py",),
            "kit_contract.py": ("pin_width.py",), "master_slice.py": ("pin_width.py",), "core_infra.py": ("pin_width.py",),       # PIN-WIDTH 12-25
            "kit_preflight.py": ("pin_track.py", "kit_hooks_check.py")}       # PINTRACK-1219: kit_preflight's macro_pin_track check; HOOK-FILES 12-25: its hook_files check


def imports_pass(kit, rtr, rec, dry=False, roots=None):
    """create beside every IMPORTED tool of the kit the file its (refreshed) content imports.  -> names created"""
    made = []
    for owner, deps in sorted(IMPORTED.items()):
        p = os.path.join(kit, owner)
        if os.path.islink(p) or not os.path.isfile(p):
            continue
        data = _cur(p)                                   # staged content when this refresh replaces it
        if dry and any(r.get("file") == owner for r in rec.get("replaced") or []):
            sp = src_file(rtr, "tools/die_plan/" + owner, roots)
            data = open(sp, "rb").read() if os.path.isfile(sp) else data
        for dep in deps:
            q = os.path.join(kit, dep)
            if ("import " + dep[:-3]).encode() not in data or os.path.exists(q) or dep in made:
                continue
            sp = src_file(rtr, "tools/die_plan/" + dep, roots)
            if not os.path.isfile(sp):                   # the tools run without it (no flags); never a deferred stage
                rec.setdefault("kept_old", []).append(f"{dep}: {sp} missing")
                continue
            new = open(sp, "rb").read()
            rec["replaced"].append({"file": dep, "src": "tools/die_plan/" + dep, "old": "-", "new": blob_id(new)[:12], "from": "imported by " + owner})
            made.append(dep)
            if not dry:
                _put(q, new)
    return made


def _plan(kit, stage, rt=RT, dry=False, index=None, src=None, sha=None, die_src=None):
    rtr = os.path.realpath(rt)
    roots = dict(src or {})                              # rel dir -> directory holding its current files (default rt/<rel dir>)
    rec = {"t": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "stage": stage, "rt": rtr, "host": socket.gethostname().split(".")[0],
           "replaced": [], "kept_old": [], "note": ""}
    if sha:
        rec["sha"] = sha
    else:
        try:
            rec["sha"] = json.load(open(rtr + ".manifest.json")).get("sha", "")
        except (OSError, ValueError):
            rec["sha"] = os.path.basename(rtr)
    ip = index or os.path.join(rtr, INDEX)
    try:
        idx = json.load(open(ip))
    except (OSError, ValueError):
        rec["note"] = f"SKIPPED: no flow blob index {ip}: nothing replaced by the index pass"
        always_pass(kit, rtr, rec, dry, roots)
        if die_src:
            _die_pass(kit, rec, rtr, die_src, dry)
        imports_pass(kit, rtr, rec, dry, roots)
        return rec
    if idx.get("sha") and not sha:
        rec["sha"] = idx["sha"]
    known = idx.get("blobs") or {}                       # rel -> [blob ids on main]
    by_name = {}
    for rel in known:
        by_name.setdefault(os.path.basename(rel), []).append(rel)
    for name in sorted(os.listdir(kit)):
        p = os.path.join(kit, name)
        if name in NEVER or not name.endswith(EXT) or os.path.islink(p) or not os.path.isfile(p):
            continue
        rels = [r for r in by_name.get(name, []) if any(r == f"{d}/{name}" for d in DIRS)]
        if not rels:
            continue
        data = _cur(p)
        b = blob_id(data)
        rel = next((r for r in rels if b in known[r]), None)
        if rel is None:
            continue                                     # generated or edited at gen: not a copy of main
        d = os.path.dirname(rel)
        cur = os.path.join(roots[d], os.path.basename(rel)) if d in roots else os.path.join(rtr, rel)
        if not os.path.isfile(cur):
            rec["kept_old"].append(f"{name} ({rel} gone from main)")
            continue
        new = open(cur, "rb").read()
        if new == data:
            continue
        rec["replaced"].append({"file": name, "src": rel, "old": b[:12], "new": blob_id(new)[:12]})
        if dry:
            continue
        _put(p, new)
    always_pass(kit, rtr, rec, dry, roots)
    if die_src:
        _die_pass(kit, rec, rtr, die_src, dry)
    imports_pass(kit, rtr, rec, dry, roots)
    return rec


def edited_copies(kit, rtr, gen_tools, rec, dry=False, roots=None):
    """FLOW-REFRESH-ALL-1124 (COORD 17:2x, GUTTER-LAND-CARVE f44a5a05c846 hand-patched into kits): every flow script of the tools tree gen ran
    from (gen_tools: the composed launch tree / die tree) reaches the kit from the newest rt, also when gen EDITED its copy by appending or
    prefixing text (clock_taps.tcl + 'source /work/landing_exports.tcl', reset_taps.tcl after 'set rt_leaf_tap ...').  A kit file equal to the
    gen-time file G plus a suffix S becomes rt + S; prefix P + G becomes P + rt.  A verbatim copy is the index pass's; a file edited inside, or one
    gen wrote itself (no G), is never touched.  BIND-PIN generator files are not kit files (they stay in the pinned launch tree).  -> [names]"""
    out = []
    gt = os.path.realpath(gen_tools)
    if gt == os.path.realpath(rtr):
        return out
    for name in sorted(os.listdir(kit)):
        p = os.path.join(kit, name)
        if name in NEVER or not name.endswith(EXT) or os.path.islink(p) or not os.path.isfile(p):
            continue
        for d in DIRS:
            gp, rp = os.path.join(gt, d, name), src_file(rtr, f"{d}/{name}", roots)
            if not (os.path.isfile(gp) and os.path.isfile(rp)):
                continue
            g, new, data = open(gp, "rb").read(), open(rp, "rb").read(), _cur(p)
            if not g or g == new or data == g or data == new:
                break
            if data.startswith(g):
                out_b, how = new + data[len(g):], "suffix"
            elif data.endswith(g):
                out_b, how = data[:len(data) - len(g)] + new, "prefix"
            else:
                break
            if out_b == data:
                break
            rec["replaced"].append({"file": name, "src": f"{d}/{name}", "old": blob_id(data)[:12], "new": blob_id(out_b)[:12], "from": f"edited-copy ({how} kept)"})
            out.append(name)
            if not dry:
                _put(p, out_b)
            break
    return out


def _die_pass(kit, rec, rtr, die_src, dry):
    rep, rt_files, die_only = die_tree_copies(kit, rtr, os.path.realpath(die_src), dry)
    rec["replaced"].extend(rep)
    for r in rec["replaced"]:                            # index-pass replacements are rt files too
        rt_files.setdefault(r["file"], r["src"])
    rec["_tools_rev"] = (rt_files, die_only)              # written after the commit (it lists what the kit now holds)


def read_bind(kit):
    try:
        b = json.load(open(os.path.join(kit, RUN_BIND)))
        return b if isinstance(b, dict) and re.fullmatch(r"[0-9a-f]{12}", str(b.get("sha12", ""))) else None
    except (OSError, ValueError):
        return None


def legacy_bind(kit):
    """a kit refreshed before RUN-BIND existed (in flight at deploy, e.g. held at WAIT-VISUAL): the run is bound to the rt of its LAST
    flow_refresh.jsonl record that applied a snapshot (REVIEWED-RESUME-RT-MOVE), else None"""
    try:
        lines = open(os.path.join(kit, "flow_refresh.jsonl")).read().splitlines()
    except OSError:
        return None
    for ln in reversed(lines[-200:]):
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        s = str(r.get("sha") or "")
        if r.get("partial") or r.get("error") or not re.fullmatch(r"[0-9a-f]{12,40}", s):
            continue
        return {"sha12": s[:12], "sha": s, "bound_at_stage": r.get("stage", "") or "?", "legacy": True}
    return None


def write_bind(kit, sha, stage, first, prev=None):
    """K/.rt_pin_run.json: the rt snapshot this run is bound to (copy + rename)"""
    s12 = str(sha)[:12]
    doc = {"rt": f"rt/{s12}", "sha12": s12, "sha": sha, "dir": os.path.join(RT_ROOT, s12), "bound_at_stage": (prev or {}).get("bound_at_stage", stage),
           "bound_t": (prev or {}).get("bound_t", time.strftime("%Y-%m-%d %H:%M:%S %Z")) if not first else time.strftime("%Y-%m-%d %H:%M:%S %Z"),
           "last_stage": stage, "last_t": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "host": socket.gethostname().split(".")[0]}
    if first:
        doc["bound_at_stage"] = stage
    tmp = os.path.join(kit, f".{RUN_BIND}.{os.getpid()}")
    with open(tmp, "w") as f:
        json.dump(doc, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, os.path.join(kit, RUN_BIND))
    return doc


def own_sha(rt, index=None, sha=None):
    """the sha of the tools this refresh would apply (as _plan computes it), '' when unknown"""
    if sha:
        return sha
    rtr = os.path.realpath(rt)
    for f, k in ((index or os.path.join(rtr, INDEX), "sha"), (rtr + ".manifest.json", "sha")):
        try:
            v = json.load(open(f)).get(k) or ""
            if v:
                return v
        except (OSError, ValueError, AttributeError):
            pass
    b = os.path.basename(rtr)
    return b if re.fullmatch(r"[0-9a-f]{12,40}", b) else ""


def resolve_bind(kit, stage, mode, rt, index=None, src=None, sha=None):
    """-> (action, rt, index, src, sha, bind, line): action 'refresh' (with the possibly re-targeted source) or 'keep' (bound, snapshot not
    visible: change nothing).  mode: new | keep"""
    mine = own_sha(rt, index, sha)
    b = read_bind(kit)
    if b is None and mode != "new" and stage != "gen":
        b = legacy_bind(kit)
    if os.environ.get("OT_RT_RUN_BIND", "1") == "0" or not mine:
        return "refresh", rt, index, src, sha, None, ""
    if mode == "new" or b is None:
        return "refresh", rt, index, src, sha, ("new", b), f"KIT_RT_BIND new run at stage {stage}: rt {mine[:12]}" + (f" (was {b['sha12']})" if b else "")
    if b["sha12"] == mine[:12]:
        return "refresh", rt, index, src, sha, ("same", b), ""
    d = os.path.join(RT_ROOT, b["sha12"])
    if os.path.isdir(os.path.join(d, "tools", "die_plan")):
        return ("refresh", d, None, None, None, ("bound", b),
                f"KIT_RT_BIND stage {stage}: run bound to rt {b['sha12']} (since {b.get('bound_at_stage')}); refreshing from it, not {mine[:12]}")
    if os.path.isdir(RT_ROOT) and os.path.isdir(os.path.join(RT_ROOT, mine[:12])) and not os.path.isdir(d):
        return ("refresh", rt, index, src, sha, ("lost", b),
                f"KIT_RT_BIND LOST stage {stage}: bound rt {b['sha12']} is gone from this host; rebinding the run to {mine[:12]}")
    return "keep", rt, index, src, sha, ("kept", b), (f"KIT_RT_BIND stage {stage}: run bound to rt {b['sha12']}, not visible here (sealed job); "
                                                      f"the kit keeps that snapshot's files ({mine[:12]} not applied)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--kit", required=True)
    ap.add_argument("--stage", default="")
    ap.add_argument("--rt", default=RT)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--index", default="", help="flow blob index (default RT/tools/.flow_blobs.json)")
    ap.add_argument("--src", action="append", default=[], help="REL_DIR=DIR: current files of REL_DIR are in DIR (a staged copy)")
    ap.add_argument("--sha", default="")
    ap.add_argument("--die-src", default="", help="the die source tree: kit scripts that are its copies are replaced by rt's; writes K/tools_rev.json")
    ap.add_argument("--gen-tools", default="", help="FLOW-REFRESH-ALL-1124: the tools tree gen ran from (launch tree); appended / prefixed gen edits of its flow scripts are carried onto rt's file")
    ap.add_argument("--run-bind", choices=("keep", "new"), default="keep", help="RUN-BIND: new = this refresh starts a run (binds the kit to this rt); "
                    "keep = a later stage / resume of the bound run")
    a = ap.parse_args(argv)
    kit = os.path.abspath(a.kit)
    if os.environ.get("OT_FLOW_REFRESH", "1") == "0" or os.path.exists(os.path.join(kit, ".no_flow_refresh")):
        print("KIT_FLOW_REFRESH SKIPPED: off (OT_FLOW_REFRESH=0 or KIT/.no_flow_refresh)", flush=True)
        return 0
    mode = "new" if a.stage == "gen" else a.run_bind
    act, rt, index, src, sha, bind, line = resolve_bind(kit, a.stage, mode, a.rt, a.index or None, dict(x.split("=", 1) for x in a.src), a.sha or None)
    if line:
        print(line, flush=True)
    if act == "keep":
        if not a.dry:
            write_bind(kit, bind[1]["sha"], a.stage, False, bind[1])
            try:
                with open(os.path.join(kit, "flow_refresh.jsonl"), "a") as f:
                    f.write(json.dumps({"t": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "stage": a.stage, "sha": bind[1]["sha"], "replaced": [],
                                        "run_bind": "kept", "note": line, "host": socket.gethostname().split(".")[0]}, sort_keys=True) + "\n")
            except OSError:
                pass
        print(f"KIT_FLOW_REFRESH stage {a.stage} rt {bind[1]['sha12']} replaced 0: (run bound)", flush=True)
        return 0
    try:
        rec = refresh(kit, a.stage, rt, a.dry, index=index, src=src, sha=sha, die_src=a.die_src or None,
                      gen_tools=a.gen_tools or None)
        if bind:
            rec["run_bind"] = bind[0]
            if not a.dry and rec.get("sha"):
                write_bind(kit, rec["sha"], a.stage, bind[0] in ("new", "lost") or bind[1] is None, bind[1])
    except Exception as e:                               # noqa: BLE001 - all or nothing: the kit is unchanged, the caller defers the stage
        rec = {"t": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "stage": a.stage, "error": f"{type(e).__name__}: {e}", "partial": True,
               "host": socket.gethostname().split(".")[0]}
    if not a.dry:
        try:
            with open(os.path.join(kit, "flow_refresh.jsonl"), "a") as f:
                f.write(json.dumps(rec, sort_keys=True) + "\n")
        except OSError:
            pass
    print(f"KIT_FLOW_REFRESH stage {a.stage} rt {str(rec.get('sha'))[:12]} replaced {len(rec.get('replaced') or [])}: "
          + " ".join(r["file"] for r in rec.get("replaced") or []) + (f" ({rec.get('note') or 'SKIPPED: ' + str(rec.get('error'))})" if rec.get("note") or rec.get("error") else "")
          + (f" runner_override {rec['runner_override']}" if rec.get("runner_override") else ""), flush=True)
    if rec.get("partial"):
        print(f"KIT_FLOW_REFRESH FAIL FLOW-REFRESH-PARTIAL: stage {a.stage} on {rec.get('host')}: {rec.get('error')}; nothing in the kit was changed "
              f"(all or nothing); the stage is deferred, not launched on stale flow files", flush=True)
        return PARTIAL_RC
    return 0


def runner_override(kit, since=0.0):
    """the refreshed runner a sealed job must run instead of its read-only input (the LAST flow_refresh.jsonl record names it), else None"""
    try:
        lines = open(os.path.join(kit, "flow_refresh.jsonl")).read().splitlines()
        rec = json.loads(lines[-1]) if lines else {}
    except (OSError, ValueError):
        return None
    alt = rec.get("runner_override")
    if alt and os.path.isfile(alt) and os.path.getmtime(alt) >= since - 5:
        return alt
    return None


if __name__ == "__main__":
    sys.exit(main())
