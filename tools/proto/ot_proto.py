#!/usr/bin/env python3
"""ot_proto.py: the standard prototype stage (TOOL-PROTO 2026-11-29; FABLE-INFRA-GAPS G4, OWNER "build it the way commercial tools do").

One command, one typed record, from a placed (or CTS) DB of any kit.  It replaces the place-stage proxy reads (static leg um,
pre-repair ideal-clock slack) that review lanes used as verdicts: on KV 63 of 66 types failed at place but 7 of 66 at CTS.

  ot_proto.py run --kit K --out O [--from auto|place|cts] [--rc FILE] [--repair-s 1200] [--cpus 4] [--mem GB] [--image IMG]
        Runs on the host that has K (launch it through ot-run --priority plan --dir K ...).  The kit is never written: the
        container's /work is a docker overlay volume (lower = K read-only, upper = O/ov/upper), so the kit's own ORFS
        steps and hooks run against a copy-on-write view with no tree fork and no copy.
        Steps (each timed, each logged to O/):
          cts     from 3_place.odb: the kit's own ORFS CTS step (make do-cts, kit PRE/POST_CTS hooks, SKIP_CTS_REPAIR_TIMING=1)
                  plus the kit's GRT-RC tap pre-pass when its config enables it (tapbal_grt.tcl).  Skipped with --from cts.
          grt     ot_proto.tcl mode grt: global_route -allow_congestion (kit layer range and adjustments, grt_layers.tcl), GRT
                  RC estimate on the kit layer table (+ --rc table, + the kit's r222 signal table), TT measure, DB with guides.
          repair  the kit's tt_setup_repair.tcl on the GRT basis (OT_TT_SETUP_RC=grt; its bounded, RSZ-0074-safe repair),
                  wall-capped at --repair-s.  This is the setup repair the route flow runs; the proxy reads skipped it.
          tt, ff  ot_proto.tcl modes tt / ff on the repaired DB: setup WNS/TNS, register-to-register WNS, internal hold
                  (register starts only, the sign-off internal_hold census), DRV, clock-net fanout, insertion.
        Then the verdict (below), O/proto.json, and (with --qor DB) the metrics rows.
  ot_proto.py launch --kit K [--out O] [run options]    the standard entry for review lanes: on the host that has K, starts
        `ot-run --mem M --threads 4 --dir K -- ot_proto.py run ...` detached (log O.otrun.log) and prints O.  Default O =
        <scratch2>/claude/proto/<die>/<type>/<YYmmdd-HHMM>.  Read the verdict with `ot_proto.py show O` (or O/proto.json).
  ot_proto.py verdict --out O [--thresholds F]     recompute O/proto.json from the stored session records
  ot_proto.py show O                               one line

Verdict (schema opentallas.proto.v1): typed checks setup / hold / overflow (blocking under R-MINIMAL: TT setup >= -42 ps,
internal FF hold >= 0, route DRC 0) and tap_load / cell_cap / drv (advisory, reported only).  Each blocking check is GOOD,
BAD or UNSURE from the measured number, the per-die bias and the error band in proto_thresholds.json; the bands come from
the proto-to-sign-off correlation in the QoR table (qor_db.py corr), never from hand.  Overall: BAD if any blocking check
is BAD, GOOD if all are GOOD, else UNSURE.
"""
import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time

SCHEMA = "opentallas.proto.v1"
HERE = os.path.dirname(os.path.abspath(__file__))
DIE_PLAN = os.path.normpath(os.path.join(HERE, "..", "die_plan"))
AUTOPILOT = os.path.normpath(os.path.join(HERE, "..", "autopilot"))
DEFAULT_IMAGE = "openroad/orfs:asap7lock"
THRESHOLDS = os.path.join(HERE, "proto_thresholds.json")
DIES = ("s81_head", "s81", "qwen_compute", "qwen_kvsys", "hbm")
BLOCKING = ("setup", "hold", "overflow")


# ---------------------------------------------------------------- kit facts (pure where possible)
def kit_base(kit):
    """-> (nickname, results base dir) of a kit; None when it has no results."""
    root = os.path.join(kit, "run", "results", "asap7")
    try:
        nicks = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d, "base")))
    except OSError:
        return None
    if len(nicks) != 1:
        return None
    return nicks[0], os.path.join(root, nicks[0], "base")


def kit_die(kit):
    """die name from the kit path (kit-wave runs/<die>/, autopilot/closed/<die>/), else None"""
    m = re.search(r"/runs/([a-z0-9_]+)/kit-wave/", kit) or re.search(r"/closed/([a-z0-9_]+)/", kit)
    if m:
        return m.group(1)
    for d in DIES:
        if "/%s/" % d in kit:
            return d
    return None


