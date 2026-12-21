#!/usr/bin/env python3
"""dsdv_rebuild_kit.py -- rebuild an old-stack dsdv kit into a current kit: stack13 + exact pads (0.005 um) + narrow RTL defines.

  dsdv_rebuild_kit.py SRC_KIT OUT_KIT --plan PLAN.json [--type T] [--max-layer M9] [--narrow] [--keep-run]
  (views: [--keep-source-views] [--allow-view-design-change] [--accept-lib-change REASON] [--view-root DIR] [--no-ff-swap])
  (also: [--driver run_kit.sh] [--rt RT])  the flow driver run_kit.sh beside OUT_KIT is installed and must be stage-1 safe (step 5)
  dsdv_rebuild_kit.py check KIT [--keep-run]          the result checks only (exit 1 = fail; a kit still carrying stale state fails)

What it does (the steps S81-DSDV-REVIVE did by hand for iq_C, 12-10):
  1 copies SRC_KIT to OUT_KIT.  The run/ tree is NOT copied except the synthesis outputs (1_2_yosys.v / .sdc, 1_synth.sdc): every
    odb of the old kit sits on the old LEF and must not be resumed (the flow then restarts at 1_synth / floorplan, kit_wave decides)
  2 stack13.patch(OUT_KIT, plan taps of type T): config.mk STACK13 block, stack13.lef/.lyt/.lydrc/.rcx.rules, make_tracks / setRC / pdn.tcl
    die pad keepouts for the plan taps AND the kit's own clock/reset pins (exact pads: PAD_SAME_UM 0.005), m8_grant.json -> .pre_stack14
  3 --narrow: VERILOG_DEFINES gets -DOT_S81SL_XS4_NARROW -DOT_S81SL_XS4_RHOP=0 -DOT_S81SL_XS4_PHOP=0 when missing; a define change drops the
    synthesised netlist (1_2_yosys.*) so the flow re-synthesises
  3b strips run-time state the source carried (resume.json, .resume_from, .kit_resume_inputs.json, .kwrs_done.*, .ot-job-*.json, FAIL_*, armed lec_async.* flags, lec/,
    lec_run.log, the old manifest), one "DSDV_REBUILD STRIP" line each; check() refuses a kit that still has any of them
  1b macro views (COORD 12-18): every /work/macros/<file> the kit config lists is re-staged from the plan (gen_phys.type_macros + cores.resolve,
    gen_phys's staging names).  Manifest macro_views.files[]: source_sha256, resolved_sha256, resolved_path, changed.  Refused (exit 2, nothing
    written): a listed file the plan does not resolve, a resolved file missing / unreadable, a LEF whose SIZE / MACRO / pin-name set differs
    (--allow-view-design-change takes it; pins ADDED with USE POWER/GROUND and a supply name VDD*/VSS*/VCC*/GND*/VPWR*/VGND* are allowed and
    recorded), a pin whose USE or DIRECTION differs, an OBS summary (per-layer rect/polygon count + area) that differs, a GDS / .gds.json whose
    bytes differ (DSDV_REBUILD GDS-CHANGE; same flag), a master whose staged LEF gen_phys rewrites in place, a .lib whose bytes differ from the kit's current one (a timing change: --accept-lib-change REASON takes it, the reason
    and both shas go into macro_views.lib_changes; every such lib is printed, DSDV_REBUILD LIB-CHANGE).  macros/ files config.mk does not
    name are held to the same rules when the plan resolves them (macro_views.unlisted); unlisted *_tt/_typ/_ff/_ss.lib the plan does not resolve
    and plan GDS the kit lacks are WARN lines.  --keep-source-views cannot be combined with --accept-lib-change / --allow-view-design-change.  --keep-source-views keeps the old macros/
    and records mode keep_source_views.  Same SIZE + pin set = an allowed swap; the pin-rect deltas are logged.
  3c FF-lib daemon (COORD 12-18): --no-ff-swap writes OUT_KIT/.no-ff-swap (reason line: this rebuild + time).  Default off: a marker copied from
    the source is dropped, and "DSDV_REBUILD FF-SWAP RISK" prints that the funcdefects-ffexact daemon may replace an unstarted kit's *_ff.lib after
    the rebuild, with the daemon state on this host (active / inactive / unknown; never fails the rebuild).  Manifest ff_swap records both.
  4 writes OUT_KIT/dsdv_rebuild_manifest.json (source kit, plan sha, every file changed / added / removed vs SRC_KIT with sha256) and runs check()
  5 flow driver: <dir>/gen/run_kit.sh beside the kit.  --driver PATH, else one already beside OUT_KIT, else <rt>/tools/die_plan/run_kit.sh (--rt / env
    OT_TOOLSTALE_RT) is installed beside OUT_KIT.  A driver is stage-1 safe when it has the OT_S1 token or never runs hold_gate.tcl (spelling-independent); a sibling / --driver that is not is refused ("DSDV_REBUILD REFUSE driver", non-zero).  A pre-12-06 driver ran the post-CTS
    hold gate in a stage-1 push (OpenROAD STA segfault, FAIL_POSTCTS, exit 4) and re-armed lec_async (DSDV-PREFLOOR 12-16: c1x_C__t3, lepe_nh_mus_C__t1)
Not done here: 1_synth.odb on the new LEF is made by the flow (kit_wave / make do-1_synth), not by this script."""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stack13 as S13  # noqa: E402

NARROW_DEFINES = ["-DOT_S81SL_XS4_NARROW", "-DOT_S81SL_XS4_RHOP=0", "-DOT_S81SL_XS4_PHOP=0"]
KEEP_RUN = re.compile(r"^(run/results/[^/]+/[^/]+/[^/]+/(1_2_yosys\.v|1_2_yosys\.sdc|1_synth\.sdc|1_2_yosys_native_metadata\.json))$")
SKIP_TOP = {"__pycache__"}
# run-time state a source kit carries top-level; a copy keeps it and the flow then skips synthesis (stale resume.json), exits 11 (armed lec_async.*) or refuses
# (FAIL_*).  copy_kit strips it, check() refuses a kit that still has any (DSDV-PREFLOOR 12-16: t3 t4 t6 lepw_mus restarts)
STALE_TOP = re.compile(r"^(resume\.json|\.resume_from|\.kit_resume_inputs\.json|\.kwrs_done\..*|\.ot-job-.*\.json|FAIL_.*|STAGE1_ADVISORY\.log"
                       r"|lec_run\.log|lec_async\.(?!sh$)[^/]*)$")
