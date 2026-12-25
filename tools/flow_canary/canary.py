#!/usr/bin/env python3
"""flow_canary: one reference partition per die runs the FULL kit flow from current main's flow tools.

Why (lane FLOW-CANARY, owner-approved 2026-10-25): flow bugs hid behind our own gates and cost kit waves -- the asap7
image ignored SET_RC_TCL, face_guard skipped rst_o_* while the flow buffered keep-reg relays, an implicit undriven
net tied 8 regs to 0 (ot_s81eng_aq_n32), cts.tcl:87 'la_d' (POST_CTS hook scope).  A canary regenerates a known,
already-routed reference kit with main's generator, runs it end to end through ot-run, and checks (a) that every
stage ran on the intended inputs and (b) the sign-off result against the golden record.  Mass kit waves of a die
start only after that die's canary PASSes.

  canary.py list
  canary.py submit  --src MAIN_WT [--die D ...] [--root DIR] [--dry]     regen + ot-run (run on epyc1)
  canary.py lint    --kit KIT --top MOD [--image IMG] --out lint.json   (inside the job; yosys -noautowire)
  canary.py check   --run RUN_DIR [--out canary.json]                    (inside the job, or again by hand)
  canary.py summary --root DIR                                           newest verdict per die

Absolute verdict per canary (INFO): PASS only when every required stage has evidence and passes and the sign-off is not
worse than the golden record.  Missing evidence is a FAIL (NOT RUN is never a pass).
GATING verdict (COORD CANARY GATING RULING 10-25 14:38, baseline.py): REGRESSION / NO-REGRESSION of the run vs the
reference's recorded baseline (canary.json "regression"); a reference with no baseline sets it on its first usable run
(INFO, non-gating).  The autopilot canary gate reads that verdict, never the absolute one.
"""
import argparse
import glob
import importlib.util
import json
import os
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
SPEC = HERE / "canaries.json"
IMAGE = "openroad/orfs:asap7lock"
OT_RUN = "~/.local/bin/ot-run"
# FLOW-21 CANSTALL 11-01: canaries gate the twice-daily flow tags (owner 12.9e); under the 1.5 x nproc load cap
# (LOADCAP_1101) they waited 3.5 h behind volume kits at load 380.  --crit bypasses the load cap only (memory admission
# unchanged) and gives the same CPU weight as token sims / die GRT.  OT_CANARY_CRIT=0 restores the default weight.
# FLOW-CANARY-1121: OT_CANARY_HOSTS=a,b pins one host per canary (round robin); default no pin.
HOSTS = os.environ.get("OT_CANARY_HOSTS", "")   # default unpinned: a pinned ot-run needs --dir on that host ("no host qualifies"); the hub-local run dir spills by itself
HOST_LIST = [h for h in HOSTS.split(",") if h]


def pin_for(n):
    """one host per canary (ot-run spills a staged job only off a SINGLE pinned host; a list leaves it on the hub when the hub admits)"""
    return f"--hosts {HOST_LIST[n % len(HOST_LIST)]} " if HOST_LIST else ""


CRIT = "" if os.environ.get("OT_CANARY_CRIT", "1") == "0" else "--crit "
# CANARY-SPILL-1122: OT_CANARY_NO_SPILL=1 keeps both canary jobs on the pinned / hub host (ot-run --no-spill); the systemd-run client does not
# inherit the submitter env, so the flag is written into the ot-run command line
if os.environ.get("OT_CANARY_NO_SPILL") == "1":
    CRIT += "--no-spill "
# A face register is required on every partition port except the clock / async reset inputs.  Unlike
# tools/die_plan/face_guard.SKIP_RE this does NOT skip rst_o_* / start_o_* (reset wavefront outs are registered relays).
CLOCK_ONLY_SKIP_RE = r"^(clk(_t[0-9]+|_c[0-9]+)?|arst_n|rst_n|rst_i|start_i)$"
TCL_ERR_RE = re.compile(r"can't read \"[^\"]+\": no such variable|invalid command name \"|"
                        r"Error: [^\n]*\.tcl, \d+|couldn't open \"[^\"]+\"|can't find package|"
                        r"ERROR \[?[A-Z]{3}-\d+")
STRUCTURAL_HOLD = (r"OT_HOLD_STRUCTURAL stage=(?:cts|grt): FF hold ws -?[0-9.]+ ps, "
                   r"[0-9]+ true failing endpoints \(limits: ws >= -100 ps, endpoints <= 2000\); "
                   r"revise plan/RTL/boundary before repair"
                   # FLOW-27 11-04: tools/orfs_hold_mm.tcl appends this exact text when ws is past ::OT_HOLD_STOP_PS.
                   r"(?: \(beyond the structural stop OT_HOLD_STOP_PS -?[0-9.]+ ps\))?")
STRUCTURAL_HOLD_RE = re.compile(r"^" + STRUCTURAL_HOLD + r"$", re.M)
# FLOW-HOLD-2 2026-10-29 (OWNER 12.19): the measured-frame hold step (tools/die_plan/vclk_measured_hold.tcl, default on
# new two-mode rebind kits since 81f9c6c39e) refuses to repair hold when the kit's FF pin-register mean is outside the
# sign-off insertion band -- the band the post-CTS insertion gate (FAIL_POSTCTS) judges, reached earlier inside GRT.
# It is a design stop (grt_gate FAIL, later metrics NOT REACHED), not a Tcl crash.  Classification only, no new check.
MEASURED_BAND = (r"OT_VCLK_MEASURED_HOLD: FF pin-register mean -?[0-9.]+ outside bound -?[0-9.]+ \+- [0-9.]+ "
                 r"\(sign-off band FAIL; fix the clock, not the hold\)")
MEASURED_BAND_RE = re.compile(MEASURED_BAND)
# FLOW-24 11-03: HOLD-GUARD-GRT ends each buffer-capped hold chunk on a caught RSZ-0060 (OpenROAD still logs it as
# [ERROR RSZ-0060]); the guard prints its "OT_HOLD_GUARD_GRT chunk N" line right after and continues.  That caught
# cap is not a crash; an RSZ-0060 the guard did not catch has no chunk line after it and still counts.
HOLD_GUARD_CAP_RE = re.compile(r"^\[ERROR RSZ-0060\][^\n]*\n(?=(?:[^\n]*\n){0,4}OT_HOLD_GUARD_GRT chunk \d+:)", re.M)
GATE_ERR_RE = re.compile(r"Error: hold_gate\.tcl, \d+ structural FF hold failure|"
                         r"Error: [^\n]*\.tcl, \d+ " + STRUCTURAL_HOLD + r"$|"
                         r"Error: [^\n]*\.tcl, \d+ " + MEASURED_BAND + r"$")
STAGES = ("lint", "sdc_lint", "selrange", "synth", "lec", "face_guard", "face_cover", "reg_fanout", "rc_file", "vclk_basis",
          "cts", "grt_gate", "route", "rcx", "signoff", "tcl_errors")
# vclk_basis (COORD 10-25, main 9f716b354, METHODOLOGY 9.7 / BRIEFING 5e): the IO virtual clock must be the kit's
# per-corner pin-register insertion binding, never the old fixed plan latency.
VCLK_SDC_TOL_PS = 0.5          # constraint.sdc vclk source latency vs config.mk OT_VCLK_TT (and OT_VCLK_* vs binding)
PLAN_FIXED_LATENCY_PS = 250.0  # the pre-binding plan common latency every kit SDC carried
VCLK_LAT_RE = re.compile(r"^\s*set_clock_latency\s+-source\s+(?:-(?:early|late|max|min|rise|fall)\s+)*"
                         r"(-?[0-9.]+(?:[eE][-+]?[0-9]+)?)\s+\[get_clocks\s+\{?vclk\}?\]", re.M)


def load_spec(path=SPEC):
    d = json.loads(Path(path).read_text())
    return {c["die"]: c for c in d["canaries"]}, d


def sh(cmd, **kw):
    return subprocess.run(cmd, shell=True, text=True, capture_output=True, **kw)


def fmt(s, **kv):
    return s.format(**kv) if isinstance(s, str) else [fmt(x, **kv) for x in s]


