#!/usr/bin/env python3
"""Generation-time kit lint (OWNER RULE 12.27 (d), AUTOBUILD-PIPE-4 10-31): a BUILD check, not a sign-off check.

Fails a freshly generated kit before any synth / place allocation on the structural classes the kit wave kept
finding only at synth, place or CTS:

  pins_vs_plan       kit placed pin set == the plan's canonical pin set (kit_contract.pins_canonical, every kit;
                     it was binding on hard-core kits only)
  clock_export_form  a forwarded clock output with a create_generated_clock must use the fwd_buffer export form; the
                     legacy tie text (output BTerm joined onto the source tap net) stops TritonCTS with CTS-0114
  macro_tcl          a kit whose sources instantiate a staged LEF macro must stage MACRO_PLACEMENT_TCL (static sites)
  cfg7_net1454_obs   (CFG7-NET1454 12-16, S81-NOMOVER pv291547b4 SHORT.M5) a staged ot_s81_cfg7_seq_bfp abstract obstructs M5 over
                     the signed child's own net1454 segment; a kit routed on an uncovered view can short the parent clock onto it,
                     and merged DRC finds it hours in.  Kits that do not bind the master are NA.
  attn_cal_p1        (KV-PC-LDPR 12-25) a KV attention calendar under the top (qkd_attn_cal_gen*) that takes the slot of PV pair 1
                     from pair 1's own row count: both pairs deliver on pair 0's count (END_FLOOR), so the final join faults
                     for every context T with T mod 256 = 1 .. 128.  r17 and older have it, r18 does not.
  bump_pin_at_macro  (BUMP-AT-PLACED 12-15, KV-HUBC kv3_hub_C) every bump die pin io.tcl places (budget.json bump_ports)
                     coincides, layer and rect, with its macro's LEF pin at the PLACED site (MACRO_PLACEMENT_TCL
                     place_macro, i.e. after macro_grid_snap / OT_MACRO_MOVES); a bump left at the plan origin of a
                     snapped macro died at detail route (DRT-0421 / DRT-0255) ~13 h in.  Kits without bump_ports are NA.
                     An "abut" bump (plan pads[].macro_pin.abut, PAD-ABUT-SITE 12-19) must instead ABUT that pin from
                     outside the macro (kit_contract.abut_rect); coinciding with it is then a FAIL (ODB-0420 at 6_report).
  macro_site_count  (MACRO-SITES-GEN-1122, COORD 20:1x) a kit whose MACRO_PLACEMENT_TCL is the KV static site form
                     (cores/macro_sites/macro_sites.py) lists exactly as many sites per master as the ELABORATED design has
                     instances of it (yosys flatten + select t:<master>); 2 sites for a 4-SRAM core (KV ectl q1/q2) failed
                     only at floorplan.  Kits without that form are NA.
  kit_rtl_paths      (COORD r107) every source the kit-rtl filelist names lies in the kit's own source tree (gen --rtl-root),
                     the bind out dir or the kit-rtl dir; a path in another tree (B6gsl/src beside the kit's src_rel2 copy) is
                     a stale-source kit.  Kits without kit_rtl_paths.json (no --kit-rtl) are NA.
  rtl_check          yosys elaboration with the flow's frontend: hierarchy, undriven and multi-driven nets
                     (`check`, same script as rtl_lint.py, run in the flow image)
  memory_bits        every inferred memory (WIDTH x SIZE after memory_collect; with OT_LANDING_FF = 1 after the same
                     landing-ring flip-flop map synth applies) <= SYNTH_MEMORY_MAX_BITS (ORFS
                     default 4096) unless SYNTH_MOCK_LARGE_MEMORIES = 1: ORFS mem_dump.py fails synth otherwise
  hook_rtl_net       REPORT-ONLY (P-HOOK-RTL-NET): a placement hook status net (cland_status) absent from / undriven in the RTL
                     -> `hook_rtl_net` warning list in gen_lint.json and a GEN_LINT WARN line; verdict / rc unchanged
  src_skew           (kit_wave, on the hub, after gen; COORD 04:0x KIT-WAVE-5 03:47) the kit's source commit vs the
                     queue's: the queue admits a kit with ITS OWN lint (kit_preflight / kit_contract / sdc_lint, the
                     admission bundle), so a kit generated on a source whose copy of those files differs can fail there
                     after place + AUTO-GEOM (S81 t6/t29 'landed-crossing window 416.5 vs 356.5', src 1a34525e751 vs
                     main).  src_skew() lists the QUEUE_LINT_FILES that differ; when sdc_lint.py differs kit_wave runs
                     the queue's own sdc_lint on the kit (exact admission verdict, never a false fail).

  regcap             (report-only; kit_regcap.py) ring bands, station banks and landing pads holding more flops than
                     their place can: WARN lines naming the fix; OT_REGCAP=stop fails this type's kit only.

The SDC landing window is checked by sdc_lint (kit_preflight sdc_and_ff_binding), which the wave runs right after
this lint; it is not repeated here.

  kit_gen_lint.py KIT [--plan-dir D] [--no-yosys] [--image IMG] [--mem GB]  -> KIT/gen_lint.json, exit 1 on FAIL
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_contract  # noqa: E402
import rtl_lint  # noqa: E402

ORFS_MEMORY_MAX_BITS = 4096                 # ORFS variables.yaml SYNTH_MEMORY_MAX_BITS default (orfs:asap7lock)
LINT_MEMORY_MAX_BITS = 65536                # default for OT_LINT_MEMORY_MAX_BITS (die item_env)
IMAGE = os.environ.get("OT_ORFS_IMAGE", "openroad/orfs:asap7lock")
TIE_FORM = "$cland_dst connect $cland_net"   # landing_contract.export_tcl legacy tie text


# the queue's admission lint (autopilot stage_admission_tools bundle: kit_preflight + kit_contract + sdc_lint, run by
# signoff_chain) -- a kit whose generating source has a different copy of these is linted by rules it was not made for
QUEUE_LINT_FILES = ("tools/die_plan/kit_preflight.py", "tools/die_plan/kit_contract.py", "tools/die_plan/sdc_lint.py",
                    "tools/autopilot/signoff_chain.py")


def _no_lazy_env():
    return dict(os.environ, GIT_NO_LAZY_FETCH="1")


def src_skew(src_sha, queue_repo, files=QUEUE_LINT_FILES):
    """-> (errors, info).  errors non-empty = the kit source is not on the queue's lint version (re-GEN on a source at
    or after the queue's commit for these files)."""
    def git(*a):
        # KW-FIX-41: every git call here runs with lazy fetch off.  A partial-clone checkout never downloads a pack for a lint.
        return subprocess.run(["git", "-C", str(queue_repo), *a], capture_output=True, text=True, env=_no_lazy_env())
    if not src_sha:
        return [], dict(applies=False, reason="no source commit in the launch spec")
    head = git("rev-parse", "HEAD")
    if head.returncode:
        return [], dict(applies=False, reason=f"queue repo {queue_repo} is not a git checkout")
    qsha = head.stdout.strip()
    # KW-FIX-40 11-08 (COORD: hub scratch2 at 0 GB): an existence check must not lazy-fetch in a partial clone; every run-item
    # fetched the full 747k-object pack (27 x 7.4 GB).  A commit the repo lacks takes the "not proven either way" path below.
    src = git("rev-parse", "--verify", "--quiet", f"{src_sha}^{{commit}}")
    if src.returncode:
        print(f"KW_SRC_SKEW_ERROR commit {src_sha} is not in {queue_repo}: no lazy fetch, skew not judged", flush=True)
        return [], dict(applies=False, reason=f"source {src_sha} unknown to the queue repo (not proven either way)",
                        queue=qsha[:11])
    ssha = src.stdout.strip()
    if ssha == qsha:
        return [], dict(applies=True, src=ssha[:11], queue=qsha[:11], differ=[])
    d = git("diff", "--no-renames", "--name-only", ssha, qsha, "--", *files)
    if d.returncode:
        return [f"src_skew: git diff {ssha[:11]}..{qsha[:11]} failed: {d.stderr.strip()[:200]}"], dict(applies=True)
    differ = [x for x in d.stdout.split() if x]
    anc = git("merge-base", "--is-ancestor", ssha, qsha).returncode == 0
    errs = ([f"kit src {ssha[:11]} {'older than' if anc else 'differs from'} the queue lint {qsha[:11]}: "
             f"{', '.join(differ)} differ -> re-GEN on a source >= {qsha[:11]}"] if differ else [])
    return errs, dict(applies=True, src=ssha[:11], queue=qsha[:11], src_is_ancestor=anc, differ=differ)


