#!/usr/bin/env python3
"""FCLK-OUT-GUARD 12-25 (TOOLFIX for COORD / S81-LINT): forwarded clock outputs of an S81 kit.  A wrong setting stops, a timing value never does.

    pre     KIT [--ports FILE]     STOP when the kit has forwarded clock outputs and their balance would not run: switch off, no target, a hook missing or skipped by
                                   STAGE1-FAST, cland_up not left out by name.  At the start of run_kit.sh (ports = the pins of io.tcl), and again at the start of
                                   pre_cts.tcl for a kit that resumes there (FILE = the output ports of the placed database)
    check   KIT --odb DB --sdc SDC --tt-libs "..." --ff-libs "..." [--stage cts|routed] [--rc placement|extract|spef --spef F] [--out DIR]
                                   measures TT and FF (fclk_out_measure.tcl), compares every port with its receiver's window and writes fclk_out_<stage>.json bound to the
                                   sha256 of DB, plus fclk_out_<stage>_advisory.log.  A port outside its window is a WARN with the distance, never a stop (OWNER 11-03: only
                                   the sign-off blocks).  STOP only when the log shows that the balance step did not run on this database
rc 0 go on, 3 stop.  KIT/fclk_out_trial.on (gen env OT_FCLK_OUT_TRIAL=1) turns a stop into a DO_NOT_COUNT kit that runs on; probe_through.on lists it in PROBE_STOPS.log.

Limits per data port: KIT/fclk_limits.tsv (fclk_limits/FCLK-LIMITS-LEAVES-v1.tsv, S81-LINT).  TT latest data - clock <= max_TT, FF earliest data - clock >= min_FF, raw
arrivals (the uncertainty is in min_FF).  OPEN or no line = the stock window OT_FWB_WIN_LO / _HI.  fclk_out_cland_up is never delayed; its status bits are compared with
their own lines only, without one they are printed as not checked."""
import argparse
import csv
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMITS = "fclk_limits/FCLK-LIMITS-LEAVES-v1.tsv"
FILES = ("fclk_out_guard.py", "fclk_out_measure.tcl", "sender_margin_probe.tcl")
META, TRIAL, KIT_LIMITS = "fclk_out_guard.json", "fclk_out_trial.on", "fclk_limits.tsv"
STATUS_CLOCK = "fclk_out_cland_up"
# hooks of the clock step that stage1_fast.py can skip and a counted kit with forwarded clock outputs needs (COORD 12-25)
BALANCE = ("fwdclk_balance.tcl", "tap_balance.tcl", "subtree_balance.tcl", "leaf_affinity.tcl", "tap_insertion.tcl")
WIN_LO, WIN_HI, HI = -385.0, 171.6, 60.0                 # fwdclk_balance.tcl defaults
HOOK = """
# FCLK-OUT-GUARD 12-25: the kit stops here when it has forwarded clock outputs and their balance would not run (fclk_out_guard.py)
set ot_fog_f [open /work/fclk_out_ports.txt w]
foreach ot_fog_b [[ord::get_db_block] getBTerms] { if {[$ot_fog_b getIoType] eq "OUTPUT"} { puts $ot_fog_f [$ot_fog_b getName] } }
close $ot_fog_f
if {[catch {exec python3 -I /work/fclk_out_guard.py pre /work --ports /work/fclk_out_ports.txt 2>@1} ot_fog_t]} { puts $ot_fog_t; error "OT_FCLK_OUT_GUARD stop before the clock step" }
puts $ot_fog_t
"""
# before global route, on the database that goes there (after the tap pre-pass and the hold build)
RUN_STEP = r"""  if [ \$rc = 0 ] && [ -f /work/fclk_out_guard.py ] && [ -z \"\$G5X\" ] && { [ $GOAL = cts ] || [ $GOAL = grt ] || [ $GOAL = route ] || [ $GOAL = finish ]; }; then \
    python3 -I /work/fclk_out_guard.py check /work --stage cts --odb \"\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1)\" --sdc \"\$(ls /work/run/results/asap7/*/base/4_cts.sdc 2>/dev/null | head -1)\" \
      --tt-libs \"\$(\$M print-TC_LIB_FILES 2>/dev/null | sed -n 's/^TC_LIB_FILES *[:=] *//p')\" --ff-libs \"\$(\$M print-BC_LIB_FILES 2>/dev/null | sed -n 's/^BC_LIB_FILES *[:=] *//p')\" > /work/fclk_out_guard.log 2>&1; fogrc=\$?; grep -h OT_FCLK_OUT /work/fclk_out_guard.log | tail -40; rm -f /work/postcts_advisory.log; [ ! -f /work/fclk_out_cts_advisory.log ] || cp /work/fclk_out_cts_advisory.log /work/postcts_advisory.log; \
    if [ \$fogrc != 0 ]; then echo \"FAIL_POSTCTS forwarded clock outputs (rc \$fogrc, fclk_out_guard.log): \$(grep -h -m1 'OT_FCLK_OUT STOP' /work/fclk_out_guard.log || echo 'no verdict')\" | tee -a /work/FAIL_POSTCTS; rc=4; fi; fi; \
"""
# host side, after stage1_fast.py has put its guards into the hooks and before the container: no synthesis or placement is spent on a kit with a wrong setting
START_STEP = r"""if [ -f "$K/fclk_out_guard.py" ] && [ "$GOAL" != synth ]; then OT_S1="$S1" python3 -I "$K/fclk_out_guard.py" pre "$K" 2>&1 | tee "$K/fclk_out_pre.log"; if [ "${PIPESTATUS[0]}" != 0 ]; then echo "FAIL_PREFLOOR forwarded clock outputs: $(grep -m1 'OT_FCLK_OUT STOP' "$K/fclk_out_pre.log" || echo 'no verdict (fclk_out_pre.log)')" | tee -a "$K/FAIL_PREFLOOR"; exit 10; fi; fi
"""
START_ANCHOR = "# ROUTECUT-FORCE 12-16:"
# postcts_advisory.log is rewritten by the pre-route gate; the port results go back in
ADVISORY_RM = "rm -f /work/postcts_advisory.log; "
ADVISORY_KEEP = "[ ! -f /work/fclk_out_cts_advisory.log ] || cp /work/fclk_out_cts_advisory.log /work/postcts_advisory.log; "
RUN_ANCHOR = r"  if [ \$rc = 0 ] && [ -z \"\$G5X\" ] && { [ $GOAL = cts ] || [ $GOAL = grt ] || [ $GOAL = route ] || [ $GOAL = finish ]; } && grep -Eq '^export OT_NET_LOAD_GATE"


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