OLD_MANIFEST = "dsdv_rebuild_manifest.json"          # the source kit's own: dropped on copy, the new one is written last (not stale in check)
STALE_DIRS = {"lec"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


DRIVER = "run_kit.sh"
S1_TOKEN = "OT_S1"
S1_MSG = "STAGE1-PROFILE stage 1"


def driver_reason(text):
    """-> None when the driver text is stage-1 safe, else the reason.  TEST THE CONTRACT, NOT A SNAPSHOT: the only failing shape is a driver
    that runs hold_gate.tcl and has no OT_S1 token anywhere (the pre-12-06 driver); any stage-1-aware driver carries OT_S1 in whatever
    escaping or message spelling, the same test stage1_resume.stage1_runner uses.  The STAGE1-PROFILE message is informational only."""
    if "hold_gate.tcl" in text and S1_TOKEN not in text:
        return "OT_S1 token (runs hold_gate.tcl with no stage-1 awareness)"
    return None


def driver_rec(p):
    p = Path(p)
    b = p.read_bytes()
    t = b.decode("utf-8", "replace")
    r = driver_reason(t)
    return dict(path=str(p), sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), stage1_ok=r is None, missing=r, stage1_message_seen=S1_MSG in t)


def refuse_driver(rec):
    print("DSDV_REBUILD REFUSE driver %s md5 %s: stale, missing %s" % (rec["path"], rec["md5"], rec["missing"]), file=sys.stderr)
    raise SystemExit(2)


def pick_driver(src, out, driver=None, rt=None):
    """-> (installed rec or None, source parent driver rec or None); refuses a bad --driver / sibling driver before anything is copied"""
    dst = out.parent / DRIVER
    new = None
    if driver:
        new = driver_rec(driver)
    elif dst.is_file():
        new = driver_rec(dst)
    else:
        rt = rt or os.environ.get("OT_TOOLSTALE_RT")
        c = Path(rt) / "tools/die_plan" / DRIVER if rt else None
        if c is not None and c.is_file():
            new = driver_rec(c)
            if not new["stage1_ok"]:
                new = None
    if new and not new["stage1_ok"]:
        refuse_driver(new)
    s = src.parent / DRIVER
    return new, (driver_rec(s) if s.is_file() else None)


def install_driver(new, out):
    dst = out.parent / DRIVER
    if new and Path(new["path"]).resolve() != dst.resolve():
        shutil.copy2(new["path"], dst)
    if new:
        dst.chmod(dst.stat().st_mode | 0o111)
        new.update(installed=str(dst))
        print("DSDV_REBUILD DRIVER installed %s md5 %s" % (dst, new["md5"]), file=sys.stderr)
    return new


def is_stale_top(rel):
    """rel = path relative to the kit: a top-level stale state file or the lec/ dir (and what is under it)"""
    return bool(rel.parts) and ((len(rel.parts) == 1 and STALE_TOP.match(rel.parts[0]) is not None) or rel.parts[0] in STALE_DIRS)


def copy_kit(src, out, keep_run=False, stripped=None, refresh_budget_geometry=False):
    src, out = Path(src), Path(out)
    if out.exists():
        raise SystemExit("dsdv_rebuild_kit: refusing an existing %s" % out)
    n = 0
    stripped = stripped if stripped is not None else []
    for p in sorted(src.rglob("*")):
        rel = p.relative_to(src)
        if rel.parts and rel.parts[0] in SKIP_TOP:
            continue
        if refresh_budget_geometry:
            from rebuild_budget import stale_receipt
            if stale_receipt(rel.parts[0]):
                if len(rel.parts) == 1:
                    stripped.append(str(rel))
                continue
        if is_stale_top(rel) or str(rel) == OLD_MANIFEST:
            if len(rel.parts) == 1 or rel.parts[0] not in STALE_DIRS:
                stripped.append(str(rel))
                print("DSDV_REBUILD STRIP stale state %s" % rel, file=sys.stderr)
            continue
        if rel.parts and rel.parts[0] == "run" and not keep_run and not (p.is_file() and KEEP_RUN.match(str(rel))):
            continue
        t = out / rel
        if p.is_dir():
            t.mkdir(parents=True, exist_ok=True)
        elif p.is_file():
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, t)
            n += 1
    return n


def set_narrow(kit):
    """-> (changed, defines): add the three narrow defines to config.mk's VERILOG_DEFINES line when missing"""
    cfg = Path(kit, "config.mk")
    text = cfg.read_text()
    m = re.search(r"(?m)^(export VERILOG_DEFINES\s*=)(.*)$", text)
    if not m:
        raise ValueError("dsdv_rebuild_kit: config.mk has no 'export VERILOG_DEFINES ='")
    have = m.group(2).split()
    add = [d for d in NARROW_DEFINES if d.split("=")[0] not in [h.split("=")[0] for h in have]]
    if not add:
        return False, have
    new = m.group(1) + m.group(2) + " " + " ".join(add)
    st = os.stat(cfg)
    cfg.write_text(text[:m.start()] + new + text[m.end():])
    os.utime(cfg, (st.st_atime, st.st_mtime))
    for p in Path(kit).glob("run/results/*/*/base/1_2_yosys.*"):      # the netlist was made with the old defines: re-synthesise
        p.unlink()
    return True, have + add


def stale_state(kit, keep_run=False):
    """-> sorted list of stale items still in the kit: top-level resume/kwrs/ot-job/FAIL/lec_async state, lec/, and (unless keep_run) any run/ file but the synthesis outputs"""
    kit = Path(kit)
    bad = [p.name for p in kit.iterdir() if is_stale_top(Path(p.name))]
    if not keep_run and (kit / "run").is_dir():
        bad += sorted(str(p.relative_to(kit)) for p in (kit / "run").rglob("*") if p.is_file() and not KEEP_RUN.match(str(p.relative_to(kit))))
    return sorted(bad)