def _cfg(kd):
    return rtl_lint.config(kd) if (kd / "config.mk").is_file() else {}


def _sources_text(kd):
    out = []
    for p in rtl_lint._kit_sources(kd):
        if p.is_file() and not re.search(r"_bb\.(?:s?v)$", p.name):
            out.append(p.read_text(errors="replace"))
    return "\n".join(out)


def hdly_nets_dnt(kd):
    """C-HOLDCHAIN-NET-NOT-DNT: a kit whose PRE_FLOORPLAN keeps HB4 hold-pad cells (u_hdly_*) dont_touch must run the net guard
    (face_flops.tcl ff_hdly_nets_dnt, PRE_GLOBAL_PLACE) so every u_hdly_ chain net is dont_touch before GPL.  NA without such pads."""
    pre = kd / "pre_floorplan_type.tcl"
    if not pre.is_file() or "u_hdly_" not in pre.read_text(errors="replace") or "setDoNotTouch" not in pre.read_text(errors="replace"):
        return [], False
    errs = []
    cfg = _cfg(kd)
    if (cfg.get("OT_HDLY_NETS_DNT") or [""])[0] == "0":
        errs.append("config.mk exports OT_HDLY_NETS_DNT = 0 on a kit with dont_touch u_hdly_ pads (RSZ-3006 on a chain net)")
    ff = kd / "face_flops.tcl"
    hook = " ".join(cfg.get("PRE_GLOBAL_PLACE_TCL") or [])
    if not hook:
        errs.append("kit keeps u_hdly_ pads dont_touch but has no PRE_GLOBAL_PLACE_TCL hook for the net guard")
    elif not ff.is_file() or not re.search(r"(?m)^ff_hdly_nets_dnt\s*$", ff.read_text(errors="replace")):
        errs.append("kit face_flops.tcl does not call ff_hdly_nets_dnt (u_hdly_ chain nets stay buffer-able before GPL)")
    return errs, True


def pins_vs_plan(kd, plan_dir=None):
    if not (kd / "freeze.json").is_file():
        return [], False
    errors, _info = kit_contract.pins_canonical(kd, plan_dir)
    return errors, True


def _generated_clock_ports(sdc):
    ports = set()
    for cmd in re.findall(r"^\s*create_generated_clock\b[^\n]*", sdc, re.M):
        for grp in re.findall(r"get_ports\s+(?:\{([^}]*)\}|\[?list\s+([^\]]*)\]|(\S+?)\])", cmd):
            for s in grp:
                ports.update(x.strip("{}") for x in s.split())
    return {p for p in ports if p}


def clock_export_form(kd):
    le = kd / "landing_exports.tcl"
    if not le.is_file():
        return [], False
    txt = le.read_text(errors="replace")
    if TIE_FORM not in txt:
        return [], True
    sdc = (kd / "constraint.sdc").read_text(errors="replace") if (kd / "constraint.sdc").is_file() else ""
    tied = re.findall(r"OT_CLAND_EXPORT (\S+) <- (\S+)\}", txt)
    gen = _generated_clock_ports(sdc)
    hit = [n for n, _ in tied if n in gen or re.sub(r"\[\d+\]$", "", n) in gen] or ([n for n, _ in tied] if gen else [])
    return [f"forwarded clock output {n} uses the tie export form with a create_generated_clock on the port "
            f"(TritonCTS CTS-0114); regenerate with clock.landing_export_form fwd_buffer (the default)" for n in hit], True


def macro_tcl(kd):
    cfg = kit_contract._mk(kd)
    sizes = kit_contract._lef_sizes(kd, cfg)
    if not sizes:
        return [], False
    text = _sources_text(kd)
    used = sorted(m for m in sizes if re.search(r"(?<![\w$])" + re.escape(m) + r"\s+(?:#\s*\(|[\\A-Za-z_])", text))
    if not used:
        return [], False
    mp = kit_contract._kfile(kd, cfg.get("MACRO_PLACEMENT_TCL", "") or "/")
    if not cfg.get("MACRO_PLACEMENT_TCL") or mp is None or not mp.is_file():
        return [f"{len(used)} instantiated macro master(s) {used[:4]} but no staged MACRO_PLACEMENT_TCL "
                f"({cfg.get('MACRO_PLACEMENT_TCL')!r}): the plan gives no static macro sites"], True
    txt = mp.read_text(errors="replace")
    if not re.search(r"\bplace_macro\b|\bsetLocation\b|\bplace_inst\b|\bforeach\b", txt):
        return [f"{mp.name} places no macro (no place_macro / setLocation)"], True
    return [], True


BUMP_TOL_UM = 0.001
_BUMP_PIN = re.compile(r"^\s*place_pin\s+-pin_name\s+\{([^}]*)\}\s+-layer\s+(\S+)\s+-location\s+\{\s*" + kit_contract._NUM +
                       r"\s+" + kit_contract._NUM + r"\s*\}\s+-pin_size\s+\{\s*" + kit_contract._NUM + r"\s+" +
                       kit_contract._NUM + r"\s*\}", re.M)
BUMP_MARK = ";# interior: hard-IP line side (bump)"         # gen_phys io.tcl comment on every bump place_pin
_TCL_TOKEN = re.compile(r"\{[^{}]*\}|\S+")
_INST_MOVERS = re.compile(r"\b(?:setLocation|setOrient|setPlacementStatus|place_cell|place_inst|move_inst)\b")


def macro_place_sites(text):
    """-> ({inst: (x, y, orient)}, [lines that place or move an instance but could not be read]).  Reads every
    place_macro command (options in any order, backslash-continued lines joined, comments skipped); any other command
    that sets an instance location / orient (setLocation, place_cell, ...) is unreadable, so the caller fails closed."""
    sites, bad = {}, []
    for line in re.sub(r"\\\n", " ", text).splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        toks = _TCL_TOKEN.findall(s.split(";#", 1)[0])
        if toks and toks[0] == "place_macro":
            opt = {toks[k]: toks[k + 1] for k in range(1, len(toks) - 1) if toks[k].startswith("-")}
            loc = opt.get("-location", "").strip("{}").split()
            try:
                name = opt["-macro_name"].strip("{}").replace("\\[", "[").replace("\\]", "]")
                sites[name] = (float(loc[0]), float(loc[1]), opt.get("-orientation", "R0").strip("{}"))
            except (KeyError, IndexError, ValueError):
                bad.append(s[:160])
        elif toks and toks[0] not in ("proc", "rename") and _INST_MOVERS.search(s):
            bad.append(s[:160])
    return sites, bad


def _abut_landing(kd, cfg, box):
    """PAD-ABUT-SITE review #370 S1: refusal text when an abut bump's box leaves the kit DIE_AREA; a kit without a readable
    DIE_AREA FAILs (fail closed).  The neighbour-macro case is refused at generation (gen_phys.bump_pin_sites), where every
    placed macro's master and size are known; the kit alone does not name the masters of its place_macro instances."""
    m = re.search(r"^\s*export\s+DIE_AREA\s*:?=\s*(\S+)\s+(\S+)\s+(\S+)\s+(\S+)", (kd / "config.mk").read_text(errors="replace"), re.M) \
        if (kd / "config.mk").is_file() else None
    if m is None:
        return "abut die pin: config.mk has no DIE_AREA, so where the abutting site lands is not checkable"
    x0, y0, x1, y1 = (float(v) for v in m.groups())
    return kit_contract.abut_landing_problem((box[0] - x0, box[1] - y0, box[2] - x0, box[3] - y0), (x1 - x0, y1 - y0), [])