def kit_type(kit, nick=None):
    if nick and nick.startswith("dp_"):
        return nick[3:]
    k = os.path.normpath(kit)
    b = os.path.basename(k)
    return os.path.basename(os.path.dirname(k)) if b == "kit" else b


def kit_image(kit):
    """the image the kit's main run uses (grt_transition.json from run_kit.sh), else the locked default"""
    try:
        with open(os.path.join(kit, "grt_transition.json")) as fh:
            img = json.load(fh).get("image")
        if img:
            return img
    except (OSError, ValueError):
        pass
    return DEFAULT_IMAGE


def config_flag(kit, key):
    try:
        with open(os.path.join(kit, "config.mk")) as fh:
            for ln in fh:
                m = re.match(r"^export\s+%s\s*\??=\s*(\S+)" % re.escape(key), ln)
                if m:
                    return m.group(1)
    except OSError:
        pass
    return None


def outside_links(kit, max_entries=20000):
    """absolute symlink targets outside the kit (kit_slim / hardlink-farm kits): their dirs are mounted read-only at the same path"""
    k = os.path.realpath(kit)
    dirs = set()
    n = 0
    for root, ds, fs in os.walk(kit):
        if os.path.relpath(root, kit).startswith("run"):
            ds[:] = []
            continue
        for f in ds + fs:
            n += 1
            if n > max_entries:
                return sorted(dirs)
            p = os.path.join(root, f)
            if os.path.islink(p):
                t = os.path.realpath(p)
                if not (t == k or t.startswith(k + "/")) and os.path.exists(t):
                    dirs.add(os.path.dirname(t) if os.path.isfile(t) else t)
    # collapse nested
    out = []
    for d in sorted(dirs):
        if not any(d.startswith(o + "/") for o in out):
            out.append(d)
    return out


def default_mem_gb(odb_bytes):
    """three FF/TT sessions run at once after the repair: about 2.5x one session"""
    gb = odb_bytes / 2**30
    return int(min(200, max(24, 2.5 * (8 + 14 * gb))))


def hold_env(kit):
    """env for the ffh session: the kit HOLD_SLACK_MARGIN (ps) and the sign-off STD overlay contract from sdc_lint.json"""
    # margin 0 = the sign-off gate: the kit HOLD_SLACK_MARGIN (15 ps) made repair_timing -hold visit every endpoint inside 15 ps and
    # hit the 900 s cap on 7 of 35 v4 types; the residual against the gate is the predictor, so the proto repairs to the gate
    e = []
    for p in (os.path.join(kit, "sdc_lint.json"), os.path.join(kit, "signoff", "sdc_lint.json")):
        j = _json(p)
        if j:
            if isinstance(j.get("hold_in_min_ps"), (int, float)):
                e.append("OT_PROTO_HOLD_IN_MIN=%g" % j["hold_in_min_ps"])
            if isinstance(j.get("hold_out_min_ps"), (int, float)):
                e.append("OT_PROTO_HOLD_OUT_MIN=%g" % (j["hold_out_min_ps"] + float(j.get("tap_window_ps") or 0.0)))
            break
    return "".join(x + " " for x in e)