def check(kit, keep_run=False):
    """-> (ok, dict): config.mk has a stack13 block; stack13.lef is there; every clock/reset pin of the kit has a pad hook within 5 nm; no stale state (stale_state)"""
    kit = Path(kit)
    r = {"kit": str(kit)}
    r["stale_state"] = stale_state(kit, keep_run)
    cfg = (kit / "config.mk").read_text() if (kit / "config.mk").is_file() else ""
    r["config_has_stack13_block"] = "# STACK13 BEGIN" in cfg and "TECH_LEF = /work/stack13.lef" in cfg
    r["stack13_lef"] = (kit / "stack13.lef").is_file()
    r["stack13_kit_json"] = (kit / "stack13_kit.json").is_file()
    r["pad_hooks"] = r["clock_pins"] = r["pins_without_hook"] = None
    if r["stack13_kit_json"]:
        rec = json.loads((kit / "stack13_kit.json").read_text())
        taps = [tuple(t) for t in rec.get("taps", [])]
        pins = S13.clock_pin_points(kit, None) + S13.reset_pin_points(kit, None)
        miss = [p for p in pins if not any(abs(p[0] - a) < S13.PAD_SAME_UM and abs(p[1] - b) < S13.PAD_SAME_UM for a, b in taps)]
        r.update(pad_hooks=len(taps), clock_pins=len(pins), pins_without_hook=len(miss), first_missing=miss[:5])
    d = kit.resolve().parent / DRIVER
    r["driver_stage1_ok"] = driver_rec(d)["stage1_ok"] if d.is_file() else None
    r["ok"] = bool(r["driver_stage1_ok"] is not False and not r["stale_state"] and r["config_has_stack13_block"] and r["stack13_lef"] and r["stack13_kit_json"] and r["clock_pins"] and r["pins_without_hook"] == 0
                   and r["pad_hooks"] >= r["clock_pins"])
    return r["ok"], r


def tree_shas(root):
    root = Path(root)
    return {str(p.relative_to(root)): sha(p) for p in sorted(root.rglob("*")) if p.is_file() and "__pycache__" not in p.parts}


# ---- step 1b: macro views from the plan (COORD 12-18) ----------------------------------------------------------------------------------
# S81-DSDV-PREFLOOR 12-18: the vl3s source kits (built 11-12) carry ot_s81sl_xrt1.lef 88d1ce73 (no 11-30 pin line-end fix); the plan names
# view_eol_views_1130 (c1f0a4ab).  copy_kit kept the source macros/ verbatim, so 43 rebuilt kits inherited the old view and one routed arm
# stalled in DRT on 5,379 Lef58EolKeepOut markers at those edge pins.  Every /work/macros/<file> the kit config lists is now re-staged from the
# plan through the kit generator's own resolver (gen_phys.type_macros + cores.resolve, its staging names: <lef>, <lef>.gds[.gz -> .gds],
# <lef>.gds.json, <lib> and its _tt/_typ/_ff siblings).
MACRO_TOK = re.compile(r"/work/macros/([^\s\\'\")]+)")
LIB_CORNER = re.compile(r"^(.*)_(tt|typ|ff|ss)(\.lib(?:\.gz)?)$")          # gen_phys macro staging: the per-corner sibling rule
CFG7_MASTER = "ot_s81_cfg7_seq_bfp"                                         # view_lef.repair_cfg7_clock_port + clock_pin_access NET1454 OBS


def refuse_views(lines):
    for ln in lines:
        print("DSDV_REBUILD REFUSE view %s" % ln, file=sys.stderr)
    raise SystemExit(2)


def kit_macro_files(kit):
    """-> sorted names of the macros/ files the kit config lists (/work/macros/<name>), plus <x>.gds.json beside a listed <x>.gds"""
    cfg = Path(kit, "config.mk")
    names = set(MACRO_TOK.findall(cfg.read_text())) if cfg.is_file() else set()
    names |= {n[:-4] + ".gds.json" for n in names if n.endswith(".gds") and Path(kit, "macros", n[:-4] + ".gds.json").is_file()}
    return sorted(names)


def load_plan(plan):
    import schema
    return schema.Plan(schema.load(plan), Path(plan))


def plan_view_files(P, tn, root=None):
    """-> ({kit file name: dict(master, kind, path, gz)}, base) for type tn, resolved exactly as the kit generator stages them.  Two plan
    sources for one kit file name with different bytes are refused (one staged file per name)."""
    import gen_phys as G
    base = Path(root).absolute() if root else G.view_root()
    out, clash = {}, []

    def add(name, master, kind, path, gz=False):
        row = dict(master=master, kind=kind, path=path, gz=gz)
        old = out.setdefault(name, row)
        if old is not row and Path(old["path"]) != Path(path) and not (old["path"].is_file() and path.is_file() and sha(old["path"]) == sha(path)):
            clash.append("%s: the plan resolves it to both %s and %s" % (name, old["path"], path))
    for _inst, mod, lef, lib, *_r in G.type_macros(P, tn, base):
        if lef:
            f = G._CR.resolve(lef, base)
            add(f.name, mod, "lef", f)
            if f.with_suffix(".gds").is_file():
                add(f.with_suffix(".gds").name, mod, "gds", f.with_suffix(".gds"))
            elif f.with_suffix(".gds.gz").is_file():
                add(f.with_suffix(".gds").name, mod, "gds", f.with_suffix(".gds.gz"), gz=True)
            if f.with_suffix(".gds.json").is_file():
                add(f.with_suffix(".gds.json").name, mod, "gds.json", f.with_suffix(".gds.json"))
        if lib:
            f = G._CR.resolve(lib, base)
            add(f.name, mod, "lib", f)
            m = LIB_CORNER.match(f.name)
            for corner in ("tt", "typ", "ff") if m else ():
                s = f.with_name("%s_%s%s" % (m[1], corner, m[3]))
                if s.is_file() and s != f:
                    add(s.name, mod, "lib", s)
    if clash:
        refuse_views(clash)
    return out, base