def bump_pin_at_macro(kd):
    """BUMP-AT-PLACED 12-15: each bump die pin of io.tcl (budget.json bump_ports, gen_phys bump_pin_sites) must coincide
    with its macro's LEF pin rect at the site MACRO_PLACEMENT_TCL places the macro.  NA only for a kit with neither
    bump_ports nor a bump pin line in io.tcl, or whose placement is positively the KV static-site form; any placement
    this check cannot read FAILs (fail closed: a displaced bump must never come out NA)."""
    bud = kd / "budget.json"
    bumps = [b for b in (json.loads(bud.read_text()).get("bump_ports") or []) if b.get("inst")] if bud.is_file() else []
    io = kd / "io.tcl"
    io_text = io.read_text(errors="replace") if io.is_file() else ""
    if not bumps:
        n = io_text.count(BUMP_MARK)
        return ([f"io.tcl places {n} bump pin(s) but budget.json declares no bump_ports: bump geometry not checkable"]
                if n else [], bool(n))
    cfg = kit_contract._mk(kd)
    pins_io = {m[1]: (m[2], float(m[3]), float(m[4]), float(m[5]), float(m[6])) for m in _BUMP_PIN.finditer(io_text)}
    mp = kit_contract._kfile(kd, cfg.get("MACRO_PLACEMENT_TCL", "") or "/")
    mp_text = mp.read_text(errors="replace") if mp is not None and mp.is_file() else None
    if mp_text is not None and mp_text.startswith(KV_SITES_HEAD):
        return [], False                  # KV static-site form (cores/macro_sites): no instance sites to read here, NA
    # gen_phys place_macro form; a native_sram_paths wrapper keeps that body (its projection renames instances only)
    sites, unread = macro_place_sites(mp_text or "")
    if mp_text is not None and (unread or not sites):
        return [f"cannot parse macro placement {mp.name} ({len(sites)} place_macro site(s) read"
                + (f"; unreadable placement line(s): {unread[:3]}" if unread else "") + "): bump geometry not checkable"], True
    snap = kd / "macro_grid_snap.json"
    snapped = ({r["inst"]: r for r in json.loads(snap.read_text()).get("macros", []) if r.get("snapped_um")}
               if snap.is_file() else {})
    lef, sizes = kit_contract._lef_pins(kd, cfg), kit_contract._lef_sizes(kd, cfg)
    errs = []
    for b in bumps:
        inst, mod = b["inst"], b.get("module")
        if inst not in sites:
            errs.append(f"bump {b['port']}: macro {inst} has no place_macro site in {cfg.get('MACRO_PLACEMENT_TCL')!r}")
            continue
        if mod not in sizes:
            errs.append(f"bump {b['port']}: macro {inst} master {mod} has no staged LEF SIZE")
            continue
        x, y, o = sites[inst]
        rects = {}
        for name, layer, *r in lef.get(mod, []):
            rects.setdefault(name, []).append((layer, kit_contract._place_rect(r, x, y, o, *sizes[mod])))
        for i in range(int(b["width"])):
            key = f"{b['pin']}[{i}]" if f"{b['pin']}[{i}]" in rects or int(b["width"]) > 1 else b["pin"]
            got = pins_io.get(f"{b['port']}[{i}]")
            if got is None:
                errs.append(f"bump {b['port']}[{i}]: io.tcl places no pin for it")
                continue
            if key not in rects:
                errs.append(f"bump {b['port']}[{i}]: staged LEF MACRO {mod} has no signal pin {key}")
                continue
            ln, cx, cy, pw, ph = got
            box = (cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2)
            same = [r for layer, r in rects[key] if layer == ln]
            if b.get("abut"):
                # PAD-ABUT-SITE 12-19: the die pin must ABUT the macro pin from outside (kit_contract.abut_rect), nowhere else
                mbox = kit_contract._place_rect((0.0, 0.0, *sizes[mod]), x, y, o, *sizes[mod])
                try:
                    same = [kit_contract.abut_rect(r, mbox) for r in same]
                except ValueError as exc:
                    errs.append(f"bump {b['port']}[{i}]: {exc}")
                    continue
            if any(all(abs(a - c) <= BUMP_TOL_UM for a, c in zip(box, r)) for r in same):
                if b.get("abut"):
                    # review #370 S1: the abutting site itself must be inside the type outline and outside every placed macro
                    why = _abut_landing(kd, cfg, box)
                    if why:
                        errs.append(f"bump {b['port']}[{i}]: {why}")
                continue
            near = min(same or [r for _l, r in rects[key]],
                       key=lambda r: abs((r[0] + r[2]) / 2 - cx) + abs((r[1] + r[3]) / 2 - cy))
            dx, dy = round((near[0] + near[2]) / 2 - cx, 4), round((near[1] + near[3]) / 2 - cy, 4)
            why = (f"; macro_grid_snap moved {inst} {snapped[inst]['plan_um']} -> {snapped[inst]['snapped_um']}"
                   if inst in snapped else "")
            errs.append(f"bump {b['port']}[{i}] {ln} at ({cx:g}, {cy:g}) is not on {inst}.{key} (staged kit LEF) at its placed site "
                        f"({x:g}, {y:g}) {o}: macro pin is {'on ' + ln if same else 'on another layer'} "
                        f"dx {dx:g} dy {dy:g} um away{why} (DRT-0421 / DRT-0255 at detail route)")
    return errs, True


LINT_TCL = r"""yosys -import
script /work/gen_lint_elab.ys
yosys write_json /work/gen_lint_hier.json
tee -q -o /work/gen_lint_check.log check
@LANDING_FF@memory_collect
set f [open /work/gen_lint_mem.tsv w]
foreach path [split [string trim [tee -q -s result.string select -list t:\$mem_v2]] "\n"] {
  if {$path eq ""} continue
  set i [string first "/" $path]
  set m [string range $path 0 [expr {$i - 1}]]
  set c [string range $path [expr {$i + 1}] end]
  puts $f "$path\t[rtlil::get_param -uint $m $c WIDTH]\t[rtlil::get_param -uint $m $c SIZE]"
}
close $f
"""

# MACRO-SITES-GEN-1122: per-master instance count of the elaborated design (flattened copy; the census above is unchanged)
# COUNT-LIVE-1122 (COORD 21:1x, FABLE-KV-DIE q0k/q3k): count LIVE instances only -- flatten + opt_clean -purge drops dead branches
# (q0 u_leaf.u_b g_macro[0..1], outputs unused) exactly as synth does: elaborated 4, opt_clean 2 = the synth netlist 1_2_yosys.v
MACRO_COUNT_TCL = r"""design -save ot_gl
flatten
opt_clean -purge
set f [open /work/gen_lint_macros.tsv w]
foreach m {@MASTERS@} {
  set s [string trim [tee -q -s result.string select -list t:$m]]
  puts $f "$m\t[expr {$s eq "" ? 0 : [llength [split $s "\n"]]}]"
}
close $f
design -load ot_gl
"""
KV_SITES_HEAD = "# GENERATED by physical/die_plan/qwen_kvsys/cores/macro_sites/macro_sites.py"


def kv_site_counts(kd):
    """{master: n sites} of a kit whose MACRO_PLACEMENT_TCL is the KV static site form, else None"""
    cfg = kit_contract._mk(kd)
    mp = kit_contract._kfile(kd, cfg.get("MACRO_PLACEMENT_TCL", "") or "/")
    if mp is None or not mp.is_file():
        return None
    t = mp.read_text(errors="replace")
    if not t.startswith(KV_SITES_HEAD):
        return None
    m = re.search(r"foreach \{master sites\} \{(.*)\} \{\n", t)
    if not m:
        return None
    return {k: len(re.findall(r"\{[^{}]*\}", v)) for k, v in re.findall(r"(\S+) \{((?:\{[^{}]*\}\s*)*)\}", m.group(1))}