# ---- kit generation ----
def install(kd, die, tn, env=None):
    """S81 only: files, the pre_cts.tcl hook and the explicit target in config.mk.  Any other die: nothing written -> False"""
    env = os.environ if env is None else env
    if die != "s81":
        return False
    kd = Path(kd)
    for f in FILES:
        shutil.copyfile(HERE / f, kd / f)
    shutil.copyfile(HERE / LIMITS, kd / KIT_LIMITS)
    (kd / META).write_text(json.dumps(dict(type=tn, die=die, limits=Path(LIMITS).name, limits_sha256=sha(HERE / LIMITS)), indent=1) + "\n")
    if env.get("OT_FCLK_OUT_TRIAL", "").strip() == "1":
        (kd / TRIAL).write_text("OT_FCLK_OUT_TRIAL=1: a stop of the forwarded clock outputs marks the kit DO_NOT_COUNT and it runs on\n")
    pre = kd / "pre_cts.tcl"
    pre.write_text(HOOK.lstrip("\n") + pre.read_text())
    cfg = kd / "config.mk"
    text = cfg.read_text()
    if re.search(r"^export OT_FWDCLK_BALANCE = 1$", text, re.M) and not re.search(r"^export OT_FWB_HI\b", text, re.M):
        cfg.write_text(text + f"# FCLK-OUT-GUARD: the balance target, written out (the hook's own default)\nexport OT_FWB_HI = {HI:g}\n")
    return True


def runner(text, kits):
    """the kit runner with the start check and the check before global route when a kit of this folder carries the guard; else unchanged"""
    if not any((Path(k) / "fclk_out_guard.py").is_file() for k in kits):
        return text
    for anchor, new in ((ADVISORY_RM, ADVISORY_RM + ADVISORY_KEEP), (RUN_ANCHOR, RUN_STEP + RUN_ANCHOR), (START_ANCHOR, START_STEP + START_ANCHOR)):
        if text.count(anchor) != 1:
            raise ValueError(f"fclk_out_guard: cannot find the place of the check in the kit runner: {anchor[:60]}")
        text = text.replace(anchor, new)
    return text


# ---- pure judging ----
def clock_of(port):
    return re.sub(r"\[\d+\]$", "", port)