# ------------------------------------------------------------------------------------------------------------- lint
def lint_script(kit, top):
    """yosys script: macros as liberty blackboxes, RTL read with default_nettype none (implicit nets are errors),
    hierarchy -check (missing modules / ports are errors), then proc + check (undriven / multi-driven wires)."""
    k = Path(kit)
    libs, seen = [], set()                     # one timing view per macro (TT preferred): blackbox interface only
    for p in sorted(k.glob("macros/*.lib*"), key=lambda p: (not re.search(r"_tt\.lib", p.name), p.name)):
        stem = re.sub(r"_(tt|ff|ss)?\.lib(\.gz)?$|\.lib(\.gz)?$", "", p.name)
        if stem not in seen:
            seen.add(stem)
            libs.append(p.name)
    srcs = cfg_list(k, "VERILOG_FILES")
    lines = [f"read_liberty -lib -ignore_miss_func /work/macros/{x}" for x in libs]
    lines.append("verilog_defines -DSYNTHESIS")
    lines += [f"read_verilog -sv -noautowire {s}" for s in srcs]
    lines += [f"hierarchy -check -top {top}", "proc", "check"]
    return "\n".join(lines) + "\n"


def cfg_list(kit, var):
    """export VAR = a b c from config.mk (paths stay as the kit writes them: /work/...)"""
    txt = (Path(kit) / "config.mk").read_text() if (Path(kit) / "config.mk").is_file() else ""
    m = re.search(rf"^(?:override\s+)?export\s+{var}\s*[:?]?=\s*(.*)$", txt, re.M)
    return m.group(1).split() if m else []


def cfg_val(kit, var):
    v = cfg_list(kit, var)
    return v[0] if v else None


def parse_lint(log, rc):
    implicit = re.findall(r"(?:Identifier|Wire) `?\\?([^'\s`]+)'? is implicitly declared|"
                          r"ERROR: Identifier `([^']+)' is implicitly declared", log)
    implicit = [(a or b).lstrip("\\") for a, b in implicit]
    undriven = re.findall(r"Warning: [Ww]ire ([^\s]+) is used but has no driver", log)
    multi = re.findall(r"Warning: [^\n]*multiple conflicting drivers[^\n]*", log)
    errors = re.findall(r"^ERROR: .*$", log, re.M)
    verdict = "PASS" if rc == 0 and not implicit and not errors and not multi else "FAIL"
    return dict(verdict=verdict, rc=rc, implicit=implicit[:50], n_implicit=len(implicit), undriven=undriven[:50],
                n_undriven=len(undriven), multi_driven=multi[:20], errors=errors[:20])


def lint_via_rtl_lint(kit, image, tool):
    """FLOW-FIX 10-25: the canary lint = the flow's own tools/die_plan/rtl_lint.py (main, Codex 63795270e:
    read_verilog -sv -noautowire, hierarchy -check, proc, check -assert; one liberty view per macro), run in the kit
    image exactly as gen_phys RUN_KIT runs it, mapped to the canary lint.json fields."""
    tool = Path(tool).resolve()
    r = sh(f"docker run --rm -v {shlex.quote(str(kit))}:/work -v {shlex.quote(str(tool.parent))}:/canary_tool:ro {image} "
           f"bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; python3 -I /canary_tool/{tool.name} /work'")
    rj = jload(kit / "rtl_lint.json") or {}
    errs = rj.get("errors") or []
    imp = [e for e in errs if "implicit" in e.lower()]
    und = [e for e in errs if "undriven" in e.lower() or "no driver" in e.lower()]
    v = rj.get("verdict", "NOT RUN")
    return dict(verdict="PASS" if v == "PASS" else "FAIL", rc=rj.get("rc", getattr(r, "returncode", None)),
                implicit=imp[:50], n_implicit=len(imp), undriven=und[:50], n_undriven=len(und), multi_driven=[],
                errors=errs[:20], why=([] if v == "PASS" else [f"rtl_lint {v}"] + errs[:2]),
                rtl_lint=str(kit / "rtl_lint.json"))


def cmd_lint(a):
    kit = Path(a.kit).resolve()
    tool = HERE / "rtl_lint.py"
    if not tool.is_file():
        tool = HERE.parent / "die_plan" / "rtl_lint.py"
    if tool.is_file():
        res = lint_via_rtl_lint(kit, a.image, tool)
        res.update(top=a.top, kit=str(kit), tool="tools/die_plan/rtl_lint.py")
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
        print(f"CANARY_LINT {res['verdict']} implicit={res['n_implicit']} undriven={res['n_undriven']} "
              f"errors={len(res['errors'])} {'; '.join(res['why'][:3])}")
        return 0 if res["verdict"] == "PASS" else 1
    (kit / "canary_lint.ys").write_text(lint_script(kit, a.top))
    r = sh(f"docker run --rm -v {kit}:/work {a.image} bash -lc "
           f"'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /work; yosys -q -l /work/canary_lint.log "
           f"-s /work/canary_lint.ys >/dev/null 2>&1; echo RC=$?'")
    m = re.search(r"RC=(\d+)", r.stdout)
    rc = int(m.group(1)) if m else 99
    log = (kit / "canary_lint.log").read_text(errors="replace") if (kit / "canary_lint.log").is_file() else r.stderr
    res = parse_lint(log, rc)
    res.update(top=a.top, kit=str(kit), tool="yosys read_verilog -noautowire; hierarchy -check; proc; check")
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(f"CANARY_LINT {res['verdict']} implicit={res['n_implicit']} undriven={res['n_undriven']} "
          f"errors={len(res['errors'])}")
    return 0 if res["verdict"] == "PASS" else 1


# ------------------------------------------------------------------------------------------------------------ check
def jload(p):
    try:
        return json.loads(Path(p).read_text())
    except Exception:
        return None


def first(pattern):
    g = sorted(glob.glob(pattern, recursive=True))
    return g[-1] if g else None


def read(p):
    try:
        return Path(p).read_text(errors="replace")
    except Exception:
        return ""


def st(ok, why, **kw):
    """stage result; ok None = NOT RUN (counts as FAIL when the stage is required)"""
    return dict(verdict="PASS" if ok else ("NOT RUN" if ok is None else "FAIL"), why=why, **kw)


def chk_signoff(so, golden, tol):
    if not so:
        return st(None, "no signoff.json")
    c = so.get("checks") or {}
    s, h = (c.get("setup_tt") or {}).get("wns_ps"), (c.get("hold_ff") or {}).get("wns_ps")
    par = {k: (v or {}).get("parasitics") for k, v in (so.get("corners") or {}).items()}
    out = dict(verdict_so=so.get("verdict"), setup_tt_wns=s, hold_ff_wns=h, parasitics=par,
               reasons=(so.get("reasons") or [])[:8])
    g = golden or {}
    bad = []
    io_hold = so.get("io_hold") or {}
    hold_key, hold_wns = "hold_ff_wns", h
    hold_note = ""
    if so.get("profile") == "minimal" and io_hold.get("basis") == "ff_hold_port_start_only":
        # R-MINIMAL assigns these interface paths to the parent. The old
        # golden's whole-kit number has a different scope from local hold.
        internal = so.get("internal_hold") or {}
        hold_key, hold_wns = "hold_ff_internal_wns", internal.get("wns_ps")
        out[hold_key] = hold_wns
        if (internal.get("complete") is not True or hold_wns is None or hold_wns < 0
                or (so.get("profile_gates") or {}).get("hold_ff") != "PASS"):
            bad.append(f"local FF hold lacks a passing internal census (WNS {hold_wns})")
        hold_note = f", internal hold_ff {hold_wns}; boundary-inclusive hold_ff {h} tracked by QoR"
    if not g.get("verdict"):
        return st(not bad and so.get("verdict") is not None,
                  "; ".join(bad) or f"BASELINE (no golden record): {so.get('verdict')}{hold_note}", **out)
    if g["verdict"] == "SIGNED" and so.get("verdict") != "SIGNED":
        bad.append(f"verdict {so.get('verdict')} vs golden SIGNED")
    for k, v in (("setup_tt_wns", s), (hold_key, hold_wns)):
        gv = g.get(k)
        if gv is not None and (v is None or v < gv - tol):
            bad.append(f"{k} {v} vs golden {gv} (tol {tol})")
    if not hold_note:
        hold_note = f", hold_ff {h} vs {g.get('hold_ff_wns')}"
    return st(not bad, "; ".join(bad) or f"verdict {so.get('verdict')} (golden {g['verdict']}), "
              f"setup_tt {s} vs {g.get('setup_tt_wns')}{hold_note}", **out)