# ---------------------------------------------------------------- container script
def container_script(nick, start, cpus, repair_s, rc, grt_iter, tapbal, hold_s=1200, hold_env=""):
    """bash run inside the container (cwd /OpenROAD-flow-scripts/flow); /work = kit overlay, /out = O, /otdp = tools/die_plan"""
    B = "/work/run/results/asap7/%s/base" % nick
    rce = "OT_PROTO_RC=%s " % shlex.quote(rc) if rc else ""
    s = []
    s.append("source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1")
    s.append("M='make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=%d'" % cpus)
    s.append("step() { local n=$1; shift; local t=$(date +%s); \"$@\"; local r=$?; echo \"OT_PROTO_STEP $n rc=$r s=$(( $(date +%s) - t ))\" | tee -a /out/steps.log; return $r; }")
    s.append("[ ! -f /work/kwrs_busfit.py ] || python3 -I /work/kwrs_busfit.py patch /OpenROAD-flow-scripts/flow/scripts/util.tcl >/out/busfit.log 2>&1")
    s.append("TSR=/work/tt_setup_repair.tcl; [ -f $TSR ] || TSR=/otdp/tt_setup_repair.tcl")
    # tt_setup_repair sources its helpers from /work (kit copies); an older kit lacks them: the view (overlay upper) gets the tool copy
    s.append("for h in grt_pg_replay.tcl rc_signal_adjust.tcl; do [ -f /work/$h ] || [ ! -f /otdp/$h ] || cp /otdp/$h /work/$h; done")
    if start == "place":
        s.append("rm -f %s/4_cts.odb %s/4_cts.sdc %s/4_1_cts.odb %s/5_1_grt.odb" % (B, B, B, B))
        s.append("step cts $M do-cts SKIP_CTS_REPAIR_TIMING=1 > /out/cts.log 2>&1 || exit 21")
        if tapbal:
            s.append("step tapbal $M run RUN_SCRIPT=/work/tapbal_grt.tcl RUN_LOG_NAME_STEM=4_2_tapbal_grt CORNER=TC CORNERS=tc > /out/tapbal.log 2>&1 || echo 'OT_PROTO tapbal failed: CTS DB kept' | tee -a /out/steps.log")
    s.append("[ -s %s/4_cts.odb ] || { echo 'OT_PROTO no 4_cts.odb' | tee -a /out/steps.log; exit 22; }" % B)
    s.append("cd /work")
    s.append("step grt env ODB=%s/4_cts.odb OT_PROTO_MODE=grt OT_PROTO_OUT=/out/s_grt OT_PROTO_GRT_ITER=%d %sopenroad -no_splash -exit /otproto/ot_proto.tcl > /out/grt.log 2>&1 || exit 23" % (B, grt_iter, rce))
    if rc:
        # the repair optimises on the same RC the tt / ff sessions measure: kit layer RC, then the --rc table
        s.append("LPF=$($M --no-print-directory -s print-LAYER_PARASITICS_FILE 2>/dev/null | sed -n 's/^LAYER_PARASITICS_FILE = //p')")
        s.append("printf 'source %%s\\nsource %%s\\n' \"${LPF:-/OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl}\" %s > /out/rc_comb.tcl" % shlex.quote(rc))
    s.append("cp /out/s_grt.odb /out/s_rep.odb.in")
    s.append("step repair env ODB=/out/s_grt.odb OUT=/out/s_rep.odb %sOT_TT_SETUP_RC=grt OT_REPAIR_MAX_S=%d openroad -no_splash -exit $TSR > /out/repair.log 2>&1 || echo 'OT_PROTO repair failed: measuring the GRT DB' | tee -a /out/steps.log" % (
        "LAYER_PARASITICS_FILE=/out/rc_comb.tcl " if rc else "", repair_s))
    s.append("[ -s /out/s_rep.odb ] || mv -f /out/s_rep.odb.in /out/s_rep.odb; rm -f /out/s_rep.odb.in")
    s.append("step tt env ODB=/out/s_rep.odb OT_PROTO_MODE=tt OT_PROTO_OUT=/out/s_tt %sopenroad -no_splash -exit /otproto/ot_proto.tcl > /out/tt.log 2>&1 &" % rce)
    s.append("step ff env ODB=/out/s_rep.odb OT_PROTO_MODE=ff OT_PROTO_OUT=/out/s_ff %sopenroad -no_splash -exit /otproto/ot_proto.tcl > /out/ff.log 2>&1 &" % rce)
    s.append("step ffh env ODB=/out/s_rep.odb OT_PROTO_MODE=ffh OT_PROTO_OUT=/out/s_ffh %s%stimeout %d openroad -no_splash -exit /otproto/ot_proto.tcl > /out/ffh.log 2>&1 &" % (rce, hold_env, hold_s))
    s.append("wait")
    s.append("cp -p %s/ot_clock_taps.json /out/ot_clock_taps.json 2>/dev/null; true" % B)
    return "\n".join(s) + "\n"


# ---------------------------------------------------------------- log parsers (pure)
def parse_overflow(text):
    """OpenROAD GRT congestion table -> {"total": n, "h": n, "v": n, "by_layer": {L: n}, "usage_pct": x} (last report wins)"""
    out = None
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if not re.search(r"Max H / Max V / Total (Overflow|Congestion)", ln):
            continue
        cur = {"by_layer": {}}
        for l2 in lines[i + 1:]:
            m = re.match(r"^\s*(M\d+|Total)\s+(\d+)\s+(\d+)\s+([\d.]+)%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)", l2)
            if m:
                if m.group(1) == "Total":
                    cur.update(total=int(m.group(7)), h=int(m.group(5)), v=int(m.group(6)), usage_pct=float(m.group(4)),
                               resource=int(m.group(2)), demand=int(m.group(3)))
                    break
                cur["by_layer"][m.group(1)] = int(m.group(7))
            elif l2.strip() and not l2.startswith("-") and cur["by_layer"] and not re.match(r"^\s*M\d", l2):
                break
        if "total" in cur:
            out = cur
    return out


def parse_steps(text):
    st = {}
    for m in re.finditer(r"OT_PROTO_STEP (\w+) rc=(-?\d+) s=(\d+)", text):
        st[m.group(1)] = {"rc": int(m.group(2)), "s": int(m.group(3))}
    return st