def data_clocks(ports):
    """{fclk_out port: [its data ports]} of the outputs of a database; fclk_out_cland_up (status bits only) is not one"""
    names = {}
    for p in ports:
        names.setdefault(clock_of(p), []).append(p)
    out = {}
    for p in ports:
        c = clock_of(p)
        if c.startswith("fclk_out_") and c != STATUS_CLOCK:
            x = c[len("fclk_out_"):]
            d = names.get(x, []) + names.get("cland_fstart_out_" + x, [])
            if d:
                out[p] = d
    return out


def kit_setting(kit, name, env=None):
    """what the clock step will read: the environment of make, else the last export in config.mk"""
    env = os.environ if env is None else env
    if env.get(name, "").strip():
        return env[name].strip()
    cfg = Path(kit) / "config.mk"
    m = re.findall(rf"^(?:override )?export {name}\s*\??=\s*(.*?)\s*$", cfg.read_text() if cfg.is_file() else "", re.M)
    return m[-1] if m else ""


def kit_ports(kit):
    """pin names of io.tcl: what a kit says about its ports before anything is synthesised"""
    return re.findall(r"^\s*place_pin -pin_name \{?([^\s}]+)", (Path(kit) / "io.tcl").read_text(errors="replace"), re.M)


def pre_errors(kit, ports, env=None):
    env = os.environ if env is None else env
    kit = Path(kit)
    outs = data_clocks(ports)
    if not outs:
        return outs, []
    errs = []
    if kit_setting(kit, "OT_FWDCLK_BALANCE", env) != "1":
        errs.append("OT_FWDCLK_BALANCE is not 1")
    fast = env.get("OT_S1", "") and (kit / "stage1_fast.on").exists()
    for name in BALANCE:
        hook = kit / name
        if not hook.is_file():
            errs.append(f"{name} is not in the kit")
        elif fast and "# STAGE1-FAST-BEGIN" in hook.read_text(errors="replace"):
            errs.append(f"this stage-1 run skips {name} (its guard is in the hook; generate the kit with OT_STAGE=2 in gen_env, which writes 2 into the kit file stage)")
    if kit_setting(kit, "OT_CTS_STB", env) == "0":
        errs.append("OT_CTS_STB is 0: subtree_balance.tcl would not run")
    hook = kit / "fwdclk_balance.tcl"
    if hook.is_file() and not re.search(r"^\s*if \{\[ot_fwb_never \$x\]\}", hook.read_text(errors="replace"), re.M):
        errs.append("fwdclk_balance.tcl does not leave fclk_out_cland_up out by name")
    if not kit_setting(kit, "OT_FWB_HI", env):
        errs.append("OT_FWB_HI is not set")
    return outs, [f"{len(outs)} forwarded clock output(s) with data, but {e}" for e in errs]


def read_limits(path):
    rows = {}
    with open(path) as f:
        for r in csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"):
            k = r["type"], r["port"], r["clock_output"]
            if k in rows:
                raise ValueError(f"{path}: two lines for {k}")
            if r["status"] not in ("MEASURED", "PROVISIONAL", "OPEN"):
                raise ValueError(f"{path}: unknown status {r['status']!r} of {k}")
            rows[k] = dict(status=r["status"], max_tt=None if r["max_TT"] == "open" else float(r["max_TT"]), min_ff=None if r["min_FF"] == "open" else float(r["min_FF"]))
            if r["status"] != "OPEN" and None in (rows[k]["max_tt"], rows[k]["min_ff"]):
                raise ValueError(f"{path}: {r['status']} without max_TT and min_FF: {k}")
    return rows


def limit_of(limits, tn, data, clock):
    """the line of this type, else of the type it is a copy of (name without __cl / __pv / __r hashes)"""
    base = re.sub(r"(__(?:cl|pv|r)[0-9a-f]{6,})+$", "", tn)
    for t in (tn, base):
        if (t, data, clock) in limits:
            return limits[t, data, clock], t
    return None, None


def read_measure(path):
    """-> (rows, {buffer tag: count}); an unfinished file is an error"""
    lines = Path(path).read_text().splitlines()
    if not lines or lines[-1] != "#END":
        raise ValueError(f"{path}: the measurement did not finish")
    buf = {l.split()[1]: int(l.split()[2]) for l in lines if l.startswith("#buffers ")}
    rows = list(csv.DictReader((l for l in lines if not l.startswith("#")), delimiter="\t"))
    for r in rows:
        for k in ("bits", "judged"):
            r[k] = int(r[k])
        for k in ("max_ps", "min_ps"):
            r[k] = float(r[k]) if r[k] not in ("", None) else None
    return rows, buf