def configured_clock_ports(sdc):
    """Only literal ports named by create_clock are additional clock inputs, never arbitrary skip regexes."""
    out = set()
    text = sdc.replace("\\n", " ")
    for m in re.finditer(r"create_clock[^\n]*?\[get_ports\s+(?:\{([^}]+)\}|([A-Za-z_][A-Za-z0-9_$]*(?:\[\d+\])?))\]", text):
        for word in (m.group(1) or m.group(2)).split():
            # a literal vector bit (clk[0]) names its bus; a wildcard / range never does
            mm = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_$]*)(?:\[\d+\])?", word)
            if mm:
                out.add(mm.group(1))
    return sorted(out)


# core.json boundary roles (gen_core_kit_kv.py) that are clock / async reset inputs, never face-registered data:
# 'clk' = the core clock root, 'clk_unused' = a merged sub-block clock port with no load (FLOW-CANARY 10-25: the KV
# core canary reported g_t_*_u_{stin,stk,l8}__clk[0] as 'dropped' data pins), 'reset' = a sub-block async reset input
# into its reset synchroniser (3 loads, reported 'shared').
KIT_CLOCK_ROLES = ("clk", "clk_unused")
KIT_RESET_ROLES = ("reset",)


def kit_declared_ports(kit):
    """(clock ports, reset ports) a kit generator declares in core.json boundary_role (bus names, literal only)"""
    c = jload(Path(kit) / "core.json") or {}
    role = c.get("boundary_role") if isinstance(c, dict) else None
    if not isinstance(role, dict):
        return [], []
    ok = [k for k in role if isinstance(k, str) and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_$]*", k)]
    return (sorted(k for k in ok if role[k] in KIT_CLOCK_ROLES), sorted(k for k in ok if role[k] in KIT_RESET_ROLES))


def face_cover(netlist, pins_json, top=None, die_plan_dir=None, clock_ports=(), reset_ports=()):
    """re-run tools/die_plan/face_guard.guard with clock/reset-input-only skips: every other port, incl. rst_o_* and
    start_o_*, must have its own face register."""
    if not netlist or not Path(netlist).is_file():
        return st(None, "no netlist")
    import importlib.util
    guard_path = Path(die_plan_dir or (HERE.parent / "die_plan")) / "face_guard.py"
    spec = importlib.util.spec_from_file_location("_canary_face_guard", guard_path)
    FG = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(FG)
    pins = jload(pins_json) if pins_json else None
    skip = CLOCK_ONLY_SKIP_RE
    named = list(clock_ports) + list(reset_ports)
    if named:
        skip = "(?:" + skip + "|^(?:" + "|".join(re.escape(p) for p in named) + ")$)"
    # Planned clock/reset pins are excluded from both wanted and present data-bit sets.
    # Otherwise the guard reports an excluded-but-present clock as a missing data port.
    if pins is not None:
        pins = [p for p in pins if not re.match(skip, p["bus"])]
    ftf = Path(pins_json).with_name("ft_stations.txt") if pins_json else None
    ft1 = FG.read_ft1(str(ftf)) if ftf and ftf.is_file() else set()
    # FLOW-15 10-31 (12.27c class canary s81_cl): the kit's DECLARED landing-ring buses (land_slots.json, gen
    # --cland-pinslot) and forwarded-clock exports (SDC create_generated_clock on an output = fwd_buffer) are the same
    # kit contracts face_guard.main reads beside pins.json; without them every cland ring bit is 'shared' and every
    # fwd export a 'feedthrough' (s81_cl t29__cl: 1310 + 3 false fails while the kit face_guard PASSed 7396).
    lf = Path(pins_json).with_name("land_slots.json") if pins_json else None
    land = FG.kit_land(str(lf)) if lf and lf.is_file() else None
    sdcf = Path(pins_json).with_name("constraint.sdc") if pins_json else None
    ex = FG.sdc_clock_exports(read(sdcf)) if sdcf and sdcf.is_file() else []
    r = FG.guard(read(netlist), top, skip_re=skip, pins=pins, ft1=ft1, land=land, exports=ex)
    mods = FG.parse(read(netlist))
    T = mods[r["top"]]
    wave = [p for p in T.ports if re.match(r"^(rst_o_|start_o_)", p)]
    return st(r["verdict"] == "PASS", f"{r['verdict']} checked {r['checked']} ok {r['ok']} fails {r['fail_counts']} "
              f"(wavefront ports {len(wave)})", checked=r["checked"], wave_ports=wave[:20], clock_ports=list(clock_ports),
              reset_ports=list(reset_ports),
              fails={k: v[:5] for k, v in r["fails"].items()})


def core_bound_ff_errors(kit, so, expected):
    """Recognise only signoff.py's typed hard-core FF contract; ordinary types still require rebind."""
    import math
    kit = Path(kit)
    ctx = jload(kit / "boundary_guard_context.json") or {}
    ctx = ctx if isinstance(ctx, dict) else {}
    source = ctx.get("source_core_json")
    cc = None
    if ctx.get("schema") == "opentallas.core_boundary_guard_context.v1" and isinstance(source, str):
        path = Path(source)
        path = path if path.is_absolute() else kit / path
        try:
            path.resolve().relative_to(kit.resolve())
            core = jload(path)
            cc = core.get("clock_contract") if isinstance(core, dict) else None
        except ValueError:
            pass
    bad = []
    clock = ((so.get("checks") or {}).get("clock") or {})
    if not isinstance(cc, dict) or cc.get("kind") != "hard_core_latency" or clock.get("core_latency_contract") != "hard_core_latency":
        bad.append("bound-ff requires the typed manifest/core hard_core_latency contract and matching signoff record")
    lctx = jload(kit / "sdc_lint.json") or {}
    pol = so.get("policy") or {}
    ref = ((so.get("corners") or {}).get("ff") or {}).get("ff_vclk_reference") or ""
    match = re.fullmatch(r"applied mode bound_ff clock vclk latency_ps ([+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?)", ref)
    values = {"declared core FF insertion": lctx.get("insertion_ff_ps"),
              "signoff FF bound": pol.get("ff_vclk_bound_ps"),
              "applied FF reference": float(match[1]) if match else None}
    for label, value in values.items():
        try:
            valid = not isinstance(value, bool) and math.isfinite(float(value)) and abs(float(value) - float(expected)) <= VCLK_SDC_TOL_PS
        except (TypeError, ValueError):
            valid = False
        if not valid:
            bad.append(f"{label} {value!r} does not match clock_binding FF {expected}")
    return bad