def parse_short(text):
    """report_checks -format short: [(start, start_kind, end, slack)]; start_kind port | reg | other"""
    out = []
    cur = {}
    for ln in text.splitlines():
        m = re.match(r"^\s*Startpoint:\s+(\S+)\s*(\((.*)\))?", ln)
        if m:
            k = m.group(3) or ""
            cur = {"start": m.group(1), "kind": "port" if "input port" in k else ("reg" if ("flip-flop" in k or "latch" in k) else "other")}
            continue
        m = re.match(r"^\s*Endpoint:\s+(\S+)", ln)
        if m and cur:
            cur["end"] = m.group(1)
            continue
        m = re.match(r"^\s*(-?[\d.]+)\s+slack\s+\((MET|VIOLATED)\)", ln)
        if m and cur:
            cur["slack"] = float(m.group(1))
            out.append((cur.get("start"), cur.get("kind"), cur.get("end"), cur["slack"]))
            cur = {}
    return out


def parse_end(text):
    """report_checks -format end -> {group: [(endpoint, slack)]}; header lines 'min_delay/hold group NAME' / 'max_delay/setup group NAME'"""
    out = {}
    g = "?"
    for ln in text.splitlines():
        m = re.match(r"^\s*(?:min|max)_delay/\w+ group (.+?)\s*$", ln)
        if m:
            g = m.group(1)
            continue
        m = re.match(r"^\s*(\S+)\s+(?:\(\S+\)\s+)?-?[\d.]+\s+-?[\d.]+\s+(-?[\d.]+)\s+\((MET|VIOLATED)\)", ln)
        if m:
            sl = float(m.group(2))
            if m.group(3) == "VIOLATED" and sl >= 0:
                sl = -0.001            # '-0.00 (VIOLATED)': two printed digits, still a violator
            out.setdefault(g, []).append((m.group(1), sl))
    return out


def end_summary(groups, skip=("asynchronous",)):
    """worst slack and violator count over the data groups (asynchronous = recovery / removal reported apart)"""
    w, n = None, 0
    for g, rows in groups.items():
        if g in skip:
            continue
        for _, sl in rows:
            w = sl if w is None or sl < w else w
            n += sl < 0
    a = [sl for g in skip for _, sl in groups.get(g, [])]
    return {"wns": w, "nviol": n, "async_wns": min(a) if a else None}


def parse_repair(text):
    """kit tt_setup_repair.tcl log: the before / after TT wns lines and its stop reason"""
    r = {}
    ws = re.findall(r"OT_TT_SETUP_REPAIR (\S+) TT setup wns (-?[\d.]+) tns (-?[\d.]+)", text)
    if ws:
        r["first"] = {"tag": ws[0][0], "wns": float(ws[0][1]), "tns": float(ws[0][2])}
        r["last"] = {"tag": ws[-1][0], "wns": float(ws[-1][1]), "tns": float(ws[-1][2])}
    for k in ("OT_REPAIR_STALL", "OT_REPAIR_WALLCAP", "OT_REPAIR_ABORT"):
        if k in text:
            r["stop"] = k
    m = re.findall(r"Inserted (\d+) buffers", text)
    if m:
        r["buffers_inserted"] = sum(int(x) for x in m)
    return r


# ---------------------------------------------------------------- verdict (pure)
def load_thresholds(path=None):
    with open(path or THRESHOLDS) as fh:
        return json.load(fh)


def die_params(th, die):
    p = dict(th["default"])
    p.update(th.get("die", {}).get(die or "", {}))
    return p


def band_verdict(value, gate, bias, good, bad):
    """predicted sign-off number = value + bias; GOOD at or above gate + good, BAD below gate - bad, UNSURE between"""
    if value is None:
        return "UNSURE", None
    pred = value + bias
    if pred >= gate + good:
        return "GOOD", round(pred, 2)
    if pred < gate - bad:
        return "BAD", round(pred, 2)
    return "UNSURE", round(pred, 2)