def judge(tn, tt, ff, limits, lo=WIN_LO, hi=WIN_HI):
    """TT and FF rows of one database -> (warns, lines, record).  The only place where a value meets a limit; nothing here stops a kit"""
    warns, lines, rec = [], [], []
    ffx = {(r["port"], r["data"]): r for r in ff}
    if {(r["port"], r["data"]) for r in tt} != set(ffx):
        warns.append("TT and FF did not measure the same ports")
    judged = {}
    for t in tt:
        port, data, clock = t["port"], t["data"], clock_of(t["port"])
        f = ffx.get((port, data), dict(judged=0, max_ps=None, min_ps=None, bits=t["bits"]))
        if data == "-":
            lines.append(f"{port}: no data port belongs to it, nothing to judge")
            continue
        status = clock == STATUS_CLOCK
        lim, src = limit_of(limits, tn, data, clock)
        known = lim is not None and lim["status"] != "OPEN"
        a, b = t["max_ps"], f["min_ps"]
        what = f"{port} {data}"
        val = f"TT latest {'-' if a is None else format(a, '.1f')}, FF earliest {'-' if b is None else format(b, '.1f')} ps after the clock"
        row = dict(port=port, data=data, bits=t["bits"], judged_tt=t["judged"], judged_ff=f["judged"], tt_max_ps=a, tt_min_ps=t["min_ps"], ff_min_ps=b, ff_max_ps=f["max_ps"],
                   max_bit=t.get("max_bit"), max_tap=t.get("max_tap"), min_bit=f.get("min_bit"), min_tap=f.get("min_tap"), clock_tap=t.get("clock_tap"))
        rec.append(row)
        if not status:
            judged.setdefault(port, False)
        if a is None or b is None or t["min_ps"] is None:
            row.update(limit="none", verdict="NOT_JUDGED")
            msg = f"{what}: no arrival measured, not judged"
            warns.append(msg)
            continue
        if status and not known:
            row.update(limit="none", verdict="NOT_CHECKED")
            lines.append(f"{what}: not checked, no limit for it ({val})")
            continue
        if known:
            miss = [w for w, bad in ((f"TT {a:.1f} > max {lim['max_tt']:g} by {a - lim['max_tt']:.1f} ps", a > lim["max_tt"]),
                                     (f"FF {b:.1f} < min {lim['min_ff']:g} by {lim['min_ff'] - b:.1f} ps", b < lim["min_ff"])) if bad]
            used = f"{lim['status']} max_TT {lim['max_tt']:g} min_FF {lim['min_ff']:g} ({src})"
        else:
            c = t["min_ps"]
            miss = [w for w, bad in ((f"TT {a:.1f} > {hi:g} by {a - hi:.1f} ps", a > hi), (f"TT {c:.1f} < {lo:g} by {lo - c:.1f} ps", c < lo),
                                     (f"FF {b:.1f} < {lo:g} by {lo - b:.1f} ps", b < lo)) if bad]
            used = f"stock window [{lo:g}, {hi:g}]" + (" (line says OPEN)" if lim else " (no line)")
        judged[port] = True if not status else judged.get(port)
        row.update(limit=used, verdict="OUTSIDE" if miss else "PASS", miss=miss)
        lines.append(f"{what}: {val}; {used}: {row['verdict']}" + (f", {t['judged']} of {t['bits']} bits have a path" if t["judged"] < t["bits"] else ""))
        if miss:
            warns.append(f"{what} outside its window: {'; '.join(miss)}; {used}")
    judged = {p: v for p, v in judged.items() if v is not None}
    warns += [f"{p}: none of its data ports was judged" for p, v in sorted(judged.items()) if not v]
    return warns, lines, dict(rows=rec, data_clock_outputs=sorted(judged))