def vclk_basis(kit, so):
    """IO virtual-clock basis = per-corner insertion binding (gen_phys keys).  FAIL when config.mk lacks
    OT_VCLK_TT / OT_VCLK_FF, clock_binding.json {insertion_ps: {tt, ff}, insertion_tol_ps} is missing, OT_VCLK_* differ
    from the binding, the constraint.sdc vclk source latency != OT_VCLK_TT (VCLK_SDC_TOL_PS), the SDC carries the old
    fixed 250 ps plan latency with no binding, or (sign-off) the record did not rebind each corner to its routed
    pin-register mean or that mean is more than insertion_tol_ps from the bound value.  No sign-off record = NOT RUN.
    Units: config.mk / SDC are liberty time units (ASAP7: ps, gen_phys.t_lib), binding + signoff.json are ps."""
    kit = Path(kit)
    bad, info = [], {}
    vt, vf = cfg_val(kit, "OT_VCLK_TT"), cfg_val(kit, "OT_VCLK_FF")
    info["ot_vclk"] = dict(tt=vt, ff=vf)
    for k, v in (("OT_VCLK_TT", vt), ("OT_VCLK_FF", vf)):
        if v is None:
            bad.append(f"config.mk sets no {k}")
    try:
        vt = float(vt) if vt is not None else None
        vf = float(vf) if vf is not None else None
    except ValueError:
        bad.append(f"config.mk OT_VCLK_TT/FF not numeric: {vt} / {vf}")
        vt = vf = None
    cb = jload(kit / "clock_binding.json")
    ins = (cb or {}).get("insertion_ps") or {}
    tol = (cb or {}).get("insertion_tol_ps")
    bt, bf = ins.get("tt"), ins.get("ff")
    info["binding"] = dict(tt=bt, ff=bf, tol=tol) if cb else None
    if cb is None:
        bad.append("no clock_binding.json")
    elif bt is None or bf is None or tol is None:
        bad.append(f"clock_binding.json incomplete: insertion_ps {ins} insertion_tol_ps {tol}")
    for k, v, b in (("OT_VCLK_TT", vt, bt), ("OT_VCLK_FF", vf, bf)):
        if v is not None and b is not None and abs(v - float(b)) > VCLK_SDC_TOL_PS:
            bad.append(f"{k} {v:g} != clock_binding {b:g}")
    lats = [float(x) for x in VCLK_LAT_RE.findall(read(kit / "constraint.sdc"))]
    info["sdc_vclk_latency"] = lats
    if not lats:
        bad.append("constraint.sdc sets no vclk source latency")
    elif cb is None and any(abs(x - PLAN_FIXED_LATENCY_PS) <= VCLK_SDC_TOL_PS for x in lats):
        bad.append(f"constraint.sdc vclk latency = old fixed {PLAN_FIXED_LATENCY_PS:g} ps plan latency, no binding")
    if vt is not None and any(abs(x - vt) > VCLK_SDC_TOL_PS for x in lats):
        bad.append(f"constraint.sdc vclk latency {lats} != OT_VCLK_TT {vt:g} (tol {VCLK_SDC_TOL_PS:g})")
    if bad:
        return st(False, "; ".join(bad), **info)
    if not so:
        return st(None, f"pre-route basis OK (TT {vt:g} / FF {vf:g}, tol {tol:g}); no signoff.json: routed per-corner "
                        f"pin-register mean not checked", **info)
    pol = so.get("policy") or {}
    if pol.get("ff_vclk") == "bound-ff":
        bad.extend(core_bound_ff_errors(kit, so, bf))
    elif pol.get("ff_vclk") != "rebind":
        bad.append(f"sign-off IO vclk mode {pol.get('ff_vclk')!r}, not 'rebind' (IO timed against the fixed SDC vclk)")
    ib = pol.get("insertion_bound") or {}
    routed = {}
    for c, b in (("tt", bt), ("ff", bf)):
        if ib.get(c) is not None and abs(float(ib[c]) - float(b)) > VCLK_SDC_TOL_PS:
            bad.append(f"sign-off bound {c.upper()} {ib[c]} != clock_binding {b:g}")
        cr = (so.get("corners") or {}).get(c) or {}
        ref = cr.get("ff_vclk_reference") or ""
        if pol.get("ff_vclk") == "rebind" and not ref.startswith("applied mode pin_flop_mean "):
            bad.append(f"{c.upper()} vclk rebind not applied ({ref or 'no reference'})")
        mean = (cr.get("insertion_pinflops") or {}).get("mean")
        routed[c] = mean
        if mean is None:
            bad.append(f"{c.upper()} routed pin-register mean not measured")
        elif abs(float(mean) - float(b)) > float(tol):
            bad.append(f"{c.upper()} routed pin-register mean {float(mean):.1f} ps vs bound {float(b):g} > tol {float(tol):g}")
    info["routed_mean"] = routed
    return st(not bad, "; ".join(bad) or f"bound TT {bt:g} / FF {bf:g} +- {tol:g}; SDC {lats}; routed mean "
              f"TT {routed['tt']:.1f} / FF {routed['ff']:.1f}", **info)


def routed_netlist(kit):
    paths = sorted(kit.glob("run/results/asap7/*/base/6_final.v"))
    return paths[0] if len(paths) == 1 else None


def cmd_prove_routed(a):
    kit = Path(a.kit).resolve()
    if (kit / "lec" / "lec.json").is_file():
        return 0  # legacy runner already provided its pre-place proof
    netlist = routed_netlist(kit)
    if netlist is None:
        return 0  # route must produce a unique final netlist before a proof can start
    return subprocess.call(
        [sys.executable, "-I", str(kit / "lec.py"), str(kit), "--netlist", str(netlist),
         "--out", str(kit / "canary_lec"), "--mem", str(a.mem), "--jobs", str(a.jobs)],
        env=dict(os.environ, OT_LEC_SUPERSET_VEC="1"),
    )


def lec_stage(kit):
    legacy = jload(kit / "lec" / "lec.json")
    if legacy:
        return st(legacy.get("verdict") == "EQUIVALENT",
                  f"{legacy.get('verdict')} {legacy.get('reason', '')}"[:200])
    proof = kit / "canary_lec" / "lec.json"
    result = jload(proof)
    if not result:
        return st(None, "no pre-place or routed LEC receipt")
    netlist = routed_netlist(kit)
    reported = result.get("netlist")
    named = Path(reported) if isinstance(reported, str) and reported else None
    if named is not None and named.is_relative_to("/work"):
        # LEC runs with the exact kit mounted at /work inside the container.
        named = kit / named.relative_to("/work")
    if (netlist is None or named is None or named.resolve() != netlist.resolve()
            or proof.stat().st_mtime_ns < netlist.stat().st_mtime_ns):
        return st(False, "routed LEC receipt does not match the current final netlist")
    all_shown = (result.get("superset_vec") or {}).get("all_shown") is True
    verdict = result.get("verdict")
    return st(verdict == "EQUIVALENT" and all_shown,
              f"routed {verdict}, all_shown={all_shown}: {result.get('reason', '')}"[:200])