def transformed_masters(P, tn):
    """{master: reason} whose staged LEF gen_phys rewrites in place after copying the plan view (a raw plan view would drop that rewrite)"""
    t = P.types[tn]
    r = {}
    for c in (t.get("hard_cores") or []) + (t.get("contents") or []):
        if c.get("clock_entry_access"):
            r[c.get("physical_master") or c.get("module")] = "hard_cores[].clock_entry_access"
    if t.get("core_cut_keepout"):
        for c in t.get("hard_cores") or []:
            r.setdefault(c.get("physical_master") or c.get("module"), "core_cut_keepout")
    for m in (t.get("clock_pin_reconcile") or {}):
        r.setdefault(m, "clock_pin_reconcile")
    r.setdefault(CFG7_MASTER, "cfg7 clock port repair / NET1454 OBS")
    return r


def stream_sha(path, gz=False):
    import gzip
    h = hashlib.sha256()
    with (gzip.open if gz else open)(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def lef_shape(text):
    """-> (macro, size, {pin: rect set or None}) of the first MACRO in a LEF (rects None when view_sources.parse_lef cannot read it)"""
    import view_sources as VS
    m = re.search(r"(?m)^\s*MACRO\s+(\S+)", text)
    if not m:
        return None, None, {}
    master = m.group(1)
    p = VS.parse_lef(text, master)
    if p is not None:
        return master, tuple(p[0]), {k: frozenset(v) for k, v in p[2].items()}
    body = text[m.end():]
    s = re.search(r"(?m)^\s*SIZE\s+(\S+)\s+BY\s+(\S+)", body)
    return master, (float(s.group(1)), float(s.group(2))) if s else None, {k: None for k in re.findall(r"(?m)^\s*PIN\s+(\S+)", body)}


POWER_USES = {"POWER", "GROUND"}
# a power-only pin addition (COORD 12-18 ruling 1, review 12-18): USE POWER / GROUND AND a supply name; a signal-like name with a power USE is not one
SUPPLY_NAME = re.compile(r"^(VDD|VSS|VCC|GND|VPWR|VGND)\w*$", re.I)


def lef_pin_attrs(text):
    """-> {pin: (USE, DIRECTION)} of every PIN block of a LEF (USE defaults to SIGNAL, as in LEF; a missing DIRECTION stays None)"""
    out = {}
    for m in re.finditer(r"(?ms)^\s*PIN\s+(\S+)\s*$(.*?)^\s*END\s+\1\s*$", text):
        u = re.search(r"(?m)^\s*USE\s+(\w+)", m.group(2))
        d = re.search(r"(?m)^\s*DIRECTION\s+(\w+)", m.group(2))
        out[m.group(1)] = ((u.group(1).upper() if u else "SIGNAL"), (d.group(1).upper() if d else None))
    return out


def lef_pin_uses(text):
    """-> {pin: USE} of every PIN block of a LEF"""
    return {k: v[0] for k, v in lef_pin_attrs(text).items()}


def lef_obs_summary(text):
    """-> dict(layers={layer: [rects, polygons, area um2]}, sha) of the OBS blocks of the first MACRO: a per-layer count + total area summary,
    hashed, so an OBS change is seen even where view_sources.parse_lef gives up (POLYGON / ITERATE)"""
    toks = re.sub(r"#[^\n]*", "", text).replace(";", " ; ").split()
    lay, layer, i, n = {}, None, 0, len(toks)
    while i < n:
        if toks[i] != "OBS":
            i += 1
            continue
        i += 1
        while i < n and toks[i] != "END":
            t = toks[i]
            j = i + 1
            while j < n and toks[j] != ";":
                j += 1
            args = [a for a in toks[i + 1:j]]
            if t == "LAYER" and args:
                layer = args[0]
            elif t in ("RECT", "POLYGON"):
                if args and args[0] == "MASK":
                    args = args[2:]
                try:
                    v = [float(a) for a in args]
                except ValueError:
                    v = []
                row = lay.setdefault(layer, [0, 0, 0.0])
                if t == "RECT" and len(v) == 4:
                    row[0] += 1
                    row[2] += abs((v[2] - v[0]) * (v[3] - v[1]))
                elif t == "POLYGON" and len(v) >= 6:
                    xs, ys = v[0::2], v[1::2]
                    row[1] += 1
                    row[2] += abs(sum(xs[k] * ys[k - 1] - xs[k - 1] * ys[k] for k in range(len(xs)))) / 2.0
            i = j + 1
        i += 1
    layers = {str(k): [r[0], r[1], round(r[2], 6)] for k, r in sorted(lay.items(), key=lambda kv: str(kv[0]))}
    return dict(layers=layers, sha=hashlib.sha256(json.dumps(layers, sort_keys=True).encode()).hexdigest())


def lef_compare(old_text, new_text):
    """-> dict(design_change, reasons, power_pins_added, pin_attr_changes, obs, pins_rects_changed, sample).  A design change: SIZE, MACRO name,
    pin-name set, a pin's USE or DIRECTION, or the OBS summary (per-layer rect / polygon count + area) differ.  Pins ADDED with USE POWER /
    GROUND and a supply name (SUPPLY_NAME) are a power-only addition: allowed and recorded (COORD 12-18 ruling 1)."""
    om, osz, op = lef_shape(old_text)
    nm, nsz, np_ = lef_shape(new_text)
    oat, nat = lef_pin_attrs(old_text), lef_pin_attrs(new_text)
    why = []
    if om != nm:
        why.append("MACRO %s -> %s" % (om, nm))
    if osz != nsz:
        why.append("SIZE %s -> %s" % (osz, nsz))
    gone, new = sorted(set(op) - set(np_)), sorted(set(np_) - set(op))
    power_new = [k for k in new if nat.get(k, ("SIGNAL", None))[0] in POWER_USES and SUPPLY_NAME.match(k)]
    sig_new = [k for k in new if k not in power_new]
    if gone or sig_new:
        why.append("pin set: %d removed %s, %d added %s" % (len(gone), gone[:5], len(sig_new), sig_new[:5]))
    both = sorted(set(op) & set(np_))
    attr = [dict(pin=k, use=[oat.get(k, (None, None))[0], nat.get(k, (None, None))[0]], direction=[oat.get(k, (None, None))[1], nat.get(k, (None, None))[1]])
            for k in both if oat.get(k) != nat.get(k)]
    if attr:
        why.append("pin USE/DIRECTION: %d pins changed %s" % (len(attr), [a["pin"] for a in attr[:5]]))
    oo, no = lef_obs_summary(old_text), lef_obs_summary(new_text)
    obs = dict(source=oo, plan=no, changed=oo["sha"] != no["sha"])
    if obs["changed"]:
        why.append("OBS summary %s -> %s (layers %s)" % (oo["sha"][:12], no["sha"][:12],
                                                         sorted(k for k in set(oo["layers"]) | set(no["layers"]) if oo["layers"].get(k) != no["layers"].get(k))[:6]))
    moved = [k for k in both if op[k] is not None and np_[k] is not None and op[k] != np_[k]]
    return dict(design_change=bool(why), reasons=why, power_pins_added=power_new, pin_attr_changes=attr[:50], pin_attr_changed=len(attr), obs=obs,
                pins=len(np_), pins_rects_changed=len(moved), rects_known=all(op[k] is not None and np_[k] is not None for k in both),
                sample=[dict(pin=k, rects_source=len(op[k]), rects_plan=len(np_[k])) for k in moved[:10]])


def plan_tree_root(plan):
    """the tree the plan file lives in: the nearest ancestor D of the plan with the plan under D/physical/die_plan, i.e. the plan's own view
    source (S81-OVFSTOP-10 12-19: plan-relative views such as physical/die_plan/s81/view_eol_views_1130/... are not in rt, which carries only
    physical/common_flow, so the old default -- gen_phys.view_root(), the tool checkout -- refused or fell back to stale kit copies).  None when
    $OT_REPO_ROOT is set (that explicit override still wins through gen_phys.view_root) or the plan is not inside such a tree."""
    if os.environ.get("OT_REPO_ROOT"):
        return None
    p = Path(plan).resolve()
    for d in p.parents:
        dp = d / "physical" / "die_plan"
        if dp.is_dir() and dp in p.parents:
            return d
    return None


def view_source(path, base):
    """where a resolved plan view was read from (PR-REVIEW-333 F1, PR-REVIEW-335 F1): 'view-root working tree' when the file's REAL path
    (symlinks resolved) sits under the view root's real path; 'git HEAD of the view root (cores._git_view cache)' when cores.resolve fell
    back to the checkout's git object store because the working tree does not carry it (a sparse or pruned tree: the bytes are HEAD's, not
    the working copy's); else 'outside the view root' (an absolute plan path into another tree, or a symlink in the tree pointing out of
    it -- review 335 reproduced a symlink out of the tree being labelled 'working tree' by the old lexical comparison)."""
    p = Path(os.path.realpath(path))
    b = Path(os.path.realpath(base))
    cache = Path(os.path.realpath(os.environ.get("OT_VIEW_CACHE") or Path.home() / ".cache/opentallas/views"))
    if cache == p or cache in p.parents:
        return "git HEAD of the view root (cores._git_view cache)"
    if b == p or b in p.parents:
        return "view-root working tree"
    return "outside the view root"


def git_head(base):
    """`git rev-parse HEAD` of the checkout holding base (the commit a git-HEAD view's bytes came from), or None"""
    import subprocess
    r = subprocess.run(["git", "-C", str(base), "rev-parse", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None


def resolve_views(src, plan, tn, root=None, keep_source_views=False, allow_view_change=False, accept_lib_change=None,
                  allow_git_head_views=None):
    """-> views record for the manifest; refuses (exit 2, nothing written) when a kit-listed macro file is not resolved by the plan, its resolved
    file is missing / unreadable, its LEF is a design change (SIZE / MACRO / signal pin-name set) without allow_view_change, gen_phys rewrites
    the master's staged LEF in place, or a .lib differs from the kit's current one without accept_lib_change (a TIMING change, COORD 12-18
    ruling 2; the reason is required).  keep_source_views: the source kit's macros/ are kept as they are and the record says so.
    Every comparison is against the bytes actually in the source kit now: the funcdefects-ffexact daemon (FUNC-DEFECTS/ffre/watch.py on
    epyc8/epyc9) swaps _ff.lib files of unsigned kits by content, so a kit's current _ff.lib may be the daemon's, not the generator's."""
    src = Path(src)
    if keep_source_views and (allow_view_change or accept_lib_change is not None or allow_git_head_views is not None):
        # review 12-18: with --keep-source-views nothing is re-staged, so an accept / allow flag would be recorded as if it had been applied
        # (review 339: --allow-git-head-views was silently ignored with it; it is refused the same way now)
        refuse_views(["--keep-source-views re-stages nothing; it cannot be combined with --accept-lib-change / --allow-view-design-change / "
                      "--allow-git-head-views"])
    if allow_git_head_views is not None and not str(allow_git_head_views).strip():
        refuse_views(["--allow-git-head-views needs a non-empty reason"])
    if accept_lib_change is not None and not str(accept_lib_change).strip():
        refuse_views(["--accept-lib-change needs a non-empty reason"])
    names = kit_macro_files(src)
    rec = dict(mode="keep_source_views" if keep_source_views else "plan", allow_view_design_change=allow_view_change,
               accept_lib_change=accept_lib_change, lib_changes=[], gds_changes=[], unlisted=[], unresolved_unlisted=[], plan_only_gds=[], files=[])
    if keep_source_views:
        rec["files"] = [dict(name=n, source_sha256=sha(src / "macros" / n) if (src / "macros" / n).is_file() else None, changed=False) for n in names]
        print("DSDV_REBUILD VIEWS kept from the source kit (--keep-source-views): %d macro files NOT re-staged from the plan" % len(names), file=sys.stderr)
        return rec
    kit_files = sorted(p.name for p in (src / "macros").iterdir() if p.is_file()) if (src / "macros").is_dir() else []
    if not names and not kit_files:
        return rec
    try:
        P = load_plan(plan)
        root_from = "--view-root" if root else None
        if root is None:
            root = plan_tree_root(plan)
            root_from = "plan tree" if root is not None else "gen_phys.view_root ($OT_REPO_ROOT or the tool checkout)"
        pv, base = plan_view_files(P, tn, root)
        xform = transformed_masters(P, tn)
    except SystemExit:
        raise
    except Exception as e:                         # the generator's own refusals (STALE-CORE-VIEW, a lef without origin_um, ...)
        refuse_views(["plan %s type %s: macro views not resolved (%s: %s)" % (plan, tn, type(e).__name__, e)])
    rec["view_root"] = str(base)
    rec["view_root_from"] = root_from
    rec["allow_git_head_views"] = allow_git_head_views
    bad = []
    # review 12-18 item 4: macros/ files the config does not name are checked too when the plan resolves them (a stale _ff.lib the config never
    # lists is listed and re-staged under the same rules); unlisted timing libs the plan does not resolve are reported (WARN), never silently kept
    listed = set(names)
    rec["unlisted"] = [n for n in kit_files if n not in listed and n in pv]
    rec["unresolved_unlisted"] = [n for n in kit_files if n not in listed and n not in pv and LIB_CORNER.match(n)]
    for n in rec["unresolved_unlisted"]:
        print("DSDV_REBUILD WARN %s: in the source kit's macros/, not named by config.mk, not resolved by plan type %s: kept as is" % (n, tn), file=sys.stderr)
    rec["plan_only_gds"] = sorted(n for n, v in pv.items() if v["kind"] in ("gds", "gds.json") and n not in listed and n not in kit_files)
    for n in rec["plan_only_gds"]:
        print("DSDV_REBUILD WARN %s: the plan view ships it, the source kit has none and its config does not list it: not staged" % n, file=sys.stderr)
    for n in sorted(listed | set(rec["unlisted"])):
        sf = src / "macros" / n
        row = dict(name=n, source_sha256=sha(sf) if sf.is_file() else None, listed=n in listed)
        v = pv.get(n)
        if v is None:
            bad.append("%s: listed by the kit config, not resolved by plan type %s (masters %s)" % (n, tn, sorted({x["master"] for x in pv.values()})))
            continue
        row.update(master=v["master"], kind=v["kind"], resolved_path=str(v["path"]), resolved_from=view_source(v["path"], base))
        if row["resolved_from"].startswith("git HEAD"):
            row["git_head"] = git_head(base)
            # PR-REVIEW-335 F3: under the IMPLICIT plan-tree root a view the working copy lacks must not be taken silently from the
            # checkout's HEAD (bytes the working tree does not show); an explicit --view-root keeps the recorded fallback
            if root_from == "plan tree" and not (allow_git_head_views and str(allow_git_head_views).strip()):
                bad.append("%s: plan view %s is not in the plan tree's working copy %s; it would be read from git HEAD %s -- "
                           "--allow-git-head-views REASON to take it" % (n, v["path"], base, row["git_head"]))
                continue
        if row["resolved_from"] != "view-root working tree":
            print("DSDV_REBUILD VIEW-SOURCE %s: resolved from %s%s (%s), not from the view root's working tree %s" % (
                n, row["resolved_from"], " at commit %s" % row["git_head"] if row.get("git_head") else "", v["path"], base), file=sys.stderr)
        try:
            row["resolved_sha256"] = stream_sha(v["path"], v["gz"])
        except OSError as e:
            bad.append("%s: plan view %s missing or unreadable (%s)" % (n, v["path"], e))
            continue
        row["changed"] = row["resolved_sha256"] != row["source_sha256"]
        if row["changed"] and v["kind"] == "lib":
            lc = dict(name=n, kit_current_sha256=row["source_sha256"], resolved_sha256=row["resolved_sha256"], resolved_path=str(v["path"]),
                      accepted=accept_lib_change is not None, reason=accept_lib_change)
            row["lib_change"] = lc
            rec["lib_changes"].append(lc)
            print("DSDV_REBUILD LIB-CHANGE %s %s kit %s -> plan %s (%s)" % ("re-stage" if lc["accepted"] else "WOULD re-stage", n,
                  lc["kit_current_sha256"] or "absent", lc["resolved_sha256"], lc["resolved_path"]), file=sys.stderr)
            if not lc["accepted"]:
                bad.append("%s: plan lib %s differs from the kit's current lib (kit %s, plan %s): a timing change; --accept-lib-change REASON to take it"
                           % (n, v["path"], (row["source_sha256"] or "absent")[:12], row["resolved_sha256"][:12]))
                continue
        if row["changed"] and v["kind"] in ("gds", "gds.json"):
            # review 12-18 item 3: a changed core GDS changes the merged-layout DRC input; refused like any design change
            gc = dict(name=n, kit_current_sha256=row["source_sha256"], resolved_sha256=row["resolved_sha256"], resolved_path=str(v["path"]),
                      allowed=bool(allow_view_change))
            row["gds_change"] = gc
            rec["gds_changes"].append(gc)
            print("DSDV_REBUILD GDS-CHANGE %s %s kit %s -> plan %s (%s)" % ("re-stage" if allow_view_change else "WOULD re-stage", n,
                  gc["kit_current_sha256"] or "absent", gc["resolved_sha256"], gc["resolved_path"]), file=sys.stderr)
            if not allow_view_change:
                bad.append("%s: plan GDS %s differs from the kit's (kit %s, plan %s); --allow-view-design-change to take it"
                           % (n, v["path"], (row["source_sha256"] or "absent")[:12], row["resolved_sha256"][:12]))
                continue
        if row["changed"] and v["kind"] == "lef":
            if v["master"] in xform:
                bad.append("%s: gen_phys rewrites the staged LEF of %s in place (%s); the raw plan view would drop that: regenerate the kit or "
                           "--keep-source-views" % (n, v["master"], xform[v["master"]]))
                continue
            if row["source_sha256"] is not None:
                c = lef_compare(sf.read_text(errors="replace"), Path(v["path"]).read_text(errors="replace"))
                row["lef_compare"] = c
                if c["power_pins_added"]:
                    print("DSDV_REBUILD VIEW %s power pins added (allowed): %s" % (n, c["power_pins_added"]), file=sys.stderr)
                if c["design_change"] and not allow_view_change:
                    bad.append("%s: plan view %s is a design change vs the source kit (%s); --allow-view-design-change to take it"
                               % (n, v["path"], "; ".join(c["reasons"])))
                    continue
        rec["files"].append(row)
    if bad:
        refuse_views(bad)
    return rec


def apply_views(out, rec):
    """write every changed plan view into OUT/macros (gz views decompressed, as gen_phys stages them); one DSDV_REBUILD VIEW line each"""
    import gzip
    for row in rec["files"]:
        if not row.get("changed") or rec["mode"] != "plan":
            continue
        dst = Path(out) / "macros" / row["name"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        tmp = dst.with_name(dst.name + ".dsdv_tmp")
        with (gzip.open if row["resolved_path"].endswith(".gz") else open)(row["resolved_path"], "rb") as fi, open(tmp, "wb") as fo:
            shutil.copyfileobj(fi, fo)
        if sha(tmp) != row["resolved_sha256"]:
            tmp.unlink()
            refuse_views(["%s: %s changed while staging" % (row["name"], row["resolved_path"])])
        os.replace(tmp, dst)
        c = row.get("lef_compare") or {}
        print("DSDV_REBUILD VIEW %s %s -> %s (%s)%s" % (row["name"], (row["source_sha256"] or "absent")[:12], row["resolved_sha256"][:12], row["resolved_path"],
              "; %d of %d pins differ in rects%s" % (c["pins_rects_changed"], c["pins"], "" if c["rects_known"] else " (some pins unparsed)") if c else ""),
              file=sys.stderr)
    return rec


# ---- FF-lib daemon (COORD 12-18): funcdefects-ffexact (FUNC-DEFECTS/ffre/watch.py, user service on epyc8/epyc9) swaps superseded _ff.lib files by
# content in every kit under */gen/* without a signoff.json, unless the kit has started (a file under run/results/*/*/base/ or run/logs/*/*/base/)
# or an opt-out marker .no-ff-swap sits in the kit dir or one or two levels above it.  The swap is a deliberate fix: the rebuild never opts out on its
# own; --no-ff-swap writes the marker, otherwise the risk and the probed daemon state are printed and recorded.
FF_OPTOUT = ".no-ff-swap"
FF_SERVICE = "funcdefects-ffexact.service"
FF_WATCH = "FUNC-DEFECTS/ffre/watch.py"


def _ff_systemctl():
    """-> 'active' / 'inactive' / None (cannot tell) from systemctl --user is-active"""
    import subprocess
    try:
        r = subprocess.run(["systemctl", "--user", "is-active", FF_SERVICE], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    s = r.stdout.strip()
    return "active" if s == "active" else ("inactive" if s in ("inactive", "failed", "dead") else None)


def _ff_process():
    """-> True / False / None (cannot tell): a process whose command line names FF_WATCH (read from /proc, never this probe itself)"""
    try:
        pids = [p for p in os.listdir("/proc") if p.isdigit()]
    except OSError:
        return None
    me = str(os.getpid())
    for p in pids:
        if p == me:
            continue
        try:
            with open("/proc/%s/cmdline" % p, "rb") as f:
                if FF_WATCH.encode() in f.read():
                    return True
        except OSError:
            continue
    return False


def ff_daemon_state():
    """-> dict(state=active|inactive|unknown, systemctl, process).  active when either probe sees it; inactive only when the process scan ran and
    found none and systemctl does not say active; otherwise unknown.  Never raises."""
    try:
        sc, pr = _ff_systemctl(), _ff_process()
    except Exception:                               # noqa: BLE001 - a probe never fails the rebuild
        sc, pr = None, None
    st = "active" if (sc == "active" or pr is True) else ("inactive" if pr is False else "unknown")
    return dict(state=st, systemctl=sc or "unknown", process={True: "running", False: "none", None: "unknown"}[pr])


def ff_swap(out, no_ff_swap, src):
    """--no-ff-swap: write OUT_KIT/.no-ff-swap with a reason line.  Off: a marker copied from the source kit is dropped (an inherited silent opt-out),
    the daemon-swap risk is printed with the probed daemon state, and markers above the kit (which the daemon also honours) are reported."""
    out = Path(out)
    mk = out / FF_OPTOUT
    rec = dict(no_ff_swap=bool(no_ff_swap), marker=None, inherited_marker_dropped=False)
    if no_ff_swap:
        import datetime
        mk.write_text("DSDV_REBUILD --no-ff-swap: dsdv_rebuild_kit rebuild of %s from %s at %s keeps its staged _ff.lib bytes (funcdefects-ffexact opt-out)\n"
                      % (out, src, datetime.datetime.now().astimezone().isoformat(timespec="seconds")))
        rec["marker"] = str(mk)
        print("DSDV_REBUILD FF-SWAP opt-out marker written %s (--no-ff-swap)" % mk, file=sys.stderr)
    elif mk.exists():
        mk.unlink()
        rec["inherited_marker_dropped"] = True
        print("DSDV_REBUILD FF-SWAP dropped %s copied from the source kit (no --no-ff-swap)" % mk, file=sys.stderr)
    rec["markers_effective"] = [str(d / FF_OPTOUT) for d in (out, out.parent, out.parent.parent) if os.path.lexists(d / FF_OPTOUT)]
    rec["started"] = bool(list(out.glob("run/results/*/*/base/*")) + list(out.glob("run/logs/*/*/base/*")))
    rec["daemon"] = ff_daemon_state()
    if not no_ff_swap:
        print("DSDV_REBUILD FF-SWAP RISK: an unstarted kit's *_ff.lib may be replaced by the funcdefects-ffexact daemon (%s) after this rebuild, so the "
              "manifest's FF shas may stop matching the bytes; daemon on this host: %s (systemctl %s, process %s); kit started (daemon skips): %s; "
              "opt-out markers in effect: %s; --no-ff-swap opts out" % (FF_WATCH, rec["daemon"]["state"], rec["daemon"]["systemctl"],
                                                                        rec["daemon"]["process"], rec["started"], rec["markers_effective"] or "none"),
              file=sys.stderr)
    return rec


def rebuild(src, out, plan, tn=None, max_layer="M9", narrow=False, keep_run=False, driver=None, rt=None, keep_source_views=False,
            allow_view_change=False, view_root=None, accept_lib_change=None, no_ff_swap=False, allow_git_head_views=None, refresh_budget_geometry=False):
    src, out = Path(src).resolve(), Path(out).resolve()
    new, srcdrv = pick_driver(src, out, driver, rt)
    tn = tn or src.name
    if out.exists():
        raise SystemExit("dsdv_rebuild_kit: refusing an existing %s" % out)
    if refresh_budget_geometry and keep_run:
        raise ValueError("geometry refresh requires a fresh physical run")
    views = resolve_views(src, plan, tn, view_root, keep_source_views, allow_view_change, accept_lib_change, allow_git_head_views)
    before = tree_shas(src)
    stripped = []
    ncopied = copy_kit(src, out, keep_run, stripped, refresh_budget_geometry)
    apply_views(out, views)
    if new:
        install_driver(new, out)
    if srcdrv and not srcdrv["stage1_ok"] and new:
        print("DSDV_REBUILD DRIVER stale source %s (%s)" % (srcdrv["md5"], srcdrv["missing"]), file=sys.stderr)
    taps = S13.plan_taps(plan, tn)
    rec = S13.patch(out, taps, max_layer)
    narrow_changed, defines = (set_narrow(out) if narrow else (False, None))
    ffs = ff_swap(out, no_ff_swap, src)
    if refresh_budget_geometry:
        from rebuild_budget import refresh
        budget = refresh(out, plan, tn)
    after = tree_shas(out)
    changed = sorted(k for k in after if k in before and after[k] != before[k])
    added = sorted(k for k in after if k not in before)
    removed = sorted(k for k in before if k not in after and not k.startswith("run/") and k not in stripped)
    ok, chk = check(out, keep_run)
    man = dict(schema="dsdv_rebuild_kit.v1", source_kit=str(src), out_kit=str(out), type=tn, plan=str(plan), plan_sha256=sha(plan),
               max_routing_layer=max_layer, copied_files=ncopied, plan_taps=len(taps), stack13=dict(clock_taps=rec["clock_taps"], reset_pin_pads=rec["reset_pin_pads"]),
               narrow_requested=narrow, narrow_defines_added=narrow_changed, verilog_defines=defines,
               driver=dict(installed=new, source=srcdrv), macro_views=views, ff_swap=ffs, stripped_stale=stripped, changed=changed, added=added, removed_outside_run=removed, run_tree="kept" if keep_run else "synthesis outputs only", check=chk)
    if refresh_budget_geometry:
        man["budget_geometry"] = budget
    (out / "dsdv_rebuild_manifest.json").write_text(json.dumps(man, indent=1) + "\n")
    return ok, man


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if a and a[0] == "check":
        ok, r = check(a[1], "--keep-run" in a[2:])
        print("DSDV_REBUILD_CHECK %s %s" % ("PASS" if ok else "FAIL", json.dumps(r)))
        return 0 if ok else 1
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--type")
    ap.add_argument("--max-layer", default="M9")
    ap.add_argument("--narrow", action="store_true")
    ap.add_argument("--keep-run", action="store_true")
    ap.add_argument("--driver")
    ap.add_argument("--rt")
    ap.add_argument("--refresh-budget-geometry", action="store_true",
                    help="refresh explicit clock tap and outline geometry from the staged plan and check physical pins. "
                         "Sender-min constraints must match. Requires fresh parent qualification.")
    ap.add_argument("--keep-source-views", action="store_true", help="keep the source kit's macros/ (reproduce an old arm); recorded in the manifest")
    ap.add_argument("--allow-view-design-change", action="store_true", help="take a plan view whose SIZE / MACRO / pin-name set differs from the source kit's")
    ap.add_argument("--accept-lib-change", metavar="REASON", help="take plan .lib files that differ from the kit's current ones (a timing change); "
                    "the reason and both sha256s per lib go into the manifest")
    ap.add_argument("--no-ff-swap", action="store_true", help="write OUT_KIT/.no-ff-swap (reason line) so the funcdefects-ffexact daemon keeps "
                    "this kit's _ff.lib bytes; default off: the daemon-swap risk and the daemon state are printed and recorded")
    ap.add_argument("--view-root", help="repository root of the plan's relative view paths (default: $OT_REPO_ROOT if set, else the tree the plan file lives in (nearest ancestor holding physical/die_plan), else this checkout)")
    ap.add_argument("--allow-git-head-views", metavar="REASON", help="under the default (plan-tree) view root, take plan views the tree's "
                    "working copy lacks from its git HEAD (recorded per row with the commit); without it such views are refused")
    n = ap.parse_args(a)
    ok, man = rebuild(n.src, n.out, n.plan, n.type, n.max_layer, n.narrow, n.keep_run, n.driver, n.rt, n.keep_source_views, n.allow_view_design_change,
                      n.view_root, n.accept_lib_change, n.no_ff_swap, n.allow_git_head_views, n.refresh_budget_geometry)
    c = man["check"]
    print("DSDV_REBUILD %s %s: changed %d added %d; stack13 block %s lef %s; pad hooks %s clock pins %s without hook %s" % (
        "PASS" if ok else "FAIL", n.out, len(man["changed"]), len(man["added"]), c["config_has_stack13_block"], c["stack13_lef"],
        c["pad_hooks"], c["clock_pins"], c["pins_without_hook"]))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