def log_errors(log, outs, buf):
    """(stops, warns) of the clock step's log.  Stops say that the step did not run on this database; outs = its data clock outputs, buf = the balance buffers in it"""
    stops, warns = [f"{t}: {n} balance buffer(s) on the status clock, which must never be delayed" for t, n in buf.items() if t.startswith(STATUS_CLOCK)], []
    if not outs:
        return stops, warns
    stops += [f"{h} was skipped (STAGE1-FAST)" for h in BALANCE if re.search(rf"^STAGE1-FAST skip {re.escape(h)}", log, re.M)]
    if not re.search(r"^OT_STB done:", log, re.M):
        stops.append("no OT_STB done line: the subtree balance did not run or did not finish")
    if not re.search(r"^OT_FWB SUMMARY ports=[1-9]", log, re.M):
        stops.append("no OT_FWB SUMMARY line with a port: the balance step did not run or did not finish")
        return stops, warns
    told = re.findall(r"^(OT_FWB (?:\S+ )?WARN.*)$", log, re.M)
    warns += [f"the balance step reports: {l}" for l in told]
    done = {p: int(n) for p, n in re.findall(r"^OT_FWB DONE (\S+) buffers=(\d+)", log, re.M)}
    rolled = any("rolled back" in l for l in told)
    for p in outs:
        tag = re.sub(r"[^A-Za-z0-9]", "_", p)
        if p in done and done[p] != buf.get(tag, 0) and not rolled:
            stops.append(f"{p}: the log says {done[p]} buffer(s), the database has {buf.get(tag, 0)}: the log belongs to another run")
        elif p not in done and not rolled and not any(l.startswith(f"OT_FWB {p} ") for l in told) and not re.search(rf"^OT_FWB {re.escape(p)} skip: no data bus", log, re.M):
            stops.append(f"{p}: the balance step has no line for it")
    return stops, warns


# ---- running ----
def finish(kit, where, stops):
    """prints the stops; -> rc.  A trial kit is marked instead, with the names sign-off, export, tally and die bind refuse"""
    kit = Path(kit)
    for s in stops:
        print(f"OT_FCLK_OUT STOP {where}: {s}")
    if not stops:
        print(f"OT_FCLK_OUT no stop {where}")
        return 0
    if (kit / "probe_through.on").exists():
        with (kit / "PROBE_STOPS.log").open("a") as f:
            f.writelines(f"FAIL_POSTCTS forwarded clock outputs {where}: {s}\n" for s in stops)
        print("OT_FCLK_OUT probe_through.on: listed in PROBE_STOPS.log, the kit runs on")
        return 0
    if (kit / TRIAL).exists():
        text = f"KNOWN-DEFECT forwarded clock outputs {where} (trial, {TRIAL}).  Never counted, signed off, exported for count or bound; never export.\n" + "".join(s + "\n" for s in stops)
        for n in ("DO_NOT_COUNT_PLAN_ERRORS", "DO_NOT_COUNT"):
            have = (kit / n).read_text(errors="replace") if (kit / n).is_file() else ""
            if text not in have:
                with (kit / n).open("a") as f:
                    f.write(("\n" if have and not have.endswith("\n") else "") + text)
        print("OT_FCLK_OUT trial: the kit is marked DO_NOT_COUNT and runs on")
        return 0
    return 3


def measure(kit, corner, a, out):
    env = dict(os.environ, ODB=str(a.odb), SDC=str(a.sdc), LIBS=a.tt_libs if corner == "tt" else a.ff_libs, FOG_CORNER=corner, FOG_OUT=str(out), FOG_RC=a.rc, FOG_SPEF=a.spef or "")
    if not env["LIBS"].split():
        raise ValueError(f"no {corner.upper()} libraries")
    rc = kit_setting(kit, "LAYER_PARASITICS_FILE", {})
    if rc:
        env["LAYER_PARASITICS_FILE"] = rc
    golden = Path(kit) / "constraint.sdc"
    if golden.is_file() and re.search(r"^# OT_CORE_TAP_CORNER_FILE core_taps_ff\.sdc$", golden.read_text(), re.M):
        env["FOG_CORE_TAPS_FF"] = str(Path(kit) / "core_taps_ff.sdc")
        if not Path(env["FOG_CORE_TAPS_FF"]).is_file():
            raise ValueError("constraint.sdc names core_taps_ff.sdc, which is not in the kit")
    if out.exists():
        out.unlink()
    r = subprocess.run([a.openroad, "-no_init", "-exit", str(HERE / "fclk_out_measure.tcl")], env=env, stdout=open(f"{out}.log", "w"), stderr=subprocess.STDOUT)
    if r.returncode or not out.is_file():
        raise ValueError(f"{corner.upper()} measurement failed, rc {r.returncode} ({out}.log)")
    return read_measure(out)