def check_run(run, spec=None, die_plan_dir=None):
    run = Path(run)
    meta = jload(run / "canary_meta.json") or {}
    spec = spec or meta.get("spec") or {}
    kit = Path(meta.get("kit") or (run / "kit"))
    if die_plan_dir is None:
        # The submitting worktree may be removed after merge. Use the checker
        # copied from that exact source when the canary was submitted.
        pinned = run / "checker_tools" / "die_plan"
        if (pinned / "face_guard.py").is_file():
            die_plan_dir = pinned
        elif meta.get("src"):
            die_plan_dir = Path(meta["src"]) / "tools" / "die_plan"
    req = spec.get("require", list(STAGES))
    base = first(f"{kit}/run/results/asap7/*/base")
    logs = first(f"{kit}/run/logs/asap7/*/base")
    res = {}
    # lint (canary's own)
    lj = jload(run / "lint.json")
    res["lint"] = st(None, "lint not run") if not lj else st(lj["verdict"] == "PASS",
                                                             f"{lj['verdict']} implicit {lj['n_implicit']} "
                                                             f"{lj['implicit'][:5]} undriven {lj['n_undriven']} "
                                                             f"errors {lj['errors'][:3]}")
    sl = read(kit / "sdc_lint.log")
    res["sdc_lint"] = st(None, "no sdc_lint.log") if not sl else st(
        not re.search(r"\bFAIL", sl) and "FAIL_PREFLOOR sdc_lint" not in read(kit / "FAIL_PREFLOOR"), sl.strip()[-160:])
    sr = jload(kit / "selrange.json")
    res["selrange"] = st(None, "no selrange.json") if not sr else st(sr.get("verdict") == "PASS",
                                                                      f"{sr.get('verdict')} unwaived {sr.get('unwaived')}")
    ys = first(f"{base}/1_2_yosys.v") if base else None
    res["synth"] = st(bool(ys) or None, ys or "no 1_2_yosys.v")
    res["lec"] = lec_stage(kit)
    fg = jload(kit / "face_guard.json")
    res["face_guard"] = st(None, "no face_guard.json") if not fg else st(fg.get("verdict") == "PASS",
                                                                         f"{fg.get('verdict')} checked {fg.get('checked')}")
    kclk, krst = kit_declared_ports(kit)
    clock_ports = sorted(set(configured_clock_ports(read(kit / "constraint.sdc"))) | set(kclk))
    covs = []
    for nl in [ys, str(kit / "1_synth_odb.v") if (kit / "1_synth_odb.v").is_file() else None]:
        if nl:
            try:
                c = face_cover(nl, kit / "pins.json" if (kit / "pins.json").is_file() else None,
                               die_plan_dir=die_plan_dir, clock_ports=clock_ports, reset_ports=krst)
            except Exception as e:                       # a crash of the cover check is NOT RUN, never a pass
                c = st(None, f"face_cover error {type(e).__name__}: {e}")
            c["netlist"] = Path(nl).name
            covs.append(c)
    if covs:
        bad = [c for c in covs if c["verdict"] != "PASS"]
        res["face_cover"] = dict(bad[0] if bad else covs[0], per_netlist=covs)
    else:
        res["face_cover"] = st(None, "no netlist")
    # register fanout (COORD 10-25: Yosys-merged replicas): kit gate record if the flow has one, else measured here
    rf = jload(kit / "reg_fanout.json")
    if rf is None and ys:
        try:
            sys.path[:0] = [str(die_plan_dir or HERE.parent / "die_plan"), str(run), str(HERE.parent / "die_plan")]
            import reg_fanout_gate as RF
            rf = RF.fanout(read(ys))
            rf["source"] = "canary"
        except Exception as e:
            rf = dict(verdict="ERROR", error=f"{type(e).__name__}: {e}")
    if not rf:
        res["reg_fanout"] = st(None, "no netlist")
    elif rf.get("verdict") == "ERROR":
        res["reg_fanout"] = st(None, rf.get("error", "error"))
    else:
        res["reg_fanout"] = st(rf["verdict"] == "PASS", f"{rf['verdict']} ({rf.get('source', 'kit gate')}) registers "
                               f"{rf.get('registers')} over_{rf.get('max_loads')} {rf.get('over')} "
                               f"worst {[(w['loads'], w['regs'][0]) for w in rf.get('worst', [])[:5]]}")
    # rc file: the configured RC tcl must be the one sourced in floorplan..GRT (ORFS: log_cmd source $LAYER_PARASITICS_FILE)
    want = cfg_val(kit, "LAYER_PARASITICS_FILE")
    step_logs = sorted(glob.glob(f"{logs}/*.log")) if logs else []
    if not want:
        res["rc_file"] = st(False, "config.mk sets no LAYER_PARASITICS_FILE (asap7lock image ignores SET_RC_TCL): "
                                   "stock platform setRC.tcl in place/CTS/GRT")
    elif not step_logs:
        res["rc_file"] = st(None, "no step logs")
    else:
        used = [Path(l).name for l in step_logs if want in read(l)]
        stock = [Path(l).name for l in step_logs if re.search(r"source \S*platforms/asap7/setRC\.tcl", read(l))]
        need = [Path(l).name for l in step_logs if re.match(r"(3_3|4_1|5_1)_", Path(l).name)]
        miss = [n for n in need if n not in used]
        res["rc_file"] = st(bool(used) and not miss and not stock, f"{want} sourced in {len(used)} step logs; "
                            f"missing in {miss[:4]}; stock setRC in {stock[:4]}")
    cts = first(f"{base}/4_cts.odb") if base else None
    res["cts"] = st(bool(cts) or None, "4_cts.odb" if cts else "no 4_cts.odb " + read(kit / "FAIL_POSTCTS")[-200:])
    g = [read(kit / f"postcts_gate_{c}.log") for c in ("TT", "FF")]
    gl = [l for x in g for l in x.splitlines() if l.startswith("OT_POSTCTS_GATE")]
    structural_holds = []
    for log_path in step_logs:
        structural_holds.extend(m.group(0) for m in STRUCTURAL_HOLD_RE.finditer(read(log_path)))
        structural_holds.extend(m.group(0) for m in MEASURED_BAND_RE.finditer(read(log_path)))
    if structural_holds:
        # A deliberate runtime hold rejection is a failed gate, including for
        # references that opt out of the insertion gate. Baseline comparison
        # remains unchanged: this reporting fix never waives lost metrics.
        res["grt_gate"] = st(False, structural_holds[-1])
    elif spec.get("grt_gate", True) is False and not gl:
        # FLOW-CANARY 10-25: 'false' only covers a flow WITHOUT the gate; once the flow runs it (HBM core flow on
        # main: FAIL_POSTCTS insertion TT 304.9/FF 266.4 vs 250/202.5) its lines are the verdict, never a free PASS
        res["grt_gate"] = st(True, "not part of this flow (spec grt_gate false, no OT_POSTCTS_GATE lines)")
    else:
        hg = [l for l in read(kit / "hold_gate.log").splitlines() if l.startswith("OT_HOLD_GATE")]
        res["grt_gate"] = st(None, "no OT_POSTCTS_GATE lines" + (f" (stopped before: {hg[-1]})" if hg else "")) if not gl else st(
            len(gl) >= 2 and not any("FAIL" in l for l in gl), " | ".join(gl)[:300])
    rt = first(f"{base}/6_final.odb") or first(f"{base}/5_route.odb") if base else None
    res["route"] = st(bool(rt) or None, Path(rt).name if rt else "no routed odb")
    sop = sorted(glob.glob(f"{kit}/signoff*/signoff.json"), key=os.path.getmtime)
    so = jload(sop[-1]) if sop else None
    res["signoff"] = chk_signoff(so, spec.get("golden"), float(spec.get("wns_tol_ps", 15)))
    res["signoff"]["path"] = sop[-1] if sop else None
    res["vclk_basis"] = vclk_basis(kit, so)
    par = (res["signoff"].get("parasitics") or {})
    res["rcx"] = st(None, "no signoff corners") if not par else st(all(v == "spef" for v in par.values()), str(par))
    errs = []
    # FLOW-21 CCBAND 11-01: the post-CTS insertion gate logs too -- a crashed gate ('Error: postcts_gate.tcl, 34 ...
    # No module named core_clock_band') wrote 'OT_POSTCTS_GATE TT no result FAIL' and was judged a design stop.
    gate_logs = ("hold_gate.log", "synth_odb_v.log", "postcts_gate_TT.log", "postcts_gate_FF.log")
    for l in step_logs + [str(kit / f) for f in gate_logs] + sorted(glob.glob(f"{kit}/run_*.log")):
        txt = HOLD_GUARD_CAP_RE.sub("", read(l))
        for m in TCL_ERR_RE.finditer(txt):
            # a gate's deliberate 'error' (hold_gate.tcl structural FAIL) is a verdict, reported by grt_gate, not a crash
            line = txt[m.start():].split("\n", 1)[0]
            if GATE_ERR_RE.search(line):
                continue
            errs.append(f"{Path(l).name}: {m.group(0)[:120]}")
    res["tcl_errors"] = st(not errs, "; ".join(errs[:6]) or "none", n=len(errs))
    # FLOW-SHARED-9: a post-route hold step (KIT/hold_step.json from eco/hold_step.sh) that FAILED is a flow failure,
    # never silently replaced by the plain-route sign-off
    hs = jload(kit / "hold_step.json")
    if hs:
        res["hold_step"] = st(hs.get("status") != "FAILED", f"{hs.get('status')} rc {hs.get('rc')} {hs.get('error', '')}"[:300])
    failing = [k for k in req if res.get(k, {}).get("verdict") != "PASS"]
    if res.get("hold_step", {}).get("verdict") == "FAIL" and "hold_step" not in failing:
        failing.append("hold_step")
    out = dict(schema="opentallas.flow_canary.v1", die=spec.get("die"), item=spec.get("item"), run=str(run),
               kit=str(kit), src=meta.get("src_commit"), generated=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
               verdict="PASS" if not failing else "FAIL", failing=failing, stages=res,
               fail_prefloor=read(kit / "FAIL_PREFLOOR").strip()[-400:], fail_postcts=read(kit / "FAIL_POSTCTS").strip()[-400:])
    return out


def regression_verdict(run, root=None, seed=True):
    """COORD CANARY GATING RULING 10-25: the gating verdict is REGRESSION / NO-REGRESSION vs the reference's baseline
    (baseline.py); INFO = this run set the baseline (non-gating); NO-BASELINE = no baseline and unusable run."""
    sys.path.insert(0, str(HERE))
    import baseline as B
    v = B.verdict(run, root or Path(run).resolve().parent, seed=seed)
    return dict(verdict=v["verdict"], why=v["why"], rows=v["rows"], notes=v["notes"],
                baseline=(v.get("baseline") or {}).get("source"),
                baseline_path=str(B.store_path(root or Path(run).resolve().parent, v["metrics"]["die"], v["metrics"]["item"])))