def verdict(rec, th, die):
    """rec: the measured record (proto.json 'measured'); -> {"overall", "checks": {...}}"""
    p = die_params(th, die)
    tt = rec.get("tt") or {}
    ff = rec.get("ff") or {}
    grt = rec.get("grt") or {}
    checks = {}
    v, pred = band_verdict(tt.get("setup_wns"), th["setup_gate_ps"], p["setup_bias_ps"], p["setup_good_ps"], p["setup_bad_ps"])
    rp = rec.get("repair") or {}
    repair_open = bool(rp.get("stop")) or rp.get("failed")
    if v == "BAD" and repair_open:
        v = "UNSURE"           # the bounded repair stopped early (wall cap / stall / failure): the residual is not the flow's
    checks["setup"] = {"verdict": v, "measured_ps": tt.get("setup_wns"), "pred_signoff_ps": pred, "tns_ps": tt.get("setup_tns"),
                       "nviol": tt.get("setup_nviol"), "r2r_wns_ps": tt.get("setup_r2r_wns"), "gate_ps": th["setup_gate_ps"],
                       "bias_ps": p["setup_bias_ps"], "band_ps": [-p["setup_bad_ps"], p["setup_good_ps"]],
                       "repair_stop": rp.get("stop"), "repair_failed": bool(rp.get("failed"))}
    hw = ff.get("hold_internal_wns")
    fh = rec.get("ffh") or {}
    hr = fh.get("hold_std_wns", fh.get("hold_internal_wns"))   # residual under the sign-off STD overlay (hold_ff basis)
    # two hold numbers: the pre-repair FF internal hold (ff), and the residual after a bounded FF hold repair on the GRT routes
    # (ffh: what the route flow's repair cannot fix).  The residual decides when present; thresholds are calibrated (qor_db).
    herr = fh.get("hold_repair_error")
    basis, val, good, bad = ("FF all paths under the sign-off STD overlay, after a bounded hold repair (ffh)", hr,
                             p.get("hold_rep_good_above", -5.0), p.get("hold_rep_bad_below", -25.0))
    if hr is None or herr:
        # the pre-repair internal hold does not separate (v1: -141 ps signed, +9.5 ps failed): it never decides
        v = "UNSURE"
        basis = "no ffh residual (%s): pre-repair internal hold reported only" % ("hold repair stopped: " + str(herr)[:120] if herr else "ffh missing")
    elif val >= good:
        v = "GOOD"
    elif val < bad:
        v = "BAD"
    else:
        v = "UNSURE"
    checks["hold"] = {"verdict": v, "measured_internal_ps": hw, "internal_nviol": ff.get("hold_internal_nviol"),
                      "repaired_std_ps": hr, "repaired_internal_ps": fh.get("hold_internal_wns"), "repaired_nviol": fh.get("hold_std_nviol"),
                      "std_ps": ff.get("hold_std_wns"), "repair_cells": fh.get("hold_repair_cells"),
                      "all_wns_ps": ff.get("hold_wns"), "gate_ps": th["hold_gate_ps"], "good_above_ps": good,
                      "bad_below_ps": bad, "basis": basis}
    ov = (grt.get("overflow") or {}).get("total")
    if ov is None:
        ovv = "UNSURE"
    elif ov <= p["overflow_good"]:
        ovv = "GOOD"
    elif ov > p["overflow_bad"]:
        ovv = "BAD"
    else:
        ovv = "UNSURE"
    checks["overflow"] = {"verdict": ovv, "total": ov, "by_layer": (grt.get("overflow") or {}).get("by_layer"),
                          "good_max": p["overflow_good"], "bad_above": p["overflow_bad"]}
    taps = rec.get("taps") or {}
    tmax = max((taps.get("sinks") or {}).values(), default=None)
    checks["tap_load"] = {"verdict": "INFO" if tmax is None else ("BAD" if tmax > th["tap_sinks_max"] else "GOOD"),
                          "advisory": True, "max_sinks": tmax, "limit": th["tap_sinks_max"], "over_cap": taps.get("over_cap"),
                          "clock_fanout_max": tt.get("clock_fanout_max"), "clock_fanout_over64": tt.get("clock_fanout_over64")}
    cells = tt.get("stdcells")
    waiver = rec.get("cell_waiver")
    checks["cell_cap"] = {"verdict": "INFO" if cells is None else ("GOOD" if cells <= th["cell_cap"] or waiver else "BAD"),
                          "advisory": True, "stdcells": cells, "cap": th["cell_cap"], "waiver": waiver,
                          "bufinv": tt.get("bufinv"), "util": (round(tt["std_area_um2"] / tt["core_area_um2"], 4)
                                                              if tt.get("std_area_um2") and tt.get("core_area_um2") else None)}
    st = rec.get("street")
    if st and "street_v_max" in st and "street" in th:
        sys.path.insert(0, HERE)
        import street_model
        cls, why = street_model.classify(st, th["street"])
        checks["street"] = {"verdict": "GOOD" if cls == "OK" else ("BAD" if cls in ("DEMAND", "PILEUP-OVF") else "INFO"),
                            "class": cls, "advisory": True, "reason": why,
                            **{k: st.get(k) for k in ("street_v_max", "street_h_max", "chan_v_max", "chan_v_at", "chan_h_max", "chan_h_at", "col_v_max", "col_v_at", "col_h_max", "col_h_at",
                                                      "col_v_street_avg", "col_h_street_avg", "col_v_narrow", "col_h_narrow")}}
    else:
        checks["street"] = {"verdict": "INFO", "advisory": True, "class": None, "reason": (st or {}).get("error") or "no geometry dump"}
    checks["drv"] = {"verdict": "INFO", "advisory": True, "slew": tt.get("drv_slew"), "cap": tt.get("drv_cap"), "fanout": tt.get("drv_fanout")}
    bl = [checks[k]["verdict"] for k in BLOCKING]
    overall = "BAD" if "BAD" in bl else ("GOOD" if all(x == "GOOD" for x in bl) else "UNSURE")
    reasons = ["%s %s" % (k, checks[k]["verdict"]) for k in BLOCKING if checks[k]["verdict"] != "GOOD"]
    return {"overall": overall, "checks": checks, "reasons": reasons, "thresholds_rev": th.get("rev")}


