#!/usr/bin/env python3
"""Uniform sign-off of a closed block (lane SIGNOFF, 2026-10-24): one recipe applied to every block before it is
called closed.  Past "closed" records came from many lanes and flows: some were not die-bindable (pin-flop spread
> 80 ps), kit SDCs before main 4b7b2b3e64 waived the sender seam hold (no set_output_delay -min), and 27 of 43 tiles
once "closed" were unassemblable (docs/LESSONS_ARCH_PHYSICAL_1012.md).  This tool re-signs a block from its ROUTED
data only, with the same checks for everyone.

    signoff.py run (--run-dir ORFS_RUN | --base RESULTS_BASE) [--kit KITDIR] [--sdc SDC] [--name N] --out DIR
                   [--corners ss,ff,tt] [--image IMG] [--insertion-target PS] [--record gate_result.json]
    signoff.py verdict DIR/signoff.json           # re-evaluate a record (exit 0 SIGNED, 1 NOT SIGNED)

INPUTS: the routed ODB (<base>/6_final.odb, else <base>/5_route.odb of a GOAL=route kit) and its SPEF
(<base>/6_final.spef with 6_final.odb; when absent the parasitics are
re-extracted with OpenRCX: extract_parasitics -ext_model_file asap7 rcx_patterns.rules, recorded as 'rcx').  The
golden SDC is the kit's constraint.sdc (KIT = parent of the ORFS run dir) unless --sdc; else <base>/6_final.sdc.
Macro / hard-child liberty files come from the kit config.mk ADDITIONAL_LIBS (/work = KIT), per corner (_ss/_ff/_tt).

ENGINE: OpenSTA as built into OpenROAD in the pinned ORFS image (openroad/orfs:latest = :asap7lock), one process per
corner (MCMM = TT + FF (+ SS for information with --corners tt,ff,ss) x 1 functional mode, run in parallel), ASAP7 NLDM
RVT+LVT+SLVT liberty of that corner.

CORNER RULE (owner, restated 2026-10-24, AGENTS.md c7ce2ed69a; supersedes the 2026-09-30 SS rule): timing closes at the
TYPICAL corner -- setup at TT, hold at FF; related flop-pair skew with CPPR and spread are INFO (COORD 10-31 08:05 per OWNER
12.25/12.28; 80 ps = target).  SS never gates; with
--corners ...,ss it is reported for information only.

MARGIN POLICY (OWNER 12.24b 2026-10-31 00:56, finalised by 12.24c; binding, all dies, die AND core sign-off): NOMINAL
SETUP -- the 60 ps core setup clock uncertainty -> 0; the HOLD side is unchanged (25 ps hold uncertainty, kit hold-repair
margins); no spice x1.05 clock factor in core sign-off (this tool never applied one).  Every uncertainty kind whose policy
value differs from the legacy one (today: setup) is set IN-SESSION right after read_sdc (set_clock_uncertainty on every
clock and every clock pair, seam pairs split half / half), so a RE-SIGN of an existing routed DB whose kit SDC still
carries setup 60 is timed at setup 0 too; the golden SDC's own values are recorded as policy.sdc_uncertainty_overridden.
LEGACY SWITCH (A/B and margin reports only): `--margin-policy legacy` or env OT_MARGIN_POLICY=legacy = SDC as written
(setup 60 / hold 25), no override.

CHECKS (each PASS / FAIL / NOT RUN; SIGNED only if every blocking check PASSes):
  setup_tt      TT setup WNS >= 0 at the policy setup uncertainty (OWNER 12.24b/c: 0 ps; legacy 60)     blocking
  hold_ff       FF hold WNS >= 0 under the STANDARD boundary-hold overlay                                  blocking
                (set_output_delay -min 0 and set_input_delay -min -insertion_tol (40 ps) on every data port vs the
                IO virtual clock: the 4b7b2b3e64 kit standard; the raw-SDC hold is reported as hold_ff_sdc)
  ss            SS setup / hold, only with --corners ...,ss: information, never a reason                 report
  uncertainty   the SDC carries its kit contract uncertainty (sdc_lint 'uncertainty'), period = 833 ps  (in sdc_lint)
                the session then times at the policy uncertainty (MARGIN POLICY above)
  drv           max transition and max capacitance violations = 0 at TT and FF (liberty limits; SS info)  blocking
  fanout        nets with fanout > FANOUT_MAX (64; ASAP7 liberty has no max_fanout)                        WARN only
  unconstrained check_setup -unconstrained_endpoints = 0, no unclocked registers, no loops                blocking
                (12.2a1 kits: the declared die-timed ft outputs are listed as ft_die_timed, never counted as core IO)
  ft_interface  (only kits with ft_ports.json, COORD 10-26 12:55) every declared ft arc characterised TT + FF into the
                kit interface model ft_interface.json (port-to-port delay, clock = die clock pass-through, reset =
                interface arc for die STA); no core IO overlay on the ft ports                                 blocking
  clock         per corner: active-edge clock arrival at every register clock pin (insertion min/mean/max) and
                at the PIN FLOPS (registers whose D is in the fan-out of a data input or whose Q reaches a data
                output); related flop-pair skew with CPPR at TT and FF, target 80 ps, INFO (pair_skew_info; the measurement
                must still exist and verify); spread INFO; with
                --insertion-target the pin-flop mean must be within +-insertion_tol (a hard-core kit whose core.json
                carries clock_contract.kind = hard_core_latency publishes its measured insertion instead:
                signoff.json core_latency; the target applies at the parent partition tap, COORD 10-24)     blocking
  sdc_lint      tools/die_plan/sdc_lint.py on the golden SDC (kit sdc_lint.json when present, else a context derived
                from the SDC + the routed netlist's ports with the plan period / insertion / tolerance)     blocking
  face_guard    tools/die_plan/face_guard.py on the synthesized netlist (<base>/1_synth.v | 1_2_yosys.v), with
                the kit pins.json when present                                                              blocking
  drc           routed DRC count = 0 (ORFS 5_2_route.json detailedroute__route__drc_errors, else the record /
                5_route_drc.rpt); a database edited after route gets its DRC measured again (route_bind.py): added
                check_drc markers and open nets, or router iteration 0 without a router checkpoint, within the job's
                memory and a wall budget.  What cannot be measured keeps the router's count and the record carries
                "edited after route, DRC not re-measured" (never a reason to fail)                    blocking
  antenna       antenna violating nets = 0 (5_2_route.json detailedroute__antenna__violating__nets)         blocking
  pg_connectivity (PG-AUDIT 12-03) physical supply connectivity of the final routed ODB, run on every block  blocking
                (pg_connectivity.py / .tcl, ODB only, same image): supply-ITerm census (open ITerms are first bound IN     only for an
                MEMORY by the DB's stored global-connect rules; the database is only judged, never written; checks.pg     unpowered
                is then answered by this census) and OpenROAD PSM check_power_grid per supply net.  OWNER 12-03: the      macro pin
                ONLY blocking result (every profile, also R-MINIMAL) is a macro supply pin shape in an unconnected
                island without a block terminal of its net.  Everything else (not run, crash, missing result, census,
                islands with terminals, floating shapes, no terminal) is verdict REPORT: recorded, never a reason.
                Log, census, island dumps and PSM error files in <out>/pg_connectivity/.  Records from before the gate
                (no policy.pg_connectivity, no result) carry no such check.
  short_scan    (LIB-INTEG 12-05) metal overlap between two DIFFERENT nets on any layer of the final routed ODB, read from    blocking
                the database geometry (odb_short_scan.py with block, macro and standard-cell pins, same image), never from the router's count (ECO-SHORT:
                DRT re-routes FIXED nets in its own model, so its 0 need not describe the database).  PASS only for a scan
                that ran, read routed shapes and found 0; shorts = FAIL; not run / crashed / no report = NOT RUN; both block
                every profile.  Net-against-macro overlaps are not scanned here (merged-GDS DRC / check_drc cover them).
                Records from before the gate (no policy.short_scan, no result) carry no such check.

OCV / DERATES: the verdict applies NO timing derate; (OWNER 12.24b/c) TT setup is nominal (no setup uncertainty), FF
hold keeps the 25 ps hold uncertainty.  For visibility
each corner also reports the worst slack under a flat +-5 % OCV derate (late 1.05 / early 0.95, cell + net, data +
clock) as `ocv5_*` (information only, never a reason).  One SPEF (the flow's RCX, single ASAP7 rules file) serves all
three corners.

DROOP CHECK (METHODOLOGY 12.4a b2, OWNER 10-27; INFORMATION ONLY, never a reason, the verdict is unchanged): with
`run --droop-check` the TT session re-times setup at the 0.665 V (35 mV) droop with the shared data droop model
(tools/die_plan/data_droop.py, die_ci_margins.json data_droop): a LATE data cell derate, logic class +10 %, wire class
(repeater master driving >= 40 fF of SPEF net cap) +5 %; no clock derate (shared droop inside one core), no early /
hold term, the policy uncertainty kept.  Recorded as corners.tt.droop665_wns_max and record info_droop665 (with the
nominal std_wns_max of the same session).  Rule: cores with TT setup slack < 25 ps get this rerun at their next
re-sign (information + fix if it fails).
"""
import argparse
import concurrent.futures as cf
import datetime
import gzip
import hashlib
import glob
import json
import contextlib
import os
import math
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def _tq(s):
    """TCL-PUTS-QUOTE (GEN-CLASS-1 11-12, class of CLAND-PUTS-QUOTE 7fa736b945): a value written inside a generated Tcl
    puts "..." is text, never code: escape [ ] $ \\ and the quote (an instance / port / net name with a bus index
    [k] was command substitution)."""
    return re.sub(r'([\[\]$"\\])', r'\\\1', str(s))

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1] if len(HERE.parents) > 1 else HERE  # standalone /work kit copy
sys.path.insert(0, str(HERE))

SCHEMA = "opentallas.signoff.v1"
IMAGE = os.environ.get("ORFS_IMAGE", "openroad/orfs:latest")
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
PLAT = "/OpenROAD-flow-scripts/flow/platforms/asap7"
PERIOD_PS = 833.0
import sdc_lint as _SL  # noqa: E402  (bundle member; holds the sign-off margin policy)
import signoff_profile as _SP  # noqa: E402  (bundle member; R-MINIMAL profile, env OT_SIGNOFF_PROFILE=minimal|legacy)
# import-time snapshot of the sign-off clock uncertainty policy (OWNER 12.24b/c nominal setup 0 / hold 25); cmd_run uses
# _SL.policy_uncertainty(--margin-policy) at run time
UNC_SETUP_PS, UNC_HOLD_PS = _SL.policy_uncertainty()
UNC_SEAM_SPLIT = 0.5                 # gen_phys.UNC_SPLIT: a seam (real <-> virtual clock) counts uncertainty once
INSERTION_PS, INSERTION_TOL_PS = 250.0, 40.0
PAIR_SKEW_MAX_PS = 80.0              # target only: over it is reported in checks.clock.pair_skew_info, never a FAIL
# IO virtual-clock reference: 'sdc' (kit SDC value), 'pin-flop-mean' (FF only, opt-in with a contract), 'rebind'
# (FLOW 10-25, default for kits with a per-corner insertion binding: TT and FF each rebound to their routed pin-register
# mean, clock check FAILs when a mean is more than the tolerance from the bound value)
VCLK_MODES = ("sdc", "pin-flop-mean", "rebind", "bound-ff")
# KW-FIX-34-SIG (COORD 11-08 02:06, OWNER 11-03 'insertion band -> die STA'): a hard_core_latency contract kit times
# its TT IO paths against the routed TT pin-register mean (the rebind basis: the die tap absorbs the band, the residual
# is owed at die STA); FF keeps its bound-ff reference.  'sdc' = the kit SDC vclk (every other kit, unchanged).
TT_VCLK_MODES = ("sdc", "rebind")
PAIR_VERIFY_TOL_PS = 1.0             # credited path-end skew vs CK-arrival skew - CPPR (integrity check)
PAIR_CREDIT_MAX = 5000                 # exact-credit path searches per check before the worst becomes a bound
SPREAD_MAX_PS = PAIR_SKEW_MAX_PS  # legacy record field; spread is information only
FANOUT_MAX = 64
SPREAD_CORNERS = ("tt", "ff")
CORNERS = ("tt", "ff")                 # the sign-off corners; "ss" may be added for information
ALL_CORNERS = ("tt", "ff", "ss")
MEMORY_MACROS_DIR = None   # TOOLFIX 12-24: not evaluated at import (a kit copy mounted at /work/signoff.py has only 2 parents: IndexError before any 5_x step); memory_macros_dir() resolves it when a macro directory is needed; a test may set it


def memory_macros_dir():
    """the shared memory-macro directory: MEMORY_MACROS_DIR when set (tests), else $OT_MEMORY_MACROS_DIR, else <repo>/physical/asap7_memory_macros_v2 when this file
    sits at least three directories deep (rt/<sha>/tools/die_plan/signoff.py).  A standalone copy (kit /work/signoff.py) has no repo above it: the returned path
    is the missing OT_MEMORY_MACROS_DIR placeholder, which _lib_search_roots reports as 'directory is missing' naming the variable (fail closed, never an IndexError)."""
    if MEMORY_MACROS_DIR:
        return Path(MEMORY_MACROS_DIR)
    env = os.environ.get("OT_MEMORY_MACROS_DIR")
    if env:
        return Path(env)
    par = Path(__file__).resolve().parents
    if len(par) > 2:
        return par[2] / "physical" / "asap7_memory_macros_v2"
    return Path("/OT_MEMORY_MACROS_DIR-not-set") / "asap7_memory_macros_v2"


def _lib_search_roots(kit=None, mem_dir=None, library_config=None):
    """([directories that can hold a macro liberty], reason or None): the shared memory-macro dir, the kit's macros/, and the dir of an explicit --library-config (+ its macros/).
    Reason set = the tool does not know where the macro libraries of this run live, so it cannot prove that none exists."""
    roots = [Path(mem_dir) if mem_dir else memory_macros_dir()]
    known = False
    if kit and Path(kit).is_dir():
        roots.append(Path(kit) / "macros")
        known = True
    if library_config and Path(library_config).is_file():
        c = Path(library_config).resolve().parent
        roots += [c, c / "macros"]
        known = True
    if not roots[0].is_dir():       # COORD 12-24: an install without physical/asap7_memory_macros_v2 (a sparse rt) cannot say that no shared memory-macro liberty exists
        return roots, f"cannot prove that no liberty exists: the shared memory-macro directory {roots[0]} is missing in this install (set OT_MEMORY_MACROS_DIR to the directory)"
    return roots, (None if known else "cannot prove that no liberty exists: the run names no readable kit or --library-config directory")


def empty_master_lib(master, kit=None, mem_dir=None, library_config=None):
    """COORD 12-24 (SIGN-KV): the liberty file of a master the LINK census found empty, from physical/asap7_memory_macros_v2/<master>/, the kit's macros/ or the directory of the
    explicit --library-config (None when none exists): an empty master with a lib available means the lib was not loaded, which is a sign-off error, not an allowed gap."""
    roots, _ = _lib_search_roots(kit, mem_dir, library_config)
    for r in roots:
        for pat in (f"{master}_*.lib*", f"{master}.lib*"):
            for d in (r / master, r):
                try:
                    hit = next(iter(sorted(d.glob(pat))), None) if d.is_dir() else None
                except OSError:
                    hit = None
                if hit is not None:
                    return str(hit)
    return None


def declared_empty_masters(allow_empty):
    """the exact master names a unit declared (record link_allow_empty = {pattern, declared_by_unit}): the pattern must be a plain list of names 'a|b' (one pair of outer parentheses and the anchors ^ $ allowed); anything else (.*, classes, prefixes with metacharacters) declares nothing.  -> (set of names or None, reason)"""
    ae = allow_empty or {}
    pat = ae.get("pattern")
    if not (ae.get("declared_by_unit") and pat):
        return None, "empty master not declared by the unit (the default pattern alone does not allow it)"
    body = str(pat)
    body = body[1:] if body.startswith("^") else body
    body = body[:-1] if body.endswith("$") else body
    body = body[1:-1] if body.startswith("(") and body.endswith(")") else body
    names = body.split("|")
    if not names or any(not re.fullmatch(r"[A-Za-z0-9_]+", x) for x in names):
        return None, f"the unit's declaration {pat!r} is not a list of exact master names"
    return set(names), None


def empty_master_problems(allowed_empty_masters, allow_empty, kit=None, mem_dir=None, library_config=None):
    """({master: reason} that refuse, [masters whose paths are not timed]) for the 'master:count:path' tokens of the LINK_EMPTY census: allowed only when the unit's own declaration
    (allow_empty = {pattern, declared_by_unit}) names the EXACT master (a name list, compared with ==, no regular expression) AND no liberty file exists for it where the run's
    macro libraries live; when that place is unknown the empty master is refused ('cannot prove that no liberty exists'); the default pattern alone no longer suffices."""
    bad, ok = {}, set()
    names, why_decl = declared_empty_masters(allow_empty)
    _roots, why_dir = _lib_search_roots(kit, mem_dir, library_config)
    for tok in allowed_empty_masters or []:
        m = str(tok).split(":", 1)[0]
        if m in bad or m in ok:
            continue
        lib = empty_master_lib(m, kit, mem_dir, library_config)
        if names is None:
            bad[m] = why_decl
        elif m not in names:
            bad[m] = "empty master not declared by the unit (its declaration names other masters)"
        elif lib:
            bad[m] = f"lib available, not loaded ({Path(lib).name})"
        elif why_dir:
            bad[m] = why_dir
        else:
            ok.add(m)
    return bad, sorted(ok)


SO_ALLOW_EMPTY = r"ot_(sram|rom)_"       # masters that may have no liberty cell (generated SRAM / ROM, owner 12-05); disc["allow_empty"] overrides
BLOCKING = ("setup_tt", "hold_ff", "drv", "unconstrained", "clock", "sdc_lint", "face_guard", "drc", "antenna")


# ---- discovery ----------------------------------------------------------------------------------------------------
ROUTED_DBS = ("6_final.odb", "5_route.odb")


def routed_db(base):
    """the routed ODB of a results base: 6_final.odb, else 5_route.odb (kits run with GOAL=route), else None"""
    return next((n for n in ROUTED_DBS if (Path(base) / n).is_file()), None)


def find_base(run_dir):
    """<run>/results/asap7/<design>/base (exactly one) or run_dir itself if it holds a routed ODB."""
    rd = Path(run_dir)
    if routed_db(rd):
        return rd
    for pat in ("results/asap7/*/base", "run/results/asap7/*/base", "work/orfs/results/asap7/*/base"):
        hits = sorted(p for p in rd.glob(pat) if routed_db(p))
        if len(hits) == 1:
            return hits[0]
        if len(hits) > 1:
            raise SystemExit(f"signoff: several routed bases under {rd}: {hits}")
    raise SystemExit(f"signoff: no results/asap7/*/base/{{6_final,5_route}}.odb under {rd}")


def orfs_root(base):
    """ORFS work dir (holds results/ logs/ reports/) of a results base."""
    b = Path(base).resolve()
    if b.name == "base" and b.parent.parent.name == "asap7" and b.parent.parent.parent.name == "results":
        return b.parent.parent.parent.parent
    return None


def discover(base, kit=None, sdc=None, record=None):
    base = Path(base).resolve()
    root = orfs_root(base)
    design = base.parent.name if root else None
    if kit is None and root is not None:
        for k in (root.parent, root.parent.parent, root.parent.parent.parent):
            if (k / "config.mk").is_file() and ((k / "constraint.sdc").is_file() or (k / "run").is_dir()):
                kit = k
                break
    kit = Path(kit).resolve() if kit else None
    d = dict(base=str(base), orfs=str(root) if root else None, design=design, kit=str(kit) if kit else None,
             odb=str(base / (routed_db(base) or "6_final.odb")), spef=None, sdc=None, sdc_source=None, synth=None, final_v=None,
             metrics={}, drc_rpt=None, pins=None, sdc_lint_ctx=None, record=str(record) if record else None)

    def ctx(n):
        """DS66-STA 11-05 (AUTO-RESIGN ECO-dir class, second half of KW-FIX-17): a post-route ECO pass dir (eco_*/iN) whose
        kit context files were removed after its sign-off (s81 slice_station__t48 i3: no constraint.sdc / sdc_lint.json /
        pins.json -> re-sign timed 6_final.sdc without the per-corner FF binding, ff_ref_missing FF -72.32 vs signed +0.06)
        reads them from its parent kit (kit_config root).  prd_mk.sh rsyncs them unchanged from that kit, so they are the
        same bytes the pass dir was signed with.  A file in the dir itself always wins; a normal kit is unchanged."""
        if not kit:
            return None
        if (kit / n).is_file():
            return kit / n
        _cfg, parent = kit_config(kit)
        if parent is not None and Path(parent).resolve() != kit and (Path(parent) / n).is_file():
            d.setdefault("kit_ctx_parent", str(Path(parent).resolve()))
            return Path(parent).resolve() / n
        return None

    if ctx("ft_ports.json"):                                   # 12.2a1 die-timed ft declaration (key only when present)
        d["ft_ports"] = str(ctx("ft_ports.json"))
    if (base / "6_final.spef").is_file() and Path(d["odb"]).name == "6_final.odb":
        d["spef"] = str(base / "6_final.spef")
    if sdc:
        d["sdc"], d["sdc_source"] = str(Path(sdc).resolve()), "arg"
    elif ctx("constraint.sdc"):
        d["sdc"], d["sdc_source"] = str(ctx("constraint.sdc")), "kit"
    elif (base / "6_final.sdc").is_file():
        d["sdc"], d["sdc_source"] = str(base / "6_final.sdc"), "6_final.sdc"
    for n in ("1_synth.v", "1_2_yosys.v"):
        if (base / n).is_file():
            d["synth"] = str(base / n)
            break
    if (base / "6_final.v").is_file():
        d["final_v"] = str(base / "6_final.v")
    if root is not None:
        lg = root / "logs" / "asap7" / design / "base"
        for n in ("5_2_route.json", "5_1_grt.json", "6_report.json"):
            if (lg / n).is_file():
                try:
                    d["metrics"][n] = str(lg / n)
                except Exception:
                    pass
        r = root / "reports" / "asap7" / design / "base" / "5_route_drc.rpt"
        if r.is_file():
            d["drc_rpt"] = str(r)
    if kit:
        for n in ("pins.json",):
            if ctx(n):
                d["pins"] = str(ctx(n))
        if ctx("sdc_lint.json"):
            d["sdc_lint_ctx"] = str(ctx("sdc_lint.json"))
    return d


NATIVE_PDK_LIB = re.compile(
    r'/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_'
    r'(AO|INVBUF|OA|SEQ|SIMPLE)_(RVT|LVT|SLVT)_(TT|FF|SS)_nldm_[^/]+\.lib(?:\.gz)?')


# repo / bundle copy (copy_signoff_bundle ships nomcap_libs), then a kit's own staged copy (gen_phys KIT/nomcap)
NOMCAP_DIRS = (HERE / "nomcap_libs", HERE / "nomcap", HERE.parent / "nomcap")
NOMCAP_MOUNT = "/nomcap/"   # container path of nomcap_dir() in every corner session


def nomcap_dir():
    """NOMCAP-1118 (OWNER r708, default ON; OT_NOMCAP=0 = stock libraries): host dir of the r708 liberty copies
    (tools/die_plan/nomcap.py: no rise/fall_capacitance_range on clock buffer/inverter input pins and sequential CLK
    pins).  Mounted at /nomcap; the exact-library selector swaps the stock INVBUF/SEQ RVT files for them."""
    if os.environ.get("OT_NOMCAP", "1").strip().lower() in ("0", "off", "no", "false"):
        return None
    for d in NOMCAP_DIRS:
        if (d / "MANIFEST.json").is_file():
            return d.resolve()
    raise ValueError("signoff: OT_NOMCAP is on (r708) but no nomcap_libs/ or nomcap/ MANIFEST.json beside signoff.py "
                     "(copy_signoff_bundle ships it; OT_NOMCAP=0 = stock libraries)")


def nomcap_label(receipt):
    """what a corner was timed with, from its libraries.json receipt: 'nominal-r708' (the /nomcap copies),
    'kit-nominal-r708' (the kit config names its own /work/nomcap copies), 'range' (stock libraries) or 'unknown'."""
    try:
        paths = [r["path"] for r in json.loads(Path(receipt).read_text())["libraries"]]
    except (OSError, ValueError, KeyError, TypeError):
        return "unknown"
    if any(x.startswith("/nomcap/") for x in paths):
        return "nominal-r708"
    if any("/nomcap/" in x for x in paths):
        return "kit-nominal-r708"
    return "range"


def kit_config(kit):
    """KW-FIX-17 11-05 (COORD 17:0x, AUTO-RESIGN ECO-dir class): -> (library config file or None, kit root its /work paths
    name).  A normal kit: (KIT/config.mk, KIT).  A post-route ECO iteration dir (eco_*/iN: config_eco.mk = the parent
    kit's config.mk + the ECO overrides, NO config.mk, no macros/views of its own): (DIR/config_eco.mk, the nearest
    parent kit holding config.mk) -- else (the parent kit's config.mk, that kit).  AUTO-RESIGN re-signs such dirs:
    s81 slice_station__t48 failed 'exact corner libraries require --kit/config.mk' on eco_20261105_015748_1651180/i3."""
    if not kit:
        return None, None
    k = Path(kit)
    if (k / "config.mk").is_file():
        return k / "config.mk", k
    parent = next((q for q in list(k.parents)[:3] if (q / "config.mk").is_file()), None)
    if (k / "config_eco.mk").is_file():
        return k / "config_eco.mk", parent or k
    if parent is not None and any(x.name.startswith("eco_") for x in [k] + list(k.parents)[:2]):
        return parent / "config.mk", parent
    return None, k


NOT_TIMING_READY_MARKER = "NOT_TIMING_READY"     # gen_phys.install_repair_mode (plan repair_mode = stage1): no 3_4 / 5_1 repair, a stage-1 kit only


def kit_stage(kit, environ=None):
    """-> 1 | 2 | 3: env OT_STAGE, else <kit>/stage, else 1 (the rule of stage_profile.stage; copied because stage_profile is not a bundle member
    and this file also runs from a kit copy)."""
    v = str((os.environ if environ is None else environ).get("OT_STAGE") or "").strip()
    if not v and kit:
        try:
            v = (Path(kit) / "stage").read_text().split()[0]
        except (OSError, IndexError):
            v = ""
    return int(v) if v in ("1", "2", "3") else 1


def gate_scope_mark(kit):
    """GATE-SCOPE 12-25: None, or the mark of a kit whose bind left plan findings on other types unjudged (bind_gate_scope.kit_mark).  The kit's own
    file decides that there is a question; without the tool that reads it the mark says so."""
    roots = [Path(kit)] + [Path(r) for r in (kit_config(kit)[1],) if r]
    if not any((r / "plan_gate_scope.json").is_file() for r in roots):
        return None
    try:
        import bind_gate_scope
    except ImportError as e:
        return dict(mark=f"PLAN GATE PARTLY UNJUDGED (plan unknown): plan_gate_scope.json is in the kit but bind_gate_scope.py is missing ({e})", plan_sha256="", types=[], bound=[])
    return bind_gate_scope.kit_mark(*roots)


def put_gate_scope_mark(rec, kit):
    """the mark goes into checks.plan_gate_scope and the advisories of the record; it is no reason and changes no verdict (COORD 12-25)"""
    m = gate_scope_mark(kit) if kit else None
    if m:
        rec.setdefault("checks", {})["plan_gate_scope"] = dict(verdict="REPORT", **m)
        rec["advisories"] = [a for a in (rec.get("advisories") or []) if not str(a).startswith("PLAN GATE PARTLY UNJUDGED")] + [m["mark"]]
        print(f"SIGNOFF MARK {m['mark']}", flush=True)


def own_plan_fault(kit):
    """-> the finding lines a bind or generation wrote about the kit's OWN type (schema.mark_do_not_count: KNOWN-DEFECT ...), else ''.  Set-aside
    errors of other types in the same marker (write_foreign_receipt) are not a fault of this type."""
    try:
        text = (Path(kit) / "DO_NOT_COUNT_PLAN_ERRORS").read_text(errors="replace")
    except OSError:
        return ""
    return text[text.index("KNOWN-DEFECT"):].strip()[:300] if "KNOWN-DEFECT" in text else ""


def refuse_not_timing_ready(kit, environ=None):
    """REPAIR-MODE 12-23: `signoff.py run` of a kit that carries the NOT_TIMING_READY marker, in the kit itself OR in its parent kit (kit_config root:
    an ECO folder below a marked kit is the same no-repair route), is refused WHATEVER the stage is: the full record has no stage field, so a stage
    exemption (OT_STAGE=1, an ECO folder's own stage file) could end SIGNED.  Only `signoff.py stage1` (stage=1, NOT SIGNED) may take such a kit.
    `environ` is unused (kept for the callers' signature).  A kit without the marker is untouched."""
    if not kit:
        return
    cfg, root = kit_config(kit)
    for d in dict.fromkeys([Path(kit)] + ([Path(root)] if root else [])):
        m = d / NOT_TIMING_READY_MARKER
        if m.is_file():
            raise SystemExit(f"signoff: kit {d} carries the {NOT_TIMING_READY_MARKER} marker (repair_mode stage1: 3_4 repair_design and the 5_1 incremental "
                             f"repair were skipped; {m.read_text().strip()}): `signoff.py run` is refused whatever the stage; "
                             "use `signoff.py stage1` (writes stage=1, NOT SIGNED) or run stage 2 on a regenerated kit without repair_mode")


def library_files_record(out, corners):
    """{corner: [{path, sha256}]} from each corner's libraries.json receipt (what read_liberty loaded), plus the link census numbers: never raises"""
    res = {}
    for c in corners:
        try:
            d = json.loads((Path(out) / c / "libraries.json").read_text())
            res[c] = [dict(path=x.get("path"), sha256=x.get("sha256")) for x in (d.get("libraries") or [])]
        except (OSError, ValueError, AttributeError):
            res[c] = None
    return res


def sdc_file_record(disc):
    """{path, sha256, size} of the constraint file the corners were timed with (never raises)"""
    try:
        b = Path(disc["sdc"]).read_bytes()
        return dict(path=str(disc["sdc"]), sha256=hashlib.sha256(b).hexdigest(), size=len(b))
    except (OSError, KeyError, TypeError):
        return None


def macro_libs_sha(paths):
    """{host path: sha256 or None} of the macro liberty files a corner is timed with (COORD 12-24: recorded in both the --kit and the --library-config mode)"""
    out = {}
    for p in paths or []:
        try:
            out[p] = hashlib.sha256(Path(p).read_bytes()).hexdigest()
        except OSError:
            out[p] = None
    return out


def macro_libs(kit, corner, config=None):
    """(host paths of the corner's macro liberty files, missing corner list) from shared or corner-scoped KIT/config.mk libraries.
    config = an explicit --library-config (no kit): its macro paths resolve under its own directory (SIGN-KV 12-24: it used to give [] and the SRAM was timed empty)."""
    cfg, root = kit_config(kit)
    if cfg is None and config:
        cfg = Path(config)
        root = cfg.parent if cfg.is_file() else None
    if cfg is None or root is None:
        return [], []
    kit = root
    txt = cfg.read_text(errors="replace").replace("\\\n", " ")
    libs, missing = [], []
    unscoped_missing, scoped_stems = [], set()
    field = {"tt": "TC_LIB_FILES", "ff": "BC_LIB_FILES", "ss": "WC_LIB_FILES"}[corner]
    for m in re.finditer(r"^[ \t]*(?:export[ \t]+)?(ADDITIONAL_LIBS|TC_LIB_FILES|BC_LIB_FILES|WC_LIB_FILES)[ \t]*[:+?]?=[ \t]*(.*)$", txt, re.M):
        if m.group(1) not in ("ADDITIONAL_LIBS", field):
            continue
        scoped = m.group(1) == field
        for w in m.group(2).split():
            if re.fullmatch(r"\$\((TC|BC|WC)_NLDM_LIB_FILES\)", w):
                continue  # standard cells are loaded independently for this corner
            w = w.replace("$(KIT)", "/work").replace("${KIT}", "/work")
            native = NATIVE_PDK_LIB.fullmatch(w)
            if native:
                # The corner's standard-cell selector loads and validates these;
                # they are not host-staged composed-child Liberty files.
                if scoped and native.group(3).lower() != corner:
                    missing.append(f"{w} (native PDK corner != {corner})")
                continue
            if not w.startswith("/work/"):
                missing.append(f"{w} (not under /work)")
                continue
            p = Path(kit) / w[len("/work/"):]
            cand = None
            # ORFS abstract suffixes: _tc = TT, _BC = FF, _WC = SS (S81-CORES-1115: ot_s81ph_hq_pk2_tc.lib / _BC.lib)
            mm = re.match(r"^(.*)_(ss|tt|ff|typ|tc|bc|wc)(\.lib(?:\.gz)?)$", p.name, re.I)
            if mm:
                alias = {"tt": ("tt", "typ", "tc"), "ff": ("ff", "bc"), "ss": ("ss", "wc")}[corner]
                for suf in alias:
                    for sx in (suf, suf.upper()):
                        q = p.with_name(f"{mm.group(1)}_{sx}{mm.group(3)}")
                        if q.is_file():
                            cand = q
                            break
                    if cand is not None:
                        break
                stem = mm.group(1)
            else:
                stem = p.name
                if p.is_file() and (corner == "tt" or scoped):
                    cand = p
            if cand is None:
                missing.append(f"{p.name} ({corner})")
                if not scoped:
                    unscoped_missing.append((stem, f"{p.name} ({corner})"))
            else:
                libs.append(str(cand))
                if scoped:
                    scoped_stems.add(stem)
    # An unscoped ADDITIONAL_LIBS entry is not missing for a corner whose corner-scoped field supplies a lib for the same master.
    for stem, entry in unscoped_missing:
        if stem in scoped_stems and entry in missing:
            missing.remove(entry)
    return list(dict.fromkeys(libs)), missing


CONTAINER_MOUNTS = ("/work", "/base", "/sdc", "/out")      # the only host trees run_corner mounts into the sign-off container
CONTAINER_IMAGE_ROOTS = ("/OpenROAD-flow-scripts/",)         # files that live in the image itself (platform libs / LEFs)


def container_path_preflight(libconfig, work, corner):
    """FLOW-2000 11-17 (headseg44 SRAM-libs failure): every library, LEF and macro path the ORFS config names must be
    reachable from INSIDE the sign-off container.  Before the container starts, return the list of problems:
      * a path outside /work and the image platform tree is not mounted (a host path such as <src>/physical/... named
        by a config whose /src prefix was rewritten to the host tree);
      * a /work path whose file is missing from the kit directory the container mounts as /work;
    Make variable references ($(TC_NLDM_LIB_FILES) etc.) are the image's own libraries and are not checked here."""
    problems = []
    cfg = Path(libconfig)
    if not cfg.is_file():
        return [f"config {cfg} does not exist"]
    root = Path(work) if work else cfg.parent
    txt = cfg.read_text(errors="replace").replace("\\\n", " ")
    fields = ("ADDITIONAL_LEFS", "ADDITIONAL_LIBS", "ADDITIONAL_GDS", {"tt": "TC_LIB_FILES", "ff": "BC_LIB_FILES", "ss": "WC_LIB_FILES"}[corner])
    seen = set()
    for m in re.finditer(r"^[ \t]*(?:export[ \t]+)?([A-Z_]+)[ \t]*[:+?]?=[ \t]*(.*)$", txt, re.M):
        field = m.group(1)
        if field not in fields:
            continue
        for w in m.group(2).split():
            w = w.replace("$(KIT)", "/work").replace("${KIT}", "/work")
            if "$(" in w or "${" in w:
                continue            # a make variable (the image's own standard-cell lists)
            if (field, w) in seen:
                continue
            seen.add((field, w))
            if w.startswith(CONTAINER_IMAGE_ROOTS):
                continue
            if w.startswith("/work/"):
                if not (root / w[len("/work/"):]).is_file():
                    problems.append(f"{field}: {w} is missing from the kit mounted as /work ({root})")
            elif w.startswith("/"):
                problems.append(f"{field}: {w} is not mounted in the sign-off container (only {', '.join(CONTAINER_MOUNTS)} and the image are); copy it under the kit and name it /work/...")
    return problems

# NO-ROOT 12-09 (COORD): sign-off code never escalates.  Jobs reach docker through the ot-run job shim (plain `docker`; pinned images by
# /usr/local/bin/docker = ot-docker); a sealed job has no_new_privileges, so the old escalating default left no report (75 S81 rows, 12-08).
# $SIGNOFF_DOCKER overrides (e.g. "docker --host ...").
DOCKER_DEFAULT = os.environ.get("SIGNOFF_DOCKER") or "docker"


# TOOLFIX-A2 12-21: routed_tier_check.py, the stage-1 bound die obligation judge, is a mandatory member and is listed EARLY on purpose: kit_resume.signoff_bundle_names
# cuts this tuple at its first closing round bracket, which sits in a comment further down, so a member after that point is never healed in a resumed kit.
SIGNOFF_BUNDLE = ("signoff.py", "sdc_lint.py", "face_guard.py", "io_hold_qualification.py", "pair_skew.tcl", "clock_family.tcl",
                  "kit_modes.py", "data_droop.py", "core_io_reference.py", "signoff_profile.py", "routed_tier_check.py",
                  "netlist_alias_check.py", "fwd_pad_check.py", "capc5r_ck_tap.py",
                  "route_bind.py", "route_bind_need.py", "route_digest.py", "route_geom.py", "route_rule.py", "post_edit_drc.py",
                  "route_prehook.py",
                  "drc_truth.py", "drc_truth_geo.py", "drc_truth_def.py", "kit_hooks_check.py",
                  # 12-07: MANDATORY in every kit copy (the stage-1 record cannot be written without the PG checker; 62 of 92 column kits
                  # lacked it and their routed databases came out NOT-ROUTED "No module named pg_connectivity")
                  "pg_connectivity.py", "pg_connectivity.tcl", "pg_fast.py", "pg_uf.cpp",
                  # 12-08 (S81 t11: clean routed block recorded NOT-ROUTED): the die-bay read-back check needs both; a kit made
                  # without them now fails at generation, not at record time
                  "die_bays.py", "die_real_block_check.py")
BAYS_BUNDLE = ("die_bays.py", "die_real_block_check.py")
STAGE1_DIE_BUNDLE = ("routed_tier_check.py",)       # a RUN without it goes on: only the bound die verdict fails, loudly (stage1_pg_die_bound)
PG_BUNDLE = ("pg_connectivity.py", "pg_connectivity.tcl", "pg_fast.py", "pg_uf.cpp")
# P-MERGED-GDS-NOT-RUN (QC-DRT-ECO-R2 11-26): an ECO pass dir runs the STAGED signoff.py; without these three the merged-GDS gate import fails and the
# fail-closed branch records "NOT RUN" on kits that bind only generated memory macros (gate_check = not applicable): 5 QC kits held by that alone.
OPTIONAL_SIGNOFF_BUNDLE = ("unsigned_children.py",               # CHILD-UNSIGNED 12-25: read only by a kit that lists routed, unsigned children
                           "clock_input_check.tcl", "clock_odb_check.tcl",   # UNCLOCKED 12-30: netlist clock check of the routed database
                           "bind_gate_scope.py",                 # GATE-SCOPE 12-25: read only by a kit with plan_gate_scope.json
                           "kit_tap_related_pairs.tcl",   # DIE-TIMING 11-30: never staged, so no record carried related_pairs.json
                           "odb_short_scan.py",           # LIB-INTEG 12-05 short gate (a bundle without it falls back to the runtime copy)
                           "child_clock_witness.py", "parent_boundary.py", "hard_landing.py", "landing_lib.py", "landing_lib_accepted.json",
                           "die_pg_flow.py", "pic2.py", "die_pg_stack14.py", "merged_gds_drc.py", "merged_gds_drc_pya.py", "merged_net_witness.py", "merged_net_witness_odb.py", "abstract_exact.py", "abstract_detail.py", "kvpc_exact_m45.py", "view_sources.py")


def rt_tree_of(path):
    """the rt tree a tool file runs from: <...>/rt/<sha>/tools/die_plan/<file> -> the realpath of <...>/rt/<sha> (the pinned sha dir, never the moving `current` link: realpath resolves it);
    None for a kit copy or a checkout (no rt tree above the file)"""
    p = Path(path).resolve()
    tools, sha_dir = p.parent.parent, p.parent.parent.parent
    return str(sha_dir) if p.parent.name == "die_plan" and tools.name == "tools" and sha_dir.parent.name == "rt" else None


@contextlib.contextmanager
def rt_tree_env(rt):
    """OT_RT_CURRENT = rt for the duration of the block when the caller did not set it (a set, non-blank one wins); no rt tree -> nothing is set and die_pg_flow fails by name on a missing receipt"""
    if not rt or (os.environ.get("OT_RT_CURRENT") or "").strip():
        yield
        return
    os.environ["OT_RT_CURRENT"] = rt
    try:
        yield
    finally:
        os.environ.pop("OT_RT_CURRENT", None)


def _common_flow(source, name):
    """physical/common_flow/<name> of the checkout that holds tools/die_plan `source`; a sparse checkout without
    physical/common_flow reads it from git HEAD (common_flow_src.py, DIE-KV-62 11-02).  A standalone kit copy has no
    common_flow_src.py: the plain path, as before."""
    try:
        from common_flow_src import common_flow_file
    except ImportError:
        return Path(source).parents[1] / "physical/common_flow" / name
    return common_flow_file(name, Path(source).parents[1])


# the route-binding family of SIGNOFF_BUNDLE.  A bundle copy needs all of it; a RUN without it (a kit whose signoff.py was refreshed
# alone) goes on: the DRC verdict is the router's record and the record says it was not re-measured (bind_route)
ROUTE_BINDING_BUNDLE = ("route_bind.py", "route_bind_need.py", "route_digest.py", "route_geom.py", "route_rule.py", "post_edit_drc.py", "route_prehook.py")


def signoff_bundle_sources(source=HERE, running=False):
    source = Path(source)
    paths = {name: source / name for name in SIGNOFF_BUNDLE}
    if not paths["clock_family.tcl"].is_file():
        paths["clock_family.tcl"] = _common_flow(source, "clock_family.tcl")
    if running:
        paths = {name: path for name, path in paths.items() if name not in ROUTE_BINDING_BUNDLE + PG_BUNDLE + BAYS_BUNDLE + STAGE1_DIE_BUNDLE or path.is_file()}
    missing = [name for name, path in paths.items() if not path.is_file()]
    if missing:
        raise ValueError("signoff: incomplete tool bundle: " + ", ".join(missing))
    for name in OPTIONAL_SIGNOFF_BUNDLE:
        optional = source / name
        if optional.is_file():
            paths[name] = optional
    return paths


def require_signoff_bundle():
    return signoff_bundle_sources(running=True)


# Dependencies of standalone kit hooks.  Existing custom hooks stay byte-identical;
# their missing shared helpers are shipped by the same bundle as the sign-off tool.
KIT_TOOL_DEPENDENCIES = {
    "die_real_block_check.py": ("strap_tie.py",),      # imported lazily by the bay check (KIT-STAGE-IMPORT gate)
    "abstract_exact.py": ("view_eol_lint.py", "view_eol_rule.py"),
    "view_eol_rule.py": ("merged_drc_record.py",),   # check --core (lazy import of false_pg_ports)   # VIEWEOL 11-29 (TOOL-VIEWLINT): form() lints the view it writes
    "merged_drc_record.py": ("view_sources.py",),    # imported at its top (SIGNOFF-INTEG 12-03)
    "pin_audit.py": ("native_pin_contract.py",),
    "rtl_lint.py": ("hhp_clock_mesh_role.py",),
    "ft_ports.py": ("hhp_clock_mesh_role.py",),
    "hhp_clock_mesh_role.py": ("ft_ports.py", "sdc_lint.py"),
    "orfs_hold_mm.tcl": ("macro_cts_cluster.tcl",),
    "die_sta_related.py": ("clock_components.py", "data_droop.py", "pair_slack_gate.py", "die_sta.py"),
    "die_sta.py": ("netlist_alias_check.py", "multivt.py"),
    "multivt.py": ("nomcap.py",),
    "kit_preflight.py": ("sdc_lint.py", "rtl_lint.py", "master_slice.py", "core_infra.py", "core_infra.tcl", "ft_ports.py",
                         "kit_contract.py", "die_sta_related.py", "data_droop.py", "cap_estimate.py", "view_eol_rule.py",
                         "pin_track.py", "kit_hooks_check.py"),
    "postcts_gate.tcl": ("pinreg_measure.tcl", "clock_family.tcl"),
    "pinreg_pad.tcl": ("pinreg_measure.tcl", "clock_family.tcl"),
    "tap_balance.tcl": ("clock_family.tcl", "clk_obs_halo.tcl"),
    "cts_post.tcl": ("subtree_balance.tcl", "tap_balance.tcl", "leaf_affinity.tcl", "pg_connect.tcl"),
    "grt_post.tcl": ("pg_connect.tcl",),
    "tapbal_grt.tcl": ("tap_balance.tcl", "pinreg_pad.tcl"),
    "hold_gate.tcl": ("vclk_corner.tcl",),
    "face_guard_core.py": ("face_guard.py",),
    "core_preflight.py": ("signoff.py", "face_guard.py"),
    "kit_contract.py": ("core_io_reference.py", "bound_macro_paths.py", "pin_width.py"),
    "master_slice.py": ("pin_width.py",),
    "core_infra.py": ("pin_width.py",),
}


def copy_signoff_bundle(destination, source=HERE, extra=()):
    paths = signoff_bundle_sources(source)
    destination, source = Path(destination), Path(source)
    requested = list(extra)
    if any(Path(name).name != name for name in requested):
        raise ValueError("signoff: bundle helper names must be basenames")
    pending = requested + [name for name in KIT_TOOL_DEPENDENCIES
                           if (destination / name).is_file()]
    seen = set()
    while pending:
        name = pending.pop()
        if name in seen:
            continue
        seen.add(name)
        # Preserve an already copied kit-specific hook; explicit --with roots and
        # the canonical sign-off family are copied from the requested tool source.
        if name not in paths and (name in requested or not (destination / name).is_file()):
            path = source / name
            if name in ("clock_family.tcl", "macro_cts_cluster.tcl") and not path.is_file():
                path = _common_flow(source, name)
            paths[name] = path
        pending.extend(KIT_TOOL_DEPENDENCIES.get(name, ()))
    missing = [name for name, path in paths.items() if not path.is_file()]
    if missing:
        raise ValueError("signoff: incomplete kit tool bundle: " + ", ".join(missing))
    destination.mkdir(parents=True, exist_ok=True)
    for name, path in paths.items():
        target = destination / name
        if path.resolve() != target.resolve():
            shutil.copyfile(path, target)
    # KIT_NOT_SELF_CONTAINED 12-22: the die PG flow (die_pg_flow.py, shipped above) stages the supply-join receipts from the supply_join/ beside it; a kit copy has no rt tree to fall back on,
    # so the receipts travel with the bundle.  A receipt the kit already holds with other bytes is the kit's own and is kept (die_pg_flow reports it).
    receipts = source / "supply_join"
    if receipts.is_dir() and receipts.resolve() != (destination / "supply_join").resolve():
        for path in sorted(receipts.glob("*.json")):
            target = destination / "supply_join" / path.name
            if not target.exists():
                target.parent.mkdir(exist_ok=True)
                shutil.copyfile(path, target)
    # Keep the kit-specific NOMCAP payload if the kit already staged one.
    nomcap_source = source / "nomcap_libs"
    nomcap_target = destination / "nomcap_libs"
    # NOMCAP-BUNDLE (TOOLFIX 12-26, capc5r x5): a tool tree copied without the liberty copies made a kit that routed and then
    # crashed in nomcap_dir() at sign-off.  Refuse here, when the kit is made, unless stock libraries were asked for.
    if (os.environ.get("OT_NOMCAP", "1").strip().lower() not in ("0", "off", "no", "false") and "signoff.py" in paths
            and not any((d / "MANIFEST.json").is_file() for d in (nomcap_source, nomcap_target, destination / "nomcap"))):
        raise ValueError(f"signoff: incomplete kit tool bundle: {nomcap_source}/MANIFEST.json is missing (the r708 nominal-"
                         "capacitance libraries; copy tools/die_plan/nomcap_libs into the tool tree, or OT_NOMCAP=0 = stock libraries)")
    if ((nomcap_source / "MANIFEST.json").is_file()
            and not (destination / "nomcap" / "MANIFEST.json").is_file()
            and nomcap_source.resolve() != nomcap_target.resolve()):
        nomcap_target.mkdir(exist_ok=True)
        # Install the manifest after its payload. Atomic replacement also works
        # when a prior install left a library read-only or linked to a source.
        files = sorted(nomcap_source.iterdir(), key=lambda p: (p.name == "MANIFEST.json", p.name))
        for path in files:
            target = nomcap_target / path.name
            if target.is_file() and _sha_file(path) == _sha_file(target):
                continue
            with tempfile.TemporaryDirectory(dir=nomcap_target) as tmp:
                staged = Path(tmp) / path.name
                shutil.copy2(path, staged)
                os.replace(staged, target)
    return list(paths)


def copy_core_tap_overlay(golden, destination):
    golden, destination = Path(golden), Path(destination)
    text = golden.read_text()
    lines = [line.strip() for line in text.splitlines() if line.startswith("# OT_CORE_TAP_CORNER_FILE")]
    if not lines:
        return False
    if lines != ["# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc"]:
        raise ValueError("signoff: malformed or ambiguous core-tap FF overlay marker")
    overlay = golden.with_name("core_taps_ff.sdc")
    if not overlay.is_file():
        raise ValueError("signoff: missing marked core_taps_ff.sdc")
    commands = [l for l in overlay.read_text().splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not commands:
        # SIGN-QC-REST 12-22 (cbn_q11__cl5cc92dfe): the marked overlay was a one-line comment, so the FF run silently used the TT early delivery
        # (-568.1 instead of -455.57 on clk_c0..c3).  A marker promises FF values: an overlay without one command is a NOT SIGNED, not a TT-timed FF corner.
        raise ValueError("signoff: core_taps_ff.sdc is marked but holds no command (comments only): the FF corner would use the TT early delivery")
    if "# CP2 early core tap" in text and not any(l.lstrip().startswith("set_clock_latency") for l in commands):
        raise ValueError("signoff: the kit has early core taps but core_taps_ff.sdc sets no clock latency: the FF corner would use the TT early delivery")
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(overlay, destination / overlay.name)
    return True


def _lib_groups(text, keyword):
    """Yield named Liberty groups while respecting quoted strings and escapes."""
    pattern = re.compile(r'\b' + re.escape(keyword) + r'\s*\(([^)]*)\)\s*\{')
    position = 0
    while (match := pattern.search(text, position)):
        depth, quoted, escaped = 1, False, False
        index = match.end()
        while index < len(text) and depth:
            char = text[index]
            if escaped:
                escaped = False
            elif char == '\\':
                escaped = True
            elif char == '"':
                quoted = not quoted
            elif not quoted:
                depth += (char == '{') - (char == '}')
            index += 1
        if depth:
            raise ValueError('unterminated Liberty group')
        yield match.group(1).strip().strip('"'), text[match.end():index - 1]
        position = index


def clock_model_coverage(library_files, instantiated_masters, expected_sha256=None):
    """Pure, fail-closed composed-child endpoint detector, reusable by die STA.

    Inputs are the actual selected libraries and exact sequential endpoint
    master names. Clock-to-Q alone is not a composed-child marker: an ordinary
    SRAM has that arc too. Nonzero clock_tree_path + is_macro_cell is the
    capability marker here. No latency correction or expansion is performed.
    """
    result = dict(schema='opentallas.clock_endpoint_coverage.v1',
                  raw_pair_basis='visible_clock_pins', models=[])
    try:
        if instantiated_masters is None:
            raise ValueError('actual instantiated clock endpoint masters unavailable')
        masters = set(instantiated_masters)
        result['instantiated_masters'] = sorted(masters)
        for filename in library_files:
            path = Path(filename)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if expected_sha256 is not None and expected_sha256.get(str(path)) != digest:
                raise ValueError(f'consumed Liberty hash mismatch: {path}')
            text = gzip.open(path, 'rt').read() if path.suffix == '.gz' else path.read_text()
            text = re.sub(r'"(?:\\.|[^"\\])*"|/\*.*?\*/|//[^\n]*',
                          lambda match: match.group(0) if match.group(0).startswith('"') else ' ', text, flags=re.S)
            unit = re.search(r'\btime_unit\s*:\s*"([^"]+)"', text)
            if not re.search(r'\b(?:min|max)_clock_tree_path\b', text):
                continue
            for master, body in _lib_groups(text, 'cell'):
                if master not in masters or not re.search(r'\bis_macro_cell\s*:\s*true\s*;', body):
                    continue
                tree_paths = {}
                for _, timing in _lib_groups(body, 'timing'):
                    marker = re.search(r'\btiming_type\s*:\s*((?:min|max)_clock_tree_path)\s*;', timing)
                    if not marker:
                        continue
                    values = []
                    for table in re.findall(r'\bvalues\s*\(\s*"([^"]*)"\s*\)', timing, re.S):
                        values.extend(float(word) for word in re.split(r'[,\s]+', table.replace('\\\n', ' ')) if word)
                    if not values or not all(math.isfinite(value) for value in values):
                        raise ValueError(f'invalid clock_tree_path values: {path}:{master}')
                    tree_paths.setdefault(marker.group(1), []).extend(values)
                if not any(value != 0 for values in tree_paths.values() for value in values):
                    continue
                model = dict(master=master, liberty=str(path), liberty_sha256=digest,
                             marker='is_macro_cell + nonzero clock_tree_path', clock_tree_path_values=tree_paths,
                             liberty_time_unit=unit.group(1) if unit else None)
                corner = re.search(r'_(tt|ff|ss)\.lib(?:\.gz)?$', path.name)
                export = path.parent / ('export_' + corner.group(1) + '.tcl') if corner else None
                if export and export.is_file():
                    producer = export.read_text()
                    model['export_provenance'] = dict(path=str(export),
                        sha256=hashlib.sha256(export.read_bytes()).hexdigest(),
                        write_timing_model='write_timing_model' in producer,
                        read_spef='read_spef' in producer, propagated_clock='set_propagated_clock' in producer)
                result['models'].append(model)
        unexpanded = bool(result['models'])
        result.update(status='UNEXPANDED_CHILD_ETM' if unexpanded else 'NO_UNEXPANDED_CHILD_ETM',
                      verdict='NOT RUN' if unexpanded else 'PASS',
                      expanded_child_flop_pairs='NOT RUN' if unexpanded else 'NO_LUMPED_CHILD_CLOCKS')
    except (OSError, ValueError, TypeError) as error:
        result.update(status='UNAVAILABLE', verdict='NOT RUN', expanded_child_flop_pairs='NOT RUN', reason=str(error))
    return result


# COORD ruling 11-02 19:2x (d) (FLOW-22): a composed-child parent counts the child endpoints through the child's SIGNED
# ETM clock arrival (block arrival contract, OWNER 12.25; standard hierarchical STA) -- default-on.  A model is covered
# only when ALL of this holds, else the coverage stays UNEXPANDED_CHILD_ETM / NOT RUN (fail closed):
#   * the consumed Liberty sits next to the child's signed-view provenance (tools/autopilot/export_view.py):
#     <libdir>/<master>.provenance.json, <libdir>/<master>/provenance.json or <libdir>/provenance.json (type = master;
#     the Liberty's real path is searched too, so a kit symlink into the view dir works);
#   * that provenance is a complete signed view (views_status 'signoff') whose files_sha256[<lib name>] is the sha256
#     of the consumed Liberty (the ETM is the one exported from that child's sign-off);
#   * its signoff.json exists, has the recorded sha256 and verdict SIGNED;
#   * the child is signed at the SAME flow tag as this sign-off (OT_FLOW_TAG / --flow-tag, set by resign.py): the
#     child's kind:resign PROVENANCE.json next to its signoff/ dir (else the view's own flow_tag), and its post-route
#     LEC is EQUIVALENT.
FLOW_TAG_ENV = 'OT_FLOW_TAG'


def _sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def _child_view_provenance(liberty, master):
    seen = []
    for d in dict.fromkeys([Path(liberty).parent, Path(os.path.realpath(liberty)).parent]):
        for f in (d / f'{master}.provenance.json', d / master / 'provenance.json', d / 'provenance.json'):
            if f in seen or not f.is_file():
                continue
            seen.append(f)
            x = json.loads(f.read_text())
            if f.name == 'provenance.json' and f.parent == d and (x.get('type') or (x.get('kit') or {}).get('module')
                                                                  or master) != master:
                continue
            return f, x
    raise ValueError(f'no signed child view provenance next to {liberty}')


def signed_child_etm(model, flow_tag):
    """Evidence that one unexpanded child ETM is its SIGNED child's own export at this flow tag; raises ValueError."""
    master, lib = model['master'], Path(model['liberty'])
    if not flow_tag:
        raise ValueError(f'parent flow tag unknown ({FLOW_TAG_ENV} / --flow-tag unset)')
    pf, prov = _child_view_provenance(lib, master)
    if prov.get('views_status') != 'signoff':
        raise ValueError(f'{pf}: view status {prov.get("views_status")!r}, not a complete signed view')
    ex = prov.get('export') or {}
    files = ex.get('files_sha256') or prov.get('files_sha256') or {}
    names = [k for k in files if Path(k).name == lib.name]
    if not names or files[names[0]] != model['liberty_sha256']:
        raise ValueError(f'{lib.name}: sha256 differs from the signed view export {pf}')
    so = ex.get('signoff')
    if so and not Path(so).is_absolute():
        so = str((pf.parent / so).resolve())
    if not so or not Path(so).is_file():
        raise ValueError(f'{pf}: child signoff.json {so} unavailable')
    if ex.get('signoff_sha256') and _sha_file(so) != ex['signoff_sha256']:
        raise ValueError(f'{so}: sha256 differs from the view export record')
    sd = json.loads(Path(so).read_text())
    if sd.get('verdict') != 'SIGNED':
        raise ValueError(f'{so}: child verdict {sd.get("verdict")!r}')
    rp = Path(so).parent.parent / 'PROVENANCE.json'
    rec = json.loads(rp.read_text()) if rp.is_file() else {}
    if rec.get('kind') == 'resign' and rec.get('verdict') in (None, 'SIGNED'):
        tag, lec = rec.get('flow_tag'), rec.get('lec')
        lec = lec if not lec or os.path.isabs(lec) else str(rp.parent / lec)
        lv = json.loads(Path(lec).read_text()).get('verdict') if lec and Path(lec).is_file() else rec.get('lec_verdict')
        basis = str(rp)
    else:
        tag, lv, basis = prov.get('flow_tag') or sd.get('flow_tag'), (prov.get('chain') or {}).get('lec_verdict'), str(pf)
    if not tag:   # COORD 11-06 05:2x: the child counts at its OWN signed tag (libs = its export, routed LEC EQ)
        raise ValueError(f'{pf}: child signed flow tag unknown')
    if lv != 'EQUIVALENT':
        raise ValueError(f'child post-route LEC {lv!r}')
    return dict(view_provenance=str(pf), signoff=str(so), flow_tag=tag, parent_flow_tag=flow_tag, flow_basis=basis,
                lec_verdict=lv)


def apply_signed_child_etms(result, flow_tag):
    """UNEXPANDED_CHILD_ETM -> SIGNED_CHILD_ETM (PASS) when every model is a signed child ETM at this flow tag."""
    if result.get('status') != 'UNEXPANDED_CHILD_ETM':
        return result
    misses = []
    for model in result['models']:
        try:
            model['signed_child_etm'] = signed_child_etm(model, flow_tag)
        except (OSError, ValueError, TypeError, KeyError) as error:
            model['signed_child_etm_miss'] = str(error)
            misses.append(f"{model.get('master')}: {error}")
    result['signed_child_etm_rule'] = ('COORD 11-02 19:2x (d) + 11-06 05:2x: child endpoints via the SIGNED child ETM '
                                       '(libs byte-equal to its signed export, routed LEC EQ) at its own signed tag')
    if misses:
        result['signed_child_etm_misses'] = misses
        return result
    result.update(status='SIGNED_CHILD_ETM', verdict='PASS', flow_tag=flow_tag,
                  expanded_child_flop_pairs='BLOCK_ARRIVAL_CONTRACT (signed child ETM)')
    return result


def consumed_clock_model_coverage(receipt_path, disc, masters, mapping_errors=0, flow_tag=None):
    """Map exact container-library receipt paths to their immutable host inputs."""
    try:
        if mapping_errors != 0:
            raise ValueError('clock endpoint master inventory incomplete')
        receipt = json.loads(Path(receipt_path).read_text())
        if receipt.get('status') != 'LOADED' or not isinstance(receipt.get('libraries'), list):
            raise ValueError('exact loaded-library receipt unavailable')
        root = Path(disc['kit']) if disc.get('kit') else Path(disc['library_config']).parent
        files, expected, consumed = [], {}, {}
        for row in receipt['libraries']:
            source = row['path']
            # These are the exact native PDK groups, not composed child models.
            if NATIVE_PDK_LIB.fullmatch(source):
                continue
            if '..' in Path(source).parts:
                raise ValueError(f'consumed non-PDK Liberty host mapping unavailable: {source}')
            if source.startswith(NOMCAP_MOUNT):
                # NOMCAP-MAP (FLOW-OPS-R2 11-21): the r708 nominal clock-pin-cap copies are mounted at /nomcap from
                # nomcap_dir() (corner session mounts); the receipt sha256 still has to match the host file byte-exact.
                ncd = nomcap_dir()
                if ncd is None:
                    raise ValueError(f'consumed non-PDK Liberty host mapping unavailable (OT_NOMCAP off): {source}')
                host = Path(ncd) / source[len(NOMCAP_MOUNT):]
            elif source.startswith('/work/'):
                host = root / source[len('/work/'):]
            else:
                raise ValueError(f'consumed non-PDK Liberty host mapping unavailable: {source}')
            files.append(host); expected[str(host)] = row['sha256']; consumed[str(host)] = source
        result = clock_model_coverage(files, masters, expected)
        for model in result['models']:
            model['consumed_liberty'] = consumed[model['liberty']]
        result['library_receipt'] = str(receipt_path)
        return apply_signed_child_etms(result, os.environ.get(FLOW_TAG_ENV) if flow_tag is None else flow_tag)
    except (OSError, ValueError, TypeError, KeyError) as error:
        return dict(schema='opentallas.clock_endpoint_coverage.v1', status='UNAVAILABLE', verdict='NOT RUN',
                    raw_pair_basis='visible_clock_pins', expanded_child_flop_pairs='NOT RUN', models=[], reason=str(error))

# ---- the OpenSTA session (one corner) -----------------------------------------------------------------------------
def _clock_family_tcl():
    for p in (REPO / "physical/common_flow/clock_family.tcl", HERE / "clock_family.tcl"):   # repo, or a kit copy
        if p.is_file():
            return p.read_text()
    return ""



# Opt-in corner-specific core clock reference.  Preserve the golden-SDC timing
# above and change the ONE shared virtual clock, hence both input and output
# budgets coherently.  Never change clock period, uncertainty, or IO delays.
FF_VCLK_TCL = r"""
@CLOCK_FAMILY@
set so_ff_regs {}
ot_cf_sync
foreach p [all_registers -clock_pins] { dict set so_ff_regs [regsub {/[^/]+$} [get_full_name $p] {}] $p }
set so_ff_data {}
set so_ff_async {}
foreach p [all_registers -async_pins] { dict set so_ff_async [get_full_name $p] 1 }
foreach p [all_registers -data_pins] {
  set n [get_full_name $p]
  if {![dict exists $so_ff_async $n]} { dict set so_ff_data $n 1 }
}
set so_ff_bnd {}
if {[llength $so_din]} {
  foreach p [get_fanout -from $so_din -flat -endpoints_only -trace_arcs all] {
    set n [get_full_name $p]
    if {![dict exists $so_ff_data $n]} continue
    set i [regsub {/[^/]+$} $n {}]
    if {[dict exists $so_ff_regs $i]} { dict set so_ff_bnd $i 1 }
  }
}
if {[llength [all_outputs]]} {
  foreach p [get_fanin -to [all_outputs] -flat -startpoints_only -trace_arcs all] {
    set i [regsub {/[^/]+$} [get_full_name $p] {}]
    if {[dict exists $so_ff_regs $i]} { dict set so_ff_bnd $i 1 }
  }
}
set so_ff_sum 0.0
set so_ff_n 0
set so_ff_bad 0
set so_ff_clk_sum 0.0
set so_ff_clk_n 0
set so_ff_tap_sum 0.0
set so_ff_tap_n 0
set so_ff_clocks {}
if {[llength [info commands ot_cf_refresh]]} { catch {ot_cf_refresh} }
@HARD_PRE@
ot_cf_sync
dict for {i unused} $so_ff_bnd {
  set p [dict get $so_ff_regs $i]
  set cl [ot_cf_clocks $p]
  set a ""
  if {[llength $cl] == 1} {
    dict set so_ff_clocks [get_full_name [lindex $cl 0]] 1
    if {[llength [info commands ot_cf_wire]]} { catch {set a [ot_cf_wire $p [lindex $cl 0]]} }
    if {$a eq ""} { catch {set a [get_property $p arrival_max_rise]} }
  }
  if {![string is double -strict $a] || [regexp -nocase {inf|nan} $a]} { incr so_ff_bad; continue }
@HARD_ADD@
  set so_ff_sum [expr {$so_ff_sum + $a}]
  incr so_ff_n
  if {[llength $cl] == 1 && [get_full_name [lindex $cl 0]] eq "clk"} {
    set so_ff_clk_sum [expr {$so_ff_clk_sum + $a}]
    incr so_ff_clk_n
  }
  if {[llength $cl] == 1 && [regexp {^clk_clk_t[0-9]+$} [get_full_name [lindex $cl 0]]]} {
    set so_ff_tap_sum [expr {$so_ff_tap_sum + $a}]
    incr so_ff_tap_n
  }
}
@HARD_POST@
# FLOW-30 11-04: vclk stands for the local clock.  Registers on a forwarded clock (S81 station u_cland_monitor_N rings:
# no OT_FWD_RING_INPUTS tag, so _fwd_ring_tcl keeps them) are not in its reference; with clk present the mean is over clk.
set so_ff_other 0
if {[dict size $so_ff_clocks] > 1 && [dict exists $so_ff_clocks clk] && $so_ff_clk_n > 0} {
  set so_ff_other [expr {$so_ff_n - $so_ff_clk_n}]
  set so_ff_sum $so_ff_clk_sum
  set so_ff_n $so_ff_clk_n
  set so_ff_clocks [dict create clk 1]
}
# DIE-S81-85 11-09: no boundary register on clk, but on the core's early clock taps of the same die clock (one
# create_clock per tap port clk_t<N>, named clk_clk_t<N>, same period): vclk stands for them, the mean is over the
# tap-clocked registers and forwarded clocks stay excluded.  S81 station t51 vE: 0 on clk, 41 tap clocks + 2 forwarded.
# A kit with any boundary register on clk keeps the FLOW-30 clk-only mean unchanged.
if {[dict size $so_ff_clocks] > 1 && $so_ff_clk_n == 0 && $so_ff_tap_n > 0} {
  set so_ff_other [expr {$so_ff_n - $so_ff_tap_n}]
  set so_ff_sum $so_ff_tap_sum
  set so_ff_n $so_ff_tap_n
  set so_ff_clocks [dict create clk_taps 1]
}
if {[llength $so_vclk] == 1 && $so_ff_n > 0 && $so_ff_bad == 0 && [dict size $so_ff_clocks] == 1} {
  set so_ff_mean [expr {$so_ff_sum / $so_ff_n}]
  set_clock_latency -source $so_ff_mean [lindex $so_vclk 0]
  so FF_VCLK applied mode pin_flop_mean clock [get_full_name [lindex $so_vclk 0]] latency_ps [format %.6f $so_ff_mean] samples $so_ff_n missing $so_ff_bad clocks [dict size $so_ff_clocks] forwarded_excluded $so_ff_other
} else {
  set so_reference_ok 0
  so FF_VCLK unavailable mode pin_flop_mean vclks [llength $so_vclk] samples $so_ff_n missing $so_ff_bad
}
@HARD_NOTE@
"""

# GATE-HOLES / WING-HOLD 12-05: a kit whose boundary registers are ALL hard macros (S81 BF wing: the one core u_c) has
# no boundary flop in the parent netlist: the clock arrival at a macro clock PIN lacks the tree inside the macro (the ETM
# min/max_clock_tree_path; its setup / hold arcs already include it).  Rebinding vclk to the bare pin launches the parent
# that much before the macro's flops capture (armC wing, FF: -309.56 ps on 777 port bits).
# PARENT-HOLD 12-05 (FABLE-REVIEW-R2 N1): the local view cannot know where inside [min, max] tree path the parent
# launches.  The first form took the MIDPOINT (wing 327.6 ps) and read +11.01; the measured passing window is 310..~420
# ps after the clock pin and the minimum tree path is 296.7, so a parent matched to the earliest macro flop fails by
# ~13 ps while the record said PASS and carried no parent obligation.  The reference is now the EARLIEST one, pin
# arrival + minimum rise tree path (the smallest over the boundary macros, never a mean): an input-port hold miss at
# that reference is the normal port_only_needs_parent case.  The session also prints the worst boundary slacks
# (FF_VCLK_HARD_WINDOW) so the record states the passing parent launch window, and the record carries the
# io_hold_parent obligation whenever this reference is applied (advisory under R-MINIMAL; no gate added).
# A kit with any other boundary register is unchanged, and its session text is byte-identical when no bound macro
# library carries a clock tree.
FF_HARD_PRE_TCL = r"""set so_ff_hmin {@HARD_MIN@}
set so_ff_hmax {@HARD_MAX@}
set so_ff_hard [expr {[dict size $so_ff_bnd] > 0}]
set so_ff_hlo ""
set so_ff_hhi ""
set so_ff_hpin 0.0
set so_ff_htmin ""
set so_ff_htmax ""
dict for {i unused} $so_ff_bnd {
  if {![dict exists $so_ff_hmin [get_property [[dict get $so_ff_regs $i] instance] ref_name]]} { set so_ff_hard 0; break }
}"""
FF_HARD_ADD_TCL = r"""  if {$so_ff_hard} {
    set hm [get_property [$p instance] ref_name]
    set hlo [dict get $so_ff_hmin $hm]
    set hhi [dict get $so_ff_hmax $hm]
    set so_ff_hpin [expr {$so_ff_hpin + $a}]
    if {$so_ff_hlo eq "" || $a + $hlo < $so_ff_hlo} { set so_ff_hlo [expr {$a + $hlo}] }
    if {$so_ff_hhi eq "" || $a + $hhi > $so_ff_hhi} { set so_ff_hhi [expr {$a + $hhi}] }
    if {$so_ff_htmin eq "" || $hlo < $so_ff_htmin} { set so_ff_htmin $hlo }
    if {$so_ff_htmax eq "" || $hhi > $so_ff_htmax} { set so_ff_htmax $hhi }
    set a [expr {$a + $hlo}]
  }"""
# the earliest sample stands for every sample: the mean below (and its clk-only / tap-only forms) becomes that value
FF_HARD_POST_TCL = r"""if {$so_ff_hard && $so_ff_n > 0} {
  set so_ff_sum [expr {$so_ff_hlo * $so_ff_n}]
  set so_ff_clk_sum [expr {$so_ff_hlo * $so_ff_clk_n}]
  set so_ff_tap_sum [expr {$so_ff_hlo * $so_ff_tap_n}]
}"""
FF_HARD_NOTE_TCL = r"""if {$so_ff_hard && $so_ff_n > 0 && $so_reference_ok} { so FF_VCLK_HARD_INSERTION boundary_macros [dict size $so_ff_bnd] reference min_tree used_ps [format %.6f $so_ff_hlo] latest_ps [format %.6f $so_ff_hhi] pin_mean_ps [format %.6f [expr {$so_ff_hpin / $so_ff_n}]] tree_min_ps [format %.6f $so_ff_htmin] tree_max_ps [format %.6f $so_ff_htmax] } else { set so_ff_hard 0 }"""
# worst boundary slack per direction at the applied reference.  vclk launches the inputs and captures the outputs, so a
# later vclk moves input hold up and output hold down ps for ps (setup the other way): the record derives the window.
# Each find_timing_paths result is read before the next call (a later call frees the earlier PathEnds).
FF_HARD_WINDOW_TCL = r"""if {[info exists so_ff_hard] && $so_ff_hard && [llength $so_vclk] == 1 && $so_reference_ok} {
  set so_hw {}
  foreach so_hw_mm {min max} {
    foreach so_hw_dir {in out} {
      set so_hw_s nan
      catch {
        if {$so_hw_dir eq "in"} {
          if {![llength $so_din]} { error none }
          set so_hw_pe [find_timing_paths -path_delay $so_hw_mm -from $so_din -group_path_count 5000 -endpoint_path_count 1 -slack_max 1e+30 -sort_by_slack]
        } else {
          if {![llength [all_outputs]]} { error none }
          set so_hw_pe [find_timing_paths -path_delay $so_hw_mm -to [all_outputs] -group_path_count 5000 -endpoint_path_count 1 -slack_max 1e+30 -sort_by_slack]
        }
        foreach so_pe $so_hw_pe {
          set so_hw_io [expr {$so_hw_dir eq "in" ? [[get_property $so_pe endpoint] is_top_level_port] : [[get_property $so_pe startpoint] is_top_level_port]}]
          if {$so_hw_io} continue
          set so_hw_s [format %.2f [get_property $so_pe slack]]
          break
        }
      }
      lappend so_hw ${so_hw_mm}_${so_hw_dir} $so_hw_s
    }
  }
  so FF_VCLK_HARD_WINDOW {*}$so_hw
  so FF_VCLK_HARD_PORTS {*}[lsort -unique [lmap p $so_din {regsub {\[[0-9]+\]$} [get_full_name $p] {}}]]
}
"""


def ff_vclk_tcl(hard_ins=None):
    """the vclk rebind block; hard_ins {macro master: (min, max) internal rise clock tree path ps} (hard_core_insertion)"""
    t = FF_VCLK_TCL
    if not hard_ins:
        for key in ("@HARD_PRE@", "@HARD_ADD@", "@HARD_POST@", "@HARD_NOTE@"):
            t = t.replace(key + "\n", "")
        return t
    lo = " ".join(f"{m} {v[0]:.6f}" for m, v in sorted(hard_ins.items()))
    hi = " ".join(f"{m} {v[1]:.6f}" for m, v in sorted(hard_ins.items()))
    return (t.replace("@HARD_PRE@", FF_HARD_PRE_TCL.replace("@HARD_MIN@", lo).replace("@HARD_MAX@", hi))
            .replace("@HARD_ADD@", FF_HARD_ADD_TCL).replace("@HARD_POST@", FF_HARD_POST_TCL)
            .replace("@HARD_NOTE@", FF_HARD_NOTE_TCL))


def hard_core_insertion(library_files):
    """{master: (min ps, max ps)} for every is_macro_cell ETM with a positive internal clock tree: the smallest rise
    min_clock_tree_path value and the largest rise max_clock_tree_path value over every clock pin and table entry of
    the cell (ps libraries only).  An unreadable library contributes nothing, which leaves the pin-arrival reference
    as before."""
    out = {}
    for filename in library_files or ():
        path = Path(filename)
        try:
            text = gzip.open(path, "rt").read() if path.suffix == ".gz" else path.read_text()
            if "_clock_tree_path" not in text or not re.search(r'\btime_unit\s*:\s*"1ps"', text):
                continue
            for master, body in _lib_groups(text, "cell"):
                if not re.search(r"\bis_macro_cell\s*:\s*true\s*;", body):
                    continue
                rise = {}
                for _, timing in _lib_groups(body, "timing"):
                    kind = re.search(r"\btiming_type\s*:\s*(min|max)_clock_tree_path\s*;", timing)
                    if not kind:
                        continue
                    for _, table in _lib_groups(timing, "cell_rise"):
                        for row in re.findall(r'\bvalues\s*\(\s*"([^"]*)"', table):
                            rise.setdefault(kind[1], []).extend(float(w) for w in re.split(r"[,\s\\]+", row) if w)
                if set(rise) == {"min", "max"}:
                    lo, hi = min(rise["min"]), max(rise["max"])
                    if math.isfinite(lo) and math.isfinite(hi) and 0 < lo <= hi:
                        out[master] = (lo, hi)
        except (OSError, ValueError):
            continue
    return out


def hard_reference(corner):
    """{used_ps, latest_ps, pin_mean_ps, tree_min_ps, tree_max_ps, hold/setup slacks, windows} from a corner result
    whose session applied the hard-macro reference; None otherwise.  Windows are vclk latencies [lo, hi] (None = that
    side has no boundary path); *_after_pin_ps is the same window as parent launch time after the macro clock pin."""
    ins = _kvlist((corner or {}).get("ff_vclk_hard") or "")
    if ins.get("used_ps") is None:
        return None
    out = {k: _f(ins.get(k)) for k in ("used_ps", "latest_ps", "pin_mean_ps", "tree_min_ps", "tree_max_ps")}
    out["boundary_macros"] = _f(ins.get("boundary_macros"))
    out["reference"] = ins.get("reference")
    win = {k: _f(v) for k, v in _kvlist((corner or {}).get("ff_vclk_hard_window") or "").items()}
    fin = lambda x: x is not None and math.isfinite(x)  # noqa: E731
    L, pin = out["used_ps"], out["pin_mean_ps"]
    for kind, up, down in (("hold", "min_in", "min_out"), ("setup", "max_out", "max_in")):
        lo = L - win[up] if fin(win.get(up)) else None
        hi = L + win[down] if fin(win.get(down)) else None
        out[kind] = dict(in_ps=win.get(up if kind == "hold" else down), out_ps=win.get(down if kind == "hold" else up),
                         window_vclk_ps=[lo, hi],
                         window_after_pin_ps=[None if lo is None else lo - pin, None if hi is None else hi - pin],
                         empty=lo is not None and hi is not None and lo > hi)
    # the far end of the reference range: outputs captured by a parent matched to the LATEST macro flop
    d = out["latest_ps"] - L
    h = out["hold"]
    out["hold"]["out_at_latest_ps"] = h["out_ps"] - d if fin(h["out_ps"]) else None
    out["hold"]["in_at_midpoint_ps"] = h["in_ps"] + d / 2.0 if fin(h["in_ps"]) else None
    out["setup"]["in_at_latest_ps"] = out["setup"]["in_ps"] - d if fin(out["setup"]["in_ps"]) else None
    out["ports"] = ((corner or {}).get("ff_vclk_hard_ports") or "").split()
    return out


# FLOW-FIX 10-25 'bound-ff' (hard-core latency contract kits, ROOT-MERGE2: no rebind inside a core): the FF session
# times IO against the kit's DECLARED FF insertion (sdc_lint ctx insertion_ff_ps, the same value the in-flow FF hold
# repair bound), never silently against the single SDC (TT) vclk latency.
FF_BOUND_TCL = r"""
if {[llength $so_vclk] == 1} {
  set_clock_latency -source @FF_BOUND@ [lindex $so_vclk 0]
  so FF_VCLK applied mode bound_ff clock [get_full_name [lindex $so_vclk 0]] latency_ps @FF_BOUND@
} else {
  set so_reference_ok 0
  so FF_VCLK unavailable mode bound_ff vclks [llength $so_vclk]
}
"""

EXACT_TIMING_LIBRARIES_TCL = r"""# Resolve the exact libraries selected by this kit's ORFS make configuration.
# No directory glob or installed-version fallback is permitted.
proc ot_lib_json_string {value} {
  return "\"[string map [list \\ \\\\ \" \\\" \n \\n \r \\r \t \\t] $value]\""
}
proc ot_lib_validate {corner files} {
  if {$corner ni {TT FF SS}} {error "OT_TIMING_LIBS: unsupported corner $corner"}
  if {![llength $files]} {error "OT_TIMING_LIBS: empty exact library list"}
  set seen {}; set groups {}; set present {}
  foreach f $files {
    if {[file pathtype $f] ne "absolute"} {error "OT_TIMING_LIBS: relative library $f"}
    if {[regexp {[*?\[\]$]} $f] || ![file isfile $f]} {error "OT_TIMING_LIBS: missing or unresolved library $f"}
    set path [file normalize $f]
    if {[dict exists $seen $path]} {error "OT_TIMING_LIBS: duplicate library $f"}
    dict set seen $path 1
    if {[regexp {^asap7sc7p5t_([^_]+)_(RVT|LVT|SLVT)_(TT|FF|SS)_nldm_} [file tail $f] -> group vt actual]} {
      if {$actual ne $corner} {error "OT_TIMING_LIBS: wrong corner $f"}
      set key $group/$vt
      if {[dict exists $groups $key]} {error "OT_TIMING_LIBS: ambiguous installed versions for $key"}
      dict set groups $key $path
      dict set present $group 1
    } elseif {[regexp -nocase {_(tt|ff|ss|typ)\.lib(?:\.gz)?$} [file tail $f] -> actual]} {
      set actual [string toupper $actual]
      if {$actual eq "TYP"} {set actual TT}
      if {$actual ne $corner} {error "OT_TIMING_LIBS: wrong macro corner $f"}
    }
  }
  foreach group {AO INVBUF OA SEQ SIMPLE} {
    if {![dict exists $present $group]} {error "OT_TIMING_LIBS: missing standard-cell group $group"}
  }
  return $files
}
# NOMCAP-1118 (OWNER r708): nominal input-pin load on clock buffer/inverter cells and sequential CLK pins.  A container
# that mounts the repo copies (tools/die_plan/nomcap_libs, MANIFEST.json) names them in OT_NOMCAP_DIR; the stock ORFS
# INVBUF/SEQ RVT libraries a kit config selects are then replaced by the copy of the same base name (SEQ gains .gz).
# OT_NOMCAP=0 keeps the stock libraries.  Kits generated with the switch on already name /work/nomcap in config.mk.
proc ot_lib_nomcap {files} {
  if {![info exists ::env(OT_NOMCAP_DIR)] || $::env(OT_NOMCAP_DIR) eq ""} {return $files}
  if {[info exists ::env(OT_NOMCAP)] && [string tolower $::env(OT_NOMCAP)] in {0 off no false}} {return $files}
  set out {}; set n 0
  foreach f $files {
    set t [file tail $f]
    if {[string match /OpenROAD-flow-scripts/* $f] && [regexp {^asap7sc7p5t_(INVBUF|SEQ)_RVT_(TT|FF|SS)_nldm_[0-9]+\.lib(\.gz)?$} $t]} {
      set c [file join $::env(OT_NOMCAP_DIR) [expr {[string match *.gz $t] ? $t : "$t.gz"}]]
      if {![file isfile $c]} {error "OT_NOMCAP: $c missing (OT_NOMCAP_DIR mounted without the r708 copies)"}
      lappend out $c; incr n
    } else {lappend out $f}
  }
  puts "OT_NOMCAP r708 replaced $n stock INVBUF/SEQ libraries from $::env(OT_NOMCAP_DIR)"
  return $out
}
proc ot_lib_resolve {corner {config /work/config.mk}} {
  if {![file isfile $config]} {error "OT_TIMING_LIBS: missing exact ORFS config $config"}
  set field [dict get {TT TC_LIB_FILES FF BC_LIB_FILES SS WC_LIB_FILES} $corner]
  set output [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow "DESIGN_CONFIG=$1" "print-$2"} otlibs $config $field]
  set records {}
  foreach line [split $output \n] {
    if {[regexp "^${field}\\s*\[:=\]\\s*(.*)$" $line -> value]} {lappend records $value}
  }
  if {[llength $records] != 1} {error "OT_TIMING_LIBS: missing or ambiguous make $field result"}
  set files [ot_lib_nomcap [regexp -all -inline {\S+} [lindex $records 0]]]
  return [ot_lib_validate $corner $files]
}
proc ot_lib_load {corner receipt {config /work/config.mk}} {
  if {[file exists $receipt]} {file rename $receipt ${receipt}.previous.[clock clicks]}
  set files [ot_lib_resolve $corner $config]
  set rows {}
  foreach f $files {
    set digest [lindex [exec sha256sum -- $f] 0]
    lappend rows "{\"path\":[ot_lib_json_string $f],\"sha256\":[ot_lib_json_string $digest]}"
  }
  set digest [lindex [exec sha256sum -- $config] 0]
  # KW-FIX-5 11-04: K/.busfit/<lib> = this lib plus the LEF pins the module does not have (no arcs); all_registers segfaults
  # without them.  The receipt above and every view hash stay on the kit lib.
  foreach f $files {
    set g [file join [file dirname [file dirname $f]] .busfit [file tail $f]]
    set use $f
    if {[file exists $g]} {
      # only a fit made from exactly this kit lib; a stale one would read old timing arcs under this lib's receipt
      set c [open $g]; gets $c h; close $c
      if {[string first [lindex [exec sha256sum -- $f] 0] $h] >= 0} {set use $g}
    }
    read_liberty $use
  }
  set fp [open $receipt w]
  puts $fp "{\"status\":\"LOADED\",\"corner\":[ot_lib_json_string $corner],\"source\":\"ORFS make print corner LIB_FILES\",\"config\":[ot_lib_json_string $config],\"config_sha256\":[ot_lib_json_string $digest],\"libraries\":\[[join $rows ,]\]}"
  close $fp
  puts "OT_TIMING_LIBS $corner exact_count [llength $files] receipt $receipt"
  return $files
}
"""

SESSION_TCL = r"""
proc so {k args} { puts "SO $k [join $args { }]" }
proc so_ps {t} { if {$t eq "" || [regexp -nocase {inf|nan} $t]} { return "nan" }; return [format %.2f [sta::time_sta_ui $t]] }
@TIMING_LIBRARIES@
ot_lib_load @C@ /out/libraries.json
read_db /base/@ODB@
# FLOW 10-26 PG: every POWER/GROUND MTerm of every instance master bound to a net of that type in the signed ODB
# (global_connect skips dont_touch cells: s8b ot_ms_* spine buffers had VDD/VSS open in 6_final.odb).
set so_pg_terms 0; set so_pg_open 0; set so_pg_first "-"
# A missing Liberty model can silently break a data path even with CK_ERRORS 0.
# Query once per master per corner. A spare without a driven path must not mask
# a later connected instance of the same missing master.
proc so_check_model {inst master} {
  global so_model_state
  set name [$master getName]
  if {![info exists so_model_state($name)]} {
    set so_model_state($name) skip
    if {[regexp {_ASAP7_75t_(R|L|SL)$} $name] && [$master getType] eq "CORE"} {
      if {[llength [get_lib_cells -quiet */$name]]} {
        set so_model_state($name) linked
      } else {
        set so_model_state($name) missing
      }
    }
  }
  if {$so_model_state($name) ne "missing"} { return }
  set input 0
  set output 0
  foreach it [$inst getITerms] {
    set pin [$it getMTerm]
    if {[$pin getSigType] ni {SIGNAL CLOCK} || [$it getNet] in {NULL {}}} continue
    switch -- [$pin getIoType] {
      INPUT {set input 1}
      OUTPUT {set output 1}
    }
    if {$input && $output} {
      error "OT_TIMING_LIBS @C@: missing Liberty cell $name for connected instance [$inst getName]"
    }
  }
}
unset -nocomplain so_model_state
# LINK census (COORD 12-22, SIGN-QC-SLW slw_st_a_v2__clf4365a62: four instances of a block master with a LEF but no liberty cell were timed as nothing and the
# run went to SO DONE): every instance whose master has a signal/clock pin must have a liberty cell after the link, except masters declared allow-empty.
# A master without signal pins (fill, tap, decap, endcap) is physical-only and not counted.
unset -nocomplain so_link_state so_link_n so_link_first
set so_link_total 0
proc so_link_class {m} {
  foreach t [$m getMTerms] { if {[$t getSigType] in {SIGNAL CLOCK}} { set sig 1; break } }
  if {![info exists sig]} { return phys }
  set name [$m getName]
  set lc [get_lib_cells -quiet */$name]
  if {[llength $lc]} {
    # a liberty cell with no timing arc at all (black box): linked, but nothing through it is timed; counted and listed apart (advisory first, COORD 12-22)
    # SIGN-KV 12-24: a master whose liberty cell IS loaded is linked whatever its name; the allow-empty regex only names masters that have none
    set arcs 0
    foreach l $lc { incr arcs [llength [$l timing_arc_sets]] }
    if {!$arcs} { return bbox }
    return linked
  }
  if {[regexp {@ALLOW_EMPTY@} $name]} { return empty }
  return unlinked
}
foreach so_i [[ord::get_db_block] getInsts] {
  set so_master [$so_i getMaster]
  so_check_model $so_i $so_master
  set so_mn [$so_master getName]
  if {![info exists so_link_state($so_mn)]} { set so_link_state($so_mn) [so_link_class $so_master]; set so_link_n($so_mn) 0; set so_link_first($so_mn) [$so_i getName] }
  incr so_link_n($so_mn); incr so_link_total
  foreach so_mt [$so_master getMTerms] {
    set so_r [$so_mt getSigType]
    if {$so_r ni {POWER GROUND}} continue
    incr so_pg_terms
    set so_t [$so_i findITerm [$so_mt getName]]
    set so_n NULL
    if {$so_t ne "NULL" && $so_t ne ""} { set so_n [$so_t getNet] }
    if {$so_n eq "NULL" || $so_n eq "" || [$so_n getSigType] ne $so_r} {
      incr so_pg_open
      if {$so_pg_first eq "-"} { set so_pg_first "[$so_i getName]/[$so_mt getName]" }
    }
  }
}
so PG $so_pg_terms $so_pg_open $so_pg_first
set so_l_bbox 0; set so_l_bl {}
set so_l_logic 0; set so_l_linked 0; set so_l_empty 0; set so_l_unl 0; set so_l_ul {}; set so_l_el {}
foreach so_mn [lsort [array names so_link_state]] {
  switch -- $so_link_state($so_mn) {
    linked { incr so_l_linked $so_link_n($so_mn); incr so_l_logic $so_link_n($so_mn) }
    bbox { incr so_l_linked $so_link_n($so_mn); incr so_l_logic $so_link_n($so_mn); incr so_l_bbox $so_link_n($so_mn); lappend so_l_bl "$so_mn:$so_link_n($so_mn):$so_link_first($so_mn)" }
    empty { incr so_l_empty $so_link_n($so_mn); incr so_l_logic $so_link_n($so_mn); lappend so_l_el "$so_mn:$so_link_n($so_mn):$so_link_first($so_mn)" }
    unlinked { incr so_l_unl $so_link_n($so_mn); incr so_l_logic $so_link_n($so_mn); lappend so_l_ul "$so_mn:$so_link_n($so_mn):$so_link_first($so_mn)" }
  }
}
# HOOK-BLOCKAGE gate (COORD 12-24): a placement blockage the rowless_block hook made (record: block properties ot_rowless_boxes / ot_rowless_fixed, kept in the written db)
# must not be in a database that is signed; plan-owned blockages are not in the record and stay allowed
set so_hb 0; set so_hb_first {}
if {[catch {
  set so_gb [ord::get_db_block]; array unset so_hk
  foreach so_pn {ot_rowless_boxes ot_rowless_fixed} {
    set so_pr [odb::dbStringProperty_find $so_gb $so_pn]
    if {$so_pr ne "NULL" && $so_pr ne ""} { foreach so_e [split [$so_pr getValue] ";"] { if {$so_e ne ""} { set so_hk($so_e) 1 } } }
  }
  foreach so_bk [$so_gb getBlockages] { set so_bb [$so_bk getBBox]; set so_key "[$so_bb xMin],[$so_bb yMin],[$so_bb xMax],[$so_bb yMax]"
    if {[info exists so_hk($so_key)]} { incr so_hb; if {$so_hb_first eq {}} { set so_hb_first $so_key } } }
} so_hb_err]} {
  so HOOK_BLOCKAGES ERROR [string map {"\n" " "} $so_hb_err]
} else {
  so HOOK_BLOCKAGES $so_hb [expr {$so_hb_first eq {} ? {-} : $so_hb_first}]
}
so LINK $so_link_total $so_l_logic $so_l_linked $so_l_empty $so_l_unl
so LINK_UNLINKED [lrange $so_l_ul 0 59]
so LINK_EMPTY [lrange $so_l_el 0 59]
so LINK_BBOX $so_l_bbox [lrange $so_l_bl 0 59]
@PARASITICS@
read_sdc /sdc/golden.sdc
@CORE_TAPS_FF@
@UNC_POLICY@set_propagated_clock [all_clocks]
so CORNER @C@
so PARASITICS @PARSRC@
so DESIGN [current_design]
so CELLS [llength [get_cells *]]
# Inventory actual sequential endpoint masters; a Liberty loaded but unused is
# not evidence of an unexpanded child. Keep the raw pair census unchanged.
set so_endpoint_masters {}; set so_endpoint_mapping_errors 0
foreach p [all_registers -clock_pins] {
  if {[catch {
    set owners [get_cells -quiet -of_objects [list $p]]
    if {[llength $owners] != 1} {error "nonunique clock endpoint owner"}
    set master [get_property [lindex $owners 0] ref_name]
    if {$master eq ""} {error "empty clock endpoint master"}
  }]} {incr so_endpoint_mapping_errors; continue}
  dict set so_endpoint_masters $master 1
}
so CLOCK_ENDPOINT_MASTERS {*}[lsort [dict keys $so_endpoint_masters]]
so CLOCK_ENDPOINT_MAPPING_ERRORS $so_endpoint_mapping_errors
# ---- ports (for sdc_lint context) and IO virtual clock ----
set so_ck_ports {}
foreach c [all_clocks] { foreach s [get_property $c sources] { if {[llength [get_ports -quiet [get_full_name $s]]]} { lappend so_ck_ports [get_full_name $s] } } }
set so_ck_ports [lsort -unique $so_ck_ports]
so CLOCK_PORTS {*}$so_ck_ports
set so_din {}
foreach p [all_inputs] { if {[get_full_name $p] ni $so_ck_ports} { lappend so_din $p } }
so INPUTS {*}[lsort -unique [lmap p $so_din {regsub {\[[0-9]+\]$} [get_full_name $p] {}}]]
so OUTPUTS {*}[lsort -unique [lmap p [all_outputs] {regsub {\[[0-9]+\]$} [get_full_name $p] {}}]]
set so_vclk {}
foreach c [all_clocks] { if {![llength [get_property $c sources]]} { lappend so_vclk $c } }
so CLOCKS {*}[lmap c [all_clocks] {get_full_name $c}]
so VCLKS {*}[lmap c $so_vclk {get_full_name $c}]
set so_gen {}
foreach c [all_clocks] {
  set name [get_full_name $c]
  so PERIOD $name [get_property $c period]
  if {[get_property $c is_generated]} { lappend so_gen $name }
}
so GENERATED_CLOCKS {*}$so_gen
# ---- timing with the block's own SDC ----
proc so_timing {tag} {
  so ${tag}_WNS_MAX [so_ps [sta::worst_slack_cmd max]]
  so ${tag}_WNS_MIN [so_ps [sta::worst_slack_cmd min]]
  so ${tag}_TNS_MAX [so_ps [sta::total_negative_slack_cmd max]]
  so ${tag}_TNS_MIN [so_ps [sta::total_negative_slack_cmd min]]
  so ${tag}_NVIOL_MAX [sta::endpoint_violation_count max]
  so ${tag}_NVIOL_MIN [sta::endpoint_violation_count min]
}
so_timing SDC
puts "SO_PATH_BEGIN SDC_MAX"
report_checks -path_delay max -format full_clock_expanded -digits 2 -fields {slew cap fanout}
puts "SO_PATH_END"
# ---- standard boundary-hold overlay (4b7b2b3e64 kit standard) ----
set so_reference_ok 1
@FF_VCLK@
if {[llength $so_vclk] == 1 && $so_reference_ok} {
  if {[llength $so_din]} { set_input_delay -min @IN_MIN@ -clock [lindex $so_vclk 0] $so_din }
  if {[llength [all_outputs]]} { set_output_delay -min @OUT_MIN@ -clock [lindex $so_vclk 0] [all_outputs] }
@IN_MIN_PORTS@
@OUT_MIN_PORTS@
  so OVERLAY applied [get_full_name [lindex $so_vclk 0]] in_min @IN_MIN_LOG@ out_min @OUT_MIN@
} else {
  so OVERLAY skipped vclks [llength $so_vclk]
}
so_timing STD
puts "SO_PATH_BEGIN STD_MIN"
report_checks -path_delay min -format full_clock_expanded -digits 2
puts "SO_PATH_END"
# ---- KW-FIX-24 11-06: STD hold violators by startpoint kind (OWNER: a hold miss only on io ports is NEEDS_PARENT).
# port = violating endpoints whose worst min path starts at a non-clock top input port; other = any other start;
# reg = violating min paths launched from any register clock pin (a reg path hidden behind a worse port path counts).
# Read-only complete internal census even when all hold paths meet: R-MINIMAL must not infer internal closure from a boundary-only scalar. ----
  set so_hs_port 0; set so_hs_other 0; set so_hs_reg 0; set so_hs_trunc 0; set so_hs_err 0; set so_hs_ports {}
  set so_hs_oport 0; set so_hs_oports {}
  if {[catch {
    set so_hs_pe [find_timing_paths -path_delay min -group_path_count 100000 -endpoint_path_count 1 -slack_max 0]
    if {[llength $so_hs_pe] >= 100000} { set so_hs_trunc 1 }
    foreach so_pe $so_hs_pe {
      if {[get_property $so_pe slack] >= 0} continue
      set so_sp [get_property $so_pe startpoint]
      set so_ep [get_property $so_pe endpoint]
      if {[$so_ep is_top_level_port]} {
        # S81-TYPES-5 11-07 OUTPUT-PORT HOLD (slice_station t47: one violator, q -> ft0_o vs the out_min contract):
        # an output-port endpoint is the receiving neighbour's input hold, judged by the parent like an input port
        incr so_hs_oport; lappend so_hs_oports [regsub {\[[0-9]+\]$} [get_full_name $so_ep] {}]
      } elseif {[$so_sp is_top_level_port] && [get_full_name $so_sp] ni $so_ck_ports} {
        incr so_hs_port; lappend so_hs_ports [regsub {\[[0-9]+\]$} [get_full_name $so_sp] {}]
      } else { incr so_hs_other }
    }
    set so_hs_regs [all_registers -clock_pins]
    if {[llength $so_hs_regs]} {
      # every register-launched violator that does not end at an output port (was: the one worst path, which an
      # output-port endpoint could stand for while a register-to-register violator hid behind it)
      foreach so_pe [find_timing_paths -path_delay min -from $so_hs_regs -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
        if {[get_property $so_pe slack] < 0 && ![[get_property $so_pe endpoint] is_top_level_port]} { incr so_hs_reg }
      }
    }
  } so_hs_msg]} { set so_hs_err 1 }
  so STD_MIN_START port $so_hs_port other $so_hs_other reg $so_hs_reg trunc $so_hs_trunc err $so_hs_err oport $so_hs_oport
  so STD_MIN_START_PORTS {*}[lsort -unique $so_hs_ports]
  so STD_MIN_START_OPORTS {*}[lsort -unique $so_hs_oports]
  # DIE-KV-88 11-07: non-port hold, report only: endpoints with a violating min path not started at an input port, a
  # register-launched path hidden behind a worse port path included, and their worst slack.  eco_loop.near_miss scores
  # this, since port-start hold is the parent's.  Each find_timing_paths result is read before the next call: a later
  # call frees the earlier PathEnds, and reading them crashes OpenROAD, which no catch stops.
  # The core census excludes parent-facing ports and includes explicitly declared, recovered-clock native pad inputs.
  # The nonport fields retain the ECO's existing nonport scope.
  catch {
    set so_np [dict create]; set so_np_core [dict create]; set so_np_all 0; set so_np_reg 0
    set so_ep_reg [dict create]
    set so_dump_reg [llength [info commands so_ep_row]]
    foreach so_pe [find_timing_paths -path_delay min -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
      incr so_np_all
      set so_sl [get_property $so_pe slack]
      set so_sp [get_property $so_pe startpoint]
      if {$so_sl < 0 && !([$so_sp is_top_level_port] && [get_full_name $so_sp] ni $so_ck_ports)} {
        set so_eo [get_property $so_pe endpoint]
        dict set so_np [get_full_name $so_eo] $so_sl
        if {![$so_eo is_top_level_port]} { dict set so_np_core [get_full_name $so_eo] $so_sl }
      }
    }
    if {[llength [all_registers -clock_pins]]} {
      foreach so_pe [find_timing_paths -path_delay min -from [all_registers -clock_pins] -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
        incr so_np_reg
        set so_sl [get_property $so_pe slack]
        if {$so_sl >= 0} continue
        set so_eo [get_property $so_pe endpoint]
        set so_ep [get_full_name $so_eo]
        if {![dict exists $so_np $so_ep] || $so_sl < [dict get $so_np $so_ep]} { dict set so_np $so_ep $so_sl }
        if {![$so_eo is_top_level_port] && (![dict exists $so_np_core $so_ep] || $so_sl < [dict get $so_np_core $so_ep])} {
          dict set so_np_core $so_ep $so_sl
          if {$so_dump_reg && ![catch {so_ep_row $so_pe} so_row]} { dict set so_ep_reg $so_ep $so_row }
        }
      }
    }
@NATIVE_HOLD@
    if {$so_np_all < 100000 && $so_np_reg < 100000} {
      set so_np_w 0.0; set so_np_cw 0.0
      dict for {so_ep so_sl} $so_np { if {$so_sl < $so_np_w} { set so_np_w $so_sl } }
      dict for {so_ep so_sl} $so_np_core { if {$so_sl < $so_np_cw} { set so_np_cw $so_sl } }
      so STD_MIN_NONPORT n [dict size $so_np] wns [format %.2f $so_np_w] core_n [dict size $so_np_core] core_wns [format %.2f $so_np_cw]
      if {$so_dump_reg && [catch {
        set so_ep_fh [open /out/ep_ff_reg.tsv w]
        puts $so_ep_fh $so_ep_header
        dict for {so_ep so_row} $so_ep_reg { puts $so_ep_fh $so_row }
        close $so_ep_fh
      } so_ep_msg]} { so EP_DUMP error $so_ep_msg }
    }
  }
# ---- DRV ----
so SLEW_VIOL [sta::max_slew_violation_count]
so CAP_VIOL [sta::max_capacitance_violation_count]
set so_fo_max 0; set so_fo_n 0; set so_fo_worst ""
foreach n [get_nets -hierarchical *] {
  set k [llength [get_pins -quiet -of_objects $n -filter "direction==input"]]
  if {$k > $so_fo_max} { set so_fo_max $k; set so_fo_worst [get_full_name $n] }
  if {$k > @FANOUT_MAX@} { incr so_fo_n }
}
so FANOUT_MAX $so_fo_max $so_fo_worst
so FANOUT_VIOL $so_fo_n
puts "SO_PATH_BEGIN DRV"
report_check_types -max_slew -max_capacitance -violators -max_count 10
puts "SO_PATH_END"
# ---- constraint coverage ----
@STATIC_STRAPS@
puts "SO_PATH_BEGIN CHECK_SETUP"
check_setup -verbose -unconstrained_endpoints -no_clock -loops -generated_clocks -multiple_clock
puts "SO_PATH_END"
# ---- OCV sensitivity (information only) ----
set_timing_derate -late 1.05
set_timing_derate -early 0.95
so OCV5_WNS_MAX [so_ps [sta::worst_slack_cmd max]]
so OCV5_WNS_MIN [so_ps [sta::worst_slack_cmd min]]
unset_timing_derate
@DROOP665@# ---- related flop-pair skew with CPPR (owner gate, BRIEFING decision 5) ----
# Measured on the golden SDC exactly as loaded (source latencies, propagated clocks, derate removed), BEFORE the
# insertion diagnostic below zeroes clock source latency; only the clock uncertainty is zeroed (clk_skew must not
# carry it) and nothing after this block reads slack.
set ::ot_ps_lib_only 1
@PAIR_SKEW@
unset ::ot_ps_lib_only
@PAIR_TARGETS@ot_ps_zero_unc
set so_t0 [clock seconds]
set so_pm [ot_ps_measure @PAIR_CREDIT_MAX@]
ot_ps_write $so_pm /out/pair_skew.tsv @C@
so PAIR_COUNTS regs [dict get $so_pm regs] no_clock_arrival [dict get $so_pm no_clock_arrival] data_pins [dict get $so_pm data_pins] pairs [dict get $so_pm pairs] inter_clock [dict get $so_pm inter_clock]
foreach dly {max min} {
  set m [dict get $so_pm $dly]
  so PAIR_$dly {*}[concat {*}[lmap k {n worst bounded signed launch capture crpr p99_raw searched nopath verify} {list $k [dict get $m $k]}]]
}
@PAIR_TGT_SO@so PAIR_METHOD [dict get $so_pm method]
so PAIR_SECONDS [expr {[clock seconds] - $so_t0}]
unset so_pm
so PAIR_DONE 1
# ---- clock: active-edge arrival at register clock pins, pin flops ----
@CLOCK_FAMILY@
set so_regs {}
ot_cf_sync
foreach p [all_registers -clock_pins] { dict set so_regs [regsub {/[^/]+$} [get_full_name $p] {}] $p }
set so_bnd {}
set so_bin {}
set so_bout {}
set so_data {}
set so_async {}
foreach p [all_registers -async_pins] { dict set so_async [get_full_name $p] 1 }
foreach p [all_registers -data_pins] { set n [get_full_name $p]; if {![dict exists $so_async $n]} { dict set so_data $n 1 } }
if {[llength $so_din]} {
  foreach p [get_fanout -from $so_din -flat -endpoints_only -trace_arcs all] {
    set n [get_full_name $p]
    if {![dict exists $so_data $n]} continue
    set i [regsub {/[^/]+$} $n {}]
    if {[dict exists $so_regs $i]} { dict set so_bnd $i 1; dict set so_bin $i 1 }
  }
}
if {[llength [all_outputs]]} {
  foreach p [get_fanin -to [all_outputs] -flat -startpoints_only -trace_arcs all] {
    set i [regsub {/[^/]+$} [get_full_name $p] {}]
    if {[dict exists $so_regs $i]} { dict set so_bnd $i 1; dict set so_bout $i 1 }
  }
}
# REAL-VIEWS-PORTS 11-19 (COORD): the clock source port of every pin flop, so the die STA can use per-port arrivals
# The clock port is found in the routed DB: register clock pin net -> its driver -> the driver's clock input net ...
# up to a net with a top-level BTerm (get_fanin from a clock pin does not cross the clock network).  Memo per net.
set so_cknet_memo {}
proc so_ckport_of {it} {
  # it = the register clock pin's dbITerm (sta::sta_to_db_pin: escaped bus names never miss a findInst)
  global so_cknet_memo
  if {$it eq "NULL" || $it eq ""} { return - }
  set net [$it getNet]
  set seen {}
  set r -
  for {set d 0} {$d < 128} {incr d} {
    if {$net eq "NULL" || $net eq ""} break
    set nn [$net getName]
    if {[dict exists $so_cknet_memo $nn]} { set r [dict get $so_cknet_memo $nn]; break }
    lappend seen $nn
    set bts [$net getBTerms]
    if {[llength $bts]} { set r [[lindex $bts 0] getName]; break }
    set drv ""
    foreach t [$net getITerms] { if {[$t getIoType] eq "OUTPUT" && [$t getSigType] ni {POWER GROUND}} { set drv $t; break } }
    if {$drv eq ""} break
    set nxt ""
    foreach t [[$drv getInst] getITerms] {
      if {[$t getIoType] ne "INPUT" || [$t getSigType] in {POWER GROUND}} continue
      set n2 [$t getNet]
      if {$n2 eq "NULL" || $n2 eq ""} continue
      set ck [expr {[lsearch -exact {CLK CK A I IN clk} [[$t getMTerm] getName]] >= 0}]
      if {$nxt eq "" || $ck} { set nxt $n2 }
      if {$ck} break
    }
    if {$nxt eq ""} break
    set net $nxt
  }
  foreach x $seen { dict set so_cknet_memo $x $r }
  return $r
}
foreach c [all_clocks] { if {[llength [get_property $c sources]]} { set_clock_latency -source 0 $c } }
set so_ck_err 0
set so_ck_unclocked 0
set so_cf [llength [info commands ot_cf_wire]]
if {$so_cf} { catch {ot_cf_refresh} }
ot_cf_sync
dict for {i p} $so_regs {
  set cl [ot_cf_clocks $p]
  if {![llength $cl]} { incr so_ck_unclocked }
  if {[llength $cl] != 1} { incr so_ck_err; continue }
  set a ""
  if {$so_cf} { catch {set a [ot_cf_wire $p [lindex $cl 0]]} }
  if {$a eq ""} {
    # get_property returns display units already (PropertyValue timeUnit);
    # converting again multiplies ASAP7 ps arrivals by 1e12.
    catch {set a [get_property $p arrival_max_rise]}
  }
  if {$a eq "" || ![string is double -strict $a]} { incr so_ck_err; continue }
  puts "SO_CK [expr {[dict exists $so_bnd $i] ? 1 : 0}] [format %.2f $a] [get_full_name [lindex $cl 0]]"
  if {[dict exists $so_bnd $i]} {
    set amin ""
    catch {set amin [get_property $p arrival_min_rise]}
    if {$amin eq "" || ![string is double -strict $amin]} { set amin $a }
    set cp -
    catch {set cp [so_ckport_of [sta::sta_to_db_pin $p]]}
    puts "SO_CKP [expr {[dict exists $so_bin $i] ? 1 : 0}] [expr {[dict exists $so_bout $i] ? 1 : 0}] [format %.2f $a] [format %.2f $amin] $cp"
  }
}
so CK_ERRORS $so_ck_err
so CK_UNCLOCKED $so_ck_unclocked
so DONE 1
exit
"""


def ft_char_tcl(decl, env=None):
    """Characterise declared die-timed arcs after the core timing checks.

    Use the path-point delta in display units (ps). A downstream arrival alone
    can include source clock or input latency.
    """
    env = env or dict(driving_cell="BUFx4_ASAP7_75t_R", load_ff=2.0)
    lines = ["# ---- 12.2a1 declared ft arcs: physical interface-model delays ----"]
    for arc in decl["arcs"]:
        lines += [
            f"set_driving_cell -lib_cell {env['driving_cell']} -pin Y [get_ports {{{arc['source']}}}]",
            f"set_load {float(env['load_ff']):g} [get_ports {{{arc['sink']}}}]",
        ]
    for arc in decl["arcs"]:
        source, sink = arc["source"], arc["sink"]
        lines += [
            f"set so_ft_source [get_ports {{{source}}}]",
            f"set so_ft_sink [get_ports {{{sink}}}]",
            "foreach so_ft_mode {min max} {",
            "  set so_ft_delays {}",
            "  foreach so_ft_to {-rise_to -fall_to} {",
            "    set so_ft_path [lindex [find_timing_paths -unconstrained -path_delay $so_ft_mode"
            " -from $so_ft_source $so_ft_to $so_ft_sink] 0]",
            '    if {$so_ft_path eq ""} {continue}',
            "    set so_ft_points [get_property $so_ft_path points]",
            "    set so_ft_launch [get_property [lindex $so_ft_points 0] arrival]",
            "    set so_ft_capture [get_property [lindex $so_ft_points end] arrival]",
            "    set so_ft_delay [expr {$so_ft_capture - $so_ft_launch}]",
            "    lappend so_ft_delays $so_ft_delay",
            f'    puts "SO_FT_EDGE {_tq(source)} {_tq(sink)} $so_ft_mode $so_ft_to $so_ft_delay"',
            "  }",
            "  set so_ft_sorted [lsort -real $so_ft_delays]",
            '  set so_ft_index [expr {$so_ft_mode eq "min" ? 0 : "end"}]',
            '  if {[llength $so_ft_sorted] == 2} {',
            '    set so_ft_v($so_ft_mode) [format %.3f [lindex $so_ft_sorted $so_ft_index]]',
            "  } else {",
            "    set so_ft_v($so_ft_mode) NA",
            "  }",
            "}",
            f'puts "SO_FT_ARC {_tq(source)} {_tq(sink)} $so_ft_v(min) $so_ft_v(max)"',
        ]
    return "\n".join(lines) + "\n"


def ft_parse(text):
    """SO_FT_ARC src sink min max -> {"src->sink": {min, max} | None}"""
    r = {}
    for m in re.finditer(r"^SO_FT_ARC (\S+) (\S+) (\S+) (\S+)\s*$", text, re.M):
        try:
            r[f"{m.group(1)}->{m.group(2)}"] = dict(min=float(m.group(3)), max=float(m.group(4)))
        except ValueError:
            r[f"{m.group(1)}->{m.group(2)}"] = None
    return r


def ft_fill_model(decl, model, corners):
    """corner results -> the kit interface model's tt_ps / ff_ps {min, max} per declared arc."""
    for a in model["arcs"]:
        for c in ("tt", "ff"):
            a[f"{c}_ps"] = ((corners.get(c) or {}).get("ft_arcs") or {}).get(f"{a['source']}->{a['sink']}")
    ok = all(isinstance(a.get(k), dict) for a in model["arcs"] for k in ("tt_ps", "ff_ps"))
    model["status"] = "characterised" if ok else "partial"
    return model


# ROUTE-LOSS 11-18 (FABLE-FIX-ROUTE-LOSS): every sign-off writes the per-endpoint tables the post-route internal hold insert needs
# (hold_eco_internal: FF hold violators with start / end kind, TT setup room per capture pin), in the sign-off frame itself.  Measured on QC
# sle_hc0__cl38badc56: the 152 routed FF hold failures are a 0.3 % tail made by per-leaf clock arrival error (capture clock 18 ps later
# routed than at GRT), not a signal RC bias (bulk -0.9 ps); a GRT margin that covers them lifts 46,487 ends, the post-route insert pads 152.
# The insert was sized blind in single-mode kits (the FF ECO session read its TT room at the FF corner) or needed a second full sign-off
# session per corner only to write these files (hold_eco_internal_run.py).  Same text as that tool's dump blocks; the TT table stops at
# EP_TT_SLACK_MAX_PS (an end above it pays the 4-cell cap anyway).  A failure prints SO EP_DUMP error and never stops the session.
# EP-PS-UNIT 11-19 (FABLE-FIX-S81-SERDES-O): get_property <path end> slack is already in the user time unit (ps, as the
# ft_arcs note above says); so_ps converted it again (x1e12) and the *_slack_ps columns read e.g. -155709000622182.47 for
# -155.71 ps.  so_ep_ps prints the property as is; hold_eco_internal_run.merge_endpoints reads both forms.
EP_MARK = "# ---- KW-FIX-24 11-06: STD hold violators by startpoint kind"
EP_TT_SLACK_MAX_PS = 600
EP_FF_TCL = r"""proc so_ep_ps {t} { if {$t eq "" || [regexp -nocase {inf|nan} $t]} { return "nan" }; return [format %.2f $t] }
proc so_ep_row {pe} {
  set e [get_property $pe endpoint]; set s [get_property $pe startpoint]
  set en [get_full_name $e]
  set sk [expr {[llength [get_ports -quiet [get_full_name $s]]] ? "port" : "reg"}]
  set ek [expr {[llength [get_ports -quiet $en]] ? "port" : "reg"}]; if {$ek eq "reg" && ![catch {[[[sta::sta_to_db_pin [get_pins -quiet $en]] getInst] getMaster] isBlock} so_blk] && $so_blk} {set ek macro}
  return "$en\t[get_full_name $s]\t$sk\t$ek\t[so_ep_ps [get_property $pe slack]]"
}
set so_ep_header "endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps"
if {[catch {
  set fh [open /out/ep_ff.tsv w]
  puts $fh $so_ep_header
  set so_ep_n 0
  foreach pe [find_timing_paths -path_delay min -slack_max 0 -group_path_count 1000000 -unique_paths_to_endpoint -sort_by_slack] {
    puts $fh [so_ep_row $pe]; incr so_ep_n
  }
  close $fh
  so EP_DUMP ff $so_ep_n
} so_ep_msg]} { so EP_DUMP error $so_ep_msg }
"""
EP_TT_TCL = r"""proc so_ep_ps {t} { if {$t eq "" || [regexp -nocase {inf|nan} $t]} { return "nan" }; return [format %.2f $t] }
if {[catch {
  set fh [open /out/ep_tt.tsv w]
  puts $fh "endpoint\ttt_setup_slack_ps"
  set so_ep_n 0
  foreach pe [find_timing_paths -path_delay max -slack_max @EP_TT_MAX@ -group_path_count 1000000 -unique_paths_to_endpoint -sort_by_slack] {
    puts $fh "[get_full_name [get_property $pe endpoint]]\t[so_ep_ps [get_property $pe slack]]"; incr so_ep_n
    set so_ep_seen([get_full_name [get_property $pe endpoint]]) 1
  }
  close $fh
  so EP_DUMP tt $so_ep_n slack_max_ps @EP_TT_MAX@
} so_ep_msg]} { so EP_DUMP error $so_ep_msg }
# TT-MACRO-PINS: an input pin of a macro (block master) with a setup check is a real endpoint, but the table above stops at the slack
# cut, so the post-route hold insert's setup-room pre-check read "pin not in the TT endpoint dump" for every lane-core c_i pin with room above
# the cut.  The instance name is used as it is (get_cells matches dots, brackets and backslashes in it; escaping them found nothing for
# g_rb\[0\].u_leaf-style cores).  Their rows (same two columns, no slack cut, endpoints only: a pin without a setup check has no path) are APPENDED after the
# rows above, which stay unchanged; a pin already listed is not written twice.  A failure here prints SO EP_DUMP error and keeps the table.
if {[catch {
  set so_mp {}; array set so_mp_set {}
  foreach so_i [[ord::get_db_block] getInsts] {
    if {![[$so_i getMaster] isBlock]} { continue }
    foreach so_p [get_pins -quiet -of_objects [get_cells -quiet [$so_i getName]]] {
      if {[get_property $so_p direction] eq "input"} { lappend so_mp $so_p; set so_mp_set([get_full_name $so_p]) 1 }
    }
  }
  set so_mp_n 0
  if {[llength $so_mp] && [file exists /out/ep_tt.tsv]} {
    set fh [open /out/ep_tt.tsv a]
    foreach pe [find_timing_paths -path_delay max -to $so_mp -group_path_count 1000000 -unique_paths_to_endpoint -sort_by_slack] {
      set so_en [get_full_name [get_property $pe endpoint]]
      if {![info exists so_ep_seen($so_en)] && [info exists so_mp_set($so_en)]} {
        puts $fh "$so_en\t[so_ep_ps [get_property $pe slack]]"; set so_ep_seen($so_en) 1; incr so_mp_n
      }
    }
    close $fh
  }
  so EP_DUMP tt_macro $so_mp_n
} so_ep_msg]} { so EP_DUMP error $so_ep_msg }
"""


def ep_dump_tcl(corner):
    """the corner's endpoint-table block ('' for a corner the insert does not read)"""
    if os.environ.get("OT_SIGNOFF_EP_DUMP", "1").strip() == "0":
        return ""
    return {"ff": EP_FF_TCL, "tt": EP_TT_TCL.replace("@EP_TT_MAX@", str(EP_TT_SLACK_MAX_PS))}.get(corner, "")


class RcxStackMismatch(ValueError):
    """the database's routing layers and the RCX rules of the kit do not match: sign-off refuses (no fallback to the 10-layer rules)"""


def rcx_stack_for_layers(layers):
    """TOOLFIX-RCX 12-24 (QC-SLW-PROOF 6c64414cf9d0): the stack a database is on, from its routing layer names (M1..Mn of the db tech, as OpenROAD
    reports them): top <= 9 -> 'stock' (platform rcx_patterns.rules), 13 -> 'stack13', 14 -> 'stack14'; anything else has no rules file and is refused."""
    tops = [int(m[1]) for n in (layers or ()) for m in [re.fullmatch(r"M(\d+)", str(n))] if m]
    if not tops:
        raise RcxStackMismatch("signoff: no M<n> routing layer read from the database: the RCX rules cannot be chosen (refused)")
    top = max(tops)
    if top <= 9:
        return "stock"
    if top in (13, 14):
        return "stack%d" % top
    raise RcxStackMismatch(f"signoff: the database has routing layers up to M{top}: no RCX rules file exists for that stack (refused)")


def rcx_rules_decision(layers, kit):
    """-> 'stock' | 'stack13' | 'stack14': the rules the database's layers need, only when the kit carries exactly that stack's kit json AND rules file
    (and, for 'stock', no stack kit file at all); else RcxStackMismatch.  No fallback: a 13-layer database with the 10-layer rules crashes OpenRCX."""
    want = rcx_stack_for_layers(layers)
    k = Path(kit) if kit else None
    have = [v for v in ("stack13", "stack14") if k is not None and any((k / (v + s)).is_file() for s in ("_kit.json", ".rcx.rules"))]
    if want == "stock":
        if have:
            raise RcxStackMismatch(f"signoff: the database is on the 10-layer stack (M1..M9) but kit {k} carries {' + '.join(have)} files: layers and rules do not match (refused)")
        return "stock"
    miss = [want + s for s in ("_kit.json", ".rcx.rules") if k is None or not (k / (want + s)).is_file()]
    if miss:
        raise RcxStackMismatch(f"signoff: the database has {want} routing layers (up to M{want[5:]}) but kit {k} lacks {', '.join(miss)}: the 10-layer rcx_patterns.rules "
                               f"would crash OpenRCX; build the kit with the {want} files (kitless.py --stack13-config, donor stack13_kit.json) (refused)")
    if have != [want]:
        raise RcxStackMismatch(f"signoff: the database is {want} but kit {k} carries {' + '.join(have)}: layers and rules do not match (refused)")
    return want


PROBE_LAYERS_TCL = """read_db /base/%s
foreach l [[ord::get_db_tech] getLayers] { if {[$l getType] == "ROUTING"} { puts "OT_RCX_LAYER [$l getName]" } }
exit
"""


def db_routing_layers(base, odb_name, od, image=IMAGE, docker=DOCKER_DEFAULT):
    """the routing layer names of the database's own tech (one read_db in the sign-off image); raises RcxStackMismatch when it cannot be read"""
    probe = Path(od) / "rcx_layers.tcl"
    probe.write_text(PROBE_LAYERS_TCL % odb_name)
    cmd = (f"{docker} run --rm --network none -v {shlex.quote(str(base))}:/base:ro -v {shlex.quote(str(od))}:/out {shlex.quote(image)} "
           f"{OPENROAD} -no_init -exit /out/rcx_layers.tcl")
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    (Path(od) / "rcx_layers.log").write_text(r.stdout + r.stderr)
    names = re.findall(r"(?m)^OT_RCX_LAYER (\S+)$", r.stdout)
    if not names:
        raise RcxStackMismatch(f"signoff: could not read the routing layers of {odb_name} (rc {r.returncode}, see {Path(od) / 'rcx_layers.log'}): the RCX rules cannot be chosen (refused)")
    return names


def stack14_session(text, kit, od, layers):
    """STACK14-RCX 12-07 (SIGN-KV): a database on the 14-layer stack has 15 routing levels; extracting it with the platform
    rcx_patterns.rules (10 levels) segfaults OpenRCX.  TOOLFIX-RCX 12-24: the stack is the DATABASE's (layers = its routing layer names), not the kit's:
    rcx_rules_decision picks it and refuses a mismatch.  A stack13 / stack14 database extracts with the kit's stack1x.rcx.rules and sets the added
    layers' R/C (the STACK13 / STACK14 block of the kit setRC_rcx.tcl).  A 10-layer database and a session that reads a SPEF: text unchanged."""
    stock = f"extract_parasitics -ext_model_file {PLAT}/rcx_patterns.rules\n"
    if stock not in text:
        return text
    ver = rcx_rules_decision(layers, kit)
    if ver == "stock":
        return text
    k = Path(kit)
    rules = k / (ver + ".rcx.rules")
    shutil.copyfile(rules, Path(od) / rules.name)
    m = re.search(r"(?s)# STACK1[34] BEGIN.*?# STACK1[34] END\n", (k / "setRC_rcx.tcl").read_text()) if (k / "setRC_rcx.tcl").is_file() else None
    return text.replace(stock, (m[0] if m else "") + "extract_parasitics -ext_model_file /out/%s\n" % rules.name, 1)


def session_tcl(corner, mlibs_ctr, spef, ins_tol=INSERTION_TOL_PS, fanout_max=FANOUT_MAX, odb="6_final.odb",
                ff_vclk="sdc", ff_bound_ps=None, hold_in_min=None, hold_out_min=None, hold_in_min_ports=None, core_taps_ff=False, hold_out_min_ports=None,
                ft_decl=None, tap_window=None, hold_out_applied=None, droop=None, pair_targets=False, fwd_ring=None, margin_policy=None,
                fwd_ring_min=None, retain_child_clock_witness=False, parent_boundary_instances=(), parent_boundary_std_limit=0,
                static_straps=(), tt_vclk="sdc", native_pad_inputs=(), hard_ins=None, allow_empty=None):
    """tt_vclk: 'rebind' = the TT session alone rebinds the IO vclk to its routed pin-register mean (hard_core_latency
    contract kits, KW-FIX-34-SIG) whatever ff_vclk says for FF; 'sdc' = no TT-only rebind (session byte-identical).
    pair_targets: True = the corner's planned core clock-pin earliness file is mounted at /sdc/pair_targets.txt
    (pair_target_file): the related pair skew is then also measured target-relative (pair_skew.tcl ot_ps_load_targets)
    and the gate reads that; False = no target lines (session byte-identical).  tap_window: the plan's per-tap latency window (sdc_lint.json tap_window_ps, gen_phys.tap_window_ps): the
    golden SDC times every clock port W early, so the overlay's min output delay is the contract + W (exact IO shift);
    None = no window.  hold_in_min / hold_out_min: the kit's seam hold contract (sdc_lint.json hold_in_min_ps / hold_out_min_ps,
    CLOCK-RESET IO-HOLD 10-25); None = legacy overlay (min input -ins_tol, min output 0).  hold_in_min_ports
    {input port: ps}: IO-HOLD option A per-port min input delays (sdc_lint.json hold_in_min_ports_ps) applied after
    the uniform one; None / {} = no per-port lines (session byte-identical).  droop: data_droop.derate_tcl text
    (12.4a b2 0.665 V re-time, INFO, --droop-check); None = no droop block (session byte-identical).
    margin_policy: sign-off margin policy (None = sdc_lint.margin_policy(): env OT_MARGIN_POLICY, default 'nominal'):
    'nominal' sets the OWNER 12.24b/c (setup) uncertainty in-session after read_sdc (unc_policy_tcl); 'legacy' = SDC as written."""
    hin = -float(ins_tol) if hold_in_min is None else float(hold_in_min)
    hout = 0.0 if hold_out_min is None else float(hold_out_min)
    if hold_out_applied is not None:
        # kitless record overlay (OUTMIN 12-23): the archived record's session applied this min output delay (contract + tap window, split unknown):
        # apply exactly that, the window is already in it
        hout = float(hold_out_applied)
    else:
        if hout > 0:
            raise ValueError(f"hold overlay: min output delay {hout:g} > 0 waives the sender hold check")
        hout += float(tap_window or 0.0)
    if spef:
        par, src = "read_spef /base/6_final.spef", "spef"
    else:
        par, src = (f"source {PLAT}/setRC.tcl\nextract_parasitics -ext_model_file {PLAT}/rcx_patterns.rules\n"
                    "write_spef /out/rcx.spef\nread_spef /out/rcx.spef"), "rcx"
    if ff_vclk not in VCLK_MODES:
        raise ValueError("unsupported FF virtual-clock reference")
    if tt_vclk not in TT_VCLK_MODES:
        raise ValueError("unsupported TT virtual-clock reference")
    # FLOW 10-25 'rebind' (ruling 9.7 / 5e): EVERY sign-off corner times its IO paths against that corner's routed
    # RCX pin-register mean; the clock check bounds it against the kit's per-corner bound insertion
    on = (corner == "ff" and ff_vclk == "pin-flop-mean") or (corner in ("tt", "ff") and ff_vclk == "rebind") \
        or (corner == "tt" and tt_vclk == "rebind")
    if corner == "ff" and ff_vclk == "bound-ff":
        if ff_bound_ps is None:
            raise ValueError("bound-ff needs the declared FF insertion (ff_bound_ps)")
        t = SESSION_TCL.replace("@FF_VCLK@", FF_BOUND_TCL.replace("@FF_BOUND@", f"{float(ff_bound_ps):.6f}"))
    else:
        t = SESSION_TCL.replace("@FF_VCLK@", ff_vclk_tcl(hard_ins) if on else "")
        if on and hard_ins:
            t = t.replace("so_timing STD\n", "so_timing STD\n" + FF_HARD_WINDOW_TCL, 1)
    if ft_decl:
        # 12.2a1: the declared ft ports are die-timed -- the boundary-hold overlay never reaches them; the arcs are
        # characterised for the interface model after all checks (no ft declaration: session text unchanged)
        fi = " ".join(p["name"] for p in ft_decl["ports"] if p["direction"] == "INPUT")
        fo = " ".join(p["name"] for p in ft_decl["ports"] if p["direction"] == "OUTPUT")
        a_ = "foreach p [all_inputs] { if {[get_full_name $p] ni $so_ck_ports} { lappend so_din $p } }\n"
        b_ = "  if {[llength [all_outputs]]} { set_output_delay -min @OUT_MIN@ -clock [lindex $so_vclk 0] [all_outputs] }\n"
        if t.count(a_) != 1 or t.count(b_) != 1 or t.count("so DONE 1\n") != 1:
            raise ValueError("signoff: session template anchors for the ft exclusion changed")
        t = t.replace(a_, a_ + f"set so_ft_in {{{fi}}}; set so_ft_out {{{fo}}}\n"
                          "set so_din [lmap p $so_din {if {[get_full_name $p] in $so_ft_in} continue; set p}]\n"
                          "set so_dout [lmap p [all_outputs] {if {[get_full_name $p] in $so_ft_out} continue; set p}]\n"
                          "so FT_DIE_TIMED in $so_ft_in out $so_ft_out\n")
        t = t.replace(b_, "  if {[llength $so_dout]} { set_output_delay -min @OUT_MIN@ -clock [lindex $so_vclk 0] $so_dout }\n")
        t = t.replace("so DONE 1\n", ft_char_tcl(ft_decl) + "so DONE 1\n")
    if fwd_ring:
        t = _fwd_ring_tcl(t, fwd_ring, hin, hold_in_min_ports, fwd_ring_min)
        hold_in_min_ports = {k: v for k, v in (hold_in_min_ports or {}).items()
                             if k not in {sel.split("[")[0] for _ck, sels in fwd_ring for sel in sels}}
    if native_pad_inputs:
        t = _native_pad_tcl(t, native_pad_inputs)
    t = t.replace("@NATIVE_HOLD@", NATIVE_HOLD_TCL if native_pad_inputs and corner == "ff" else "")
    t = t.replace("@DROOP665@", "" if not droop else (
        "# ---- 12.4a b2 0.665 V data droop re-time (INFORMATION only, never a reason) ----\n" + droop +
        "so DROOP665_WNS_MAX [so_ps [sta::worst_slack_cmd max]]\n"
        "puts \"SO_PATH_BEGIN DROOP665\"\nreport_checks -path_delay max -format full_clock_expanded -digits 2\n"
        "puts \"SO_PATH_END\"\nunset_timing_derate\n"))
    t = t.replace("@UNC_POLICY@", unc_policy_tcl(margin_policy))
    for k, v in (("@ODB@", odb), ("@PLAT@", PLAT), ("@C@", corner.upper()), ("@ALLOW_EMPTY@", allow_empty or SO_ALLOW_EMPTY), ("@PARASITICS@", par), ("@PARSRC@", src),
                 ("@TIMING_LIBRARIES@", EXACT_TIMING_LIBRARIES_TCL),
                 ("@CORE_TAPS_FF@", "read_sdc /sdc/core_taps_ff.sdc" if corner == "ff" and core_taps_ff else ""),
                 ("@INS_TOL@", f"{ins_tol:g}"), ("@IN_MIN@", f"[expr {{-{ins_tol:g}}}]" if hold_in_min is None else f"{hin:g}"),
                 ("@IN_MIN_LOG@", f"{hin:g}"), ("@OUT_MIN@", f"{hout:g}"),
                 ("@IN_MIN_PORTS@\n", _port_hold_overlay("input", hold_in_min_ports, ft_decl)),
                 # Sender-owned demand is shifted by the same tap window as the uniform output contract.
                 ("@OUT_MIN_PORTS@\n", _port_hold_overlay("output", hold_out_min_ports, ft_decl,
                                                         float(tap_window or 0.0))),
                 ("@FANOUT_MAX@", str(int(fanout_max))),
                 ("@STATIC_STRAPS@\n", static_strap_tcl(static_straps)),
                 ("@CLOCK_FAMILY@", _clock_family_tcl()),
                 ("@PAIR_SKEW@", (HERE / "pair_skew.tcl").read_text()),
                 ("@PAIR_TARGETS@", "ot_ps_load_targets /sdc/pair_targets.txt\n" if pair_targets else ""),
                 ("@PAIR_TGT_SO@", PAIR_TGT_SO_TCL if pair_targets else ""),
                 ("@PAIR_CREDIT_MAX@", str(int(PAIR_CREDIT_MAX)))):
        t = t.replace(k, v)
    if parent_boundary_instances:
        if not retain_child_clock_witness:
            raise ValueError("parent boundary observation requires native clock retention")
        import parent_boundary as PB
        targets = PB.targets_tcl(parent_boundary_instances)
        observer = PB.std_tcl(parent_boundary_instances, parent_boundary_std_limit, corner)
        if observer:
            guarded = ("if {[catch {\n" + observer + "\n} pb_failure]} {\n"
                       "  puts \"PARENT_BOUNDARY_STD " + corner + " FAILED $pb_failure\"\n}\n")
            anchor = "unset ::ot_ps_lib_only\n"
            if t.count(anchor) != 1:
                raise ValueError("parent STD observer insertion point is ambiguous")
            t = t.replace(anchor, anchor + guarded, 1)
        t = t.replace("set so_pm [ot_ps_measure ", "set ::ot_ps_parent_targets " + targets + "\nset so_pm [ot_ps_measure ", 1)
    if retain_child_clock_witness:
        import child_clock_witness as CW
        # Capture the graph already measured above, without another STA update,
        # fanin walk, constraint change, or effect on signoff's native verdict.
        t = t.replace(f"ot_lib_load {corner.upper()} /out/libraries.json", f"set so_witness_libs [ot_lib_load {corner.upper()} /out/libraries.json]", 1)
        t = t.replace("set so_pm [ot_ps_measure ", "set ::ot_ps_retain_graph 1\nset so_pm [ot_ps_measure ", 1)
        inputs = ["/sdc/golden.sdc"]
        if corner == "ff" and core_taps_ff:
            inputs.append("/sdc/core_taps_ff.sdc")
        if pair_targets:
            inputs.append("/sdc/pair_targets.txt")
        witness = CW.tcl(HERE, corner, [], inputs, reuse_graph=True, library_variable="so_witness_libs")
        capture = ("if {[catch {\n" + witness + "\n} so_witness_error]} {\n"
                   "  puts \"CHILD_CLOCK_WITNESS_FAILED $so_witness_error\"\n}\n"
                   "unset -nocomplain ::ot_ps_retained_pairs ::ot_ps_retained_counts ::ot_ps_retain_graph ::ot_ps_parent_targets ::ot_ps_parent_relations\n")
        t = t.replace("so PAIR_DONE 1\n", "so PAIR_DONE 1\n" + capture, 1)
    ep = ep_dump_tcl(corner)
    if ep and t.count(EP_MARK) == 1:
        t = t.replace(EP_MARK, ep + EP_MARK)
    if t.count("so DONE 1\n") == 1:
        t = t.replace("so DONE 1\n", ETM_TCL.replace("@c@", corner.lower()) + "so DONE 1\n")
    return t


# VIEW-FF-1125 (Fable review 03:35 item 47: 74 sign-offs exported INCOMPLETE views, <mod>_ff.lib missing): ORFS writes
# only the TYPICAL abstract lib (base/<mod>_typ.lib / _tc.lib), so no FF Liberty existed for the view.  Every sign-off
# corner session now writes the block's own timing model from the signed routed DB + SPEF it just timed; cmd_run
# publishes it as <signoff dir>/<design>_<corner>.lib, where the autopilot view read (kit/views, signoff dir, base) and
# AUTO-EXPORT find it.  Information for the view only: a write failure is logged and never changes the verdict.
ETM_TCL = """# ---- VIEW-FF-1125: this corner's timing model of the signed block (view <design>_@c@.lib), never a reason ----
if {[catch {write_timing_model -library_name "[current_design]_@c@" /out/etm_@c@.lib} so_etm_err]} {
  so ETM_FAILED @c@ [string map {"\n" " "} $so_etm_err]
} else { so ETM @c@ /out/etm_@c@.lib }
"""


def publish_etms(out, corners):
    """copy <out>/<c>/etm_<c>.lib to <out>/<design>_<c>.lib for every finished corner; -> {corner: path or reason}"""
    res = {}
    for c, r in (corners or {}).items():
        src, design = Path(out) / c / f"etm_{c}.lib", (r or {}).get("design")
        if not design or not re.fullmatch(r"[A-Za-z0-9_$.\-]+", design):
            res[c] = "no design name in the session"
        elif not src.is_file() or src.stat().st_size == 0:
            res[c] = "no timing model written"
        else:
            dst = Path(out) / f"{design}_{c}.lib"
            shutil.copyfile(src, dst)
            res[c] = str(dst)
    return res


UNC_POLICY_TCL = """# ---- OWNER 12.24b/c sign-off clock uncertainty (in-session over the golden SDC: a re-sign of a 60 / 25 kit SDC is
# timed at the policy too).  Each overridden kind on every clock and every clock pair; real <-> virtual seam pairs split half / half (counted
# once per seam, gen_phys.UNC_SPLIT).  Nothing else in the golden SDC changes. ----
proc so_unc_apply {kind v split} {
  set virt {}
  foreach c [all_clocks] { if {![llength [get_property $c sources]]} { lappend virt [get_full_name $c] } }
  set_clock_uncertainty $v -$kind [all_clocks]
  foreach a [all_clocks] {
    foreach b [all_clocks] {
      set seam [expr {([get_full_name $a] in $virt) != ([get_full_name $b] in $virt)}]
      set w [expr {$seam ? ([get_full_name $a] in $virt ? $split : 1.0 - $split) * $v : $v}]
      if {[catch {set_clock_uncertainty -from $a -to $b -$kind $w} msg]} { incr ::so_unc_err; set ::so_unc_msg $msg }
    }
  }
}
set ::so_unc_err 0; set ::so_unc_msg -
if {[catch {@APPLY@} msg]} { incr ::so_unc_err; set ::so_unc_msg $msg }
so UNC_POLICY @POLICY@ setup @UNC_SETUP@ hold @UNC_HOLD@ kinds @KINDS@ errors $::so_unc_err
"""


def overridden_kinds(policy=None):
    """uncertainty kinds the policy sets in-session: those whose policy value differs from the legacy SDC value."""
    pol = _SL.margin_policy(policy)
    if pol == "legacy":
        return ()
    cur, leg = _SL.policy_uncertainty(pol), _SL.policy_uncertainty("legacy")
    return tuple(k for k, a, b in zip(("setup", "hold"), cur, leg) if abs(a - b) > 1e-9)


def unc_policy_tcl(policy=None):
    """the in-session uncertainty override of the sign-off margin policy ('' for legacy: the SDC as written)."""
    pol = _SL.margin_policy(policy)
    kinds = overridden_kinds(pol)
    if not kinds:
        return ""
    su, hu = _SL.policy_uncertainty(pol)
    val = dict(setup=su, hold=hu)
    t = UNC_POLICY_TCL.replace("@APPLY@", "; ".join(f"so_unc_apply {k} {val[k]:g} @UNC_SPLIT@" for k in kinds))
    for k, v in (("@UNC_SETUP@", f"{su:g}"), ("@UNC_HOLD@", f"{hu:g}"), ("@UNC_SPLIT@", f"{UNC_SEAM_SPLIT:g}"),
                 ("@POLICY@", pol), ("@KINDS@", ",".join(kinds))):
        t = t.replace(k, v)
    return t


_UNC_RE = re.compile(r"^\s*set_clock_uncertainty\s+(.*)$", re.M)


def sdc_uncertainty(text):
    """Return the last global setup and hold uncertainties, excluding directed seam commands."""
    out = dict(setup=None, hold=None)
    directed = {"-from", "-to", "-rise_from", "-fall_from", "-rise_to", "-fall_to"}
    for m in _UNC_RE.finditer(text):
        w = m.group(1).split()
        if directed.intersection(w):
            continue
        kinds = [k for k in ("setup", "hold") if f"-{k}" in w] or ["setup", "hold"]
        vals = [x for x in w if not x.startswith("-") and not x.startswith("[") and not x.endswith("]")]
        try:
            v = float(vals[0])
        except (IndexError, ValueError):
            continue
        for k in kinds:
            out[k] = v
    return out


def margin_policy_record(policy, sdc_text):
    """the signoff.json policy fields of the margin policy: margin_policy, the policy uncertainty and what it overrode."""
    pol = _SL.margin_policy(policy)
    su, hu = _SL.policy_uncertainty(pol)
    sdc = sdc_uncertainty(sdc_text or "")
    kinds = overridden_kinds(pol)
    rec = dict(margin_policy=("nominal OWNER 12.24b/c (setup uncertainty 0, hold unchanged)" if pol == "nominal"
                              else "legacy setup 60 / hold 25 (A/B only)"),
               margin_policy_switch=f"{_SL.MARGIN_POLICY_ENV}=legacy | signoff.py run --margin-policy legacy",
               margin_policy_rule=_SL.MARGIN_POLICY_RULE, uncertainty_setup_ps=su, uncertainty_hold_ps=hu,
               uncertainty_source={k: ("in-session override after read_sdc" if k in kinds else "golden SDC as written")
                                   for k in ("setup", "hold")},
               sdc_uncertainty_ps=sdc)
    if kinds:
        rec["sdc_uncertainty_overridden"] = {k: dict(sdc=sdc[k], signoff=v, changed=sdc[k] is None or abs(sdc[k] - v) > 1e-9)
                                             for k, v in (("setup", su), ("hold", hu)) if k in kinds}
    return rec


NATIVE_PAD_TAG = "# OT_NATIVE_PAD_INPUT"


def native_pad_inputs(sdc_text):
    """Exact existing recovered-pad eye contracts; never substitute the seam vclk budget."""
    import math
    out, seen = [], set()
    for ln in sdc_text.splitlines():
        if not ln.startswith(NATIVE_PAD_TAG):
            continue
        w = ln.split()
        if (len(w) != 6 or w[:2] != ['#', 'OT_NATIVE_PAD_INPUT']
                or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', w[2])
                or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*\[\*\]', w[3]) or w[3] in seen):
            raise ValueError(f'signoff: malformed or duplicate native pad contract: {ln}')
        try:
            mn, mx = float(w[4]), float(w[5])
        except ValueError as exc:
            raise ValueError(f'signoff: invalid native pad delay: {ln}') from exc
        if not all(map(math.isfinite, (mn, mx))) or mn > mx:
            raise ValueError(f'signoff: invalid native pad delay: {ln}')
        seen.add(w[3]); out.append((w[2], w[3], mn, mx))
    declared = re.findall(r'^set pad_native_inputs \[get_ports \{([^}]*)\}\]$', sdc_text, re.M)
    if len(declared) > 1 or (declared and set(declared[0].split()) != seen):
        raise ValueError('signoff: native pad metadata missing or inconsistent; regenerate kit before qualification')
    return out


def _native_pad_tcl(t, contracts):
    anchor = "so INPUTS {*}[lsort -unique [lmap p $so_din {regsub {\\[[0-9]+\\]$} [get_full_name $p] {}}]]\n"
    overlay = "@IN_MIN_PORTS@\n"
    if t.count(anchor) != 1 or t.count(overlay) != 1:
        raise ValueError('signoff: native pad overlay anchors changed')
    lines = ['set so_native_in {}\n', 'set so_native_clocks {}\n']
    restore = []
    for ck, sel, mn, mx in contracts:
        lines += [f'set so_native_ck [get_clocks -quiet {{{ck}}}]\n',
                  f'if {{[llength $so_native_ck] != 1 || ![llength [get_property [lindex $so_native_ck 0] sources]]}} '
                  f'{{error "missing physical native pad clock {ck}"}}\n',
                  f'set so_native_ports [get_ports -quiet {{{sel}}}]\n',
                  f'if {{![llength $so_native_ports]}} {{error "empty native pad selector {sel}"}}\n',
                  'dict lappend so_native_clocks [lindex $so_native_ck 0] {*}$so_native_ports\n',
                  'foreach p $so_native_ports {\n'
                  '  if {$p ni [all_inputs] || [get_full_name $p] in $so_ck_ports || [get_full_name $p] in $so_native_in} {error "ambiguous native pad input"}\n'
                  '  lappend so_native_in [get_full_name $p]\n' ' }\n']
        restore += [f'  set_input_delay -min {mn:.12g} -clock [get_clocks {{{ck}}}] [get_ports {{{sel}}}]\n',
                    f'  set_input_delay -max {mx:.12g} -clock [get_clocks {{{ck}}}] [get_ports {{{sel}}}]\n']
    lines += ['set so_din [lmap p $so_din {if {[get_full_name $p] in $so_native_in} continue; set p}]\n',
              'so NATIVE_PAD_INPUTS [llength $so_native_in] golden_delays_preserved\n']
    return t.replace(anchor, anchor + ''.join(lines)).replace(overlay, overlay + ''.join(restore))


NATIVE_HOLD_TCL = r"""    # A worse parent input may hide a local native path to the same capture.
    set so_native_hold {}
    dict for {so_ck so_ports} $so_native_clocks {
      set so_paths [find_timing_paths -path_delay min -from $so_ports -to $so_ck -group_path_count 100000 -endpoint_path_count 1 -slack_max 0]
      if {[llength $so_paths] >= 100000} {error "truncated native pad hold census"}
      foreach so_pe $so_paths {
        set so_sl [get_property $so_pe slack]
        set so_eo [get_property $so_pe endpoint]
        if {$so_sl >= 0 || [$so_eo is_top_level_port]} continue
        set so_ep [get_full_name $so_eo]
        if {![dict exists $so_native_hold $so_ep] || $so_sl < [dict get $so_native_hold $so_ep]} {
          dict set so_native_hold $so_ep $so_sl
        }
      }
    }
    set so_native_wns 0.0
    dict for {so_ep so_sl} $so_native_hold {
      if {$so_sl < $so_native_wns} {set so_native_wns $so_sl}
      if {![dict exists $so_np_core $so_ep] || $so_sl < [dict get $so_np_core $so_ep]} {
        dict set so_np_core $so_ep $so_sl
      }
    }
    so STD_MIN_NATIVE n [dict size $so_native_hold] wns [format %.2f $so_native_wns]
"""


FWD_RING_TAG = "# OT_FWD_RING_INPUTS"


def fwd_ring_inputs(sdc_text):
    """[(forwarded clock, [port selectors])] from the golden SDC's landing_contract.ring_input_sdc tags; [] = none."""
    out = []
    for ln in sdc_text.splitlines():
        if ln.startswith(FWD_RING_TAG + " "):
            w = ln.split()[2:]
            if len(w) < 2:
                raise ValueError(f"signoff: malformed {FWD_RING_TAG} line: {ln}")
            out.append((w[0], w[1:]))
    return out


FWD_RING_MIN_TAG = "# OT_FWD_RING_MIN"


def fwd_ring_min(sdc_text):
    """the opt-in ring input -min of the golden SDC (landing_contract RING_MIN_TAG, plan clock.ring_hold); None = none."""
    v = [ln.split()[2] for ln in sdc_text.splitlines() if ln.startswith(FWD_RING_MIN_TAG + " ")]
    if len(v) > 1 or any(len(ln.split()) != 3 for ln in sdc_text.splitlines() if ln.startswith(FWD_RING_MIN_TAG + " ")):
        raise ValueError(f"signoff: malformed {FWD_RING_MIN_TAG}")
    return float(v[0]) if v else None


def _fwd_ring_tcl(t, fwd_ring, hin, hold_in_min_ports, ring_min=None):
    """DIE-HEAD-36 (COORD 10-29 21:11 (3)): source-synchronous ring inputs are timed against their forwarded write
    clock (golden SDC).  (a) The clock insertion measure uses the pinreg_measure.tcl flop set: the forwarded ring
    writers (registers clocked only by a forwarded ring clock) are not local-clock pin flops.  (b) Those inputs leave
    $so_din (the vclk boundary-hold overlay would replace their forwarded-clock input delays, OpenSTA drops a port's
    other-clock delays) and get the same overlay min re-referenced to their own forwarded clock."""
    regs_ff = "foreach p [all_registers -clock_pins] { dict set so_ff_regs [regsub {/[^/]+$} [get_full_name $p] {}] $p }\n"
    regs = "foreach p [all_registers -clock_pins] { dict set so_regs [regsub {/[^/]+$} [get_full_name $p] {}] $p }\n"
    inputs = "so INPUTS {*}[lsort -unique [lmap p $so_din {regsub {\\[[0-9]+\\]$} [get_full_name $p] {}}]]\n"
    ov = "@IN_MIN_PORTS@\n"
    for a in (regs, inputs, ov):
        if t.count(a) != 1:
            raise ValueError("signoff: session template anchors for the forwarded-ring scope changed")
    if t.count(regs_ff) > 1:
        raise ValueError("signoff: session template anchors for the forwarded-ring scope changed")
    clocks = " ".join(sorted({ck for ck, _ in fwd_ring}))
    sel = " ".join(s for _ck, sels in fwd_ring for s in sels)
    keep = "if {[llength [set so_cl [ot_cf_clocks $p]]] == 1 && [get_full_name [lindex $so_cl 0]] in $::so_fwd_clks} continue; "
    t = t.replace(regs_ff, regs_ff.replace("{ dict set", "{ " + keep + "dict set"))
    t = t.replace(regs, regs.replace("{ dict set", "{ " + keep + "dict set"))
    t = t.replace(inputs, inputs + f"set so_fwd_clks {{{clocks}}}\n"
                  f"set so_fwd_in [lmap p [get_ports {{{sel}}}] {{get_full_name $p}}]\n"
                  "set so_din [lmap p $so_din {if {[get_full_name $p] in $so_fwd_in} continue; set p}]\n"
                  "so FWD_RING_INPUTS clocks $so_fwd_clks ports [llength $so_fwd_in]\n")
    lines = []
    for ck, sels in fwd_ring:
        for s in sels:
            v = float((hold_in_min_ports or {}).get(s.split("[")[0], hin)) if ring_min is None else float(ring_min)
            lines.append(f"  set_input_delay -min {v:g} -clock {ck} [get_ports {{{s}}}]\n")
    return t.replace(ov, ov + "".join(lines))


def _port_hold_overlay(direction, values, ft_decl, shift=0.0):
    """Keep die-timed FT endpoints out of per-port overrides after bus expansion."""
    out = []
    for value, ports in _group_ports(values):
        selected = f"[get_ports {{{' '.join(p + '[*]' for p in ports)}}}]"
        command = f"set_{direction}_delay -min {value + shift:g} -clock [lindex $so_vclk 0]"
        if ft_decl:
            excluded = "$so_ft_in" if direction == "input" else "$so_ft_out"
            # Filter resolved pins, not bus strings: an override can contain a mix
            # of core-owned and die-owned bits of the same bus.
            out += [f"  set so_override_ports {selected}\n",
                    f"  set so_override_ports [lmap p $so_override_ports {{if {{[get_full_name $p] in {excluded}}} continue; set p}}]\n",
                    f"  if {{[llength $so_override_ports]}} {{ {command} $so_override_ports }}\n"]
        else:
            out.append(f"  {command} {selected}\n")
    return "".join(out)


def _group_ports(m):
    """{port: ps} -> [(ps, [ports])] sorted (one overlay command per distinct value)."""
    g = {}
    for p, v in (m or {}).items():
        g.setdefault(float(v), []).append(p)
    return sorted((v, sorted(ps)) for v, ps in g.items())


def parse_session(text):
    """SO lines -> dict; SO_CK -> clock arrays; SO_PATH blocks -> text."""
    r = dict(kv={}, ck=[], blocks={})
    blk, buf = None, []
    for ln in text.splitlines():
        if ln.startswith("SO_PATH_BEGIN "):
            blk, buf = ln.split(None, 1)[1].strip(), []
            continue
        if ln.startswith("SO_PATH_END"):
            if blk:
                # CHECK_SETUP is input to the coverage counters. Verbose endpoint lists can
                # exceed the diagnostic tail limit and push all warning headers out of it.
                body = "\n".join(buf)
                r["blocks"][blk] = body if blk == "CHECK_SETUP" else body[-20000:]
            blk = None
            continue
        if blk is not None:
            buf.append(ln)
            continue
        if ln.startswith("SO_CK "):
            f = ln.split()
            try:
                r["ck"].append((int(f[1]), float(f[2]), f[3] if len(f) > 3 else ""))
            except (ValueError, IndexError):
                pass
            continue
        if ln.startswith("SO_CKP "):
            f = ln.split()
            try:
                r.setdefault("ckp", []).append((int(f[1]), int(f[2]), float(f[3]), float(f[4]), f[5]))
            except (ValueError, IndexError):
                pass
            continue
        if re.fullmatch(r"SO_STATIC_STRAP_ENDPOINT \S+", ln):
            r.setdefault("static_strap_endpoints", []).append(ln.split(None, 1)[1])
            continue
        if ln.startswith("SO "):
            f = ln.split(None, 2)
            if len(f) >= 2:
                k = f[1]
                v = f[2] if len(f) > 2 else ""
                if k == "PERIOD":
                    c, p = v.split()
                    r["kv"].setdefault("PERIOD", {})[c] = _f(p)
                else:
                    r["kv"][k] = v
    return r


def _f(x):
    try:
        v = float(x)
        return None if v != v else v
    except (TypeError, ValueError):
        return None


def port_pinflops(ckp):
    """REAL-VIEWS-PORTS 11-19: {clock port: {n, min, max, in: {n,min,max}, out: {n,min,max}}} of the pin flops (registers
    fed by a data input or feeding an output) per clock source port; min = arrival_min_rise, max = arrival_max_rise at
    the register clock pin (source latency 0, as insertion_pinflops).  in = input-side pin flops (capture), out =
    output-side pin flops (launch).  Port '-' = pin flops whose clock pin traces to no clock source port."""
    if not ckp:
        return None
    by = {}
    for bi, bo, amax, amin, port in ckp:
        by.setdefault(port, []).append((bi, bo, amax, amin))

    def rng(rows):
        return dict(n=len(rows), min=round(min(r[3] for r in rows), 2), max=round(max(r[2] for r in rows), 2)) if rows else None
    return {p: dict(rng(rows), **{"in": rng([r for r in rows if r[0]]), "out": rng([r for r in rows if r[1]])})
            for p, rows in sorted(by.items())}


def stats(v):
    if not v:
        return None
    return dict(n=len(v), min=round(min(v), 2), mean=round(sum(v) / len(v), 2), max=round(max(v), 2),
                spread=round(max(v) - min(v), 2))


def declared_static_straps(kit, sdc):
    """Only R7-declared straps with the generator's explicit source false-path.

    No wildcard or arbitrary false-path is a strap declaration.  Missing or
    unrecognized constraint syntax retains ordinary coverage gating.
    """
    if not kit:
        return []
    import face_guard
    declared = set(face_guard.kit_strap_list(kit))
    # the one-line form and the generator's continued `-from [list [get_ports {strap_k[0]}] ...]` form (QC-SWEEP-FIX 12-12: archived SDCs of the
    # re-signed QC units); a declared strap bus counts through its bit ports strap_k[n]
    ports = face_guard.sdc_false_path_ports(sdc)
    constrained = set(ports) | {re.sub(r"\[[0-9]+\]$", "", n) for n in ports}
    return sorted(declared & constrained)


def static_strap_tcl(straps):
    """Observe register data pins fed exclusively by declared static straps.

    The timing network and constraints are unchanged.  Names are emitted only
    after a complete successful structural walk; Python intersects them with
    the actual verbose unconstrained endpoint list.
    """
    if not straps:
        return ""
    import face_guard
    names = " ".join(face_guard.strap_list(straps))
    return r'''# OWNER R7: quasi-static ID/count straps, false-pathed at the parent boundary.
if {[catch {
  set so_ss_roots [dict create]
  foreach so_ss_root {@NAMES@} { dict set so_ss_roots $so_ss_root 1 }
  set so_ss_ports [dict create]
  set so_ss_sources {}
  foreach so_ss_p [all_inputs] {
    set so_ss_name [get_full_name $so_ss_p]
    set so_ss_root $so_ss_name
    regexp {^(.+)\[[0-9]+\]$} $so_ss_name -> so_ss_root
    if {[dict exists $so_ss_roots $so_ss_root]} {
      dict set so_ss_ports $so_ss_name 1
      lappend so_ss_sources $so_ss_p
    }
  }
  set so_ss_data [dict create]
  foreach so_ss_p [all_registers -data_pins] {
    dict set so_ss_data [get_full_name $so_ss_p] 1
  }
  set so_ss_proven [dict create]
  if {[llength $so_ss_sources]} {
    foreach so_ss_p [get_fanout -from $so_ss_sources -flat -endpoints_only -trace_arcs all] {
      set so_ss_name [get_full_name $so_ss_p]
      if {![dict exists $so_ss_data $so_ss_name]} { continue }
      set so_ss_start [get_fanin -to $so_ss_p -flat -startpoints_only -trace_arcs all]
      set so_ss_ok [expr {[llength $so_ss_start] > 0}]
      foreach so_ss_s $so_ss_start {
        if {![dict exists $so_ss_ports [get_full_name $so_ss_s]]} { set so_ss_ok 0; break }
      }
      if {$so_ss_ok} { dict set so_ss_proven $so_ss_name 1 }
    }
  }
} so_ss_error]} {
  puts "SO STATIC_STRAP_ERROR $so_ss_error"
} else {
  foreach so_ss_name [lsort [dict keys $so_ss_proven]] {
    puts "SO_STATIC_STRAP_ENDPOINT $so_ss_name"
  }
}
'''.replace("@NAMES@", names)


def signed_hard_instances(kit, src_tree=None):
    """UNCONST-IN-HARDVIEW (COORD 11-22, COLROM a6098c6b5f): {physical instance: view dir} of the kit's hard cores whose view is SIGNED.
    The instances and their view libs come from KIT/core_latency.json (rows inst / lib); the view's signoff.json sits next to the lib or
    one directory up, under the lib path itself (absolute), the kit's src_tree (kit_rtl_paths.json) or SRC_TREE.  A view without a
    readable SIGNED signoff.json gives nothing (fail closed: its endpoints still count)."""
    out = {}
    if not kit:
        return out
    kit = Path(kit)
    try:
        rows = json.loads((kit / "core_latency.json").read_text()).get("rows") or []
    except (OSError, ValueError, AttributeError):
        return out
    roots = [Path(src_tree)] if src_tree else []
    try:
        st = json.loads((kit / "kit_rtl_paths.json").read_text()).get("src_tree")
        if st:
            roots.append(Path(st))
    except (OSError, ValueError, AttributeError):
        pass
    seen = {}
    for r in rows:
        inst, lib = str(r.get("inst") or ""), str(r.get("lib") or "")
        if not inst or not lib:
            continue
        if lib not in seen:
            seen[lib] = None
            cands = [Path(lib)] if Path(lib).is_absolute() else [root / lib for root in roots]
            for lp in cands:
                for d in (lp.parent, lp.parent.parent):
                    try:
                        if json.loads((d / "signoff.json").read_text()).get("verdict") == "SIGNED":
                            seen[lib] = str(d)
                            break
                    except (OSError, ValueError, AttributeError):
                        continue
                if seen[lib]:
                    break
        if seen[lib]:
            out[inst] = seen[lib]
    return out


def under_hard(ep, hard):
    """the signed hard instance an endpoint name (inst/pin, '/' or '.' separated) is a pin of or under, else None"""
    for h in hard:
        for hh in {h, h.replace(".", "/")}:
            if ep.startswith(hh + "/") or ep.startswith(hh + "."):
                return h
    return None


def check_setup_counts(text, ft_out=(), static_strap_endpoints=(), hard_signed=()):
    """counts from check_setup output.  ft_out: declared 12.2a1 die-timed ft outputs -- listed (verbose) unconstrained
    endpoints among them are counted as ft_die_timed, not as unconstrained core IO.  hard_signed: physical instances of hard
    cores whose view is SIGNED (UNCONST-IN-HARDVIEW): a listed endpoint that is a pin of / under one is an input of a signed
    view without a check arc in its lib, counted as hard_view_unconstrained, not as unconstrained (OT_SIGNOFF_HARDVIEW_UNCONST=0 off)."""
    c = dict(unconstrained=0, unclocked=0, loops=0, multiple_clock=0, generated=0)
    if os.environ.get("OT_SIGNOFF_HARDVIEW_UNCONST", "1") == "0":
        hard_signed = ()
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        m = re.search(r"There (?:are|is) (\d+) unconstrained endpoints?", ln)
        if m:
            c["unconstrained"] = int(m.group(1))
            if ft_out or static_strap_endpoints or hard_signed:
                listed = []
                for x in lines[i + 1:]:
                    if not x.startswith((" ", "\t")) or not x.strip():
                        break
                    listed.append(x.strip())
                ft = sorted(set(listed) & set(ft_out))
                c["unconstrained"] -= len(ft)
                c["ft_die_timed"] = len(ft)
                static = sorted((set(listed) & set(static_strap_endpoints)) - set(ft))
                c["unconstrained"] -= len(static)
                if static:
                    c["static_strap_endpoints"] = len(static)
                hv = sorted(x for x in set(listed) - set(ft) - set(static) if under_hard(x, hard_signed))
                if hv:
                    c["unconstrained"] -= len(hv)
                    c["hard_view_unconstrained"] = len(hv)
                    c["hard_view_instances"] = sorted({under_hard(x, hard_signed) for x in hv})
        m = re.search(r"There (?:are|is) (\d+) (?:register/latch pins? with no clock|unclocked register/latch pins?\b)", ln)
        if m:
            c["unclocked"] = int(m.group(1))
        m = re.search(r"There (?:are|is) (\d+) combinational loops?", ln)
        if m:
            c["loops"] = int(m.group(1))
        m = re.search(r"There (?:are|is) (\d+) pins? with multiple clocks", ln)
        if m:
            c["multiple_clock"] = int(m.group(1))
        m = re.search(r"There (?:are|is) (\d+) generated clocks? that (?:are|is) not connected", ln)
        if m:
            c["generated"] = int(m.group(1))
    return c


def _tcl_words(v):
    """a Tcl list as printed by `so` (an element with [ ] is braced and its brackets backslashed): plain words"""
    return [w.strip("{}").replace("\\", "") for w in (v or "").split()]


def corner_result(parsed, hard_signed=(), fresh=False):
    kv = parsed["kv"]
    allck = [a for _, a, _ in parsed["ck"]]
    bnd = [a for b, a, _ in parsed["ck"] if b]
    out = dict(done=kv.get("DONE") == "1", design=kv.get("DESIGN"), cells=_f(kv.get("CELLS")),
               parasitics=kv.get("PARASITICS"), clocks=(kv.get("CLOCKS") or "").split(),
               vclks=(kv.get("VCLKS") or "").split(), periods=kv.get("PERIOD", {}),
               generated_clocks=(kv.get("GENERATED_CLOCKS") or "").split(),
               clock_ports=(kv.get("CLOCK_PORTS") or "").split(), inputs=(kv.get("INPUTS") or "").split(),
               outputs=(kv.get("OUTPUTS") or "").split(), overlay=kv.get("OVERLAY"),
               ff_vclk_reference=kv.get("FF_VCLK"))
    if kv.get("FF_VCLK_HARD_INSERTION"):               # PARENT-HOLD 12-05: only printed by a hard-macro-boundary session
        out.update(ff_vclk_hard=kv["FF_VCLK_HARD_INSERTION"], ff_vclk_hard_window=kv.get("FF_VCLK_HARD_WINDOW"),
                   ff_vclk_hard_ports=kv.get("FF_VCLK_HARD_PORTS"))
    for tag in ("SDC", "STD"):
        for k in ("WNS_MAX", "WNS_MIN", "TNS_MAX", "TNS_MIN", "NVIOL_MAX", "NVIOL_MIN"):
            out[f"{tag.lower()}_{k.lower()}"] = _f(kv.get(f"{tag}_{k}"))
    if "STD_MIN_START" in kv:                       # KW-FIX-24: only printed when STD min violators exist
        d = _kvlist(kv["STD_MIN_START"])
        out["std_min_start"] = dict({k: _f(d.get(k)) for k in ("port", "other", "reg", "trunc", "err")},
                                    ports=(kv.get("STD_MIN_START_PORTS") or "").split())
        if _kvlist(kv["STD_MIN_START"]).get("oport") is not None:     # S81-TYPES-5 11-07: output-port endpoints
            out["std_min_start"].update(oport=_f(_kvlist(kv["STD_MIN_START"]).get("oport")),
                                        oports=(kv.get("STD_MIN_START_OPORTS") or "").split())
        if "STD_MIN_NONPORT" in kv:                 # DIE-KV-88 11-07: report only, read by eco_loop.near_miss
            d = _kvlist(kv["STD_MIN_NONPORT"])
            out["std_min_start"].update(nonport_n=_f(d.get("n")), nonport_wns=_f(d.get("wns")))
            if d.get("core_n") is not None:         # KW-FIX-36 R4: the census without output-port endpoints
                out["std_min_start"].update(core_n=_f(d.get("core_n")), core_wns=_f(d.get("core_wns")))
        if "NATIVE_PAD_INPUTS" in kv:
            d = _kvlist(kv.get("STD_MIN_NATIVE") or "")
            out["std_min_start"].update(native_n=_f(d.get("n")), native_wns=_f(d.get("wns")))
    out["slew_viol"] = _f(kv.get("SLEW_VIOL"))
    out["cap_viol"] = _f(kv.get("CAP_VIOL"))
    fo = (kv.get("FANOUT_MAX") or "").split()
    out["fanout_max"] = _f(fo[0]) if fo else None
    out["fanout_worst_net"] = fo[1] if len(fo) > 1 else None
    out["fanout_viol"] = _f(kv.get("FANOUT_VIOL"))
    ftd = (kv.get("FT_DIE_TIMED") or "").split()
    ft_out = ftd[ftd.index("out") + 1:] if "out" in ftd else []
    static_strap_endpoints = parsed.get("static_strap_endpoints", [])
    out["check_setup"] = check_setup_counts(parsed["blocks"].get("CHECK_SETUP", ""), ft_out, static_strap_endpoints, hard_signed)
    if static_strap_endpoints:
        out["static_strap_endpoints"] = sorted(set(static_strap_endpoints))
    if ftd:
        out["ft_die_timed"] = " ".join(ftd)
    out["ck_errors"] = _f(kv.get("CK_ERRORS"))
    if "CK_UNCLOCKED" in kv:
        out["ck_unclocked"] = _f(kv["CK_UNCLOCKED"])
    hb = (kv.get("HOOK_BLOCKAGES") or "").split()
    if hb and hb[0].isdigit():
        out["hook_blockages"] = int(hb[0])
        out["hook_blockage_first"] = hb[1] if len(hb) > 1 and hb[1] != "-" else None
    elif hb:
        out["hook_blockage_error"] = " ".join(hb[1:])[:200] or hb[0]
    pg = (kv.get("PG") or "").split()
    out["pg_terms"] = _f(pg[0]) if pg else None
    out["pg_open"] = _f(pg[1]) if len(pg) > 1 else None
    out["pg_first_open"] = pg[2] if len(pg) > 2 and pg[2] != "-" else None
    lk = (kv.get("LINK") or "").split()
    if len(lk) < 5 and fresh:
        out["link"] = None                             # a session of THIS tool prints the census: none = unlinked_instances FAILs (fail closed)
    if len(lk) >= 5:                                   # absent in the log of an older session script: no key (run_corner marks a fresh run without a census)
        out["link"] = dict(instances=_f(lk[0]), logical=_f(lk[1]), linked=_f(lk[2]), allowed_empty=_f(lk[3]), unlinked=_f(lk[4]),
                           unlinked_masters=_tcl_words(kv.get("LINK_UNLINKED")), allowed_empty_masters=_tcl_words(kv.get("LINK_EMPTY")))
        bb = (kv.get("LINK_BBOX") or "").split(None, 1)
        if bb and bb[0].isdigit():
            out["link"].update(blackbox=int(bb[0]), blackbox_masters=_tcl_words(bb[1] if len(bb) > 1 else ""))
    out["insertion_all"] = stats(allck)
    out["insertion_pinflops"] = stats(bnd)
    if parsed.get("ckp"):
        out["port_pinflops"] = port_pinflops(parsed["ckp"])
    out["pair_skew"] = pair_skew_result(kv)
    out["clock_endpoint_masters"] = kv["CLOCK_ENDPOINT_MASTERS"].split() if "CLOCK_ENDPOINT_MASTERS" in kv else None
    out["clock_endpoint_mapping_errors"] = _f(kv.get("CLOCK_ENDPOINT_MAPPING_ERRORS"))
    out["ocv5_wns_max"] = _f(kv.get("OCV5_WNS_MAX"))
    out["ocv5_wns_min"] = _f(kv.get("OCV5_WNS_MIN"))
    if "DROOP665_WNS_MAX" in kv:                    # 12.4a b2 --droop-check only (key absent otherwise)
        out["droop665_wns_max"] = _f(kv.get("DROOP665_WNS_MAX"))
    if "UNC_POLICY" in kv:                          # OWNER 12.24b in-session override (absent under legacy)
        f = kv["UNC_POLICY"].split()
        d = _kvlist(" ".join(f[1:])) if f else {}
        out["unc_policy"] = dict(policy=f[0] if f else None, setup_ps=_f(d.get("setup")), hold_ps=_f(d.get("hold")),
                                 errors=_f(d.get("errors")))
    return out


def _kvlist(text):
    """'k1 v1 k2 v2 ...' -> dict (values as text)"""
    f = (text or "").split()
    return dict(zip(f[0::2], f[1::2]))


PAIR_TGT_SO_TCL = (
    "so PAIR_TARGETS pins [dict get $so_pm target_pins] unmatched [dict get $so_pm target_unmatched]\n"
    "foreach dly {max min} {\n"
    "  set m [dict get $so_pm tgt_$dly]\n"
    "  so PAIR_TGT_$dly {*}[concat {*}[lmap k {n worst bounded signed launch capture crpr p99_raw searched nopath verify} "
    "{list $k [dict get $m $k]}]]\n"
    "}\n")
PAIR_TARGET_HEADER = "# inst pin mean_pin_register_insertion_ps"
PAIR_TARGET_FILES = {"tt": "core_latency.txt", "ff": "core_latency_ff.txt"}


def pair_target_file(disc, corner):
    """the kit's planned core clock-pin earliness file for this corner, or None (COORD 2026-10-28 21:33 rule 2: skew =
    arrival minus planned target).  Only a kit with early core taps has one: config.mk exports OT_CORE_LAT (gen_phys:
    tap_balance plans core pins to effective = pin + L) and the corner file is a signed mean contract
    (core_latency.txt TT / core_latency_ff.txt FF, header PAIR_TARGET_HEADER; the legacy ETM_MAX_BOUND diagnostic is not
    a target).  SS / no kit / no table -> None (pin-arrival skew only, session unchanged)."""
    kit = disc.get("kit")
    name = PAIR_TARGET_FILES.get(corner)
    if not kit or not name:
        return None
    cfg, root = kit_config(kit)
    f = Path(kit) / name if (Path(kit) / name).is_file() or root is None else Path(root) / name
    if cfg is None or not cfg.is_file() or not re.search(r"^export OT_CORE_LAT\s*=", cfg.read_text(), re.M) or not f.is_file():
        return None
    lines = f.read_text().splitlines()
    if not lines or not lines[0].startswith(PAIR_TARGET_HEADER):
        return None
    return f


def _pair_checks(kv, prefix):
    checks = {}
    for dly in ("max", "min"):
        d = _kvlist(kv.get(f"{prefix}{dly}"))
        if not d:
            continue
        checks[dly] = dict(n=_f(d.get("n")), worst_abs_ps=_f(d.get("worst")), bounded=d.get("bounded") == "1",
                           worst_signed_ps=_f(d.get("signed")), worst_launch=d.get("launch"),
                           worst_capture=d.get("capture"), worst_crpr_ps=_f(d.get("crpr")),
                           p99_raw_ps=_f(d.get("p99_raw")), searched=_f(d.get("searched")),
                           nopath=_f(d.get("nopath")), verify_ps=_f(d.get("verify")))
    return checks


def pair_skew_result(kv):
    """the SO PAIR_* lines of a corner session (pair_skew.tcl ot_ps_measure): per check (max = setup, min = hold) the
    EXHAUSTIVE related-pair count, the worst CPPR-credited damage (setup: launch late vs capture early; hold: capture
    late vs launch early; = the die_sta.py pair skew), whether it is exact or a bound, and the uncredited p99.
    With a target file (PAIR_TGT_* lines, pair_target_file) 'checks' is the TARGET-RELATIVE measurement the gate reads
    (effective arrival = pin arrival + planned core earliness L; skew + L_capture - L_launch) and the pin-arrival one
    moves to 'checks_pin_arrival' (information); without one the record is unchanged."""
    checks = _pair_checks(kv, "PAIR_")
    cnt = {k: _f(v) for k, v in _kvlist(kv.get("PAIR_COUNTS")).items()}
    out = dict(done=kv.get("PAIR_DONE") == "1", checks=checks, counts=cnt, method=kv.get("PAIR_METHOD"), seconds=_f(kv.get("PAIR_SECONDS")),
               measurement="every same-clock register pair with a timing fan-in relation (exhaustive); worst "
                           "damage CPPR-credited from the pair's own path end (exact unless bounded); p99 uncredited",
               tsv="pair_skew.tsv")
    if "PAIR_TARGETS" in kv:
        tgt = _pair_checks(kv, "PAIR_TGT_")
        out.update(checks=tgt, checks_pin_arrival=checks, basis="target_relative",
                   targets={k: _f(v) for k, v in _kvlist(kv.get("PAIR_TARGETS")).items()},
                   basis_note="gate = arrival minus planned target: effective arrival = pin arrival + planned core "
                              "earliness L (kit core_latency file), skew + (L_capture - L_launch), CPPR unchanged; "
                              "checks_pin_arrival = raw pin arrivals (information)")
    return out


RELATED_PAIRS_TCL = """
# ---- DIE-LEVEL-CHECK-1119 (FABLE-PD-KV-2300 C): kit-exported related tap pairs (die_sta_related --related-pairs) ----
if {[catch {set ::env(OT_KTP_OUT) /out/related_pairs.json; source /out/kit_tap_related_pairs.tcl} ktp_err]} { puts "OT_KTP_ERROR $ktp_err" }
"""


def export_related_pairs_tcl(od):
    """append the read-only related-tap-pair export (kit_tap_related_pairs.tcl) to a corner session: writes
    <corner dir>/related_pairs.json {related_pairs: {block: [[port, port], ...]}}.  Missing tcl -> nothing (loud)."""
    ktp = Path(__file__).resolve().parent / "kit_tap_related_pairs.tcl"
    if not ktp.is_file():
        print(f"RELATED_PAIRS not exported: {ktp} missing")
        return False
    shutil.copyfile(ktp, Path(od) / "kit_tap_related_pairs.tcl")
    with open(Path(od) / "session.tcl", "a") as fh:
        fh.write(RELATED_PAIRS_TCL)
    return True


def collect_related_pairs(out):
    """copy <out>/tt/related_pairs.json to <out>/related_pairs.json (beside signoff.json); True when present."""
    src = Path(out) / "tt" / "related_pairs.json"
    if not src.is_file():
        return False
    shutil.copyfile(src, Path(out) / "related_pairs.json")
    return True


def final_routed_inputs(disc):
    """The final signoff STA session has both the routed database and its SPEF."""
    if not disc.get("odb") or not disc.get("spef"):
        return False
    odb, spef = Path(disc["odb"]), Path(disc["spef"])
    return odb.name == "6_final.odb" and spef == odb.with_suffix(".spef") and odb.is_file() and spef.is_file()


def run_corner(corner, disc, out, image=IMAGE, docker=DOCKER_DEFAULT, dry=False, ff_vclk="sdc", droop=None,
               margin_policy=None, retain_child_clock_witness=False, parent_boundary_instances=(), parent_boundary_std_limit=0):
    od = Path(out) / corner
    od.mkdir(parents=True, exist_ok=True)
    mlibs, mmiss = macro_libs(disc.get("kit"), corner, config=disc.get("library_config"))
    mounts = [("base", disc["base"]), ("sdc", str(od / "sdcdir")), ("out", str(od))]
    (od / "sdcdir").mkdir(exist_ok=True)
    (od / "sdcdir" / "golden.sdc").write_text(Path(disc["sdc"]).read_text())
    work = disc.get("kit")
    if disc.get("library_config"):
        libconfig = Path(disc["library_config"])
    else:
        libconfig, root = kit_config(disc.get("kit"))      # KW-FIX-17: ECO dir -> config_eco.mk on the parent kit's /work
        work = str(root) if root is not None else work
    if libconfig is None or not libconfig.is_file():
        raise ValueError("signoff: exact corner libraries require --kit/config.mk (or an ECO dir's config_eco.mk) or explicit --library-config")
    mounts.append(("work", work or str(libconfig.parent)))
    mounts.append(("work/config.mk", str(libconfig)))
    pre = container_path_preflight(libconfig, work, corner)
    if pre:
        raise ValueError("signoff: container preflight FAILED (" + corner + "): " + "; ".join(pre[:12]) + (f"; +{len(pre) - 12} more" if len(pre) > 12 else ""))
    core_overlay = copy_core_tap_overlay(Path(disc["sdc"]), od / "sdcdir")
    ptf = pair_target_file(disc, corner)
    if ptf is not None:
        shutil.copyfile(ptf, od / "sdcdir" / "pair_targets.txt")
    ml_ctr = []
    lctx = json.loads(Path(disc["sdc_lint_ctx"]).read_text()) if disc.get("sdc_lint_ctx") else {}
    ftd = json.loads(Path(disc["ft_ports"]).read_text()) if disc.get("ft_ports") else None
    (od / "session.tcl").write_text(session_tcl(corner, ml_ctr, disc["spef"], odb=Path(disc["odb"]).name, ff_vclk=ff_vclk,
                                                ft_decl=ftd,
                                                ff_bound_ps=disc.get("ff_bound_ps"),
                                                hold_in_min=lctx.get("hold_in_min_ps"),
                                                hold_out_min=lctx.get("hold_out_min_ps"),
                                                hold_in_min_ports=lctx.get("hold_in_min_ports_ps"), core_taps_ff=core_overlay,
                                                hold_out_min_ports=lctx.get("hold_out_min_ports_ps"),
                                                tap_window=lctx.get("tap_window_ps"),
                                                hold_out_applied=lctx.get("hold_out_min_applied_ps"),
                                                droop=droop if corner == "tt" else None,
                                                pair_targets=ptf is not None,
                                                fwd_ring=fwd_ring_inputs(Path(disc["sdc"]).read_text()),
                                                fwd_ring_min=fwd_ring_min(Path(disc["sdc"]).read_text()),
                                                native_pad_inputs=native_pad_inputs(Path(disc["sdc"]).read_text()),
                                                margin_policy=margin_policy,
                                                retain_child_clock_witness=retain_child_clock_witness,
                                                parent_boundary_instances=parent_boundary_instances,
                                                parent_boundary_std_limit=parent_boundary_std_limit,
                                                static_straps=declared_static_straps(disc.get("kit"), Path(disc["sdc"]).read_text()),
                                                tt_vclk=disc.get("tt_vclk", "sdc"),
                                                hard_ins=hard_core_insertion(mlibs), allow_empty=disc.get("allow_empty")))
    if not dry:                                      # a dry run only prints the command: no database is read, no rules chosen
        (od / "session.tcl").write_text(stack14_session((od / "session.tcl").read_text(), disc.get("kit"), od,
                                                        db_routing_layers(disc["base"], Path(disc["odb"]).name, od, image, docker)))
    if corner == "tt":
        export_related_pairs_tcl(od)
    ncd = nomcap_dir()
    if ncd is not None:                                  # NOMCAP-1118 r708: nominal clock-pin load (ot_lib_nomcap)
        mounts.append(("nomcap", str(ncd)))
    vol = " ".join(f"-v {shlex.quote(h)}:/{c}" + ("" if c == "out" or c == "sdc" else ":ro") for c, h in mounts)
    vol += " -e OT_NOMCAP_DIR=/nomcap" if ncd is not None else " -e OT_NOMCAP=0"
    stage = " --label org.opentallas.stage=routed-final-signoff" if final_routed_inputs(disc) else ""
    cmd = (f"{docker} run --rm --name so_{os.getpid()}_{corner}_{abs(hash(disc['base'])) % 100000}{stage} {vol} {image} "
           f"{OPENROAD} -no_init -exit /out/session.tcl")
    (od / "cmd.sh").write_text(cmd + "\n")
    if dry:
        return dict(corner=corner, cmd=cmd, macro_libs=mlibs, macro_missing=mmiss)
    if corner == "ff":
        (od / "ep_ff_reg.tsv").unlink(missing_ok=True)
    with open(od / "sta.log", "w") as lf:
        rc = subprocess.call(cmd, shell=True, stdout=lf, stderr=subprocess.STDOUT)
    text = (od / "sta.log").read_text(errors="replace")
    res = corner_result(parse_session(text), signed_hard_instances(disc.get("kit")), fresh=True)
    res["hook_blockage_probe"] = True       # COORD 12-24: this session script asked for the hook-blockage count; a corner record without the marker is an older one and stays valid
    res.update(corner=corner, rc=rc, macro_libs=mlibs, macro_libs_sha256=macro_libs_sha(mlibs), macro_missing=mmiss, clock_pin_cap=nomcap_label(od / "libraries.json"),
               errors=re.findall(r"\[ERROR[^\n]*", text)[:5])
    if ftd:
        res["ft_arcs"] = ft_parse(text)
    res["clock_endpoint_coverage"] = consumed_clock_model_coverage(od / "libraries.json", disc,
        res.get("clock_endpoint_masters"), res.get("clock_endpoint_mapping_errors"))
    (od / "corner.json").write_text(json.dumps(res, indent=1) + "\n")
    return res


# ---- child binding (QC-PARENT-ECO 12-05, FABLE-REVIEW-R3 Q4) ---------------------------------------------------------
# Parent slw_su_l0__cl1a1c1f8f was hold-padded against the 11-04 lane cores and fails FF hold by 50-92 ps on 338-744
# register-start endpoints with the counted 11-24 lane cores; nothing in the parent record named the children it was
# timed with, so the counter could not see the stale pairing (nor a held child, ECO-SHORT 12-05).  Every record now
# lists, per macro master, the sha256 of the Liberty it consumed in each corner and of its LEF, and -- where one of
# the sources below proves it -- the child's routed ODB sha256 and sign-off record sha256.  Information only: never
# a reason, never raises.  Sources of the child identity, first hit wins, each accepted only when it names the very
# Liberty this sign-off consumed:
#   1. <libdir>/child_binding.json   {"schema": "opentallas.child_binding.v1", "children": {master: {odb_sha256,
#      record_sha256, libs: {tt: sha256, ff: sha256}}}}   written by whoever stages the macro views (kit bind, ECO);
#   2. the signed view provenance next to the Liberty (export_view.py): files_sha256 names the Liberty, the record is
#      export.signoff_sha256 and the ODB is hashed from export.odb when that file is still there and unchanged since;
#   3. $OT_CHILD_INDEX = an export lib index (tools/fleet/child_binding_census.py index): {"libs": {lib sha256:
#      {record, odb_sha256, element}}}.
CHILD_INDEX_ENV = "OT_CHILD_INDEX"
CHILD_LIB_RE = re.compile(r"^(.*)_(ss|tt|ff|typ|tc|bc|wc)\.lib(?:\.gz)?$", re.I)


def _child_identity(master, libdir, digests, index):
    """(dict(odb_sha256, record_sha256, source), None) or (None, why not) for one macro master"""
    why = []
    try:
        doc = json.loads((libdir / "child_binding.json").read_text())
        row = (doc.get("children") or {}).get(master)
        if row:
            named = {c: v for c, v in (row.get("libs") or {}).items() if c in digests}
            if named and all(digests[c] == v for c, v in named.items()) and row.get("odb_sha256"):
                return dict(odb_sha256=row["odb_sha256"], record_sha256=row.get("record_sha256"),
                            source=f"child_binding.json ({','.join(sorted(named))} lib sha256 equal)"), None
            why.append("child_binding.json names another Liberty or no ODB")
    except (OSError, ValueError, AttributeError):
        pass
    for corner, digest in sorted(digests.items()):
        try:
            name = next(f for f in sorted(os.listdir(libdir)) if CHILD_LIB_RE.match(f) and _sha_file(libdir / f) == digest)
            pf, prov = _child_view_provenance(libdir / name, master)
        except (OSError, ValueError, StopIteration):
            continue
        ex = prov.get("export") or {}
        files = ex.get("files_sha256") or prov.get("files_sha256") or {}
        if digest not in [v for k, v in files.items() if Path(k).name == name]:
            why.append(f"{pf.name} names another {name}")
            continue
        odb, sha = ex.get("odb"), None
        if odb and Path(odb).is_file() and ex.get("odb_not_newer_than_signoff") is not False:
            so = ex.get("signoff")
            if not so or not Path(so).is_file() or os.path.getmtime(odb) <= os.path.getmtime(so) + 60:
                sha = _sha_file(odb)
        if sha or ex.get("signoff_sha256"):
            return dict(odb_sha256=sha, record_sha256=ex.get("signoff_sha256"),
                        source=f"view provenance {pf} ({corner} lib sha256 equal)"), None
    for corner, digest in sorted(digests.items()):
        row = ((index or {}).get("libs") or {}).get(digest)
        if row and row.get("odb_sha256"):
            return dict(odb_sha256=row["odb_sha256"], record_sha256=row.get("record"),
                        source=f"{CHILD_INDEX_ENV} ({corner} lib sha256)"), None
    return None, "; ".join(why) or "no child_binding.json, signed view provenance or index entry names the consumed Liberty"


def child_bindings(corners, index=None):
    """the children block of a sign-off record: [{master, libs, lef_sha256, odb_sha256, record_sha256, source | miss}]
    from the macro Liberty files the finished corners consumed (corners.<c>.macro_libs)."""
    out = dict(schema="opentallas.signoff_children.v1", masters=[], bound=0, unbound=0,
               rule="QC-PARENT-ECO 12-05 (FABLE-REVIEW-R3 Q4): a parent record names the child views it was timed with; "
                    "information only")
    try:
        if index is None and os.environ.get(CHILD_INDEX_ENV):
            index = json.loads(Path(os.environ[CHILD_INDEX_ENV]).read_text())
    except (OSError, ValueError):
        index = None
    seen = {}
    for corner, cj in sorted((corners or {}).items()):
        for lib in (cj or {}).get("macro_libs") or []:
            m = CHILD_LIB_RE.match(Path(lib).name)
            master = m.group(1) if m else Path(lib).name
            row = seen.setdefault(master, dict(master=master, libs={}, libdir=Path(lib).parent))
            try:
                row["libs"][corner] = _sha_file(lib)
            except OSError as exc:
                row.setdefault("errors", []).append(f"{Path(lib).name}: {exc.__class__.__name__}")
    for master, row in sorted(seen.items()):
        libdir = row.pop("libdir")
        lef = libdir / f"{master}.lef"
        row["lef_sha256"] = _sha_file(lef) if lef.is_file() else None
        child, miss = _child_identity(master, libdir, row["libs"], index) if row["libs"] else (None, "no Liberty hashed")
        row.update(child or dict(odb_sha256=None, record_sha256=None, miss=miss))
        out["bound" if row.get("odb_sha256") else "unbound"] += 1
        out["masters"].append(row)
    return out


# ---- physical PG connectivity (PG-AUDIT 12-03) ----------------------------------------------------------------------
# Pin the reviewed extractor independently of the local kit. Comparing two copies
# of the same old kit would otherwise bless the pre-RECT extractor (#448).
PG_CONNECTIVITY_TCL_SHA256 = "d64fbccd155ebeee97311e97edaf44377a02076106aba2b0df6fbf0359aa39e7"


def run_pg_connectivity(disc, out, image=IMAGE, docker=DOCKER_DEFAULT):
    """the PG connectivity result of the final routed database (pg_connectivity.py); never raises (a crash is NOT RUN,
    which is report-only)"""
    try:
        import pg_connectivity as PGC
        stage = " --label org.opentallas.stage=routed-final-signoff" if final_routed_inputs(disc) else ""
        result = PGC.run(disc.get("odb"), out, image, OPENROAD, docker=docker, stage_label=stage,
                         tag=str(abs(hash(disc.get("base"))) % 100000), kit=disc.get("kit"))
        if result.get("tcl_sha256") != PG_CONNECTIVITY_TCL_SHA256:
            # A failed obligation-only result can be promoted during re-evaluation,
            # or answer an open-pin census even without that promotion. Preserve
            # measured defects, but do not accept either use of a stale extractor.
            stale = dict(result, stale_extractor=True, die_obligation_only=False)
            stale.pop("finding_verdict", None)
            blocking = stale.get("blocking") and stale.get("blocking_defects")
            stale["verdict"] = "FAIL" if blocking or result.get("verdict") == "FAIL" else "NOT RUN"
            stale["reason"] = "ERROR: missing or stale PG extractor, refresh the PG bundle."
            if result.get("reason"):
                stale["reason"] += " " + str(result["reason"])
            return stale
        try:                  # DIE-PG-FLOW 12-22: a result with ONLY die obligations gets its die evidence + receipts from the flow (no hand step); anything else is returned as is
            import die_pg_flow as DPF
            with rt_tree_env(rt_tree_of(__file__)):      # the supply_join receipts of the rt tree this tool runs from (pinned sha dir), unless the caller named one
                result = DPF.ensure_die_pg(result, disc.get("kit"), disc.get("odb"), image, docker)
        except ImportError:   # an older staged bundle without the module: the result stays as it was (NOT-ROUTED while the obligations are unproven)
            pass
        return result
    except Exception as exc:  # noqa: BLE001
        return dict(verdict="NOT RUN", reason=f"ERROR: {type(exc).__name__}: {str(exc)[:200]}", odb=disc.get("odb"))


def pg_connectivity_check(rec):
    """-> checks.pg_connectivity of a record (verdict PASS | REPORT | FAIL; FAIL only for the blocking defect), None
    for a record from before the gate"""
    res = rec.get("pg_connectivity")
    if res is None:
        res = (rec.get("checks") or {}).get("pg_connectivity")
    if res is None and (rec.get("policy") or {}).get("pg_connectivity") != "required":
        return None
    try:
        import pg_connectivity as PGC
        if isinstance(res, dict) and "finding_verdict" in res:
            res = dict(res, verdict=res["finding_verdict"])
        if isinstance(res, dict) and res.get("verdict") in PGC.VERDICTS:
            res = PGC.apply_obligation(res, (rec.get("inputs") or {}).get("kit"))
            res.pop("finding_verdict", None)
        return PGC.check_of(res)
    except Exception as exc:  # noqa: BLE001 - report-only unless the defect was measured
        keep = res if isinstance(res, dict) else {}
        blocking = bool(keep.get("blocking") and keep.get("blocking_defects"))
        return dict(keep, verdict="FAIL" if blocking else "REPORT", finding_verdict=keep.get("verdict") or "NOT RUN",
                    blocking=blocking, reason=keep.get("reason") or f"ERROR: {type(exc).__name__}: {str(exc)[:200]}")


def pg_census_answered(pg, c):
    """GATE2 (COORD 12-03): checks.pg (corner-session census of the database as written) FAILs on supply ITerms that
    are only logically unconnected.  It is answered when pg_connectivity, on the same database, bound exactly those
    terms in memory, left none open and PSM verified the connected state (terminal-carrying islands apart).  -> bool"""
    return bool(pg and c and pg.get("verdict") == "FAIL" and not c.get("blocking")
                and (c.get("finding_verdict") in ("PASS", "PASS-WITH-DIE-OBLIGATION") or c.get("die_obligation_only"))
                and c.get("open_after") == 0 and c.get("supply_iterms_connected_by_signoff")
                and c.get("supply_iterms_connected_by_signoff") == pg.get("open_terms"))


def hook_blockage_guard(rec):
    """a placement blockage of the rowless_block hook left in the signed database blocks under every profile (COORD 12-24; applied like pg_connectivity_guard)"""
    c = (rec.get("checks") or {}).get("hook_blockages")
    if not c or c.get("verdict") != "FAIL":
        return rec
    why = "hook_blockages: FAIL " + "; ".join(c.get("problems") or ["hook blockage left"])
    rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("hook_blockages:")] + [why[:420]]
    rec["verdict"] = "NOT SIGNED"
    rec.pop("verdict_text", None)
    for k in ("local_verdict", "release_qualified"):
        if k in rec:
            rec[k] = "NOT SIGNED" if k == "local_verdict" else False
    return rec


def pg_connectivity_guard(rec):
    """the one blocking result (a measured unpowered macro supply pin) blocks under every profile (applied after the
    profile hook, like merged_gds_guard); nothing else in checks.pg_connectivity touches the verdict"""
    c = (rec.get("checks") or {}).get("pg_connectivity")
    if not c or c.get("verdict") != "FAIL" or not c.get("blocking"):
        return rec
    why = f"pg_connectivity: FAIL {c.get('reason') or 'unpowered macro supply pin'}"[:420]
    rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("pg_connectivity:")] + [why]
    rec["verdict"] = "NOT SIGNED"
    for k in ("local_verdict", "release_qualified"):
        if k in rec:
            rec[k] = "NOT SIGNED" if k == "local_verdict" else False
    return rec


# ---- all-layer short scan (LIB-INTEG 12-05, ECO-SHORT / REVIEW-R3 Q1) ------------------------------------------------
M9_OBS_RE = re.compile(r"findLayer M9\]\s*\n((?:(?!set lay ).*\n)*)")
M9_MIN_BAND_RECTS = 8        # without a grant header: at least the die PG bands (gen_phys PART_PG_BANDS path)
M9_GRANT_RE = re.compile(r"# M9 GRANT (\S+) .*?routes M9 only on its (\d+) of\s+(\d+) tracks; die tracks \(PG (\d+), die reserve (\d+), die route\s+(\d+)\)", re.S)


TAP_PORT_CLOCK_RE = re.compile(r"^(clk|ck)(_[tc]\d+)?(\[\d+\])?$")                       # = odb_short_scan.CLOCK_TAP_RE
TAP_PORT_RESET_RE = re.compile(r"(^|_)(a?rst|reset)(_?n)?(_|\[|$)|^rst_o", re.I)          # = odb_short_scan.RESET_TAP_RE
TAP_SAME_UM = 0.05           # DIAGNOSTIC ONLY (listed_distinct / listed_not_port, never in a verdict): a plan tap and its track-snapped copy
#                              differ by ~0.02 um (col_h9_r0_p5: y 154.44 / 154.46); the pad rule itself stays stack13.PAD_SAME_UM


def _head_start_enabled(cfg):
    return "override export OT_HEAD_START_PADS = 1" in cfg.splitlines()


def tap_ports(kit, cfg=None, taps=()):
    """TAP-PORTS (EXPORT-NOW 12-16, col_h9_r0_p5__pv5c8f2166): the unit's OWN clock / reset tap ports, by name, from the kit's
    plan_pins.json: every pin (not strap_*) whose name matches the database pad rule's clock / reset patterns.  Which of them gets a
    pad is decided on the routed database (odb_short_scan.die_pads_of: an M7 box more than 1 um inside the die), never from plan
    positions (a slice may move a pin).  m7: the ports the plan puts on M7 (stack13.clock_pin_points: a die tap is an M7 pin); the
    database must show each of them with an M7 box, padded or in the 1 um edge band.  The kit tap list (stack13_kit.json taps) is not this: it lists a plan tap and its
    track-snapped copy twice and carries die-edge plan taps that are no port of the unit; it is summarised for diagnosis only.
    -> dict(names, m7, listed, listed_distinct, listed_not_port); names / m7 None when plan_pins.json cannot be read"""
    taps = [t for t in (taps or ()) if t is not None]
    distinct = []
    for t in taps:
        p = (float(t[0]), float(t[1]))
        if not any(abs(p[0] - q[0]) <= TAP_SAME_UM and abs(p[1] - q[1]) <= TAP_SAME_UM for q in distinct):
            distinct.append(p)
    out = dict(names=None, m7=None, listed=len(taps), listed_distinct=len(distinct), listed_not_port=None)
    try:
        d = json.loads((Path(kit) / "plan_pins.json").read_text())
        pins = d.get("pins", []) if isinstance(d, dict) else d
        rows = [p for p in pins if isinstance(p, dict)]
    except (OSError, ValueError, TypeError, AttributeError):
        return out
    names, m7, sites = set(), set(), []
    head_start = cfg and _head_start_enabled(cfg)
    for p in rows:
        name = str(p.get("name", ""))
        start = head_start and re.fullmatch(r"start_(?:i|o_[0-9]+)", name)
        if name.startswith("strap_") or not (TAP_PORT_CLOCK_RE.search(name) or TAP_PORT_RESET_RE.search(name) or start):
            continue
        names.add(name)
        if p.get("layer") == "M7":
            m7.add(name)
        try:
            sites.append((float(p["x"]), float(p["y"])))
        except (KeyError, TypeError, ValueError):
            pass                                              # a record without coordinates still names its port
    near = lambda p: any(abs(p[0] - q[0]) <= TAP_SAME_UM and abs(p[1] - q[1]) <= TAP_SAME_UM for q in sites)
    return dict(out, names=sorted(names), m7=sorted(m7), listed_not_port=sum(not near(p) for p in distinct))


def tap_port_verdict(ports, dp):
    """None when the routed database holds exactly the unit's tap ports, else why not.  ports: tap_ports(); dp: the scan's die_pads
    with tap_terms (padded port names), tap_unpadded_terms (matching ports the pad rule gives no pad) and tap_edge_terms (those of
    them with an M7 box, which then lies in the 1 um edge band).  Every tap port of plan_pins.json must be in the database; one the
    plan puts on M7 must be padded or have its M7 box in the edge band (a port that lost its M7 pin, or has none, FAILs); a port the
    plan puts on another layer may go unpadded; no padded pin may be outside the unit's ports.  A scan without port names (from before TAP-PORTS) is not judged: a count cannot tell a missing pad from a port
    with two boxes, so the record must be scanned again."""
    names = (ports or {}).get("names")
    if names is None:
        return "the unit's tap ports cannot be read (no readable plan_pins.json in the kit)"
    if not all(isinstance(dp.get(k), list) for k in ("tap_terms", "tap_unpadded_terms", "tap_edge_terms")):
        return "the die pad scan has no tap port names (a scan from before TAP-PORTS 12-16): re-sign to scan the database again"
    plan = set(names)
    seen = set(dp["tap_terms"]) | set(dp["tap_unpadded_terms"]) | set(dp["tap_edge_terms"])
    one_bit = {m[1] for t in seen for m in [re.fullmatch(r"(.+)\[0\]", t)] if m and m[1] in plan and not any(re.fullmatch(re.escape(m[1]) + r"\[[0-9]+\]", u) and u != t for u in seen)}

    def norm(ts):
        """a one-bit bus port (`output [0:0] rst_o_0`) is `rst_o_0[0]` in the database: it is the plan's `rst_o_0`.  Only when the plan names the base and the database holds no other bit of it"""
        return {t[:-3] if t[:-3] in one_bit and t.endswith("[0]") else t for t in ts}
    padded = norm(dp["tap_terms"])
    missing, extra = sorted(plan - padded - norm(dp["tap_unpadded_terms"])), sorted(padded - plan)
    no_m7 = sorted((set(ports.get("m7") or ()) & plan) - padded - norm(dp["tap_edge_terms"]) - set(missing))
    if missing or extra or no_m7:
        return ("database tap ports vs the unit's (plan_pins.json): %d port(s) not in the database %s, %d M7 tap port(s) with no M7 pin "
                "in the database %s, %d padded pin(s) not a tap port %s" % (len(missing), missing[:6], len(no_m7), no_m7[:6], len(extra), extra[:6]))
    return None


def stack13_keepout_check(kit, cfg, top, n=13):
    """13-layer rule (OWNER 12-08): die PG / clock / reset are on M12 / M13, so there is NO M9 track reservation or grant.  What a
    block must leave free below them are the die's via-stack sites on its M7 straps and the pads over its clock / reset pins, on
    every layer M8..MAX (stack13.keepout_tcl).  A kit of the superseded 14-layer patch (n=14, die PG on M13 / M14) has the same
    obligation and the same block, so it is judged the same way.  PASS only if the kit's PDN script obstructs them on the block's top layers AND,
    once floorplanned, the PDN log says the script ran (so they are in the database).  A routed kit with no floorplan PDN log (resumed on
    another kit's floorplan) FAILs here with evidence_missing set: only reservation_geometry, from the die pad scan of the routed database,
    can turn that into a PASS.  -> dict(verdict PASS | FAIL, ...)"""
    kit = Path(kit)
    out = dict(max_routing_layer=top, stack=n, rule="stack%d die via-stack keepouts (no M9 track reservation under the added-layer rule)" % n)

    def fail(why):
        return dict(out, verdict="FAIL", reason="stack%d kit routing %s: %s" % (n, top, why))
    try:
        rec = json.loads((kit / ("stack%d_kit.json" % n)).read_text())
        pdn = (kit / "pdn.tcl").read_text(errors="replace")
    except (OSError, ValueError) as exc:
        return fail("unreadable stack%d_kit.json / pdn.tcl (%s)" % (n, exc))
    if not re.search(r"(?m)^override export TECH_LEF = /work/stack%d\.lef\s*$" % n, cfg):
        return fail("config.mk does not load the stack%d technology" % n)
    blk = re.search(r"(?s)# STACK%d BEGIN.*?# STACK%d END" % (n, n), pdn)
    if not blk:
        return fail("pdn.tcl has no STACK%d keepout block" % n)
    need = {"M8", "M9", "M10", "M11"} & {"M%d" % i for i in range(8, int(top[1:]) + 1)}
    calls = re.findall(r"(?m)^\s*s14_obs \$s14_blk \$s14_u \{([^}]*)\}", blk[0])
    if len(calls) < 2 or any(need - set(c.split()) for c in calls):
        return fail("the keepouts do not cover %s at both the PG stack sites and the tap pads" % " ".join(sorted(need)))
    listed = re.search(r"(?m)^foreach p \{(.*)\} \{$", blk[0])
    taps = rec.get("taps") or []
    if not taps and listed and isinstance(rec.get("clock_taps"), int):      # first 14-layer patch: the record has the count only
        taps = [None] * rec["clock_taps"]
    if not taps or not listed or len(re.findall(r"\{[^{}]+\}", listed[1])) != len(taps):
        return fail("clock / reset tap pads missing or not those of stack%d_kit.json (%d)" % (n, len(taps)))
    if _head_start_enabled(cfg) or "head_start_pads_nm" in rec:
        try:
            import stack13
            plan = json.loads((kit / "plan_pins.json").read_text())
            starts = stack13.head_start_boxes_nm(plan["pins"])
            expected = stack13.keepout_tcl(stack13.m7_straps(pdn), list(map(tuple, taps)), top)
            if (not _head_start_enabled(cfg) or n != 13 or plan["die"] != "s81_head"
                    or starts != rec.get("head_start_pads_nm")
                    or not set(stack13.head_start_sites(starts)).issubset(map(tuple, taps))
                    or expected.strip() != blk[0].strip()):
                return fail("incomplete or stale HEAD START keepouts")
            out["head_start_pads_nm"] = starts
        except (ImportError, OSError, KeyError, ValueError, TypeError, AttributeError) as exc:
            return fail("invalid HEAD START geometry (%s)" % exc)
    logs = glob.glob(str(kit / "run/logs/asap7/*/base/2_4_floorplan_pdn.log"))
    out.update(tap_pads=len(taps), layers=sorted(need))
    if not logs:
        out["tap_ports"] = tap_ports(kit, cfg, taps)
        if glob.glob(str(kit / "run/logs/asap7/*/base/[345]_*.log")):
            # LOG-OR-GEOMETRY (EXPORT 12-15, col_h9_r0_p1__pv697f40c9): a kit resumed past floorplan on another kit's floorplan has no
            # 2_4 log of its own.  Still a FAIL here; reservation_geometry may settle it from the routed database (die pad scan), never by default.
            return dict(fail("no floorplan PDN log: nothing shows the keepouts are in the routed database"), evidence_missing="2_4_floorplan_pdn.log")
        return dict(out, verdict="PASS", evidence="kit files (not floorplanned yet)")
    said = [m for f in logs for m in re.findall(r"STACK%d keepout: (\d+) PG stack sites(?: and| on [M0-9 ]+,) (\d+) clock tap pads on ([M0-9 ]+)" % n,
                                               Path(f).read_text(errors="replace"))]
    if not said or int(said[-1][0]) < 1 or int(said[-1][1]) != len(taps) or need - set(said[-1][2].split()):
        return fail("the floorplan PDN log does not show the keepouts were created (%s)" % (said[-1:] or "no keepout line"))
    return dict(out, verdict="PASS", pg_stack_sites=int(said[-1][0]), evidence="2_4_floorplan_pdn.log")


_UNRESOLVED_LAYER = "unresolved"


def _kit_max_routing_layer(cfg):
    """Resolve generated config.mk literals without executing the kit.

    A later override can supersede the original export. Unsupported active
    assignments must not silently leave an earlier ceiling in force.
    """
    layer, overridden, depth = None, False, 0
    for line in re.sub(r"\\\r?\n", " ", cfg).splitlines():
        line = line.partition("#")[0].strip()
        if re.match(r"(?:ifeq|ifneq|ifdef|ifndef)\b", line):
            depth += 1
        elif line == "endif":
            depth = max(0, depth - 1)
        match = re.fullmatch(r"((?:(?:override|export|private)\s+)*)(?:(undefine|define)\s+)?MAX_ROUTING_LAYER\b(.*)", line)
        if not match:
            continue
        modifiers, directive, rhs = match.groups()
        override = "override" in modifiers.split()
        if overridden and not override:
            continue
        rhs = rhs.strip()
        if not directive and (not rhs or (rhs.startswith("?=") and layer is not None)):
            continue
        if depth:
            return _UNRESOLVED_LAYER
        if directive == "undefine":
            layer, overridden = None, False
            continue
        literal = re.fullmatch(r"(?:\?|:{1,3})?=\s*(M[1-9]\d*)", rhs)
        layer = literal[1] if literal and not directive else _UNRESOLVED_LAYER
        overridden = override
    return layer


def m9_reservation_check(kit):
    """M9-RESERVE 12-07 (OWNER "1 yes": a block may use M9 over its own area once the die plan has first reserved the M9 tracks the die's
    power, clock and reset need there; COORD: tonight's M9 arms routed with zero M9 obstructions).  A kit whose config.mk routes up to M9
    must carry the die reservation as M9 obstructions in its pdn.tcl (m8_grant.obstruction_tcl of the type_m9_grant, or the die PG bands):
    -> dict(verdict PASS | FAIL | NA, ...).  File check, no OpenROAD; NA = the kit does not route M9 or has no readable config.mk."""
    try:
        cfg = (Path(kit) / "config.mk").read_text(errors="replace")
    except (OSError, TypeError):
        return dict(verdict="NA", reason="no kit config.mk")
    top = _kit_max_routing_layer(cfg)
    if top == _UNRESOLVED_LAYER:
        return dict(verdict="FAIL", reason="unresolved MAX_ROUTING_LAYER assignment in config.mk")
    if _head_start_enabled(cfg) and (top not in ("M9", "M10", "M11") or not (Path(kit) / "stack13_kit.json").is_file()):
        return dict(verdict="FAIL", reason="HEAD START pads require stack13 and M9 or higher")
    for n in (13, 14):
        if top in ("M8", "M9", "M10", "M11") and (Path(kit) / ("stack%d_kit.json" % n)).is_file():
            return stack13_keepout_check(kit, cfg, top, n)
    if top != "M9":
        return dict(verdict="NA", max_routing_layer=top)
    text = ""
    for f in sorted(Path(kit).glob("pdn*.tcl")) + sorted(Path(kit).glob("post_pdn*.tcl")):
        try:
            text += f.read_text(errors="replace") + "\n"
        except OSError:
            pass
    n = sum(blk.count("odb::dbObstruction_create") for blk in M9_OBS_RE.findall(text))
    g = M9_GRANT_RE.search(text)
    out = dict(max_routing_layer="M9", m9_obstructions=n)
    if g:
        out["grant"] = dict(sha=g[1], type_tracks=int(g[2]), n_tracks=int(g[3]), pg_tracks=int(g[4]), die_reserve_tracks=int(g[5]),
                            die_route_tracks=int(g[6]))
    if n == 0:
        return dict(out, verdict="FAIL", reason="the kit routes M9 but obstructs no M9 track: the die reservation (PG, clock, reset M9 "
                    "tracks; die.layer_budget.type_m9_grant) is missing, so the route may sit on the die's own M9")
    if not (g and int(g[4]) > 0) and n < M9_MIN_BAND_RECTS:
        # PV y3m9k / y4m9k 12-06: one hand-written M9 strap rect, no grant: the die PG alone takes 10138 of 13500 M9 tracks there
        return dict(out, verdict="FAIL", reason=f"the kit routes M9 with {n} M9 obstruction(s) and no M9 GRANT of the die plan: not the die "
                    "reservation (PG, clock, reset M9 tracks; die.layer_budget.type_m9_grant)")
    return dict(out, verdict="PASS")


def grt_max_layer(kit):
    """highest "GRT-0021 Max routing layer" of the kit's global-route logs (the last statement of each log) -> int, 0 = none"""
    best = 0
    for f in glob.glob(str(Path(kit or "/nonexistent") / "run/logs/asap7/*/base/5_1_grt.log")):
        try:
            v = re.findall(r"GRT-0021\] Max routing layer: M(\d+)", Path(f).read_text(errors="replace"))
        except OSError:
            continue
        best = max(best, int(v[-1]) if v else 0)
    return best


GRT_TOTAL = re.compile(r"^Total\s+(\d+)\s+(\d+)\s+([\d.]+)%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)\s*$")
GRT_FINAL_REPORT = "[INFO GRT-0096] Final congestion report:"


def grt_final_overflow(kit):
    """COUNT-AUDIT R100 (the "GRT total <= 999" count gate of m11_exception.check_grt_gate reached only M10-M11 EXCEPTION rows, and a 124 nm M11 unit needs none since #635): the Total overflow of
    the LAST `[INFO GRT-0096] Final congestion report` of the NEWEST 5_1_grt[.tmp].log of the kit -> int, or None when there is no log / no report / no Total row (unread, never zero)"""
    logs = [f for pat in ("5_1_grt.log", "5_1_grt.tmp.log") for f in glob.glob(str(Path(kit or "/nonexistent") / "run/logs/asap7/*/base" / pat))]
    if not logs:
        return None
    newest = max(logs, key=lambda f: (os.path.getmtime(f), f.endswith(".tmp.log")))
    try:
        lines = Path(newest).read_text(errors="replace").split("\n")
    except OSError:
        return None
    last = max((i for i, ln in enumerate(lines) if ln.startswith(GRT_FINAL_REPORT)), default=None)
    if last is None:
        return None
    for ln in lines[last + 1:last + 41]:
        m = GRT_TOTAL.match(ln.strip())
        if m:
            return int(m.group(6))
    return None


def max_layer_used(scan):
    """R23 L2: the highest metal a routed signal / clock wire of the database is on, from the scan's wire census (never from
    config.mk) -> "Mx" | "NOT MEASURED" """
    used = (scan or {}).get("wire_layers")
    n = [int(k[1:]) for k, v in used.items() if v and re.fullmatch(r"M\d+", k)] if isinstance(used, dict) else []
    return "M%d" % max(n) if n else "NOT MEASURED"


DIE_SPOT_MARK = re.compile(r"keepout: .{0,80}clock tap pads|M9PADS|S13PADS|s13_keepout|S81B_TAPPADS")


def die_spot_reserved(kit):
    """True when a kit script obstructs the die's clock / reset tap pads (stack13.keepout_tcl or the kit-hook pad rules)"""
    try:
        return any(DIE_SPOT_MARK.search(f.read_text(errors="replace")) for f in Path(kit).glob("*.tcl"))
    except (OSError, TypeError):
        return False


def die_pad_rule(kit):
    """for a kit that routes M8 or higher, whose database is read for what is really inside the die's pads (odb_short_scan
    --die-pads): "enforce" (foreign metal in a pad fails) for a kit built under the added-layer rule, and for a
    plain-technology kit that carried the die-spot reservation (COORD 12-08, the owner's rule for new builds); "report" for a
    kit generated without it (counts and a mark, no failure: the existing-block rule is an open owner question); None below M8."""
    try:
        k = Path(kit)
        cfg = (k / "config.mk").read_text(errors="replace")
    except (OSError, TypeError):
        return None
    top = _kit_max_routing_layer(cfg)
    if top == _UNRESOLVED_LAYER:
        return "enforce"
    if not top or int(top[1:]) < 8:
        return None
    return "enforce" if any((k / f).is_file() for f in ("stack13_kit.json", "stack14_kit.json")) or die_spot_reserved(k) else "report"


def reservation_geometry(kit, check, scan, db_sha=None):
    """R25 B6: the M9 / added-layer reservation verdict from the ROUTED DATABASE, not from the kit's text.  check: the file
    check of m9_reservation_check; scan: the record short scan of that database.  An added-layer kit FAILs when the scan has
    no pad map, found no pad, or found foreign metal in one; a stack13 / stack14 kit also FAILs when the database was built
    with another technology (stale stack).  Plain-technology kits: the counts are recorded, the file verdict stays.  The one FAIL this can
    turn into a PASS is a stack13 / stack14 file check that failed only for a missing floorplan PDN log (evidence_missing): see
    LOG-OR-GEOMETRY below; the file FAIL is kept in the result as file_check."""
    if check.get("head_start_pads_nm"):
        dp = scan.get("die_pads") if isinstance(scan, dict) else None
        if (not isinstance(dp, dict) or dp.get("head_start_pads_nm") != check["head_start_pads_nm"]
                or not set(check["head_start_pads_nm"]).issubset(dp.get("tap_terms") or [])
                or not db_sha or scan.get("odb_sha256") != db_sha or scan.get("verdict") != "PASS"):
            return dict(check, verdict="FAIL", reason="missing or mismatched HEAD START routed geometry")
    if check.get("verdict") == "NA" or not isinstance(scan, dict) or scan.get("verdict") not in ("PASS", "FAIL"):
        return check
    # M9-UNUSED (COORD 12-11, QC-KEEPOUT / AUTO-CLOSE2 rip-only ECO of slw_hc1__cl68f9248e__cle683a076: kitless kit, MAX_ROUTING_LAYER M9, no die
    # reservation lines, no net of the database on M9): the plain-M9 file check's FAIL guards "the route may sit on the die's own M9".  It becomes PASS
    # (kit_reservation_missing) only when the record's own short_scan census (wire_layers: signal / clock nets whose wire or via touches a layer, PG
    # special wire excluded) is non-empty, has no M9 entry, and was taken on THIS database (scan odb_sha256 == db_sha).  An M9 net, a missing or empty
    # census, an unknown or different sha, stack13 / stack14 kits and kits that carry the reservation keep their verdict.  OT_M9_UNUSED_PASS=0 = off.
    wl = scan.get("wire_layers")
    if (check.get("verdict") == "FAIL" and check.get("max_routing_layer") == "M9" and "m9_obstructions" in check
            and db_sha and scan.get("odb_sha256") == db_sha
            and isinstance(wl, dict) and any(isinstance(v, int) and v > 0 for v in wl.values()) and not wl.get("M9")
            and os.environ.get("OT_M9_UNUSED_PASS", "1") != "0"):
        return dict(check, verdict="PASS", kit_reservation_missing=True, wire_layers=wl,
                    evidence="no signal / clock net of the routed database touches M9 (short_scan wire_layers, database %s): the die M9 reservation is "
                             "not needed; the kit has none (%s)" % (str(db_sha)[:12], str(check.get("reason"))[:120]))
    mode, dp = die_pad_rule(kit), scan.get("die_pads")
    geom = dict(mode=mode, die_pads={k: v for k, v in dp.items() if k not in ("first", "tap_terms", "tap_unpadded_terms", "tap_edge_terms")} if dp else "NOT CHECKED",
                wire_layers=scan.get("wire_layers"), tech_top=scan.get("tech_top"))
    out = dict(check, geometry=geom)

    def fail(why):
        return dict(out, verdict="FAIL", reason=("routed database: " + why))
    for n in (13, 14):
        if kit and (Path(kit) / ("stack%d_kit.json" % n)).is_file() and scan.get("tech_top") and scan["tech_top"] != n:
            return fail("stale stack: technology tops at M%s, the kit is stack%d" % (scan["tech_top"], n))
    if mode == "enforce":
        if not dp:
            return fail("no pad map in the scan: the die keepouts were not checked")
        if not dp.get("pg_pads") or not dp.get("tap_pads"):
            return fail("no PG strap sites or no tap pins found (%s / %s): nothing to check" % (dp.get("pg_pads"), dp.get("tap_pads")))
        # DIE-PADS-UNCHECKED 12-16 (issue #115): a scan that examined nothing must not read as clean.  checked is False only on records
        # written by odb_short_scan from 12-16 on; older vacuous records are caught by the pad counts above.
        if dp.get("checked") is False:
            return fail("the pad scan examined no pad site: %s" % (dp.get("reason") or "unchecked"))
        # shapes_checked == 0 WITH upper-layer metal in the same record's own per_layer census = the scan looked nowhere.  Two exclusions,
        # both measured: a database with no M8-M11 metal at all legitimately checks 0 shapes (nothing can be inside a pad), and a record
        # from a scanner that predates the field has shapes_checked ABSENT, not 0 -- it probably did look and simply did not count, so
        # absent must not be read as zero (6 such records on the fleet 12-16, e.g. slw_hc1__cl68f9248e__cle683a076; they stay on the pad
        # counts above).  `== 0` rather than `not ...` is what separates "examined nothing" from "did not record how much".
        upper = sum((scan.get("per_layer") or {}).get(l, {}).get("shapes") or 0 for l in ("M8", "M9", "M10", "M11"))
        if dp.get("shapes_checked") == 0 and upper:
            return fail("no upper-layer shape was examined although the database carries %d shape(s) on M8-M11: the pad scan looked nowhere" % upper)
        if dp.get("pg_hits") or dp.get("tap_hits"):
            return fail("foreign signal metal in %d PG site(s) and %d clock / reset pad(s)" % (dp["pg_hits"], dp["tap_hits"]))
    if check.get("verdict") == "FAIL" and check.get("evidence_missing"):
        # LOG-OR-GEOMETRY (EXPORT 12-15): the floorplan log is only the fast path.  Without it the keepout verdict is read from THIS routed
        # database: the die pad scan (PG via-stack sites and clock / reset tap pads found in the database itself, not in the kit's keepout
        # script) PASSed in enforce mode on the database the record signs (sha256), on the kit's stack technology, holds exactly the unit's
        # tap ports by name (tap_port_verdict: plan_pins.json vs the scan's tap_terms / tap_unpadded_terms; NOT the kit tap list, which
        # double-lists snapped taps and carries die-edge non-port taps, TAP-PORTS 12-16), and no foreign signal metal on M8..M11
        # (odb_short_scan.die_pad_hits) in any pad.  The pad positions are the database's own (CONTENT-KEEPOUT 12-08), as for every
        # enforce-mode kit.  Anything less keeps the FAIL: missing evidence is never a pass, and a tap port missing from the database fails.
        why = None
        if mode != "enforce" or not dp:
            why = "no die pad scan of the routed database"
        elif scan.get("verdict") != "PASS":
            why = "the short scan of the routed database did not pass (%s)" % str(scan.get("reason"))[:120]
        elif scan.get("tech_top") != check.get("stack"):
            why = "the scan does not show the stack%s technology (tech_top %s)" % (check.get("stack"), scan.get("tech_top"))
        elif not db_sha or scan.get("odb_sha256") != db_sha:
            why = "the die pad scan is not of the signed database (scan %s, record %s)" % (str(scan.get("odb_sha256"))[:12], str(db_sha)[:12])
        else:
            why = tap_port_verdict(check.get("tap_ports"), dp)
        if why:
            return dict(out, reason="%s; %s" % (check.get("reason"), why))
        return dict({k: v for k, v in out.items() if k != "reason"}, verdict="PASS",
                    file_check=dict(verdict="FAIL", reason=check.get("reason")), evidence="routed database geometry (die pad scan of %s: %d PG stack sites and the tap pads "
                    "of %d tap ports (%d pad boxes) on M8..M11 free of foreign signal metal; every tap port of plan_pins.json in the database); "
                    "%s absent" % (str(db_sha)[:12], dp["pg_pads"], len(dp["tap_terms"]), dp["tap_pads"], check["evidence_missing"]))
    return out


def run_die_bays(disc, out, image=IMAGE, docker=DOCKER_DEFAULT):
    """R25 B6: a kit that declared die bays (run/results/*/*/*/die_bays.tsv) has them read back from the routed database
    (die_bays.py).  -> None when no bay was declared, else dict(verdict PASS | FAIL | NOT RUN, bays, bays_with_metal)"""
    kit = disc.get("kit")
    tsv = sorted(Path(kit).glob("run/results/*/*/*/die_bays.tsv")) if kit else []
    if not tsv:
        return None
    info = dict(tsv=str(tsv[-1]))
    try:
        db = Path(disc["odb"]).resolve()
        od = Path(out).resolve() / "die_bays"
        od.mkdir(parents=True, exist_ok=True)
        (od / "check.json").unlink(missing_ok=True)
        for f in ("die_bays.py", "die_real_block_check.py"):
            src = next(x for x in (HERE / f, Path(SHORT_SCAN_FALLBACK).parent / f) if x.is_file())    # kit bundle, else the release (rt/current)
            shutil.copyfile(src, od / f)
        shutil.copyfile(tsv[-1], od / "die_bays.tsv")
        spots = Path(kit) / "die_spots.tsv"                   # the die clock spot list the kit was built with: its row count is the expected count
        (od / "die_spots.tsv").unlink(missing_ok=True)
        if spots.is_file():
            shutil.copyfile(spots, od / "die_spots.tsv")
        ref = os.environ.get("OT_BAYS_REF_LIST") or ""
        ref = Path(ref) if ref else Path(kit) / "die_spots_ref.tsv"          # R43-18: the reference list for the row-parity check; absent = no check
        (od / "die_spots_ref.tsv").unlink(missing_ok=True)
        use_ref = spots.is_file() and ref.is_file()
        if use_ref:
            shutil.copyfile(ref, od / "die_spots_ref.tsv")
        cmd = (f"{docker} run --rm --network none -v {shlex.quote(str(db))}:/input.odb:ro -v {shlex.quote(str(od))}:/out "
               + ("-e BAYS_SPOTS_LIST=/out/die_spots.tsv " if spots.is_file() else "") + ("-e BAYS_REF_LIST=/out/die_spots_ref.tsv " if use_ref else "") +
               f"-e BAYS_ODB=/input.odb -e BAYS_TSV=/out/die_bays.tsv -e BAYS_OUT=/out/check.json -e BAYS_TOOLS=/out "
               f"{shlex.quote(image)} {OPENROAD} -no_init -python -exit /out/die_bays.py")
        with open(od / "check.log", "w") as lf:
            subprocess.call(cmd, shell=True, stdout=lf, stderr=subprocess.STDOUT)
        rep = json.loads((od / "check.json").read_text())
        return dict(info, verdict=rep["verdict"], bays=rep["bays"], bays_with_metal=rep["bays_with_metal"], examples=rep["examples"][:3],
                    row_parity_odd=rep.get("row_parity_odd"), spots_expected=rep.get("spots_expected"), spots_inspected=rep.get("spots_inspected"), spots_list_sha=rep.get("spots_list_sha"),
                    spots_status=rep.get("spots_status"), bays_inspected=rep.get("bays_inspected", rep.get("bays")))
    except Exception as exc:  # noqa: BLE001 - no report is not a pass
        return dict(info, verdict="NOT RUN", reason=f"{type(exc).__name__}: {str(exc)[:200]}")


HEAD_POLICY_TOP = 9          # COORD ruling 12-08: HEAD blocks may route signal and clock to M9 on the 13-layer stack (policy, not per-net)


def head_block(kit, cfg=""):
    """a HEAD (S81 head) block: design hd_*, or a kit of the s81_head wave"""
    m = re.search(r"(?m)^(?:export\s+)?DESIGN_NAME\s*[:?]?=\s*(\S+)", cfg or "")
    return bool((m and m.group(1).startswith("hd_")) or "/s81_head/" in str(kit))


def route_layer_check(kit, scan):
    """ROUTE-LAYER 12-07: routed signal / clock wire above the kit's MAX_ROUTING_LAYER is die routing resource the block was not given.
    Allowed above it: the layers of the block's own pins and an explicit `export OT_GRANTED_LAYERS = Mx ...` of the kit (an M8 / M9 grant
    raises MAX_ROUTING_LAYER itself).  scan = the record's short_scan (wire_layers census).  -> dict(verdict PASS | FAIL | NA)."""
    try:
        cfg = (Path(kit) / "config.mk").read_text(errors="replace")
    except (OSError, TypeError):
        return dict(verdict="NA", reason="no kit config.mk")
    top = _kit_max_routing_layer(cfg)
    if top == _UNRESOLVED_LAYER:
        return dict(verdict="FAIL", reason="unresolved MAX_ROUTING_LAYER assignment in config.mk")
    used = (scan or {}).get("wire_layers")
    grt = grt_max_layer(kit)
    if not top or not (isinstance(used, dict) and used or grt):
        return dict(verdict="NA", reason="no MAX_ROUTING_LAYER, or neither a wire-layer census nor a global-route log")
    top = int(top[1:])
    basis = None
    if head_block(kit, cfg) and top < HEAD_POLICY_TOP:
        top, basis = HEAD_POLICY_TOP, "HEAD policy M%d" % HEAD_POLICY_TOP        # policy-driven, scoped to HEAD blocks only
    if not (isinstance(used, dict) and used):          # no census: the router's own statement of the range it used
        out = dict(max_routing_layer="M%d" % top, grt_max_layer="M%d" % grt)
        ov0 = grt_final_overflow(kit)
        if ov0 is not None:
            out["grt_overflow"] = ov0
        if grt > top:
            return dict(out, verdict="FAIL", reason="global route ran to M%d (GRT-0021) above the kit MAX_ROUTING_LAYER M%d" % (grt, top))
        return dict(verdict="NA", reason="no wire-layer census in the short scan")
    granted = {x for line in re.findall(r"(?m)^(?:export\s+)?OT_GRANTED_LAYERS\s*\??=\s*(.*)$", cfg) for x in re.findall(r"M\d+", line)}
    explicit_granted = set(granted)
    granted |= set((scan or {}).get("pin_layers") or [])
    above = {k: n for k, n in used.items() if k[1:].isdigit() and int(k[1:]) > top and k not in granted}
    out = dict(max_routing_layer="M%d" % top, wire_layers=used, allowed_above=sorted(granted), **({"basis": basis} if basis else {}))
    if grt:
        out["grt_max_layer"] = "M%d" % grt
    ov = grt_final_overflow(kit)
    if ov is not None:
        out["grt_overflow"] = ov
    if above:
        return dict(out, verdict="FAIL", above=above, reason="routed above the kit MAX_ROUTING_LAYER M%d: %s" % (
            top, ", ".join("%s on %d net(s)" % kv for kv in sorted(above.items()))))
    # GRANT-UNVERIFIED 12-18: wires on a die-owned layer (M8 and above) that only an explicit OT_GRANTED_LAYERS line of the kit lets through
    gu = sorted(k for k in used if k[1:].isdigit() and int(k[1:]) >= DIE_LAYER_FROM and int(k[1:]) > top and k in explicit_granted
                and k not in set((scan or {}).get("pin_layers") or []))
    return dict(out, verdict="PASS", **({"grant_used": gu} if gu else {}))


DIE_LAYER_FROM = 8      # the die owns M8 / M9 (METHODOLOGY 12.1): a grant on these needs the die reservation as evidence


def route_layer_guard(rec):
    """an export routed above its kit's layer ceiling is never signed off or exported, under every profile (like m9_reservation_guard);
    records without a census (older scans) are unchanged"""
    rec["max_layer_used"] = max_layer_used(rec.get("short_scan"))
    c = route_layer_check((rec.get("inputs") or {}).get("kit"), rec.get("short_scan"))
    if c["verdict"] == "NA":
        return rec
    rec.setdefault("checks", {})["route_layer"] = c
    if c["verdict"] == "PASS" and c.get("grant_used"):
        res = (rec.get("checks") or {}).get("m9_reservation")
        if not (isinstance(res, dict) and res.get("verdict") == "PASS"):          # no die reservation evidence: the grant passes without being looked at
            c["verdict"] = "FAIL"
            evidence = (res.get("verdict") if isinstance(res, dict) else
                        "missing result, check the kit stack declaration and reservation evidence for this database")
            c["reason"] = ("GRANT-UNVERIFIED: OT_GRANTED_LAYERS lets %s wires through but the die M9 reservation check has no PASS (m9_reservation: %s)"
                           % (", ".join(c["grant_used"]), evidence))
            why = f"route_layer: FAIL {c['reason']}"[:420]
            rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("route_layer:")] + [why]
            rec["verdict"] = "NOT SIGNED"
            for k in ("local_verdict", "release_qualified"):
                if k in rec:
                    rec[k] = False if k == "release_qualified" else "NOT SIGNED"
            return rec
    if c["verdict"] == "FAIL":
        why = f"route_layer: FAIL {c['reason']}"[:420]
        rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("route_layer:")] + [why]
        rec["verdict"] = "NOT SIGNED"
        for k in ("local_verdict", "release_qualified"):
            if k in rec:
                rec[k] = False if k == "release_qualified" else "NOT SIGNED"
    return rec


def m9_reservation_guard(rec):
    """an M9 route without the die reservation is never signed off or exported, under every profile (applied like pg_connectivity_guard);
    records of kits that do not route M9 are unchanged"""
    kit = (rec.get("inputs") or {}).get("kit")
    c = reservation_geometry(kit, m9_reservation_check(kit), rec.get("short_scan") or (rec.get("checks") or {}).get("short_scan_raw"),
                             (rec.get("inputs") or {}).get("odb_sha256"))
    if c["verdict"] == "NA":
        return rec
    rec.setdefault("checks", {})["m9_reservation"] = c
    if c["verdict"] == "FAIL":
        why = f"m9_reservation: FAIL {c['reason']}"[:420]
        rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("m9_reservation:")] + [why]
        rec["verdict"] = "NOT SIGNED"
        for k in ("local_verdict", "release_qualified"):
            if k in rec:
                rec[k] = "NOT SIGNED" if k == "local_verdict" else False
    return rec


def capc5r_ck_tap_guard(rec):
    """the one-clock capc5r is timed against a die ck tap that block STA cannot see (capc5r_ck_tap.py): without a measured
    record of that tap it is never signed off; other blocks are unchanged"""
    import capc5r_ck_tap as CKT
    inp = rec.get("inputs") or {}
    kit = inp.get("kit")
    cand = [inp.get("sdc")] + ([Path(kit) / "constraint.sdc"] if kit else [])
    texts = [Path(x).read_text(errors="replace") for x in cand if x and Path(x).is_file()]
    if not CKT.applies(inp.get("design"), texts):
        return rec
    c = CKT.check(kit)
    rec.setdefault("checks", {})["capc5r_ck_tap"] = c
    if c["verdict"] == "FAIL":
        why = f"capc5r_ck_tap: FAIL {c['reason']}"[:420]
        rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("capc5r_ck_tap:")] + [why]
        rec["verdict"] = "NOT SIGNED"
        rec.pop("verdict_text", None)
        for k in ("local_verdict", "release_qualified"):
            if k in rec:
                rec[k] = "NOT SIGNED" if k == "local_verdict" else False
    return rec


SHORT_SCAN_TOOL = "odb_short_scan.py"
SHORT_SCAN_SCHEMA = "opentallas.signoff_short_scan.v1"
SHORT_SCAN_SCANNER_VERSION = 3       # = odb_short_scan.SCANNER_VERSION (a test pins the two equal): a stored scan by another scanner is not reused
SHORT_SCAN_FALLBACK = "/srv/opentallas-scratch2/claude/rt/current/tools/die_plan/odb_short_scan.py"


def short_scan_tool(fallback=None):
    """Skip obsolete standalone kit copies. The executed scanner must also stamp its report."""
    override = os.environ.get("OT_SHORT_SCAN_TOOL")
    candidates = [override] if override else [HERE / SHORT_SCAN_TOOL, fallback or SHORT_SCAN_FALLBACK]
    for p in candidates:
        try:
            # Inspect the literal declaration without importing an OpenROAD tool on the host.
            versions = re.findall(r"^SCANNER_VERSION[ \t]*=[ \t]*([0-9]+)[ \t]*(?:#.*)?$", Path(p).read_text(), re.M)
        except (OSError, UnicodeError):
            continue
        if versions == [str(SHORT_SCAN_SCANNER_VERSION)]:
            return Path(p)
    return None


def current_short_scan(result):
    version = result.get("scanner_version")
    return type(version) is int and version == SHORT_SCAN_SCANNER_VERSION


def stack_violation(stats):
    """OWNER 12-08 metal stack (13 layers): no block signal wire on M12 or above, and none on an M10 / M11 whose pitch is not
    124 nm (the superseded 80 nm layers).  -> reason or None"""
    wl = stats.get("wire_layers") or {}
    high = sorted(k for k, n in wl.items() if n and re.fullmatch(r"M1[2-9]", k))
    if high:
        return "stack: block signal wire on %s (no block signal on M12 or above, OWNER 12-08)" % " ".join(high)
    pitch = stats.get("tech_pitch_nm") or {}
    old = sorted(k for k in ("M10", "M11") if wl.get(k) and pitch.get(k) != 124)
    if old:
        return "stack: wire on superseded %s geometry (pitch %s nm, adopted 124)" % (" ".join(old), pitch.get(old[0]))
    return None


def short_scan_result(report, rc, **info):
    """report: the odb_short_scan JSON (None when unreadable).  -> the record entry.  A scan that did not run, did not
    exit 0 or read no signal wire is NOT RUN, never zero shorts."""
    def not_run(why):
        return dict(info, schema=SHORT_SCAN_SCHEMA, verdict="NOT RUN", reason=why, shorts=None)
    if not isinstance(report, dict):
        return not_run(f"ERROR: no readable scan report (rc {rc})")
    if report.get("mode") in ("pins-only", "macro-only"):
        return not_run("ERROR: a partial-mode report is not the record scan")
    stats = report.get("stats") or {}
    n = report.get("shorts")
    if rc != 0 or not isinstance(n, int):
        return not_run(f"ERROR: scan exit {rc}, shorts {n!r}")
    if not report.get("shapes") or not stats.get("wired"):
        return not_run(f"ERROR: nothing routed was read (shapes {report.get('shapes')}, wired nets {stats.get('wired')})")
    sites = report.get("sites") or []
    hit = stats.get("die_pads") or {}
    if info.get("die_pads_mode") == "report" and (hit.get("pg_hits") or hit.get("tap_hits")):
        info["die_pads_mark"] = "DIE-PAD-HITS pg %d tap %d (kit without die-spot reservation: not failed)" % (hit["pg_hits"], hit["tap_hits"])
    land = (stats.get("macro_pin_landing") or {}).get("open_on_suspect")
    dp = stats.get("die_pads")
    # DIE-PADS-UNCHECKED 12-16 (issue #115): a pad record that examined nothing must never set a PASS verdict.  `checked` is False only on
    # records written from 12-16 on; older vacuous ones are caught by the pad counts.  shapes_checked 0 against upper-layer metal in this
    # same report's per_layer census means the scan looked nowhere.
    upper = sum((report.get("per_layer") or {}).get(l, {}).get("shapes") or 0 for l in ("M8", "M9", "M10", "M11"))
    pad_bad = dp is not None and info.get("die_pads_mode") != "report" and (
        ("die_pads: signal metal on M8 / M9 inside %d PG site(s) and %d clock / reset pad(s) of the die" % (dp["pg_hits"], dp["tap_hits"]))
        if dp.get("pg_hits") or dp.get("tap_hits") else
        ("die_pads: the pad scan examined no pad site (%s): not a clean pad result" % (dp.get("reason") or "unchecked"))
        if dp.get("checked") is False else
        ("die_pads: no PG strap sites or no tap pins found in the database: the keepout content could not be judged")
        if not (dp.get("pg_pads") and dp.get("tap_pads")) else
        ("die_pads: no upper-layer shape examined although the database carries %d shape(s) on M8-M11: the scan looked nowhere" % upper)
        if dp.get("shapes_checked") == 0 and upper else None)
    # CFG7-CLOCK-OPEN 12-16 (issue #96): the positive form.  macro_pin_landing is silent once the false rectangle has been
    # deleted from the view, because it needs that rectangle to report anything; this asks whether the wire reached the pin.
    noc = (stats.get("macro_pin_contact") or {}).get("open_no_contact")
    bad = (stack_violation(stats)
           or (land and "macro_pin: %d connection(s) end on abstract metal that is not pin metal (open)" % land)
           or (noc and "macro_pin: %d routed connection(s) have no wire on the pin's own metal (open; abutted pins are report-only and not counted here, see macro_pin_contact.limit)" % noc)
           or pad_bad)
    # This is the fresh-run boundary. Preserve failures and the scanner's real stamp.
    # Re-evaluating historical records goes through short_scan_check instead.
    if not bad and n == 0 and not current_short_scan(report):
        version = report.get("scanner_version")
        return dict(not_run(f"ERROR: short scanner version {version!r}, expected {SHORT_SCAN_SCANNER_VERSION}"),
                    scanner_version=version)
    if bad:
        return dict(info, schema=SHORT_SCAN_SCHEMA, verdict="FAIL", shorts=n, reason=bad, scanner_version=report.get("scanner_version"), wire_layers=stats.get("wire_layers"),
                    shapes=report.get("shapes"), nets_wired=stats.get("wired"), die_pads=stats.get("die_pads"),
                    tech_top=stats.get("tech_top"), macro_pin_landing=stats.get("macro_pin_landing"),
                    macro_pin_contact=stats.get("macro_pin_contact"), spacing_table=stats.get("spacing_table"))
    return dict(info, schema=SHORT_SCAN_SCHEMA, verdict="PASS" if n == 0 else "FAIL", shorts=n, scanner_version=report.get("scanner_version"), block_pin_shapes=stats.get("block_pin_shapes"),
                die_um=stats.get("die_um"),
                short_pairs=report.get("short_pairs"), shapes=report.get("shapes"), nets_wired=stats.get("wired"),
                fixed_wired=stats.get("fixed_wired"), layers=sorted(report.get("per_layer") or {}),
                macro_pin_landing=stats.get("macro_pin_landing"), macro_pin_contact=stats.get("macro_pin_contact"),
                die_pads=stats.get("die_pads"), tech_top=stats.get("tech_top"), spacing_table=stats.get("spacing_table"),
                wire_layers=stats.get("wire_layers"), pin_layers=stats.get("pin_layers"),
                first=[dict(layer=x["layer"], a=x["a"], b=x["b"], bbox_um=x["bbox_um"]) for x in sites[:20]])


def prior_geometry_results(disc):
    """R17 (AUTO-CLOSE2 12-07): short scan / PG connectivity of THIS routed database (odb sha256) already answered by a record of the kit
    (the stage-1 record first): they depend on the database only, so a timing sign-off reuses them instead of running them again.
    -> {"short_scan": result?, "pg_connectivity": result?}; OT_SIGNOFF_REUSE=0 turns it off"""
    out, kit, odb = {}, disc.get("kit"), disc.get("odb")
    if os.environ.get("OT_SIGNOFF_REUSE") == "0" or not kit or not odb or not Path(odb).is_file():
        return out
    recs = sorted(Path(kit).glob("stage1*/signoff.json")) + sorted(Path(kit).glob("signoff*/signoff.json"))
    if not recs:
        return out
    sha = _sha_file(odb)
    reservation = m9_reservation_check(kit)
    names_needed = bool(reservation.get("evidence_missing"))
    for f in reversed(recs):
        try:
            r = json.loads(f.read_text())
        except (OSError, ValueError):
            continue
        if (r.get("inputs") or {}).get("odb_sha256") != sha:
            continue
        ss = (r.get("checks") or {}).get("short_scan") or r.get("short_scan") or {}
        pg = r.get("pg_connectivity") or {}
        # an older PASS never looked where a wire lands on a macro pin (CFG7-CLK 12-08): scan again
        # nor one without the pad map this kit needs (R25 B6)
        pads_ok = die_pad_rule(kit) is None or "own_net_excluded" in (ss.get("die_pads") or {})
        if reservation.get("head_start_pads_nm"):
            pads_ok = pads_ok and (ss.get("die_pads") or {}).get("head_start_pads_nm") == reservation["head_start_pads_nm"]
        # nor one by an older scanner (SCANNER-KEY 12-16): the database sha does not change when the scanner is fixed, so without this
        # number a PASS that read nothing (die_pads unchecked, before #132) was reused for ever
        # nor, for a kit whose keepouts are judged from the database (no floorplan log), one without tap port names (TAP-PORTS 12-16)
        pads_ok = pads_ok and (not names_needed or all(isinstance((ss.get("die_pads") or {}).get(k), list) for k in ("tap_terms", "tap_unpadded_terms", "tap_edge_terms")))
        if "short_scan" not in out and ss.get("verdict") in ("PASS", "FAIL") and ss.get("odb_sha256") == sha and pads_ok and (ss.get("macro_pin_landing") or {}).get("rule") == 2 and (ss.get("macro_pin_contact") or {}).get("rule") == 1 \
                and current_short_scan(ss):
            out["short_scan"] = dict(ss, reused_from=str(f))
        if ("pg_connectivity" not in out and pg.get("verdict") in ("PASS", "FAIL")
                and pg.get("odb_sha256") == sha and pg.get("tcl_sha256") == PG_CONNECTIVITY_TCL_SHA256):
            out["pg_connectivity"] = dict(pg, reused_from=str(f))
    return out


def short_scan_pin_args(disc):
    """-> (extra docker -v mount text, extra scan args, pins_expected label).  The kit pins.json (disc["pins"]) is the expected pin list:
    the scan prints "pins expected N / inspected M" and exits 3 (FAIL COUNT-MISMATCH) when they differ.  No pins.json: "unknown", no gate."""
    p = disc.get("pins")
    if p and Path(p).is_file():
        return f"-v {shlex.quote(str(Path(p).resolve()))}:/pins.json:ro ", " --pins-json /pins.json", "pins.json"
    return "", "", "unknown"


def run_short_scan(disc, out, image=IMAGE, docker=DOCKER_DEFAULT):
    """scan the final routed database in the sign-off image; evidence in <out>/short_scan/; never raises"""
    t0 = time.time()
    info = dict(odb=disc.get("odb"), image=image, scope="net/net (signal and supply), every layer, database geometry",
                die_pads_mode=die_pad_rule(disc.get("kit")))
    try:
        db = Path(disc["odb"]).resolve()
        tool = short_scan_tool()
        if not db.is_file() or tool is None:
            return short_scan_result(None, None, **info) | dict(
                reason=f"ERROR: routed database missing: {db}" if tool else f"ERROR: no {SHORT_SCAN_TOOL} version {SHORT_SCAN_SCANNER_VERSION} in override, bundle or fallback")
        od = Path(out).resolve() / "short_scan"
        od.mkdir(parents=True, exist_ok=True)
        for old in (od / "short_scan.json", od / "scan.log"):
            old.unlink(missing_ok=True)
        shutil.copyfile(tool, od / SHORT_SCAN_TOOL)
        info.update(odb_sha256=_sha_file(db), tool_sha256=_sha_file(od / SHORT_SCAN_TOOL), tool=str(tool), log=str(od / "scan.log"))
        stage = " --label org.opentallas.stage=routed-final-signoff" if final_routed_inputs(disc) else ""
        pmount, pargs, info["pins_expected"] = short_scan_pin_args(disc)
        if disc.get("kit"):
            cfg = Path(disc["kit"]) / "config.mk"
            if cfg.is_file() and _head_start_enabled(cfg.read_text()):
                pmount += "-e OT_SCAN_HEAD_START=1 "
        if info["pins_expected"] == "unknown":
            print("short_scan: pins expected: unknown (no kit pins.json); pin count not gated", flush=True)
        cmd = (f"{docker} run --rm --network none --name so_{os.getpid()}_short_{info['odb_sha256'][:10]}{stage} "
               f"-v {shlex.quote(str(db))}:/input.odb:ro -v {shlex.quote(str(od))}:/out {pmount}"
               f"-e OT_SHORT_SCAN_ARGS={shlex.quote('/input.odb --out /out/short_scan.json --min-wired-frac 0.5 --max-list 200' + pargs + (' --die-pads' if info.get('die_pads_mode') else ''))} "
               f"{shlex.quote(image)} {OPENROAD} -no_init -python -exit /out/{SHORT_SCAN_TOOL}")
        (od / "cmd.sh").write_text(cmd + "\n")
        with open(od / "scan.log", "w") as lf:
            rc = subprocess.call(cmd, shell=True, stdout=lf, stderr=subprocess.STDOUT)
        try:
            rep = json.loads((od / "short_scan.json").read_text())
        except (OSError, ValueError):
            rep = None
        info.update(report_file=str(od / "short_scan.json"), wall_s=round(time.time() - t0, 1))
        return short_scan_result(rep, rc, **info)
    except Exception as exc:  # noqa: BLE001 - fail closed: a crash of the scan is not zero shorts
        return dict(info, schema=SHORT_SCAN_SCHEMA, verdict="NOT RUN", shorts=None, reason=f"ERROR: {type(exc).__name__}: {str(exc)[:200]}")


def short_scan_check(rec):
    """-> checks.short_scan, or None for a record from before the gate (no policy.short_scan and no result)"""
    res = rec.get("short_scan")
    if res is None:
        if (rec.get("policy") or {}).get("short_scan") != "required":
            return None
        return dict(verdict="NOT RUN", shorts=None, reason="no short-scan result in the record")
    keep = {k: res.get(k) for k in ("verdict", "shorts", "short_pairs", "reason", "odb_sha256", "report_file", "scope")}
    keep["verdict"] = res.get("verdict") if res.get("verdict") in ("PASS", "FAIL") else "NOT RUN"
    if keep["verdict"] == "PASS" and res.get("shorts") != 0:
        keep["verdict"] = "FAIL" if isinstance(res.get("shorts"), int) else "NOT RUN"
    keep["first"] = (res.get("first") or [])[:3]
    return {k: v for k, v in keep.items() if v is not None or k == "shorts"}


# ---- unclocked registers / macro clock pins in the database (UNCLOCKED 12-30) ------------------------------------
CLOCK_ODB_TOOLS = ("clock_odb_check.tcl", "clock_input_check.tcl")
CLOCK_ODB_COUNTS = re.compile(r"^OT_CLOCK_INPUT real cells (\d+) registers (\d+) open_inputs (\d+) undriven_inputs (\d+) registers_without_clock (\d+)"
                              r" clock_tied (\d+) macro_inputs_open (\d+) macro_clocks_open (\d+)", re.M)


def clock_odb_result(log, rc):
    """result of a clock_odb_check.tcl log: PASS only with exit 0, a green real run AND a red planted control; FAIL = a measured defect; else NOT RUN"""
    real = re.search(r"^OT_CLOCK_ODB REAL (PASS|FAIL)", log, re.M)
    red = re.search(r"^OT_CLOCK_ODB CONTROL RED\b", log, re.M)
    m = CLOCK_ODB_COUNTS.search(log)
    res = dict(verdict="NOT RUN", control="RED" if red else "NOT RED")
    if m:
        res.update(zip(("cells", "registers", "open_inputs", "undriven_inputs", "registers_without_clock", "clock_tied",
                        "macro_inputs_open", "macro_clocks_open"), map(int, m.groups())))
    bad = m and sum(res[k] for k in ("open_inputs", "undriven_inputs", "registers_without_clock", "macro_clocks_open"))
    if bad:
        res["verdict"] = "FAIL"
    elif rc == 0 and m and real and real[1] == "PASS" and red:
        res["verdict"] = "PASS"
    else:
        res["reason"] = f"check did not finish green with a red control (exit {rc})"
    return res


def run_clock_inputs(disc, out, image=IMAGE, docker=DOCKER_DEFAULT):
    """clock_odb_check.tcl on the routed database in the sign-off image; evidence in <out>/clock_inputs/; never raises"""
    try:
        db = Path(disc["odb"]).resolve()
        od = Path(out).resolve() / "clock_inputs"
        od.mkdir(parents=True, exist_ok=True)
        for name in CLOCK_ODB_TOOLS:
            shutil.copyfile(HERE / name, od / name)
        # the macro Liberty files say which macro pins are clocks
        libs = macro_libs(disc.get("kit"), "tt", config=disc.get("library_config"))[0]
        names = ["/libs/%d_%s" % (n, Path(p).name) for n, p in enumerate(libs)]
        vol = "".join(f"-v {shlex.quote(str(Path(p).resolve()))}:{c}:ro " for p, c in zip(libs, names))
        cmd = (f"{docker} run --rm --network none -v {shlex.quote(str(db))}:/input.odb:ro -v {shlex.quote(str(od))}:/out {vol}"
               f"-e OT_CIC_ODB=/input.odb -e OT_CIC_LIBS={shlex.quote(' '.join(names))} {shlex.quote(image)} {OPENROAD} -no_init -exit /out/{CLOCK_ODB_TOOLS[0]}")
        (od / "cmd.sh").write_text(cmd + "\n")
        with open(od / "check.log", "w") as lf:
            rc = subprocess.call(cmd, shell=True, stdout=lf, stderr=subprocess.STDOUT)
        return dict(clock_odb_result((od / "check.log").read_text(errors="replace"), rc), odb_sha256=_sha_file(db), log=str(od / "check.log"))
    except Exception as exc:  # noqa: BLE001 - fail closed
        return dict(verdict="NOT RUN", reason=f"ERROR: {type(exc).__name__}: {str(exc)[:200]}", odb=disc.get("odb"))


def clock_inputs_guard(rec):
    """a register or macro without a clock blocks under every profile; a record of before the check has no key and is not judged here"""
    c = (rec.get("checks") or {}).get("clock_inputs")
    if not c or c.get("verdict") == "PASS":
        return rec
    why = "clock_inputs: %s (registers_without_clock %s, open_inputs %s, macro_clocks_open %s; %s)" % (
        c.get("verdict"), c.get("registers_without_clock"), c.get("open_inputs"), c.get("macro_clocks_open"), c.get("reason") or c.get("log"))
    rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("clock_inputs:")] + [why[:420]]
    rec["verdict"] = "NOT SIGNED"
    rec.pop("verdict_text", None)
    for k in ("local_verdict", "release_qualified"):
        if k in rec:
            rec[k] = "NOT SIGNED" if k == "local_verdict" else False
    return rec


# ---- record checks -------------------------------------------------------------------------------------------------
INSERTION_BAND_SCHEMA = "opentallas.insertion_band.v1"


def relay_sites_unmatched(kit):
    """SEAT-MISS (COORD 11-21): plan relay_sites keys that matched no register at the seat step of this kit
    (ot_relay_sites_unmatched.txt, written by rs_place_all).  -> {"n", "keys" (first 10)} or None when the kit has no such list.
    Information for the plan owner (the rows seat nothing), never a sign-off reason."""
    try:
        fs = sorted(Path(kit).glob("run/results/*/*/*/ot_relay_sites_unmatched.txt"))
        if not fs:
            return None
        keys = sorted({ln.strip() for ln in fs[-1].read_text(errors="replace").splitlines() if ln.strip()})
    except OSError:
        return None
    return {"n": len(keys), "keys": keys[:10]}


def insertion_band_record(kit):
    """KW-FIX-4/BAND 11-03 (OWNER 19:12, all dies): the in-flow per-corner clock-insertion window is ADVISORY -- a core
    stopped only by it routes on and counts on its own sign-off; the band moves to die STA (the die tap delay absorbs
    it).  This collects what the flow measured so die STA can use it: postcts_gate_<tt|ff>.json (post-GRT pin-register
    CK arrival mean vs the bound per corner, run_kit*.sh) and vclk_measured_band.json (the FF measured-reference band of
    the coupled GRT repair, vclk_measured_hold.tcl).  Information only: never read by evaluate(), never a reason.
    Returns None when the kit carries no in-flow band evidence."""
    kd = Path(kit)
    corners, sources = {}, []
    for c in ("tt", "ff", "ss"):
        f = kd / f"postcts_gate_{c}.json"
        if not f.is_file():
            continue
        sources.append(f.name)
        try:
            d = json.loads(f.read_text())
        except (OSError, ValueError) as exc:
            corners[c] = dict(verdict="UNREADABLE", error=str(exc)[:200])
            continue
        mean, bound, tol = d.get("pinreg_mean_ps"), d.get("bound_ps"), d.get("tol_ps")
        win = [round(bound - tol, 3), round(bound + tol, 3)] if all(
            isinstance(v, (int, float)) for v in (bound, tol)) else None
        corners[c] = dict(mean_ps=mean, min_ps=d.get("pinreg_min_ps"), max_ps=d.get("pinreg_max_ps"),
                          n=d.get("pinreg_n"), bound_ps=bound, tol_ps=tol, window_ps=win, dev_ps=d.get("dev_ps"),
                          in_window=(d.get("dev_ps") is not None and tol is not None and d["dev_ps"] <= tol
                                     and (d.get("pinreg_n") or 0) > 0),
                          gate_verdict=d.get("verdict"), band_verdict=d.get("band_verdict"),
                          band_policy=d.get("band_policy"), parasitics=d.get("parasitics"),
                          setup_wns_est_ps=d.get("setup_wns_est_ps"), hold_wns_est_ps=d.get("hold_wns_est_ps"),
                          **({"setup_below_report_limit_ps": d.get("setup_limit_ps")} if d.get("setup_below_limit") else {}))
    grt_ff = None
    f = kd / "vclk_measured_band.json"
    if f.is_file():
        sources.append(f.name)
        try:
            grt_ff = json.loads(f.read_text())
        except (OSError, ValueError) as exc:
            grt_ff = dict(band_verdict="UNREADABLE", error=str(exc)[:200])
    if not corners and grt_ff is None:
        return None
    misses = []                                  # values below their report limit before the route; the same file the runner and legacy_gate.py write
    f = kd / "postcts_advisory.log"
    if f.is_file():
        sources.append(f.name)
        misses = [ln[:400] for ln in f.read_text(errors="replace").splitlines() if re.search(r"SETUP_REPORT|HOLD_REPORT|ADVISORY G2 (setup_tt|hold_ff)", ln)][:12]
    miss = sorted(c for c, v in corners.items() if not v.get("in_window"))
    if grt_ff is not None and grt_ff.get("band_verdict") not in ("PASS", None):
        miss.append("grt_ff")
    return dict(schema=INSERTION_BAND_SCHEMA, verdict="ADVISORY" if miss else "PASS", outside=miss,
                corners=corners, grt_measured_ff=grt_ff, sources=sources, **({"timing_reports": misses} if misses else {}),
                rule="OWNER 11-03 19:12: in-flow insertion window is advisory (not a stop, not a sign-off reason); "
                     "the band is carried to die STA")


def route_counts(disc):
    """DRC / antenna counts from the ORFS route metrics, else the gate record, else the DRC report."""
    r = dict(drc=None, antenna_nets=None, drc_source=None, antenna_source=None)
    mp = disc["metrics"].get("5_2_route.json")
    if mp:
        m = json.loads(Path(mp).read_text())
        if "detailedroute__route__drc_errors" in m:
            r["drc"], r["drc_source"] = int(m["detailedroute__route__drc_errors"]), "5_2_route.json"
        if "detailedroute__antenna__violating__nets" in m:
            r["antenna_nets"] = int(m["detailedroute__antenna__violating__nets"])
            r["antenna_source"] = "5_2_route.json"
    if r["drc"] is None and disc.get("record"):
        rec = json.loads(Path(disc["record"]).read_text())
        for k in ("drc", "drc_errors", "route_drc"):
            if isinstance(rec.get(k), (int, float)):
                r["drc"], r["drc_source"] = int(rec[k]), f"record:{k}"
        for k in ("antenna", "antenna_nets", "antenna_violating_nets"):
            if isinstance(rec.get(k), (int, float)):
                r["antenna_nets"], r["antenna_source"] = int(rec[k]), f"record:{k}"
    if r["drc"] is None and disc.get("drc_rpt"):
        txt = Path(disc["drc_rpt"]).read_text(errors="replace")
        r["drc"], r["drc_source"] = len(re.findall(r"violation type", txt)), "5_route_drc.rpt"
    return r


def odb_sha_before(disc):
    """sha256 of the routed database the timing sessions are about to read (route binding: it must not change under them)"""
    try:
        return _sha_file(disc["odb"])
    except (OSError, KeyError, TypeError):
        return None


ROUTE_VERIFIED = ("BOUND-IDENTICAL", "BOUND-GEOMETRY", "BOUND-RECEIPT", "RECHECKED")     # route_rule.VERIFIED
ROUTE_WARN = "edited after route, DRC not re-measured"        # route_rule.WARN, here too: route_rule.py may be what is missing


def route_warn(b):
    """the warning of an unbound record: 'edited after route' only when an edit is known, else that the binding was not established"""
    if b.get("edited"):
        return ROUTE_WARN
    return "route binding not established (%s)" % " ".join(str(b.get("why") or b.get("reason")).split())[:200]


def bind_route(disc, route, out, image=IMAGE, docker=DOCKER_DEFAULT, consumed_sha=None):
    """SIGNOFF-INTEG A 12-03: a database edited after detail routing gets its DRC measured again (route_bind.py).  route["drc"]
    changes only when the exact signed database was bound or measured; whatever cannot be established leaves the router's record as
    the verdict's source, and says so.  Nothing here ever blocks a sign-off on a missing record (OWNER 12-03)."""
    try:
        import route_bind as RB
        b = RB.bind(disc["odb"], disc["base"], disc.get("kit"), route.get("drc"), route.get("drc_source"), out, image, docker,
                    consumed_sha=consumed_sha, report_antenna=route.get("antenna_nets"), drc_rpt=disc.get("drc_rpt"))
    except Exception as exc:  # noqa: BLE001 - a missing module or a binding error is not a design result
        b = dict(state="UNBOUND", report_drc=route.get("drc"), drc=None, source=None,
                 reason=f"route DRC record not bound to the final database (binding not evaluated: {type(exc).__name__}: {str(exc)[:200]})")
    else:
        try:
            RB.remember(disc["base"], b, out)
        except Exception:  # noqa: BLE001 - only a later sign-off's shortcut
            pass
    r = dict(route, binding=b)
    if b.get("state") in ROUTE_VERIFIED:    # a router iteration 0 (no checkpoint) and the unedited-flow pre-test are report-only
        count = b.get("drc")
        if count is None:                       # no router report to add to: what was measured as added still counts
            count = measured_added(b) or None
        if count is not None:
            r["drc"], r["drc_source"] = count, b.get("source")
    return r


def measured_added(b):
    """router markers added after route plus nets opened, measured on the signed database against its router checkpoint"""
    if b.get("state") != "RECHECKED":
        return 0
    return int(b.get("added") or 0) + int(((b.get("digest") or {}).get("opens") or {}).get("open") or 0)


def drc_check(route):
    """checks.drc from rec["route"].  Records written before the binding existed (no "binding" key) evaluate as before."""
    count = route.get("drc")
    kw = dict(count=count, source=route.get("drc_source"))
    b = route.get("binding")
    if b is not None:
        state = b.get("state")
        kw.update(binding=f"{state} added={b.get('added')}" if state == "RECHECKED" else state, odb_sha256=b.get("odb_sha256"),
                  seed=b.get("seed"), digest={k: (b.get("digest") or {}).get(k) for k in
                                              ("seed_digest", "final_digest", "equal", "added_fillers")} if b.get("digest") else None,
                  report_count=b.get("report_drc"), added=b.get("added"))
        if (b.get("digest") or {}).get("untapered"):
            kw["untapered"] = b["digest"]["untapered"]
        opens = (b.get("digest") or {}).get("opens")
        if opens:
            kw["open_nets"] = opens.get("open")
        if b.get("iter0"):
            kw["iter0"] = {k: b["iter0"].get(k) for k in ("image", "top_layer", "markers_total", "markers_exempt", "exempt_nets",
                                                          "reused_from", "bad", "open_nets")}
        if b.get("antenna_source"):
            kw["antenna_measured"] = b.get("antenna")           # information: the antenna check keeps the router's record
        if (b.get("markers") or {}).get("exempt"):
            kw["added_exempt"] = b["markers"]["exempt"]
        if b.get("receipt_markers"):                 # TOOLING-F: the check-only receipt's split; `count` stays the receipt's drc
            kw["check_total"], kw["check_exempt"] = b["receipt_markers"].get("total"), b["receipt_markers"].get("exempt")
        if b.get("note"):
            kw["note"] = b["note"]
        if state == "UNBOUND":
            kw["reason"], kw["warn"] = b.get("reason"), route_warn(b)
        elif b.get("markers"):
            kw["added_markers"] = b["markers"].get("file")
    return ("NOT RUN" if count is None else ("PASS" if count == 0 else "FAIL")), kw


PORT_KEYS = ("clock_ports", "inputs", "outputs")


def ports_digest(d):
    """sha256 of the clock / input / output port lists (sorted, de-duplicated): the identity of an interface"""
    return hashlib.sha256(json.dumps({k: sorted(set(d.get(k) or ())) for k in PORT_KEYS}, sort_keys=True).encode()).hexdigest()


def lint_identity(sdc_bytes, ports, ctx_ports=None, ctx_file=None):
    """TOOLFIX 12-24 (COORD / COUNT-AUDIT, HEAD dchn): what the lint block must carry so a re-lint is not needed to tell WHICH SDC and WHICH ports were judged.
    sdc_sha256 = the SDC bytes linted; ports_sha256 = the ports of the database being signed; lint_ports_sha256 = the ports the lint context held.
    The two shas are of the names as written: they differ for the same interface when the context names a bus by its base or holds only part of the ports, so
    n_foreign_ports (context ports the database lacks, foreign_ports) says whether the context belongs to this database."""
    r = dict(sdc_sha256=hashlib.sha256(sdc_bytes).hexdigest(), ports_sha256=ports_digest(ports))
    if ctx_ports is not None:
        r["lint_ports_sha256"] = ports_digest(ctx_ports)
        r["lint_context"] = str(ctx_file)
        r["n_foreign_ports"] = len(foreign_ports(ctx_ports, ports))
    return r


def foreign_ports(ctx_ports, ports):
    """port names the lint context holds that the database does not have (an SDC context copied from another unit)"""
    # a bus is named by its base in the lint context (fclk_in_x) and bit by bit in the database ports (fclk_in_x[0]): compare bases
    base = lambda n: re.sub(r"(\[[^\]]*\])+$", "", n)
    have = {base(n) for k in PORT_KEYS for n in (ports.get(k) or ())}
    return sorted({n for k in PORT_KEYS for n in (ctx_ports.get(k) or ()) if base(n) not in have})


LINT_ERRORS_FILE = "sdc_lint_errors.json"       # *.json beside the record: auto_export takes it along
LINT_INLINE_BYTES = 1 << 20
LINT_INLINE_KEPT = 40


def store_lint_errors(blk, out):
    """LINT-FULL 12-25 (COUNT: 31 of 32 signed records with lint FAIL held 40 of their errors, the rest was lost): the record keeps EVERY lint error.  A list over
    LINT_INLINE_BYTES goes to <record dir>/sdc_lint_errors.json; the block then names the file, its sha256 and n_errors, and `errors` holds the first entries
    plus one TRUNCATED line, so a reader that judges the list alone (count_signoff.timing_masked) sees an entry it cannot excuse and never a complete-looking list."""
    err = blk.get("errors") or []
    if len(json.dumps(err)) <= LINT_INLINE_BYTES:
        return blk
    data = (json.dumps(err, indent=1) + "\n").encode()
    (Path(out) / LINT_ERRORS_FILE).write_bytes(data)
    sha = hashlib.sha256(data).hexdigest()
    blk.update(errors=err[:LINT_INLINE_KEPT] + [f"TRUNCATED: {LINT_INLINE_KEPT} of {len(err)} errors listed here; all of them in {LINT_ERRORS_FILE} sha256 {sha}"],
               n_errors=len(err), errors_file=LINT_ERRORS_FILE, errors_sha256=sha)
    return blk


def lint_errors_side_file(rec, rec_dir):
    """-> (path or None, reason or None) of the side file a record names; the reason says that it is missing or has another sha256"""
    blk = rec.get("sdc_lint") or {}
    if not blk.get("errors_file"):
        return None, None
    p = Path(rec_dir) / Path(blk["errors_file"]).name
    if not p.is_file():
        return None, f"lint error list {p} is missing"
    if hashlib.sha256(p.read_bytes()).hexdigest() != blk.get("errors_sha256"):
        return None, f"lint error list {p} has another sha256 than the record names"
    return p, None


def run_sdc_lint(disc, ports, margin_policy=None):
    import sdc_lint
    sdc_bytes = Path(disc["sdc"]).read_bytes()
    text = sdc_bytes.decode()
    ident = lint_identity(sdc_bytes, ports or {})
    if not any((ports or {}).get(k) for k in PORT_KEYS):
        return dict(verdict="NOT RUN", mode="no database ports", reason="the database port list is empty: the lint context cannot be compared with the database", errors=[], n_errors=0,
                    tool_error=True, sdc=disc["sdc"], sdc_source=disc["sdc_source"], **ident)
    if disc.get("sdc_lint_ctx"):
        ctx = json.loads(Path(disc["sdc_lint_ctx"]).read_text())
        ident = lint_identity(sdc_bytes, ports, ctx, disc["sdc_lint_ctx"])
        foreign = foreign_ports(ctx, ports)
        if foreign or "donor" in str(ctx.get("insertion_ps_source") or ""):
            # the word "donor" is used only where a foreign file really is the context (dchn 12-24: the label alone had misled COUNT-AUDIT)
            why = (f"donor sdc_lint.json: the lint context names {len(foreign)} port(s) that are not ports of this database ({', '.join(foreign[:8])}{' ...' if len(foreign) > 8 else ''})"
                   if foreign else f"donor sdc_lint.json: insertion_ps_source {ctx.get('insertion_ps_source')}")
            return dict(verdict="FAIL", mode="kit sdc_lint.json (FOREIGN CONTEXT)", errors=[why], n_errors=1, sdc=disc["sdc"], sdc_source=disc["sdc_source"],
                        insertion_ps_source="donor sdc_lint.json", foreign_ports=foreign[:40], **ident)
        mode = "kit sdc_lint.json"
        for k_ in ("seam_hold_source", "hold_out_min_source", "kit_context_source", "fwd_ring_source"):
            if ctx.get(k_):
                mode += f"; {k_}: {ctx[k_]}"
        if ctx.get("kit_context_not_copied"):
            mode += f"; plan-context keys NOT copied (the record's value is used): {', '.join(ctx['kit_context_not_copied'])}"
        if ctx.get("kit_context_absent"):
            mode += f"; NOTE plan-context keys absent, their checks are SKIPPED: {', '.join(ctx['kit_context_absent'])}"
        ips = ctx.get("insertion_ps_source")
        if ips not in (None, "record"):                  # kitless: the TT insertion was read from the SDC itself
            mode += f"; insertion_ps_source {ips}: TT latency check NOT INDEPENDENT (proof = the control on the counted database)"
    else:
        ins = INSERTION_PS
        m = re.search(r"set_clock_latency\s+-source\s+([0-9.]+)", text)
        if m:
            ins = float(m.group(1))
        # OWNER 12.24b: the derived contract is the policy uncertainty; a routed DB whose SDC still carries the legacy
        # 60 / 25 (re-sign) is linted against that legacy contract -- the session times it at the policy anyway
        su, hu = sdc_lint.policy_uncertainty(margin_policy)
        dec = sdc_uncertainty(text)
        legacy = (sdc_lint.LEGACY_UNC_SETUP_PS, sdc_lint.LEGACY_UNC_HOLD_PS)
        if (dec["setup"], dec["hold"]) == legacy and (su, hu) != legacy:
            su, hu = legacy
        ctx = dict(period_ps=PERIOD_PS, insertion_ps=ins, insertion_tol_ps=INSERTION_TOL_PS,
                   clock_ports=ports["clock_ports"], inputs=ports["inputs"], outputs=ports["outputs"],
                   unc_setup_ps=su, unc_hold_ps=hu, time_unit_ps=1.0)
        mode = f"derived (plan period 833, insertion from SDC vclk latency, tol 40, SDC contract {su:g}/{hu:g})"
        ident = lint_identity(sdc_bytes, ports, ports, "derived from the database ports")
    if disc.get("ft_ports"):                  # 12.2a1: the characterised kit interface model must carry every arc
        ctx["ft_ports"] = json.loads(Path(disc["ft_ports"]).read_text())
        ctx["ft_interface"] = disc.get("ft_interface_model")
        ctx["ft_require_characterised"] = True
    # TOOLFIX 12-24 (COORD, rt 1841a0b61abd, cl89 records): a stale sdc_lint.py (no hold_out_min_applied_ps) met a newer kit context and lint() raised TypeError: the record said
    # FAIL although the SDC was never evaluated.  A lint that did not run is NOT RUN with the tool error; only a parser limit of the lint itself (SdcLintError) stays a FAIL.
    import inspect
    try:
        prm = inspect.signature(sdc_lint.lint).parameters
        stale = [] if any(p.kind is inspect.Parameter.VAR_KEYWORD for p in prm.values()) else sorted(k for k in ctx if k not in prm)
    except (TypeError, ValueError):
        stale = []
    if stale:
        return dict(verdict="NOT RUN", mode=mode, reason=f"TOOL ERROR: {getattr(sdc_lint, '__file__', 'sdc_lint')} lint() has no argument {', '.join(stale)} (a stale sdc_lint.py against a newer kit context); the SDC was not evaluated",
                    errors=[], n_errors=0, tool_error=True, sdc=disc["sdc"], sdc_source=disc["sdc_source"], **ident)
    try:
        err = sdc_lint.lint(text, **ctx)
    except getattr(sdc_lint, "SdcLintError", ()) as e:       # a parser limit of the lint is a FAIL with the reason, never a pass
        err = [f"sdc_lint could not evaluate the SDC: {e}"]
    except Exception as e:                    # any other exception: the lint did not run
        return dict(verdict="NOT RUN", mode=mode, reason=f"TOOL ERROR: sdc_lint.lint raised {type(e).__name__}: {str(e)[:200]}; the SDC was not evaluated",
                    errors=[], n_errors=0, tool_error=True, sdc=disc["sdc"], sdc_source=disc["sdc_source"], **ident)
    res = dict(verdict="PASS" if not err else "FAIL", mode=mode, errors=err, n_errors=len(err),
               sdc=disc["sdc"], sdc_source=disc["sdc_source"], **ident)
    if disc.get("sdc_lint_ctx"):
        # TOOLFIX 12-23 (SIGN-QC-REST coll_n ks897): kitless writes the field only when it SYNTHESISES sdc_lint.json; a donor's sdc_lint.json (copied
        # from the build that routed the database, older than #897) has none, and the record then carried the key nowhere.  Always say where the TT
        # insertion came from: the field, or "donor sdc_lint.json" (the original build's own context, independent of this SDC).
        res["insertion_ps_source"] = ctx.get("insertion_ps_source") if ctx.get("insertion_ps_source") is not None else "kit sdc_lint.json (no insertion_ps_source field; its ports are the database's own)"
    return res


def kit_ctx_dir(disc, *names):
    """DIE-S81-72 11-06 (AUTO-RESIGN ECO-dir class, face_guard half): the directory a kit-context reader reads `names`
    from.  discover() already reads constraint.sdc / sdc_lint.json / pins.json / ft_ports.json of a pruned post-route ECO
    pass dir (eco_*/iN) from its parent kit; the face guard read land_slots.json, ft_stations.txt, freeze.json, straps,
    dead / spare / timed / pad-clock sidecars and boundary_guard_context.json straight from the pass dir, so a pass dir
    copied without them (s81 slice_station__t7__cl362204c4 eco_20261106_102759_1969707/i2 on epyc6: 93 of 203 files)
    re-signed face_guard FAIL shared 584 (the hold_mux land slots were not seen) on a DB signed with face_guard PASS.
    Same rule as discover.ctx: the pass dir itself wins when it holds any of `names`; else the kit_config parent kit
    when that holds one; else the dir unchanged (a normal kit is unchanged)."""
    if not disc.get("kit"):
        return None
    k = Path(disc["kit"])
    if any((k / n).exists() for n in names):
        return k
    _cfg, parent = kit_config(k)
    if parent is not None and Path(parent).resolve() != k.resolve() and any((Path(parent) / n).exists() for n in names):
        return Path(parent).resolve()
    return k


def kit_ctx_file(disc, name):
    """the kit-context file `name` by the kit_ctx_dir rule, or None without a kit."""
    d = kit_ctx_dir(disc, name)
    return d / name if d is not None else None


def boundary_controls(disc):
    """Read a generated core's typed control contract; never exempt data pins."""
    if not disc.get("kit"):
        return [], None
    manifest = kit_ctx_file(disc, "boundary_guard_context.json")
    if not manifest.is_file():
        return [], None
    ctx = json.loads(manifest.read_text())
    if ctx.get("schema") != "opentallas.core_boundary_guard_context.v1":
        raise ValueError("unsupported boundary guard context schema")
    if ctx.get("data_pin_exemptions") != []:
        raise ValueError("boundary context cannot exempt data pins")
    source = Path(ctx["source_core_json"])
    if not source.is_absolute():
        source = manifest.parent / source
    roles = json.loads(source.read_text()).get("boundary_role")
    if not isinstance(roles, dict):
        raise ValueError("source core metadata lacks typed boundary_role map")
    controls = []
    for field, role in (("clock_ports", "clk"), ("unused_clock_ports", "clk_unused"), ("reset_ports", "reset")):
        ports = ctx.get(field, [])
        if not isinstance(ports, list) or any(not isinstance(x, str) or not x or "\n" in x for x in ports):
            raise ValueError(f"invalid {field} in boundary context")
        for port in ports:
            if port in controls or roles.get(port) != role:
                raise ValueError(f"boundary role mismatch or duplicate: {port} expected {role}")
            controls.append(port)
    return controls, dict(manifest=str(manifest), source_core_json=str(source), controls=controls)


def hard_core_latency_contract(disc):
    """the kit's typed hard-core clock contract (boundary_guard_context.json -> core.json clock_contract), or None.
    Only kind 'hard_core_latency' is recognised: the core publishes its measured insertion instead of meeting the
    partition-tap target (COORD 10-24)."""
    if not disc.get("kit"):
        return None
    manifest = kit_ctx_file(disc, "boundary_guard_context.json")
    if not manifest.is_file():
        return None
    ctx = json.loads(manifest.read_text())
    source = Path(ctx.get("source_core_json", ""))
    if not source.is_absolute():
        source = manifest.parent / source
    if not source.is_file():
        return None
    cc = json.loads(source.read_text()).get("clock_contract")
    if not isinstance(cc, dict) or cc.get("kind") != "hard_core_latency":
        return None
    if cc.get("io_reference_ps") is not None:
        import core_io_reference as CIR
        reference = CIR.load(disc["kit"])
        errors = CIR.binding_errors(disc["kit"], reference)
        if errors:
            raise ValueError("inconsistent typed core IO reference: " + "; ".join(errors))
    return cc


def internal_core_guard_source(kit):
    """the typed INTERNAL_CORE endpoint census (physical/die_plan/hbm_arch_cores/internal_core_guard.py): next to this
    file, else in the repo, else the kit's staged copy (the file the kit's own face_guard_core.py ran)."""
    for p in (HERE / "internal_core_guard.py", REPO / "physical/die_plan/hbm_arch_cores/internal_core_guard.py",
              Path(kit) / "internal_core_guard.py"):
        if p.is_file():
            return p
    return None


def run_internal_core_face_guard(disc, fz, contract, mixed=False):
    """HEAD-SERDES-2 10-31: a kit whose freeze.json declares source_profile.endpoint_contract (INTERNAL_CORE,
    METHODOLOGY 9.10 R2_INTERNAL_TIMED_IN_PARTITION: the ports are timed in the parent partition) is judged by the SAME
    typed endpoint census its kit preflight ran (face_guard_core.py -> internal_core_guard.guard), not by the partition
    face-register rule, which that contract does not claim.  Same netlist (1_synth.v), same skip set (clock + reset
    ports of freeze.json); fail closed when the census or its inputs are missing."""
    import importlib.util
    kdir = kit_ctx_dir(disc, "freeze.json")   # the kit whose freeze.json declared the contract (ECO pass dir -> parent)
    src = internal_core_guard_source(kdir)
    base = dict(netlist=disc["synth"], contract=contract, mode=("R2 native seam endpoints + ordinary exclusive external faces" if mixed else
                                          "INTERNAL_CORE endpoint census (kit face_guard_core rule)"))
    if src is None:
        return dict(base, verdict="FAIL", reason="INTERNAL_CORE contract but no internal_core_guard.py",
                    fail_counts={"contract": 1})
    try:
        spec = importlib.util.spec_from_file_location("ot_internal_core_guard", src)
        icg = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(icg)
        skip = "^(" + "|".join(re.escape(re.sub(r"\[\d+\]$", "", n)) for n in fz["clocks"] + fz["resets"]) + ")$"
        checker = icg.mixed_guard if mixed else icg.guard
        r = checker(Path(disc["synth"]).read_text(errors="replace"), fz["design"], kdir, fz, skip)
    except Exception as e:
        return dict(base, verdict="FAIL", reason=f"internal_core_guard error: {e}", fail_counts={"contract": 1},
                    guard=str(src))
    return dict(base, verdict=r["verdict"], top=r.get("top", fz["design"]), checked=r.get("checked"), ok=r.get("ok"),
                fail_counts={k: len(v) for k, v in (r.get("fails") or {}).items() if v},
                fails={k: v[:5] for k, v in (r.get("fails") or {}).items()}, skip_re=skip, guard=str(src),
                guard_sha256=hashlib.sha256(src.read_bytes()).hexdigest())


def synth_types(synth, synth_text):
    """DIE-S81-50 11-03: the instance-path module types of the flat synth netlist, read from the hierarchical
    1_2_yosys.v beside it, exactly as the kit's face_guard_core.py passes them (guard types=).  Without them the typed
    proofs (land_slot registered one-hot write enable in ot_pl_land_local_kw, status copies, origins) cannot see the
    module of a flattened path, so sign-off failed land_slot on netlists the kit gate proved (S81 lnland 1116 bits).
    None when the hierarchical netlist is absent or names a different top (the guard then runs untyped, as before)."""
    raw = Path(synth).with_name("1_2_yosys.v")
    if not raw.is_file():
        return None
    try:
        import face_guard
        types = face_guard.hier_module_types(raw.read_text(errors="replace"))
    except Exception:
        return None
    return types if re.search(r"^\s*module\s+\\?" + re.escape(types[0]) + r"\b", synth_text, re.M) else None


def run_face_guard(disc, clock_ports=(), library_receipt=None):
    import face_guard
    if not disc.get("synth"):
        return dict(verdict="NOT RUN", reason="no synthesized netlist (1_synth.v / 1_2_yosys.v) in the routed base")
    fzp = kit_ctx_file(disc, "freeze.json")
    if fzp is not None and fzp.is_file():
        fz = json.loads(fzp.read_text())
        contract = (fz.get("source_profile") or {}).get("endpoint_contract")
        if contract:
            return run_internal_core_face_guard(disc, fz, contract)
        native_contract = (fz.get("face_shell") or {}).get("native_endpoint_contract")
        if native_contract:
            return run_internal_core_face_guard(disc, fz, native_contract, mixed=True)
    pins = json.loads(Path(disc["pins"]).read_text()) if disc.get("pins") else None
    if isinstance(pins, dict):
        pins = pins.get("pins")
    if pins is not None and not (isinstance(pins, list) and pins and isinstance(pins[0], dict) and "bus" in pins[0]):
        pins = None
    try:
        typed_controls, context = boundary_controls(disc)
    except Exception as e:
        return dict(verdict="FAIL", reason=f"invalid boundary control context: {e}", fail_counts={"context": 1})
    skip = sorted(set(clock_ports) | set(typed_controls) | {"arst_n", "rst_n"})
    # HBM-CORES-KITS-28 10-30: the guard matches PORT names (bus roots), while STA reports a clock bus by its bits
    # (clk_pair[0], clk_pair[1]); exempt the root only when every bit of that bus is a clock port (never a data bit).
    clock_bits = {}
    for c in clock_ports:
        m = re.fullmatch(r"(.+)\[(\d+)\]", c)
        if m:
            clock_bits.setdefault(m.group(1), set()).add(int(m.group(2)))
    for root, bits in clock_bits.items():
        bus_bits = {x.get("bit") for x in (pins or []) if x.get("bus") == root}
        if bus_bits and bus_bits <= bits:
            skip = sorted(set(skip) | {root})
    # 12.2a1 (COORD 10-26 12:55): declared die-timed ft ports (kit ft_ports.json) are not core IO, so not face registers;
    # their structure (port -> fixed BUF -> port) is checked by the kit's own ft gate (KV core_preflight island_ft)
    ftp = kit_ctx_file(disc, "ft_ports.json")
    if ftp is not None and ftp.is_file():
        skip = sorted(set(skip) | {p["name"] for p in json.loads(ftp.read_text()).get("ports", [])})
    # Keep the guard's canonical clock/reset contract (including registered wavefront rst_o_<k>
    # controls). Supplying the native-clock override must not turn reset-tree fanout into a data-face failure.
    skip_re = r"(?:" + face_guard.SKIP_RE + r")|^(?:" + "|".join(re.escape(x) for x in skip) + r")$"
    if pins is not None:                      # the clock / reset pins are not face registers
        pins = [x for x in pins if not re.match(skip_re, str(x.get("bus")))]
    ft_file = kit_ctx_file(disc, "ft_stations.txt") if disc.get("kit") else (
        Path(disc["pins"]).with_name("ft_stations.txt") if disc.get("pins") else None)
    try:
        ft1 = face_guard.read_ft1(ft_file) if ft_file and ft_file.is_file() else set()
        # OWNER 10-25 option B: declared ID straps (kit straps.json / core.json id_strap) need no pin register
        sl = face_guard.kit_strap_list(kit_ctx_dir(disc, "straps.json", "sdc_lint.json", "core.json")) if disc.get("kit") else []
        # QK-CORES-5 10-27: declared proven-dead inputs (kit dead_inputs.json + proof receipt), verified unloaded
        dl = face_guard.kit_dead_list(kit_ctx_dir(disc, "dead_inputs.json")) if disc.get("kit") else []
        # DIE-S81-46 spare (tied) outputs + DIE-KV-61/hr declared timed-face buses, as the face_guard CLI reads them
        spl = face_guard.kit_spare_list(kit_ctx_dir(disc, "spare_out.json")) if disc.get("kit") else []
        tml = face_guard.kit_timed_list(kit_ctx_dir(disc, "timed_face.json")) if disc.get("kit") else []
        sml = face_guard.kit_seam_map(kit_ctx_dir(disc, "seam_face.json")) if disc.get("kit") else {}
        # S81-CORE-LAT-R21: declared landing-ring slots (kit land_slots.json), as the kit face_guard_core / CLI pass them
        lf = kit_ctx_file(disc, "land_slots.json")
        land = face_guard.kit_land(lf) if lf is not None and lf.is_file() else None
        pad_clocks, native_clock_pins = face_guard.kit_pad_clocks(kit_ctx_dir(disc, 'pad_clock.json'), library_receipt) if disc.get('kit') else ([], set())
        # DIE-KV-69 11-04: same SDC facts as the face_guard CLI / kit gate read, so a landing clock on a [0:0] bus and a
        # declared forwarded output are clock roles here too.  guard() still proves an export is buffers from its source.
        sdc_text = Path(disc['sdc']).read_text() if disc.get('sdc') else ""
        exports = face_guard.sdc_clock_exports(sdc_text)
        sdc_clocks = face_guard.sdc_clock_ports(sdc_text)
        synth_text = Path(disc["synth"]).read_text(errors="replace")
        types = synth_types(disc["synth"], synth_text)
        r = face_guard.guard(synth_text, pins=pins, skip_re=skip_re, ft1=ft1,
                             straps=sl, dead=dl, land=land, exports=exports, spare=spl, timed=tml, seam=sml,
                             pad_clocks=pad_clocks, native_clock_pins=native_clock_pins,
                             clocks=sorted({p['name'] for p in pad_clocks if p['dir'] == 'in'} | set(sdc_clocks)), types=types)
    except Exception as e:
        return dict(verdict="NOT RUN", reason=f"face_guard error: {e}", netlist=disc["synth"])
    return dict(verdict=r["verdict"], top=r.get("top"), checked=r.get("checked"), ok=r.get("ok"),
                fail_counts=r.get("fail_counts"), fails={k: v[:5] for k, v in (r.get("fails") or {}).items()},
                dead_declared=r.get("dead_declared", []),
                **({"spare_declared": len(r.get("spare_declared", []))} if spl else {}),
                **({"timed_buses": tml, "timed_declared": len(r.get("timed_declared", [])),
                    "timed_first": r.get("timed_declared", [])[:5]} if tml else {}),
                **({"seam_buses": sorted(sml), "seam_declared": len(r.get("seam_declared", [])),
                    "seam_first": r.get("seam_declared", [])[:5]} if sml else {}),
                netlist=disc["synth"], pins=disc.get("pins"), boundary_context=context,
                one_station_ft_slots=sorted(ft1))


# ---- verdict -------------------------------------------------------------------------------------------------------
FF_REF_TOL_PS = 10.0   # COORD 10-25 (GEOM-REVIEW-3 HBM argmax la1/s2f2): FF IO latency == TT vs measured FF mean


def ff_reference_problem(rec, cff, requested):
    """COORD 10-25: FF hold must be timed against a per-corner FF insertion reference, never silently against the
    kit SDC's single (TT) IO vclk latency.  HBM argmax la1/s2f2 signed FF hold vs 250 ps while its routed FF
    pin-register mean was 198.4 ps (-27.8 reported, ~+24 real).  -> 'FAIL_SIGNOFF ff_ref_missing: ...' or None.
      * ff_vclk 'sdc' (no rebind / pin-flop-mean reference) and no per-corner FF bound -> FAIL;
      * a FF bound equal to the TT value while the measured FF pin-register mean differs from it by > 10 ps -> FAIL."""
    pol = rec.get("policy", {})
    b = pol.get("insertion_bound") or {}
    ffm = (cff.get("insertion_pinflops") or {}).get("mean")
    if requested == "bound-ff":
        if pol.get("ff_vclk_bound_ps") is None:
            return "FAIL_SIGNOFF ff_ref_missing: bound-ff requested without a declared FF insertion"
        return None
    if requested == "sdc" and b.get("ff") is None:
        return ("FAIL_SIGNOFF ff_ref_missing: no per-corner FF insertion reference (ff_vclk sdc: FF hold timed against "
                "the single SDC/TT IO vclk latency" + (f"; measured FF pin-register mean {ffm:.1f} ps" if ffm is not None
                                                       else "") + "); regenerate the kit with the per-corner binding")
    if b.get("ff") is not None and b.get("tt") is not None and abs(float(b["ff"]) - float(b["tt"])) < 0.5 \
            and ffm is not None and abs(ffm - float(b["ff"])) > FF_REF_TOL_PS:
        return (f"FAIL_SIGNOFF ff_ref_missing: FF IO latency {float(b['ff']):g} ps equals the TT value while the measured "
                f"FF pin-register mean is {ffm:.1f} ps (> {FF_REF_TOL_PS:g} ps apart)")
    return None


def timing_modes_check(kit, ff_bound_ps=None):
    """SIGNOFF-MODES-2: kit_modes.signoff_record on the kit; None when there is no kit config.mk (die-level record /
    re-evaluation away from the kit) or the kit predates the per-corner binding.  Missing helper -> FAIL (re-bundle)."""
    cfg, root = kit_config(kit)       # KW-FIX-17: an ECO iteration dir is checked on its parent kit
    if cfg is None or not (Path(root) / "config.mk").is_file():
        return None
    kit = str(root)
    try:
        if str(HERE) not in sys.path:
            sys.path.insert(0, str(HERE))
        import kit_modes
    except ImportError as e:
        return dict(verdict="FAIL", reason=f"kit_modes.py missing next to signoff.py ({e}): re-bundle the kit")
    r = kit_modes.signoff_record(kit, ff_bound_ps)
    return r if r.get("applicable", True) else None


ROUTED_NETLIST = re.compile(r"(^6_|final|route)", re.I)


def lec_superset_problems(receipts):
    """COORD RULING HBM-CORE-LAT-R4 (3) / R5 collar: OT_LEC_SUPERSET_VEC=1 is accepted only with a per-run list of the
    extra kept gate bits shown unobservable (lec.py superset_vec in lec.json), and the routed LEC must pass the same
    flag explicitly.  receipts: [(path, lec.json dict)] of one kit.  -> None when no receipt used the flag (no
    obligation), else the list of problems ([] = PASS)."""
    used = [(p, r) for p, r in receipts if isinstance(r, dict) and (r.get("superset_vec") or {}).get("enabled")]
    if not used:
        return None
    probs = []
    for p, r in used:
        sv = r["superset_vec"]
        bits = sv.get("extra_bits")
        if r.get("verdict") != "EQUIVALENT":
            probs.append(f"{p}: verdict {r.get('verdict')}")
        if not isinstance(bits, list) or sv.get("n_extra") != len(bits) or \
                any(not isinstance(e, dict) or "shown" not in e for e in bits):
            probs.append(f"{p}: no per-bit superset_vec.extra_bits list (lec.py before ROOT-MERGE-30)")
            continue
        bad = [e.get("bit") for e in bits if not e["shown"]]
        if bad or not sv.get("all_shown"):
            probs.append(f"{p}: {len(bad)} extra bit(s) not shown unobservable (first: {', '.join(map(str, bad[:4]))})")
    routed = [(p, r) for p, r in receipts if isinstance(r, dict) and
              ROUTED_NETLIST.search(Path(str(r.get("netlist") or "")).name)]
    if not routed:
        probs.append("no routed-netlist LEC receipt (lec.json whose netlist is 6_*.v / *final* / *route*)")
    for p, r in routed:
        if not (r.get("superset_vec") or {}).get("enabled"):
            probs.append(f"{p}: routed LEC did not pass OT_LEC_SUPERSET_VEC=1 explicitly")
    return probs


def kit_lec_receipts(kit):
    """[(path, dict)] of KIT/lec.json and KIT/*/lec.json (lec, lec_post, lec_routed, ...); unreadable ones as None."""
    out = []
    if not kit or not Path(kit).is_dir():
        return out
    for p in sorted([Path(kit) / "lec.json"] + list(Path(kit).glob("*/lec.json"))):
        if p.is_file():
            try:
                out.append((str(p), json.loads(p.read_text())))
            except (OSError, ValueError):
                out.append((str(p), None))
    return out


LATCH_CELL_RE = re.compile(rb"^\s*(DLLx\d|DHLx\d|DFF[HL]Qx4)_ASAP7_75t_[A-Z]+\s")


def latch_cell_counts(path):
    """{'latch': DLL + DHL cells, 'swap_flop': DFFLQx4 + DFFHQx4 cells} of a gate netlist (instance lines only)."""
    n = dict(latch=0, swap_flop=0)
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rb") as f:
        for ln in f:
            m = LATCH_CELL_RE.match(ln)
            if m:
                n["swap_flop" if m.group(1).startswith(b"DFF") else "latch"] += 1
    return n


def latch_swap_check(disc):
    """LATCH-SWAP-0045 (COORD 11-21): the OpenROAD resizer may swap a DLL / DHL latch for the same-pin DFFLQx4 / DFFHQx4 FLOP
    (S81 t39 proof4: 988 lockup latches at 3_4_place_resized), a logic change.  Synthesis never maps those x4 Q flops, so the
    routed netlist (6_final.v) holding more of them than the synthesized netlist is a FAIL (functional), whatever its timing.
    latch_restore.tcl swaps them back after every repair pass; this is the backstop after route and after any routed ECO."""
    syn, fin = disc.get("synth"), disc.get("final_v")
    if not syn or not fin or not Path(syn).is_file() or not Path(fin).is_file():
        return dict(verdict="NOT RUN", reason="no synthesized and routed (6_final.v) netlist pair")
    s, f = latch_cell_counts(syn), latch_cell_counts(fin)
    v = "FAIL" if f["swap_flop"] > s["swap_flop"] else "PASS"
    return dict(verdict=v, synth=s, final=f, synth_netlist=Path(syn).name, final_netlist=Path(fin).name,
                reason=None if v == "PASS" else f"{f['swap_flop'] - s['swap_flop']} latch(es) swapped for DFFLQx4/DFFHQx4 flops")


def evaluate(rec, insertion_target=None):
    """fills rec['checks'] and rec['verdict'] / rec['reasons'] from rec['corners'] + record checks."""
    C = rec.get("corners", {})
    ch = {}

    def ok_corner(c):
        x = C.get(c)
        return x is not None and x.get("done")

    def put(name, verdict, **kw):
        ch[name] = dict(verdict=verdict, **kw)

    # setup TT (the sign-off corner, AGENTS.md 2026-10-24)
    requested = rec.get("policy", {}).get("ff_vclk", "sdc")
    tt_rebind = requested == "rebind" or rec.get("policy", {}).get("tt_vclk") == "rebind"
    if tt_rebind and ok_corner("tt") and C["tt"].get("std_wns_max") is not None:
        w = C["tt"]["std_wns_max"]
        ref = C["tt"].get("ff_vclk_reference") or ""
        v = ("PASS" if w >= 0 else "FAIL") if ref.startswith("applied mode pin_flop_mean ") else "NOT RUN"
        put("setup_tt", v, wns_ps=w, tns_ps=C["tt"].get("std_tns_max"), violators=C["tt"].get("std_nviol_max"),
            sdc_wns_ps=C["tt"].get("sdc_wns_max"), vclk_reference=ref,
            reason=None if v != "NOT RUN" else "TT vclk rebind to the routed pin-register mean unavailable")
        if hard_reference(C["tt"]):
            ch["setup_tt"]["hard_macro_reference"] = hard_reference(C["tt"])
    elif ok_corner("tt") and C["tt"].get("sdc_wns_max") is not None:
        w = C["tt"]["sdc_wns_max"]
        put("setup_tt", "PASS" if w >= 0 else "FAIL", wns_ps=w, tns_ps=C["tt"].get("sdc_tns_max"),
            violators=C["tt"].get("sdc_nviol_max"))
    else:
        put("setup_tt", "NOT RUN")
    # hold FF (standard overlay)
    if ok_corner("ff") and C["ff"].get("std_wns_min") is not None:
        w = C["ff"]["std_wns_min"]
        ov = C["ff"].get("overlay") or ""
        v = "PASS" if w >= 0 else "FAIL"
        # STD_* is printed even when the overlay could not be applied. In that
        # case it is only another raw-SDC measurement, not boundary-hold proof.
        reference = C["ff"].get("ff_vclk_reference")
        reference_ok = (requested == "sdc" or (reference or "").startswith("applied mode pin_flop_mean ")
                        or (requested == "bound-ff" and (reference or "").startswith("applied mode bound_ff ")))
        if not ov.startswith("applied ") or not reference_ok:
            v = "NOT RUN"
        why = None if v != "NOT RUN" else "standard boundary-hold overlay was not applied or requested FF clock reference was unavailable"
        ffr = ff_reference_problem(rec, C["ff"], requested)
        if ffr:
            v, why = "FAIL", ffr
        extra = {}
        if v == "FAIL" and not ffr and port_only_hold(C["ff"]):
            # OWNER rule (COORD 11-06 13:2x item 4): every FF hold violator starts at an input port -> the local
            # check passes and the miss moves to the io_hold_parent obligation (verdict LOCAL_PASS_NEEDS_PARENT)
            v = "PASS"
            extra = dict(local_raw_verdict="FAIL", port_only_needs_parent=True,
                         port_start_ports=sorted(set(C["ff"]["std_min_start"]["ports"])))
            if C["ff"]["std_min_start"].get("oports"):
                extra["output_port_hold_ports"] = sorted(set(C["ff"]["std_min_start"]["oports"]))
        hard = None if ffr or v == "NOT RUN" else hard_reference(C["ff"])
        if hard:
            # PARENT-HOLD 12-05 (N1): the reference is an assumption about the parent (launch matched to the earliest
            # macro flop), so the record prints the passing window and always asks for the parent receipt.  Report
            # only: a local PASS stays PASS, a port-only miss is already NEEDS_PARENT above, nothing new can FAIL.
            far = hard["hold"].get("out_at_latest_ps")
            extra.update(hard_macro_reference=hard, hard_reference_needs_parent=True,
                         hard_reference_note=(
                             "boundary registers are all hard macros: vclk = clock pin + minimum internal tree path "
                             f"{hard['tree_min_ps']:g} ps (max {hard['tree_max_ps']:g}); FF hold holds for a parent "
                             "launch " + _window_text(hard["hold"]["window_after_pin_ps"]) + " ps after the macro "
                             "clock pin" + ("" if far is None or far >= 0 else
                                            f"; output hold at the latest reference {far:.2f} ps")
                             + "; needs the parent receipt (advisory)"))
        put("hold_ff", v, wns_ps=w, tns_ps=C["ff"].get("std_tns_min"), violators=C["ff"].get("std_nviol_min"),
            sdc_wns_ps=C["ff"].get("sdc_wns_min"), overlay=ov, ff_vclk_reference=reference, reason=why, **extra)
    else:
        put("hold_ff", "NOT RUN")
    # OWNER 12.24b/c: a nominal-policy record must show the in-session uncertainty override applied without error in the
    # corner that judges each overridden kind (an old SDC's setup 60 would otherwise silently stay); legacy / old records
    # (no sdc_uncertainty_overridden): no-op
    pol = rec.get("policy", {})
    over = pol.get("sdc_uncertainty_overridden") or {}
    if str(pol.get("margin_policy", "")).startswith("nominal"):
        for name, c, k, kind in (("setup_tt", "tt", "uncertainty_setup_ps", "setup"),
                                 ("hold_ff", "ff", "uncertainty_hold_ps", "hold")):
            if kind not in over or ch.get(name, {}).get("verdict") not in ("PASS", "FAIL"):
                continue
            u = C[c].get("unc_policy") or {}
            if u.get("errors") != 0 or u.get("setup_ps" if c == "tt" else "hold_ps") != pol.get(k):
                ch[name].update(verdict="NOT RUN", reason=f"OWNER 12.24b/c in-session uncertainty override not applied in "
                                                        f"{c.upper()} ({u or 'missing'})")
    if ok_corner("ss"):
        put("ss", "REPORT", setup_wns_ps=C["ss"].get("sdc_wns_max"), hold_wns_ps=C["ss"].get("std_wns_min"),
            slew_viol=C["ss"].get("slew_viol"), cap_viol=C["ss"].get("cap_viol"),
            label="SS: information only, never gates (AGENTS.md 2026-10-24)")
    # DRV at the sign-off corners
    done = [c for c in CORNERS if ok_corner(c)]
    if len(done) == len(CORNERS):
        bad = {c: dict(slew=C[c].get("slew_viol"), cap=C[c].get("cap_viol")) for c in done
               if (C[c].get("slew_viol") or 0) > 0 or (C[c].get("cap_viol") or 0) > 0
               or C[c].get("slew_viol") is None or C[c].get("cap_viol") is None}
        put("drv", "FAIL" if bad else "PASS", by_corner={c: dict(slew=C[c].get("slew_viol"), cap=C[c].get("cap_viol"))
                                                         for c in done}, failing=bad)
        fo = {c: C[c].get("fanout_viol") for c in done}
        put("fanout", "WARN" if any((v or 0) > 0 for v in fo.values()) else "PASS", limit=FANOUT_MAX,
            violators=fo, max_fanout=C[done[0]].get("fanout_max"), worst_net=C[done[0]].get("fanout_worst_net"))
        cs = C["tt"]["check_setup"]
        bad = {k: v for k, v in cs.items() if v and k in ("unconstrained", "unclocked", "loops")}
        put("unconstrained", "FAIL" if bad else "PASS", counts=cs)
    else:
        put("drv", "NOT RUN", corners_done=done)
        put("fanout", "NOT RUN")
        put("unconstrained", "NOT RUN")
    # clock
    if all(ok_corner(c) for c in SPREAD_CORNERS):
        sp, why, skew_info = {}, [], []
        for c in [x for x in ALL_CORNERS if ok_corner(x)]:
            pf = C[c].get("insertion_pinflops")
            sp[c] = dict(pinflops=pf, all=C[c].get("insertion_all"), ck_errors=C[c].get("ck_errors"),
                         pair_skew=C[c].get("pair_skew"))
        for c in SPREAD_CORNERS:
            pf = C[c].get("insertion_pinflops")
            if not pf:
                why.append(f"{c.upper()}: no pin flops measured")
            ps = C[c].get("pair_skew") or {}
            checks = ps.get("checks", {})
            if not ps.get("done") or any(k not in checks for k in ("max", "min")):
                why.append(f"{c.upper()}: related pair skew NOT RUN")
            else:
                na = (ps.get("counts") or {}).get("no_clock_arrival") or 0
                if na > 0:
                    why.append(f"{c.upper()}: {int(na)} registers without a unique propagated clock arrival are "
                               f"missing from the related pair skew")
                for k, value in checks.items():
                    n, worst = value.get("n"), value.get("worst_abs_ps")
                    side = "setup" if k == "max" else "hold"
                    if not n or worst is None or not math.isfinite(worst):
                        why.append(f"{c.upper()} {side}: no finite related pair measurement")
                    elif worst > PAIR_SKEW_MAX_PS:
                        skew_info.append(f"{c.upper()} {side} related pair skew {worst:.1f} ps > {PAIR_SKEW_MAX_PS:g} "
                                   f"({value.get('worst_launch')} -> {value.get('worst_capture')}"
                                   f"{', bound' if value.get('bounded') else ''})")
                    if (value.get("verify_ps") or 0.0) > PAIR_VERIFY_TOL_PS:
                        why.append(f"{c.upper()} {side}: pair skew path/arrival cross-check differs by "
                                   f"{value['verify_ps']:.2f} ps > {PAIR_VERIFY_TOL_PS:g} (measurement suspect)")
            if (C[c].get("ck_errors") or 0) > 0:
                why.append(f"{c.upper()}: {int(C[c]['ck_errors'])} register clock pins without a unique clock arrival")
        bound = dict(rec.get("policy", {}).get("insertion_bound") or {})
        if insertion_target is not None:
            bound["tt"] = insertion_target
        tol = float(bound.get("tol", INSERTION_TOL_PS))
        band_info = []
        for c in ("tt", "ff"):          # FLOW 10-25: the routed I of each corner within tol of the bound I
            if bound.get(c) is None:
                continue
            pf = C[c].get("insertion_pinflops")
            if not pf:
                continue
            if abs(pf["mean"] - float(bound[c])) > tol:
                # OWNER 11-03 19:12 (all dies): the insertion window moves to die STA (the die tap absorbs it); a core
                # counts on its own sign-off.  Information here, never a reason (signoff.json insertion_band too).
                band_info.append(f"{c.upper()} pin-flop insertion {pf['mean']:.1f} ps not within bound "
                                 f"{float(bound[c]):g} +- {tol:g}")
        raw_clock_verdict = "FAIL" if why else "PASS"
        coverage = {c: C[c]["clock_endpoint_coverage"] for c in SPREAD_CORNERS if C[c].get("clock_endpoint_coverage")}
        unqualified = {c: value for c, value in coverage.items() if value.get("verdict") != "PASS"}
        if unqualified:
            why.extend(f"{c.upper()}: expanded child-flop pair coverage NOT RUN ({value.get('status')})"
                       for c, value in unqualified.items())
        put("clock", "NOT RUN" if unqualified else ("FAIL" if why else "PASS"),
            endpoint_model_coverage=coverage, raw_clock_verdict=raw_clock_verdict,
            raw_pair_basis="visible_clock_pins", pair_skew_max_ps=PAIR_SKEW_MAX_PS, spread_info_only=True,
            pair_skew_info_only=True, pair_skew_info=skew_info, by_corner=sp, problems=why,
            insertion_band_info=band_info,
            insertion_target_ps=insertion_target, insertion_bound=bound or None)
    else:
        put("clock", "NOT RUN")
    # macro liberty coverage (part of setup/hold validity)
    mm = {c: C[c].get("macro_missing") for c in done if C[c].get("macro_missing")}     # sign-off corners only
    if mm:
        put("macro_libs", "FAIL", missing=mm)
    # LINK census (COORD 12-22, SIGN-QC-SLW): after the link every instance with a signal pin must have a liberty cell, in EVERY sign-off corner; one that has none is timed as
    # nothing.  Only the allow-empty masters (generated SRAM / ROM) are listed, never refused.  A record of an older tool has no 'link' key at all and gets no such check;
    # a corner that ran with this tool and printed no census FAILs (fail closed).
    lkc = {c: C[c]["link"] for c in done if "link" in C[c]}
    if lkc:
        bad = {c: (v or {}) for c, v in lkc.items() if v is None or v.get("unlinked") or v.get("unlinked") is None}
        empty_bad, not_timed = {}, set()
        for c, v in lkc.items():
            if v and v.get("allowed_empty"):
                eb, ok = empty_master_problems(v.get("allowed_empty_masters"), rec.get("link_allow_empty"), (rec.get("inputs") or {}).get("kit"),
                                               library_config=(rec.get("inputs") or {}).get("library_config"))
                if eb or not v.get("allowed_empty_masters"):
                    empty_bad[c] = eb or {"?": "LINK census counts empty masters but names none"}
                not_timed.update(ok)
        put("unlinked_instances", "FAIL" if (bad or empty_bad) else "PASS",
            empty_master_problems=empty_bad, paths_not_timed=sorted(not_timed),
            by_corner={c: (dict(instances=v.get("instances"), logical=v.get("logical"), linked=v.get("linked"), allowed_empty=v.get("allowed_empty"), unlinked=v.get("unlinked"))
                           if v else None) for c, v in lkc.items()},
            unlinked_count={c: v.get("unlinked") for c, v in bad.items()},
            unlinked_masters={c: v.get("unlinked_masters") for c, v in bad.items() if v.get("unlinked_masters")},
            allowed_empty_masters={c: v.get("allowed_empty_masters") for c, v in lkc.items() if v and v.get("allowed_empty_masters")},
            allow_empty_pattern=(rec.get("link_allow_empty") or {}).get("pattern", SO_ALLOW_EMPTY),
            allow_empty_declared_by_unit=bool((rec.get("link_allow_empty") or {}).get("declared_by_unit")),
            blackbox_count={c: v.get("blackbox") for c, v in lkc.items() if v and v.get("blackbox") is not None},
            blackbox_masters={c: v.get("blackbox_masters") for c, v in lkc.items() if v and v.get("blackbox_masters")},
            problems=[f"{c.upper()}: " + ("no LINK census in the STA session" if not v else f"{int(v['unlinked'])} instance(s) without a liberty cell: " + " ".join((v.get('unlinked_masters') or [])[:8]))
                      for c, v in bad.items()] +
                     [f"{c.upper()}: empty master {m}: {why}" for c, eb in empty_bad.items() for m, why in sorted(eb.items())])
    hbc = {c: C[c]["hook_blockages"] for c in done if C[c].get("hook_blockages") is not None}
    hb_unknown = {c: C[c].get("hook_blockage_error") or "no HOOK_BLOCKAGES count in the session log" for c in done
                  if C[c].get("hook_blockage_probe") and C[c].get("hook_blockages") is None}      # the corner asked for the count and got none / an error: fail closed
    if hbc or hb_unknown:                                     # a record of an older session script (no probe marker) has no census: no check (nothing to refuse on)
        put("hook_blockages", "FAIL" if (any(hbc.values()) or hb_unknown) else "PASS", by_corner=hbc,
            problems=[f"{c.upper()}: hook blockage left: {n} placement blockage(s) of the rowless_block hook in the database (first {C[c].get('hook_blockage_first')})"
                      for c, n in hbc.items() if n]
                     + [f"{c.upper()}: hook blockage count unknown ({why}): hook blockage not excluded" for c, why in hb_unknown.items()])
    for k in ("sdc_lint", "face_guard"):
        ch[k] = rec.get(k) or dict(verdict="NOT RUN")
    rc = rec.get("route") or {}
    _drc, _kw = drc_check(rc)
    put("drc", _drc, **_kw)
    put("antenna", "NOT RUN" if rc.get("antenna_nets") is None else ("PASS" if rc["antenna_nets"] == 0 else "FAIL"),
        count=rc.get("antenna_nets"), source=rc.get("antenna_source"))
    # MERGED-GDS-DRC 11-25 (ABSTRACT-EXACT; COORD / Fable 03:35 items 23, 34): route DRC above is checked against the hard-core
    # ABSTRACTS.  A kit that binds an exact-abstract view (abstract_exact / kvpc_exact_m45 splice: the parent may route over the
    # core on M4-M6) must also pass the merged-GDS DRC (real core GDS merged into the routed parent, KLayout ASAP7 deck, NEW
    # markers at hard cores = FAIL); a missing verdict is NOT RUN, which blocks.  Kits without such a view are unchanged.
    try:
        import merged_gds_drc as _MGD
        _mg = _MGD.gate_check((rec.get("inputs") or {}).get("kit"))
    except Exception as _e:  # noqa: BLE001 - fail closed only where the kit binds views at all
        _k = (rec.get("inputs") or {}).get("kit")
        _mg = (dict(verdict="NOT RUN", reason=f"merged-GDS DRC gate not evaluated: {type(_e).__name__}: {str(_e)[:160]}")
               if _k and any(Path(_k, "macros").glob("*.lef")) else None)
    if _mg is not None:
        put("merged_gds_drc", _mg["verdict"], **{k: v for k, v in _mg.items() if k != "verdict"})
    # FLOW 10-26 PG: supply binding of the signed ODB (census in every corner session).  REPORT-ONLY (COORD 12-03):
    # open or unmeasured supply terms are recorded (finding_verdict), never a reason
    pgc = {c: C[c] for c in ("tt", "ff") if ok_corner(c)}
    if not pgc or any(x.get("pg_open") is None or not x.get("pg_terms") for x in pgc.values()):
        put("pg", "NOT RUN", reason="no PG census in the corner sessions")
    else:
        n = max(int(x["pg_open"]) for x in pgc.values())
        put("pg", "PASS" if n == 0 else "FAIL", open_terms=n, pg_terms=int(max(x["pg_terms"] for x in pgc.values())),
            first=next((x.get("pg_first_open") for x in pgc.values() if x.get("pg_first_open")), None))
    pgx = pg_connectivity_check(rec)                  # PG-AUDIT 12-03: physical supply connectivity of the signed ODB
    if pgx is not None:
        put("pg_connectivity", pgx.pop("verdict"), **pgx)
        if pg_census_answered(ch.get("pg"), ch["pg_connectivity"]):
            n = ch["pg"]["open_terms"]
            put("pg", "PASS", open_terms=0, open_terms_in_database=n, pg_terms=ch["pg"].get("pg_terms"),
                first=ch["pg"].get("first"), judged_by="pg_connectivity: bound by the database's stored global-connect "
                "rules in memory and verified by PSM; the database itself is unchanged")
    if ch["pg"]["verdict"] != "PASS":
        ch["pg"] = dict(ch["pg"], finding_verdict=ch["pg"]["verdict"], verdict="REPORT")
    # SPEPRD3 11-16: re-read the exported netlist; an assign/alias cycle or an output alias that resolves back to
    # itself (write_verilog over a moved output BTerm) is an unusable view even when the ODB is correct
    fv = (rec.get("inputs") or {}).get("final_v")
    if fv and Path(fv).is_file():
        import netlist_alias_check as NAC
        probs, nst = NAC.check(Path(fv).read_text(errors="replace"))
        if not nst["modules"]:
            probs = probs + [dict(kind="no_module", net=None)]
        put("netlist_alias", "FAIL" if probs else "PASS", problems=len(probs), first=probs[:5], netlist=fv, **nst)
        # HEAD-DIE-R 11-17: subtree-balance pads on forwarded-clock outputs (blocking in both profiles)
        try:
            import fwd_pad_check as FPC
        except ImportError:
            FPC = None
        if FPC is not None:
            fr = FPC.check(Path(fv).read_text(errors="replace"))
            put("fwd_pads", fr["verdict"], **{k: v for k, v in fr.items() if k != "verdict"})
    ls = rec.get("latch_swap")
    if ls is not None:                        # LATCH-SWAP-0045: blocking once measured (NOT RUN = no routed .v)
        put("latch_swap", ls["verdict"], **{k: v for k, v in ls.items() if k != "verdict"})
    reasons = []
    fm = rec.get("ft_interface")
    if fm is not None:                        # 12.2a1 declared ft arcs (only kits with ft_ports.json)
        import sdc_lint
        e = sdc_lint.ft_model_errors(fm.get("declaration") or {}, fm.get("model"), require_characterised=True)
        put("ft_interface", "FAIL" if e else "PASS", errors=e[:10], model=fm.get("path"),
            arcs=(fm.get("model") or {}).get("arcs"))
    sc = short_scan_check(rec)                        # LIB-INTEG 12-05: database-geometry shorts, every new sign-off
    if sc is not None:
        put("short_scan", sc.pop("verdict"), **sc)
    # OT_LEC_SUPERSET_VEC obligation (only kits whose LEC receipts used the flag; re-read on every evaluation, so a
    # 'verdict' re-run sees a routed LEC finished after the corner sessions)
    lp = lec_superset_problems(kit_lec_receipts((rec.get("inputs") or {}).get("kit")))
    if lp is not None:
        put("lec_superset", "FAIL" if lp else "PASS", problems=lp[:10])
    # SIGNOFF-MODES-2 10-27: one timing mode per corner (kit_modes.py, re-read like lec_superset): kit binding
    # config.mk OT_VCLK_TT == constraint.sdc vclk == sdc_lint insertion_ps, OT_VCLK_FF == insertion_ff_ps == the
    # bound-ff value this record timed FF hold against.  A wrong-mode flow step is an advisory, not a FAIL.
    tm = timing_modes_check((rec.get("inputs") or {}).get("kit"), (rec.get("policy") or {}).get("ff_vclk_bound_ps"))
    if tm is not None:
        put("timing_modes", tm.get("verdict", "NOT RUN"), **{k: v for k, v in tm.items() if k != "verdict"})
    # PLAN-SCOPE 12-24 (COORD): a kit generated with OT_PLAN_VALIDATE_SCOPE=type carries DO_NOT_COUNT_PLAN_ERRORS (the die plan has port-geometry errors on
    # other blocks that were set aside for the trial): it is never SIGNED, whatever its numbers are
    _pk = (rec.get("inputs") or {}).get("kit")
    if _pk and (Path(_pk) / "DO_NOT_COUNT_PLAN_ERRORS").is_file():
        put("plan_errors", "FAIL", marker=str(Path(_pk) / "DO_NOT_COUNT_PLAN_ERRORS"), note="kit generated with OT_PLAN_VALIDATE_SCOPE=type: plan errors set aside (plan_validate_foreign.json)", own_fault=own_plan_fault(_pk))
    uc = unsigned_children_check(_pk)
    if uc is not None:
        put("children_unsigned", uc["verdict"], children=uc["children"], problems=uc["problems"])
    if rec.get("clock_inputs"):                       # UNCLOCKED 12-30: every new sign-off runs it
        ci = dict(rec["clock_inputs"])
        put("clock_inputs", ci.pop("verdict"), **ci)
    for k in BLOCKING + (("clock_inputs",) if "clock_inputs" in ch else ()) + (("macro_libs",) if "macro_libs" in ch else ()) + (("ft_interface",) if "ft_interface" in ch else ()) + \
            (("lec_superset",) if "lec_superset" in ch else ()) + (("timing_modes",) if "timing_modes" in ch else ()) + \
            (("plan_errors",) if "plan_errors" in ch else ()) + \
            (("netlist_alias",) if "netlist_alias" in ch else ()) + (("fwd_pads",) if "fwd_pads" in ch else ()) + \
            (("merged_gds_drc",) if "merged_gds_drc" in ch else ()) + \
            (("unlinked_instances",) if "unlinked_instances" in ch else ()) + (("hook_blockages",) if "hook_blockages" in ch else ()) + (("pg_connectivity",) if "pg_connectivity" in ch else ()) + (("short_scan",) if "short_scan" in ch else ()) + \
            (("latch_swap",) if ch.get("latch_swap", {}).get("verdict") in ("PASS", "FAIL") else ()):
        v = ch[k]["verdict"]
        if v != "PASS" and not (k == "pg_connectivity" and v != "FAIL"):          # REPORT: never a reason
            reasons.append(f"{k}: {v}" + _detail(k, ch[k]))
    rec["checks"] = ch
    rec["reasons"] = reasons
    rec["verdict"] = "SIGNED" if not reasons else "NOT SIGNED"
    _nt = (ch.get("unlinked_instances") or {}).get("paths_not_timed")
    rec.pop("verdict_text", None)
    if rec["verdict"] == "SIGNED" and _nt:
        rec["verdict_text"] = "SIGNED, paths of " + ", ".join(_nt) + " not timed"
    # Option-A local closure is provisional until its actual assembled parent
    # proves all assumed input ports. Legacy records take the identical path.
    port_only = ch.get("hold_ff", {}).get("port_only_needs_parent")
    hard_parent = ch.get("hold_ff", {}).get("hard_reference_needs_parent")
    if port_only or hard_parent:
        from io_hold_qualification import port_hold_policy
        # PARENT-HOLD 12-05: a hard-macro reference keeps the parent obligation even when the local hold passes
        rec['io_hold'] = port_hold_policy(rec, ch["hold_ff"]["port_start_ports"] if port_only
                                          else ch["hold_ff"]["hard_macro_reference"].get("ports") or [])
        if hard_parent and not port_only:
            rec['io_hold'].setdefault('hard_macro_reference', True)
        if port_only and ch["hold_ff"].get("output_port_hold_ports"):
            rec['io_hold']['output_port_hold_ports'] = ch["hold_ff"]["output_port_hold_ports"]
    from io_hold_qualification import apply_obligation
    apply_obligation(rec)
    # OWNER 11-13 R-MINIMAL (default; OT_SIGNOFF_PROFILE=legacy keeps everything above as the verdict): the verdict is
    # DRC 0 + TT setup WNS >= -42 ps + FF hold >= 0; every other check above (and io_hold_parent) is an advisory.
    # The full legacy verdict/reasons stay in the record as legacy_strict_verdict / legacy_strict_reasons (informational; was legacy_verdict / legacy_reasons).
    _SP.apply(rec)
    probe_guard(rec)
    merged_gds_guard(rec)
    pg_connectivity_guard(rec)
    hook_blockage_guard(rec)
    m9_reservation_guard(rec)
    route_layer_guard(rec)
    plan_scope_guard(rec)
    unsigned_children_guard(rec)
    capc5r_ck_tap_guard(rec)
    clock_inputs_guard(rec)
    pair_image_guard(rec)
    postroute_sdc_guard(rec)
    return _SP.guard_release(rec)


_WAIVER_REASON = "SDC provenance: post-route SDC accepted by owner 12-12 03:45 UTC under rules (a)-(d)"
_WAIVER_COLS = ("unit", "odb_sha256", "sdc_sha256", "owner_quote", "date")      # required non-empty; the others (sdc_path, overlay values, control_delta_ps, drc_truth_sha256) are recorded
_WAIVER_DEFAULTS = ("~/coord/lanes/SDC-PROVENANCE-WAIVER.tsv",)


def sdc_waiver_rows(path):
    """hub lanes/SDC-PROVENANCE-WAIVER.tsv (rows written by COORD only) -> [dict]: TSV with a header line, '#' lines ignored"""
    rows, hdr = [], None
    for ln in Path(path).read_text().splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if hdr is None:
            hdr = [c.strip() for c in f]
            continue
        rows.append(dict(zip(hdr, [c.strip() for c in f])))
    return rows


def sdc_provenance_waiver(rec, kit):
    """-> (row, None) when a waiver row accepts the post-route SDC of THIS record, else (None, why-or-None).  A row accepts it only when ALL hold:
    its unit is the kit's unit (KITLESS.json), its odb_sha256 equals the record's database sha256 (inputs.odb_sha256), its sdc_sha256 equals the sha256
    of the kit's constraint.sdc (the SDC the sign-off timed), and unit / sha / sdc sha / owner quote / date are all non-empty.  The file is
    $OT_SDC_PROVENANCE_WAIVER or ~/coord/lanes/SDC-PROVENANCE-WAIVER.tsv; absent or unreadable = no waiver (blocked, as before)."""
    path = os.environ.get("OT_SDC_PROVENANCE_WAIVER")
    if not path:
        path = next((os.path.expanduser(c) for c in _WAIVER_DEFAULTS if os.path.isfile(os.path.expanduser(c))), None)
    if not path or not os.path.isfile(path):
        return None, None
    try:
        rows = sdc_waiver_rows(path)
        unit = json.loads(Path(kit, "KITLESS.json").read_text()).get("unit")
        sha = (rec.get("inputs") or {}).get("odb_sha256")
    except (OSError, ValueError) as e:
        return None, "waiver file / KITLESS.json unreadable: %s" % type(e).__name__
    mine = [r for r in rows if r.get("unit") == unit and unit]
    if not mine:
        return None, None
    if not sha:
        return None, "record carries no database sha256 (inputs.odb_sha256): no waiver row can match"
    hit = [r for r in mine if r.get("odb_sha256") == sha]
    if not hit:
        return None, "waiver rows of %s name database %s, the record's is %s" % (unit, sorted({r.get("odb_sha256", "")[:12] for r in mine}), str(sha)[:12])
    row = hit[-1]
    miss = [c for c in _WAIVER_COLS if not row.get(c)]
    if miss:
        return None, "waiver row of %s lacks %s" % (unit, ",".join(miss))
    try:
        got = _sha_file(Path(kit, "constraint.sdc"))
    except OSError:
        return None, "kit constraint.sdc missing: its sha256 cannot be checked against the waiver row"
    if got != row["sdc_sha256"]:
        return None, "kit constraint.sdc sha256 %s differs from the waiver row's %s" % (got[:12], row["sdc_sha256"][:12])
    return row, None


def unsigned_children_check(kit):
    """CHILD-UNSIGNED 12-25 (COORD): a kit built with routed, unsigned hard children (core.json children_unsigned / CHILDREN_UNSIGNED.json) -> dict(verdict,
    children, problems): FAIL until each child is SIGNED on exactly its recorded database.  None = the kit lists no such child."""
    kits = [Path(k) for k in dict.fromkeys(str(k) for k in (kit, kit_config(kit)[1] if kit else None) if k)]
    try:
        import unsigned_children
    except ImportError:                                       # a kit copy of signoff.py without the module: a listed child still blocks
        for k in kits:
            if (k / "CHILDREN_UNSIGNED.json").exists() or ((k / "core.json").is_file() and '"children_unsigned"' in (k / "core.json").read_text(errors="replace")):
                return dict(verdict="FAIL", children=0, problems=["unsigned_children.py is missing: the kit's unsigned children were not judged"])
        return None
    return unsigned_children.check(*kits)


def unsigned_children_guard(rec):
    """the minimal profile keeps only the drc / setup / hold reasons: an unsigned child blocks under every profile, on every evaluation"""
    c = (rec.get("checks") or {}).get("children_unsigned")
    if c and c.get("verdict") != "PASS":
        rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("children_unsigned:")] + ["children_unsigned: FAIL (%s)" % "; ".join(c["problems"][:4])]
        rec["verdict"] = "NOT SIGNED"
        for k in ("local_verdict", "release_qualified"):
            if k in rec:
                rec[k] = "NOT SIGNED" if k == "local_verdict" else False


def plan_scope_guard(rec):
    """GATE-SCOPE 12-25 (COORD): a kit whose bind has a finding on the kit's OWN type (plan_errors with own_fault) is NOT SIGNED under every profile; the
    minimal profile keeps only the drc / setup / hold reasons, so the check was reported and the record still said SIGNED.  What was not judged on
    other types is a mark."""
    c = (rec.get("checks") or {}).get("plan_errors")
    if c and c.get("verdict") == "FAIL" and c.get("own_fault"):
        rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("plan_errors:")] + [f"plan_errors: FAIL ({c['own_fault']})"]
        rec["verdict"] = "NOT SIGNED"
        for k in ("local_verdict", "release_qualified"):
            if k in rec:
                rec[k] = "NOT SIGNED" if k == "local_verdict" else False
    put_gate_scope_mark(rec, (rec.get("inputs") or {}).get("kit"))


PAIR_OPEN, PAIR_CLOSED = "PAIR_PROGRAMME_OPEN.json", "PAIR_PROGRAMME_CLOSED.json"


def pair_image_problem(kit):
    """PAIR-IMAGE 12-26 (COORD): None, or why a kit built while the common link image was open cannot be signed.  Such a kit carries PAIR_OPEN with the
    TXDP its netlist is built with (a shift-register depth per byte).  `pair_programme_pending.py close` compares it with the FINAL image and writes
    PAIR_CLOSED; the receipt must be a PASS for exactly this mark, these types and this TXDP."""
    mark = Path(kit) / PAIR_OPEN
    if not (mark.exists() or mark.is_symlink()):
        return None
    try:
        raw = mark.read_bytes()
        types = json.loads(raw)["pair_programme"]
        built = {t: list(m["txdp_built"]) for t, m in types.items()}
        if not built or not all(v and all(type(x) is int for x in v) for v in built.values()):
            raise ValueError("no TXDP in it")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return f"{PAIR_OPEN} cannot be read ({type(e).__name__}: {e})"
    try:
        c = json.loads((Path(kit) / PAIR_CLOSED).read_text())
    except FileNotFoundError:
        return f"profile ROM content open: {', '.join(sorted(built))} not yet compared with the final link image ({PAIR_CLOSED} missing)"
    except (OSError, ValueError) as e:
        return f"{PAIR_CLOSED} cannot be read ({type(e).__name__}: {e})"
    if not isinstance(c, dict) or c.get("verdict") != "PASS" or not re.fullmatch(r"[0-9a-f]{64}", str(c.get("image_sha256"))):
        return f"{PAIR_CLOSED} is no PASS against a named image"
    if c.get("mark_sha256") != hashlib.sha256(raw).hexdigest() or c.get("types") != sorted(built):
        return f"{PAIR_CLOSED} belongs to another mark"
    if type(c.get("txdp")) is not int or any(x != c["txdp"] for v in built.values() for x in v):
        return f"built with TXDP {built}, the final link image has {c.get('txdp')}: another netlist"
    return None


def pair_image_guard(rec):
    """PAIR-IMAGE 12-26: pair_image_problem() is NOT SIGNED under every profile; kits without the mark are unchanged"""
    kit = (rec.get("inputs") or {}).get("kit")
    why = next((w for w in (pair_image_problem(k) for k in dict.fromkeys(str(x) for x in ([kit, kit_config(kit)[1]] if kit else []) if x)) if w), None)
    if why:
        rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("pair_image:")] + [f"pair_image: {why}"]
        rec["verdict"] = "NOT SIGNED"
        for k in ("local_verdict", "release_qualified"):
            if k in rec:
                rec[k] = "NOT SIGNED" if k == "local_verdict" else False
    return rec


def postroute_sdc_guard(rec):
    """POSTROUTE-SDC (COORD 12-11, QC-KEEPOUT r84): a kit built with kitless.py --allow-postroute-sdc (POSTROUTE_SDC.json in the kit) timed this
    record under the routed database's own post-route SDC (6_final.sdc / 5_1_grt.sdc), not the golden pre-route constraint.sdc.  Such a record is
    valid for the routing-only ECO and DRC check but is NOT a timing sign-off: marked sdc_provenance, an advisory, and NOT SIGNED under every profile
    until the owner rules (OT_POSTROUTE_SDC_SIGNS=1 lifts the block).  Kits without the marker are unchanged."""
    kit = (rec.get("inputs") or {}).get("kit")
    if not kit or not os.path.exists(os.path.join(str(kit), "POSTROUTE_SDC.json")):
        return rec
    rec["sdc_provenance"] = "post-route SDC, not golden"
    note = "sdc: post-route SDC, not golden (routing-only ECO / DRC valid; timing under this SDC is not a sign-off)"
    rec["advisories"] = [a for a in (rec.get("advisories") or []) if not str(a).startswith("sdc: post-route")] + [note]
    if os.environ.get("OT_POSTROUTE_SDC_SIGNS") == "1":
        return rec
    row, why = sdc_provenance_waiver(rec, str(kit))
    if row is not None:
        # OWNER 12-12 03:45 UTC ('3. yes'): a repaired unit may be re-signed under the archived / post-route SDC when only wires changed and the control run
        # on the original is within about 5 ps; the record says so and carries the waiver row.  Every other unit stays blocked.
        rec["sdc_provenance_waiver"] = dict(row, label="RE-MEASURED", source=_WAIVER_REASON)
        rec["advisories"] = [a for a in (rec.get("advisories") or []) if not str(a).startswith("SDC provenance:")] + [_WAIVER_REASON + " (RE-MEASURED)"]
        return rec
    if why:
        rec["sdc_provenance_waiver_refused"] = why
    rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("sdc_provenance:")] + ["sdc_provenance: post-route SDC, not golden"]
    rec["verdict"] = "NOT SIGNED"
    for k in ("local_verdict", "release_qualified"):
        if k in rec:
            rec[k] = "NOT SIGNED" if k == "local_verdict" else False
    return rec


def merged_gds_guard(rec):
    """MERGED-GDS-DRC 11-25 (COORD; Fable 03:35 item 34): the merged-GDS DRC is the DRC of a kit that binds an exact-abstract
    view (route DRC only saw the abstracts), so it blocks under every profile -- R-MINIMAL's DRC 0 gate included.  Applied after
    the profile hook like probe_guard; kits without such a view carry no merged_gds_drc check and are unchanged."""
    c = (rec.get("checks") or {}).get("merged_gds_drc")
    if not c or c.get("verdict") == "PASS":
        return rec
    if c.get("verdict") != "FAIL" and os.environ.get("OT_MERGED_DRC_BLOCKS_SIGNOFF") != "1":
        # STAGE-3 12-06 (OWNER principles: stage 1 route + export, stage 2 timing, stage 3 merged DRC + equivalence; nothing later gates anything
        # earlier.  COORD / FLOW-RESUME: QC cbf_q01 was NOT SIGNED only because the core GDS of qfd_tile_nk_a0c was not reachable, so the merged
        # DRC could not run).  A merged DRC that has NOT RUN (no verdict, an ERROR / missing input, a stale binding) is a stage-3 item that is
        # still open: it is recorded as pending and never changes the stage 1 / 2 sign-off verdict.  A merged DRC that RAN and found markers
        # (FAIL) still blocks, as before.  The counter keeps its own rule (merged_drc_gate.mgd_needed: such a record counts as fully signed off
        # only with a PASS row).  OT_MERGED_DRC_BLOCKS_SIGNOFF=1 restores the old stop.
        had = [r for r in (rec.get("reasons") or []) if str(r).startswith("merged_gds_drc:")]
        rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("merged_gds_drc:")]
        if had and not rec["reasons"] and rec.get("verdict") == "NOT SIGNED":     # legacy profile: this open stage-3 item was the ONLY reason
            rec["verdict"] = "SIGNED"
        note = f"merged_gds_drc: NOT RUN (stage 3, pending: {str(c.get('reason') or 'no merged-GDS DRC verdict')[:240]})"
        rec["stage3_pending"] = sorted(set(list(rec.get("stage3_pending") or []) + ["merged_gds_drc"]))
        rec["advisories"] = [a for a in (rec.get("advisories") or []) if not str(a).startswith("merged_gds_drc:")] + [note]
        return rec
    why = f"merged_gds_drc: {c.get('verdict')} (exact-abstract view bound; real-GDS DRC of the routed block)"
    rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("merged_gds_drc:")] + [why]
    rec["verdict"] = "NOT SIGNED"
    for k in ("local_verdict", "release_qualified"):
        if k in rec:
            rec[k] = "NOT SIGNED" if k == "local_verdict" else False
    return rec


def probe_guard(rec):
    """Mark the record of a probe-through kit (gen OT_PROBE_THROUGH=1, K/probe_through.on).  OWNER rule 11-29 ~22:20: probe-through status is
    metadata (rec["probe"], checks.probe_through REPORT); it never changes a verdict."""
    kit = (rec.get("inputs") or {}).get("kit")
    if not kit or not os.path.exists(os.path.join(str(kit), "probe_through.on")):
        return rec
    rec.setdefault("checks", {})["probe_through"] = {"verdict": "REPORT", "reason": "probe-through kit (OT_PROBE_THROUGH=1): estimate mode past triage stops"}
    rec["probe"] = True
    return rec


def _window_text(w):
    lo, hi = w
    return ("from " + ("any time" if lo is None else f"{lo:.1f}")) + (" (no upper bound)" if hi is None else f" to {hi:.1f}")


def port_only_hold(ff):
    """KW-FIX-24: True when the FF STD session's hold violators all start at input ports: STD_MIN_START present with
    no read error, not truncated, no violator from a register clock pin or any other startpoint, and the port count
    covers every violating endpoint.  Records without the census (older sessions) -> False (verdict unchanged)."""
    s = ff.get("std_min_start")
    n = ff.get("std_nviol_min")
    if not isinstance(s, dict) or n is None or n <= 0:
        return False
    if any(s.get(k) is None for k in ("port", "other", "reg", "trunc", "err")):
        return False
    if s.get("native_n", 0) != 0:
        return False
    # S81-TYPES-5 11-07: output-port endpoints (census field oport, absent on older sessions = 0) count as port hold
    op = s.get("oport") or 0
    return (s["err"] == 0 and s["trunc"] == 0 and s["other"] == 0 and s["reg"] == 0 and s["port"] + op >= n
            and bool(s.get("ports") or s.get("oports")))


def drc_text(c):
    """the DRC count of a checks.drc entry for a summary line: 'n', or 'n (m clock/NDR exempt of t)' when a check-only receipt set
    measured clock/NDR markers aside (the count itself is always the receipt's drc)"""
    n = (c or {}).get("count")
    if (c or {}).get("check_exempt"):
        return f"{n} ({c['check_exempt']} clock/NDR exempt of {c.get('check_total')})"
    return f"{n}"


def _detail(k, c):
    if k in ("setup_tt", "hold_ff") and c.get("wns_ps") is not None:
        r = f"; {c['reason']}" if k == "hold_ff" and str(c.get("reason") or "").startswith("FAIL_SIGNOFF") else ""
        return f" WNS {c['wns_ps']:+.2f} ps, {int(c.get('violators') or 0)} endpoints{r}"
    if k == "drv" and c.get("failing"):
        return " " + ", ".join(f"{x.upper()} slew {v['slew']} cap {v['cap']}" for x, v in c["failing"].items())
    if k == "unconstrained" and c.get("counts"):
        return " " + ", ".join(f"{a} {b}" for a, b in c["counts"].items() if b)
    if k == "clock" and c.get("problems"):
        return " " + "; ".join(c["problems"])
    if k == "sdc_lint" and c.get("n_errors"):
        return f" {c['n_errors']} errors (first: {c['errors'][0]})"
    if k == "face_guard":
        if c.get("fail_counts"):
            return f" {c['fail_counts']}"
        if c.get("reason"):
            return f" ({c['reason']})"
    if k in ("drc", "antenna") and c.get("count") is not None:
        return f" {drc_text(c) if k == 'drc' else c['count']} ({c.get('source')})"
    if k == "drc" and c.get("reason"):
        return f" ({c['reason']})"
    if k == "macro_libs":
        return f" {c.get('missing')}"
    if k in ("unlinked_instances", "hook_blockages"):
        return " " + "; ".join(c.get("problems") or [])
    if k == "lec_superset" and c.get("problems"):
        return " " + "; ".join(c["problems"][:3])
    if k == "pg_connectivity" and c.get("reason"):
        return f" {c['reason']}"
    if k == "pg" and c.get("open_terms"):
        return f" {c['open_terms']} of {c.get('pg_terms')} supply terminals unbound (first {c.get('first')})"
    return ""


def summary_line(rec):
    C = rec.get("checks", {})

    def g(k, f):
        return (C.get(k) or {}).get(f)
    pf, ps = {}, {}
    for c in ("tt", "ff"):
        x = ((((C.get("clock") or {}).get("by_corner") or {}).get(c) or {}).get("pinflops") or {})
        pf[c] = x.get("spread")
        ck = (((((C.get("clock") or {}).get("by_corner") or {}).get(c) or {}).get("pair_skew") or {}).get("checks") or {})
        w = [v.get("worst_abs_ps") for v in ck.values() if v.get("worst_abs_ps") is not None]
        ps[c] = max(w) if w else float("nan")
    prof = (f" [{rec.get('profile')} profile, legacy {_SP.legacy_strict_verdict_of(rec)}, achieved period "
            f"{rec.get('achieved_period_ps')} ps]") if rec.get("profile") == "minimal" else ""
    left = (rec.get("not_in_verdict") or {}).get("text")
    prof += f" [NOT IN THE VERDICT: {left}]" if left else ""
    return (f"{rec.get('name')}: {rec.get('verdict')}{prof} | TT setup {g('setup_tt', 'wns_ps')} | FF hold "
            f"{g('hold_ff', 'wns_ps')} (at the TT clock latency {g('hold_ff', 'sdc_wns_ps')}, info only) | SS setup (info) {g('ss', 'setup_wns_ps')} | "
            f"pair skew TT/FF {ps['tt']:.1f}/{ps['ff']:.1f} (spread info {pf['tt']}/{pf['ff']}) | DRC {drc_text(C.get('drc'))} ant {g('antenna', 'count')} | "
            f"sdc_lint {g('sdc_lint', 'verdict')} face_guard {g('face_guard', 'verdict')}"
            f" | clock pin cap {(rec.get('policy') or {}).get('clock_pin_cap', 'range')}")


# ---- CLI -----------------------------------------------------------------------------------------------------------
FLOW_TAG_RE = re.compile(r"^flow-\d{8}-[a-z]+(?:-(?:qc|s81|head|kv|hbm))?$")


def put_carry_over(rec, kit):
    """an ordered carry-over (kit_resume.py carry-over) is disclosed in the record: stages up to CTS were built with other inputs than the kit's.  Unreadable = said so, never left out"""
    p = Path(kit or "/nonexistent") / "carry_over.json"
    if not p.is_file():
        return rec
    try:
        c = json.loads(p.read_text())
        rec["carry_over"] = {"order": c["order"], "source_kit": c["source_kit"], "changed_inputs": c["changed_inputs"], "check": c["check"], "cts_odb_sha256": c["stages"]["4_cts.odb"],
                             "cts_differs_from_source": c["cts_differs_from_source"]}
        if c["cts_differs_from_source"]:
            rec["carry_over"]["note"] = "the clock tree database is NOT the source kit's: it was changed after the carried stages; the named check was made on it"
        try:                                                        # the resume plan says when the runner's own setup / hold repair rewrote the named file
            fix = json.loads((p.parent / "resume.json").read_text()).get("cts_repaired")
        except (OSError, ValueError):
            fix = None
        if fix:
            rec["carry_over"]["cts_repaired"] = fix
    except (OSError, ValueError, KeyError, TypeError) as e:
        rec["carry_over"] = {"error": f"carry_over.json is unreadable: {e!r}"[:200]}
    print(f"SIGNOFF DISCLOSURE carry_over: stages up to CTS come from another kit state: {json.dumps(rec['carry_over'])[:300]}")
    return rec


def stamp_flow_tag(rec):
    """P-SIGNED-UNVERSIONED (RESIGN-R2 11-26): the sign-off record names the released flow tag it ran at (--flow-tag /
    $OT_FLOW_TAG, set by the kit runners and resign.py), so a record is not born without one and later needing a re-sign
    only to be stamped.  Metadata only: no check, threshold or verdict reads it; no tag set or an unrecognised value = unchanged."""
    tag = (os.environ.get(FLOW_TAG_ENV) or "").strip()
    if tag and FLOW_TAG_RE.match(tag) and not rec.get("flow_tag"):
        rec["flow_tag"] = tag
    elif not tag and os.environ.get(UNRESOLVED_ENV) and not rec.get("flow_tag"):
        rec["flow_tag"] = UNRESOLVED
    sha = os.environ.get(SRC_COMMIT_ENV)
    if sha and SHA40_RE.match(sha) and not rec.get("src_commit"):
        rec["src_commit"] = sha
    return rec


SRC_COMMIT_ENV = 'OT_SRC_COMMIT'
UNRESOLVED_ENV = 'OT_FLOW_TAG_UNRESOLVED'   # set by ensure_flow_tag; never read as a tag
UNRESOLVED = 'UNRESOLVED'
SHA40_RE = re.compile(r"^[0-9a-f]{40}$")


def _git(repo, *args):
    p = subprocess.run(["git", "-C", str(repo)] + list(args), capture_output=True, text=True, timeout=120)
    return p.stdout.strip() if p.returncode == 0 else ""


def kit_source_shas(kit, here=None):
    """candidate commits that built this kit, best first: the kit's own records (resign.kit_build_commit fields, an rt pin file),
    then the git revision of the tree this signoff.py runs from.  -> [(sha, basis)]"""
    out = []
    for n in ("PROVENANCE.json", "AUTOPILOT.json", "freeze.json", "kit_provenance.json", "rt_pin.json"):
        try:
            x = json.loads((Path(kit) / n).read_text()) if kit else None
        except (OSError, ValueError):
            continue
        if not isinstance(x, dict) or x.get("kind") == "resign":
            continue
        for k in ("build_commit", "src_commit", "source_commit", "rt_sha", "rt_commit", "repo_rev"):
            v = x.get(k)
            if isinstance(v, str) and re.match(r"^[0-9a-f]{7,40}$", v):
                out.append((v, f"{n}:{k}"))
    here = Path(here or __file__).resolve().parent
    rev = _git(here, "rev-parse", "HEAD")
    if SHA40_RE.match(rev):
        out.append((rev, "git rev of the tree running signoff.py"))
    return out


def derive_flow_tag(kit, here=None):
    """P-SIGNED-UNVERSIONED forward gap (COORD 11-26): no --flow-tag / $OT_FLOW_TAG -> the flow tag of the kit's own rt/tree.
    A flow tag ON the source commit, else a flow tag whose tools/die_plan/signoff.py is byte-identical to this one (the tag's
    tools).  -> dict(src_commit, flow_tag or '', basis) ; src_commit '' = nothing found."""
    here = Path(here or __file__).resolve().parent
    repo = _git(here, "rev-parse", "--show-toplevel")
    shas = kit_source_shas(kit, here)
    for sha, basis in shas:
        if not repo:
            break
        full = _git(repo, "rev-parse", "-q", "--verify", sha + "^{commit}")
        if not full:
            continue
        tags = sorted(t for t in _git(repo, "tag", "--points-at", full).split() if FLOW_TAG_RE.match(t))
        if tags:
            return dict(src_commit=full, flow_tag=tags[-1], basis=f"{basis}; tag on commit")
        # PUSH-SPEED 12-09: compare git BLOB ids, not contents.  `git show tag:path` per tag fetched every missing blob of a partial
        # clone from the remote one by one (about 9,000 tags: a sign-off start or a test run took hours); the blob id of a tag's
        # file is in its tree, which a partial clone has, and equals the id of the same bytes (git hash-object).
        mine = _git(repo, "hash-object", str(Path(__file__).resolve()))
        tags = sorted((t for t in _git(repo, "tag", "-l", "flow-*").split() if FLOW_TAG_RE.match(t)), reverse=True)
        if mine and tags:
            spec = "".join(f"{t}:tools/die_plan/signoff.py\n" for t in tags)
            got = subprocess.run(["git", "-C", repo, "cat-file", "--batch-check=%(objectname)"], input=spec, capture_output=True, text=True).stdout.split("\n")
            for t, oid in zip(tags, got):
                if oid == mine:
                    return dict(src_commit=full, flow_tag=t, basis=f"{basis}; {t} carries this signoff.py")
        return dict(src_commit=full, flow_tag="", basis=basis)
    if shas:
        return dict(src_commit="", flow_tag="", basis=shas[0][1])
    return dict(src_commit="", flow_tag="", basis="")


def ensure_flow_tag(kit, here=None):
    """at the start of a sign-off run: a tag from --flow-tag / env stays; else derive it from the kit's rt/tree and export it
    (flow tag + source commit) for stamp_flow_tag.  REPORT-ONLY (COORD 11-26): when nothing can be derived the run prints a loud
    WARNING and the record is stamped flow_tag "UNRESOLVED"; a sign-off is never blocked over metadata."""
    if (os.environ.get(FLOW_TAG_ENV) or "").strip():
        return os.environ[FLOW_TAG_ENV].strip()
    d = derive_flow_tag(kit, here)
    if not d["src_commit"] and not d["basis"]:
        os.environ[UNRESOLVED_ENV] = "1"
        print("SIGNOFF WARNING no flow tag (--flow-tag / $OT_FLOW_TAG) and none derivable: no kit rt pin "
              "(PROVENANCE/AUTOPILOT/freeze.json) and no git revision of the tree running signoff.py; "
              f"record is stamped flow_tag {UNRESOLVED}")
        return ""
    if d["src_commit"]:
        os.environ[SRC_COMMIT_ENV] = d["src_commit"]
    if d["flow_tag"]:
        os.environ[FLOW_TAG_ENV] = d["flow_tag"]
        print(f"SIGNOFF flow tag {d['flow_tag']} derived from the kit rt/tree ({d['basis']})")
    else:
        os.environ[UNRESOLVED_ENV] = "1"
        print(f"SIGNOFF WARNING no flow tag carries the kit rt/tree ({d['basis']}): record stamped flow_tag {UNRESOLVED}")
    return d["flow_tag"]


EXPORT_GATE_RC = 6


def export_gate_rc(rec, signoff, rc, write=True):
    """EXPORT-GATE 12-11 (R46-06, OWNER rule): a SIGNED record of a NEW HEAD / QC unit (die from $OT_EXPORT_DIE, as the auto-export hook reads it) is exported as
    signed only with a fresh drc_truth bound to its database sha, real = 0, and no recorded netlist difference (tools/die_plan/export_gate.py, the rule
    auto_export.py applies).  When that gate would fail, the exit code is 6 instead of 0 and the line EXPORT-GATE says why.  The record's own verdict
    string stays SIGNED (R-MINIMAL timing/DRC-receipt judgement); the export step turns it into TIER-ROUTED.  Die unknown or another die: unchanged.
    The module is not in the mandatory kit bundle: a kit copy without it prints that the gate was not evaluated and keeps the exit code."""
    masters = notreal_masters(rec)
    if masters:      # NOTREAL-GATE 12-22: any die, any tier, no opt-out: the exit code says so; the record file is rewritten NOT SIGNED only when this run produced it
        why = "notreal_master: %s in the database bytes (placeholder cells, not countable)" % ",".join(masters[:4])
        rec["verdict"] = "NOT SIGNED"
        rec["notreal_masters"] = masters
        rec["reasons"] = [r for r in (rec.get("reasons") or []) if not str(r).startswith("notreal_master:")] + [why]
        for k in ("local_verdict", "release_qualified"):
            if k in rec:
                rec[k] = "NOT SIGNED" if k == "local_verdict" else False
        if write:
            Path(signoff).write_text(json.dumps(rec, indent=1) + "\n")
        print(f"NOTREAL-GATE {why}; exit {NOTREAL_RC}" + ("" if write else " (read-only verdict: the record file was not changed)"))
        return NOTREAL_RC
    if rc != 0 or rec.get("verdict") != "SIGNED" or os.environ.get("OT_EXPORT_DIE") not in ("s81_head", "qwen_compute"):
        return rc
    try:
        import export_gate as EG
        sod = Path(signoff).parent
        ck = rec.get("checks") or {}
        truths = [ck.get("drc_truth")]
        for q in sorted(sod.glob("drc_truth*.json"))[:8]:
            try:
                j = json.loads(q.read_text())
                truths.append(j.get("drc_truth") if isinstance(j.get("drc_truth"), dict) else j)
            except (OSError, ValueError, AttributeError):
                pass
        odb = (rec.get("inputs") or {}).get("odb")
        osha = (rec.get("inputs") or {}).get("odb_sha256") or ((ck.get("short_scan") or rec.get("short_scan") or {}).get("odb_sha256"))
        if not osha and odb and Path(odb).is_file():
            import hashlib
            h = hashlib.sha256()
            with open(odb, "rb") as fh:
                for b in iter(lambda: fh.read(1 << 22), b""):
                    h.update(b)
            osha = h.hexdigest()
        mark = EG.gate(dict(drc_truth=[t for t in truths if isinstance(t, dict)], netlist={}), osha, os.environ["OT_EXPORT_DIE"])
    except ImportError:
        print("EXPORT-GATE not evaluated (export_gate module absent in this kit copy)")
        return rc
    if mark:
        print(f"EXPORT-GATE {mark}: the record stays verdict SIGNED, but the unit is exported as TIER-ROUTED and is not signed off (exit {EXPORT_GATE_RC})")
        return EXPORT_GATE_RC
    return rc


def resolve_tt_vclk(requested, core_contract, ff_vclk):
    """TT IO vclk reference: 'rebind' (routed TT pin-register mean) or 'sdc'.  requested 'rebind' = explicit, any kit
    (a record signed with the TT rebind, e.g. a kitless re-sign whose FF side is bound-ff: without it TT std min keeps
    the SDC latency, 108 ps off on lep_pair).  'auto' = rebind only for a hard_core_latency contract kit without a typed
    io_reference_ps whose FF is not already rebind (KW-FIX-34-SIG); 'sdc' = never."""
    if requested == "rebind":
        return "rebind"
    if requested == "auto" and core_contract and core_contract.get("io_reference_ps") is None and ff_vclk != "rebind":
        return "rebind"
    return "sdc"


def cmd_run(a):
    base = Path(a.base).resolve() if a.base else find_base(a.run_dir)
    disc = discover(base, kit=a.kit, sdc=a.sdc, record=a.record)
    refuse_not_timing_ready(a.kit or disc.get("kit"))      # REPAIR-MODE 12-23: a full sign-off of a no-repair stage-1 kit is refused
    if not disc["sdc"]:
        raise SystemExit("signoff: no SDC (kit constraint.sdc / 6_final.sdc / --sdc)")
    require_signoff_bundle()
    ensure_flow_tag(disc.get("kit"))
    retain_clock = getattr(a, "retain_child_clock_witness", False)
    parent_targets = tuple(getattr(a, "parent_boundary_instance", ()) or ())
    parent_std_limit = getattr(a, "parent_boundary_std_query_limit", 0)
    if parent_targets:
        if not retain_clock:
            raise SystemExit("parent boundary observer requires --retain-child-clock-witness")
        import parent_boundary as PB
        PB.targets_tcl(parent_targets)
        if parent_std_limit < 0:
            raise SystemExit("parent boundary STD query budget must be nonnegative")
    elif parent_std_limit:
        raise SystemExit("parent boundary STD budget needs exact --parent-boundary-instance")
    if retain_clock:
        if set(a.corners.split(",")) != {"tt", "ff"}:
            raise SystemExit("child-clock witness retention requires exactly TT,FF")
        import child_clock_witness as CW
    disc["library_config"] = str(Path(a.library_config).resolve()) if getattr(a, "library_config", None) else None
    out = Path(a.out).resolve()
    core_contract = hard_core_latency_contract(disc)
    if core_contract and core_contract.get("io_reference_ps") is not None:
        import core_io_reference as CIR
        CIR.validate_ff_override(core_contract["io_reference_ps"], getattr(a, "ff_bound_ps", None))
    # An explicit source-pinned FF reference applies to every kit family.  Keep
    # it outside the hard-core branch: die-plan kits otherwise reach the FF
    # session with bound-ff selected but no value, despite a valid CLI request.
    if getattr(a, "ff_bound_ps", None) is not None:
        disc["ff_bound_ps"] = float(a.ff_bound_ps)
    bound = None
    if core_contract:
        # COORD ruling 10-24: a hard core carries a core-latency contract -- its measured insertion is published
        # (core.json / the ETM max_clock_tree_path) and the parent tap balance subtracts it (early tap); the plan
        # 250 +- 40 target applies at the PARTITION tap, not inside the core.  Spread / unique-arrival still gate.
        # (ROOT-MERGE2 10-25: no FLOW per-corner insertion binding inside a hard-core contract kit either.)
        if a.insertion_target is not None:
            raise SystemExit("signoff: --insertion-target conflicts with the kit's hard-core latency contract")
        # FLOW-FIX 10-25 (COORD: no silent FF fallback to the SDC/TT vclk): a core kit whose sdc_lint ctx declares the
        # per-corner FF insertion (insertion_ff_ps: HBM / KV / QC core generators, the value the in-flow FF-only GRT
        # hold repair bound) times FF hold against that declared value ('bound-ff'); no rebind, no clock-check bound
        # (ROOT-MERGE2).  Without it the FF hold check FAILs ff_ref_missing.
        if getattr(a, "ff_bound_ps", None) is not None:                # explicit declared value (CLI-checked)
            disc["ff_bound_ps"] = float(a.ff_bound_ps)
        elif disc.get("sdc_lint_ctx"):
            lctx = json.loads(Path(disc["sdc_lint_ctx"]).read_text())
            if lctx.get("insertion_ff_ps") is not None and a.ff_vclk in ("auto", "bound-ff"):
                a.ff_vclk = "bound-ff"
                disc["ff_bound_ps"] = float(lctx["insertion_ff_ps"]) / float(lctx.get("time_unit_ps") or 1.0)
                a.ff_vclk_contract = a.ff_vclk_contract or f"declared core FF insertion {disc['sdc_lint_ctx']}"
        # KW-FIX-34-SIG (COORD 11-08 02:06): TT IO against the measured TT pin-flop insertion (rebind basis); FF keeps
        # the reference chosen above (bound-ff).  A typed plan-declared IO reference (io_reference_ps) keeps its
        # declared TT value (core_io_reference: a planning input, not the measured insertion).
        if resolve_tt_vclk(getattr(a, "tt_vclk", "auto"), core_contract, a.ff_vclk) == "rebind":
            disc["tt_vclk"] = "rebind"
    elif disc.get("sdc_lint_ctx"):                                  # die-plan kit: the bound (plan) insertion
        lctx = json.loads(Path(disc["sdc_lint_ctx"]).read_text())
        if a.insertion_target is None:
            a.insertion_target = float(lctx["insertion_ps"])
        if lctx.get("insertion_ff_ps") is not None:                 # FLOW 10-25 per-corner binding
            bound = dict(tt=float(lctx["insertion_ps"]), ff=float(lctx["insertion_ff_ps"]),
                         tol=float(lctx.get("insertion_tol_ps", INSERTION_TOL_PS)), source=disc["sdc_lint_ctx"])
    if getattr(a, "tt_vclk", "auto") == "rebind":     # explicit, any kit: TT IO against the routed TT pin-register mean
        disc["tt_vclk"] = "rebind"
    if a.ff_vclk == "auto":
        a.ff_vclk = "rebind" if bound else "sdc"
        if bound:
            a.ff_vclk_contract = a.ff_vclk_contract or f"kit per-corner insertion binding {bound['source']}"
    out.mkdir(parents=True, exist_ok=True)
    corners = [c for c in a.corners.split(",") if c]
    if retain_clock:
        (out / "child_clock_witness.json").unlink(missing_ok=True)
    mpol = _SL.margin_policy(getattr(a, "margin_policy", None))
    mrec = margin_policy_record(mpol, Path(disc["sdc"]).read_text())
    if disc.get("odb") and Path(disc["odb"]).is_file():        # RECORD-SHA 12-25: every record names its database by content (a parent kit with routed children asks for it)
        disc["odb_sha256"] = _sha_file(disc["odb"])
    rec = dict(schema=SCHEMA, name=a.name or disc["design"] or base.name, generated=datetime.datetime.now()
               .astimezone().isoformat(timespec="seconds"), host=os.uname().nodename, inputs=disc,
               policy=dict(period_ps=PERIOD_PS, **mrec,
                           spread_max_ps=SPREAD_MAX_PS, spread_corners=list(SPREAD_CORNERS),
                           pg_connectivity="required", short_scan="required",
                           insertion_tol_ps=INSERTION_TOL_PS, fanout_max=FANOUT_MAX,
                           ff_vclk=a.ff_vclk, ff_vclk_contract=a.ff_vclk_contract, insertion_bound=bound,
                           ff_vclk_bound_ps=disc.get("ff_bound_ps"),
                           **({"tt_vclk": "rebind", "tt_vclk_contract": (getattr(a, "tt_vclk_contract", None) or "hard_core_latency clock_contract: TT IO vs the "
                               "routed TT pin-register mean (COORD 11-08 02:06, OWNER 11-03 insertion band -> die STA)")}
                              if disc.get("tt_vclk") == "rebind" else {}),
                           hold_overlay="set_output_delay -min 0 / set_input_delay -min -40 vs the IO virtual clock",
                           clock_pin_cap=("nominal-r708" if nomcap_dir() is not None else "range"),
                           clock_pin_cap_rule=("OWNER r708 (NOMCAP-1118): nominal input-pin load, no rise/fall_capacitance_range, on "
                                               "clock buffer/inverter input pins and sequential CLK pins (tools/die_plan/nomcap.py, "
                                               "nomcap_libs/MANIFEST.json); data pins keep the range; per corner: corners.<c>.clock_pin_cap"),
                           derate="none in the verdict (OWNER 12.24b/c: setup uncertainty 0, no spice clock factor; "
                                  "hold uncertainty per policy); ocv5_* = flat late 1.05 / early 0.95, information only",
                           engine=f"OpenSTA in OpenROAD ({a.image}), one process per corner",
                           libs="Exact routed-kit ORFS make TC/BC_LIB_FILES including macro views; hashed receipt",
                           corner_rule=f"setup TT / hold FF / uncertainty {mrec['uncertainty_setup_ps']:g}-"
                                       f"{mrec['uncertainty_hold_ps']:g} ps ({mpol}) / related pair skew CPPR INFO (target 80); "
                                       "spread INFO; SS information only (owner 2026-10-24, AGENTS.md c7ce2ed69a; OWNER 12.24b)"),
               tool_commit=_git_head())
    if parent_targets:
        rec["parent_boundary_request"] = {"instances": list(parent_targets), "std_query_limit": parent_std_limit}
    droop, dinfo = None, None
    if getattr(a, "droop_check", False):
        droop, dinfo = droop_check_tcl(disc)
    consumed = None if a.dry else odb_sha_before(disc)
    if consumed:                      # COUNT-INTEG 12-05 (COORD): every record, a re-sign too, names the database it judged
        disc["odb_sha256"] = consumed
    # SPLIT 12-25 (S81-COL): one corner after the other for a lower memory peak; the corners share nothing, so the results are the same
    with cf.ThreadPoolExecutor(1 if os.environ.get("OT_SIGNOFF_SERIAL_CORNERS") == "1" else len(corners)) as ex:
        futs = {c: ex.submit(run_corner, c, disc, out, a.image, a.docker, a.dry, a.ff_vclk, droop, mpol, retain_clock, parent_targets, parent_std_limit) for c in corners}
        rec["corners"] = {c: f.result() for c, f in futs.items()}
    if not a.dry:
        rec["view_libs"] = publish_etms(out, rec["corners"])
    if dinfo is not None and "tt" in rec["corners"]:
        tt = rec["corners"]["tt"]
        dinfo.update(nominal_tt_setup_wns_ps=tt.get("std_wns_max"), droop665_tt_setup_wns_ps=tt.get("droop665_wns_max"))
        if tt.get("std_wns_max") is not None and tt.get("droop665_wns_max") is not None:
            dinfo["delta_ps"] = round(tt["droop665_wns_max"] - tt["std_wns_max"], 2)
            dinfo["info_verdict"] = "PASS" if tt["droop665_wns_max"] >= 0 else "FAIL (info: fix at next re-sign)"
        rec["info_droop665"] = dinfo
    if a.dry:
        print(json.dumps(rec["corners"], indent=1))
        return 0
    ports = next((dict(clock_ports=x["clock_ports"], inputs=x["inputs"], outputs=x["outputs"])
                  for x in rec["corners"].values() if x.get("done")), None)
    if disc.get("ft_ports"):
        # 12.2a1 (COORD 10-26 12:55): characterised ft arcs -> the kit interface model (+ a copy with the record)
        import sdc_lint
        decl = json.loads(Path(disc["ft_ports"]).read_text())
        mp = Path(disc["kit"]) / "ft_interface.json"
        model = json.loads(mp.read_text()) if mp.is_file() else None
        if model is not None and not sdc_lint.ft_model_errors(decl, model):
            model = ft_fill_model(decl, model, rec["corners"])
            mp.write_text(json.dumps(model, indent=1) + "\n")
            (out / "ft_interface.json").write_text(json.dumps(model, indent=1) + "\n")
        disc["ft_interface_model"] = model
        rec["ft_interface"] = dict(declaration=decl, model=model, path=str(mp))
    rec["sdc_lint"] = store_lint_errors(run_sdc_lint(disc, ports, mpol), out) if ports else dict(verdict="NOT RUN", reason="no STA session finished")
    if rec["sdc_lint"]["verdict"] == "PASS" and disc.get("sdc_lint_ctx"):
        proof = _SP.edge_clock_evidence(Path(disc["sdc"]).read_bytes(), Path(disc["sdc_lint_ctx"]).read_bytes())
        if proof:
            rec["clock_period_evidence"] = proof
    rec["face_guard"] = run_face_guard(disc, (ports or {}).get("clock_ports", ()), out / "tt" / "libraries.json")
    rec["library_files"] = library_files_record(out, rec["corners"])      # COORD 12-22 (SIGN-HEAD): the liberty files each corner consumed, with sha256
    rec["sdc_file"] = sdc_file_record(disc)
    rec["link_allow_empty"] = dict(pattern=disc.get("allow_empty") or SO_ALLOW_EMPTY, declared_by_unit=bool(disc.get("allow_empty")))
    rec["route"] = bind_route(disc, route_counts(disc), out, a.image, a.docker, consumed)
    if (rec["route"].get("binding") or {}).get("state") == "UNBOUND":
        print(f"SIGNOFF WARN route: {route_warn(rec['route']['binding'])} ({str(rec['route']['binding'].get('reason'))[:300]})", flush=True)
    rec["latch_swap"] = latch_swap_check(disc)
    rec["clock_inputs"] = run_clock_inputs(disc, out, a.image, a.docker)   # UNCLOCKED 12-30
    # PG-AUDIT 12-03: after the corner sessions (their memory is free again); ODB only
    had = prior_geometry_results(disc)
    rec["pg_connectivity"] = had.get("pg_connectivity") or run_pg_connectivity(disc, out, a.image, a.docker)
    rec["short_scan"] = had.get("short_scan") or run_short_scan(disc, out, a.image, a.docker)   # LIB-INTEG 12-05: shorts on the database geometry
    rec["children"] = child_bindings(rec["corners"])   # QC-PARENT-ECO 12-05: which child views this record was timed with
    if rec["children"]["unbound"]:
        print(f"SIGNOFF ADVISORY children: {rec['children']['unbound']} of {len(rec['children']['masters'])} macro masters "
              f"without a proven child ODB sha256 (Liberty and LEF sha256 recorded)")
    evaluate(rec, a.insertion_target)
    band = insertion_band_record(disc["kit"]) if disc.get("kit") else None   # KW-FIX-4/BAND: information for die STA, not a reason
    if band is not None:
        rec["insertion_band"] = band
    seat_miss = relay_sites_unmatched(disc["kit"]) if disc.get("kit") else None   # SEAT-MISS: advisory, for the plan owner
    if seat_miss is not None:
        rec["relay_sites_unmatched"] = seat_miss
        print(f"SIGNOFF ADVISORY relay_sites_unmatched {seat_miss['n']} plan seat keys matched no register: {' '.join(seat_miss['keys'][:3])}")
    if core_contract:
        rec["core_latency"] = dict(contract=core_contract, measured={
            c: rec["corners"][c].get("insertion_pinflops") for c in rec["corners"] if rec["corners"][c].get("done")})
        rec["checks"]["clock"]["core_latency_contract"] = core_contract.get("kind")
    if retain_clock:
        try:
            rec["child_clock_witness"] = CW.record(out, base, rec["name"], rec, layout="signoff")
            rec["child_clock_witness"]["status"] = "RETAINED"
        except (OSError, ValueError, KeyError) as exc:
            rec["child_clock_witness"] = {"status": "FAILED", "error": str(exc), "qualification": "NOT_ASSERTED"}
            print(f"CHILD_CLOCK_WITNESS FAILED: {exc}")
    collect_related_pairs(out)
    stamp_flow_tag(rec)
    put_carry_over(rec, disc.get("kit"))
    rec["orfs_image"] = image_record(a.image, a.docker)
    auto_export_scan_mark(rec)
    (out / "signoff.json").write_text(json.dumps(rec, indent=1) + "\n")
    auto_export_enqueue(out / "signoff.json", rec)
    print("SIGNOFF " + summary_line(rec))
    for r in rec["reasons"]:
        print(f"  - {r}")
    if retain_clock and rec["child_clock_witness"]["status"] != "RETAINED":
        return 2  # requested retention failed; native verdict/reasons are unchanged
    return export_gate_rc(rec, out / "signoff.json", 0 if rec["verdict"] == "SIGNED" else 1)


def droop_check_tcl(disc, margins_path=None):
    """(Tcl derate text, info dict) of the 12.4a b2 0.665 V re-time: TT class fractions of the shared data droop
    model, wire class from the routed 6_final.v + SPEF (all logic when either is missing: the pessimistic class)."""
    import data_droop as DD
    m = DD.margins(margins_path)
    fr = DD.fracs(m, "class", "TT")
    cls = DD.classify(disc["final_v"], disc["spef"], m) if disc.get("final_v") and disc.get("spef") else None
    info = dict(rule="METHODOLOGY 12.4a b2: INFORMATION only, never a reason; data late derate at 0.665 V, no clock "
                     "derate (shared droop), no hold term, 60 ps uncertainty kept",
                fractions=fr, wire_class=None if cls is None else {k: v for k, v in cls.items() if k != "wire"},
                wire_instances_sample=None if cls is None else cls["wire"][:20])
    return DD.derate_tcl(fr, cls["wire"] if cls else ()), info


STAGE1_PROFILE = "stage1"


def image_record(image, docker=None):
    """R58 item 5 (COORD 12-13): the ORFS image the record was made with: tag, resolved image id (first 12 hex of `docker image inspect`), and the OT_KIT_ORFS_IMAGE pin if the
    job carried one.  The id is None when docker cannot answer; never raises."""
    iid = None
    try:
        r = subprocess.run((docker or DOCKER_DEFAULT).split() + ["image", "inspect", "--format", "{{.Id}}", image], capture_output=True, text=True, timeout=60)
        out = (r.stdout or "").strip().splitlines()
        if r.returncode == 0 and out:
            iid = out[-1].replace("sha256:", "")[:12] or None
    except Exception:  # noqa: BLE001
        pass
    return dict(tag=image, id=iid, env_pin=os.environ.get("OT_KIT_ORFS_IMAGE") or None)


def stage1_record(disc, out, image=IMAGE, docker=DOCKER_DEFAULT, name=None, prior=None, scan=None, pg=None):
    """STAGE1-PROFILE 12-06 (OWNER rule 1: stage 1 = exported detailed routing only): the stage-1 record of ONE routed database, written
    as <out>/signoff.json so the exporter reads it like any record.  It carries exactly what tier ROUTED asks for (auto_export.routed_tier_pass):
    the router DRC count from 5_2_route.json (any value), the all-layer short scan of THIS database (odb sha256 bound), PG connectivity,
    inputs.odb_sha256.  No timing, no LEC, no merged DRC: profile "stage1", verdict NOT SIGNED always (never counted as signed off).
    The same call is the BACKFILL of a routed database whose record lacks the scan / PG result (prior = that record: its DRC count is
    used when the route metrics are gone).  tier ROUTED = scan PASS with 0 shorts and PG PASS; anything else is NOT-ROUTED with reasons.
    scan / pg: injectable runners (tests).  -> the record."""
    import socket
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rc_ = route_counts(disc) if disc.get("metrics") is not None else dict(drc=None, drc_source=None)
    drc, src = rc_.get("drc"), rc_.get("drc_source")
    pr = prior if isinstance(prior, dict) else {}
    if drc is None and isinstance(((pr.get("checks") or {}).get("drc") or {}).get("count"), (int, float)):
        drc, src = (pr["checks"]["drc"]["count"], str(pr["checks"]["drc"].get("source") or "prior record"))
    ss = (scan or run_short_scan)(disc, out, image, docker)
    pgc = (pg or run_pg_connectivity)(disc, out, image, docker)
    ss, pgc = (ss if isinstance(ss, dict) else {}), (pgc if isinstance(pgc, dict) else {})
    odb = disc.get("odb")
    sha = ss.get("odb_sha256") or (_sha_file(odb) if odb and Path(odb).is_file() else None)
    why = []
    if not isinstance(drc, (int, float)) or "5_2_route" not in str(src or ""):
        why.append(f"drc: router DRC count from 5_2_route.json not recorded ({drc!r} from {src!r})")
    if ss.get("verdict") != "PASS" or ss.get("shorts") != 0:
        why.append(f"short_scan: {ss.get('verdict')} shorts {ss.get('shorts')!r} {ss.get('reason') or ''}".rstrip())
    die_ok, die_why = stage1_pg_die_bound(pgc, ss, sha, drc, src)
    if not (pgc.get("verdict") == "PASS" or die_ok) or pgc.get("macros_without_supply_pin") or pgc.get("open_macro_supply_iterms"):
        why.append(f"pg_connectivity: {pgc.get('verdict')} {die_why or pgc.get('reason') or ''}".rstrip())
    # M9-RESERVE 12-07: an M9 route without the die reservation is not exported; R25: judged on the routed database too
    m9 = reservation_geometry(disc.get("kit"), m9_reservation_check(disc.get("kit")), ss, sha)
    if m9["verdict"] == "FAIL":
        why.append(f"m9_reservation: FAIL {m9['reason']}")
    bays = run_die_bays(disc, out, image, docker)
    if bays and bays["verdict"] != "PASS":
        why.append("die_bays: %s %s" % (bays["verdict"], bays.get("reason") or "%s of %s declared bays hold block metal or cells; spots %s" % (bays.get("bays_with_metal"), bays.get("bays"), bays.get("spots_status") or "n/a")))
    rl = route_layer_check(disc.get("kit"), ss)
    if rl["verdict"] == "FAIL":
        why.append(f"route_layer: FAIL {rl['reason']}")
    try:                                                   # SILENT-SKIP 12-08: which hooks the kit names, and the spacing table the database carries
        import kit_hooks_check as _KH
        hooks = _KH.record(disc.get("kit"), (ss or {}).get("spacing_table")) if disc.get("kit") else None
    except Exception as exc:  # noqa: BLE001 - not recorded is not "ok": routed_tier reads a missing section as unchanged, an error as withheld
        hooks = dict(error="%s: %s" % (type(exc).__name__, str(exc)[:160]), prl_ok=False)
    # Container-owned ODB directories can be read-only. Keep temporary DRC reports and DEF under the writable record directory.
    truth = drc_truth_check(disc, sha, image, docker, default_on=not prior, work=out.resolve())
    if truth is not None:
        import drc_truth as _DT
        ok, why_t = _DT.count_rule(drc if isinstance(drc, int) else None, truth.get("odb_sha256"), sha, truth)
        truth = dict(truth, count_rule_ok=ok, count_rule=why_t, router_drc=drc, **({"verdict": "NOT MEASURED"} if truth.get("error") else {}))
        # COORD 12-08: tier ROUTED never depends on the classifier.  A failed rule or NOT MEASURED withholds only the DRC-dependent
        # tiers (routed_tier.classify_record reads checks.drc_truth.count_rule_ok); the record stays ROUTED.
    tier = "ROUTED" if not why else "NOT-ROUTED"
    rec = dict(schema=SCHEMA, profile=STAGE1_PROFILE, stage=1, name=name or pr.get("name") or disc.get("design") or Path(disc["base"]).name,
               generated=datetime.datetime.now().astimezone().isoformat(timespec="seconds"), host=socket.gethostname(),
               verdict="NOT SIGNED", tier=tier, max_layer_used=max_layer_used(ss),
               reasons=why + ["stage 1 record: timing, LEC and merged DRC not run (stage 2 / 3)"],
               inputs=dict(base=disc.get("base"), odb=odb, odb_sha256=sha, kit=disc.get("kit"), design=disc.get("design")),
               checks=dict(drc=dict(count=drc, source=src, verdict="INFO"), short_scan=ss, pg_connectivity=pgc,
                           **({} if m9["verdict"] == "NA" else {"m9_reservation": m9}),
                           **({} if rl["verdict"] == "NA" else {"route_layer": rl}), **({"die_bays": bays} if bays else {}),
                           **({"kit_hooks": hooks} if hooks else {}),
                           **({"drc_truth": {k: v for k, v in truth.items() if k not in ("real_first", "real_all")} | {"real_first": truth.get("real_first", [])[:5]}} if truth else {})),
               pg_connectivity=pgc, backfill_of=pr.get("name") and disc.get("record"), orfs_image=image_record(image, docker))
    auto_export_scan_mark(rec)
    put_gate_scope_mark(rec, disc.get("kit"))
    put_carry_over(rec, disc.get("kit"))
    (out / "signoff.json").write_text(json.dumps(rec, indent=1, sort_keys=True, default=str) + "\n")
    return rec


def drc_truth_check(disc, odb_sha, image=IMAGE, docker=DOCKER_DEFAULT, default_on=False, work=None):
    """DRC-TRUTH 12-08: the absolute DRC count of THIS database (standalone check_drc with the class A / class B artifacts split
    out, drc_truth.py).  Run when OT_STAGE1_DRC_TRUTH=1 (it costs a check_drc pass), else a result an ECO tool already wrote into
    the run's 5_2_route.json for this very database is reused.  -> dict or None (nothing computed, nothing recorded)
    COORD 12-08: ON by default for a NEW stage-1 record (default_on; OT_STAGE1_DRC_TRUTH=0 turns it off), never retroactively for a
    backfill of a counted record (that needs OT_STAGE1_DRC_TRUTH=1).  Memory goes through admission (ot-heavy) and the wait is bounded;
    a crash or timeout is recorded as an error = NOT MEASURED, which count_rule never reads as 0 real candidates."""
    import importlib
    try:
        dt = importlib.import_module("drc_truth")
    except ImportError:
        return None
    flag = os.environ.get("OT_STAGE1_DRC_TRUTH")
    if (flag == "1" or (default_on and flag != "0")) and disc.get("odb") and Path(disc["odb"]).is_file():
        par = dt.parallel_shifts_enabled()      # two shifted passes at once (OT_DRC_TRUTH_PAR_SHIFTS=1 with the load-box switch): the admission ask and the containers follow it
        heavy = ["/usr/local/bin/ot-heavy", "--mem", str(dt.admission_gb(par)), "--"] if Path("/usr/local/bin/ot-heavy").is_file() else []
        try:
            return dt.run(disc["odb"], image=image, docker=tuple(heavy + docker.split()), mem=dt.container_mem_gb(par, 32), work=work)
        except Exception as exc:  # noqa: BLE001 - a crashed check is reported, never a pass
            return dict(schema="opentallas.drc_truth.v1", error="%s: %s" % (type(exc).__name__, str(exc)[:200]), odb_sha256=odb_sha)
    for p in glob.glob(str(Path(disc.get("base") or ".") / ".." / ".." / ".." / ".." / "logs" / "asap7" / "*" / "base" / "5_2_route.json")):
        try:
            t = json.loads(Path(p).read_text()).get("drc_truth")
        except (OSError, ValueError):
            continue
        if isinstance(t, dict) and t.get("odb_sha256") == odb_sha:
            return t
    return None


def stage1_pg_die_bound(pgc, ss, sha, drc, src):
    """A fresh PG die verdict requires bound evidence, even on historical exception hashes.  -> (ok, why).  Not the die verdict: (False, "").
    The shared predicate cannot be loaded or fails (a kit copy without routed_tier_check.py): (False, "bound-check unavailable: ..."), printed and
    recorded as the reason; NOT-ROUTED, never a silent False."""
    if not isinstance(pgc, dict) or pgc.get("verdict") != "PASS-WITH-DIE-OBLIGATION":
        return False, ""
    try:
        from routed_tier_check import routed_tier_check
        cand = dict(inputs=dict(odb_sha256=sha), pg_connectivity=pgc,
                    checks=dict(drc=dict(count=drc, source=src), short_scan=ss, pg_connectivity=pgc))
        return bool(routed_tier_check(cand, fresh_die=True)), ""
    except Exception as exc:  # noqa: BLE001 - cannot judge the binding: NOT-ROUTED, loudly
        why = "bound-check unavailable: %s: %s" % (type(exc).__name__, str(exc)[:160])
        print("STAGE1 die obligation binding not judged (%s)" % why, file=sys.stderr, flush=True)
        return False, why


def stage1_scan_died(rec):
    """True when the short scan or the PG check gave no verdict (killed / not run), as opposed to a measured verdict (PASS, FAIL, and the PG
    PASS-WITH-DIE-OBLIGATION, which is measured and never re-run: TOOLFIX-A 12-21)"""
    ck = rec.get("checks") or {}
    ok = {"short_scan": ("PASS", "FAIL"), "pg_connectivity": ("PASS", "FAIL", "PASS-WITH-DIE-OBLIGATION")}
    return any((ck.get(k) or {}).get("verdict") not in v for k, v in ok.items())


def cmd_stage1(a):
    base = Path(a.base).resolve() if a.base else find_base(a.run_dir)
    disc = discover(base, kit=a.kit, record=a.record)
    prior = None
    if a.record:
        try:
            prior = json.loads(Path(a.record).read_text())
        except (OSError, ValueError) as exc:
            print(f"STAGE1 prior record unreadable ({exc}); going on without it")
    rec = stage1_record(disc, a.out, image=a.image, docker=a.docker, name=a.name, prior=prior)
    # FLEET-LOAD 12-06: a scan that DIED (earlyoom, docker error) left no export, and a routed kit with no live process is deleted within
    # minutes.  Retry here, in the same running process that holds the database; a measured FAIL is not retried.
    for n in range(2, int(os.environ.get("OT_STAGE1_TRIES", "3")) + 1):
        if rec["tier"] == "ROUTED" or not stage1_scan_died(rec):
            break
        wait = float(os.environ.get("OT_STAGE1_RETRY_S", "300"))
        print(f"STAGE1 a scan did not finish: try {n} in {wait:.0f} s (routed database held by this process)", flush=True)
        time.sleep(wait)
        rec = stage1_record(disc, a.out, image=a.image, docker=a.docker, name=a.name, prior=prior)
    ss, pgc = rec["checks"]["short_scan"], rec["checks"]["pg_connectivity"]
    print(f"STAGE1 {rec['tier']} {rec['name']} router DRC {rec['checks']['drc']['count']} ({rec['checks']['drc']['source']}), "
          f"short scan {ss.get('verdict')} shorts {ss.get('shorts')}, pg {pgc.get('verdict')}, odb sha256 {str(rec['inputs']['odb_sha256'])[:16]} "
          f"-> {Path(a.out) / 'signoff.json'}")
    for r in rec["reasons"]:
        print(f"  - {r}")
    if rec["tier"] == "ROUTED":
        auto_export_enqueue(Path(a.out) / "signoff.json", rec)
    return 0 if rec["tier"] == "ROUTED" else 3


STAGE2_CAPSULE = "stage2_kit.tar.gz"
_S2C_SKIP_DIRS = re.compile(r"^(run|signoff.*|stage1.*|s2close.*|eco\d*_.*|eco|.*review.*|grt_policy|core_gds|lec.*|__pycache__|hat_snap|orig_logs|merged_gds_drc|objects|\.git|physical_completion|preflight_history)$")
_S2C_SKIP_EXT = (".odb", ".def", ".spef", ".gds", ".oas", ".log", ".rpt", ".png", ".webp", ".svg", ".seg", ".guide", ".tar.gz", ".zst", ".pyc")


def stage2_kit_capsule(kit, out, max_file=96 << 20, max_total=2 << 30):
    """AUTO-CLOSE 12-06: the kit inputs stage 2 needs (config.mk, SDC, Tcl hooks, macro LEF / Liberty, nomcap, setRC) as one small tar next to
    the record, so it travels with the exported routed database and stage 2 can resume from the archive after the kit dir is deleted
    (KV ec8 / ec9: the export held the database and SPEF but no config.mk, a sibling kit had to stand in).  Never the run tree, databases,
    reports or logs.  Never fails the caller: returns the path, or None with one printed line."""
    try:
        import tarfile
        kit = Path(str(kit or ""))
        if not kit.is_dir() or not (kit / "config.mk").is_file():
            return None
        out = Path(out)
        tmp = out.with_name(out.name + ".tmp%d" % os.getpid())
        total = 0
        with tarfile.open(tmp, "w:gz", compresslevel=1) as tf:
            for dp, dn, fn in os.walk(kit):
                dn[:] = sorted(d for d in dn if not _S2C_SKIP_DIRS.match(d) and not os.path.islink(os.path.join(dp, d)))
                for f in sorted(fn):
                    p = os.path.join(dp, f)
                    if f.endswith(_S2C_SKIP_EXT) or os.path.islink(p) or not os.path.isfile(p):
                        continue
                    n = os.path.getsize(p)
                    if n > max_file or total + n > max_total:
                        continue
                    total += n
                    tf.add(p, arcname=os.path.relpath(p, kit), recursive=False)
        os.replace(tmp, out)
        print(f"STAGE2_CAPSULE {out} ({total >> 20} MB of kit inputs)")
        return str(out)
    except Exception as exc:  # the capsule is downstream of the record
        print(f"STAGE2_CAPSULE not written: {exc}")
        return None


def auto_export_scan_mark(rec):
    """SCAN-HOLD 12-18: a record written with OT_AUTO_EXPORT=0 says so in its own bytes, so the drain's host scans (auto_export.py PROBE
    unit(scan_hold=True): the periodic scan, mode scan, and the ROUTED-kit pass, mode stage1, which looks only at a kit's newest stage-1 record) do
    not export it either.  Before, OT_AUTO_EXPORT=0 only kept the record off the spool, and the scan exported it anyway (kv3_pv_v3ne 96 nm re-trim,
    epyc14 .../t96/kv3_pv_v3ne/kit/stage1_bf_20261218_165719, exported 12-18 11:58 PST before its gate).  The marker never holds the spool (the
    lane releases the record by calling auto_export_enqueue on it after its gate, with OT_AUTO_EXPORT unset), the counted list (a record the
    release counter credits is exported) or the evidence backfill of an exported record.  Sign-off records are marked
    too since 12-25: a SIGNED record held back by its lane was open to the host scan (S81-LEAF-TIMING kvi_h, kvi_v).
    Written into the record before it is hashed, so only new records change; existing records are never rewritten."""
    if os.environ.get("OT_AUTO_EXPORT", "1") == "0":
        rec["auto_export"] = dict(scan=False, reason="OT_AUTO_EXPORT=0",
                                  release="the lane enqueues this record (signoff.auto_export_enqueue) after its gate; the host scan never exports it")
    return rec


NOTREAL_RC = 7
_NOTREAL_RX = re.compile(rb"OT_NOTREAL_[A-Za-z0-9_]*")


def notreal_masters(rec):
    """NOTREAL-GATE 12-22 (COORD, review of #768): the OT_NOTREAL_* master names in the BYTES of the record's database (inputs.odb) and of the netlist /
    DEF beside it (6_final.v, 6_final.def): stand-in cells of a START placeholder (start_clk_anchor.py).  Inline, so every kit copy of signoff.py carries it
    (same rule as export_gate.notreal_scan_file).  -> sorted names ([] clean).  FAIL CLOSED (COORD review of #768): the database named by inputs.odb
    that is not there, or a database / netlist / DEF that is compressed (its bytes cannot show a master name), is reported as 'UNSCANNED: ...'
    -- never skipped as clean.  A record with no inputs.odb at all has no database to scan."""
    odb = (rec.get("inputs") or {}).get("odb")
    if not odb:
        return []
    d = Path(odb).parent
    found = set()
    if not Path(odb).is_file():
        found.add("UNSCANNED: database %s is not a readable file" % odb)
    for q in (Path(odb), d / "6_final.v", d / "6_final.def"):
        for ext in (".gz", ".zst", ".xz", ".bz2"):        # a compressed twin beside the plain name: what is exported may be that one
            if q.with_name(q.name + ext).exists():
                found.add("UNSCANNED: %s is compressed" % (q.name + ext))
        if not q.is_file():
            continue
        tail = b""
        with open(q, "rb") as fh:
            head = fh.read(10)
            fh.seek(0)
            if head[:2] == b"\x1f\x8b" or head[:4] == b"\x28\xb5\x2f\xfd" \
                    or head[:6] == b"\xfd7zXZ\x00" or (head[:3] == b"BZh" and head[3:4] in (b"1", b"2", b"3", b"4", b"5", b"6", b"7", b"8", b"9") and head[4:10] == b"1AY&SY") or head[:4] == b"PK\x03\x04":
                found.add("UNSCANNED: %s is compressed" % q.name)
                continue
            for b in iter(lambda: fh.read(1 << 22), b""):
                w = tail + b
                found.update(m.group(0).decode() for m in _NOTREAL_RX.finditer(w))
                tail = w[-160:]
    return sorted(n for n in found if not any(m != n and m.startswith(n) for m in found))


def carry_do_not_count(report, rec):
    """COUNT 12-25: a kit with DO_NOT_COUNT_PLAN_ERRORS passes its markers on to a report folder outside the kit, where the export and the
    counter look.  -> True when the kit is marked.  Only that marker counts: a lone DO_NOT_COUNT in a kit keeps its old meaning."""
    kit = (rec.get("inputs") or {}).get("kit")
    if not kit or not (Path(kit) / "DO_NOT_COUNT_PLAN_ERRORS").is_file():
        return False
    for name in ("DO_NOT_COUNT_PLAN_ERRORS", "DO_NOT_COUNT"):
        src, dst = Path(kit) / name, Path(report) / name
        if src.is_file() and not dst.exists():
            try:
                dst.write_text(src.read_text(errors="replace"))
            except OSError as exc:
                print(f"DO_NOT_COUNT marker not copied to {dst}: {exc}")
    return True


def auto_export_enqueue(signoff, rec):
    """AUTO-EXPORT-1118 (OWNER r711): an R-MINIMAL SIGNED record is spooled for the hub export to AGIdock + rtx-pro
    (tools/autopilot/auto_export.py drain).  Inline, not a bundle import, so every kit copy of signoff.py carries it.
    One small file in ~/.local/state/ot-auto-export/spool/; never fails or changes the sign-off.  OT_AUTO_EXPORT=0
    turns off the hook. A DO_NOT_COUNT file in the report directory or its parent also excludes a private report
    from archive discovery, except the Codex private-canary marker of a database lifted in lanes/CODEX-DNC-LIFT.tsv
    (codex_lift.py). OT_EXPORT_DIE / OT_EXPORT_ELEMENT / OT_EXPORT_KIND are INDEX hints."""
    try:
        if carry_do_not_count(Path(signoff).parent, rec):       # marked kit: never spooled, also when the report lies outside the kit
            return None
        if notreal_masters(rec):          # NOTREAL-GATE 12-22: placeholder masters in the database: never spooled, whatever the verdict says
            return None
        # COUNT-11 12-03: a record whose only open item is the counter-gated merged-GDS DRC is spooled too (auto_export judges it again);
        # before, every macro block waited for the 6-hourly scan to be exported at all.
        why = rec.get("reasons") or []
        mgd_only = rec.get("verdict") == "NOT SIGNED" and why and all(str(r).startswith("merged_gds_drc: NOT RUN") for r in why)
        stage1 = rec.get("profile") == STAGE1_PROFILE and rec.get("tier") == "ROUTED"     # STAGE1-PROFILE: a routed stage-1 record is spooled as tier ROUTED
        if os.environ.get("OT_AUTO_EXPORT", "1") == "0" or not (stage1 or (rec.get("profile") == "minimal" and (rec.get("verdict") == "SIGNED" or mgd_only))):
            return None
        if "PYTEST_CURRENT_TEST" in os.environ and not os.environ.get("OT_AUTO_EXPORT_SPOOL"):
            return None
        import socket
        signoff = os.path.realpath(str(signoff))
        report = Path(signoff).parent
        codex_lift = None
        if any((d / "DO_NOT_COUNT_PLAN_ERRORS").is_file() for d in (report, report.parent, report.parent.parent)):
            return None                      # PLAN-SCOPE 12-24: plan errors were set aside for this kit; never spooled, never lifted
        if any((d / "DO_NOT_COUNT").is_file() for d in (report, report.parent)):
            # EXPORT-NOW 12-15 (OWNER 12-13 "yes, lift every codex unit"): a Codex private-canary marker no longer excludes a record whose
            # database sha256 is in lanes/CODEX-DNC-LIFT.tsv (tools/die_plan/codex_lift.py, the one reader).  Any other marker still does,
            # and so does a kit copy without the module.
            try:
                import codex_lift as _CL
                hit = _CL.codex_lift_hit(str(report), rec, _CL.read_lift())
            except ImportError:
                hit = None
            if not hit:
                return None
            codex_lift = {k: hit.get(k) for k in ("db_sha", "unit", "ref", "file", "line", "markers")}
            print(f"AUTO_EXPORT Codex DO_NOT_COUNT lifted: {_CL.citation(hit)}")
        sha = hashlib.sha256(Path(signoff).read_bytes()).hexdigest()
        # EXPORT-GATE 12-12 (COORD): lanes/EXPORT-HOLD.tsv (hub; a host copy in ~/.local/state/ot-auto-export/EXPORT-HOLD.tsv or $OT_EXPORT_HOLD) names records
        # (sha256 prefix) and "signed-db:<db sha prefix>" databases that must not be spooled until the owner rules.  Same reader as auto_export.export_hold.
        _dbsha = (rec.get("inputs") or {}).get("odb_sha256") or (((rec.get("checks") or {}).get("short_scan") or rec.get("short_scan") or {}).get("odb_sha256"))
        for _hp in (os.environ.get("OT_EXPORT_HOLD"), os.path.expanduser("~/coord/lanes/EXPORT-HOLD.tsv"), os.path.expanduser("~/.local/state/ot-auto-export/EXPORT-HOLD.tsv")):
            try:
                _held = [ln.split("\t")[0].strip() for ln in open(_hp) if ln.strip() and not ln.startswith("#")] if _hp else []
            except OSError:
                continue
            for _x in _held:
                if (_x.startswith("signed-db:") and rec.get("verdict") == "SIGNED" and isinstance(_dbsha, str) and len(_x) > 14 and _dbsha.startswith(_x[10:])) \
                        or (not _x.startswith("signed-db:") and len(_x) >= 12 and sha.startswith(_x)):
                    print(f"AUTO_EXPORT held by {_hp} ({_x[:24]}): not queued")
                    return None
        stage2_kit_capsule((rec.get("inputs") or {}).get("kit"), report / STAGE2_CAPSULE)
        spool = os.environ.get("OT_AUTO_EXPORT_SPOOL") or os.path.expanduser("~/.local/state/ot-auto-export/spool")
        os.makedirs(spool, exist_ok=True)
        row = dict(schema="opentallas.auto_export.spool.v1", signoff=signoff, record=sha, host=socket.gethostname(),
                   name=rec.get("name"), generated=rec.get("generated"), queued=datetime.datetime.now().astimezone().isoformat(),
                   die=os.environ.get("OT_EXPORT_DIE") or None, element=os.environ.get("OT_EXPORT_ELEMENT") or None,
                   kind=os.environ.get("OT_EXPORT_KIND") or None)
        if codex_lift:                 # audit: the spool row says the record was queued under the Codex lift (the drain re-checks it)
            row["codex_lift"] = codex_lift
        p = os.path.join(spool, sha[:16] + ".json")
        # A later hook may refresh a path but must not erase an explicit
        # enqueue correction. Lock the same directory as auto_export.enqueue.
        import fcntl
        fd = os.open(spool, os.O_RDONLY | os.O_DIRECTORY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            try:
                pending = json.loads(Path(p).read_text())
            except FileNotFoundError:
                pending = None
            if pending is not None:
                if pending.get("record") != sha:
                    raise ValueError("pending spool record differs at " + p)
                for field in ("die", "element", "kind", "supersede_die", "regate_supersede", "queued"):
                    if pending.get(field):
                        row[field] = pending[field]
            tmp = "%s.tmp%d" % (p, os.getpid())
            Path(tmp).write_text(json.dumps(row))
            os.replace(tmp, p)
        finally:
            os.close(fd)
        print(f"AUTO_EXPORT queued {p}")
        return p
    except Exception as exc:  # the export is downstream; a spool problem never touches the verdict
        print(f"AUTO_EXPORT not queued: {exc}")
        return None


def _git_head():
    try:
        return subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True,
                                       stderr=subprocess.DEVNULL).strip()
    except Exception:
        return None


def refresh_clock_coverage(record_path, flow_tag=None, write=False):
    """NOMCAP-MAP (FLOW-OPS-R2 11-21): re-derive corners.<c>.clock_endpoint_coverage of a FINISHED sign-off record from
    its own per-corner libraries.json receipt and recorded clock endpoint masters (no STA re-run; same sha-bound
    inputs), then re-evaluate the record.  For records whose coverage read UNAVAILABLE only because the r708 /nomcap
    container path had no host mapping.  write=True keeps the old record as signoff.json.pre_cov_refresh."""
    rp = Path(record_path)
    rec = json.loads(rp.read_text())
    inputs = rec.get("inputs") or {}
    if inputs.get("kit"):
        disc = {"kit": inputs["kit"]}
    elif inputs.get("library_config"):
        disc = {"library_config": inputs["library_config"]}
    else:
        raise ValueError(f"{rp}: inputs name no kit or library_config")
    tag = flow_tag or os.environ.get(FLOW_TAG_ENV) or None
    changed = {}
    for c, cj in sorted((rec.get("corners") or {}).items()):
        if not isinstance(cj, dict) or not cj.get("done"):
            continue
        receipt = rp.parent / c / "libraries.json"
        old = cj.get("clock_endpoint_coverage") or {}
        new = consumed_clock_model_coverage(receipt, disc, cj.get("clock_endpoint_masters"),
                                            cj.get("clock_endpoint_mapping_errors"), flow_tag=tag)
        cj["clock_endpoint_coverage"] = new
        changed[c] = dict(before=old.get("status"), after=new.get("status"), verdict=new.get("verdict"),
                          reason=new.get("reason"))
    before = rec.get("verdict"), ((rec.get("checks") or {}).get("clock") or {}).get("verdict")
    evaluate(rec)
    rec["clock_coverage_refresh"] = dict(writer="tools/die_plan/signoff.py refresh-coverage", tool_commit=_git_head(),
                                         flow_tag=tag, corners=changed, verdict_before=before[0],
                                         clock_before=before[1], when=datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z"),
                                         rule="NOMCAP-MAP: coverage re-derived from the record's own receipts, no STA re-run")
    if write:
        bak = rp.with_name(rp.name + ".pre_cov_refresh")
        if not bak.exists():
            shutil.copy2(rp, bak)
        tmp = rp.with_name(rp.name + ".tmp")
        tmp.write_text(json.dumps(rec, indent=1) + "\n")
        os.replace(tmp, rp)
        for c in changed:
            cp = rp.parent / c / "corner.json"
            if cp.is_file():
                cr = json.loads(cp.read_text())
                cr["clock_endpoint_coverage"] = rec["corners"][c]["clock_endpoint_coverage"]
                ct = cp.with_name("corner.json.tmp")
                ct.write_text(json.dumps(cr, indent=1) + "\n")
                os.replace(ct, cp)
    return rec, changed


def cmd_refresh_coverage(a):
    rec, changed = refresh_clock_coverage(a.record, a.flow_tag, write=a.write)
    for c, v in changed.items():
        print(f"COVERAGE {c}: {v['before']} -> {v['after']} ({v['verdict']}){' ' + v['reason'] if v.get('reason') else ''}")
    print("SIGNOFF " + summary_line(rec) + ("" if a.write else " (dry: record not written; --write)"))
    clock = ((rec.get("checks") or {}).get("clock") or {}).get("verdict")
    print(f"CLOCK_GATE {clock}")
    return 0 if rec["verdict"] == "SIGNED" else 1


def rescore_check_setup(rec, record_path, kit=None):
    """UNCONST-IN-HARDVIEW: re-derive each done corner's check_setup counts from its own sta.log (<record dir>/<corner>/sta.log) with
    the signed hard-core exclusion, no STA re-run.  -> {corner: (before, after)} of the unconstrained count where it changed"""
    changed = {}
    base = Path(record_path).resolve().parent
    kit = kit or ((rec.get("discover") or {}).get("kit") if isinstance(rec.get("discover"), dict) else None) or rec.get("kit") \
        or str(base.parent)
    hard = signed_hard_instances(kit)
    if not hard:
        return changed
    for c, x in (rec.get("corners") or {}).items():
        lg = base / c / "sta.log"
        if not (isinstance(x, dict) and x.get("done") and lg.is_file()):
            continue
        parsed = parse_session(lg.read_text(errors="replace"))
        kv = parsed["kv"]
        ftd = (kv.get("FT_DIE_TIMED") or "").split()
        cs = check_setup_counts(parsed["blocks"].get("CHECK_SETUP", ""), ftd[ftd.index("out") + 1:] if "out" in ftd else [],
                                parsed.get("static_strap_endpoints", []), hard)
        before = (x.get("check_setup") or {}).get("unconstrained")
        if cs.get("unconstrained") != before:
            x["check_setup"] = cs
            changed[c] = (before, cs.get("unconstrained"))
    return changed


def cmd_verdict(a):
    rec = json.loads(Path(a.record).read_text())
    if getattr(a, "rescore_unconstrained", False):
        for c, (b, n) in rescore_check_setup(rec, a.record, getattr(a, "kit", None)).items():
            print(f"RESCORE {c} unconstrained {b} -> {n} (UNCONST-IN-HARDVIEW: endpoints under SIGNED hard-core views)")
    evaluate(rec, a.insertion_target)
    if getattr(a, "rescore_unconstrained", False) and getattr(a, "write", False):
        Path(a.record).write_text(json.dumps(rec, indent=1) + "\n")
    if getattr(a, "rejudge", False) and getattr(a, "write", False):
        # P-MERGED-GDS-NOT-RUN 11-26: re-evaluate the SAME recorded measurements with the current tool (no STA, no corner data touched) and store
        # the result with its provenance; the record before the rewrite is kept beside it as <record>.before-rejudge.
        import shutil, time as _t
        shutil.copyfile(a.record, str(a.record) + ".before-rejudge")
        rec["rejudged"] = dict(by="signoff.py verdict --rejudge --write", at=_t.strftime("%Y-%m-%dT%H:%M:%S%z"), note=getattr(a, "rejudge_note", None) or "same measurements, current tool")
        Path(a.record).write_text(json.dumps(rec, indent=1) + "\n")
    print("SIGNOFF " + summary_line(rec))
    for r in rec["reasons"]:
        print(f"  - {r}")
    # read-only unless --write: a verdict on a record this run did not produce (database on another host, an old record) must never rewrite the file
    return export_gate_rc(rec, a.record, 0 if rec["verdict"] == "SIGNED" else 1, write=bool(getattr(a, "write", False)))


REBOUND_NOTE = "REBOUND, timing not repeated"


def rebind_lib_host(path, kit=None):
    """host file of a library path a record names (the corner receipt holds container paths): a host path as is, /work/nomcap/X or /nomcap/X in nomcap_dir(),
    a kit-relative /kit or /work/kit path in the kit dir, and any other /work path there too (a kitless.py session mounts its kit at /work); None when it lives in the ORFS image (checked by image id) or cannot be found"""
    path = str(path or "")
    if os.path.isfile(path) and not path.startswith("/OpenROAD-flow-scripts/"):
        return Path(path)
    nd = nomcap_dir()
    if path.startswith(("/work/nomcap/", "/nomcap/")) and nd is not None and (nd / Path(path).name).is_file():
        return nd / Path(path).name
    for pre in ("/work/kit/", "/kit/", "/work/"):
        if kit and path.startswith(pre) and (Path(kit) / path[len(pre):]).is_file():
            return Path(kit) / path[len(pre):]
    return None


def rebind_refusals(old, disc, image=None):
    """OWNER/COORD 12-23 (HEAD-DRC-FIX): why `old` (a finished record whose route binding came late) may NOT be rebound to a receipt now; [] = it may.
    Every sha the record carries (odb, SDC, each corner's libraries) must equal the file hashed now; a missing sha, a file that cannot be hashed,
    an unfinished or refused run, a SPEF (the record holds no sha of it) and an already rebound record all refuse.  The libraries inside the ORFS image
    are covered by the image id of the record."""
    why = []
    inp, corners = old.get("inputs") or {}, old.get("corners") or {}
    if old.get("rebound"):
        why.append("the record is itself a rebound record")
    if not corners or not all((c or {}).get("done") for c in corners.values()):
        why.append("a corner session did not finish (refused or incomplete run): timing is not complete")
    if ((old.get("route") or {}).get("binding") or {}).get("state") in ROUTE_VERIFIED:
        why.append("the record is already bound to a receipt")
    try:
        osha, nsha = inp.get("odb_sha256"), _sha_file(disc["odb"])
    except (OSError, KeyError, TypeError):
        osha, nsha = None, None
    if not osha or osha != nsha:
        why.append("odb sha256 differs or is missing (record %s, file now %s)" % (str(osha)[:12], str(nsha)[:12]))
    try:
        ssha, nsdc = (old.get("sdc_file") or {}).get("sha256"), _sha_file(disc["sdc"])
    except (OSError, KeyError, TypeError):
        ssha, nsdc = None, None
    if not ssha or ssha != nsdc:
        why.append("SDC sha256 differs or is missing (record %s, file now %s)" % (str(ssha)[:12], str(nsdc)[:12]))
    if disc.get("spef") or (Path(disc["base"]) / "6_final.spef").is_file():
        why.append("a SPEF is read by the timing sessions and the record carries no sha256 of it")
    lf = old.get("library_files") or {}
    image_libs = 0
    for c in corners:
        for e in (lf.get(c) or [None]):
            if not e or not e.get("sha256"):
                why.append("library sha256 missing for corner %s" % c)
                break
            host = rebind_lib_host(e.get("path"), disc.get("kit"))
            if host is None:
                image_libs += str(e.get("path")).startswith("/OpenROAD-flow-scripts/")
                if not str(e.get("path")).startswith("/OpenROAD-flow-scripts/"):
                    why.append("library %s cannot be hashed now" % e.get("path"))
            elif _sha_file(host) != e["sha256"]:
                why.append("library sha256 differs: %s" % e.get("path"))
    if image_libs:
        oid, nid = (old.get("orfs_image") or {}).get("id"), (image_record(image) if image else {}).get("id")
        if not oid or oid != nid:
            why.append("ORFS image id differs or is missing (record %s, now %s): its libraries cannot be shown equal" % (oid, nid))
    return why


def rebind_route_refusals(binding, old):
    """the receipt must be a verified binding of the SAME database with router DRC 0"""
    why = []
    if (binding or {}).get("state") not in ROUTE_VERIFIED:
        why.append("no verified receipt for this database (%s)" % route_warn(binding or {}))
    elif binding.get("odb_sha256") != (old.get("inputs") or {}).get("odb_sha256"):
        why.append("the receipt names another odb sha256 (%s)" % str(binding.get("odb_sha256"))[:12])
    elif binding.get("drc") != 0:
        why.append("the receipt has DRC %s, not 0" % binding.get("drc"))
    return why


def cmd_rebind(a):
    """REBIND 12-23 (COORD, HEAD-DRC-FIX): bind a finished record to the route_bind receipt that arrived after its timing, without timing again."""
    rpath = Path(a.record).resolve()
    out = Path(a.out).resolve()
    if out == rpath.parent or (out / "signoff.json").exists():
        raise SystemExit("rebind: --out must be a new directory (the old record is never overwritten)")
    old_bytes = rpath.read_bytes()
    old = json.loads(old_bytes)
    base = Path(a.base).resolve()
    disc = discover(base, kit=a.kit, sdc=a.sdc)
    lint_side, lint_why = lint_errors_side_file(old, rpath.parent)
    why = rebind_refusals(old, disc, a.image) + ([lint_why] if lint_why else [])
    if why:
        print("REBIND REFUSED: " + "; ".join(why))
        return 4
    osha = old["inputs"]["odb_sha256"]
    out.mkdir(parents=True)
    route = bind_route(disc, route_counts(disc), out, a.image, a.docker, osha)
    why = rebind_route_refusals(route.get("binding"), old)
    if why:
        print("REBIND REFUSED: " + "; ".join(why))
        shutil.rmtree(out, ignore_errors=True)       # the directory this call created for bind_route's scratch: no record is left behind on a refusal
        return 4
    rec = json.loads(old_bytes)
    if lint_side is not None:
        shutil.copyfile(lint_side, out / lint_side.name)          # the new record names the same side file
    rec["route"] = route
    if a.insertion_target is None and disc.get("sdc_lint_ctx"):
        a.insertion_target = float(json.loads(Path(disc["sdc_lint_ctx"]).read_text())["insertion_ps"])
    evaluate(rec, a.insertion_target)
    rec["rebound"] = dict(note=REBOUND_NOTE, from_record=str(rpath), from_sha256=hashlib.sha256(old_bytes).hexdigest(),
                          receipt=str(base / "route_binding.json"), receipt_state=route["binding"].get("state"), odb_sha256=osha,
                          by="signoff.py rebind", tool_commit=_git_head(), at=datetime.datetime.now().astimezone().isoformat(timespec="seconds"))
    auto_export_scan_mark(rec)
    (out / "signoff.json").write_text(json.dumps(rec, indent=1) + "\n")
    auto_export_enqueue(out / "signoff.json", rec)
    print("SIGNOFF " + summary_line(rec) + "  [%s]" % REBOUND_NOTE)
    for r in rec["reasons"]:
        print(f"  - {r}")
    return export_gate_rc(rec, out / "signoff.json", 0 if rec["verdict"] == "SIGNED" else 1)


def verify_lint_block(rec):
    """-> list of reasons a record's sdc_lint block does not show which SDC and which ports it judged (empty = it does)."""
    blk = (rec.get("checks") or {}).get("sdc_lint") or rec.get("sdc_lint") or {}
    why = []
    if not blk:
        return ["no sdc_lint block"]
    if "donor" in str(blk.get("insertion_ps_source") or "") or "donor" in str(blk.get("mode") or ""):
        why.append("lint context is a donor's (foreign file)")
    if not blk.get("sdc_sha256"):
        why.append("no sdc_sha256: the SDC the lint judged is not recorded")
    elif blk.get("sdc") and Path(blk["sdc"]).is_file() and hashlib.sha256(Path(blk["sdc"]).read_bytes()).hexdigest() != blk["sdc_sha256"]:
        why.append("sdc_sha256 differs from the sha256 of the SDC file now at blk.sdc")
    if not blk.get("ports_sha256"):
        why.append("no ports_sha256")
    elif blk.get("lint_ports_sha256") and blk["lint_ports_sha256"] != blk["ports_sha256"] and blk.get("verdict") == "PASS" and blk.get("n_foreign_ports") != 0:
        why.append(f"lint_ports_sha256 differs from the database ports_sha256 on a PASS and n_foreign_ports is {blk.get('n_foreign_ports', 'not recorded')}")
    if blk.get("lint_ports_sha256") and blk.get("lint_context") and Path(blk["lint_context"]).is_file():
        try:
            now = ports_digest(json.loads(Path(blk["lint_context"]).read_text()))
        except (OSError, ValueError, AttributeError, TypeError) as e:
            now = f"unreadable: {type(e).__name__}"
        if now != blk["lint_ports_sha256"]:
            why.append(f"lint_ports_sha256 differs from the ports of the lint context now at {blk['lint_context']} ({now[:24]})")
    return why


def _load_ports(path):
    d = json.loads(Path(path).read_text())
    if all(k in d for k in PORT_KEYS):
        return {k: d[k] for k in PORT_KEYS}
    for x in (d.get("corners") or {}).values():
        if x.get("done") and all(k in x for k in PORT_KEYS):
            return {k: x[k] for k in PORT_KEYS}
    raise SystemExit(f"{path}: no clock_ports/inputs/outputs")


def cmd_relint(a):
    if a.verify:
        why = verify_lint_block(json.loads(Path(a.verify).read_text()))
        print(json.dumps(dict(record=a.verify, ok=not why, reasons=why), indent=1))
        return 0 if not why else 1
    if not (a.sdc and a.ports and a.out):
        raise SystemExit("relint needs --sdc --ports --out (or --verify RECORD)")
    disc = dict(sdc=a.sdc, sdc_source="relint", **({"sdc_lint_ctx": a.ctx} if a.ctx else {}))
    res = run_sdc_lint(disc, _load_ports(a.ports), a.margin_policy)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(f"relint {res['verdict']} n_errors {res.get('n_errors')} sdc_sha256 {res.get('sdc_sha256', '')[:12]} ports_sha256 {res.get('ports_sha256', '')[:12]}")
    return 0 if res["verdict"] == "PASS" else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    g = r.add_mutually_exclusive_group(required=True)
    g.add_argument("--run-dir")
    g.add_argument("--base")
    r.add_argument("--kit")
    r.add_argument("--library-config", help="Explicit exact ORFS library config for no-kit runs; macro paths resolve under its directory")
    r.add_argument("--sdc")
    r.add_argument("--record")
    r.add_argument("--name")
    r.add_argument("--out", required=True)
    r.add_argument("--corners", default=",".join(CORNERS))
    r.add_argument("--image", default=IMAGE)
    r.add_argument("--docker", default=DOCKER_DEFAULT)
    r.add_argument("--insertion-target", type=float)
    r.add_argument("--ff-vclk", choices=("auto",) + VCLK_MODES, default="auto",
                   help="IO virtual-clock reference: auto = rebind when the kit carries a per-corner insertion "
                        "binding (FLOW 10-25), else sdc; pin-flop-mean = opt-in FF-only measured reference")
    r.add_argument("--tt-vclk", choices=("auto", "sdc", "rebind"), default="auto",
                   help="TT IO virtual-clock reference: auto = rebind to the routed TT pin-register mean for a "
                        "hard_core_latency contract kit (COORD 11-08), else the kit SDC; sdc = always the kit SDC; rebind = explicit for any kit "
                        "(needs --tt-vclk-contract)")
    r.add_argument("--tt-vclk-contract", help="source of an explicit --tt-vclk rebind (the record whose TT numbers it reproduces)")
    r.add_argument("--ff-vclk-contract", help="source-pinned measured core clock contract authorizing the FF reference")
    r.add_argument("--ff-bound-ps", type=float,
                   help="bound-ff: declared FF IO insertion (ps) for an already-routed core kit whose sdc_lint ctx has no "
                        "insertion_ff_ps; requires --ff-vclk bound-ff and --ff-vclk-contract naming its source")
    r.add_argument("--parent-boundary-instance", action="append", default=[],
                   help="Exact actual histogram instance to retain before clock-reference dedup; no wildcards")
    r.add_argument("--parent-boundary-std-query-limit", type=int, default=0,
                   help="Opt-in bounded original-STD path queries for selected histogram interfaces;0 records no slack")
    r.add_argument("--retain-child-clock-witness", action="store_true",
                   help="Passively retain native TT/FF clock graph in these existing sessions; no coverage waiver")
    r.add_argument("--dry", action="store_true")
    r.add_argument("--flow-tag", help="released flow tag of this sign-off (default $OT_FLOW_TAG; resign.py sets it): "
                   "unexpanded child ETMs count when each is its signed child's export at the same tag")
    r.add_argument("--margin-policy", choices=_SL.MARGIN_POLICIES, default=None,
                   help="sign-off margin policy: nominal (default, OWNER 12.24b/c: setup clock uncertainty 0 applied "
                        "in-session, hold 25 unchanged) | legacy (SDC setup 60 / hold 25 as written; A/B and margin "
                        "reports only).  Default: env OT_MARGIN_POLICY, else nominal")
    r.add_argument("--droop-check", action="store_true",
                   help="12.4a b2 INFO: also re-time TT setup at the 0.665 V droop (data_droop.py class derate); "
                        "recorded as info_droop665, never a reason (cores with TT setup slack < 25 ps)")
    s1 = sub.add_parser("stage1", help="STAGE1-PROFILE: stage-1 record (router DRC count + all-layer short scan + PG connectivity) of a routed "
                        "database, spooled for the tier ROUTED export; also the backfill of a record without scan / PG (--record)")
    g1 = s1.add_mutually_exclusive_group(required=True)
    g1.add_argument("--run-dir")
    g1.add_argument("--base")
    s1.add_argument("--kit")
    s1.add_argument("--record", help="prior sign-off record of the same database (backfill: name and DRC count are carried)")
    s1.add_argument("--name")
    s1.add_argument("--out", required=True)
    s1.add_argument("--image", default=IMAGE)
    s1.add_argument("--docker", default=DOCKER_DEFAULT)
    rl = sub.add_parser("relint", help="LINT-OWN 12-24: re-run ONLY the sdc_lint of a unit (SDC + kit sdc_lint.json + the database port list, no STA): writes the lint block with sdc_sha256 / "
                                       "ports_sha256 / lint_ports_sha256; a context that names ports the database lacks is FAIL 'donor'.  --verify RECORD instead checks an existing record's lint block")
    rl.add_argument("--sdc")
    rl.add_argument("--ctx", help="the kit's sdc_lint.json (omit: derived context from the database ports)")
    rl.add_argument("--ports", help="the database ports: a ports json (clock_ports/inputs/outputs) or a sign-off record (the first finished corner)")
    rl.add_argument("--out")
    rl.add_argument("--margin-policy", choices=_SL.MARGIN_POLICIES, default=None)
    rl.add_argument("--verify", metavar="RECORD", help="check the lint block of an existing sign-off record: sha of its SDC file, a lint_ports_sha256, no donor label")
    rb = sub.add_parser("rebind", help="bind a finished record to the route_bind receipt that arrived after its timing (no timing repeated; "
                        "refuses on any sha difference or missing sha); writes a NEW record, never the old one")
    rb.add_argument("--record", required=True)
    rb.add_argument("--base", required=True, help="the database dir holding 6_final.odb and the receipt (route_binding.json)")
    rb.add_argument("--kit")
    rb.add_argument("--sdc")
    rb.add_argument("--out", required=True)
    rb.add_argument("--insertion-target", type=float)
    rb.add_argument("--image", default=IMAGE)
    rb.add_argument("--docker", default=DOCKER_DEFAULT)
    v = sub.add_parser("verdict")
    v.add_argument("record")
    v.add_argument("--insertion-target", type=float)
    v.add_argument("--rescore-unconstrained", action="store_true", help="UNCONST-IN-HARDVIEW: re-count check_setup from each corner sta.log "
                   "with endpoints under SIGNED hard-core views excluded (no STA re-run); --write stores the record")
    v.add_argument("--kit", help="kit dir (default: the record dir parent)")
    v.add_argument("--write", action="store_true")
    v.add_argument("--rejudge", action="store_true", help="with --write: store the re-evaluated verdict of the same recorded measurements (provenance in rec['rejudged'])")
    v.add_argument("--rejudge-note")
    rc_ = sub.add_parser("refresh-coverage", help="re-derive child-flop clock coverage of a finished record from its own "
                         "receipts (NOMCAP-MAP) and re-evaluate; --write to store")
    rc_.add_argument("record")
    rc_.add_argument("--flow-tag", help="released flow tag the sign-off ran at (default $OT_FLOW_TAG)")
    rc_.add_argument("--write", action="store_true")
    lc = sub.add_parser("lec-check", help="OT_LEC_SUPERSET_VEC obligation of one kit's LEC receipts (exit 0 PASS / "
                                         "no obligation, 1 FAIL)")
    lc.add_argument("kit")
    b = sub.add_parser("bundle", help="Copy the complete standalone signoff tool bundle")
    b.add_argument("out")
    b.add_argument("--with", dest="extra", action="append", default=[],
                   help="Additional kit hook with its standalone helper dependencies (repeatable)")
    a = ap.parse_args(argv)
    if a.cmd == "lec-check":
        lp = lec_superset_problems(kit_lec_receipts(a.kit))
        print("LEC_SUPERSET " + ("NONE (no receipt used OT_LEC_SUPERSET_VEC)" if lp is None else
                                 ("PASS" if not lp else "FAIL")))
        for x in lp or ():
            print(f"  - {x}")
        return 1 if lp else 0
    if a.cmd == "refresh-coverage":
        return cmd_refresh_coverage(a)
    if a.cmd == "relint":
        return cmd_relint(a)
    if a.cmd == "rebind":
        return cmd_rebind(a)
    if a.cmd == "stage1":
        return cmd_stage1(a)
    if a.cmd == "bundle":
        print("SIGNOFF_BUNDLE " + " ".join(copy_signoff_bundle(a.out, extra=a.extra)))
        return 0
    if a.cmd == "run" and a.flow_tag:
        os.environ[FLOW_TAG_ENV] = a.flow_tag
    if a.cmd == "run" and a.ff_bound_ps is not None and a.ff_vclk != "bound-ff":
        ap.error("--ff-bound-ps requires --ff-vclk bound-ff")
    if a.cmd == "run" and a.ff_bound_ps is not None and not (a.ff_vclk_contract or "").strip():
        ap.error("--ff-bound-ps requires --ff-vclk-contract (source of the declared FF insertion)")
    if a.cmd == "run" and a.tt_vclk == "rebind" and not (a.tt_vclk_contract or "").strip():
        ap.error("--tt-vclk rebind requires --tt-vclk-contract")
    if a.cmd == "run" and a.ff_vclk == "pin-flop-mean" and not (a.ff_vclk_contract or "").strip():
        ap.error("--ff-vclk pin-flop-mean requires --ff-vclk-contract (measured core clock contract)")
    return cmd_run(a) if a.cmd == "run" else cmd_verdict(a)


if __name__ == "__main__":
    sys.exit(main())