def cmd_check(a):
    r = check_run(a.run)
    out = Path(a.out or Path(a.run) / "canary.json")
    out.write_text(json.dumps(r, indent=1) + "\n")       # absolute result first: the baseline reads its stages
    try:
        r["regression"] = regression_verdict(a.run, a.root)
    except Exception as e:                                 # never a release on a broken verdict
        r["regression"] = dict(verdict="NO-BASELINE", why=f"regression verdict error {type(e).__name__}: {e}")
    out.write_text(json.dumps(r, indent=1) + "\n")
    print(f"CANARY {r['verdict']} die={r['die']} item={r['item']} src={r['src']} failing={r['failing']} (absolute; INFO)")
    for k in r["failing"]:
        print(f"  - {k}: {r['stages'][k]['verdict']} {r['stages'][k]['why'][:220]}")
    g = r["regression"]
    print(f"CANARY_REGRESSION {g['verdict']} {g['why'][:400]}")
    for row in g.get("rows", []):
        if row["verdict"] != "OK":
            print(f"  - {row['verdict']} {row['ctx']} {row['metric']} base {row.get('base')} cur {row.get('cur')} {row['how']}")
    return 0 if g["verdict"] in ("NO-REGRESSION", "INFO") else 1


# ----------------------------------------------------------------------------------------------------------- submit
JOB = """#!/bin/bash
# GENERATED by tools/flow_canary/canary.py submit ({die} {item} @ {src}).  Runs under ot-run: kit generation from
# main's tools, canary lint, the die's kit flow, then the canary check (canary.json).
set -u
R={run}; K={kit}
echo "CANARY_START $(date '+%F %T %Z') host=$(hostname)"
{prep}
( cd {gen_cwd} && {genenv}{gen} ) > $R/gen.log 2>&1; G=$?
echo "CANARY_GEN rc=$G"
if [ $G != 0 ] || [ ! -d $K ]; then echo "CANARY_GEN FAIL (see $R/gen.log)"; tail -n 20 $R/gen.log
  python3 -I $R/canary.py check --run $R; exit 3; fi
{capture_placement_inputs}
python3 -I $R/canary.py lint --kit $K --top {top} --image {image} --out $R/lint.json
touch $R/GENERATED
"""


def git_head(src):
    r = sh(f"git -C {shlex.quote(str(src))} rev-parse HEAD")
    return r.stdout.strip()[:12] or "unknown"


def missing_input_snapshot(spec, src, *, before_checkout=False):
    template = spec.get("vars", {}).get("inputs", "")
    # Source-relative and templated inputs must be checked after checkout.
    if before_checkout and (not isinstance(template, str) or not Path(template).is_absolute() or "{" in template):
        return ""
    inp = fmt(template, src=str(src), run="", gen="", item=spec["item"], top=spec["top"])
    return inp if inp and not (Path(inp) / "MANIFEST.json").is_file() else ""