# ---------------------------------------------------------------- assemble
def _read(path):
    try:
        with open(path) as fh:
            return fh.read()
    except OSError:
        return ""


def _json(path):
    try:
        with open(path) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def assemble(out, meta, th, prev_measured=None):
    grt = _json(os.path.join(out, "s_grt.json")) or {}
    ov = parse_overflow(_read(os.path.join(out, "grt.log")))
    if ov:
        grt["overflow"] = ov
    tt = _json(os.path.join(out, "s_tt.json"))
    ff = _json(os.path.join(out, "s_ff.json"))
    if ff is not None:
        ff["paths"] = [list(x) for x in parse_short(_read(os.path.join(out, "s_ff.short.rpt")))[:20]]
        iw = end_summary(parse_end(_read(os.path.join(out, "s_ff.internal_worst.rpt"))))
        iv = end_summary(parse_end(_read(os.path.join(out, "s_ff.internal.rpt"))))
        ff["hold_internal_wns"] = iw["wns"]
        ff["hold_internal_nviol"] = iv["nviol"]
        ff["removal_wns"] = iw["async_wns"]
    ffh = _json(os.path.join(out, "s_ffh.json"))
    if ffh is not None:
        iw = end_summary(parse_end(_read(os.path.join(out, "s_ffh.internal_worst.rpt"))))
        iv = end_summary(parse_end(_read(os.path.join(out, "s_ffh.internal.rpt"))))
        ffh["hold_internal_wns"] = iw["wns"]
        ffh["hold_internal_nviol"] = iv["nviol"]
    if tt is not None:
        tt["setup_r2r_wns"] = end_summary(parse_end(_read(os.path.join(out, "s_tt.r2r.rpt"))))["wns"]
    if tt is not None:
        tt["paths"] = [list(x) for x in parse_short(_read(os.path.join(out, "s_tt.short.rpt")))[:20]]
    street = None
    gt = os.path.join(out, "s_grt.geom.tsv")
    if os.path.isfile(gt):
        try:
            sys.path.insert(0, HERE)
            import street_model
            G = street_model._import_geom(AUTOPILOT)
            street = street_model.street_metrics(G.Design(gt), G, meta.get("max_layer") or "M5", meta.get("min_layer") or "M2")
        except Exception as e:  # advisory input: a failure is recorded, never fatal
            street = {"error": str(e)[:300]}
    elif prev_measured and prev_measured.get("street"):
        street = prev_measured["street"]            # the geometry dump is removed after a complete run
    rep = parse_repair(_read(os.path.join(out, "repair.log")))
    rep["failed"] = "OT_PROTO repair failed" in _read(os.path.join(out, "steps.log"))
    measured = {"street": street, "grt": grt, "tt": tt, "ff": ff, "ffh": ffh, "repair": rep,
                "taps": _json(os.path.join(out, "ot_clock_taps.json")), "cell_waiver": meta.get("cell_waiver")}
    steps = parse_steps(_read(os.path.join(out, "steps.log")))
    rec = {"schema": SCHEMA, "meta": meta, "steps": steps, "measured": measured,
           "wall_s": sum(v["s"] for k, v in steps.items() if k not in ("tt", "ff", "ffh")) + max([steps[k]["s"] for k in ("tt", "ff", "ffh") if k in steps] or [0])}
    complete = tt is not None and ff is not None
    rec["complete"] = complete
    if complete:
        rec.update(verdict(measured, th, meta.get("die")))
    else:
        failed = [k for k, v in steps.items() if v["rc"] != 0]
        rec.update({"overall": "NOT-RUN", "checks": {}, "reasons": ["incomplete: steps failed %s" % (failed or "none recorded")]})
    return rec