ATTN_CAL = "qkd_attn_cal_gen"
_P1_SLOT = re.compile(r"\bpo1_3\s*<=\s*([^;]*);")


def _live_p1(rhs):
    """the value po1_3 gets in production: a leading `(MUT==N)?(bench form):` with N > 0 is a bench-only branch"""
    rhs = re.sub(r"\s+", "", rhs)
    m = re.match(r"\(MUT==0*[1-9]\d*\)\?\(", rhs)
    if not m:
        return rhs
    depth, i = 1, m.end()
    while i < len(rhs) and depth:
        depth += {"(": 1, ")": -1}.get(rhs[i], 0)
        i += 1
    return rhs[i + 1:] if rhs[i:i + 1] == ":" else rhs


def attn_cal_p1(kd):
    """KV-PC-LDPR 12-25: no KV attention calendar with a separate slot for PV pair 1 under the top.  The old module may stay in a
    listed file (r18 is compiled together with the r17 file) as long as nothing under the top names it."""
    if not (Path(kd) / "config.mk").is_file():
        return [], False                                        # kit_vehicle fails it already
    text = re.sub(r"/\*.*?\*/|//[^\n]*", " ", _sources_text(kd), flags=re.S)
    if ATTN_CAL not in text:
        return [], False
    mods = {}
    for m in re.finditer(r"\bmodule\s+(\w+)(.*?)\bendmodule\b", text, re.S):
        mods[m.group(1)] = mods.get(m.group(1), "") + m.group(2)
    top = "".join(_cfg(kd).get("DESIGN_NAME") or [])
    live, todo = set(), [top] if top in mods else sorted(mods)      # top not found: every module counts
    while todo:
        n = todo.pop()
        if n not in live:
            live.add(n)
            todo += [w for w in set(re.findall(r"\w+", mods[n])) if w in mods]
    errs, cals = [], sorted(n for n in live if n.startswith(ATTN_CAL))
    for n in cals:
        slots = [v for v in (_live_p1(x) for x in _P1_SLOT.findall(mods[n])) if not re.fullmatch(r"(?:\d*'[bdh])?0+", v)]
        if not slots:
            errs.append(f"{n}: no po1_3 assignment found, the slot of PV pair 1 cannot be checked (extend attn_cal_p1)")
        elif any(re.search(r"\bc1_2\b", v) for v in slots):
            errs.append(f"{n}: the slot of PV pair 1 comes from its own row count (c1_2), but both pairs deliver on pair 0's count: the final "
                        f"join faults for T mod 256 = 1 .. 128.  Bind the calendar of qkd_kvs_attn_r18.sv or later")
    return errs, bool(cals)


def cfg7_net1454_lefs(kd):
    """the staged ot_s81_cfg7_seq_bfp abstracts of a kit: macros/<file>.lef named by kit_plan.json for that master, plus any
    macros/*<master>*.lef.  Empty list = the kit does not bind the master (NA)."""
    import clock_pin_access as CPA
    master = CPA.NET1454["master"]
    names = {p.name for p in sorted((Path(kd) / "macros").glob("*%s*.lef" % master))}
    plan = Path(kd) / "kit_plan.json"
    if plan.is_file():
        try:
            P = json.loads(plan.read_text())
        except ValueError:
            P = {}
        for t in (P.get("partition_types") or {}).values():
            for c in (t.get("hard_cores") or []) + (t.get("contents") or []):
                if c.get("module") == master and c.get("lef"):
                    names.add(Path(c["lef"]).name)
    return [p for p in (Path(kd) / "macros" / n for n in sorted(names)) if p.is_file()]


def cfg7_net1454_obs(kd):
    """CFG7-NET1454 12-16 (S81-NOMOVER: pv291547b4 shorted M5 on net1454, three more col_h9_r2 routes started on the same view):
    a staged ot_s81_cfg7_seq_bfp abstract must obstruct M5 over the signed child's own net1454 segment.  Without it nothing stops
    the parent clock route from landing on that metal, and the short is only found at merged DRC, hours in.  Kits that do not bind
    the master are NA."""
    import clock_pin_access as CPA
    errs = []
    lefs = cfg7_net1454_lefs(kd)
    for f in lefs:
        covered = CPA.net1454_covered(f.read_text(errors="replace"))
        if covered is None:
            # the file is staged for this master (kit_plan hard_core lef / macros/*<master>*.lef) but holds no such MACRO:
            # truncated, renamed or the wrong view.  stage_kit_cfg7_obs raises here, so a kit reaching the lint in this
            # state was never run through the step -- never a PASS (CFG7-NET1454 review 12-16, blocker 1).
            errs.append("macros/%s: no MACRO %s in a view staged for it, so the %s OBS over the cfg7 net1454 window cannot be "
                        "checked (truncated, renamed or the wrong view). Regenerate the kit with the gen_phys cfg7 OBS step "
                        "(clock_pin_access.stage_kit_cfg7_obs), do not hand-edit the LEF"
                        % (f.name, CPA.NET1454["master"], CPA.NET1454["layer"]))
        if covered is False:
            errs.append("macros/%s: no %s OBS over the cfg7 net1454 window (x %.3f, y %.3f .. %.3f um); the counted view 020d5e14 "
                        "carries RECT %s. Regenerate the kit with the gen_phys cfg7 OBS step "
                        "(clock_pin_access.stage_kit_cfg7_obs), do not hand-edit the LEF"
                        % (f.name, CPA.NET1454["layer"], CPA.NET1454["x_nm"] / 1000, CPA.NET1454["y0_nm"] / 1000,
                           CPA.NET1454["y1_nm"] / 1000, CPA.NET1454["rect_um"]))
        if CPA.false_clk_port(f.read_text(errors="replace")) is True:
            # CFG7-CLOCK-OPEN (105 held S81 databases, 12-08/12-10): the same rectangle still present as a clk PORT.  Rule C's
            # OBS does not cure it -- the router targets the PIN -- so the OBS check alone would pass a view that is still open.
            errs.append("macros/%s: clk[0] still advertises the blanket %s PORT %s, the CFG7-CLOCK-OPEN rectangle: a route may "
                        "contact it anywhere (the macro VDD strap included) and never reach the real clk stub, an open that "
                        "stage-1 DRC and the short scan both pass. view_lef.repair_cfg7_clock_port removes it when staging; "
                        "regenerate the kit, do not hand-edit the LEF"
                        % (f.name, CPA.NET1454["layer"], CPA.NET1454["rect_um"]))
    return errs, bool(lefs)


def macro_site_count(kd, measured):
    sites = kv_site_counts(kd)
    if sites is None:
        return [], False
    if measured is None:
        return [f"{sorted(sites)}: instance count not measured (yosys elaboration failed, see rtl_check)"], True
    return [f"{m}: {n} static site(s) in macro_place.tcl but {measured.get(m, 0)} live instance(s) in the elaborated design (flatten + opt_clean, as synth) "
            f"(fix cores/macro_sites/<module>.json: one site per instance)" for m, n in sorted(sites.items())
            if measured.get(m, 0) != n], True


# AUTOBUILD-PIPE-5 10-31 (COORD 06:1x, KIT-WAVE-5 05:44 S81 iqf__t1 'ot_meso_ring/s_d 4 x 1408'): a kit with
# OT_LANDING_FF = 1 has its clock-landing ring memories mapped to flip-flops by physical/common_flow/ot_keep_regs.tcl
# BEFORE the ORFS memory check (DIE-S81-26 / COORD 10-29 10:41 ruling (a): landing rings are flops by design).  The lint
# applies the same commands, then drops the now-unused ring modules (synth -flatten does the same before mem_dump.py),
# so it measures what synth checks; every other memory keeps the unchanged bound.
LANDING_FF_TCL = r"""yosys select -set ot_lf {*}{*ot_dp_clk_landing*}
yosys flatten {*}{@ot_lf}
yosys memory -nomap {*}{@ot_lf}
yosys memory_map {*}{@ot_lf}
yosys select -clear
yosys hierarchy -top @TOP@
"""