def placement_review():
    helper = HERE / "placement_review.py"
    if not helper.is_file():
        helper = HERE / "harness/placement_review.py"
    spec = importlib.util.spec_from_file_location("canary_placement_review", helper)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def pre_submit_review():
    spec = importlib.util.spec_from_file_location("canary_pre_submit_review", HERE / "pre_submit_review.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def reviewed_locality():
    spec = importlib.util.spec_from_file_location("canary_reviewed_locality", HERE / "reviewed_locality.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def launch_client(unit, cmd):
    return subprocess.run(["systemd-run", "--user", "--unit", unit, "--collect", "--property=Type=exec",
                           "--property=KillMode=process", "--", "bash", "-lc", cmd],
                          capture_output=True, text=True)


def cmd_submit(a):
    specs, _ = load_spec(a.spec)
    pre_review = pre_submit_review() if getattr(a, "require_plan_review", False) else None
    review = placement_review() if pre_review or getattr(a, "review_before_route", False) else None
    reviews = pre_review.ledger() if pre_review else ""
    deferred = []
    dies = a.die or list(specs)
    src = Path(a.src).resolve()
    # FLOW-SHARED-9 (COORD 10-27 19:36 (3)): canaries run from immutable commit snapshots only (the trigger's
    # flow-canary/sources/<sha>, A/B under flow-canary/ab/sources/<sha>); a lane worktree keeps moving under the run.
    if (not getattr(a, "dry", False) and "/flow-canary/sources/" not in str(src) + "/"
            and "/flow-canary/ab/sources/" not in str(src) + "/" and os.environ.get("OT_CANARY_ANY_SOURCE") != "1"):
        print(f"CANARY REFUSED: --src {src} is not a flow-canary/sources/<sha> commit snapshot (mutable worktree?)")
        return 2
    sha = git_head(src)
    locality = reviewed_locality() if pre_review and not a.dry else None
    runtime_sha = None
    hub_ready = False
    ready_workers = {}
    stamp = time.strftime("%m%d_%H%M%S") + f"_{time.time_ns() % 1000000:06d}"
    for n, die in enumerate(dies):
        PIN = f"--hosts {review.ADMISSION_HOSTS} --strict-host " if review else pin_for(n)
        c = specs[die]
        if review and not review.supported(c):
            if pre_review:
                deferred.append(die)
            print(f"CANARY {die} HELD: no supported place/review/route resume for this flow")
            continue
        # FLOW-CANARY-1121: a canary whose recorded input snapshot is gone (flow-canary/inputs/* was lost with epyc1/epyc4) is
        # skipped, not run: it could only fail on "CANARY_INPUTS missing" and would sit as a permanent FAIL reference.
        inp = "" if getattr(a, "dry", False) else missing_input_snapshot(c, src)
        if inp:
            print(f"CANARY {die} SKIPPED: input snapshot {inp} has no MANIFEST.json")
            continue
        if pre_review:
            refusal = pre_review.hold(c, src, sha, a.root, a.image, reviews, staged=True)
            if refusal:
                deferred.append(die)
                print(f"CANARY {die} HELD: {refusal}")
                continue
        worker = None
        if locality:
            if runtime_sha is None:
                runtime_sha = locality.source_head(src)
                hub_ready = locality.hub_runtime_ready(runtime_sha)
            if not hub_ready:
                deferred.append(die)
                print(f"CANARY {die} DEFERRED: runtime {runtime_sha[:12]} awaits hub acceptance")
                continue
            worker = locality.pick_ready_worker(c, runtime_sha, ready_workers)
            if worker is None:
                deferred.append(die)
                print(f"CANARY {die} DEFERRED: no approved worker admits runtime {runtime_sha[:12]}")
                continue
        run = Path(a.root) / f"{die}_{sha[:9]}_{stamp}"
        run.mkdir(parents=True, exist_ok=True)
        kv = dict(src=str(src), gen=str(run / "gen"), run=str(run), item=c["item"], top=c["top"], image=a.image,
                  mem=c["mem_gb"], cpus=c.get("threads", 8))
        kv.update({k: fmt(v, **kv) for k, v in c.get("vars", {}).items()})   # e.g. kv_core {inputs}
        kit = fmt(c["kit"], **kv)
        kv["kit"] = kit
        (run / "canary.py").write_text((HERE / "canary.py").read_text())
        checker_dir = run / "checker_tools" / "die_plan"
        checker_dir.mkdir(parents=True, exist_ok=True)
        # Pin to the submitted source, not the trigger's installed version.
        (checker_dir / "face_guard.py").write_bytes((src / "tools" / "die_plan" / "face_guard.py").read_bytes())
        rtl = HERE.parent / "die_plan" / "rtl_lint.py"
        if rtl.is_file():
            (run / "rtl_lint.py").write_text(rtl.read_text())
        (run / "baseline.py").write_text((HERE / "baseline.py").read_text())
        rfg = HERE.parent / "die_plan" / "reg_fanout_gate.py"
        if rfg.is_file():
            (run / "reg_fanout_gate.py").write_text(rfg.read_text())
        # --dry: the metadata goes to canary_meta.dry.json.  Every consumer (trigger live_dies / source unlock,
        # autopilot canary_gate, summary) globs */canary_meta.json, so a dry run must never look like a live,
        # verdict-less canary (FLOW-TAG 10-26: a dry submit into the real root held 3 dies for 12 h).
        meta_name = "canary_meta.dry.json" if getattr(a, "dry", False) else "canary_meta.json"
        meta = dict(spec=c, kit=kit, src=str(src), src_commit=sha, submitted=time.strftime("%F %T %Z"))
        if review:
            meta.update(review_before_route=True, submitted_at=time.time(), image=a.image,
                        ot_run_args=shlex.split(CRIT + PIN))
        if worker:
            meta.update(placement_host=worker, worker_runtime_sha=runtime_sha)
        (run / meta_name).write_text(json.dumps(meta, indent=1) + "\n")
        harness = run / "harness"
        input_script = [sys.executable, "-I", str(harness / "placement_inputs.py")]
        capture_inputs = shlex.join([*input_script, "capture", str(run)]) + " || true" if locality else ""
        genenv = "".join(f"{k}={shlex.quote(fmt(v, **kv))} " for k, v in c.get("gen_env", {}).items())
        job = JOB.format(die=die, item=c["item"], src=sha, run=run, kit=kit, top=c["top"], image=a.image,
                         prep="\n".join(fmt(c.get("prep", []), **kv)), gen_cwd=fmt(c.get("gen_cwd", "{src}"), **kv),
                         genenv=genenv, gen=fmt(c["gen"], **kv), capture_placement_inputs=capture_inputs)
        (run / "job.sh").write_text(job)
        # Generation may read git-pinned recipe files and input snapshots on the hub.
        # Once generated, the expensive physical run needs only its self-contained gen/
        # tree.  Stage that tree so admission can use the rest of the fleet instead of
        # queueing every canary beside the coordinator's source worktree.
        # CANARY-SPILL-1122 (COORD 21:0x/22:0x): a spilled gen job's copy-back can leave run/gen root-owned; the harness then failed to write
        # route_canary.sh / canary.py / runtime_source into it (Permission denied) and the route job ran 'No such file' (exit 127) on 3 dies.
        # Harness files live in run/harness (written by this user, staged with the route job), never inside gen/.
        runtime_src = harness / "runtime_source"
        runtime_kv = dict(kv, src=str(runtime_src))
        route = fmt(c["run"], **runtime_kv)
        prepare_runtime = ""
        if "{src}" in c["run"]:
            prepare_runtime = (f"mkdir -p {runtime_src}/tools {runtime_src}/physical/die_plan/qwen_kvsys/cores/harden; "
                               f"cp -a {src}/tools/die_plan {runtime_src}/tools/; "
                               f"cp -a {src}/physical/common_flow {runtime_src}/physical/; "
                               f"cp -a {src}/physical/die_plan/qwen_kvsys/cores/harden/eco "
                               f"{runtime_src}/physical/die_plan/qwen_kvsys/cores/harden/; "
                               # mk_eco.sh copies these sibling dependencies into the ECO kit.
                               f"cp -a {src}/physical/die_plan/qwen_kvsys/cores/harden/"
                               f"{{run_kit_kv.sh,corners.tcl,pin_audit_core.py}} "
                               f"{runtime_src}/physical/die_plan/qwen_kvsys/cores/harden/; ")
        route_script = "#!/bin/bash\nset -u\n" + route + '\necho "CANARY_FLOW_RC $?"\n'
        if c.get("flow") == "type":
            proof_cmd = ["python3", "-I", str(harness / "canary.py"), "prove-routed",
                         "--kit", kit, "--mem", str(kv["mem"]), "--jobs", str(kv["cpus"])]
            route_script += shlex.join(proof_cmd) + '\necho "CANARY_ROUTED_LEC_RC $?"\n'
            prepare_runtime += f"cp {run}/canary.py {harness}/canary.py; "
        if review:
            cmd_prefix = [sys.executable, "-I", str(harness / "placement_review.py")]
            runner = run / "gen/run_kit.sh"
            prepare = shlex.join(cmd_prefix + ["prepare-route", "--receipt", str(review.receipt_path(run)),
                "--approval", str(harness / "route_approval.json"), "--kit", kit, "--runner", str(runner)])
            route_script = route_script.replace("set -u\n", f"set -u\n{prepare} || exit $?\necho CANARY_ROUTE_STARTED\nexport OT_RESUME=0\n", 1)
            harness.mkdir(exist_ok=True)
            tools = harness / "review_tools"
            tools.mkdir(exist_ok=True)
            for path in review.REVIEW_FILES:
                source = HERE.parent / path
                (tools / source.name).write_bytes(source.read_bytes())
            gtools = harness / "geom_tools"
            gtools.mkdir(exist_ok=True)
            for path in review.GEOM_FILES:
                source = HERE.parent / path
                (gtools / source.name).write_bytes(source.read_bytes())
            (harness / "placement_review.py").write_bytes((HERE / "placement_review.py").read_bytes())
            (harness / "route_canary.sh").write_text(route_script)
            (harness / "canary.py").write_bytes((run / "canary.py").read_bytes())
            place = shlex.join(["bash", str(runner), kit, "place", str(kv["mem"]), str(kv["cpus"])])
            render = cmd_prefix + ["render", "--kit", kit, "--out", str(review.receipt_path(run).parent),
                "--tools", str(tools), "--die", die, "--item", c["item"], "--src-commit", sha,
                "--host", os.environ.get("OT_HUB_NAME", "intel2"), "--image", a.image]
            geom = shlex.join(cmd_prefix + ["geom", "--kit", kit, "--out", str(review.receipt_path(run).parent / "geom"),
                "--tools", str(gtools), "--die", die, "--item", c["item"], "--image", a.image, "--mem", str(kv["mem"])])
            reuse = ""
            if locality:
                (harness / "placement_inputs.py").write_bytes((HERE / "placement_inputs.py").read_bytes())
                render += ["--input-certificate", str(harness / "placement-inputs.json")]
                proposal = shlex.join([*input_script, "propose", str(run)])
                reuse = f"if {proposal}; then echo CANARY_PLACEMENT_REUSE_PROPOSED; exit 0; fi\n"
            before = shlex.join(cmd_prefix + ["before-place", "--kit", kit])
            (harness / "place.sh").write_text(f"#!/bin/bash\n{reuse}before=$({before}) || exit $?\n{place}\nrc=$?\necho CANARY_PLACE_RC $rc\n"
                                               f"[ \"$rc\" = 0 ] || exit \"$rc\"\n{shlex.join(render)} --before-place \"$before\" || exit $?\n"
                                               f"{geom} || echo CANARY_AUTO_GEOM_UNAVAILABLE\n")
            if not a.dry:
                (run / ".keep").write_text(review.keep_text(run))
        (run / "route.sh").write_text(route_script)
        # ot-run ISOLATION step 3 (enforced since 11-10): the generation job names the source snapshot and any input snapshot, so it
        # declares them with --stage (every die was REFUSED, exit 96, when the canary restarted 11-21).
        stage = f"--stage {src} --stage {run} " + (f"--stage {kv['inputs']} " if kv.get("inputs") else "")
        generate = f"{OT_RUN} {CRIT}{PIN}--mem {c['mem_gb']} --threads {kv['cpus']} --dir {run} {stage}-- bash {run}/job.sh"
        physical = (f"{OT_RUN} {CRIT}{PIN}--mem {c['mem_gb']} --threads {kv['cpus']} "
                    f"--dir {run}/gen --stage {run}/gen --stage {harness} -- bash ")
        # hub side, after the worker returned: RUN/geom is where the automated review reads auto_geom.json (production layout)
        publish = ("python3 -I " + shlex.quote(str(harness / "placement_review.py")) + " publish-geom --run " + shlex.quote(str(run))
                   + " || true") if review else ""
        if pre_review:
            # The hub keeps policy and receipts. The exact worker stages its source, generates,
            # places, and returns the retained checkpoint without a hub compute fallback.
            place_cmd = shlex.join([sys.executable, "-I", str(src / "tools/flow_canary/reviewed_locality.py"),
                                   "place", str(run)])
            launch = (f"{place_cmd}; "
                      f'rc=$?; {publish}; if [ "$rc" != 0 ] && grep -q "^CANARY_PLACE_RC [1-9]" {run}/otrun.log; then '
                      f'python3 -I {run}/canary.py check --run {run}; fi; exit "$rc"')
        elif review:
            launch = (f"{generate}; if [ -f {run}/GENERATED ]; then {physical}{harness}/place.sh; "
                      f'rc=$?; {publish}; if [ "$rc" != 0 ] && grep -q "^CANARY_PLACE_RC [1-9]" {run}/otrun.log; then '
                      f"python3 -I {run}/canary.py check --run {run}; fi; fi")
        else:
            launch = (f"{generate}; if [ -f {run}/GENERATED ]; then mkdir -p {harness}; {prepare_runtime}"
                      f"cp {run}/route.sh {harness}/route_canary.sh; {physical}{harness}/route_canary.sh; "
                      f"python3 -I {run}/canary.py check --run {run}; fi")
        cmd = f"( {launch} ) > {run}/otrun.log 2>&1"
        print(f"CANARY {die} {c['item']} src {sha}: {run}")
        if a.dry:
            print("  DRY", cmd)
            continue
        # nohup/new-session does not leave the trigger's systemd cgroup: oneshot exit kills those clients.
        # A separate user service owns each ot-run client until its job has finished.
        unit = "flow-canary-" + die.replace("_", "-") + "-" + sha[:9] + "-" + stamp.replace("_", "-")
        mp = run / "canary_meta.json"
        meta["client_unit"] = unit
        mp.write_text(json.dumps(meta, indent=1) + "\n")
        r = launch_client(unit, cmd)
        if r.returncode:
            meta["submission_error"] = r.stderr.strip()
            result = dict(schema="opentallas.flow_canary.v1", die=die, item=c["item"], src=sha,
                          run=str(run), kit=kit, verdict="FAIL", failing=["launch"],
                          stages={"launch": st(False, r.stderr.strip())}, generated=time.strftime("%Y-%m-%dT%H:%M:%S%z"))
            (run / "canary.json").write_text(json.dumps(result, indent=1) + "\n")
            mp.write_text(json.dumps(meta, indent=1) + "\n")
            print(f"CANARY {die} NOT RUN: transient client service failed: {r.stderr.strip()}")
            return r.returncode
        print(f"CANARY {die} client service {unit}")
    if getattr(a, "plan_review_status", None):
        Path(a.plan_review_status).write_text(json.dumps({"deferred": deferred}) + "\n")
    return 0


def cmd_resume(a):
    review = placement_review()
    run = Path(a.run).resolve()
    meta = jload(run / "canary_meta.json") or {}
    spec = meta.get("spec") or {}
    try:
        if not meta.get("review_before_route") or not review.supported(spec) or not meta.get("client_unit"):
            raise ValueError("not a staged type canary awaiting route review")
        if (run / "canary.json").exists():
            raise ValueError("canary already has a terminal result")
        active = subprocess.run(["systemctl", "--user", "is-active", "--quiet", meta["client_unit"]],
                                capture_output=True).returncode == 0
        if active:
            raise ValueError("placement client is still active")
        receipt = review.receipt_path(run)
        doc = review.read_receipt(run)
        kit = Path(meta["kit"])
        if (kit.parent != run / "gen" or doc["src_commit"] != meta["src_commit"]
                or (doc["die"], doc["item"]) != (spec["die"], spec["item"])):
            raise ValueError("placement receipt belongs to another canary")
        review.validate_placement(kit, receipt, doc)
        decision = review.latest_decision(doc, review.canonical_review_log())
        verdict = decision[0] if decision else None
        if verdict not in review.ACCEPT:
            hold = "WAIT-FORM" if verdict in review.REJECT else "WAIT-VISUAL"
            raise ValueError(f"{hold} for {doc['kit_location']} (current exact verdict: {verdict or 'none'})")
        for sibling in run.parent.glob("*/canary_meta.json"):
            other = jload(sibling) or {}
            if (other.get("review_before_route") and (other.get("spec") or {}).get("die") == spec["die"]
                    and other.get("submitted_at", 0) > meta["submitted_at"]
                    and other.get("client_unit") and not other.get("submission_error")):
                raise ValueError("a newer reference for this die has already been submitted")
        harness = run / "harness"
        request = harness / "route_approval.json"
        with request.open("x") as f:
            json.dump({"placement_sha256": review.digest(receipt), "verdict": verdict,
                       "review_line_sha256": decision[1], "requested_at": time.time()}, f)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"CANARY RESUME REFUSED [{exc}]")
        return 3

    # A durable claim prevents a second admission even if the local client drops
    # the transport. Only a systemd refusal before launch automatically clears it.
    gen, log = run / "gen", run / "route.otrun.log"
    route = shlex.join([str(Path.home() / ".local/bin/ot-run"), *meta.get("ot_run_args", ()),
        "--mem", str(spec["mem_gb"]), "--threads", str(spec.get("threads", 8)),
        "--max-wait", str(review.MAX_ROUTE_WAIT_S), "--dir", str(gen),
        "--stage", str(gen), "--stage", str(harness), "--", "bash", str(harness / "route_canary.sh")])
    if meta.get("placement_host"):
        locality = Path(meta["src"]) / "tools/flow_canary/reviewed_locality.py"
        route = shlex.join([sys.executable, "-I", str(locality), "route", str(run)])
    complete = shlex.join([sys.executable, "-I", str(run / "canary.py"), "finish-route", "--run", str(run)])
    qlog = shlex.quote(str(log))
    r = launch_client(meta["client_unit"] + "-route", f'{route} > {qlog} 2>&1; {complete} --rc "$?"')
    if r.returncode:
        request.unlink()
        print(f"CANARY RESUME NOT RUN [{r.stderr.strip()}]")
        return r.returncode
    print(f"CANARY RESUME {doc['kit_location']} via {meta['client_unit']}-route")
    return 0


def cmd_finish_route(a):
    review = placement_review()
    run = Path(a.run).resolve()
    log = (run / "route.otrun.log").read_text(errors="replace")
    with (run / "otrun.log").open("a") as f:
        f.write(log)
    if "CANARY_FLOW_RC " in log:
        return cmd_check(SimpleNamespace(run=str(run), root=None, out=None))
    if a.rc and review.definitely_not_started(log):
        (run / "harness/route_approval.json").unlink(missing_ok=True)
        print("CANARY ROUTE NOT STARTED: retained exact placement is available for a fresh reviewed request")
    return a.rc


def cmd_summary(a):
    best = {}
    for p in sorted(glob.glob(f"{a.root}/*/canary.json"), key=os.path.getmtime):
        r = jload(p)
        if r:
            best[r.get("die")] = (r, p)
    for die, (r, p) in sorted(best.items()):
        try:
            g = regression_verdict(Path(p).parent, a.root, seed=False)
        except Exception as e:
            g = dict(verdict="NO-BASELINE", why=f"{type(e).__name__}: {e}")
        print(f"{die:15s} {g['verdict']:13s} (absolute {r['verdict']}) {r.get('item')} src {r.get('src')}  {p}\n"
              f"{'':15s} {g['why'][:300]}")
    return 0


def cmd_list(a):
    specs, _ = load_spec(a.spec)
    for d, c in specs.items():
        print(f"{d:13s} {c['item']:40s} {c['flow']:10s} mem {c['mem_gb']} golden {(c.get('golden') or {}).get('verdict')}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--spec", default=str(SPEC))
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("submit")
    s.add_argument("--src", required=True)
    s.add_argument("--die", action="append")
    s.add_argument("--root", default="/srv/opentallas-scratch2/claude/flow-canary/runs")
    s.add_argument("--image", default=IMAGE)
    s.add_argument("--dry", action="store_true")
    s.add_argument("--review-before-route", action="store_true")
    s.add_argument("--require-plan-review", action="store_true")
    s.add_argument("--plan-review-status", help=argparse.SUPPRESS)
    resume = sub.add_parser("resume")
    resume.add_argument("--run", required=True)
    finish_route = sub.add_parser("finish-route")
    finish_route.add_argument("--run", required=True)
    finish_route.add_argument("--rc", required=True, type=int)
    l = sub.add_parser("lint")
    l.add_argument("--kit", required=True)
    l.add_argument("--top", required=True)
    l.add_argument("--image", default=IMAGE)
    l.add_argument("--out", required=True)
    p = sub.add_parser("prove-routed")
    p.add_argument("--kit", required=True)
    p.add_argument("--mem", type=int, required=True)
    p.add_argument("--jobs", type=int, required=True)
    c = sub.add_parser("check")
    c.add_argument("--run", required=True)
    c.add_argument("--out")
    c.add_argument("--root", help="canary runs root holding baselines/ (default: the run's parent)")
    m = sub.add_parser("summary")
    m.add_argument("--root", default="/srv/opentallas-scratch2/claude/flow-canary/runs")
    sub.add_parser("list")
    a = ap.parse_args(argv)
    return {"submit": cmd_submit, "resume": cmd_resume, "lint": cmd_lint, "check": cmd_check,
            "summary": cmd_summary, "list": cmd_list, "prove-routed": cmd_prove_routed, "finish-route": cmd_finish_route}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