# ---------------------------------------------------------------- run
def run(a):
    kit = os.path.abspath(a.kit)
    kb = kit_base(kit)
    if not kb:
        print("OT_PROTO NOT-RUN: %s has no single run/results/asap7/<nick>/base" % kit, file=sys.stderr)
        return 2
    nick, base = kb
    start = a.start
    if start == "auto":
        p3 = os.path.join(base, "3_place.odb")
        start = "place" if os.path.isfile(p3) and os.path.getsize(p3) > 0 else "cts"
    src = os.path.join(base, "3_place.odb" if start == "place" else "4_cts.odb")
    if not os.path.isfile(src) or os.path.getsize(src) == 0:
        print("OT_PROTO NOT-RUN: %s missing" % src, file=sys.stderr)
        return 2
    out = os.path.abspath(a.out)
    prev = _json(os.path.join(out, "proto.json"))
    if prev and prev.get("complete") and not a.force:
        print("OT_PROTO %s complete already (use --force or another --out)" % out, file=sys.stderr)
        return 2
    # resume: an incomplete earlier run whose kit CTS step finished keeps its overlay upper (the CTS DB); only the later steps run again
    resumed = False
    if a.resume and prev and (prev.get("steps") or {}).get("cts", {}).get("rc") == 0 and \
            os.path.isdir(os.path.join(out, "ov", "upper", "run")):
        start = "resume"
        resumed = True
        os.replace(os.path.join(out, "steps.log"), os.path.join(out, "steps.prev.log"))
        with open(os.path.join(out, "steps.log"), "w") as fh:
            fh.write("".join(l for l in _read(os.path.join(out, "steps.prev.log")).splitlines(True) if " cts " in l or " tapbal " in l))
    ov = os.path.join(out, "ov")
    for d in (out, os.path.join(ov, "upper"), os.path.join(ov, "work")):
        os.makedirs(d, exist_ok=True)
    if resumed:
        src = prev["meta"]["src_odb"]
    die = a.die or kit_die(kit)
    meta = {"kit": kit, "host": os.uname().nodename, "nick": nick, "type": a.type or kit_type(kit, nick), "die": die,
            "from": prev["meta"]["from"] if resumed else start, "resumed": resumed, "src_odb": src, "src_odb_mtime": int(os.path.getmtime(src)), "rc_extra": a.rc or None,
            "image": a.image or kit_image(kit), "repair_s": a.repair_s, "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "cell_waiver": config_flag(kit, "OT_CELL_WAIVER"), "max_layer": config_flag(kit, "MAX_ROUTING_LAYER"), "min_layer": config_flag(kit, "MIN_ROUTING_LAYER"), "tool": os.path.abspath(__file__)}
    tapbal = bool(re.match(r"1$", config_flag(kit, "OT_TAP_GRT_PRE") or "")) or config_flag(kit, "OT_PINREG_PAD") == "1"
    script = container_script(nick, start, a.cpus, a.repair_s, a.rc and "/otrc/" + os.path.basename(a.rc), a.grt_iter,
                              tapbal and os.path.isfile(os.path.join(kit, "tapbal_grt.tcl")), hold_env=hold_env(kit))
    with open(os.path.join(out, "container.sh"), "w") as fh:
        fh.write(script)
    vol = "otproto_%d_%d" % (os.getpid(), int(time.time()))
    mem = a.mem or default_mem_gb(os.path.getsize(src))
    meta.update(mem_gb=mem, cpus=a.cpus, volume=vol)
    subprocess.run(["docker", "volume", "create", "--driver", "local", "--opt", "type=overlay", "--opt",
                    "o=lowerdir=%s,upperdir=%s,workdir=%s" % (kit, os.path.join(ov, "upper"), os.path.join(ov, "work")),
                    "--opt", "device=overlay", vol], check=True, stdout=subprocess.DEVNULL)
    cmd = ["docker", "run", "--rm", "--name", vol, "--cpus=%d" % a.cpus, "--memory=%dg" % mem, "--memory-swap=%dg" % mem,
           "-v", "%s:/work" % vol, "-v", "%s:/out" % out, "-v", "%s:/otproto:ro" % HERE, "-v", "%s:/otdp:ro" % DIE_PLAN, "-v", "%s:/otap:ro" % AUTOPILOT]
    if a.rc:
        cmd += ["-v", "%s:/otrc:ro" % os.path.dirname(os.path.abspath(a.rc))]
    links = outside_links(kit)
    meta["ro_mounts"] = links
    for d in links:
        cmd += ["-v", "%s:%s:ro" % (d, d)]
    cmd += ["-w", "/OpenROAD-flow-scripts/flow", meta["image"], "bash", "-c", "bash /out/container.sh; rc=$?; chown -R %d:%d /out; exit $rc" % (os.getuid(), os.getgid())]
    t0 = time.time()
    try:
        rc = subprocess.run(cmd).returncode
    finally:
        subprocess.run(["docker", "volume", "rm", "-f", vol], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    meta["container_rc"] = rc
    meta["container_s"] = int(time.time() - t0)
    rec = assemble(out, meta, load_thresholds(a.thresholds))
    with open(os.path.join(out, "proto.json"), "w") as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    if not a.keep_upper and rec.get("complete"):
        # the overlay upper holds only this run's own writes (root-owned; docker removes them)
        subprocess.run(["docker", "run", "--rm", "-v", "%s:/ov" % ov, DEFAULT_IMAGE, "bash", "-c", "rm -rf /ov/upper /ov/work"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for f in ("s_grt.odb", "s_grt.geom.tsv"):
            try:
                os.remove(os.path.join(out, f))
            except OSError:
                pass
    if a.qor:
        sys.path.insert(0, HERE)
        import qor_db
        qor_db.ingest_proto(a.qor, os.path.join(out, "proto.json"))
    print(show_line(rec))
    return 0 if rec.get("complete") else 3


def show_line(rec):
    m = rec.get("meta", {})
    c = rec.get("checks", {})
    def g(k, f):
        return c.get(k, {}).get(f)
    return ("OT_PROTO %s %s/%s setup %s (%s ps) hold %s (%s ps internal) overflow %s (%s) taps %s cells %s wall %ss %s" %
            (rec.get("overall"), m.get("die"), m.get("type"), g("setup", "verdict"), g("setup", "measured_ps"),
             g("hold", "verdict"), g("hold", "measured_internal_ps"), g("overflow", "verdict"), g("overflow", "total"),
             g("tap_load", "max_sinks"), g("cell_cap", "stdcells"), rec.get("wall_s"), "; ".join(rec.get("reasons", []))))


OT_RUN = "/srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-run"
PROTO_ROOT = "/srv/opentallas-scratch2/claude/proto"


def launch_argv(kit, out, mem, passthru, me=None):
    """the ot-run command a launch starts (pure: tests check it)"""
    return ["python3", "-I", OT_RUN, "--mem", str(mem), "--threads", "4", "--dir", kit, "--",
            "python3", "-I", me or os.path.abspath(__file__), "run", "--kit", kit, "--out", out] + passthru


def launch(a, passthru):
    kit = os.path.abspath(a.kit)
    kb = kit_base(kit)
    if not kb:
        print("OT_PROTO NOT-RUN: %s has no run/results/asap7/<nick>/base" % kit, file=sys.stderr)
        return 2
    out = a.out or os.path.join(PROTO_ROOT, kit_die(kit) or "unknown", kit_type(kit, kb[0]), time.strftime("%y%m%d-%H%M"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    src = os.path.join(kb[1], "3_place.odb")
    mem = a.mem or default_mem_gb(os.path.getsize(src) if os.path.exists(src) else 0) + 8
    argv = launch_argv(kit, out, mem, passthru)
    with open(out + ".otrun.log", "ab") as log:
        subprocess.Popen(argv, stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True, cwd="/")
    print(out)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("run")
    r.add_argument("--kit", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--from", dest="start", choices=("auto", "place", "cts"), default="place")
    r.add_argument("--rc", help="extra set_layer_rc table sourced after the kit's (rc_calib.py emit-layer)")
    r.add_argument("--repair-s", type=int, default=1200)
    r.add_argument("--grt-iter", type=int, default=30)
    r.add_argument("--cpus", type=int, default=4)
    r.add_argument("--mem", type=int)
    r.add_argument("--image")
    r.add_argument("--die")
    r.add_argument("--type")
    r.add_argument("--thresholds")
    r.add_argument("--qor", help="QoR sqlite to ingest the record into")
    r.add_argument("--force", action="store_true")
    r.add_argument("--keep-upper", action="store_true")
    r.add_argument("--resume", action="store_true", help="reuse the CTS result of an incomplete earlier run in --out")
    la = sp.add_parser("launch")
    la.add_argument("--kit", required=True)
    la.add_argument("--out")
    la.add_argument("--mem", type=int)
    v = sp.add_parser("verdict")
    v.add_argument("--out", required=True)
    v.add_argument("--thresholds")
    s = sp.add_parser("show")
    s.add_argument("out")
    a, extra = ap.parse_known_args(argv)
    if a.cmd == "launch":
        return launch(a, extra)
    if extra:
        ap.error("unrecognized arguments: %s" % " ".join(extra))
    if a.cmd == "run":
        return run(a)
    if a.cmd == "verdict":
        p = os.path.join(a.out, "proto.json")
        old = _json(p) or {}
        rec = assemble(a.out, old.get("meta", {}), load_thresholds(a.thresholds), old.get("measured"))
        with open(p, "w") as fh:
            json.dump(rec, fh, indent=1, sort_keys=True)
        print(show_line(rec))
        return 0
    if a.cmd == "show":
        print(show_line(_json(os.path.join(a.out, "proto.json")) or {}))
        return 0


if __name__ == "__main__":
    sys.exit(main())