KIT_SNAP_ROOT = re.compile(r"^.*/snaps/[0-9a-f]{40}/root(/.*)$")


def unstage(p, kd):
    """KV-102 r266 11-16: the wave's kit store (KIT-INPUT-STORE-1 / kit_snap) localizes every kit_rtl.f source to
    <W>/kit_inputs/<original abs path>, and a snapshot input further to .../snaps/<sha40>/root/<original abs path>;
    the source-tree check judges the ORIGINAL path, so both staging prefixes are stripped (a path outside them is unchanged)."""
    s = str(p)
    for w in [kd] + list(Path(kd).parents)[:3]:
        ki = str(Path(w).resolve() / "kit_inputs")
        if s.startswith(ki + "/"):
            s = s[len(ki):]
            break
    m = KIT_SNAP_ROOT.match(s)
    return Path(m.group(1)) if m else Path(s)


def kit_rtl_paths(kd):
    """-> (errors, applies): kit_rtl_paths.json (written by gen_phys.write_phys for a --kit-rtl type) names the kit source tree
    and the filelist; every file must resolve inside the source tree, the bind out dir (kit_rtl.json bind_out) or the filelist dir"""
    f = kd / "kit_rtl_paths.json"
    if not f.is_file():
        return [], False
    d = json.loads(f.read_text())
    closure = d.get("input_closure")
    if closure:
        if not closure.get("sealed"):
            return ["kit RTL closure is not sealed after source preparation"], True
        import hashlib
        roots = [Path(r) for r in closure["roots"]]
        errs = []
        files = d.get("files", [])
        if not files:
            return ["kit RTL closure has no source files"], True
        # A copy-back may rewrite .f path prefixes while leaving JSON untouched.
        # Recover the package prefix from exact relative manifest paths. A
        # dedup source can share a filename with its original, so disambiguate
        # first-file matches using the other declared sources in the same package.
        source_paths = [Path(x) for x in files]
        first = source_paths[0]
        candidates = {first.parents[len(Path(k).parts) - 1] for k in closure["files"]
                      if str(first).endswith("/" + k) and not Path(k).is_absolute()
                      and ".." not in Path(k).parts}
        if len(candidates) > 1:
            candidates = {root for root in candidates
                          if all(p.is_relative_to(root) and str(p.relative_to(root)) in closure["files"]
                                 for p in source_paths)}
        if len(candidates) != 1:
            return [f"kit RTL closure cannot identify current package root: {first}"], True
        package_root = candidates.pop()
        for x in files:
            p = Path(x)
            try:
                rel = str(p.relative_to(package_root))
            except ValueError:
                errs.append(f"kit RTL closure path outside package: {p}")
                continue
            entry = closure["files"].get(rel)
            if not entry or not any(Path(entry["original"]).is_relative_to(r) for r in roots):
                errs.append(f"kit RTL closure has no permitted origin: {p}")
            elif not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != entry["sha256"]:
                errs.append(f"kit RTL closure content mismatch: {p}")
        checked = {str(Path(x).relative_to(package_root)) for x in files if Path(x).is_relative_to(package_root)}
        for rel, entry in closure["files"].items():
            rp = Path(rel)
            if rp.is_absolute() or ".." in rp.parts:
                errs.append(f"kit RTL closure has an invalid relative metadata path: {rel}")
                continue
            if rel in checked:
                continue
            p = package_root / rp
            if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != entry["sha256"]:
                errs.append(f"kit RTL closure metadata content mismatch: {p}")
        return errs, True
    roots = [Path(d["src_tree"]).resolve(), Path(d["filelist"]).resolve().parent]
    kj = Path(d["filelist"]).with_name("kit_rtl.json")
    if kj.is_file():
        bo = json.loads(kj.read_text()).get("bind_out")
        if bo:
            roots.append(unstage(Path(bo).resolve(), kd))
    errs = []
    for x in d.get("files", []):
        p = unstage(Path(x).resolve(), kd)
        if not any(p == r or r in p.parents for r in roots):
            errs.append(f"kit_rtl.f source {p} is outside the kit source tree {roots[0]} (bind out / kit-rtl dir allowed)")
    return errs, True


def lint_tcl(cfg, masters=()):
    """LINT_TCL for a kit: + the ot_keep_regs.tcl OT_LANDING_FF ring map when the kit config sets it."""
    on = (cfg.get("OT_LANDING_FF") or ["0"])[-1] == "1" and cfg.get("DESIGN_NAME")
    t = LINT_TCL.replace("@LANDING_FF@", LANDING_FF_TCL.replace("@TOP@", cfg["DESIGN_NAME"][-1]) if on else "")
    return t + (MACRO_COUNT_TCL.replace("@MASTERS@", " ".join(sorted(masters))) if masters else "")


def elab_script(kd, flatten=None):
    """rtl_lint's elaboration (same frontend options, liberties, top params) without its final 'check -assert':
    the tcl driver (LINT_TCL) logs `check`, then memory_collect and one row per $mem_v2 (path, WIDTH, SIZE)."""
    return "\n".join(ln for ln in rtl_lint.script(kd, flatten=flatten).splitlines() if ln.strip() != "check -assert") + "\n"


def parse_check(log):
    """yosys `check` problems: the Warning lines it reports (undriven, multiple drivers, logic loops)."""
    probs = [ln.strip() for ln in log.splitlines() if re.match(r"\s*Warning:", ln)]
    m = re.search(r"Found and reported (\d+) problems", log)
    if m and int(m.group(1)) and not probs:
        probs = [f"yosys check reported {m.group(1)} problems"]
    return probs


def memory_errors(rows, cfg):
    if (cfg.get("SYNTH_MOCK_LARGE_MEMORIES") or ["0"])[-1] == "1":
        return []
    lim = int((cfg.get("SYNTH_MEMORY_MAX_BITS") or [ORFS_MEMORY_MAX_BITS])[-1])
    # FAIL-S81-1 11-14 (COORD, EXPERT-REVIEW-6 #8): OT_LINT_MEMORY_MAX_BITS (die item_env, default 65536) raises the lint
    # bound for behavioural memories the kit synthesises as flops; it never lowers the recipe bound.  Only the memory_bits
    # row is affected: yosys elaboration failures (rtl_check) stay blocking.
    try:
        lim = max(lim, int(os.environ.get("OT_LINT_MEMORY_MAX_BITS") or LINT_MEMORY_MAX_BITS))
    except ValueError:
        pass
    out = []
    for path, w, s in rows:
        if w * s > lim:
            out.append(f"memory {path} {s} x {w} = {w * s} bits > SYNTH_MEMORY_MAX_BITS {lim} (ORFS mem_dump fails "
                       f"synth): set the recipe's synth_memory_max_bits or make it a macro")
    return out


PLATFORM_LIB_DIR = "/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM"


def platform_liberty_tcl(kd, elab_text):
    """KIT-WAVE-8 10-31: rtl_lint.script() globs the ASAP7 platform liberties (SEQ + INVBUF, or every RVT TT lib when a
    source instantiates platform cells) on the host that WRITES the script; the wave runs this lint on a fleet host
    without /OpenROAD-flow-scripts, so those reads were silently empty and every RTL platform-cell instance (ot_hdly
    HB4xp67, ot_hdc_cg ICGx1) failed hierarchy -check.  Re-issue the same reads as a Tcl glob INSIDE the flow image,
    unless the elaboration script already names platform liberties (lint written inside the image)."""
    if "/OpenROAD-flow-scripts/" in elab_text:
        return ""
    if rtl_lint.mapped_cells(rtl_lint._kit_sources(kd)):
        pats = [(rtl_lint.PLATFORM_LIB_GLOB, 0)]
    else:
        pats = [(f"{PLATFORM_LIB_DIR}/asap7sc7p5t_SEQ_RVT_TT_nldm_*.lib*", 1),
                (f"{PLATFORM_LIB_DIR}/asap7sc7p5t_INVBUF_RVT_TT_nldm_*.lib*", 1)]
    lines = []
    for pat, first in pats:
        lines.append(f"set L [lsort [glob -nocomplain {{{pat}}}]]" + ("; set L [lrange $L 0 0]" if first else ""))
        lines.append("foreach f $L { yosys read_liberty -lib -ignore_miss_func $f }")
    return "\n".join(lines) + "\n"