def check(a):
    kit = Path(a.kit)
    out = Path(a.out or kit)
    meta = json.loads((kit / META).read_text())
    lims = kit / KIT_LIMITS
    lsha = sha(lims)
    print(f"OT_FCLK_OUT limits {meta['limits']} sha256 {lsha} type {meta['type']}")
    stops, warns, lines, rec, res, dsha = [], [], [], {}, {}, None
    try:
        if lsha != meta["limits_sha256"]:
            raise ValueError(f"{KIT_LIMITS} is not the file the kit was generated with")
        dsha = sha(a.odb)
        for c in ("tt", "ff"):
            res[c] = measure(kit, c, a, out / f"fclk_out_{a.stage}_{c}.tsv")
        if sha(a.odb) != dsha:
            raise ValueError("the database changed while it was measured")
        lo, hi = (float(kit_setting(kit, k, {}) or d) for k, d in (("OT_FWB_WIN_LO", WIN_LO), ("OT_FWB_WIN_HI", WIN_HI)))
        warns, lines, rec = judge(meta["type"], res["tt"][0], res["ff"][0], read_limits(lims), lo, hi)
    except (ValueError, OSError, KeyError) as e:
        rec, warns = {}, [f"not checked: {e}"]              # our own measurement failing is loud, but no reason to stop a kit
    checked = bool(rec)
    if a.stage == "cts" and "tt" in res:
        logs = sorted(glob.glob(str(kit / "run/logs/asap7/*/base/4_1_cts.log")))
        outs = [r["port"] for r in res["tt"][0] if r["data"] != "-" and clock_of(r["port"]) != STATUS_CLOCK]
        stops, more = log_errors(Path(logs[0]).read_text(errors="replace") if logs else "", list(dict.fromkeys(outs)), res["tt"][1])
        warns += more
    rec["odb_sha256"] = dsha
    for l in lines:
        print("OT_FCLK_OUT", l)
    for w in warns:
        print("OT_FCLK_OUT WARN", w)
    rec.update(schema="opentallas.fclk_out.v1", stage=a.stage, type=meta["type"], verdict="STOP" if stops else "NOT_CHECKED" if not checked else "WARN" if warns else "PASS", stops=stops, warnings=warns, odb=str(a.odb),
               sdc_sha256=sha(a.sdc) if Path(a.sdc).is_file() else None, limits_sha256=lsha, parasitics=a.rc, spef_sha256=sha(a.spef) if a.spef else None,
               tool_sha256={f: sha(HERE / f) for f in FILES if (HERE / f).is_file()},
               libraries_sha256={c: {l: sha(l) for l in getattr(a, f"{c}_libs").split() if Path(l).is_file()} for c in ("tt", "ff")})
    adv = [f"{k} {x}" for k, l in (("STOP", stops), ("WARN", warns)) for x in l] or ["PASS all judged ports inside their windows" if rec.get("data_clock_outputs") else "no data clock output"]
    (out / f"fclk_out_{a.stage}_advisory.log").write_text("".join(f"OT_POSTCTS_ADVISORY forwarded clock outputs ({a.stage}; a WARN is no stop, fclk_out_{a.stage}.json): {x}\n" for x in adv))
    (out / f"fclk_out_{a.stage}.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"OT_FCLK_OUT {len(rec.get('data_clock_outputs', []))} forwarded clock output(s) with data, receipt fclk_out_{a.stage}.json")
    return finish(kit, {"cts": "after the clock step", "routed": "on the routed database"}[a.stage], stops)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    q = s.add_parser("pre")
    q.add_argument("kit"); q.add_argument("--ports")
    q = s.add_parser("check")
    q.add_argument("kit"); q.add_argument("--odb", required=True); q.add_argument("--sdc", required=True)
    q.add_argument("--tt-libs", required=True); q.add_argument("--ff-libs", required=True)
    q.add_argument("--stage", choices=("cts", "routed"), default="cts"); q.add_argument("--rc", choices=("placement", "extract", "spef")); q.add_argument("--spef")
    q.add_argument("--out"); q.add_argument("--openroad", default="openroad")
    a = p.parse_args(argv)
    if a.cmd == "pre":
        ports = Path(a.ports).read_text().split("\n")[:-1] if a.ports else kit_ports(a.kit)
        outs, errs = pre_errors(a.kit, ports)
        print(f"OT_FCLK_OUT {len(outs)} forwarded clock output(s) with data in {'the placed database' if a.ports else 'io.tcl'}")
        return finish(a.kit, "before the clock step" if a.ports else "at the start of the kit", errs)
    a.rc = a.rc or ("placement" if a.stage == "cts" else "extract")
    if (a.rc == "spef") != bool(a.spef) or (a.stage == "routed" and a.rc == "placement"):
        p.error("--rc spef needs --spef and the other way round; a routed database needs extract or spef")
    return check(a)


if __name__ == "__main__":
    sys.exit(main())