# DIE-QC-61 11-01: memory for the flattened live-design re-check (QC CB kits: the flattened elaboration needs ~14 GB;
# 8 GB OOM-killed it, rc 137)
FLAT_MEM_GB = 16


def run_yosys(kd, image=IMAGE, mem_gb=8, flatten=None):
    """yosys elaboration + check (+ memory census).  Default-on (DIE-QC-61 11-01, same rule as rtl_lint.run): when every
    check problem is an undriven wire, re-check the FLATTENED live design, as ORFS synth sees it -- an undriven output of
    a pruned group that the parent leaves open (QC CB ot_qwen_w12_matvec_part x_addr) disappears, a live undriven net
    still fails."""
    errs, rows, rc = _run_yosys(kd, image, mem_gb, flatten)
    if (flatten is None and not rc and errs and (_cfg(kd).get("OT_RTL_LINT_FLATTEN") or ["0"])[-1] != "1"
            and all(rtl_lint.UNDRIVEN_RE.match(e) for e in errs)):
        errs, rows, rc = _run_yosys(kd, image, max(mem_gb, FLAT_MEM_GB), True)
    return errs, rows, rc


GL_CACHE_DEFAULT = "/srv/opentallas-scratch2/claude/lint-cache"      # LINT-JOIN 12-24: per host, on by default; OT_RTL_LINT_CACHE= (empty) = off


def _image_id(image):
    r = subprocess.run(["docker", "image", "inspect", "--format", "{{.Id}}", image], text=True, capture_output=True)
    return r.stdout.strip() if r.returncode == 0 else None


def _gl_cache(kd, image, elab, tcl):
    """-> (root, key, doc) for this elaboration, or None when the cache is off / the inputs are not fully keyed.
    Same key as rtl_lint's (RTL + defines + params + liberties + yosys image), plus the driver tcl and the output list."""
    v = os.environ.get(rtl_lint.CACHE_ENV, GL_CACHE_DEFAULT)
    root = Path(v) if v else None
    if root is None or not root.is_dir():
        return None
    try:
        iid = _image_id(image)
        if not iid:
            return None
        _, doc = rtl_lint.cache_key(kd, elab, "yosys", exe_sha256=iid)
    except (rtl_lint.Uncacheable, OSError):
        return None
    doc = dict(doc, kind="gen_lint", cwd="<container>", tcl_sha256=hashlib.sha256(tcl.encode()).hexdigest(), kit_gen_lint_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               writes=sorted(["gen_lint_check.log", "gen_lint_hier.json", "gen_lint_mem.tsv", "gen_lint_yosys.log"]
                             + (["gen_lint_macros.tsv"] if "gen_lint_macros.tsv" in tcl else [])))
    return root, hashlib.sha256(json.dumps(doc, sort_keys=True).encode()).hexdigest(), doc


def _gl_cache_lookup(kd, image, elab, tcl):
    """a stored PASS of the same elaboration: its files are copied into the kit; -> the yosys log text, else None"""
    c = _gl_cache(kd, image, elab, tcl)
    if c is None:
        return None
    root, key, doc = c
    hit = rtl_lint._cache_lookup(root, key, doc)
    if hit is None:
        return None
    entry, _, log = hit
    for name in doc["writes"]:
        shutil.copyfile(entry / "out" / name, kd / name)
    print(f"GEN_LINT-CACHE REUSED {key[:12]} (OT_RTL_LINT_CACHE {root})", flush=True)
    return log


def _gl_cache_store(kd, image, elab, tcl, log):
    c = _gl_cache(kd, image, elab, tcl)
    if c is not None:
        root, key, doc = c
        rtl_lint._cache_store(root, key, doc, kd, log)


def _gl_docker(kd, image, mem_gb):
    cmd = ["docker", "run", "--rm", f"--memory={mem_gb}g", f"--memory-swap={mem_gb}g", "-v", f"{kd}:/work",
           "--user", f"{os.getuid()}:{os.getgid()}", image, "bash", "-lc",
           "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; yosys -q -c /work/gen_lint.tcl > /work/gen_lint_yosys.log 2>&1"]
    return subprocess.run(cmd, text=True, capture_output=True).returncode


def _run_yosys(kd, image, mem_gb, flatten):
    elab = elab_script(kd, flatten)
    (kd / "gen_lint_elab.ys").write_text(elab)
    tcl = lint_tcl(_cfg(kd), sorted(kv_site_counts(kd) or ()))
    pre = platform_liberty_tcl(kd, elab)
    if pre:
        tcl = tcl.replace("yosys -import\n", "yosys -import\n" + pre, 1)
    (kd / "gen_lint.tcl").write_text(tcl)
    for f in ("gen_lint_check.log", "gen_lint_mem.tsv", "gen_lint_macros.tsv", "gen_lint_hier.json"):
        (kd / f).unlink(missing_ok=True)
    hit = _gl_cache_lookup(kd, image, elab, tcl)
    if hit is None:
        rc = _gl_docker(kd, image, mem_gb)
        log = (kd / "gen_lint_yosys.log").read_text(errors="replace") if (kd / "gen_lint_yosys.log").is_file() else ""
        chk = (kd / "gen_lint_check.log").read_text(errors="replace") if (kd / "gen_lint_check.log").is_file() else ""
        if not rc and (kd / "gen_lint_mem.tsv").is_file() and not parse_check(chk):      # only a clean PASS is stored
            _gl_cache_store(kd, image, elab, tcl, log)
    else:
        rc, log = 0, hit
    if rc or not (kd / "gen_lint_mem.tsv").is_file():
        errs = re.findall(r"^.*\bERROR:.*$", log, re.M) or [f"yosys elaboration failed rc {rc} (gen_lint_yosys.log)"]
        return errs, None, rc
    chk = (kd / "gen_lint_check.log").read_text(errors="replace") if (kd / "gen_lint_check.log").is_file() else ""
    rows = []
    for ln in (kd / "gen_lint_mem.tsv").read_text().splitlines():
        p, w, s = ln.split("\t")
        rows.append((p, int(w), int(s)))
    return parse_check(chk), rows, 0


def _hook_status_specs(kd):
    """{net: [hook file, ...]}: status nets named by a kit placement hook (`set cland_status { {net x y} ... }`)."""
    out = {}
    for f in sorted(list(kd.glob("*.tcl")) + list(kd.glob("*/*.tcl"))):
        try:
            txt = f.read_text(errors="replace")
        except OSError:
            continue
        m = re.search(r"^\s*set\s+cland_status\s*\{", txt, re.M)
        if not m:
            continue
        depth, i = 1, m.end()
        while i < len(txt) and depth:
            depth += {"{": 1, "}": -1}.get(txt[i], 0)
            i += 1
        for spec in re.findall(r"\{\s*([^\s{}]+)\s+[-\d.eE+]+\s+[-\d.eE+]+\s*\}", txt[m.end():i - 1]):
            out.setdefault(spec, []).append(f.name)
    return out


def hook_status_nets(kd, check_problems=None):
    """P-HOOK-RTL-NET (R3-HOOKNET 11-27, REPORT-ONLY): -> (warnings, applies).  Every status net a placement hook names
    (cland_status) must exist in the kit RTL (identifier match, tail of a hierarchical name) and must not be reported
    undriven by the yosys `check` (a local source dropped by drop_undriven_local_sources removes the net at synth: KV hroot
    probe 1126164111 passed rtl_check and died at global_place 'OT_CLAND missing actual status net
    landing_ready_i_host_die_rst_n')."""
    specs = _hook_status_specs(kd)
    if not specs:
        return [], False
    text = _sources_text(kd)
    und = {}
    for ln in check_problems or ():
        if "no driver" in ln or "undriven" in ln:
            for w in re.findall(r"[\w$.\\\[\]]+", ln):
                und.setdefault(re.split(r"[./\\]", re.sub(r"\[\d+\]$", "", w))[-1], ln.strip()[:160])
    warns = []
    for net, files in sorted(specs.items()):
        tail = net.rsplit(".", 1)[-1]
        if not re.search(r"(?<![\w$])" + re.escape(tail) + r"(?![\w$])", text):
            warns.append(f"HOOK-RTL-NET {net} (hook {files[0]}): no such net in the kit RTL")
        elif tail in und:
            warns.append(f"HOOK-RTL-NET {net} (hook {files[0]}): net is undriven in the RTL ({und[tail]})")
    return warns, True


def abstract_via_obs(kd):
    """VIA FIDELITY (S81-COLMERGE-R2 12-16): the kit's own generated views must declare every cut layer their core has at a
    pin stack.  Reads the abstract_exact receipt the generate_abstract step leaves in the kit, so the check costs nothing and
    needs no OpenROAD: `cut_missing` names a layer the view omits, and a REFUSED verdict means the cut export failed and the
    view would have been published cut-blind.  Measured cause 12-15: 17 of 17 S81 column masters carried no V4 while every
    core has a V4 at each pin-access stack; the parent router then placed its own via 24 nm from the core's (rule 33 nm),
    giving 447 V4.S.1-2-3 + 2 SHORT.V4 merged-DRC markers in 18 of 18 failing columns.  NA when the kit has no receipt
    (a kit whose cores ship no generated abstract)."""
    rec = Path(kd) / "abstract_exact_receipt.json"
    if not rec.is_file():
        return [], False
    try:
        doc = json.loads(rec.read_text())
    except (OSError, ValueError) as e:
        return ["abstract_exact_receipt.json not read: %s: %s" % (type(e).__name__, e)], True
    errors = []
    miss = doc.get("cut_missing") or {}
    if miss:
        errors.append("the generated view omits cut layers its core has at a pin: %s (view %s); re-form it with --cuts from "
                      "the core's AE_CUTS_ODB export" % (", ".join("%s core_selected=%s" % (k, v.get("core_selected"))
                                                                   for k, v in sorted(miss.items())), doc.get("out_sha256")))
    if doc.get("verdict") == "REFUSED" and any("--require-cuts" in str(p) for p in (doc.get("problems") or [])):
        errors.append("abstract_exact refused: no cut export was offered, so the view would carry no cut layer "
                      "(see abstract_exact_cuts.log)")
    if doc.get("cut_obs_error"):
        errors.append("the core's cut OBS could not be written into the view: %s" % doc["cut_obs_error"])
    return errors, True


def lint(kd, plan_dir=None, yosys=True, image=IMAGE, mem_gb=8, probe_only=False):
    kd = Path(kd).resolve()
    checks = {}

    def put(name, fn):
        try:
            errors, applies = fn()
        except Exception as error:          # fail closed: a lint that cannot run is a FAIL
            errors, applies = [f"lint could not run: {type(error).__name__}: {error}"], True
        checks[name] = dict(verdict="FAIL" if errors else ("PASS" if applies else "NA"), errors=errors[:40],
                            n_errors=len(errors))

    # _rtl/ and other emission scratch dirs are not kits: every existing check
    # can be NA there, which otherwise turns a wrong CLI target into a false PASS.
    # freeze.json stays optional for core kits; config.mk is the physical kit input.
    if not (kd / "config.mk").is_file():
        detail = " (freeze.json is also absent)" if not (kd / "freeze.json").is_file() else ""
        put("kit_vehicle", lambda: (["not a generated kit: missing config.mk" + detail +
                                    "; pass the generated kit directory, not _rtl/"], True))
    put("pins_vs_plan", lambda: pins_vs_plan(kd, plan_dir))
    put("clock_export_form", lambda: clock_export_form(kd))
    put("macro_tcl", lambda: macro_tcl(kd))
    put("bump_pin_at_macro", lambda: bump_pin_at_macro(kd))
    put("cfg7_net1454_obs", lambda: cfg7_net1454_obs(kd))
    put("attn_cal_p1", lambda: attn_cal_p1(kd))
    put("hdly_nets_dnt", lambda: hdly_nets_dnt(kd))
    put("kit_rtl_paths", lambda: kit_rtl_paths(kd))
    put("abstract_via_obs", lambda: abstract_via_obs(kd))
    cfg = _cfg(kd)
    res = {}
    if yosys and cfg.get("DESIGN_NAME"):

        def ys():
            res["r"] = run_yosys(kd, image, mem_gb)
            errs, rows, rc = res["r"]
            return errs, True
        put("rtl_check", ys)
        mt = kd / "gen_lint_macros.tsv"
        measured = ({a: int(b) for a, b in (ln.split("\t") for ln in mt.read_text().splitlines() if ln.strip())}
                    if res.get("r", (None, None, 1))[2] == 0 and mt.is_file() else None)
        put("macro_site_count", lambda: macro_site_count(kd, measured))
        rows = res.get("r", (None, None, 1))[1]
        put("memory_bits", lambda: (memory_errors(rows, cfg), True) if rows is not None
            else (["not measured: yosys elaboration failed (see rtl_check)"], True))
    else:
        checks["rtl_check"] = checks["memory_bits"] = checks["macro_site_count"] = dict(verdict="NA", errors=[], n_errors=0)
    # KEY-RESOLVE (OWNER 11-29): every seat / tap / station / region key against the elaborated netlist, BEFORE seat_miss: a renamed
    # seat key is re-mapped and one naming no instance is dropped from istations.tcl, loudly (key_resolve.json + WARN lines), never silently.
    keys_warn, verified = [], set()
    hier = kd / "gen_lint_hier.json"
    if hier.is_file():
        try:
            import key_resolve
            kr = key_resolve.run(kd, hier, apply=os.environ.get("OT_KEY_RESOLVE", "0") == "1", verified=verified)   # opt-in: no TOOL-AB verdict yet
            keys_warn = key_resolve.lines(kr)
            checks["key_resolve"] = dict(verdict="WARN" if keys_warn else "PASS", errors=[], n_errors=0,
                                         **({"warnings": keys_warn} if keys_warn else {}))
        except Exception as error:            # noqa: BLE001 - a checker fault never changes the kit and never passes silently
            keys_warn = [f"KEY-RESOLVE not checked: {type(error).__name__}: {error}"]
            checks["key_resolve"] = dict(verdict="WARN", errors=[], n_errors=0, warnings=keys_warn)
        hier.unlink(missing_ok=True)
    try:                                  # SEAT-MATCH 11-24; BLOCKING since KV-INT-R3 11-27 (C-RELAY-SEAT-KEYMISS): a plan seat key no register can hold fails the kit
        import seat_match
        seat = seat_match.kit_lines(kd, unknown_warn=probe_only, **({"verified": verified} if verified else {}))
    except Exception as error:            # noqa: BLE001
        seat = [f"SEAT-MISS WARN not checked: {type(error).__name__}: {error}"]
    probe_warn = [w for w in seat if w.startswith("SEAT-MISS-UNKNOWN WARN")]
    branch_warn = [w for w in seat if w.startswith("SEAT-MISS-BRANCH WARN")]     # dead `ifdef branch key: recorded, not a failure
    miss = [w.replace("SEAT-MISS WARN", "SEAT-MISS", 1) for w in seat if "not checked" not in w and w not in probe_warn + branch_warn]
    checks["seat_miss"] = dict(verdict="FAIL" if miss else ("WARN" if probe_warn or branch_warn else ("PASS" if any((kd / f).is_file() for f in ("istations.tcl", "istations_post.tcl")) else "NA")),
                               errors=miss, n_errors=len(miss), **({"warnings": probe_warn + branch_warn} if probe_warn or branch_warn else {}),
                               **({"probe_only": True} if probe_warn else {}))
    try:                                  # P-HOOK-RTL-NET 11-27, REPORT-ONLY: never in issues / verdict
        hook, hook_on = hook_status_nets(kd, (res.get("r") or ([],))[0])
    except Exception as error:            # noqa: BLE001
        hook, hook_on = [f"HOOK-RTL-NET not checked: {type(error).__name__}: {error}"], True
    # CHECK-REGCAP 11-29 (owner): flops pinned to a ring band / station bank / pad vs the room there (kit_regcap.py).
    # REPORT-ONLY (OT_REGCAP unset / report); OT_REGCAP=stop stops THIS type's kit on a RING / PAD finding, the fix named
    # (BANK is advisory); off skips it.
    regcap, mode, kit_regcap = [], os.environ.get("OT_REGCAP", "report"), None
    if mode != "off":
        try:
            kit_regcap = __import__("kit_regcap")
            regcap = kit_regcap.findings(kd)
        except Exception as error:        # noqa: BLE001 -- an estimator that cannot run never fails a kit
            regcap = [f"WARN REGCAP not checked: {type(error).__name__}: {error}"]
        if mode == "stop":
            hits = [w.replace("WARN ", "", 1) for w in kit_regcap.stoppers(regcap)] if kit_regcap else []
            if hits:
                checks["regcap"] = dict(verdict="FAIL", errors=hits[:40], n_errors=len(hits))
    bad = [f"{n}: {e}" for n, row in checks.items() for e in row["errors"]]
    return dict(schema="opentallas.kit_gen_lint.v1", kit=str(kd), verdict="FAIL" if bad else "PASS",
                checks=checks, issues=bad, seat_miss=seat, hook_rtl_net=hook, hook_rtl_net_applies=hook_on, regcap=regcap,
                note="BUILD check (OWNER 12.27 d), not a sign-off check")


PENDING = "LINT_PENDING"
HEARTBEAT_S = 30


def _atomic(path, text):
    tmp = path.with_name(path.name + f".tmp{os.getpid()}")
    tmp.write_text(text)
    tmp.replace(path)


def mark_pending(kd):
    """GEN-LINT-JOIN 12-24 (OT_GEN_LINT_JOIN=grt): the kit is written, its lint has not started: LINT_PENDING (state queued, the RTL hash) and NO gen_lint.json,
    so run_kit's join can never read an older verdict for this kit"""
    kd = Path(kd)
    (kd / "gen_lint.json").unlink(missing_ok=True)
    _atomic(kd / PENDING, json.dumps(dict(state="queued", rtl_hash=rtl_lint.rtl_hash(kd), marked=time.time(), beat=time.time())) + "\n")


def join_pending(kd, plan_dir=None, yosys=True, image=IMAGE, mem_gb=8, probe_only=False):
    """the detached lint of a LINT_PENDING kit: state running + a heartbeat while it lints, the verdict (gen_lint.json, with the RTL hash it judged) written BEFORE
    LINT_PENDING goes away; a FAIL or a crash also marks the kit (FAIL_PREFLOOR).  -> the verdict record"""
    import threading
    kd = Path(kd)
    h0 = rtl_lint.rtl_hash(kd)
    stop = threading.Event()

    def beat():
        while True:
            try:
                _atomic(kd / PENDING, json.dumps(dict(state="running", rtl_hash=h0, pid=os.getpid(), beat=time.time())) + "\n")
            except OSError:
                pass
            if stop.wait(HEARTBEAT_S):
                return
    t = threading.Thread(target=beat, daemon=True)
    t.start()
    try:
        try:
            rec = lint(kd, plan_dir, yosys, image, mem_gb, probe_only=probe_only)
            h1 = rtl_lint.rtl_hash(kd)
            if h1 != h0:
                rec["issues"] = list(rec.get("issues") or []) + [f"rtl_hash: the RTL changed while the lint ran ({h0[:12]} -> {h1[:12]})"]
                rec["verdict"] = "FAIL"
        except BaseException as error:               # a crashed lint is FAIL, never PASS
            rec = dict(schema="opentallas.kit_gen_lint.v1", kit=str(kd), verdict="FAIL", checks={}, issues=[f"gen_lint crashed: {type(error).__name__}: {error}"])
        rec["rtl_hash"] = h0
        _atomic(kd / "gen_lint.json", json.dumps(rec, indent=1) + "\n")
        if rec["verdict"] != "PASS":
            with open(kd / "FAIL_PREFLOOR", "a") as f:
                f.write("FAIL_PREFLOOR gen_lint (FAIL or NOT RUN)\n")
        return rec
    finally:
        stop.set()
        t.join(5)
        (kd / PENDING).unlink(missing_ok=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kit", type=Path)
    ap.add_argument("--plan-dir", type=Path)
    ap.add_argument("--no-yosys", action="store_true", help="static checks only (unit tests / hosts without docker)")
    ap.add_argument("--image", default=IMAGE)
    ap.add_argument("--mem", type=int, default=8, help="yosys container memory cap, GB")
    ap.add_argument("--mark-pending", action="store_true", help="GEN-LINT-JOIN: write LINT_PENDING + the RTL hash and drop any older gen_lint.json; no lint")
    ap.add_argument("--join-pending", action="store_true", help="GEN-LINT-JOIN: lint a LINT_PENDING kit detached (heartbeat; verdict + RTL hash before the marker goes)")
    ap.add_argument("--probe-only", action="store_true", help="COORD 11-29: private probe_only kit (goal <= grt): seat_miss UNKNOWN-only is a typed WARN")
    a = ap.parse_args(argv)
    if a.mark_pending:
        mark_pending(a.kit)
        print("GEN_LINT PENDING", a.kit)
        return 0
    if a.join_pending:
        rec = join_pending(a.kit, a.plan_dir, not a.no_yosys, a.image, a.mem, probe_only=a.probe_only)
        print("GEN_LINT", rec["verdict"], "issues", len(rec.get("issues") or []), "(detached, joined by run_kit)")
        for i in (rec.get("issues") or [])[:30]:
            print("  - GEN_LINT FAIL", i)
        return int(rec["verdict"] != "PASS")
    rec = lint(a.kit, a.plan_dir, not a.no_yosys, a.image, a.mem, probe_only=a.probe_only)
    try:
        rec["rtl_hash"] = rtl_lint.rtl_hash(a.kit)           # the RTL this verdict judged (run_kit's gen-lint join compares it)
    except Exception:                                        # noqa: BLE001 -- a kit without a readable RTL list keeps its verdict, without a hash
        pass
    (Path(rec["kit"]) / "gen_lint.json").write_text(json.dumps(rec, indent=1) + "\n")
    print("GEN_LINT", rec["verdict"], "issues", len(rec["issues"]),
          " ".join(f"{n}={r['verdict']}" for n, r in rec["checks"].items()))
    for i in rec["issues"][:30]:
        print("  - GEN_LINT FAIL", i)          # FAIL on every issue line: kit_wave.error_lines/classify read them
    for w in [w for w in rec.get("seat_miss") or [] if "not checked" in w or w.startswith("SEAT-MISS-UNKNOWN WARN")]:
        print("  - GEN_LINT WARN", w)
    for w in rec["checks"].get("key_resolve", {}).get("warnings") or []:
        print("  - GEN_LINT WARN", w)
    for w in rec.get("hook_rtl_net") or []:
        print("  - GEN_LINT WARN", w)          # report-only (P-HOOK-RTL-NET): rc unchanged
    for w in rec.get("regcap") or []:
        print("  - GEN_LINT WARN", w)          # report-only (CHECK-REGCAP): rc unchanged unless OT_REGCAP=stop
    return int(rec["verdict"] != "PASS")


if __name__ == "__main__":
    raise SystemExit(main())
