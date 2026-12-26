"""Partition physical kits (TOPDOWN-PLAN step 3b) and the die assembly kit (step 3d) from die_plan.json.

    python3 tools/die_plan/gen.py phys PLAN.json --out DIR [--rtl-root REPO] [--types t1,t2] [--util U]
    python3 tools/die_plan/gen.py assembly PLAN.json --out DIR --views VIEWDIR

Partition kit DIR/<type>/ (a self-contained ORFS design: mount it at /work, `make DESIGN_CONFIG=/work/config.mk`):
  config.mk     DIE_AREA = the exact plan outline; CORE_AREA inset by CORE_MARGIN_UM (row/site aligned); signals
                M2..partition_signal_max; IO_CONSTRAINTS = io.tcl; PDN_TCL = pdn.tcl; sources copied into rtl/.
  io.tcl        one place_pin per pin bit at the EXACT plan coordinate and layer (schema.pin_positions of the port
                bound to the bus, converted to the type frame).  clk / arst_n are interior pins at the type's clock /
                reset tap (layer CLK_PIN_LAYER, the top partition layer) where the die spine drops onto them.
  pdn.tcl       M1/M2 follow-pins (0.54 pitch), M5/M6 stripes and M7 stripes exported as pins, every pitch dividing the
                die grid (8.64 um) with symmetric offsets: in every R0/MX/MY/R180 instance the stripes sit at the same
                die coordinates, so the die PG (M8/M9 straps, assembly kit) is continuous across abutment.
  constraint.sdc  clk at the plan period; IO relative to a virtual clock with source latency = the clock insertion
                budget (250 ps): a neighbour's boundary flop has the budgeted insertion by contract.  Input / output
                delay = IO_BUDGET x period (0.2 T, the repo's die-context default).
  budget.json   the partition's contract: outline, pins, insertion target +/- tolerance, pin-to-register p90 limit.
Assembly kit DIR/die/: the die top (gen_rtl.die_top), partitions as macros at their exact origin/orient (halo 0),
no standard cells besides the die top's own (none), PDN = die.pg grid on M8/M9 strapping the partitions' M7 pins,
routing of the clock spine and the abutment nets only, then a die STA script over the partitions' routed netlists +
SPEF (sta_die.tcl): timing paths through the face boundary flops.
"""
import bisect
import hashlib as _hashlib
import gzip
import json
import math
import os
import re
import shutil
import sys
from pathlib import Path

import cores as _CR
import bound_macro_paths as BMP
import schema as S
from kit_fit import CORE_MARGIN_UM, kit_core_area
import taps as T
import clock_htree as CH
from schema import DIE_PART



# AB-CONSUMED-1122 (COORD: H9R0-R4 kit C refused although OT_GRT_CONG_ITERS=50 was written as GLOBAL_ROUTE_ARGS ... -congestion_iterations 50):
# gen env knobs this generator TRANSLATES into other config.mk lines (ORFS args) -> the regex of the line it writes ({v} = the knob value,
# re-escaped) and the values that write no line on purpose (the default).  env_provenance.py reads this literal (ast, no import) and
# accepts an A/B key whose translated line is in config.mk; a knob listed here whose line is missing is a real drop.  A knob translated
# into a new config line must be added here.
ENV_CONFIG_FORMS = {
    "OT_GRT_CONG_ITERS": {"re": r"^\s*export\s+GLOBAL_ROUTE_ARGS\s*=.*\s-congestion_iterations\s+{v}(\s|$)", "noop": ["0", "30"]},
    "OT_GRT_ALLOW_CONGESTION": {"re": r"^\s*export\s+GLOBAL_ROUTE_ARGS\s*=.*\s-allow_congestion(\s|$)", "noop": []},
    "OT_SYNTH_ARGS": {"re": r"^\s*export\s+SYNTH_ARGS\s*=", "noop": []},
    # config.mk gets the :g form of the value (0.30 -> 0.3), so the consumed check compares the normalised value ("norm": "g")
    "OT_PLACE_DENSITY": {"re": r"^\s*export\s+PLACE_DENSITY\s*=\s*{v}\s*$", "noop": [], "norm": "g"},
}



GRT_CONG_ITERS = 10


def name_core_databases(kd, core_views, base):
    """SIGNOFF-INTEG 12-03: macros/<master>.odb.sha for every core view whose staged LEF bytes name exactly one source database.
    core_views = [(master, resolved source LEF or Liberty path)]: each view's own directory is read (checkout or git view cache),
    plus OT_VIEW_SOURCES and the signed-record store where there is one; OT_VIEW_TREE_SCAN=1 also walks the checkout `base`.
    A kit cannot find this later; a view that names none leaves no file: the merged-DRC step then picks and judges as before and
    flags exact: unknown.
    -> {master: sha or None}"""
    import merged_drc_record as MDR
    import view_sources as VS
    views = [(m, Path(f)) for m, f in core_views if not MDR.generated(m)]
    lefs = sorted({(m, f.name) for m, f in views if f.suffix == ".lef"})
    if not lefs:
        return {}
    masters = sorted({m for m, _ in lefs})
    entries = VS.view_dir_entries(views)
    if os.environ.get("OT_VIEW_TREE_SCAN") == "1":
        have = {os.path.realpath(e["dir"]) for e in entries}
        entries += [e for e in VS.scan_root(str(base), masters) if os.path.realpath(os.path.join(str(base), e["dir"])) not in have]
    entries = VS.with_store(entries, masters, os.environ.get("OT_VIEW_STORE", "~/coord/signed-store"))   # store scan memoised
    if os.environ.get("OT_VIEW_SOURCES"):
        entries += [e for e in VS.load(os.environ["OT_VIEW_SOURCES"]) if e["master"] in masters]
    out = {}
    for m, f in lefs:
        res = VS.write_sidecar(Path(kd) / "macros" / f, m, entries)
        out[m] = res["odb"]
        if not res["odb"]:
            print("OT_CORE_DB_UNNAMED %s %s: %s" % (m, f, res["why"]))
    return out


def cts_ndr_lines(env=None):
    """KW-FIX-8 / CTS-NDR-1123 (COORD ruling 11-23, GRT-0273 class): OT_CTS_NO_NDR=1 (wave item_env, glob keys per family)
    -> CTS_ARGS with -apply_ndr none, so TritonCTS sets no clock NDR that GRT would drop under congestion (GRT-0273,
    one 30-iteration restart per dropped net).  Unset -> [] (ORFS default CTS_ARGS)."""
    env = os.environ if env is None else env
    return (["export CTS_ARGS = -sink_clustering_enable -repair_clock_nets -apply_ndr none"]
            if env.get("OT_CTS_NO_NDR") == "1" else [])


STN_REACH_KNOBS = ("OT_STNREACH_HARD_UM", "OT_STNREACH_SOLVE_FRAC", "OT_STNREACH_LEVEL_UM", "OT_STNREACH_REPAIR_ROUNDS")


LOOP_STRIP_HOOK = """# KVT-LOOPSTRIP: repair buffers stranded by the passes above (loop_strip.tcl, OT_LOOP_STRIP=0 = off); DPL follows
source /work/loop_strip.tcl
ot_loop_strip preplace
"""


# default-on dies of the two stranded-repeater steps: where they are measured (qwen_kvsys: kv3_pve / kv3_hg replays 12-01; s81 leaf t45 post-place -117 ps stranded repeater chains after the stage balancer, 12-02).  Another die turns
# them on with the gen env (OT_LOOP_STRIP=1, OT_STAGEBAL_UNCHAIN_TREE=1) and joins this list after its TOOL-AB comparison.
LOOP_STRIP_DIES = ("qwen_kvsys", "s81")


def install_loop_strip(kd, die):
    """loop_strip.tcl (die in LOOP_STRIP_DIES or gen env OT_LOOP_STRIP=1): its pre-DPL call at the END of face_flops_release.tcl
    (after dly_spread / releases, before DPL and the post-place TT measure); tt_setup_repair.tcl sources the same file before the
    post-CTS TT setup repair.  A default die also turns the stage balancer's fan-out tree unchain on.  Other dies: kit unchanged."""
    default = die in LOOP_STRIP_DIES
    mk = kd / "config.mk"
    if default and mk.is_file() and "OT_STAGEBAL_UNCHAIN_TREE" not in mk.read_text():
        mk.write_text(mk.read_text().rstrip("\n") + "\nexport OT_STAGEBAL_UNCHAIN_TREE = 1\n")
    env = os.environ.get("OT_LOOP_STRIP", "").strip()
    if env == "0" or (not env and not default):
        return
    shutil.copyfile(Path(__file__).with_name("loop_strip.tcl"), kd / "loop_strip.tcl")
    hook = kd / "face_flops_release.tcl"
    if hook.is_file() and "ot_loop_strip preplace" not in hook.read_text():
        hook.write_text(hook.read_text().rstrip("\n") + "\n" + LOOP_STRIP_HOOK)


def install_svc_site_pack(kd, die, type_name):
    """OT_S81_SVC_SITE_PACK=1 at kit generation seats S81 service high rows before DPL."""
    if die != "s81" or not type_name.startswith("svc_hi_") or os.environ.get("OT_S81_SVC_SITE_PACK") != "1":
        return
    kd = Path(kd)
    config = kd / "config.mk"
    lines = config.read_text().splitlines()
    chain = "svc_pre_dpl_chain.tcl"
    entry = "svc_site_pack.tcl"
    previous = f"export PRE_DETAIL_PLACE_TCL = /work/{chain}"
    if previous not in lines:
        lines += stage_hook_lines(lines, kd, "PRE_DETAIL_PLACE_TCL", [entry], chain)
        lines.append("export OT_S81_SVC_SITE_PACK = 1")
        config.write_text("\n".join(lines) + "\n")
    for filename in (entry, "svc_site_pack.cpp"):
        shutil.copyfile(Path(__file__).with_name(filename), kd / filename)


def install_stn_reach(kd):
    """TOOLPLACE-BOUNDED 11-29 (OWNER: hops guaranteed within reach, as an algorithm; stn_reach.py / stn_reach.tcl).  Every
    OT_TOOLPLACE=1 kit gets the post-detailed-place hop-length check (report: RESULTS_DIR/stn_reach_check.json, advisory).
    A kit with OT_TOOLPLACE_BOUND_UM (bounded seat release) also projects the released stations after global placement and the
    stage balancer (PRE_RESIZE, appended last) and repairs / re-legalises residual station hops after detailed placement.
    A kit without the toolplace block is byte-identical.  Returns True when installed."""
    kd = Path(kd)
    mk = (kd / "config.mk").read_text()
    if not re.search(r"^export OT_TOOLPLACE = 1\s*$", mk, re.M):
        return False
    for f in ("stn_reach.tcl", "stn_reach.py"):
        shutil.copyfile(Path(__file__).with_name(f), kd / f)
    cfg = mk.rstrip("\n").split("\n")
    (kd / "stn_reach_dpl.tcl").write_text("source /work/stn_reach.tcl\not_stn_reach dpl\n")
    cfg += stage_hook_lines(cfg, kd, "POST_DETAIL_PLACE_TCL", ["stn_reach_dpl.tcl"], "post_dpl_stnreach_chain.tcl")
    if re.search(r"^export OT_TOOLPLACE_BOUND_UM = ", mk, re.M):
        hook = "\n# TOOLPLACE-BOUNDED 11-29: released stations projected to the hop limit (after GPL and the stage balancer)\nsource /work/stn_reach.tcl\not_stn_reach resize\n"
        m = re.search(r"^export PRE_RESIZE_TCL = /work/(\S+)\s*$", mk, re.M)
        if m and (kd / m.group(1)).is_file():
            if m.group(1) == "stage_balance.tcl":       # the balancer is the hook itself: chain, never append to the tool
                cfg += stage_hook_lines(cfg, kd, "PRE_RESIZE_TCL", ["stn_reach_resize.tcl"], "pre_resize_stnreach_chain.tcl")
                (kd / "stn_reach_resize.tcl").write_text(hook.lstrip("\n"))
            else:
                with (kd / m.group(1)).open("a") as f_:
                    f_.write(hook)
        elif m:
            raise ValueError(f"stn_reach: PRE_RESIZE_TCL {m.group(1)} is not a kit file")
        else:
            (kd / "stn_reach_resize.tcl").write_text(hook.lstrip("\n"))
            cfg.append("export PRE_RESIZE_TCL = /work/stn_reach_resize.tcl")
    (kd / "config.mk").write_text("\n".join(cfg) + "\n")
    return True


def toolplace_check_lines(cfg, kd):
    """TOOLPLACE-PORTREG-1129: a kit whose toolplace block releases seats (OT_TOOLPLACE_UNSEAT = 1) gets the post-detailed-place
    port-to-pin-register distance check (toolplace_portreg_check.tcl, advisory) chained on POST_DETAIL_PLACE_TCL; else no lines, no file"""
    if "export OT_TOOLPLACE_UNSEAT = 1" not in cfg:
        return []
    for f in ("toolplace_portreg_check.tcl", "toolplace_portreg_procs.tcl"):
        shutil.copyfile(Path(__file__).with_name(f), Path(kd) / f)
    return stage_hook_lines(cfg, kd, "POST_DETAIL_PLACE_TCL", ["toolplace_portreg_check.tcl"], "post_dpl_toolplace_chain.tcl")


def toolplace_lines(env=None, cfg=()):
    """PILOT-TOOLPLACE 11-28 (owner pilot via COORD: "do all the tooling"; question: do S81 leaf failures go away when the TOOLS place
    relays, buffers and clock taps instead of the generator seating them at plan coordinates?).  DEFAULT ON since 11-29 (COORD ruling
    506f8ff / OWNER 11-29 07:20 TOOL DEFAULTS).  The ONE default mechanism is kit_wave.toolplace_default: the wave / private gen env of
    every unclosed type carries OT_TOOLPLACE=1 (die counted_items excluded, so signed types are never re-placed even on a re-sign);
    here the block is written only for OT_TOOLPLACE=1, so a gen outside the wave and OT_TOOLPLACE=0 give the kit as before the flip.  Written last in config.mk ("export"), so it beats the generator's own lines:
      (OT_TOOLPLACE_UNSEAT = 1     OPT-IN only, gen env OT_TOOLPLACE_UNSEAT=1 (OWNER 11-29 "switch off the defaults with measured harm":
                                   released station seats left stage buses 620-1900 um in S81 slice_station 18/18 and QC, setup -415..-1871 ps).
                                   face_flops.tcl ff_toolplace_unseat: relay / station / reset-relay seats -> PLACED before GPL.  Default: the
                                   generator seats stay FIRM)
      OT_TAP_CAP_CASCADE = 1       clock_taps.tcl ejection chains: an over-cap tap hands sinks on through full neighbours
      OT_TAP_REASSIGN_UM = R       reach of a re-assigned sink (OT_TOOLPLACE_TAP_REASSIGN_UM, default 400 um)
      CTS_ARGS + -sink_clustering_size S -sink_clustering_max_diameter D   (OT_TOOLPLACE_CTS_CLUSTER="S D", default "30 60"):
                                   TritonCTS local sink clusters bound under every tap
      ENABLE_RESISTANCE_AWARE = 1  GRT resistance-aware layer assignment: long nets go to the low-R upper layers
      OT_TOOLPLACE_CTS_REPAIR = 1  run_kit.sh runs the stock ORFS CTS repair_timing (setup + hold) instead of SKIP_CTS_REPAIR_TIMING=1
                                   (OT_TOOLPLACE_CTS_REPAIR=0 in the gen env keeps the skip).
    cfg = the kit's config.mk lines so far: a kit that already turns resistance-aware layer assignment OFF (the M8 grant,
    HEAD-ROUTE-1 head_rp18 DRT-0255) keeps it off; the toolplace block does not write ENABLE_RESISTANCE_AWARE = 1 over it."""
    env = os.environ if env is None else env
    if env.get("OT_TOOLPLACE", "").strip() != "1":     # ONE-DEFAULT 11-29: the default lives in kit_wave.toolplace_default (counted types excluded)
        return []
    reach = float(env.get("OT_TOOLPLACE_TAP_REASSIGN_UM", "400") or 400)
    cl = (env.get("OT_TOOLPLACE_CTS_CLUSTER", "30 60") or "30 60").split()
    if len(cl) != 2 or not all(re.fullmatch(r"[0-9]+(\.[0-9]+)?", v) for v in cl):
        raise SystemExit(f"OT_TOOLPLACE_CTS_CLUSTER must be 'SIZE DIAMETER_UM', got {env.get('OT_TOOLPLACE_CTS_CLUSTER')!r}")
    ndr = " -apply_ndr none" if env.get("OT_CTS_NO_NDR") == "1" else ""
    bound = env.get("OT_TOOLPLACE_BOUND_UM", "").strip()
    bound = "" if bound == "0" else bound
    if bound and not re.fullmatch(r"[0-9]+(\.[0-9]+)?", bound):
        raise SystemExit(f"OT_TOOLPLACE_BOUND_UM must be a distance in um, got {bound!r}")
    out = ["# PILOT-TOOLPLACE 11-28, default on 11-29 (gen env OT_TOOLPLACE=0 opts out): tools place relays / buffers / clock trees",
           "export OT_TOOLPLACE = 1",
           *(["export OT_TOOLPLACE_UNSEAT = 1"] if env.get("OT_TOOLPLACE_UNSEAT", "0").strip() == "1" or bound else []),
           *([f"export OT_TOOLPLACE_BOUND_UM = {bound}"] if bound else []),
           *[f"export {k} = {env[k].strip()}" for k in STN_REACH_KNOBS if bound and env.get(k, "").strip()],
           # TAP-RADIUS-ROW 12-25: this block is written last and would win; a radius of the plan row stays unless the gen env names a reach itself
           *([] if TAP_RADIUS_TAG in cfg and not env.get("OT_TOOLPLACE_TAP_REASSIGN_UM", "").strip() else
             [*([] if "export OT_TAP_CAP_CASCADE = 0" in cfg else ["export OT_TAP_CAP_CASCADE = 1"]), f"export OT_TAP_REASSIGN_UM = {reach:g}"]),
           f"export CTS_ARGS = -sink_clustering_enable -repair_clock_nets{ndr} -sink_clustering_size {cl[0]} -sink_clustering_max_diameter {cl[1]}"]
    if not any(re.match(r"\s*export\s+ENABLE_RESISTANCE_AWARE\s*\??=\s*0\s*$", l) for l in cfg):
        out.append("export ENABLE_RESISTANCE_AWARE = 1")
    if env.get("OT_TOOLPLACE_CTS_REPAIR", "1").strip() != "0":
        out.append("export OT_TOOLPLACE_CTS_REPAIR = 1")
    return out


RST_TREE_KEYS = {"fanout": "OT_RST_TREE_FANOUT", "radius_um": "OT_RST_TREE_RADIUS_UM", "min_span_um": "OT_RST_TREE_MIN_SPAN_UM",
                 "reach_um": "OT_RST_TREE_REACH_UM", "launch_depth": "OT_RST_TREE_LAUNCH_DEPTH", "repair_wire_um": "OT_RST_TREE_REPAIR_WIRE_UM", "rounds": "OT_RST_TREE_ROUNDS",
                 "launch_fanout": "OT_RST_TREE_LAUNCH_FANOUT", "reseat_um": "OT_RST_TREE_RESEAT_UM", "leg_tap": "OT_RST_TREE_LEG_TAP"}


def rst_tree_cfg(t, env=None):
    """TOOL-RESET T2 (FABLE-TOOLING 11-28): placement-driven reset tree synthesiser (rst_tree.tcl, PRE_CTS after clock_taps.tcl and
    reset_taps.tcl) + removal repair (rst_removal.tcl, POST_CTS from cts_post.tcl).  DEFAULT ON (COORD ruling 506f8ff 11-29: the
    tree with its KEEP-BETTER rule and the removal repair are the default for the types still being built; a signed kit is not
    regenerated).  Off: partition_types.<t>.clock.rst_tree false, or gen env OT_RST_TREE=0; gen env OT_RST_REMOVAL=0 drops only
    the removal repair.  Per type knobs: clock.rst_tree {fanout, radius_um, min_span_um, reach_um, launch_depth, repair_wire_um,
    launch_fanout, reseat_um, leg_tap}.
    -> (config.mk lines, pre_cts.tcl hook text); off -> ([], "") so config.mk and pre_cts.tcl stay byte-identical."""
    env = os.environ if env is None else env
    v = (t.get("clock") or {}).get("rst_tree")
    if v is False or (v is None and env.get("OT_RST_TREE", "").strip() == "0"):
        return [], ""
    cfg = ["export OT_RST_TREE = 1"]
    if env.get("OT_RST_REMOVAL", "").strip() != "0":
        cfg.append("export OT_RST_REMOVAL = 1")
    if isinstance(v, dict):
        for k, var in RST_TREE_KEYS.items():
            if v.get(k) is not None:
                x = v[k]
                cfg.append(f"export {var} = {int(x)}" if isinstance(x, bool) else f"export {var} = {x:g}" if isinstance(x, float) else f"export {var} = {x}")
    return cfg, "\n# TOOL-RESET T2 reset tree synthesiser (OT_RST_TREE=1)\nuplevel #0 {source /work/rst_tree.tcl}\n"


REGDUP_KEYS = {"cap": "RD_CAP", "radius_um": "RD_RADIUS", "fanout": "RD_FANOUT", "bbox_um": "RD_BBOX_UM", "refuse_re": "RD_REFUSE_RE"}


RESET_LAST_HOP_BASES = ("ot_s81sl_leaf", "ot_s81sl_kv_leaf")


def reset_last_hop_hook(tn, kd):
    """RESET-LAST-HOP 12-25 (S81-LEAF): S81 leaf and kv_leaf kits measure, on the placed database and before the clock tree, the distance from every reset register to the async pin it
    drives (reset_last_hop.tcl; stop above OT_RST_HOP_UM, default 300 um, and when no pin was judged).  Other types: "" (byte-identical kit)."""
    if str(tn).split("__")[0] not in RESET_LAST_HOP_BASES:
        return ""
    shutil.copyfile(Path(__file__).with_name("reset_last_hop.tcl"), Path(kd) / "reset_last_hop.tcl")
    return "\n# RESET-LAST-HOP: a stop here ends the kit before the clock tree\nsource /work/reset_last_hop.tcl\n"


def regdup_cfg(t, env=None):
    """TOOL-REGDUP N3 (FABLE-TOOLING-R2, COORD 11-29): post-place register duplication (regdup.tcl) as a PRE_CTS step, placement-opt
    order: after place, before clock taps / TritonCTS, so CTS builds the clones' leaves.  Every flop (not a station / relay / reset /
    sync / keep name, RD_REFUSE_RE) whose final loads number >= fanout and span a bbox half-perimeter >= bbox_um gets one clone per
    load cluster (cap loads, radius um) seated at the cluster; /work/regdup.merge.json is the LEC merge record (regdup.merge.v1).
    OPT-IN (OWNER 11-29 ~22:35 "switch off the defaults with measured harm": HEAD hd_serdes CTS setup -45 -> -547 ps with the
    default-on tool): on with plan partition_types.<t>.regdup true or a knob dict {cap, radius_um, fanout, bbox_um, refuse_re}, or
    with gen env OT_REGDUP=1.  regdup false wins over the env.  Re-enable as a default only after a measured improvement.
    -> (config.mk lines, pre_cts.tcl hook); off -> ([], "") (byte-identical kit)."""
    env = os.environ if env is None else env
    v = t.get("regdup")
    if v is False or (v is None and env.get("OT_REGDUP", "0").strip() != "1"):
        return [], ""
    cfg = ["export OT_REGDUP = 1"]
    if isinstance(v, dict):
        for k, var in REGDUP_KEYS.items():
            if v.get(k) is not None:
                cfg.append(f"export {var} = {v[k]}")
    hook = ("\n# TOOL-REGDUP N3 register duplication before CTS (OT_REGDUP=1); merge record /work/regdup.merge.json\n"
            "set ::env(RD_AUTO) 1; set ::env(RD_PRECTS) 1; set ::env(RD_INKIT) 1; set ::env(RD_RECORD) /work/regdup.merge.json\n"
            "uplevel #0 {source /work/regdup.tcl}\n")
    return cfg, hook


ORPATCH_IMAGE_RE = re.compile(r"[a-z0-9][a-z0-9./_-]*:[A-Za-z0-9][A-Za-z0-9._-]*")
ORPATCH_GPL_TD_MODES = ("mean", "top", "max")
# TOOL-ORPATCH ot2 knobs (FABLE-TOOLING-R2 O1b / O2 / O5, P2): (env var, value regex, meaning)
ORPATCH_FLAG_KNOBS = (
    ("OT_GRT_NET_LAYERS_SOFT", r"1", "soft lower bound: layer assignment uses the promoted range only where it has free capacity (O1b)"),
    ("OT_GRT_NET_LAYERS_BUDGET", r"0?\.[0-9]+|1(\.0+)?", "promote only while each 20 um bin stays under this fraction of the promoted layers' tracks (O1b)"),
    ("OT_EST_NET_LAYERS", r"1", "placement-stage estimate of promoted nets with their layer RC (O2)"),
    ("OT_GRT_NET_LAYERS_RESIDUAL", r"1", "budget against the residual capacity (cap - usage) of a stock probe global route (patch 72, ot5)"),
    ("OT_GRT_ITER_LOG", r"0", "stock GRT log without the per-iteration / per-layer overflow lines (patch 71, ot5)"),
    ("OT_RSZ_DNT_SKIP", r"1", "repair skips dont_touch loads / nets instead of RSZ-3006 (O5)"),
    ("OT_RSZ_BLOCKAGE_AWARE", r"1", "repeater / clone sites snapped out of macros and hard blockages (P2)"),
    ("OT_RSZ_BLOCKAGE_HALO_UM", r"[0-9]+(\.[0-9]+)?", "extra macro halo for P2 sites, um"),
    ("OT_DRT_TOP_WRONGWAY", r"1", "detailed route keeps wrong-way edges on the top routing layer, cures DRT-0255 there (patch 80, ot6; DRT-9180)"),
)


# TOOL-ORPATCH 11-29 (COORD ruling 506f8ff): named knob sets.  Gen env OT_ORPATCH_PROFILE=<name> fills the image + knobs below, but
# only when the env sets NONE of them itself (an explicit arm / item env wins whole, never mixed with a profile); "off" or unset = none.
ORPATCH_PROFILES = {
    # ot5 (patches 71+72): long nets (HPWL >= 100 um) promoted to M6-M8 against 0.3 of the RESIDUAL capacity of a stock probe route,
    # soft lower bound, placement estimate on the same range (O2).  Default for unclosed types (dies.<die>.die_gen_env).
    "ot5-res": {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot5", "OT_GRT_NET_LAYERS": "100 M6-M8", "OT_GRT_NET_LAYERS_SOFT": "1",
                "OT_GRT_NET_LAYERS_BUDGET": "0.3", "OT_GRT_NET_LAYERS_RESIDUAL": "1", "OT_EST_NET_LAYERS": "1"},
}
# TOOL-DRT0255 12-04: ot5-res knobs on image ot6 with the patch-80 DRT fix on (the router part is now also the default of every profile, see ORPATCH_ROUTER_DEFAULT).
ORPATCH_PROFILES["ot6-drt"] = {**ORPATCH_PROFILES["ot5-res"], "OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot6", "OT_DRT_TOP_WRONGWAY": "1"}


# ROUTER-DEFAULT-1206 (OWNER 12-06, COORD): the patched detailed router (image ot6 = ot5 + patch 80, OT_DRT_TOP_WRONGWAY=1) is the DEFAULT of every kit
# gen.  Router only: the ot5-res layer-budget knobs stay opt-in / die_gen_env (a profile that selects them gets the ot6 router too).  Revert switches:
#   OT_ORPATCH_PROFILE=stock (or off)   no patched image, no knob: the stock asap7lock kit exactly as before this change
#   OT_ORPATCH_ROUTER=stock             keep the profile's other knobs but route with the stock binary (image ot5 for ot5-res, none for no profile)
# An explicit OT_KIT_ORFS_IMAGE / knob in the gen env still wins whole (an arm is never mixed with the default).
ORPATCH_ROUTER_DEFAULT = {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot6", "OT_DRT_TOP_WRONGWAY": "1"}
ORPATCH_REVERT_NAMES = ("off", "stock")


def orpatch_env(env=None):
    """the gen env with OT_ORPATCH_PROFILE expanded (see ORPATCH_PROFILES) and the default router applied.  An unknown profile raises."""
    env = os.environ if env is None else env
    name = (env.get("OT_ORPATCH_PROFILE", "") or "").strip()
    if name in ORPATCH_REVERT_NAMES:
        return env
    router_stock = (env.get("OT_ORPATCH_ROUTER", "") or "").strip() == "stock"
    own = {"OT_KIT_ORFS_IMAGE", "OT_GRT_NET_LAYERS", "OT_GPL_TD_OVERFLOW", *(k for k, _, _ in ORPATCH_FLAG_KNOBS)}
    explicit = any((env.get(k, "") or "").strip() for k in own)
    if not name:
        return env if (explicit or router_stock) else {**env, **ORPATCH_ROUTER_DEFAULT}
    if name not in ORPATCH_PROFILES:
        raise SystemExit(f"OT_ORPATCH_PROFILE={name!r}: one of {sorted(ORPATCH_PROFILES)} or off / stock")
    if explicit:
        return env
    out = {**env, **ORPATCH_PROFILES[name]}
    if not router_stock:
        out.update(ORPATCH_ROUTER_DEFAULT)
    return out


def orpatch_lines(env=None):
    """TOOL-ORPATCH 11-28 (owner "do all the tooling", COORD brief TOOL-BRIEF-1128): opt-in knobs of the patched OpenROAD image
    (tools/openroad_patches, image tag chosen by gen env OT_KIT_ORFS_IMAGE -> K/orfs_image, see write_orfs_image).  Unset -> [] (kit
    unchanged).  Each knob needs OT_KIT_ORFS_IMAGE: the stock binary would ignore the env var (gpl) or lack the command (grt).
      OT_GRT_NET_LAYERS = "UM LAYERS [MAX_NETS]"   patch 10 (P3): grt_pre.tcl runs set_net_routing_layers -min_hpwl_um UM -layers LAYERS
                                       [-max_nets N] before global_route: every signal net whose pin bbox HPWL >= UM is routed only on
                                       LAYERS (e.g. M6-M8); the range is a dbNet property, so it persists into DRT (guides) and later stages.
      OT_GPL_TD_OVERFLOW = mean|top|max  patch 20 (P1): the timing-driven GPL trigger reads the top-level (or worst) region overflow
                                       instead of the mean over all regions (C-TDREPAIR-REGION-MEAN)."""
    env = orpatch_env(env)
    out = []
    nl = (env.get("OT_GRT_NET_LAYERS", "") or "").strip()
    if nl:
        f = nl.split()
        if not (2 <= len(f) <= 3 and re.fullmatch(r"[0-9]+(\.[0-9]+)?", f[0]) and float(f[0]) > 0
                and re.fullmatch(r"M[0-9]+-M[0-9]+", f[1]) and (len(f) == 2 or re.fullmatch(r"[1-9][0-9]*", f[2]))):
            raise SystemExit(f"OT_GRT_NET_LAYERS must be 'MIN_HPWL_UM Mlo-Mhi [MAX_NETS]', got {nl!r}")
        lo, hi = (int(x[1:]) for x in f[1].split("-"))
        if lo > hi:
            raise SystemExit(f"OT_GRT_NET_LAYERS layer range {f[1]} is reversed")
        out += ["# TOOL-ORPATCH P3 (gen env OT_GRT_NET_LAYERS): long nets on an upper-layer range (grt_pre.tcl, patched image)",
                f"export OT_GRT_NET_LAYERS = {' '.join(f)}"]
    td = (env.get("OT_GPL_TD_OVERFLOW", "") or "").strip()
    if td:
        if td not in ORPATCH_GPL_TD_MODES:
            raise SystemExit(f"OT_GPL_TD_OVERFLOW={td!r}: one of {ORPATCH_GPL_TD_MODES}")
        out += ["# TOOL-ORPATCH P1 (gen env OT_GPL_TD_OVERFLOW): timing-driven GPL trigger overflow (patched image)",
                f"export OT_GPL_TD_OVERFLOW = {td}"]
    for var, rx, what in ORPATCH_FLAG_KNOBS:
        v = (env.get(var, "") or "").strip()
        if not v:
            continue
        if not re.fullmatch(rx, v):
            raise SystemExit(f"{var}={v!r}: {what}")
        if var == "OT_GRT_NET_LAYERS_BUDGET" and not (0 < float(v) <= 1):
            raise SystemExit(f"{var}={v!r}: a fraction in (0, 1]")
        if var in ("OT_GRT_NET_LAYERS_SOFT", "OT_GRT_NET_LAYERS_BUDGET", "OT_EST_NET_LAYERS", "OT_GRT_NET_LAYERS_RESIDUAL") and not nl:
            raise SystemExit(f"{var} needs OT_GRT_NET_LAYERS (it shapes the per-net layer range)")
        if var == "OT_GRT_NET_LAYERS_RESIDUAL" and not (env.get("OT_GRT_NET_LAYERS_BUDGET", "") or "").strip():
            raise SystemExit(f"{var} needs OT_GRT_NET_LAYERS_BUDGET (the fraction of the residual capacity)")
        out += [f"# TOOL-ORPATCH (gen env {var}): {what} (patched image)", f"export {var} = {v}"]
    if out and not (env.get("OT_KIT_ORFS_IMAGE", "") or "").strip():
        raise SystemExit("TOOL-ORPATCH knobs need the patched image: set OT_KIT_ORFS_IMAGE (e.g. openroad/orfs:asap7lock-ot2)")
    return out


def orpatch_post_gpl_lines(cfg, kd=None, env=None):
    """TOOL-ORPATCH O2 11-29 (COORD: the estimate must always match the router's layer range): with OT_EST_NET_LAYERS=1 the per-net
    layer range of OT_GRT_NET_LAYERS (+ OT_GRT_NET_LAYERS_BUDGET) is applied right after global placement (orpatch_post_gpl.tcl as
    POST_GLOBAL_PLACE_TCL), so placement / resize / CTS estimates use the RC of the layers the router is asked for; grt_pre.tcl
    clears and re-decides the ranges on the final placement.  The kit's effective POST_GLOBAL_PLACE_TCL (last assignment; an
    override export wins) keeps running first via OT_ORPATCH_PREV_POST_GPL.  Knob off -> [] (kit unchanged)."""
    env = orpatch_env(env)
    if (env.get("OT_EST_NET_LAYERS", "") or "").strip() != "1":
        return []
    if not (env.get("OT_GRT_NET_LAYERS", "") or "").strip():
        raise SystemExit("OT_EST_NET_LAYERS=1 needs OT_GRT_NET_LAYERS (an estimate on layers the router is not given is a false gain)")
    rx = re.compile(r"(override\s+)?export\s+POST_GLOBAL_PLACE_TCL\s*[:?]?=\s*(.*?)\s*$")
    prev, ovr = "", False
    for line in cfg:
        m = rx.match(line)
        if m and (m.group(1) or not ovr):
            prev, ovr = m.group(2), bool(m.group(1)) or ovr
    if kd is not None:
        shutil.copyfile(Path(__file__).with_name("orpatch_post_gpl.tcl"), Path(kd) / "orpatch_post_gpl.tcl")
    return ["# TOOL-ORPATCH O2 (gen env OT_EST_NET_LAYERS=1): per-net layer range applied after GPL so estimates match the router",
            f"export OT_ORPATCH_PREV_POST_GPL = {prev}",
            ("override " if ovr else "") + "export POST_GLOBAL_PLACE_TCL = /work/orpatch_post_gpl.tcl"]


def write_orfs_image(out, env=None):
    """TOOL-ORPATCH 11-28: gen env OT_KIT_ORFS_IMAGE -> K/orfs_image; run_kit.sh runs the ORFS main run (not LEC, not sign-off) in that
    image.  Unset/empty = no file (stock image).  A malformed tag raises."""
    m = (orpatch_env(env).get("OT_KIT_ORFS_IMAGE", "") or "").strip()
    if not m:
        return None
    if re.fullmatch(r"asap7lock-ot[0-9a-z]+", m):
        m = "openroad/orfs:" + m   # TOOL-ORPATCH tags are published as openroad/orfs:asap7lock-otN; the bare tag is that image
    if not ORPATCH_IMAGE_RE.fullmatch(m):
        raise ValueError(f"OT_KIT_ORFS_IMAGE {m!r}: not an image tag (repo:tag)")
    (Path(out) / "orfs_image").write_text(m + "\n")
    return m


def _grt_cong_iters(budgets=None, tn=None):
    """FLOW-FIX-0100: GRT congestion iterations per round for generated kits (default 10; 0 or 30 = OpenROAD default, no flag).
    GRT-ITERS-PLAN (FABLE-FIX-S81-COL-RANKSEAT 11-22): in order GEN env OT_GRT_CONG_ITERS (an A/B), then the plan:
    budgets.grt_cong_iters_types {type-name regex: n} (re.search, the longest matching regex wins), budgets.grt_cong_iters, else 10.
    Why a plan key: S81 col needs more than 10 (col_h10_r1 kit H reached overflow 0 at iteration 16 of 50; every 10-iteration col
    kit stopped at GRT-0116 with 7-15 % usage), and env rows were dropped on the way to the kit more than once."""
    v = os.environ.get("OT_GRT_CONG_ITERS", "").strip()
    if v.isdigit():
        return int(v)
    b = budgets or {}
    hit = [k for k in (b.get("grt_cong_iters_types") or {}) if tn is not None and re.search(k, tn)]
    if hit:
        return int(b["grt_cong_iters_types"][max(hit, key=lambda k: (len(k), k))])
    return int(b.get("grt_cong_iters", GRT_CONG_ITERS))


def write_cap_budget(P, tn, kd):
    """First-attempt R-CAP input; hard-core internals never become movable cells.

    A cored type needs an explicit type.cells glue estimate or a measured synth
    receipt. Flat contents/module estimates include its hardened children and
    are recorded as unjudged, so native_cell_count can supply the actual count.
    """
    import cells
    import cap_estimate
    t = P.types[tn]
    cores = t.get("hard_cores") or []
    hard_names = {c.get("inst") for c in cores}
    macros = len(cores) + sum(1 for c in t.get("contents") or []
                              if c.get("lef") and c.get("inst") not in hard_names)
    if "cells" in t and cores and int(t["cells"]) > cap_estimate.BUDGET["synth"]:
        # KV-RCAP-FLAT 11-13: a split type's explicit type.cells above the synth budget is the inherited flat parent
        # estimate (hard cores' contents included); record it unjudged so the measured synth count decides.
        count, basis = None, "CORED: type.cells is a flat estimate (>synth budget), await measured movable synth count"
    elif "cells" in t:
        count, basis = int(t["cells"]), "type.cells"
    elif cores:
        count, basis = None, "CORED: await measured movable synth count"
    else:
        if not hasattr(P, "_cap_cell_estimates"):
            path = getattr(P, "path", None)
            P._cap_cell_estimates = cells.estimate(P.raw, Path(path).parent if path else None)[0]
        count, basis = P._cap_cell_estimates.get(tn, (None, "no plan estimate"))
    rec = dict(schema="opentallas.cap_budget.v1", type=tn, macros=macros, basis=basis)
    if count is not None and count > 0:
        rec["cells"] = int(count)
    # Always replace an old receipt, including when a formerly flat type became
    # cored. An unjudged receipt has no cells key and cannot trigger preflight.
    (Path(kd) / "cap_budget.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def _rtl_lint_dead_output_vars():
    modules = os.environ.get("OT_RTL_LINT_DEAD_OUTPUT_MODULES", "").split()
    if any(not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_$]*", m) for m in modules):
        raise ValueError("OT_RTL_LINT_DEAD_OUTPUT_MODULES requires module identifiers")
    return ["export OT_RTL_LINT_DEAD_OUTPUT_MODULES = " + " ".join(modules)] if modules else []


def _lec_frontend_vars():
    key = "OT_LEC_SLANG_UNROLL_LIMIT"
    value = os.environ.get(key)
    if value is None:
        return []
    if not re.fullmatch(r"[1-9][0-9]*", value):
        raise ValueError(f"{key} must be a positive finite integer")
    return [f"export {key} = {int(value)}"]


def _common_flow_file(name, repo):
    """physical/common_flow/<name> of checkout `repo`, from git HEAD in a sparse checkout without it
    (common_flow_src.py, DIE-KV-62 11-02); a copy of this module without the helper: the plain path."""
    try:
        from common_flow_src import common_flow_file
    except ImportError:
        return Path(repo) / "physical/common_flow" / name
    return common_flow_file(name, repo)

IO_BUDGET = 0.2
PIN_LEN_UM = 0.192
LAYER_W = dict(M2=0.018, M3=0.018, M4=0.024, M5=0.024, M6=0.032, M7=0.032, M8=0.04, M9=0.04)
# DPL-WINDOW-CAP 12-16: per-direction cap in um for the diamond legalizer search window (_dpl_args / _dpl_window_cap).
# 2.31x the 173.3 um worst-case displacement any finished 3_5 has reported on this fleet.
DPL_WINDOW_CAP_UM = 400


# DIE-KV-63 11-03 (default-on, no-op on legal kits): a FIRM CLAND cell that the resizer upsized IN PLACE after packing
# (repair_design / timing GPL resize FIRM cells, they do not move them) can overlap a TAPCELL or another fixed cell; DPL
# cannot move a FIRM cell, so 3_5 fails DPL-0033 (KV io_cor: 19 dsel INVx1 -> INVx2 over TAPCELLs under the legacy no-fit
# form, which io_cor needs because the resize reserve leaves no status site). Only those overlapping CLAND cells go back
# to PLACED, so DPL moves each to the nearest free site; every CLAND cell that still fits stays FIRM.
# S81 leaf 11-19 (FABLE-FIX-S81-LEAF-2140; leaf__t21 3_5 DPL-0033, 202 overlaps): ft_slots.keep_firm keeps the station flops
# FIRM through DPL, and the station comb does not see TAPCELL / PHY_EDGE cells, so 202 of 11,050 kept flops sat on one.
# The same scan sends only those overlapping keep_firm cells back to PLACED (DPL moves each to the next free site);
# every keep_firm flop on a free site stays FIRM.  Other FIRM cells are never released here.
CLAND_RELEASE_GROWN_TCL = """
set cg_rows [dict create]
foreach cg_i [$ff_blk getInsts] {
 if {[$cg_i getPlacementStatus] ni {FIRM LOCKED FIXED COVER}} continue
 if {[[$cg_i getMaster] isBlock]} continue
 set cg_b [$cg_i getBBox]
 dict lappend cg_rows [$cg_b yMin] [list [$cg_b xMin] [$cg_b xMax] $cg_i]
}
set cg_bad [dict create]; set cg_ft [dict create]
dict for {cg_y cg_l} $cg_rows {
 set cg_px -1; set cg_pi ""
 foreach cg_e [lsort -integer -index 0 $cg_l] {
  lassign $cg_e cg_x0 cg_x1 cg_i
  if {$cg_pi ne "" && $cg_x0 < $cg_px} {
   foreach cg_c [list $cg_i $cg_pi] {
    if {[$cg_c getPlacementStatus] eq "FIRM" && [string match *u_cland_* [$cg_c getName]]} { dict set cg_bad [$cg_c getName] $cg_c }
    if {[$cg_c getPlacementStatus] eq "FIRM" && [info procs ff_ft_keep_slot] ne "" && [ff_ft_keep_slot [$cg_c getName]] ne ""} { dict set cg_ft [$cg_c getName] $cg_c }
   }
  }
  if {$cg_x1 > $cg_px} { set cg_px $cg_x1; set cg_pi $cg_i }
 }
}
dict for {cg_n cg_c} $cg_bad { $cg_c setPlacementStatus PLACED }
puts "OT_CLAND released [dict size $cg_bad] FIRM cland cells grown into an occupied site (in-place resize) for DPL"
# HEAD-INT-R2 11-26 (C-FIRM-RESIZE-OVERLAP, opt-in OT_FIRM_RELEASE_FAIL=1): "FIRM released = 0" as a stage error, before DPL moves any seat.
# The names go to the log first (HEAD fed00: 9 released, max DPL displacement 93.3 um).
if {[dict size $cg_bad]} { dict for {cg_n cg_c} $cg_bad { puts "OT_CLAND_RELEASED_CELL $cg_n [[$cg_c getMaster] getName]" } }
if {[dict size $cg_bad] && [info exists ::env(OT_FIRM_RELEASE_FAIL)] && $::env(OT_FIRM_RELEASE_FAIL) eq "1"} {
 error "OT_CLAND FIRM released = [dict size $cg_bad] cland cells (OT_FIRM_RELEASE_FAIL=1 requires 0): resized FIRM seats overlap a fixed / FIRM neighbour"
}
dict for {cg_n cg_c} $cg_ft { $cg_c setPlacementStatus PLACED }
if {[dict size $cg_ft]} { puts "OT_FT_KEEP_FIRM released [dict size $cg_ft] keep_firm ft station cells placed on an occupied site (tap / edge cell) for DPL" }
"""


def _dpl_args(budgets, tn=None, diamond=False, landing=False, outline=None):
    """FLOW-7 10-30: plan budgets.dpl_legalizer="diamond" -> ORFS DETAIL_PLACEMENT_ARGS lines; absent = [] (kit unchanged).
    DIE-KV-63 11-03: budgets.dpl_legalizer_types names the types (or unsplit base names) that get the diamond legalizer
    while the plan-wide key is absent (KV io_cor 3_5: negotiation stalled at 122 illegal repair buffers / relay flops
    inside FIRM ring bands for 1400 iterations; diamond legal in one pass).
    DIE-QC-65/KITS 11-03: diamond=True (gen phys --dpl-diamond TYPES, per-type CLI opt-in) gives the same line for that kit:
    QC sle_hc2__clcc5e3e61 negotiation DPL stalled at 5,139 illegal cells for 1,400 iterations beside a 35,887-cell FIRM
    landing band 55 um deep, then bad optional access; the diamond legalizer on the same 3_4 DB passes check_placement
    in 434 s (max displacement 35.9 um, HPWL +4 %).
    DIE-QC-66/PLAN 11-03 (DPL class, default-on per OWNER 12.27 b): a kit with FIRM landing bands (landing=True: the
    type has a clock landing_contract) legalizes with the diamond legalizer, and every kit-level diamond call gets the
    whole kit outline as its search window (outline=(w, h) um -> -max_displacement {w h}).  The OpenROAD default window
    (+-500 sites = 27 um, +-100 rows) is smaller than a QC face block (FIRM ring cells + pin registers, ~42 x 55 um at
    ~87 % row use): repair_design wire buffers (BUFx12f/16f, 0.97/1.19 um) dropped inside it had no free row segment
    within 27 um (largest gap 0.918 um) -> DPL-0034/0036 (slw_st_b_v2 13, sle_hc1 61 cells), and the negotiation
    legalizer stalls on the same blocks (DPL-0033).  Diamond places nearest-first, so a cell that finds a site inside the
    default window lands on the same site; the wider window only reaches past a full block.
    DIE-HBM-97 11-09 (COORD NEWFAIL q_b100__physical_v1 197e741898c1, 3_5 'DPL-0312 257 edge spacing + 15 padding
    violations', DPL-0201, then detail_place.tcl:46 'bad optional access'; the same class on q_b002, q_b002pv1, q_b003pv1,
    q_b011pv1, q_su00pv1, q_su10, q_su20, each fixed one by one with --dpl-diamond / dpl_legalizer_types): a kit whose
    type carries a partition FT reservation (FT station flops and repair buffers between macro walls and reserved
    tracks) counts like a landing kit (landing=True), so every fresh gen of such a type gets the diamond legalizer.
    budgets.dpl_legalizer_off_types keeps the ORFS default for named types.
    DPL-WINDOW-CAP 12-16 (S81-NOMOVER-SWEEP, COORD approved): the outline window is CAPPED at budgets.dpl_window_cap_um
    (default DPL_WINDOW_CAP_UM = 400) in each direction.  Taking the whole outline has no absolute bound, so the search
    cost grows without limit as dies get taller and denser, and on S81 service blocks it stalls the stage for hours: six
    units sat in one detailed_placement call for 2.3-8.6 h each, single-threaded, with no log line after DPL-1101, and
    svc_hi_dsdv_svc_rs__t5_att measured 21,022 s (5.84 h) in that one call on a 1106 x 2878 window.  The cost is in the
    SEARCH, not the landing: 92k-206k cells enter 3_5 displaced by the dpl_unstick hook and each is searched outward
    (tools/die_plan/dpl_unstick.py, "millions of sites per cell, no log output").
    The cap is sized from what passing runs actually use, never from the outline: across every run that finished this
    stage the largest displacement OpenROAD reported was 173.3 um (dsdv arm_A; the others 24.9 / 104.0 / 112.2 / 142.7
    um), so t5_att searched a 2878 um half-window to move nothing further than 142.7 um -- 95 % of the vertical extent it
    was given is dead.  400 um is 2.31x that 173.3 um worst case, 7.3x the 55 um face block that motivated widening past
    the 27 um ORFS default above, and 3.7x the deepest macro escape dpl_unstick has ever needed (farthest 109.3 um, "0
    without an exit" in every run).
    HONEST LIMIT, unsoftened: the tallest macro and the tallest fully-occupied contiguous band in these blocks have NOT
    been measured, so 400 um is not promised to clear every obstruction; a saturated band taller than the cap would
    leave a cell illegal where the whole-outline window would have placed it.  That is why the cap is a budget key --
    raise dpl_window_cap_um per plan, no code change -- and why the uncapped pass stays as the place-stage fallback
    (physical/common_flow/grt183_make.sh OT_DPL35_RELEGAL escalates the retry to the full core area).  Capability is
    deferred to the cells that need it, not removed.
    A small window is NOT automatically faster, and this change does not claim it is: col_h9_r2 pve3ab90e7 legalized in
    33 s on the 27 um ORFS default where its core-wide sibling pv11b6518d took 15 s, because a small window does more
    incremental row shifting.  On an easy block the window barely matters; the case rests on the hard blocks, where it
    is 85 s against 21,022 s."""
    v=budgets.get("dpl_legalizer")
    if v is None and tn is not None:
        on=list(budgets.get("dpl_legalizer_types") or [])
        if tn in on or tn.split("__")[0] in on:v="diamond"
    if v is None and diamond:v="diamond"
    if v is None and landing and not _dpl_off(budgets, tn):v="diamond"
    if v is None:return []
    if v!="diamond":raise SystemExit(f"gen phys: budgets.dpl_legalizer {v!r} is not 'diamond'")
    if outline is None:return ["export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer"]
    w,h=(int(math.ceil(float(x))) for x in outline)
    fw,fh=w,h
    cap=_dpl_window_cap(budgets)
    if cap:w,h=min(w,cap),min(h,cap)
    out=[f"export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {{{w} {h}}}"]
    if (w,h)!=(fw,fh):out.append(f"export OT_DPL_WINDOW_FULL = {fw} {fh}")
    return out


def _dpl_window_cap(budgets):
    """DPL-WINDOW-CAP 12-16: the per-direction cap in um for the diamond search window, or 0 for the old uncapped
    whole-outline behaviour.  budgets.dpl_window_cap_um overrides DPL_WINDOW_CAP_UM; 0 / false disables the cap so a
    plan that really needs the whole outline can have it without a code change.  Sizing and limits: _dpl_args."""
    v=budgets.get("dpl_window_cap_um", DPL_WINDOW_CAP_UM)
    if not S.valid_dpl_window_cap(v):
        raise SystemExit("gen phys: budgets.dpl_window_cap_um must be a finite nonnegative number or false")
    return 0 if v is False else math.ceil(float(v))


def _dpl_off(budgets, tn):
    """budgets.dpl_legalizer_off_types: types (or unsplit base names) that keep the ORFS default negotiation DPL
    although they carry FIRM landing bands (explicit plan choice; DIE-QC-66/PLAN 11-03 DPL class default-on)."""
    off=list(budgets.get("dpl_legalizer_off_types") or [])
    return tn is not None and (tn in off or tn.split("__")[0] in off)


def _cland_pinslot(budgets, tn, extra=()):
    """FLOW-11 10-30: ring slot flops fit next to their own bus-bit pin (OT_CLAND_PINSLOT=1).
    DEFAULT-ON since AUTOBUILD-PIPE-4 10-31 (OWNER 12.27 b: class fixes land enabled for all dies; a kit without
    landing-ring bands is unchanged by it). The legacy band-cursor fill is an explicit plan choice:
    budgets.cland_pinslot_off_types names the types (or unsplit base names) that keep it.  budgets.cland_pinslot_types
    and gen phys --cland-pinslot (extra) are kept for old plans/configs; they can only add, never remove."""
    off = list(budgets.get("cland_pinslot_off_types") or [])
    if tn in off or tn.split("__")[0] in off:
        return False
    return True



def _is_col_type(tn):
    return tn is not None and tn.split("__")[0].startswith("col_")


def _relay_fallback_max_frac(budgets, tn):
    """S81-TYPES-R2 11-16 (COORD CLOSURE-STRATEGY-2100 lever 2): a col kit fails closed at place when ANY relay group
    takes the old nearest-free fallback (relay_mid.tcl OT_RELAY_FALLBACK_MAX_FRAC = 0): an unfitted group means a hop
    over OT_RELAY_MID_MAX_HOP_UM (405) or no site, i.e. a plan relay-depth row, never a routable kit (col_h10_r0_p1:
    18 of 95 unfitted, hops 1,118-1,561 um, CTS -508.5).  budgets.relay_fallback_max_frac overrides (null = advisory)."""
    if "relay_fallback_max_frac" in budgets:
        return budgets["relay_fallback_max_frac"]
    return 0 if _is_col_type(tn) else None


def _relay_mid_fit(budgets, tn):
    """S81-TYPES-5 11-07 CHANNEL class (relay_mid.tcl FIT), opt-in three ways, absent = unchanged kits: plan-wide
    budgets.relay_mid_fit, per type budgets.relay_mid_fit_types (types or unsplit base names), or per kit-wave row
    through item_env (GEN env OT_RELAY_MID_FIT=1), so a pilot or a class batch needs no plan event."""
    if os.environ.get("OT_RELAY_MID_FIT") == "1" or budgets.get("relay_mid_fit"):
        return True
    if _is_col_type(tn) and budgets.get("relay_mid_fit") is not False:
        return True       # S81-TYPES-R2 11-16 (COORD lever 2): col types always FIT, so the fail-closed count below exists
    on = list(budgets.get("relay_mid_fit_types") or [])
    return tn is not None and (tn in on or tn.split("__")[0] in on)


def _relay_mid_fit_chain(budgets, tn):
    """FAM-S81-COL-R3 11-21 (relay_mid.tcl FIT CHAIN: each stage's previous leg measured from the previous stage's actual seat,
    so a chain reported fitted has every actual hop within the cap), opt-in, absent = unchanged kits: GEN env
    OT_RELAY_MID_FIT_CHAIN=1 (kit-wave item_env), plan-wide budgets.relay_mid_fit_chain, or per type
    budgets.relay_mid_fit_chain_types (types or unsplit base names)."""
    if os.environ.get("OT_RELAY_MID_FIT_CHAIN") == "1" or budgets.get("relay_mid_fit_chain"):
        return True
    on = list(budgets.get("relay_mid_fit_chain_types") or [])
    return tn is not None and (tn in on or tn.split("__")[0] in on)


def _relay_mid_stagger(budgets, tn):
    """FAM-S81-COL-H9R0-R3 11-21 (relay_mid.tcl STAGGER, FABLE-PD-S81-1100 fix 3: parallel relay chains with the same ends,
    e.g. the four xo slices of one bus, are moved apart perpendicular to their leg instead of sharing one line point and
    the bus repeater rows), opt-in, absent = unchanged kits: GEN env OT_RELAY_MID_STAGGER=1 (kit-wave item_env), plan-wide
    budgets.relay_mid_stagger, or per type budgets.relay_mid_stagger_types (types or unsplit base names)."""
    if os.environ.get("OT_RELAY_MID_STAGGER") == "1" or budgets.get("relay_mid_stagger"):
        return True
    on = list(budgets.get("relay_mid_stagger_types") or [])
    return tn is not None and (tn in on or tn.split("__")[0] in on)


def _relay_mid_re(budgets, tn, die=None):
    """FABLE-FIX-KV-HG 11-18: the relay-station name regex of relay_mid.tcl (group = first capture), in order: GEN env
    OT_RELAY_MID_RE (kit-wave item_env: a pilot or a class batch needs no plan event), per type
    budgets.relay_mid_re_types {type or unsplit base name: regex}, plan-wide budgets.relay_mid_re, else RELAY_MID_RE.
    Why: the default only knows the S81 u_y_* relays, so every KV kit logged "OT_RELAY_MID placed 0 relay flops" and GPL
    left the hst g/t1/t2 pipeline of the hg / hgi types bunched (kv3_hgi_v4: hst_t2 -> head e0 1,000 um, 1,170 ends at
    -255 ps; lpad -> hst_g 957 um, 469 ends at -305 ps).  RELAY_MID_RE_KV is the regex of those chains."""
    e = os.environ.get("OT_RELAY_MID_RE")
    if e:
        return e
    per = budgets.get("relay_mid_re_types") or {}
    if tn is not None:
        for k in (tn, tn.split("__")[0]):
            if k in per:
                return per[k]
    # FABLE-FIX-QC-COLL 11-21: per-die default below the plan keys (RELAY_MID_RE_DIE; a die without an entry keeps RELAY_MID_RE)
    return budgets.get("relay_mid_re", RELAY_MID_RE_DIE.get(die, RELAY_MID_RE))


def _stage_seat_on(P, tn):
    """S81-STAGE-SEAT 11-25: OT_STAGE_SEAT knob (stage_seat.enabled): the bind's own stage chains (u_bin_*, u_lpad_*, u_d<D>_*) are
    seated by relay_mid.tcl like the u_y_* relays.  Off = byte-identical kits."""
    import stage_seat as SS
    die = P.die.get("name") if isinstance(getattr(P, "die", None), dict) else None
    return SS.enabled(P.budgets, tn, die)


def _stage_seat_re(P, tn, rtl_files, base_re):
    """the relay regex widened by one alternative per stage-module instance of the bound RTL (stage_seat.widen); base_re unchanged when off"""
    if not _stage_seat_on(P, tn):
        return base_re
    import stage_seat as SS
    texts = [Path(f).read_text(errors="replace") for f in rtl_files if Path(f).suffix in (".sv", ".v") and Path(f).is_file()]
    return SS.widen(base_re, texts, os.environ.get("OT_STAGE_SEAT_RE_EXTRA") or None)


def _relay_mid_tail(budgets, tn):
    """FABLE-FIX-KV-HG 11-18 (relay_mid.tcl OT_RELAY_MID_TAIL), opt-in three ways, absent = unchanged kits: plan-wide
    budgets.relay_mid_tail, per type budgets.relay_mid_tail_types (types or unsplit base names), or GEN env
    OT_RELAY_MID_TAIL=1 (item_env).  A chain tail that broadcasts to fixed sinks spread wider than the even hop sits at
    the sink centroid (stations at L*j/n, not L*j/(n+1))."""
    if os.environ.get("OT_RELAY_MID_TAIL") == "1" or budgets.get("relay_mid_tail"):
        return True
    on = list(budgets.get("relay_mid_tail_types") or [])
    return tn is not None and (tn in on or tn.split("__")[0] in on)


def _relay_mid_half(budgets, tn):
    """OPUS-FIX-S81-SLICEC 11-20 (relay_mid.tcl HALF; S81 slice C class A/C): regexes on hard-core instance names whose outputs
    launch on the falling edge (src) / whose inputs land on the falling edge (sink); a relay hop from / to such a core gets
    half the length of a full hop.  GEN env OT_RELAY_MID_HALF_SRC_RE / OT_RELAY_MID_HALF_SINK_RE (item_env), per type
    budgets.relay_mid_half_types {type or unsplit base name: {"src": re, "sink": re}}, plan-wide budgets.relay_mid_half;
    -> (src, sink), None each = no export (unchanged kits)."""
    v = budgets.get("relay_mid_half") or {}
    per = budgets.get("relay_mid_half_types") or {}
    if tn is not None:
        for k in (tn, tn.split("__")[0]):
            if k in per:
                v = per[k]
                break
    out = []
    for key, env in (("src", "OT_RELAY_MID_HALF_SRC_RE"), ("sink", "OT_RELAY_MID_HALF_SINK_RE")):
        r = os.environ.get(env) or v.get(key) or None
        if r is not None:                     # `RE[=W];RE[=W]..` (relay_mid.tcl rm_half_list), W in (0, 1]
            if any(c.isspace() for c in r):
                raise ValueError(f"relay_mid_half {key} must not hold white space: {r!r}")
            for e in filter(None, r.split(";")):
                m = re.match(r"^(.*)=([0-9.]+)$", e)
                re.compile(m.group(1) if m else e)
                if m and not 0 < float(m.group(2)) <= 1:
                    raise ValueError(f"relay_mid_half {key} weight must be in (0, 1]: {e!r}")
        out.append(r)
    return tuple(out)


def _relay_mid_half_exports(budgets, tn):
    src, sink = _relay_mid_half(budgets, tn)
    mk = lambda v: v.replace("$", "$$")             # config.mk is a make include: $ of a regex anchor is $$
    return ([f"export OT_RELAY_MID_HALF_SRC_RE = {mk(src)}"] if src else []) + \
           ([f"export OT_RELAY_MID_HALF_SINK_RE = {mk(sink)}"] if sink else [])


CORE_PIN_W = 0.1              # CORE-PIN-RELAY-1930: hop share of a pin hop (30 um of the 300-um generator hop)


def _core_pin_relay(budgets, tn):
    """CORE-PIN-RELAY-1930 (FABLE-PD-S81-1840 section 4 lever P, all dies; opt-in, absent = byte-identical kits): seat the
    registers next to every hard-core signal pin AT the pin.  On: GEN env OT_CORE_PIN_RELAY (1 = every hard core, or a regex
    on core instance names; item_env, so a pilot needs no plan event), per type budgets.core_pin_relay_types (types or
    unsplit base names), or plan-wide budgets.core_pin_relay (true, or {"re", "w", "hop_um"}).
    -> None, or dict(re, w, hop_um): relay_mid.tcl PIN (OT_RELAY_MID_PIN = re=w, OT_RELAY_MID_PIN_HOP_UM) + FIT (the cluster
    footprint outside every halo) and core_out_land.tcl (a single-load landing flop at its output pin, in and out)."""
    v = budgets.get("core_pin_relay")
    e = os.environ.get("OT_CORE_PIN_RELAY")
    on = bool(e) or bool(v)
    per = list(budgets.get("core_pin_relay_types") or [])
    if not on and not (tn is not None and (tn in per or tn.split("__")[0] in per)):
        return None
    cfg = dict(v) if isinstance(v, dict) else {}
    r = e if e and e != "1" else cfg.get("re", ".")
    if any(c.isspace() or c == ";" for c in r):
        raise ValueError(f"core_pin_relay re must hold no white space or ';': {r!r}")
    re.compile(r)
    w = float(cfg.get("w", CORE_PIN_W))
    if not 0 < w <= 1:
        raise ValueError(f"core_pin_relay w must be in (0, 1]: {w!r}")
    hop = float(cfg.get("hop_um", _CBC_REACH_UM()))
    return dict(re=r, w=w, hop_um=hop)


def _CBC_REACH_UM():
    import cbc_rules
    return cbc_rules.REACH_UM_PER_HOP


def _core_pin_relay_exports(budgets, tn):
    c = _core_pin_relay(budgets, tn)
    if not c:
        return []
    return [f"export OT_RELAY_MID_PIN = {c['re'].replace('$', '$$')}={c['w']:g}",
            f"export OT_RELAY_MID_PIN_HOP_UM = {c['hop_um']:g}", "export OT_CORE_IN_LAND = 1"]


def _relay_mid_soft_frac(budgets, tn):
    """FABLE-FIX-KV-HG 11-18 (relay_mid.tcl OT_RELAY_MID_SOFT_FRAC, default 0.02 in the script): GEN env OT_RELAY_MID_SOFT_FRAC
    (item_env), per type budgets.relay_mid_soft_frac_types {type or unsplit base name: fraction}, plan-wide
    budgets.relay_mid_soft_frac; None = no export (unchanged kits)."""
    e = os.environ.get("OT_RELAY_MID_SOFT_FRAC")
    if e:
        return float(e)
    per = budgets.get("relay_mid_soft_frac_types") or {}
    if tn is not None:
        for k in (tn, tn.split("__")[0]):
            if k in per:
                return float(per[k])
    v = budgets.get("relay_mid_soft_frac")
    return None if v is None else float(v)


def _relay_hop_fail(budgets, tn):
    """S81-COLGEN-3 11-17 (S81-TYPES-R3): relay_mid.tcl fails on a relay chain hop above 405 um (OT_RELAY_POLY_FAIL) -- plan-wide
    budgets.relay_hop_fail, per type budgets.relay_hop_fail_types (types or unsplit base names), or GEN env
    OT_RELAY_POLY_FAIL=1.  Off by default: it is switched on once relay_depth.py rows cover every chain of the type."""
    if os.environ.get("OT_RELAY_POLY_FAIL") == "1" or budgets.get("relay_hop_fail"):
        return True
    on = list(budgets.get("relay_hop_fail_types") or [])
    return tn is not None and (tn in on or tn.split("__")[0] in on)


def _ft_polarity_local(budgets, tn):
    """S81-STRIP 11-16 (t47 ft2_o/ft6_o CTS -3956 ps: the QN inverter + port buffer of a face-edge FT station landed ~1000 um
    from the station): ft_polarity_local.tcl keeps the polarity inverter beside its station.  Opt-in three ways like
    relay_mid_fit, absent = unchanged kits: GEN env OT_FT_POLARITY_LOCAL=1, plan-wide budgets.ft_polarity_local, or per
    type budgets.ft_polarity_local_types (types or unsplit base names)."""
    if os.environ.get("OT_FT_POLARITY_LOCAL") == "1" or budgets.get("ft_polarity_local"):
        return True
    on = list(budgets.get("ft_polarity_local_types") or [])
    return tn is not None and (tn in on or tn.split("__")[0] in on)


def _ft_polarity_local_exports(budgets, tn, kd=None):
    """Emit the optional native group selector and its authored data table."""
    groups = budgets.get("ft_polarity_local_group_by_type") or {}
    authored = budgets.get("ft_polarity_local_sites_by_type") or {}
    table = Path(kd) / "ft_polarity_local_sites.tsv" if kd is not None else None
    if tn not in authored and table is not None:
        table.unlink(missing_ok=True)
    if tn not in groups:
        if tn in authored:
            raise ValueError(f"{tn}: authored FT polarity sites require an exact group selector")
        return ["export OT_FT_POLARITY_LOCAL = 1"] if _ft_polarity_local(budgets, tn) else []

    group = groups[tn]
    if not isinstance(group, str) or not re.fullmatch(S.FT_POLARITY_GROUP_PATTERN, group):
        raise ValueError(f"{tn}: invalid native FT polarity station group {group!r}")
    exports = ["export OT_FT_POLARITY_LOCAL = 1", f"export OT_FT_POLARITY_LOCAL_GROUP = {group}"]
    if tn in authored:
        rows = authored[tn]
        if not isinstance(rows, (list, tuple)) or not rows:
            raise ValueError(f"{tn}: authored FT polarity sites need a nonempty bit/site table")
        if table is None:
            raise ValueError(f"{tn}: authored FT polarity sites require a kit directory")
        sites = {}
        for row in rows:
            if (not isinstance(row, (list, tuple)) or len(row) != 3 or type(row[0]) is not int or row[0] < 0
                    or not all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in row[1:])):
                raise ValueError(f"{tn}: invalid authored FT polarity bit/site {row!r}")
            bit, x, y = row
            if bit in sites:
                raise ValueError(f"{tn}: duplicate authored FT polarity bit {bit}")
            sites[bit] = (x, y)
        table.write_text("".join(f"{bit}\t{x:.12g}\t{y:.12g}\n" for bit, (x, y) in sorted(sites.items())))
        exports.append(f"export OT_FT_POLARITY_LOCAL_SITES = /work/{table.name}")
    return exports


# OWNER 11-29 (tools become die defaults once tests + release gate pass): dies where the C-STATION-BIT-SCRAMBLE census finds the
# class (S81 4 types; HEAD / QC 0, KV explicit sites).  Types without ft_slots keep byte-identical configs.
FT_LANE_MONO_DEFAULT_DIES = ("s81",)
# 11-30 (OWNER 11-29 22:35, defaults with measured harm go off): only the kv_leaf family measured a gain (t3 hops > 405 95 -> 0,
# t4 117 -> 89, GRT t4 neutral/better).  leaf t33 GRT got worse (TT WNS -13 -> -28, input-port hold -45 -> -94, overflow +8 %).
FT_LANE_MONO_DEFAULT_TYPES = ("ot_s81sl_kv_leaf",)


def _ft_lane_mono(budgets, tn, die=None, ft=False):
    """C-STATION-BIT-SCRAMBLE (STATION-BITORDER 11-27; face_flops.tcl OT_FT_LANE_MONO): chain-planned core exits for ft station
    banks.  DEFAULT ON for the ft-slot FT_LANE_MONO_DEFAULT_TYPES of FT_LANE_MONO_DEFAULT_DIES.  Off: GEN env OT_FT_LANE_MONO=0 (kit-wave item_env;
    the kill switch) or plan budgets.ft_lane_mono false.  Elsewhere opt-in: env =1, plan budgets.ft_lane_mono true, or per type
    budgets.ft_lane_mono_types (types or unsplit base names)."""
    env = os.environ.get("OT_FT_LANE_MONO", "").strip()
    if env in ("0", "1"):
        return env == "1"
    if budgets.get("ft_lane_mono"):
        return True
    on = list(budgets.get("ft_lane_mono_types") or [])
    if tn is not None and (tn in on or tn.split("__")[0] in on):
        return True
    return (bool(ft) and die in FT_LANE_MONO_DEFAULT_DIES and tn is not None and tn.split("__")[0] in FT_LANE_MONO_DEFAULT_TYPES
            and budgets.get("ft_lane_mono") is not False)


def _ft_lane_mono_exports(budgets, tn, die=None, ft=False):
    """config.mk exports of the flag and its two tuning knobs (GEN env, validated; the knobs only travel with the flag)"""
    if not _ft_lane_mono(budgets, tn, die, ft):
        return []
    out = ["export OT_FT_LANE_MONO = 1"]
    for key in ("OT_FT_LANE_MONO_RING_UM", "OT_FT_LANE_MONO_FILL"):
        v = os.environ.get(key, "").strip()
        if v:
            try:
                ok = math.isfinite(float(v)) and float(v) > 0
            except ValueError:
                ok = False
            if not ok:
                raise ValueError(f"{key} must be a positive number, got {v!r}")
            out.append(f"export {key} = {v}")
    return out


def _relay_polylines(P, tn):
    """FIX-RELAYPOLY 11-14 (FABLE-REVIEW-COL R-COL-4): opt-in plan partition_types.<t>.relay_polylines = [{group_re, sink,
    polyline_um [[x, y], ...], max_hop_um}], absent = unchanged kits.  One point = the source point of a soft-source head
    (GPL-placed lpl flop): the chain becomes placeable and takes the automatic wall-avoiding path from it.  relay_mid.tcl (OT_RELAY_POLY=1) spreads the stations of
    every chain with a group matching group_re evenly along the polyline (round the macro wall) instead of on the straight
    source-sink line.  Returns the validated entries (a list, possibly empty)."""
    t = (getattr(P, "types", None) or {}).get(tn) or {}
    out = []
    for e in t.get("relay_polylines") or []:
        pts = [(float(p[0]), float(p[1])) for p in e.get("polyline_um") or []]
        if not e.get("group_re") or len(pts) < 1:
            raise SystemExit(f"relay_polylines[{tn}]: group_re and >= 1 polyline_um point (1 = soft-head source point, auto path) required: {e}")
        out.append(dict(group_re=str(e["group_re"]), pts=pts, max_hop_um=float(e.get("max_hop_um", 405))))
    return out


def write_relay_polylines(P, tn, kd):
    """kd/relay_polylines.txt for OT_RELAY_POLY_FILE (lines: re:<group_re> x y x y ...); returns the entry count."""
    ents = _relay_polylines(P, tn)
    if ents:
        (Path(kd) / "relay_polylines.txt").write_text("".join(
            "re:%s %s\n" % (e["group_re"], " ".join("%g %g" % p for p in e["pts"])) for e in ents))
    return len(ents)


def _relay_poly_on(P, tn):
    return bool(_relay_polylines(P, tn)) or os.environ.get("OT_RELAY_POLY") == "1"


def _gutter_block_um(budgets, tn):
    """S81-TYPES-5 11-07 NARROW-GUTTER class (gutter_block.tcl + gutter_release.tcl): the gap threshold in um, or None.
    GEN env OT_GUTTER_BLOCK_UM (kit-wave item_env) wins; else budgets.gutter_block_um, for every macro type, or only
    for budgets.gutter_block_types when that list is given."""
    v = os.environ.get("OT_GUTTER_BLOCK_UM")
    if v:
        return float(v) if float(v) > 0 else None
    v = budgets.get("gutter_block_um")
    if not v:
        return None
    on = budgets.get("gutter_block_types")
    if on is not None and not (tn is not None and (tn in on or tn.split("__")[0] in on)):
        return None
    return v


def native_sram_paths_on(tn, env=None):
    """SVC-KIT 12-05 (census C-SVC-MPL0020-STALE-MACRO, S81 svc_lo t3): project the planned SRAM instance names through the kit's own
    Yosys elaboration (native_sram_paths.py: macro_place.tcl and pdn.tcl follow the genblkN scopes; a planned SRAM with no exact or
    unique match fails rtl_lint by name, before synthesis, instead of MPL-0020 after it).  Default on for S81 svc_lo_* types (the measured class: 8 svc_lo types);
    OT_NATIVE_SRAM_PATHS=1 opts any type in, =0 turns it off."""
    v = (os.environ if env is None else env).get("OT_NATIVE_SRAM_PATHS", "").strip()
    return v == "1" or (v != "0" and str(tn).startswith("svc_lo_"))


def _macros_all_plan_fixed(t):
    """KW-FIX-45 11-12 (COORD ruling, PHY MPL-0006): a hard-wrapper type (type.hard) has every macro placed and fixed by the plan
    (macro_place.tcl place_macro -exact), so rtl_macro_placer is skipped (macro_skip_rtlmp.tcl).  Other types: False."""
    return bool(t.get("hard")) and (bool(t.get("hard_cores")) or S.full_area_hard_ip(t))


def _gutter_block_keep(budgets, tn):
    """GUTTER-KEEP 11-23 (FABLE-OPEN-KV, KV rc118): keep the gutter blockages after global placement (gutter_release.tcl re-cuts
    them around fixed cells instead of removing them).  Measured on kv3_pc_v3: the GPL-only form leaves 865 / 1316 / 1194 cells in
    the 8.64 um pcc|pcf slits at 3_place (resizer wire buffers, chain cells legalised back in) and the nets cross the macro.
    GEN env OT_GUTTER_BLOCK_KEEP (1 / 0) wins; else budgets.gutter_block_keep_types lists the types (type or unsplit base)."""
    v = os.environ.get("OT_GUTTER_BLOCK_KEEP", "").strip()
    if v:
        return v == "1"
    on = budgets.get("gutter_block_keep_types") or []
    return tn is not None and (tn in on or tn.split("__")[0] in on)


def _gutter_block_min_span_um(budgets):
    """S81-TYPES-7-COLH 11-08 (class C ROM walls): only gaps whose facing span is >= this many um get a gutter
    blockage (GEN env OT_GUTTER_BLOCK_MIN_SPAN_UM wins, else budgets.gutter_block_min_span_um); None = every gap
    (the 11-07 behaviour).  A long span picks the gap between two 221-um ROM-element walls and leaves the short
    ROM/relay gaps, whose logic must stay in place (COLH-1 vS2: blocking every gap < 45 um doubled the wire)."""
    v = os.environ.get("OT_GUTTER_BLOCK_MIN_SPAN_UM") or budgets.get("gutter_block_min_span_um")
    return float(v) if v and float(v) > 0 else None


# FW-ROWS-1 11-09 (DIE-QC-97, COORD class: sle_fw_v2, slw_fw_v3, slw_fw_v2, slw_fw_v1 all GRT-0116 in the N-face
# x_ctl_i / cws0_i ring_ff column strip): every sle_fw* / slw_fw* type takes every 2nd strip row by default.  A plan
# cland_strip_rows_types entry (type or base) still wins, and 1 opts a type out; other families are unchanged.
CLAND_STRIP_ROWS_FAMILY_RE = re.compile(r"^(sle|slw)_fw_")
CLAND_STRIP_ROWS_FAMILY_DEFAULT = 2


ABC_RECIPES = ("stock", "kit")      # physical/common_flow/abc_<name>.script; stock = the ORFS abc_speed.script, unchanged
ABC_RECIPE_DEFAULT = "kit"
ABC_TARGET_PS_DEFAULT = 600


def _abc_recipe(budgets, tn):
    """KIT-SYNTH-TARGET-1119 (FABLE-CLOSURE-STRATEGY lever 2): the ABC recipe of type tn's kit synthesis.  Kit-owned scripts live in
    physical/common_flow/abc_<name>.script (placeholder @D@ = the delay target, ps); `stock` leaves the ORFS abc_speed.script, which
    carries no delay target (no {D}), alone.  A gen-environment OT_ABC_RECIPE (kit-wave item_env, per-row) wins, then
    budgets.abc_recipe_types {type or unsplit base: name}, then budgets.abc_recipe, then ABC_RECIPE_DEFAULT.  keep_hierarchy /
    ot_dp_dly_keep modules are untouched: the recipe replaces only the script text of the same yosys `abc` call."""
    v = os.environ.get("OT_ABC_RECIPE", "").strip()
    if not v:
        per = budgets.get("abc_recipe_types") or {}
        v = per.get(tn, per.get(tn.split("__")[0])) if tn is not None else None
        v = v or budgets.get("abc_recipe") or ABC_RECIPE_DEFAULT
    if v not in ABC_RECIPES:
        raise ValueError(f"abc recipe {v!r} is not one of {ABC_RECIPES}")
    return v


def _abc_target_ps(budgets):
    v = os.environ.get("OT_ABC_TARGET_PS", "").strip() or budgets.get("abc_target_ps") or ABC_TARGET_PS_DEFAULT
    v = float(v)
    if not v > 0:
        raise ValueError("abc target ps must be > 0")
    return int(v) if v == int(v) else v


def _abc_install(budgets, tn, kd, repo):
    """Write kd/abc_kit.script for a non-stock recipe (the run script copies it over abc_speed.script in the container)."""
    r = _abc_recipe(budgets, tn)
    if r == "stock":
        return None
    text = _common_flow_file(f"abc_{r}.script", repo).read_text().replace("@D@", str(_abc_target_ps(budgets)))
    text = "".join(l for l in text.splitlines(True) if not l.lstrip().startswith("#"))
    (kd / "abc_kit.script").write_text(text)
    return r


def _cland_strip_rows(budgets, tn):
    """DIE-QC-97 11-09 opt-in: the OT_CLAND_STRIP_ROWS of type tn from budgets.cland_strip_rows_types (type, then its
    unsplit base name) else budgets.cland_strip_rows; None (absent or 1) = unchanged kit.  landing_placement.tcl takes
    every n-th row of the N/S ring_ff column strip, clamped to what the band depth fits, so the pin-facing band edge
    is 1/n FIRM instead of 100 % (sle_fw_v2__cl69f5e854 x_ctl_i / cws0_i: 3304 / 2721 flops in an 11.61-um strip,
    GRT-0116 with its 3 overflow edges in that strip's top gcell row)."""
    per = budgets.get("cland_strip_rows_types") or {}
    v = per.get(tn, per.get(tn.split("__")[0])) if tn is not None else None
    if v is None and tn is not None and CLAND_STRIP_ROWS_FAMILY_RE.match(tn):
        v = CLAND_STRIP_ROWS_FAMILY_DEFAULT
    if v is None:
        v = budgets.get("cland_strip_rows")
    return int(v) if v and int(v) > 1 else None


def _cland_strip_density(budgets, tn):
    """LAND-RING-2 11-12 opt-in: OT_CLAND_STRIP_DENS (FIRM ring flops per um2 of the N/S ring_ff face strip) of type tn
    from budgets.cland_strip_density_types (type, then its unsplit base name) else budgets.cland_strip_density; None
    (absent or 0) = unchanged kit.  landing_placement.tcl derives each ring's strip row pitch from its own flop density
    (rows = max(asked rows, ceil(rows-1 density / target)), clamped to the band depth), so no per-type row list is
    needed; an explicit cland_strip_rows(_types) still sets a floor.  A gen-environment OT_CLAND_STRIP_DENS (kit-wave
    item_env, pilots) wins over the plan; 0 there opts the type out."""
    ev = os.environ.get("OT_CLAND_STRIP_DENS")
    if ev is not None and ev.strip() != "":
        return float(ev) if float(ev) > 0 else None
    per = budgets.get("cland_strip_density_types") or {}
    v = per.get(tn, per.get(tn.split("__")[0])) if tn is not None else None
    if v is None:
        v = budgets.get("cland_strip_density")
    return float(v) if v and float(v) > 0 else None


FACE_NS_DENSE_PINS_PER_UM = 4.0     # FACE-NS-DENSE-1 reference value (not a default): S81 strip t25 leafdn_i0, 598 pins / 124.3 um = 4.8 on the south face
FACE_NS_DENSE_MIN_PINS = 256


def face_ns_dense(pins, per_um=FACE_NS_DENSE_PINS_PER_UM, min_pins=FACE_NS_DENSE_MIN_PINS):
    """[(port, face, pins, pins/um)] of the N/S bus windows of one type (type_pins rows) at or above per_um with at
    least min_pins pins: their pin registers fill every row behind the pins when the bank is solid."""
    xs = {}
    for name, _bit, _layer, x, _y, face in pins:
        if face in ("N", "S"):
            xs.setdefault((name, face), []).append(float(x))
    out = []
    for (name, face), v in sorted(xs.items()):
        span = max(v) - min(v)
        if len(v) >= min_pins and span > 0 and len(v) / span >= per_um:
            out.append((name, face, len(v), round(len(v) / span, 2)))
    return out


def _face_flop_ns_config(budgets, tn, pins=None):
    """NS pin-register row geometry.  budgets.face_flop_ns_types {type or base: {row_stride, inset_rows}} wins.
    FACE-NS-DENSE-1 (FABLE-FIX-S81-STRIP 11-18, COORD ruling (a)): OPT-IN, default off.  Only when the plan sets
    budgets.face_flop_ns_dense_pins_per_um > 0, a type without an entry that has an N/S bus window of at least that many
    pins/um and >= 256 pins takes row stride 2 (on S81 every bus is planned at 4.6-4.8 pins/um: 4.0 fires on 387 of 395
    types, so the family row face_flop_ns_types is the normal form).
    Measured on S81 leaf t25__cl431c660f: the solid bank (595 flops in 12 full rows on 598 pins) ended GRT with 1,022
    overflow after 30 extra iterations (M6 568, M8 347, all 101 gcells on the bank); stride 2 (24 rows, 24-31 flops
    per row) ended at 0 after 21.  No environment override."""
    per = budgets.get("face_flop_ns_types") or {}
    v = per.get(tn, per.get(tn.split("__")[0]))
    if v is None:
        lim = budgets.get("face_flop_ns_dense_pins_per_um")
        if pins is None or not lim or float(lim) <= 0 or not face_ns_dense(pins, float(lim)):
            return []
        v = {"row_stride": 2, "inset_rows": 0}
    return [f"export OT_FF_NS_ROW_STRIDE = {int(v.get('row_stride', 1))}",
            f"export OT_FF_NS_INSET_ROWS = {int(v.get('inset_rows', 0))}"]
def _vpw_xr_mid(budgets, tn):
    """XR-MID-1 (S81-GEOM-OPUS 11-18, FABLE-PD-S81-0855 fix 2) opt-in: budgets.vpw_xr_mid_types {type or base:
    {min_um, d_um}} -> OT_S81_VPW_XR_MID=min:d for s81_vpw_bank.tcl.  When the VS-to-bank distance is over min_um the
    XR cohort (g_xr flops of the VPW write port) is placed FIRM on the VS-to-bank line at min(d_um, W/2) from the VS
    core instead of at the bank, and is clocked by its nearest tap (0 cycles, no RTL change).  [] = unchanged kit."""
    per = budgets.get("vpw_xr_mid_types") or {}
    v = per.get(tn, per.get(tn.split("__")[0])) if tn is not None else None
    if not v:
        return []
    return [f"export OT_S81_VPW_XR_MID = {float(v.get('min_um', 600)):g}:{float(v.get('d_um', 500)):g}"]


def _vpw_bank_aff(budgets, tn):
    """BANK-AFF (OPUS-FIX-S81-LEAF-R10 11-22, S81-VPW-XRB) opt-in: budgets.vpw_bank_aff_types [type or base, ...] ->
    OT_S81_VPW_BANK_AFF=1 for s81_vpw_bank.tcl: every bank-k VPW FF is sited at bank u_b<k>, not at the nearest of either
    bank (0 cycles, no RTL change).  [] = unchanged kit."""
    per = budgets.get("vpw_bank_aff_types") or []
    if tn is None or not (tn in per or tn.split("__")[0] in per):
        return []
    return ["export OT_S81_VPW_BANK_AFF = 1"]


def _face_flop_ew(budgets, tn):
    """QC-S28-VISFORM 11-12 opt-in (FW-EFACE-BIN): budgets.face_flop_ew_types {type, base or family prefix: {cpitch_sites,
    row_stride}} -> the face_flops.tcl E/W band form (OT_FF_EW_CPITCH_SITES column pitch in sites, default 40;
    OT_FF_EW_ROW_STRIDE s = column c takes rows with (row + c) mod s = 0, default 1).  [] = unchanged kit.
    FACE-EW-INSET (FABLE-FIX-KV-PV-SINKSPREAD 11-22): inset_um {E|W: um} -> OT_FF_EW_INSET_UM "E:u W:u", the band of that
    face starts u um inside the core edge (a type-split cut face whose register bank must leave room for a clock tap)."""
    per = budgets.get("face_flop_ew_types") or {}
    # type, then its unsplit base, then the longest family prefix ("sle_fw" covers sle_fw_v1__cl.., sle_fw_v3)
    v = per.get(tn, per.get(tn.split("__")[0])) if tn is not None else None
    if v is None and tn is not None:
        v = next((per[k] for k in sorted(per, key=len, reverse=True) if tn.startswith(k + "_")), None)
    if not v:
        return []
    out = []
    if int(v.get("cpitch_sites") or 0) > 0:
        out.append(f"export OT_FF_EW_CPITCH_SITES = {int(v['cpitch_sites'])}")
    if int(v.get("row_stride") or 0) > 1:
        out.append(f"export OT_FF_EW_ROW_STRIDE = {int(v['row_stride'])}")
    ins = {f: float(u) for f, u in sorted((v.get("inset_um") or {}).items()) if float(u) > 0}
    if ins:
        out.append("export OT_FF_EW_INSET_UM = " + " ".join(f"{f}:{u:g}" for f, u in ins.items()))
    return out


def _cland_pinslot_dense(budgets, tn):
    """DIE-KV-62/stations 11-02 opt-in: budgets.cland_pinslot_dense_types names the types (or unsplit base names) whose
    y-column pinslot rows pack the ring slot flops body to body (OT_CLAND_PINSLOT_DENSE=1, landing_placement.tcl);
    absent/empty = unchanged kits."""
    on = list(budgets.get("cland_pinslot_dense_types") or [])
    return tn in on or tn.split("__")[0] in on

# OT_PLACE_DENSITY (S81-SVC-OWNER 12-19, COORD via CLOSURE-SVC-HI): explicit, density-only generator knob.  OT_CONS_KIT also swaps the
# pre-global-place script and caps the layer, so it cannot test density alone.  Unset = the kit is byte-identical; set = config.mk
# `export PLACE_DENSITY = <value>` written exactly (format :g), refused outside PLACE_DENSITY_MIN..PLACE_DENSITY_MAX.  The env key is
# a kit-wave A/B key, so the spec's ENV-PROVENANCE records it.
PLACE_DENSITY_MIN, PLACE_DENSITY_MAX = 0.2, 0.7


def place_density_override(cfg, env=None):
    """OT_PLACE_DENSITY -> rewrite the one `export PLACE_DENSITY = ` line of cfg in place; returns the value or None when unset.
    ValueError on a non-number, a value outside 0.2..0.7, or a cfg without exactly one PLACE_DENSITY line."""
    env = os.environ if env is None else env
    raw = str(env.get("OT_PLACE_DENSITY", "")).strip()
    if not raw:
        return None
    try:
        v = float(raw)
    except ValueError:
        raise ValueError(f"OT_PLACE_DENSITY={raw!r}: not a number")
    if not (PLACE_DENSITY_MIN <= v <= PLACE_DENSITY_MAX):
        raise ValueError(f"OT_PLACE_DENSITY={raw!r}: outside {PLACE_DENSITY_MIN:g}..{PLACE_DENSITY_MAX:g}")
    idx = [k for k, c in enumerate(cfg) if c.startswith("export PLACE_DENSITY = ")]
    if len(idx) != 1:
        raise ValueError(f"OT_PLACE_DENSITY: config has {len(idx)} PLACE_DENSITY lines, expected exactly 1")
    cfg[idx[0]] = f"export PLACE_DENSITY = {v:g}"
    return v


# KW-FIX-24/CONSKIT 11-06 (OWNER standing rule, COORD 21:5x): a type row that failed congestion or setup gets a
# conservative re-kit in the next batch relaunch.  Opt-in per row through the kit wave item_env (gen.py phys env),
# OFF by default: without OT_CONS_KIT=1 the kit (config.mk and every file) is byte-identical.
#   OT_CONS_KIT=1            enable
#   OT_CONS_UTIL=U           PLACE_DENSITY = min(kit value, U)            (default 0.35)
#   OT_CONS_MAX_LAYER=Mk     signal routing ceiling                       (default M6)
#   OT_CONS_PIN_LAYER_ADJ=A  GRT capacity cut on the layers kept above Mk only for pin access (default 0.9)
#   OT_MIDFLOP_RE=re         POST_GLOBAL_PLACE hook cons_midflop.tcl: matching one-sink output flops move to the midpoint of their wire (no netlist change)
# The ceiling never drops below the highest layer the type's own pins use (io.tcl place_pin: face buses, clock /
# reset pins on partition_signal_max, face_layers M8, bump pins; signal pins of staged hard-macro LEFs): GRT stops
# with "Pin .. does not have geometries below the max routing layer" otherwise.  Those pin-only layers stay in
# MAX_ROUTING_LAYER and get set_global_routing_layer_adjustment A in the PRE_GLOBAL_ROUTE hook (cons_grt_pre.tcl), so
# GRT/DRT use them for the pin stub, not for the net.  The density cap is floored at GPL's own lower bound + 0.01
# (cons_gpl_pre.tcl): a target below the cell area (fixed plan outline) is a GPL-0302 stop, not a conservative form.
# Registered faces need no switch: every port is registered at both pins by construction (schema.py conventions,
# face_flops.tcl FIRM at the pin); an extra stage per face is a plan event (lane fixed_cycles / bus pads).
# CONS-OVERMACRO-1 11-09 (DIE-QC-97, GRT-0116 of the CONS kits slw_sc_v3, sle_su_l0 x2, sle_su_l1): a staged hard
# macro whose LEF OBS reaches Mk leaves only M(k+1) (one direction) and M(k+2) (the other) over its whole area, so the
# signal ceiling never drops below M(k+2) (capped at the kit top) and those layers get no pin-access cut.  With the SU
# lanes / SC core (OBS M1-M5) the M7 cut to 10 % left every vertical net that crosses a macro (lane3 c_i feed over
# lane2, the M7-planned rsn/rsf ft over lanes 4-7, the x_su_l1_ctl ft past u_core) about 0.1 x 6000 tracks over a
# 415-um lane, so GRT piled them into the 13-19 um side channels between macro and die edge.
CONS_KIT_UTIL = 0.35
CONS_KIT_MAX_LAYER = "M6"
CONS_KIT_PIN_LAYER_ADJ = 0.9
_CONS_PLACE_PIN_LAYER = re.compile(r"^\s*place_pin\b[^\n]*?\s-layer\s+(M\d+)\b", re.M)


def cons_kit_settings(env=None, layer_budget=None):
    """OT_CONS_* env -> dict(util, max_layer, pin_layer_adj), or None when OT_CONS_KIT is unset / 0.
    OT_CONS_MAX_LAYER is a routing layer M2..M9.  OWNER 12-18 ("go with M11 immediately"): M10 / M11 also, but ONLY when
    stack13.resolve(layer_budget, env) lifts this kit to that very layer through the plan's listed exception
    (layer_budget.stack_exception max = that layer, OT_GEN_STACK13_MAX = that layer).  The density clamp (OT_CONS_UTIL)
    is unchanged, so an M11 arm keeps the placement density of its failed M9 cons arm (m11_exception M9-PAIR)."""
    env = os.environ if env is None else env
    on = str(env.get("OT_CONS_KIT", "")).strip()
    if on in ("", "0"):
        return None
    if on != "1":
        raise ValueError(f"OT_CONS_KIT={on!r}: 1 enables the conservative kit, 0/unset leaves it off")
    util = float(env.get("OT_CONS_UTIL") or CONS_KIT_UTIL)
    if not 0.0 < util <= 1.0:
        raise ValueError(f"OT_CONS_UTIL={util}: must be in (0, 1]")
    layer = str(env.get("OT_CONS_MAX_LAYER") or CONS_KIT_MAX_LAYER)
    if re.fullmatch(r"M1[01]", layer):
        import stack13 as _S13
        try:
            r = _S13.resolve(layer_budget, env)
        except _S13.StackCeilingRefused as e:
            raise ValueError(f"OT_CONS_MAX_LAYER={layer!r}: {e}")
        exc = r.get("exception") or {}
        # OWNER 12-23 "up to M11 is no longer an exception": no plan listing is needed; the kit must be a stack13 kit lifted to that very layer (the windows come with the patch)
        if not (r.get("wanted") and r.get("max_layer") == layer):
            raise ValueError(f"OT_CONS_MAX_LAYER={layer!r}: M10 / M11 only on a stack13 kit lifted to {layer} (OT_GEN_STACK13_MAX={layer}, stack13 patch wanted); "
                             f"stack13 resolves wanted={r.get('wanted')} max {r.get('max_layer')} exception {exc or None} (OWNER 12-18, 12-23)")
    elif not re.fullmatch(r"M[2-9]", layer):
        raise ValueError(f"OT_CONS_MAX_LAYER={layer!r}: a routing layer M2..M9 (M10 / M11 only with the stack13 exception)")
    adj = float(env.get("OT_CONS_PIN_LAYER_ADJ") or CONS_KIT_PIN_LAYER_ADJ)
    if not 0.0 <= adj < 1.0:
        raise ValueError(f"OT_CONS_PIN_LAYER_ADJ={adj}: in [0, 1) (1 leaves no track for the pin access itself)")
    return dict(util=util, max_layer=layer, pin_layer_adj=adj)


def _lef_signal_pin_layers(path):
    """metal layers of the non-PG PIN shapes of a LEF (macro signal / clock pins)."""
    out, pin, pg, cur = set(), None, False, set()
    for line in Path(path).read_text(errors="replace").splitlines():
        tok = line.replace(";", " ").split()
        if not tok:
            continue
        if pin is None:
            if tok[0] == "PIN" and len(tok) > 1:
                pin, pg, cur = tok[1], False, set()
            continue
        if tok[0] == "END" and len(tok) > 1 and tok[1] == pin:
            if not pg:
                out |= cur
            pin = None
        elif tok[0] == "USE" and len(tok) > 1 and tok[1].upper() in ("POWER", "GROUND"):
            pg = True
        elif tok[0] == "LAYER" and len(tok) > 1 and re.fullmatch(r"M\d+", tok[1]):
            cur.add(tok[1])
    return out


def _lnum(ln):
    return int(ln[1:])


def _lef_obs_top(path):
    """highest metal layer of the OBS section(s) of a LEF (hard macro routing obstruction), or None."""
    top, obs = None, False
    for line in Path(path).read_text(errors="replace").splitlines():
        tok = line.replace(";", " ").split()
        if not tok:
            continue
        if tok[0] == "OBS":
            obs = True
        elif obs and tok[0] == "END" and len(tok) == 1:
            obs = False
        elif obs and tok[0] == "LAYER" and len(tok) > 1 and re.fullmatch(r"M\d+", tok[1]):
            if top is None or _lnum(tok[1]) > _lnum(top):
                top = tok[1]
    return top


def cons_kit_apply(cfg, kd, cons, io_text, top, mlef=(), cap_top=None):
    """rewrite the kit config lines in place for the conservative form; write cons_kit.json + the two hook wrappers.
    cap_top (LAYER-DEFAULT 12-17): the layer the signal cap may reach; the kit top `top` (M7 / M8) unless the stack13 patch will lift the kit to M9 or above."""
    pins, obs = {}, {}
    for ln in _CONS_PLACE_PIN_LAYER.findall(io_text):
        pins.setdefault(ln, "io.tcl place_pin")
    for p in mlef:
        f = Path(kd) / "macros" / Path(p).name
        if f.is_file():
            for ln in _lef_signal_pin_layers(f):
                pins.setdefault(ln, f"macro LEF {f.name}")
            ot = _lef_obs_top(f)
            if ot:
                obs[f.name] = ot
    floor = max(pins, key=_lnum) if pins else "M2"
    want = cons["max_layer"]
    # CONS-OVERMACRO-1: one routing layer pair above the highest macro OBS stays a signal layer (no pin-access cut)
    over = f"M{_lnum(max(obs.values(), key=_lnum)) + 2}" if obs else None
    sig = max(want, over, key=_lnum) if over else want
    ctop = cap_top or top
    if _lnum(sig) > _lnum(ctop):
        sig = ctop
    new_max = max(sig, floor, key=_lnum)
    if _lnum(new_max) > _lnum(ctop):       # the cap only lowers; a ceiling above the kit top (the stack13 top when it lifts the kit) is that top
        new_max = ctop
    access = [f"M{k}" for k in range(_lnum(sig) + 1, _lnum(new_max) + 1)]
    i_max = cfg.index(f"export MAX_ROUTING_LAYER = {top}")
    cfg[i_max] = f"export MAX_ROUTING_LAYER = {new_max}"
    i_pd = next(k for k, c in enumerate(cfg) if c.startswith("export PLACE_DENSITY = "))
    pd0 = float(cfg[i_pd].split("=", 1)[1])
    pd = min(pd0, cons["util"])
    cfg[i_pd] = f"export PLACE_DENSITY = {pd:g}"
    gpl = "export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl"
    cfg[cfg.index(gpl)] = "export PRE_GLOBAL_PLACE_TCL = /work/cons_gpl_pre.tcl"
    mf = os.environ.get("OT_MIDFLOP_RE")
    if mf:  # TYPE-CONS-2: register at the midpoint of a one-cycle transport (kit-local placement, no netlist change)
        assert not any(c.startswith("export POST_GLOBAL_PLACE_TCL") for c in cfg), "OT_MIDFLOP_RE: POST_GLOBAL_PLACE_TCL in use"
        cfg += ["export POST_GLOBAL_PLACE_TCL = /work/cons_midflop.tcl", f"export OT_MIDFLOP_RE = {mf}"]
        shutil.copyfile(Path(__file__).with_name("cons_midflop.tcl"), Path(kd) / "cons_midflop.tcl")
    shutil.copyfile(Path(__file__).with_name("cons_gpl_pre.tcl"), Path(kd) / "cons_gpl_pre.tcl")
    cfg += ["# KW-FIX-24/CONSKIT: conservative re-kit (OT_CONS_KIT=1 at generation; cons_kit.json)",
            "export OT_CONS_KIT = 1", f"export OT_CONS_UTIL = {cons['util']:g}",
            f"export OT_CONS_SIGNAL_MAX = {sig}"]
    # TYPE-CONS-4 11-07: ring flops are FIRM, so the density cap above never reaches them; thin their strip too
    # (landing_placement.tcl).  OT_CONS_STRIP_ROWS=1 keeps the packed strip.
    strip = int(os.environ.get("OT_CONS_STRIP_ROWS") or 3)
    if strip > 1:
        cfg += [f"export OT_CLAND_STRIP_ROWS = {strip}"]
    grt = None
    if access:
        grt = next(c for c in cfg if c.startswith("export PRE_GLOBAL_ROUTE_TCL = "))
        cfg[cfg.index(grt)] = "export PRE_GLOBAL_ROUTE_TCL = /work/cons_grt_pre.tcl"
        cfg += [f"export OT_CONS_BASE_PRE_GRT = {grt.split('=', 1)[1].strip()}",
                f"export OT_CONS_PIN_LAYERS = {' '.join(access)}",
                f"export OT_CONS_PIN_LAYER_ADJ = {cons['pin_layer_adj']:g}"]
        shutil.copyfile(Path(__file__).with_name("cons_grt_pre.tcl"), Path(kd) / "cons_grt_pre.tcl")
    rec = {"schema": "opentallas.cons_kit.v1", "enabled": True, "source": "OT_CONS_KIT=1 (gen.py phys env)",
           "cland_strip_rows": strip,
           "place_density": {"kit": pd0, "cap": cons["util"], "used": pd,
                             "floor": "GPL uniform-density lower bound + 0.01 (cons_gpl_pre.tcl, logged OT_CONS_KIT)"},
           "signal_max_layer": {"requested": want, "kit_top": top, "cap_top": ctop, "pin_floor": floor,
                                "macro_obs_top": {k: obs[k] for k in sorted(obs)}, "over_macro_floor": over,
                                "signal_max": sig,
                                "pin_layers": {k: pins[k] for k in sorted(pins, key=_lnum)},
                                "max_routing_layer": new_max, "pin_access_layers": access,
                                "pin_access_adjustment": cons["pin_layer_adj"] if access else None},
           "registered_faces": "by construction: every port has a boundary flop at both pins (schema.py), placed FIRM "
                               "at its pin by face_flops.tcl; an extra stage per face is a plan event (lane "
                               "fixed_cycles / bus pads), not a kit switch",
           "pre_global_route_base": grt.split("=", 1)[1].strip() if grt else None}
    (Path(kd) / "cons_kit.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def _cland_fit_mode(budgets, tn=None):
    """landing_placement fit footprint for CLAND cells -> OT_CLAND_FIT_RESERVE value or None.
    DEFAULT 'resize' since AUTOBUILD-PIPE-4 10-31 (OWNER 12.27 b): FLOW-6 widest-drive-variant footprint, so an in-place
    GPL/repair upsize of a FIRM ring cell cannot grow over a tapcell (DPL-0033: KV io_ft INVx1->x3, HEAD n3_turn
    DFFHQNx1->x2).  budgets.cland_fit_reserve = true keeps the DIE-KV-34 whole-reserved-footprint form ('1');
    budgets.cland_fit_resize = false is the explicit legacy no-fit form; both true fails closed (one value per kit).
    DIE-KV-56 10-31 (KIT-WAVE-7 13:41, KV io_cor 'OT_CLAND no legal ... status:landing_ready_ft10_i' under resize, passed
    without it): budgets.cland_fit_resize_off_types names the types (or unsplit base names) that keep the legacy no-fit
    form while the default stays on for every other type (same pattern as cland_pinslot_off_types)."""
    if budgets.get("cland_fit_resize") and budgets.get("cland_fit_reserve"):
        raise SystemExit("gen phys: budgets.cland_fit_resize and budgets.cland_fit_reserve are exclusive "
                         "(one OT_CLAND_FIT_RESERVE value per kit)")
    if budgets.get("cland_fit_reserve"):
        return "1"
    if budgets.get("cland_fit_resize") is False:
        return None
    off = list(budgets.get("cland_fit_resize_off_types") or [])
    if tn is not None and (tn in off or tn.split("__")[0] in off):
        return None
    return "resize"


def _cland_fit_resize(budgets):
    """back-compat: True when the kit gets OT_CLAND_FIT_RESERVE=resize (see _cland_fit_mode)."""
    return _cland_fit_mode(budgets) == "resize"


def type_pins(P, tn):
    """[(port_name, bit_index, layer, x, y, face)] in the TYPE frame for every bus / slot pin of type tn, from its first
    instance (G0 proves every instance identical)."""
    inst = next(n for n, p in P.parts.items() if p["type"] == tn)
    out = []
    for pid, pr in P.ports.items():
        for side in ("src", "dst"):
            if pr[side]["part"] != inst:
                continue
            df = pr["face"] if (side == "src" or pr["src"]["part"] == DIE_PART) else S.OPP[pr["face"]]
            tf = P.type_face(inst, df)
            w, h = P.ptype(inst)["outline_um"]
            line = S.Plan.rect(P, inst)
            for bit, ln, c in P.port_pins(pid):
                pt = ((line[2] if df == "E" else line[0]), c) if df in "EW" else (c, (line[3] if df == "N" else line[1]))
                x, y = P.to_type(inst, pt)
                # snap the face coordinate exactly onto the type edge
                if tf == "E":
                    x = w
                elif tf == "W":
                    x = 0.0
                elif tf == "N":
                    y = h
                else:
                    y = 0.0
                out.append((pr[side]["bus"], bit, ln, round(x, 4), round(y, 4), tf))
    out += superset_spare_pins(P, tn, {b for b, *_ in out})
    return out


def superset_spare_pins(P, tn, have):
    """SUPERSET-1 (FABLE-SUPERSET-0415, OWNER 2026-11-20 shared superset pinouts): pins of the type-declared buses / ft-slot ends
    that have NO die port on the first instance.  A superset type (plan key partition_types[T].superset, any true value) carries
    the union pin set of its family: an instance binds the lanes it uses and leaves the others as spare lanes (bind kit-rtl
    chains a spare ft slot through its own stations; spare inputs are tied at the parent like strap pins, spare outputs stay
    open).  The hardened pin table must hold every declared pin whichever instance comes first, so the unbound ends get their
    pins from the type's own window with the same pin_positions() a bound port uses (type frame, no instance transform).
    Types without the key return [] (every existing kit is byte-identical)."""
    t = P.types[tn]
    if not t.get("superset"):
        return []
    w, h = t["outline_um"]
    ends = [(b["name"], b["width"], b.get("kind", "data") in ("data", "ctl") if "epoch" not in b else bool(b["epoch"]), b.get("kind", "data"))
            for b in t.get("buses", [])]
    for sl in t.get("ft_slots", []):
        ends += [(sl["name"] + sfx, sl["width"], True, "data") for sfx in ("_i", "_o")]
    inst = next(n for n, p in P.parts.items() if p["type"] == tn)
    out = []
    for name, width, epoch, kind in ends:
        if name in have:
            continue
        g = S.Plan._type_geom(P, inst, name)
        if g is None:
            raise ValueError(f"superset type {tn}: spare end {name} declares no face/window/layers")
        tf, win, lays, order = g
        port = dict(id=f"{tn}.{name}", width=width, kind=kind, epoch=epoch, face=tf, window_um=win, layers=lays, order=order)
        if P.type_pin_um(tn, name) is not None:          # PIN-NORM explicit pin coordinates
            port["pin_um"] = P.type_pin_um(tn, name)
        for bit, ln, c in S.pin_positions(port, P.layers):
            x, y = ((w if tf == "E" else 0.0), c) if tf in "EW" else (c, (h if tf == "N" else 0.0))
            out.append((name, bit, ln, round(x, 4), round(y, 4), tf))
    return out


# face_flops.tcl line that runs the landing placement (FLOW-GEN-1 10-28, DIE-HEAD-9 bug 3: at global scope, where the
# face block's ff_blk/ff_dbu live; a bare `source` inside ORFS's hook proc failed "OT_CLAND missing face placement context")
LANDING_PLACEMENT_HOOK = "uplevel #0 {source /work/landing_placement.tcl}"
RCK_BAND_HOOK = "uplevel #0 {source /work/rck_band.tcl}"
def reset_relay_full(rtl_dir):
    """S81-RCK-4 11-07 (opt-in type key reset_relay_full): the kit copy of ot_dp_rrelay_nl becomes one posedge flop.  Same one
    cycle per relay at every posedge; the hop gets T instead of T/2 and routed FF hold repair covers the tap skew (2.9-mm serdes
    types: 405-um hop q->state TT -251..-430 on the T/2 budget).  The native reset check runs on the canonical cell before this."""
    n = 0
    for f in sorted(Path(rtl_dir).glob("*.sv")):
        txt = f.read_text()
        new, k = re.subn(r"(module ot_dp_rrelay_nl \(input wire clk, input wire d, output reg q\);\n).*?(endmodule)",
                         r"\1    always @(posedge clk) q <= d;\n\2", txt, flags=re.S)
        if k:
            f.write_text(new)
            n += k
    if n != 1:
        raise ValueError(f"reset_relay_full: {n} ot_dp_rrelay_nl definitions in {rtl_dir}, expected 1")


CHAIN_EVEN_HOOK = "source /work/chain_even_cfg.tcl\nsource /work/chain_even.tcl"
DLY_SPREAD_HOOK = "source /work/dly_spread.tcl"
MACRO_CROSS_HOOK = "source /work/macro_cross_check.tcl"


def dly_spread_mode(budgets, tn):
    """budgets.r_dly_spread: true = the hook in every type, gate fails closed; [type base names] = the hook only in the types whose
    name starts with a listed base, with OT_DLY_SPREAD=warn (DIE-S81-92: c1x has 58 stage-shortfall chains); absent/false/[] = off"""
    v = budgets.get("r_dly_spread", False)
    if v is True:
        return "gate"
    if isinstance(v, list) and tn and any(b and str(tn).startswith(b) for b in v):
        return "warn"
    return None


def hdly_seat_on(budgets, tn):
    """budgets.r_hdly_seat (S81-SVC-FORM 12-05, HDLY-SEAT in hdly_pad_seat.tcl): true = every type, [type base names] = the types whose
    name starts with a listed base; absent / false / [] = off (kit byte-identical).  The kit then seats each u_hdly_ HB4 hold-pad chain at its
    capture flop after GPL (OT_HDLY_SEAT = 1): the weak pads stop driving 40-125 um hops (t24 leaf ft1 -481.8 -> +10.3 ps in the placed-DB emulation)."""
    v = budgets.get("r_hdly_seat", False)
    if v is True:
        return True
    return bool(isinstance(v, list) and tn and any(b and str(tn).startswith(b) for b in v))


def r8_core_seat_on(budgets, tn):
    """budgets.r_r8_core_seat (FABLE-FIX-QC-STRAP 11-21, R8-CORE-SEAT in core_input_chain.tcl): true = every type, [type base
    names] = the types whose name starts with a listed base; absent / false / [] = off (kit unchanged).  The kit then exports
    OT_R8_CORE_SEAT = 1: R8 strap pad flops that feed a hard-core input pin sit at that pin's face and the fixed stages behind
    them are spread on the route from their head (0 cycles, placement only)."""
    v = budgets.get("r_r8_core_seat", False)
    if v is True:
        return True
    return bool(isinstance(v, list) and tn and any(b and str(tn).startswith(b) for b in v))


def dly_spread_station_um(budgets, tn):
    """budgets.r_dly_spread_station_um {type base: um} (XTAP-A, FABLE-FIX-KV-PV 11-20): dly_spread STATION form for the types whose
    name starts with a listed base (longest base wins): stages grouped on ceil(L/S)-1 stations so back-to-back stages share a clock
    tap (kv3_pv_v8 v8b: 42,662 of 47,549 FF hold cross-tap ends were stage k -> k+1 of spread pad trunks).  Absent = off."""
    v = budgets.get("r_dly_spread_station_um") or {}
    hit = [b for b in v if b and tn and str(tn).startswith(b)]
    return float(v[max(hit, key=len)]) if hit else None


def zl_lockup_spec(raw, tn):
    """plan clock.zl_lockup {type: kit_zl_lockup spec} (LOCKUP-STATION-1130, station_rule.py derive): launch-side lockup
    latches on the measured cross-tap zero-logic capture classes of the type, applied to the staged kit RTL at GEN,
    unguarded (no define).  Key = the exact type name, or a prefix ending in '*'.  Absent = None (kit unchanged)."""
    v = ((raw or {}).get("clock") or {}).get("zl_lockup") or {}
    if tn in v:
        return v[tn]
    hit = [b for b in v if b.endswith("*") and tn and str(tn).startswith(b[:-1])]
    return v[max(hit, key=len)] if hit else None


# LOCKUP-STATION-R2: capture classes clock.zl_lockup.<T>.auto leaves alone unless exclude says otherwise -- reset relay
# stages (reset.relay_lockup / RESET-RELAY-GEN own their lockups: never doubled) and SRAM wrappers (one tap per wrapper)
ZL_MAX_UM = 200.0
ZL_AUTO_EXCLUDE = (r"rrelay|u_[rs]rl_\d|(^|[./_])rst|reset", r"sram")


def zl_netlist_files(kd, spec):
    """clock.zl_lockup.<T>.netlist (LOCKUP-STATION-1130, FABLE-CLOSURE-1315 (2)): flat register-name regexes whose direct
    register -> register hops get a DLL lockup latch in the synthesized netlist (zl_netlist_lockup.tcl, POST_SYNTH_TCL via
    face_keep_release.tcl); run_kit then proves LEC on the ODB export.  No netlist list = nothing written."""
    pats = list((spec or {}).get("netlist") or [])
    if (spec or {}).get("auto"):
        # LOCKUP-STATION-R2 (lever 2 by construction): every zero-logic register hop, minus the excluded capture classes;
        # the tap solve (clock_taps.tcl OT_HOP_LATCH_SAME_TAP=bypass) removes the latches whose two ends share a tap
        pats = (pats or [".*"]) + ["!" + x for x in ((spec or {}).get("exclude") or ZL_AUTO_EXCLUDE)]
    if not pats:
        return False
    kd = Path(kd)
    (kd / "zl_netlist.txt").write_text("\n".join(pats) + "\n")
    shutil.copyfile(Path(__file__).with_name("zl_netlist_lockup.tcl"), kd / "zl_netlist_lockup.tcl")
    return True


def hop_latch_leaf_lines(kd, spec, ft=False):
    """LOCKUP-STATION-1130 (FABLE-CLOSURE-1515 (1)(2)): a type with a clock.zl_lockup spec parks its hop latches before CTS
    and hangs each on its launch flop's leaf after CTS (clock_taps.tcl OT_HOP_LATCH_LEAF, hop_latch_leaf.tcl), unless the
    spec says leaf: false.  No spec = no line, byte-identical kits."""
    # FABLE-CLOSURE-1930 lever 2: every lockup type, ft station hop latches (clock.ft_hop_lockup) included
    if (not spec and not ft) or (spec or {}).get("leaf") is False:
        return []
    shutil.copyfile(Path(__file__).with_name("hop_latch_leaf.tcl"), Path(kd) / "hop_latch_leaf.tcl")
    # LOCKUP-STATION-R2 (t39 proof: same_tap ends 41 -> 238 with latches): a latch whose launch and every capture land on
    # one tap in the tap solve is removed (a wire, as lec.py proves it), so only cross-tap hops keep one
    # (opt-in with a clock.zl_lockup spec: ft-only types keep every planned latch)
    # OPT-IN (LOCKUP-STATION-R3): bypass + max_um only for a spec with auto: true or same_tap: "bypass"; every other spec and
    # every ft-only type keeps its form (51ab145ab6 had made bypass the default for any zl_lockup spec)
    on = bool(spec) and (spec.get("auto") is True or spec.get("same_tap") == "bypass") and spec.get("same_tap") != "keep"
    st = [] if not on else [
        "# LOCKUP-STATION-R2: same-tap hop latches bypassed at the tap solve (latches only where the two ends differ)",
        "export OT_HOP_LATCH_SAME_TAP = bypass",
        # LOCKUP-STATION-R2: no latch on a hop longer than max_um (default 200): its T/2 latch -> capture leg fails setup
        f"export OT_HOP_LATCH_MAX_UM = {float((spec or {}).get('max_um', ZL_MAX_UM)):g}"]
    return st + ["# LOCKUP-STATION-1130: hop latches off the tap solve / CTS, then onto their launch flop's leaf (POST_CTS)",
                 "export OT_HOP_LATCH_LEAF = 1"]


ZL_NETLIST_LINE = "if {[file exists /work/zl_netlist.txt]} { source /work/zl_netlist_lockup.tcl }\n"


def zl_netlist_hook(kd):
    """append the netlist lockup source line to the POST_SYNTH_TCL of the kit (face_keep_release.tcl) when zl_netlist.txt
    was written; every other kit keeps the file byte-identical."""
    kd = Path(kd)
    fk = kd / "face_keep_release.tcl"
    if (kd / "zl_netlist.txt").exists() and fk.exists() and ZL_NETLIST_LINE not in fk.read_text():
        fk.write_text(fk.read_text() + ZL_NETLIST_LINE)
        return True
    return False


def dly_lockup_cfg(budgets, tn):
    """budgets.r_dly_lockup {type base: {"seg": N, "tail_groups": G}} (XTAP-C, FABLE-FIX-KV-PV 11-20, kit_dly_lockup.py): the pad delay
    lines of the types whose name starts with a listed base (longest base wins) are split into segments of <= N stages (default 8;
    tail copies one group per stage, or G groups) with a hop lockup latch on every segment boundary, delay -> delay input and
    delay -> hard-core output; a segment is one tap group and one placement station.  0 cycles.  Absent = off."""
    v = budgets.get("r_dly_lockup") or {}
    hit = [b for b in v if b and tn and str(tn).startswith(b)]
    if not hit:
        return None
    c = v[max(hit, key=len)] or {}
    out = dict(seg=int(c.get("seg", 8)), tail_groups=int(c.get("tail_groups", 0)))
    if c.get("pad_min_stations"):          # absent / 0 = the form as first built (same call, same kit)
        out["pad_min_stations"] = int(c["pad_min_stations"])
    if c.get("inst_seg"):
        out["inst_seg"] = dict(c["inst_seg"])
    if (c.get("no_latch") or {}).get(tn):  # AUTOLOOP/GEN-KV: exact type only, measured delay->delay latches wired through
        out["no_latch_re"] = list(c["no_latch"][tn])
    if c.get("out_latch_re"):              # LANDFACE 11-29: these reader registers count as hard-core reads (u_fl_<base>_o latch)
        out["core_re"] = str(c["out_latch_re"])
    return out


def dly_lockup_r2r_margin(budgets, tn):
    """budgets.r_dly_lockup.<base>.r2r_margin_ps: the reg-to-reg FF hold REPAIR TARGET of a delay-line type (pre-route rr pass and GRT
    repair), in place of the die-family value (hold_margin_family, KV 40 ps).  Why: a same-tap zero-logic pair has about
    35 (CK->QN) + 7 (INV) - 2 (hold) = 40 ps of FF hold, and kv3_pv_v8 has about 97k such pairs inside delay-line segments, so a 40 ps
    target pads a large share of them (pregrt_ff_hold.tcl note: a uniform guard above about 25 ps pads the ordinary zero-logic
    pairs of the whole kit).  The cross-tap guard pass and every hold GATE (FF hold >= 0) are unchanged.  Absent = family value."""
    v = budgets.get("r_dly_lockup") or {}
    hit = [b for b in v if b and tn and str(tn).startswith(b)]
    c = (v[max(hit, key=len)] or {}) if hit else {}
    return float(c["r2r_margin_ps"]) if c.get("r2r_margin_ps") is not None else None


def dly_lockup_exports(budgets, tn, t):
    """kit config of a budgets.r_dly_lockup type: segment stations in dly_spread, every segment on one tap (tap_chain_affinity,
    the plan's own clock.tap_chain_affinity wins), and no single-sink shedding after the hop latches joined their launch taps
    (the cap recheck would split a segment again; an over-cap tap is reported)."""
    if not dly_lockup_cfg(budgets, tn):
        return []
    if not dly_spread_mode(budgets, tn):
        raise ValueError(f"type {tn}: budgets.r_dly_lockup needs budgets.r_dly_spread for the type (segment stations)")
    out = ["export OT_DLY_SPREAD_SEG = 1", "export OT_TAP_CAP_RECHECK = 0"]
    if "tap_chain_affinity" not in t.get("clock", {}):
        out += ["export OT_TAP_CHAIN_AFFINITY = 1", "export OT_TAP_CHAIN_RADIUS_UM = 400", "export OT_TAP_CHAIN_MAX_GROUP = 24"]
    r2r = dly_lockup_r2r_margin(budgets, tn)
    if r2r is not None:     # after the family lines in config.mk: the last assignment wins
        out += [f"export OT_PREGRT_HOLD_R2R_MARGIN = {r2r:g}", f"export OT_HOLD_FF_MARGIN = {r2r:g}"]
    return out
# R-REACH-5 (RULEBOOK 11-13, RULES-REACH-1): the generated zero-logic register chains every kit has -- landing bin ->
# lane pad stages (u_lpad_<bus> r[k] / q, u_pd<n>_<bus>) -> their consumer -- get equal hops after GPL when a hop is over
# the reach.  Evidence: S81 leaf t21 u_bin_leafdn_i0 -> u_lpad q 587 um (104 captures), KV hub_Eo u_lpad r -> q 824 um,
# QC st_a u_bin_x_hc1_i -> u_pd4 748-783 um: GPL keeps the free pad flops at their fanout and pays the distance in ONE
# hop.  Opt-in (REACH-FIN-2 11-13, existing kits byte-identical): budgets.r_reach_even true; a type with its own
# chain_even key keeps that.
REACH_EVEN_CHAINS = [[r"[.]u_bin_[^.]*/", r"[.]u_(lpad|pd[0-9]+)_"]]
REACH_EVEN_MIN_HOP_UM = 405.0


def reach_even_cfg():
    """the default chain_even.tcl config of R-REACH-5 (only chains with a hop over the reach move; plan-sited flops stay)"""
    return (chain_even_cfg(dict(chains=REACH_EVEN_CHAINS)) + f"set ::ot_chain_min_hop_um {REACH_EVEN_MIN_HOP_UM:g}\n"
            "set ::ot_chain_skip_sited 1\n")


def chain_even_cfg(spec):
    """S81-RCK-4 11-07 (opt-in type key chain_even = {chains: [[head_re, stage_re]..], groups: [[name, from_re, [stage_re..],
    cone_re, to_re]..]}): the Tcl config of chain_even.tcl.  Regexes stay in a kit file, not config.mk, so '$' survives make."""
    def tcl(v):
        return "{" + " ".join(tcl(x) for x in v) + "}" if isinstance(v, list) else "{" + v + "}"
    out = [f"set ::ot_chain_res {tcl(spec['chains'])}"]
    if spec.get("groups"):
        out.append(f"set ::ot_chain_groups {tcl(spec['groups'])}")
    return "\n".join(out) + "\n"


def rck_band_exports(P, tn):
    """S81-RCK-3 11-06 (opt-in type key rck_band = {inst, rows}): config.mk exports of rck_band.tcl.  The band top is
    the lower edge of the PHY PG region that holds the receiver macro (no core cell above it); [] when the key is absent."""
    rb = P.types[tn].get("rck_band")
    if not rb:
        return []
    doms = [d for d in phy_pg_domains(P, tn) if rb["inst"] in d[4]]
    if len(doms) != 1:
        raise ValueError(f"type {tn}: rck_band inst {rb['inst']} must sit in exactly one PHY PG domain")
    return [f"export OT_RCK_BAND_INST = {rb['inst']}", f"export OT_RCK_BAND_TOP_UM = {_um(doms[0][3][1])}",
            f"export OT_RCK_BAND_ROWS = {int(rb.get('rows', 4))}"]


def rck_island_exports(P, tn):
    """PLAN-READERS-1 11-14 (opt-in type key rck_island, rck_island.py, FABLE-PLAN-B6B 6.4): config.mk exports of the recovered-clock
    island hook (serdes_lanes.tcl, cfg key islands); [] when the key is absent.  ValueError on an invalid island (G0 rules)."""
    import rck_island
    return rck_island.exports(P, tn)


def rck_early_exports(P, tn):
    """PLAN-READERS-1 11-14 (optional min_early_ps on pad-clock entries / early core taps, pad_clock.early_rows): OT_RCK_EARLY
    names the kit's rck_early.txt rows that rck_early_report.tcl measures at the post-CTS gate (report only); [] when none."""
    import pad_clock as PC
    return ["export OT_RCK_EARLY = rck_early.txt"] if PC.early_rows(P, tn) else []


def const_false_path_pins(t):
    """plan partition_types.<t>.const_false_path: hard-core input pins whose driver cone const_id_legs proved constant"""
    return [f"{r['inst']}/{r['port']}" + (f"[{i}]" if r["width"] > 1 else "")
            for r in t.get("const_false_path") or [] for i in range(r["width"])]


def logical_strap_names(t):
    """Declared logical strap buses exist independently of optional physical pin sites."""
    from straps import checked
    import landing_tie_children as LTC
    ports = [sp["name"] for sp in (t.get("id_straps", []) or []) + (t.get("count_straps", []) or [])]
    return sorted(checked(ports + list(LTC.physical_use_pins(t))))


def logical_strap_pin_records(t):
    """Logical port inventory; optional physical coordinates never invent or remove ports."""
    from clock_landings import SCALAR_STRAPS
    logical_strap_names(t)  # enforce declared strap naming and uniqueness
    ids = t.get("id_straps", []) or []
    out = []
    for sp in ids + (t.get("count_straps", []) or []):
        width = sp.get("width")
        if not isinstance(width, int) or isinstance(width, bool) or width < 1:
            raise ValueError("logical strap width must be a positive integer")
        scalar = sp not in ids and sp["name"] in SCALAR_STRAPS
        if scalar and width != 1:
            raise ValueError(f"strap {sp['name']} is scalar; width must be 1")
        out.extend(dict(bus=sp["name"], bit=None if scalar else bit) for bit in range(width))
    return out


def strap_halo_um(P, tn):
    """DIE-QC2 / COORD 12-24: the ID/count strap pin keep-out around a core is the type's plan key idstrap_halo_um (um); absent = 0 = only a site INSIDE a core
    footprint moves (the counted QC dbs keep sites 0-8.64 um off a core).  A type whose kit was bound by an rt with the 12-23 IDSTRAP-HALO commit 1ad7d3b81c carries 8.64."""
    return float(P.types[tn].get("idstrap_halo_um") or 0)


STRAP_STEP_UM = 2.16     # candidate lattice of the strap-site search (same step as the tap / landing-scalar lattices)


def _strap_blocked(boxes, x, y):
    return any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in boxes)


def _strap_free_site(P, tn, x, y, taken, boxes, layer):
    """IDSTRAP-HALO: nearest lattice point to (x, y) that is inside the type outline, outside every core footprint grown
    by the halo, and >= one lattice step from every `taken` site; ValueError when the type has none."""
    w, h = P.types[tn]["outline_um"]
    ok = lambda px, py: (0 < px < w and 0 < py < h and not _strap_blocked(boxes, px, py)
                         and all(abs(px - a) >= STRAP_STEP_UM or abs(py - b) >= STRAP_STEP_UM for a, b in taken))
    rmax = int(math.ceil(max(w, h) / STRAP_STEP_UM)) + 1
    for r in range(1, rmax + 1):
        cand = []
        for i in range(-r, r + 1):
            for dx, dy in ((i, -r), (i, r), (-r, i), (r, i)):
                px, py = x + dx * STRAP_STEP_UM, y + dy * STRAP_STEP_UM
                if ok(px, py):
                    cand.append((dx * dx + dy * dy, round(px, 4), round(py, 4)))
        if cand:
            _, px, py = min(cand)
            return px, py
    raise ValueError(f"type {tn}: no legal {layer} strap site near ({x:.3f}, {y:.3f}) outside the core footprints + "
                     f"{strap_halo_um(P, tn)} um halo")


def strap_pin_sites(P, tn):
    """[(pin, layer, x, y)] interior pin centres of declared ID/count straps (plan straps[].sites_um, one
    [x, y] per bit, on each strap's layer), or [] when the plan declares no sites (opt-in, DIE-HEAD-5 TILEIO 10-28:
    without sites the strap ports had no pin, port_bind counted them as extra).  Tied per instance at the die top."""
    from clock_landings import SCALAR_STRAPS
    out, raw = [], []
    from placement_obstacles import placement_boxes
    # IDSTRAP-HALO: a plan site inside a core footprint + halo (an ID / count strap pin dropped on a hard core) is moved
    # to the nearest free lattice point; a site already clear keeps its bytes.  No free point is an error.
    # COORD 12-24: idstrap_incore "keep" (with idstrap_incore_reason) = the kit was built with the plan sites even though they lie in a core (the counted cl622f65d2 / tt_ctlm
    # dbs): no site moves.  New builds keep the safe default: an in-core site moves.
    if P.types[tn].get("idstrap_incore") == "keep" and not str(P.types[tn].get("idstrap_incore_reason") or "").strip():
        raise ValueError(f"type {tn}: idstrap_incore keep needs a non-empty idstrap_incore_reason")
    boxes = [] if P.types[tn].get("idstrap_incore") == "keep" else list(placement_boxes(P.types[tn], halo=strap_halo_um(P, tn)).values())
    ids = P.types[tn].get("id_straps", []) or []
    for sp in ids + (P.types[tn].get("count_straps", []) or []):
        xy = sp.get("sites_um")
        if not xy:
            continue
        if len(xy) != sp["width"] or not sp.get("layer"):
            raise ValueError(f"type {tn}: strap {sp['name']} needs layer and exactly {sp['width']} sites_um")
        # FLOW-GEN-1 10-28 (DIE-HEAD-9 bug 1): a count strap the RTL declares scalar gets a pin without a bit index
        # (io.tcl strap_ca_efall[0] on the scalar port was PPL-0061); id straps are always [w-1:0] vectors (gen_rtl)
        # QC-STRAP-TRACK 11-14 (TYPE-QCCOLLN, fw_v1 DRT-0206 route collapse): the plan sites sat exactly half a pitch off the
        # layer track grid (M5 x = 0.048 k + 0.024 +- 0.024 on all 100 sle_fw_v1 straps), a narrow pin off its track is the
        # DIE-KV-88 / FLOW-KITFAIL-2 class (reset_spine_pin_sites, landing pins).  Snap the crossing coordinate to the plan
        # track; a site already on a track keeps its bytes.  io.tcl and plan_pin_records both read this function.
        import landing_contract as LC
        if sp not in ids and sp["name"] in SCALAR_STRAPS:
            if sp["width"] != 1:
                raise ValueError(f"type {tn}: strap {sp['name']} is a scalar RTL port, width must be 1")
            raw.append((sp["name"], sp["layer"], float(xy[0][0]), float(xy[0][1])))
            continue
        raw += [(f"{sp['name']}[{i}]", sp["layer"], float(x), float(y)) for i, (x, y) in enumerate(xy)]
    fixed = [(x, y) for _, _, x, y in raw if not _strap_blocked(boxes, x, y)]
    for name, ln, x, y in raw:
        if _strap_blocked(boxes, x, y):
            x, y = _strap_free_site(P, tn, x, y, fixed, boxes, ln)
            fixed.append((x, y))
        out.append((name, ln, *LC.on_track(P, ln, x, y)))
    return out


def reset_spine_pin_sites(P, tn):
    """[(pin, layer, x, y)] interior pin centres of the bound reset-spine ports of a type (plan reset_spine_pins[]: the
    bind's bound-only ri_*/rs_* wrapper pins, one [x, y] per bit).  DIE-KV-51 10-31 (OWNER): such a pin needs a real
    site, not only a port_bind entry.  [] when the type declares none (kit bytes unchanged)."""
    out = []
    for sp in P.types[tn].get("reset_spine_pins", []) or []:
        xy = sp["sites_um"]
        if len(xy) != sp["width"]:
            raise ValueError(f"type {tn}: reset spine pin {sp['name']} needs exactly {sp['width']} sites_um")
        # DIE-KV-88 11-07: same half-pitch class as FLOW-KITFAIL-2 (a narrow pin off its plan track is DRT-0255 at route:
        # ri_head2_u_score_rst_n, ri_pv_u_g0_j_rst_n on M7 at half a pitch).  A site already on a track keeps its bytes.
        import landing_contract as LC
        for i, (x, y) in enumerate(xy):
            x, y = LC.on_track(P, sp["layer"], float(x), float(y))
            out.append((f"{sp['name']}[{i}]", sp["layer"], x, y))
    return out


def _pin_bus_bit(name):
    """strap pin name -> (bus, bit); a scalar pin (no [i]) -> (name, None)."""
    if "[" not in name:
        return name, None
    return name.split("[")[0], int(name.split("[")[1][:-1])


# TT-VCLK-MEASURED 12-25: tt_setup_repair.tcl times the ports against the measured clock arrival; without these files it refuses to run
TT_VCLK_FILES = ("vclk_measured_hold.tcl", "vclk_ref.py", "clock_family.tcl")


def stage_tt_vclk(kd):
    here = Path(__file__).resolve().parent
    for name in TT_VCLK_FILES:
        src = here / name
        if not src.is_file():
            src = here.parent.parent / "physical" / "common_flow" / name
        shutil.copyfile(src, Path(kd) / name)


def plan_pin_records(P, tn, pins, bump_sites=()):
    """[{name, layer, x, y}] pin CENTRES of every pin io.tcl places for type tn, computed from the plan: type_pins edge
    points moved PIN_LEN_UM/2 inward, native infrastructure ports, clock/reset taps, reset outs, landing pins and bump
    sites.  The single source of freeze.json pins_canon_sha256 (COORD 10-27 KV-KITS-7 ruling 3)."""
    t = P.types[tn]
    recs = {}

    def add(n, ln, x, y):
        recs[n] = dict(name=n, layer=ln, x=round(float(x), 4), y=round(float(y), 4))

    for bus, bit, ln, x, y, f in sorted(pins, key=lambda p: (p[0], p[1])):
        if f in "EW":
            x = x - PIN_LEN_UM / 2 if f == "E" else x + PIN_LEN_UM / 2
        else:
            y = y - PIN_LEN_UM / 2 if f == "N" else y + PIN_LEN_UM / 2
        add(f"{bus}[{bit}]", ln, x, y)
    import infra_rtl as IR
    for ip in IR.type_ports(t):
        add(ip["name"], ip["layer"], *ip["xy_um"])
    top = P.layer_budget["partition_signal_max"]
    for name, x, y in tap_pins(P, tn) + reset_out_pins(P, tn):
        add(name, top, x, y)
    c = t.get("clock", {}).get("landing_contract") or {}
    edge_in = {e["port"] for e in t.get("clock", {}).get("edge_clocks", [])}
    import landing_contract as LC
    for p in c.get("pins", []):
        if p["name"] not in edge_in:
            # io_tcl places landing pins on their layer tracks; the canonical
            # freeze must describe those same physical centres.
            add(p["name"], p["layer"], *LC.on_track(P, p["layer"], *p["xy_um"]))
    for port, i, ln, cx, cy, pw, ph in bump_sites:
        add(f"{port}[{i}]", ln, cx, cy)
    for name, ln, x, y in strap_pin_sites(P, tn):
        add(name, ln, x, y)
    for name, ln, x, y in reset_spine_pin_sites(P, tn):
        add(name, ln, x, y)
    for name, i, ln, x, y in signal_pad_sites(P, tn):
        add(f'{name}[{i}]', ln, x, y)
    import pad_clock as PC
    for p in PC.pins(P, tn):
        add(p['name'] + '[0]', p['layer'], *PC.port_xy(p))     # physical kit port (die_trunk host type: from_xy_um), as io_tcl
    return list(recs.values())


def audit_pin_records(face_rows, planned_rows):
    """Keep boundary-flop rows separate from the full planned physical pin audit."""
    from pin_audit import AUDIT_EXCLUDED, pin_key
    rows = [dict(p) for p in face_rows]
    declared = {p["name"]: p for p in planned_rows}
    for row in rows:
        for key in ("native_rects", "native_rects_review", "declared_native_shape"):
            if key in declared.get(pin_key(row), {}):
                value = declared[pin_key(row)][key]
                if key in row and row[key] != value:
                    raise ValueError("conflicting native pin contract: " + pin_key(row))
                row[key] = value
    seen = {pin_key(p) for p in rows}
    if len(seen) != len(rows):
        raise ValueError("duplicate face pin in audit metadata")
    planned = {p["name"] for p in planned_rows}
    if len(planned) != len(planned_rows) or not seen <= planned:
        raise ValueError("face pins disagree with canonical physical pin declarations")
    for p in planned_rows:
        name = p["name"]
        if name in seen or AUDIT_EXCLUDED.fullmatch(name):
            continue
        bus, bit = _pin_bus_bit(name)
        rows.append(dict(bus=bus, bit=bit, layer=p["layer"], x=p["x"], y=p["y"], face="island"))
        for key in ("native_rects", "native_rects_review", "declared_native_shape"):
            if key in p: rows[-1][key] = p[key]
    return rows


def signal_pad_sites(P, tn):
    """Declared digital package pad pins, placed on routing tracks; no hard-macro view is implied."""
    import landing_contract as LC
    out = []
    t = P.types[tn]
    for pd in t.get('pads', []):
        if not pd.get('sites_um'):
            continue
        if pd.get('macro_pin') or len(pd['sites_um']) != pd['width'] or not pd.get('layer'):
            raise ValueError(f"type {tn}: pad {pd['name']} needs one site per bit and a layer, without macro_pin")
        for i, (x, y) in enumerate(pd['sites_um']):
            if not (0 <= x <= t['outline_um'][0] and 0 <= y <= t['outline_um'][1]):
                raise ValueError(f"type {tn}: pad {pd['name']} site outside outline")
            x, y = LC.on_track(P, pd['layer'], x, y)
            out.append((pd['name'], i, pd['layer'], x, y))
    return out


def port_bind_pin_records(P, tn, pins, bump_ports=None):
    """Exact top-level inventory, including physically declared landing and constant pins."""
    t = P.types[tn]
    port_pins = [dict(bus=b, bit=i) for b, i, _l, _x, _y, _f in pins]
    port_pins += [dict(bus=n, bit=None) for n, _x, _y in tap_pins(P, tn) + reset_out_pins(P, tn)]
    port_pins += [dict(bus=b["port"], bit=i) for b in (bump_ports or []) for i in range(b["width"])]
    # gen_rtl emits type-level PHY pads directly (distinct from bound hard-IP
    # bump_ports). They remain exact plan ports even without a data-face flop.
    port_pins += [dict(bus=p["name"], bit=i) for p in t.get("pads", []) for i in range(int(p["width"]))]
    import infra_rtl as IR
    port_pins += [dict(bus=p["name"], bit=None) for p in IR.type_ports(t)]
    port_pins += [dict(bus=p["name"], bit=None)
                  for p in t.get("clock", {}).get("landing_contract", {}).get("pins", [])]
    port_pins += logical_strap_pin_records(t)
    port_pins += [dict(bus=_pin_bus_bit(n)[0], bit=_pin_bus_bit(n)[1]) for n, *_ in reset_spine_pin_sites(P, tn)]
    # Forwarded input clocks may also be listed in edge_clocks: same real pin.
    return list({(p["bus"], p["bit"]): p for p in port_pins}.values())


PORT_BUF_AT_PIN_LINE = "\n# PORT-BUF-AT-PIN: output-port drivers onto their pin face, then DPL\nsource /work/port_buf_at_pin.tcl\n"
REPAIR_MACRO_CLEAR_LINE = "\n# REPAIR-MACRO-CLEAR (C-REPAIR-BUF-OVER-MACRO): repair repeaters over hard macros / blockages onto the nearest exit, then DPL\nsource /work/repair_macro_clear.tcl\n"


CORE_INPUT_PLACE_ANCHOR = "\n# QC-NK-HOLD A+P: core-input lockup latches + pipe registers FIRM at their hard-core pin\nsource /work/core_input_anchor.tcl\n"
CORE_INPUT_PLACE_CHAIN = "\n# QC-NK-HOLD A+P: feeding register chains spread to the pipe register (macro-avoiding route)\nsource /work/core_input_chain.tcl\n"


TAIL_COPY_SITE_HOOK = ("\n# KV-HG-OPUS-SITE 11-18: bind tail-split copies (land_pad_tail_split) FIRM on the trunk-end -> core-pin line\n"
                       "uplevel #0 {source /work/tail_copy_anchor.tcl}\n")
_TAIL_COPY_RE = re.compile(r"\bot_dp_dly(?:_keep)?\s*#\(\s*\.W\(1\)\s*,\s*\.D\((\d+)\)\s*\)\s+(u_pd\w+)\s*\(\s*\.clk\(\w+\)\s*,\s*"
                           r"\.d\(([^()]*)\)\s*,\s*\.q\(\w+\)\s*\)\s*;\s*//\s*landing pad tail copy for core (\S+?):(\s*strap_pads trail)?")


# KV-D23-REACH 11-18: reset spine relay copies (reset_replicate form rsync), same marker: `ot_dp_rtail #(.D(K)) u_rs_.._r<i>
# (.clk, .a(<spine>), .d(<synchroniser q>), .q(..));  // landing pad tail copy for core <region>:`
_TAIL_RST_RE = re.compile(r"\bot_dp_rtail\s*#\(\s*\.D\((\d+)\)\s*\)\s+(u_\w+)\s*\(\s*\.clk\(\w+\)\s*,\s*\.a\([^()]*\)\s*,\s*"
                          r"\.d\(([^()]*)\)\s*,\s*\.q\([^()]*\)\s*\)\s*;\s*//\s*landing pad tail copy for core (\S+?):")


def tail_copy_rows(rtl_dir):
    """[(copy inst, K, group, core tag[, "strap"])] of every bind tail-split copy in the kit RTL; group = <d source>/<K> (the copies of one
    pad: same trunk, or same in-flop and K = pad when the trunk is empty).  bind.py emits each one
    as `ot_dp_dly_keep #(.W(1), .D(K)) u_pd<K>_.. (.clk, .d(<trunk q or in-flop q>), .q(..));  // landing pad tail copy for core <tag>:`)."""
    rows = {}
    for f in sorted(Path(rtl_dir).glob("*.sv")) + sorted(Path(rtl_dir).glob("*.v")):
        txt = f.read_text(errors="replace")
        for m in list(_TAIL_COPY_RE.finditer(txt)) + list(_TAIL_RST_RE.finditer(txt)):
            kind = ("strap",) if m.re is _TAIL_COPY_RE and m.group(5) else ()      # TAIL-COPY-STRAP: the copy hangs on a strap_pads ring
            rows.setdefault(m.group(2), (m.group(2), int(m.group(1)), f"{m.group(3).strip()}/{m.group(1)}", m.group(4)) + kind)
    return list(rows.values())


def tail_copy_place(kd):
    """KV-HG-OPUS-SITE 11-18 (TAIL-COPY-SITE): automatic when the kit RTL holds bind tail-split copies, else nothing.  Writes
    kd/tail_copies.tsv, copies tail_copy_anchor.tcl and sources it at the end of face_flops.tcl (PRE_GLOBAL_PLACE, after the
    landing placement and core_input_anchor): copy last stage 1.5 um off its core pin, stages 1..K-1 evenly on the line from
    the trunk end (L1 centre of the group's consumer pins), the trunk's last stage at the trunk end, FIRM through GPL and
    released for DPL (ot_face_flops.txt).  QC st_a proof: the split without siting moved nothing (wns -901 -> -912 ps).
    Returns the number of copies listed."""
    rows = tail_copy_rows(Path(kd) / "rtl")
    if not rows:
        return 0
    kd = Path(kd)
    shutil.copyfile(Path(__file__).with_name("tail_copy_anchor.tcl"), kd / "tail_copy_anchor.tcl")
    (kd / "tail_copies.tsv").write_text("# copy\tK\tgroup (d source/K)\tcore\n" + "".join("\t".join(map(str, r)) + "\n" for r in rows))
    with (kd / "face_flops.tcl").open("a") as f_:
        f_.write(TAIL_COPY_SITE_HOOK)
    return len(rows)


PAD_CHAIN_SITE_HOOK = ("\n# PAD-CHAIN-SITE (FABLE-FIX-QC 11-18): landing-pad chains u_pd<D>_<bus>_<bit> sited from the kit netlist (launch -> captures)\n"
                       "uplevel #0 {source /work/pad_chain_site.tcl}\n")
PAD_CHAIN_SITE_MODES = ("unsited", "auto", "all")


def pad_chain_site_place(kd, env=None, cap_um=None):
    """PAD-CHAIN-SITE (FABLE-FIX-QC 11-18), opt-in by the gen env OT_PAD_CHAIN_SITE = unsited | auto | all (unset / off / 0 = nothing,
    the kit is byte-identical).  Copies pad_chain_site.tcl (and tail_copy_anchor.tcl, whose route helpers it uses; without a
    tail_copies.tsv that file does nothing by itself), sources it at the end of face_flops.tcl (PRE_GLOBAL_PLACE, after the plan
    relay_sites / stations and the tail copies) and records the mode in config.mk.  The hook sites every landing-pad chain
    u_pd<D>_<bus>_<bit> on a route from what drives it to what it feeds, read from the kit netlist: plan relay_sites rows keyed by
    the pad depth go stale when the depth changes (QC sle_ctl x7: 10,100..13,316 of 21,808 keys matched nothing, and the matched
    x_fw_i chain ended 651 um from its core pin, -97.9 ps at CTS).  Returns the mode or None.
    cap_um (plan budgets.pad_chain_pitch_cap_um, pad_chain_pitch_cap_um): with the hook on, also exported as
    OT_PAD_CHAIN_PITCH_CAP_UM (PAD-PITCH-CAP report of chains whose depth cannot hold the cap); None = config.mk as before."""
    mode = str((os.environ if env is None else env).get("OT_PAD_CHAIN_SITE", "")).strip()
    if mode in ("", "0", "off"):
        if cap_um is not None:
            print(f"WARN pad_chain_pitch_cap_um {cap_um:g} set but OT_PAD_CHAIN_SITE is off: no pad chain siting, no cap report",
                  file=sys.stderr)
        return None
    if mode not in PAD_CHAIN_SITE_MODES:
        raise ValueError(f"OT_PAD_CHAIN_SITE={mode!r}: expected one of {', '.join(PAD_CHAIN_SITE_MODES)} (or off)")
    kd = Path(kd)
    shutil.copyfile(Path(__file__).with_name("pad_chain_site.tcl"), kd / "pad_chain_site.tcl")
    if not (kd / "tail_copy_anchor.tcl").is_file():
        shutil.copyfile(Path(__file__).with_name("tail_copy_anchor.tcl"), kd / "tail_copy_anchor.tcl")
    with (kd / "face_flops.tcl").open("a") as f_:
        f_.write(PAD_CHAIN_SITE_HOOK)
    mk = (kd / "config.mk").read_text()
    cap = "" if cap_um is None else f"export OT_PAD_CHAIN_PITCH_CAP_UM = {float(cap_um):g}\n"
    (kd / "config.mk").write_text(mk.rstrip("\n") + f"\nexport OT_PAD_CHAIN_SITE = {mode}\n" + cap)
    return mode


# PAD-PITCH-CAP (FABLE-CBC-QK-0130 section 3, QC V1): "a pad chain spreads its D stages at span / (D + 1); cap the pitch at 380 um
# and put the surplus stages at the consumer end.  0 cycles where D allows it.  Where it does not, +1 pad stage on the whole latency
# group."  Evidence: cb legs u_lpad_nb_i12.r[0] -> r[1] 417.6 um, r[1] -> q 417.1 um (one-cycle reach ~580 um, target 405 um).
# The python below mirrors pad_chain_site.tcl (pcs_stage_points / pcs_cap_need / pcs_cap_ok) on a straight route of length L with
# the capture fan rb beyond the tail; the kit hook applies it on the real route and writes ot_pad_chain_cap.tsv.
_PAD_CHAIN_BUS_RE = re.compile(r"^u_pd[0-9]+_(.*)_[0-9]+$")


def pad_chain_pitch_cap_um(budgets):
    """budgets.pad_chain_pitch_cap_um (um > 0) or None (absent: no cap, kits byte-identical)."""
    v = (budgets or {}).get("pad_chain_pitch_cap_um")
    if v is None:
        return None
    v = float(v)
    if not v > 0:
        raise ValueError(f"budgets.pad_chain_pitch_cap_um must be > 0 (got {v})")
    return v


def pad_chain_stage_points(length, n, rb=0.0, cap=None):
    """Path positions of the n stages of a pad chain on a route of `length` (launch at 0, tail at length) with the capture fan rb
    beyond the tail, as pcs_stage_points: equal hops d = (length + rb) / (n + 1), stage j at min(length, j d) (surplus stages, those
    past the tail, wait at the tail = the consumer end).  cap: when n stages can hold every hop <= cap (pad_chain_cap_ok) the pitch
    is min(d, cap) from the producer, which is d (n + 1 hops of d cover length + rb); when they cannot, the spread is kept (fail-open)
    and the chain goes to pad_chain_cap_rows.  So the sites never depend on cap; it decides only the report."""
    d = float(length + rb) / (n + 1)
    if cap is not None and pad_chain_cap_ok(length, n, rb, cap):
        d = min(d, float(cap))
    return [min(float(length), j * d) for j in range(1, n + 1)]


def pad_chain_hops(length, points, rb=0.0):
    """hop lengths launch -> stage 1 -> .. -> stage n -> farthest capture (tail + rb)."""
    pts = [0.0] + list(points) + [float(length)]
    return [b - a for a, b in zip(pts, pts[1:-1])] + [pts[-1] - pts[-2] + rb]


def pad_chain_cap_need(length, rb, cap):
    """fewest stages that keep every hop <= cap on length + rb: ceil((length + rb) / cap) - 1 (as pcs_cap_need)."""
    return max(0, math.ceil(float(length + rb) / cap - 1e-9) - 1)


def pad_chain_cap_ok(length, n, rb, cap):
    """True when the n stages hold every hop <= cap at 0 added cycles (the fan beyond the tail is within the cap too)."""
    return rb <= cap * (1 + 1e-9) and pad_chain_cap_need(length, rb, cap) <= n


def pad_chain_cap_rows(tn, chains, cap):
    """PAD-PITCH-CAP report for the plan owner: chains = [(chain, length_um, fan_um, D)] (u_pd<D>_<bus>_<bit> names) ->
    [dict(type, chain, bus, span_um, fan_um, D, stages_needed)] of the chains whose D cannot hold the cap (sites unchanged:
    +pad stages on the whole latency group is a plan change, never made here).  cap None -> []."""
    if cap is None:
        return []
    out = []
    for chain, length, fan, d in chains:
        if pad_chain_cap_ok(length, d, fan, cap):
            continue
        m = _PAD_CHAIN_BUS_RE.match(chain)
        out.append(dict(type=tn, chain=chain, bus=m.group(1) if m else chain, span_um=round(float(length + fan), 1),
                        fan_um=round(float(fan), 1), D=int(d), stages_needed=pad_chain_cap_need(length, fan, cap)))
    return out


def read_pad_chain_cap_report(path):
    """rows of a kit's ot_pad_chain_cap.tsv (pad_chain_site.tcl) in the pad_chain_cap_rows form (+ cap_um)."""
    out = []
    for ln in Path(path).read_text().splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        t, c, b, span, fan, d, need, cap = ln.split("\t")
        out.append(dict(type=t, chain=c, bus=b, span_um=float(span), fan_um=float(fan), D=int(d), stages_needed=int(need),
                        cap_um=float(cap)))
    return out


LP_EVEN_HOOK = "\n# KV-PVGEN: core_link_pipe stages (u_pc_lp_*) spread to equal hops between their driver and loads\nsource /work/lp_even.tcl\n"


def core_link_pipe_place(raw, tn):
    """KV-PVGEN 11-15 (COORD 11-16): True when plan clock.core_link_pipe puts u_pc_lp_* stages in type tn (bind.core_link_pipe_spec on
    any module / source).  Then lp_even.tcl (PRE_RESIZE, after GPL) spreads every stage chain evenly between its driver and its
    loads, so GPL cannot bunch them at one end (R-RTL-6: registers added for reach are sited, never left to wirelength)."""
    cfg = ((raw or {}).get("clock") or {}).get("core_link_pipe") or {}
    if not cfg:
        return False
    if cfg.get("all"):
        return tn not in set(cfg.get("except") or [])
    return tn in set(cfg.get("types") or [])


def core_input_direct_anchor(raw, tn):
    """Pass the scoped exceptions to the pre-GPL anchor for surviving NK pipe registers."""
    clock = (raw or {}).get("clock") or {}
    cfg = clock.get("core_input_lockup") or {}
    latch_rows = (cfg.get("latch_except_by_type") or {}).get(tn) or {}
    pad_rows = (cfg.get("latch_except_hb4_by_type") or {}).get(tn) or {}
    ports = {port for ports in latch_rows.values() for port in ports}
    ports.update(bit for pads in pad_rows.values() for bit, count in pads.items() if count == 0)
    import bind as _B
    if _B.core_input_latch_dropped(raw, tn):
        # no latch anywhere in tn: every surviving pipe register keeps its 6-um seat outside the core pin
        ports.update(port for rows in (cfg.get("modules") or {}).values() for port in rows)
    if not ports:
        return ""
    # A native module may be exported as a differently named LEF master.
    # The Tcl identifies the actual hard pin by tracing its unique NK pipe.
    return f"set nka_direct {{{' '.join(sorted(ports))}}}\n"


def core_input_latch_anchor(raw, tn):
    """C-LOCKUP-NET-UNREPAIRED (KV-HOLD 11-29, hgi_v1 cl42bc8b12 4_cts): clock.core_input_lockup.anchor_latch (default off) seats every
    u_lk_nk_ lockup latch of type tn FIRM 2 um outside the hard-core pin it drives (core_input_anchor.tcl, pre-GPL, released for DPL),
    without declared pipe registers.  Cause it closes: GPL leaves a 1-load DLLx1 Q net 234 um long on average (6,314 of 6,729 latches
    over 150 um, 744 over 300 um), no repair_design runs after CTS, so the head-core pin sees a 550-900 ps slew and 240 ps of wire on a
    half-cycle path.  The long wire moves to the D side (flop -> latch, a full cycle).  Same type rule as bind.core_input_lockup."""
    cfg = ((raw or {}).get("clock") or {}).get("core_input_lockup") or {}
    if cfg.get("anchor_latch") is not True:
        return False
    if cfg.get("all"):
        return tn not in set(cfg.get("except") or [])
    return tn in set(cfg.get("types") or [])


def core_input_place(raw, tn):
    """QC-NK-HOLD 11-11 A+P placement hooks (OWNER 07:39 pipeline cycle, COORD 07:5x APPROVED): True when type tn gets
    declared pipe registers before its core-input lockup latches (bind.core_input_pipe > 0 on any listed module).
    Then core_input_anchor.tcl (end of face_flops.tcl, PRE_GLOBAL_PLACE) puts every u_lk_nk_ latch 2 um and its
    u_pc_nk_ register 6 um outside the core pin it drives (FIRM, released for DPL), and core_input_chain.tcl
    (PRE_RESIZE, after the kit's own PRE_RESIZE hook) spreads the zero-logic register chain feeding each pipe register (u_d/u_lpad/u_r8b_strap/
    u_pd stages) evenly along a macro-avoiding Manhattan route from its head.  cbn_q11 pilots: unanchored A+P TT
    worst -1681; anchored latch only reg->latch -787; anchored latch+reg -1131 at u_pc D (GPL bunched the 10-stage
    u_d10 chain within 150 um of its head, 1350 um last hop) -> pilot10 (spread at PRE_RESIZE, a chain after a hard-core
    output keeps its first stage at the pin) FF PASS -231.9, NK pins +8.2, TT -833.8 (base -824.1, NK-output class).
    Form A alone (pipe 0) is unchanged."""
    import bind as _B
    cfg = ((raw or {}).get("clock") or {}).get("core_input_lockup") or {}
    return any(_B.core_input_pipe(raw, tn, m) > 0 for m in (cfg.get("modules") or {}))


def write_partition_freeze(P, tn, kd, recs, *, private_clock_mesh=None):
    """plan_pins.json (die-plan pin centres) + freeze.json (schema partition_freeze: outline, pins_file, pins_sha256,
    pins_canon_sha256 of the die-plan pins) for kit_contract.pins_canonical; refuses the kit when io.tcl is not that
    pin set with the consumed master-plan slice applied (kit_contract.slice_expected)."""
    import hashlib
    import kit_contract as KC
    kd = Path(kd)
    w, h = P.types[tn]["outline_um"]
    if private_clock_mesh is not None:
        import hhp_clock_mesh_role as HMR
        HMR.validate_private_request(kd)
        private_clock_mesh["actual_source_config"] = HMR.actual_source_config(kd)
        private_clock_mesh["actual_config_sha256"] = HMR.digest((kd / "config.mk").read_bytes())
        (kd / "private_clock_mesh.json").write_text(json.dumps(private_clock_mesh, indent=1) + "\n")
    body = json.dumps(dict(schema="opentallas.die_plan.partition_plan_pins.v1", die=P.name, type=tn,
                           source=("gen_phys.plan_pin_records (die plan)" if private_clock_mesh is None else
                                   "gen_phys plan pins + exact PRIVATE native clock role certificate"), pins=recs), indent=1) + "\n"
    (kd / "plan_pins.json").write_text(body)
    canon = KC._canon(recs, [w, h])
    # 12.7c: a kit that consumed its master-plan slice places the slice-fixed pins where the slice says
    # (master_slice.slice_placements); every other pin is the die-plan pin
    expect = KC._canon(KC.slice_expected(kd, recs), [w, h])
    placed = KC._canon(KC.placed_pins(kd), [w, h])
    if placed != expect:
        raise ValueError(f"type {tn}: io.tcl placed pins canonical {placed[:12]} != plan pins (+ slice) {expect[:12]}")
    fz = dict(schema="opentallas.partition_freeze.v1", die=P.name, type=tn, outline_um=[w, h],
              pins_file="plan_pins.json", pins_sha256=hashlib.sha256(body.encode()).hexdigest(),
              pins_canon_sha256=canon, pins=len(recs))
    if private_clock_mesh is not None:
        fz["private_clock_mesh"] = private_clock_mesh
    # DIE-QC-59 11-01: a partition kit has the same proven boot reset as its die.
    # Core kits already staged this contract; type kits silently used LEC's four-edge
    # default, leaving reset-less pipeline/SRAM write constants unresolved.
    import kit_reset_contract
    source = kit_reset_contract.die_contract(P.name)   # DIE-HBM-97 11-09: plan die name -> contract dir
    if source is not None:
        reset_contract = kit_reset_contract.stage(kd, P.types[tn]["module"], source, plan_type=True)
        if reset_contract is not None:
            fz["reset_contract"] = reset_contract
    # Match the core-generator recipe form: candidates only, never an EQ waiver.
    # Stage before freeze/hash and asynchronous proof-policy input capture.
    hints = P.types[tn].get("lec_hints")
    if hints:
        body = json.dumps(hints, indent=1) + "\n"
        (kd / "lec_hints.json").write_text(body)
        fz["lec_hints"] = dict(file="lec_hints.json", count=len(hints),
                               sha256=hashlib.sha256(body.encode()).hexdigest())
    # KW-FIX-24 (COORD 11-06 21:2x (5)): GRAY-MSB TWIN class hints (gray FIFO pointer P[msb] == P_g[msb]) by
    # default, merged after the type's own hints (never overriding one); kits without a gray pointer are unchanged.
    import lec_gray_twin
    gray = lec_gray_twin.stage(kd, P.types[tn].get("module", tn))
    if gray is not None:
        fz["lec_hints"] = dict(file="lec_hints.json", count=gray["count"], sha256=gray["sha256"],
                               gray_msb_twin=gray["added"])
    # TOOL-LECGUIDE (OWNER 11-29): the kit_rtl LEC guidance records (one insert_relay per reset / start relay cell of the
    # top), written as a side effect of the kit, before freeze/hash; lec.py maps the relay classes from them
    import lec_guidance
    lg = lec_guidance.stage_kit(kd)
    if lg is not None:
        fz["lec_guidance"] = lg
    if (kd / "signed_parent_source.json").is_file():
        fz["signed_parent_source"] = json.loads((kd / "signed_parent_source.json").read_text())
    (kd / "freeze.json").write_text(json.dumps(fz, indent=1) + "\n")
    return fz


def io_tcl(P, tn, pins):
    t = P.types[tn]
    w, h = t["outline_um"]
    lines = [f"# GENERATED by tools/die_plan/gen.py phys: exact pins of partition type {tn} (type frame, um).",
             f"# {len(pins)} signal pins from die_plan {P.name}; neighbours use the same coordinates (abutment)."]
    for bus, bit, ln, x, y, f in sorted(pins, key=lambda p: (p[0], p[1])):
        lw = LAYER_W.get(ln, 0.04)
        # pin rectangle {w h}: long side perpendicular to the face, touching the edge
        if f in "EW":
            size, cx = (PIN_LEN_UM, lw), (x - PIN_LEN_UM / 2 if f == "E" else x + PIN_LEN_UM / 2)
            cy = y
        else:
            size, cy = (lw, PIN_LEN_UM), (y - PIN_LEN_UM / 2 if f == "N" else y + PIN_LEN_UM / 2)
            cx = x
        lines.append(f"place_pin -pin_name {{{bus}[{bit}]}} -layer {ln} -location {{{cx:.4f} {cy:.4f}}} "
                     f"-pin_size {{{size[0]:.4f} {size[1]:.4f}}}")
    import infra_rtl as IR
    for ip in IR.type_ports(t):
        x, y = ip["xy_um"]
        lines.append(f"place_pin -pin_name {{{ip['name']}}} -layer {ip['layer']} -location {{{x:.4f} {y:.4f}}} "
                     f"-pin_size {{{LAYER_W.get(ip['layer'], 0.04):.4f} 0.4800}}   ;# native infrastructure via-field, die-timed")
    top = P.layer_budget["partition_signal_max"]
    for name, x, y in tap_pins(P, tn):
        lines.append(f"place_pin -pin_name {name} -layer {top} -location {{{x:.4f} {y:.4f}}} "
                     f"-pin_size {{{LAYER_W.get(top, 0.04):.4f} {tap_pin_height(P, tn, name):.4f}}}   ;# interior: die spine tap")
    for name, x, y in reset_out_pins(P, tn):
        lines.append(f"place_pin -pin_name {name} -layer {top} -location {{{x:.4f} {y:.4f}}} "
                     f"-pin_size {{{LAYER_W.get(top, 0.04):.4f} {4 * PIN_LEN_UM:.4f}}}   ;# interior: reset wavefront out")
    for name, ln, x, y in strap_pin_sites(P, tn):
        lines.append(f"place_pin -pin_name {{{name}}} -layer {ln} -location {{{x:.4f} {y:.4f}}} "
                     f"-pin_size {{{LAYER_W.get(ln, 0.04):.4f} {4 * PIN_LEN_UM:.4f}}}   ;# interior: ID strap (tied at die top)")
    for name, ln, x, y in reset_spine_pin_sites(P, tn):
        lines.append(f"place_pin -pin_name {{{name}}} -layer {ln} -location {{{x:.4f} {y:.4f}}} "
                     f"-pin_size {{{LAYER_W.get(ln, 0.04):.4f} {4 * PIN_LEN_UM:.4f}}}   ;# interior: bound reset spine")
    if t.get("clock", {}).get("landing_contract"):
        import landing_contract as LC
        lines.append(LC.io_tcl(P, tn).rstrip())
    for name, i, ln, x, y in signal_pad_sites(P, tn):
        lines.append(f"place_pin -pin_name {{{name}[{i}]}} -layer {ln} -location {{{x:.4f} {y:.4f}}} "
                     f"-pin_size {{{LAYER_W.get(ln, 0.04):.4f} 0.4800}}   ;# declared digital package signal pad")
    import pad_clock as PC
    if t.get('clock', {}).get('pad_clock') is not None:
        lines.append(PC.io_tcl(P, tn).rstrip())
    return "\n".join(lines) + "\n"


# soft relay instances placed by relay_mid.tcl: the kept ot_s81_rly relays of the S81 frame bands (u_r<k>.u_y_<lane>);
# a plan may override it with budgets.relay_mid_re (first capture = the relay group)
# S81-TYPES-R2 11-16: [._] before u_y_ -- synthesis flattens u_r0.u_y_xo0_0 to u_u_r0_u_y_xo0_0 (col types); the [.]-only
# form matched 5 of 80 relay groups on col_h10_r2 (CTS 14 endpoints under -42 -> 2 with [._], 7,014 relay flops placed)
RELAY_MID_RE = r"^(.*[._]u_y_[A-Za-z0-9_]+)[.]"
# KV hg / hgi head-station pipeline (qkh_head_gather_stage u_hst<h>_g / _t<k>, u_head<h>_u_ftg) next to the S81 relays; the
# 34-bit qkh_head_sstage side chain (u_hst<h>_s<k>) stays a soft endpoint (< 2 % of a group) so each chain keeps ONE successor
RELAY_MID_RE_KV = r"^(.*[._]u_y_[A-Za-z0-9_]+|.*[._]u_hst[0-9]+_(?:g|t[0-9]+)|.*[._]u_head[0-9]+_u_ftg)[.]"
# FABLE-FIX-QC-COLL 11-21 (FABLE-CLOSURE-2000 lever 5.3): the QC delay-pad chains.  Every QC kit carried the S81 u_y_ regex, so
# the hook logged "OT_RELAY_MID placed 0 relay flops of 0 stations (0 relay groups)" (coll_core: 222-321 collapsed chains of
# 8,071-8,492; xs_q -> face_1 u_tx.wd 8 hops over 501 um with one hop of 372, in_data dsel -> face_0 u_tx.wd one hop of 447).
# A QC chain stage is ONE register rank of a bound ot_dp_dly pad: u_d<D>_<conn>.r[<k>][<bit>] (k = 0..D-2) and the output
# rank u_d<D>_<conn>.q[<bit>]; the packed landing pad u_lpad_<bus>.r[<k>][<bit>] / .q[<bit>] has the same form (ranks the
# plan sites with relay_sites are FIRM and skipped by the hook).  group = the rank, all bits, so a D-rank pad is a D-station
# chain.  No "$" in it (config.mk is a makefile): the rank name ends at a non-identifier character, so .q_pin / .qdata /
# .r_reset_meta of other modules do not match.  The chain ends must be fixed points (hard-core pins, ports, FIRM flops:
# plan relay_sites on the registers that launch / capture the pad), else the group is left to GPL as before.
RELAY_MID_RE_QC = (r"^(.*[._]u_y_[A-Za-z0-9_]+(?=[.])"
                   r"|.*[._]u_(?:d[0-9]+|lpad)_[A-Za-z0-9_]+[.](?:r\[[0-9]+\]|q)(?![A-Za-z0-9_]))")
# the default regex of a die (plan budgets.relay_mid_re / relay_mid_re_types and GEN env OT_RELAY_MID_RE come first); S81,
# HEAD and KV have no entry: their kits keep RELAY_MID_RE (KV types name RELAY_MID_RE_KV in their plan budgets)
RELAY_MID_RE_DIE = {"qwen_compute": RELAY_MID_RE_QC}


TAP_RESERVE_CLEAR_UM = 1.08      # a snapped pin keeps this far from the type's own layer reservation (>= 2 M7 pitches, one M7 space)


def tap_reserve_rects(P, tn):
    """Rects (type frame, um) of the type's reservation on the partition signal layer that its snapped interior pins must avoid.

    Only a type that opts in with plan clock.tap_reserve_snap = true (else the kit keeps its pins where they are: a type already
    routed with its pins must not move) and declares die_ft_bands.  Cached on P per type."""
    t = P.types[tn]
    if not t.get("clock", {}).get("tap_reserve_snap"):
        return ()
    cache = P.__dict__.setdefault("_tap_reserve_rects", {})
    if tn not in cache:
        try:
            from . import partition_ft_reserve as _R
        except ImportError:
            import partition_ft_reserve as _R
        res = _R.reservation(P, tn)
        top = P.layer_budget["partition_signal_max"]
        cache[tn] = tuple(tuple(z["rect"]) for z in (res["rectangles_um"] if res else []) if z["layer"] == top)
    return cache[tn]


def _snap_tap(P, x, y, pg_legal=True, tn=None, pin_h=None):
    """Interior tap at a crossing of the top two routing layers, clear of both layers' PG access bands.

    tn (optional): a type that opted in (plan clock.tap_reserve_snap) also keeps TAP_RESERVE_CLEAR_UM away from its own layer
    reservation (partition_ft_reserve), so the pin is not shorted by the reservation obstruction; pin_h = pin height.

    Partition stripes are offset from CORE_AREA (CORE_MARGIN_UM); the face-pin band policy also includes the
    zero-origin phase. Keeping access clear at both phases protects the pin rectangle AND its lower-layer via.
    Hard partition interfaces retain their declared LEF coordinates (pg_legal=False); their owner fixes the view.
    """
    top = P.layer_budget["partition_signal_max"]
    L = P.layers[top]
    below = f"M{int(top[1:]) - 1}"
    Lb = P.layers.get(below, L)

    rects = tap_reserve_rects(P, tn) if tn is not None else ()
    hw = LAYER_W.get(top, 0.04) / 2 + TAP_RESERVE_CLEAR_UM
    hh = (pin_h if pin_h is not None else 4 * PIN_LEN_UM) / 2 + TAP_RESERVE_CLEAR_UM

    def snap(v, LL, ln, other=None):
        pitch = LL["pitch_um"]
        k = round((v - LL["offset_um"]) / pitch)
        if not pg_legal:
            q = round(LL["offset_um"] + k * pitch, 4)
            if rects and ln == top and other is not None:
                # a hard interface keeps its declared coordinate, but an opted-in type must not keep it silently inside the band
                cx, cy = (q, other) if LL["dir"] == "V" else (other, q)
                if any(r[0] < cx + hw and cx - hw < r[2] and r[1] < cy + hh and cy - hh < r[3] for r in rects):
                    raise ValueError(f"{tn}: hard pin at ({cx:g},{cy:g}) lies in the {top} feedthrough reservation (plan clock.tap_reserve_snap)")
            return q
        # Band guards already include the stripe pair, pin half-width and at least two routing pitches.
        def clear(q):
            if any(S.pg_blocked(ln, q - origin) for origin in (0.0, CORE_MARGIN_UM)):
                return False
            if rects:       # an opted-in type: never slide a pin off the type outline to get away from a band
                lim = P.types[tn]["outline_um"][0 if LL["dir"] == "V" else 1]
                if not (0.0 < q < lim):
                    return False
            if rects and ln == top and other is not None:     # the reservation test: pin box (q, other) against the rects
                cx, cy = (q, other) if LL["dir"] == "V" else (other, q)
                return not any(r[0] < cx + hw and cx - hw < r[2] and r[1] < cy + hh and cy - hh < r[3] for r in rects)
            return True
        for radius in range(1000):
            ks = [k] if radius == 0 else [k-radius, k+radius]
            ok = [round(LL["offset_um"] + j*pitch, 4) for j in ks
                  if clear(LL["offset_um"] + j*pitch)]
            if ok:
                return min(ok, key=lambda q: (abs(q-v), q))
        raise ValueError(f"no PG-free interior tap track near {v:g} on {ln}")
    return ((snap(x, L, top, y), snap(y, Lb, below)) if L["dir"] == "V" else
            (snap(x, Lb, below), snap(y, L, top, x)))



def clock_legal_axes(P, tn, clear=None):
    """PG-safe track centres for local clock pins, inside the existing outline clearance.

    The axes use exactly _snap_tap's layers, four-decimal track coordinates,
    and both PG stripe phases. A mathematical zero-width street therefore
    contributes a clock site only if an actual consumed track exists there.
    """
    clear = S.type_tap_clear(P.types[tn]) if clear is None else clear
    top = P.layer_budget['partition_signal_max']
    below = f'M{int(top[1:]) - 1}'
    layers = (top, below) if P.layers[top]['dir'] == 'V' else (below, top)
    pg_legal = not P.types[tn].get('hard')
    out = []
    for extent, ln in zip(P.types[tn]['outline_um'], layers):
        ll = P.layers.get(ln, P.layers[top])
        pitch, offset = ll['pitch_um'], ll['offset_um']
        lo, hi = math.ceil((clear-offset)/pitch), math.floor((extent-clear-offset)/pitch)
        tracks = [round(offset+k*pitch, 4) for k in range(lo, hi+1)]
        out.append(tuple(q for q in tracks if not pg_legal or
                         not any(S.pg_blocked(ln, q-origin) for origin in (0.0, CORE_MARGIN_UM))))
    return tuple(out)


def clock_pins(P, tn):
    """every clock tap pin of a type (COORD 10-23 R4 grid, schema.tap_grid), snapped: [(port, x, y)]."""
    if (P.types[tn].get("clock", {}) or {}).get("view_taps"):
        return list(S.tap_grid(P, tn))          # real block pins: never snapped away from the metal
    return [(n,) + _snap_tap(P, x, y, pg_legal=not P.types[tn].get("hard"), tn=tn)
            for n, x, y in S.tap_grid(P, tn)]


def tap_points(P, tn):
    """(clock tap 0, reset tap) of a type in its frame, snapped.  The die spine drops onto these interior pins.  A reset
    tap missing, or on a clock tap (two pins on one spot = GRT-0080), sits one lattice step (8.64 um) away."""
    t = P.types[tn]
    h = t["outline_um"][1]
    cks = [(x, y) for _, x, y in S.tap_grid(P, tn)] + [(x, y) for _, x, y, _ in S.core_taps(P, tn)]
    ck = list(cks[0])
    rs = list(t.get("reset", {}).get("tap_um", ck))
    if (t.get("hard") and t.get("reset", {}).get("tap_um") is not None
            and t.get("clock", {}).get("tap_um") is not None
            and any(c.get("lef") and c.get("origin_um") is not None for c in t.get("contents", []))):
        # These are native hard-macro terminal coordinates, not movable buffer
        # sites. Distinct legal LEF pins can be192nm apart; the soft1um collision
        # heuristic and partition-layer snapping must not move either terminal.
        return [tuple(map(float, ck)), tuple(map(float, rs))]
    if any(abs(rs[0] - a) < 1.0 and abs(rs[1] - b) < 1.0 for a, b in cks):
        rs = [ck[0], ck[1] + 8.64 if ck[1] + 8.64 < h - 1 else ck[1] - 8.64]
        if t.get("hard_cores"):     # S81-P8 10-23: the reset tap also sits in a channel, off the clock taps
            rs = list(S.tap_clear(t, rs[0], rs[1], cks, clear=4.32))
    return [_snap_tap(P, *ck, pg_legal=not t.get("hard"), tn=tn),
            _snap_tap(P, *rs, pg_legal=not t.get("hard"), tn=tn)]


def view_root():
    """repository root of plan-relative view files when the caller gives none: $OT_REPO_ROOT (the plan's tree, REPO-ROOT-1123),
    else this tool checkout (unchanged).  GENDRY runs the tools from rt/<sha>: entry_block_boxes looked for QC NK LEFs there"""
    import taps
    return taps._root()


def core_tap_pins(P, tn):
    """CP2 early core taps of a type (schema.core_taps; clock.core_taps 'early'), snapped: [(port, x, y)].
    S81-49/kits 11-02: a tap the plan puts on a hard core's edge pin can snap a few tracks INTO a macro whose LEF
    obstructs the entry layer or the via layer below (S81 ve_m/vn_a/vn_b/vq: M5 edge pin, OBS M1-M7, port 0.02-0.4 um
    inside); such a pin is moved to the nearest PG-legal track position whose pin metal clears every obstructing
    macro (<= ENTRY_CLEAR_MAX_UM).  Taps clear of such macros are byte-identical."""
    pg = not P.types[tn].get("hard")
    taps = S.core_taps(P, tn)
    if (P.types[tn].get("clock", {}) or {}).get("view_core_taps"):
        return [(n, float(x), float(y)) for n, x, y, _ in taps]      # real block pins, as in clock_pins: never moved away from the metal
    blocks = entry_block_boxes(P, tn) if taps else []
    out = []
    for n, x, y, _ in taps:
        explicit = any(c.get("clock_entry_access") and any(
            q == n and _core_is(c, i) and pin == c["clock_entry_access"]["pin"]
            for q, i, pin, _, _ in core_tap_rows(P, tn)) for c in P.types[tn].get("hard_cores", []))
        if explicit:
            # An interior real-pin stack must not be shifted away by generic PG
            # avoidance. Its exact target M6/M7 PG cuts are emitted below.
            sx, sy = float(x), float(y)
            layer = P.layers[P.layer_budget["partition_signal_max"]]
            axis = sx if layer["dir"] == "V" else sy
            k = (axis - layer["offset_um"]) / layer["pitch_um"]
            if abs(k - round(k)) > 1e-6:
                raise ValueError(f"{tn}.{n}: explicit entry off preferred routing track")
        else:
            sx, sy = _snap_tap(P, x, y, pg_legal=pg, tn=tn)
        port_blocks = entry_block_boxes(P, tn, port=n, entry_xy=(sx, sy)) if any(
            c.get("clock_entry_access") for c in P.types[tn].get("hard_cores", [])) else blocks
        if port_blocks and _pin_hits(P, tn, n, sx, sy, port_blocks):
            sx, sy = _clear_core_tap(P, tn, n, x, y, (sx, sy), port_blocks, pg)
        out.append((n, sx, sy))
    specs = _resite_specs(P.types[tn])
    for spec in specs:
        _resite_core_tap(P, tn, taps, out, spec)
    _check_resite_spacing(P, tn, out, specs)
    return out


def _resite_specs(t):
    clock = t.get("clock") or {}
    if "core_tap_resite" not in clock:
        return []
    raw = clock["core_tap_resite"]
    specs = raw if isinstance(raw, list) else [raw]
    if not specs or any(not isinstance(s, dict) or any(
            not isinstance(s.get(k), str) for k in ("port", "inst", "pin")) for s in specs):
        raise ValueError("invalid core_tap_resite profile")
    if (len({s["port"] for s in specs}) != len(specs) or
            len({(s["inst"], s["pin"]) for s in specs}) != len(specs)):
        raise ValueError("duplicate core_tap_resite port or endpoint")
    return specs


def _resite_core_tap(P, tn, taps, out, spec):
    """Move one obstructed soft-partition M7 pad sideways on the same PG grid.

    An interior tap can snap from a real M5 pin onto a narrow M7 obstruction.
    No OBS is opened here. Existing access, route and kit gates still apply.
    """
    import lef_clock_entry as entry

    t = P.types[tn]
    if (not isinstance(spec, dict) or set(spec) != {"port", "inst", "pin", "lef_sha256", "from_xy_um", "x_um"}
            or t.get("hard") or P.layer_budget["partition_signal_max"] != "M7"
            or P.layers["M7"]["dir"] != "V"):
        raise ValueError(f"{tn}: invalid core_tap_resite profile")
    port, inst, pin = spec["port"], spec["inst"], spec["pin"]
    rows = [(i, p) for n, i, p, *_ in core_tap_rows(P, tn) if n == port]
    selected = [(i, x, y) for i, (n, x, y, _) in enumerate(taps) if n == port]
    if rows != [(inst, pin)] or pin == "*" or len(selected) != 1:
        raise ValueError(f"{tn}.{port}: core_tap_resite must name one bound pin")
    i, tx, ty = selected[0]
    _, sx, sy = out[i]
    nx = spec["x_um"]
    if (spec["from_xy_um"] != [sx, sy] or type(nx) not in (float, int) or not math.isfinite(nx)
            or nx == sx or abs(nx - sx) > ENTRY_CLEAR_MAX_UM or math.hypot(nx - tx, sy - ty) > ENTRY_CLEAR_MAX_UM
            or _snap_tap(P, nx, sy) != (nx, sy)):
        raise ValueError(f"{tn}.{port}: stale or illegal core_tap_resite track")
    core = _placed_entries(t).get(inst)
    macros = [m for m in type_macros(P, tn, view_root()) if m[0] == inst]
    if not core or core.get("clock_entry_access") or len(macros) != 1:
        raise ValueError(f"{tn}.{port}: need one unmodified core view")
    _, mod, lef, _, x, y, orient = macros[0]
    data = _CR.resolve(lef, view_root()).read_bytes()
    if _hashlib.sha256(data).hexdigest() != spec["lef_sha256"]:
        raise ValueError(f"{tn}.{port}: core_tap_resite LEF mismatch")
    blocks, target, (w, h) = entry.resite_geometry(data.decode(), mod, pin, 7, (x, y, orient))
    if (list(core["outline_um"]) != [w, h] or not any(
            l == 5 and a <= tx <= u and b <= ty <= v for l, (a, b, u, v) in target)):
        raise ValueError(f"{tn}.{port}: expected original tap at the M5 clock pin")
    old = _pin_box(P, tn, port, sx, sy)
    new = _pin_box(P, tn, port, nx, sy)
    if (abs(old[2] - old[0] - LAYER_W["M7"]) > 1e-6 or
            not (max(x, 0) <= new[0] and new[2] <= min(x + w, t["outline_um"][0])
                 and max(y, 0) <= new[1] and new[3] <= min(y + h, t["outline_um"][1]))):
        raise ValueError(f"{tn}.{port}: invalid core_tap_resite footprint")

    def gap(a, b):
        return max(a[0] - b[2], b[0] - a[2], a[1] - b[3], b[1] - a[3])

    upper = [b for l, b in blocks + target if l == 7]
    if not any(gap(old, b) < -1e-6 for b in upper):
        raise ValueError(f"{tn}.{port}: core_tap_resite original pin no longer obstructed")
    if any(gap(new, b) < P.layers["M7"]["pitch_um"] - 1e-6 for b in upper):
        raise ValueError(f"{tn}.{port}: core_tap_resite lacks M7 clearance")
    out[i] = (port, nx, sy)


def _check_resite_placement(P, tn, placed, kd):
    """Recheck the kit copy after macro moves and routing-track snap."""
    t = P.types[tn]
    for spec in _resite_specs(t):
        actual = [p for p in placed if p["inst"] == spec["inst"]]
        expected = [m for m in type_macros(P, tn, view_root()) if m[0] == spec["inst"]]
        if len(actual) != 1 or len(expected) != 1:
            raise ValueError(f"{tn}: core_tap_resite missing placed macro")
        a, e = actual[0], expected[0]
        staged = kd / "macros" / Path(a["lef"]).name
        if ((a["master"], a["x"], a["y"], a["o"]) != (e[1], *e[4:])
                or _hashlib.sha256(staged.read_bytes()).hexdigest() != spec["lef_sha256"]):
            raise ValueError(f"{tn}: core_tap_resite changed placement or staged LEF")


def _core_is(core, inst):
    """QC-CB-GEN-1115 L4/L6: True when `inst` names the hard core by its logical plan inst (u_t22) or its kit-physical inst
    (u_bound.u_t22): core_tap_rows returns the physical name once physical_inst is declared."""
    return inst is not None and inst in (core.get("inst"), core.get("physical_inst"))


ENTRY_CLEAR_MAX_UM = 2.0       # an entry is moved off a macro edge by snapping distance only, never re-planned


def _lef_metal_top(lef_text):
    """highest LAYER Mn carrying OBS or PIN geometry in a one-macro LEF (0: none)."""
    return max([int(v) for v in re.findall(r"\bLAYER\s+M(\d+)\b", lef_text)] or [0])


def _placed_entries(t):
    """{placed inst name: plan entry} for type_macros rows.  DIE-QC-97 11-09: a declared hard core wins over a
    contents[] entry of the same instance name (QC cbx_q10 u_t30: contents qfd_tile_nl_romleaf_rpf, no orient, no
    clock_entry_access, shadowed hard core qfd_tile_nl_a0c MY with the access, so the M7 entry met a solid macro)."""
    ents = {}
    for c in (t.get("hard_cores", []) or []) + (t.get("contents", []) or []):
        ents.setdefault(c.get("physical_inst") or c["inst"], c)
        ents.setdefault(c["inst"], c)
    return ents


def _access_margins(P, top):
    """one routing pitch per access layer (ASAP7 M6/M7 0.064 um = the access_v4 review windows)"""
    dflt = {L["name"]: L for L in S.ASAP7_LAYERS}
    return {k: float((P.layers.get(f"M{k}") or {}).get("pitch_um") or dflt[f"M{k}"]["pitch_um"]) for k in (top - 1, top)}


def clock_entry_lef(P, tn, core, mod, text, x, y, o):
    """DIE-QC-97 11-09: (LEF text, cuts) the kit stages for a hard core with clock_entry_access: the signed view LEF
    with its M(top-1)/M(top) OBS opened only at the access footprints (lef_clock_entry.derive_access_lef).  The pins
    and the Liberty are the signed view's, so the abstract stays paired with the signed lib; the derivation is
    recorded in clock_entry_lef.json.  Without clock_entry_access the text is returned unchanged."""
    access = core.get("clock_entry_access")
    if not access:
        return text, 0
    from lef_clock_entry import derive_access_lef
    top = int(P.layer_budget["partition_signal_max"][1:])
    return derive_access_lef(text, mod, access, top, (float(x), float(y), o), _access_margins(P, top))


ENTRY_UNION_TOL_UM = 0.05      # clock-entry windows of one LEF that differ by at most this per edge (a track offset or two) are one access


def _windows_differ(a, b):
    """largest per-edge distance (um) between two {layer: [box]} window sets; inf when the layers / counts differ"""
    if set(a) != set(b) or any(len(a[k]) != len(b[k]) for k in a):
        return float("inf")
    return max([abs(u - v) for k in a for ra, rb in zip(sorted(a[k]), sorted(b[k])) for u, v in zip(ra, rb)] or [0.0])


def stage_clock_entry_lefs(P, tn, kd, macros, resolve):
    """after macro staging: rewrite kd/macros/<lef> of every hard core with clock_entry_access to its access abstract
    and write the receipt clock_entry_lef.json.  No access in the type: nothing written (byte-identical kits).  A LEF
    shared by instances whose access windows differ is refused (one staged file per LEF name)."""
    ents = _placed_entries(P.types[tn])
    rows, by_file, win_of = [], {}, {}
    for inst, mod, lef, lib, x, y, o in macros:
        c = ents.get(inst) or {}
        if not lef or not c.get("clock_entry_access"):
            continue
        staged = Path(kd) / "macros" / resolve(lef).name
        # the staged copy (after view_lef's advisory prune) is the source; re-staging the same file stays idempotent
        src = staged.read_text()
        # STACK-TOOLS 12-11 (cbf_q00_s2: u_t01 MY is placed 0.012 um left of its plan origin by its track offset, so its window in the macro frame is
        # 0.012 um from the other MY instance's and the refusal below fired): windows of the instances of one LEF that differ by at most
        # ENTRY_UNION_TOL_UM per edge are one access, staged as the UNION (cutting OBS by each window in turn is cumulative and idempotent: the staged file
        # is the original OBS minus the union; every instance's own window is open); larger differences are different entries and are still refused.
        from lef_clock_entry import access_windows as _aw
        mine = _aw(src, mod, c["clock_entry_access"], int(P.layer_budget["partition_signal_max"][1:]), (float(x), float(y), o),
                   _access_margins(P, int(P.layer_budget["partition_signal_max"][1:])))
        prev = win_of.setdefault(staged.name, mine)
        if prev is not mine and _windows_differ(prev, mine) > ENTRY_UNION_TOL_UM:
            raise ValueError(f"type {tn}: {staged.name} staged for instances with different clock entry windows")
        new, cuts = clock_entry_lef(P, tn, c, mod, src, x, y, o)
        by_file[staged.name] = new
        staged.write_text(new)
        sha = lambda b: _hashlib.sha256(b.encode() if isinstance(b, str) else b).hexdigest()
        top = int(P.layer_budget["partition_signal_max"][1:])
        from lef_clock_entry import access_windows
        rows.append(dict(inst=inst, module=mod, pin=c["clock_entry_access"]["pin"], lef=str(lef),
                         staged=f"macros/{staged.name}", source_lef_sha256=sha(src), staged_lef_sha256=sha(new),
                         lib=str(lib) if lib else None,
                         lib_sha256=sha(resolve(lib).read_bytes()) if lib and resolve(lib).is_file() else None,
                         obs_cuts=cuts, site=[float(x), float(y), o],
                         windows_um={f"M{k}": [list(w) for w in v] for k, v in access_windows(
                             src, mod, c["clock_entry_access"], top, (float(x), float(y), o), _access_margins(P, top)).items()}))
    # instances of a re-staged LEF that carry no access share the opened abstract: they must be absent
    for inst, mod, lef, *_ in macros:
        if lef and resolve(lef).name in by_file and not (ents.get(inst) or {}).get("clock_entry_access"):
            raise ValueError(f"type {tn}: {inst} shares {resolve(lef).name} with a clock entry core but has no access")
    for r_ in rows:       # every instance of a union-staged LEF names the final staged text
        r_["staged_lef_sha256"] = _hashlib.sha256(by_file[Path(r_["staged"]).name].encode()).hexdigest()
        r_["window_union_of"] = sorted(q["inst"] for q in rows if q["staged"] == r_["staged"])
    if rows:
        (Path(kd) / "clock_entry_lef.json").write_text(json.dumps(dict(
            schema="opentallas.clock_entry_lef.v1", type=tn, rows=rows,
            rule="derived parent abstract: signed view LEF, OBS opened only at clock_entry_access footprints grown one "
                 "pitch; PIN blocks and Liberty unchanged (DIE-QC-97 11-09)"), indent=1) + "\n")
    return rows


def entry_block_boxes(P, tn, root=None, port=None, entry_xy=None):
    """[(x0, y0, x1, y1)] type-frame boxes of the placed macros (type_macros) whose metal reaches the partition entry
    layer (layer_budget partition_signal_max) or the via layer below it: LEF OBS/PIN layers, else plan obs_max."""
    t = P.types[tn]
    top = int(P.layer_budget["partition_signal_max"][1:])
    ents = _placed_entries(t)
    base = Path(root) if root else view_root()
    out = []
    for inst, mod, lef, lib, x, y, o in type_macros(P, tn, base):
        c = ents.get(inst) or {}
        if not c.get("outline_um"):
            continue
        # the staged LEF is the truth (S81 vq: plan obs_max M5, LEF OBS M1-M7); plan obs_max only without a LEF
        om = re.fullmatch(r"M(\d+)", str(c.get("obs_max") or ""))
        try:
            f = _CR.resolve(lef, base)
            mtop = _lef_metal_top(f.read_text(errors="replace")) if f.is_file() else None
        except (OSError, ValueError):
            mtop = None
        if mtop is None:
            mtop = int(om.group(1)) if om else top      # unknown view: treat as obstructing (fail closed)
        access = c.get("clock_entry_access")
        if access and port is not None:
            matched = [(n, i, pin) for n, i, pin, _, _ in core_tap_rows(P, tn)
                       if n == port and _core_is(c, i) and pin == access["pin"]]
            if matched:
                from lef_clock_entry import validate_access
                # DIE-QC-97: judged on the access abstract the kit stages (stage_clock_entry_lefs), not the blanket
                validate_access(clock_entry_lef(P, tn, c, mod, f.read_text(), x, y, o)[0], mod, access, top,
                                (float(x), float(y), o), _pin_box(P, tn, port, *entry_xy))
                continue  # only this named utility pin; every other port retains the solid macro
        if mtop < top - 1:
            continue
        w, h = map(float, c["outline_um"])
        if o in ("R90", "R270", "MXR90", "MYR90"):
            w, h = h, w
        out.append((float(x), float(y), float(x) + w, float(y) + h))
    return out


def _pin_box(P, tn, name, x, y):
    top = P.layer_budget["partition_signal_max"]
    L = P.layers[top]
    hw = float(L.get("width_um", 0.032)) / 2
    hl = (tap_pin_height(P, tn, name) if name in P.types[tn].get("clock", {}).get("tap_pin_heights_um", {})
          else 4 * PIN_LEN_UM) / 2
    return (x - hw, y - hl, x + hw, y + hl) if L["dir"] == "V" else (x - hl, y - hw, x + hl, y + hw)


def _pin_hits(P, tn, name, x, y, blocks, eps=1e-6):
    a = _pin_box(P, tn, name, x, y)
    return any(min(a[2], b[2]) - max(a[0], b[0]) > -eps and min(a[3], b[3]) - max(a[1], b[1]) > -eps for b in blocks)


def _clear_core_tap(P, tn, name, x, y, snapped, blocks, pg):
    """nearest PG-legal snapped centre (plan tap x, y moved straight out of the obstructing macro) whose pin clears
    every block, within ENTRY_CLEAR_MAX_UM of the plan tap; else the original snap (kit_contract still FAILs it)."""
    a = _pin_box(P, tn, name, x, y)
    hx, hy = (a[2] - a[0]) / 2, (a[3] - a[1]) / 2
    best = None
    for b in blocks:
        if not (min(a[2], b[2]) - max(a[0], b[0]) > -1e-6 and min(a[3], b[3]) - max(a[1], b[1]) > -1e-6):
            continue
        for step in range(0, 40):
            d = 0.012 * step
            for tx, ty in ((x, b[3] + hy + d), (x, b[1] - hy - d), (b[0] - hx - d, y), (b[2] + hx + d, y)):
                if math.hypot(tx - x, ty - y) > ENTRY_CLEAR_MAX_UM:
                    continue
                try:
                    q = _snap_tap(P, tx, ty, pg_legal=pg)
                except ValueError:
                    continue
                if _pin_hits(P, tn, name, q[0], q[1], blocks) or math.hypot(q[0] - x, q[1] - y) > ENTRY_CLEAR_MAX_UM:
                    continue
                w, h = P.types[tn]["outline_um"]
                if not (0 < q[0] < w and 0 < q[1] < h):
                    continue
                k = (math.hypot(q[0] - x, q[1] - y), q)
                best = k if best is None or k < best else best
    return best[1] if best else snapped


def clock_tap_pin_metadata(P, tn):
    """Every physical grid and early-core input already emitted by tap_pins, at its exact snapped centre."""
    return [dict(name=n, xy=[x, y]) for n, x, y in clock_pins(P, tn) + core_tap_pins(P, tn)]


CLOCK_PIN_ALIASES = ("clk", "ck")
_VIEW_CLOCK_PINS = {}


def bound_core_clock_pins(P, tn, inst, pin):
    """KW-FIX-5 11-03 (COORD 23:3x, safe form A): `pin` of a planned early core tap, read against the core's BOUND view.

    -> None when the view has that clock pin or no readable clock pins (plan pin stands, nothing changes);
    otherwise {view pin: TT insertion ps} of the pin(s) the tap must carry.  A plan pin absent from the view leaves the
    tap EMPTY in clock_taps.tcl: the core falls on a grid tap and CTS pads that tap's flops to the core's internal
    latency (col_h9_r0_p2: plan u_e3.ck, view clk 690 ps, clk_t30 flops +655 ps, 27 delay buffers, FF hold -548)."""
    import cores as C
    core = next((c for c in P.types[tn].get("hard_cores", []) or [] if c.get("inst") == inst), None)
    if core is None or pin == "*":
        return None
    key = (core.get("lib"), core.get("lef"), core.get("module"))
    if key not in _VIEW_CLOCK_PINS:     # core_tap_rows is called many times per kit; a view is parsed once
        _VIEW_CLOCK_PINS[key] = C.clock_pins(core, None)
    ck = _VIEW_CLOCK_PINS[key]
    if not ck or pin in ck:
        return None
    bits = sorted(p for p in ck if p.startswith(pin + "["))
    alias = sorted(p for p in ck if p in CLOCK_PIN_ALIASES or p.split("[")[0] in CLOCK_PIN_ALIASES)
    sel = bits or alias or [max(sorted(ck), key=lambda p: ck[p]["rise"])]
    return {p: float(ck[p]["rise"]) for p in sel}


def view_core_tap_values(P, tp, view_tt_ps, corner="TT", t=None):
    """(early, insertion) of a re-bound tap from the current view.  early = min(view insertion - common latency, what
    the tap can deliver); a tap arrives at the clock root at best, so it can be at most the common latency early.  The
    FF insertion uses the plan's FF/TT ratio on the view number, as a tap with no FF value does."""
    if view_tt_ps <= 0:          # a view with the pin but no tree arc (LEF only): the pin binds, the plan values stand
        return S.core_tap_early_ps(P, tp, corner, t), S.core_tap_insertion_ps(tp, corner)
    c = "FF" if str(corner).upper().startswith("F") else "TT"
    ins = view_tt_ps if c == "TT" else round(S.FF_TT_INSERTION_RATIO * view_tt_ps, 3)
    lat = S.common_latency_ps(P, c, t)
    return max(0.0, min(ins - lat + S.core_tap_lead_ps(t, c), lat)), ins


def core_tap_view_report(P, tn):
    """rows of core_tap_view.json / the OT_CORE_TAP_* gen lines: every planned tap whose pin the bound view re-binds."""
    out = []
    for n, _x, _y, tp in S.core_taps(P, tn):
        if "core_group" in tp or tp.get("merged_clock_ports"):
            continue
        for c in sorted((x.get("inst") for x in P.types[tn].get("hard_cores", []) or [] if x.get("inst")), key=len, reverse=True):
            if not tp["name"].startswith(c + "."):
                continue
            plan_pin = tp["name"][len(c) + 1:]
            for pin, tt in (bound_core_clock_pins(P, tn, c, plan_pin) or {}).items():
                early, ins = view_core_tap_values(P, tp, tt, t=P.types[tn])
                out.append(dict(port=n, inst=c, plan_pin=plan_pin, view_pin=pin,
                                plan_insertion_ps=S.core_tap_insertion_ps(tp), view_insertion_ps=ins,
                                plan_early_ps=S.core_tap_early_ps(P, tp, 'TT', P.types[tn]), early_ps=early,
                                clamped=ins - S.common_latency_ps(P, "TT", P.types[tn]) + S.core_tap_lead_ps(P.types[tn]) > early))
            break
    return out


def budget_tap_rows(P, tn):
    """Keep budget rows identical with one macro-avoiding grid count per type."""
    density = _density(P.types[tn])
    try:
        grid_count = 0 if density else len(S._grid_taps(P, tn))
    except ValueError:
        # S81 slice_station__t51 native split: two hard children cover the outline, so the R4 grid has no legal site.
        # An explicit type's clock ports come from its taps table alone (tap_grid), so no row is a grid row.  Other
        # explicit types keep their byte-identical budget; any other mode still refuses.
        if P.types[tn].get("clock", {}).get("tap_mode") != "explicit":
            raise
        grid_count = 0
    rows = [dict(name=n, xy=[x, y], kind="density" if density else
                 ("grid" if i < grid_count else "sinks"))
            for i, (n, x, y) in enumerate(S.tap_grid(P, tn))]
    return grid_count, rows


def core_tap_rows(P, tn, corner="TT", pending=None):
    """[(port, core inst, clock pin or '*', early_ps, insertion_ps)] of the type's early core taps: a tap named
    `<inst>` takes every clock pin of that core, `<inst>.<pin>` one pin.  A merged tap on a core with no native view
    (HBM-STREETS-3, COORD 10-27 19:12 ruling 1) keeps its plan clock pins and is appended to `pending` (PENDING-VIEW)."""
    t = P.types[tn]
    insts = [c["inst"] for c in t.get("hard_cores", []) or []]
    if S.bare_hard(t):
        # DIE-KV-60/phy 11-01 (COORD variant C): a bare hard wrapper has no hard_cores[]; its early core tap names the
        # wrapped macro by contents[].physical_inst (the placed instance, e.g. kv3_phy u_bound.u_core) or inst
        insts = sorted({c.get(k) for c in t.get("contents", []) or [] for k in ("physical_inst", "inst") if c.get(k)})
    out = []
    for n, _, _, tp in S.core_taps(P, tn):
        if "core_group" in tp:
            out.extend((n, m["inst"], m["pin"], S.core_tap_early_ps(P, tp, corner, P.types[tn]), S.core_tap_insertion_ps(tp, corner))
                       for m in tp["core_group"]["members"])
            continue
        nm = tp["name"]
        hit = None
        for i in sorted(insts, key=len, reverse=True):
            if nm == i:
                hit = (i, "*")
            elif nm.startswith(i + "."):
                hit = (i, nm[len(i) + 1:])
            if hit:
                break
        if not hit:
            raise ValueError(f"type {tn}: core tap {nm} names no hard_cores[] (bare hard: contents[]) inst")
        if tp.get("merged_clock_ports"):
            import merged_core_clocks as MC
            for pin in MC.pins_or_pending(P, tn, tp, hit[0], pending):
                out.append((n, hit[0], pin, S.core_tap_early_ps(P, tp, corner, P.types[tn]), S.core_tap_insertion_ps(tp, corner)))
        else:
            rebound = bound_core_clock_pins(P, tn, hit[0], hit[1])
            if rebound:
                # only a tap that was EMPTY in every earlier kit: a pin the view has keeps its plan values
                out.extend((n, hit[0], pin, *view_core_tap_values(P, tp, tt, corner, P.types[tn])) for pin, tt in rebound.items())
            else:
                out.append((n, hit[0], hit[1], S.core_tap_early_ps(P, tp, corner, P.types[tn]), S.core_tap_insertion_ps(tp, corner)))
    physical = {c["inst"]: content_physical_identity(c)[0] for c in P.types[tn].get("hard_cores", [])
                if "physical_inst" in c or "physical_master" in c}
    return [(n, physical.get(inst, inst), pin, early, insertion) for n, inst, pin, early, insertion in out]



def core_tap_ff_sdc(P, tn):
    """Corner overlay for dedicated core taps; the golden SDC retains its TT basis."""
    seen = set()
    lines = []
    for n, inst, pin, early, ins in core_tap_rows(P, tn, "FF"):
        if n in seen:
            continue
        seen.add(n)
        lines.append(f"# CP2 FF core tap {n} ({inst}/{pin}: internal {ins:g} ps)\n"
                     f"set_clock_latency -source -clock clk {t_lib(-early):.4f} [get_ports {n}]\n")
    if lines and tap_window_ps(P, tn):
        lines.append(f"# plan clock.tap_window {tap_window_ps(P, tn):g} ps on the FF core taps (early end only)\n"
                     + core_tap_window_tcl(P, tn, "FF"))
    if tap_offset_table(P, tn):
        gports = [n for _ck, ps in tap_window_ports(P, tn) for n in ps]
        lines.append(f"# R-CLOCK-7 plan clock.tap_offset FF arrival offsets on the grid / edge taps\n"
                     + "".join(tap_offset_lines(P, tn, [n], "FF", ck) for ck, ps in tap_window_ports(P, tn) for n in ps if n in gports))
    return "".join(lines)


def ff_overlay_text(P, tn):
    """the FF corner overlay core_taps_ff.sdc of the type.  SIGN-QC-REST 12-22: a comment-only overlay made the FF sign-off use the TT early delivery
    (cbn_q11__cl5cc92dfe: -568.1 instead of -455.57 on clk_c0..c3), so a type with early core taps / edge clocks / tap offsets whose overlay holds no
    command (or, with early core taps, no set_clock_latency) is an error here, never a file."""
    text = core_tap_ff_sdc(P, tn) + edge_clock_latency_tcl(P, tn, "ff")
    if not any(l.strip() and not l.lstrip().startswith("#") for l in text.splitlines()) or (
            core_tap_rows(P, tn) and "set_clock_latency" not in text):
        raise ValueError(f"gen_phys: {tn}: the FF core-tap overlay core_taps_ff.sdc has no clock latency although the type has early core taps / edge clocks / "
                         "tap offsets: refusing to write it (the FF sign-off would use the TT early delivery)")
    return text


def edge_clock_pins(P, tn):
    """[(port, x, y, period_mult)]: the type's PHY-edge clocks (schema clock.edge_clocks), snapped like taps."""
    return [(e["port"],) + _snap_tap(P, *e["tap_um"], tn=tn) + (int(e.get("period_mult", 1)),)
            for e in P.types[tn].get("clock", {}).get("edge_clocks", [])]


def landing_contract_metadata(P, tn):
    """Describe the placed center for a forwarded input declared at the same nominal edge tap."""
    clock = P.types[tn]["clock"]
    contract = clock["landing_contract"]
    nominal = {edge["port"]: edge["tap_um"] for edge in clock.get("edge_clocks", [])}
    if not nominal or not contract.get("pins"):
        return contract
    placed = {name: [x, y] for name, x, y, _ in edge_clock_pins(P, tn)}
    pins = []
    for pin in contract["pins"]:
        name = pin["name"]
        if (pin.get("kind") == "clock" and pin.get("dir") == "in"
                and name in nominal and pin.get("xy_um") == nominal[name]):
            pin = dict(pin, xy_um=placed[name])
        pins.append(pin)
    return dict(contract, pins=pins)


# DIE-QC-75 11-05 (QC coll_s FF hold -320 ps): plain PHY-edge clocks (clk_coll, clk_serdes, clk_d2d: one die-period port with
# no forwarded ring, unlike fclk_in_*) get one tree per region of the same size as the clk taps, balanced to the same plan
# insertion: clock_edge_split.tcl (pre-CTS root buffers) + clock_edge_balance.tcl (POST_CTS pad).  The kit decides by sink
# count, so a small domain is left alone.  Types without such a port generate byte-identical kits.
# Opt-in per die (COORD 11-05): QC only.  KV kv3_sys_SD (clk_clk_phy) has the same port shape; its owner adds the die after
# its own estimate.
EDGE_SPLIT_DIES = {"qwen_compute", "qwen_kvsys"}  # KV-SYSSD-2 11-06 (COORD approved): KV kv3_sys_SD/_v1 clk_clk_phy 5250 sinks
# DIE-KV-84 11-06 (COORD 14:4x hold rule): macro sinks keyed on their clock pin, roots kept out of the macro; opt-in
# per die so QC kits stay byte-same.
EDGE_SPLIT_MACRO_PIN_DIES = {"qwen_kvsys"}


# DIE-KV-84 11-06 (COORD 16:2x(b)): an edge clock the plan declares "cdc": "synchronized" + "cdc_evidence" is
# asynchronous to the core clock clk by design (KV clk_clk_phy: PLL clk_phy 1043 ps; its only crossings are inside
# ot_fdi_phy_cdc's two async FIFOs and 2-flop synchronisers).  Those arcs get a max delay of half the die period with
# latency ignored, which covers both bounds of the module's SDC intent (Gray-bus skew 0.5 T, storage read T - 60).
# They get no hold check and never a clock group.  Only the edge clock <-> clk pair is excepted; default plans are
# byte-same.
EDGE_CDC_CORE_CLOCK = "clk"


def edge_cdc(P, tn):
    """{edge clock port: max delay ps} of the declared synchronized edge clocks of type tn (peer: clk)."""
    out = {}
    for e in P.types[tn].get("clock", {}).get("edge_clocks", []):
        if e.get("cdc") is None:
            continue
        if e["cdc"] != "synchronized" or not str(e.get("cdc_evidence", "")).strip():
            raise ValueError(f"{tn}.{e['port']}: edge clock cdc must be 'synchronized' with a cdc_evidence")
        if int(e.get("period_mult", 1)) != 1 or e.get("source_latency_ps") or e["port"].startswith("fclk_in"):
            raise ValueError(f"{tn}.{e['port']}: edge clock cdc only on a plain die-period edge clock")
        out[e["port"]] = 0.5 * float(P.die["period_ps"])
    return out


def edge_cdc_sdc(P, tn):
    out = ""
    for n, mx in edge_cdc(P, tn).items():
        c, v = EDGE_CDC_CORE_CLOCK, t_lib(mx)
        out += (f"# DIE-KV-84 COORD 16:2x(b): {n} asynchronous to {c} (plan cdc synchronized; evidence in plan cdc_evidence)\n"
                f"set_max_delay -ignore_clock_latency {v:.4f} -from [get_clocks {n}] -to [get_clocks {c}]\n"
                f"set_max_delay -ignore_clock_latency {v:.4f} -from [get_clocks {c}] -to [get_clocks {n}]\n"
                f"set_false_path -hold -from [get_clocks {n}] -to [get_clocks {c}]\n"
                f"set_false_path -hold -from [get_clocks {c}] -to [get_clocks {n}]\n")
    return out


def edge_split_ports(P, tn):
    # REACH-FIX-1 11-12 (owner: reach fixed by script on every die): per-type opt-in clock.edge_split_ports [port, ...]
    # takes the same split (groups <= OT_EDGE_SPLIT_MAX_SINKS / SPAN, repeater chain every OT_EDGE_SPLIT_SEG_UM 200 um
    # from the port to each group root) on any die; a forwarded fclk_in_* port is split only when named there.  Types
    # without the field and dies in EDGE_SPLIT_DIES are unchanged.
    opt = list((P.types[tn].get("clock", {}) or {}).get("edge_split_ports") or [])
    die_on = P.die.get("name") in EDGE_SPLIT_DIES
    if not die_on and not opt:
        return []
    pins = edge_clock_pins(P, tn)
    out = [n for n, _x, _y, m in pins if m == 1 and not n.startswith("fclk_in")
           and not edge_source_latency(P, tn, n) and (die_on or n in opt)]
    out += [n for n, _x, _y, m in pins if m == 1 and n.startswith("fclk_in") and n in opt and n not in out]
    return out


# DIE-HEAD-21 (opt-in plan clock.edge_clocks[].source_latency_ps): a source-forwarded edge clock (count-aligned ring
# write clock) reaches its port at the SENDER's export arrival + wire, not at 0 while its data inputs are timed on the
# vclk insertion (DH19: 2272 ring writers -130.6 ps at source latency 0).  The measured range is a source latency on
# the edge clock: -early = min arrival (OpenSTA/PT use the early source latency for the CAPTURE clock of setup checks
# and the launch of holds), -late = max arrival (capture of holds, launch of setups), so one SDC is pessimistic for
# both checks within a corner.  The corner itself cannot share one SDC (same reason as the vclk, ruling 9.7): TT goes
# into constraint.sdc, FF into the core_taps_ff.sdc corner overlay (OT_CORE_TAP_CORNER_FILE, read by vclk_corner.tcl
# ff / postcts FF gate / sign-off FF; vclk_corner.tcl tt re-applies the constraint.sdc lines).  Absent: no line.
def edge_source_latency(P, tn, port):
    return any(e["port"] == port and "source_latency_ps" in e for e in P.types[tn].get("clock", {}).get("edge_clocks", []))


def edge_clock_latency(P, tn):
    """[(port, {"tt": (early, late), "ff": (early, late)}, basis)] for the type's edge clocks with source_latency_ps."""
    out = []
    for e in P.types[tn].get("clock", {}).get("edge_clocks", []):
        sl = e.get("source_latency_ps")
        if sl is None:
            continue
        if tap_window_ps(P, tn):      # the window's port-level -early/-late lines would override the clock-level arrival
            raise ValueError(f"type {tn}: edge clock {e['port']} source_latency_ps with a plan clock.tap_window")
        v = {}
        for c in ("tt", "ff"):
            a, b = float(sl[c]["early"]), float(sl[c]["late"])
            if not 0 <= a <= b:
                raise ValueError(f"type {tn}: edge clock {e['port']} {c} source latency early {a:g} / late {b:g} ps "
                                 "needs 0 <= early <= late")
            v[c] = (a, b)
        out.append((e["port"], v, sl["basis"]))
    return out


def edge_clock_latency_tcl(P, tn, corner):
    """the -early / -late source latency lines of the type's edge clocks at corner 'tt' | 'ff' ('' without any)."""
    out = ""
    for n, v, basis in edge_clock_latency(P, tn):
        a, b = v[corner]
        out += (f"# forwarded edge clock {n} {corner.upper()} arrival at the port {a:g}..{b:g} ps ({basis}): early = "
                "setup capture, late = hold capture\n"
                f"set_clock_latency -source -early {t_lib(a):.4f} [get_clocks {n}]\n"
                f"set_clock_latency -source -late {t_lib(b):.4f} [get_clocks {n}]\n")
    return out
def tap_pin_height(P, tn, name):
    """Optional actual clock-pin metal height; centres and default geometry stay fixed."""
    value = P.types[tn].get('clock',{}).get('tap_pin_heights_um',{}).get(name,4*PIN_LEN_UM)
    if not math.isfinite(value) or value < 4*PIN_LEN_UM:
        raise ValueError(f'{tn}.{name}: clock pin height must be finite and >= {4*PIN_LEN_UM}')
    return value


def tap_pins(P, tn):
    """[(port, x, y)]: every clock tap (+ early core taps) + the reset tap (+ PHY-edge clock pins)."""
    import reset_tree as RT
    if RT.wavefront(P) and not P.types[tn].get("hard"):     # OWNER DECISION 13: the wavefront reset IN site
        rs = tuple(RT.in_pin(P, tn))
    else:
        rs = tuple(tap_points(P, tn)[1])
    # HEAD-94 11-12 (hd_st_n4 GRT-0209 'Pin arst_n is completely outside the die area'): a plan reset.in_sites site left outside a
    # CROPPED outline (lepB 1123.2 -> 993.6, in_site x 1115.04) must still give a legal pin.  Clamp ONLY the physical pin into the
    # type outline; the reset-tree solver keeps its own (unclamped) IN site, so no reset depth / relay changes anywhere in the die
    # (moving the site itself re-solved the signed hd_tile tree).  Inside sites are untouched (byte-identical kits).
    _ow, _oh = P.types[tn]["outline_um"]
    _m = 2 * PIN_LEN_UM
    if not (0.0 <= rs[0] <= _ow and 0.0 <= rs[1] <= _oh):
        rs = (min(max(rs[0], _m), _ow - _m), min(max(rs[1], _m), _oh - _m))
    st = [("start_i",) + tuple(RT.start_in_pin(P, tn))] if RT.start_broadcast(P) and not P.types[tn].get("hard") else []
    base_clocks = clock_pins(P, tn) + core_tap_pins(P, tn)
    edge_clocks = [e[:3] for e in edge_clock_pins(P, tn)]
    clocks = base_clocks + edge_clocks
    heights = P.types[tn].get('clock',{}).get('tap_pin_heights_um',{})
    known = {name for name,_,_ in clocks}
    if set(heights)-known:
        raise ValueError(f'{tn}: unknown clock pin height overrides {sorted(set(heights)-known)}')
    w,h=P.types[tn]['outline_um']
    for name,x,y in clocks:
        if name in heights:
            half=tap_pin_height(P,tn,name)/2
            if y-half < -1e-6 or y+half > h+1e-6:
                raise ValueError(f'{tn}.{name}: extended clock pin metal leaves type outline')
    pins = base_clocks + [("arst_n",) + rs] + st + edge_clocks
    _check_resite_spacing(P, tn, pins, _resite_specs(P.types[tn]))
    return pins


def _check_resite_spacing(P, tn, pins, specs):
    """Check each selected pad against the final positions of all peers."""
    for spec in specs:
        port = spec["port"]
        match = [q for q in pins if q[0] == port]
        others = [_pin_box(P, tn, *q) for q in pins if q[0] != port]
        if len(match) != 1 or _pin_hits(P, tn, *match[0], others, eps=P.layers["M7"]["pitch_um"] - 1e-6):
            raise ValueError(f"{tn}.{port}: core_tap_resite conflicts with another tap")


def core_reset_sdc(rsts, per):
    """THE core-kit reset IO rule, shared by every core-kit generator (FLOW-GEN-2 (d), COORD 10-28 all-die sweep of
    the HBM-CORES-REBAL-8 fix; OWNER DECISION 13 reset wavefront; die reset contract): a core reset pin is driven by
    the die reset tree's last relay flop (reset_tree.py), so it is a SYNCHRONOUS input timed under the normal data
    IO budget (IO_BUDGET x T, both max and min from the generator's $non_clk_in lines), recovery / removal timed.
    No reset-specific input delay: the old 0.5 T line ("released one cycle ahead, recovery at 1 T") modelled an
    unregistered half-cycle source that the reset tree does not have, and cost 0.3 T of every reset path (HBM
    lanes__canon -464.6 ps).  Returns the SDC comment for the reset ports (empty without reset pins)."""
    if not rsts:
        return ""
    return (f"# reset {' '.join(rsts)}: wavefront relay -> registered synchronous input, "
            f"data IO budget ({IO_BUDGET * per:.4f})\n")


def reset_out_pins(P, tn):
    """[(port, x, y)] interior registered reset OUT pins of a wavefront plan type (reset_tree.out_pins)."""
    import reset_tree as RT
    return RT.out_pins(P, tn) + RT.start_out_pins(P, tn)


# KV-KITS-4 10-27: declared hard-IP LINE SIDE (plan contents[]/hard_cores[].bump_ports, bind.py bump_pins) in the kit
# port contract.  The binder exports each declared bump pin of a hard core as a partition port (bind_report.json
# bump_ports[].part_port, named from the as-built leaf); kit-rtl keeps it as a bound-only wrapper pin.  Without it in
# port_bind_pins.json the pre-floorplan port_bind gate counts the line side as extra ports (kv3_sys_c: 1168 bits of
# u_ucie_rom link_*/far_*).  Names come from the bind (never re-derived here); the plan declaration, the bind report
# and the kit-rtl wrapper must agree or the kit is refused.
def declared_bumps(P, tn):
    """[(inst, module, pin, dir, width)] of the plan type's declared hard-IP line side (contents[] + hard_cores[])."""
    t = P.types[tn]
    out = []
    for e in t.get("contents", []) + t.get("hard_cores", []):
        for b in e.get("bump_ports") or []:
            # QC-PHY-1 11-14: the bind names the logical inst, the kit places the physical one (physical_inst/_master)
            pinst = content_physical_identity(e)[0] if e.get("physical_inst") else e["inst"]
            out.append((pinst, e.get("module", e["inst"]), b["pin"], b["dir"], int(b["width"])))
    return out


def kit_bump_ports(P, tn, kit_rtl_filelist, root=None):
    """[dict(port, inst, module, pin, dir, width)]: the declared bump pins of a kit-rtl type with the bound partition
    port names, read from <filelist dir>/kit_rtl.json -> bind_out/bind_report.json.  [] when the plan declares none."""
    import gen_rtl
    dec = declared_bumps(P, tn)
    pads = pad_bumps(P, tn, kit_rtl_filelist, root)
    if not dec:
        return pads
    kj = Path(kit_rtl_filelist).with_name("kit_rtl.json")
    if not kj.is_file():
        raise gen_rtl.GenError(f"type {tn}: declares bump_ports but kit-rtl {kj} is missing (bound port names unknown)")
    kr = json.loads(kj.read_text())
    import bound_r8_straps as _BRS              # FLOW-PROC-A 11-21: kit copy first, then bind_out; a miss names the paths + host
    rep_f = _BRS.bind_file(kj, kr, "bind_report.json")
    if rep_f is None:
        raise gen_rtl.GenError(f"type {tn}: declares bump_ports but {_BRS.missing_text(kj, kr, 'bind_report.json')}")
    rep = json.loads(rep_f.read_text())
    insts = set(kr.get("instances") or [])
    def sid(n):
        return re.sub(r'_+', '_', re.sub(r'[^A-Za-z0-9_]', '_', n)).strip('_')

    bound = {}
    for b in rep.get("bump_ports", []):
        if b["partition"] not in insts:
            continue
        pin_key = (b["pin"], b["dir"], int(b["width"]))
        candidates = [d for d in dec if d[2:] == pin_key]
        if len(candidates) > 1:
            leaf = b["leaf"].split('.', 1)[-1]
            candidates = [d for d in candidates if sid(d[0].removeprefix('u_bound.')) == leaf]
        if len(candidates) != 1:
            raise gen_rtl.GenError(f"type {tn}: bump {b['leaf']}.{b['pin']} matches {len(candidates)} declarations")
        inst, mod, pin, d, width = candidates[0]
        key = (inst, mod, pin, d, width)
        if bound.setdefault(key, b["part_port"]) != b["part_port"]:
            raise gen_rtl.GenError(f"type {tn}: bump {inst}.{pin} has inconsistent partition port names")
    if set(bound) != set(dec):
        raise gen_rtl.GenError(f"type {tn}: plan bump_ports not all bound: {sorted(set(dec) - set(bound))[:4]}")
    bop = {b["port"]: (b["dir"], int(b["width"])) for b in kr.get("bound_only_pins", [])}
    digital_pads = {p['name']: p for p in P.types[tn].get('pads', []) if p.get('sites_um') and not p.get('macro_pin')}
    out = []
    for (inst, mod, pin, d, width), port in sorted(bound.items(), key=lambda kv: kv[1]):
        if bop.get(port) != (d, width):
            raise gen_rtl.GenError(f"type {tn}: bump port {port} ({d} {width}) is not a bound-only pin of the kit-rtl wrapper")
        if port in digital_pads:
            pd = digital_pads[port]
            if ({'in': 'input', 'out': 'output'}[pd['dir']], pd['width']) != (d, width):
                raise gen_rtl.GenError(f"type {tn}: signal pad {port} does not match bound line-side port")
            # A source-only digital receiver disappears into a wire; this is a physically placed type pad,
            # timed at the existing capture logic, rather than a placed hard macro with an invented LEF.
            continue
        out.append(dict(port=port, inst=inst, module=mod, pin=pin, dir=d, width=width))
    return out + pads


def kit_spare_out_bits(kit_rtl_filelist):
    """DIE-S81-46 (COORD 10-30 14:0x (2)(b) declared spare-out): the plan output bits the kit-rtl wrapper ties to 0,
    from <filelist dir>/kit_rtl.json spare_out_bits (+ narrow_buses for the bit range: bound..plan-1; a plan bus with
    no bound bit is spare as a whole).  face_guard reads them from kit spare_out.json.  [] without kit_rtl.json or
    spare bits (no file: byte-identical kits)."""
    import gen_rtl
    kj = Path(kit_rtl_filelist).with_name("kit_rtl.json")
    if not kj.is_file():
        return []
    kr = json.loads(kj.read_text())
    narrow = {x["port"]: (int(x["bound"]), int(x["plan"])) for x in kr.get("narrow_buses") or []}
    out = []
    for e in kr.get("spare_out_bits") or []:
        port, n = e["port"], int(e["bits"])
        lo, hi = narrow.get(port, (0, n))
        if hi - lo != n:
            raise gen_rtl.GenError(f"{kj}: spare_out_bits {port} x{n} != narrow bus range [{hi - 1}:{lo}]")
        out += [f"{port}[{i}]" for i in range(lo, hi)]
    return out


def kit_dead_inputs(kit_rtl_filelist):
    """DIE-S81-51/SPARE 11-03 (COORD 09:3x dead-input declaration form): the kit dead_inputs.json document the bind's
    kit-rtl step wrote into kit_rtl.json "dead_inputs" (the narrow plan input bits beyond the bound payload width that
    the generated wrapper leaves unconnected), or None.  Fail-closed: the receipt wrapper must still hash to its sha256
    and every bit must lie in a proven narrow range or a wholly unbound input whose native ABI, strict mapping and literal unread wrapper are re-proved. face_guard still proves 0 loads/0 drivers."""
    import gen_rtl
    from face_guard import dead_input_list
    kj = Path(kit_rtl_filelist).with_name("kit_rtl.json")
    if not kj.is_file():
        return None
    doc = json.loads(kj.read_text()).get("dead_inputs")
    if not doc:
        return None
    try:
        bits = dead_input_list(doc)
    except ValueError as exc:
        raise gen_rtl.GenError(f"{kj}: {exc}") from exc
    rc = doc["proof"]["receipt"]
    wf = Path(rc["wrapper"])
    if not wf.is_file() or _hashlib.sha256(wf.read_bytes()).hexdigest() != rc["sha256"]:
        raise gen_rtl.GenError(f"{kj}: dead_inputs receipt wrapper {wf} missing or sha256 changed")
    ok = {f"{x['port']}[{i}]" for x in rc.get("narrow_buses") or [] for i in range(int(x["bound"]), int(x["plan"]))}
    import kit_dead_inputs
    manifest=json.loads(kj.read_text())
    try:
        ok.update(kit_dead_inputs.validate_unbound(manifest,rc))
        if rc.get('unbound_input_buses'):
            # Re-prove final source reads at GEN, even if an earlier hash was valid.
            kit_dead_inputs.refresh(manifest,wf)
    except (ValueError,OSError) as exc:
        raise gen_rtl.GenError(f"{kj}: {exc}") from exc
    if not set(bits) <= ok:
        raise gen_rtl.GenError(f"{kj}: dead_inputs bits outside proven input ranges: {sorted(set(bits) - ok)[:5]}")
    return doc


# S81-SERDES-PHY-3 10-31 (opt-in pads[].macro_pin {inst, pin}): an AS-BUILT type pad that is wired straight to one pin
# of a placed hard part (physical_parts[].physical_inst / hard_cores[] / contents[] macro view: the S81 PMA line side
# io_pma_rx/tx/tck) is the same line side as a bound bump: no face register, its top pin ON the macro pin
# (bump_pin_sites), face_guard proves the bit drives / loads exactly that one macro pin.  The name is the plan pad
# itself (gen_rtl emits it), so no bind report is needed; a kit-rtl wrapper must carry it as a bound-only pin.
def pad_bumps(P, tn, kit_rtl_filelist=None, root=None):
    """[dict(port, inst, module, pin, dir, width)] of the type pads that declare macro_pin.  [] when none do."""
    import gen_rtl
    t = P.types[tn]
    pads = [p for p in t.get("pads", []) if p.get("macro_pin")]
    if not pads:
        return []
    views = {m[0]: m[1] for m in type_macros(P, tn, root)}
    bop = None
    if kit_rtl_filelist:
        kj = Path(kit_rtl_filelist).with_name("kit_rtl.json")
        if kj.is_file():
            bop = {b["port"]: (b["dir"], int(b["width"])) for b in json.loads(kj.read_text()).get("bound_only_pins", [])}
    out = []
    for p in pads:
        inst, pin, w = p["macro_pin"]["inst"], p["macro_pin"]["pin"], int(p["width"])
        if p.get("clock"):
            raise gen_rtl.GenError(f"type {tn}: pad {p['name']}: a macro_pin pad is line-side data, not a clock pad")
        if inst not in views:
            raise gen_rtl.GenError(f"type {tn}: pad {p['name']}: macro_pin inst {inst} has no placed view")
        d = {"in": "input", "out": "output"}[p["dir"]]          # netlist port kind, as the bind report's bump dir
        if bop is not None and bop.get(p["name"]) != (d, w):
            raise gen_rtl.GenError(f"type {tn}: pad {p['name']} ({p['dir']} {w}) is not a bound-only pin of the kit-rtl "
                                   f"wrapper ({bop.get(p['name'])})")
        row = dict(port=p["name"], inst=inst, module=views[inst], pin=pin, dir=d, width=w)
        if p["macro_pin"].get("abut"):          # PAD-ABUT-SITE 12-19: only when set, so a kit without it stays byte-identical
            row["abut"] = True
        out.append(row)
    return out


def pad_abut_wire_config(mk, kd):
    """config.mk text with POST_DETAIL_ROUTE_TCL = pad_abut_wire.tcl.  An existing POST_DETAIL_ROUTE_TCL line is kept working:
    it is replaced by a chain file that sources pad_abut_wire.tcl and then the kit's own hook."""
    m = re.search(r"^((?:override\s+)?export\s+POST_DETAIL_ROUTE_TCL\s*=\s*)(\S+)\s*$", mk, re.M)
    if not m:
        return mk.rstrip("\n") + "\nexport POST_DETAIL_ROUTE_TCL = /work/pad_abut_wire.tcl\n"
    if m.group(2) in ("/work/pad_abut_wire.tcl", "/work/post_drt_chain.tcl"):
        return mk
    (Path(kd) / "post_drt_chain.tcl").write_text("# GENERATED (PAD-ABUT-WIRE-1): POST_DETAIL_ROUTE steps in order\n"
                                                 f"source /work/pad_abut_wire.tcl\nsource {m.group(2)}\n")
    return mk[:m.start()] + m.group(1) + "/work/post_drt_chain.tcl" + mk[m.end():]


def seam_tip_config(mk, kd):
    """config.mk text with seam_tip_final.tcl as the LAST POST_DETAIL_ROUTE step (HEAD-FULL-DIE/HOSTE 12-03): 1 nm router patch tips beside
    macro pins (M4/M5.S.5 in the merged layout) are cut after the final detail route.  An existing hook line runs first through a chain file."""
    m = re.search(r"^((?:override\s+)?export\s+POST_DETAIL_ROUTE_TCL\s*=\s*)(\S+)\s*$", mk, re.M)
    if not m:
        return mk.rstrip("\n") + "\nexport POST_DETAIL_ROUTE_TCL = /work/seam_tip_final.tcl\n"
    if m.group(2) in ("/work/seam_tip_final.tcl", "/work/post_drt_seam_chain.tcl"):
        return mk
    (Path(kd) / "post_drt_seam_chain.tcl").write_text("# GENERATED (SEAM-TIP-FINAL): POST_DETAIL_ROUTE steps in order\n"
                                                      f"source {m.group(2)}\nsource /work/seam_tip_final.tcl\n")
    return mk[:m.start()] + m.group(1) + "/work/post_drt_seam_chain.tcl" + mk[m.end():]


def pad_abut_strip_config(mk, kd):
    """PAD-ABUT-STRIP-1 (S81-FIX-OPUS 11-17, lever 5): config.mk text with PRE_FINAL_REPORT_TCL = pad_abut_strip.tcl, the partner of
    pad_abut_wire.tcl: the in-pin pad segments are removed again before OpenRCX (ODB-0420 tilepin inside iterm).  An existing
    PRE_FINAL_REPORT_TCL is kept working through a chain file that sources the strip first."""
    m = re.search(r"^((?:override\s+)?export\s+PRE_FINAL_REPORT_TCL\s*=\s*)(\S+)\s*$", mk, re.M)
    if not m:
        return mk.rstrip("\n") + "\nexport PRE_FINAL_REPORT_TCL = /work/pad_abut_strip.tcl\n"
    if m.group(2) in ("/work/pad_abut_strip.tcl", "/work/pre_final_chain.tcl"):
        return mk
    (Path(kd) / "pre_final_chain.tcl").write_text("# GENERATED (PAD-ABUT-STRIP-1): PRE_FINAL_REPORT steps in order\n"
                                                  f"source /work/pad_abut_strip.tcl\nsource {m.group(2)}\n")
    return mk[:m.start()] + m.group(1) + "/work/pre_final_chain.tcl" + mk[m.end():]


def macro_port_chain_place(kd, t, macros):
    """MACRO-PORT-CHAIN (QC-R3-PHYSB-F 11-30), opt-in plan partition_types.<t>.macro_port_chain {cell, port_cell,
    pitch_um}: a hard-wrapper tile whose only cell area is a strip beside its one macro.  The resizer puts the repair
    buffers of a block-port <-> macro-pin net over the macro (DPL-0033; legalised with a wide window: TT -613 ps), so
    macro_port_chain.tcl, appended to face_flops.tcl (PRE_GLOBAL_PLACE, before buffer_ports / repair_design), seats
    each such net's buffer chain along the strip.  Non-inverting buffers only.  Absent = byte-identical kit."""
    c = t.get("macro_port_chain")
    if not c:
        return False
    if not macros:
        raise ValueError("macro_port_chain: the type places no macro")
    for name in ("macro_port_chain.tcl", "macro_port_chain_reseat.tcl"):
        shutil.copyfile(Path(__file__).with_name(name), kd / name)
    release = kd / "face_flops_release.tcl"
    release.write_text(release.read_text() + "\nuplevel #0 {source /work/macro_port_chain_reseat.tcl}\n")
    hook = kd / "face_flops.tcl"
    hook.write_text(hook.read_text() + "\n# MACRO-PORT-CHAIN (QC-R3-PHYSB-F)\n"
                    f"set ::mpc_cfg_cell {c['cell']}\nset ::mpc_cfg_port_cell {c['port_cell']}\n"
                    f"set ::mpc_cfg_pitch_um {float(c['pitch_um']):g}\nuplevel #0 {{source /work/macro_port_chain.tcl}}\n")
    return True


def pad_bump_dt_tcl(bumps):
    """S81-PMATX-DT: PRE_GLOBAL_PLACE Tcl marking the nets of the macro_pin pads dont_touch.  A marked net must be
    the direct pad net (its port BTerm + exactly one ITerm of the pad's macro master, an output for an output pad and an
    input for an input pad, nothing else); any other shape is an error, and so is a pad whose bit count differs from its
    width.  PAD-IN-DIRECT-1 11-17: input pads are rows too (serdes__t13 io_pma_rx: buffer_ports put a buffer chain between
    the die pin and the macro pin it lies on, 544 M5 shorts at detail route)."""
    rows = " ".join("{%s %s %s %d %s}" % (b["port"], b["module"], b["pin"], b["width"], b["dir"]) for b in bumps)
    return PAD_BUMP_DT_TCL.replace("@ROWS@", rows)


PAD_BUMP_DT_TCL = r"""# GENERATED by tools/die_plan/gen_phys.py (S81-PMATX-DT 11-09, PAD-IN-DIRECT-1 11-17): macro_pin pads (die pin == macro pin)
# keep their direct net: dont_touch before buffer_ports / repair_design.  Rows: port macro_master macro_pin width dir.
uplevel #0 {
set pdt_rows {@ROWS@}
set pdt_blk [ord::get_db_block]
set pdt_total 0
foreach pdt_r $pdt_rows {
  lassign $pdt_r pdt_port pdt_master pdt_pin pdt_w pdt_dir
  set pdt_n 0
  foreach pdt_b [$pdt_blk getBTerms] {
    set pdt_nm [$pdt_b getName]
    set pdt_tail [string range $pdt_nm [string length $pdt_port] end]
    if {[string first $pdt_port $pdt_nm] != 0 || ($pdt_tail ne "" && ![regexp {^\[[0-9]+\]$} $pdt_tail])} continue
    set pdt_net [$pdt_b getNet]
    if {$pdt_net eq "NULL"} { error "OT_PADBUMP_DT: pad $pdt_nm has no net" }
    set pdt_it [$pdt_net getITerms]
    if {[llength $pdt_it] != 1 || [[[[lindex $pdt_it 0] getInst] getMaster] getName] ne $pdt_master
        || !($pdt_dir eq "input" ? [[lindex $pdt_it 0] isInputSignal] : [[lindex $pdt_it 0] isOutputSignal])
        || ![string match "${pdt_pin}*" [[[lindex $pdt_it 0] getMTerm] getName]]} {
      error "OT_PADBUMP_DT: pad $pdt_nm net [$pdt_net getName] is not the direct $pdt_master/$pdt_pin pad net"
    }
    $pdt_net setDoNotTouch 1
    incr pdt_n
  }
  if {$pdt_n != $pdt_w} { error "OT_PADBUMP_DT: pad $pdt_port marked $pdt_n of $pdt_w bits" }
  incr pdt_total $pdt_n
}
puts "OT_PADBUMP_DT dont_touch $pdt_total macro_pin pad nets (no port buffer, no repair)"
}
"""


def _lef_macro_pins(lef, module):
    """{pin bit name: (layer, x0, y0, x1, y1)} (first PORT rect) and the SIZE (w, h) of MACRO module in a LEF."""
    text = Path(lef).read_text()
    m = re.search(r"\bMACRO\s+" + re.escape(module) + r"\b(.*?)\bEND\s+" + re.escape(module) + r"\b", text, re.S)
    if m is None:
        raise ValueError(f"{lef}: no MACRO {module}")
    body = m[1]
    sz = re.search(r"\bSIZE\s+([0-9.]+)\s+BY\s+([0-9.]+)", body)
    if sz is None:
        raise ValueError(f"{lef}: MACRO {module} has no SIZE")
    pins = {}
    for pm in re.finditer(r"^\s*PIN\s+(\S+)\s*$(.*?)^\s*END\s+\1\s*$", body, re.S | re.M):
        g = re.search(r"\bLAYER\s+(\S+)\s*;\s*RECT\s+([-0-9.]+)\s+([-0-9.]+)\s+([-0-9.]+)\s+([-0-9.]+)", pm[2])
        if g:
            pins[pm[1]] = (g[1],) + tuple(float(v) for v in g.groups()[1:])
    return pins, (float(sz[1]), float(sz[2]))


def _orient_rect(o, w, h, x0, y0, x1, y1):
    # the 8 DEF orients, as kit_contract._place_rect (kit_gen_lint bump_pin_at_macro re-checks with it): an
    # OT_MACRO_MOVES orient now reaches here (BUMP-AT-PLACED 12-15), so the rotated ones are supported too
    f = {"R0": lambda x, y: (x, y), "MX": lambda x, y: (x, h - y), "MY": lambda x, y: (w - x, y),
         "R180": lambda x, y: (w - x, h - y), "R90": lambda x, y: (h - y, x), "R270": lambda x, y: (y, w - x),
         "MXR90": lambda x, y: (y, x), "MYR90": lambda x, y: (h - y, w - x)}.get(o)
    if f is None:
        raise ValueError(f"bump pin placement: macro orient {o} not supported (R0/MX/MY/R180/R90/R270/MXR90/MYR90)")
    (a, b), (c, d) = f(x0, y0), f(x1, y1)
    return min(a, c), min(b, d), max(a, c), max(b, d)


def bump_pin_sites(P, tn, bumps, macros, base):
    """[(port, bit, layer, cx, cy, w, h)] type frame: every bump bit ON its hard core's own LEF pin shape (the bump is
    the hard IP's pin: no partition wiring, the die connects to it from above).  A pads[].macro_pin.abut pad (bump
    "abut") instead sits one pin width OUTSIDE the macro, abutting that pin shape (PAD-ABUT-SITE 12-19)."""
    by_inst = {m[0]: m for m in macros}
    out = []
    cache = {}
    placed = None                               # every placed macro box, only built when a bump abuts (review #370 S1)

    def placed_boxes():
        boxes = []
        for inst_, mod_, lef_, _lib, x_, y_, o_ in macros:
            if lef_ not in cache:
                cache[lef_] = _lef_macro_pins(_CR.resolve(lef_, base), mod_)
            a0, b0, a1, b1 = _orient_rect(o_, *cache[lef_][1], 0.0, 0.0, *cache[lef_][1])
            boxes.append((inst_, x_ + a0, y_ + b0, x_ + a1, y_ + b1))
        return boxes

    for b in bumps:
        if b["inst"] not in by_inst:
            raise ValueError(f"type {tn}: bump {b['port']}: hard core {b['inst']} has no placed view (lef/origin)")
        inst, mod, lef, lib, x, y, o = by_inst[b["inst"]]
        if lef not in cache:
            cache[lef] = _lef_macro_pins(_CR.resolve(lef, base), mod)
        pins, (mw, mh) = cache[lef]
        for i in range(b["width"]):
            key = f"{b['pin']}[{i}]" if f"{b['pin']}[{i}]" in pins or b["width"] > 1 else b["pin"]
            if key not in pins:
                raise ValueError(f"type {tn}: bump {b['port']}[{i}]: {lef} MACRO {mod} has no pin {key}")
            ln, *r = pins[key]
            x0, y0, x1, y1 = _orient_rect(o, mw, mh, *r)
            if b.get("abut"):
                # PAD-ABUT-SITE 12-19: one pin width outside the macro, abutting its pin (kit_gen_lint re-checks it)
                import kit_contract as KC
                x0, y0, x1, y1 = KC.abut_rect((x0, y0, x1, y1), _orient_rect(o, mw, mh, 0.0, 0.0, mw, mh))
                placed = placed_boxes() if placed is None else placed
                why = KC.abut_landing_problem((x + x0, y + y0, x + x1, y + y1), tuple(P.types[tn]["outline_um"]), placed)
                if why:
                    raise ValueError(f"type {tn}: bump {b['port']}[{i}]: {why}")
            out.append((b["port"], i, ln, round(x + (x0 + x1) / 2, 4), round(y + (y0 + y1) / 2, 4),
                        round(x1 - x0, 4), round(y1 - y0, 4)))
    return out


M123_TRACKS = """make_tracks M3 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.009 -y_pitch 0.036
make_tracks M2 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.045 -y_pitch 0.270
make_tracks M2 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.081 -y_pitch 0.270
make_tracks M2 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.117 -y_pitch 0.270
make_tracks M2 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.153 -y_pitch 0.270
make_tracks M2 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.189 -y_pitch 0.270
make_tracks M2 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.225 -y_pitch 0.270
make_tracks M2 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.270 -y_pitch 0.270
make_tracks M1 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.009 -y_pitch 0.036
"""


def make_tracks_tcl(P):
    """M4-M9 from the plan's layer table (symmetric offsets = pitch / 2, schema.ASAP7_LAYERS), M1-M3 as the platform."""
    lines = ["# GENERATED by tools/die_plan/gen.py: plan tracks (M4-M9 symmetric: offset = pitch / 2) + platform M1-M3."]
    for n in ("M9", "M8", "M7", "M6", "M5", "M4"):
        L = P.layers.get(n)
        if L:
            lines.append(f"make_tracks {n} -x_offset {_um(L['offset_um'])} -x_pitch {_um(L['pitch_um'])} "
                         f"-y_offset {_um(L['offset_um'])} -y_pitch {_um(L['pitch_um'])}")
    return "\n".join(lines) + "\n" + M123_TRACKS


PDN = """# GENERATED by tools/die_plan/gen.py phys: partition PDN (abutment-continuous, die grid 8.64 um).
add_global_connection -net {VDD} -inst_pattern {.*} -pin_pattern {^VDD$} -power
add_global_connection -net {VSS} -inst_pattern {.*} -pin_pattern {^VSS$} -ground
global_connect
set_voltage_domain -name {CORE} -power {VDD} -ground {VSS}
define_pdn_grid -name {top} -voltage_domains {CORE} -pins {M7}
add_pdn_stripe -grid {top} -layer {M1} -width {0.018} -pitch {0.54} -offset {0} -followpins
add_pdn_stripe -grid {top} -layer {M2} -width {0.018} -pitch {0.54} -offset {0} -followpins
add_pdn_stripe -grid {top} -layer {M5} -width {0.12} -spacing {0.072} -pitch {4.32} -offset {2.064}
add_pdn_stripe -grid {top} -layer {M6} -width {0.288} -spacing {0.096} -pitch {4.32} -offset {1.968}
add_pdn_stripe -grid {top} -layer {M7} -width {0.288} -spacing {0.096} -pitch {8.64} -offset {4.128}
add_pdn_connect -grid {top} -layers {M1 M2}
add_pdn_connect -grid {top} -layers {M2 M5}
add_pdn_connect -grid {top} -layers {M5 M6}
add_pdn_connect -grid {top} -layers {M6 M7}
"""


# PG-AWARE-1 11-14 (FABLE-WAVE-REVIEW fix 6 S2(a), DRT-0255 on QC sle_st_b_v2 x_fw_ctl_p2_i[464], S81 slice_station t49
# ft2_i[324], KV kv3_io_cor o_serdes_W_tx_up_d1[1]): pdngen measures -offset from CORE_AREA, but PDN's offsets are TYPE
# frame values (schema.PART_PG_BANDS, mock_lef, the face-pin band policy all put the M7 pair centre at 4.32 + 8.64 k).
# With the default 4.32 um core margin M5 / M6 (pitch 4.32) land where the plan says, M7 (pitch 8.64) lands half a pitch
# off: on the plan's PG-free tracks, where pin_positions puts face pins.  A pin at the face then has its own M7 track
# taken by the stripe 4.3 um inside, M8 die reserve above and the face pin band beside it: no access path.
# pdn_die_phase rewrites each partition-grid stripe offset of PDN to (type-frame offset - core origin) mod pitch, so every
# stripe sits at its plan position whatever the core margin.  M5 / M6 at margin 4.32 and all layers at margin 0 keep
# their bytes.  Gen environment OT_PG_DIE_PHASE=1 turns it on (default off until the rollout proof, PG-AWARE-1).
PG_DIE_PHASE_STRIPES = {"M5": (False, "0.12", "0.072", 4.32), "M6": (True, "0.288", "0.096", 4.32),
                        "M7": (False, "0.288", "0.096", 8.64)}      # layer: (horizontal, width, spacing, pitch)


# PG-PINBAND-1 11-14 (FABLE-ROUTE lever 2): 59 of 189 detail routes died on DRT-0255 about 2 h into iteration 0, 25 of 48 within
# 80 um of the west face (ports, first station ranks).  pg_pin_check.tcl runs as the last POST_PDN step: every signal pin box
# on M5-M7 within OT_PG_PIN_CHECK_BAND_UM (80) of a die face whose same-layer gap to a PG stripe is below the layer spacing
# stops the kit (error FAIL_PREFLOOR, PGPIN-0255 evidence lines in the floorplan log, pg_pin_check.tsv).  Gen environment
# OT_PG_PIN_CHECK=1 stops, =warn only prints.  Cell keepout is checked in grt_pre via PG-AWARE-1 (pg_cell_keepout.tcl).
def pg_pin_check_mode():
    return os.environ.get("OT_PG_PIN_CHECK", "").strip() in ("1", "warn")


def pg_short_v56_on():
    """PG-SHORT-V56 (COORD 12-25): gen env OT_PG_SHORT_V56=drop takes out the M5-M6 supply vias pdngen makes at strap ends (32 nm cuts in a
    288 nm M6 strap, V5.M6.AUX.2).  Default off: a kit generated without it is unchanged."""
    v = os.environ.get("OT_PG_SHORT_V56", "").strip()
    if v not in ("", "0", "drop"):
        raise SystemExit(f"OT_PG_SHORT_V56={v!r}: only drop, 0 or empty")
    return v == "drop"


def pg_rail_check_on():
    """PG-RAIL-CHECK-1 (COORD 11-17): runs on every kit (blocking or advisory: pg_rail_check_blocking); gen env OT_PG_RAIL_CHECK=0 off."""
    return os.environ.get("OT_PG_RAIL_CHECK", "").strip() != "0"


def pg_rail_check_blocking(phy_region):
    """1 = a row without rails fails the kit, 0 = advisory (ADVISORY_FAIL line + pg_rail_check.json, kit goes on).
    COORD 11-17 (owner R-MINIMAL: new checks are advisory outside the blocking set): blocking only on kits with a PHY supply
    region, where PHY-REGION-ROWS-1 applies and the defect was measured; advisory everywhere else.  Gen env
    OT_PG_RAIL_CHECK=warn makes it advisory everywhere, =fail blocking everywhere."""
    mode = os.environ.get("OT_PG_RAIL_CHECK", "").strip()
    return 0 if mode == "warn" else 1 if mode == "fail" else int(bool(phy_region))


def phy_region_rows_tcl(rects):
    """PRE_TAPCELL Tcl: the region rects (type um) + phy_region_rows.tcl, which replaces every row that overlaps a PHY supply
    region by its pieces outside the region before tap / endcap insertion."""
    body = Path(__file__).with_name("phy_region_rows.tcl").read_text()
    return ("# GENERATED by tools/die_plan/gen.py phys (PHY-REGION-ROWS-1): region rects of phy_pg.json\n"
            "set prr_rects {" + " ".join("{" + " ".join(f"{v:g}" for v in r) + "}" for r in rects) + "}\n" + body)


def pg_pin_check_hook_tcl():
    return "\n".join([
        "# GENERATED (OT_PG_PIN_CHECK, PG-PINBAND-1): pin-access check on the open DB right after pdngen",
        "# ORFS sources POST_PDN_TCL inside a proc: run at global scope",
        f"set ::env(BAND_UM) {os.environ.get('OT_PG_PIN_CHECK_BAND_UM', '80').strip() or '80'}",
        "set ::env(OUT) /work/pg_pin_check.tsv",
        f"set ::env(OT_PG_PIN_CHECK_WARN) {1 if os.environ.get('OT_PG_PIN_CHECK', '').strip() == 'warn' else 0}",
        "set ::pgpc_hook 1",
        "uplevel #0 {source /work/pg_pin_check.tcl}", ""])


def check_die_spots(t, path):
    """A reviewed table must survive both source selection and copying to the kit."""
    if 'die_spots_sha256' in t:
        if not path or not path.is_file() or _hashlib.sha256(path.read_bytes()).hexdigest() != t['die_spots_sha256']:
            raise ValueError("missing or mismatched die spots for this plan")


def pg_die_phase_on(t=None):
    if t and t.get("pg_die_phase") is True:
        return True
    return os.environ.get("OT_PG_DIE_PHASE", "").strip() == "1"


def pdn_die_phase(pdn, core_area):
    """pdn text with every PDN-template partition stripe (layer, width, spacing, pitch of PDN) re-offset from the core
    origin core_area[0] (vertical) / core_area[1] (horizontal) to its type-frame position."""
    out = []
    for ln in pdn.split("\n"):
        m = re.match(r"(add_pdn_stripe -grid \{[^}]+\} -layer \{(M\d)\} -width \{([\d.]+)\} -spacing \{([\d.]+)\} "
                     r"-pitch \{([\d.]+)\} -offset \{)([\d.]+)(\}.*)$", ln)
        if m and m.group(2) in PG_DIE_PHASE_STRIPES:
            horiz, wd, sp, pitch = PG_DIE_PHASE_STRIPES[m.group(2)]
            if (m.group(3), m.group(4)) == (wd, sp) and abs(float(m.group(5)) - pitch) < 1e-9:
                o = float(core_area[1] if horiz else core_area[0])
                v = round((float(m.group(6)) - o) % pitch, 4)
                if abs(v - pitch) < 1e-6:
                    v = 0.0
                ln = f"{m.group(1)}{v:g}{m.group(7)}"
        out.append(ln)
    return "\n".join(out)


# DIE-HEAD-5 PGCUT (DRT-TRIAL-1 10-28, opt-in plan partition_types.<t>.pg_island_cut): the kit M6 PG straps of PDN
# (VDD offset 1.968, VSS one width + spacing after it, pitch 4.32, width 0.288; horizontal) run over the hard cores.
# A signed core's in-core island pins (interior M5 signal/clock pins, e.g. the elemA/elemB centre rst_n) can only be
# reached through an M5->M6 via; where such a pin lies under (or within M6 spacing of) a strap, the only access shorts
# the strap (hd_tile: 5 x M6 Short rst_n vs VDD).  Legal core moves cannot fix it (rows 0.27 x M4 tracks 0.048 ->
# steps of 2.16 = half the strap pitch, and clk / rst_n sit 2.16 apart, so one of them is always covered).  The cut
# removes the strap metal (and its M6 vias) over a window = pin x +- PG_CUT_MARGIN_UM, the strap's own y extent, after
# pdngen (POST_PDN_TCL); the strap stays connected on both sides through its other vias.
PG_M6 = (1.968, 0.288, 0.096, 4.32)          # offset, width, spacing, pitch (PDN M6 line)
PG_CUT_MARGIN_UM = 0.6                       # x: via M6 enclosure + M6 end-of-line spacing + an M7 escape track
PG_CUT_SPACE_UM = 0.072                      # y: M6 min spacing (pin -> strap) that also counts as covered
PG_CUT_EDGE_UM = 2.0                         # an "interior" pin is at least this far from every core edge


def _orient_rect_r(r, w, h, o):
    x0, y0, x1, y1 = r
    xs = {"R0": (x0, x1), "MX": (x0, x1), "MY": (w - x1, w - x0), "R180": (w - x1, w - x0)}[o]
    ys = {"R0": (y0, y1), "MY": (y0, y1), "MX": (h - y1, h - y0), "R180": (h - y1, h - y0)}[o]
    return xs[0], ys[0], xs[1], ys[1]


def lef_interior_pins(path, layer="M5", edge=PG_CUT_EDGE_UM, *, selected_pin=None):
    """([(pin, (x0, y0, x1, y1))], (w, h)): macro-frame rects of SIGNAL/CLOCK pins on `layer` at least `edge` from
    every macro edge (the in-core island pins), and the macro SIZE."""
    text = Path(path).read_text(errors="replace")
    w, h = map(float, re.search(r"SIZE\s+([-\d.]+)\s+BY\s+([-\d.]+)", text).groups())
    out = []
    if selected_pin is None:
        blocks = (m.groups() for m in re.finditer(r"\n\s*PIN\s+(\S+)(.*?)\n\s*END\s+\1\b", text, re.S))
    else:
        import pinband_site
        # Targeted clock entry cuts need one pin. The legacy broad scanner
        # backtracks through every bus pin whose name ends in a bracket.
        blocks = ((name, body) for name, body in pinband_site.pin_blocks(text) if name == selected_pin)
    for name, body in blocks:
        u = re.search(r"USE\s+(\w+)", body)
        if (u.group(1) if u else "SIGNAL") not in ("SIGNAL", "CLOCK"):
            continue
        for lm in re.finditer(r"LAYER\s+(\w+)\s*;(.*?)(?=LAYER|\bEND\b)", body, re.S):
            if lm.group(1) != layer:
                continue
            for r in re.finditer(r"RECT\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)", lm.group(2)):
                x0, y0, x1, y1 = map(float, r.groups())
                if min(x0, y0, w - x1, h - y1) >= edge:
                    out.append((name, (x0, y0, x1, y1)))
    return out, (w, h)


def pg_island_cuts(P, tn, root=None):
    """[(inst, pin, (x0, y0, x1, y1))] type-frame cut windows of an opt-in type (pg_island_cut): every interior M5
    pin of a placed hard core, grown by PG_CUT_MARGIN_UM in x and PG_CUT_SPACE_UM in y.  Which straps it hits is
    decided on the actual pdngen geometry (pg_island_cut_tcl), not re-derived here.  [] when not opted in."""
    t = P.types[tn]
    selected = {(c.get("physical_inst") or c["inst"]): c["clock_entry_access"]["pin"]
                for c in t.get("hard_cores", []) if c.get("clock_entry_access")}
    island = bool(t["pg_island_cut"]) if "pg_island_cut" in t else macro_pin_pad_type(t)
    if not island and not selected:
        return []
    import cores as C
    cuts = []
    # default mode (no explicit type key): only the placed hard cores, never the PHY / memory macros
    hard = {(c.get("physical_inst") or c["inst"]) for c in t.get("hard_cores", [])}
    for inst, _mod, lef, _lib, ox, oy, o in type_macros(P, tn, root):
        if not island and inst not in selected:
            continue
        if island and "pg_island_cut" not in t and inst not in hard and inst not in selected:
            continue
        pins, (w, h) = lef_interior_pins(C.resolve(lef, root), selected_pin=None if island else selected[inst])
        if not island and not pins:
            raise ValueError(f"{tn}.{inst}: actual clock entry has no interior M5 target pin")
        for pin, r in pins:
            x0, y0, x1, y1 = _orient_rect_r(r, w, h, o)
            cuts.append((inst, pin, (round(x0 + ox - PG_CUT_MARGIN_UM, 4), round(y0 + oy - PG_CUT_SPACE_UM, 4),
                                     round(x1 + ox + PG_CUT_MARGIN_UM, 4), round(y1 + oy + PG_CUT_SPACE_UM, 4))))
    return cuts


def clock_entry_pg_cuts(P, tn):
    """Targeted actual M7 utility windows; other macros/clock pins stay unchanged."""
    cuts=[]
    for core in P.types[tn].get("hard_cores", []):
        access=core.get("clock_entry_access")
        if access:
            for rect in access["footprints_um"]["M7"]:
                cuts.append(dict(inst=core.get("physical_inst") or core["inst"], pin=access["pin"], layer="M7",
                    rect_um=[round(rect[0]-.072,6),round(rect[1]-.072,6),
                             round(rect[2]+.072,6),round(rect[3]+.072,6)]))
    return cuts


def pg_island_cut_tcl(cuts):
    """POST_PDN_TCL: every M6 VDD/VSS strap sbox that overlaps a pin window is split around the window's x span
    (full strap height), then every PG via touching M6 inside a cut is removed."""
    L = ["# GENERATED by tools/die_plan/gen.py phys (DIE-HEAD-5 PGCUT, opt-in pg_island_cut): M6 PG strap cuts over",
         "# in-core island pins (gen_phys.pg_island_cuts).  Runs after pdngen (POST_PDN_TCL).",
         "# ORFS sources POST_PDN_TCL inside a proc: run at global scope so the procs below see pgc_* (FLOW-GEN-1 10-28)",
         "uplevel #0 {",
         "set pgc_b [ord::get_db_block]", "set pgc_u [$pgc_b getDbUnitsPerMicron]",
         "set pgc_cuts {}; set pgc_via 0",
         "proc pgc_layers {s} {",
         "  foreach v [list [$s getTechVia] [$s getBlockVia]] {",
         '    if {$v ne "NULL" && $v ne ""} { return [list [[$v getTopLayer] getName] [[$v getBottomLayer] getName]] }',
         "  }",
         "  return {}",
         "}",
         "proc pgc_window {wx0 wy0 wx1 wy1} {",
         "  global pgc_b pgc_u pgc_cuts",
         "  set X0 [expr {round($wx0*$pgc_u)}]; set Y0 [expr {round($wy0*$pgc_u)}]",
         "  set X1 [expr {round($wx1*$pgc_u)}]; set Y1 [expr {round($wy1*$pgc_u)}]",
         "  foreach net {VDD VSS} {",
         "    set n [$pgc_b findNet $net]",
         '    if {$n eq "NULL" || $n eq ""} continue',
         "    foreach sw [$n getSWires] {",
         "      foreach s [$sw getWires] {",
         "        if {[$s isVia]} continue",
         '        if {[[$s getTechLayer] getName] ne "M6"} continue',
         "        if {[$s xMax] <= $X0 || [$s xMin] >= $X1 || [$s yMax] <= $Y0 || [$s yMin] >= $Y1} continue",
         "        set lay [$s getTechLayer]; set st [$s getWireShapeType]",
         "        set a [$s xMin]; set b [$s yMin]; set c [$s xMax]; set d [$s yMax]",
         "        odb::dbSBox_destroy $s",
         "        if {$a < $X0} { odb::dbSBox_create $sw $lay $a $b $X0 $d $st }",
         "        if {$c > $X1} { odb::dbSBox_create $sw $lay $X1 $b $c $d $st }",
         "        lappend pgc_cuts [list $net $X0 $b $X1 $d]",
         "      }",
         "    }",
         "  }",
         "}"]
    for inst, pin, (x0, y0, x1, y1) in cuts:
        L.append(f"pgc_window {x0:.4f} {y0:.4f} {x1:.4f} {y1:.4f}   ;# {inst}.{pin}")
    L += ["foreach cut $pgc_cuts {",
          "  lassign $cut net X0 Y0 X1 Y1",
          "  foreach sw [[$pgc_b findNet $net] getSWires] {",
          "    foreach s [$sw getWires] {",
          "      if {![$s isVia]} continue",
          "      if {[$s xMax] <= $X0 || [$s xMin] >= $X1 || [$s yMax] <= $Y0 || [$s yMin] >= $Y1} continue",
          '      if {"M6" in [pgc_layers $s]} { odb::dbSBox_destroy $s; incr pgc_via }',
          "    }",
          "  }",
          "}",
          'puts "OT_PG_ISLAND_CUT windows=%d strap_cuts=[llength $pgc_cuts] vias_removed=$pgc_via"' % len(cuts), "}"]
    return "\n".join(L) + "\n"


# PG-AWARE-1 11-14 (FABLE-HARD-QCHEAD section 3 fix 2, HEAD hd_host_e u_epc): DRC 64 flat for 25 DRT iterations, all at
# the west M6 pin face of u_epc (x 423.2-423.5): the core's M6 pins have 0.36 um pitch, so every twelfth (ft[60], [72],
# ...) lies inside a parent M6 VSS stripe that runs to 48 nm from the pin.  Stop the parent stripes of a layer
# FACE_CUT_UM before every macro face that carries pins on that layer (M6 horizontal stripes at W/E faces, M5/M7 vertical
# stripes at N/S faces) over the face's pin span; the strap stays connected through its other vias.  Generator env
# OT_PG_FACE_CUT=1 or plan partition_types.<t>.pg_face_cut turns it on (rollout switch); no core re-sign.
FACE_CUT_UM = 1.5
FACE_PIN_TOL_UM = 0.5                         # a face pin starts within this of the macro edge
FACE_CUT_LAYERS = {"M5": "NS", "M6": "WE", "M7": "NS"}   # layer: faces its partition stripes run into


def macro_pin_pad_type(t):
    """A type with a line-side macro_pin pad (the serdes PMA types).  PG-PIN-CUT-DEFAULT 11-17: these get the PG face cut and
    the island cut by default: serdes__t13 ended detail route with 63 violations at the dchn hard core (36 shorts + 21 EOL
    where cw_q top-face M5 pins run beside the M5 VDD strap, 6 M6 spacing at clk / rst_n under the M6 pair).  A type key
    pg_face_cut / pg_island_cut: false opts out."""
    return any(p.get("macro_pin") for p in t.get("pads", []) or [])


def pg_face_cut_layers(t):
    """Strap layers the face cut stops.  Plan pg_face_cut: true = every FACE_CUT_LAYERS layer, false = none, a list of layer
    names = only those.  HEAD-W-DRC 11-24 (hd_lep0N_w): pdngen ends a parent M7 strap 0.104 um (0.072 wide-metal spacing +
    0.032) from a core's M7 face pin, so an escape via at the pin mouth lands 0.045 um from the strap (M7 DRC).  ["M7"] drops
    only the strap stub past its last M6 crossing: no M5 rail stack and no M6-M7 via goes, unlike the all-layer cut.  The list
    form also cuts FACE_CUT_UM inward: a strap that resumes over the core starts 0.104 um behind the pin."""
    if not pg_face_cut_on(t):
        return ()
    v = t.get("pg_face_cut")
    if isinstance(v, (list, tuple)):
        bad = sorted(set(v) - set(FACE_CUT_LAYERS))
        if bad:
            raise ValueError(f"pg_face_cut layers {bad}: only {sorted(FACE_CUT_LAYERS)}")
        return tuple(ln for ln in FACE_CUT_LAYERS if ln in v)
    return tuple(FACE_CUT_LAYERS)


def pg_face_cut_on(t):
    if "pg_face_cut" in t:
        return bool(t["pg_face_cut"])
    return os.environ.get("OT_PG_FACE_CUT", "").strip() == "1" or macro_pin_pad_type(t)


def lef_face_pins(path, layers=tuple(FACE_CUT_LAYERS), tol=FACE_PIN_TOL_UM):
    """([(layer, (x0, y0, x1, y1))], (w, h)): macro-frame rects of SIGNAL/CLOCK pins on `layers` within tol of an edge.
    Line scan (a 6 MB tile LEF took 94 s with the PIN ... END <pin> regex)."""
    w = h = None
    out, pin, use, layer, rects = [], None, "SIGNAL", None, []
    for line in Path(path).read_text(errors="replace").splitlines():
        tok = line.split()
        if not tok:
            continue
        k = tok[0]
        if k == "SIZE" and w is None and len(tok) >= 4:
            w, h = float(tok[1]), float(tok[3])
        elif k == "PIN" and pin is None and len(tok) >= 2:
            pin, use, layer, rects = tok[1], "SIGNAL", None, []
        elif pin is None:
            continue
        elif "USE" in tok[:-1]:
            use = tok[tok.index("USE") + 1].rstrip(";")
        elif k == "LAYER" and len(tok) >= 2:
            layer = tok[1].rstrip(";")
        elif k == "RECT" and layer in layers and len(tok) >= 5:
            rects.append((layer, tuple(float(v) for v in tok[1:5])))
        elif k == "END" and len(tok) >= 2 and tok[1] == pin:
            if use in ("SIGNAL", "CLOCK"):
                out += rects
            pin = None
    out = [(ln, r) for ln, r in out if min(r[0], r[1], w - r[2], h - r[3]) < tol]
    return out, (w, h)


def pg_face_cuts(P, tn, root=None):
    """[(inst, layer, face, (x0, y0, x1, y1))] type-frame windows: for every placed macro face with pins on a layer whose
    partition stripes run into that face, the FACE_CUT_UM strip outside the face over the pin span (+ M6 spacing).  The
    list form (pg_face_cut_layers) adds a fifth item, the merged pin intervals along the face: only a stripe within spacing
    of a pin is stopped, the stripes between the pins stay whole."""
    t = P.types[tn]
    layers = pg_face_cut_layers(t)
    if not layers:
        return []
    import cores as C
    sp = PG_CUT_SPACE_UM
    inw = FACE_CUT_UM if isinstance(t.get("pg_face_cut"), (list, tuple)) else 0.0
    cuts = []
    for inst, _mod, lef, _lib, ox, oy, o in type_macros(P, tn, root):
        pins, (w, h) = lef_face_pins(C.resolve(lef, root), layers)
        faces, spans = {}, {}
        for ln, r in pins:
            x0, y0, x1, y1 = _orient_rect_r(r, w, h, o)
            for face, hit in (("W", x0 < FACE_PIN_TOL_UM), ("E", x1 > w - FACE_PIN_TOL_UM),
                              ("S", y0 < FACE_PIN_TOL_UM), ("N", y1 > h - FACE_PIN_TOL_UM)):
                if hit and face in FACE_CUT_LAYERS[ln]:
                    lo, hi = (y0, y1) if face in "WE" else (x0, x1)
                    a = faces.setdefault((ln, face), [lo, hi])
                    a[0], a[1] = min(a[0], lo), max(a[1], hi)
                    spans.setdefault((ln, face), set()).add((lo, hi))
        for (ln, face), (lo, hi) in sorted(faces.items()):
            if face == "W":
                r = (ox - FACE_CUT_UM, oy + lo - sp, ox + inw, oy + hi + sp)
            elif face == "E":
                r = (ox + w - inw, oy + lo - sp, ox + w + FACE_CUT_UM, oy + hi + sp)
            elif face == "S":
                r = (ox + lo - sp, oy - FACE_CUT_UM, ox + hi + sp, oy + inw)
            else:
                r = (ox + lo - sp, oy + h - inw, ox + hi + sp, oy + h + FACE_CUT_UM)
            c = (inst, ln, face, tuple(round(v, 4) for v in r))
            if inw:
                base = oy if face in "WE" else ox
                iv = []
                for p0, p1 in sorted(spans[ln, face]):
                    p0, p1 = round(base + p0 - sp, 4), round(base + p1 + sp, 4)
                    if iv and p0 <= iv[-1][1]:
                        iv[-1] = (iv[-1][0], max(iv[-1][1], p1))
                    else:
                        iv.append((p0, p1))
                c += (tuple(iv),)
            cuts.append(c)
    return cuts


def pg_face_cut_tcl(cuts):
    """POST_PDN_TCL: every VDD/VSS stripe sbox of the window's layer that overlaps the window is split around it (the
    stripe's run direction: x for M6, y for M5/M7), then the PG vias with that layer inside a cut are removed."""
    L = ["# GENERATED by tools/die_plan/gen.py phys (PG-AWARE-1 FACECUT): parent PG stripes stop before macro pin faces",
         "# (gen_phys.pg_face_cuts).  Runs after pdngen (POST_PDN_TCL).",
         "uplevel #0 {",
         "set pgf_b [ord::get_db_block]", "set pgf_u [$pgf_b getDbUnitsPerMicron]",
         "set pgf_cuts {}; set pgf_via 0; set pgf_wins {}",
         "proc pgf_layers {s} {",
         "  foreach v [list [$s getTechVia] [$s getBlockVia]] {",
         '    if {$v ne "NULL" && $v ne ""} { return [list [[$v getTopLayer] getName] [[$v getBottomLayer] getName]] }',
         "  }",
         "  return {}",
         "}",
         "proc pgf_window {ln wx0 wy0 wx1 wy1 {ivs {}}} {",
         "  global pgf_b pgf_u pgf_cuts pgf_wins",
         "  set X0 [expr {round($wx0*$pgf_u)}]; set Y0 [expr {round($wy0*$pgf_u)}]",
         "  set X1 [expr {round($wx1*$pgf_u)}]; set Y1 [expr {round($wy1*$pgf_u)}]",
         "  lappend pgf_wins [list $X0 $Y0 $X1 $Y1]",
         '  set horiz [expr {$ln eq "M6"}]',
         "  foreach net {VDD VSS} {",
         "    set n [$pgf_b findNet $net]",
         '    if {$n eq "NULL" || $n eq ""} continue',
         "    foreach sw [$n getSWires] {",
         "      foreach s [$sw getWires] {",
         "        if {[$s isVia]} continue",
         "        if {[[$s getTechLayer] getName] ne $ln} continue",
         "        if {[$s xMax] <= $X0 || [$s xMin] >= $X1 || [$s yMax] <= $Y0 || [$s yMin] >= $Y1} continue",
         "        if {[llength $ivs]} {",
         "          if {$horiz} { set lo [$s yMin]; set hi [$s yMax] } else { set lo [$s xMin]; set hi [$s xMax] }",
         "          set hit 0",
         "          foreach iv $ivs { if {$hi > [lindex $iv 0]*$pgf_u && $lo < [lindex $iv 1]*$pgf_u} { set hit 1; break } }",
         "          if {!$hit} continue",
         "        }",
         "        set lay [$s getTechLayer]; set st [$s getWireShapeType]",
         "        set a [$s xMin]; set b [$s yMin]; set c [$s xMax]; set d [$s yMax]",
         "        odb::dbSBox_destroy $s",
         "        if {$horiz} {",
         "          if {$a < $X0} { odb::dbSBox_create $sw $lay $a $b $X0 $d $st }",
         "          if {$c > $X1} { odb::dbSBox_create $sw $lay $X1 $b $c $d $st }",
         "          lappend pgf_cuts [list $net $ln [expr {max($a,$X0)}] $b [expr {min($c,$X1)}] $d]",
         "        } else {",
         "          if {$b < $Y0} { odb::dbSBox_create $sw $lay $a $b $c $Y0 $st }",
         "          if {$d > $Y1} { odb::dbSBox_create $sw $lay $a $Y1 $c $d $st }",
         "          lappend pgf_cuts [list $net $ln $a [expr {max($b,$Y0)}] $c [expr {min($d,$Y1)}]]",
         "        }",
         "      }",
         "    }",
         "  }",
         "}"]
    for inst, ln, face, (x0, y0, x1, y1), *ivs in cuts:
        iv = " {" + " ".join(f"{{{a:.4f} {c:.4f}}}" for a, c in ivs[0]) + "}" if ivs else ""
        L.append(f"pgf_window {ln} {x0:.4f} {y0:.4f} {x1:.4f} {y1:.4f}{iv}   ;# {inst} {face} face")
    # pdngen publishes a strap as a BPin too (-pins M7): trim the published shape with the strap, or the router and the
    # abstract keep the cut metal
    L += ["set pgf_pin 0", "foreach cut $pgf_cuts {",
          "  lassign $cut net ln X0 Y0 X1 Y1",
          "  set bt [$pgf_b findBTerm $net]",
          '  if {$bt eq "NULL" || $bt eq ""} continue',
          "  foreach bp [$bt getBPins] { foreach x [$bp getBoxes] {",
          "    if {[[$x getTechLayer] getName] ne $ln} continue",
          "    set a [$x xMin]; set b [$x yMin]; set c [$x xMax]; set d [$x yMax]",
          "    if {$c <= $X0 || $a >= $X1 || $d <= $Y0 || $b >= $Y1} continue",
          "    set lay [$x getTechLayer]",
          "    odb::dbBox_destroy $x; incr pgf_pin",
          '    if {$ln eq "M6"} {',
          "      if {$a < $X0} { odb::dbBox_create $bp $lay $a $b $X0 $d }",
          "      if {$c > $X1} { odb::dbBox_create $bp $lay $X1 $b $c $d }",
          "    } else {",
          "      if {$b < $Y0} { odb::dbBox_create $bp $lay $a $b $c $Y0 }",
          "      if {$d > $Y1} { odb::dbBox_create $bp $lay $a $Y1 $c $d }",
          "    }",
          "  } }",
          "}"]
    # one pass over the vias, the few windows as the first filter (cuts x vias took > 5 min on hd_lep0N_w: 145k vias)
    L += ["foreach net {VDD VSS} {",
          "  set n [$pgf_b findNet $net]",
          '  if {$n eq "NULL" || $n eq ""} continue',
          "  foreach sw [$n getSWires] {",
          "    foreach s [$sw getWires] {",
          "      if {![$s isVia]} continue",
          "      set a [$s xMin]; set b [$s yMin]; set c [$s xMax]; set d [$s yMax]; set hit 0",
          "      foreach w $pgf_wins { lassign $w X0 Y0 X1 Y1",
          "        if {$c > $X0 && $a < $X1 && $d > $Y0 && $b < $Y1} { set hit 1; break } }",
          "      if {!$hit} continue",
          "      set vl [pgf_layers $s]",
          "      foreach cut $pgf_cuts {",
          "        lassign $cut cn ln X0 Y0 X1 Y1",
          "        if {$cn ne $net || $c <= $X0 || $a >= $X1 || $d <= $Y0 || $b >= $Y1 || $ln ni $vl} continue",
          "        odb::dbSBox_destroy $s; incr pgf_via; break",
          "      }",
          "    }",
          "  }",
          "}",
          'puts "OT_PG_FACE_CUT windows=%d strap_cuts=[llength $pgf_cuts] vias_removed=$pgf_via pin_boxes_trimmed=$pgf_pin"' % len(cuts), "}"]
    return "\n".join(L) + "\n"


# ASAP7 liberty units (asap7sc7p5t_*.lib: time_unit "1ps", capacitive_load_unit (1,fF)): every SDC value below is in
# ps / fF.  Until 10-23 12:17 the SDCs wrote ns values (period 0.833 = a 0.833-PS clock; KV-P3b), which voided every
# earlier plan-kit / CP1 timing and repair number.
LIB_TIME_UNIT_PS = 1.0
LIB_CAP_UNIT_FF = 1.0
IO_LOAD_FF = 2.0
# Kit SDC clock uncertainty = the sign-off policy held in sdc_lint.py (OWNER 12.24b/c 2026-10-31: nominal setup 0, hold
# 25 unchanged; OT_MARGIN_POLICY=legacy restores setup 60 for A/B only).  Read at call time (unc_setup_ps() / unc_hold_ps()); the two
# module names below are import-time snapshots kept for older readers.
import sdc_lint as _SL  # noqa: E402


def unc_setup_ps():
    """kit SDC setup clock uncertainty (ps) of the sign-off margin policy (sdc_lint.policy_uncertainty)."""
    return _SL.policy_uncertainty()[0]


def unc_hold_ps():
    """kit SDC hold clock uncertainty (ps) of the sign-off margin policy (separate constant, sdc_lint.NOMINAL_UNC_HOLD_PS)."""
    return _SL.policy_uncertainty()[1]


UNC_SETUP_PS, UNC_HOLD_PS = _SL.policy_uncertainty()


def t_lib(ps):
    """a time in ps -> liberty / SDC time units."""
    return float(ps) / LIB_TIME_UNIT_PS


SLEW_MARGIN_PCT, CAP_MARGIN_PCT = 50, 20   # repair_design margins, % of the limit (R-FLOW default, see RFLOW)
# R-FLOW (RULES-FLOW-1 2026-11-13, coord lanes/RULEBOOK-1113.md): the default flow set of a gen_phys type kit, per
# kit class.  Measured on 40 routed kits (S81 / HEAD / QC, sign-off sta.log + 6_final.v): 85-99 % of the routed TT
# max-slew pins sit on a few dozen nets of fanout 17..154 (clock-landing ring select / enable nets, one BUFx2..BUFx6f
# driver), the rest on fanout-1 long wires; no clock pin.  repair_design repaired to exactly the 320 ps limit on the
# estimate (GRT worst slew slack 0.00..0.29) and the GRT repair sees FF libs only, so the routed TT slack was
# -0.10..-1.44.  The former per-type opt-ins (--slew-margin, --max-wire-um, OT_PLACE_MAX_FANOUT in the gen env) are the
# default for the kit classes with a same-netlist old/new proof build (RFLOW_DIES); explicit arguments still win.
#   slew_margin / cap_margin   repair_design margins (place 3_4 and post-GRT), % of the liberty limit
#   gpl_keep_overflow          timing-driven GPL keeps repair buffers only below this overflow: the first pass (overflow
#                              0.41-0.63) added +18..+51 % area on an unsettled placement and was re-done at 0.19
#   place_max_fanout           place repair_design fanout limit (ASAP7 liberty has none)
#   place_max_transition       CORE-LIB-LIMITS-1330 (FABLE-CLOSURE-1315 lever 1): design max_transition (ps) for the place
#                              repair_design; the hard-core view libs (write_timing_model ETMs) carry no max_transition, so a
#                              net whose loads are core pins had no limit (t60 core->core 66 bits, 5.0 ns slew, 0 buffers).
#                              320 = the ASAP7 stdcell default_max_transition, so stdcell pins see no change.
#   max_wire_um                post-GRT repair_design -max_wire_length (grt_maxwire.tcl); a smaller explicit value wins
#   hold_budget_pct            OT_HOLD_BUDGET report line: repair_timing cells / placed logic cells (OVER = R-CLOCK).
#                              Hold repair itself is unchanged: once, at the FF GRT step, target slack 0, HB4 pads.
#   pg_track_truth             FLOW-PGCAP-1 11-13 (EXPERT-REVIEW-4, DRT-0255 "maze route found no path" on HEAD hd_ctl_n /
#                              hd_host_e / hd_spn_end and S81 ot_s81sl_leaf__t6): FastRoute derates only the tracks a PG
#                              stripe overlaps, not the ones its min spacing kills, so a gcell row inside an M6 pair
#                              (column inside an M7 pair) had GRT capacity with 0..1 legal tracks (t6: 547 M6 + 178 M7
#                              guides on 0-legal rows).  pg_track_truth.tcl (grt_pre.tcl) blocks the spacing-illegal tracks
#                              at GRT only; grt_post.tcl removes the obstructions before 5_1_grt.odb (DRT/PG unchanged).
#   pg_cell_keepout            PG-AWARE-1 11-14 (FABLE-WAVE-REVIEW fix 6): placement blockages over every M5 x M6 PG
#                              crossing + detailed_placement at the start of GRT (pg_cell_keepout.tcl), removed before
#                              5_1_grt.odb; opt-in (gen env OT_PG_CELL_KEEPOUT=1) until the rollout proof.
# CTS is unchanged (BUFx24 root and sink buffers, clusters of <= ~42 sinks; 0 clock pins among the violators).
RFLOW = {"slew_margin": float(SLEW_MARGIN_PCT), "cap_margin": float(CAP_MARGIN_PCT), "gpl_keep_overflow": 0.25, "place_max_fanout": 32,
         "place_max_transition": 320.0,
         "max_wire_um": 120.0, "hold_budget_pct": 10.0, "pg_track_truth": 1, "pg_track_truth_wide": 1,
         "pg_cell_keepout": 0}
# Kit classes (die plans) that take the defaults, each with its proof kit (old vs new settings on one synthesized
# netlist, through route and sign-off; epyc7 rules-flow-1/ab).  A die plan not listed keeps its old kit until its own
# proof exists: HBM is parked and passes explicit margins.
RFLOW_DIES = {"s81": "slice_station__t21", "qwen_kvsys": "kv3_sys_SD_v1",
              "qwen_compute": "coll_ftc"}   # s81_head removed KIT-OPS-5 11-14 (COORD, FABLE-TYPES-HEAD: 50/20/120 caused hd_ctl_n DRT-0255); proof kit hd_turn_b


def rflow_on(die=None):
    """R-FLOW defaults apply to the die plans in RFLOW_DIES.  Gen environment OT_RFLOW=0 writes the old kit for every
    die (A/B, old-flow reproduction); OT_RFLOW=1 applies the set to any die plan (proof builds of a new class)."""
    v = os.environ.get("OT_RFLOW", "").strip()
    if v in ("0", "1"):
        return v == "1"
    return die in RFLOW_DIES


def gen_slew_margin(env=None):
    """GEN-SLEW-ENV (S81-SVC-HPWL-CLASS 12-16, COORD: its own knob, opt-in): gen env OT_GEN_SLEW_MARGIN (percent, 0 <= v < 100) is the
    repair_design SLEW_MARGIN of a kit with no explicit --slew-margin, so a private-spec --ab / item_env can pilot it without a type_args
    edit.  Unset / blank -> None (the R-FLOW default stands).  Measured on S81 svc_lo w__t1 (same GPL, arm D vs B): SLEW_MARGIN 0 cut the
    3_4 repair from 358,532 to 220,255 buffers (-38.6 %); CAP_MARGIN 0 on top changed 220,255 -> 219,864.  Not a default: the R-FLOW 50 %
    exists because repair to exactly the limit left routed TT max-slew violations, and the 0 % kits have not reached sign-off yet."""
    v = (os.environ if env is None else env).get("OT_GEN_SLEW_MARGIN", "").strip()
    if not v:
        return None
    try:
        f = float(v)
    except ValueError:
        raise SystemExit(f"OT_GEN_SLEW_MARGIN={v!r}: a number (percent) required")
    if not math.isfinite(f) or not 0 <= f < 100:
        raise SystemExit(f"OT_GEN_SLEW_MARGIN={v!r}: a percent in [0, 100) required")
    return f


def rflow_margins(margins, die=None, env=None):
    """(slew_pct, cap_pct) of a kit: the explicit --slew-margin / --cap-margin value, else gen env OT_GEN_SLEW_MARGIN (slew
    only, gen_slew_margin), else the R-FLOW default (None for a die plan outside RFLOW_DIES or with OT_RFLOW=0)."""
    s, c = (tuple(margins) + (None, None))[:2] if margins else (None, None)
    if s is None:
        s = gen_slew_margin(env)
    if rflow_on(die):
        s = RFLOW["slew_margin"] if s is None else s
        c = RFLOW["cap_margin"] if c is None else c
    return s, c


def rflow_max_wire_um(max_wire_um, die=None, env=None):
    """post-GRT repeater pitch of a kit: the explicit --max-wire-um, else gen env OT_GEN_MAX_WIRE_UM, else the R-FLOW default
    (None with OT_RFLOW=0).
    GEN-MAXWIRE-ENV (HEAD-TILE-R4 11-29, COORD pilot ruling): OT_GEN_MAX_WIRE_UM (a positive um value; empty / 0 / unset = no
    env pitch) lets a private A/B (kit_wave private-spec --ab) or item_env pilot one type's repeater pitch without a
    type_args edit.  Measured case: s81_head runs OT_RFLOW=0, so hd_tile ordinary signal nets had no max wire and routed with
    270 max-slew nets (worst 331 ps, every one > 100 um)."""
    if max_wire_um is None:
        v = (os.environ if env is None else env).get("OT_GEN_MAX_WIRE_UM", "").strip()
        if v:
            try:
                f = float(v)
            except ValueError:
                raise SystemExit(f"OT_GEN_MAX_WIRE_UM={v!r}: a number (um) required")
            if not math.isfinite(f) or f < 0:
                raise SystemExit(f"OT_GEN_MAX_WIRE_UM={v!r}: a finite value >= 0 required")
            if f > 0:
                return f
    if max_wire_um is None and rflow_on(die):
        return RFLOW["max_wire_um"]
    return max_wire_um


def rflow_cfg(gpl_plain=False, die=None):
    """config.mk lines of the R-FLOW defaults that have no generator argument."""
    if not rflow_on(die):
        return []
    return ["# R-FLOW (RULEBOOK-1113): timing-driven GPL keeps repair buffers only on a settled placement; hold budget report",
            *([] if gpl_plain else [f"export GPL_KEEP_OVERFLOW = {RFLOW['gpl_keep_overflow']:g}"]),
            f"export OT_HOLD_BUDGET_PCT = {RFLOW['hold_budget_pct']:g}",
            "# FLOW-PGCAP-1: GRT capacity = DRT-legal tracks at PG stripes (pg_track_truth.tcl, GRT only)",
            f"export OT_PG_TRACK_TRUTH = {RFLOW['pg_track_truth']:d}",
            "# M6-WIDE-SPACING 12-24: the blocked tracks keep the layer's WIDE-metal spacing from every PG stripe (read from the technology SPACINGTABLE by the stripe's own width and length), not the min spacing",
            f"export OT_PG_TRACK_TRUTH_WIDE_SPACING = {RFLOW['pg_track_truth_wide']:d}",
            "# PG-AWARE-1: no standard cell under an M5 x M6 PG crossing from GRT on (pg_cell_keepout.tcl, GRT only)",
            f"export OT_PG_CELL_KEEPOUT = {pg_cell_keepout_value():d}"]


def install_head_post_gpl_reseat(cfg, kd, die, type_name, raw):
    """Keep the East LEP post-GPL electrical repair on its final source geometry."""
    if os.environ.get("OT_HEAD_POST_GPL_RESEAT") != "1" or (die, type_name) != ("s81_head", "hd_lep0N"):
        return
    import gpl_td as _gpl_td_gate   # FLAG-SCOPE 11-27: the gate of THIS type (gpl_td.types scope)
    if _gpl_td_gate.cell_growth_gate(raw, type_name) != 2:
        raise ValueError(f"{type_name}: post_gpl_wire_reseat requires the existing hard cell growth gate")
    hook = "export POST_GLOBAL_PLACE_TCL = /work/forest_recluster.tcl"
    hooks = [line for line in cfg if re.match(r"(?:override\s+)?export\s+POST_GLOBAL_PLACE_TCL\b", line)]
    if hooks != [hook]:
        raise ValueError(f"{type_name}: post_gpl_wire_reseat requires the stock forest hook")
    cfg[cfg.index(hook)] = "export POST_GLOBAL_PLACE_TCL = /work/head_post_gpl_reseat.tcl"
    keep = re.compile(r"(?:override\s+)?export\s+GPL_KEEP_OVERFLOW\b")
    cfg[:] = [line for line in cfg if not keep.match(line)]
    cfg += ["# Keep timing-driven weights and run the ordinary electrical repair on the final global placement",
            "export GPL_KEEP_OVERFLOW = 0"]
    shutil.copyfile(Path(__file__).with_name("head_post_gpl_reseat.tcl"), Path(kd) / "head_post_gpl_reseat.tcl")


def explicit_pg_cfg(cfg):
    """Carry explicitly requested PG booleans even when R-FLOW/CONS defaults are off.

    Unset keys add no lines and retain the existing generation fast path/defaults.
    Do not duplicate values already emitted by the selected kit profile.
    """
    keys = ("OT_PG_TRACK_TRUTH", "OT_PG_TRACK_TRUTH_WIDE_SPACING", "OT_PG_TRACK_TRUTH_M3", "OT_PG_CELL_KEEPOUT")
    requested = {k: os.environ.get(k, "").strip() for k in keys
                 if os.environ.get(k, "").strip() in ("0", "1")}
    if not requested:
        return []
    import re
    emitted = {}
    for line in cfg:
        m = re.match(r"^export\s+(\w+)\s*=\s*(.*?)\s*$", line)
        if m:
            emitted[m[1]] = m[2]
    out = [f"export {k} = {v}" for k, v in requested.items() if emitted.get(k) != v]
    return (["# Explicit PG gen intent (independent of R-FLOW/CONS defaults)."] + out) if out else []


def tt_setup_repair_mode():
    """effective OT_TT_SETUP_REPAIR of this kit: cts | grt | both | off (the mapping of the step files in write_type_kit)"""
    return {"1": "cts", "cts": "cts", "grt": "grt", "both": "both"}.get(os.environ.get("OT_TT_SETUP_REPAIR", "0").strip(), "off")


GEN_KNOB_SKIP_PREFIX = ("OT_PG_", "OT_PGCAP", "OT_TT_SETUP_", "OT_POSTCTS_", "OT_KTP_", "OT_PS_")   # dedicated, validated emitters / checker plumbing
GEN_KNOB_SKIP = frozenset({"OT_DB", "OT_ODB", "OT_OUT", "OT_SDC", "OT_SPEF", "OT_NETS", "OT_LAYERS", "OT_LIBS", "OT_MODE", "OT_TAG",
                           "OT_RC_FILES", "OT_CORNER", "OT_GOLDEN_SDC", "OT_HOLD_MM", "OT_LEAF_AFFINITY"})   # per-invocation tool args, not kit knobs


def gen_knobs():
    """C12 (COORD 07:05): every optional tcl tuning knob (::env(OT_X) read in the kit tcl of this directory, not assigned by a tcl
    `set ::env(OT_X)`).  The kit runner's docker run forwards only a fixed -e list, so a gen-env value that was recorded but not
    exported to config.mk never reached the tcl (OT_TAP_GRT_PRE_ITERS=5 ran the tapbal GRT with -congestion_iterations 30).
    One rule: set in the gen env -> config.mk export (make exports it to the flow) + kit_effective_env.json.  Unset = byte-equal kit."""
    from itertools import chain
    import kit_istations as KI

    rd, st = set(), set()
    files = sorted(Path(__file__).parent.glob("*.tcl"))
    # SHARED-GATES 11-29 (P-KNOB-NOT-EXPORTED): the kit's flow hooks in physical/common_flow (clk_leaf_repeat, cg_pushdown, ot_rst_copies, ...) read ::env(OT_X) too
    # and were never scanned, so OT_CLK_LEAF_* / OT_RST_* / OT_CG_* ... set in the gen env were recorded and never exported.  Unset = byte-equal kit.
    files += sorted((Path(__file__).resolve().parents[2] / "physical" / "common_flow").glob("*.tcl"))
    # Explicit relay seats run from generated Tcl inside istations.tcl.  The whole kit_istations.py source is scanned too: its
    # other templates (TCL_HEAD RANK-BAND, RANK_TCL, ...) are emitted into istations.tcl as well, and OT_IST_RANK_BAND=1 on the
    # TOOL-STAGEBAL sle_su_l1 A/B (11-29) was recorded in kit_env_provenance but never exported, so the B arm placed bit-identical.
    for t in chain((f.read_text(errors="ignore") for f in files), (KI.RELAY_TCL, Path(KI.__file__).read_text(errors="ignore"))):
        rd |= set(re.findall(r"::env\((OT_\w+)\)", t))
        st |= set(re.findall(r"set\s+::env\((OT_\w+)\)", t))
    # a name this generator already decides itself (quoted or `export NAME` anywhere in gen_phys.py) keeps its own decision
    own = set(re.findall(r"""(?:export\s+|["'])(OT_\w+)""", Path(__file__).read_text()))
    return sorted(k for k in rd - st - own if k not in GEN_KNOB_SKIP and not k.startswith(GEN_KNOB_SKIP_PREFIX))


def gen_knob_values():
    """{knob: value} of gen_knobs() set (non-empty, no shell/make-special characters) in the gen env."""
    import re
    out = {}
    for k in gen_knobs():
        v = os.environ.get(k, "").strip()
        if v == "":
            continue
        if not re.fullmatch(r"[^\n#$\"'`\\]+", v):
            raise ValueError(f"{k}={v!r}: value has characters unsafe for config.mk")
        out[k] = v
    return out


def gen_knob_cfg(existing):
    """config.mk lines for the set gen_knobs not already exported by the kit (plan-derived exports win)."""
    import re
    have = {m[1] for ln in existing for m in [re.match(r"^export\s+(\w+)\s*=", ln)] if m}
    out = [f"export {k} = {v}" for k, v in gen_knob_values().items() if k not in have]
    return (["# gen-env tuning knobs (gen_knobs) carried into the flow container"] + out) if out else []


def kit_effective_env():
    """KIT-OPS-5 11-15 (COORD r228): the generation-time env a reviewer needs to audit a kit: OT_TT_SETUP_REPAIR (cts|grt|both|off) and
    every OT_PG_* / OT_PGCAP_* variable set in the gen env (they act at gen time, e.g. OT_PG_DIE_PHASE changes pdn.tcl, so they never
    appear in config.mk).  Sorted; only variables that are set are listed."""
    out = {"OT_TT_SETUP_REPAIR": tt_setup_repair_mode()}
    out.update(gen_knob_values())
    if os.environ.get("OT_KEY_RESOLVE", "").strip():           # KEY-RESOLVE opt-in: read by the lint stage from the kit
        out["OT_KEY_RESOLVE"] = os.environ["OT_KEY_RESOLVE"].strip()
    for k in sorted(os.environ):
        if (k == "OT_PGCAP" or k.startswith(("OT_PG_", "OT_PGCAP_"))) and os.environ[k].strip() != "":
            out[k] = os.environ[k].strip()
    return out


def tt_setup_repair_cfg():
    """KIT-OPS-5 11-15 (COORD r214): the effective TT setup repair mode in EVERY kit's config.mk, so a reviewer can tell which kits
    carry it (the gen env alone is not in the kit).  Exported as cts|grt|both|off; the step files stay gated by their .on flag."""
    out = ["# TT setup repair mode this kit was generated with (OT_TT_SETUP_REPAIR; off = no step)",
           f"export OT_TT_SETUP_REPAIR = {tt_setup_repair_mode()}"]
    if tt_setup_repair_mode() == "off":
        return out
    # FABLE-FIX-QC-HCFE 11-15 (r228 item 1): opt-in keys of the step, carried in config.mk because tt_setup_repair.tcl reads them there.
    # OT_TT_SETUP_CSCALE = signal C factor of the GRT-basis session (routed signal nets read 1.4-1.5 x the clock-fit layer table on
    # QC sle_hc2 / S81 bksel); OT_TT_SETUP_DESIGN=1 = TT repair_design before repair_timing; OT_TT_SETUP_MARGIN ps;
    # OT_TT_SETUP_CLAYERS = comma list of the scaled layers (default M2..M7 in the step).  Unset = byte-equal kit.
    checks = {"OT_TT_SETUP_CSCALE": lambda v: float(v) > 0, "OT_TT_SETUP_DESIGN": lambda v: v in ("0", "1"),
              "OT_TT_SETUP_MARGIN": lambda v: float(v) == float(v),
              "OT_TT_SETUP_CLAYERS": lambda v: all(x and x.replace("_", "").isalnum() for x in v.split(",")),
              # CTS-MULTISCENE (PILOT-TOOLPLACE F1, COORD 11-29): the CTS-stage step repairs TT setup + FF hold in ONE TC+BC session by default;
              # gen env OT_CTS_MULTISCENE=0 writes the off switch, OT_CTS_MULTISCENE_HOLD_MARGIN (ps) overrides the kit HOLD_SLACK_MARGIN there
              "OT_CTS_MULTISCENE": lambda v: v in ("0", "1"),
              "OT_CTS_MULTISCENE_HOLD_MARGIN": lambda v: float(v) == float(v)}
    for k, ok in checks.items():
        v = os.environ.get(k, "").strip()
        if v == "":
            continue
        try:
            good = ok(v)
        except ValueError:
            good = False
        if not good:
            raise ValueError(f"{k}={v!r}: not a valid value")
        out.append(f"export {k} = {v}")
    return out


def rc_signal_cfg(P_name, flow="type"):
    """r222/r228 (GENBUG-IMPL): config.mk lines that turn on the signal-net RC table (rc_signal_adjust.tcl) for this kit.  The scale is
    per die and flow (rc_signal_scales.json, validated populations only); gen env OT_RC_SIGNAL=0 turns it off, OT_RC_SIGNAL_SCALE overrides.
    A die with no entry gets nothing (kit table, byte-equal)."""
    import re
    if os.environ.get("OT_RC_SIGNAL", "").strip() == "0":
        return []
    tab = json.loads(Path(__file__).with_name("rc_signal_scales.json").read_text())
    sc = tab["core"] if flow == "core" else tab["type"].get(P_name)
    ov = os.environ.get("OT_RC_SIGNAL_SCALE", "").strip()
    if ov:
        if not re.fullmatch(r"\d+(\.\d+)?", ov):
            raise SystemExit(f"OT_RC_SIGNAL_SCALE={ov!r}: not a number")
        sc = float(ov)
    if sc is None:
        return []
    return ["# r222/r228: signal-net unit C x scale in the GRT estimate (postcts_gate.tcl, tt_setup_repair.tcl); rc_signal_scales.json",
            "export OT_RC_SIGNAL = 1", f"export OT_RC_SIGNAL_SCALE = {sc:g}",
            "export OT_TT_SETUP_DESIGN = 1"]   # r249: repair_design before repair_timing in the TT repair (main's OT_TT_SETUP_DESIGN)


def rc_wire_cal_cfg(P_name):
    """TOOL-RCCAL 11-29 (C-CTS-TT-OPTIMISTIC-VS-GRT): config.mk line of the calibrated placement-basis set_wire_rc overlay
    (rc_wire_cal.json, rc_wire_cal.py): on for a die whose entry is "default": true, or for any die with an entry when gen env
    OT_RC_WIRE_CAL=1; OT_RC_WIRE_CAL=0 = off.  Asked for (=1) without a die entry = refused (fail closed).  Off = byte-equal kit.
    DEFAULT ON for qwen_compute / s81 / s81_head / qwen_kvsys from rc_wire_cal.json v6 (COORD ruling 506f8ff 11-29 TOOL DEFAULTS:
    tests pass + rt gate GREEN -> default for every unclosed type; signed types untouched because the wave never rebuilds a
    counted design, kit_wave.counted_now)."""
    v = os.environ.get("OT_RC_WIRE_CAL", "").strip()
    if v == "0":
        return []
    if v not in ("", "1"):
        raise SystemExit(f"OT_RC_WIRE_CAL={v!r}: not 0 / 1")
    import rc_wire_cal
    e = rc_wire_cal.die_entry(rc_wire_cal.load_cal(rc_wire_cal.CAL_FILE), P_name)
    if e is None:
        if v == "1":
            raise SystemExit(f"OT_RC_WIRE_CAL=1 but rc_wire_cal.json has no entry for die {P_name}")
        return []
    if v != "1" and not e.get("default"):
        return []
    return [f"# TOOL-RCCAL: placement-basis set_wire_rc fitted to the GRT TT gate (rc_wire_cal.json die {P_name} v{e.get('version')}); "
            "tt_setup_repair.tcl sources it", "export OT_RC_WIRE_CAL_TCL = /work/rc_wire_cal.tcl"]


def rc_wire_cal_install(kd, P_name):
    """TOOL-RCCAL: write kd/rc_wire_cal.tcl (kit set_wire_rc x the die scales) when config.mk carries OT_RC_WIRE_CAL_TCL"""
    if "export OT_RC_WIRE_CAL_TCL = /work/rc_wire_cal.tcl" not in (Path(kd) / "config.mk").read_text().splitlines():
        return None
    import rc_wire_cal
    t = rc_wire_cal.emit_text(rc_wire_cal.load_cal(rc_wire_cal.CAL_FILE), P_name, Path(kd) / RC_CAL_KIT)
    if t is None:
        raise SystemExit(f"RC_WIRE_CAL: no calibration for die {P_name}")
    (Path(kd) / "rc_wire_cal.tcl").write_text(t)
    return t


def pg_drt0255_cfg():
    """DRT0255 (FABLE-PD-DRT-1350) opt-in config.mk lines, from the gen environment: OT_PG_TRACK_TRUTH_MODE=region (GRT per-gcell
    capacity cut on the PG pair rows / columns instead of per-track obstructions) and OT_PG_PAIR_ROW_KEEPOUT=1 (ring / station / face-flop
    sites skip the std rows under the M6 pair).  Nothing is written without the variable (kits stay byte-equal)."""
    out = []
    if os.environ.get("OT_PG_TRACK_TRUTH_MODE", "").strip() == "region":
        out += ["# DRT0255: GRT capacity cut per gcell over the PG pair rows/columns (pg_track_truth.tcl region mode)",
                "export OT_PG_TRACK_TRUTH_MODE = region"]
    if os.environ.get("OT_PG_PAIR_ROW_KEEPOUT", "").strip() == "1":
        out += ["# DRT0255: ring / ft-station / face-flop sites skip the std rows under the M6 PG pair (face_flops.tcl ff_put_near)",
                "export OT_PG_PAIR_ROW_KEEPOUT = 1"]
    return out


PG_ROW_GUIDES_LINES = ["# PG-ROW-GUIDES-1: move M6 guides off the PG pair rows before detail route (DRT-0255 class A, pg_row_guides.tcl)",
                       "export PRE_DETAIL_ROUTE_TCL = /work/pg_row_guides.tcl"]


def pg_row_guides_lines(cfg):
    """The PRE_DETAIL_ROUTE hook lines, unless the kit config already has a PRE_DETAIL_ROUTE_TCL (its own hook is kept)."""
    if any(re.match(r"(override\s+)?export\s+PRE_DETAIL_ROUTE_TCL\b", c) for c in cfg):
        return []
    return list(PG_ROW_GUIDES_LINES)


def pgcap_cfg():
    """DRT0255-PROOF-1115 C3b opt-in config.mk lines from the gen environment: OT_PGCAP=1 turns on pg_pair_cap.tcl in grt_pre.tcl
    (GRT per-gcell capacity cut over every M5/M7 stripe column and M6 stripe row); OT_PGCAP_LAYERS (M-layer names), OT_PGCAP_ADJ
    (0..1), OT_PGCAP_GCELL_UM / OT_PGCAP_EPS_DBU / OT_PGCAP_MARGIN_DBU (numbers) are passed through when set and valid.
    Nothing is written without OT_PGCAP=1 (kits stay byte-equal)."""
    import re
    if os.environ.get("OT_PGCAP", "").strip() != "1":
        return []
    out = ["# DRT0255 C3b: GRT per-gcell capacity cut on the PG pair rows/columns (pg_pair_cap.tcl, sourced last in grt_pre.tcl)",
           "export OT_PGCAP = 1"]
    pats = {"OT_PGCAP_LAYERS": r"M[1-9]( M[1-9])*", "OT_PGCAP_ADJ": r"(0(\.\d+)?|1(\.0+)?)",
            "OT_PGCAP_GCELL_UM": r"\d+(\.\d+)?", "OT_PGCAP_EPS_DBU": r"\d+", "OT_PGCAP_MARGIN_DBU": r"\d+", "OT_PGCAP_FINITE_EXTENT": r"[01]", "OT_PGCAP_M5_LEGAL_TRACKS": r"[01]"}
    for k, pat in pats.items():
        v = os.environ.get(k, "").strip()
        if v:
            if not re.fullmatch(pat, v):
                raise SystemExit(f"{k}={v!r}: not a valid value")
            out.append(f'export {k} = {v}' if " " not in v else f'export {k} = "{v}"')
    return out


PGCAP_HOOK = """# DRT0255-PROOF-1115 C3b (class A, internal M6 pair rows; gen env OT_PGCAP=1): per-gcell GRT capacity cut on every M5/M7 stripe
# column and M6 stripe row, snapped outward to whole gcells and clamped to the die (pg_pair_cap.tcl; OT_PGCAP_LAYERS / _ADJ /
# _GCELL_UM / _EPS_DBU / _MARGIN_DBU).  Appended LAST, after pg_track_truth, so every earlier hook sees the kit unchanged.
if {[info exists ::env(OT_PGCAP)] && $::env(OT_PGCAP) eq "1"} {
  source [file join [file dirname [file normalize [info script]]] pg_pair_cap.tcl]; ot_pgcap_add
}
"""


def pgcap_install(kd):
    """Stage dependencies from the final generated OT_PGCAP value (not the caller environment)."""
    values = re.findall(r"^\s*(?:override\s+)?export\s+OT_PGCAP\s*(?::=|=)\s*([01])\s*$",
                        (kd / "config.mk").read_text(), re.M)
    if not values or values[-1] != "1":
        return False
    shutil.copyfile(Path(__file__).with_name("pg_pair_cap.tcl"), kd / "pg_pair_cap.tcl")
    g = kd / "grt_pre.tcl"
    if "ot_pgcap_add" not in g.read_text():
        g.write_text(g.read_text() + PGCAP_HOOK)
    return True


def grt_clock_first_cfg():
    """FLOW-CLKGRT-1121 / FLOW-CLKGRT-R2 config.mk lines from the gen environment.  DEFAULT ON (COORD lever 4, 11-22): grt_clock_first.tcl
    (sourced last in grt_pre.tcl) routes the clock nets alone in the first full global_route of the GRT stage, then every other net around
    them with their gcell-edge usage reserved, so the congestion negotiation cannot detour clock leaf branches.  Measured: KV hroot a5
    (congested) overflow 424 -> 385, FF internal hold -170 -> -86 ps, TT setup -660 -> -624, clock t9 spread 244 -> 170 ps; HEAD hd_spn a5
    (open) overflow 0 / 0, TT +8.81 / +8.81, FF hold all -103.2 / -105.8, internal -9.06 / -8.90.  OT_GRT_CLOCK_FIRST=0 opts out (no line,
    no hook).  OT_GRT_CLOCK_FIRST_RES_AWARE=1 stays opt-in (both phases resistance-aware: hroot hold -60 ps, but hd_spn FF hold all -18 ps
    and 10x GRT runtime).  OT_GRT_CLOCK_FIRST_RESERVE=0 (A/B only) skips the reservation."""
    v0 = os.environ.get("OT_GRT_CLOCK_FIRST", "").strip()
    if v0 not in ("", "0", "1"):
        raise SystemExit(f"OT_GRT_CLOCK_FIRST={v0!r}: 0 or 1")
    if v0 == "0":
        return []
    out = ["# FLOW-CLKGRT-1121: clock-first global route (grt_clock_first.tcl, sourced last in grt_pre.tcl)", "export OT_GRT_CLOCK_FIRST = 1"]
    for k in ("OT_GRT_CLOCK_FIRST_RESERVE", "OT_GRT_CLOCK_FIRST_RES_AWARE"):
        v = os.environ.get(k, "").strip()
        if v:
            if v not in ("0", "1"):
                raise SystemExit(f"{k}={v!r}: 0 or 1")
            out.append(f"export {k} = {v}")
    return out


GRT_CLOCK_FIRST_HOOK = """# FLOW-CLKGRT-1121 (gen env OT_GRT_CLOCK_FIRST=1): clock-first global route; wraps global_route LAST, after every other hook.
if {[info exists ::env(OT_GRT_CLOCK_FIRST)] && $::env(OT_GRT_CLOCK_FIRST) eq "1"} {
  source [file join [file dirname [file normalize [info script]]] grt_clock_first.tcl]
}
"""


def grt_clock_first_install(kd):
    """Stage grt_clock_first.tcl + its grt_pre.tcl hook from the final generated OT_GRT_CLOCK_FIRST value (not the caller environment)."""
    values = re.findall(r"^\s*(?:override\s+)?export\s+OT_GRT_CLOCK_FIRST\s*(?::=|=)\s*([01])\s*$",
                        (kd / "config.mk").read_text(), re.M)
    if not values or values[-1] != "1":
        return False
    shutil.copyfile(Path(__file__).with_name("grt_clock_first.tcl"), kd / "grt_clock_first.tcl")
    g = kd / "grt_pre.tcl"
    if "grt_clock_first.tcl" not in g.read_text():
        g.write_text(g.read_text() + GRT_CLOCK_FIRST_HOOK)
    return True


LANE_PG_TRIM_HOOK = """
# S81 lane-face PG trim (s81_lane_pg_trim.tcl): die M5 PG stripe ends pulled back from the hcpost lane faces before global route
source [file join [file dirname [file normalize [info script]]] s81_lane_pg_trim.tcl]
"""


def lane_pg_trim_install(kd):
    """S81-LEAF-ERR 12-07: ot_dsrom_su_hcpost_lane_pr has M5 pins on its top face and the die PDN starts M5 VSS / VDD stripes 96 nm above
    that face, in the pin columns, so detail route stalls on signal-against-stripe-end markers (leaf t12 / t51 / t70).  Kits that place the
    lane macro get s81_lane_pg_trim.tcl and a grt_pre.tcl hook line."""
    if "hcpost_lane" not in (kd / "config.mk").read_text() and not list(kd.glob("macros/*hcpost_lane*")):
        return False
    shutil.copyfile(Path(__file__).with_name("s81_lane_pg_trim.tcl"), kd / "s81_lane_pg_trim.tcl")
    g = kd / "grt_pre.tcl"
    if "s81_lane_pg_trim.tcl" not in g.read_text():
        g.write_text(g.read_text() + LANE_PG_TRIM_HOOK)
    return True


def pg_cell_keepout_value():
    """OT_PG_CELL_KEEPOUT of an R-FLOW kit: gen environment OT_PG_CELL_KEEPOUT (0/1, the rollout switch), else RFLOW."""
    v = os.environ.get("OT_PG_CELL_KEEPOUT", "").strip()
    return int(v) if v in ("0", "1") else int(RFLOW["pg_cell_keepout"])
FT_HOP_IN_SHARE = 0.08   # R3 hop share: an ft hop = last station -> out pin (this side) + the neighbour's face flop.
# COORD 10-23 15:39 FT PORT BUDGET ruling: the neighbour's receiving flop is a FIRM face flop (R2), so the out port
# keeps only that face share (0.08 T: pin -> s0 D + setup); the last L/k segment belongs to this side (0.92 T in).
# min input delay (hold) of every partition input vs vclk (= budgeted insertion).  CP1 r8 (10-23 21:22): with 0 ps
# (neighbour launch at ins - tol, credited back by clk-to-q + abutted wire) the kits padded nothing and the seam hold
# failed -50 TT / -48 FF.  Seam-hold padding (CP1 r9): the neighbour's face flop may launch at the fast end of the
# insertion window with NO clk-to-q / wire credit -> min input delay = -clock.insertion_tol_ps, so the receiving kit
# pads every seam input for the whole window.


def ft_hop_in_share(P):
    """the plan's ft seam receiver share (clock.ft_hop_in_share, COORD RULING 10-24 12:37), else FT_HOP_IN_SHARE."""
    return float(P.clock.get("ft_hop_in_share", FT_HOP_IN_SHARE))


def plain_seam_split(P, only=None):
    """Plain-lane input budget event (COORD 11-03 10:49 plain-seam input-face class part 2, DIE-S81-51/PLAN): opt-in
    plan clock.plain_seam_split {rx_in_max_ps, rx_in_raw_max_ps}; absent = {} (kit SDC byte-identical).

    A plain lane is a die port whose receiver bus is an ft slot input that is not a landing-ring input
    (landing_contract.ring_input_ports): station 0 is the in-face register, timed on vclk.  Its receiver input max
    before the tap-window shift becomes min((1 - sh) T, rx_in_raw_max_ps, rx_in_max_ps + window shift), so the written
    external in-budget is <= rx_in_max_ps and the in-face path keeps the freed setup for its hold pads (the window shift
    cancels against the early capture tap, so the raw cap is what the face path gains).  The cut is taken from the
    sender only where the sender bus is an ft slot output (registered: its last station) and every die port of that
    sender type bus is a plain lane: output max = T - the smallest receiver input max of those ports.  Any other sender
    keeps its budget.  A seam is safe when T - O <= I, O + I >= T (the sender's latest arrival is not later than the receiver
    assumes): an ordinary-bus sender into a cut receiver does NOT get there with this key alone, clock.seam_sum (seam_sum.py) does.  -> {"in": {type: {port: ps}}, "out": {type: {port: ps}}}.
    only=TYPE (FLOW-SPEED 12-01): the caller reads that type's rows alone ("in"[TYPE], "out"[TYPE]), which depend only on the die
    ports it receives or sends, so only those ports' receiver types have their tap grids solved (one type's kit generation solved
    every receiver type of the die, about 6 of its 8 minutes on S81)."""
    shift = {}
    cfg = P.clock.get("plain_seam_split")
    if not cfg:
        return {"in": {}, "out": {}}
    got = getattr(P, "_plain_seam_split", None)
    if got is not None:
        return got
    if only is not None:
        got = P.__dict__.get("_plain_seam_split_of", {}).get(only)
        if got is not None:
            return got
    import landing_contract as LC
    T, sh = float(P.die["period_ps"]), ft_hop_in_share(P)
    full = (1 - sh) * T
    cap_w, cap_r = float(cfg["rx_in_max_ps"]), float(cfg.get("rx_in_raw_max_ps", full))
    slots = {tn: {s["name"] for s in t.get("ft_slots", [])} for tn, t in P.types.items()}
    ring = {}
    rin, src = {}, {}
    for pr in P.ports.values():
        s, d = pr["src"], pr["dst"]
        if DIE_PART in (s["part"], d["part"]):
            continue
        rt, st = P.parts[d["part"]]["type"], P.parts[s["part"]]["type"]
        if only is not None and only != rt and only != st:
            continue
        db, sb = d["bus"], s["bus"]
        if rt not in ring:
            ring[rt] = {x.split("[")[0] for _c, sel in LC.ring_input_ports(P, rt) for x in sel}
        plain = db.endswith("_i") and db[:-2] in slots[rt] and db not in ring[rt]
        if plain:
            if rt not in shift:                      # S81-FORMG2 12-01: a per-type value; per bus it re-ran the tap grid
                shift[rt] = tap_window_io_shift(P, rt)[0]
            v = round(min(full, cap_r, cap_w - shift[rt]), 4)
            if v < full - 1e-6:
                rin.setdefault(rt, {})[db] = v
        if sb.endswith("_o") and sb[:-2] in slots[st]:
            src.setdefault((st, sb), []).append((rt, db, plain))
    rout = {}
    for (st, sb), rx in sorted(src.items()):
        if all(p for _r, _b, p in rx):
            v = round(T - min(rin.get(r, {}).get(b, full) for r, b, _p in rx), 4)
            if v > sh * T + 1e-6:
                rout.setdefault(st, {})[sb] = v
    res = {"in": rin, "out": rout}
    if only is None:
        P._plain_seam_split = res
    else:                                            # rows of other types are partial here: never served as the die table
        res = {k: ({only: v[only]} if only in v else {}) for k, v in res.items()}
        P.__dict__.setdefault("_plain_seam_split_of", {})[only] = res
    return res


def _ft_in_max_ps(P, fixed_ps, port=None, tn=None):
    """ft seam input max delay (lib units, before the tap-window shift): the fixed share budget, capped by the CBC
    registered-sender hop budget (cbc_rules.ft_in_budget_ps: clk->q + hop-cap wire, 245 ps at 300 um; COORD 11-20
    QC-HOLD-0030-INDELAY; per receiver port from plan budgets.ft_in_budget_ps, QC-PLAN-R8).  Receiver-side
    relaxation only: the sender keeps its output budget."""
    import cbc_rules
    b = cbc_rules.ft_in_budget_ps(P.die.get("name") if isinstance(P.die, dict) else None, port=port, tn=tn,
                                  budgets=getattr(P, "budgets", None))
    return fixed_ps if b is None else min(fixed_ps, t_lib(b))


def _ft_in_port_ps(P, tn, slots, fixed_ps):
    """{"<slot>_i": max delay} for the ft inputs whose plan budgets.ft_in_budget_ps value differs from the die-wide
    budget (empty without the key, so the kit SDC stays byte-identical)"""
    if not (getattr(P, "budgets", None) or {}).get("ft_in_budget_ps"):
        return {}
    base = _ft_in_max_ps(P, fixed_ps)
    out = {}
    for n in slots:
        v = _ft_in_max_ps(P, fixed_ps, port=f"{n}_i", tn=tn)
        if v != base:
            out[f"{n}_i"] = v
    return out


def _ft_delay_lines(kind, ports, base, spl, fmt):
    """ft slot IO delay lines: the base value on the ports the plain-lane split leaves alone, one line per split value."""
    grp = {}
    for p in ports:
        grp.setdefault(spl.get(p), []).append(p)
    out = ""
    for v in [None] + sorted(k for k in grp if k is not None):
        if v in grp:
            out += (f"set_{kind}_delay -max {fmt(base if v is None else v)} -clock vclk "
                    f"[get_ports {{{' '.join(p + '[*]' for p in grp[v])}}}]\n")
    return out


# CLOCK-RESET IO-HOLD 10-25 (opt-in plan clock.seam_hold {sender_ps, seam_ps}; absent = the legacy contract above).
# Seam hold composes from the two kit checks: the sender's output hold (set_output_delay -min -sender_ps, its half
# uncertainty 12.5) guarantees port data >= vclk + 12.5 + sender_ps in its own propagated frame; the receiver's input
# hold (set_input_delay -min sender_ps - seam_ps, its half 12.5) guarantees port -> D >= capture - vclk + t_hold +
# 12.5 + seam_ps - sender_ps.  Summed in the die frame: seam hold slack >= seam_ps - (e_rx - e_tx), e = each kit's
# die-tap delivery error vs its sign-off (RCX-rebound) pin-register mean, i.e. the die related tap skew.  So seam_ps
# only has to cover the die tap skew bound (20 ps, decision 5 balance target) + routed-RCX error (5 ps); the 25 ps
# die hold uncertainty is already the two 12.5 halves.  The legacy contract (sender 0, receiver -tol 40) credits no
# clk->q: a pin-registered output has cq + port buffer 55.5-58 ps at FF (payload536 4_cts), so sender_ps 25 costs no
# sender padding while the receiver pads 40 ps less per seam bit (results/clock_iohold_0810).
SEAM_HOLD_MIN_PS = 25.0


def seam_ps_for(sh, tn):
    """clock.seam_hold.per_type_ps {type: seam_ps}: exact type name, else the VARIANT-stripped name (AUTO-EXPORT / re-sign suffixes), else the die seam_ps"""
    import re
    pt = sh.get("per_type_ps") or {}
    if tn is not None:
        for k in (str(tn), re.sub(r"__(a\d+_\d{4}|legalrows_\d+)$", "", str(tn))):
            if k in pt:
                return float(pt[k])
    return float(sh["seam_ps"])


def seam_hold(P, tn=None):
    """{in_min_ps, out_min_ps, seam_ps, basis}: the kit min input / output delays vs vclk (ps) of the seam hold contract.  tn: the RECEIVING type; its
    seam_ps may be overridden by clock.seam_hold.per_type_ps (FABLE-PD-STRUCT-1840: QC hc1 160 ps while the die seam is 110)."""
    sh = P.clock.get("seam_hold")
    if not sh:
        tol = float(P.clock["insertion_tol_ps"])
        return dict(in_min_ps=-tol, out_min_ps=HOLD_OUT_MIN_PS, seam_ps=tol - HOLD_OUT_MIN_PS,
                    basis="legacy: receiver pads the whole insertion window (-insertion_tol), sender 0")
    snd, seam = float(sh["sender_ps"]), seam_ps_for(sh, tn)
    if snd < 0 or seam < SEAM_HOLD_MIN_PS:
        raise ValueError(f"clock.seam_hold: sender_ps {snd:g} must be >= 0 and seam_ps {seam:g} >= "
                         f"{SEAM_HOLD_MIN_PS:g} (die tap skew bound + RCX error)")
    return dict(in_min_ps=snd - seam, out_min_ps=-snd, seam_ps=seam,
                basis=f"clock.seam_hold: sender {snd:g} ps after vclk, seam {seam:g} ps")


# INFRA-FIRST-R4 / COORD RULING 2026-10-26 11:24 (kit hold window; METHODOLOGY 12.4a "hold made safe by STRUCTURE",
# 12.8 d1 timing-contract class): opt-in plan clock.tap_window {window_ps}.  The die delivers the grid taps of one
# partition with a tap-to-tap arrival difference (related-pair damage after CPPR at the last tree node) of up to
# window_ps; the kit SDC with every tap on ONE ideal clock guaranteed nothing for it (W_intra = 0).  The window is a
# source latency range on every grid tap port, fixed in the plan BEFORE build and identical for every type:
#     set_clock_latency -source -early -clock clk -W [get_ports {taps}]   ;   ... -late ... 0 ...
# A path launched on one tap and captured on ANOTHER is then timed with the full W (hold: launch early / capture late;
# setup: launch late / capture early), so the kit's own hold repair covers any die tap pair within W.  Same-tap pairs
# keep their credit: OpenSTA CRPR removes the source-latency range at the common tap port once clocks are propagated
# (probe 2026-10-26, OpenSTA asap7lock: cross-tap hold -80 / same-tap 0 at W 80).  late = 0 keeps every max arrival
# (pin-register insertion gates, tap balance, sign-off clock check: arrival_max) unchanged.  The IO contract is kept
# exactly (one declared seam number, clock.seam_hold.seam_ps): the early tap would tighten the input setup and the
# output hold checks by W, so input max delays are W smaller and output min delays W larger in the SDC
# (tap_window_io_shift); the CONTRACT values (seam_hold, sender guarantees) are unchanged.  Pre-CTS (ideal clocks, no
# CRPR) the window would hit same-tap pairs too, so prects_estimate.tcl zeroes it and pre_cts.tcl restores it before
# the tree is built.  Requires clock.seam_hold (the seam half of the same ruling).
# DIE-S81-10 (COORD 2026-10-28 06:47, METHODOLOGY 12.3 v5.0 lifted the 12.8d early-tap ban): types with CP2 early core
# taps take the same window.  Each core tap port keeps its own early latency e (TT in the golden SDC, FF in
# core_taps_ff.sdc) as its late value and gets early -(e + W) (core_tap_window_tcl), so a core <-> grid-tap or
# core <-> other-core path sees the full W while CRPR still credits same-tap pairs at the common core tap port.
# TAPWIN-1109 (COORD ruling tapwin-1109, DIE-S81-85; OWNER 10-23 related-pair skew + CPPR, 11-03 insertion band at
# die STA): the die window_ps is the declared die tap-to-tap ARRIVAL BAND (absolute insertion range over the die), not
# the related-pair skew of one pair.  Charging it in full on every cross-tap reg2reg path (OpenSTA has no CRPR between
# two different source ports, so -early -W / -late 0 on each tap port costs a cross-tap pair the whole W) failed S81
# iqf__t1 on cross-tap paths only (1390 setup / 2319 hold violators, 10 / ~100 with W credited).  The shared part of
# the band is common to every tap of the type and is credited by CPPR in a related-pair view, so the kit SDC charges
# only the inter-tap related-pair budget X: tap_window_ps = min(window_ps, X) for every type without a MEASURED
# window.  X = clock.tap_window.related_pair_ps, a plan value only.  TAPWIN-FIX-1109 (COORD): there is NO default X.
# The former 40 ps default was not validated (S81 G50 proof, gate chain: iqf__t1 worst 80, unmeasured types median 78,
# 18 of 159 above 180): a type with no measurement and no plan related_pair_ps is charged window_ps, as before TAPWIN.
# Measured windows are kept as they are: clock.tap_window.per_type_ps (ceil10 of the type's
# measured related-pair damage) and per_port_ps (per-port measured damage) ARE the die clock's related-pair
# prediction, not the band.  The band itself and every pair above X are checked at die STA (die_sta_related
# W_intra reads this same function per region; damage > X fails there).  OpenSTA construct (probe tapwin_sta 11-09,
# asap7lock): a clock-level -source -early/-late on [get_clocks clk] and a generated clock per tap with -source the
# master port are NOT credited across ports (cross-tap still pays the full 180), so the per-port form with the
# budget X is the one construct that gives cross-tap X and same-tap 0 (CRPR at the common port).
def tap_window_band_ps(P, tn=None):
    """the plan's DECLARED window (ps): window_ps, or the type's per_type_ps entry; 0.0 without clock.tap_window.  This
    is the die arrival band / measured type window before the related-pair budget (tap_window_ps applies X)."""
    tw = P.clock.get("tap_window")
    h = htree_cfg(P, tn) if tn is not None else None
    if h:
        # CLK-ARMD-ADOPT: the trunk replaces the per-port window by one MEASURED tap spread (padded effective arrival spread,
        # 21.7 ps on col_h9_r1 pv0bab1162); the IO delays and the hold gate price exactly this window, the early lines on the
        # tap ports only live until the trunk replaces the ports (clock_htree.tcl rewrites the SDC)
        tw = dict(window_ps=h["window_ps"])
    if not tw:
        return 0.0
    w = float(tw["window_ps"])
    if tn is not None and tn in (tw.get("per_type_ps") or {}):
        w = float(tw["per_type_ps"][tn])
    per = float(P.die["period_ps"]) if hasattr(P, "die") else float("inf")
    if not 0 <= w <= per / 4:
        raise ValueError(f"clock.tap_window.window_ps {w:g} outside [0, T/4]")
    if not P.clock.get("seam_hold"):
        raise ValueError("clock.tap_window needs clock.seam_hold (COORD 11:24: one declared window for intra AND seam)")
    return w


def tap_related_pair_ps(P):
    """the inter-tap related-pair budget X (ps) the kit SDC charges a cross-tap pair of an unmeasured type: plan
    clock.tap_window.related_pair_ps, None when the plan gives none (TAPWIN-FIX-1109: no default; window_ps is charged)."""
    x = (P.clock.get("tap_window") or {}).get("related_pair_ps")
    if x is None:
        return None
    x = float(x)
    if not 0 <= x:
        raise ValueError(f"clock.tap_window.related_pair_ps {x:g} < 0")
    return x


def tap_window_measured(P, tn):
    """True when type tn carries a MEASURED window (per_type_ps entry or per_port_ps table): kept as declared."""
    tw = P.clock.get("tap_window") or {}
    return tn is not None and (tn in (tw.get("per_type_ps") or {}) or bool((tw.get("per_port_ps") or {}).get(tn)))


# R-CLOCK-7 (FABLE-REVIEW-CLK 1b, COORD 11-14): kit tap arrival OFFSETS.  A type with a plan clock.tap_offset.per_port_ps row times
# each of its tap ports at its measured arrival offset o_p on the die clock of record with a tolerance u instead of an absolute
# window: set_clock_latency -source -early (o_p - u) / -late (o_p + u), per corner (TT: constraint.sdc, FF: core_taps_ff.sdc).  The
# IO shift keeps the window form with W = the span max(o + u) - min(o - u) (tap_window_ps), so the seam contract is exact for the
# median glue tap.  A port missing from the row takes early -W / late 0 (today's window, W = the span); a type without a row is
# unchanged.  o_p = routed arrival minus the median glue tap of the partition, mean over instances (die_sta_related --kit-offset-out).
def tap_offset_table(P, tn):
    """{port: {"TT": o, "FF": o, "tol": u}} of type tn (plan clock.tap_offset.per_port_ps[tn]); {} = none (window form)."""
    if tn is None or htree_cfg(P, tn):         # CLK-ARMD-ADOPT: a trunk type has one flat measured window, no per-port offsets
        return {}
    tab = ((P.clock.get("tap_offset") or {}).get("per_port_ps") or {}).get(tn) or {}
    per = float(P.die["period_ps"]) if hasattr(P, "die") else float("inf")
    out = {}
    for n, (row, res) in _tap_offset_rows(P, tn, tab).items():
        if row["tol"] < 0 or abs(res["TT"]) > per / 2 or abs(res["FF"]) > per / 2:
            raise ValueError(f"clock.tap_offset.per_port_ps[{tn}][{n}] {row} (residual {res}) outside tol >= 0, |o| <= T/2")
        out[n] = row
    if out and not P.clock.get("seam_hold"):
        raise ValueError("clock.tap_offset needs clock.seam_hold (same seam contract as clock.tap_window)")
    return out


def _tap_offset_rows(P, tn, tab):
    """{port: (raw row, residual {TT, FF})} of the plan rows `tab` of type tn.
    R-CLOCK-7 (FABLE-REVIEW-CLK 12:46): a CORE tap's raw offset carries its declared early delivery (insertion - common latency), so a core with
    insertion above ~666 ps is beyond T/2 by design.  The T/2 bound applies to the RESIDUAL (offset + insertion - common) of a core tap and to the
    raw offset of a glue port (residual = raw)."""
    core = {}
    if tab:
        for cn, _cx, _cy, ctp in S.core_taps(P, tn):
            core[cn] = ctp
    ty = getattr(P, "types", {}).get(tn)
    out = {}
    for n, v in tab.items():
        row = {k: float(v[k]) for k in ("TT", "FF", "tol")}
        res = {}
        for c in ("TT", "FF"):
            res[c] = row[c] + ((S.core_tap_insertion_ps(core[n], c) - S.common_latency_ps(P, c, ty) + S.core_tap_lead_ps(ty, c)) if n in core else 0.0)
        out[n] = (row, res)
    return out


def tap_offset_span_ps(P, tn):
    """W of an offsets type: max(r + u) - min(r - u) over its ports and corners (ceil 0.1 ps); 0.0 without a row.
    r = the RESIDUAL offset (QC-CBX-CLOCK 11-24): a glue port's raw o, a core tap's o + its declared early delivery.  The raw o of a
    core tap carries that early delivery (cbx_q10__cl89936551 clk_c1 o -449.95, early 524.38 -> r +74.4), so a span over raw rows
    charged every port without a row the core's earliness (W 510.2 instead of 122.3: setup -520 / hold -534 on every cross-tap pair).
    Never wider than the raw-row span (COORD easiest-for-closure): where residuals spread MORE than raw rows (core taps the spine
    does not deliver early, e.g. KV hg, cbn_q00) the kit keeps today's W byte-identical; that arrival spread is a die STA item."""
    tab = tap_offset_table(P, tn)
    if not tab:
        return 0.0

    def _span(rows):
        span = 0.0
        for c in ("TT", "FF"):
            span = max(span, max(r[c] + u for r, u in rows) - min(r[c] - u for r, u in rows))
        return span
    pairs = _tap_offset_rows(P, tn, tab).values()
    span = min(_span([(row, row["tol"]) for row, _res in pairs]), _span([(res, row["tol"]) for row, res in pairs]))
    return math.ceil(span * 10 - 1e-9) / 10.0


def tap_offset_lines(P, tn, ports, corner, clock="clk"):
    """the -early / -late lines of `ports` at corner (TT/FF): a row port gets (o - u, o + u), a port without a row the window
    (-W, 0); ports of equal values share one line pair."""
    tab, w = tap_offset_table(P, tn), tap_offset_span_ps(P, tn)
    grp = {}
    for n in ports:
        r = tab.get(n)
        key = (r[corner] - r["tol"], r[corner] + r["tol"]) if r else (-w, 0.0)
        grp.setdefault(key, []).append(n)
    out = ""
    for (e, l), ps in grp.items():
        sel = f"[get_ports {{{' '.join(ps)}}}]"
        out += (f"set_clock_latency -source -early -clock {clock} {t_lib(e) + 0.0:.4f} {sel}\n"
                f"set_clock_latency -source -late -clock {clock} {t_lib(l) + 0.0:.4f} {sel}\n")
    return out


def tap_window_ps(P, tn=None):
    """the per-tap latency window W (ps) the kit SDC charges, 0.0 when absent (legacy kits unchanged).
    DIE-S81-41 (COORD 2026-10-31 05:0x, FLOW-15 04:54): clock.tap_window.per_type_ps {type: W_t} overrides the die
    value for type tn (12.24c block arrival contract per block, W_t from the die's measured related-pair damage of
    that type's regions); types not listed keep window_ps.  die_sta_related checks each region against its type's W.
    TAPWIN-1109: an unmeasured type (and the die value, tn None) charges min(window_ps, plan related_pair_ps X); with no
    plan X (TAPWIN-FIX-1109) it charges window_ps.  The full band is tap_window_band_ps."""
    if htree_cfg(P, tn):
        return tap_window_band_ps(P, tn)          # CLK-ARMD-ADOPT: the measured trunk tap spread, no offsets / per-port form
    if tap_offset_table(P, tn):
        return tap_offset_span_ps(P, tn)          # R-CLOCK-7: the offsets form; W = its span (IO shift, hold gate screen)
    w = tap_window_band_ps(P, tn)
    x = tap_related_pair_ps(P)
    if not w or tap_window_measured(P, tn) or x is None:
        return w
    return min(w, x)


# KW-FIX-4-SDC (COORD RULING 2026-11-03 10:49, plain-seam input-face class): MEASURED per-port window, opt-in plan
# clock.tap_window.per_port_ps {type: {kit clock port: D_p}} (die_sta_related --kit-window-out writes it from the die
# clock proof).  A flat -W on every port charges every cross-port pair the type's worst pair (t30: 133 ps cross-tap on
# the bay hops).  Per port, with late 0 kept on every port, a cross-port pair i -> j is timed with
#     setup: launch late 0, capture early -D_j      hold: launch early -D_i, capture late 0
# so the kit covers the die exactly when D_p >= max over the type's regions and every other tap q of the measured
#     damage(p early) = late(q) - early(p) - CPPR credit(p, q) (+ core-tap earliness offset, as the die kit contract)
# D_p is that maximum (ceil 1 ps, no margin: OWNER 11-02 no hold margin; nominal setup 12.24c).  CPPR: the credit is
# the die proof's range at the pair's last common tree node, so same-root taps (same region root / cppr_node) get the
# root's credit and cross-root taps only the die-root credit; same-PORT pairs keep OpenSTA's CRPR at the common port.
# (OpenSTA cannot credit a common path between two different source ports, so the credit is folded into D_p.)
# Fallback: a type without a per_port_ps entry keeps the flat window_ps / per_type_ps value W_t (byte-identical SDC);
# a listed type's port missing from its table takes W_t on that port (named in an SDC comment).
# IO stays a contract check against vclk; one uniform shift cannot follow per-port windows, so: input max delays are
# shifted by the LARGEST port window (input setup never tighter than before; at most max - D_p optimistic at port p,
# priced in the SDC comment; seams are judged on measured arrivals at die level) and output min delays by the
# SMALLEST (output/sender hold never looser than the contract).  Without a table both shifts are W_t, as before.
def tap_window_port_table(P, tn):
    """{port: D_p}: the type's measured per-port windows (plan clock.tap_window.per_port_ps[tn]); {} = none (flat W)."""
    if tap_offset_table(P, tn) or htree_cfg(P, tn):
        return {}                                  # R-CLOCK-7: the offsets form replaces the per-port window table (CLK-ARMD: flat)
    tw = P.clock.get("tap_window") or {}
    tab = (tw.get("per_port_ps") or {}).get(tn) or {}
    if not tab:
        return {}
    per = float(P.die["period_ps"]) if hasattr(P, "die") else float("inf")
    out = {}
    for n, v in tab.items():
        v = float(v)
        if not 0 <= v <= per / 4:
            raise ValueError(f"clock.tap_window.per_port_ps[{tn}][{n}] {v:g} outside [0, T/4]")
        out[n] = v
    return out


def window_port_names(P, tn):
    """every port that carries a window line: grid / edge window ports, then the early core taps (ordered, unique)."""
    out = [n for _ck, ports in tap_window_ports(P, tn) for n in ports]
    for n, *_r in core_tap_rows(P, tn):
        if n not in out:
            out.append(n)
    return out


def port_window_ps(P, tn, port):
    """the window of one kit clock port: its measured D_p, else the type's flat W_t (fallback)."""
    tab = tap_window_port_table(P, tn)
    return tab[port] if port in tab else tap_window_ps(P, tn)


def tap_window_fallback_ports(P, tn):
    """window ports of a type WITH a per-port table that the table does not list (they take W_t); [] without a table."""
    tab = tap_window_port_table(P, tn)
    return [n for n in window_port_names(P, tn) if n not in tab] if tab else []


def tap_window_max_ps(P, tn=None):
    """the largest per-port window of the type (= W_t without a table): hold-gate screen + input max shift."""
    w = tap_window_ps(P, tn)
    if not w or tn is None or not tap_window_port_table(P, tn):
        return w
    return max(port_window_ps(P, tn, n) for n in window_port_names(P, tn))


def tap_window_min_ps(P, tn=None):
    """the smallest per-port window of the type (= W_t without a table): output min shift."""
    w = tap_window_ps(P, tn)
    if not w or tn is None or not tap_window_port_table(P, tn):
        return w
    return min(port_window_ps(P, tn, n) for n in window_port_names(P, tn))


def tap_window_note(P, tn):
    """SDC / kit-log comment of the window form of type tn ('' without a window)."""
    w = tap_window_ps(P, tn)
    if not w:
        return ""
    if not tap_window_port_table(P, tn):
        if not tap_window_measured(P, tn) and tap_window_band_ps(P, tn) > w:
            return (f"# tap window: related-pair budget {w:g} ps on every window port (TAPWIN-1109: die band "
                    f"{tap_window_band_ps(P, tn):g} ps is common to every tap and checked at die STA; {tn} has no "
                    "measured clock.tap_window.per_type_ps / per_port_ps)\n")
        return (f"# tap window: flat {w:g} ps on every window port (no measured clock.tap_window.per_port_ps for "
                f"{tn}: FALLBACK to the plan window_ps / per_type_ps)\n")
    fb = tap_window_fallback_ports(P, tn)
    hi, lo = tap_window_max_ps(P, tn), tap_window_min_ps(P, tn)
    return (f"# tap window: MEASURED per port (plan clock.tap_window.per_port_ps, die proof damage with CPPR credit), "
            f"{lo:g}..{hi:g} ps; IO shift input -{hi:g} / output +{lo:g} (input setup credit <= {hi - lo:g} ps at the "
            f"smallest-window port)" + (f"; FALLBACK W {w:g} ps on unmeasured ports {' '.join(fb)}" if fb else "") + "\n")


_TW_NOTED = set()


def note_tap_window_fallback(P, tn):
    """kit-log note (stderr, once per die / type) when a windowed type has no measured per-port table: its SDC keeps
    the flat W_t (byte-identical to before KW-FIX-4-SDC)."""
    if not tap_window_ps(P, tn) or tap_window_port_table(P, tn):
        return
    has = bool((P.clock.get("tap_window") or {}).get("per_port_ps"))
    key = (id(P), tn if has else None)
    if key in _TW_NOTED:
        return
    _TW_NOTED.add(key)
    sys.stderr.write(f"TAP_WINDOW FALLBACK {getattr(P, 'name', '?')} "
                     + (f"type {tn}: no clock.tap_window.per_port_ps entry -> flat {tap_window_ps(P, tn):g} ps\n" if has
                        else "die: no measured clock.tap_window.per_port_ps -> flat window_ps / per_type_ps on every "
                        "windowed type\n"))


def tap_window_tcl(P, tn, value_ps=None, core=True):
    """the window's two set_clock_latency lines on the grid tap ports of type tn ('' without a window), then (core)
    the early-core-tap window lines (core_tap_window_tcl, TT).  value_ps overrides the early value (0 = the pre-CTS
    ideal stage).  core=False: grid / edge ports only (the golden SDC writes the core lines after the core taps' own
    source latency, which would otherwise overwrite them).  With a measured per-port table (KW-FIX-4-SDC) each port
    gets its own early end -D_p (ports of equal D share one line); late stays 0."""
    w = tap_window_ps(P, tn)
    if not w:
        return ""
    tab = tap_window_port_table(P, tn) if value_ps is None else {}
    out = ""
    off = value_ps is None and bool(tap_offset_table(P, tn))
    for ck, ports in tap_window_ports(P, tn):
        if off:
            out += tap_offset_lines(P, tn, ports, "TT", ck)
            continue
        if tab:
            grp = {}
            for n in ports:
                grp.setdefault(port_window_ps(P, tn, n), []).append(n)
            for v, ps in grp.items():
                out += (f"set_clock_latency -source -early -clock {ck} {t_lib(-v) + 0.0:.4f} "
                        f"[get_ports {{{' '.join(ps)}}}]\n")
        else:
            e = (-w if value_ps is None else -float(value_ps)) + 0.0     # never "-0.0000"
            out += f"set_clock_latency -source -early -clock {ck} {t_lib(e):.4f} [get_ports {{{' '.join(ports)}}}]\n"
        out += f"set_clock_latency -source -late -clock {ck} {t_lib(0.0):.4f} [get_ports {{{' '.join(ports)}}}]\n"
    return out + (core_tap_window_tcl(P, tn, value_ps=value_ps) if core else "")


def core_tap_window_tcl(P, tn, corner="TT", value_ps=None):
    """early-core-tap window lines of type tn at corner ('' without a window or core taps): one line per core tap
    port, set_clock_latency -source -early -clock clk -(early + W) [get_ports tap], written AFTER the port's own
    -source -clock clk -early line (which sets both early and late), so late keeps the core's own early latency and
    only the early end widens by W (the port's measured D_p with a per-port table).  value_ps overrides W (0 = the
    pre-CTS ideal stage: early back to the tap's own)."""
    w = tap_window_ps(P, tn)
    if not w:
        return ""
    out, seen = "", set()
    offs = tap_offset_table(P, tn) if value_ps is None else {}
    for n, _inst, _pin, early, _ins in core_tap_rows(P, tn, corner):
        if n in seen:
            continue
        seen.add(n)
        if n in offs:                              # R-CLOCK-7: o_p already contains the core tap's early delivery
            out += tap_offset_lines(P, tn, [n], "FF" if corner == "FF" else "TT")
            continue
        v = port_window_ps(P, tn, n) if value_ps is None else float(value_ps)
        out += f"set_clock_latency -source -early -clock clk {t_lib(-(early + v)) + 0.0:.4f} [get_ports {n}]\n"
    return out


def tap_window_ports(P, tn):
    """[(clock, [ports])] the window applies to: every real clock source port of the type (the grid taps of clk and
    each PHY-edge clock port), so every input / output path sees the same early range and the IO shift stays exact.
    S81-RINGHOLD-3: a forwarded ring write clock is NOT a window port.  Its ring inputs are timed against that same
    forwarded edge at that same port, so launch and capture are one physical edge; a window there is charged in full on
    every ring bit (launch early -W, capture late 0) and OpenSTA has no CPPR on source latency (S81 t29: 180 of 321 ps).
    The window prices the receiver's tap spread, which fclk does not see: fclk<->clk are -ignore_clock_latency."""
    ring = ring_writer_clocks(P, tn)
    return ([("clk", [n for n, _x, _y in clock_pins(P, tn)])] +
            [(n, [n]) for n, _x, _y, _m in edge_clock_pins(P, tn) if n not in ring])


def ring_writer_clocks(P, tn):
    """the forwarded clocks that write a source-synchronous landing ring of type tn (empty set: no forwarded ring)."""
    import landing_contract as LC
    return {ck for ck, _sel in LC.ring_input_ports(P, tn)}


def tap_window_io_shift(P, tn=None):
    """(input max delay shift, output min delay shift) in ps that keep the IO contract exact under the window."""
    w = tap_window_ps(P, tn)
    if w and tn is not None and tap_window_port_table(P, tn):
        return -tap_window_max_ps(P, tn), tap_window_min_ps(P, tn)     # KW-FIX-4-SDC: see tap_window_port_table
    return -w, w


def hold_out_min_sdc_ps(P, tn=None):
    """the output min delay WRITTEN in the kit SDC / gate / sign-off overlay: contract hold_out_min_ps + window."""
    return hold_out_min_ps(P, tn) + tap_window_io_shift(P, tn)[1]


def net_load_mode(P):
    """warn on every die: so far the limits have only been seen to catch one bad kit, not to pass good ones.  `stop` waits for passing runs on counted databases (PR-REVIEW, #1418)"""
    return "warn"


def hold_in_min_ps(P, tn=None):
    """seam-hold padding: the kit's min input delay vs vclk (ps); tn = the receiving type (clock.seam_hold.by_type)."""
    return seam_hold(P, tn)["in_min_ps"]


def hold_out_min_ps(P, tn=None):
    """Contract output-min, tightened by the type's own checked sender guarantee."""
    base = seam_hold(P)["out_min_ps"]
    guarantee = out_hold_check_ps(P, tn) if tn is not None else None
    return base if guarantee is None else min(base, (1 - UNC_SPLIT) * unc_hold_ps() - guarantee)


def out_hold_check_ps(P, tn):
    """Declared guarantee checked by this sender kit, not a measured clock trim."""
    value = (P.types.get(tn, {}).get("clock", {}) or {}).get("out_hold_check_ps")
    return None if value is None else float(value)


# IO-HOLD option A (COORD ruling 2026-10-25 10:23, KITS-SPARE PROPOSAL IO-HOLD-2; opt-in: plan clock.io_hold =
# "sender_min" or env OT_IO_HOLD=sender_min at generation).  The flat receiver min input delay (-insertion_tol, or
# the seam_hold receiver share) assumes the neighbour's face flop may change its output at vclk - 40 ps with no
# clk->q.  Every partition output is a pin register whose own sign-off proves it changes no earlier than
#     vclk + (1 - UNC_SPLIT) x UNC_HOLD_PS - out_min        (its output hold check, kit frame)
# (12.5 ps with the legacy out_min 0; measured payload536 / cfg7bfp registered outputs land 53-65 ps after the bound,
# so the guarantee is far from tight).  Option A: each partition input's min input delay = that guarantee of the
# partition that drives it (per port, from the plan's port list; a sender type's signed view may publish a larger
# measured guarantee as types[].clock.out_hold_guarantee_ps).  Ports driven from the die edge (@die), through a
# planned die channel, or with any instance of the type undriven keep the fallback (seam_hold / legacy) contract.
# What the kits then no longer cover -- the related tap pair skew between sender and receiver and the 12.5-ps
# receiver uncertainty half the sender guarantee already used -- is checked ONCE at the parent: a related-pair FF
# hold check with CPPR on the assembled real views (io_hold_parent.py over die_sta.py).  A kit signed off under A
# counts only once that parent check covers its input seams (COORD 10:23).
IO_HOLD_MODES = ("legacy", "sender_min", "plan_demand")
# HOLD-REPAIR 10-26 (METHODOLOGY 12.4a a1: flow-inserted hold delay on DATA paths, clock untouched): "plan_demand" =
# option A plus the plan-declared seam hold demand D (clock.hold_demand, written by tools/die_plan/hold_demand.py from
# the plan's clock arrival model: CPPR-left OCV pessimism of the non-common clock branches + the declared arrival
# window).  Each partition-driven input takes min input delay = sender guarantee - D, so the RECEIVING tile's own FF
# hold repair pads that input (tile self-contained, option (a) of hold_demand.HOLD_PLACEMENT_RATIONALE); the parent
# check (io_hold_parent.py) still verifies the assembled die.  D is a plan number only: clock.hold_demand.source must
# be "plan" (never a measured arrival or trim, 12.8).  Seams listed in hold_demand.landed are closed by a landed hop
# and keep the fallback contract.  The structural hold gate (hold_gate.tcl) keeps the option A values
# (ot_io_hold_apply_structural): the declared demand is an obligation for the repair, not a structural failure.


def io_hold_mode(P, tn=None):
    """'legacy' (flat in_min on every input, default) or 'sender_min' (option A): plan clock.io_hold > env OT_IO_HOLD."""
    import os
    v = (P.types.get(tn, {}).get("clock", {}) or {}).get("io_hold") if tn is not None else None
    if v is None:
        v = P.clock.get("io_hold")
    if v is None:
        v = os.environ.get("OT_IO_HOLD") or "legacy"
    if v not in IO_HOLD_MODES:
        raise ValueError(f"clock.io_hold / OT_IO_HOLD: '{v}' not in {IO_HOLD_MODES}")
    return v


def sender_out_guarantee_ps(P, snd_type):
    """(ps after vclk, basis): the earliest a registered output of partition type snd_type changes, as its own
    signed-off output hold check guarantees: the signed view's published types[].clock.out_hold_guarantee_ps,
    else the plan contract (1 - UNC_SPLIT) x UNC_HOLD_PS - hold_out_min_ps."""
    ck = P.types.get(snd_type, {}).get("clock", {}) or {}
    checked = out_hold_check_ps(P, snd_type)
    if ck.get("out_hold_guarantee_ps") is not None and (checked is None or float(ck["out_hold_guarantee_ps"]) >= checked):
        return float(ck["out_hold_guarantee_ps"]), f"signed view {snd_type}"
    if checked is not None:
        return checked, f"sender kit check {snd_type}"
    return (1 - UNC_SPLIT) * unc_hold_ps() - hold_out_min_ps(P), "plan contract"


def hold_demand_ps(P, snd_part, rcv_part):
    """HOLD-REPAIR plan_demand: the plan-declared FF seam hold demand D (ps) of the sender -> receiver pair, or None
    when the seam is declared landed.  Keys: 'snd>rcv' (directed) first, then 'a|b' (sorted pair), then default_ps."""
    hd = P.clock.get("hold_demand")
    if not hd:
        raise ValueError("clock.io_hold plan_demand needs clock.hold_demand (tools/die_plan/hold_demand.py)")
    if hd.get("source") != "plan":
        raise ValueError("clock.hold_demand.source must be 'plan': the demand derives from the plan's declared clock "
                         "arrival window, never from a measured trim (12.8)")
    k = "|".join(sorted((snd_part, rcv_part)))
    if k in (hd.get("landed") or ()):
        return None
    pairs = hd.get("pairs") or {}
    v = pairs.get(f"{snd_part}>{rcv_part}", pairs.get(k, hd.get("default_ps")))
    if v is None:
        raise ValueError(f"clock.hold_demand: no declared demand for seam {k} (and no default_ps)")
    if float(v) < 0:
        raise ValueError(f"clock.hold_demand: negative demand {v} for seam {k}")
    return float(v)


# CLOCK-KV-R21 (RULING CLOCK-KV-R20 (a)): opt-in clock.hold_demand source "die_sta" = the per-port-bit FF hold demand
# the SHARED die gate (die_sta_related.py) measured on the assembled die (tools/die_plan/hold_demand_die_sta.py).  The
# plan names the demand file + its sha256 and the provenance (gate JSON sha256, gate tool sha256); the file is checked
# against all three.  Type-hardened (worst instance per template bit).  The kit SDC then TIGHTENS, per bit, the min
# input delay (receiver pads: inputs[type]) or the min output delay (sender pads, receiver is a macro without a P&R
# kit: outputs[type]) by demand_ps, so the kit's own FF hold repair inserts the hold delay on that data path; the
# parent die gate re-verifies with the real kit views.  "unplaced" bits (no kit on either side) are never emitted.
# It is independent of io_hold (legacy / sender_min) and of source "plan" (hold_demand_ps keeps refusing it).
HOLD_DEMAND_DIE_STA_SCHEMA = "opentallas.hold_demand.die_sta.v1"
_DIE_STA_CACHE = {}


def die_sta_hold_demand(P, tn):
    """None (no / plan-source hold_demand) or {'inputs': {sv_bus: {bit: [k, demand_ps]}}, 'outputs': {...}} for tn."""
    import hashlib
    hd = P.clock.get("hold_demand")
    if not hd or hd.get("source") != "die_sta":
        return None
    for k in ("file", "sha256", "gate_json_sha256", "tool_sha256"):
        if not hd.get(k):
            raise ValueError(f"clock.hold_demand source die_sta needs '{k}' (provenance)")
    f = Path(hd["file"])
    if not f.is_absolute():
        f = (Path(P.path).parent if getattr(P, "path", None) else Path.cwd()) / f
    if str(f) not in _DIE_STA_CACHE:
        raw = f.read_bytes()
        if hashlib.sha256(raw).hexdigest() != hd["sha256"]:
            raise ValueError(f"clock.hold_demand die_sta: {f} sha256 differs from the plan's")
        d = json.loads(raw)
        pv = d.get("provenance") or {}
        if d.get("schema") != HOLD_DEMAND_DIE_STA_SCHEMA:
            raise ValueError(f"clock.hold_demand die_sta: {f} schema {d.get('schema')}")
        if pv.get("gate_json_sha256") != hd["gate_json_sha256"] or pv.get("tool_sha256") != hd["tool_sha256"]:
            raise ValueError("clock.hold_demand die_sta: gate JSON / tool sha256 differ between plan and demand file")
        _DIE_STA_CACHE[str(f)] = d
    d = _DIE_STA_CACHE[str(f)]
    return dict(inputs=(d.get("inputs") or {}).get(tn, {}), outputs=(d.get("outputs") or {}).get(tn, {}))


def die_sta_sdc_lines(P, tn, side):
    """per-bit tightening lines (side 'inputs' | 'outputs'), one command per distinct value, after the bus-level -min."""
    dd = die_sta_hold_demand(P, tn)
    if not dd or not dd[side]:
        return ""
    if side == "inputs":
        A = input_hold_min(P, tn)
        base = lambda bus: A[bus]["in_min_ps"] if bus in A else hold_in_min_ps(P, tn)
        cmd = "set_input_delay"
    else:
        base = lambda bus: hold_out_min_sdc_ps(P, tn)
        cmd = "set_output_delay"
    g = {}
    for bus, bits in dd[side].items():
        for bit, (k, dem) in bits.items():
            if k and float(dem) > 0:
                g.setdefault(round(base(bus) - float(dem), 4), []).append(
                    bus if int(bit) < 0 else f"{bus}[{int(bit)}]")     # bit -1 = a scalar port (reset wavefront)
    hd = P.clock["hold_demand"]
    out = [f"# HOLD-DEMAND die_sta ({side}): per-bit FF hold demand of the shared die gate (gate json "
           f"{hd['gate_json_sha256'][:12]}, tool {hd['tool_sha256'][:12]}), type-hardened; tightens the bus-level -min"]
    for v, ports in sorted(g.items()):
        out.append(f"{cmd} -min {t_lib(v):.4f} -clock vclk [get_ports {{{' '.join(sorted(ports))}}}]")
    return "\n".join(out) + "\n"


def _lockup_pad_type(P, tn):
    """True when clock.core_input_lockup lists type tn and declares a latch_except_hb4 pad."""
    cfg = ((P.raw or {}).get("clock") or {}).get("core_input_lockup") or {}
    if cfg.get("all"):                      # same type rule as bind.core_input_lockup: "all" minus "except", else "types"
        if tn in set(cfg.get("except") or ()):
            return False
    elif tn not in set(cfg.get("types") or ()):
        return False
    # FABLE-PLAN-QC-N 11-17: "all": true lists every type (133), but only a type that BINDS a lockup module can have a pad; the keep
    # hook errors when no pad cell exists, so emitting it for the other 115 types stopped them at PRE_FLOORPLAN.
    import bind
    mods = (cfg.get("modules") or {}).keys()
    physical = {h.get("module") for h in ((P.types.get(tn) or {}).get("hard_cores") or [])}
    if not mods & physical:
        return False
    # Pads are keyed on the bound RTL module, which can differ from the
    # LEF master that establishes whether this type has a lockup hard core.
    # LOCKUP-PAD-SCOPE 12-25 (sle_su_l0__cl7a55c676): a pad counts only for a type whose own lockup core has the padded port; the su_lane cores got lockups
    # without pads, and the ROM-leaf pad on tap[0] stopped them at PRE_FLOORPLAN (no pad cell).
    def ports_of(module):
        m = (cfg.get("modules") or {}).get(module)
        return set(m) if isinstance(m, (list, tuple, dict)) else set()
    own = set().union(*(ports_of(m) for m in mods & physical))
    return any(int(n or 0) > 0 and (module in physical or bit.split("[")[0] in own) for module in mods
               for bit, n in bind.core_input_hold_pads(P.raw, tn, module).items())


def hold_pad_rtl_cells(kd):
    """HOLDFORM-1 pad cells the kit RTL declares: sum of W x N over every `ot_dp_hd #(.W(w), .N(n)) u_hdly_<port>` instance (not the
    latch_except u_hdly_lk_* pads) of <kit>/rtl/*.sv; None when the kit has no RTL dir or no such instance.  A bound lane can be narrower
    than the plan bus / slot that carries it (S81 leaf t39: leafdn_i0 and ft3 plan width 597, bound 595 data + epoch), so the plan widths
    only bound the count; the RTL names it exactly."""
    import re
    rtl = Path(kd) / "rtl" if kd is not None else None
    if rtl is None or not rtl.is_dir():
        return None
    n, hit = 0, False
    for f in sorted(rtl.glob("*.sv")):
        for w, k in re.findall(r"ot_dp_hd\s*#\(\.W\((\d+)\),\s*\.N\((\d+)\)\)\s+u_hdly_(?!lk_)", f.read_text(errors="replace")):
            n += int(w) * int(k)
            hit = True
    return n if hit else None


def hold_pad_dont_touch_tcl(P, tn, kd=None):
    """HOLDFORM-1 (DIE-QC-97 11-10): PRE_FLOORPLAN text keeping the gen_rtl.ot_dp_hd hold-pad cells (u_hdly_<bus>
    HB4xp67) through floorplan remove_buffers, timing-driven unbuffering and every repair / resizer pass, and failing the
    kit when the netlist lost any (N x width per bus, + N for an epoch bit).  "" for a type without hold_hb4 buses (byte-same).
    kd (the kit dir, FABLE-FIX-S81-LEAF-TAPHOLD 11-22): when its rtl/ declares the pads, the count must equal what the RTL declares
    (hold_pad_rtl_cells) instead of lying in the plan-width range."""
    hb = [(int(b["hold_hb4"]), int(b["width"])) for b in P.types[tn].get("buses", [])
          if b.get("dir") == "in" and int(b.get("hold_hb4") or 0) > 0]
    hb += [(int(s["hold_hb4"]), int(s["width"])) for s in P.types[tn].get("ft_slots", [])      # HOLDFORM-1 for ft slots
           if int(s.get("hold_hb4") or 0) > 0 and int(s.get("stations", 1)) > 0]
    # The exact raw-input landing form counts the bound 566-bit bus, including its epoch.
    raw_data_count = 0
    if "landing_raw_data_hold_hb4" in (P.types[tn].get("clock") or {}):
        from clock_landings import raw_landing_hold_hb4
        raw_data_count = 566 * raw_landing_hold_hb4({"partition_types": P.types}, tn)
    # SEAMHOLD-CTL-K5-DI: landing_ctl_hold_hb4 {bus: N} = N HB4 on 3 control bits (type-level ot_dp_hd, counted from the kit RTL)
    hb += [(int(n), 3) for n in ((P.types[tn].get("clock") or {}).get("landing_ctl_hold_hb4") or {}).values() if int(n) > 0]
    # SEAMHOLD-HB4-HOSTN-RST: reset.pin_entry_hb4 pads live inside the phase entry cell (u_rst_in / u_run_in .u_hdly_in, not counted in RTL)
    _eh = (P.types[tn].get("reset") or {}).get("pin_entry_hb4") or {}
    entry_hb = sum(int(v) for v in _eh.values())
    hb += [(int(v), 1) for v in _eh.values() if int(v) > 0]
    lk = _lockup_pad_type(P, tn)
    if not hb and lk:
        return ("# latch_except_hb4 (clock.core_input_lockup): keep the bit-level lockup hold pads (u_hdly_lk_*, HB4xp67)\n"
                "set ot_hb {}\n"
                "foreach i [[ord::get_db_block] getInsts] {\n"
                "  if {[string match *u_hdly_lk_* [$i getName]] && [string match HB*xp67* [[$i getMaster] getName]]} "
                "{ lappend ot_hb $i }\n"
                "}\n"
                "foreach i $ot_hb { $i setDoNotTouch 1\n"
                "  foreach it [$i getITerms] { set n [$it getNet]; if {$n ne \"NULL\" && [$n getSigType] eq \"SIGNAL\"} { $n setDoNotTouch 1 } } }\n"
                "puts \"OT_HOLDPAD_LK dont_touch [llength $ot_hb] latch_except_hb4 pad cells (and their nets: repair_design RSZ-3006 on a net into a dont_touch load)\"\n"
                "if {![llength $ot_hb]} { error \"OT_HOLDPAD_LK: plan declares latch_except_hb4 for this type but the netlist has no pad cell\" }\n")
    if not hb and not raw_data_count:
        return ""
    lo = raw_data_count + sum(n * w for n, w in hb)
    hi = raw_data_count + sum(n * (w + 1) for n, w in hb)  # legacy bus epoch is optional
    exact = hold_pad_rtl_cells(kd)
    raw_scope_check = ""
    if raw_data_count:
        if exact is not None and exact < raw_data_count:
            raise ValueError(f"HOLDFORM-1 {tn}: raw landing data pads absent from exact kit RTL")
        raw_scope_check = (
            "set raw_hb 0\n"
            "foreach i $ot_hb { if {[string match *u_hdly_cland_data_link_i* [$i getName]]} { incr raw_hb } }\n"
            f"if {{$raw_hb != {raw_data_count}}} {{ error \"OT_HOLDPAD: raw data pads $raw_hb, expected {raw_data_count}\" }}\n")
    if exact is not None:
        if exact > hi:
            raise ValueError(f"HOLDFORM-1 {tn}: the kit RTL declares {exact} hold-pad cells, more than the plan allows ({hi})")
        lo = hi = exact + entry_hb
    return ("# HOLDFORM-1: keep the ot_dp_hd hold pads (gen_rtl.HOLD_CELLS)\n"
            "set ot_hb {}\n"
            "foreach i [[ord::get_db_block] getInsts] {\n"
            "  if {[string match *u_hdly_* [$i getName]] && [string match HB*xp67* [[$i getMaster] getName]]} "
            "{ lappend ot_hb $i }\n"
            "}\n"
            "foreach i $ot_hb { $i setDoNotTouch 1 }\n"
            f"puts \"OT_HOLDPAD dont_touch [llength $ot_hb] hold-pad cells (plan {lo}..{hi})\"\n"
            f"if {{[llength $ot_hb] < {lo} || [llength $ot_hb] > {hi}}} {{ error \"OT_HOLDPAD: netlist holds "
            f"[llength $ot_hb] hold-pad cells, plan expects {lo}..{hi}\" }}\n" + raw_scope_check)


def input_hold_min(P, tn, structural=False):
    """IO-HOLD option A: {sv input port: dict(in_min_ps, basis, senders)} for every bus / ft-slot input of type tn
    whose min input delay differs from the fallback hold_in_min_ps(P, tn).  Empty in legacy mode.  One value per port
    (the type is hardened once): the minimum over every instance's driver.  plan_demand (HOLD-REPAIR): each value
    is the sender guarantee minus the plan's seam hold demand D (hold_demand_ps); structural=True returns the plain
    option A values (the structural hold gate's view)."""
    mode = io_hold_mode(P, tn)
    if mode not in ("sender_min", "plan_demand"):
        return {}
    demand = mode == "plan_demand" and not structural
    import gen_rtl
    insts = sorted(n for n, p in P.parts.items() if p["type"] == tn)
    if not insts:
        return {}
    drv = {}                                   # (inst, bus) -> [port records]
    for pid, pr in P.ports.items():
        if pr["dst"]["part"] in insts:
            drv.setdefault((pr["dst"]["part"], pr["dst"]["bus"]), []).append((pid, pr))
    t = P.types[tn]
    # vector inputs only (COORD 15:23 / GEOM-REVIEW-2 15:54 (b)): 1-bit scalars (slot / valid / strobe controls) keep the
    # fallback contract, as rst and the strap_* ID pins (not plan buses) do
    in_buses = [b["name"] for b in t.get("buses", []) if b["dir"] == "in" and int(b.get("width", 2)) > 1]
    in_buses += [s["name"] + "_i" for s in t.get("ft_slots", []) if int(s.get("width", 2)) > 1]
    # DIE-QC-97 11-10: landed (clock-landing ring / landed ft) inputs are timed on their forwarded clock fclk_in_*
    # (landing_contract.ring_input_sdc, ring_hold); ot_io_hold_apply's `set_input_delay -min ... -clock $vclk` without
    # -add_delay would REPLACE those ring delays on the port, so they never take an option-A vclk value.
    landed = set((((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}))
    in_buses = [b for b in in_buses if b not in landed]
    out = {}
    for bus in in_buses:
        vals, why = [], None
        for inst in insts:
            prs = drv.get((inst, bus))
            if not prs:
                why = f"{inst}.{bus} undriven"
                break
            for pid, pr in prs:
                s = pr["src"]["part"]
                dv = (P.clock.get("io_hold_driver_views") or {}).get(pid)
                if s == DIE_PART and dv:
                    # CP1 proof harness: explicit registered upstream driver view of the full plan (COORD 23:26 (3));
                    # the seam itself is checked on the real parent (io_hold_parent.py)
                    g, basis = float(dv["out_hold_guarantee_ps"]), f"driver view {dv['type']} ({dv['basis']})"
                    if demand:
                        d = hold_demand_ps(P, dv["part"], inst)
                        if d is None:
                            why = f"{pid} landed seam"
                            break
                        g, basis = g - d, basis + f" - plan hold demand {d:g}"
                    vals.append((g, basis, dv["type"]))
                    continue
                if s == DIE_PART or s not in P.parts:
                    why = f"{pid} from the die edge"
                elif P.channel_of(pid) is not None:
                    why = f"{pid} through a die channel"
                if why:
                    break
                g, basis = sender_out_guarantee_ps(P, P.parts[s]["type"])
                if demand:
                    d = hold_demand_ps(P, s, inst)
                    if d is None:
                        why = f"{pid} landed seam"
                        break
                    g, basis = g - d, basis + f" - plan hold demand {d:g}"
                vals.append((g, basis, P.parts[s]["type"]))
            if why:
                break
        if why or not vals:
            continue
        g = min(v[0] for v in vals)
        out[gen_rtl.sv_id(bus)] = dict(in_min_ps=round(g, 4), basis=sorted({v[1] for v in vals if v[0] == g})[0],
                                       senders=sorted({v[2] for v in vals}))
    return out


def ring_hold_obligation(P, tn):
    """True when plan clock.ring_hold gives type tn's forwarded ring inputs the measured sender min (the ports
    sdc_lint._io_hold_ctx adds to hold_in_min_ports_ps): an option-A style parent obligation without io_hold.tcl."""
    if P.clock.get("ring_hold") is None:
        return False
    import landing_contract as LC
    return any(sel for _ck, sel in LC.ring_input_ports(P, tn))


def io_hold_tcl(P, tn):
    """kit io_hold.tcl (sender_min / plan_demand kits only): proc ot_io_hold_apply {vclk} re-applies the per-port min
    input delays of input_hold_min after a tool overlay set the fallback on every input (hold_gate.tcl; signoff.py
    reads sdc_lint.json).  plan_demand (HOLD-REPAIR): ot_io_hold_apply carries the STRUCTURAL option A values (the
    only caller is the pre-repair structural gate: the declared demand is padded by the FF GRT repair, not a
    structural failure); ot_io_hold_apply_demand carries the demand values of constraint.sdc / sdc_lint.json."""
    m = input_hold_min(P, tn)
    if not m:
        return None
    mode = io_hold_mode(P, tn)

    def proc(name, vals, msg):
        out = [f"proc {name} {{vclk}} {{"]
        for v, ports in _group_in_min(vals):
            out.append(f"  set_input_delay -min {t_lib(v):.4f} -clock $vclk [get_ports {{{' '.join(p + '[*]' for p in ports)}}}]")
        return out + [f"  puts \"{msg}\"", "}"]
    lines = [f"# GENERATED by tools/die_plan/gen.py phys: IO-HOLD option A per-port min input delays of {tn} "
             f"(plan {P.name}); fallback {hold_in_min_ps(P, tn):g} ps on every other input"]
    if mode != "plan_demand":
        lines += proc("ot_io_hold_apply", m, f"OT_IO_HOLD sender_min ports {len(m)} fallback {hold_in_min_ps(P, tn):g}")
    else:
        st = input_hold_min(P, tn, structural=True)
        lines += ["# HOLD-REPAIR plan_demand: ot_io_hold_apply = structural gate view (option A, demand excluded); "
                  "ot_io_hold_apply_demand = constraint.sdc values (sender guarantee - plan seam hold demand)"]
        lines += proc("ot_io_hold_apply", st, f"OT_IO_HOLD plan_demand structural ports {len(st)} fallback "
                      f"{hold_in_min_ps(P, tn):g}")
        lines += proc("ot_io_hold_apply_demand", m, f"OT_IO_HOLD plan_demand demand ports {len(m)} fallback "
                      f"{hold_in_min_ps(P, tn):g}")
    return "\n".join(lines) + "\n"


def _group_in_min(m):
    """[(in_min_ps, [ports])] sorted, one SDC command per distinct value."""
    g = {}
    for p, d in m.items():
        g.setdefault(d["in_min_ps"], []).append(p)
    return sorted((v, sorted(ps)) for v, ps in g.items())


# FLOW 10-25 (METHODOLOGY ruling 9.7, BRIEFING decision 5e; NEARMISS-STRUCT: 4 of 7 near misses = output pin register
# -> port FF hold against a vclk fixed at 250 ps while the routed FF pin-register mean was 190-220 ps).  The IO virtual
# clock stands for the neighbour's face flop, whose insertion tracks the corner: TT setup is timed against the TT
# insertion, FF hold against the FF insertion.  OpenSTA's -min/-max source latency are early/late, NOT setup/hold
# analysis (probe 2026-10-25: a -max 300 / -min 200 vclk put 300 on the min-path capture), so one SDC cannot carry
# both: constraint.sdc carries the TT value and the FF-only flow steps (FF GRT hold repair, post-CTS FF hold gate) and
# sign-off FF session switch the vclk to the FF value (vclk_corner.tcl).  Pre-route values: the type's measured
# signed view (types[].clock.insertion_ps / insertion_ff_ps, basis in insertion_basis) else the parent / die budget
# (clock.insertion_ps / insertion_ff_ps); FF absent -> FF_TT_INSERTION_RATIO x TT (routed RCX FF/TT pin-register mean
# ratio: ve_s 219.5/270.3 0.81, vmr_cqb 287.2/359.6 0.80, idx_vm 192/234 0.82, crh 240.6/292.5 0.82).  Sign-off
# rebinds each corner to its routed RCX pin-register mean and FAILs when it is more than insertion_tol_ps away from
# the bound value (signoff.py clock check).
FF_TT_INSERTION_RATIO = S.FF_TT_INSERTION_RATIO   # 0.81: one constant (schema)


ROOT_RESET_FALSE_PATH = (
    r"set_false_path -from [get_ports {arst_n}] -to "
    r"[get_pins -hierarchical -regexp {^u_rst_root[./]p\[[01]\]\$_DFF_PN0_/RESETN$}]"
)


def root_async_reset(P, tn):
    """Owner reset rule: only the unique whole-die two-flop async root is exempt.

    Every receiving partition's synchronous arst_n and all forwarded relays remain
    timed. Do not infer a reset waiver from an input name or an RTL comment.
    """
    import reset_tree as RT
    native = RT.bound_native_contract(P, tn)
    if native:
        return native["tree"]["entry"] == "sync"
    if not RT.wavefront(P) or P.types[tn].get("hard"):
        return False
    if RT.pad_false_path_pins(P, tn):
        # a declared die reset pad plan (PATH-KV-POR) already emits the ONE root CDC exception (raw pad ->
        # u_rst_root async + PLL analog); a second one would double the waiver (test_por_gate)
        return False
    if RT.wf_solve(P)["root_type"] != tn:
        return False
    if RT.sync_stages(P, tn) != 2:
        raise ValueError("owner reset contract requires exactly two root synchronizer stages")
    if sum(p["type"] == tn for p in P.parts.values()) != 1:
        raise ValueError("async root reset exception requires a unique root partition type")
    return True


def root_async_start(P, tn):
    """Only the unique wavefront root receives the raw die START in broadcast mode."""
    import reset_tree as RT
    return (RT.start_broadcast(P) and not RT.bound_native_contract(P, tn)
            and root_async_reset(P, tn))


def root_reset_false_path(P, tn):
    """A verified bound root may be nested; the default generator keeps its existing top-level target."""
    import reset_tree as RT
    native = RT.bound_native_contract(P, tn)
    if not native:
        return ROOT_RESET_FALSE_PATH
    if native["tree"]["entry"] != "sync":
        raise ValueError("receiving bound reset remains timed")
    prefix = "[./]".join(re.escape(x) for x in native["entry_path"].split("."))
    return (r"set_false_path -from [get_ports {arst_n}] -to "
            r"[get_pins -hierarchical -regexp {^" + prefix + r"[./]p\[[01]\]\$_DFF_PN0_/RESETN$}]")


def insertion_binding(P, tn):
    """{tt, ff, tol, basis, early_tap_ps}: the type's bound pin-register insertion per corner (ps)."""
    tc = P.types[tn].get("clock", {})
    common = float(P.clock["insertion_ps"])
    if "insertion_ps" in tc:
        tt, basis = float(tc["insertion_ps"]), tc.get("insertion_basis", "type clock.insertion_ps")
    else:
        tt, basis = common, "die clock budget"
    if "insertion_ff_ps" in tc:
        ff, fb = float(tc["insertion_ff_ps"]), tc.get("insertion_basis", "type clock.insertion_ff_ps")
    elif "insertion_ff_ps" in P.clock and "insertion_ps" not in tc:
        ff, fb = float(P.clock["insertion_ff_ps"]), "die clock budget"
    else:
        ff, fb = round(FF_TT_INSERTION_RATIO * tt, 1), f"FF_TT_INSERTION_RATIO {FF_TT_INSERTION_RATIO:g} x TT"
    if not 0 < ff <= tt:
        raise ValueError(f"type {tn}: bound FF insertion {ff:g} ps must be in (0, TT {tt:g}]")
    ib = dict(tt=tt, ff=ff, tol=float(tc.get("insertion_tol_ps", P.clock["insertion_tol_ps"])),
              basis=dict(tt=basis, ff=fb), early_tap_ps=max(0.0, tt - common))
    h = htree_cfg(P, tn)
    # CLK-ARMD-ADOPT 12-04 (OWNER: clock arm D = the S81 column clock contract): the region trunk adds its insertion in front of
    # the tap trees, so vclk / pin-register binding = base + trunk; the tap trees keep the base target (tap_tt / tap_ff).
    return CH.rebase(ib, h) if h else ib


def htree_cfg(P, tn):
    """plan clock.htree config of type tn (clock_htree.cfg), None = off (default: absent block or type not listed)."""
    return CH.cfg(getattr(P, "clock", None), tn)


# COORD 10-23 16:58 SDC PROXY ruling: a seam counts clock uncertainty ONCE.  The kit SDC splits it half/half between
# the sender (clk -> vclk: out ports) and the receiver (vclk -> clk: in ports); clk -> clk keeps the full value.
def _um(v):
    """exact um text for TCL: %g keeps 6 significant digits, so a 14048.64-um origin printed 14048.6 and place_macro
    -exact refused it (TRIAL-HBM 10-24: 23/88 B2 partitions).  4 decimals = 0.1 nm, below every ASAP7 grid."""
    t = f"{float(v):.4f}".rstrip("0").rstrip(".")
    return t if t not in ("", "-0") else "0"


def _place_exact(name, x, y, orient):
    """place an instance at its plan origin in integer DBU (odb setLocation = bbox lower-left after setOrient):
    place_macro's um->dbu conversion truncates (6065.28 um -> 6065279 dbu) and refuses the off-site origin."""
    return (f"set _i [[ord::get_db_block] findInst {{{name}}}]; set _d [[ord::get_db_block] getDbUnitsPerMicron]; "
            f"$_i setPlacementStatus NONE; $_i setOrient {orient}; $_i setLocation [expr {{round({_um(x)} * $_d)}}] [expr {{round({_um(y)} * $_d)}}]; "
            f"$_i setPlacementStatus FIRM")


UNC_SPLIT = 0.5
# FLOW 10-25 F2: ASAP7 per-layer wire RC calibrated to routed RCX (tools/die_plan/setRC_rcx_asap7.tcl), copied into
# every kit as setRC_rcx.tcl; gen.py phys --stock-rc = the platform setRC.tcl (old basis)
RC_CAL_FILE, RC_CAL_KIT = "setRC_rcx_asap7.tcl", "setRC_rcx.tcl"
# FLOW 10-25: default FF-only GRT hold repair margin (run_kit.sh grt CORNERS=bc with the FF-bound vclk); = the
# kit HOLD_SLACK_MARGIN (owner 00:46: repair only 0..5 ps above the SDC).  gen.py phys --hold-mcmm = old MCMM GRT.
# FLOW-HOLD-1 (OWNER 12.19): 5 -> 10 ps for NEW kits (the shared core_flow.HOLD_FF_MARGIN_DEFAULT; 15 where a measured
# GRT->final RC hold loss > 10 ps is documented); signed views stay valid.
HOLD_FF_MARGIN_DEFAULT = 10.0   # HOLD-FLOW-R 11-16 (closure strategy lever 1): 10 ps repair target on INTERNAL endpoints only (the in-flow repair scope is reg2reg: input starts and output ends are excluded), never 20; GRT repair closes to 0 on the estimate and extraction then moves short paths by 9-17 ps; the GATE stays FF hold >= 0; was 0 (OWNER 11-02)
# HOLD-REPAIR 10-26 (plan_demand kits only): repair_timing buffer cap and the HB4 hold-pad hook
HOLD_REPAIR_MAX_BUFFER_PERCENT = 100.0
HOLD_PAD_HB4 = Path(__file__).resolve().parents[2] / "physical" / "common_flow" / "hold_pad_hb4.tcl"
# FLOW-INFRA-2 10-25: GRT-RC tap pre-pass (tapbal_grt.tcl) between CTS and the FF GRT step.  Opt-in until the flow
# canaries pass with it (plan clock.tap_grt_pre, or OT_GEN_TAP_GRT_PRE=1 at generation for A/B kits); then default on.
TAP_GRT_PRE_DEFAULT = False


def _tap_grt_pre(P, t):
    """True when the kit runs the GRT-RC tap pre-pass (type clock.tap_grt_pre > plan clock.tap_grt_pre > env > default)."""
    import os
    v = t.get("clock", {}).get("tap_grt_pre", P.clock.get("tap_grt_pre"))
    if v is None:
        e = os.environ.get("OT_GEN_TAP_GRT_PRE")
        v = TAP_GRT_PRE_DEFAULT if e is None else e not in ("", "0")
    return bool(v)


def install_htree(P, tn, t, kd):
    """CLK-ARMD-ADOPT 12-04: clock arm D (one feed pin + H-tree trunk + tap drivers + pads) into the kit dir kd: the tool, and its
    hook as the LAST tap-port-based step: end of the GRT-RC tap pre-pass (tapbal_grt.tcl) when the kit runs it, else cts_post.tcl."""
    shutil.copyfile(Path(__file__).with_name("clock_htree.tcl"), kd / "clock_htree.tcl")
    if _tap_grt_pre(P, t):
        # the GRT-RC tap pre-pass re-balances and pin-register-pads the tap ports on GRT RC: the trunk goes in AFTER it (last step
        # before 4_cts.odb is rewritten), and writes the matching 4_cts.sdc + supplies itself
        hook = kd / "tapbal_grt.tcl"
        line = "check_placement\nfile copy -force $::env(RESULTS_DIR)/4_cts.odb $::env(RESULTS_DIR)/4_cts_plc.odb\n"
        body = hook.read_text()
        assert body.count(line) == 1, "tapbal_grt.tcl: check_placement / 4_cts_plc line"
        # STAGE1-MANDATORY (tools/autopilot/stage1_fast.py): the trunk and its 4_cts.sdc write are the kit's clock, not
        # an optional balance pass, so the stage-1 fast profile must not guard the top of this file and skip them too
        hook.write_text(body.replace(line, "# CLK-ARMD-ADOPT (plan clock.htree): region trunk after every tap-port balance\n"
                                     "# STAGE1-MANDATORY CLK-ARMD-ADOPT: arm-D clock trunk + 4_cts.sdc (never skipped in stage 1)\n"
                                     "set ::env(OT_HTREE_WRITE_SDC) $::env(RESULTS_DIR)/4_cts.sdc\nset ::env(OT_HTREE_PG) 1\n"
                                     "source [file join $tg_dir clock_htree.tcl]\n" + line))
    else:
        hook = kd / "cts_post.tcl"
        line = "uplevel #0 [list source [file join $cp_dir pg_connect.tcl]]\n"
        body = hook.read_text()
        assert body.count(line) == 1, "cts_post.tcl: pg_connect line"
        hook.write_text(body.replace(line, "uplevel #0 [list source [file join $cp_dir clock_htree.tcl]]\n" + line))


HOLD_OUT_MIN_PS = 0.0   # min output delay of every partition output vs vclk (sdc_lint: must be <= 0)


def _density(t):
    """clock.tap_mode "density" (OWNER decision 5, 10-24): taps placed by sink density (taps.density_taps), no grid.
    clock.tap_recipe "density" (C-TAP-DENSITY-GROUPED-NOLEVER): a density type frozen to explicit taps keeps the density KIT recipe
    (OT_TAP_REASSIGN_UM, post-GRT tap balance, density budget rows, density cap default); the taps themselves stay explicit."""
    ck = t.get("clock", {})
    return ck.get("tap_mode") == "density" or ck.get("tap_recipe") == "density"


def tap_chain_affinity_exports(t, tn=None):
    """Default-off, bounded per-bit pre-CTS grouping; no timing-budget change."""
    clock = t.get("clock", {})
    if "tap_chain_affinity" not in clock:
        return []
    spec = clock["tap_chain_affinity"]
    radius = float(spec.get("radius_um", clock.get("tap_radius_um", 200.)))
    limit = int(spec.get("max_group", 24))
    if not 0 < radius <= float(clock.get("tap_radius_um", 200.)):
        raise ValueError("tap_chain_affinity radius must fit the declared tap radius")
    if not 2 <= limit <= min(1200, _tap_cap(t)):
        raise ValueError("tap_chain_affinity group must fit the declared tap capacity")
    pv_ts = spec.get("v4n_ts_relays", False)
    if not isinstance(pv_ts, bool):
        raise ValueError("tap_chain_affinity v4n_ts_relays must be a boolean")
    if pv_ts and tn != "kv3_pv_v4n":
        raise ValueError("v4n_ts_relays requires kv3_pv_v4n")
    return ["export OT_TAP_CHAIN_AFFINITY = 1",
            f"export OT_TAP_CHAIN_RADIUS_UM = {radius:g}",
            f"export OT_TAP_CHAIN_MAX_GROUP = {limit}"] + (["export OT_TAP_CHAIN_V4N_TS = 1"] if pv_ts else [])


def tap_landing_seam_exports(t):
    """Select whether landing retapping precedes reset affinity and cloning."""
    clock = t.get("clock") or {}
    seam = clock.get("tap_landing_seam") is True
    first = clock.get("tap_landing_seam_before_reset") is True
    if first and (not seam or not any(clock.get(k) is True for k in ("tap_reset_affinity", "tap_reset_split"))):
        raise ValueError("clock.tap_landing_seam_before_reset requires tap_landing_seam and a reset tap pass")
    out = ["export OT_TAP_LANDING_SEAM = 1"] if seam else []
    if clock.get("tap_landing_seam_strict_radius") is True:
        if not seam:
            raise ValueError("clock.tap_landing_seam_strict_radius requires tap_landing_seam")
        out.append("export OT_TAP_LANDING_SEAM_STRICT_RADIUS = 1")
    if first:
        out.append("export OT_TAP_LANDING_SEAM_BEFORE_RESET = 1")
    return out


def tap_group_exports(t):
    """DIE-QC-97 11-10: default-off clock.tap_group {"re": <group regex>} -> OT_TAP_GROUP_RE (clock_taps.tcl
    CLOCK-RESET 10-25 group form: every sink whose instance matches goes, with all bits of its group (capture 1 = key),
    to the tap nearest the group's sink centroid; grouped sinks are pinned against the cap pass).  For compact local
    blocks split over two taps (QC st_b station adders: launch/capture 10-20 um apart on two taps, hold repair then put
    227-417 ps of HB4 on the setup paths).  The canary caveat of clock_taps.tcl applies: use for compact blocks only,
    never long station rows.  The regex must not contain '#', '$' or whitespace (config.mk / make)."""
    clock = t.get("clock", {})
    if "tap_group" not in clock:
        return []
    rx = clock["tap_group"].get("re", "")
    if not rx or any(c in rx for c in "#$ \t\n") or "(" not in rx:
        raise ValueError("clock.tap_group.re must be a non-empty capture regex without '#', '$' or whitespace")
    import re as _re
    _re.compile(rx)
    out = [f"export OT_TAP_GROUP_RE = {rx}"]
    fixed = clock["tap_group"].get("fixed_taps", {})
    if not isinstance(fixed, dict):
        raise ValueError("clock.tap_group.fixed_taps must be a group-to-port map")
    for group, port in fixed.items():
        if not _re.fullmatch(r"[A-Za-z0-9_./-]+", str(group)) or not _re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", str(port)):
            raise ValueError("clock.tap_group.fixed_taps uses unsafe group or port name")
    if fixed:
        out.append("export OT_TAP_GROUP_FIXED = " + ",".join(f"{g}:{fixed[g]}" for g in sorted(fixed)))
    group_cfg = clock["tap_group"]
    if "fixed_before_reset_split" in group_cfg:
        groups = group_cfg["fixed_before_reset_split"]
        if (not isinstance(groups, list) or not groups or
                any(not isinstance(group, str) or group not in fixed for group in groups) or
                len(groups) != len(set(groups)) or clock.get("tap_reset_split") is not True):
            raise ValueError("clock.tap_group.fixed_before_reset_split requires distinct fixed groups and tap_reset_split")
        out.append("export OT_TAP_FIXED_BEFORE_RESET_SPLIT = " + ",".join(groups))
    # HEAD-TYPES-OPUS 11-18 (hd_mesh mesh_w1 -> mesh_w2, FABLE-DIE-HEAD 05:42): group mode also turns on the reset-relay
    # follower rule (clock_taps.tcl default u_rrl_<k>), which re-hung 20 relays onto remote taps and left 5 taps with a late
    # branch the balancer cannot pad.  follow_re (default absent = the clock_taps default) sets OT_TAP_FOLLOW_RE; "" = off.
    if "follow_re" in clock["tap_group"]:
        fr = clock["tap_group"]["follow_re"]
        if not isinstance(fr, str) or any(c in fr for c in "#$ \t\n"):
            raise ValueError("clock.tap_group.follow_re must be a string without '#', '$' or whitespace")
        if fr:
            _re.compile(fr)
        out.append(f"export OT_TAP_FOLLOW_RE = {fr}".rstrip() if fr else "export OT_TAP_FOLLOW_RE =")
    return out


def pinreg_tap_exports(t):
    """PINREG-TAPS 11-23 (FABLE-RC-REVIEW row 33): default-off clock.pinreg_taps {"ports": [added tap names], "chunk": n,
    "re": capture regex} -> OT_PINREG_TAPS / OT_PINREG_CHUNK / OT_PINREG_TAP_RE (clock_taps.tcl last pass): boundary
    pin-register chunks hang only on the named pin-face taps, every other sink leaves them.  Every port must be a
    clock.taps / added_taps name, so the spine already feeds it."""
    clock = t.get("clock", {})
    if "pinreg_taps" not in clock:
        return []
    pr = clock["pinreg_taps"]
    ports = pr.get("ports", [])
    names = {e.get("name") for k in ("taps", "added_taps") for e in clock.get(k, []) if isinstance(e, dict)}
    import re as _re
    if not ports or len(set(ports)) != len(ports):
        raise ValueError("clock.pinreg_taps.ports must be a non-empty list of distinct tap names")
    for nm in ports:
        if not _re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", str(nm)) or nm not in names:
            raise ValueError(f"clock.pinreg_taps port {nm!r} is not a clock.taps / added_taps name")
    if len(names - set(ports)) < 1:
        raise ValueError("clock.pinreg_taps leaves no ordinary tap")
    out = ["export OT_PINREG_TAPS = " + " ".join(ports)]
    if "chunk" in pr:
        out.append(f"export OT_PINREG_CHUNK = {int(pr['chunk'])}")
    rx = pr.get("re", "")
    if rx:
        if any(c in rx for c in "#$ \t\n") or "(" not in rx:
            raise ValueError("clock.pinreg_taps.re must be a capture regex without '#', '$' or whitespace")
        _re.compile(rx)
        out.append(f"export OT_PINREG_TAP_RE = {rx}")
    return out


def ft_stage0_exports(t):
    """Default-off explicit stage0 placement for selected unlanded FT slots."""
    slots = []
    import re as _re
    for slot in t.get("ft_slots", []):
        flag = slot.get("explicit_stage0", False)
        if not isinstance(flag, bool):
            raise ValueError("ft_slots.explicit_stage0 must be boolean")
        if not flag:
            continue
        name = slot["name"]
        k = int(slot.get("stations", 1))
        if not _re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
            raise ValueError("explicit stage0 slot has unsafe name")
        if len(slot.get("regs_um", [])) < k:
            raise ValueError("explicit stage0 needs all stage waypoints")
        slots.append(name)
    return ["export OT_FT_EXPLICIT_STAGE0 = " + " ".join(slots)] if slots else []


def private_leaf_exports(t):
    """HEAD-SERDES-1115 11-15: default-off clock.private_leaf [{"like": <anchor instance>, "re": <sink regex>}] ->
    OT_PRIVATE_LEAF_LIKE / OT_PRIVATE_LEAF_RE (private_leaf.tcl, post-CTS kit step).  The step clones the leaf clock buffer
    that drives the anchor's clock pin and moves only the sinks matching re onto the clone (clock pins only; fail-open).
    like = exact instance name (no '#', '$' or whitespace); re = sink regex without '#', '$' or whitespace (config.mk / make)."""
    rows = t.get("clock", {}).get("private_leaf")
    if not rows:
        return []
    if len(rows) != 1:
        raise ValueError("clock.private_leaf: exactly one row per type")
    like, rx = rows[0].get("like", ""), rows[0].get("re", "")
    for k, v in (("like", like), ("re", rx)):
        if not v or any(c in v for c in "#$ \t\n"):
            raise ValueError(f"clock.private_leaf.{k} must be non-empty without '#', '$' or whitespace")
    import re as _re
    _re.compile(rx)
    return [f"export OT_PRIVATE_LEAF_LIKE = {like}", f"export OT_PRIVATE_LEAF_RE = {rx}"]


def tap_reset_span_exports(t):
    """Limit reset affinity to the DFF box when per-tap copies handle distant loads."""
    clock = t.get("clock") or {}
    enabled = clock.get("tap_reset_span_guard", False)
    if enabled is False:
        return []
    if enabled is not True or clock.get("tap_reset_split") is not True or not tap_span_exports(t):
        raise ValueError("clock.tap_reset_span_guard requires true, tap_reset_split and a positive explicit tap span")
    if (clock.get("tap_reset_split_depth", 4) != 4 or clock.get("tap_reset_split_launch")
            or clock.get("tap_reset_split_max_taps", 0) != 0):
        raise ValueError("clock.tap_reset_span_guard requires uncapped depth-4 reset splitting without launch cloning")
    return ["export OT_TAP_RESET_SPAN_GUARD = 1"]


def detailed_place_period_exports():
    enabled = os.environ.get("OT_DPL_DEFER_PERIOD_REPORTS", "0")
    if enabled == "0":
        return []
    if enabled != "1" or os.environ.get("OT_SKIP_PRECTS_METRICS") == "1":
        raise ValueError("OT_DPL_DEFER_PERIOD_REPORTS requires 0 or 1 and conflicts with OT_SKIP_PRECTS_METRICS")
    return ["export OT_DPL_DEFER_PERIOD_REPORTS = 1"]


def tap_span_exports(t):
    """COORD 11-19 sink region rule: plan clock.tap_span_um (or the gen env OT_TAP_SPAN_UM, which wins, as OT_TAP_MAX_SINKS does)
    -> config.mk OT_TAP_SPAN_UM.  Neither set: no line, kits unchanged (clock_taps.tcl then only REPORTS against 300 um)."""
    v = os.environ.get("OT_TAP_SPAN_UM", "") or (t.get("clock") or {}).get("tap_span_um")
    if v in (None, ""):
        return []
    v = float(v)
    if not (math.isfinite(v) and v > 0):
        raise ValueError("clock.tap_span_um / OT_TAP_SPAN_UM must be a positive number")
    return [f"export OT_TAP_SPAN_UM = {v:g}"]


TAP_GRID_DEFAULTS = dict(pitch_um=300.0, bank_sinks=1000, pair_um=200.0, iters=8, raise_ps=0.0)


def tap_grid_cfg(t):
    """TAP-GRID-2130 (FABLE-CLOSURE-STRATEGY 21:30 lever 3): plan clock.tap_grid -> resolved settings, or None (key absent = off)."""
    g = (t.get("clock") or {}).get("tap_grid")
    if g is None:
        return None
    out = dict(TAP_GRID_DEFAULTS, **g)
    if not 0 < float(out["pitch_um"]) <= 300 or not 0 < float(out["pair_um"]) <= 200:
        raise ValueError("clock.tap_grid pitch_um must be in (0, 300] and pair_um in (0, 200]")
    return out


def tap_grid_density(raw, plan_path, types=None):
    """clock.tap_grid with regs on a table type (explicit / grid+explicit) and no clock.tap_density of its own -> the tap_density
    solve (span = pitch_um, target = bank_sinks): every bank over bank_sinks and every tap box over the pitch gets its own taps
    (appended, existing names kept).  Mutates raw (gen_phys deep-copies it first).  -> [type]"""
    got = []
    for tn, t in sorted((raw.get("partition_types") or {}).items()):
        ck = t.get("clock") or {}
        g = tap_grid_cfg(t)
        if not g or not g.get("regs") or ck.get("tap_density") or (types and tn not in types):
            continue
        if ck.get("tap_mode") not in ("explicit", "grid+explicit"):
            continue
        ck["tap_density"] = {"regs": g["regs"], "span_um": float(g["pitch_um"]), "target": int(g["bank_sinks"])}
        got.append(tn)
    return got


def tap_grid_exports(t):
    """kit side of clock.tap_grid: the sink-box limit (OT_TAP_SPAN_UM = pitch, unless clock.tap_span_um / the env set it), the
    cap (bank_sinks, unless clock.tap_max_sinks is lower) and tap_balance convergence (OT_TAP_CONVERGE*).  No key: no line."""
    g = tap_grid_cfg(t)
    if not g:
        return []
    out = ["export OT_TAP_CONVERGE = 1", f"export OT_TAP_CONVERGE_ITERS = {int(g['iters'])}"]
    out.append("export OT_TAP_CAP_CASCADE = 1")      # TAP-GRID-R2: cap pass ejection chains (clock_taps.tcl CT_CASCADE)
    if g.get("win_ps") is not None:
        out.append(f"export OT_TAP_CONVERGE_WIN_PS = {float(g['win_ps']):g}")
    if float(g["raise_ps"]) > 0:
        out.append(f"export OT_TAP_CONVERGE_RAISE_PS = {float(g['raise_ps']):g}")
    if not os.environ.get("OT_TAP_SPAN_UM") and not (t.get("clock") or {}).get("tap_span_um"):
        out.append(f"export OT_TAP_SPAN_UM = {float(g['pitch_um']):g}")
    return out


def tap_balance_to_exports(t):
    """TAP-GRID-R5 11-21 (FABLE-CLOSURE-STRATEGY lever 6 fix 3; TAP-GRID-R4 J8: FF hold tracks the tap insertion spread / slowest
    tap, r -0.64, not the sink count): clock.tap_balance_to "slowest" -> tap_balance.tcl balances every tap to the slowest raw tap
    mean (never below the plan insertion; capped by clock.tap_slowest_max_ps) and bounds OT_TAP_CHECK from that target.
    No key / "plan": no line (the plan insertion target, unchanged)."""
    ck = t.get("clock") or {}
    if ck.get("tap_balance_to", "plan") != "slowest":
        return []
    out = ["export OT_TAP_BALANCE_TO = slowest"]
    if ck.get("tap_slowest_max_ps") is not None:
        out.append(f"export OT_TAP_SLOWEST_MAX_PS = {float(ck['tap_slowest_max_ps']):g}")
    return out


def stb_common_exports(t):
    """STB-COMMON 11-24 (S81-SERDES-TAPSKEW, FABLE-RC-ALL 27044af5): opt-in plan clock.stb_common (true, or a dict with
    outlier_ps / rehome_um / max_ps) -> subtree_balance.tcl OT_STB_COMMON=1: one balance target for every tap of the type and
    late outlier sinks re-homed to the nearest leaf instead of setting their tap's target.  Absent or false: nothing."""
    spec = (t.get("clock") or {}).get("stb_common")
    if spec is None or spec is False:
        return []
    if spec is True:
        spec = {}
    if not isinstance(spec, dict) or set(spec) - {"outlier_ps", "rehome_um", "max_ps", "scope", "offset_ps",
                                                    "rounds", "cap_ports_re", "taps_equal", "fclk_min_ps", "port_hold_pad"}:
        raise ValueError("clock.stb_common must be true or a dict of outlier_ps / rehome_um / max_ps / scope / offset_ps / "
                         "rounds / cap_ports_re / taps_equal / fclk_min_ps / port_hold_pad")
    # STB-PERTAP 11-24: scope "tap" = outliers re-homed but each tap keeps its own target; offset_ps {port: ps} adds a
    # declared-arrival offset to that tap target (either scope).
    scope = spec.get("scope", "type")
    if scope not in ("type", "tap"):
        raise ValueError("clock.stb_common.scope must be type or tap")
    out = ["# STB-COMMON: subtree-balance target across the taps (scope %s), outliers re-homed (subtree_balance.tcl)" % scope,
           "export OT_STB_COMMON = %s" % ("tap" if scope == "tap" else "1")]
    offs = spec.get("offset_ps") or {}
    if not isinstance(offs, dict) or any(not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", str(k)) or isinstance(v, bool)
                                         or not isinstance(v, (int, float)) or not -300 <= float(v) <= 300 for k, v in offs.items()):
        raise ValueError("clock.stb_common.offset_ps must map port names to numbers in [-300, 300]")
    if offs:
        out.append("export OT_STB_PORT_OFFSETS = " + " ".join(f"{k}={float(v):g}" for k, v in sorted(offs.items())))
    for k, env, lo, hi in (("outlier_ps", "OT_STB_OUTLIER_PS", 0, 400), ("rehome_um", "OT_STB_REHOME_UM", 0, 600),
                           ("max_ps", "OT_STB_COMMON_MAX_PS", 50, 2000), ("rounds", "OT_STB_ROUNDS", 1, 40),
                           ("fclk_min_ps", "OT_STB_FCLK_MIN_PS", 0, 600)):
        if k in spec:
            v = spec[k]
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not lo <= float(v) <= hi:
                raise ValueError(f"clock.stb_common.{k} must be a number in [{lo}, {hi}]")
            out.append(f"export {env} = {float(v):g}")
    # STB-TAPS-EQUAL 12-25 (opt-in keys, absent = no line): ring clock ports by pattern, equal taps, hold cells at named input ports
    if spec.get("cap_ports_re"):
        re.compile(spec["cap_ports_re"])
        out.append("export OT_STB_CAP_PORTS_RE = " + spec["cap_ports_re"].replace("$", "$$"))
    if (spec.get("taps_equal") or "fclk_min_ps" in spec) and spec.get("scope") != "tap":
        raise ValueError("clock.stb_common.taps_equal / fclk_min_ps need scope \"tap\" (the hook reads them only there)")
    if spec.get("taps_equal"):
        out.append("export OT_STB_TAPS_EQUAL = 1")
    if spec.get("port_hold_pad"):
        ports = spec["port_hold_pad"]
        if not isinstance(ports, list) or any(not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", str(x)) for x in ports):
            raise ValueError("clock.stb_common.port_hold_pad must be a list of input port names")
        out.append("export OT_PORT_HOLD_PAD = " + " ".join(ports))
    return out


def tap_link_exports(t):
    """QC-REBUILD-B 12-25, default off.  clock.tap_link_final {um, radius_um, group, max_links}: last tap pass over the real short
    register links, stops the kit when more than max_links stay across taps (tap_link_final.tcl).  clock.link_delay {um, depth,
    max_cells}: one delay cell in every very short register link (link_delay.tcl).  {} = the defaults of the two scripts."""
    clock = t.get("clock") or {}
    out = []
    for key, var, keys in (("tap_link_final", "OT_TAP_LINK", dict(um="UM", radius_um="RADIUS_UM", group="GROUP", max_links="MAX")),
                           ("link_delay", "OT_LINK_DELAY", dict(um="UM", depth="DEPTH", max_cells="MAX"))):
        spec = clock.get(key)
        if spec is None:
            continue
        if not isinstance(spec, dict) or set(spec) - set(keys):
            raise ValueError(f"clock.{key} takes only {sorted(keys)}")
        out.append(f"export {var}{'_FINAL' if key == 'tap_link_final' else ''} = 1")
        for k, name in keys.items():
            if k in spec:
                v = spec[k]
                if isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0:
                    raise ValueError(f"clock.{key}.{k} must be a number >= 0")
                out.append(f"export {var}_{name} = {v:g}")
    return out


def tap_pair_affinity_exports(t):
    """QC-TYPES-6 11-07: default-off pre-CTS short-pair tap affinity (clock_taps.tcl -> tap_pair_affinity.tcl).
    Clock pins only; radius and group bounded by the declared tap radius and capacity."""
    clock = t.get("clock", {})
    _tg = tap_grid_cfg(t)
    if "tap_pair_affinity" not in clock and not _tg:
        return []
    spec = dict(clock.get("tap_pair_affinity") or {})
    if _tg:
        # TAP-GRID-2130: short zero-logic pairs share a tap (pair_um 60 -> 200 inside the cap; t60 kept 546 cross-tap short pairs)
        spec["pair_um"] = max(float(spec.get("pair_um", 60.)), float(_tg["pair_um"]))
    tap_r = float(clock.get("tap_radius_um", 200.))
    radius = float(spec.get("radius_um", tap_r))
    group = int(spec.get("max_group", 64))
    merge = int(spec.get("merge_max", 128))
    pair_um = float(spec.get("pair_um", 60.))
    depth = int(spec.get("depth", 2))
    # DIE-QC-97 11-10: overfull_grow (default 0 = donate-only): an over-full tap may receive pair components up to
    # floor(initial load * grow) more sinks (tap_pair_plan.tcl OVERFULL ADMISSION; QC sle_hc0 density taps)
    grow = float(spec.get("overfull_grow", 0.))
    # DIE-QC-97 11-11: chains (default false): tap_chain_affinity-owned delay-pad chains join the pair graph with their
    # consumers (tap_pair_plan.tcl CHAINS; clock pins only)
    chains = spec.get("chains", False)
    if not isinstance(chains, bool):
        raise ValueError("tap_pair_affinity chains must be a boolean")
    # DIE-QC-97 11-12: ring_depth / ring_pair_um (default absent = off): inside one count-aligned landing ring a pair also
    # bonds up to this comb depth / distance (tap_pair_plan.tcl RING; clock pins only)
    ring = []
    if "ring_depth" in spec:
        rd = spec["ring_depth"]
        if isinstance(rd, bool) or not isinstance(rd, int) or not 0 <= rd <= 4:
            raise ValueError("tap_pair_affinity ring_depth must be an integer in [0, 4]")
        ring.append(f"export OT_TAP_PAIR_RING_DEPTH = {rd}")
    if "ring_pair_um" in spec:
        ru = float(spec["ring_pair_um"])
        if not 0 < ru <= 200:
            raise ValueError("tap_pair_affinity ring_pair_um out of range")
        ring.append(f"export OT_TAP_PAIR_RING_UM = {ru:g}")
    # FABLE-FIX-HEAD-MESH 11-18 (HEAD hd_mesh zero-logic pipelines cut by location taps): macro_follow (default false) = a hard
    # macro clock pin joins the tap of the flops driving the inputs it captures (tap_pair_affinity.tcl MACRO FOLLOW); pair_cap
    # (default absent) = the receive capacity of the pair planner alone, in (tap capacity, 2 x tap capacity]; with it the
    # post-pass cap recheck only reports (it would shed the joined components again)
    macro = spec.get("macro_follow", False)
    if not isinstance(macro, bool):
        raise ValueError("tap_pair_affinity macro_follow must be a boolean")
    extra = ["export OT_TAP_PAIR_MACRO = 1"] if macro else []
    if "scope" in spec:
        scope = spec["scope"]
        if not isinstance(scope, dict):
            raise ValueError("tap_pair_affinity scope must contain re and pair_um")
        rx, reach = scope.get("re", ""), scope.get("pair_um")
        if not rx or any(char in rx for char in "#$ \t\n") or not re.compile(rx).groups:
            raise ValueError("tap_pair_affinity scope.re must capture a key without '#', '$' or whitespace")
        if isinstance(reach, bool) or not isinstance(reach, (int, float)) or not pair_um < reach <= 200:
            raise ValueError("tap_pair_affinity scope.pair_um must exceed pair_um and be at most 200")
        extra.extend([f"export OT_TAP_PAIR_SCOPE_RE = {rx}", f"export OT_TAP_PAIR_SCOPE_UM = {reach:g}"])
    if "pair_cap" in spec:
        pc = spec["pair_cap"]
        if isinstance(pc, bool) or not isinstance(pc, int) or not _tap_cap(t) < pc <= 2 * _tap_cap(t):
            raise ValueError("tap_pair_affinity pair_cap must be an integer in (tap capacity, 2 x tap capacity]")
        extra += [f"export OT_TAP_PAIR_CAP = {pc}", "export OT_TAP_CAP_RECHECK = 0"]
    cap = min(1200, _tap_cap(t))
    if not 0 <= grow <= 0.5:
        raise ValueError("tap_pair_affinity overfull_grow must be in [0, 0.5]")
    if not 0 < radius <= tap_r:
        raise ValueError("tap_pair_affinity radius must fit the declared tap radius")
    if not 2 <= group <= cap or not (merge == 0 or 2 <= merge <= cap):
        raise ValueError("tap_pair_affinity group/merge must fit the declared tap capacity")
    if not 0 < pair_um <= 200 or not 0 <= depth <= 4:
        raise ValueError("tap_pair_affinity pair_um/depth out of range")
    return ["export OT_TAP_PAIR_AFFINITY = 1",
            f"export OT_TAP_PAIR_RADIUS_UM = {radius:g}",
            f"export OT_TAP_PAIR_GROUP = {group}",
            f"export OT_TAP_PAIR_MERGE = {merge}",
            f"export OT_TAP_PAIR_UM = {pair_um:g}",
            f"export OT_TAP_PAIR_DEPTH = {depth}"] + \
        ([f"export OT_TAP_PAIR_OVERFULL_GROW = {grow:g}"] if grow > 0 else []) + \
        (["export OT_TAP_PAIR_CHAINS = 1"] if chains else []) + ring + extra


def tap_relay_cohort_on(t, die=None):
    """C-XTAP-HOLD (S81-XTAP-COHORT 11-26): same-site reset/run relay pairs on two clock taps are a cross-tap FF hold class
    (slice_station__t23 CTS-only screen with the hook on: cross-tap FF hold 4 -> 0, TT WNS +213.9, TNS 0).  Explicit
    clock.tap_relay_cohort true/false in the plan wins on any die; unset = on for the S81 die by exact name (s81_head is not S81)."""
    v = (t.get("clock") or {}).get("tap_relay_cohort")
    if v is not None:
        return v is True
    return str(die or "") == "s81"


def tap_post_merge_exports(t):
    """QC-EVENT-S26 11-11 (COORD 21:46: a near-empty tap "must not be left to padding"): clock.tap_post_merge_min_sinks
    (default absent = off).  After every tap assignment / affinity pass a tap left with 0 < n < min sinks merges WHOLE
    into its nearest tap with >= min sinks, room under the cap and every moved sink within clock.tap_radius_um
    (clock_taps.tcl POST_MIN).  Clock pins only."""
    clock = t.get("clock", {})
    if "tap_post_merge_min_sinks" not in clock:
        return []
    pm = clock["tap_post_merge_min_sinks"]
    if isinstance(pm, bool) or not isinstance(pm, int) or not 1 <= pm <= 1200:
        raise ValueError("clock.tap_post_merge_min_sinks must be an integer in [1, 1200]")
    r = float(clock.get("tap_radius_um", 200.))
    if not 0 < r <= 400:
        raise ValueError("clock.tap_post_merge_min_sinks needs 0 < clock.tap_radius_um <= 400")
    return [f"export OT_TAP_POST_MIN_SINKS = {pm}", f"export OT_TAP_POST_MIN_UM = {r:g}"]


# COORD 11-09 (HBM-CORES-B): HBM kits hang TYPE-SAFE-1 hop lockup latches (u_fl_rst_*) on their capture tap by
# default (clock_taps.tcl OT_HOP_LATCH_CAPTURE_TAP).  Only a latch whose capture tap differs moves; RTL unchanged.
# Other dies stay opt-in until the first HBM sign-off with it.
# COORD 11-09: vsN1's L201 hop latches (u_fl_L201x1_o_*, vsN2 u_fl_L201x2_o_*) are in the default too.  The re-hung
# launch -> latch hop is hold-padded at GRT by construction (grt_pre.tcl HOPLATCH-HOLD, OT_HOP_LATCH_HOLD_PS).
HOP_LATCH_CAPTURE_TAP_DEFAULT = {"hbm": "u_fl_rst_ u_fl_L201x"}


def _hop_latch_capture_tap(P):
    """OT_HOP_LATCH_CAPTURE_TAP value (space-separated regexes) or None.  GEN env OT_HOP_LATCH_CAPTURE_TAP (wave
    item_env, commas for spaces) wins; "0" or "off" = no line.  Else the die default (HBM dies: u_fl_rst_)."""
    env = os.environ.get("OT_HOP_LATCH_CAPTURE_TAP")
    if env is not None:
        v = " ".join(env.replace(",", " ").split())
        return None if v in ("", "0", "off") else v
    name = str(P.die.get("name") or "").lower()
    for pre, v in HOP_LATCH_CAPTURE_TAP_DEFAULT.items():
        if name.startswith(pre):
            return v
    return None


def _hop_latch_re(slot, k):
    """regex of the bound ft hop latch cells u_fl_<slot>_<face>_<k> (bind.py u_fl_{obus}_{k}, obus = <slot>_<face>)"""
    return f"u_fl_{slot}_[^_]+_{int(k)}[^0-9]"


def _hop_latch_tap_cfg(P, tn):
    """HBM-VSN-XTAP-2 11-11 form A': OT_HOP_LATCH_CAPTURE_TAP value = the die default / GEN env (_hop_latch_capture_tap)
    plus the plan's per-hop capture-tap latches of `tn` (schema.ft_hop_latch_tap); None = no line."""
    base = _hop_latch_capture_tap(P)
    tapm = S.ft_hop_latch_tap(P.raw, tn)
    res = [_hop_latch_re(s, k) for s, m in sorted(tapm.items()) for k, v in sorted(m.items()) if v == "capture"]
    toks = base.split() if base else []
    launch = {(s, int(k)) for s, m in tapm.items() for k, v in m.items() if v == "launch"}
    if launch:
        # HBM-VSN-XTAP-2 11-12: a plan "launch" hop wins over a die-default capture regex (e.g. u_fl_L201x): the token
        # that would catch it is replaced, for this type only, by per-hop regexes of every other hop it caught.
        import re as _re
        sample = lambda s, k: f"u_bound.u_fl_{s}_o_{k}/"   # noqa: E731  bound name u_fl_<obus>_<k> (obus <slot>_o)
        keep = []
        for tok in toks:
            if not any(_re.search(tok, sample(s, k)) for s, k in launch):
                keep.append(tok)
                continue
            hops = [(s["name"], k) for s in P.types[tn].get("ft_slots", []) for k in range(int(s.get("stations", 1)) - 1)]
            res += [_hop_latch_re(s, k) for s, k in hops
                    if (s, k) not in launch and _re.search(tok, sample(s, k)) and _hop_latch_re(s, k) not in res]
        toks = keep
    # LOCKUP-STATION-R3: plan clock.zl_lockup.<T>.capture_tap = regexes of lockup latch instance names (internal_stations
    # chains u_fl_<inst>_*, zl_lockup hops) hung on their capture tap, not their launch flop's leaf (clock_taps.tcl)
    zs = zl_lockup_spec(getattr(P, "raw", None), tn) or {}
    for rx in zs.get("capture_tap") or []:
        if rx not in toks and rx not in res:
            toks.append(rx)
    v = " ".join(toks + res)
    return v or None


def _hop_latch_frac_cfg(P, tn):
    """HBM-VSN-XTAP-2 11-11 form A': OT_HOP_LATCH_FRAC_MAP value 're=f ...' (schema.ft_hop_latch_frac); None = none."""
    v = " ".join(f"{_hop_latch_re(s, k)}={float(f):g}" for s, m in sorted(S.ft_hop_latch_frac(P.raw, tn).items())
                 for k, f in sorted(m.items()))
    return v or None


def _tap_cap(t):
    """OT_TAP_MAX_SINKS: the plan's clock.tap_max_sinks, else 3000 (COORD 10-23; applies to grid and added taps);
    density taps default to 1500 (decision 5: ~1000-1500 sinks a tap)."""
    # KIT-OPS-4 11-14 (R-CLOCK-7, COORD): die_gen_env OT_TAP_MAX_SINKS (the gen process env) overrides the plan value, so the kit's
    # config.mk line carries it (the env alone never reached the kit: config.mk assigns the variable itself)
    _e = os.environ.get("OT_TAP_MAX_SINKS", "")
    if _e.isdigit() and int(_e) > 0:
        return int(_e)
    cap = int(t.get("clock", {}).get("tap_max_sinks", 1500 if _density(t) else 3000))
    # TAP-GRID-R2 11-21 (FABLE-VISUAL-0030 cause 5: col_h9_r1 t25/t1/t2 at the 3,000 default cap, median 324): with clock.tap_grid
    # on, no tap carries more than bank_sinks (default 1000) unless clock.tap_max_sinks is lower.  No key: unchanged.
    g = tap_grid_cfg(t)
    return min(cap, int(g["bank_sinks"])) if g else cap


def tap_cascade_exports(t, cfg=()):
    """clock.tap_cap_cascade of a row without tap_grid: true -> 1; an explicit false -> 0, because clock_taps.tcl switches the chains on by itself
    once the kit has a reach (TAP-RADIUS-ROW), and toolplace_lines leaves that 0 alone.  No key: no line."""
    v = (t.get("clock") or {}).get("tap_cap_cascade")
    if v and not tap_grid_cfg(t):
        return ["export OT_TAP_CAP_CASCADE = 1"]
    return ["export OT_TAP_CAP_CASCADE = 0"] if v is False and "export OT_TAP_CAP_CASCADE = 0" not in cfg and not tap_grid_cfg(t) else []


TAP_RADIUS_TAG = "# TAP-RADIUS-ROW: clock.tap_radius_um of the plan row"


def _tap_radius_lines(t):
    """TAP-RADIUS-ROW 12-25: a row with explicit taps that sets clock.tap_radius_um gets it as the reach of the kit's cap pass, with ejection chains
    (they act only on a tap above the cap).  Before, the radius was used for the planned taps only and the kit silently kept half the tap pitch.
    No key: no line.  tap_cap_cascade false keeps the chains off."""
    ck = t.get("clock") or {}
    if ck.get("tap_radius_um") is None:
        return []
    r = float(ck["tap_radius_um"])
    if not (math.isfinite(r) and r > 0):
        raise ValueError(f"clock.tap_radius_um {ck['tap_radius_um']!r}: a positive distance in um")
    if ck.get("tap_mode") not in ("explicit", "grid+explicit"):
        print(f"NOTE clock.tap_radius_um {r:g}: tap_mode {ck.get('tap_mode', 'grid')} takes the reach of the kit's cap pass from the tap pitch, not from this key",
              file=sys.stderr)
        return []
    return [TAP_RADIUS_TAG, f"export OT_TAP_REASSIGN_UM = {r:g}", f"export OT_TAP_CAP_CASCADE = {0 if ck.get('tap_cap_cascade') is False else 1}"]


def _density_cfg(t):
    """config.mk lines of a density kit (none otherwise: defaults unchanged).  The kit's cap pass may move a sink at
    most tap_radius_um further (grid kits: half the pitch); the GRT-RC tap hook (clock.tap_balance_rc, default
    grt_report) runs as POST_GLOBAL_ROUTE."""
    if not _density(t):
        return _tap_radius_lines(t)
    ck = t.get("clock", {})
    mode = ck.get("tap_balance_rc", "grt_report")
    out = [f"export OT_TAP_REASSIGN_UM = {float(ck.get('tap_radius_um', 200.0)):g}"]
    if mode != "placement":     # grt_post.tcl sources tap_balance_grt.tcl when OT_TAP_GRT_MODE is set
        out += [f"export OT_TAP_GRT_MODE = {mode}"]
    return out


RING_FANOUT_TAG = "# OT_CLAND_RING_FANOUT"


def ring_fanout_sdc(P, tn):
    """DIE-QC-97 CLAND-RING-FO (b): set_max_fanout F [current_design] in the kit SDC of a type with landed rings
    (clock.landing_contract) when the plan sets the die bound clock.landing_ring_fanout_max = F > 0, so repair_design
    builds fanout trees on the ring enable / select / reset nets instead of flat placement buffers.  A design rule, not
    a timing exception (sdc_lint ring_fanout).  0 / absent or no landed ring: no line (byte-same kit SDC)."""
    import clock_landings as CL
    f = CL.ring_fanout_max(P.clock)
    opt = (P.clock or {}).get("landing_ring_sdc_max_fanout", False)
    if not isinstance(opt, bool):
        raise ValueError("clock.landing_ring_sdc_max_fanout must be a boolean")
    # pilot 1 (11-10 CTS): repair_design met the line with BUFx2 splits on long quasi-static nets (strap K -> dsel
    # place, 103 ring slew violators on st_ei), so the line is its own opt-in (default off) beside the bound F
    if not f or not opt or not P.types[tn].get("clock", {}).get("landing_contract"):
        return ""
    return (f"{RING_FANOUT_TAG} plan clock.landing_ring_fanout_max {f} (DIE-QC-97): ring nets built as fanout trees\n"
            f"set_max_fanout {f} [current_design]\n")


def mcp_sdc_lines(P, tn):
    """partition_types.<t>.mcp = [{"name","c","from":[register cell globs],"to":[cell globs | "inst/pin*"]}] -> the
    set_multicycle_path commands (one emitter: tools/diecomp/constructs/emit.py).  Key absent: [] (kit unchanged)."""
    rows = P.types[tn].get("mcp")
    if not rows:
        return []
    d = str(Path(__file__).resolve().parents[1] / "diecomp" / "constructs")
    if d not in sys.path:
        sys.path.append(d)
    import emit
    return [x for r in rows for x in emit.mcp_path_lines(r)]


def sdc(P, tn, pins, bit0=frozenset()):
    """kit SDC.  bit0: the ports the kit RTL declares as one-bit vectors [0:0] (kit_bit0_ports); the database names them X[0], so their
    clock get_ports tokens are written X[0] (sdc_bit0; SIGN-S81 1224 class A).  Empty = every port name whole, byte-identical.  Bus ports: IO_BUDGET x T each side (both ends register at the face).  ft slot ports (COORD 10-23 R3,
    hop share): the last station drives its out port over the slot's last L/k segment, so the out port keeps only the
    neighbour's face share (output delay FT_HOP_IN_SHARE x T) and the in port arrives after the upstream partition's
    last segment (input delay (1 - FT_HOP_IN_SHARE) x T) into this side's face-registered station 0."""
    per = t_lib(P.die["period_ps"])
    ib = insertion_binding(P, tn)
    lat = t_lib(ib["tt"])
    io = IO_BUDGET * per
    tw_in, _tw_out = tap_window_io_shift(P, tn)
    note_tap_window_fallback(P, tn)
    import hard_clock_source as HCS
    hard_clocks = HCS.sources(P, tn)
    cks = [n for n, _, _ in clock_pins(P, tn) + core_tap_pins(P, tn)]
    slots = [sv for sv in (s_["name"] for s_ in P.types[tn].get("ft_slots", []))]
    ft_in = " ".join(f"{n}_i[*]" for n in slots)
    ft_out = " ".join(f"{n}_o[*]" for n in slots)
    out = (f"# GENERATED by tools/die_plan/gen.py phys: partition type {tn} of die_plan {P.name}.\n"
           f"# clock taps (R4 grid, one port per tap, local trees): {' '.join(cks)}\n"
           f"create_clock -name clk -period {per:.4f} [get_ports {{{' '.join(cks)}}}]\n"
           f"# neighbour boundary flops run on the bound insertion (TT {ib['tt']:g} ps here; FF {ib['ff']:g} ps via "
           f"the FF-only flow steps; ruling 9.7 / decision 5e): virtual IO clock\n"
           + "".join(f"# PHY-edge clock (plan clock.edge_clocks): synchronous with clk, period {m} x T\n"
                     f"create_clock -name {n} -period {m * per:.4f} [get_ports {n}]\n"
                     for n, _x, _y, m in edge_clock_pins(P, tn)) + edge_clock_latency_tcl(P, tn, "tt") +
           "".join(_SL.hard_clock_source_sdc(row) + "\n" for row in hard_clocks.values()) +
           f"create_clock -name vclk -period {per:.4f}\n"
           f"set_clock_latency -source {lat:.4f} [get_clocks vclk]\n"
           + (f"# plan clock.tap_window (COORD 11:24): die tap-to-tap arrival window {tap_window_ps(P, tn):g} ps on every "
              "real clock port, [-W, 0]; IO delays shifted to keep the seam contract (gen_phys.tap_window_ps)\n"
              + (f"# TAPWIN-1109: W = related-pair budget {tap_window_ps(P, tn):g} ps (die band "
                 f"{tap_window_band_ps(P, tn):g} ps common to every tap, CPPR-credited, checked at die STA)\n"
                 if tap_window_band_ps(P, tn) > tap_window_ps(P, tn) else "")
              + (tap_window_note(P, tn) if tap_window_port_table(P, tn) else "")
              + tap_window_tcl(P, tn, core=False) if tap_window_ps(P, tn) else "") +
           f"# clock uncertainty: sign-off margin policy {_SL.margin_policy()} ({_SL.MARGIN_POLICY_RULE})\n"
           f"set_clock_uncertainty {t_lib(unc_setup_ps()):.4f} -setup [all_clocks]\n"
           f"set_clock_uncertainty {t_lib(unc_hold_ps()):.4f} -hold [all_clocks]\n"
           f"# seam paths: uncertainty counted once per seam (COORD 16:58): {UNC_SPLIT:g} on each partition side\n"
           f"set_clock_uncertainty -from [get_clocks vclk] -to [get_clocks clk] -setup {t_lib(UNC_SPLIT * unc_setup_ps()):.4f}\n"
           f"set_clock_uncertainty -from [get_clocks clk] -to [get_clocks vclk] -setup {t_lib((1 - UNC_SPLIT) * unc_setup_ps()):.4f}\n"
           f"set_clock_uncertainty -from [get_clocks vclk] -to [get_clocks clk] -hold {t_lib(UNC_SPLIT * unc_hold_ps()):.4f}\n"
           f"set_clock_uncertainty -from [get_clocks clk] -to [get_clocks vclk] -hold {t_lib((1 - UNC_SPLIT) * unc_hold_ps()):.4f}\n"
           "set non_clk_in [all_inputs -no_clocks]\n"
           f"set_input_delay -max {io + t_lib(tw_in):.4f} -clock vclk $non_clk_in\n"
           f"set_output_delay -max {io:.4f} -clock vclk [all_outputs]\n")
    source_ports = set()
    if core_tap_rows(P, tn) or edge_clock_latency(P, tn) or tap_offset_table(P, tn):
        out += "# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc\n"
    for n, inst, pin, early, ins in core_tap_rows(P, tn):
        if n in source_ports:
            continue
        source_ports.add(n)
        out += (f"# CP2 early core tap {n} ({inst}/{pin}: internal {ins:g} ps): the spine delivers it {early:g} ps early\n"
                f"set_clock_latency -source -clock clk {t_lib(-early):.4f} [get_ports {n}]\n")
    if source_ports and tap_window_ps(P, tn):
        out += (f"# plan clock.tap_window {tap_window_ps(P, tn):g} ps on the early core taps: early end -(early + W), "
                "late keeps the tap's own early latency\n" + core_tap_window_tcl(P, tn))
    if slots:
        sh = ft_hop_in_share(P)
        spl = plain_seam_split(P, tn)
        ft_in_ps = _ft_in_max_ps(P, (1 - sh) * per)
        s_in, s_out = spl["in"].get(tn, {}), spl["out"].get(tn, {})
        ft_ov = _ft_in_port_ps(P, tn, slots, (1 - sh) * per)   # plan budgets.ft_in_budget_ps (lib units)
        if ft_ov and not s_in and not s_out:
            out += (f"# ft slots: hop share {sh:g} T at the face, the rest is the last station segment; plan "
                    f"budgets.ft_in_budget_ps: per-port registered-sender budget on {len(ft_ov)} input(s)\n"
                    + _ft_delay_lines("input", [f"{n}_i" for n in slots], ft_in_ps, ft_ov,
                                      lambda v: f"{v + t_lib(tw_in):.4f}")
                    + f"set_output_delay -max {sh * per:.4f} -clock vclk [get_ports {{{ft_out}}}]\n")
        elif not s_in and not s_out:
            out += (f"# ft slots: hop share {sh:g} T at the face, the rest is the last station segment\n"
                    f"set_input_delay -max {ft_in_ps + t_lib(tw_in):.4f} -clock vclk [get_ports {{{ft_in}}}]\n"
                    f"set_output_delay -max {sh * per:.4f} -clock vclk [get_ports {{{ft_out}}}]\n")
        else:
            out += (f"# ft slots: hop share {sh:g} T at the face, the rest is the last station segment; plan "
                    f"clock.plain_seam_split (plain-lane input budget event): plain-lane inputs "
                    f"{len(s_in)}, registered plain-lane senders {len(s_out)}\n"
                    + _ft_delay_lines("input", [f"{n}_i" for n in slots], ft_in_ps,
                                      dict(ft_ov, **{k: t_lib(v) for k, v in s_in.items()}),
                                      lambda v: f"{v + t_lib(tw_in):.4f}")
                    + _ft_delay_lines("output", [f"{n}_o" for n in slots], sh * per,
                                      {k: t_lib(v) for k, v in s_out.items()}, lambda v: f"{v:.4f}"))
    # hold (CP1 r6: seam hold -17..-25 ps; the max-only budget above also served as the MIN arrival, so the kit never
    # padded): the neighbour's face flop can launch from the fast end of the insertion window (ins - tol) with a
    # no clk-to-q / wire credit: min input delay hold_in_min_ps (-tol) on every input
    out += (f"set_input_delay -min {t_lib(hold_in_min_ps(P, tn)):.4f} -clock vclk $non_clk_in\n")
    # IO-HOLD option A (opt-in clock.io_hold sender_min): partition-driven inputs take their sender's guaranteed
    # output-min instead; the related tap pair skew is checked at the parent (io_hold_parent.py)
    for v, ports in _group_in_min(input_hold_min(P, tn)):
        out += ((f"# IO-HOLD A: sender guaranteed output-min (+{v:g} ps after vclk)\n" if io_hold_mode(P, tn) != "plan_demand"
                 else f"# HOLD-REPAIR plan_demand: sender guarantee - plan seam hold demand ({v:g} ps vs vclk)\n")
                + f"set_input_delay -min {t_lib(v):.4f} -clock vclk [get_ports {{{' '.join(p + '[*]' for p in ports)}}}]\n")
    out += die_sta_sdc_lines(P, tn, "inputs")
    if root_async_start(P, tn):
        from sdc_lint import root_s2_async_block
        out += "# Whole-die asynchronous reset and START S2 inputs; forwarded controls remain timed.\n"
        out += root_s2_async_block("arst_n", "u_rst_root") + "\n"
        out += root_s2_async_block("start_i", "u_run_root") + "\n"
    elif root_async_reset(P, tn):
        out += "# Sole asynchronous die-root reset CDC (owner reset rule); forwarded reset remains timed.\n"
        out += root_reset_false_path(P, tn) + "\n"
    # CP1-R10 (sdc_lint): explicit min output delay.  Until 10-24 the plain set_output_delay also set the MIN output
    # delay to +IO_BUDGET x T, which waived the sender's half of the seam hold check (hold uncertainty counted 0.5x
    # at kit level).  0 = the neighbour's face flop holds at the budgeted insertion; tightening only.
    out += (f"set_output_delay -min {t_lib(hold_out_min_sdc_ps(P, tn)):.4f} -clock vclk [all_outputs]\n")
    out += die_sta_sdc_lines(P, tn, "outputs")
    import seam_sum                      # clock.seam_sum: one time per seam for both sides; absent: nothing
    out += seam_sum.sdc_lines(P, tn)
    import reset_tree as RT
    fp = RT.pad_false_path_pins(P, tn)
    if fp:
        # PATH-KV-POR 10-25 (CLOCK-RESET amendment): the reset ROOT type of a die reset pad plan: arst_n IS the raw pad.
        # Its only false paths end at the root synchroniser's async pin and the declared PLL analog pin; everything
        # downstream (rst_por_n, the lock qualifier, the wavefront relays) is timed (recovery / removal, data).
        out += ("# die reset pad (reset_tree.pad_false_path_pins): raw pad -> u_rst_root async + PLL analog pin only\n"
                f"set_false_path -from [get_ports arst_n] -to [get_pins {{{' '.join(fp)}}}]\n")
    straps = logical_strap_names(P.types[tn])
    if straps:
        out += ("# OWNER 10-25 option B: declared quasi-static inputs tied at the parent\n"
                f"set_false_path -from [get_ports {{{' '.join(straps)}}}]\n")
    cfp = const_false_path_pins(P.types[tn])
    if cfp:
        out += ("# KV-IDSTRAP 11-30: hard-core ID pins proven constant-driven (const_id_legs.py), quasi-static\n"
                f"set_false_path -through [get_pins {{{' '.join(cfp)}}}]\n")
    out += (f"set_load {IO_LOAD_FF / LIB_CAP_UNIT_FF:g} [all_outputs]\n"
            "set_driving_cell -lib_cell BUFx4_ASAP7_75t_R -pin Y $non_clk_in\n")
    out += edge_cdc_sdc(P, tn)
    if P.types[tn].get("clock", {}).get("landing_contract"):
        import landing_contract as LC
        out = LC.sdc(P, tn, out)
    out += ring_fanout_sdc(P, tn)
    ml = mcp_sdc_lines(P, tn)            # AUTOLOOP MCP (opt-in partition_types.<t>.mcp); absent: nothing
    if ml:
        out += ("# AUTOLOOP MCP: multicycle access, emitted by tools/diecomp/constructs/emit.py from the plan's mcp rows\n"
                + "\n".join(ml) + "\n")
    import pad_clock as PC
    import sdc_bit0
    out = PC.sdc(P, tn, out)
    bad = seam_sum.check_sdc(P, tn, out)
    if bad:
        raise ValueError("clock.seam_sum: the finished constraints do not hold the seam table: " + "; ".join(bad[:10]))
    return sdc_bit0.bit0_get_ports(out, frozenset(bit0) & clock_port_names(P, tn))


def clock_port_names(P, tn):
    """every port the SDC names as a clock source / forwarded clock: taps, core taps, PHY-edge clocks, landing clock pins, pad clocks."""
    names = {n for n, _x, _y in clock_pins(P, tn) + core_tap_pins(P, tn)} | {n for n, _x, _y, _m in edge_clock_pins(P, tn)}
    names |= {p["name"] for p in P.types[tn].get("clock", {}).get("landing_contract", {}).get("pins", []) if p.get("kind") == "clock"}
    import pad_clock as PC
    return frozenset(names | {p["name"] for p in PC.pins(P, tn)})


def kit_bit0_ports(kd, t):
    """one-bit vector ports ([0:0]) of the staged kit top module (landing_contract.bit0_ports); none when the kit has no staged top."""
    import landing_contract as LC
    f = Path(kd) / "rtl" / f"{t['module']}.sv"
    return LC.bit0_ports(f.read_text()) if f.is_file() else frozenset()




def content_physical_identity(c):
    """Optional kit-only physical specialization; logical bind identity remains unchanged."""
    inst, master = c.get("physical_inst"), c.get("physical_master")
    if (inst is None) != (master is None):
        raise ValueError(f"content {c['inst']}: physical_inst and physical_master must be declared together")
    if inst is not None and (not inst or not master):
        raise ValueError(f"content {c['inst']}: empty physical specialization identity")
    return (inst, master) if inst is not None else (c["inst"], c["module"])


_VIEW_LEF = {}


def pinband_macros(P, tn, macros, root=None, check_only=False):
    """PINBAND-1 11-06 (COORD 17:4x, QC-A0C-B6 class, default-on): a placed hard child whose signal M5 pin row lies
    under the partition top-grid M6 PG band (PDN) gets no via up without a VDD/VSS short.  Each such child moves in y
    by the smallest grid-keeping row multiple that clears every row (tools/die_plan/pinband_site.py: inside the kit
    core, gaps to the other macros kept).  Check only (report, no move) for a fully_fixed_macros type, a bump-port
    kit and the macros of a PHY PG domain; OT_PINBAND_SITE=0 = check only everywhere.  -> (macros, report | None)"""
    if not macros:
        return macros, None
    import pinband_site as PBS
    t = P.types[tn]
    base = Path(root) if root else view_root()
    fixed = {i for d in phy_pg_domains(P, tn) for i in d[4]}
    lefs, kids, keep = {}, [], []
    for inst, mod, lef, lib, x, y, o in macros:
        f = _CR.resolve(lef, base) if lef else None
        if not f or not Path(f).is_file():
            continue
        lefs[mod] = Path(f)
        if inst in fixed:
            keep.append(inst)
        kids.append(dict(inst=inst, master=mod, orient=o, x=x, y=y))
    core = kit_core_area(t)
    move = PBS.enabled() and not check_only and not t.get("fully_fixed_macros")
    mv = [k for k in kids if k["inst"] not in keep]
    others = []
    for k in kids:
        if k["inst"] in keep:
            b = PBS.macro_body(lefs[k["master"]].read_text(errors="replace"), k["master"])
            if b:
                kw, kh = PBS.pin_rows(b)[:2]
                others.append((k["x"], k["y"], k["x"] + kw, k["y"] + kh))
    rep = PBS.site(mv, PDN, core, lambda m: lefs[m].read_text(errors="replace"), others=others, move=move)
    rep_fixed = PBS.site([dict(k) for k in kids if k["inst"] in keep], PDN, core,
                         lambda m: lefs[m].read_text(errors="replace"), move=False) if keep else None
    if rep_fixed:
        rep["refused"] += [dict(r, why="PHY PG domain macro (check only)") for r in rep_fixed["refused"]]
        rep["checked"] += rep_fixed["checked"]
    ny = {k["inst"]: k["y"] for k in mv}
    return [(i, m, l, b, x, ny.get(i, y), o) for i, m, l, b, x, y, o in macros], rep


MACRO_HALO_PROC = """proc ot_macro_halo {name h_um} {
  set b [ord::get_db_block]; set u [[ord::get_db_tech] getDbUnitsPerMicron]; set ca [$b getCoreArea]
  set i [$b findInst $name]
  if {$i eq "NULL"} {error "OT_MACRO_HALO no instance $name"}
  set q [$i getBBox]; set h [expr {round($h_um*$u)}]
  set x0 [$q xMin]; set y0 [$q yMin]; set x1 [$q xMax]; set y1 [$q yMax]
  set n 0
  foreach r [list [list [expr {$x0-$h}] [expr {$y0-$h}] [expr {$x1+$h}] $y0] [list [expr {$x0-$h}] $y1 [expr {$x1+$h}] [expr {$y1+$h}]] \\
                  [list [expr {$x0-$h}] $y0 $x0 $y1] [list $x1 $y0 [expr {$x1+$h}] $y1]] {
    lassign $r a c d e
    set a [expr {max($a,[$ca xMin])}]; set c [expr {max($c,[$ca yMin])}]; set d [expr {min($d,[$ca xMax])}]; set e [expr {min($e,[$ca yMax])}]
    if {$d > $a && $e > $c} {odb::dbBlockage_create $b $a $c $d $e; incr n}
  }
  puts "OT_MACRO_HALO $name ${h_um}um placement blockages $n"
}"""


def macro_rows_halo_cfg(t):
    """partition_types.<t>.macro_rows_halo_um [x, y] (um): ORFS MACRO_ROWS_HALO_X/Y of this kit (tapcell cut_rows keep-off
    round macros; asap7 default 2 2).  QC-R3-PHYSB-F 11-30: a hard-wrapper kit whose only cell area is a thin strip beside
    the macro loses half its rows to the default (phy_serdes_b: 7 rows, 14 at 0.27).  Absent = byte-identical kit."""
    h = t.get("macro_rows_halo_um")
    if h is None:
        return []
    return [f"export MACRO_ROWS_HALO_X = {float(h[0]):g}", f"export MACRO_ROWS_HALO_Y = {float(h[1]):g}"]


def macro_halo_ring(t):
    """True when a hard core of the type carries halo_um > 0: the kit then re-cuts the rings round fixed cells POST_TAPCELL
    (macro_halo_carve.tcl; a ring over an endcap / tapcell is DPL-0004 at 3_5)."""
    return any(float(c.get("halo_um") or 0.0) > 0 for c in t.get("hard_cores", []))


def macro_halo_lines(t, placed):
    """HALO-1 (S81-GEOM-OPUS 11-18, col_h9_r0_p6 DRT): hard_cores[].halo_um > 0 -> a permanent placement-blockage ring of
    that width round the placed macro (clipped to the core area), written after place_macro.  The p6 kit (MACRO_PLACE_HALO
    0, no halos) ended detailed route at 25 M5 shorts, all inside hard-core OBS 3-12 um from an edge (u_u_cf 21, u_u_t0 4):
    repair buffers sat 2-3 um outside the macro edge, so their N-S crossings dropped vias inside the edge gcells.  The ring
    keeps standard cells off the edge strip, so the descent lands outside the OBS.  No key = byte-identical kit."""
    halo = {}
    for c in t.get("hard_cores", []):
        h = float(c.get("halo_um") or 0.0)
        if h > 0:
            pinst = content_physical_identity(c)[0] if ("physical_inst" in c or "physical_master" in c) else c["inst"]
            halo[pinst] = h
    rows = [q for q in placed if q["inst"] in halo]
    miss = sorted(set(halo) - {q["inst"] for q in rows})
    if miss:                                   # fail closed: a halo row that names no placed macro is a plan error
        raise ValueError(f"HALO-1: hard_cores halo_um on {miss} matches no placed macro ({len(placed)} placed)")
    if not rows:
        return []
    return ["# HALO-1: hard_cores[].halo_um placement-blockage rings", MACRO_HALO_PROC,
            *[f"ot_macro_halo {{{q['inst_db']}}} {halo[q['inst']]:g}" for q in rows]]


def type_macros(P, tn, root=None):
    """content macros of a type the kit must place (COORD 10-23): hard_cores[] and contents[] that carry a hardened
    view (lef).  [(inst, module, lef, lib, x, y, orient)], type frame, origin + track offset.  A macro view without a
    placement is an error: G3 of a kit whose SRAM / ROM / cores float is meaningless. Resolve views from the same
    design root the kit uses to stage them, including when the generator runs from a separate tools bundle."""
    t = P.types[tn]
    out = []
    base = Path(root).absolute() if root else view_root()

    def resolve(path):
        return _CR.resolve(path, base)

    def own_lef(c):
        # KW6-CODE 11-04: a lib with a view_lef receipt carries its signed view's LEF; the plan entry stays (no block key change)
        k = (base, c["lef"], c.get("lib"))
        if k not in _VIEW_LEF:
            import view_lef as VL
            import lef_override as LO
            import porous_views as PV
            # POROUS-ALL-1 11-10 (OWNER): opt-in real-shape child abstract (gen env OT_POROUS_VIEWS); unset = unchanged
            lef = VL.view_lef_for(c["lef"], c.get("lib"), resolve)
            _VIEW_LEF[k] = PV.select(LO.select(lef, resolve), resolve)
        return _VIEW_LEF[k]
    import core_view_sha as _CVS      # KIT-OPS-6 11-14 (TYPE-HDEPC): the signed view, by sha (OT_SIGNED_VIEW_SHA table / plan lib_sha256, lef_sha256)
    _exp = _CVS.load_expected()
    for c in t.get("hard_cores", []):
        if not c.get("lef"):
            continue
        _CVS.gate(c, resolve, _exp)
        ox, oy = c.get("track_offset_um", [0.0, 0.0])
        # DIE-KV-49 10-31: optional kit-only physical identity (content_physical_identity form); default unchanged
        pinst, pmaster = content_physical_identity(c) if ("physical_inst" in c or "physical_master" in c) else \
            (c["inst"], c.get("module", c["inst"]))
        out.append((pinst, pmaster, own_lef(c), c.get("lib"), c["origin_um"][0] + ox,
                    c["origin_um"][1] + oy, c.get("orient", "R0")))
    cores = {c["inst"] for c in t.get("hard_cores", [])}
    for c in t.get("contents", []):
        # S81-SERDES-PHY-1 10-31 (opt-in): one logical content placed as several hard leaves of the bound netlist
        for q in c.get("physical_parts", []) or []:
            out.append((q["physical_inst"], q["physical_master"], own_lef(q), q.get("lib"), q["origin_um"][0],
                        q["origin_um"][1], q.get("orient", "R0")))
        if not c.get("lef") or c["inst"] in cores:
            continue
        if "origin_um" not in c:
            raise ValueError(f"type {tn}: macro content {c['inst']} ({c['module']}) has a lef but no origin_um")
        physical_inst, physical_master = content_physical_identity(c)
        out.append((physical_inst, physical_master, own_lef(c), c.get("lib"), c["origin_um"][0], c["origin_um"][1],
                    c.get("orient", "R0")))
    return out


PHY_PG_NOTCH_SITE_UM = 0.054   # ASAP7 placement site width: the notched region edge sits on a site boundary
PHY_PG_NOTCH_ROW_UM = 0.27     # ASAP7 row height: the south-notched region edge sits on a row boundary


def phy_pg_west_notch(t, tn, name, rt, mac_x0, mac_y0=()):
    """S81-RCK-3 11-06 (COORD 09:41 class form for the S81 serdes types; opt-in type key phy_pg_west_notch_um = halo):
    the type's PHY supply region (no core cells) starts at its westmost macro edge minus the halo (floored to the site
    grid) instead of the partition edge.  The strip west of the PMA macros then takes core cells, so the clock drivers
    of the PMA clock pins (pma_rck / ck at the macro west end) land next to them instead of 401/412 um away below the
    region.  The region still covers every macro; die.pg.domains (die mesh, bumps) is unchanged.  Key absent = unchanged.
    S81-RCK-3 11-06 (pilots serdes__t4 vA/vB): phy_pg_south_notch_um = halo does the same for the south edge (lowest
    macro edge minus the halo, floored to the row grid).  vA (west notch only, region bottom 681.372) failed post-CTS GRT
    with 30859 overflow, all of it at x 1200-1500 / y 500-700: the 19-um channel between the decoder SRAMs (top 662.1)
    and the region; vB (region bottom 948.24 = PMA bottom - 4.32) routed GRT with 0 overflow."""
    rt = list(rt)
    halo = t.get("phy_pg_west_notch_um")
    if halo is not None and mac_x0:
        x = round(math.floor(round((min(mac_x0) - float(halo)) / PHY_PG_NOTCH_SITE_UM, 6)) * PHY_PG_NOTCH_SITE_UM, 4) + 0.0
        rt[0] = max(rt[0], x)
    halo = t.get("phy_pg_south_notch_um")
    if halo is not None and mac_y0:
        y = round(math.floor(round((min(mac_y0) - float(halo)) / PHY_PG_NOTCH_ROW_UM, 6)) * PHY_PG_NOTCH_ROW_UM, 4) + 0.0
        rt[1] = max(rt[1], y)
    return rt


def pg_placed_blocks(t):
    """The placed blocks a PHY PG domain is judged by (phy_pg_domains; tools/die_plan/fit_phy_pg_domains.py).

    S81-SERDES-PHY-1 10-31: a content with physical_parts is judged by its placed parts, not its logical lot.
    DIE-HBM-90-TSTRAP 11-07: a content that is the parent of SPLIT sub-cores (hard_cores with physical_inst
    <inst>.u_fcore.<...> or sub_core_parent <inst>; HBM-BIND-3 / DIE-QC-75, the parent design is wires-only glue around
    its subs) is judged by those hard sub-cores, which are in hard_cores themselves; the glue has no macro view of its
    own (HBM ot_pdie_serdes u_lk_* over chn/rx/tx).  A content without such sub-cores is unchanged.
    """
    hard = t.get("hard_cores", []) or []
    parents = {h["sub_core_parent"] for h in hard if h.get("sub_core_parent")}
    parents |= {str(h.get("physical_inst")).split(".u_fcore.")[0] for h in hard if ".u_fcore." in str(h.get("physical_inst") or "")}
    placed = []
    glue = [c for c in t.get("contents", []) if c.get("inst") in parents and not c.get("lef")]
    for c in t.get("contents", []) + hard:
        if any(c is g for g in glue):
            continue
        placed += ([dict(q, inst=q["physical_inst"]) for q in c["physical_parts"]]
                   if c.get("physical_parts") else [c])
    return placed


def phy_pg_clip(t, tn, name, rt, mac_box):
    """S81-TYPES-6 11-07 (COORD 23:0x (2) choice (a), class PHY-REGION-CLOCK-ENTRY; opt-in type key phy_pg_clip_um =
    PG landing margin): for a PHY domain modelled with macros, the hard placement blockage and the voltage region are
    clipped to the bounding box of the domain's PHY macros grown by the margin (snapped outward to the site / row grid)
    on all four sides, inside the die domain rect.  The VDDPHY M6/M7 straps (and the M7 pins the die M8/M9 VDDPHY mesh
    lands on) stay over the macros; core rows and the clock leaf then reach the macro clock/data pins from every side
    instead of from below a region that spans the partition.  Composes with the west/south notch keys (the tighter edge
    wins).  Key absent, or a domain without macros (phy_pg_offmodel) = unchanged."""
    m = t.get("phy_pg_clip_um")
    if m is None or not mac_box:
        return list(rt)
    m = float(m)
    st, rw = PHY_PG_NOTCH_SITE_UM, PHY_PG_NOTCH_ROW_UM
    x0 = round(math.floor(round((min(b[0] for b in mac_box) - m) / st, 6)) * st, 4) + 0.0
    y0 = round(math.floor(round((min(b[1] for b in mac_box) - m) / rw, 6)) * rw, 4) + 0.0
    x1 = round(math.ceil(round((max(b[2] for b in mac_box) + m) / st, 6)) * st, 4) + 0.0
    y1 = round(math.ceil(round((max(b[3] for b in mac_box) + m) / rw, 6)) * rw, 4) + 0.0
    return [max(rt[0], x0), max(rt[1], y0), min(rt[2], x1), min(rt[3], y1)]


def phy_pg_domains(P, tn):
    """PATH-KV-SYSC 10-25 (OWNER decision 7, PHY PG hook): the die.pg.domains that fall inside partition type tn, as
    [(name, power_net, ground_net, rect_type_um, [macro inst fully inside])].  Identical for every instance (a hardened
    type cannot carry per-instance supply variants); empty for every type without a PHY domain (kits unchanged).
    DIE-HEAD-5 opt-in: a type with "phy_pg_offmodel" (a non-empty note: the PHY body is not part of the partition view,
    e.g. the s81_head analog PMA behind the type pads) may hold a domain with no macro; the region then gets its VDDPHY
    straps/pins and the hard placement blockage only (no macro grid).  Default (key absent) unchanged: fail closed.
    S81-PHYPG-1 11-15 (FABLE-TRIAGE-S81 7.4, opt-in type key phy_pg_macros = [placed block names]): the domain is defined by
    its declared members, not by whatever block lies inside the die domain rect.  Only the listed blocks seed the region (macro
    list, notch / clip box, straddle test).  ValueError if a listed name is not found inside the die rect, or if an unlisted
    placed block overlaps the FINAL region (a core-supply block must not sit on the VDDPHY grid / hard blockage).  Key absent =
    every placed block in the die rect is a PHY macro (unchanged)."""
    doms = P.die.get("pg", {}).get("domains", []) or []
    if not doms:
        return []
    insts = [n for n, p in P.parts.items() if p["type"] == tn]
    t = P.types[tn]
    listed = t.get("phy_pg_macros")
    per = []
    for inst in insts:
        a = P.rect(inst)
        got = []
        found = set()
        for d in doms:
            b = d["rect_um"]
            r = [max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])]
            if r[0] >= r[2] - 1e-6 or r[1] >= r[3] - 1e-6:   # DIE-HEAD-5: abutting neighbour domain (float sliver)
                continue
            u, v = P.to_type(inst, r[:2]), P.to_type(inst, r[2:])
            # S81-SERDES-PHY-3 10-31: + 0.0 folds a mirrored instance's -0.0 into 0.0 (serdes__t14 lk_EN3 MY gave -0.0 and
            # failed the per-instance identity below on the sign of zero alone)
            rt = [round(min(u[0], v[0]), 4) + 0.0, round(min(u[1], v[1]), 4) + 0.0, round(max(u[0], v[0]), 4) + 0.0,
                  round(max(u[1], v[1]), 4) + 0.0]
            if t.get("phy_pg_floor_um") is not None:   # HEAD-99 rp21z19: PHY region floor raised to this type y; macros below it are CORE macros
                rt[1] = max(rt[1], float(t["phy_pg_floor_um"]))
                if rt[1] >= rt[3] - 1e-6: continue
            mac, mac_x0, mac_y0, mac_box = [], [], [], []
            placed = pg_placed_blocks(t)
            for c in placed:
                if "origin_um" not in c or "outline_um" not in c:
                    continue
                x0, y0 = c["origin_um"]
                cw, ch = c["outline_um"]
                if c.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
                    cw, ch = ch, cw
                box = [x0, y0, x0 + cw, y0 + ch]
                ov = box[0] < rt[2] and box[2] > rt[0] and box[1] < rt[3] and box[3] > rt[1]
                if not ov:
                    continue
                if listed is not None and c["inst"] not in listed and content_physical_identity(c)[0] not in listed:
                    continue                     # phy_pg_macros: core supply, judged against the final region below
                if listed is not None:
                    found |= {c["inst"], content_physical_identity(c)[0]}
                if not (box[0] >= rt[0] and box[1] >= rt[1] and box[2] <= rt[2] and box[3] <= rt[3]):
                    raise ValueError(f"type {tn}: macro {c['inst']} straddles PG domain {d['name']} {rt}")
                mac.append(content_physical_identity(c)[0] if "physical_inst" in c or "physical_master" in c else c["inst"])
                mac_x0.append(box[0])
                mac_y0.append(box[1])
                mac_box.append(box)
            if not mac and not t.get("phy_pg_offmodel"):
                raise ValueError(f"type {tn}: PG domain {d['name']} holds no macro (a PHY domain powers its PHY macro)")
            rt = phy_pg_west_notch(t, tn, d["name"], rt, mac_x0, mac_y0)
            rt = phy_pg_clip(t, tn, d["name"], rt, mac_box)
            if listed is not None:
                for c in placed:
                    if "origin_um" not in c or "outline_um" not in c:
                        continue
                    if c["inst"] in listed or content_physical_identity(c)[0] in listed:
                        continue
                    x0, y0 = c["origin_um"]
                    cw, ch = c["outline_um"]
                    if c.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
                        cw, ch = ch, cw
                    if x0 < rt[2] and x0 + cw > rt[0] and y0 < rt[3] and y0 + ch > rt[1]:
                        raise ValueError(f"type {tn}: core macro {content_physical_identity(c)[0]} inside PHY PG region "
                                         f"{d['name']} {rt} (phy_pg_macros lists only its PHY macros)")
            got.append((d["name"], d["nets"][0], d["nets"][1], rt, sorted(mac)))
        if listed is not None and not set(listed) <= found:
            raise ValueError(f"type {tn}: phy_pg_macros {sorted(set(listed) - found)} not found inside a die PG domain rect")
        per.append(got)
    # DIE-HEAD-5: compare supply/geometry/macros, not the per-instance domain name (die.pg.domains names one per window)
    if any(json.dumps([x[1:] for x in g]) != json.dumps([x[1:] for x in per[0]]) for g in per):
        raise ValueError(f"type {tn}: per-instance PHY PG domains differ; cannot harden one type for them")
    return per[0]


def _tcl_re(s):
    return re.sub(r"([.\[\]()*+?^$|\\])", r"\\\1", s)


def die_islands_tcl(P, tn):
    """Reserve the accepted die clock driver islands in the actual tile placement.

    This does not move the tile clock ports, change tap assignment or rebuild the
    die mesh. The same union of island rectangles is hardened for each type.
    """
    t = P.types[tn]
    rects = t.get("clock", {}).get("die_islands_um", [])
    if not rects:
        return ""
    w, h = t["outline_um"]
    for x0, y0, x1, y1 in rects:
        if not (0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h):
            raise ValueError(f"{tn}: die clock island outside outline or empty: {[x0, y0, x1, y1]}")
    lines = ["# Generated physical reservation for accepted die clock driver islands.", "uplevel #0 {",
             "set di_b [ord::get_db_block]", "set di_u [[ord::get_db_tech] getDbUnitsPerMicron]",
             "source /work/keepout_phys.tcl", "set di_rects {}",
             "set di_count 0; set di_area 0.0; set di_rows 0"]
    for x0, y0, x1, y1 in rects:
        lines += [f"set di_x0 [expr {{round({x0:g}*$di_u)}}]; set di_y0 [expr {{round({y0:g}*$di_u)}}]",
                  f"set di_x1 [expr {{round({x1:g}*$di_u)}}]; set di_y1 [expr {{round({y1:g}*$di_u)}}]",
                  "odb::dbBlockage_create $di_b $di_x0 $di_y0 $di_x1 $di_y1",
                  "lappend di_rects [list $di_x0 $di_y0 $di_x1 $di_y1]", "incr di_count",
                  "set di_area [expr {$di_area + ($di_x1-$di_x0)*($di_y1-$di_y0)/double($di_u*$di_u)}]",
                  "foreach di_r [$di_b getRows] {",
                  "  set di_box [$di_r getBBox]",
                  "  if {[$di_box xMin]<$di_x1 && [$di_box xMax]>$di_x0 && [$di_box yMin]<$di_y1 && [$di_box yMax]>$di_y0} { incr di_rows }",
                  "}"]
    lines += ['ot_clear_keepout_physical $di_b $di_rects die_clock_islands', 'puts "OT_DIE_ISLANDS blockages=$di_count rectangle_area_sum_um2=$di_area row_intersections=$di_rows"', "}"]
    return "\n".join(lines) + "\n"


# KV-PC-DELTA-1115: channel_keepout = a GPL-only placement blockage over a routing channel between hard cores (no std cell
# or repeater there; the pins on the channel edge are reached from outside it), GPL-only like landing_ring_bank (FIRM landing cells in the channel are placed first; released before DPL)
RESERVED_KINDS = ("die_clock_tree", "landing_ring_bank", "channel_keepout")


def route_layer_names(spec):
    """'M1-M7' | ['M1','M2'] -> ['M1', ..., 'M7']"""
    if isinstance(spec, str) and "-" in spec:
        a, b = spec.split("-")
        return [f"M{i}" for i in range(int(a[1:]), int(b[1:]) + 1)]
    return [spec] if isinstance(spec, str) else list(spec)


# CLKSITE-TAP-ESCAPE-1117 (FABLE-FIX-HEAD-SD9F; hd_serdes sd9f 19 M7 Short + 9 M2 Metal Spacing, hd_host_e he12h drc2 same class):
# (1) the type's own interior clock tap pin (M7 BPIN at the die clock-tree cell) sits INSIDE a route-obstructed reserved site,
#     so the M7 obstruction covered the pin and its only exit (DRT shorted through it or detoured over die-reserved M8).  The
#     pin-layer obstruction is emitted as pieces that leave a full-height escape column (pin metal + TAP_ESCAPE_CLEAR_UM each
#     side; M7 is vertical, so the tap wire leaves the site N or S on the pin's own track).
# (2) a std cell abutting the E/W edge of a route-obstructed site has no legal M2 pin access (M2 is horizontal; its via
#     enclosure ends inside the obstruction spacing).  The hard PLACEMENT blockage of such a site is padded SITE_EDGE_PAD_SITES
#     placement sites E and W; the routing obstruction stays the plan rectangle (the die cell keeps the whole site).
# Both proven on the sd9f ECO DB (column carve 0.10 + 3-site pad: DRT 0 violations).  Per-site opt-outs: "tap_escape": false,
# "edge_pad_sites": 0.  A site without route_layers or without a tap pin on an obstructed layer emits the same bytes as before.
TAP_ESCAPE_CLEAR_UM = 0.10
# FLOW-CLKGRT-R2 11-23 (CODEX GRT-0273 07:27): 0.10 leaves a 0.232 um M7 column; GRT (0.57 um gcells) has no capacity for the
# tap's NDR stub there, so the clock-only route phase drops CTS_NDR_0 on the tap port net (HEAD lep0N_w R9 clk_t1/t7/t37, KV
# pc_v3 clk_t18/24/29/32, pc_v1 18 ports).  HEAD R9 4_cts.odb clock-only phase: clear 0.10 -> 4 drops, 0.30 -> 1 (clk: a
# zero-capacity V edge below the site, separate), 0.60 / 1.00 -> 1.  Gen env OT_TAP_ESCAPE_CLEAR_UM=<um> (0.05..2) opts in;
# unset = 0.10, same bytes as before.
def tap_escape_clear_um():
    v = os.environ.get("OT_TAP_ESCAPE_CLEAR_UM", "").strip()
    if not v:
        return TAP_ESCAPE_CLEAR_UM
    try:
        f = float(v)
    except ValueError:
        raise SystemExit(f"OT_TAP_ESCAPE_CLEAR_UM={v!r}: a number in um (0.05..2)")
    if not 0.05 <= f <= 2.0:
        raise SystemExit(f"OT_TAP_ESCAPE_CLEAR_UM={v!r}: outside 0.05..2 um")
    return f


SITE_EDGE_PAD_SITES = 3
PLACE_SITE_W_UM = 0.054


def _um_exact(v):
    """Derived coordinate (escape column edge, padded blockage edge) at 0.1 nm; plan rectangles keep the legacy :g bytes."""
    return f"{round(v, 4):.4f}".rstrip("0").rstrip(".")


def tap_escape_pieces(rect, pins):
    """rect (x0,y0,x1,y1) minus the full-height escape columns of pins [(xlo, ylo, xhi, yhi)] that overlap it ->
    (pieces, n_columns).  No overlapping pin -> ([rect], 0)."""
    x0, y0, x1, y1 = rect
    clr = tap_escape_clear_um()
    cols = sorted((max(x0, a - clr), min(x1, c + clr))
                  for a, b, c, d in pins if a < x1 and x0 < c and b < y1 and y0 < d)
    if not cols:
        return [rect], 0
    merged = [list(cols[0])]
    for a, c in cols[1:]:
        if a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], c)
        else:
            merged.append([a, c])
    pieces, x = [], x0
    for a, c in merged:
        if a - x > 1e-9:
            pieces.append((x, y0, a, y1))
        x = c
    if x1 - x > 1e-9:
        pieces.append((x, y0, x1, y1))
    return pieces, len(merged)


# CLKSITE-SPLIT-1120 (FABLE-PD-KV-2300 B3, k12 proof): a merged die_clock_tree row obstructed M1-M7 over its WHOLE rect, so
# a long merged row (KV hgi_v1: 27 rects > 10 um, up to 268 x 1.3 um) was a full-stack wall across the type's channels
# (k12: 3,869 GRT overflow under one 33 x 5 um rect in the middle gap).  A split row keeps the whole rect as the placement
# blockage and its route_layers (M1-M2: the die cell's pin access) obstruction, and adds "stack_layers" (M3-M7) obstructions
# only over "stack_um": one window per die clock cell (cell body + margin, from the tree), where the cell's via stack to M8
# rises.  die_trial cuts the die abstract the same way (M1-M2 holes = rect, M3-M7 holes = stack windows).
def stack_rects(tn, r):
    """validated [(x0, y0, x1, y1)] stack windows of a die_clock_tree row ([] for a classic row)"""
    st = r.get("stack_um") or []
    if not st:
        if r.get("stack_layers"):
            raise ValueError(f"{tn}: reserved site stack_layers without stack_um: {r['rect_um']}")
        return []
    if not r.get("stack_layers") or not r.get("route_layers"):
        raise ValueError(f"{tn}: reserved site stack_um needs route_layers and stack_layers: {r['rect_um']}")
    lo, hi = set(route_layer_names(r["route_layers"])), set(route_layer_names(r["stack_layers"]))
    if lo & hi:
        raise ValueError(f"{tn}: reserved site route_layers and stack_layers overlap: {sorted(lo & hi)}")
    x0, y0, x1, y1 = r["rect_um"]
    out = []
    for s in st:
        a, b, c, d = (float(v) for v in s)
        if not (x0 - 1e-6 <= a < c <= x1 + 1e-6 and y0 - 1e-6 <= b < d <= y1 + 1e-6):
            raise ValueError(f"{tn}: reserved site stack window {list(s)} outside its rect {r['rect_um']}")
        out.append((a, b, c, d))
    return out


# FLOW-GRT-RESID 11-21 (COORD, OPUS-FIX-HEAD-SERDES-R4: hd_serdes sdr2c, all 1,263 reserved obstructions off the track grid, DRT-0255 on the one free M4 track below a column):
# the site rectangle is a cell window grown by --margin-um 0.25, so its edges fall anywhere between tracks and leave a sliver track partly under the obstruction.
# Outer edges of a reserved rect snap OUTWARD to the lattice midway between tracks (every track is then fully covered or fully free): layer -> (pitch, track
# offset), the plan make_tracks of tools/die_plan/gen.py.  M1 / M2 stay (cell-internal, M2 rows irregular); escape-column edges are interior and are not touched.
RESERVED_TRACKS = {"M3": (0.036, 0.009), "M4": (0.048, 0.024), "M5": (0.048, 0.024), "M6": (0.064, 0.032), "M7": (0.064, 0.032), "M8": (0.08, 0.04), "M9": (0.08, 0.04)}


def snap_out(v, layer, hi):
    """v (um) snapped outward (down for a low edge, up for a high edge) to the lattice off + (k + 1/2) * pitch of the layer's tracks; no table entry keeps v"""
    import math
    if layer not in RESERVED_TRACKS:
        return v
    pitch, off = RESERVED_TRACKS[layer]
    k = (v - off) / pitch - 0.5
    k = math.ceil(k - 1e-9) if hi else math.floor(k + 1e-9)
    return round(off + (k + 0.5) * pitch, 6)


def route_obstruction_lines(items, pins_by_layer=None, snap=False):
    """CLKSITE-RESERVE-1115: M1-M7 routing obstructions over the reserved die clock-tree cell sites, so the type's own
    routing keeps the site metal-free (the die cell's M1 pins and via stack to M8 need it).  items [(rect, [layers])] or
    [(rect, [layers], tap_escape)].  pins_by_layer {layer: [(xlo, ylo, xhi, yhi)]}: the type's own interior tap pins;
    CLKSITE-TAP-ESCAPE-1117 leaves an escape column over each on its own layer."""
    out, n, ncol = [], 0, 0
    for it in items:
        (x0, y0, x1, y1), lays = it[0], it[1]
        escape = it[2] if len(it) > 2 else True
        for ln in lays:
            pieces, k = tap_escape_pieces((x0, y0, x1, y1), (pins_by_layer or {}).get(ln, []) if escape else [])
            ncol += k
            for a, b, c, d in pieces:
                # site edges keep the legacy :g bytes (same edge as the other layers); only column edges are derived
                if snap:      # outer edges to the track lattice
                    a, b, c, d = (snap_out(a, ln, False) if a == x0 else a, snap_out(b, ln, False) if b == y0 else b,
                                  snap_out(c, ln, True) if c == x1 else c, snap_out(d, ln, True) if d == y1 else d)
                    a, b, c, d = (_um_exact(v) for v in (a, b, c, d))
                else:
                    a, b, c, d = (f"{v:g}" if v in (x0, y0, x1, y1) else _um_exact(v) for v in (a, b, c, d))
                q = f"[expr {{round({a}*$rs_u)}}] [expr {{round({b}*$rs_u)}}] [expr {{round({c}*$rs_u)}}] [expr {{round({d}*$rs_u)}}]"
                out.append(f"odb::dbObstruction_create $rs_b [[ord::get_db_tech] findLayer {ln}] {q}")
                n += 1
    if items:
        out.append(f'puts "OT_RESERVED_SITES route_obstructions={n}"')
    if ncol:
        out.append(f'puts "OT_RESERVED_SITES tap_escape_columns={ncol} clear_um={tap_escape_clear_um():g}"')
    return out


def interior_tap_pin_rects(P, tn):
    """{layer: [(xlo, ylo, xhi, yhi)]} of the type's interior tap pins exactly as io_tcl places them (clock taps incl. core
    and PHY-edge clock pins: actual height; reset / start taps: 4 x PIN_LEN_UM), on layer_budget.partition_signal_max."""
    if not hasattr(P, "layer_budget"):          # bare plan stand-ins (unit tests): no pins to place
        return {}
    top = P.layer_budget["partition_signal_max"]
    lw = LAYER_W.get(top, 0.04)
    heights = P.types[tn].get("clock", {}).get("tap_pin_heights_um", {})
    out = []
    for name, x, y in tap_pins(P, tn):
        hh = (tap_pin_height(P, tn, name) if name in heights else 4 * PIN_LEN_UM) / 2
        out.append((x - lw / 2, y - hh, x + lw / 2, y + hh))
    return {top: out}


def reserved_sites_tcl(P, tn):
    """Opt-in clock.reserved_sites_um (FALLBACK-HEAD-2): per-type reserved site rectangles, type frame.

    kind die_clock_tree: die clock-tree cell sites (union over every instance of the type, mapped from the die
    tree); a permanent hard placement blockage, physical-only cells cleared, exactly like die_islands_um.
    kind landing_ring_bank: the landing ring storage bank; a GPL-only full blockage created AFTER the landing
    rings are FIRM in it (other logic stays out of the bank), released before DPL (DPL counts fixed cells
    under a blockage as not placed in rows). Returns (pre_tcl, post_landing_tcl, release_tcl); empty strings
    when the key is absent, so a plan without it emits a byte-identical kit.
    clock.reserved_pocket_fill adds protected, capped gaps as hard blockages and M1-M4 obstructions.
    """
    t = P.types[tn]
    rows = t.get("clock", {}).get("reserved_sites_um", [])
    if not rows:
        return "", "", ""
    w, h = t["outline_um"]
    hard, bank, hard_route, npad, padded = [], [], [], 0, set()
    for r in rows:
        x0, y0, x1, y1 = r["rect_um"]
        if r.get("kind") not in RESERVED_KINDS:
            raise ValueError(f"{tn}: reserved site kind {r.get('kind')} not in {RESERVED_KINDS}")
        if not (0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h):
            raise ValueError(f"{tn}: reserved site outside outline or empty: {[x0, y0, x1, y1]}")
        px0, px1 = x0, x1
        if r["kind"] == "die_clock_tree" and r.get("route_layers"):   # CLKSITE-RESERVE-1115 opt-in
            hard_route.append(((x0, y0, x1, y1), route_layer_names(r["route_layers"]), r.get("tap_escape", True)))
            for s in stack_rects(tn, r):                               # CLKSITE-SPLIT-1120: per-cell via-stack columns
                hard_route.append((s, route_layer_names(r["stack_layers"]), r.get("tap_escape", True)))
            pad = r.get("edge_pad_sites", SITE_EDGE_PAD_SITES)         # CLKSITE-TAP-ESCAPE-1117 (2)
            if not isinstance(pad, int) or isinstance(pad, bool) or pad < 0:
                raise ValueError(f"{tn}: reserved site edge_pad_sites must be an integer >= 0: {pad!r}")
            if pad:
                px0, px1 = max(0.0, x0 - pad * PLACE_SITE_W_UM), min(float(w), x1 + pad * PLACE_SITE_W_UM)
                npad += 1
        if (px0, px1) != (x0, x1):
            x0, x1 = round(px0, 4), round(px1, 4)
            padded.add((x0, y0, x1, y1))
        (hard if r["kind"] == "die_clock_tree" else bank).append((x0, y0, x1, y1))
    tap_rects = interior_tap_pin_rects(P, tn) if any(it[2] for it in hard_route) else {}
    fill = []
    if t.get("clock", {}).get("reserved_pocket_fill"):
        import reserved_pocket as RP
        groups = RP.candidates(RP.wall_rows(t), (w, h))
        if groups:
            if not tap_rects:
                tap_rects = interior_tap_pin_rects(P, tn)
            protected = RP.protected_rects(t, tap_rects, [r["rect_um"] for r in rows])
            fill = RP.clear_fill(groups, protected)
    # A die clock-tree hole inside a ring bank is legal: landing_placement.tcl packs the ring around it
    # (cland_avoid_rects) and fails closed when the bank no longer holds the ring.
    precise = padded | set(fill)

    def create(rects, var):
        out = []
        for x0, y0, x1, y1 in rects:
            a, b, c, d = (_um_exact(v) if (x0, y0, x1, y1) in precise else f"{v:g}" for v in (x0, y0, x1, y1))
            q = f"[expr {{round({a}*$rs_u)}}] [expr {{round({b}*$rs_u)}}] [expr {{round({c}*$rs_u)}}] [expr {{round({d}*$rs_u)}}]"
            out += [f"set rs_k [odb::dbBlockage_create $rs_b {q}]", f"lappend {var} $rs_k", f"lappend rs_rects [list {q}]"]
        return out
    head = ["uplevel #0 {", "set rs_b [ord::get_db_block]", "set rs_u [[ord::get_db_tech] getDbUnitsPerMicron]",
            "set rs_rects {}"]
    pre = post = rel = ""
    if hard:
        pre = "\n".join(["# Generated (gen_phys reserved_sites_um): die clock-tree cell sites, permanent hard blockages.",
                          *head, "source /work/keepout_phys.tcl", "set rs_hard {}", *create(hard + fill, "rs_hard"),
                          "ot_clear_keepout_physical $rs_b $rs_rects reserved_die_clock_tree",
                          *route_obstruction_lines(hard_route, tap_rects, snap=os.environ.get("OT_RESERVED_SNAP", "1") != "0"),
                          *route_obstruction_lines([(r, ("M1", "M2", "M3", "M4"), False) for r in fill]),
                          *([f'puts "OT_RESERVED_POCKET rects={len(fill)}"'] if fill else []),
                          *([f'puts "OT_RESERVED_SITES edge_pad_sites: {npad} route-obstructed sites padded E/W in placement"'] if npad else []),
                          # landing_placement.tcl packs ring/status cells around these (opt-in variable, default unset)
                          "set ::cland_avoid_rects $rs_rects",
                          f'puts "OT_RESERVED_SITES kind=die_clock_tree rects={len(hard)} area_um2={sum((c-a)*(d-b) for a,b,c,d in hard):.3f}"',
                          "}"]) + "\n"
    if bank:
        post = "\n".join(["# Generated (gen_phys reserved_sites_um): landing ring banks, GPL-only blockages after FIRM rings.",
                           *head, "set ::rs_bank {}", *create(bank, "::rs_bank"),
                           f'puts "OT_RESERVED_SITES kind=landing_ring_bank rects={len(bank)} area_um2={sum((c-a)*(d-b) for a,b,c,d in bank):.3f}"',
                           "}"]) + "\n"
        # DIE-HEAD-14 10-28: DPL (3_5) runs in a new OpenROAD process, so ::rs_bank from the GPL step (3_3) no longer
        # exists there (hd_tile flow: "released 0 of 1"); the blockages persist in the odb, so they are found by their
        # exact bank rectangles (dbu).  Fails closed unless exactly one blockage per bank rectangle is removed.
        want = " ".join(f"[list [expr {{round({x0:g}*$rs_u)}}] [expr {{round({y0:g}*$rs_u)}}] [expr {{round({x1:g}*$rs_u)}}] "
                        f"[expr {{round({y1:g}*$rs_u)}}]]" for x0, y0, x1, y1 in bank)
        rel = "\n".join(["# Generated (gen_phys reserved_sites_um): release the GPL-only ring-bank blockages before DPL.",
                          "set rs_n 0",
                          "set rs_u [[ord::get_db_tech] getDbUnitsPerMicron]",
                          f"set rs_want [list {want}]",
                          "foreach rs_k [[ord::get_db_block] getBlockages] { set rs_bb [$rs_k getBBox]; "
                          "if {[lsearch -exact $rs_want [list [$rs_bb xMin] [$rs_bb yMin] [$rs_bb xMax] [$rs_bb yMax]]] >= 0} "
                          "{ odb::dbBlockage_destroy $rs_k; incr rs_n } }",
                          f"if {{$rs_n != {len(bank)}}} {{ error \"OT_RESERVED_SITES released $rs_n of {len(bank)} ring-bank blockages\" }}",
                          'puts "OT_RESERVED_SITES released ring-bank blockages $rs_n before DPL"']) + "\n"
    return pre, post, rel


# CLKSITE-PGCUT-1119 (FABLE-FIX-HEAD-MESH tilecomb2): a route-obstructed die clock-tree site on a PDN strap layer (M5-M7 in the
# type grid) must also be free of the TYPE's PG straps and their via stacks, else the die cell's via stack to M8 shorts to
# type VDD/VSS.  Obstructions present before pdngen do not work: pdngen then fails PDN-0179 channel repair (hd_tile r8 keepout
# rows, 2 runs).  So pdngen runs as usual and this POST_PDN step cuts, inside every such site, the non-followpin PG straps on
# the site's route layers >= M3 and every PG via that lands on a cut layer, or that stacks from the rails to a cut layer
# through layers with no strap left (hd_tile: 821 straps -> 5397 pieces, 5572 vias, 0 residual overlaps, PDN passes).
# Default on for route_layers rows; per-row "pg_cut": false opts out.  M1/M2 followpin rails are never cut, and a site whose
# route layers carry no PG strap (an M1-M4 cell row) is skipped at run time, so its rails keep their via stacks.
PG_CUT_MIN_LEVEL = 3


def reserved_pg_cut_windows(P, tn):
    """[(rect_um, [levels])] of route-obstructed die clock-tree sites whose route layers include M3+ (plan rect, not the
    placement pad); [] when none."""
    out = []
    for r in P.types[tn].get("clock", {}).get("reserved_sites_um", []):
        if r.get("kind") != "die_clock_tree" or not r.get("route_layers") or r.get("pg_cut", True) is False:
            continue
        lv = sorted({int(n[1:]) for n in route_layer_names(r["route_layers"]) if int(n[1:]) >= PG_CUT_MIN_LEVEL})
        if lv:
            out.append((tuple(float(v) for v in r["rect_um"]), lv))
        sl = r.get("stack_layers")      # CLKSITE-SPLIT-1120: straps are cut only where a cell's via stack rises
        lvs = sorted({int(n[1:]) for n in route_layer_names(sl) if int(n[1:]) >= PG_CUT_MIN_LEVEL}) if sl else []
        if lvs:
            out += [(tuple(float(v) for v in s), lvs) for s in r.get("stack_um") or []]
    return out


def reserved_pg_cut_tcl(wins, *, isolated_stripes=False):
    """POST_PDN_TCL for reserved_pg_cut_windows: binned (10 um) so 10k+ sites run in seconds."""
    rows = "\n".join("{%s {%s}}" % (" ".join(f"{v:g}" for v in rect), " ".join(map(str, lv))) for rect, lv in wins)
    rows = "$kcg_windows" if isolated_stripes else "{\n" + rows + "\n}"
    return r"""# GENERATED by tools/die_plan/gen.py phys (CLKSITE-PGCUT-1119): cut type PG straps + via stacks inside route-obstructed
# die clock-tree sites (gen_phys.reserved_pg_cut_windows).  Runs after pdngen (POST_PDN_TCL), at global scope.
uplevel #0 {
set kc_b [ord::get_db_block]
set kc_u [$kc_b getDbUnitsPerMicron]
set kc_bin [expr {10*$kc_u}]
set kc_n 0; set kc_skip 0
proc kc_lev {l} { if {[regexp {^M([0-9]+)$} [$l getName] -> n]} { return $n }; return 0 }
# PG strap layers as pdngen built them: a site whose route layers carry no strap is left alone (its rails keep their stacks)
set kc_strap_lv {}
foreach net {VDD VSS} {
  set n [$kc_b findNet $net]
  if {$n eq "NULL" || $n eq ""} continue
  foreach sw [$n getSWires] { foreach s [$sw getWires] {
    if {[$s isVia] || [$s getWireShapeType] in {DRCFILL FOLLOWPIN}} continue
    set l [kc_lev [$s getTechLayer]]; if {$l ni $kc_strap_lv} { lappend kc_strap_lv $l } } }
}
array unset kc_wb
foreach r %s {
  lassign $r a b c d lv
  set on 0
  foreach l $lv { if {$l >= %d && $l in $kc_strap_lv} { set on 1 } }
  if {!$on} { incr kc_skip; continue }
  set w [list [expr {round($a*$kc_u)}] [expr {round($b*$kc_u)}] [expr {round($c*$kc_u)}] [expr {round($d*$kc_u)}] $lv]
  incr kc_n
  for {set i [expr {[lindex $w 0]/$kc_bin}]} {$i <= [expr {([lindex $w 2]-1)/$kc_bin}]} {incr i} {
    for {set j [expr {[lindex $w 1]/$kc_bin}]} {$j <= [expr {([lindex $w 3]-1)/$kc_bin}]} {incr j} { lappend kc_wb($i,$j) $w }
  }
}
proc kc_find {x0 y0 x1 y1} {
  global kc_wb kc_bin
  set res {}
  for {set i [expr {$x0/$kc_bin}]} {$i <= [expr {($x1-1)/$kc_bin}]} {incr i} {
    for {set j [expr {$y0/$kc_bin}]} {$j <= [expr {($y1-1)/$kc_bin}]} {incr j} {
      if {![info exists kc_wb($i,$j)]} continue
      foreach w $kc_wb($i,$j) {
        lassign $w X0 Y0 X1 Y1
        if {$x1 <= $X0 || $x0 >= $X1 || $y1 <= $Y0 || $y0 >= $Y1} continue
        if {[lsearch -exact $res $w] < 0} { lappend res $w }
      }
    }
  }
  return $res
}
proc kc_vlev {s} {
  foreach v [list [$s getTechVia] [$s getBlockVia]] {
    if {$v ne "NULL" && $v ne ""} { return [list [kc_lev [$v getBottomLayer]] [kc_lev [$v getTopLayer]]] }
  }
  return {}
}
proc kc_vdef {s} {
  foreach v [list [$s getBlockVia] [$s getTechVia]] { if {$v ne "NULL" && $v ne ""} { return $v } }
  return ""
}
set kc_cut 0; set kc_piece 0; set kc_via 0; set kc_left 0; set kc_rm {}
foreach net {VDD VSS} {
  set n [$kc_b findNet $net]
  if {$n eq "NULL" || $n eq ""} continue
  foreach sw [$n getSWires] {
    set straps {}; set vias {}
    # DRCFILL patches belong to the via stacks: they go with them
    foreach s [$sw getWires] { if {[$s isVia] || [$s getWireShapeType] eq "DRCFILL"} { lappend vias $s } else { lappend straps $s } }
    foreach s $straps {
      set L [kc_lev [$s getTechLayer]]
      if {$L < %d} continue
      set a [$s xMin]; set b [$s yMin]; set c [$s xMax]; set d [$s yMax]
      set vert [expr {($d-$b) > ($c-$a)}]
      set iv {}
      foreach w [kc_find $a $b $c $d] {
        lassign $w X0 Y0 X1 Y1 lv
        if {$L ni $lv} continue
        if {$vert} { lappend iv [list $Y0 $Y1] } else { lappend iv [list $X0 $X1] }
      }
      if {![llength $iv]} continue
      set iv [lsort -integer -index 0 $iv]
      set lay [$s getTechLayer]; set st [$s getWireShapeType]
      odb::dbSBox_destroy $s; incr kc_cut
      set p [expr {$vert ? $b : $a}]; set e [expr {$vert ? $d : $c}]
      foreach x $iv {
        lassign $x s0 s1
        if {$s0 > $p} { if {$vert} { odb::dbSBox_create $sw $lay $a $p $c $s0 $st } else { odb::dbSBox_create $sw $lay $p $b $s0 $d $st }; incr kc_piece }
        if {$s1 > $p} { set p $s1 }
      }
      if {$e > $p} { if {$vert} { odb::dbSBox_create $sw $lay $a $p $c $e $st } else { odb::dbSBox_create $sw $lay $p $b $e $d $st }; incr kc_piece }
    }
    foreach s $vias {
      if {[$s isVia]} { set vl [kc_vlev $s] } else { set l [kc_lev [$s getTechLayer]]; set vl [list $l $l] }
      if {![llength $vl]} continue
      lassign $vl bot top
      if {$bot < 2} continue
      set hit 0
      foreach w [kc_find [$s xMin] [$s yMin] [$s xMax] [$s yMax]] {
        set lv [lindex $w 4]
        if {$top in $lv || $bot in $lv} { set hit 1; break }
        # rail-to-strap stack below the lowest cut layer, with no strap layer left between it and that layer
        set lo [lindex $lv 0]
        if {$top < $lo} {
          set clear 1
          foreach sl $kc_strap_lv { if {$sl >= $top && $sl < $lo} { set clear 0 } }
          if {$clear} { set hit 1; break }
        }
      }
      if {$hit} {
        lappend kc_rm [list $net $sw [$s isVia] [expr {[$s isVia] ? [kc_vdef $s] : [$s getTechLayer]}] $bot $top \
                           [$s xMin] [$s yMin] [$s xMax] [$s yMax] [$s getWireShapeType]]
        odb::dbSBox_destroy $s; incr kc_via
      }
    }
  }
}
# RAIL KEEPER (COORD 11-19, hd_mesh 28 orphaned rail segments): a followpin rail segment whose only stack vias to the
# lowest strap layer sat under a site gets a bypass on that layer just outside the site (a strap piece beside the site
# jogged to the cut strap's pieces above and below it) and a copy of its removed via stack on the bypass.
proc kc_rail_index {} {
  global kc_b kc_rail kc_rv
  array unset kc_rail; array unset kc_rv
  foreach net {VDD VSS} {
    set n [$kc_b findNet $net]
    if {$n eq "NULL" || $n eq ""} continue
    foreach sw [$n getSWires] { foreach s [$sw getWires] {
      if {[$s isVia]} {
        set vl [kc_vlev $s]
        if {[llength $vl] && [lindex $vl 0] == 2} { lappend kc_rv($net,[expr {([$s yMin]+[$s yMax])/2}]) [expr {([$s xMin]+[$s xMax])/2}] }
      } elseif {[$s getWireShapeType] eq "FOLLOWPIN" && [kc_lev [$s getTechLayer]] == 2} {
        lappend kc_rail($net,[expr {([$s yMin]+[$s yMax])/2}]) [list [$s xMin] [$s xMax]]
      }
    } }
  }
}
proc kc_orphans {} {
  global kc_rm kc_rail kc_rv
  kc_rail_index
  set out {}; set seen {}
  foreach r $kc_rm {
    lassign $r net sw isv obj bot top x0 y0 x1 y1 st
    if {!$isv || $bot != 2} continue
    set cx [expr {($x0+$x1)/2}]; set cy [expr {($y0+$y1)/2}]
    if {![info exists kc_rail($net,$cy)]} continue
    foreach iv $kc_rail($net,$cy) {
      lassign $iv rx0 rx1
      if {$cx < $rx0 || $cx > $rx1} continue
      set k "$net,$cy,$rx0,$rx1"
      if {$k in $seen} break
      lappend seen $k
      set ok 0
      if {[info exists kc_rv($net,$cy)]} { foreach vx $kc_rv($net,$cy) { if {$vx >= $rx0 && $vx <= $rx1} { set ok 1; break } } }
      if {!$ok} { lappend out [list $net $cy $rx0 $rx1 $cx] }
      break
    }
  }
  return $out
}
set kc_bypass 0; set kc_fixed 0; set kc_orph_n 0; set kc_orph_left 0
set kc_slv {}
foreach l $kc_strap_lv { if {$l >= %d} { lappend kc_slv $l } }
if {[llength $kc_slv] && [llength $kc_rm]} {
  set kc_lo [lindex [lsort -integer $kc_slv] 0]
  set kc_l5 [[ord::get_db_tech] findLayer M$kc_lo]
  set kc_c [expr {round(0.1*$kc_u)}]
  set kc_orph [kc_orphans]
  set kc_orph_n [llength $kc_orph]
  set kc_m5 {}
  foreach net {VDD VSS} {
    set n [$kc_b findNet $net]
    if {$n eq "NULL" || $n eq ""} continue
    foreach sw [$n getSWires] { foreach s [$sw getWires] {
      if {![$s isVia] && [kc_lev [$s getTechLayer]] == $kc_lo} { lappend kc_m5 [list $net $sw [$s xMin] [$s yMin] [$s xMax] [$s yMax]] }
    } }
  }
  proc kc_free {net rect} {
    global kc_m5 kc_c kc_lo
    lassign $rect a b c d
    foreach m $kc_m5 {
      lassign $m n sw x0 y0 x1 y1
      if {$n eq $net} continue
      if {$c + $kc_c <= $x0 || $a - $kc_c >= $x1 || $d + $kc_c <= $y0 || $b - $kc_c >= $y1} continue
      return 0
    }
    foreach w [kc_find $a $b $c $d] { if {$kc_lo in [lindex $w 4]} { return 0 } }
    return 1
  }
  array unset kc_g
  foreach o $kc_orph { lassign $o net cy rx0 rx1 sx; lappend kc_g($net,$sx) $o }
  foreach key [array names kc_g] {
    lassign [split $key ,] net sx
    set pcs {}; set sw0 ""; set ws 0
    foreach m $kc_m5 {
      lassign $m n sw x0 y0 x1 y1
      if {$n eq $net && ($x0+$x1)/2 == $sx && ($y1-$y0) > ($x1-$x0)} { lappend pcs [list $y0 $y1]; set sw0 $sw; set ws [expr {$x1-$x0}] }
    }
    if {$sw0 eq ""} continue
    set half [expr {$ws/2}]
    array unset kc_gap
    foreach o $kc_g($key) {
      set cy [lindex $o 1]; set yb ""; set yt ""
      foreach pc $pcs {
        lassign $pc p0 p1
        if {$p1 <= $cy && ($yb eq "" || $p1 > $yb)} { set yb $p1 }
        if {$p0 >= $cy && ($yt eq "" || $p0 < $yt)} { set yt $p0 }
      }
      if {$yb ne "" && $yt ne ""} { lappend kc_gap($yb,$yt) $o }
    }
    foreach gk [array names kc_gap] {
      lassign [split $gk ,] yb yt
      set rs $kc_gap($gk)
      set wx0 ""; set wx1 ""
      foreach w [kc_find [expr {$sx-$half}] $yb [expr {$sx+$half}] $yt] {
        if {$kc_lo ni [lindex $w 4]} continue
        lassign $w a _ c
        if {$wx0 eq "" || $a < $wx0} { set wx0 $a }
        if {$wx1 eq "" || $c > $wx1} { set wx1 $c }
      }
      if {$wx0 eq ""} continue
      set lo ""; set hi ""
      foreach o $rs {
        lassign $o _ _ rx0 rx1
        if {$lo eq "" || $rx0 > $lo} { set lo $rx0 }
        if {$hi eq "" || $rx1 < $hi} { set hi $rx1 }
      }
      foreach xc [list [expr {$wx0 - $kc_c - $half}] [expr {$wx1 + $kc_c + $half}]] {
        if {$xc - $half < $lo || $xc + $half > $hi} continue
        set V  [list [expr {$xc-$half}] [expr {$yb-$ws}] [expr {$xc+$half}] [expr {$yt+$ws}]]
        set Jb [list [expr {min($xc,$sx)-$half}] [expr {$yb-$ws}] [expr {max($xc,$sx)+$half}] $yb]
        set Jt [list [expr {min($xc,$sx)-$half}] $yt [expr {max($xc,$sx)+$half}] [expr {$yt+$ws}]]
        if {![kc_free $net $V] || ![kc_free $net $Jb] || ![kc_free $net $Jt]} continue
        foreach r [list $V $Jb $Jt] {
          lassign $r a b c d
          odb::dbSBox_create $sw0 $kc_l5 $a $b $c $d STRIPE
          lappend kc_m5 [list $net $sw0 $a $b $c $d]
        }
        incr kc_bypass
        set dx [expr {$xc - $sx}]
        foreach o $rs {
          set cy [lindex $o 1]
          foreach r $kc_rm {
            lassign $r n sw isv obj bot top x0 y0 x1 y1 st
            if {$n ne $net || $bot < 2 || $top > $kc_lo || $obj eq ""} continue
            set cx [expr {($x0+$x1)/2}]; set ry [expr {($y0+$y1)/2}]
            if {abs($cx-$sx) > 2*$ws || abs($ry-$cy) > 2*$ws} continue
            if {$isv} {
              set nb [odb::dbSBox_create $sw $obj [expr {$cx+$dx}] $ry $st]
              set ex [expr {$cx+$dx - ([$nb xMin]+[$nb xMax])/2}]; set ey [expr {$ry - ([$nb yMin]+[$nb yMax])/2}]
              if {$ex != 0 || $ey != 0} { odb::dbSBox_destroy $nb; odb::dbSBox_create $sw $obj [expr {$cx+$dx+$ex}] [expr {$ry+$ey}] $st }
            } else {
              odb::dbSBox_create $sw $obj [expr {$x0+$dx}] $y0 [expr {$x1+$dx}] $y1 $st
            }
          }
          incr kc_fixed
        }
        break
      }
    }
  }
  set kc_orph_left [llength [kc_orphans]]
}
foreach net {VDD VSS} {
  set n [$kc_b findNet $net]
  if {$n eq "NULL" || $n eq ""} continue
  foreach sw [$n getSWires] {
    foreach s [$sw getWires] {
      if {[$s isVia] || [$s getWireShapeType] eq "DRCFILL"} continue
      set L [kc_lev [$s getTechLayer]]
      foreach w [kc_find [$s xMin] [$s yMin] [$s xMax] [$s yMax]] { if {$L in [lindex $w 4]} { incr kc_left; break } }
    }
  }
}
puts "OT_RESERVED_PG_CUT sites=$kc_n no_strap_layer=$kc_skip straps_cut=$kc_cut pieces=$kc_piece vias_removed=$kc_via residual_overlaps=$kc_left orphan_rails=$kc_orph_n bypasses=$kc_bypass rails_restored=$kc_fixed orphan_rails_left=$kc_orph_left"
if {$kc_orph_left} { puts "OT_RESERVED_PG_CUT ADVISORY $kc_orph_left rail segments keep no stack via (no legal bypass beside the site)" }
if {$kc_left} { puts "OT_RESERVED_PG_CUT ADVISORY $kc_left PG strap boxes still overlap a reserved site" }
}
""" % (rows, PG_CUT_MIN_LEVEL, PG_CUT_MIN_LEVEL, PG_CUT_MIN_LEVEL)


def isolated_pg_stripe_cut_tcl(P, tn):
    """Feed proven orphan stripe boxes to the stock splitter without reserving placement or routing sites."""
    typ = P.types[tn]
    expected = typ.get("clock", {}).get("pg_isolated_stripes", [])
    if not expected:
        return ""
    width, height = typ["outline_um"]
    rows = []
    seen = set()
    for row in expected:
        net, layer, rect = row["net"], row["layer"], tuple(row["rect_um"])
        x0, y0, x1, y1 = rect
        if not (net in ("VDD", "VSS") and layer in ("M5", "M6", "M7")
                and 0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
            raise ValueError(f"{tn}: invalid isolated PG stripe {row}")
        key = (layer, rect)
        if key in seen:
            raise ValueError(f"{tn}: duplicate isolated PG stripe window {layer} {rect}")
        seen.add(key)
        rows.append("{%s %s {%s}}" % (net, layer[1:], " ".join(f"{v:.12g}" for v in rect)))
    guard = Path(__file__).with_name("pg_isolated_stripes.tcl").read_text()
    return (
        "uplevel #0 {\n"
        + guard
        + "set kcg_windows [kcg_exact_windows {\n"
        + "\n".join(rows)
        + "\n}]\n"
        + "if {[llength $kcg_windows]} {\n"
        + reserved_pg_cut_tcl([], isolated_stripes=True)
        + 'if {$kc_cut != [llength $kcg_windows] || $kc_piece || $kc_via || $kc_left} {\n'
          '  error "OT_PG_ISOLATED_STRIPE unexpected split result: cut=$kc_cut pieces=$kc_piece vias=$kc_via remaining=$kc_left"\n'
          '}\n'
          'puts "OT_PG_ISOLATED_STRIPE removed $kc_cut exact fragments"\n'
          '}\n}\n'
    )



def _pdn_inst_patterns(instances):
    # PDN -instances is a Tcl list of regular expressions, not literal names.
    # ODB stores escaped Verilog brackets as literal backslash-bracket pairs.
    # Brace each list item so Tcl's list parser preserves the regex escapes.
    return " ".join("{^" + _tcl_re(re.sub(r"(?<!\\)([\[\]])", r"\\\1", inst)) + "$}"
                    for inst in instances)


def _macro_pg_layers(lef):
    text = Path(lef).read_text()
    levels = []
    for pin in ("VDD", "VSS"):
        block = re.search(r"\bPIN\s+" + pin + r"\b(.*?)\bEND\s+" + pin + r"\b", text, re.S)
        if block is None:
            raise ValueError(f"{lef}: missing {pin} geometry")
        got = set(re.findall(r"\bLAYER\s+(M[0-9]+)\s*;", block[1]))
        if len(got) != 1:
            raise ValueError(f"{lef}: ambiguous {pin} PG layers {got}")
        levels.extend(got)
    if levels[0] != levels[1] or levels[0] not in ("M5", "M6"):
        raise ValueError(f"{lef}: unsupported PHY PG interface {levels}")
    return levels[0] + " M" + str(int(levels[0][1:]) + 1)


# PG-CORECONN-1 10-28 (opt-in plan partition_types.<t>.core_pg_connect, default off = kit bytes unchanged): the
# kit PDN global_connect binds every hard core's VDD/VSS ITerm to the tile nets (logical), but outside the PHY-domain
# path no macro grid exists, so pdngen drops no via onto the core PG pins: in hd_tile all 10 core PG terms / 744 M5
# pin shapes are untouched by tile PG metal (PDNSim PSM-0069; an LVS open).  Each placed non-PHY macro gets a pdngen
# macro grid on its own LEF PG pin layer L, connected to the tile strap layer above it (M4->M5, M5->M6, M6->M7).
CORE_PG_UP = {"M4": "M5", "M5": "M6", "M6": "M7"}


_LEF_TEXT = {}


def _lef_text(lef):
    """LEF text, cached by (path, mtime, size): the S81 views are 3-8 MB and every macro use re-reads them."""
    st = Path(lef).stat()
    k = (str(lef), st.st_mtime_ns, st.st_size)
    if k not in _LEF_TEXT:
        _LEF_TEXT[k] = Path(lef).read_text(errors="replace")
    return _LEF_TEXT[k]


_PG_LAYERS = {}


def _lef_key(lef):
    st = Path(lef).stat()
    return (str(lef), st.st_mtime_ns, st.st_size)


def macro_pg_pin_layers(lef):
    """{'VDD': {layers}, 'VSS': {layers}} of a macro LEF (PIN VDD / PIN VSS PORT geometry; missing pin -> empty).
    Cached per file: G0 asks per placed instance (S81: 23.5k) over views of several MB."""
    k = _lef_key(lef)
    if k not in _PG_LAYERS:
        _PG_LAYERS[k] = _scan_pg_pin_layers(lef)
    return _PG_LAYERS[k]


def _scan_pg_pin_layers(lef):
    text = _lef_text(lef)
    out = {}
    for pin in ("VDD", "VSS"):
        block = re.search(r"\bPIN\s+" + pin + r"\b(.*?)\bEND\s+" + pin + r"\b", text, re.S)
        out[pin] = set(re.findall(r"\bLAYER\s+(M[0-9]+)\s*;", block[1])) if block else set()
    return out


def core_pg_connect_layer(lef):
    """(pin_layer, tile_layer) the macro's PG pins connect on: the highest LEF PG layer that has a tile strap layer
    above it (CORE_PG_UP), identical for VDD and VSS.  ValueError when the LEF has no connectable PG geometry."""
    got = macro_pg_pin_layers(lef)
    pick = {}
    for pin, lays in got.items():
        ok = sorted((l for l in lays if l in CORE_PG_UP), key=lambda l: int(l[1:]))
        if not ok:
            raise ValueError(f"{lef}: {pin} has no PG pin geometry on {'/'.join(CORE_PG_UP)} (found {sorted(lays)}); "
                             "core_pg_connect cannot land it on the tile grid")
        pick[pin] = ok[-1]
    if pick["VDD"] != pick["VSS"]:
        raise ValueError(f"{lef}: VDD on {pick['VDD']} but VSS on {pick['VSS']}; one macro grid needs one layer")
    return pick["VDD"], CORE_PG_UP[pick["VDD"]]


_OBS_LAYERS = {}


def macro_obs_layers(lef):
    """set of routing layers named in the macro LEF OBS sections."""
    k = _lef_key(lef)
    if k not in _OBS_LAYERS:
        _OBS_LAYERS[k] = _scan_obs_layers(lef)
    return _OBS_LAYERS[k]


def _scan_obs_layers(lef):
    text = _lef_text(lef)
    out = set()
    for blk in re.findall(r"\bOBS\b(.*?)\bEND\b", text, re.S):
        out |= set(re.findall(r"\bLAYER\s+(M[0-9]+)\s*;", blk))
    return out


# PG-CORECONN-4 12-03 (PG-AUDIT: QC cbx_q10 b7fa00fc 4/4 hard macros with 0 supply pins viad; S81 COL3 0/46 rails):
# PG-CORECONN-2 skipped, with only a pdn.tcl comment, every view whose OBS merely NAMED the strap layer above its PG
# pins.  Hardened abstracts carry thousands of small OBS shapes there (COL3, S81 xrt: landable), so the kit PDN landed
# no via on them.  Every placed macro with a connect layer now gets its macro grid, and whether the grid can LAND is
# judged from geometry at the placement (core_pg_unreached): some views (qfd_tile_n[kl], qkd_hr_phy_adp) carry the
# child's own strap-layer PG as OBS exactly on the tile strap phase, so every tile strap is cut over every pin and the
# grid lands no via at all; a view with a blanket OBS likewise.
# PG-CORECONN-4R 12-03 (COORD, owner "paperwork must not block"): the static judgement is REPORT-ONLY.  Such a macro is
# generated as before the judgement existed (implicit default over a strap-layer OBS: no macro grid, pdn.tcl comment)
# and listed as PG-MACRO-UNREACHABLE (stderr, kit pg_macro_reach.json, kit_preflight macro_pg_connect, G0 WARN).
# Unpowered routed DBs are caught by the sign-off pg_connectivity check, which measures them.
_OBS_RECTS = {}
CORE_PG_VIA_RUN_UM = 0.096         # least run of a pin under a tile strap for a via (pin shorter: the whole pin)
CORE_PG_OBS_SPACE_UM = 0.024       # strap-layer OBS this close beside the pin cuts the strap


def macro_obs_rects(lef):
    """{layer: [(x0, y0, x1, y1)] sorted} of the macro LEF OBS RECT / POLYGON shapes (rectilinear polygons are cut
    into horizontal slabs).  Cached like _lef_text."""
    text = _lef_text(lef)
    st = Path(lef).stat()
    k = (str(lef), st.st_mtime_ns, st.st_size)
    if k not in _OBS_RECTS:
        out = {}
        for blk in re.findall(r"^\s*OBS\b(.*?)^\s*END\s*$", text, re.S | re.M):
            lay = None
            for m in re.finditer(r"\b(LAYER|RECT|POLYGON)\b([^;]*);", blk):
                if m[1] == "LAYER":
                    lay = m[2].split()[0]
                    continue
                nums = _lef_nums(m[2])
                if lay is None:
                    continue
                if m[1] == "RECT":
                    out.setdefault(lay, []).append(tuple(nums[:4]))
                else:
                    out.setdefault(lay, []).extend(_polygon_slabs(list(zip(nums[0::2], nums[1::2]))))
        _OBS_RECTS[k] = {l: sorted(v) for l, v in out.items()}
    return _OBS_RECTS[k]


def _lef_nums(s):
    return [float(v) for v in re.sub(r"\bMASK\s+\d+", " ", s).split() if re.match(r"^-?[\d.]+$", v)]


def _polygon_slabs(pts):
    """rectilinear polygon -> disjoint (x0, y0, x1, y1) horizontal slabs (even-odd rule)."""
    edges = [(a, b) for a, b in zip(pts, pts[1:] + pts[:1]) if a[0] == b[0] and a[1] != b[1]]
    ys = sorted({p[1] for p in pts})
    out = []
    for y0, y1 in zip(ys, ys[1:]):
        xs = sorted(a[0] for a, b in edges if min(a[1], b[1]) <= y0 and max(a[1], b[1]) >= y1)
        out += [(x0, y0, x1, y1) for x0, x1 in zip(xs[0::2], xs[1::2])]
    return out


def macro_pg_pin_rects(lef, pin, layer):
    """[(x0, y0, x1, y1)] of PIN `pin` PORT RECTs on `layer`."""
    block = re.search(r"\bPIN\s+" + pin + r"\b(.*?)\bEND\s+" + pin + r"\b", _lef_text(lef), re.S)
    out, lay = [], None
    for m in re.finditer(r"\b(LAYER|RECT)\b([^;]*);", block[1] if block else ""):
        if m[1] == "LAYER":
            lay = m[2].split()[0]
        elif lay == layer:
            out.append(tuple(_lef_nums(m[2])[:4]))
    return out


def pg_top_stripes(pdn):
    """{layer: (width, spacing, pitch, offset)} of the tile (top) grid straps of a pdn.tcl text."""
    return {m[1]: tuple(map(float, m.groups()[1:])) for m in re.finditer(
        r"^add_pdn_stripe -grid \{top\} -layer \{(M[567])\} -width \{([\d.]+)\} -spacing \{([\d.]+)\} "
        r"-pitch \{([\d.]+)\} -offset \{([\d.]+)\}", pdn, re.M)}


_PG_REACH = {}


def core_pg_reach(lef, x, y, orient, core_ll, stripes, missed=None):
    """{supply: (pin shapes a tile strap can via, pin shapes)} of a macro placed at (x, y, orient) (type frame) on the
    connect layer of core_pg_connect_layer: a pin shape counts when some strap of ITS net (pdngen: VSS at core origin
    + offset + k x pitch, VDD one width + spacing after it) crosses it over >= CORE_PG_VIA_RUN_UM where no OBS of the
    strap layer lies on or within CORE_PG_OBS_SPACE_UM beside the crossing.  M6 straps are horizontal, M5 / M7
    vertical.  None = the tile grid has no strap on that layer in this text (not judged).
    missed (list, PWR-PRECHECK): bypasses the cache; gets (net, LEF-frame pin shape) of every unreached shape."""
    lo, hi = core_pg_connect_layer(lef)
    if hi not in stripes:
        return None
    w, s, pitch, off = stripes[hi]
    horiz = hi == "M6"
    org = core_ll[1] if horiz else core_ll[0]
    at = y if horiz else x
    st = Path(lef).stat()
    key = (str(lef), st.st_mtime_ns, st.st_size, orient, round((at - org - off) % pitch, 3), w, s, pitch)
    if key in _PG_REACH and missed is None:
        return _PG_REACH[key]
    size = re.search(r"\bSIZE\s+([\d.]+)\s+BY\s+([\d.]+)", _lef_text(lef))
    W, H = float(size[1]), float(size[2])
    fx, fy = orient in ("MY", "R180", "FN", "S"), orient in ("MX", "R180", "FS", "S")
    obs = macro_obs_rects(lef).get(hi, [])
    xs = [r[0] for r in obs]
    widest = max((r[2] - r[0] for r in obs), default=0.0)
    sp = CORE_PG_OBS_SPACE_UM
    out = {}
    for net, shift in (("VDD", w + s), ("VSS", 0.0)):
        got = 0
        shapes = macro_pg_pin_rects(lef, net, lo)
        for a, b, c, d in shapes:
            u0, u1 = ((H - d, H - b) if fy else (b, d)) if horiz else ((W - c, W - a) if fx else (a, c))
            u0, u1 = at + u0, at + u1                          # pin extent across the straps, type frame
            first = org + off + shift
            k = math.floor((u0 - first - w) / pitch)
            while first + k * pitch - w / 2 < u1:
                s0, s1 = max(u0, first + k * pitch - w / 2), min(u1, first + k * pitch + w / 2)
                k += 1
                if s1 - s0 < min(CORE_PG_VIA_RUN_UM, u1 - u0) - 1e-6:
                    continue
                v0, v1 = s0 - at, s1 - at                      # back to the LEF frame
                if horiz:
                    q = (a - sp, H - v1 if fy else v0, c + sp, H - v0 if fy else v1)
                else:
                    q = (W - v1 if fx else v0, b - sp, W - v0 if fx else v1, d + sp)
                near = obs[bisect.bisect_left(xs, q[0] - widest):bisect.bisect_right(xs, q[2])]
                if not any(r[0] < q[2] - 1e-6 and r[2] > q[0] + 1e-6 and r[1] < q[3] - 1e-6 and r[3] > q[1] + 1e-6
                           for r in near):
                    got += 1
                    hit = True
                    break
            else:
                hit = False
            if not hit and missed is not None:
                missed.append((net, (a, b, c, d)))
        out[net] = (got, len(shapes))
    _PG_REACH[key] = out
    return out


def core_pg_unreached(pdn, macros, core_ll, root=None, exclude=(), published=()):
    """([(inst, strap_layer, supplies)] dead, [(inst, text)] partial) of the placed non-PHY, non-published macros
    against the tile straps of the pdn.tcl text: dead = some supply with NO pin shape any strap can via (the macro grid
    lands nothing: unpowered); partial = some shapes only (reported; sign-off pg_connectivity judges the routed DB)."""
    import cores as C
    stripes = pg_top_stripes(pdn)
    dead, partial = [], []
    for inst, _mod, lef, _lib, x, y, orient in macros:
        if inst in exclude or inst in published:
            continue
        path = C.resolve(lef, root)
        try:
            if core_pg_mode(path)[0] != "grid":
                continue
        except ValueError:
            continue                                       # no connect layer: core_pg_grids / core_pg_unconnected raise
        got = core_pg_reach(path, x, y, orient, core_ll, stripes)
        if got is None:
            continue
        hi = core_pg_connect_layer(path)[1]
        nets = [n for n, (k, tot) in sorted(got.items()) if tot and k == 0]
        if nets:
            dead.append((inst, hi, "/".join(nets)))
        elif any(k < tot for k, tot in got.values()):
            partial.append((inst, ", ".join(f"{n} {k}/{tot}" for n, (k, tot) in sorted(got.items()))))
    return dead, partial


def core_pg_tile_pdn(t):
    """(tile-grid pdn.tcl text, core lower-left) of partition type dict `t`, as its kit carries the tile straps."""
    ca = kit_core_area(t) if t.get("outline_um") else (CORE_MARGIN_UM, CORE_MARGIN_UM)
    return (pdn_die_phase(PDN, ca) if pg_die_phase_on(t) else PDN), ca[:2]


def core_pg_reach_line(f):
    """the one machine-readable warning line of a PG-MACRO-UNREACHABLE finding."""
    return (f"PG-MACRO-UNREACHABLE type={f['type']} macro={f['macro']} master={f['master']} net={f['net']} "
            f"reason={f['reason']}")


def core_pg_findings(P, tn, pdn, macros, core_ll, root=None, exclude=(), published=()):
    """(findings, partial) of a type kit's final pdn.tcl, REPORT-ONLY (PG-CORECONN-4R): one finding per placed macro
    whose supplies the static judgement says get no via (no connect layer; no tile strap over any pin shape; no macro
    grid because core_pg_connect is false).  ValueError only for an opted-in macro with a reachable connect rule that
    the pdn text does not wire (a generator inconsistency, not a view property)."""
    import cores as C
    on = core_pg_on(P, tn)
    bad = core_pg_unconnected(pdn, macros, root, exclude=exclude, strict=_core_pg_strict(P, tn), published=set(published))
    dead, partial = core_pg_unreached(pdn, macros, core_ll, root, exclude=exclude, published=set(published))
    dead = {i: (hi, nets) for i, hi, nets in dead}
    unlanded = {b[0]: b for b in bad}
    if on:
        broken = [b for b in bad if b[1] != "unreachable" and b[0] not in dead]
        if broken:
            raise ValueError(f"type {tn}: core_pg_connect leaves macro PG pins unconnected: {broken[:4]}")
    off = "" if on else "; core_pg_connect=false"
    out = []
    for inst, mod, lef, *_ in macros:
        if inst in dead:
            hi, net = dead[inst]
            why = (f"no tile {hi} strap reaches the pins at this placement; "
                   + ("no macro grid" if inst in unlanded else "macro grid emitted") + off)
        elif inst in unlanded and unlanded[inst][1] == "unreachable":
            got = macro_pg_pin_layers(C.resolve(lef, root))
            net = "/".join(p for p in ("VDD", "VSS") if not any(l in CORE_PG_UP for l in got[p])) or "VDD/VSS"
            why = f"no connect layer; no macro grid{off}: {unlanded[inst][2][:200]}"
        elif inst in unlanded:
            net, why = "VDD/VSS", "no macro grid" + off
        else:
            continue
        out.append(dict(type=tn, macro=inst, master=mod, net=net, reason=" ".join(why.split())))
    return out, partial


def core_pg_landing(lef, strict=True):
    """core_pg_connect_layer.  Whether the grid can land there depends on the placement against the tile strap phase
    (core_pg_unreached).  `strict` is kept for the callers' signature (PG-CORECONN-4: no OBS-layer-name skip)."""
    return core_pg_connect_layer(lef)


# PG-CORECONN-3 11-03 (DIE-S81-51, COORD GO 18:44): hierarchical PG publish for M7-top views.  M7 is the tile's top
# PG layer (PDN -pins {M7}); a hardened view whose VDD/VSS straps are on M7 (S81 rom_elem_q / bf_col / capc5r /
# bksel_q, pitch 10.8, not on the tile 8.64 lattice) and that has no OBS-free landing below cannot be landed inside the
# tile (12.1a: tiles never use M8).  Its landing is the die M8 grid, which die_pdn_tcl already vias onto every
# partition M7 PG pin ({parts} macro grid, M7 -> M8).  pg_publish.tcl (POST_PDN_TCL) copies the macro's own M7 PG pin
# shapes onto the tile VDD / VSS pins (bpins, net from the master pin USE), so the abstract carries them and the die
# grid lands on them.  No tile metal is added and no view changes.
CORE_PG_PUBLISH = "M7"


def core_pg_mode(lef, strict=True):
    """('publish', 'M7') for a view whose VDD and VSS both carry M7 geometry and that has no landable lower layer
    (none on CORE_PG_UP, or the tile layer above it is under the view's OBS); else ('grid', lo, hi) =
    core_pg_landing.  ValueError when neither applies (no landable PG geometry)."""
    got = macro_pg_pin_layers(lef)
    if all(CORE_PG_PUBLISH in got[p] for p in ("VDD", "VSS")):
        try:
            lo, hi = core_pg_connect_layer(lef)
        except ValueError:
            return ("publish", CORE_PG_PUBLISH)
        if hi in macro_obs_layers(lef):
            return ("publish", CORE_PG_PUBLISH)
        return ("grid", lo, hi)
    return ("grid",) + tuple(core_pg_landing(lef, strict))


def core_pg_published(P, tn, macros, root=None, exclude=()):
    """[inst] of the type's placed macros that take the M7 publish (core_pg_mode 'publish'); [] when core_pg_connect
    is off."""
    if not core_pg_on(P, tn):
        return []
    import cores as C
    out = []
    for inst, _mod, lef, *_ in macros:
        if inst in exclude:
            continue
        try:
            if core_pg_mode(C.resolve(lef, root), _core_pg_strict(P, tn))[0] == "publish":
                out.append(inst)
        except ValueError:
            pass
    return out


def core_pg_publish_tcl(insts):
    """POST_PDN_TCL of PG-CORECONN-3: for every instance matching each pattern, each M7 shape of each POWER / GROUND
    master pin becomes a FIRM bpin of the tile bterm of the net that ITerm is on (global_connect).  The net must have
    the master pin's USE as its sig type (VDD <- POWER, VSS <- GROUND, never by order).  Fails loud on: no match, an
    unconnected / wrong-type PG ITerm, no tile bterm, an orientation other than R0/MX/MY/R180, no M7 PG shape, or an
    M7 PG shape that overlaps tile M7 PG metal of another supply net."""
    L = ["# GENERATED by tools/die_plan/gen.py phys (PG-CORECONN-3, gen_phys.core_pg_publish_tcl): M7-top macro PG",
         "# straps published as tile VDD/VSS pins; the die M8 grid lands on them (die_pdn_tcl {parts} M7 -> M8).",
         "# Runs after pdngen (POST_PDN_TCL); ORFS sources it inside a proc, so it runs at global scope.",
         "uplevel #0 {",
         "set pgp_b [ord::get_db_block]", f"set pgp_lay [[ord::get_db_tech] findLayer {CORE_PG_PUBLISH}]",
         "set pgp_pins 0; set pgp_insts 0",
         "proc pgp_xf {o W H a b c d} {",
         "  switch -- $o {",
         "    R0 { return [list $a $b $c $d] }",
         "    MX { return [list $a [expr {$H-$d}] $c [expr {$H-$b}]] }",
         "    MY { return [list [expr {$W-$c}] $b [expr {$W-$a}] $d] }",
         "    R180 { return [list [expr {$W-$c}] [expr {$H-$d}] [expr {$W-$a}] [expr {$H-$b}]] }",
         "    default { error \"OT_PG_PUBLISH: orientation $o not supported (R0/MX/MY/R180)\" }",
         "  }",
         "}",
         "# tile M7 PG metal + M7 pins per supply net, collected once after pdngen (before any publish)",
         "array set pgp_m7 {}",
         "foreach on [$pgp_b getNets] {",
         "  if {[$on getSigType] ni {POWER GROUND}} continue",
         "  set rs {}",
         "  foreach sw [$on getSWires] { foreach s [$sw getWires] {",
         "    if {[$s isVia] || [$s getTechLayer] ne $pgp_lay} continue",
         "    lappend rs [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]]",
         "  } }",
         "  set ot [$pgp_b findBTerm [$on getName]]",
         '  if {$ot ne "NULL" && $ot ne ""} {',
         "    foreach bp [$ot getBPins] { foreach x [$bp getBoxes] {",
         "      if {[$x getTechLayer] eq $pgp_lay} { lappend rs [list [$x xMin] [$x yMin] [$x xMax] [$x yMax]] }",
         "    } }",
         "  }",
         "  set pgp_m7([$on getName]) $rs",
         "}",
         "proc pgp_check {who net a b c d} {",
         "  global pgp_m7",
         "  foreach on [array names pgp_m7] {",
         "    if {$on eq [$net getName]} continue",
         "    foreach r $pgp_m7($on) {",
         "      lassign $r p q u v",
         "      if {$u <= $a || $p >= $c || $v <= $b || $q >= $d} continue",
         "      error \"OT_PG_PUBLISH $who: [$net getName] M7 box ($a $b $c $d) overlaps $on M7 ($p $q $u $v)\"",
         "    }",
         "  }",
         "}",
         "proc pgp_publish {pat} {",
         "  global pgp_b pgp_lay pgp_pins pgp_insts",
         "  set hit 0",
         "  foreach i [$pgp_b getInsts] {",
         "    if {![regexp -- $pat [$i getName]]} continue",
         "    incr hit",
         "    set m [$i getMaster]; set bb [$i getBBox]; set o [$i getOrient]",
         "    set X [$bb xMin]; set Y [$bb yMin]; set W [$m getWidth]; set H [$m getHeight]",
         "    set k 0",
         "    foreach it [$i getITerms] {",
         "      set mt [$it getMTerm]; set use [$mt getSigType]",
         '      if {$use ne "POWER" && $use ne "GROUND"} continue',
         "      set who \"[$i getName]/[$mt getName]\"",
         "      set n [$it getNet]",
         '      if {$n eq "NULL" || $n eq ""} { error "OT_PG_PUBLISH $who: $use pin is on no net" }',
         '      if {[$n getSigType] ne $use} { error "OT_PG_PUBLISH $who: master USE $use but net [$n getName] is [$n getSigType]" }',
         "      set bt [$pgp_b findBTerm [$n getName]]",
         '      if {$bt eq "NULL" || $bt eq ""} { error "OT_PG_PUBLISH $who: no tile pin [$n getName] (pdngen -pins)" }',
         '      if {[$bt getNet] ne $n} { error "OT_PG_PUBLISH $who: tile pin [$bt getName] is not on net [$n getName]" }',
         "      foreach mp [$mt getMPins] { foreach x [$mp getGeometry] {",
         "        if {[$x isVia] || [$x getTechLayer] ne $pgp_lay} continue",
         "        lassign [pgp_xf $o $W $H [$x xMin] [$x yMin] [$x xMax] [$x yMax]] a b c d",
         "        set a [expr {$a+$X}]; set b [expr {$b+$Y}]; set c [expr {$c+$X}]; set d [expr {$d+$Y}]",
         "        pgp_check $who $n $a $b $c $d",
         "        set bp [odb::dbBPin_create $bt]",
         "        odb::dbBox_create $bp $pgp_lay $a $b $c $d",
         "        $bp setPlacementStatus FIRM",
         "        incr k; incr pgp_pins",
         "      } }",
         "    }",
         f'    if {{$k == 0}} {{ error "OT_PG_PUBLISH [$i getName]: no {CORE_PG_PUBLISH} PG pin shape" }}',
         "    incr pgp_insts",
         "  }",
         '  if {$hit == 0} { error "OT_PG_PUBLISH: no instance matches $pat" }',
         "}"]
    for inst in insts:
        L.append(f"pgp_publish {_pdn_inst_patterns([inst])}   ;# {inst}")
    L += [f'puts "OT_PG_PUBLISH macros=$pgp_insts/{len(insts)} pins=$pgp_pins layer={CORE_PG_PUBLISH}"',
          f'if {{$pgp_insts < {len(insts)}}} {{ error "OT_PG_PUBLISH: published $pgp_insts of {len(insts)} macros" }}',
          "}"]
    return "\n".join(L) + "\n"


def core_pg_on(P, tn):
    """PG-CORECONN-2 class fix (DIE-S81-51 11-03): core_pg_connect is DEFAULT-ON.  Unset -> True (implicit), explicit
    false keeps the legacy kit bytes.  S81 plan_h2_2249: 136/158 macro-placing types never set it, so 18,993 placed
    macro PG pin sets got no via from the tile grid (physical open; sign-off 'pg' is a logical ITerm->net census and
    does not see it)."""
    v = P.types[tn].get("core_pg_connect")
    return True if v is None else bool(v)


def _core_pg_strict(P, tn):
    """explicit core_pg_connect: true keeps the hard error on a macro LEF without a PG connect layer; the implicit
    default skips such a macro with a pdn.tcl comment (reported PG-MACRO-UNREACHABLE)."""
    return P.types[tn].get("core_pg_connect") is True


def core_pg_grids(P, tn, macros, root=None, exclude=()):
    """pdn.tcl lines of an opt-in type (core_pg_connect): one CORE macro grid per PG pin layer over the type's placed
    macros (hard_cores + hardened contents, minus `exclude` = PHY-domain macros), add_pdn_connect pin layer -> tile
    strap layer.  [] when switched off or the type places no macro.  The implicit default leaves out, with a pdn.tcl
    comment, a view without a connect layer, and a view with a strap-layer OBS none of whose strap crossings can via a
    supply at this placement (core_pg_unreached; reported by core_pg_findings, never an error).  Explicit true raises
    on a view without a connect layer."""
    if not core_pg_on(P, tn):
        return []
    import cores as C
    groups, skipped, published = {}, [], []
    why = {}                       # placed inst -> reason it is in no macro grid (PG-EDGE-HALO-2 receipt)
    halo = core_pg_halos(P, tn)
    strict = _core_pg_strict(P, tn)
    for m in macros:
        inst, lef = m[0], m[2]
        if inst in exclude:
            why[inst] = "PHY-domain macro: landed in the PHY region grid with -halo 0"
            continue
        try:
            path = C.resolve(lef, root)
            mode = core_pg_mode(path, strict)
        except ValueError as ex:
            if strict:
                raise
            skipped.append((inst, str(ex)))
            why[inst] = f"skipped, no landable PG geometry: {str(ex)[:100]}"
            continue
        if mode[0] == "publish":
            published.append(inst)
            why[inst] = "M7 publish path (PG-CORECONN-3): no macro grid"
            continue
        lo, hi = mode[1:]
        if not strict and hi in macro_obs_layers(path):
            pdn, ll = core_pg_tile_pdn(P.types[tn])
            if core_pg_unreached(pdn, [m], ll, root)[0]:
                skipped.append((inst, f"{path}: {lo} PG pins buried under OBS on {hi}; no landing for core_pg_connect"))
                why[inst] = f"skipped, {lo} PG pins buried under OBS on {hi}"
                continue
        groups.setdefault(mode[1:] + (halo.get(inst, 0.0),), []).append(inst)
    for ln in _halo_default_census(P, tn, {i for g in groups.values() for i in g}, why):
        print(ln, file=sys.stderr)
    t = [f"# PG-CORECONN-2 (default-on): macro {i} skipped, view has no landable PG geometry: {e[:200]}"
         for i, e in skipped]
    t += [f"# PG-CORECONN-3: macro {i} M7 PG straps published as tile VDD/VSS pins (pg_publish.tcl); die M8 lands them"
          for i in published]
    for (lo, hi, h), insts in sorted(groups.items(), key=lambda kv: (int(kv[0][0][1:]), kv[0][2])):
        g = f"core_pg_{lo}" if not h else f"core_pg_{lo}_h{round(h * 1000)}"
        hs = "0" if not h else _fmt_um(h)
        t += [f"# PG-CORECONN-1 (core_pg_connect): {len(insts)} placed macro(s) with {lo} PG pins onto the tile {hi} straps"
              + ("" if not h else f"; PG-EDGE-HALO-1: tile straps stop {hs} um short of these macros (hard_cores[].pg_halo_um)"),
              f"define_pdn_grid -macro -name {{{g}}} -instances {{{_pdn_inst_patterns(insts)}}} -voltage_domains {{CORE}} -halo {{{hs}}}",
              f"add_pdn_connect -grid {{{g}}} -layers {{{lo} {hi}}}"]
    return t


# PDN-FAST-INSTS 12-25 (KVLEAF): define_pdn_grid -macro -instances runs one regexp over ALL instance names per pattern.  183
# macros x 8.6 M instances took about an hour of the KV leaf's power grid step.  From this many patterns on, pdn.tcl first
# sources pdn_fast_insts.tcl (direct lookup of literal names, same grids).  Kits with fewer patterns keep their bytes.
PDN_FAST_INSTS_MIN = 50


def pdn_fast_insts_head(pdn):
    """the line put before a pdn.tcl text with many macro grid patterns, else ''"""
    n = sum(ln.count("{^") for ln in pdn.splitlines() if ln.startswith("define_pdn_grid -macro "))
    return "" if n < PDN_FAST_INSTS_MIN else f"source /work/pdn_fast_insts.tcl ;# PDN-FAST-INSTS: {n} macro patterns\n"


def _fmt_um(v):
    return f"{float(v):.4f}".rstrip("0").rstrip(".")


# PG-EDGE-HALO-1 (QC-STA-CLK 11-24; FABLE-CLOSURE lever 5 11-20 pilot, QC-SUST-MACRO-1119 R4 E3 PDN proof): opt-in
# hard_cores[].pg_halo_um > 0 puts that placed macro in its own core_pg macro grid with pdngen -halo h, so the tile PG
# straps stop h um short of the macro instead of at its edge.  Cores that put M5 signal pins on every M5 track of an
# edge (st_a regions, cland S cores) otherwise land ~2/15 of those pins under the 4.32-um tile M5 VDD/VSS stripes, whose
# ends sit 0.1 um off the edge under an M6 strap: the pins have no escape and DRT leaves Short/Spacing (st_a: 72 DRC,
# all M5).  The M6 straps over the core (its M5 PG pins -> M6 connect) are unchanged.  Unset/0 = kit bytes unchanged.
# PG-EDGE-HALO-2 12-18 (KV-PV-REBUILD): the halo above was opt-in per kit (type overlay via kit_wave --overlay), and the KV kits
# were generated without it.  Measured on routed kv3_pv_v4 (and v6, v6n, v7, v3e): 4-24 M5 VSS/signal Shorts of 20-24 x 35-40 nm at
# the cland _ns top face; the VSS shape is the tile M5 strap (0.12 um, pitch 4.32) that pdngen -halo 0 starts 96 nm above the macro
# (strap [1712.724, 66.684, ..] over macro top 66.588), touching the signal wire to the face pin.  Pilot kv3_pv_v5 with halo 1.296:
# strap shorts 13 -> 0, router DRC 57 -> 3.  So a kv_cland_w<W>_ns_* hard core whose row has no (or null) pg_halo_um gets KV_CLAND_NS_HALO_UM;
# any explicit value (an overlay's, or 0 = opt out) wins.  Other cores and modules are unchanged.
import pg_halo_default as _PHD  # noqa: E402  (PG-EDGE-HALO-2: one class + value, shared with kv_cland_pghalo_overlay)
KV_CLAND_NS_MODULE = _PHD.NS_MODULE
KV_CLAND_NS_HALO_UM = _PHD.HALO_UM
_halo_defaulted = _PHD.defaulted


def core_pg_halos(P, tn):
    """{placed macro inst (physical_inst or inst): pg_halo_um} of the type's hard_cores with a halo > 0, the PG-EDGE-HALO-2
    default (kv_cland _ns cores with no / null pg_halo_um) included."""
    out = {}
    for c in P.types[tn].get("hard_cores", []):
        h = _PHD.effective_halo_um(c)
        if h > 0:
            out[c.get("physical_inst") or c["inst"]] = h
    return out


def core_pg_halo_defaults(P, tn):
    """[placed inst] whose halo comes from the PG-EDGE-HALO-2 default"""
    return [c.get("physical_inst") or c["inst"] for c in P.types[tn].get("hard_cores", []) if _halo_defaulted(c)]


def _halo_default_census(P, tn, landed, reasons):
    """PG-EDGE-HALO-2 receipt lines (stderr; pdn.tcl stays byte-identical to the overlay kit).  Denominator = every core that
    takes the default plus every contents[] row placing an _ns master (which no pg_halo_um reaches); each one that did not land in
    a halo grid is named with its reason."""
    dset = core_pg_halo_defaults(P, tn)
    rows = [(c.get("inst"), "contents[] row places an _ns master: pg_halo_um is a hard_cores[] key, the default does not reach it")
            for c in P.types[tn].get("contents", []) or []
            if isinstance(c, dict) and c.get("lef")
            and any(KV_CLAND_NS_MODULE.match(str(c.get(k) or "")) for k in ("physical_master", "module"))]
    if not dset and not rows:
        return []
    miss = [(i, reasons.get(i, "not among the type's placed macros")) for i in dset if i not in landed] + rows
    n = len(dset) + len(rows)
    out = [f"PG-EDGE-HALO-2 type {tn}: pg_halo_um defaulted to {KV_CLAND_NS_HALO_UM:g} um: {n - len(miss)} of {n} kv_cland _ns "
           "core(s) landed in a halo grid; set pg_halo_um explicitly (0 = off) to override"]
    out += [f"PG-EDGE-HALO-2 type {tn}: NOT LANDED {i}: {why}" for i, why in miss]
    return out


def core_pg_unconnected(pdn, macros, root=None, exclude=(), strict=True, published=()):
    """[(inst, pin_layer, tile_layer)] placed non-PHY macros of `macros` that no macro grid of the pdn.tcl text lands
    (no define_pdn_grid -macro whose -instances matches the instance with an add_pdn_connect on its LEF PG layer to
    the strap layer above), a macro whose pins no rule can reach included.  [] = every macro PG pin layer is
    connected."""
    import cores as C
    grids, conns = {}, {}
    for m in re.finditer(r"define_pdn_grid -macro -name \{(\S+?)\} -instances \{(.*)\} -voltage_domains", pdn):
        grids[m[1]] = [re.compile(p) for p in re.findall(r"\{(\^.*?\$)\}", m[2])]   # ODB-name regexes
    for m in re.finditer(r"add_pdn_connect -grid \{(\S+?)\} -layers \{(M\d+) (M\d+)\}", pdn):
        conns.setdefault(m[1], set()).add((m[2], m[3]))
    bad = []
    for inst, _mod, lef, *_ in macros:
        if inst in exclude:
            continue
        try:
            mode = core_pg_mode(C.resolve(lef, root), strict)
        except ValueError as ex:
            if strict:
                raise
            bad.append((inst, "unreachable", str(ex)))
            continue
        if mode[0] == "publish":      # PG-CORECONN-3: landed by the die M8 grid iff pg_publish.tcl publishes it
            if inst not in published:
                bad.append((inst, mode[1], "die M8 (not published)"))
            continue
        lo, hi = mode[1:]
        name = re.sub(r"(?<!\\)([\[\]])", r"\\\1", inst)
        if not any((lo, hi) in conns.get(g, ()) and any(r.match(name) for r in pats) for g, pats in grids.items()):
            bad.append((inst, lo, hi))
    return bad


def phy_vss_bridge_hook_tcl(rects):
    """POST_PDN hook of pg_phy_vss_bridge.tcl (rects = PHY region [x0, y0, x1, y1] um); global scope, a failure is a line (the PG check judges)"""
    return ("# GENERATED by tools/die_plan/gen.py phys (PG-PHY-VSS-BRIDGE): POST_PDN_TCL is sourced inside a proc: run at global scope\n"
            "set ::pvb_rects {%s}\n" % " ".join("{%s}" % " ".join("%g" % v for v in r) for r in rects) +
            "uplevel #0 {if {[catch {source /work/pg_phy_vss_bridge.tcl} pvb_err]} { puts \"PHY_VSS_BRIDGE WARNING not applied: $pvb_err\" }}\n")


def phy_pg_pdn(P, tn, doms, macros, root=None, core_grids=False):
    """Partition PDN with separate PHY supply regions (OWNER decision 7; OpenROAD voltage regions, the die-level form is
    pg_regions.pdn_tcl).  CORE keeps the abutment-continuous grid of PDN everywhere outside the regions (pdngen cuts the
    core domain at other domains' regions); each region gets its own net (VDDPHY) + VSS: M6/M7 straps at the same
    die-phase widths / pitches (M7 exported as pins, so the abstract carries VDDPHY M7 only inside the region and the
    die M8/M9 VDDPHY mesh of die.pg.domains lands on it), a macro grid landing M6 on the macro's top-layer PG pins, and
    a hard placement blockage (no std cell in the region: it has no core followpins).  Content macros outside regions
    get a CORE macro grid (their M4 PG pins -> core M5 straps)."""
    root = Path(root) if root is not None else view_root()
    phy_insts = sorted({i for d in doms for i in d[4]})
    phy_layers = {m[0]: _macro_pg_layers(_CR.resolve(m[2], root)) for m in macros if m[0] in phy_insts}
    for name, pw, gd, r, mac in doms:
        nov = [i for i in mac if i not in phy_layers]
        if nov:     # S81-KITS-G 10-30: was a raw KeyError (u_phy status 'rework', no lef/lib in the plan)
            raise ValueError(f"PG domain {name} ({tn}): powered content {nov} has no macro view (lef/lib) in this kit")
    core_macros = [m[0] for m in macros if m[0] not in phy_insts]
    excl = "|".join(_tcl_re(i) for i in phy_insts)
    t = ["# GENERATED by tools/die_plan/gen.py phys: partition PDN with separate PHY supply regions (gen_phys.phy_pg_pdn).",
         "source /work/keepout_phys.tcl", "set b [ord::get_db_block]", "set dbu [[ord::get_db_tech] getDbUnitsPerMicron]"]
    for net in sorted({d[1] for d in doms} - {"VDD"}):
        t += [f"set n [$b findNet {net}]", f'if {{$n eq "NULL"}} {{ set n [odb::dbNet_create $b {net}] }}',
              "$n setSigType POWER; $n setSpecial"]
    t += [f"add_global_connection -net {{VDD}} -inst_pattern {{^(?!({excl})$).*}} -pin_pattern {{^VDD$}} -power"
          if phy_insts else "add_global_connection -net {VDD} -inst_pattern {.*} -pin_pattern {^VDD$} -power"]
    for name, pw, gd, r, mac in doms:
        if not mac:
            continue
        t += [f"add_global_connection -net {{{pw}}} -inst_pattern {{^({'|'.join(_tcl_re(i) for i in mac)})$}} "
              f"-pin_pattern {{^VDD$}} -power"]
    t += ["add_global_connection -net {VSS} -inst_pattern {.*} -pin_pattern {^VSS$} -ground", "global_connect",
          "set_voltage_domain -name {CORE} -power {VDD} -ground {VSS}"]
    for k, (name, pw, gd, r, mac) in enumerate(doms):
        rn = f"ot_phy_pg_{k}"
        t += [f"set region [odb::dbRegion_create $b {rn}]",
              f"odb::dbBox_create $region " + " ".join(f"[expr {{round({v:g}*$dbu)}}]" for v in r),
              f"set_voltage_domain -name {{{rn}}} -region {{{rn}}} -power {{{pw}}} -ground {{{gd}}}"]
    t += [ln for ln in PDN.splitlines()[5:] if ln.strip()]       # the CORE grid of PDN (after its global connects)
    for k, (name, pw, gd, r, mac) in enumerate(doms):
        rn = f"ot_phy_pg_{k}"
        if mac and len({phy_layers[i] for i in mac}) != 1:
            raise ValueError(f"PG domain {name}: mixed PHY PG interfaces require separate grids")
        t += [f"# PHY supply region {name}: {pw}/{gd} over {' '.join(mac)} (die.pg.domains, OWNER decision 7)",
              f"define_pdn_grid -name {{{rn}}} -voltage_domains {{{rn}}} -pins {{M7}}",
              f"add_pdn_stripe -grid {{{rn}}} -layer {{M6}} -width {{0.288}} -spacing {{0.096}} -pitch {{4.32}} -offset {{1.968}}",
              f"add_pdn_stripe -grid {{{rn}}} -layer {{M7}} -width {{0.288}} -spacing {{0.096}} -pitch {{8.64}} -offset {{4.128}}",
              f"add_pdn_connect -grid {{{rn}}} -layers {{M6 M7}}",
              *([f"define_pdn_grid -macro -name {{{rn}_macro}} -instances {{{_pdn_inst_patterns(mac)}}} -voltage_domains {{{rn}}} -halo {{0}}",
                 f"add_pdn_connect -grid {{{rn}_macro}} -layers {{{phy_layers[mac[0]]}}}"] if mac else
                [f"# off-model PHY body (type phy_pg_offmodel): no macro in {name}, region straps + blockage only"]),
              f"odb::dbBlockage_create $b " + " ".join(f"[expr {{round({v:g}*$dbu)}}]" for v in r),
              "ot_clear_keepout_physical $b [list [list " + " ".join(f"[expr {{round({v:g}*$dbu)}}]" for v in r) + "]] phy_supply_region"]
    if core_grids:      # core_pg_connect: per-LEF-layer CORE macro grids (core_pg_grids) replace the M4-only grid
        t += core_pg_grids(P, tn, macros, root, exclude=set(phy_insts))
    elif core_macros:
        t += ["# CORE content macros: M4 PG pins onto the core M5 straps",
              f"define_pdn_grid -macro -name {{core_macros}} -instances {{{_pdn_inst_patterns(core_macros)}}} -voltage_domains {{CORE}} -halo {{0}}",
              "add_pdn_connect -grid {core_macros} -layers {M4 M5}"]
    return "\n".join(t) + "\n"


def signed_mean_core_taps(P, tn):
    """Select measured means for explicitly SIGNED early or internal core CTS metadata."""
    ck = P.types[tn].get("clock", {}) or {}
    taps = [tp for tp in ck.get("taps", []) or [] if tp.get("kind") == "core"]
    return bool(ck.get("core_taps") in ("early", "internal") and taps and P.types[tn].get("hard_cores")
                and all("insertion_ff_ps" in tp and str(tp.get("budget_owner", "")).startswith("SIGNED") for tp in taps))


def internal_core_taps_estimate(P, tn):
    """DIE-KV-60/taps (COORD 11-01 class event, default-on): clock.core_taps 'internal' whose core taps are not all
    SIGNED takes the estimate form the other dies use for unsigned early taps (budget_owner = the core or a plan
    budget): the legacy kit path, no mean contract.  Explicit parent_budget taps keep the --trial early-only rule."""
    ck = P.types[tn].get("clock", {}) or {}
    taps = [tp for tp in ck.get("taps", []) or [] if tp.get("kind") == "core"]
    return bool(ck.get("core_taps") == "internal" and taps and not signed_mean_core_taps(P, tn)
                and not any(str(tp.get("budget_owner", "")).startswith("parent_budget") for tp in taps))


def core_mean_contract_options(P, tn, trial=False):
    """COORD 10-28 03:35: explicit parent budgets may drive non-release probes.

    Existing plans keep their legacy path. Parent-budget early taps take the selected
    view's explicit TT/FF contract (or the plan's own budget when the view has none) in
    trial and release kits alike, as a labelled estimate (signed=False,
    release_qualified=False). The contract reader still rejects ETM extrema as means.
    """
    if signed_mean_core_taps(P, tn):
        return dict(mean_contract=True, require_signed=True)
    ck = P.types[tn].get("clock", {}) or {}
    if ck.get("core_taps") == "internal":
        if internal_core_taps_estimate(P, tn):
            # DIE-KV-60/taps 11-01 (COORD class event, 12.27 default-on): a core not yet SIGNED keeps the estimate
            # form of every early-tap die (plan insertion; legacy kit rows labelled signed=False /
            # release_qualified=False); the type takes SIGNED means once all its cores are signed.
            return dict(mean_contract=False, require_signed=True)
        import core_clock_contract as CC
        raise CC.ContractError(f"{tn}: internal core CTS requires explicit SIGNED TT/FF mean metadata")
    taps = [tp for tp in ck.get("taps", []) or [] if tp.get("kind") == "core"]
    budget = bool(ck.get("core_taps") == "early" and taps and P.types[tn].get("hard_cores")
                  and all("insertion_ff_ps" in tp and
                          str(tp.get("budget_owner", "")).startswith(("SIGNED", "parent_budget"))
                          for tp in taps)
                  and any(str(tp.get("budget_owner", "")).startswith("parent_budget") for tp in taps))
    if budget:
        # KIT-TRIAGE-1/G3 11-01 (class, default-on; OWNER 12.28b closure first): a release kit of a type whose early core
        # taps carry parent_budget means takes the same estimate form as a --trial kit (12.3 current-real-view latency,
        # 12.4a declared budget, labelled): rows signed=False / release_qualified=False; SIGNED means replace them once
        # the core view is signed.  The tap-vs-selected-mean and liberty-identity checks stay in force.
        return dict(mean_contract=True, require_signed=False)
    return dict(mean_contract=False, require_signed=True)


def core_physical_rows(P, tn, rows):
    """Label clock model consumers by their declared physical identities.

    Contracts are loaded by logical identity first. Preserve that identity for
    provenance; change only the consumer name used by kit taps/STA, not means,
    corners, pin names, source qualification or clock schedules.
    """
    aliases = {c["inst"]: content_physical_identity(c)[0]
               for c in P.types[tn].get("hard_cores", [])
               if "physical_inst" in c or "physical_master" in c}
    return [dict(r, logical_inst=r["inst"], inst=aliases[r["inst"]])
            if r["inst"] in aliases and aliases[r["inst"]] != r["inst"] else r
            for r in rows]


def apply_core_pin_lead(P, tn, rows):
    """S81-COL-CLK-1116 (Spec 0 part 2, default off): clock.core_pin_lead_ps [{module_re, pin, lead_ps}] declares a physical
    clock pin arrival LEAD for matching hard-core pins (S81 col ROMs: 255 ps; the ROM has no internal tree and its read side
    launches 270-370 ps after its capture pin).  tap_balance.tcl then hangs the pin at target - lead.  rise_ps/fall_ps (and the
    mean-contract TT/FF corner means) rise by the lead; FF scales by the type's bound FF/TT insertion ratio.  The SDC is
    unchanged.  Rows are returned as copies; an absent key leaves the rows (and the kit) byte-identical."""
    spec = P.types[tn].get("clock", {}).get("core_pin_lead_ps")
    if not spec or not rows:
        return rows
    ratio = None
    out = []
    for r in rows:
        # USKEW-1 (S81-GEOM-OPUS 11-18): optional inst_re narrows a row to named instances (plan or physical name), and a
        # negative lead_ps is a declared LAG: tap_balance pads that pin later by |lead| (useful skew on a capture pin)
        lead = sum(float(sp["lead_ps"]) for sp in spec
                   if re.fullmatch(sp["module_re"], str(r.get("module", ""))) and sp["pin"] == r["pin"]
                   and ("inst_re" not in sp or any(re.fullmatch(sp["inst_re"], str(v))
                                                    for v in (r.get("logical_inst"), r.get("inst")) if v)))
        if not lead:
            out.append(r)
            continue
        if ratio is None:
            ib = insertion_binding(P, tn)
            ratio = ib["ff"] / ib["tt"]
        r = dict(r, rise_ps=round(r["rise_ps"] + lead, 2), lead_ps=lead)
        if "fall_ps" in r:
            r["fall_ps"] = round(r["fall_ps"] + lead, 2)
        if "corners" in r:
            c = {k: dict(v) for k, v in r["corners"].items()}
            c["tt"]["mean_ps"] = round(c["tt"]["mean_ps"] + lead, 2)
            c["ff"]["mean_ps"] = round(c["ff"]["mean_ps"] + lead * ratio, 2)
            r["corners"] = c
            r["lead_basis"] = "declared_lead"
        else:
            r["basis"] = "declared_lead"
        out.append(r)
    return out


def legacy_core_tap_targets(tn, rows, taps, means=None):
    """CORE-TAP-BUDGET 11-24 (FABLE-RC-ALL 701c4a59, HEAD-WEST 00:41; class, default-on): on the legacy path (core taps
    without a SIGNED / parent_budget owner) the core rows carried the liberty ETM max_clock_tree_path (an extremum, not
    a pin-register mean) as the pin target tap_balance.tcl aims the core clock pin at (target - row).  HEAD hd_lep0N /
    _w: ETM 612.07 vs tap 553.42 vs signed mean 558.17 -> the pair-core pin hung ~54-59 ps early (56-79 ps measured).
    A pin that HAS an early core tap now takes, in this order: the selected view's SIGNED TT mean (means
    {(inst, pin): ps}, core_clock_contract.load require_signed), else the tap's plan insertion (the budget the SDC
    delivers).  Untapped (grid) pins keep the ETM bound.  The row keeps etm_max_bound_ps; rows stay signed=False /
    release_qualified=False (the type is not on the mean path until its taps carry SIGNED owners: plan row via
    core_tap_retarget.py apply).  Mutates rows; returns the changed rows."""
    ins = {}
    for _n, inst, pin, _e, insertion in taps:
        ins.setdefault((inst, pin), float(insertion))
    means = means or {}
    out = []
    for r in rows:
        key = (r["inst"], r["pin"])
        v = ins.get(key, ins.get((r["inst"], "*")))
        if v is None:
            continue
        basis = "plan_core_tap_insertion"
        if key in means:
            v, basis = float(means[key]), "signed_view_mean"
        if abs(float(r["rise_ps"]) - v) <= .005:
            continue
        r.update(etm_max_bound_ps=r["rise_ps"], rise_ps=round(v, 2), fall_ps=round(v, 2), basis=basis)
        print(f"OT_CORE_TAP_LEGACY {tn} {r['inst']}/{r['pin']} {r['tap']}: pin target ETM {r['etm_max_bound_ps']:g} -> "
              f"{basis} {v:g} (tap insertion {ins.get(key, ins.get((r['inst'], '*'))):g}; no SIGNED/parent_budget "
              f"budget_owner; CORE-TAP-BUDGET)")
        out.append(r)
    return out


def legacy_signed_means(P, tn, root, taps):
    """{(physical inst, pin): SIGNED TT mean} of the hard cores that carry an early core tap and whose selected view has a
    SIGNED contract (core_clock_contract.load, require_signed); cores without one are skipped (plan insertion is used)."""
    import core_clock_contract as CC
    tapped = {inst for _n, inst, _p, _e, _i in taps}
    out = {}
    for c in P.types[tn].get("hard_cores", []) or []:
        phys = content_physical_identity(c)[0] if ("physical_inst" in c or "physical_master" in c) else c["inst"]
        if phys not in tapped or "lib" not in c:
            continue
        try:
            con = CC.load(c, root, require_signed=True, plan_type=P.types[tn])
        except Exception:  # noqa: BLE001 -- ContractError / missing view: no signed mean, plan insertion stays
            continue
        for pin, v in con.items():
            if v.get("signed"):
                out[(phys, pin)] = v["corners"]["tt"]["mean_ps"]
    return out


def core_latency_files(P, tn, kd, root=None, mean_contract=False, require_signed=True):
    """Write authoritative TT/FF boundary-register mean contracts for hard cores.

    Opt in with mean_contract=True; strict release export requires matching SIGNED measurements.
    The scalar CTS file uses TT; the JSON and FF file retain corner/source basis.
    ETM max_clock_tree_path is never substituted for a pin-register mean.
    """
    import core_clock_contract as CC
    rows = []
    if P.types[tn].get("hard_cores"):
        if mean_contract:
            rows = CC.latency_table(P, tn, root, require_signed=require_signed)
        else:
            # Existing kits retain their historical bound until their owner opts
            # into a measured mean or an explicit first-route parent budget.
            import cores as C
            rows = C.latency_table(P, tn, root)
            for row in rows:
                row.update(basis="legacy_etm_max_bound", signed=False, release_qualified=False)
    rows = core_physical_rows(P, tn, rows)
    if mean_contract:
        native_models = core_physical_rows(P, tn, CC.native_clock_models(P, tn, root))
        if native_models:
            (kd / "native_clock_models.json").write_text(json.dumps(dict(
                type=tn, rows=native_models), indent=1) + "\n")
    pending_view = []
    taps = core_tap_rows(P, tn, pending=pending_view)
    if pending_view:   # HBM-STREETS-3: PENDING-VIEW cores are reported, never PASS; retap when the signed view lands
        (kd / "merged_clock_pending_view.json").write_text(json.dumps(dict(
            type=tn, status="PENDING-VIEW", rule="COORD 10-27 19:12 HBM-STREETS-2 ruling 1", rows=pending_view),
            indent=1) + "\n")
    rebound = core_tap_view_report(P, tn) if taps and not mean_contract else []
    if rebound:
        (kd / "core_tap_view.json").write_text(json.dumps(dict(type=tn, rows=rebound), indent=1) + "\n")
        for r in rebound:
            print(f"OT_CORE_TAP_PIN {tn} {r['port']} {r['inst']} plan {r['plan_pin']} -> view {r['view_pin']} "
                  f"insertion {r['plan_insertion_ps']:g} -> {r['view_insertion_ps']:g} early {r['plan_early_ps']:g} -> {r['early_ps']:g}")
            if r["clamped"]:
                print(f"OT_CORE_TAP_CLAMP {tn} {r['port']} {r['inst']}/{r['view_pin']}: view insertion {r['view_insertion_ps']:g} "
                      f"needs more than the {r['early_ps']:g} ps a tap can deliver (die STA target, not a stop)")
    if rows and not mean_contract:
        by_pin = {(i, p): n for n, i, p, _e, _s in taps}
        for r in rows:
            if r.get("tap") == "grid" and (r["inst"], r["pin"]) in by_pin:
                r["tap"] = by_pin[(r["inst"], r["pin"])]
        legacy_core_tap_targets(tn, rows, taps, legacy_signed_means(P, tn, root, taps) if taps else None)
    if mean_contract:
        for _port, inst, pin, _early, insertion in taps:
            matching = [r for r in rows if r["inst"] == inst and (pin == "*" or r["pin"] == pin)]
            if not matching or any(abs(r["rise_ps"] - insertion) > .01 for r in matching):
                raise CC.ContractError(f"{tn}/{inst}.{pin}: planned early core tap does not match selected TT mean; regenerate from means")
    rows = apply_core_pin_lead(P, tn, rows)
    if rows:
        (kd / "core_latency.json").write_text(json.dumps(dict(type=tn, edge="rise", target_ps=P.clock["insertion_ps"],
                                                              rows=rows), indent=1) + "\n")
        (kd / "core_latency.txt").write_text(
            ("# inst pin mean_pin_register_insertion_ps tap (TT; corner/source basis in JSON)\n" if mean_contract else
             "# inst pin ETM_MAX_BOUND_ps tap (legacy diagnostic, NOT a mean/SIGNED contract; early-core-tapped pins carry "
             "the plan tap insertion, CORE-TAP-BUDGET)\n") +
            "".join(f"{r['inst']} {r['pin']} {r['rise_ps']:g} {r['tap']}\n" for r in rows))
    if rows and mean_contract:
        (kd / "core_latency_ff.txt").write_text(
            "# inst pin mean_pin_register_insertion_ps tap (FF; corner/source basis in JSON)\n" +
            "".join(f"{r['inst']} {r['pin']} {r['corners']['ff']['mean_ps']:g} {r['tap']}\n" for r in rows))
    sched = core_tap_schedule(P, tn)
    if sched:
        (kd / "core_sched.txt").write_text("# inst pin schedule_ps   (GENERATED; plan clock.taps[kind core].schedule_ps, CORE-SCHED)\n" +
                                           "".join(f"{i} {p} {v:g}\n" for i, p, v in sched))
    if taps:
        (kd / "core_taps.txt").write_text("# port inst pin|* early_ps insertion_ps   (GENERATED; CP2 early core taps)\n" +
                                          "".join(f"{n} {i} {p} {e:g} {ins:g}" +
                                                  (" exact" if any(p in tp.get("merged_clock_ports", []) and
                                                   (tp["name"] == i or tp["name"].startswith(i + ".")) for tp in P.types[tn].get("clock", {}).get("taps", [])) else "") + "\n"
                                                  for n, i, p, e, ins in taps))
    return dict(rows=rows, taps=taps, sched=sched)


def core_tap_schedule(P, tn):
    """CORE-SCHED (HEAD-WEST 11-24, opt-in): [(core inst, clock pin, ps)] of the early core taps that declare
    schedule_ps != 0: the balancer aims that core pin schedule_ps LATER than the common target (a declared useful-skew
    schedule; the signed insertion and the spine early shift are unchanged).  Whole-core (`<inst>`) and one-pin
    (`<inst>.<pin>`) taps only; a core_group / merged tap with schedule_ps is refused."""
    t = P.types[tn]
    insts = [c["inst"] for c in t.get("hard_cores", []) or []]
    physical = {c["inst"]: content_physical_identity(c)[0] for c in t.get("hard_cores", []) or []
                if "physical_inst" in c or "physical_master" in c}
    out = []
    for _n, _x, _y, tp in S.core_taps(P, tn):
        v = float(tp.get("schedule_ps", 0) or 0)
        if not v:
            continue
        if "core_group" in tp or tp.get("merged_clock_ports"):
            raise ValueError(f"type {tn}: core tap {tp.get('name')}: schedule_ps needs a whole-core or one-pin tap")
        nm = tp["name"]
        hit = None
        for i in sorted(insts, key=len, reverse=True):
            if nm == i:
                hit = (i, "*")
            elif nm.startswith(i + "."):
                hit = (i, nm[len(i) + 1:])
            if hit:
                break
        if not hit:
            raise ValueError(f"type {tn}: core tap {nm} names no hard_cores[] inst")
        out.append((physical.get(hit[0], hit[0]), hit[1], v))
    return out


def reg_spine_spec(P, tn):
    """DIE-HEAD-17 opt-in register spine of a type (partition_types.<t>.reg_spine, reg_spine.py spec) or None."""
    return P.types[tn].get("reg_spine") or None


def htree_stage_vclk_tcl(P, tn):
    """clock.htree: while TritonCTS builds the tap trees the virtual neighbour clock sits at the BASE (tap-tree) insertion; the
    trunk (clock_htree.tcl, last balance pass of cts_post.tcl) restores the golden re-based vclk with the SDC rewrite."""
    h = htree_cfg(P, tn)
    if not h:
        return ""
    ib = insertion_binding(P, tn)
    return ("# plan clock.htree: stage-only base vclk for CTS (tap trees only); clock_htree.tcl re-bases it after the trunk\n"
            f"set_clock_latency -source {t_lib(ib['tap_tt']):.4f} [get_clocks vclk]\n")


def htree_feed_um(P, tn):
    """explicit feed point [x, y] um of the region feed pin (plan clock.htree.feed_um), else None = die centre."""
    f = (P.clock.get("htree") or {}).get("feed_um")
    return [float(f[0]), float(f[1])] if f else None


HTREE_FEED_HALF_UM = 0.025       # um: feed pin half box; clock_htree.tcl derives its dbu box from the tech dbu


def htree_feed_pin(P, tn):
    """(port, x, y, layer) of the ONE region clock feed pin of an arm D type (plan clock.htree), None = off (default).  Same point as
    clock_htree.tcl: plan clock.htree.feed_um when inside the outline, else the outline centre."""
    h = htree_cfg(P, tn)
    if not h:
        return None
    w, hh = P.types[tn]["outline_um"]
    f = htree_feed_um(P, tn)
    x, y = f if f and 0 <= f[0] <= w and 0 <= f[1] <= hh else (w / 2.0, hh / 2.0)
    return (h["feed_pin"], round(x, 4), round(y, 4), h["layer"])


def die_clock_pins(P, tn):
    """DIE-LEVEL view of the clock taps of a type [(port, x, y)]: the one feed pin of an arm D type (clock_htree.tcl removes
    every clk / clk_t<i> / clk_c<k> tap port after CTS, so the hardened region exposes only the feed), else clock_pins +
    core_tap_pins (unchanged).  The KIT view (io.tcl, port_bind_pins, plan_pins, SDC lint) keeps tap_pins: the tap ports
    exist until the trunk replaces them."""
    f = htree_feed_pin(P, tn)
    return [f[:3]] if f else clock_pins(P, tn) + core_tap_pins(P, tn)


def die_normal_clock_pins(P, tn):
    """die-level view of clock_pins (grid taps only, no early core taps): the feed pin of an arm D type, else clock_pins unchanged."""
    f = htree_feed_pin(P, tn)
    return [f[:3]] if f else clock_pins(P, tn)


def die_tap_pins(P, tn):
    """DIE-LEVEL tap_pins: the kit pin list with the tap-port set replaced by the feed pin for an arm D type (identity otherwise)."""
    f = htree_feed_pin(P, tn)
    if not f:
        return tap_pins(P, tn)
    gone = {n for n, _x, _y in clock_pins(P, tn) + core_tap_pins(P, tn)}
    return [f[:3]] + [q for q in tap_pins(P, tn) if q[0] not in gone]


def clock_phase_tcl(P, tn, before_cts=False):
    """Estimate only LOCAL clock trees while they are ideal; clear before CTS.

    Port-specific network latencies persist in OpenSTA propagated-clock timing,
    so they must not be placed in the golden SDC or survive into CTS.

    PRECTS-CORE-TAPS 12-25 (found by KV-PV): the dedicated core taps get the estimate too.  They were left out because
    their source latency "already includes the core's internal tree"; but while a clock is ideal OpenSTA takes that tree
    (min/max_clock_tree_path) off the core's outputs and adds it to its inputs' requirement, so it counted twice: paths
    out of a core looked 180-380 ps too good and paths into it too bad.  tap_balance.tcl pads a core tap until the core's
    registers arrive with everybody else's, i.e. at the bound insertion; a port the spine delivers `early` ps ahead gets
    that much more on top.
    """
    ports = " ".join(n for n, _x, _y in clock_pins(P, tn))
    cores = {}
    sched = {(i, p): v for i, p, v in core_tap_schedule(P, tn)}   # a declared later target of one core
    for n, inst, pin, early, _ins in core_tap_rows(P, tn, pending=[]):
        cores.setdefault(n, float(early) + sched.get((inst, pin), 0.0))
    if before_cts:
        return ("# Clear only the pre-CTS LOCAL network estimate; preserve early core source latencies.\n"
                f"unset_clock_latency -clock clk [get_ports {{{' '.join([ports, *cores])}}}]\n"
                + ("# plan clock.tap_window: restore the golden per-tap window before the tree (propagated + CRPR)\n"
                   + tap_window_tcl(P, tn) if tap_window_ps(P, tn) else "") +
                "source /work/clock_taps.tcl\n"
                + ("source /work/clock_edge_split.tcl\n" if edge_split_ports(P, tn) else "")
                + htree_stage_vclk_tcl(P, tn))
    # PRECTS-INSERTION (PATHCENSUS-S81 11-29): the estimate is the type's BOUND pin-register insertion, the number vclk
    # (OT_VCLK_TT) and the CTS tap target carry, not the die budget.  With the die budget (250) against a 450 ps vclk every
    # input path was timed 200 ps worse than it is and every output path 200 ps better during placement.
    return ("# Pre-CTS ideal LOCAL tree insertion, matching the virtual neighbour clock budget.\n"
            "# Stage-only: pre_cts.tcl removes it before tree construction. Golden SDC stays unchanged.\n"
            f"set_clock_latency -clock clk {t_lib(insertion_binding(P, tn)['tt']):.4f} [get_ports {{{ports}}}]\n"
            + "".join(f"set_clock_latency -clock clk {t_lib(insertion_binding(P, tn)['tt'] + e):.4f} [get_ports {{{n}}}]\n" for n, e in cores.items())
            + ("# plan clock.tap_window: ideal clocks get no CRPR, so the window is zeroed until pre_cts.tcl\n"
               + tap_window_tcl(P, tn, value_ps=0.0) if tap_window_ps(P, tn) else ""))



def _nomcap_cfg(kd):
    """NOMCAP-1118 (OWNER r708): stage tools/die_plan/nomcap_libs into KIT/nomcap and return the config.mk lines that
    point the platform TC/BC/WC_NLDM_LIB_FILES at them (the design config is read before platforms/asap7/config.mk,
    whose *_NLDM_LIB_FILES are ?= defaults; every ORFS stage and kit STA reads those lists).  OT_NOMCAP=0 in the
    generator environment keeps the stock libraries."""
    import nomcap
    if not nomcap.enabled():
        return []
    nomcap.stage(Path(kd) / "nomcap")
    return nomcap.config_mk_lines("/work/nomcap")


def _hold_after_tt_on(env=None):
    """HOLD-AFTER-TT switch.  HEAD-HOLDFLIP-R1 11-29 (COORD FABLE-RC-HEAD 06:47 item 7, C-TT-REPAIR-AFTER-HOLD; A/B record
    tools/release/ab/HOLDFLIP-1129.json): default ON for every kit, RVT and multi-VT alike (TOOL-MULTIVT Fable review 11-29: the GRT
    TT setup repair sees no FF view, so an FF hold repair must follow it).  Gen env OT_HOLD_AFTER_TT=0 opts out; unset or empty = the
    default "1"; any other value = off (as before).  Safe by design: hold_after_tt_keep.py restores the pre-step DB when FF hold does not
    improve or TT setup falls more than OT_HOLD_AFTER_TT_SETUP_TOL_PS.  Effective only where the kit runs the GRT TT setup repair
    (OT_TT_SETUP_REPAIR grt|both) and has an FF hold margin (write_type_kit)."""
    env = os.environ if env is None else env
    v = (env.get("OT_HOLD_AFTER_TT", "1") or "").strip() or "1"
    return v == "1"


def _multivt_cfg(kd, env=None):
    """TOOL-MULTIVT 11-29 (OWNER ruling 11-29 via COORD: ASAP7 LVT + SLVT for types that have not closed, leakage accepted):
    gen env OT_MULTIVT = lvt | lvt+slvt -> stage KIT/multivt_platform.tcl (+ the LVT/SLVT r708 nomcap copies) and return the
    config.mk lines (tools/die_plan/multivt.py).  Unset -> [] and no writes: the kit is byte-identical to an RVT kit."""
    import multivt
    vts = multivt.vts_from_env(env)
    return multivt.stage(kd, vts, env) if vts else []


def _corner_libs(mlib, kd, corner):
    """kit macro timing views of CORNER (tt/ff) for the gate/sign-off lib lists; FAIL when a macro lacks that view."""
    out = []
    for f in mlib:
        m = re.match(r"^(.*)_(tt|typ|ff|ss)(\.lib(?:\.gz)?)$", Path(f).name)
        if not m:
            raise ValueError(f"macro lib {f}: no corner suffix")
        name = f"{m[1]}_{corner}{m[3]}"
        if not (kd / "macros" / name).is_file():
            raise ValueError(f"macro lib {f}: no {corner} view {name} in the kit")
        out.append(str(Path(f).parent / name))
    return out


def grt_nonport_hold_chain(kd, tool_dir=None, required=True):
    """KW-FIX-45 11-11 (DIE-HBM-100, opt-in OT_GRT_NONPORT_HOLD=1 in the gen environment / item_env): chain tools/grt_nonport_hold.tcl
    (input-start hold exclusion during the FF GRT repair only) at the END of the kit's effective PRE_GLOBAL_ROUTE_TCL.
    Reads the written config.mk, takes the LAST PRE_GLOBAL_ROUTE_TCL assignment as the base, writes /work/grt_pre_nonport.tcl
    (source base; source /work/grt_nonport_hold.tcl) and appends the override plus OT_GRT_NONPORT_HOLD = 1.  Never called
    without the opt-in, so other kits are byte-identical.  -> the base path chained."""
    kd = Path(kd)
    cfgp = kd / "config.mk"
    base = None
    for ln in cfgp.read_text().splitlines():
        m = re.match(r"^(?:override\s+)?export\s+PRE_GLOBAL_ROUTE_TCL\s*:?=\s*(\S+)\s*$", ln)
        if m:
            base = m.group(1)
    if base is None:
        if not required:                  # default-on: a kit with no PRE_GLOBAL_ROUTE_TCL to chain keeps its old behaviour
            return None
        raise SystemExit("OT_GRT_NONPORT_HOLD=1: the kit config.mk sets no PRE_GLOBAL_ROUTE_TCL to chain")
    hook = Path(tool_dir or Path(__file__).resolve().parent.parent) / "grt_nonport_hold.tcl"
    shutil.copyfile(hook, kd / "grt_nonport_hold.tcl")
    (kd / "grt_pre_nonport.tcl").write_text("# GENERATED (OT_GRT_NONPORT_HOLD=1): the kit's PRE_GLOBAL_ROUTE_TCL, then the shared nonport hold adapter\n"
                                            f"source {base}\nsource /work/grt_nonport_hold.tcl\n")
    with cfgp.open("a") as f:
        f.write("override export PRE_GLOBAL_ROUTE_TCL = /work/grt_pre_nonport.tcl\nexport OT_GRT_NONPORT_HOLD = 1\n")
    return base


def macro_ff_repair_stage(kd, macros, mlib):
    """Separate the requested FF repair stage from the original macro/CTS config."""
    import macro_ff_refresh as MFR        # shared with the command that renews the names after a library swap
    expected = MFR.library_cells([kd / "macros" / Path(name).name for name in _corner_libs(mlib, kd, "ff")], {m[1] for m in macros})
    (kd / "macro_ff_repair.mk").write_text(
        "include /work/config.mk\n"
        "export OT_MACRO_FF_BASE_PRE_GRT := $(PRE_GLOBAL_ROUTE_TCL)\n"
        "override export CORNER = BC\noverride export CORNERS = bc\n"
        "override export LIB_FILES = $(BC_LIB_FILES)\n"
        "override export ADDITIONAL_LIBS = $(filter /work/macros/%,$(BC_LIB_FILES))\n"
        "override export PRE_GLOBAL_ROUTE_TCL = /work/macro_ff_pre_grt.tcl\n"
        "override export OT_VCLK_CORNER = ff\n")
    (kd / "macro_ff_pre_grt.tcl").write_text(MFR.guard_text(expected))
    return expected

KEEP_REGS_HOOK = ("ot_keep_regs.tcl", "ot_pin_regs.tcl", "pin_reg_split.tcl", "ot_rst_copies.tcl", "ot_rst_copies.py",
                  # TOOL-LECGUIDE 11-29: synthesis-recorded LEC guidance (ot_keep_regs.tcl sources it when present)
                  "ot_lec_synth_guidance.tcl", "ot_lec_synth_guidance.py", "ot_lec_synth_guidance_bg.tcl",
                  # NETLIST-CANON-1129 (C-PLACE-NONDETERMINISM): SYNTH_SCRIPT wrapper + canonical 1_2_yosys.v writer
                  "ot_synth_canon.tcl", "ot_netlist_canon.py")


_INCLUDE = re.compile(r'^[ \t]*`include[ \t]+"([^"]+)"', re.M)



def declared_rom_bits(rtl_dir):
    """Largest words*width of an OWNER D-ROM-2 declared-logic table (tools/mem_compiler/rom_declared_logic.json) whose
    module is defined in the kit RTL (0 if none); gen phys raises SYNTH_MEMORY_MAX_BITS to exactly that size."""
    decl = Path(__file__).resolve().parent.parent / "mem_compiler" / "rom_declared_logic.json"
    tables = json.loads(decl.read_text())["tables"]
    text = "\n".join(f.read_text(errors="replace") for f in sorted(Path(rtl_dir).glob("*.sv")))
    best = 0
    for t in tables:
        if re.search(r"^\s*module\s+" + re.escape(t["module"]) + r"\b", text, re.M):
            # DIE-KV-57 10-31: an entry may carry elab_width = the pre-opt $mem_v2 width the kit gen lint measures
            # (rtl_lint elaboration, before opt trims constant bits); the limit covers both widths
            best = max(best, int(t["words"]) * max(int(t["width"]), int(t.get("elab_width", 0))))
    return best

# DIE-KV-60/hubeo 11-01 (COORD 01:43 one-block item; class fix, default-on per OWNER 12.27 b): flop-array memories that
# are flip-flops BY DESIGN, never SRAM macros (the head is read straight from the array through per-bit-group pointer
# copies; a macro would add a read cycle and change the FIFO timing).  Value = words x width of the elaborated $mem_v2
# the kit gen lint measures; gen phys raises SYNTH_MEMORY_MAX_BITS to exactly the largest one the kit RTL defines (the
# same exact-size form as declared_rom_bits), so any other inferred memory above that size still fails.
DECLARED_FLOP_MEMORIES = {
    # KV hub_Wi control FIFOs: exact audited production shapes. Inferred mux/
    # read-pointer-copy heads are part of their cycle contract; no SRAM latency
    # is introduced. Wider future elaborations still fail the measured limit.
    "qkd_host_rx_class_admission": 16 * 514,       # iq[16], IR_REPL grouped heads
    "qkd_host_qm_ingress16_service_debt": 16 * 514, # q[16], RP_REPL paired 8:1 heads
    "ot_link_afifo": 16 * 514,                    # mem[16], asynchronous/RCOPY head
    "ot_fdi_join2": 16 * 522,                     # qa 522b / qb 521b, 16 entries
    # KV kv3_hub_Eo / kv3_hub_Wo qkd_seq_xs_s u_q: 40 x 128 Q store FIFO (rtl/qwen_sys/kv_die_20261009/ot_qkvd_kv_seq_merged.sv)
    "ot_qkvd_seq_m_sfifo": 40 * 128,
    # S81 T7 svc_lo_dsdv_svc_rs__t7 u_att.sw (TOK-DS-3 11-02): 32 x 512 score-window FIFO, bound native glue of
    # dsdv_svc_att.sv sw[]; the head row is read asynchronously at sw_r into the same-cycle consumer (bound 191_Y), so a
    # synchronous macro would add a read cycle.  Content-hashed glue name: a re-bind with other content no longer matches.
    "ot_bind_native_bfac540d36e9ad5c410d0d97": 32 * 512,
    # KV kv3_hub_C qkd_pv_fin_s sbuf (KV-PLAN-2 11-09, hub_C a7 gen_lint): 32 x 512 per-command sum store
    # (rtl/qwen_sys/split_20261014/qkd_pv_fin_s.sv).  Written at SUM_AGE + b, read ASYNCHRONOUSLY at MUL_AGE + b
    # (saved_sum = sbuf[rptr]) straight into the multipliers, and MUL_AGE = SUM_AGE + 1 on the R <= LASTP timeline, so
    # a synchronous macro would add a read cycle to the static calendar.  Flip-flops by design.
    "qkd_pv_fin_s": 32 * 512,
    # Link landing store of the elastic pair (rtl/qwen_sys/split_20261014/ot_qwen_slot_land.sv mem[]): OT_PAIR_ELASTIC_DEPTH 16 x FW 548.
    # The slot is read asynchronously from the array in the cycle that uses it, so a macro would add a cycle to the link calendar.
    "ot_qwen_slot_land": 16 * 548,
    "ot_qwen_slot_land_gs": 16 * 548,
}


def declared_flop_mem_bits(rtl_dir):
    """Largest DECLARED_FLOP_MEMORIES size whose module is defined in the kit RTL (0 if none)."""
    text = "\n".join(f.read_text(errors="replace") for f in sorted(Path(rtl_dir).glob("*.sv")))
    return max((b for m, b in DECLARED_FLOP_MEMORIES.items()
                if re.search(r"^\s*module\s+" + re.escape(m) + r"\b", text, re.M)), default=0)


_LANDING_MOD = re.compile(r"^\s*module\s+ot_dp_clk_landing\b", re.M)


def defines_landing_ring(rtl_dir):
    """DIE-S81-26 10-29 (COORD 10:41 ruling (a) + follow-up): True when the kit RTL defines ot_dp_clk_landing.  gen phys
    then exports OT_LANDING_FF=1: physical/common_flow/ot_keep_regs.tcl maps ONLY the landing modules' ring memories to
    flip-flops before synth's memory check (S81 stations: 4 x 1105-bit rings > the 4096 SYNTH_MEMORY_MAX_BITS default).
    SYNTH_MEMORY_MAX_BITS is not raised, so any other memory above it in the same kit still FAILs."""
    return any(_LANDING_MOD.search(f.read_text(errors="replace")) for f in sorted(Path(rtl_dir).glob("*.sv")))


# DIE-HEAD-85/HSPLIT 11-07 (generator class fix, LEC): RTL state registers that yosys `fsm` re-encodes so the kit LEC
# cannot pair them.  The s81 link gearbox RX hunt FSM (ot_s81ph_link_gbx* reg hunt[1:0], states 0/1/2) became gate
# u_gb.hunt[0..2] one-hot (hunt[0] reset 1) in the HSPLIT kits hd_host_e/hd_host_w; lec.py refused the gold state
# constraint ("allowed states do not cover the native ternary reset-base cube") and the f_rx_v cone stayed 78
# differs (kitsF hd_host_e lec.json).  The S81 coll_e recipe of this same gearbox already pins OT_FSM_NONE_WIRES=hunt.
# gen phys now exports it for every kit whose RTL defines such a module (ot_keep_regs.tcl: fsm_encoding "none" on
# those wires; function unchanged, LEC pairs the RTL bits by name).  The per-item env opt-in still adds names.
# QC-TYPES-11 11-08 (same class, QC glue a6 pre-route LEC NOT EQUIVALENT): yosys fsm re-encoded u_rec.st (3 -> 4 bits,
# ot_qwen_d2d_recovery) and u_ot_pr_core.st (3 -> 5 bits, qfd_sys_face_lctx3_core); every listed differing cone had gold_only st.
_FSM_NONE_BY_MODULE = ((re.compile(r"^\s*module\s+ot_s81ph_link_gbx\w*\b", re.M), ("hunt",)),
                       (re.compile(r"^\s*module\s+(?:ot_qwen_d2d_recovery|qfd_sys_face_lctx3_core)\b", re.M), ("st",)),
                       # HEAD-R18 11-23 (hd_ctl routed LEC 727 differs / 101 X-unproven, all in g_seqf.u_seq): yosys fsm
                       # re-encoded ot_dsrom_mtp_seq(_fan) st[2:0] (7 states) to one-hot st[0..6] and the unreset ek[2:0];
                       # the binary-encoded hd_ctl kit (st ek) placed and passed CTS TT +97.62 with the same function.
                       (re.compile(r"^\s*module\s+ot_dsrom_mtp_seq\w*\b", re.M), ("st", "ek")),)


def relay_keep_modules(P, t, env=None):
    """RELAY-KEEP (KVT-REPLKEEP 12-01, opt-in, default off = byte-identical kits): the relay modules whose for-loop stage
    registers join OT_KEEP_WIRES.  GEN env OT_RELAY_KEEP (kit-wave item_env) wins: 1 = replica_keep.RELAY_MODS, 0 / off =
    none, else module names (commas or spaces).  Unset: per type `relay_keep`, else the plan-level `relay_keep`
    (true = RELAY_MODS, a list of module names, false / absent = none).  -> tuple of module names"""
    raw = getattr(P, "raw", None) or {}
    v = str(env or "").strip()
    if not v:
        tv = (t or {}).get("relay_keep")
        v = raw.get("relay_keep") if tv is None else tv
    if v is True or str(v).strip().lower() in ("1", "true", "yes", "on"):
        import replica_keep as _RK
        return tuple(_RK.RELAY_MODS)
    if v in (None, False) or str(v).strip().lower() in ("", "0", "false", "no", "off"):
        return ()
    names = v if isinstance(v, (list, tuple)) else str(v).replace(",", " ").split()
    bad = [n for n in names if not re.fullmatch(r"[A-Za-z_]\w*", str(n))]
    if bad:
        raise ValueError(f"relay_keep / OT_RELAY_KEEP: not a module name: {bad}")
    return tuple(names)


def replica_keep_wires(rtl_dir, extra=None, stations=None, relay=()):
    """MERGE-CENSUS 11-15 (FABLE-GENBUG G5): OT_KEEP_WIRES entries for the port-staging registers of every module the kit
    instantiates more than once (replica_keep.derive: `Module:reg`), then the per-item env names (commas or spaces),
    de-duplicated in order.  OT_REPLICA_KEEP=0 omits the derived part (the env names stay).  relay (relay_keep_modules,
    opt-in): also the for-loop stage registers of those relay modules (replica_keep.loop_regs)."""
    names = []
    if os.environ.get("OT_REPLICA_KEEP", "1").strip() != "0":
        import replica_keep as _RK
        names.extend(_RK.derive(rtl_dir))
        if relay:
            names.extend(_RK.loop_regs(rtl_dir, relay))
        # FABLE-FIX-S81-LEAF 11-18: the bound module's plan stations (istations.tcl is_place) fold the same way
        names.extend(_RK.station_regs(rtl_dir, stations))
        # C-CS-BANK-UNSEATED 11-29: ... and the per-lane CS banks of the lanes without a station
        names.extend(_RK.cs_lane_regs(rtl_dir, stations))
        # KEEP-THROUGH (COORD 11-22, LEPE-4): the (* keep *) registers of dissolved parents, re-emitted as glue regs by the binder
        if os.environ.get("OT_KEEP_THROUGH", "1").strip() != "0":
            names.extend(_RK.keep_glue_regs(rtl_dir))
        # FLOW-OPS-1300 item 6 / FABLE-CLOSURE-1320 lever 2: relay / station / landing / reset-sync registers never merge
        if os.environ.get("OT_CLASS_KEEP", "1").strip() != "0":
            names.extend(_RK.class_regs(rtl_dir))
    names.extend((extra or "").replace(",", " ").split())
    return list(dict.fromkeys(names))


def keep_duplicate_modules(P, t, rtl_dir, extra=None):
    """TOOL-REGDUP Y1 (FABLE-TOOLING-R2 3.3): OT_KEEP_MODULES = the plan's DECLARED duplicate modules (plan-level and
    per-type `keep_duplicate_modules` lists) that this kit's RTL defines, then the per-item env names (commas or spaces).
    ot_keep_regs.tcl keeps every register of those modules (opt_merge never folds one bank copy into another); a module
    the kit does not define is dropped (another type's bank)."""
    raw = getattr(P, "raw", None) or {}
    want = list(raw.get("keep_duplicate_modules") or []) + list((t or {}).get("keep_duplicate_modules") or [])
    defined = set()
    for f in sorted(Path(rtl_dir).glob("*.sv")) + sorted(Path(rtl_dir).glob("*.v")):
        defined.update(re.findall(r"(?m)^\s*module\s+([A-Za-z_][A-Za-z0-9_]*)", f.read_text(errors="replace")))
    names = [m for m in want if isinstance(m, str) and m in defined]
    names.extend((extra or "").replace(",", " ").split())
    return list(dict.fromkeys(names))


def fsm_none_wires(rtl_dir, extra=None):
    """Wire base names for OT_FSM_NONE_WIRES: the _FSM_NONE_BY_MODULE wires of every module the kit RTL defines,
    then the per-item env names (commas or spaces), de-duplicated in order."""
    names = []
    texts = [f.read_text(errors="replace") for f in sorted(Path(rtl_dir).glob("*.sv"))]
    for rx, wires in _FSM_NONE_BY_MODULE:
        if any(rx.search(t) for t in texts):
            names.extend(wires)
    names.extend((extra or "").replace(",", " ").split())
    return list(dict.fromkeys(names))


_LANDING_BODY = re.compile(r"^\s*module\s+ot_dp_clk_landing\b(.*?)^\s*endmodule\b", re.M | re.S)
_RING_DEPTH = re.compile(r"\bot_meso_ring\s*#\s*\([^;]*?\.DEPTH\s*\(\s*(\d+)\s*\)", re.S)
_PLAIN_RING = re.compile(r"\bot_dp_clk_landing\s*#\s*\((?:[^()]|\([^()]*\))*\)\s*(u_cland_\w+)\s*\((.*?)\)\s*;", re.S)
_RING_D = re.compile(r"\.d\s*\(\s*(\{[^{}]*\}|[A-Za-z_]\w*)\s*\)")


def export_land_slots(t, land_slots):
    """AUTOBUILD-PIPE-1 (GEOM-84 t23, COORD 10-30 23:1x): a type that declares a forwarded-clock EXPORT
    (clock.landing_contract pin dir out, kind clock) but no landing ring still gets a kit land_slots.json (no buses):
    AUTO-GEOM (geom_check.sh -> geom_rules.land_ring_captures) takes face_guard's proved clock_exports only through
    that file, else the declared export (fclk_out_cland_up) reads as an unregistered pin.  No buses = no ring
    exemption; face_guard / signoff treat an empty bus map exactly as no file.  Other kits: unchanged."""
    if land_slots is not None:
        return land_slots
    lc = ((t.get("clock") or {}).get("landing_contract") or {})
    if any(isinstance(x, dict) and x.get("dir") == "out" and x.get("kind") == "clock" for x in lc.get("pins") or []):
        from clock_landings import LAND_SLOTS_SCHEMA
        return {"schema": LAND_SLOTS_SCHEMA, "buses": {}}
    return None


def plain_ring_land_slots(rtl_dir, buses):
    """DIE-S81-26 10-29 (COORD 10:41 ruling (b), face_guard config, not a new check): the PLAIN forwarded-clock landing
    rings of a --kit-rtl type (S81 stations: ot_dp_clk_landing u_cland_<bus> from clock.landing_contract, not the
    count-aligned Landings sidecar of DIE-KV-31 810219984cd).  Every ring whose .d is whole planned face buses (one
    identifier or a {..} concat of identifiers, each in `buses`) declares those buses {D: ring DEPTH, form: hold_mux}
    -- face_guard then proves per bit the D enable-mux slot flops (own-Q hold, exclusive write conditions) exactly as
    for count-aligned rings.  A ring with any other .d expression, or a kit without the ot_dp_clk_landing module /
    a literal ring DEPTH, declares nothing (its bits stay undeclared, so a 1-to-D fan still FAILs).  {} if none."""
    import gen_rtl
    text = "\n".join(f.read_text(errors="replace") for f in sorted(Path(rtl_dir).glob("*.sv")))
    body = _LANDING_BODY.search(text)
    dm = _RING_DEPTH.search(body.group(1)) if body else None
    if not dm:
        return {}
    depth, out = int(dm.group(1)), {}
    for m in _PLAIN_RING.finditer(text):
        # An explicit FREG captures the bus in one ordinary face register;
        # the four-slot ring is internal and grants no pin-guard exemption.
        params = m.group(0).split(m.group(1), 1)[0]
        fm = re.search(r"\.FREG\s*\(\s*([^()]+)\s*\)", params)
        if fm:
            value = fm.group(1).strip()
            if value not in ("0", "1", "1'b0", "1'b1", "1'd0", "1'd1"):
                raise gen_rtl.GenError(f"{m.group(1)}: plain landing FREG needs literal 0/1")
            if value in ("1", "1'b1", "1'd1"):
                continue
        d = _RING_D.search(m.group(2))
        if not d:
            continue
        names = [x.strip() for x in d.group(1).strip("{}").split(",")]
        if names and all(re.fullmatch(r"[A-Za-z_]\w*", x) and x in buses for x in names):
            for x in names:
                out[x] = {"D": depth, "form": "hold_mux"}
    return out


def stage_includes(rtl_files, rtl_dir):
    """DIE-HEAD-7 / RISK-SWEEP-2 10-28: copy every `include "x" a staged source names (transitively) from the source's
    own directory into the kit rtl/ (yosys resolves includes next to the including file); the HEAD hd_serdes kit
    dropped s81_link/ot_s81_gf1024.svh + kp4 *_mat.svh.  A missing include stays missing: KIT_PREFLIGHT fails it."""
    todo, done = [Path(f) for f in rtl_files], set()
    while todo:
        f = todo.pop()
        if f in done or not f.is_file():
            continue
        done.add(f)
        for inc in _INCLUDE.findall(f.read_text(errors="replace")):
            src = f.parent / inc
            dst = Path(rtl_dir) / Path(inc).name
            if src.is_file():
                if not dst.exists():
                    shutil.copyfile(src, dst)
                todo.append(src)


def write_lec_options(kd, typ):
    """Persist only an explicit per-type proof opt-in; proof receipts still gate it."""
    options = typ.get("lec", {})
    if not isinstance(options, dict) or set(options) - {"superset_vec"} or any(type(v) is not bool for v in options.values()):
        raise ValueError("type lec accepts only boolean superset_vec")
    path = Path(kd) / "lec_options.json"
    if options.get("superset_vec", False):
        path.write_text(json.dumps(dict(superset_vec=True), sort_keys=True) + "\n")
    elif path.exists():
        path.unlink()  # regeneration with the opt-in removed must not retain it



_MODULE_HDR = r"(?<![\w$])module\s+{}\b"


def _module_header(text, mod):
    """'module M #(...)(...);' of mod in text (comments stripped), or None."""
    text = re.sub(r"//[^\n]*|/\*[\s\S]*?\*/", "", text)
    m = re.search(_MODULE_HDR.format(re.escape(mod)), text)
    if not m:
        return None
    i, depth = m.end(), 0
    while i < len(text):
        c = text[i]
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        elif c == ";" and depth == 0:
            return text[m.start():i + 1]
        i += 1
    return None


def _spec_source_headers(root, mod):
    """[(header, file)] from the hard core's own spec.json 'sources' (physical/die_plan/*/cores/*/<mod>/spec.json): the
    exact files its view was built from.  S81-COL-FLOW-1118 13:2x: ot_s81_mu72_lnland_nst is declared in two bind
    source_modules files with different headers (portfix178/ot_s81_mu72_lnland.sv with KN/NK_EPOCH_BIAS, the view's
    source, and mu72_abi_extensions.sv); the view's own source decides."""
    out = []
    for sp in sorted(Path(root).glob(f"physical/die_plan/*/cores/*/{mod}/spec.json")):
        try:
            srcs = json.loads(sp.read_text()).get("sources") or []
        except (OSError, ValueError):
            continue
        for rel in srcs:
            c = Path(root) / rel
            if c.suffix in (".sv", ".v") and c.is_file():
                h = _module_header(c.read_text(errors="replace"), mod)
                if h:
                    out.append((h, c))
        if out:
            return out[:1]
    return out


def _tree_module_headers(rtl_root, mod):
    """[(header, file)] for every .sv/.v under rtl_root that declares module mod, in sorted path order."""
    out, key = [], mod.encode()
    for c in sorted(set(Path(rtl_root).rglob("*.sv")) | set(Path(rtl_root).rglob("*.v"))):
        try:
            if not c.is_file() or key not in c.read_bytes():
                continue
        except OSError:
            continue
        h = _module_header(c.read_text(errors="replace"), mod)
        if h:
            out.append((h, c))
    return out


def _header_localparams(text, mod, hdr):
    """DIE-HBM-92-GEN 11-08 (HBM q_b002 GEN_LINT "Identifier NKT is implicitly declared" in ot_hbm_idx_tail_native_bb.v):
    the module-scope `localparam ...;` statements of mod's body (text = its source) that the header's port list uses
    (NKT/NCH of ot_hbm_idx_tail_native are body localparams sized into its ports), with the localparams they depend on,
    in source order.  '' when the header uses none (the blackbox stays byte-identical)."""
    text = re.sub(r"//[^\n]*|/\*[\s\S]*?\*/", "", text)
    i = text.find(hdr)
    if i < 0:
        return ""
    end = re.search(r"\bendmodule\b", text[i + len(hdr):])
    body = text[i + len(hdr):i + len(hdr) + (end.start() if end else 0)]
    decls = []
    for m in re.finditer(r"\blocalparam\b([^;]*);", body):
        rest = re.sub(r"^\s*(?:(?:integer|int|logic|bit|signed|unsigned|real)\b\s*|\[[^\]]*\]\s*)*", "", m.group(1))
        names = {it.split("=", 1)[0].strip() for it in _top_items(rest) if "=" in it}
        decls.append((m.group(0), names, set(re.findall(r"[A-Za-z_]\w*", m.group(1)))))
    hm = re.match(r"\s*module\s+[A-Za-z_]\w*\s*(#\s*\()?", hdr)
    ports = hdr
    params = set()
    if hm and hm.group(1):
        j = _paren_end(hdr, hm.end() - 1)
        params = {it.split("=", 1)[0].split()[-1] for it in _top_items(hdr[hm.end():j]) if "=" in it and it.split("=", 1)[0].split()}
        ports = hdr[j + 1:]
    need = set(re.findall(r"[A-Za-z_]\w*", ports)) - params
    take, grew = set(), True
    while grew:
        grew = False
        for k, (_, names, refs) in enumerate(decls):
            if k not in take and names & need:
                take.add(k)
                need |= refs - params
                grew = True
    return "".join(f"    {decls[k][0].strip()}\n" for k in sorted(take))


def _paren_end(text, i):
    """index of the ')' closing the '(' at text[i]"""
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "(":
            depth += 1
        elif text[j] == ")":
            depth -= 1
            if depth == 0:
                return j
    return -1


def _top_items(text):
    out, depth, cur = [], 0, ""
    for ch in text:
        depth += {"(": 1, "[": 1, "{": 1, ")": -1, "]": -1, "}": -1}.get(ch, 0)
        if ch == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur)
    return out


_INT_LIT = re.compile(r"[+-]?\d[\d_]*|(?:\d+\s*)?'s?[bodh]\s*[0-9a-fA-F_]+")


def _macro_instance_overrides(text, mod):
    """{param: [override text, one per named override]} of every `mod #(...)` instance in text.  Positional -> {}."""
    text = re.sub(r"//[^\n]*|/\*[\s\S]*?\*/", "", text)
    seen, n = {}, 0
    for m in re.finditer(r"(?<![\w$.])" + re.escape(mod) + r"\s*#\s*\(", text):
        if re.search(r"(?<![\w$])module\s+$", text[max(0, m.start() - 64):m.start()]):
            continue                                   # the definition's own parameter list, not an instance
        i = m.end() - 1
        j = _paren_end(text, i)
        if j < 0:
            return {}
        n += 1
        for it in _top_items(text[i + 1:j]):
            a = re.fullmatch(r"\s*\.\s*([A-Za-z_]\w*)\s*\((.*)\)\s*", it, re.S)
            if not a:
                return {}
            seen.setdefault(a.group(1), []).append(a.group(2).strip())
    return seen


def macro_instance_identity(text, mod):
    """{param: value} of the numeric-literal overrides that EVERY `mod #(...)` instance in text gives the same value
    (the configuration the macro's single signed view was built with).  Positional overrides -> {}."""
    seen = _macro_instance_overrides(text, mod)
    # a non-literal override (.QX(QX) inside another macro's RTL, a parent parameter) says nothing about the identity:
    # OT_SIGNED_PARAM_SERIALIZE still checks its elaborated value at synth.  Literals must all agree.
    out = {}
    for k, v in seen.items():
        lit = {x for x in v if _INT_LIT.fullmatch(x)}
        if len(lit) == 1:
            out[k] = lit.pop()
    return out


def macro_spec_identity(root, mod, text, settled):
    """{param: value} from the core's own legacy kit spec, for parameters the staged instances override without settling a
    literal (.SRAM_MACRO(TX_SRAM) on dsdv_idx_tx_n32, FORM-IDX 11-05): that spec is what the one signed view was built with,
    and the instance text cannot say.  native_bb still compares the ELABORATED override with this default at synth, so a
    parent that really differs from the view still stops; nothing here is taken on trust.  No spec: {} (as before)."""
    if not root:
        return {}
    out = {}
    for spec in sorted(Path(root).glob(f"physical/die_plan/*/cores/legacy/specs/{mod}/spec.json")):
        try:
            params = json.loads(spec.read_text()).get("params") or {}
        except (OSError, ValueError):
            continue
        for k in _macro_instance_overrides(text, mod):
            if k not in settled and isinstance(params.get(k), int):
                out[k] = str(int(params[k]))
    return out


def _header_with_defaults(hdr, ident):
    """hdr ('module M #(...)(...);') with the parameter defaults of `ident` (only parameters it declares)."""
    m = re.match(r"(\s*module\s+[A-Za-z_]\w*\s*#\s*)\(", hdr)
    if not m or not ident:
        return hdr, {}
    i = m.end() - 1
    j = _paren_end(hdr, i)
    items, done = [], {}
    for it in _top_items(hdr[i + 1:j]):
        # a `ifdef-selected declaration stays as written; a bare macro default (`X_DEF) takes the identity: the bb reads alone,
        # so the macro is undefined there and native_bb cannot verify it (DIE-S81-56 11-04, S81 xrt1/xrt3).
        # So does a macro-with-fallback default (`ifdef M `M `else 0 `endif, QC qfd_dv_s5_sc2_leaf HARD_PINREG): the bb reads
        # alone, M is undefined there, native_bb reads the fallback (DIE-QC-74 11-05, 9 SC types).
        if "=" in it and ("`" not in it or re.fullmatch(r"\s*`\w+\s*", it.split("=", 1)[1])
                          or re.fullmatch(r"\s*`ifdef\s+(\w+)\s+`\1\s+`else\s+[^`]*`endif\s*", it.split("=", 1)[1])):
            lhs, rhs = it.split("=", 1)
            names = re.findall(r"[A-Za-z_]\w*", lhs)
            if names and names[-1] in ident and names[-1] not in done:
                done[names[-1]] = ident[names[-1]]
                it = f"{lhs}= {ident[names[-1]]}" + ("\n" if rhs.endswith("\n") else "")
        items.append(it)
    return hdr[:i + 1] + ",".join(items) + hdr[j:], done


def strip_module_definition(text, mod):
    """text without the `module mod ... endmodule` definition(s) (comments and strings respected); (new, n)."""
    spans, i, n = [], 0, len(text)
    while i < n:                                   # comment / string spans
        if text.startswith("//", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
        elif text[i] == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            j = min(n, j + 1)
        else:
            i += 1
            continue
        spans.append((i, j))
        i = j
    inside = lambda k: any(a <= k < b for a, b in spans)
    out, pos, cnt = [], 0, 0
    for m in re.finditer(_MODULE_HDR.format(re.escape(mod)), text):
        if m.start() < pos or inside(m.start()):
            continue
        e = next((x for x in re.finditer(r"(?<![\w$])endmodule\b", text[m.end():]) if not inside(m.end() + x.start())),
                 None)
        if e is None:
            raise ValueError(f"module {mod}: no endmodule")
        end = m.end() + e.end()
        body = text[m.start():end]
        if len(re.findall(r"`if(?:n?def)\b", body)) != len(re.findall(r"`endif\b", body)):
            raise ValueError(f"module {mod}: definition straddles a preprocessor conditional; cannot strip it")
        out += [text[pos:m.start()], f"/* {mod}: hard macro, header-only view in {mod}_bb.v (gen_phys) */"]
        pos = end
        cnt += 1
    out.append(text[pos:])
    return "".join(out), cnt


def fixed_bb_default_parameters(mod, bb_text, rtl_files, root=None, staged=None):
    """Preserve a fixed physical ABI while restoring omitted numeric default metadata.

    A signed fixed-port blackbox can omit parameters that its logical caller still
    sets. The defaults come from the unambiguous native declaration, never from
    caller overrides; native_bb still rejects an elaborated value that differs.
    """
    import native_bb
    if staged is None:
        staged = "\n".join(Path(f).read_text(errors="replace") for f in rtl_files if Path(f).is_file())
    requested = set(_macro_instance_overrides(staged, mod))
    present = native_bb.header_params(bb_text).get(mod, {})
    missing = requested - set(present)
    if not missing:
        return None
    headers = [(h, Path(f)) for f in rtl_files if Path(f).is_file()
               and not Path(f).name.endswith(("_bb.v", "_bb.sv"))
               and (h := _module_header(Path(f).read_text(errors="replace"), mod))]
    if not headers and root:
        headers = _tree_module_headers(Path(root) / "rtl", mod)
    choices = []
    for header, path in headers:
        if "`" in header:
            continue  # no guessing an inactive conditional declaration
        params = native_bb.header_params(header + "\nendmodule").get(mod, {})
        if missing <= set(params) and all(params[k][0] == "int" for k in missing):
            choices.append({k: params[k][1] for k in missing})
    if not choices or any(c != choices[0] for c in choices):
        raise ValueError(f"macro {mod}: fixed blackbox lacks {sorted(missing)}; numeric native defaults are not unique")
    declarations = "".join(f"    parameter {k} = {v};\n" for k, v in sorted(choices[0].items()))
    if len(re.findall(r"\bendmodule\b", bb_text)) != 1:
        raise ValueError(f"macro {mod}: fixed blackbox must contain exactly one module")
    return re.sub(r"\bendmodule\b", declarations + "endmodule", bb_text, count=1)


def append_new_src(srcs, entry):
    """S81-KIT-DUPBB 11-17 (LOOP-GAP: 11 S81 dsdv_slice_*_C kits KIT_PREFLIGHT FAIL issues 4 duplicate_modules): macro_param_blackboxes
    rewrites an EXISTING _bb view in place (numeric default parameters), so its file is already in the source list; appending it again
    listed ot_s81sl_egn_bb.v / ot_s81sl_egg_bb.v twice.  Append only when the path is not listed yet."""
    if entry not in srcs:
        srcs.append(entry)
    return srcs


def macro_param_blackboxes(macros, rtl_files, rtl_dir, root=None, physical_ft=(), plan_dir=None):
    """Write rtl_dir/<module>_bb.v for every macro module that the staged RTL instantiates with a parameter override
    and that has no _bb view yet (or lacks numeric default metadata); header copied from the module's own RTL (exact staged files, their dirs, then
    <root>/rtl).  Returns the new files.  Macros without overrides are untouched (byte-identical kits)."""
    rtl_dir = Path(rtl_dir)
    staged = "\n".join(Path(f).read_text(errors="replace") for f in rtl_files
                       if Path(f).suffix in (".sv", ".v") and Path(f).is_file())
    declared_ft = {}
    if any(c.get("physical_ft") for c in physical_ft):
        import core_ft_physical as CF
        declared_ft = CF.contracts(physical_ft, macros, staged, root, plan_dir)
        CF.retain(declared_ft, rtl_dir.parent / "ft_physical")
    have = {Path(f).name for f in rtl_files}
    out = []
    for mod in sorted({m[1] for m in macros}):
        if f"{mod}_bb.v" in have or f"{mod}_bb.sv" in have:
            if mod in declared_ft:
                raise ValueError(f"macro {mod}: explicit FT header conflicts with existing blackbox")
            if not re.search(r"(?<![\w$])" + re.escape(mod) + r"\s*#\s*\(", staged):
                continue
            bb = next(Path(f) for f in rtl_files if Path(f).name in (f"{mod}_bb.v", f"{mod}_bb.sv"))
            enriched = fixed_bb_default_parameters(mod, bb.read_text(), rtl_files, root, staged)
            if enriched is not None:
                dst = rtl_dir / bb.name
                dst.write_text(enriched)
                out.append(dst)
            continue
        if mod not in declared_ft and not re.search(r"(?<![\w$])" + re.escape(mod) + r"\s*#\s*\(", staged):
            continue
        dirs = list(dict.fromkeys(Path(f).parent for f in rtl_files))
        # Multi-module HDL sources need not be named after this physical master
        # (S81 ot_s81sl_ve.sv declares both ot_s81sl_ve_m and ot_s81sl_ve_s).
        # Prefer the exact ordered readset before the established basename fallback.
        cands = list(dict.fromkeys(Path(f) for f in rtl_files
                                   if Path(f).suffix in (".sv", ".v") and Path(f).is_file()))
        cands += [d / n for d in dirs for n in (f"{mod}.sv", f"{mod}.v")]
        if root:
            cands += sorted((Path(root) / "rtl").rglob(f"{mod}.sv")) + sorted((Path(root) / "rtl").rglob(f"{mod}.v"))
        hit = next(((h, c) for h, c in ((_module_header(c.read_text(errors="replace"), mod), c) for c in cands
                                        if c.is_file()) if h), None)
        if hit is None and root:
            # FABLE-FIX-KV-PVHUB 11-16 (KV pv types with OT_HCPARAM_ALL=1): the bound wrapper instantiates
            # ot_qwen_tp8_pv_join_t #(.RESET_PIN(1)), and that module is declared in ot_qwen_tp8_pv_wide_pair.sv, a
            # multi-module source that the kit does not stage (every module in it is a hard core) and that is not named
            # after the module.  Last resort: the tree file that declares it.  Two different headers stop the kit.
            found = _spec_source_headers(Path(root), mod) or _tree_module_headers(Path(root) / "rtl", mod)
            # S81-COL-FLOW-1118 (COORD: S81 LP types gen 'ot_s81_mu72_lnland_nst ... no RTL header'): the bind keeps the
            # wrapper modules it adds in physical/die_plan/<die>/bind/source_modules (mu72_abi_extensions.sv), outside rtl/
            if not found:
                for sm in sorted((Path(root) / "physical/die_plan").glob("*/bind/source_modules")):
                    found += _tree_module_headers(sm, mod)
            if len({" ".join(h.split()) for h, _c in found}) > 1:
                raise ValueError(f"macro {mod}: {len(found)} tree files declare it with different headers "
                                 f"({', '.join(str(c) for _h, c in found[:4])}); stage the one the view was built from")
            hit = found[0] if found else None
            cands += [c for _h, c in found]
        hdr = hit[0] if hit else None
        if hdr is None:
            raise ValueError(f"macro {mod} is instantiated with parameters but no RTL header was found for its "
                             f"blackbox (searched {len(cands)} files)")
        # DIE-S81-47 11-01 (S81 col class, cfg7_seq_bfp #(.PINREG(1), .LAYOUT(1))): the header defaults are the
        # signed identity that OT_SIGNED_PARAM_SERIALIZE (native_bb, STA-0171) checks before it strips the overrides.
        # The RTL defaults (PINREG 0) are not the configuration the one signed view was built with; every staged
        # instance giving the same numeric literal is.  Parameters the instances disagree on keep the RTL default
        # (a non-default override still stops synth there, as before).
        logical_header = hdr
        lit = macro_instance_identity(staged, mod)
        spec_id = macro_spec_identity(root, mod, staged, lit)
        # byte-identical kits: a spec value equal to the RTL default is no change (.V(V) = 276, .MUT(X) = 0)
        spec_id = {k: v for k, v in spec_id.items()
                   if not re.search(r"(?<![\w$])" + re.escape(k) + r"\s*=\s*" + re.escape(v) + r"\s*(?:,|\)|//|\n)", hdr)}
        hdr, ident = _header_with_defaults(hdr, {**lit, **spec_id})
        if mod in declared_ft:
            hdr = CF.extend_header(hdr, declared_ft[mod], logical_header)
        from_inst = {k: v for k, v in ident.items() if k not in spec_id}
        note = ("// signed identity from the staged instances: " + ", ".join(f"{k}={v}" for k, v in sorted(from_inst.items()))
                + "\n") if from_inst else ""
        if spec_id:
            note += "// signed identity from the core's kit spec: " + ", ".join(f"{k}={v}" for k, v in sorted(spec_id.items())) + "\n"
        dst = rtl_dir / f"{mod}_bb.v"
        # body localparams the port list sizes with (NKT/NCH); '' for every header that is self-contained (unchanged bb)
        lps = _header_localparams(hit[1].read_text(errors="replace"), mod, logical_header)
        dst.write_text(f"// GENERATED by gen_phys.macro_param_blackboxes: header-only view of hard macro {mod}\n"
                       f"{note}(* blackbox *)\n{hdr}\n{lps}endmodule\n")
        out.append(dst)
        # DIE-S81-47 11-01: one definition per module.  The ORFS / lint frontends read the header -lib -overwrite next
        # to a deferred RTL body, but LEC reads every VERILOG_FILES entry as its own read_verilog -defer (and slang
        # reads them as one compilation): header + body = 'Re-definition of module'.  The staged kit copy of the
        # module's RTL drops the body (the Liberty view replaced it in synthesis anyway); other modules stay.
        for f in rtl_files:
            cp = rtl_dir / Path(f).name
            if Path(f).suffix in (".sv", ".v") and cp.is_file() and cp.name != dst.name:
                txt, k = strip_module_definition(cp.read_text(errors="replace"), mod)
                if k:
                    cp.write_text(txt)
    return out


# S81-TYPES-2/3 11-07: kit-local hard core moves, opt-in per row through wave item_env, default off (byte-identical kits).
# OT_MACRO_MOVES = inst:x:y[:orient],... in the type frame; orient given = mirror the core and take the track offset of
# that orient.  Only macro_place.tcl changes, as in the TYPE-CONS-5 t27/t42 pilots: the plan, pins, clock and core taps
# stay at their plan sites, so the die sees the same type.  A tap under a moved core stays there; the pilots route it.
_CORE_TRACK_OFFSET = {"R0": (0.108, 0.012), "MY": (0.132, 0.012), "MX": (0.108, 0.036), "R180": (0.132, 0.036)}


def macro_move_table(t, tn, env=None):
    """-> {placed inst: {inst, from, to, orient, x, y}}, x/y = origin + track offset; {} when OT_MACRO_MOVES is unset."""
    raw = (os.environ if env is None else env).get("OT_MACRO_MOVES", "")
    out = {}
    if not raw:
        return out
    cores = {c.get("inst"): c for c in t.get("hard_cores", []) or []}
    w, h = t["outline_um"]
    # Overlap is judged on the placed boxes (origin + the plan's per-core track offset, as place_macro gets them): a plan
    # can abut two cores through their offsets (S81 bf_col3 u_c / bf16 u_ha: origins 0.888 um inside, placed edges equal).
    pos = {n: [c["origin_um"][0] + c.get("track_offset_um", [0.0, 0.0])[0],
               c["origin_um"][1] + c.get("track_offset_um", [0.0, 0.0])[1]] for n, c in cores.items()}
    # DIE-S81-85 11-09 MOVES-SPLIT: a row written against a core that a later plan event split (ROMQ-GB: u_e1 ->
    # u_e1.u_w + u_e1.u_e) names no hard core any more.  An entry naming the split parent moves its children as one
    # rigid group: delta = (x, y) - group origin (min child origin), each child keeps its plan orient and its plan
    # track offset, so the halves stay abutted as the plan placed them.  An orient on a group entry is refused (a
    # mirror would swap the halves).  A moved core keeping its plan orient keeps the plan's track_offset_um; the
    # orient table applies only on a re-orient (same value for every core whose plan offset is the table's).
    def _move(inst, x, y, orient):
        c = cores[inst]
        cw, ch = c["outline_um"]
        if x < 0 or y < 0 or x + cw > w or y + ch > h:
            raise ValueError(f"type {tn}: OT_MACRO_MOVES {inst} at {x},{y} leaves the outline")
        if orient not in _CORE_TRACK_OFFSET:
            raise ValueError(f"type {tn}: OT_MACRO_MOVES {inst} orient {orient!r}")
        ox, oy = (c.get("track_offset_um") or _CORE_TRACK_OFFSET[orient]) if orient == c.get("orient", "R0") \
            else _CORE_TRACK_OFFSET[orient]
        pos[inst] = [x + ox, y + oy]
        out[c.get("physical_inst", inst)] = {"inst": inst, "from": list(c["origin_um"]), "to": [x, y], "orient": orient,
                                             "x": x + ox, "y": y + oy}

    for e in raw.split(","):
        f = e.split(":")
        kids = sorted(n for n in cores if n.startswith(f[0] + ".")) if f[0] not in cores else []
        if len(f) not in (3, 4) or (f[0] not in cores and not kids):
            raise ValueError(f"type {tn}: OT_MACRO_MOVES entry {e!r}: not inst:x:y[:orient] of a hard core")
        x, y = float(f[1]), float(f[2])
        if kids:
            if len(f) == 4:
                raise ValueError(f"type {tn}: OT_MACRO_MOVES {f[0]} is a split core group ({', '.join(kids)}); "
                                 f"no orient on a group move")
            gx = min(cores[k]["origin_um"][0] for k in kids)
            gy = min(cores[k]["origin_um"][1] for k in kids)
            for k in kids:
                _move(k, round(x + cores[k]["origin_um"][0] - gx, 6), round(y + cores[k]["origin_um"][1] - gy, 6),
                      cores[k].get("orient", "R0"))
            continue
        _move(f[0], x, y, f[3] if len(f) == 4 else cores[f[0]].get("orient", "R0"))
    names = sorted(cores)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            ax, ay = pos[a]; aw, ah = cores[a]["outline_um"]
            bx, by = pos[b]; bw, bh = cores[b]["outline_um"]
            if ax < bx + bw - 1e-6 and bx < ax + aw - 1e-6 and ay < by + bh - 1e-6 and by < ay + ah - 1e-6:
                raise ValueError(f"type {tn}: OT_MACRO_MOVES overlap {a} / {b}")
    return out


# SERDES-TXPIPE 11-14: a serdes pipe form brings its own placement (txl_mid.tcl face mode), so a type that sets the define
# in its plan verilog_defines gets the hook without a generation env (wave kits, private kits alike).
SERDES_PIPE_CHAINS = {"OT_S81_SERDES_TXPIPE": ("u_txl",), "OT_S81_SERDES_RXPIPE": ("u_rxf", "u_dec.u_face_p_d"),
                     "OT_S81_SERDES_RXNEG": ("u_rxf", "u_dec.u_face_p_d")}
# FAM-S81-SERDES-R4 11-21 (serdes__t4 split, COORD): under OT_S81_SERDES_DEC_CORE the column's u_dec is the one-clock hard core
# ot_s81_kp4_dec_lp_core (own kit, own placement).  Every shell placement hook that names an instance inside it
# (u_dec.u_face_p_d / u_face_p_v face rows, the RCK4 AM face u_dec.u_face_am3, the u_dec.u_rck_transport4 / u_rck_reset4
# chains, the H4 metadata reflow on u_dec.u_syn / u_rck_transport4) is dropped from the shell kit: those cells are not in its
# netlist.  The shell keeps the column-level rows (u_txl, u_rxf) and the rck clock exports.
SERDES_DEC_CORE = "OT_S81_SERDES_DEC_CORE"
SERDES_DEC_CORE_PREFIX = "u_dec."


def s81_rck4_source_contract(cfg, kd, names):
    """Refuse the observed stale native closure before emitting the opt-in RCK4 hook.
    These are source-shape checks, not a replacement for actual synthesized FF inventory.
    """
    required = {"OT_S81_KP4_AM_FACE3", "OT_S81_SERDES_RXNEG"}
    missing = sorted(required - names)
    assert not missing, "S81 RCK4: missing required source defines " + ", ".join(missing)
    entries = [line.split("=", 1)[1].split() for line in cfg if line.startswith("export VERILOG_FILES =")]
    assert len(entries) == 1, "S81 RCK4: actual VERILOG_FILES missing or ambiguous"
    files = [Path(kd) / path.removeprefix("/work/") for path in entries[0]]
    body = "\n".join(re.sub(r"/\*.*?\*/|//[^\n]*", "", path.read_text(), flags=re.S) for path in files)
    native = re.search(r"\bmodule\s+ot_s81_kp4_dec_native_flat_lp\b.*?\bendmodule\b", body, re.S)
    assert native, "S81 RCK4: actual native LP module absent (stale frozen capsule)"
    for width, inst in ((554, "u_rck_transport4"), (1, "u_rck_reset4")):
        pattern = (r"\bot_pl_pad\s*#\s*\(\s*\.W\s*\(\s*" + str(width) +
                   r"\s*\)\s*,\s*\.N\s*\(\s*4\s*\)\s*\)\s*" + inst + r"\b")
        assert re.search(pattern, native[0]), (
            f"S81 RCK4: actual {inst} W={width} N=4 absent (stale frozen capsule)")
    am = re.search(r"\bmodule\s+ot_s81_kp4_am_face3\b.*?\bendmodule\b", body, re.S)
    assert am and re.search(r"\boutput\s+reg\s*\[\s*8\s*:\s*0\s*\]\s*parts\b", am[0]), (
        "S81 RCK4: actual 9-bit AM_FACE3 register module absent")
    if re.search(r"\bot_pdie_pma_release_chain\s*#", body):
        assert re.search(r"\bmodule\s+ot_pdie_pma_release_chain\b", body), (
            "S81 RCK4: actual default0 boot release module absent; stage current locksafe dependency")
    empty = "OT_S81_SERDES_RM_LOCAL_EMPTY8" in names
    rpc = "OT_S81_SERDES_RM_RPC8" in names
    assert not empty or rpc, "S81 LOCAL_EMPTY8 requires RPC8"
    if empty:
        assert re.search(r"\bg_empty_local\b", body) and re.search(r"\breg\s+rpw\b", body), (
            "S81 LOCAL_EMPTY8: actual kept local wrap/empty mechanism absent")
    # FABLE-FIX-S81-SERDES-0000 11-20: OT_S81_SERDES_RM_WPL8 = third rclk stage of the synchronised write pointer, one kept
    # copy per read bank (zero-logic cross-tap hop; RX +1 clk).  Lives in the LOCAL_EMPTY8 bank block.
    wpl = "OT_S81_SERDES_RM_WPL8" in names
    assert not wpl or empty, "S81 RM_WPL8 requires LOCAL_EMPTY8"
    if wpl:
        assert re.search(r"\bg_wp_local\b", body) and re.search(r"\breg\s*\[\s*3\s*:\s*0\s*\]\s*wp_g3\b", body), (
            "S81 RM_WPL8: actual kept local write-pointer stage absent")
    if rpc:
        assert "OT_S81_SERDES_RST_TREE" in names and "OT_S81_RM_STAGED" not in names, (
            "S81 RCK4 RPC8: requires RST_TREE native _rt caller and no RM_STAGED")
        rm = re.search(r"\bmodule\s+ot_s81_rate_match_rt\b.*?\bendmodule\b", body, re.S)
        assert rm and all(re.search(pattern, rm[0]) for pattern in (
            r"\bOT_S81_SERDES_RM_RPC8\b", r"\bg_local\b", r"\breg\s*\[\s*2\s*:\s*0\s*\]\s*rpq\b")), (
            "S81 RCK4 RPC8: actual native local read-pointer mechanism absent")
    chunk = "OT_S81_LPL_CHUNK" in names
    if chunk:
        assert all(re.search(r"\bmodule\s+" + module + r"\b", body) for module in
                   ("ot_pl_land_local_w", "ot_pl_land_local_r")), (
            "S81 LPL_CHUNK: actual local writer/reader modules absent")
        assert re.search(r"\bCB\s*=\s*24\b", body), "S81 LPL_CHUNK: actual24-bit chunk shape absent"
    record = {"source_defines": sorted(names), "source_sha256": {
        str(path.relative_to(kd)): _hashlib.sha256(path.read_bytes()).hexdigest() for path in files},
        "expected_actual_synth_ff": {"transport": 2216, "reset": 4, "AM": 9, "RPC": 24 if rpc else 0, "LOCAL_EMPTY": 8 if empty else 0},
        "scope": "Actual emitted source guard; synthesized inventory remains required before P&R",
        "RX_added_edges": 4, "TX_added_edges": 0, "RPC_added_edges": 0}
    if wpl:
        record["expected_actual_synth_ff"].update(LOCAL_WP=36)
        record["RM_read_added_edges"] = 1
    if chunk:
        record["expected_actual_synth_ff"].update(LPL_read_onehot=356, LPL_write_onehot=356)
        record["expected_local_ring_instances"] = {"read": 89, "write": 89}
    (Path(kd) / "rck4_source_contract.json").write_text(json.dumps(record, indent=2) + "\n")


def ft_keep_firm_exports(t):
    names = []
    for slot in t.get("ft_slots", []):
        enabled = slot.get("keep_firm", False)
        if not isinstance(enabled, bool):
            raise ValueError("ft_slots.keep_firm must be boolean")
        if enabled:
            name = slot.get("name", "")
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
                raise ValueError("unsafe FT keep_firm slot name")
            names.append(name)
    return ["export OT_FT_KEEP_FIRM = " + " ".join(names)] if names else []


def ft_lane_mono_exports(t):
    """QC-R3-STA 11-27 (C-STATION-BIT-SCRAMBLE): ft_slots.lane_mono true -> OT_FT_LANE_MONO_SLOTS (face_flops.tcl ff_mono_slot_on).
    The plan, not a per-run env flag, selects the monotone lane exit assignment, so the bound plan reproduces it on every kit."""
    if os.environ.get("OT_FT_LANE_MONO", "").strip() == "0":      # the one kill switch for both forms (N2, Fable 11-29)
        return []
    names = []
    for slot in t.get("ft_slots", []):
        enabled = slot.get("lane_mono", False)
        if not isinstance(enabled, bool):
            raise ValueError("ft_slots.lane_mono must be boolean")
        if enabled:
            name = slot.get("name", "")
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
                raise ValueError("unsafe FT lane_mono slot name")
            names.append(name)
    return ["export OT_FT_LANE_MONO_SLOTS = " + " ".join(names)] if names else []


SERDES_H_DENSITY = 0.30
SERDES_H_LEAF_SLEW_PS = 165
SERDES_H_FILES = ("h4_meta_reflow.tcl", "serdes_boot_release_local.tcl", "serdes_pre_drt.tcl", "pad_in_direct.tcl",
                  "pg_pin_notch.tcl", "pg_row_guides.tcl")


def serdes_phy_region(kd):
    """True when the kit has a PHY supply region (phy_pg.json with at least one domain, written by write_type_kit before the hooks)."""
    f = Path(kd) / "phy_pg.json"
    try:
        return bool(json.loads(f.read_text()))
    except (OSError, ValueError):
        return False


BOOT_STAGE_ZERO = re.compile(r"(\bot_pdie_serdes_col\s*#\(\s*)\.BOOT_RELEASE_STAGES\(0\)\s*,\s*")


def serdes_boot_stage_param(rtl_dir, defines):
    """FABLE-FIX-S81-SERDES 11-18 (D8e wave: every serdes kit died at global place, OT_BOOT_RELEASE expected3 kept stages, found 0).
    The type define OT_S81_SERDES_BOOT_RELEASE3 selects the sized three-stage release (the module default under the define), but
    the die bind elaborates WITHOUT the type defines and writes the elaborated value .BOOT_RELEASE_STAGES(0) on the bound
    ot_pdie_serdes_col instance, which overrides the define: the netlist has no release stage while the kit runs the stage
    placement hook.  In the kit copy of the bound RTL that explicit zero is dropped, so the define decides (the H17/H18 lineage
    form); any other explicit value is left alone.  Returns the files changed.  The source fix is the bind (plan delta)."""
    names = {(d[2:] if d.startswith("-D") else d).split("=", 1)[0] for d in defines}
    if "OT_S81_SERDES_BOOT_RELEASE3" not in names:
        return []
    changed = []
    for f in sorted(Path(rtl_dir).glob("*_bound.sv")):
        text = f.read_text()
        new, n = BOOT_STAGE_ZERO.subn(r"\1", text)
        if n:
            f.write_text(new)
            changed.append(f.name)
            print(f"OT_SERDES_BOOT_STAGES {f.name}: dropped {n} explicit .BOOT_RELEASE_STAGES(0) "
                  "(type define OT_S81_SERDES_BOOT_RELEASE3 decides)")
    return changed


def qn_alternate_stations(rtl_dir, defines):
    """QC-FW-CAP 11-23 phase 2 (FABLE-RC-QC FWCPL-1): the type define OT_ST_QNALT turns the ot_dp_st chains of the staged kit
    bound RTL into QN-polarity pairs (qn_alternate.py, HBM-PLAN-1 pilot form with its yosys chain proof qn_chain_proof.py):
    a chain of k stations whose internal wires have no other reader becomes ot_dp_stn x (k - k%2) + one plain ot_dp_st, so
    every chain output keeps polarity, depth, epoch bit and the station register names (inst/q[b]); only the internal chain
    wires carry the complement, driven by the QN pins (no restoring INV: 34.7k of the 51k relay INV left on slw_fw_v1 after
    OT_DLY_CPL).  Absent define = the kit is byte-identical.  Returns the files changed."""
    names = {(d[2:] if d.startswith("-D") else d).split("=", 1)[0] for d in defines}
    if "OT_ST_QNALT" not in names:
        return []
    import qn_alternate as _QNA
    changed = []
    for f in sorted(Path(rtl_dir).glob("*_bound.sv")):
        if "module ot_dp_stn" in f.read_text():
            continue
        tmp = f.with_suffix(".qnalt.tmp")
        _QNA.main(str(f), str(tmp), str(Path(rtl_dir).parent / f"qn_alternate_{f.stem}.json"))
        tmp.replace(f)
        changed.append(f.name)
    return changed


def serdes_h_post_gpl(kd, names, post_gpl):
    """S81-SERDES-GEN 11-17 (H17 lineage, FABLE-FIX-S81-SERDES2): BOOT_RELEASE3 types run the anchor-aware boot-release placement
    after the transport/RM hooks (the hand kit's post_global_boot3.tcl).  Returns the POST_GLOBAL_PLACE script name."""
    if "OT_S81_SERDES_BOOT_RELEASE3" not in names:
        return post_gpl
    shutil.copyfile(Path(__file__).with_name("serdes_boot_release_local.tcl"), Path(kd) / "serdes_boot_release_local.tcl")
    (Path(kd) / "post_global_boot3.tcl").write_text(f"source /work/{post_gpl}\nsource /work/serdes_boot_release_local.tcl\n")
    return "post_global_boot3.tcl"


def serdes_pre_drt_lines(cfg, kd):
    """PRE_DETAIL_ROUTE chain of a PHY-region serdes kit: netlist ECO (pad_in_direct), PG notch at macro pins, then the M6 guide
    move (the hook chain that gave the first DRC-0 serdes route).  A kit config that already has its own hook keeps it."""
    if any(re.match(r"(override\s+)?export\s+PRE_DETAIL_ROUTE_TCL\b", c) for c in cfg):
        return []
    for f in ("pad_in_direct.tcl", "pg_pin_notch.tcl", "pg_row_guides.tcl", "serdes_pre_drt.tcl"):
        shutil.copyfile(Path(__file__).with_name(f), Path(kd) / f)
    return ["# SERDES-H-FORM: pre-detail-route chain pad_in_direct -> pg_pin_notch -> pg_row_guides (serdes_pre_drt.tcl)",
            "export PRE_DETAIL_ROUTE_TCL = /work/serdes_pre_drt.tcl"]


LATCH_RESTORE_STAGES = (("POST_FLOORPLAN_TCL", "post_floorplan"), ("POST_RESIZE_TCL", "post_resize"))
LATCH_RESTORE_HOOK = "if {{[file exists /work/latch_restore.tcl]}} {{ set ::ot_lr_tag {tag}; uplevel #0 {{source /work/latch_restore.tcl}} }}\n"


def latch_restore_hook_lines(cfg, kd):
    """LATCH-SWAP-0045 (COORD 11-21), every gen_phys kit: latch_restore.tcl after each ORFS repair pass swaps resizer-made
    DFFLQx4 / DFFHQx4 flops back to the DLL / DHL latches they were.  CTS (repair_timing) and GRT (repair_design /
    repair_timing) are covered by the shared cts_post.tcl / grt_post.tcl, which source it after their own repairs; here the
    floorplan (repair_timing) and resize (repair_design / repair_timing) stages get a POST hook.  A kit hook already set
    for VAR (the last definition, as make reads it; removed from cfg in place) runs first.
    Returns the new `export VAR = /work/latch_restore_<stage>.tcl` lines."""
    shutil.copyfile(Path(__file__).with_name("latch_restore.tcl"), Path(kd) / "latch_restore.tcl")
    out = ["# LATCH-SWAP-0045: resizer latch -> flop swaps restored after floorplan / resize (CTS, GRT: cts_post / grt_post)"]
    for var, tag in LATCH_RESTORE_STAGES:
        pat = re.compile(rf"\s*(?:override\s+)?export\s+{var}\s*[:?]?=\s*(\S+)\s*$")
        prev = None
        for k in range(len(cfg) - 1, -1, -1):
            m = pat.match(cfg[k])
            if m:
                prev = prev or m.group(1)
                del cfg[k]
        chain = f"latch_restore_{tag}.tcl"
        body = (f"source {prev}\n" if prev else "") + LATCH_RESTORE_HOOK.format(tag=tag)
        (Path(kd) / chain).write_text(f"# GENERATED by tools/die_plan/gen_phys.py (LATCH-SWAP-0045): {var} chain\n" + body)
        out.append(f"export {var} = /work/{chain}")
    return out


PAD_KEEPOUT_HOOKS = (("PRE_GLOBAL_PLACE_TCL", "pad_gpl_pre.tcl", "ot_pad_halo"),
                     ("PRE_GLOBAL_ROUTE_TCL", "pad_grt_pre.tcl", "ot_pad_keepout"))
# S81-LEAF-OVF 12-17: the keepout obstructions come off again after detailed routing, before ORFS writes 5_2_route.odb (detail_route.tcl
# sources POST_DETAIL_ROUTE_TCL, then orfs_write_db).  The kit's own POST_DETAIL_ROUTE_TCL runs first, with the keepouts still in place.
PAD_KEEPOUT_POST = ("POST_DETAIL_ROUTE_TCL", "pad_drt_post.tcl", "ot_pad_keepout_remove")
# S81-LEAF-OVF 12-17: S81 leaf types (ot_s81sl_leaf__tNN, ot_s81sl_kv_leaf__tNN; the GPL leaf rule's pattern) are the candidates for a
# key-absent default.  The default stays OFF (review B3, AGENTS.md "opt-in parameter, off by default, until its exact gate passes"): leaves
# opt in with the plan key.  Turning it on is the one-line follow-up PAD_KEEPOUT_LEAF_DEFAULT = True, after one real leaf route measures
# runtime, memory, pad hits and the stage-1 binding with ~187k keepout obstructions.
PAD_KEEPOUT_DEFAULT_RE = re.compile(r"^ot_s81sl_(kv_)?leaf__")
PAD_KEEPOUT_LEAF_DEFAULT = False


def pad_keepout_wanted(tn, t):
    """S81-COL-LANE 12-13 / S81-LEAF-OVF 12-17: the plan type key pad_keepout, when present (true or false), decides for ANY type.  Key absent:
    off, unless PAD_KEEPOUT_LEAF_DEFAULT is on, and then on for the S81 leaf types only (PAD_KEEPOUT_DEFAULT_RE: leaf t15 / t62 / t1 measured
    394 / 612 / 291 PG pad hits and 23 / 12 / 5 tap hits).  Columns and every other type and die: key absent = off."""
    v = (t or {}).get("pad_keepout")
    if v is not None:
        return bool(v)
    return bool(PAD_KEEPOUT_LEAF_DEFAULT and tn is not None and PAD_KEEPOUT_DEFAULT_RE.match(str(tn)))


def _last_hook(lines, var):
    base = None
    for ln in lines:
        m = re.match(rf"^(?:override\s+)?export\s+{var}\s*:?=\s*(\S+)\s*$", ln)
        if m:
            base = m.group(1)
    return base


M9STACK = "m9stack.tcl"     # m9apply.py: prepends `source /work/m9stack.tcl` (destroy every M8 / M9 obstruction, PG pads) to a GRT hook


def _hook_sources(kd, path, name, seen=()):
    """does the kit hook PATH (/work/<file>), directly or through what it sources inside the kit, source a file called NAME?"""
    if not path or not path.startswith("/work/") or path in seen or len(seen) > 8:
        return False
    try:
        text = (Path(kd) / path[len("/work/"):]).read_text(errors="replace")
    except OSError:
        return False
    for target in re.findall(r"^[ \t]*source[ \t]+(?:-\S+[ \t]+)*(\S+)", text, re.M):
        target = target.strip('"{}')
        if os.path.basename(target) == name or _hook_sources(kd, target, name, seen + (path,)):
            return True
    return False


def install_pin_gap_guard(kd, tn, t, tool_dir=None, env=None):
    """PIN-GAP 12-22 (COORD), step (a) OPT-IN: environment OT_PIN_GAP_GUARD=1 (or the plan type key pin_gap_guard true) makes the kit stop
    right after pin placement when two different-net block pins on one layer are closer than the deck gap (pin_gap_rules.py: an 80 nm pin
    next to a 32 nm pin on the next M7 track = 8 nm, 32 needed).  The log names both pins, their boxes, the separations and the rule
    (OT_PIN_GAP PAIR lines).  A non-empty plan type key pin_gap_guard_waiver (named reason) turns the stop into a report.
    Unset: nothing is written, the kit is byte-identical.  Chains in front of the kit's last PRE_GLOBAL_PLACE_TCL (runs after io
    placement).  -> (wrapper, base, mode) or None."""
    env = os.environ if env is None else env
    t = t or {}
    if not (env.get("OT_PIN_GAP_GUARD") == "1" or t.get("pin_gap_guard") is True):
        return None
    kd = Path(kd)
    cfgp = kd / "config.mk"
    lines = cfgp.read_text().splitlines()
    base = _last_hook(lines, "PRE_GLOBAL_PLACE_TCL")
    if base is None:
        raise SystemExit("pin_gap_guard: the kit config.mk sets no PRE_GLOBAL_PLACE_TCL to chain")
    waiver = t.get("pin_gap_guard_waiver")
    mode = "report" if isinstance(waiver, str) and waiver.strip() else "stop"
    import pin_gap_rules
    rules = " ".join(f"{L} {{{x} {y}}}" for L, (x, y) in sorted(pin_gap_rules.RULES_NM.items()))
    shutil.copyfile(Path(tool_dir or Path(__file__).resolve().parent) / "pin_gap_guard.tcl", kd / "pin_gap_guard.tcl")
    note = "" if mode == "stop" else ", waiver: " + waiver.strip().replace("\n", " ")
    (kd / "pin_gap_gpl_pre.tcl").write_text(
        f"# GENERATED (PIN-GAP guard, mode {mode}{note}): pin pairs under the deck gap, then the kit's PRE_GLOBAL_PLACE_TCL\n"
        f"source /work/pin_gap_guard.tcl\n"
        f"ot_pin_gap_guard [dict create {rules}] {mode}\n"
        f"source {base}\n")
    with cfgp.open("a") as f:
        f.write("# PIN-GAP guard 12-22: different-net pin pairs under the deck gap checked after pin placement\n"
                "override export PRE_GLOBAL_PLACE_TCL = /work/pin_gap_gpl_pre.tcl\n")
    return "pin_gap_gpl_pre.tcl", base, mode


def place_blockage_rows(t):
    """PLACE-BLOCKAGE 12-23: the validated rows of the plan type key place_blockages (absent / empty = [])."""
    rows = (t or {}).get("place_blockages") or []
    for i, r in enumerate(rows):
        x0, y0, x1, y1 = r["rect_um"]
        if not (x0 < x1 and y0 < y1):
            raise ValueError(f"place_blockages[{i}]: rect_um {r['rect_um']} is empty or inverted")
        d = r["max_density_pct"]
        if not (0 < d <= 100):
            raise ValueError(f"place_blockages[{i}]: max_density_pct {d} not in (0, 100]")
        if r.get("until") != "global":
            raise ValueError(f"place_blockages[{i}]: until must be 'global', got {r.get('until')!r}")
    return rows


def install_place_blockages(kd, tn, t):
    """PLACE-BLOCKAGE 12-23 (plan type key place_blockages): each row is one odb::dbBlockage_create + setMaxDensity, made after the kit's last
    PRE_GLOBAL_PLACE_TCL ran (the placer honours the cap in global placement) and destroyed again, with every other blockage whose
    getMaxDensity() > 0, in front of the kit's last PRE_DETAIL_PLACE_TCL (dpl treats a blockage as a hard obstacle).  Reads the written
    config.mk, appends two override lines.  Key absent: nothing written (byte-identical kit).  A kit with no PRE_GLOBAL_PLACE_TCL / PRE_DETAIL_PLACE_TCL to chain stops with an error
    (as pad_keepout and pin_gap_guard).  -> (pre, dpre) file names or None."""
    rows = place_blockage_rows(t)
    if not rows:
        return None
    kd = Path(kd)
    cfgp = kd / "config.mk"
    lines = cfgp.read_text().splitlines()
    gbase = _last_hook(lines, "PRE_GLOBAL_PLACE_TCL")
    dbase = _last_hook(lines, "PRE_DETAIL_PLACE_TCL")
    for var, base in (("PRE_GLOBAL_PLACE_TCL", gbase), ("PRE_DETAIL_PLACE_TCL", dbase)):
        if base is None:
            raise SystemExit(f"place_blockages: the kit config.mk sets no {var} to chain")
    pre = ["# GENERATED (plan place_blockages): the kit's PRE_GLOBAL_PLACE_TCL, then partial placement blockages (max density) for global place",
           "if {[info level] > 0} { uplevel #0 [list source [info script]]; return }"]
    pre.append(f"source {gbase}")
    pre.append("set blk [ord::get_db_block]; set dbu [$blk getDbUnitsPerMicron]")
    for r in rows:
        x0, y0, x1, y1 = (f"{float(v):.6g}" for v in r["rect_um"])
        pre += [f"set b [odb::dbBlockage_create $blk [expr {{int({x0}*$dbu)}}] [expr {{int({y0}*$dbu)}}] [expr {{int({x1}*$dbu)}}] [expr {{int({y1}*$dbu)}}]]",
                f"$b setMaxDensity {float(r['max_density_pct']):.6g}",
                f"puts \"OT_PLACE_BLOCKAGE partial blockage x{x0}-{x1} y{y0}-{y1} max density {float(r['max_density_pct']):.6g} %\""]
    dpre = ["# GENERATED (plan place_blockages): drop every partial placement blockage (max density > 0), then the kit's PRE_DETAIL_PLACE_TCL",
            "if {[info level] > 0} { uplevel #0 [list source [info script]]; return }",
            "set blk [ord::get_db_block]; set nd 0",
            "foreach b [$blk getBlockages] { if {[$b getMaxDensity] > 0} { odb::dbBlockage_destroy $b; incr nd } }",
            'puts "OT_PLACE_BLOCKAGE removed $nd partial blockage(s) before detail place"']
    dpre.append(f"source {dbase}")
    (kd / "place_blockage_gpl_pre.tcl").write_text("\n".join(pre) + "\n")
    (kd / "place_blockage_dpl_pre.tcl").write_text("\n".join(dpre) + "\n")
    with cfgp.open("a") as f:
        f.write("# PLACE-BLOCKAGE 12-23 (plan partition_types.<type>.place_blockages): partial blockage in global place, destroyed before detail place\n"
                "override export PRE_GLOBAL_PLACE_TCL = /work/place_blockage_gpl_pre.tcl\n"
                "override export PRE_DETAIL_PLACE_TCL = /work/place_blockage_dpl_pre.tcl\n")
    return "place_blockage_gpl_pre.tcl", "place_blockage_dpl_pre.tcl"


ROWLESS_FILES = (("rowless_block_pre.tcl", "PRE_GLOBAL_PLACE_TCL"), ("rowless_block_release.tcl", "PRE_DETAIL_PLACE_TCL"), ("rowless_block_post.tcl", "POST_DETAIL_PLACE_TCL"))


def rowless_block_cfg(t):
    """ROWLESS 12-24 (plan type key rowless_block {minw_um, maxn, fixed}; absent = off): the validated settings or None."""
    r = (t or {}).get("rowless_block")
    if r is None or r is False:
        return None
    if not isinstance(r, dict):
        raise ValueError("rowless_block must be an object {minw_um, maxn, fixed}")
    unknown = sorted(set(r) - {"minw_um", "maxn", "fixed"})
    if unknown:
        raise ValueError(f"rowless_block: unknown key(s) {unknown}")
    cfg = dict(minw_um=float(r.get("minw_um", 1.08)), maxn=int(r.get("maxn", 20000)), fixed=bool(r.get("fixed", True)))
    if not cfg["minw_um"] > 0 or cfg["maxn"] < 1:
        raise ValueError(f"rowless_block: minw_um {cfg['minw_um']} must be > 0 and maxn {cfg['maxn']} >= 1")
    return cfg


def install_rowless_block(kd, tn, t):
    """ROWLESS 12-24 (M11-SVC-HI, COORD): global placement counts area that has no placement row (rows cut by macro halos, taps, power) as free, so channels come out
    over-full and the legalizer hangs for hours.  Plan key rowless_block {minw_um, maxn, fixed}: three hooks copied from the templates rowless_block_*.tcl.tmpl into the kit,
    each CHAINING the kit's own hook of the same slot (read from config.mk; none = nothing to chain): the pre hook makes a hard dbBlockage over every area that is neither a row
    segment (>= minw_um wide) nor under a macro before global placement and prints core-rows-macros-blocked as a % of core; the release hook (PRE_DETAIL_PLACE_TCL) counts cells
    with the centre off rows, removes those blockages and (fixed) blocks the fixed edge/tap cells; the post hook removes the latter.  Key absent: nothing written (byte-identical kit).
    -> the three file names or None."""
    cfg = rowless_block_cfg(t)
    if cfg is None:
        return None
    kd = Path(kd)
    cfgp = kd / "config.mk"
    lines = cfgp.read_text().splitlines()
    env = (f"set ::env(OT_ROWLESS_BLOCK) 1\nset ::env(OT_ROWLESS_MINW) {cfg['minw_um']:.6g}\nset ::env(OT_ROWLESS_MAXN) {cfg['maxn']}\n"
           f"set ::env(OT_ROWLESS_FIXED) {1 if cfg['fixed'] else 0}\n")
    bases = {var: _last_hook(lines, var) for _, var in ROWLESS_FILES}
    out = []
    for name, var in ROWLESS_FILES:
        txt = (Path(__file__).resolve().parent / (name + ".tmpl")).read_text().replace("@ENV@", env)
        b = bases[var]
        if name.endswith("pre.tcl"):
            txt = txt.replace("  source @GBASE@\n", f"  source {b}\n" if b else "")
        elif name.endswith("release.tcl"):
            txt = txt.replace("  source @DBASE@\n", f"  source {b}\n" if b else "")
        else:
            txt = txt.replace("@PCHAIN@", f"  source {b}\n" if b else "")
        (kd / name).write_text(txt)
        out.append(name)
    with cfgp.open("a") as f:
        f.write("# ROWLESS 12-24 (plan partition_types.<type>.rowless_block): blockage over row-less area before global place, released before detail place; each hook chains the kit's own\n")
        for name, var in ROWLESS_FILES:
            f.write(f"override export {var} = /work/{name}\n")
    return tuple(out)


REG_CHAIN_EVEN_KEYS = {"hop_um": ("OT_RSP_HOP_UM", 200.0), "fill": ("OT_RSP_FILL", 0.45), "bad_um": ("OT_RSP_BAD_UM", 405.0)}


def reg_chain_even_cfg(t):
    """REG-CHAIN-EVEN 12-25 (plan type key reg_chain_even {hop_um, fill, bad_um, report_only}, {} = defaults; absent = off): settings or None."""
    r = (t or {}).get("reg_chain_even")
    if r is None:
        return None
    if not isinstance(r, dict):
        raise ValueError("reg_chain_even must be an object {hop_um, fill, bad_um, report_only}")
    unknown = sorted(set(r) - set(REG_CHAIN_EVEN_KEYS) - {"report_only"})
    if unknown:
        raise ValueError(f"reg_chain_even: unknown key(s) {unknown}")
    cfg = {k: float(r.get(k, d)) for k, (_, d) in REG_CHAIN_EVEN_KEYS.items()}
    if not (cfg["hop_um"] > 0 and cfg["bad_um"] > 0 and 0 < cfg["fill"] <= 1):
        raise ValueError(f"reg_chain_even: hop_um and bad_um must be > 0 and fill in (0, 1], got {cfg}")
    cfg["report_only"] = bool(r.get("report_only", False))
    return cfg


def install_reg_chain_even(kd, tn, t):
    """REG-CHAIN-EVEN 12-25 (KVLEAF): spread pure register chains evenly between their ends after global placement (reg_chain_even.tcl).  The wrapper
    reg_chain_even_chain.tcl sources the kit's LAST PRE_RESIZE_TCL hook first, so no other hook is replaced, and is itself chained by norepair.tcl.
    Key absent: nothing written (byte-identical kit).  -> 'reg_chain_even_chain.tcl' or None."""
    cfg = reg_chain_even_cfg(t)
    if cfg is None:
        return None
    kd = Path(kd)
    cfgp = kd / "config.mk"
    text = cfgp.read_text()
    base = _last_hook(text.splitlines(), "PRE_RESIZE_TCL")
    shutil.copyfile(Path(__file__).with_name("reg_chain_even.tcl"), kd / "reg_chain_even.tcl")
    env = "".join(f"set ::env({REG_CHAIN_EVEN_KEYS[k][0]}) {cfg[k]:.6g}\n" for k in REG_CHAIN_EVEN_KEYS)
    (kd / "reg_chain_even_chain.tcl").write_text((f"source {base}\n" if base else "") + env + f"set ::env(OT_RELAY_SPREAD) {0 if cfg['report_only'] else 1}\n"
                                               "source /work/reg_chain_even.tcl\n")
    cfgp.write_text(text + ("" if text.endswith("\n") or not text else "\n")
                    + "# REG-CHAIN-EVEN 12-25 (plan partition_types.<type>.reg_chain_even): even register chains after global place; chains the kit's own hook\n"
                    "override export PRE_RESIZE_TCL = /work/reg_chain_even_chain.tcl\n")
    return "reg_chain_even_chain.tcl"


def repair_mode_of(t):
    """REPAIR-MODE 12-23: the plan type key repair_mode ('none' | 'stage1' | absent)."""
    v = (t or {}).get("repair_mode")
    if v not in (None, "none", "stage1"):
        raise ValueError(f"repair_mode must be 'none' or 'stage1', got {v!r}")
    return v


def norepair_tcl(base):
    """REPAIR-MODE: norepair.tcl = the kit's chained PRE_RESIZE_TCL hook (today the KW-FIX-44 gate /work/gp_noconverge_gate.tcl), then the repair_design_helper no-op."""
    return (f"source {base}\n"
            'proc repair_design_helper {} { puts "OT_NOREPAIR repair_design skipped (stage 1, not timing-ready)" }\n')


NOT_TIMING_READY_TEXT = "stage 1 only: 3_4 repair_design skipped, SKIP_INCREMENTAL_REPAIR=1; NOT TIMING-READY (stage 2 needs repair)\n"


def install_repair_mode(kd, tn, t):
    """REPAIR-MODE 12-23 (plan type key repair_mode): 'stage1' = what the lane script nr_patch.sh did to a kit, in the style of install_place_blockages:
    norepair.tcl sources the kit's LAST PRE_RESIZE_TCL hook (_last_hook) and then turns 3_4's repair_design_helper into a no-op; config.mk gets
    'override export PRE_RESIZE_TCL = /work/norepair.tcl' appended (the old line stays), 'export SKIP_INCREMENTAL_REPAIR = 1' appended unless an
    '^export SKIP_INCREMENTAL_REPAIR' line exists (skips the 5_1 repair / incremental route); and the marker NOT_TIMING_READY (read only by signoff.py run
    at stage 2 / 3, which refuses such a kit).  A kit with no PRE_RESIZE_TCL to chain stops with an error, nothing written.
    'none' / absent: nothing written (byte-identical kit).  -> 'norepair.tcl' or None."""
    if repair_mode_of(t) != "stage1":
        return None
    kd = Path(kd)
    cfgp = kd / "config.mk"
    text = cfgp.read_text()
    base = _last_hook(text.splitlines(), "PRE_RESIZE_TCL")
    if base is None:
        raise SystemExit("repair_mode: the kit config.mk sets no PRE_RESIZE_TCL to chain")
    (kd / "norepair.tcl").write_text(norepair_tcl(base))
    add = ["# REPAIR-MODE 12-23 (plan partition_types.<type>.repair_mode = stage1): no 3_4 repair_design, no 5_1 incremental repair; NOT TIMING-READY",
           "override export PRE_RESIZE_TCL = /work/norepair.tcl"]
    if not re.search(r"^export SKIP_INCREMENTAL_REPAIR", text, re.M):
        add.append("export SKIP_INCREMENTAL_REPAIR = 1")
    cfgp.write_text(text + ("" if text.endswith("\n") or not text else "\n") + "\n".join(add) + "\n")
    (kd / "NOT_TIMING_READY").write_text(NOT_TIMING_READY_TEXT)
    return "norepair.tcl"


def gpl_routability_lines(t, gpl_plain):
    """GPL-ROUTABILITY 12-23: the config.mk lines for GPL_ROUTABILITY_DRIVEN / GPL_TIMING_DRIVEN.  Plan type key gpl_routability 'on' = 1,
    'off' = 0 (overrides the run-wide gpl_plain for the routability line); absent = as before (both 0 under gpl_plain, else nothing)."""
    v = (t or {}).get("gpl_routability")
    if v not in (None, "on", "off"):
        raise ValueError(f"gpl_routability must be 'on' or 'off', got {v!r}")
    out = []
    if v is not None:
        out.append(f"export GPL_ROUTABILITY_DRIVEN = {1 if v == 'on' else 0}")
    elif gpl_plain:
        out.append("export GPL_ROUTABILITY_DRIVEN = 0")
    if gpl_plain:
        out.append("export GPL_TIMING_DRIVEN = 0")
    return out


def install_pad_keepout(kd, tn, t, tool_dir=None):
    """PAD-KEEPOUT: copy pad_keepout.tcl into the kit and chain a wrapper in front of the kit's LAST PRE_GLOBAL_PLACE_TCL (face_flops.tcl or
    its chain: source pad_keepout.tcl, ot_pad_halo = hard placement blockages around the tap pads) and PRE_GLOBAL_ROUTE_TCL
    (hold_repair_pre.tcl or its chain: ot_pad_keepout = M8/M9 routing obstructions over every die pad), and one AFTER the kit's last
    POST_DETAIL_ROUTE_TCL (S81-LEAF-OVF 12-17: the kit's hook, then ot_pad_keepout_remove = the keepout obstructions destroyed before
    5_2_route.odb is written; a kit with no POST_DETAIL_ROUTE_TCL gets the removal alone).  Reads the written config.mk, appends the
    override lines.  pad_keepout_wanted false: nothing written (byte-identical kit).  -> list of (var, wrapper, base or None)."""
    if not pad_keepout_wanted(tn, t):
        return []
    kd = Path(kd)
    cfgp = kd / "config.mk"
    lines = cfgp.read_text().splitlines()
    shutil.copyfile(Path(tool_dir or Path(__file__).resolve().parent) / "pad_keepout.tcl", kd / "pad_keepout.tcl")
    out, add = [], []
    for var, wrapper, proc in PAD_KEEPOUT_HOOKS:
        base = _last_hook(lines, var)
        if base is None:
            raise SystemExit(f"pad_keepout: the kit config.mk sets no {var} to chain")
        # S81-LEAF-OVF F4: a base chain that already sources m9stack.tcl (m9apply.py ran BEFORE this) destroys every M8 / M9
        # obstruction, the keepouts included: lay them again after it (ot_pad_keepout is idempotent).  m9apply after this = m9stack
        # prepended to the wrapper itself, in front of the keepout: nothing to do.
        again = (f"# the kit's chain sources {M9STACK} (destroys every M8 / M9 obstruction): the pad keepout again after it\n{proc}\n"
                 if proc == "ot_pad_keepout" and _hook_sources(kd, base, M9STACK) else "")
        (kd / wrapper).write_text(f"# GENERATED (plan pad_keepout): die pads, then the kit's {var}\n"
                                  f"source /work/pad_keepout.tcl\n{proc}\nsource {base}\n" + again)
        add.append(f"override export {var} = /work/{wrapper}")
        out.append((var, wrapper, base))
    var, wrapper, proc = PAD_KEEPOUT_POST
    base = _last_hook(lines, var)
    (kd / wrapper).write_text(f"# GENERATED (plan pad_keepout): the kit's {var} (if any), then the pad keepouts removed before write_db\n"
                              + (f"source {base}\n" if base else "") + f"source /work/pad_keepout.tcl\n{proc}\n")
    add.append(f"override export {var} = /work/{wrapper}")
    out.append((var, wrapper, base))
    with cfgp.open("a") as f:
        f.write("# PAD-KEEPOUT 12-13 (plan partition_types.<type>.pad_keepout): pad_keepout.tcl halo before GPL, "
                "M8/M9 obstructions before GRT, removed after DRT\n"
                + "\n".join(add) + "\n")
    return out


def stage_hook_lines(cfg, kd, var, scripts, chain):
    """Generic kit stage hook (S81-SERDES-GEN 11-17): chain kit scripts onto the ORFS stage hook VAR (PRE_DETAIL_PLACE_TCL,
    POST_DETAIL_PLACE_TCL = after detailed placement, before CTS, ...).  The script the kit config already names for VAR (if any) runs
    first; its line is removed from cfg in place.  No scripts = no lines, no file: the kit is byte-identical (no-op).
    Returns the new `export VAR = /work/<chain>` line list; chain is a kit file name written here."""
    scripts = [x for x in scripts if x]
    if not scripts:
        return []
    pat = re.compile(rf"\s*(?:override\s+)?export\s+{var}\s*=\s*/work/(\S+)\s*$")
    prev = None
    for i, c in enumerate(cfg):
        m = pat.match(c)
        if m:
            prev = m.group(1)
            del cfg[i]
            break
    body = "".join(f"source /work/{x}\n" for x in ([prev] if prev else []) + scripts)
    (Path(kd) / chain).write_text(f"# GENERATED by tools/die_plan/gen.py phys: stage hook chain of {var}\n" + body)
    return [f"export {var} = /work/{chain}"]


def p5_xo_spread_hook(cfg, kd, tn, typ):
    """Preserve the widened P5 XO aperture through ordinary detailed placement."""
    clock = typ.get("clock") or {}
    source = ((clock.get("landing_contract") or {}).get("bands") or {}).get("xo_i0") or {}
    profile = source.get("placement_xo_spread")
    if profile is None:
        return []
    if (
        tn != "col_h9_r0_p5__t1__pvb22875c0"
        or profile != {"rect_um": [1373, 970, 1426, 1227], "stretch": 1.35, "halo_um": 4.32, "seating_limit_um": 10.8}
        or source.get("freg_rect_um") != [1427.76, 978.48, 1436.4, 1226.88]
        or (source.get("dsel_data_scope") or {}).get("word_bits") != [1098]
        or (source.get("dsel_data_scope") or {}).get("slots") != 8
    ):
        raise ValueError(f"{tn}: P5 XO aperture does not match the reviewed eight-slot source")

    kd = Path(kd)
    script = "p5_xo_spread.tcl"
    entry = "p5_xo_spread_apply.tcl"
    shutil.copyfile(Path(__file__).with_name(script), kd / script)
    box = " ".join(map(str, profile["rect_um"]))
    (kd / entry).write_text(
        f"source /work/{script}\n"
        "set p5_xo_keep_file [open /work/p5_xo_inner_anchors.tcl]\n"
        "set p5_xo_keep [read $p5_xo_keep_file]\n"
        "close $p5_xo_keep_file\n"
        'if {[llength $p5_xo_keep] != 34} {error "OT_P5_XO_SPREAD expected 34 scoped landing anchors"}\n'
        f"::ot_p5_xo_spread::run [ord::get_db_block] u_bound.u_cland_xo_i0 {{{box}}} "
        f"{profile['stretch']} {profile['halo_um']} {profile['seating_limit_um']} $p5_xo_keep apply\n"
        "unset p5_xo_keep p5_xo_keep_file\n"
    )
    return stage_hook_lines(cfg, kd, "PRE_DETAIL_PLACE_TCL", [entry], "p5_xo_spread_chain.tcl")

def p5_xo_d4_row_shift_hook(cfg, kd, tn, typ):
    """Apply an exact-row D4 XO placement repair after detailed placement."""
    band = ((typ.get("clock") or {}).get("landing_contract") or {}).get("bands", {}).get("xo_i0", {})
    profile = band.get("placement_xo_d4_row_shift")
    if profile is None:
        return []
    cohort = ("pvc1b82625", "pvc6e5797f", "pvc93af856", "pveda1ecc9")
    if (tn not in {"col_h9_r0_p5__t1__" + suffix for suffix in cohort}
            or profile != {"rect_um": [1356.48, 972, 1438.56, 1226.88], "xmin_um": 1400, "shift_um": 10.8,
                           "epoch_xy_um": [1397.412, 1024.38]}
            or band.get("rect_um") != [1386.72, 978.276, 1425.6, 1218.24]
            or band.get("width") != 1104 or band.get("ring_width") != 1152 or band.get("ring_place") != "ff"
            or any(key in band for key in ("freg_rect_um", "rects_um", "dsel_cone", "dsel_data_scope"))):
        raise ValueError(f"{tn}: does not match the reviewed four-slot XO row repair")
    kd = Path(kd)
    script = "p5_xo_spread.tcl"
    entry = "p5_xo_d4_row_shift_apply.tcl"
    shutil.copyfile(Path(__file__).with_name(script), kd / script)
    rect = " ".join(map(str, profile["rect_um"]))
    ex, ey = profile["epoch_xy_um"]
    (kd / entry).write_text(
        f"source /work/{script}\n"
        f"::ot_p5_xo_d4::run [ord::get_db_block] {{{rect}}} "
        f"{profile['xmin_um']} {profile['shift_um']} {{{ex} {ey}}} apply\n"
    )
    return stage_hook_lines(cfg, kd, "POST_DETAIL_PLACE_TCL", [entry], "p5_xo_d4_row_shift_chain.tcl")

def p5_xo_d4_select_spread_hook(cfg, kd, tn, typ):
    """Add the reviewed four-slot XO read-selector profile after detailed placement."""
    contract = (typ.get("clock") or {}).get("landing_contract") or {}
    band = contract.get("bands", {}).get("xo_i0", {})
    key = "placement_xo_d4_select_spread"
    profile = band.get(key)
    mirrors = [item.get("band") or {} for item in contract.get("collector_local_sources", [])
               if item.get("name") == "xo_i0"]
    if profile is None and all(key not in mirror for mirror in mirrors):
        return []
    cohort = ("pvee6f8140", "pvf71da13a", "pvf731e6ec")
    if (tn not in {"col_h9_r0_p5__t1__" + suffix for suffix in cohort}
            or profile != {"profile": "four_slot_own_read_channel"} or mirrors != [band]
            or band.get("rect_um") != [1386.72, 978.276, 1425.6, 1218.24]
            or band.get("width") != 1104 or band.get("ring_width") != 1152 or band.get("ring_place") != "ff"
            or any(field in band for field in ("freg_rect_um", "rects_um", "dsel_cone", "dsel_data_scope",
                                                "placement_xo_d4_row_shift"))):
        raise ValueError(f"{tn}: does not match the reviewed four-slot XO read-selector profile")
    kd = Path(kd)
    script = "p5_xo_spread.tcl"
    entry = "p5_xo_d4_select_spread_apply.tcl"
    shutil.copyfile(Path(__file__).with_name(script), kd / script)
    (kd / entry).write_text(
        f"source /work/{script}\n"
        "::ot_p5_xo_d4::run_select_profile [ord::get_db_block] apply\n"
    )
    return stage_hook_lines(cfg, kd, "POST_DETAIL_PLACE_TCL", [entry], "p5_xo_d4_select_spread_chain.tcl")


def ft_data_corridor_lines(cfg, kd, tn, t, budgets):
    """Keep exclusive existing same-bit repeats within authored FT stage corridors."""
    records = []
    polarity = (budgets.get("ft_polarity_local_group_by_type") or {}).get(tn)
    exact_polarity = (budgets.get("ft_polarity_local_sites_by_type") or {}).get(tn)
    for slot in t.get("ft_slots", ()):
        stages = slot.get("buffer_corridor_stages")
        if stages is None:
            continue
        first, last = stages
        name = slot["name"]
        keep_polarity = int(bool(exact_polarity) and polarity == f"u_bound.u_ft_{name}_o_0")
        records.append(f"{{{name} {first} {last} {slot['width']} {keep_polarity}}}")
    if not records:
        return []
    for name in ("authority_input_local.tcl", "ft_data_corridors.tcl"):
        shutil.copyfile(Path(__file__).with_name(name), Path(kd) / name)
    (Path(kd) / "ft_data_corridors_setup.tcl").write_text(
        "if {[info exists ::env(OT_SERDES_AUTH_INPUT_LOCAL)] && $::env(OT_SERDES_AUTH_INPUT_LOCAL) eq \"1\"} {\n"
        "    error \"FT data and SerDes authority corridor hooks cannot share a kit stage\"\n"
        "}\n"
        "source /work/authority_input_local.tcl\n"
        "source /work/ft_data_corridors.tcl\n"
        f"ot_ft_data_corridors::run {{{' '.join(records)}}} /work/ft_polarity_local_sites.tsv\n"
    )
    return stage_hook_lines(cfg, kd, "PRE_DETAIL_PLACE_TCL", ["ft_data_corridors_setup.tcl"],
                            "ft_data_pre_dpl_chain.tcl")


def post_dpl_hook_lines(cfg, kd, env=None, type_name=None):
    """Gen env OT_POST_DPL_SCRIPTS = comma list of kit-local script names (already staged in the kit) -> POST_DETAIL_PLACE_TCL chain.
    Unset/empty = no-op."""
    env = os.environ if env is None else env
    scripts = [x.strip() for x in env.get("OT_POST_DPL_SCRIPTS", "").split(",") if x.strip()]
    if type_name == "hd_lep0N_w" and env.get("OT_HEAD_WEST_RRL265") == "1":
        script = "head_west_rrl265.tcl"
        entry = "head_west_rrl265_apply.tcl"
        shutil.copyfile(Path(__file__).with_name(script), kd / script)
        (kd / entry).write_text(f"source /work/{script}\nwest_d51_265_buffer apply\n")
        scripts.append(entry)
    return stage_hook_lines(cfg, kd, "POST_DETAIL_PLACE_TCL", scripts, "post_dpl_chain.tcl")


SERDES_COHORT_FILES = ("serdes_cohorts.tcl", "serdes_reset_graph.tcl", "reset_cohort_model.py", "serdes_cohorts_env.py")
SERDES_CORRIDOR_FILES = ("serdes_corridor.tcl", "authority_input_local.tcl", "serdes_boot_transport_local.tcl")


def serdes_cohort_hook(kd, env):
    """Reset-relay cohorts computed at PRE_CTS from the placed block (serdes_cohorts.tcl before clock_taps.tcl).  Returns True when
    wired.  Gen env OT_SERDES_COHORTS=0 opts out; a kit whose pre_cts.tcl has no clock_taps step gets nothing."""
    if env.get("OT_SERDES_COHORTS") == "0":
        return False
    pc = Path(kd) / "pre_cts.tcl"
    mark = "source /work/clock_taps.tcl\n"
    if not pc.exists() or pc.read_text().count(mark) != 1:
        return False
    for f in SERDES_COHORT_FILES:
        shutil.copyfile(Path(__file__).with_name(f), Path(kd) / f)
    pc.write_text(pc.read_text().replace(mark, "source /work/serdes_cohorts.tcl\n" + mark))
    return True


def serdes_h_lines(cfg, kd, names, env, post_gpl):
    """Serdes family form of the H17 lineage, keyed on a PHY supply region + the RCK4 source profile (never a type name):
    spread placement (PLACE_DENSITY 0.30: 0.5 clumped the XOR plates, DRT-0255), AM metadata reflow before resize
    (h4_meta_reflow.tcl, sources gp_noconverge_gate itself), clock leaf slew 165 ps, boot release placed locally.  Gen env
    OT_SERDES_H_FORM=0 opts out; an explicit PRE_RESIZE_TCL in the kit config is kept."""
    # SERDES-H-DENSITY 12-06 (SERDES-ECO-STG): gen env OT_SERDES_H_DENSITY=D replaces the form's 0.30.  The line below is the LAST
    # PLACE_DENSITY of a serdes config.mk, so OT_CONS_UTIL alone never changed the placed density of a serdes kit (arms with
    # OT_CONS_UTIL 0.20 / 0.18 generated PLACE_DENSITY 0.3 like the baseline).  Unset = 0.30, byte for byte.
    dens = float(env.get("OT_SERDES_H_DENSITY") or SERDES_H_DENSITY)
    if not 0.02 <= dens <= 1.0:
        raise ValueError(f"OT_SERDES_H_DENSITY={dens}: must be in [0.02, 1]")
    out = [f"# SERDES-H-FORM: PHY-region serdes placement form (H17 lineage)",
           f"export PLACE_DENSITY = {dens:g}",
           f"export OT_CLK_LEAF_SLEW_PS = {SERDES_H_LEAF_SLEW_PS}"]
    if SERDES_DEC_CORE not in names and not any(re.match(r"\s*(?:override\s+)?export\s+PRE_RESIZE_TCL\b", c) for c in cfg):
        shutil.copyfile(Path(__file__).with_name("h4_meta_reflow.tcl"), Path(kd) / "h4_meta_reflow.tcl")
        out.append("export PRE_RESIZE_TCL = /work/h4_meta_reflow.tcl")
    if "OT_S81_SERDES_BOOT_RELEASE3" in names:
        out.append("export OT_SERDES_BOOT_RELEASE_LOCAL = 1")
        # FABLE-FIX-S81-SERDES 11-18: the private BUF/INV chain between two release stages is seated on the line between them
        # (serdes_boot_release_local.tcl ot_serdes_boot_path_local).  the H18 / H19 pilots stopped on exactly this path: stage 0 ->
        # stage 1 is 363 um apart but its inverter sat 544 um west, about 1.37 mm of chain, recovery -135 (CTS) / -192 (GRT gate).
        out.append("export OT_SERDES_BOOT_PATH_LOCAL = 1")
        # corridor correction (authority input + boot transport) at PRE_DETAIL_PLACE: opt-in until proven on a clean generated DB
        if env.get("OT_SERDES_CORRIDOR") == "1":
            for f in SERDES_CORRIDOR_FILES:
                shutil.copyfile(Path(__file__).with_name(f), Path(kd) / f)
            out += stage_hook_lines(cfg, kd, "PRE_DETAIL_PLACE_TCL", ["serdes_corridor.tcl"], "serdes_pre_dpl_chain.tcl")
    if serdes_cohort_hook(kd, env):
        out.append("# SERDES-H-FORM: bounded reset-relay cohorts from the placed block (serdes_cohorts.tcl, PRE_CTS)")
    return out


def txl_mid_exports(cfg, kd, env=None, defines=()):
    """KW-FIX-43 11-10 (DIE-S81-85 serdes TXL4, COORD): opt-in at generation (OT_TXL_MID=1; OT_TXL_MID_CHAINS = instance
    chains, spaces or commas, default u_txl in the hook): copy txl_mid.tcl into the kit and run it as POST_GLOBAL_PLACE_TCL
    (each relay row and its hop buffers / inverters placed evenly from source to sink; placement only, no netlist change).
    SERDES-TXPIPE 11-14: the type defines OT_S81_SERDES_TXPIPE / OT_S81_SERDES_RXPIPE (defines: the kit VERILOG_DEFINES,
    bare or -D) turn it on by themselves with their chains (SERDES_PIPE_CHAINS, after any env chains) and the macro-face
    rule OT_TXL_MID_FACE = 1 (the row next to the PMA macro sits at its pin).
    RCK_RELAY4 additionally requires the actual current native/AM source and emits the joint RX+4 hook.
    Unset = no lines, the kit is byte-identical."""
    env = os.environ if env is None else env
    names = {(d[2:] if d.startswith("-D") else d).split("=", 1)[0] for d in defines}
    # LOCAL4 reports a freed slot one edge later in each clock: without WFULL8 the FIFO is full with no clock offset to spare (simulated: 80 of
    # 400,000 beats lost at +200 ppm with the normal idle beat every 1,024; with WFULL8 none).
    assert "OT_S81_RM_LOCAL4" not in names or "OT_S81_RM_WFULL8" in names, (
        "OT_S81_RM_LOCAL4 without OT_S81_RM_WFULL8 loses beats when the sender's clock is faster")
    rck4 = "OT_S81_RCK_RELAY4" in names
    am_clock = env.get("OT_S81_RCK_AM_COHORT") == "1"
    chn_pad = env.get("OT_S81_CHN_CK_PAD") == "1"
    assert not chn_pad or "OT_S81_DCHN_KLOCK" in names, "OT_S81_CHN_CK_PAD serves the OT_S81_DCHN_KLOCK lockups into u_dec.u_chn only"
    assert not (chn_pad and SERDES_DEC_CORE in names), "OT_S81_CHN_CK_PAD: u_dec.u_chn is inside the OT_S81_SERDES_DEC_CORE hard core"
    rm_local = env.get("OT_SERDES_RM_LOCAL") == "1"
    assert not rm_local or rck4, "S81 RM locality requires the actual RCK4 native source profile"
    assert not (rm_local and "OT_S81_SERDES_RM_WPL8" in names), "S81 RM locality helper has no RM_WPL8 scope (58-FF selector)"
    assert not am_clock or rck4, "S81 AM cohort requires the actual RCK4 source profile"
    dec_core = SERDES_DEC_CORE in names
    assert not (am_clock and dec_core), "S81 AM cohort names u_dec.u_face_am3, inside the OT_S81_SERDES_DEC_CORE hard core"
    rck4_face = rck4 and not dec_core          # the RCK4 face / transport hook places cells of the decoder only
    if rck4_face:
        s81_rck4_source_contract(cfg, kd, names)
    pipe = [c for d, cs in SERDES_PIPE_CHAINS.items() if d in names for c in cs
            if not (dec_core and c.startswith(SERDES_DEC_CORE_PREFIX))]
    if env.get("OT_TXL_MID") != "1" and not pipe:
        return []
    # S81-LPR-FOREST 11-23 (ledger x14): a serdes kit whose decoder carries landing reset forests (OT_S81_LPR_FOREST) already
    # holds the forest_recluster.tcl POST_GLOBAL_PLACE hook; it runs first, then the serdes hook, from one wrapper.
    forest_hook = "export POST_GLOBAL_PLACE_TCL = /work/forest_recluster.tcl"
    forest = forest_hook in cfg
    assert not any(c.startswith("export POST_GLOBAL_PLACE_TCL") and c != forest_hook for c in cfg), "OT_TXL_MID: POST_GLOBAL_PLACE_TCL in use"
    chains = env.get("OT_TXL_MID_CHAINS", "").replace(",", " ").split() if env.get("OT_TXL_MID") == "1" else []
    if dec_core:
        chains = [c for c in chains if not c.startswith(SERDES_DEC_CORE_PREFIX)]
    if pipe:
        chains = list(dict.fromkeys(chains + pipe))
    chains = " ".join(chains)
    shutil.copyfile(Path(__file__).with_name("txl_mid.tcl"), Path(kd) / "txl_mid.tcl")
    if rck4_face:
        shutil.copyfile(Path(__file__).with_name("rck_transport_mid.tcl"), Path(kd) / "rck_transport_mid.tcl")
    post_gpl = "rck_transport_mid.tcl" if rck4_face else "txl_mid.tcl"
    if rm_local:
        shutil.copyfile(Path(__file__).with_name("serdes_rm_local.tcl"), Path(kd) / "serdes_rm_local.tcl")
        (Path(kd) / "serdes_post_gpl.tcl").write_text(
            f"source /work/{post_gpl}\nsource /work/serdes_rm_local.tcl\n")
        post_gpl = "serdes_post_gpl.tcl"
    if am_clock:
        shutil.copyfile(Path(__file__).with_name("rck_am_cohort.tcl"), Path(kd) / "rck_am_cohort.tcl")
    if chn_pad:
        shutil.copyfile(Path(__file__).with_name("chn_ck_pad.tcl"), Path(kd) / "chn_ck_pad.tcl")
    serdes_h = rck4 and serdes_phy_region(kd) and env.get("OT_SERDES_H_FORM") != "0"
    if serdes_h:
        post_gpl = serdes_h_post_gpl(kd, names, post_gpl)
    if forest:
        cfg.remove(forest_hook)
        (Path(kd) / "serdes_forest_post_gpl.tcl").write_text(f"source /work/forest_recluster.tcl\nsource /work/{post_gpl}\n")
        post_gpl = "serdes_forest_post_gpl.tcl"
    return ["# DIE-S81-85 serdes TXL4: per-hop spacing of the relay rows (txl_mid.tcl)", "export OT_TXL_MID = 1",
            *([f"export OT_TXL_MID_CHAINS = {chains}"] if chains else []),
            *(["# SERDES-TXPIPE: macro-face rows at their PMA pins", "export OT_TXL_MID_FACE = 1"] if pipe else []),
            *(["# S81 RCK4: source-qualified RX+4 coherent transport; no netlist/clock change",
               "export OT_TXL_MID_RXNEG_PAIR = 1", "export OT_S81_RCK4_FACE = 1",
               "export OT_LEAF_AFF_DEPTH = 12"] if rck4_face else
              ["# S81 RCK4 DEC_CORE shell: decoder transport placed in its hard core; shell keeps the rck leaf affinity",
               "export OT_LEAF_AFF_DEPTH = 12"] if rck4 else []),
            *(["export OT_S81_RCK_AM_COHORT = 1"] if am_clock else []),
            # S81-SERDES 12-01: u_dec.u_chn clock pin delayed to its falling-edge lockups (chn_ck_pad.tcl, last in cts_post.tcl)
            *(["export OT_S81_CHN_CK_PAD = 1"] if chn_pad else []),
            # S81 serdes family default (FABLE-FIX-S81-SERDES2 11-17): rck depth balance on every RCK4 kit, 16 rounds (8 rounds stop
            # at span 214 ps, 16 reach 70-75 ps on serdes__t13); gen env OT_S81_RCK_BALANCE=0 opts out, =1 forces it on other kits
            *(["export OT_S81_RCK_BALANCE = 1", "export OT_STB_ROUNDS = 16"]
              if env.get("OT_S81_RCK_BALANCE") == "1" or (rck4 and env.get("OT_S81_RCK_BALANCE") != "0") else []),
            *(serdes_pre_drt_lines(cfg, kd) if serdes_h and env.get("OT_PG_ROW_GUIDES") != "0" else
              pg_row_guides_lines(cfg) if env.get("OT_PG_ROW_GUIDES") != "0" else []),
            *(serdes_h_lines(cfg, kd, names, env, post_gpl) if serdes_h else []),
            *(["export OT_SERDES_RM_LOCAL = 1",
               "export OT_SERDES_RM_LOCAL_EMPTY8 = " + ("1" if "OT_S81_SERDES_RM_LOCAL_EMPTY8" in names else "0")] if rm_local else []),
            "export POST_GLOBAL_PLACE_TCL = /work/" + post_gpl]


# HOOK-SIBLINGS-1124 (COORD: KV kv3_hub_Wo_1124080816 died at CTS, clock_taps.tcl could not source /work/tap_landing_seam.tcl: the hook copy list
# never named the KV-HUB-HOLD 11-23 file, so every kit with clock.tap_landing_seam true lost it).  A staged hook that sources a sibling
# ([file dirname [info script]] NAME.tcl) gets that sibling copied too, recursively; kit_preflight hook_sources refuses a kit that still lacks one.
_HOOK_SIBLING_RE = re.compile(r"source\s+\[file join \[file dirname (?:\[file normalize )?\[info script\]\]?\]\s+([\w.\-]+\.tcl)\]")


def hook_closure(names):
    """names + every tools/die_plan file their tcl sources as a sibling (recursive), in order, each once"""
    here = Path(__file__).resolve().parent
    out, todo = list(dict.fromkeys(names)), list(dict.fromkeys(names))
    while todo:
        f = here / todo.pop(0)
        if f.suffix != ".tcl" or not f.is_file():
            continue
        for n in _HOOK_SIBLING_RE.findall(f.read_text(errors="replace")):
            if n not in out and (here / n).is_file():
                out.append(n)
                todo.append(n)
    return tuple(out)


def raw_tap_hold_pinned(RT, P, tn):
    """FAIL-CLASS 52b3512588 (KV-A5t6 kv3_pv_v12e gen a3..a7, 11-25): BIND-PIN runs the kit on the newest rt with reset_tree.py pinned
    at the bind's content; a bind older than RAW-TAP-HOLD (899f9018ad2) has no reset_tree.raw_tap_hold, and every gen died on
    AttributeError.  The key is opt-in: a plan without reset.raw_tap_hold gets 0 (kit byte-identical, the old reset_tree's own
    behaviour); a plan that opts in on such a pin is refused with the cause (rebind on an rt with RAW-TAP-HOLD)."""
    fn = getattr(RT, "raw_tap_hold", None)
    if fn is not None:
        return fn(P, tn)
    if (getattr(P, "reset", None) or {}).get("raw_tap_hold"):
        raise RuntimeError(f"{tn}: plan sets reset.raw_tap_hold but the pinned reset_tree.py ({getattr(RT, '__file__', '?')}) predates "
                           "RAW-TAP-HOLD 899f9018ad2: rebind on an rt that has it")
    return 0


def colls_rx_istations_guard(tn, t, ist):
    """Coll_s RX-stable seats replace the plan-site istations.tcl: accept a candidate istations.tcl that is byte-equal to the stock plan-site writer
    (kit_istations.relay_sites_only_tcl, which kit_rtl always writes) and return [] ; refuse any real native station sidecar."""
    if not ist:
        return ist
    import kit_istations as _KI_RX
    if Path(ist[0]).read_text() != _KI_RX.relay_sites_only_tcl(tn, t):
        raise ValueError("Coll_s RX stable seats require direct plan relay_sites")
    return []


# Legacy FF port starts impose a parent hold check even without sender_min.
# Bind only the reviewed C147 reset34 plan and leave the timing constraints unchanged.
_HEAD_PORT_HOLD_PLAN = "ab3a9953a5a065ca60da430dbb9acfc27e4859422e8c5af2149fdb324a5021eb"


def head_port_hold_budget(P, tn):
    expected = os.environ.get("OT_HEAD_PORT_HOLD_PLAN_SHA256")
    if expected is None:
        return None
    from io_hold_qualification import plan_digest
    if P.name != "s81_head" or tn not in ("hd_turn_a", "hd_turn_b") or io_hold_mode(P, tn) != "legacy":
        raise ValueError("OT_HEAD_PORT_HOLD_PLAN_SHA256 requires a legacy HEAD turn kit")
    # Use the unprojected parent as io_hold_parent.check does. Verify both
    # the file and the complete in-memory plan before creating kit files.
    raw = getattr(P, "io_hold_parent_raw", P.raw)
    actual = plan_digest(raw)
    if (actual != _HEAD_PORT_HOLD_PLAN or expected != actual or not P.path
            or plan_digest(json.loads(Path(P.path).read_text())) != actual
            or P.raw != raw or P.types[tn] != raw["partition_types"][tn]):
        raise ValueError("OT_HEAD_PORT_HOLD_PLAN_SHA256 requires the matching complete HEAD plan")
    reference = S.Plan(raw, P.path)
    if P.parts != reference.parts or P.ports != reference.ports or P.types != reference.types:
        raise ValueError("OT_HEAD_PORT_HOLD_PLAN_SHA256 requires unmodified resolved parent coverage")
    return dict(mode="legacy", kind="ff_hold_port_start_only", plan_sha256=actual, requires_parent=True)


def write_type_kit(P, tn, out, rtl_files, util=0.5, proof=False, root=None, hold_ff_margin=None, margins=None,
                   skip_ir=False, max_wire_um=None, rc_cal=True, master_slice=None, trial=False,
                   bump_ports=None, gpl_plain=False, land_slots=None, plain_rings=False, kit_defines=None, kit_rtl_filelist=None,
                   cland_pinslot=(), spare_out=(), private_clock_mesh=None, region_guide=None, dpl_diamond=False,
                   dead_inputs=None, native_cell_cap=None):
    """land_slots (opt-in, DIE-HEAD-21): face_guard declaration {"schema", "buses": {bus: {D, form}}} written as
    kit land_slots.json beside pins.json (clock_landings.Landings.land_slots); None: no file (byte-identical kits)."""
    head_hold = head_port_hold_budget(P, tn)
    t = P.types[tn]
    if "die_spots_sha256" in t:
        import die_bays
        check_die_spots(t, die_bays.spot_list(P.name, tn))
    # S81-COL-HOLD-MARGIN 11-17 (COORD, FABLE-PD-S81-0720 B2): per-item knob.  OT_HOLD_FF_MARGIN_PS (kit_wave item_env) replaces the
    # GRT-stage FF hold margin of THIS kit only; unset or empty = the caller's value (today's behaviour).
    _hm = os.environ.get("OT_HOLD_FF_MARGIN_PS", "").strip()
    if _hm:
        hold_ff_margin = float(_hm)
    # S81-COL-GRT-PORT 11-17 (COORD): OT_GRT_PORT_HOLD_MARGIN_PS (kit_wave item_env) includes the input-port starts in the GRT hold repair
    # (OT_GRT_PORT_HOLD_INCLUDE = 1, tools/grt_nonport_hold.tcl) and floors the GRT hold margin at that value; unset = today's behaviour.
    # FABLE-CLOSURE-STRATEGY-1530 lever 3 (11-18): port hold belongs to the parent.  The input-port inclusion (and its margin floor) now needs the explicit opt-in OT_GRT_PORT_HOLD_PORTS=1;
    # OT_GRT_PORT_HOLD_MARGIN_PS alone (237 S81 col item_env entries) no longer pulls ports into the GRT hold repair (1,170 port ends: 440 buffers, 1,917 s, +15.6 ps, then the cap).
    _pm = os.environ.get("OT_GRT_PORT_HOLD_MARGIN_PS", "").strip() if os.environ.get("OT_GRT_PORT_HOLD_PORTS") == "1" else ""
    if _pm:
        hold_ff_margin = max(float(_pm), hold_ff_margin if hold_ff_margin is not None else 0.0)
    # HOLD-MARGIN-FAMILY 11-17 (COORD, FABLE-CLOSURE-STRATEGY lever 1): reg-to-reg hold repair target per die family (QC / KV / HEAD 40 ps;
    # die.hold_ff_margin_ps / type hold_ff_margin_ps override); an explicit per-item OT_HOLD_FF_MARGIN_PS above wins; OT_HOLD_FAMILY_MARGIN=0 = off
    import hold_margin_family as _HMF
    _fam = _HMF.family_margin(P.name, getattr(P, "die", None), t)       # floor: an item_env OT_HOLD_FF_MARGIN_PS may raise the margin, never lower it below it
    if hold_ff_margin is not None and _fam is not None:       # max(--hold-ff-margin (even 0), item_env OT_HOLD_FF_MARGIN_PS, family floor, die.hold_ff_margin_ps)
        hold_ff_margin = _HMF.grt_margin(hold_ff_margin, P.name, getattr(P, "die", None), t)
    margins = rflow_margins(margins, P.name)    # R-FLOW defaults per kit class (explicit arguments win)
    max_wire_um = rflow_max_wire_um(max_wire_um, P.name)
    macro_moves = macro_move_table(t, tn)
    if gpl_plain and not t.get("ft_slots"):
        raise ValueError(f"type {tn}: --gpl-plain is for pure-FT corridor kits; the type has no ft_slots")
    plain_optin = False
    if not gpl_plain and gpl_plain_optin_on():     # OT_GPL_PLAIN_OPTIN: explicit opt-in, any type (with or without ft_slots)
        gpl_plain = plain_optin = True
    import core_clock_groups as CG
    grouped = CG.network_manifest(P, tn)  # reject incomplete endpoint/network data before writing a kit
    ib = insertion_binding(P, tn)
    w, h = t["outline_um"]
    macros = type_macros(P, tn, root)
    macros, pinband = pinband_macros(P, tn, macros, root, check_only=bool(bump_ports))
    # FIX-KV-PV-MESOFIFO 11-23 (plan partition_types[t].pad_ram, kit_dly_ram.py; absent = nothing): landing-pad trunks held in
    # SRAM rings (ot_dp_dly_ram, cycle-exact).  Planned on the bound source here so its RAM macros join the plan macros (staged,
    # placed, track-snapped and PG'd like any content macro); applied to the staged copy below, before kit_dly_lockup.
    import kit_dly_ram as _KDR
    dram_plan = (_KDR.plan_kit(rtl_files, t, type_pins(P, tn), clock_sites=tap_pins(P, tn))
                 if _KDR.cfg_of(t) or _KDR.has_strap_ring(t) else {})
    for _src, _chunks, _st, _cand in dram_plan.values():
        macros = list(macros) + _KDR.macros_of(_chunks)
    # A physical abstract alone leaves macro paths untimed and prevents load-driven
    # buffering (S81 frame review, 2026-10-24). Reject before writing a partial kit.
    missing_libs = [f"{inst} ({mod})" for inst, mod, lef, lib, x, y, o in macros if not lib]
    if missing_libs:
        raise ValueError(f"type {tn}: macros have LEF but no timing liberty: " + ", ".join(missing_libs))
    ss_libs = [f"{inst} ({lib})" for inst, mod, lef, lib, x, y, o in macros
               if re.search(r"_ss\.lib(?:\.gz)?$", str(lib), re.I)]
    if ss_libs:
        raise ValueError(f"type {tn}: implementation requires TT macro liberty, not SS: " + ", ".join(ss_libs))
    kd = Path(out) / tn
    (kd / "rtl").mkdir(parents=True, exist_ok=True)
    if pinband is not None:
        import pinband_site as _PBS
        _PBS.write_report(kd, pinband)
    write_lec_options(kd, t)
    import reset_tree as RT
    native_reset = RT.bound_native_contract(P, tn)
    if native_reset:
        (kd / "bound_native_reset.json").write_text(json.dumps(native_reset, indent=2) + "\n")
        if native_reset.get("source_authority"):
            import bound_reset_contract as BRC
            BRC.stage(kd / "rtl", native_reset["source_authority"], native_reset)
    mlef, mlib, mplace = [], [], ["# GENERATED by tools/die_plan/gen.py phys: content macros at their plan sites."]
    native_sram_paths = bool(macros) and native_sram_paths_on(tn)
    if macros:
        (kd / "macros").mkdir(exist_ok=True)
        base = Path(root) if root else Path(__file__).resolve().parent.parent.parent
        placed = []                                  # KW-FIX-44 11-10: placements, snapped to the track grid below
        core_views = []                              # (master, resolved source path) of every macro view file
        for inst, mod, lef, lib, x, y, o in macros:
            lef_file = None
            for src, lst in ((lef, mlef), (lib, mlib)):
                if src:
                    # an absolute view path (pair.py --core-views) stays as is; a path the source checkout does not
                    # carry (sparse / pruned) resolves from its git store (cores.resolve, DIE-KV-60/adp 11-01)
                    f = _CR.resolve(src, base)
                    if not f.is_file():
                        raise FileNotFoundError(f"type {tn}: macro {inst} view {f} missing")
                    if lst is mlef:
                        lef_file = f
                    core_views.append((mod, f))
                    if f"/work/macros/{f.name}" not in lst:
                        shutil.copyfile(f, kd / "macros" / f.name)
                        lst.append(f"/work/macros/{f.name}")
                        # MERGED-GDS-DRC 11-25: a view published with its real core GDS (<core>.gds beside the LEF) brings
                        # it along, so the kit's merged-GDS DRC can check the routed parent against the real core metal
                        if lst is mlef and f.with_suffix(".gds").is_file():
                            shutil.copyfile(f.with_suffix(".gds"), kd / "macros" / f.with_suffix(".gds").name)
                        elif lst is mlef and f.with_suffix(".gds.gz").is_file():      # large core GDS is published compressed
                            with gzip.open(f.with_suffix(".gds.gz"), "rb") as zi, open(kd / "macros" / f.with_suffix(".gds").name, "wb") as zo:
                                shutil.copyfileobj(zi, zo)
                        if lst is mlef and f.with_suffix(".gds.json").is_file():      # names the memories nested in the core GDS
                            shutil.copyfile(f.with_suffix(".gds.json"), kd / "macros" / f.with_suffix(".gds.json").name)
                    if lst is mlib:
                        # Keep per-corner timing views beside the declared TT view.
                        # signoff.py selects TT/FF by filename; ORFS still uses only
                        # the declared typical library during implementation.
                        match = re.match(r"^(.*)_(tt|typ|ff|ss)(\.lib(?:\.gz)?)$", f.name)
                        if match:
                            for corner in ("tt", "typ", "ff"):
                                sibling = f.with_name(f"{match[1]}_{corner}{match[3]}")
                                if sibling.is_file() and sibling != f:
                                    shutil.copyfile(sibling, kd / "macros" / sibling.name)
            # ODB keeps an escaped Verilog name's array brackets as \[ \] (a plan inst like g_writer[0].u_mem is not found
            # otherwise: native59 MPL-0020, PATH-QC-A0N59 10-25); escape the bare ones
            inst_db = re.sub(r"(?<!\\)([\[\]])", r"\\\1", inst)
            if inst in macro_moves:
                x, y, o = macro_moves[inst]["x"], macro_moves[inst]["y"], macro_moves[inst]["orient"]
            placed.append({"inst": inst, "inst_db": inst_db, "master": mod, "lef": lef_file, "x": x, "y": y, "o": o})
        try:
            name_core_databases(kd, core_views, base)
        except Exception as e:                       # a flag, never a gate
            print("OT_CORE_DB_UNNAMED kit %s: source databases not looked up (%s: %s)" % (kd.name, type(e).__name__, e))
        # KW-FIX-44 11-10 (COORD, DIE-S81-85 bksel vC2 P at y 201.96: half an M4 pitch off, 1000 DRT-0418 + DRT-0073):
        # a macro whose signal pins miss the kit's routing tracks moves to the nearest on-track origin (row / site grid
        # kept, 2.16 preferred, inside the outline, no overlap); on-grid macros and kits are unchanged
        # (macro_grid_snap.py; OT_MACRO_GRID_SNAP=0 off; receipt macro_grid_snap.json)
        import macro_grid_snap as _MGS
        placed, snap_rows = _MGS.snap_all(placed, (w, h), _MGS.tracks_for(make_tracks_tcl(P)))
        if (_KDR.cfg_of(t) or {}).get("v4n_channel"):
            if macro_moves or tn != "kv3_pv_v4n":
                raise ValueError("v4n_channel requires V4n with no other macro moves")
            _KDR.check_v4n_snaps(placed, _MGS.tracks_for(make_tracks_tcl(P)))
        _MGS.write_receipt(kd, snap_rows)
        for r in snap_rows:
            print(f"OT_MACRO_GRID_SNAP type {tn}: {r['inst']} ({r['master']} {r['orient']}) {r['off_track_pins']} pin(s) "
                  f"off track at {r['plan_um']} -> " + (str(r['snapped_um']) if 'snapped_um' in r else
                                                        "UNRESOLVED: " + r['unresolved']))
        # LEAF-DRT73-1 11-13: a plan orient with no on-track origin at all (S81 hcpost lane MY/R180) stops here, with the
        # receipt written, instead of after place + CTS at GRT pin access (DRT-0073)
        _MGS.refuse_unrealizable(tn, snap_rows)
        _check_resite_placement(P, tn, placed, kd)
        for q in placed:
            mplace.append(f"place_macro -macro_name {{{q['inst_db']}}} -location {{{q['x']:.4f} {q['y']:.4f}}} "
                          f"-orientation {q['o']} -exact")
        mplace += macro_halo_lines(t, placed)
        if native_sram_paths:
            import native_sram_paths as NSP
            expected = [{"inst": q["inst"], "master": q["master"]} for q in placed]
            (kd / NSP.EXPECTED).write_text(json.dumps(expected, indent=1) + "\n")
            shutil.copyfile(Path(NSP.__file__), kd / "native_sram_paths.py")
        # KW6-CODE 11-04: advisory LEF/lib compare; a view with no LEF of its own gets its staged copy pruned to the lib's
        # ports.  Clean masters stay byte-identical.  bump kits keep the plain copy (bump pins are on the macro LEF).
        import view_lef as _VL
        _VL.stage_kit_macros(kd, macros, lambda q: _CR.resolve(q, base), prune=not bump_ports)
        import hard_clock_source as HCS
        HCS.validate_macro_views(P, tn, kd / "macros")
        import lef_override as _LO
        _LO.write_receipt(kd, macros)     # COORD 11-09 DRT-0073 class: corrected child LEFs this kit took, with both hashes
        import porous_views as _PV
        _PV.write_receipt(kd, macros)     # POROUS-ALL-1: porous_views.json only when OT_POROUS_VIEWS is set
        # DIE-QC-97 11-09: a hard core with clock_entry_access gets its access abstract by construction (cbx_q10 NL
        # DRT-0073: the signed blanket-OBS LEF was staged, the M5 ck had no access point)
        stage_clock_entry_lefs(P, tn, kd, macros, lambda q: _CR.resolve(q, base))
        # BFT-GENERIC 12-05 (opt-in plan type keys, default off = kit bytes unchanged; tools/die_plan/core_cut_keepout.py, core_m6_clear.py):
        # core_cut_keepout: true | "pin" | "reach" adds the real V4/V5/V6 cuts of every hard core GDS as cut OBS of its staged abstract
        # (BFTILE: 13 -> 0 cut-spacing markers); core_m6_clear: true derives the PG step pg_core_m6_clear.tcl (stripes end >= 48 nm from core M6)
        _cck = P.types[tn].get("core_cut_keepout")
        if _cck:
            import core_cut_keepout as _CCK
            _CCK.stage_kit(kd, select="pin" if _cck is True else _cck)
        if P.types[tn].get("core_m6_clear"):
            import core_m6_clear as _CM6
            _CM6.stage_kit(kd)
        _cpr = P.types[tn].get("clock_pin_reconcile")      # {master: signed-child pin shapes json}: drop LEF ports the signed child lacks
        import clock_pin_access as _CPA
        if _cpr:
            _CPA.stage_kit(kd, {m: _CR.resolve(f, base) for m, f in _cpr.items()})
        # S81-NOMOVER 12-16 (pv291547b4 SHORT.M5 on net1454; three col_h9_r2 routes started on the same view): clock_pin_reconcile
        # above emits that OBS only for a port it removes or cuts back, and only where the plan carries the key.  The staged cfg7 view
        # usually has no false port left by now -- view_lef.repair_cfg7_clock_port (called above, in stage_kit_macros) deletes it, and
        # published copies such as 6e0fd4d7 / c480e4ed never had one -- so Rule A is a no-op and the child's own net1454 M5 stays
        # unobstructed.  This step is unconditional and idempotent: receipt clock_pin_access.json, key net1454_obs.
        _cfg7_src = {mod: _CR.resolve(lf, base) for _i, mod, lf, _lb, *_r in macros
                     if lf and mod == _CPA.NET1454["master"]}
        for _row in _CPA.stage_kit_cfg7_obs(kd, {m: kd / "macros" / f.name for m, f in _cfg7_src.items()}, _cfg7_src):
            print("OT_CFG7_NET1454_OBS type %s: %s" % (tn, json.dumps(_row)))
        import core_view_db as _CVD        # CORE-CUTS 12-25: the views without cut blockages let a parent via land beside a core cut; last step on macros/*.lef
        _CVD.stage_kit(kd, sources={Path(_CR.resolve(lf, base)).name: _CR.resolve(lf, base) for _i, _m, lf, *_r in macros if lf})
    srcs = []
    for f in rtl_files:
        dst = kd / "rtl" / Path(f).name
        if Path(f).resolve() != dst.resolve():
            shutil.copyfile(f, dst)
        srcs.append(f"/work/rtl/{Path(f).name}")
    stage_includes(rtl_files, kd / "rtl")
    serdes_boot_stage_param(kd / "rtl", P.types[tn].get("verilog_defines") or [])
    qn_alternate_stations(kd / "rtl", P.types[tn].get("verilog_defines") or [])
    # REG-LEAF-SPLIT 11-19 (FABLE-FIX-KV-HG K, KV-D23-COMPOSE D25e2): plan reg_leaf_split = kept copies of a pure 1-stage
    # registered leaf, one per consumer pin group, sited FIRM below (istations.tcl); absent = nothing changes
    import reg_leaf_split as _RLS
    rls_rec, rls_cells = _RLS.apply(kd / "rtl", tn, t)
    # XTAP-C 11-20 (FABLE-FIX-KV-PV, budgets.r_dly_lockup): pad delay lines split into segments + hop lockup latches, on the
    # staged bound RTL; the bound statement of a tail copy stays as a record line (tail_copies.tsv below).  Absent = nothing.
    if dram_plan:
        dram_rec = _KDR.apply_kit(kd / "rtl", dram_plan)
        cells, bbs = _KDR.extra_sources(t)
        _base = Path(root) if root else Path(__file__).resolve().parent.parent.parent
        for f in cells + [_CR.resolve(q, _base) for q in bbs]:
            if not Path(f).is_file():
                raise FileNotFoundError(f"type {tn}: pad_ram source {f} missing")
            shutil.copyfile(f, kd / "rtl" / Path(f).name)
            append_new_src(srcs, f"/work/rtl/{Path(f).name}")
        (kd / "dly_ram.json").write_text(json.dumps(dict(cfg=_KDR.cfg_of(t), files=dram_rec), indent=1) + "\n")
        print(f"gen phys: type {tn}: OT_DLY_RAM " + json.dumps({k: {x: v[x] for x in ("chunks", "ram_flops", "lead_flops",
                                                                                  "resid_flops")} for k, v in dram_rec.items()}))
    dlk_cfg = dly_lockup_cfg(P.budgets, tn)
    if dlk_cfg:
        import kit_dly_lockup as _DLK
        dlk_rec = _DLK.apply_kit(kd / "rtl", core_types={mod for _i, mod, *_r in macros}, module=t.get("module"), **dlk_cfg)
        (kd / "dly_lockup.json").write_text(json.dumps(dict(cfg=dlk_cfg, files=dlk_rec), indent=1) + "\n")
        print(f"gen phys: type {tn}: OT_DLY_LOCKUP {json.dumps(dlk_rec)}")
    # LOCKUP-STATION-1130 (station_rule.py, plan clock.zl_lockup): launch-side lockup latches u_fl_* on the type's measured
    # cross-tap zero-logic captures (kit_zl_lockup.apply_kit, unguarded); clock_taps.tcl hangs each on its launch tap,
    # lec.py latch_to_wire.  0 cycles.  Absent = nothing.
    zlk_spec = zl_lockup_spec(getattr(P, "raw", None), tn)
    if zlk_spec:
        import kit_zl_lockup as _ZLK
        zlk_rec = _ZLK.apply_kit(kd / "rtl", dict(zlk_spec, guard=None))
        (kd / "zl_lockup.json").write_text(json.dumps(dict(spec=zlk_spec, files=zlk_rec), indent=1) + "\n")
        print(f"gen phys: type {tn}: OT_ZL_LOCKUP " + json.dumps({f: {k: r[k] for k in ("latches", "bits")} for f, r in zlk_rec.items()
                                                                if isinstance(r, dict) and "latches" in r}))
        zl_netlist_files(kd, zlk_spec)
        if zlk_spec.get("ports"):      # FABLE-CLOSURE-1515 (4): sender-side seam latches on the abutted output buses
            zlp_rec = _ZLK.apply_ports_kit(kd / "rtl", t["module"], zlk_spec["ports"], zlk_spec.get("clk", "clk"))
            (kd / "zl_ports.json").write_text(json.dumps(zlp_rec, indent=1) + "\n")
            print(f"gen phys: type {tn}: OT_ZL_PORTS {json.dumps(zlp_rec)}")
    # C-XTAP-HOLD 11-26 (plan clock.xtap_seam_element, kit_xtap_seam.py; absent = nothing): the planned hard-seam hold element
    # (hb4 chain u_xshd_* / lockup latch u_xslk_*) on hard-core input pins of the staged wrapper RTL.  0 cycles.
    import kit_xtap_seam as _XS
    xs_spec = _XS.spec_of(getattr(P, "raw", None), tn)
    if xs_spec:
        xs_rec = _XS.apply_kit(kd / "rtl", xs_spec)
        (kd / "xtap_seam.json").write_text(json.dumps(dict(spec=xs_spec, files=xs_rec), indent=1) + "\n")
        print(f"gen phys: type {tn}: OT_XTAP_SEAM " + json.dumps({f: {k: r[k] for k in ("elements", "bits", "hb4_cells", "forms")}
                                                                  for f, r in xs_rec.items() if isinstance(r, dict)}))
    # KV-PV-CAP 11-23 (plan partition_types[t].dly_alt_pol, kit_dly_ap.py; absent = nothing): ot_dp_dly lines (D >= 2) of the
    # staged bound RTL stored at alternating polarity, so the QN-only ASAP7 flops need no inverter between stages (cycle-exact,
    # same instance/register names; LEC kit RTL vs netlist).  After every pass that parses or splits the delay lines.
    import kit_dly_ap as _KDA
    if _KDA.cfg_of(t):
        dap_rec = _KDA.apply_kit(kd / "rtl", _KDA.cfg_of(t))
        (kd / "dly_ap.json").write_text(json.dumps(dict(cfg=_KDA.cfg_of(t), files=dap_rec), indent=1) + "\n")
        print(f"gen phys: type {tn}: OT_DLY_AP " + json.dumps(dap_rec))
    if rls_cells is not None:
        append_new_src(srcs, f"/work/rtl/{rls_cells.name}")
    # DIE-HEAD-53 11-01 (HEAD class LEP-BB): a hard macro instantiated with a parameter override (hd_lep0N
    # g_pp[k].u_pair = ot_s81hd_lep_pair #(.CHB(..))) has only a Liberty cell, which declares no parameters, so
    # yosys elaboration (GEN_LINT rtl_check, synth) stops with "does not have a parameter named ..".  Stage a
    # header-only blackbox <module>_bb.v (the native_bb form, read -lib -overwrite like the SRAM _bb views).
    bb_new = macro_param_blackboxes(macros, rtl_files, kd / "rtl", root, t.get("hard_cores", []),
                                    Path(P.path).parent if getattr(P, "path", None) else None)
    for f in bb_new:
        append_new_src(srcs, f"/work/rtl/{f.name}")
    kit_defines = bb_header_defines(kit_defines, kit_rtl_filelist, bb_new)
    unread_lep_defines(tn, type_verilog_defines(t, kit_defines), kd / "rtl")
    rom_bits = max(declared_rom_bits(kd / "rtl"), declared_flop_mem_bits(kd / "rtl"))   # + DIE-KV-60/hubeo flop FIFOs
    landing_ff = defines_landing_ring(kd / "rtl")
    fsm_wires = fsm_none_wires(kd / "rtl", os.environ.get("OT_FSM_NONE_WIRES"))
    keep_wires = replica_keep_wires(kd / "rtl", os.environ.get("OT_KEEP_WIRES"),
                                    stations=[Path(f).parent / n for f in rtl_files[:1]
                                              for n in (str(t.get("module", "")) + ".istations.tcl", "istations.tcl")],
                                    relay=relay_keep_modules(P, t, os.environ.get("OT_RELAY_KEEP")))
    keep_modules = keep_duplicate_modules(P, t, kd / "rtl", os.environ.get("OT_KEEP_MODULES"))
    pins = type_pins(P, tn)
    if landing_ff and _cland_pinslot(P.budgets, tn, cland_pinslot):
        from landing_place import vertical_bands_with_x_fill
        mismatches = vertical_bands_with_x_fill(t, pins)
        if mismatches:
            description = ", ".join(f"{bus} ({face}, {bits} bits)" for bus, face, bits in mismatches)
            print(
                f"OT_CLAND_AXIS WARNING {tn}: fill_axis='x' bypasses vertical pin-slot placement for {description}",
                file=sys.stderr,
            )
    # BUMP-AT-PLACED 12-15 (KV-HUBC kv3_hub_C, DRT-0421 / DRT-0255 ~13 h into the flow): a bump pin sits on its macro pin
    # where place_macro puts the macro, i.e. after OT_MACRO_MOVES and macro_grid_snap (which moves a macro up to
    # SNAP_MAX_UM so its pins land on tracks), never at the plan origin.  kit_gen_lint bump_pin_at_macro re-checks the kit.
    at_placed = {q["inst"]: (q["x"], q["y"], q["o"]) for q in (placed if macros else [])}
    bump_macros = [(*m[:4], *at_placed.get(m[0], m[4:7])) for m in macros]
    bump_sites = bump_pin_sites(P, tn, bump_ports, bump_macros, Path(root) if root else Path(__file__).resolve().parent.parent.parent) \
        if bump_ports else []
    io_text = io_tcl(P, tn, pins)
    for port, i, ln, cx, cy, pw, ph in bump_sites:
        io_text += (f"place_pin -pin_name {{{port}[{i}]}} -layer {ln} -location {{{cx:.4f} {cy:.4f}}} "
                    f"-pin_size {{{pw:.4f} {ph:.4f}}}   ;# interior: hard-IP line side (bump) on the macro pin\n")
    (kd / "io.tcl").write_text(io_text)
    # HBM-GEOM-2 11-12 PIN_FACE_BLOCKED (COORD hbm-phy-face-blocked): face pins / interior taps against a placed hard
    # macro leave no std-cell rows for their boundary flops (DPL non-convergence); pin_face_guard.py reports them
    import pin_face_guard as _PFG
    _PFG.safe_apply(tn, kd, tuple(t["outline_um"]), pins, tap_pins(P, tn), placed if macros else [])
    top = P.type_top_layer(tn)
    import m8_grant as MG
    m8g = MG.kit_grant(P, tn)        # LAYER-BUDGET-1: leftover-M8 grant (None = off, kit unchanged)
    if m8g is not None and int(top[1:]) < 8:
        top = "M8"
    # WAVE-RECIPE-1 11-14 (OWNER ruling ~20:00 via COORD: types may use the REMAINING M8/M9; each kit imports the die's
    # M8/M9 infra shapes as obstructions): leftover-M9 grant (layer_budget.type_m9_grant or OT_GEN_M9_GRANT=1).  An M9 kit
    # always carries the M8 grant as well (its M9 wires reach M9 through M8); None = off, kit unchanged.
    m9g = MG.kit_grant(P, tn, "M9")
    if m9g is not None:
        if m8g is None:
            m8g = MG.kit_grant(P, tn, "M8", force=True)
        top = "M9"
    pdn = PDN
    if int(top[1:]) > int(P.layer_budget["partition_signal_max"][1:]):
        # face_layers raised this type to M8: keep its own M8 wiring off the die M8 PG bands (schema.PART_PG_BANDS),
        # so the die grid's M8 stripes run over the partition without shorts
        obs = ["", "set blk [ord::get_db_block]", "set dbu [$blk getDbUnitsPerMicron]"]
        smax = int(P.layer_budget["partition_signal_max"][1:])
        for li in range(smax + 1, int(top[1:]) + 1):
            ln = f"M{li}"
            if ln == MG.LAYER and m8g is not None:
                obs.append(MG.obstruction_tcl(m8g))   # die PG + die tracks from the plan grid, not the default band
                continue
            if ln == "M9" and m9g is not None:
                obs.append(MG.obstruction_tcl(m9g))   # WAVE-RECIPE-1: die M9 PG straps (+ reserve / die route) per track
                continue
            pitch, cen, half = S.PART_PG_BANDS[ln]
            horiz = P.layers[ln]["dir"] == "H"       # H layer: stripes along x -> y bands; V layer -> x bands
            ext, oth = (h, w) if horiz else (w, h)
            obs += [f"# face_layers {top}: obstruct the die {ln} PG bands in the partition (die stripes cross it)",
                    f"set lay [[ord::get_db_tech] findLayer {ln}]"]
            k = math.floor((0 - cen) / pitch)
            while cen + k * pitch - half < ext:
                a0, a1 = max(0.0, cen + k * pitch - half), min(ext, cen + k * pitch + half)
                if a1 > a0:
                    r = (0, a0, oth, a1) if horiz else (a0, 0, a1, oth)
                    obs.append("odb::dbObstruction_create $blk $lay " +
                               " ".join(f"[expr {{round({v:.4f}*$dbu)}}]" for v in r))
                k += 1
        pdn = PDN + "\n".join(obs) + "\n"
    import partition_ft_reserve
    ft_reservation = partition_ft_reserve.reservation(P, tn)
    if ft_reservation is not None:
        (kd / "partition_ft_reservation.json").write_text(json.dumps(ft_reservation, indent=1) + "\n")
        pdn += partition_ft_reserve.tcl(ft_reservation, partition_ft_reserve.macro_boxes(P.types[tn]))
        pdn += partition_ft_reserve.row_bridge_tcl(ft_reservation, w)
    phy_doms = phy_pg_domains(P, tn)
    if phy_doms:
        # PATH-KV-SYSC 10-25 PHY PG hook: separate VDDPHY region(s) of die.pg.domains inside this type
        pdn = phy_pg_pdn(P, tn, phy_doms, macros, root=root,
                         core_grids=core_pg_on(P, tn)) + pdn[len(PDN):]
        (kd / "phy_pg.json").write_text(json.dumps([dict(name=d[0], power=d[1], ground=d[2], rect_type_um=d[3],
                                                          macros=d[4]) for d in phy_doms], indent=1) + "\n")
        # PHY-REGION-ROWS-1 11-17: no core row may overlap a PHY supply region (pdngen gives such a row no CORE followpins)
        (kd / "phy_region_rows.tcl").write_text(phy_region_rows_tcl([d[3] for d in phy_doms]))
    elif core_pg_on(P, tn):
        cg = core_pg_grids(P, tn, macros, root)
        if cg:
            pdn += "\n".join(cg) + "\n"
    if not core_pg_on(P, tn):      # PG-EDGE-HALO-2 receipt: core_pg_grids is not called, so the inert default is reported here
        for ln in _halo_default_census(P, tn, set(), {i: "core_pg_connect is false: no macro grid, the halo is inert"
                                                      for i in core_pg_halo_defaults(P, tn)}):
            print(ln, file=sys.stderr)
    pg_pub = core_pg_published(P, tn, macros, root, exclude={i for d in phy_doms for i in d[4]})
    if pg_die_phase_on(t):
        pdn = pdn_die_phase(pdn, kit_core_area(t))
    # PG-CORECONN-4R: the final tile straps against every placed macro's supply pins, core_pg_connect: false included
    # (PHY-domain macros: their region grid; published M7 views: the die M8 grid).  Report-only; sign-off
    # pg_connectivity judges the routed DB.
    pg_find, partial = core_pg_findings(P, tn, pdn, macros, kit_core_area(t)[:2], root,
                                        exclude={i for d in phy_doms for i in d[4]}, published=pg_pub)
    for f in pg_find:
        print(core_pg_reach_line(f), file=sys.stderr, flush=True)
    if pg_find:
        (kd / "pg_macro_reach.json").write_text(json.dumps(
            dict(schema="opentallas.pg_macro_reach.v1", report_only=True, type=tn, findings=pg_find), indent=1) + "\n")
    else:
        (kd / "pg_macro_reach.json").unlink(missing_ok=True)
    for i, txt in partial[:20]:
        print(f"gen phys: WARN OT_PG_PARTIAL type {tn}: {i}: only some PG pin shapes can be viad ({txt})", flush=True)
    if os.environ.get("OT_S81_SVC_LIVE_SITES") == "1":
        import s81_svc_live_sites
        pdn = s81_svc_live_sites.wrap_pdn(tn, pdn, enabled=True)
    fast = pdn_fast_insts_head(pdn)
    if fast:
        pdn = fast + pdn
        shutil.copyfile(Path(__file__).with_name("pdn_fast_insts.tcl"), kd / "pdn_fast_insts.tcl")
    if native_sram_paths:
        pdn = NSP.wrapper("pdn.tcl", pdn)
    (kd / "pdn.tcl").write_text(pdn)
    if m8g is not None:
        # WAVE-RECIPE-1: an M9 kit's M9 grant rides in the same file (extra_grants), so the kit's existing fixlef step (run_kit
        # .sh, unchanged) rewrites both the M8 and the M9 OBS of the abstract
        (kd / "m8_grant.json").write_text(json.dumps(dict(m8g, extra_grants=[m9g]) if m9g is not None else m8g, indent=1) + "\n")
        shutil.copyfile(Path(__file__).with_name("m8_grant.py"), kd / "m8_grant.py")
    pg_cuts = pg_island_cuts(P, tn, root)
    if pg_cuts:
        (kd / "pg_island_cut.tcl").write_text(pg_island_cut_tcl(pg_cuts))
    post_pdn = ["/work/pg_island_cut.tcl"] if pg_cuts else []
    rs_pg = reserved_pg_cut_windows(P, tn)      # CLKSITE-PGCUT-1119
    if rs_pg:
        (kd / "reserved_pg_cut.tcl").write_text(reserved_pg_cut_tcl(rs_pg))
        post_pdn.append("/work/reserved_pg_cut.tcl")
    face_cuts = pg_face_cuts(P, tn, root)
    if face_cuts:
        (kd / "pg_face_cut.tcl").write_text(pg_face_cut_tcl(face_cuts))
        post_pdn.append("/work/pg_face_cut.tcl")
    entry_pg = clock_entry_pg_cuts(P, tn)
    if entry_pg:
        from clock_entry_pg import render as render_entry_pg
        (kd / "clock_entry_pg_cut.json").write_text(json.dumps(
            dict(schema="opentallas.clock_entry_pg_cuts.v1", cuts=entry_pg), indent=2) + "\n")
        (kd / "clock_entry_pg_cut.tcl").write_text(render_entry_pg(entry_pg))
        post_pdn.append("/work/clock_entry_pg_cut.tcl")
    if pg_pub:      # PG-CORECONN-3: M7-top macro PG straps -> tile pins (after any island cut)
        (kd / "pg_publish.tcl").write_text(core_pg_publish_tcl(pg_pub))
        post_pdn.append("/work/pg_publish.tcl")
    isolated_pg = isolated_pg_stripe_cut_tcl(P, tn)
    if isolated_pg:
        (kd / "pg_isolated_stripe_cut.tcl").write_text(isolated_pg)
        post_pdn.append("/work/pg_isolated_stripe_cut.tcl")
    if (kd / "pg_core_m6_clear.tcl").is_file():     # BFT-GENERIC: opt-in core_m6_clear (written by core_m6_clear.stage_kit)
        post_pdn.append("/work/pg_core_m6_clear.tcl")
    vss_rects = [d[3] for d in phy_doms if d[2] == "VSS"]
    if vss_rects:   # PG-PHY-VSS-BRIDGE (S81-SERDES 12-07): the region's ground is the common VSS; tie its straps to the core grid
        shutil.copyfile(Path(__file__).with_name("pg_phy_vss_bridge.tcl"), kd / "pg_phy_vss_bridge.tcl")
        (kd / "pg_phy_vss_bridge_hook.tcl").write_text(phy_vss_bridge_hook_tcl(vss_rects))
        post_pdn.append("/work/pg_phy_vss_bridge_hook.tcl")
    if pg_short_v56_on():       # PG-SHORT-V56: before the pin and rail checks, so they judge the grid that is built
        shutil.copyfile(Path(__file__).with_name("pg_short_v56.tcl"), kd / "pg_short_v56.tcl")
        post_pdn.append("/work/pg_short_v56.tcl")
    if pg_pin_check_mode():     # PG-PINBAND-1: pin-access check right after PDN (last POST_PDN step), fails the kit early
        shutil.copyfile(Path(__file__).with_name("pg_pin_check.tcl"), kd / "pg_pin_check.tcl")
        shutil.copyfile(Path(__file__).with_name("pg_cell_keepout.tcl"), kd / "pg_cell_keepout.tcl")
        (kd / "pg_pin_check_hook.tcl").write_text(pg_pin_check_hook_tcl())
        post_pdn.append("/work/pg_pin_check_hook.tcl")
    if pg_rail_check_on():      # PG-RAIL-CHECK-1: every row has connected VDD/VSS rails (very last POST_PDN step)
        shutil.copyfile(Path(__file__).with_name("pg_rail_check.tcl"), kd / "pg_rail_check.tcl")
        (kd / "pg_rail_check_hook.tcl").write_text(
            "# GENERATED (PG-RAIL-CHECK-1): ORFS sources POST_PDN_TCL inside a proc: run at global scope\n"
            f"set ::env(OT_PG_RAIL_CHECK_FAIL) {pg_rail_check_blocking(bool(phy_doms))}\n"
            "uplevel #0 {source /work/pg_rail_check.tcl}\n")
        post_pdn.append("/work/pg_rail_check_hook.tcl")
    if len(post_pdn) > 1:
        (kd / "post_pdn.tcl").write_text("# GENERATED by tools/die_plan/gen.py phys: POST_PDN_TCL steps in order.\n" +
                                         "".join(f"source {f}\n" for f in post_pdn))
    (kd / "make_tracks.tcl").write_text(make_tracks_tcl(P))
    (kd / "constraint.sdc").write_text(sdc(P, tn, pins, kit_bit0_ports(kd, t)))
    if core_tap_rows(P, tn) or edge_clock_latency(P, tn) or tap_offset_table(P, tn):
        ff_overlay = ff_overlay_text(P, tn)
        (kd / "core_taps_ff.sdc").write_text(ff_overlay)
    ioh = io_hold_tcl(P, tn)            # IO-HOLD option A: per-port min input delays for the hold_gate / sign-off overlays
    if ioh:
        (kd / "io_hold.tcl").write_text(ioh)
    (kd / "prects_estimate.tcl").write_text(clock_phase_tcl(P, tn))
    shutil.copyfile(Path(__file__).with_name("native_cell_cap.tcl"), kd / "native_cell_cap.tcl")
    # COORD 11-04 06:00 (2): opt-in kit-level cap; without the option the file is byte-identical to before
    pmem_mask_pg = ""
    if tn == "svc_lo_dsdv_svc_rs__t2":
        import s81_svc_mem_cones as svc_cones
        if any(Path(f).name == svc_cones.PMEM_MASK_TREE + ".sv" for f in rtl_files):
            shutil.copyfile(Path(__file__).with_name("svc_t2_pmem_pg.tcl"), kd / "svc_t2_pmem_pg.tcl")
            shutil.copyfile(_common_flow_file("native_pg_binding.tcl", Path(__file__).resolve().parents[2]),
                            kd / "native_pg_binding.tcl")
            pmem_mask_pg = "source /work/svc_t2_pmem_pg.tcl\n"
    (kd / "pre_floorplan_type.tcl").write_text((f"set ::ot_native_cell_limit {int(native_cell_cap)}\n" if native_cell_cap else "")
                                               + "source /work/native_cell_cap.tcl\nsource /work/prects_estimate.tcl\n"
                                               + "source /work/fp_recovery_off.tcl\n"   # C-RST-RECOVERY-FP (kit_common_files)
                                               + pmem_mask_pg + hold_pad_dont_touch_tcl(P, tn, kd)
                                               + _XS.keep_tcl(xs_spec))
    import reset_tree as RT
    leaf_check = ""
    if RT.pipelined(P) or RT.wavefront(P):
        # FLOW-20 11-01: a hard wrapper's reset is the delivered port (bind.py `wire rst_n = arst_n`, no in-kit
        # terminal): reset_taps.tcl measures + reports that hop from the port instead of failing on the missing net
        port = "set rt_port_reset arst_n\n" if P.types[tn].get("hard") else ""
        leaf_check = (f"\nset rt_postplace 1\nset rt_leaf_reach_um {RT.relay_um(P):g}\n{port}"
                      "source /work/reset_taps.tcl\nunset rt_postplace\n")
    group_hook = ""
    if grouped["groups"]:
        (kd / "core_clock_groups.json").write_text(json.dumps(grouped, indent=1) + "\n")
        (kd / "core_clock_groups_apply.tcl").write_text(CG.tcl_text(grouped))
        shutil.copyfile(_common_flow_file("core_clock_groups.tcl", Path(__file__).resolve().parents[2]),
                        kd / "core_clock_groups.tcl")
        group_hook = "\nsource /work/core_clock_groups_apply.tcl\n"
    # DIE-HEAD-17 (opt-in partition_types.<t>.reg_spine): register clock as a plan-placed spine + local trees and the
    # hard-core early taps as dedicated branches (reg_spine.tcl / reg_spine.py, PRE_CTS); absent = kit unchanged.
    rsp_hook = ""
    if reg_spine_spec(P, tn):
        (kd / "reg_spine.json").write_text(json.dumps(reg_spine_spec(P, tn), indent=1, sort_keys=True) + "\n")
        for f in ("reg_spine.py", "reg_spine.tcl"):
            shutil.copyfile(Path(__file__).with_name(f), kd / f)
        rsp_hook = "\nuplevel #0 {source /work/reg_spine.tcl}\n"
    # FLOW-20 11-01: CTS-stage repair_timing leaves the CTS tree alone (cts_repair_protect.tcl; OpenSTA RequiredCmp
    # assert on KV kv3_phy when UnbufferMove removed + restored clock buffers on a macro-launch path)
    crp_hook = "\nuplevel #0 {source /work/cts_repair_protect.tcl}\n"
    # S81 RCK2-1109 (opt-in plan clock.pad_clock pins[].entries): plan-placed second pad-clock entries (pad_clock.py,
    # pad_clock_entry.tcl) before TritonCTS; absent = pre_cts.tcl byte-identical and no hook file in the kit.
    import pad_clock as PC
    pce_hook = PC.entries_tcl(P, tn)
    if pce_hook:
        shutil.copyfile(Path(__file__).with_name("pad_clock_entry.tcl"), kd / "pad_clock_entry.tcl")
        pce_hook = "\n" + pce_hook
    # FABLE-FIX-S81-SERDES 11-18 (opt-in plan clock.pad_clock pins[].star): matched-leg star trunk planned on the placed sinks
    # (rck_star.tcl + rck_star.py); absent = pre_cts.tcl byte-identical, no file in the kit.
    if PC.star(P, tn):
        for f in PC.STAR_FILES:
            shutil.copyfile(Path(__file__).with_name(f), kd / f)
        pce_hook += "\n" + PC.STAR_HOOK
    # FABLE-FIX-S81-SERDES 11-18 (opt-in plan clock.pad_clock pins[].die_trunk, host "type"; COORD ruling): the kit builds the
    # trunk stations that lie inside the hard type, after the other pad-clock hooks (pad_clock_trunk.tcl); absent = no change.
    _pct = PC.trunk_tcl(P, tn)
    if _pct:
        shutil.copyfile(Path(__file__).with_name(PC.TRUNK_FILE), kd / PC.TRUNK_FILE)
        pce_hook += "\n" + _pct
    # VSN6-B 11-11 S7: post-place non-tap census + max-wire buffer estimate (cell_census.tcl), loud against 400k
    cc_hook = ("\nif {[file exists /work/cell_census.tcl]} {uplevel #0 {source /work/cell_census.tcl}; ot_cell_census place}"
               " else {puts \"OT_CELL_CENSUS WARN stage=place: cell_census.tcl is not in the kit, no recount\"}\n")
    # KIT-OPS-4 11-14 (COORD FAIL-S81-1, RSZ-0060 "Max buffer count reached" in repair_timing outside the GRT hold hook): every repair_timing_helper call of this step gets
    # -max_buffer_percent OT_MAX_BUFFER_PERCENT (default 100); CTS-REPAIR-PARTS 12-25: and ends when it brings nothing more (OT_CTS_REPAIR_STALL_ITERS)
    shutil.copyfile(Path(__file__).with_name("cts_repair_parts.tcl"), kd / "cts_repair_parts.tcl")
    hc_hook = "source /work/cts_repair_parts.tcl\n"
    rst_cfg, rst_hook = rst_tree_cfg(P.types[tn])   # TOOL-RESET T2, default on (COORD 506f8ff); clock.rst_tree false / OT_RST_TREE=0 = off
    if rst_hook:
        shutil.copyfile(Path(__file__).with_name("rst_tree.tcl"), kd / "rst_tree.tcl")
        if "export OT_RST_REMOVAL = 1" in rst_cfg:      # sourced by cts_post.tcl when present and OT_RST_REMOVAL = 1
            shutil.copyfile(Path(__file__).with_name("rst_removal.tcl"), kd / "rst_removal.tcl")
    rd_cfg, rd_hook = regdup_cfg(P.types[tn])   # TOOL-REGDUP N3: opt-in (plan regdup or OT_REGDUP=1), OWNER 11-29
    if rd_hook:
        shutil.copyfile(Path(__file__).with_name("regdup.tcl"), kd / "regdup.tcl")
    # PACK-SEVERE 12-24: pack_check.tcl on the placed database at the START of pre_cts.tcl (placement final, before any CTS-side change); advisory,
    # only its own OT_PACK_CHECK_STOP* verdict stops; a failure inside it never does (ot_pack_check_guarded).  OT_PACK_CHECK=0 = off.
    pack_hook = ("\n# PACK-SEVERE: packed-cluster check on the placed database (stage=place); pack_check_place.json in REPORTS_DIR\n"
                 "if {[file exists /work/pack_check.tcl]} { if {[catch {uplevel #0 {source /work/pack_check.tcl}} ot_pc_err]} { puts \"OT_PACK_CHECK skipped: $ot_pc_err\" } else { ot_pack_check_guarded place } } "
                 "else { puts \"OT_PACK_CHECK WARN stage=place: pack_check.tcl is not in the kit, no packed-cluster check\" }\n")
    lh_hook = reset_last_hop_hook(tn, kd)       # RESET-LAST-HOP 12-25: last in pre_cts.tcl, after the kit's own reset steps
    hc_hook = pack_hook + hc_hook   # pack check first; the write_text line below stays `hc_hook + rd_hook + clock_phase_tcl` (test_regdup_hook)
    (kd / "pre_cts.tcl").write_text(hc_hook + rd_hook + clock_phase_tcl(P, tn, before_cts=True) + leaf_check + rst_hook + group_hook + crp_hook
                                    + cc_hook + rsp_hook + pce_hook + lh_hook)
    if tn == "hd_tile" or t.get("landing_base_type") == "hd_tile":
        import head_tile_clock
        head_tile_clock.install(t, kd)
    if tn == "hd_lep0N_w" and os.environ.get("OT_HEAD_WEST_CK5") == "1":
        pre_cts = kd / "pre_cts.tcl"
        tap_line = "source /work/clock_taps.tcl\n"
        body = pre_cts.read_text()
        if body.count(tap_line) != 1:
            raise ValueError("HEAD West CK5 needs exactly one stock clock tap assignment")
        shutil.copyfile(Path(__file__).with_name("head_west_ck5.tcl"), kd / "head_west_ck5.tcl")
        pre_cts.write_text(body.replace(tap_line, tap_line + "source /work/head_west_ck5.tcl\n"))
    # CP1-R10 / COORD 10-24: fail-closed SDC lint at kit generation (units, clocks, max+min IO delays, hold,
    # policy uncertainty (OWNER 12.24c setup 0 / hold 25) once per seam, no relaxed periods / exceptions); run_kit.sh re-runs it with the image liberty
    import sdc_lint
    lctx = sdc_lint.kit_context(P, tn)
    (kd / "sdc_lint.json").write_text(json.dumps(lctx, indent=1) + "\n")
    shutil.copyfile(Path(__file__).with_name("sdc_lint.py"), kd / "sdc_lint.py")
    shutil.copyfile(Path(__file__).with_name("rtl_lint.py"), kd / "rtl_lint.py")
    lerr = sdc_lint.lint((kd / "constraint.sdc").read_text(), **lctx)
    if lerr:
        raise sdc_lint.SdcLintError(f"type {tn}: constraint.sdc fails sdc_lint ({len(lerr)}): " + "; ".join(lerr[:8]))
    clat = core_latency_files(P, tn, kd, root, **core_mean_contract_options(P, tn, trial=trial))
    # CORE-CLK-COMP (OWNER 12-03): report-only record of every placed core's balance value beside its bound Liberty
    # (never changes the kit; OT_CORE_CLOCK_COMP=1 is refused until the boundary-slack solver exists)
    import core_clock_comp as CCC
    CCC.kit_pass(kd, clat["rows"], [(m[0], m[1]) for m in macros], float(ib["tt"]), float(ib["ff"]) / float(ib["tt"]),
                 os.environ.get("OT_CORE_CLOCK_COMP") == "1")
    core_area = kit_core_area(t)
    forest = any(Path(f).name == "ot_pl_land_reset_forest.sv" for f in srcs)
    halo_ring = macro_halo_ring(t)
    if halo_ring:
        shutil.copyfile(Path(__file__).with_name("macro_halo_carve.tcl"), kd / "macro_halo_carve.tcl")
    import gpl_td as _gpl_td_mod   # C-TDREPAIR-REGION-MEAN: top_overflow_trigger -> OT_LOGIC_CLUSTER_POST_GPL below
    cfg = [f"# GENERATED by tools/die_plan/gen.py phys: partition type {tn} of die_plan {P.name}. Do not edit.",
           f"export DESIGN_NICKNAME = dp_{tn}",
           f"export DESIGN_NAME = {t['module']}",
           "export PLATFORM = asap7",
           "export VERILOG_FILES = " + " ".join(srcs),
           "export VERILOG_DEFINES = " + " ".join(type_verilog_defines(t, kit_defines)),
           "export SDC_FILE = /work/constraint.sdc",
           f"export DIE_AREA = 0 0 {_um(w)} {_um(h)}",
           f"export CORE_AREA = {' '.join(_um(v) for v in core_area)}",
           "export IO_CONSTRAINTS = /work/io.tcl",
           "export PDN_TCL = /work/pdn.tcl",
           *(["export OT_NATIVE_SRAM_PATHS = 1"] if native_sram_paths else []),
           *([f"export POST_PDN_TCL = {post_pdn[0] if len(post_pdn) == 1 else '/work/post_pdn.tcl'}"] if post_pdn else []),
           *(["export PRE_TAPCELL_TCL = /work/phy_region_rows.tcl"] if phy_doms else []),
           *(["export POST_TAPCELL_TCL = /work/macro_halo_carve.tcl"] if halo_ring else []),
           # override: platforms/asap7/config.mk (read AFTER the design config) sets MAKE_TRACKS with a plain
           # export, which silently replaced the plan tracks (M7 offset 0.016, not 0.032) -> every plan pin off-track
           "override export MAKE_TRACKS = /work/make_tracks.tcl",
           "export MIN_ROUTING_LAYER = M2",
           f"export MAX_ROUTING_LAYER = {top}",
           # HEAD-ROUTE-1 11-12: a kit with the leftover-M8 grant routes WITHOUT resistance-aware layer assignment (ORFS
           # asap7 default ENABLE_RESISTANCE_AWARE=1).  M8 is the lowest-R layer the type sees (0.0084 vs M7 0.0125 ohm/um),
           # so GRT promoted short nets onto the granted M8 and their M7 legs (head_rp18 hd_turn_a M7 212 mm vs 7 mm before
           # the grant; hd_turn_b M8 demand 4284 -> 272 without it): via stacks through the dense land-ring / station
           # columns, M7 PG columns and the fragmented M8 rows that DR cannot realise -> DRT-0255 on hd_turn_a / hd_turn_b /
           # hd_spn_wshim_rx / hd_spn_wshim_tx.  M8 stays granted (GRT still uses it where M2-M7 congest).
           *(["export ENABLE_RESISTANCE_AWARE = 0"] if m8g is not None else []),
           # KW-FIX-8 11-04 (COORD 16:5x, S81 GRT-0116 near misses): opt-in per row through wave item_env, off by default.
           # GRT overflow is not a sign-off gate; with this flag the kit continues to detail route and routed DRC decides.
           # The first two arguments are the ORFS GLOBAL_ROUTE_ARGS default, which this variable replaces.
           # FLOW-FIX-0100 (FABLE-FLOW-2350 f): congestion iterations per GRT round 30 -> 10 (66 jobs sat 5 h+ in 17-19 min iterations; a round was up to 9.5 h).
           # OT_GRT_CONG_ITERS=<n> at generation overrides; 30 (OpenROAD default) or 0 keeps the old line (only the allow-congestion form emits GLOBAL_ROUTE_ARGS).
           *(["export GLOBAL_ROUTE_ARGS = -congestion_report_iter_step 5 -verbose"
              + (" -allow_congestion" if os.environ.get("OT_GRT_ALLOW_CONGESTION") == "1" or probe_through() else "")
              + (f" -congestion_iterations {_grt_cong_iters(P.budgets, tn)}" if _grt_cong_iters(P.budgets, tn) not in (0, 30) else "")]
             if os.environ.get("OT_GRT_ALLOW_CONGESTION") == "1" or probe_through() or _grt_cong_iters(P.budgets, tn) not in (0, 30) else []),
           *(["# PROBE-THROUGH-1122: full-depth probe kit (estimate mode past triage stops, GRT congestion allowed; never a sign-off)",
              "export OT_PROBE_THROUGH = 1"] if probe_through() else []),
           # KW-FIX-8 11-04 (COORD GRT loop ruling): opt-in per row through wave item_env, off by default.  TritonCTS by
           # default sets CTS_NDR_0 on part of the clock tree (260 of 2462 clock nets on s81sl_leaf t32); GRT then drops it
           # net by net and restarts its 30 iterations each time.  CTS_ARGS replaces the ORFS argument list, so this is
           # the logged default list plus the flag.
           *cts_ndr_lines(),
           *detailed_place_period_exports(),
           # Opt-in for new forms: suppress redundant ORFS summaries before CTS only.
           # Explicit synthesis/geometry/hold checks and stages 4+ reports are unchanged.
           *(["export OT_SKIP_PRECTS_METRICS = 1"]
             if os.environ.get("OT_SKIP_PRECTS_METRICS") == "1" else []),
           f"export PLACE_DENSITY = {util:g}",
           "export SYNTH_HIERARCHICAL = 0",
           *_rtl_lint_dead_output_vars(),
           *([f"export OT_ABC_RECIPE = {_abc_recipe(P.budgets, tn)}", f"export OT_ABC_TARGET_PS = {_abc_target_ps(P.budgets)}"]
             if _abc_recipe(P.budgets, tn) != "stock" else []),
           *_lec_frontend_vars(),
           "export SYNTH_REPEATABLE_BUILD = 1",
           # NETLIST-CANON-1129 (PILOT-TOOLPLACE C-PLACE-NONDETERMINISM: 6 same-spec HEAD kits, HPWL +-27 %, place WNS 236 ps;
           # yosys auto-name order/numbering differed run to run): the flow's synth.tcl, then a canonical 1_2_yosys.v
           "export SYNTH_SCRIPT = /work/ot_synth_canon.tcl",
           # HEAD-KITS-3 10-28: OWNER D-ROM-2 declared-logic math tables (tools/mem_compiler/rom_declared_logic.json,
           # e.g. the KP4 GF(1024) inverse 1024x10 in every serdes FEC lane) are synthesised logic by decision; the ORFS
           # default SYNTH_MEMORY_MAX_BITS 4096 failed hd_serdes synth on them.  The limit is raised only to the largest
           # declared table defined in this kit's RTL, so any other inferred memory above that size still fails.
           # DIE-KV-60/hubeo 11-01: or the largest DECLARED_FLOP_MEMORIES flop FIFO the kit RTL defines (same exact-size form).
           *([f"export SYNTH_MEMORY_MAX_BITS = {rom_bits}"] if rom_bits > 4096 else []),
           # DIE-S81-26 10-29: declared clock-landing rings -> flip-flops per module (ot_keep_regs.tcl OT_LANDING_FF)
           *(["export OT_LANDING_FF = 1"] if landing_ff else []),
           # DIE-KV-34 10-29 plan budgets.cland_fit_reserve: landing_placement fits each CLAND cell on its whole
           # reserved footprint, so timing-driven GPL upsizing a FIRM ring cell in place cannot grow over a tapcell
           # (KV io_ft kits_gen5 3_5 DPL-0033: INVx1 -> INVx3 over TAPCELL). Absent key = unchanged kit.
           *([f"export OT_CLAND_FIT_RESERVE = {_cland_fit_mode(P.budgets, tn)}"] if _cland_fit_mode(P.budgets, tn) else []),
           # HEAD-INT-R2 11-26 (C-GPL-TD-INFLATION, opt-in gen env OT_LOGIC_CLUSTER_POST_GPL=1): logic_cluster regions are created after
           # global_placement (logic_cluster.py), so the timing-driven trigger reads the top-level overflow, not the mean over the tiny regions.
           # C-TDREPAIR-REGION-MEAN 11-27 (HEAD-EAST-R4): plan gpl_td.top_overflow_trigger implies it (gpl_td.post_gpl_regions), so the
           # plan flag alone keys the trigger on the top-level overflow (clusters above firm_small_clusters were still GPL regions without the env).
           *(["export OT_LOGIC_CLUSTER_POST_GPL = 1"] if (os.environ.get("OT_LOGIC_CLUSTER_POST_GPL", "") == "1" or _gpl_td_mod.post_gpl_regions(P.raw, tn)) and t.get("logic_cluster_rects_um") else []),
           # FLOW-6 10-30 budgets.cland_fit_resize (default-on since 12.27 b): fit each CLAND cell on its widest drive variant (HEAD
           # n3_turn v3nofr 3_5 DPL-0033: FIRM DFFHQNx1 abutting a TAPCELL resized to x2 in place). Absent = unchanged.
           # (AUTOBUILD-PIPE-4 10-31 OWNER 12.27 b: 'resize' is the default; see _cland_fit_mode)
           # FLOW-7 10-30 opt-in plan budgets.dpl_legalizer="diamond" (KV-022 SD: negotiation DPL non-convergence
           # around ~12k FIRM landing cells). Absent = unchanged kit.
           # DIE-HBM-97 11-09 (DPL class default-on for FT-reserved types too): see _dpl_args
           *_dpl_args(P.budgets, tn, dpl_diamond, landing=bool(t.get("clock", {}).get("landing_contract"))
                      or bool(ft_reservation), outline=t["outline_um"]),
           # FLOW-11 10-30 (default-on since 12.27 b; budgets.cland_pinslot_off_types opts out) (DIE-HEAD-43 (C)): ring slot flops next to their own
           # bus-bit pin (HEAD turn_a t_i farthest-slot p90 69 um, bit-major band fill). Absent = unchanged kit.
           *(["export OT_CLAND_PINSLOT = 1"] if _cland_pinslot(P.budgets, tn, cland_pinslot) else []),
           # DIE-KV-62/stations 11-02 opt-in budgets.cland_pinslot_dense_types: y-column pinslot rows body to body
           *(["export OT_CLAND_PINSLOT_DENSE = 1"] if _cland_pinslot_dense(P.budgets, tn) else []),
           *_face_flop_ns_config(P.budgets, tn, type_pins(P, tn)),
           # DIE-QC-97 11-09 opt-in budgets.cland_strip_rows(_types): thin the N/S ring_ff face strip (conservative kit wins)
           *([f"export OT_CLAND_STRIP_ROWS = {_cland_strip_rows(P.budgets, tn)}"] if _cland_strip_rows(P.budgets, tn) else []),
           # LAND-RING-2 11-12 opt-in budgets.cland_strip_density(_types): strip rows from each ring's own flop density
           *([f"export OT_CLAND_STRIP_DENS = {_cland_strip_density(P.budgets, tn):g}"] if _cland_strip_density(P.budgets, tn) else []),
           # QC-S28-VISFORM 11-12 opt-in budgets.face_flop_ew_types: E/W face pin-register band pitch / row spread
           *_face_flop_ew(P.budgets, tn),
           *_vpw_xr_mid(P.budgets, tn),
           *_vpw_bank_aff(P.budgets, tn),
           "export LEC_CHECK = 0",
           # COORD ruling 4 (10-25): the platform adder map with every DONT_USE cell (HAxp5) as generic logic; run_kit.sh
           # generates it in the image before synth (adder_map_dontuse.py gen) and FAILs a netlist with a DONT_USE cell
           "export ADDER_MAP_FILE = /work/adder_map_dontuse.v",
           # Owner 00:46: uncertainty is in SDC; repair only 0..5 ps above it.
           "export HOLD_SLACK_MARGIN = 5",
           "export SETUP_SLACK_MARGIN = 0",
           "export SKIP_LAST_GASP = 1",
           # ELEM-S81 station405 10-24: repair_design sizes repeaters on the ASAP7 setRC wire model, which the
           # routed RCX exceeds ~1.8x in slew: every routed station405_c1 tile had 86..1830 max-slew violations
           # (worst 438..587 ps vs 320), all 2-pin repeater nets of ~190-196 um that GRT had clean.  Design to 50 % /
           # 20 % of the slew / cap limits so the repeater pitch fits the routed RC (slew ~ L^2: ~140 um).
           # R-FLOW 11-13: default for every kit (RFLOW; gen.py phys --slew-margin / --cap-margin override).
           *([f"export SLEW_MARGIN = {margins[0]:g}"] if margins and margins[0] is not None else []),
           *([f"export CAP_MARGIN = {margins[1]:g}"] if margins and margins[1] is not None else []),
           # CP1-R10 10-24: ORFS synth_odb.tcl eliminate_dead_logic deleted face registers whose q the leaf leaves
           # unused (r10b: 120 in-bus flops); boundary cells dont_touch around that step only
           "export PRE_SYNTH_TCL = /work/face_keep.tcl",
           "export POST_SYNTH_TCL = /work/face_keep_release.tcl",
           # KV-KITS-5 10-27 (COORD sys_c LEC ruling; QC-CORES-2 EQUIVALENT with it): the shared keep-register
           # canonicalize hook puts keep on the flip-flop CELL of every (* keep *) register, so opt_merge cannot fold
           # declared copies (sys_c: 374 of 11287 kept bits merged without it).  Attribute based, so it also holds
           # in $paramod-renamed modules (a keep_module name list matched nothing there).
           "export SYNTH_CANONICALIZE_TCL = /work/ot_keep_regs.tcl",
           # KV-KITS-5 10-27 (opt-in gen.py phys --gpl-plain TYPES): pure-FT corridor kits (stations FIRM at their
           # plan sites, ~3k um2 movable vs 200k fixed) place on plain wirelength; routability-driven GPL inflated
           # +1495% and diverged on kv3_hub_Ei (GPL-0305 after 2h25m), plain GPL converged in 438 s
           *(["# OT_GPL_PLAIN_OPTIN=1 effective: plain GPL (opt-in, not the default)"] if plain_optin else []),
           *gpl_routability_lines(t, gpl_plain),
           *(["export SKIP_INCREMENTAL_REPAIR = 1   # proof kit: seam / abutment proof, partition IO budgets not "
              "closed (the post-GRT repair loop otherwise runs for hours on the IO paths)"] if proof else []),
           "export TNS_END_PERCENT = 100",
           # ELEM-S81 station405 10-24 (opt-in gen.py phys --hold-ff-margin PS): hold signs off at FF only, but ORFS
           # repairs hold over every kit corner, and at TT the seam inputs see ~-40 ps hold (vclk is fixed at the plan
           # insertion while the local tree is slower at TT than FF): the TT hold buffers eat the TT setup of the same
           # face flops (station405_c1: 'Unable to repair all hold checks', T7 r4b TT -23.68 after hold).  CTS-stage
           # combined repair is skipped; run_kit.sh runs GRT + repair at CORNERS=bc with this hold margin, then
           # route / finish / abstract on the native corners; TT setup is checked unchanged by signoff.py.
           *(["export SKIP_CTS_REPAIR_TIMING = 1", f"export OT_HOLD_FF_MARGIN = {hold_ff_margin:g}"]
             if hold_ff_margin is not None else []),
           *(["export OT_S81_SSTN_M5_BLOCK = 1"] if os.environ.get("OT_S81_SSTN_M5_BLOCK") == "1" else []),
           *(["export OT_GRT_PORT_HOLD_INCLUDE = 1", "export OT_GRT_PORT_HOLD_PORTS = 1"] if os.environ.get("OT_GRT_PORT_HOLD_PORTS") == "1" and os.environ.get("OT_GRT_PORT_HOLD_MARGIN_PS", "").strip() else []),
           # pin registers FIRM at their faces through GPL, released for DPL (CP1 10-23: GPL left them ~1 mm inside)
           "export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl",
           "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl",
           # R4: one clock port per tap; every sink moves to its nearest tap's net before CTS (local trees)
           "export PRE_FLOORPLAN_TCL = /work/pre_floorplan_type.tcl",
           "export PRE_CTS_TCL = /work/pre_cts.tcl",
           # COORD 10-23: taps sized by sink count (sink-anchored taps: the plan's clock.tap_max_sinks)
           f"export OT_TAP_MAX_SINKS = {_tap_cap(t)}",
           # KV-PC-DELTA-1115 (opt-in plan keys, default absent = unchanged kit): clock_taps.tcl spill reach for a tap over
           # the cap, and no grid tap over a hard macro
           *([f"export OT_TAP_SPILL_UM = {float(t['clock']['tap_spill_um']):g}"] if t.get("clock", {}).get("tap_spill_um") else []),
           *(["export OT_TAP_SKIP_MACRO = 1"] if t.get("clock", {}).get("tap_skip_macro") else []),
           *([f"export OT_HOP_LATCH_CAPTURE_TAP = {_hop_latch_tap_cfg(P, tn)}"] if _hop_latch_tap_cfg(P, tn) else []),
           *([f"export OT_HOP_LATCH_FRAC_MAP = {_hop_latch_frac_cfg(P, tn)}"] if _hop_latch_frac_cfg(P, tn) else []),
           *([f"export OT_EDGE_SPLIT_PORTS = {' '.join(edge_split_ports(P, tn))}"] if edge_split_ports(P, tn) else []),
           *(["export OT_EDGE_SPLIT_MACRO_PIN = 1"] if edge_split_ports(P, tn) and P.die.get("name") in EDGE_SPLIT_MACRO_PIN_DIES else []),
           # COORD 10-23: tap trees balanced to one insertion (delay chains on the short trees, <= tol spread), then
           # FLOW 10-25 F4: zero-logic register pairs onto one leaf (leaf_affinity.tcl; OT_LEAF_AFFINITY=0 = off)
           "export POST_CTS_TCL = /work/cts_post.tcl",
           # KW-FIX-45 11-12: OT_LEAF_AFF_ASYNC=1 in the gen env -> leaf_affinity.tcl also groups reset-release flops
           # with the registers they release (async pins), one leaf per group; unset = unchanged
           *(["export OT_HOOK_COVERAGE = warn"] if os.environ.get("OT_HOOK_COVERAGE", "").strip() == "warn" else []),
           *(["export OT_LEAF_AFF_ASYNC = 1"] if os.environ.get("OT_LEAF_AFF_ASYNC", "").strip() == "1" else []),
           # KV-Q2-CLK-1115: opt-in clock tap-buffer centroid rule (cts_tap_centroid.tcl, sourced by cts_post.tcl); unset = unchanged
           *(["export OT_CTS_TAP_CENTROID = 1"] if os.environ.get("OT_CTS_TAP_CENTROID", "").strip() == "1" else []),
           # C-FWDCLK-PHASE-BALANCE 11-29: forwarded-clock export branch balance (fwdclk_balance.tcl, sourced by cts_post.tcl).
           # DEFAULT ON 11-29 (OWNER tools-default-on-checks; QC probes coll_core + both st_b: every bus inside the stock window);
           # gen env OT_FWDCLK_BALANCE=0 opts out (kit then unchanged vs pre-hook).  OT_FWB_* knobs pass through.
           *(["export OT_FWDCLK_BALANCE = 1"] if os.environ.get("OT_FWDCLK_BALANCE", "1").strip() != "0" else []),
           *[f"export {k} = {os.environ[k].strip()}" for k in ("OT_FWB_HI", "OT_FWB_LO", "OT_FWB_GAIN", "OT_FWB_MAX", "OT_FWB_BUFS", "OT_FWB_CLOCK", "OT_FWB_WIN_HI", "OT_FWB_WIN_LO", "OT_FWB_SINGLE_START")
             if os.environ.get("OT_FWDCLK_BALANCE", "1").strip() != "0" and os.environ.get(k, "").strip()],
           # DIE-HEAD-17 reg_spine: the plan balances the spine taps and sizes the core early-tap branches, so the
           # flow tap_balance pass (incl. its core re-hang pass) only reports
           *(["export OT_TAP_REPORT_ONLY = 1"] if reg_spine_spec(P, tn) else []),
           f"export OT_TAP_TARGET_PS = {ib.get('tap_tt', ib['tt']):g}",
           # FLOW 10-25 (ruling 9.7 / decision 5e): bound pin-register insertion per corner (vclk_corner.tcl)
           f"export OT_VCLK_TT = {t_lib(ib['tt']):.4f}",
           f"export OT_VCLK_FF = {t_lib(ib['ff']):.4f}",
           *(CH.env_lines(htree_cfg(P, tn), ib, htree_feed_um(P, tn)) + [f"export OT_HTREE_VCLK = {t_lib(ib['tt']):.4f}",
                                                                          f"export OT_HTREE_TAP_VCLK = {t_lib(ib['tap_tt']):.4f}",
                                                                          f"export OT_HTREE_PERIOD_PS = {t_lib(P.die['period_ps']):.4f}"]
             if htree_cfg(P, tn) else []),
           # CLOCK-RESET IO-HOLD 10-25: the seam hold contract the post-CTS FF gate applies (hold_gate.tcl)
           # DIE-HEAD-59 11-03: opt-in per item (item_env, commas for spaces): keep these FSM wires in their RTL encoding
           # DIE-HEAD-85/HSPLIT 11-07: plus the module-defined FSM wires (fsm_none_wires, e.g. the s81 gearbox hunt)
           *([f"export OT_FSM_NONE_WIRES = {' '.join(fsm_wires)}"] if fsm_wires else []),
           # MERGE-CENSUS 11-15 (G5): yosys opt_merge folds intentionally duplicated register banks (ti_b 4,677 flops in
           # 8 KV kits, qkd_seq_fan_s 1,142, ot_sram_oldread_wreg wdata 1,106): keep the staging registers of every
           # multiply instantiated module (replica_keep.py), scoped by module
           *([f"export OT_KEEP_WIRES = {' '.join(keep_wires)}"] if keep_wires else []),
           # TOOL-REGDUP Y1: declared duplicate modules (plan keep_duplicate_modules): every register kept, by module
           *([f"export OT_KEEP_MODULES = {' '.join(keep_modules)}"] if keep_modules else []),
           *regdup_cfg(t)[0],   # TOOL-REGDUP N3: OT_REGDUP=1 + RD_* knobs (pre_cts.tcl hook)
           # KW-FIX-13 11-05: opt-in per item (item_env, commas for spaces), e.g. -noshare where yosys share does not finish
           *([f"export SYNTH_ARGS = {os.environ['OT_SYNTH_ARGS'].replace(',', ' ')}"] if os.environ.get("OT_SYNTH_ARGS") else []),
           f"export OT_HOLD_IN_MIN = {t_lib(hold_in_min_ps(P, tn)):.4f}",
           # S81-LINT / PVSO 12-25: net_load_gate.tcl reads 4_cts.odb: a counting s81 kit stops on an input net over 32 loads or 0.3 pF, every other kit only reports it
           f"export OT_NET_LOAD_GATE = {net_load_mode(P)}",
           # DIE-HEAD-59 11-03: opt-in per item (kit_wave item_env reaches gen only): hold_gate.tcl stop base
           *([f"export OT_HOLD_STOP_PS = {os.environ['OT_HOLD_STOP_PS']}"] if os.environ.get("OT_HOLD_STOP_PS") else []),
           # OWNER 11-13 R-MINIMAL / EXPERT-REVIEW-3 (B) (PROFILE-1): in-kit stops that end a build before route are ADVISORY
           # -- the post-CTS structural FF hold stop never stops (stop base -1e6 ps: the gate still measures and logs), the
           # failfast HOLD_STALL rule is advisory (the hold guard ends the repair, the kit goes on to DRT; internal FF hold
           # is judged after route), and the post-GRT time cap is 12 h (was 6 h).  The early-congestion stop is kept.
           # OT_SIGNOFF_PROFILE=legacy at gen time keeps the old stops.
           *([] if os.environ.get("OT_SIGNOFF_PROFILE", "minimal").strip().lower() == "legacy" else
             ([] if os.environ.get("OT_HOLD_STOP_PS") else ["export OT_HOLD_STOP_PS = -1000000"])
             + ["export OT_HOLD_STRUCTURAL_ADVISORY = 1"]),
           # KW-FIX-43 11-10 LAND-RESERVE: opt-in per item (item_env OT_LAND_RESERVE=1): face_flops.tcl reserves the non-ring
           # landing windows before the station grid and landing_placement.tcl grows start / literal-reset windows
           *(["export OT_LAND_RESERVE = 1"] if os.environ.get("OT_LAND_RESERVE") == "1" else []),
           f"export OT_HOLD_OUT_MIN = {t_lib(hold_out_min_sdc_ps(P, tn)):.4f}",
           *([f"export OT_TAP_WINDOW = {t_lib(tap_window_max_ps(P, tn)):.4f}"] if tap_window_ps(P, tn) else []),
           # FLOW 10-25 F2: placement / CTS / GRT parasitic estimates on the ASAP7 per-layer RC calibrated to routed
           # RCX (setRC_rcx_asap7.tcl; the stock setRC.tcl put clock sinks 11-57 ps above RCX).  ORFS reads
           # LAYER_PARASITICS_FILE (this image) / SET_RC_TCL (newer variables.yaml) instead of the platform setRC.tcl.
           *([f"export LAYER_PARASITICS_FILE = /work/{RC_CAL_KIT}", f"export SET_RC_TCL = /work/{RC_CAL_KIT}"]
             if rc_cal else []),
           # decision 5 (d) (owner 2026-10-24): every local tree balanced to the common latency within a 20 ps window
           # (clock.local_window_ps; insertion_tol_ps stays the kit SDC seam-hold budget), padding step <= 10 ps
           f"export OT_TAP_WINDOW_PS = {float(P.clock.get('local_window_ps', 20.0)):g}",
           f"export OT_TAP_TOL_PS = {float(P.clock.get('local_tol_ps', 10.0)):g}",
           # CORE-DIRECT (FABLE-FIX-KV-HGI 11-20, opt-in): tap_balance.tcl never pads an early core tap whose port is inside
           # the outline of the core it clocks (plan clock.core_tap_direct, or the gen environment OT_TAP_CORE_DIRECT=1)
           *(["export OT_TAP_CORE_DIRECT = 1"] if tap_core_direct(P.clock) else []),
           f"export OT_TAP_PITCH_UM = {S.tap_pitch(P, tn):g}",
           *_density_cfg(t),
           # CP2: hard-core internal clock latency (core_latency.txt: inst pin ps tap) for tap_balance.tcl's effective
           # arrival, and the early core taps (core_taps.txt) clock_taps.tcl hangs the core clock pins on
           *(["export OT_CORE_LAT = /work/core_latency.txt"] if clat["rows"] else []),
           *(["export OT_CORE_TAPS = /work/core_taps.txt"] if clat["taps"] else []),
           *(["export OT_CORE_SCHED = /work/core_sched.txt"] if clat.get("sched") else []),
           # signoff setup corner (TT); ORFS asap7 defaults to BC = FF libs, i.e. kit synth / CTS / repair at FF
           "export CORNER = TC",
           # NOMCAP-1118 (OWNER r708, default ON; OT_NOMCAP=0 at generation = stock libraries): nominal input-pin load
           # on clock buffer/inverter inputs + sequential CLK pins in synth, placement, CTS, hold repair, GRT and STA
           *_nomcap_cfg(kd),
           # COUNT-AUDIT-1700: a macro kit keeps the TT-only implementation corner (no CORNERS line), but its generate_abstract step
           # passes CORNERS="tc bc" (run script) so the abstract writes <mod>_tc.lib AND <mod>_bc.lib: the autopilot view needs the FF lib.
           # Native TT/FF repair for macro-free kits. Macro parents need their
           # child timing libraries separated explicitly by corner.
           *(["export CORNERS = tc bc",
              "export TC_LIB_FILES = $(TC_NLDM_LIB_FILES)",
              "export BC_LIB_FILES = $(BC_NLDM_LIB_FILES)"] if not macros else []),
           *([f"export OT_RELAY_MID_RE = {_stage_seat_re(P, tn, rtl_files, _relay_mid_re(P.budgets, tn, P.die.get('name') if isinstance(getattr(P, 'die', None), dict) else None))}"]
             if macros else []),
           *(["export OT_RELAY_MID_TAIL = 1"] if macros and _relay_mid_tail(P.budgets, tn) else []),
           *(_relay_mid_half_exports(P.budgets, tn) if macros else []),
           # CORE-PIN-RELAY-1930: relay stages and landing flops seated at their hard-core pins (opt-in, gen_phys._core_pin_relay)
           *(_core_pin_relay_exports(P.budgets, tn) if macros else []),
           *([f"export OT_RELAY_MID_SOFT_FRAC = {_relay_mid_soft_frac(P.budgets, tn):g}"]
             if macros and _relay_mid_soft_frac(P.budgets, tn) is not None else []),
           # S81-TYPES-5 11-07 (opt-in plan budgets, absent = unchanged kits): relay clusters fit outside narrow
           # channels (relay_mid.tcl FIT) and macro gaps < gutter_block_um get placement blockages (gutter_block.tcl)
           *(["export OT_RELAY_MID_FIT = 1"] if macros and (_relay_mid_fit(P.budgets, tn) or _core_pin_relay(P.budgets, tn) or _stage_seat_on(P, tn)) else []),
           *(["export OT_RELAY_MID_FIT_CHAIN = 1"] if macros and (_relay_mid_fit_chain(P.budgets, tn) or _stage_seat_on(P, tn)) else []),
           *(["export OT_RELAY_MID_STAGGER = 1"] if macros and _relay_mid_stagger(P.budgets, tn) else []),
           # S81-STATION-R3 12-03 (relay_mid.tcl THIN, opt-in GEN env, unset = unchanged kits): clusters of <= N flops try their line at every margin before a ring seat
           *([f"export OT_RELAY_MID_FIT_THIN_FF = {int(os.environ['OT_RELAY_MID_FIT_THIN_FF'])}"] if macros and os.environ.get("OT_RELAY_MID_FIT_THIN_FF") else []),
           *_ft_polarity_local_exports(P.budgets, tn, kd),
           *_ft_lane_mono_exports(P.budgets, tn, P.name, bool(t.get("ft_slots"))),
           *([f"export OT_RELAY_FALLBACK_MAX_FRAC = {_relay_fallback_max_frac(P.budgets, tn):g}"]
             if macros and _relay_mid_fit(P.budgets, tn) and _relay_fallback_max_frac(P.budgets, tn) is not None else []),
           # FIX-RELAYPOLY 11-14: wall-avoiding relay polylines (plan relay_polylines, or item_env OT_RELAY_POLY=1 = auto path)
           *(["export OT_RELAY_POLY = 1"] if macros and (_relay_poly_on(P, tn) or _stage_seat_on(P, tn)) else []),
           *(["export OT_RELAY_POLY_FAIL = 1"] if macros and _relay_hop_fail(P.budgets, tn) else []),
           *(["export OT_RELAY_POLY_FILE = /work/relay_polylines.txt"] if macros and _relay_polylines(P, tn) else []),
           *([f"export OT_GUTTER_BLOCK_UM = {_gutter_block_um(P.budgets, tn)}"] if macros and _gutter_block_um(P.budgets, tn) else []),
           *(["export OT_GUTTER_BLOCK_KEEP = 1"] if macros and _gutter_block_um(P.budgets, tn) and _gutter_block_keep(P.budgets, tn) else []),
           *([f"export OT_GUTTER_BLOCK_MIN_SPAN_UM = {_gutter_block_min_span_um(P.budgets)}"]
             if macros and _gutter_block_um(P.budgets, tn) and _gutter_block_min_span_um(P.budgets) else []),
           # DIE-HEAD-69 11-05: core_out_land.tcl opt-in (GEN env OT_CORE_OUT_LAND=1 via wave item_env, or plan budgets list)
           *(["export OT_CORE_OUT_LAND = 1"] if macros and (os.environ.get("OT_CORE_OUT_LAND") == "1"
                                                       or tn in (P.budgets.get("core_out_land_types") or ())
                                                       or _core_pin_relay(P.budgets, tn)) else []),
           # PATH-QC-A0N59 10-25: macro kits had no BC_LIB_FILES, so the post-CTS FF hold gate stopped NOT RUN
           # ("hold gate: BC_LIB_FILES missing", native59).  Per-corner gate/sign-off lists only (implementation
           # corner unchanged): std cells of the corner + each macro's sibling corner view copied into macros/.
           *([f"export TC_LIB_FILES = $(TC_NLDM_LIB_FILES) {' '.join(_corner_libs(mlib, kd, 'tt'))}",
              f"export BC_LIB_FILES = $(BC_NLDM_LIB_FILES) {' '.join(_corner_libs(mlib, kd, 'ff'))}"] if macros else []),
           # S81-P9 10-23: landing reset forest leaves re-clustered to identical branch flops by location after GPL
           # (forest_recluster.tcl; only kits whose sources hold ot_pl_land_reset_forest)
           *(["export POST_GLOBAL_PLACE_TCL = /work/forest_recluster.tcl"] if forest else []),
           *([f"export ADDITIONAL_LEFS = {' '.join(mlef)}", f"export ADDITIONAL_LIBS = {' '.join(mlib)}",
              "export MACRO_PLACEMENT_TCL = /work/macro_place.tcl"] if macros else []),
           *(["export PRE_MACRO_PLACE_TCL = /work/macro_skip_rtlmp.tcl"] if macros and _macros_all_plan_fixed(t) else []),
           *(macro_rows_halo_cfg(t) if macros else [])]
    if macros:
        macro_script = "\n".join(mplace) + "\n"
        if os.environ.get("OT_S81_SVC_LIVE_SITES") == "1":
            import s81_svc_live_sites
            macro_script = s81_svc_live_sites.wrap(tn, macro_script, enabled=True)
        if native_sram_paths:
            macro_script = NSP.wrapper("macro_place.tcl", macro_script)
        (kd / "macro_place.tcl").write_text(macro_script)
        if _macros_all_plan_fixed(t):       # KW-FIX-45 11-12: plan-fixed macros: rtl_macro_placer skipped
            shutil.copyfile(Path(__file__).with_name("macro_skip_rtlmp.tcl"), kd / "macro_skip_rtlmp.tcl")
        if macro_moves:
            if set(macro_moves) - {m[0] for m in macros}:
                raise ValueError(f"type {tn}: OT_MACRO_MOVES names no placed macro: {sorted(set(macro_moves) - {m[0] for m in macros})}")
            (kd / "macro_moves.json").write_text(json.dumps(macro_moves, indent=1) + "\n")
    # Explicit full fixed-macro contract: use the standard stage pre-hook,
    # preserving the native placement deck and all following ORFS stages.
    import fully_fixed_macros as FFM
    cfg += FFM.install(t,kd,macros,kit_core_area(t),Path(root) if root else Path(__file__).resolve().parents[2])
    cfg += install_gp_noconverge_gate(kd, cfg, P.name)
    _prf = os.environ.get("OT_PLACE_REGIONS_FILE", "").strip()      # TOOLFIX: external place_regions hints (plan and plan sha untouched)
    cfg += (install_place_regions_file(kd, P.types[tn], tn, _prf) if _prf else install_place_regions(kd, P.types[tn].get("place_regions")))
    cfg += gpl_sparse_overflow_cfg(P.name, tn, gpl_plain=gpl_plain)
    cfg += gpl_sparse_util_cfg(P.name, tn, gpl_plain=gpl_plain)
    cfg += firm_resize_freeze_cfg(kd=kd)
    cfg += gpl_sparse_spread_cfg()
    if skip_ir:
        # opt-in gen.py phys --skip-kit-ir (CODEX-LOG 10-24 root practice): ORFS 6_report's per-kit PDNSim (PSM) IR
        # analysis is skipped (station405: it pushed 6_report past 36 GB, exit 247); PG geometry is unchanged and IR
        # stays NOT RUN for the kit (dedicated TRIAL IR remains required).  Not a timing / sign-off input.
        cfg += ["# kit IR analysis skipped (gen.py phys --skip-kit-ir): IR NOT RUN here; dedicated TRIAL IR remains required",
                "export PWR_NETS_VOLTAGES =", "export GND_NETS_VOLTAGES ="]
    if max_wire_um is not None:
        # gen.py phys --max-wire-um UM, R-FLOW default 120 (ELEM-S81 station405 10-24): the post-GRT repair_design gets
        # -max_wire_length UM (grt_maxwire.tcl overrides ORFS repair_design_helper; same SLEW/CAP margins): routed
        # station kits kept 2-27 max-slew pins on ~150 um single-driver M2/M3 segments the GRT estimate passed.
        cfg += [f"export OT_MAXWIRE_UM = {max_wire_um:g}"]
        if os.environ.get("OT_MAXWIRE_POST_SKIP", "").strip() == "1":
            # WAVE-PILOT-FIX 11-19 (COORD, FABLE-FIX-S81-COLH9R1): the post-GRT max-wire repair stalls 1800 s on every col_h9 kit and GRT then re-runs; item_env / die_gen_env OT_MAXWIRE_POST_SKIP=1
            # skips it from the first run (grt_maxwire.tcl)
            cfg += ["export OT_MAXWIRE_POST_SKIP = 1"]
        shutil.copyfile(Path(__file__).with_name("grt_maxwire.tcl"), kd / "grt_maxwire.tcl")
    # FT-HOP-M2-WIRE (GEN-CLASS-1 11-12, COORD plan (1)): every kit with ft slots gets a post-GRT repeater pitch on its
    # ft-station hop nets only (ft_hop_maxwire.tcl; HEAD hd_spn_wshim_tx 120 sign-off slew pins = 200-um M2 hops).
    # partition_types.<t>.ft_hop_maxwire_um overrides FT_HOP_MAXWIRE_UM (0 = off).  Buffers only, 0 cycles.
    ftmw = ft_hop_maxwire_um(t)
    if ftmw:
        cfg += [f"export OT_FT_MAXWIRE_UM = {float(ftmw):g}"]
        shutil.copyfile(Path(__file__).with_name("ft_hop_maxwire.tcl"), kd / "ft_hop_maxwire.tcl")
    # FLOW 10-25: GRT hooks (grt_pre.tcl: FF vclk binding for the FF-only GRT step + optional max-wire repeaters;
    # grt_post.tcl: density GRT-RC tap pass + vclk back to the SDC value before 5_1_grt.sdc is written)
    cfg += ["export PRE_GLOBAL_ROUTE_TCL = /work/grt_pre.tcl", "export POST_GLOBAL_ROUTE_TCL = /work/grt_post.tcl"]
    # HOLD-REPAIR 10-26 (12.4a a1): the FF GRT hold repair pads with HB4 (hold_pad_hb4.tcl) and a raised buffer cap;
    # hold_repair_pre.tcl sources grt_pre.tcl first.  Was plan_demand / die_sta-demand kits only (CLOCK-KV-R21).
    # KIT-TRIAGE-1/G5 11-01 (OWNER 12.28b closure first; COORD 05:0x: the HBM-CORES-KITS-40 HB4 hook b26a827db45 is the
    # class form): EVERY gen_phys kit gets it.  16 S81 slice_station kits stopped FAIL_POSTCTS at pre-repair FF WNS
    # -71..-280 ps (exp0 core: BUFx2 stalled at -25.87, HB4 -86.36 -> +0.94 / 0 viol).  dont_use lifted ONLY inside
    # repair_timing -hold; constraints, margins, corners and the routed FF hold acceptance unchanged.
    cfg[cfg.index("export PRE_GLOBAL_ROUTE_TCL = /work/grt_pre.tcl")] = "export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl"
    cfg += [f"export OT_MAX_BUFFER_PERCENT = {HOLD_REPAIR_MAX_BUFFER_PERCENT:g}"]
    cfg += rflow_cfg(gpl_plain, P.name)
    cfg += pg_drt0255_cfg()    # DRT0255 opt-in (gen env OT_PG_TRACK_TRUTH_MODE=region, OT_PG_PAIR_ROW_KEEPOUT=1)
    if os.environ.get("OT_PG_ROW_GUIDES", "").strip() == "1":     # any family, opt-in at generation; serdes kits get it by default below
        cfg += pg_row_guides_lines(cfg)
    cfg += rc_signal_cfg(P.name)   # r222/r228 signal-net RC table (per die; OT_RC_SIGNAL=0 off)
    cfg += rc_wire_cal_cfg(P.name)   # TOOL-RCCAL: placement-basis set_wire_rc fitted to the GRT gate (per die; OT_RC_WIRE_CAL)
    cfg += pgcap_cfg()         # DRT0255 C3b opt-in (gen env OT_PGCAP=1)
    cfg += grt_clock_first_cfg()   # FLOW-CLKGRT-1121 opt-in (gen env OT_GRT_CLOCK_FIRST=1)
    cfg += tt_setup_repair_cfg()   # r214: effective OT_TT_SETUP_REPAIR in config.mk
    cfg += gen_knob_cfg(cfg)       # C12: gen-env tcl tuning knobs (OT_TAP_GRT_PRE_ITERS, ...) reach the flow container
    shutil.copyfile(Path(__file__).with_name("hold_repair_pre.tcl"), kd / "hold_repair_pre.tcl")
    import kit_common_files; kit_common_files.stage(kd)   # KIT-COMMON-1117: hold_pad_hb4 / hold_sdc_guard (HOLD-SDC-1116) / ... (one list, core_flow reads it too)
    cfg.append("export OT_SIGNOFF_SDC_SHA = " + _hashlib.sha256((kd / "constraint.sdc").read_bytes()).hexdigest()[:16])
    if _tap_grt_pre(P, t):
        # FLOW-INFRA-2 10-25: tap trees re-balanced on GRT RC before the FF GRT hold repair (tapbal_grt.tcl)
        # + pin-register leaf pad (pinreg_pad.tcl): the gate quantity, not the whole-tree mean
        cfg += ["export OT_TAP_GRT_PRE = 1", "export OT_PINREG_PAD = 1"]
    import reset_tree as _RTD
    if _RTD.relay_driver(P, tn):
        cfg.append("export OT_RESET_PAIR_FIXED = 1")
    if t.get("clock", {}).get("tap_passthrough"):
        # FLOW-GEN-2 (opt-in clock.tap_passthrough): hard-core island ft clock pass-through inputs are followed, not
        # measured as tap sinks (tap_balance.tcl tb_passthru)
        cfg.append("export OT_TAP_PASSTHRU = 1")
    if t.get("clock", {}).get("tap_core_etap"):
        # HEAD-TILE-ETAP as a plan form (DH59-TILE 11-03, opt-in clock.tap_core_etap): tap_balance.tcl early-source core re-hang
        cfg.append("export OT_TAP_CORE_ETAP = 1")
        if t["clock"].get("tap_core_src") == "tree":
            # S81-COL-CLK-1116 (Spec 0 part 3): the early-source core re-hang may also take tree buffer outputs
            cfg.append("export OT_TAP_CORE_SRC = tree")
    # R-CLOCK HOLD BUILD (HOLD-TAP-1 11-13; was HEAD-TILE-PREGRT-HOLD): opt-in, plan clock.pregrt_ff_hold true
    # (COORD 11-13 07:2x, default-preserving); pregrt_ff_hold.py, run_kit.sh step below
    import pregrt_ff_hold as _pregrt_ff_hold
    _pregrt_ff_hold.set_die_clock(getattr(P, "clock", None))      # QC s29 overlay: die-level default, type-level wins
    cfg += _pregrt_ff_hold.config_lines(t)
    if hold_ff_margin is not None and _hold_after_tt_on() and os.environ.get("OT_TT_SETUP_REPAIR", "").strip() in ("grt", "both"):
        cfg.append("export OT_HOLD_AFTER_TT = 1")       # HOLD-AFTER-TT: run_kit.sh runs hold_after_tt.sh after the GRT TT setup repair
        if os.environ.get("OT_HOLD_TWOSCENE", "").strip() == "1":
            cfg.append("export OT_HOLD_TWOSCENE = 1")   # TOOL-HOLD2 (default off): hold_after_tt.sh runs the two-scene TT-setup + FF-hold repair on GRT RC
        for _hk in ("OT_HOLD_AFTER_TT_SETUP_TOL_PS", "OT_HOLD2_SETUP_TOL_PS", "OT_HOLD2_TNS_TOL_PS", "OT_HOLD2_SETUP_MARGIN"):
            _hv = os.environ.get(_hk, "").strip()      # per-run keep-guard tolerances / margins: config.mk is the only path into the kit container (knob reach)
            if _hv:
                try:
                    cfg.append(f"export {_hk} = {float(_hv):g}")
                except ValueError:
                    raise SystemExit(f"{_hk}={_hv!r} is not a number")
    if hold_ff_margin is not None:
        cfg += _HMF.config_lines(_fam, pregrt=_pregrt_ff_hold.enabled(t))     # HOLD-MARGIN-FAMILY: evidence + pre-route r2r target + setup guard
    cfg += tap_chain_affinity_exports(t, tn)
    cfg += dly_lockup_exports(P.budgets, tn, t)
    cfg += tap_pair_affinity_exports(t)
    cfg += tap_link_exports(t)            # QC-REBUILD-B 12-25, opt-in (clock.tap_link_final / clock.link_delay)
    cfg += stb_common_exports(t)          # STB-COMMON 11-24, opt-in (clock.stb_common)
    cfg += tap_span_exports(t)
    cfg += tap_reset_span_exports(t)
    cfg += tap_grid_exports(t)          # TAP-GRID-2130, opt-in (clock.tap_grid)
    cfg += tap_cascade_exports(t, cfg)   # TAP-GRID-R2 11-21, without the grid (clock.tap_cap_cascade)
    cfg += tap_balance_to_exports(t)    # TAP-GRID-R5 11-21, opt-in (clock.tap_balance_to slowest)
    if t.get("clock", {}).get("tap_reset_affinity") is True or t.get("clock", {}).get("tap_reset_split") is True:   # S81-SEAM-RST-1115, opt-in, clock pin only
        cfg.append("export OT_TAP_RESET_AFFINITY = 1")
    if t.get("clock", {}).get("tap_reset_split") is True:           # QC-COLL RST-COTAP 11-22, opt-in: per-tap copy of the last reset stage
        cfg.append("export OT_TAP_RESET_SPLIT = 1")
    if t.get("clock", {}).get("tap_reset_split_launch") is True:    # QC-COLL RST-LAUNCH 11-23, opt-in: launch stages co-tapped too
        cfg.append("export OT_TAP_RESET_SPLIT_LAUNCH = 1")
        reset_split_rounds = t["clock"].get("tap_reset_split_rounds")
        if reset_split_rounds is not None:
            cfg.append(f"export OT_TAP_RESET_SPLIT_ROUNDS = {reset_split_rounds}")
    if t.get("clock", {}).get("tap_reset_split") is True and t["clock"].get("tap_reset_split_depth") is not None:   # KV-C3PC-R4 RSPLIT-DEEP, opt-in
        cfg.append(f"export OT_TAP_RESET_SPLIT_DEPTH = {t['clock']['tap_reset_split_depth']}")
    reset_split_max_taps = t.get("clock", {}).get("tap_reset_split_max_taps")
    if t.get("clock", {}).get("tap_reset_split") is True and reset_split_max_taps is not None:   # LEP-RSPLIT-CAP-1 11-23, opt-in
        cfg.append(f"export OT_TAP_RESET_SPLIT_MAX_TAPS = {reset_split_max_taps}")
    if t.get("clock", {}).get("tap_reset_split") is True and t["clock"].get("tap_reset_split_repair") is True:   # LEP-RSPLIT-REPAIR-1 11-24, opt-in
        cfg.append("export OT_TAP_RESET_SPLIT_REPAIR = 1")
        if t["clock"].get("tap_reset_split_repair_wire_um") is not None:
            cfg.append(f"export OT_TAP_RESET_SPLIT_REPAIR_WIRE_UM = {t['clock']['tap_reset_split_repair_wire_um']}")
    cfg += tap_post_merge_exports(t)
    cfg += tap_group_exports(t)
    cfg += tap_landing_seam_exports(t)
    if tap_relay_cohort_on(t, P.name):   # QC-TTC-R2 11-23 opt-in; S81-XTAP-COHORT 11-26: default on for die s81 (clock.tap_relay_cohort=false opts a type out)
        cfg.append("export OT_TAP_RELAY_COHORT = 1")
    cfg += pinreg_tap_exports(t)
    cfg += ft_stage0_exports(t)
    cfg += ft_keep_firm_exports(t)
    cfg += ft_lane_mono_exports(t)
    cfg += private_leaf_exports(t)
    cfg += rck_band_exports(P, tn)
    cfg += rck_island_exports(P, tn)
    import pad_clock as _PCS
    cfg += _PCS.star_exports(P, tn)
    cfg += rck_early_exports(P, tn)
    import pad_clock as PC
    PC.write_contract(P, tn, kd)
    cons = cons_kit_settings(layer_budget=P.layer_budget)
    if cons:
        import stack13 as _S13
        _pre = _S13.resolve(P.layer_budget, os.environ)   # LAYER-DEFAULT 12-17: the default stack lifts the kit top to M9: a cons row asking M9 gets M9, not the M7 clamp
        cons_kit_apply(cfg, kd, cons, io_text, top, mlef, cap_top=_pre["max_layer"] if _pre["wanted"] else None)
    place_density_override(cfg)   # OT_PLACE_DENSITY, after OT_CONS_KIT so an explicit value wins; unset = unchanged
    cfg += explicit_pg_cfg(cfg)  # Explicit PG intent survives an ordinary RFLOW=0 profile.
    cfg += txl_mid_exports(cfg, kd, defines=type_verilog_defines(t, kit_defines))
    install_head_post_gpl_reseat(cfg, kd, P.name, tn, P.raw)
    cfg += p5_xo_spread_hook(cfg, kd, tn, P.types[tn])
    cfg += ft_data_corridor_lines(cfg, kd, tn, t, P.budgets)
    cfg += post_dpl_hook_lines(cfg, kd, type_name=tn)
    cfg += p5_xo_d4_row_shift_hook(cfg, kd, tn, P.types[tn])
    cfg += p5_xo_d4_select_spread_hook(cfg, kd, tn, P.types[tn])
    reviewed_station_recipe = os.environ.get("OT_REVIEWED_STATION_PREPARE")
    if reviewed_station_recipe and os.environ.get("OT_S81_P2_CROP_REVIEW_GUIDES") == "1":
        import p2_review_guides
        cfg += p2_review_guides.install(cfg, kd, tn, t, stage_hook_lines, reviewed_station_recipe,
                                       os.environ["OT_REVIEWED_STATION_PREPARE_SHA256"])
    import gen_rtl as _GRL
    cfg += hop_latch_leaf_lines(kd, zlk_spec, ft=_GRL.ft_hop_lockup(getattr(P, "raw", None), tn))
    cfg += latch_restore_hook_lines(cfg, kd)
    cfg += rst_tree_cfg(P.types[tn])[0]   # TOOL-RESET T2, default on (COORD 506f8ff; clock.rst_tree false / OT_RST_TREE=0 = off)
    cfg += toolplace_lines(cfg=cfg)   # PILOT-TOOLPLACE 11-28; default on 11-29 via kit_wave.toolplace_default (gen env OT_TOOLPLACE=1; last: overrides)
    cfg += toolplace_check_lines(cfg, kd)   # TOOLPLACE-PORTREG-1129: post-DPL port-to-pin-register distance check (advisory)
    cfg += orpatch_lines()     # TOOL-ORPATCH 11-28, opt-in patched-image knobs (OT_GRT_NET_LAYERS, OT_GPL_TD_OVERFLOW)
    cfg += _multivt_cfg(kd)    # TOOL-MULTIVT 11-29, opt-in OT_MULTIVT=lvt|lvt+slvt (LVT/SLVT for STA + resizer; synth stays RVT)
    import router_tech_rules as _RTR; cfg += _RTR.stage(kd, _RTR.setting(tn))   # ROUTER-TECH 12-05 (WING-NM): deck M4.S.5/M5.S.5 PRL rule in the tech LEF; default prl on the S81 column wing kit only, opt-in elsewhere
    import core_ck_delay as _CKD; cfg += _CKD.install(P.types[tn], kd)   # XTAP2 12-05, opt-in hard_cores[].clk_pin_delay (seam hold closed on the clock)
    cfg += orpatch_post_gpl_lines(cfg, kd)   # TOOL-ORPATCH O2 11-29, opt-in OT_EST_NET_LAYERS=1 (last: chains the kit's POST_GLOBAL_PLACE_TCL)
    (kd / "config.mk").write_text("\n".join(cfg) + "\n")
    if macros and hold_ff_margin is not None:
        macro_ff_repair_stage(kd, macros, mlib)
    if os.environ.get("OT_GRT_NONPORT_HOLD", "1") == "1":      # DEFAULT ON for every die (lever 3, 11-18; OT_GRT_NONPORT_HOLD=0 opts out); chained after any macro-FF wrapper written above
        grt_nonport_hold_chain(kd, required=os.environ.get("OT_GRT_NONPORT_HOLD") == "1")
    for f in hook_closure(("face_flops.tcl", "face_flops_release.tcl", "face_keep.tcl", "face_keep_release.tcl", "ft_polarity_local.tcl",
              "clock_taps.tcl", "tap_landing_seam.tcl", "cell_census.tcl", "clock_input_check.tcl", "tap_chain_affinity.tcl", "tap_pair_affinity.tcl", "tap_reset_affinity.tcl", "tap_reset_split.tcl", "reset_chain_hold.tcl", "tap_relay_cohort.tcl", "tap_pair_plan.tcl", "tap_link_final.tcl", "link_delay.tcl", "tap_balance.tcl", "clk_obs_halo.tcl", "reset_taps.tcl", "vclk_corner.tcl", "postcts_gate.tcl", "tt_path_dump.tcl", "core_clock_band.py", "partition_clock_binding.py", "grt_pre.tcl",
              "grt_post.tcl", "cts_post.tcl", "cts_post_report.tcl", "tap_insertion.tcl", "fwdclk_balance.tcl", "leaf_affinity.tcl", "cts_tap_centroid.tcl", "tapbal_grt.tcl", "subtree_balance.tcl", "rck_balance.tcl", "sstn_m5_block.tcl", "pinreg_pad.tcl",
              "pinreg_measure.tcl", "keepout_phys.tcl", "cts_repair_protect.tcl", "pg_connect.tcl", "hold_guard_grt.tcl", "grt_layers.tcl", "pack_check.tcl", "pg_track_truth.tcl", "pg_cell_keepout.tcl", "rc_signal_adjust.tcl", "pg_row_guides.tcl", "obs_gcell_cap.tcl")):
        shutil.copyfile(Path(__file__).with_name(f), kd / f)
        if f == "reset_taps.tcl" and (RT.pipelined(P) or RT.wavefront(P)):
            hook = kd / f
            reset_prefix = f"set rt_leaf_tap {RT.leaf_tap(P, tn)}\n"
            if t.get("reset", {}).get("local_taps_um") or t.get("reset", {}).get("consumer_sites_um"):
                # These are terminal relay sites, not additional clock BTerms.  RESET-KEY 11-19: with frozen reset consumers the
                # clock ports no longer map one to one onto rst_n_t<i>, so every FIRM flop takes the NEAREST reset leaf
                # (flops on a clock tap added after the bind included).
                reset_prefix += "set rt_consumer_taps_um {" + " ".join(
                    f"{{{i} {x:.5f} {y:.5f}}}" for i, (_, x, y) in enumerate(RT.consumer_taps(P, tn))) + "}\n"
            hook.write_text(reset_prefix + hook.read_text())
    import bridge_cts as _BC; _BC.install(kd, tn, os.environ.get("OT_GEN_BRIDGE_CTS"))   # SVC-LO-C 12-25, opt-in: extra clock-tree steps of the five phy_bridge kits
    pgcap_install(kd)          # DRT0255 C3b (OT_PGCAP=1 only): pg_pair_cap.tcl + hook line at the end of grt_pre.tcl
    grt_clock_first_install(kd)   # FLOW-CLKGRT-1121 (OT_GRT_CLOCK_FIRST=1 only): grt_clock_first.tcl + hook line, after pgcap
    lane_pg_trim_install(kd)      # S81 lane-macro kits: PG stripe ends back from the lane faces, before the route hooks run
    if edge_split_ports(P, tn):
        for f in ("clock_edge_split.tcl", "clock_edge_balance.tcl"):
            shutil.copyfile(Path(__file__).with_name(f), kd / f)
        hook = kd / "cts_post.tcl"
        line = "uplevel #0 [list source [file join $cp_dir tap_balance.tcl]]\n"
        body = hook.read_text()
        assert body.count(line) == 1, "cts_post.tcl: tap_balance line"
        hook.write_text(body.replace(line, line + "uplevel #0 [list source [file join $cp_dir clock_edge_balance.tcl]]\n"))
    if htree_cfg(P, tn):
        install_htree(P, tn, t, kd)
    if t.get("port_buf_at_pin", False) is True:
        # PORT-BUF-AT-PIN (S81-SVCRS-3 11-10, COORD ruling): at PRE_DETAIL_PLACE every output port's single BUF / INV
        # driver more than 10 um from its pin is placed on the pin's face before DPL (placement only, 0 cycles, no
        # new cells; a driver already within 10 um is not touched).  IRG hslice form route 532125bc -> 6878dbfe44:
        # 47 ko_key port slews (worst 502 ps, limit 260; repair_design added 0) -> 0.  OPT-IN per plan type
        # ("port_buf_at_pin": true): on signed S81 types it would move 332-2183 drivers by up to 57 um (dry run 11-10),
        # placement churn on kits that close at the 2 fF IO load.  Appended right after the base hook.
        shutil.copyfile(Path(__file__).resolve().parents[2] / "physical" / "common_flow" / "port_buf_at_pin.tcl",
                        kd / "port_buf_at_pin.tcl")
        with (kd / "face_flops_release.tcl").open("a") as f:
            f.write(PORT_BUF_AT_PIN_LINE)
    import port_delay_cells as PORT_DELAY; PORT_DELAY.install(kd, tn, t["module"], os.environ.get("OT_GEN_PORT_DELAY_CELLS"))   # S81-STREET 12-25, opt-in: hold cells by construction at street ports
    if t.get("repair_macro_clear", False) is True:
        # C-REPAIR-BUF-OVER-MACRO (KV-INT-R3/FIRM 11-27): repair_design repeaters inside hard macros / hard placement blockages go to the
        # cheapest exit of that rectangle right before DPL (placement only, 0 cycles, no cells added or edited).  KV pc / pc_v1 / pc_v3: DPL
        # max displacement 225-258 um from those repeaters.  OPT-IN per plan type ("repair_macro_clear": true); absent = kit byte-identical.
        shutil.copyfile(Path(__file__).resolve().parents[2] / "physical" / "common_flow" / "repair_macro_clear.tcl",
                        kd / "repair_macro_clear.tcl")
        with (kd / "face_flops_release.tcl").open("a") as f:
            f.write(REPAIR_MACRO_CLEAR_LINE)
    islands = die_islands_tcl(P, tn)
    if islands:
        (kd / "die_islands.tcl").write_text(islands)
        hook = kd / "face_flops.tcl"
        hook.write_text("source /work/die_islands.tcl\n" + hook.read_text())
    rs_pre, rs_post, rs_rel = reserved_sites_tcl(P, tn)
    if rs_pre:
        (kd / "reserved_sites.tcl").write_text(rs_pre)
        hook = kd / "face_flops.tcl"
        hook.write_text("source /work/reserved_sites.tcl\n" + hook.read_text())
    if t.get("clock", {}).get("landing_contract"):
        import landing_contract as LC
        (kd / "landing_contract.json").write_text(json.dumps(landing_contract_metadata(P, tn), indent=1) + "\n")
        # kit-rtl wrappers declare bound-only one-bit pins as [0:0] vectors -> BTerm "<port>[0]" (KV-022)
        bit0 = LC.bit0_ports((kd / "rtl" / f"{t['module']}.sv").read_text()) if plain_rings else frozenset()
        (kd / "landing_exports.tcl").write_text(LC.export_tcl(P, tn, bit0))
        (kd / "landing_export_check.tcl").write_text(LC.export_check_tcl(P, tn, bit0))  # sourced by cts_post.tcl
        fel = LC.export_leaf_rows(P, tn, bit0)
        if fel:
            # KV-SENDER-SKEW clock.fwd_export.<T>.from = leaf: export buffers onto their ring's launch leaf at POST_CTS,
            # before the first balance pass and again after leaf_affinity (absent key = kit unchanged)
            (kd / "fwd_export_leaf.txt").write_text("\n".join(fel) + "\n")
            shutil.copyfile(Path(__file__).with_name("fwd_export_leaf.tcl"), kd / "fwd_export_leaf.tcl")
            hook = kd / "cts_post.tcl"
            body = hook.read_text()
            a1, a2 = "# DIE-CORETAP-1119 (FABLE-CLOSURE lever 1, kit side)", "leaf_affinity.tcl]] }\n"
            assert body.count(a1) == 1 and body.count(a2) == 1, "cts_post.tcl: fwd_export leaf anchors"
            hook.write_text(body.replace(a1, LC.FWD_LEAF_HOOK + a1).replace(a2, a2 + LC.FWD_LEAF_AGAIN))
        hook = kd / "clock_taps.tcl"
        hook.write_text(hook.read_text() + "\nsource /work/landing_exports.tcl\n")
        import landing_place as LP
        (kd / "landing_placement.tcl").write_text(LP.tcl(P, tn, macro_moves))
        selector_check = LP.native_stage_selector_check_tcl(t)
        if selector_check:
            # Use the existing post-synth gate artifact so its update cannot
            # invalidate the paid synth fingerprint or alter the stock runner.
            checker = Path(__file__).with_name("native_stage_selector_check.tcl").read_text()
            port_gate = kd / "port_bind_gate.py"
            body = port_gate.read_text()
            marker = "_NATIVE_STAGE_SELECTOR_TCL = None"
            if body.count(marker) != 1:
                raise ValueError("port_bind native selector payload marker missing")
            port_gate.write_text(body.replace(marker, "_NATIVE_STAGE_SELECTOR_TCL = " + repr(checker + "\n" + selector_check)))
        hook = kd / "face_flops.tcl"
        hook.write_text(hook.read_text() + "\n" + LANDING_PLACEMENT_HOOK + "\n")
        # The new cells are packed to actual nonoverlapping rows/sites. Keep
        # them FIRM through DPL; their bands are a timing/reach contract.
        hook = kd / "face_flops_release.tcl"
        hook.write_text(hook.read_text() + """
# CLAND-REFIRM-SITE (FRK-DPL 12-03, kv3_pc__cl5a95b461 / hub_C DPL-0033 "Site aligned check failed (1)"): a landing flop a
# later pass moved (a plan relay_sites row, then stage_balance.tcl: exact balance coordinates, status PLACED for DPL) is no
# longer a packed seat; re-FIRMing it there froze it off the site grid.  Only a cell on a row site, in the row's
# orientation, is re-FIRMed; any other stays PLACED and DPL seats it.
set cland_rows [dict create]
foreach cland_r [$ff_blk getRows] {
 lassign [$cland_r getOrigin] cland_rx cland_ry
 dict lappend cland_rows $cland_ry [list $cland_rx [$cland_r getSiteCount] [$cland_r getSpacing] [$cland_r getOrient]]
}
proc ot_cland_on_site {rows i} {
 set b [$i getBBox]; set x [$b xMin]; set y [$b yMin]
 if {![dict exists $rows $y]} { return 0 }
 foreach row [dict get $rows $y] {
  lassign $row x0 n dx o
  if {$x >= $x0 && $x < $x0 + $n * $dx && ($x - $x0) % $dx == 0} {
   set want [expr {$o in {R0 MY} ? {R0 MY} : {MX R180}}]
   return [expr {[$i getOrient] in $want}]
  }
 }
 return 0
}
set cland_refirm 0; set cland_offsite 0
set cland_fh [open $::env(RESULTS_DIR)/ot_face_flops.txt r]
foreach cland_line [split [read $cland_fh] "\n"] {
 set cland_fields [split $cland_line "\t"]
 if {![string match "cland:*" [lindex $cland_fields 1]]} continue
 set cland_i [$ff_blk findInst [lindex $cland_fields 0]]
 if {$cland_i eq "NULL"} { error "OT_CLAND placed instance disappeared before DPL" }
 if {![ot_cland_on_site $cland_rows $cland_i]} {
  $cland_i setPlacementStatus PLACED; incr cland_offsite
  if {$cland_offsite <= 8} { puts "OT_CLAND_OFFSITE [$cland_i getName] moved off its site by a later pass: left PLACED for DPL" }
  continue
 }
 $cland_i setPlacementStatus FIRM; incr cland_refirm
}
close $cland_fh
if {$cland_offsite} { puts "OT_CLAND left $cland_offsite off-site cells PLACED for DPL" }
puts "OT_CLAND preserved $cland_refirm legally packed cells FIRM through DPL"
""" + CLAND_RELEASE_GROWN_TCL)
    # CODEX-PICKUP-KV 11-01 (KV HHP joint event): plan relay_sites keys naming EXISTING clock-landing ring flops
    # (u_cland_*) are placed after the landing placement hook, which would otherwise pack them back into the band
    if t.get("relay_sites"):
        import kit_istations
        post = kit_istations.relay_sites_post_tcl(tn, t)
        if post:
            hook = kd / "face_flops.tcl"
            hook.write_text(hook.read_text() + "\n" + post + "\n")
    if rs_post:
        # after the landing placement hook: the rings are FIRM in their banks before the bank becomes a GPL blockage
        (kd / "reserved_banks.tcl").write_text(rs_post)
        (kd / "reserved_banks_release.tcl").write_text(rs_rel)
        hook = kd / "face_flops.tcl"
        hook.write_text(hook.read_text() + "\nsource /work/reserved_banks.tcl\n")
        hook = kd / "face_flops_release.tcl"
        hook.write_text("source /work/reserved_banks_release.tcl\n" + hook.read_text())
    # QC-GLUE 11-25 (QC-ALLFIX): opt-in plan key logic_cluster_rects_um -> odb region/group, last in PRE_GLOBAL_PLACE
    import logic_cluster
    import gpl_td     # C-GPL-TD-INFLATION 11-26 (CLASS-OWNERS-B): opt-in top-level plan key gpl_td (absent = unchanged kit)
    lc_tcl = logic_cluster.tcl(P, tn, no_core_rows=[(domain[0], domain[3]) for domain in phy_doms], firm_small=gpl_td.firm_small(P.raw, tn))
    if lc_tcl:
        (kd / "logic_cluster.tcl").write_text(lc_tcl)
        hook = kd / "face_flops.tcl"
        hook.write_text(hook.read_text() + "\nsource /work/logic_cluster.tcl\n")
    if t.get("receive_ring_depth") is not None:
        import receive_ring_depth
        rx_tcl = receive_ring_depth.tcl(P, tn, no_core_rows=[(domain[0], domain[3]) for domain in phy_doms])
        (kd / "receive_ring_depth.tcl").write_text(rx_tcl)
        hook = kd / "face_flops.tcl"
        hook.write_text(hook.read_text() + "\nsource /work/receive_ring_depth.tcl\n")
    gpl_td.apply(kd, P.raw, tn)    # after the cluster hook: timing-driven trigger wrapper + cell growth gate (gpl_td.tcl)
    if t.get("rck_band"):
        # S81-RCK-3 (COORD 09:41 class form): first-stage capture flops of the PHY receiver FIRM under its PG region;
        # face_flops_release.tcl releases them (ot_face_flops.txt rows tagged RCKB) for DPL
        shutil.copyfile(Path(__file__).with_name("rck_band.tcl"), kd / "rck_band.tcl")
        hook = kd / "face_flops.tcl"
        hook.write_text(hook.read_text() + "\n" + RCK_BAND_HOOK + "\n")
    if t.get("rck_island"):
        # PLAN-READERS-1 11-14 (type key rck_island): the recovered-clock logic in ONE placement fence for GPL (serdes_lanes.tcl cfg
        # key islands, sourced after the RCK band), released before DPL (serdes_lanes_release.tcl from face_flops_release.tcl)
        import rck_island as _RI
        (kd / "serdes_lanes_cfg.tcl").write_text(_RI.cfg_tcl(P, tn))
        for f in ("serdes_lanes.tcl", "serdes_lanes_release.tcl"):
            shutil.copyfile(Path(__file__).with_name(f), kd / f)
        hook = kd / "face_flops.tcl"
        hook.write_text(hook.read_text() + "\nuplevel #0 {source /work/serdes_lanes.tcl}\n")
        hook = kd / "face_flops_release.tcl"
        hook.write_text(hook.read_text() + "\nuplevel #0 {source /work/serdes_lanes_release.tcl}\n")
    if rck_early_exports(P, tn):
        shutil.copyfile(Path(__file__).with_name("rck_early_report.tcl"), kd / "rck_early_report.tcl")
    bump_out = pad_bumps(P, tn, root=root)       # PAD-IN-DIRECT-1 11-17: output AND input macro_pin pads
    if bump_out:
        # S81-PMATX-DT 11-09 (DIE-S81-85, serdes__t14 a11 G2 u_ptx -> io_pma_tx -249 ps): a macro_pin output pad's die pin
        # IS the macro pin (0 um), but ORFS buffer_ports put its port buffer outside the PMA stack (~270 um down + back,
        # 15 buffers).  dont_touch on those nets at PRE_GLOBAL_PLACE (before buffer_ports / repair_design): no cell, no
        # pin cycle.  Line-side analog pads only (pad_bumps); fails closed when no such net is found.
        (kd / "pad_bump_dt.tcl").write_text(pad_bump_dt_tcl(bump_out))
        hook = kd / "face_flops.tcl"
        hook.write_text("source /work/pad_bump_dt.tcl\n" + hook.read_text())
        # PAD-ABUT-WIRE-1 11-17: a pad net whose die pin lies on the macro pin gets no wire from detail route, and the ORFS
        # route stage then stops with "Design has unrouted nets" (serdes__t13: 0 violations, then that error on 1089 pad nets).
        # POST_DETAIL_ROUTE gives each such net its pin-to-pin segment.  A kit that already has a POST_DETAIL_ROUTE hook
        # sources this one first through a chain file.
        shutil.copyfile(Path(__file__).with_name("pad_abut_wire.tcl"), kd / "pad_abut_wire.tcl")
        mk = (kd / "config.mk").read_text()
        (kd / "config.mk").write_text(pad_abut_wire_config(mk, kd))
        # PAD-ABUT-STRIP-1: OpenRCX stops (ODB-0420) on that same metal inside the macro pin; strip it before final_report
        shutil.copyfile(Path(__file__).with_name("pad_abut_strip.tcl"), kd / "pad_abut_strip.tcl")
        (kd / "config.mk").write_text(pad_abut_strip_config((kd / "config.mk").read_text(), kd))
    if t.get("hard_cores") and os.environ.get("OT_SEAM_TIP_FINAL") == "1":
        # SEAM-TIP-FINAL (OFF by default: the cut re-creates tech-LEF M5 corner-spacing violations on hd_host_e, 15 of 15): the macro-seam patch tips are cut after the final detail route (no route step may follow it)
        for _f in ("seam_tip_final.tcl", "clk_freeze.tcl"):
            shutil.copyfile(Path(__file__).with_name(_f), kd / _f)
        (kd / "config.mk").write_text(seam_tip_config((kd / "config.mk").read_text(), kd))
        # ABUT-NET (S81-COL-SEAMPAD 12-03): nets connected by abutting hard-core pins are dont_touch from PRE_GLOBAL_PLACE on
        # (no port buffer, hold pad, repair or ECO cell may split them); derived from pin geometry in the placed DB.
        # abut_nets.tcl itself is staged by kit_common_files above
        hook = kd / "face_flops.tcl"
        if hook.is_file():
            hook.write_text("source /work/abut_nets.tcl\nuplevel #0 {ot_abut_dont_touch pre_gpl}\n" + hook.read_text())
    if t.get("chain_even"):
        # S81-RCK-4 11-07: register chains get equal hops after GPL, LAST in the release hook (before DPL); no netlist change
        shutil.copyfile(Path(__file__).with_name("chain_even.tcl"), kd / "chain_even.tcl")
        (kd / "chain_even_cfg.tcl").write_text(chain_even_cfg(t["chain_even"]))
        hook = kd / "face_flops_release.tcl"
        hook.write_text(hook.read_text() + "\n" + CHAIN_EVEN_HOOK + "\n")
    elif P.budgets.get("r_reach_even", False):
        # R-REACH-5: default bin -> pad chains (only chains with a hop over the reach move; no netlist change)
        shutil.copyfile(Path(__file__).with_name("chain_even.tcl"), kd / "chain_even.tcl")
        (kd / "chain_even_cfg.tcl").write_text(reach_even_cfg())
        hook = kd / "face_flops_release.tcl"
        hook.write_text(hook.read_text() + "\n# R-REACH-5: zero-logic bin -> pad chains re-spaced when over the reach\n"
                        + CHAIN_EVEN_HOOK + "\n")
    dly_mode = dly_spread_mode(P.budgets, tn)
    if "dly_latch_sites" in t and not dly_mode:
        raise ValueError(f"type {tn}: dly_latch_sites requires DLY spread")
    if dly_mode:
        # DLY-SPREAD (FABLE-GENBUG G8, brief 4.3): every generated zero-logic register pipe without a plan site (ot_dp_dly u_d<N>
        # transport pipes, ot_pl_pad) is spread on driver -> load centroid after GPL, LAST in the release hook (after chain_even);
        # stage identity by connectivity, fails closed when a chain keeps a hop over 1.5 x its ideal hop (OT_DLY_SPREAD=warn)
        shutil.copyfile(Path(__file__).with_name("dly_spread.tcl"), kd / "dly_spread.tcl")
        hook = kd / "face_flops_release.tcl"
        hook.write_text(hook.read_text() + "\n" + DLY_SPREAD_HOOK + "\n")
        if "dly_latch_sites" in t:
            import dly_latch_sites
            dly_latch_sites.install(kd, t, tn, dly_mode, dlk_cfg)
        # MACRO-CROSS (QC-CB-GEN-1115, FABLE-PD-QC-1115 L3): advisory count of 2-pin nets > 300 um over a macro, after the spread
        shutil.copyfile(Path(__file__).with_name("macro_cross_check.tcl"), kd / "macro_cross_check.tcl")
        hook.write_text(hook.read_text() + MACRO_CROSS_HOOK + "\n")
        if dly_mode == "warn":
            # list form: the listed types keep the stage-shortfall chains they have (plan item) as a log line, not a stop
            mk = (kd / "config.mk").read_text()
            (kd / "config.mk").write_text(mk.rstrip("\n") + "\nexport OT_DLY_SPREAD = warn\n")
        st_um = dly_spread_station_um(P.budgets, tn)
        if st_um:
            mk = (kd / "config.mk").read_text()
            (kd / "config.mk").write_text(mk.rstrip("\n") + f"\nexport OT_DLY_SPREAD_STATION_UM = {st_um:g}\n")
    if hdly_seat_on(P.budgets, tn):
        # HDLY-SEAT: pads of every u_hdly_ chain at their capture flop after GPL, before DPL (default off)
        shutil.copyfile(Path(__file__).with_name("hdly_pad_seat.tcl"), kd / "hdly_pad_seat.tcl")
        hook = kd / "face_flops_release.tcl"
        hook.write_text(hook.read_text() + "\n# HDLY-SEAT (budgets.r_hdly_seat)\nsource /work/hdly_pad_seat.tcl\n")
        mk = (kd / "config.mk").read_text()
        (kd / "config.mk").write_text(mk.rstrip("\n") + "\nexport OT_HDLY_SEAT = 1\n")
    if core_input_place(P.raw, tn):
        for f_ in ("core_input_anchor.tcl", "core_input_chain.tcl", "place_wire_ratio.tcl", "core_input_q_reseat.tcl"):
            shutil.copyfile(Path(__file__).with_name(f_), kd / f_)
        with (kd / "latch_restore_post_resize.tcl").open("a") as f_:
            f_.write("source /work/core_input_q_reseat.tcl\n")
        with (kd / "face_flops.tcl").open("a") as f_:
            f_.write(core_input_direct_anchor(P.raw, tn))
            f_.write(CORE_INPUT_PLACE_ANCHOR)
        # the chain spread runs at PRE_RESIZE (after GPL, before repair_design buffers the new hops; pilot8 at
        # PRE_DETAIL_PLACE left 485 ps BUFx3 stages): appended to the kit's PRE_RESIZE hook (the PLACE-NOCONVERGE gate
        # runs first and may stop the run), or the hook itself when the kit has none
        mk = (kd / "config.mk").read_text()
        m_ = re.search(r"^export PRE_RESIZE_TCL = /work/(\S+)\s*$", mk, re.M)
        if m_ and (kd / m_.group(1)).is_file():
            with (kd / m_.group(1)).open("a") as f_:
                f_.write(CORE_INPUT_PLACE_CHAIN)
        elif m_:
            raise ValueError(f"core_input_place: PRE_RESIZE_TCL {m_.group(1)} is not a kit file")
        else:
            (kd / "config.mk").write_text(mk.rstrip("\n") + "\nexport PRE_RESIZE_TCL = /work/core_input_chain.tcl\n")
    elif core_input_latch_anchor(P.raw, tn):
        # latch-only anchor (no pipe registers): the NK anchor pass is the whole hook; no chain spread / Q reseat
        shutil.copyfile(Path(__file__).with_name("core_input_anchor.tcl"), kd / "core_input_anchor.tcl")
        with (kd / "face_flops.tcl").open("a") as f_:
            f_.write(core_input_direct_anchor(P.raw, tn))
            f_.write(CORE_INPUT_PLACE_ANCHOR)
    if r8_core_seat_on(P.budgets, tn):
        # R8-CORE-SEAT (budgets.r_r8_core_seat): the pass lives in core_input_chain.tcl (PRE_RESIZE, after GPL, before
        # repair_design buffers the new hops); a kit without the core-input hooks gets the file and the same PRE_RESIZE hook
        if not (kd / "core_input_chain.tcl").is_file():
            for f_ in ("core_input_chain.tcl", "place_wire_ratio.tcl"):
                shutil.copyfile(Path(__file__).with_name(f_), kd / f_)
            mk = (kd / "config.mk").read_text()
            m_ = re.search(r"^export PRE_RESIZE_TCL = /work/(\S+)\s*$", mk, re.M)
            if m_ and (kd / m_.group(1)).is_file():
                with (kd / m_.group(1)).open("a") as f_:
                    f_.write(CORE_INPUT_PLACE_CHAIN)
            elif m_:
                raise ValueError(f"r_r8_core_seat: PRE_RESIZE_TCL {m_.group(1)} is not a kit file")
            else:
                (kd / "config.mk").write_text(mk.rstrip("\n") + "\nexport PRE_RESIZE_TCL = /work/core_input_chain.tcl\n")
        mk = (kd / "config.mk").read_text()
        (kd / "config.mk").write_text(mk.rstrip("\n") + "\nexport OT_R8_CORE_SEAT = 1\n")
    tail_copy_place(kd)
    pad_chain_site_place(kd, cap_um=pad_chain_pitch_cap_um(P.budgets))
    macro_port_chain_place(kd, t, macros)
    if core_link_pipe_place(P.raw, tn):
        shutil.copyfile(Path(__file__).with_name("lp_even.tcl"), kd / "lp_even.tcl")
        mk = (kd / "config.mk").read_text()
        m_ = re.search(r"^export PRE_RESIZE_TCL = /work/(\S+)\s*$", mk, re.M)
        if m_ and (kd / m_.group(1)).is_file():
            with (kd / m_.group(1)).open("a") as f_:
                f_.write(LP_EVEN_HOOK)
        elif m_:
            raise ValueError(f"core_link_pipe_place: PRE_RESIZE_TCL {m_.group(1)} is not a kit file")
        else:
            (kd / "config.mk").write_text(mk.rstrip("\n") + "\nexport PRE_RESIZE_TCL = /work/lp_even.tcl\n")
    if t.get("reset_relay_full"):
        reset_relay_full(kd / "rtl")
    install_reset_chain_spread(kd, t)
    install_stage_balance(kd)   # TOOL-STAGEBAL: default move for kit-wave kits (COORD 506f8ff); OT_STAGEBAL=0|off|report|move
    install_cone_pull(kd)       # TOOL-CONEPULL (PLACE-F): default move for kit-wave kits; OT_CONEPULL=0|off|report|move
    install_stn_reach(kd)   # TOOLPLACE-BOUNDED 11-29: hop-length check; OT_TOOLPLACE_BOUND_UM projects (after the stage balancer)
    install_tap_assign(kd)      # TOOL-TAPASSIGN 11-28, opt-in gen env OT_TAP_ASSIGN=report|apply
    if "frame_data_reseat" in t:
        import frame_reseat
        frame_reseat.install(kd, tn, t)
    # MASTER PLAN 12.7c (opt-in --master-slice DIR): the type's slice -> master_slice.json/.tcl, sourced at
    # PRE_GLOBAL_PLACE (face_flops.tcl: after io placement, before GPL); refused without a slice once required
    import master_slice as MS
    ms = MS.kit_apply(kd, tn, [w, h], master_slice, P.raw, trial, kind="partition", gpl_hook=kd / "face_flops.tcl")
    stages = t.get("reset", {}).get("physical_stages", [])
    if stages:
        import fup_reset_groups as FGR
        for stage in stages:
            re.compile(stage["selector"])
            x, y = stage["xy_um"]
            if not (0 <= x <= w and 0 <= y <= h):
                raise ValueError(f"{tn}: private reset stage outside outline")
        # Preserve independent first stages through synthesis. The source module
        # itself carries keep_hierarchy; missing source attributes fail closed.
        text = "\n".join((kd / "rtl" / Path(f).name).read_text() for f in rtl_files)
        for module in t.get("reset", {}).get("keep_modules", []):
            pattern = r"\(\*[^*]*\bkeep_hierarchy\b[^*]*\*\)\s*module\s+" + re.escape(module) + r"\b"
            if not re.search(pattern, text):
                raise ValueError(f"{tn}: private reset module {module} lacks keep_hierarchy source")
        manifest = dict(type=tn, anchors=[[s["selector"], *s["xy_um"]] for s in stages])
        (kd / "reset_physical_stages.json").write_text(json.dumps(manifest, indent=1) + "\n")
        (kd / "reset_physical_stages.tcl").write_text(FGR.tcl(manifest))
        (kd / "reset_physical_stages_release.tcl").write_text(FGR.tcl(manifest, True))
        with (kd / "face_flops.tcl").open("a") as f:
            f.write("\nsource /work/reset_physical_stages.tcl\n")
        with (kd / "face_flops_release.tcl").open("a") as f:
            f.write("\nsource /work/reset_physical_stages_release.tcl\n")
    if os.environ.get("OT_S81_VPW_BANK") == "1":
        # Strip form B: physical bank-end clustering only; RTL and cycles come from the bound XR source.
        import s81_vpw_bank
        s81_vpw_bank.install(kd)
    if region_guide:
        # FLOW-23 (COORD 11-02 23:0x, GEOM-111 class D, opt-in gen phys --region-guide TYPE=SPEC): soft GPL region
        # guides per failing r2r bit slice (tools/die_plan/region_guide.py plan of the kit's last AUTO-GEOM), sourced
        # LAST in face_flops.tcl, released at the end of face_flops_release.tcl (before DPL); no spec = kit unchanged.
        import region_guide as RG
        RG.install(kd, json.loads(Path(region_guide).read_text()), outline=(w, h),
                   src=dict(file=str(region_guide), sha256=_hashlib.sha256(Path(region_guide).read_bytes()).hexdigest()))
    if any(row.get("kind") == "fixed" for row in t.get("place_regions", [])):
        import place_fixed_sites
        place_fixed_sites.install(kd, t["place_regions"])
    if rc_cal:
        import core_flow   # FLOW-RC-1: fail-closed per-class (signal + clock) RC calibration guard
        core_flow.install_rc(kd, Path(__file__).with_name(RC_CAL_FILE))
        rc_wire_cal_install(kd, P.name)
    if t.get("clock", {}).get("scalar_hold_pads"):
        import scalar_hold_pads
        with (kd / "config.mk").open("a") as config:
            if any("POST_DETAIL_PLACE_TCL" in line for line in (kd / "config.mk").read_text().splitlines()):
                raise ValueError(f"{tn}: scalar hold pads conflict with the post-detail-place hook")
            for line in scalar_hold_pads.install(P, tn, kd):
                config.write(line + "\n")
    install_loop_strip(kd, P.name)      # KVT-LOOPSTRIP: LAST release-hook step, after every pass that moves cells
    (kd / "clock_binding.json").write_text(json.dumps(dict(type=tn, insertion_ps=dict(tt=ib["tt"], ff=ib["ff"]),
                                                           insertion_tol_ps=ib["tol"], basis=ib["basis"],
                                                           parent_early_tap_ps=ib["early_tap_ps"],
                                                           **({"htree": dict(feed_pin=htree_cfg(P, tn)["feed_pin"],
                                                                             trunk_ps=dict(tt=htree_cfg(P, tn)["trunk_tt_ps"],
                                                                                           ff=htree_cfg(P, tn)["trunk_ff_ps"]),
                                                                             ff_basis=htree_cfg(P, tn)["trunk_ff_basis"],
                                                                             tap_target_ps=dict(tt=ib["tap_tt"], ff=ib["tap_ff"]))}
                                                              if htree_cfg(P, tn) else {}),
                                                           rule="METHODOLOGY 9.7 / BRIEFING 5e; FLOW 2026-10-25"),
                                                      indent=1) + "\n")
    if _density(t):
        shutil.copyfile(Path(__file__).with_name("tap_balance_grt.tcl"), kd / "tap_balance_grt.tcl")
    if forest:
        shutil.copyfile(Path(__file__).with_name("forest_recluster.tcl"), kd / "forest_recluster.tcl")
    # KV-G3 10-24: FIRM plan internal stations / plan-cell sites of a bound kit (kit_istations.py next to its RTL)
    ist = []
    if t.get('realize_internal_stations'):
        ist = [Path(f).parent / (t['module'] + '.istations.tcl') for f in rtl_files[:1]
               if (Path(f).parent / (t['module'] + '.istations.tcl')).is_file()]
        if not ist:
            raise ValueError(f'{tn}: realized source lacks its exact station placement sidecar')
    if not ist:
        ist = [Path(f).parent / "istations.tcl" for f in rtl_files[:1] if (Path(f).parent / "istations.tcl").is_file()]
    relay_type = t
    if tn == "coll_s" and os.environ.get("OT_COLLS_RX_STABLE") == "1":
        ist = colls_rx_istations_guard(tn, t, ist)
        import colls_rx_stable_sites
        relay_type = colls_rx_stable_sites.install(kd, t)
    if ist:
        shutil.copyfile(ist[0], kd / "istations.tcl")
        if t.get('realize_internal_stations'):
            # The exported exact kit RTL is later rebound from rtl/. Preserve
            # its per-module placement sidecar across that export boundary.
            shutil.copyfile(ist[0], kd / 'rtl' / (t['module'] + '.istations.tcl'))
    elif t.get("relay_sites") or t.get("relay_rank_sites"):
        # DIE-KV-60 11-01: plan relay_sites on a bound kit without a native station sidecar (KV hard PHY wrappers)
        import kit_istations
        (kd / "istations.tcl").write_text(kit_istations.relay_sites_only_tcl(tn, relay_type))
    # TOOL-LECGUIDE: the kit-rtl steps' LEC guidance (kit_istations station chains, scope = bound module) rides into the
    # kit next to istations.tcl; each step's records replace that step's earlier ones (never duplicated)
    for f in rtl_files[:1]:
        src_g = Path(f).parent / "lec_guidance.jsonl"
        if src_g.is_file() and src_g.resolve() != (kd / "lec_guidance.jsonl").resolve():
            import lec_guidance
            lec_guidance.import_steps(src_g, kd / "lec_guidance.jsonl")
    if rls_rec is not None:
        _RLS.install(kd, rls_rec)     # REG-LEAF-SPLIT: copy sites into istations.tcl + kd/reg_leaf_split.json
    if "lane_pad_fork" in t:
        import lane_pad_fork
        lane_pad_fork.apply(kd, t)
    # OWNER RESET RULE 10-24 (tools/die_plan/reset_tree.py): FIRM sites of the reset entry stage + synchronous relay
    # tree.  kit_rsync writes reset_tree.tcl next to bound kit RTL; a gen_rtl kit of a pipelined plan gets it from the
    # plan (the same tree gen_rtl emitted).
    rtt = [Path(f).parent / "reset_tree.tcl" for f in rtl_files[:1] if (Path(f).parent / "reset_tree.tcl").is_file()]
    import reset_tree as RT
    live_boot_placement = t.get("reset", {}).get("source_live_bootstrap_placement", False)
    if native_reset and live_boot_placement:
        raise ValueError(f"{tn}: source-live omission cannot change captured native reset authority")
    if native_reset:
        # Captured native authority survives isolated plans without a die-level
        # reset solver configuration. Never fall back to a re-solved graph.
        (kd / "reset_tree.tcl").write_text(RT.tcl_text(native_reset["tree"],
            native_paths=native_reset["native_paths"],
            native_nodes=native_reset["physical_nodes"],
            native_sites=native_reset["placement_sites"]))
    elif rtt and not live_boot_placement:
        (kd / "reset_tree.tcl").write_text(RT.project_core_paths(rtt[0].read_text(),
            t.get("hard_cores", []) + t.get("contents", [])))
    elif RT.delivered(P) and not t.get("hard"):
        reset_model = RT.for_type(P, tn)
        unused_bootstrap = []
        if live_boot_placement:
            wrappers = []
            for f in rtl_files:
                text = Path(f).read_text()
                clean = re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.S)
                if re.search(r"\bmodule\s+" + re.escape(t['module']) + r"\b", clean):
                    wrappers.append((Path(f), text))
            if len(wrappers) != 1 or native_reset:
                raise ValueError(f'{tn}: source-live reset placement needs one literal top wrapper')
            audit = RT.unused_bootstrap_placements(RT.start_relays(reset_model), wrappers[0][1], t['module'])
            audit['wrapper'] = str(wrappers[0][0])
            (kd / 'reset_source_live_inventory.json').write_text(json.dumps(audit, indent=1) + '\n')
            unused_bootstrap = audit['omitted']
        (kd / "reset_tree.tcl").write_text(RT.tcl_text(reset_model,
            unused_bootstrap=unused_bootstrap))
    # RAW-TAP-HOLD (C1o, opt-in reset.raw_tap_hold): hold pads on the raw START taps, whichever branch wrote the tree
    _raw_hold = raw_tap_hold_pinned(RT, P, tn)
    if _raw_hold and (kd / "reset_tree.tcl").is_file():
        with open(kd / "reset_tree.tcl", "a") as fh:
            fh.write(RT.raw_tap_hold_tcl(_raw_hold, RT.raw_tap_hold_taps(P)))
    # AUTOBUILD-PIPE-5 10-31 (DIE-KV-50 kv3_phy, COORD 04:4x): a hard wrapper (gen phys --hard-wrappers) is a hard
    # partition of the die reset wavefront (reset_tree.wf_solve: leaf, raw delivered reset at reset.tap_um, depth
    # reset.depth); its bound RTL carries its own reset form, so the kit gets no generated reset tree (no file).
    import reset_tree as _RTD
    if _RTD.relay_driver(P, tn):
        shutil.copyfile(Path(__file__).with_name("reset_pair_place.tcl"), kd / "reset_pair_place.tcl")
    if macros:     # S81-P8 10-23: soft relay stations on their source-sink lines (relay_mid.tcl, after face_flops)
        shutil.copyfile(Path(__file__).with_name("relay_mid.tcl"), kd / "relay_mid.tcl")
        write_relay_polylines(P, tn, kd)
        if _gutter_block_um(P.budgets, tn):     # S81-TYPES-5 11-07 NARROW-GUTTER class (opt-in)
            shutil.copyfile(Path(__file__).with_name("gutter_block.tcl"), kd / "gutter_block.tcl")
            shutil.copyfile(Path(__file__).with_name("gutter_release.tcl"), kd / "gutter_release.tcl")
        # DIE-HEAD-69 11-05 (COORD ruling (1), hd_tile flt_q): core-output landing flops at their pins (core_out_land.tcl)
        shutil.copyfile(Path(__file__).with_name("core_out_land.tcl"), kd / "core_out_land.tcl")
    # R3: ft station table for face_flops.tcl: slot, stations, in face (route leg order), optional regs_um sites
    ft = ["# slot stations in_face out_face [x y ...]  (GENERATED; type frame um)"]
    for s_ in t.get("ft_slots", []):
        regs = " ".join(f"{_um(x)} {_um(y)}" for x, y in s_.get("regs_um", []))
        ft.append(f"{s_['name']} {int(s_.get('stations', 1)) + S.built_station_extra(P.raw, tn, s_['name'])} {s_.get('in_face', 'W')} {s_.get('out_face', 'E')} "
                  f"{regs}".rstrip())
    (kd / "ft_stations.txt").write_text("\n".join(ft) + "\n")
    from ft_bit_sites import table as ft_bit_sites_table
    # TYPE-SAFE-2 11-06 (OWNER 18:5x, COORD 19:2x (4a)): gen-time ft station spread (ft_spread.py docstring): a slot
    # with station points but no per-bit sites gets a bit column across its bundle at each planned station instead of
    # the ff_put_near clump; stations, hops, RTL and LEC unchanged.  Default on; partition_types.<t>.ft_spread false
    # = the plan sites only.  ft_track_use.json: advisory track-use report (never a gate).
    import ft_spread
    try:
        ft_kit_slots, ft_spread_ledger = ft_spread.spread_type(P, tn, t)
    except Exception as ex:                  # the spread is a form improvement, never a gen failure: plan sites only
        ft_kit_slots = list(t.get("ft_slots", []) or [])
        ft_spread_ledger = [dict(form="clump", reason=f"ft_spread error {type(ex).__name__}: {ex}")]
        print(f"[gen] {tn}: FT_SPREAD ADVISORY {type(ex).__name__}: {ex} (plan sites only)")
    # LEAF-FTSTRIP 12-05: partition_types.<t>.ft_band = {width_um, sides, slots}: ft register banks on a rail in a core-free perimeter
    # band (ft_band.py docstring).  Default OFF (key absent = this block does nothing); a slot that cannot be banded keeps its form.
    if t.get("ft_band"):
        import ft_band
        try:
            ft_kit_slots, ft_band_ledger = ft_band.band_type(P, tn, t, slots=ft_kit_slots)
            (kd / "ft_band.json").write_text(json.dumps(dict(type=tn, cfg=t["ft_band"], slots=ft_band_ledger), indent=1) + "\n")
            print(f"[gen] {tn}: FT_BAND {sum(1 for r in ft_band_ledger if r.get(form) == band)} of {len(ft_band_ledger)} slots banded")
        except Exception as ex:               # advisory form: plan / spread sites stay
            print(f"[gen] {tn}: FT_BAND ADVISORY {type(ex).__name__}: {ex} (spread sites kept)")
    # FIX-S81-VPW 11-17 (FABLE-CLOSURE-STRATEGY lever 6.2): explicit sites on the kit core site/row grid by construction
    from ft_bit_sites import snap_slots as ft_bit_sites_snap
    # FT-SITE-SNAP / FT-SITE-OFFCORE (S81-OWN-LEAF 11-24): clamp into CORE_AREA rows, colliding bits -> nearest free site
    from ft_bit_sites import type_blocks as ft_type_blocks
    _fca = kit_core_area(t)
    ft_kit_slots, ft_snapped = ft_bit_sites_snap(ft_kit_slots, _fca[:2], core_box=_fca, blocks=ft_type_blocks(t))
    if ft_snapped:
        print(f"[gen] {tn}: FT_SITE_SNAP {ft_snapped} explicit bit sites snapped to the core site/row grid")
    from ft_bit_sites import clear_placed_macros
    from ft_site_legalize import fixed_sites as ft_fixed_sites
    ft_kit_slots, ft_final_moves = clear_placed_macros(ft_kit_slots, placed if macros else [], _fca, blocks=ft_type_blocks(t),
                                                       fixed=ft_fixed_sites(t))
    if ft_final_moves:                       # FT-SITE-FINAL-MACRO 12-25: only a kit that stopped here before gets this file
        (kd / "ft_site_final_macro.json").write_text(json.dumps(dict(
            schema="opentallas.ft_site_final_macro.v1", type=tn, moved=len(ft_final_moves), max_um=max(m[3] for m in ft_final_moves),
            sites=[dict(site=m[0], from_um=m[1], to_um=m[2], um=m[3]) for m in ft_final_moves]), indent=1) + "\n")
        print(f"[gen] {tn}: FT_SITE_FINAL_MACRO {len(ft_final_moves)} explicit bit site(s) moved off final core positions, "
              f"farthest {max(m[3] for m in ft_final_moves):g} um (ft_site_final_macro.json)")
    (kd / "ft_bit_sites.tcl").write_text(ft_bit_sites_table(ft_kit_slots))
    if ft_kit_slots:
        try:                                 # advisory report only: never a gen failure
            (kd / "ft_track_use.json").write_text(json.dumps(dict(ft_spread.track_use(ft_kit_slots, ft_spread_ledger),
                                                                  type=tn, spread=ft_spread_ledger), indent=1) + "\n")
        except Exception as ex:
            print(f"[gen] {tn}: FT_TRACK_USE ADVISORY {type(ex).__name__}: {ex}")
    ff_core_taps = {r[0]: r for r in core_tap_rows(P, tn, "FF")}
    budget_grid_count, budget_taps = budget_tap_rows(P, tn)
    bud = dict(schema="opentallas.die_plan.partition_budget.v1", die=P.name, type=tn, module=t["module"],
               outline_um=[w, h], period_ps=P.die["period_ps"], pins=len(pins),
               signal_max=top,
               clock=dict(tap_um=t.get("clock", {}).get("tap_um"), insertion_ps=ib["tt"], insertion_ff_ps=ib["ff"],
                          insertion_basis=ib["basis"], parent_early_tap_ps=ib["early_tap_ps"],
                          common_latency_ps=P.clock["insertion_ps"],
                          insertion_tol_ps=P.clock["insertion_tol_ps"],
                          # one clock port per tap (snapped): the R4 grid first, then any ADDED sink-anchored taps
                          tap_mode=t.get("clock", {}).get("tap_mode", "grid"),
                          tap_pitch_um=S.tap_pitch(P, tn),
                          grid_taps=budget_grid_count,
                          taps=budget_taps,
                          sink_taps=(T.report(P, tn)["taps"] if S.sink_tap_mode(t) else []),
                          taps_snapped=clock_tap_pin_metadata(P, tn),
                          core_taps=[dict(port=n, inst=i, pin=p_, early_ps=e, insertion_ps=ins,
                                          early_ff_ps=ff_core_taps[n][3], insertion_ff_ps=ff_core_taps[n][4])
                                     for n, i, p_, e, ins in clat["taps"]],
                          uncertainty_split=UNC_SPLIT),
               core_latency=clat["rows"],
               pin_reg_p90_um=P.budgets["pin_reg_p90_um"], io_budget=IO_BUDGET,
               instances=[n for n, p in P.parts.items() if p["type"] == tn])
    # Signal grants/CONS may raise routing above the unchanged physical clock-pin layer.
    # No extra metadata for ordinary kits: preserve their existing budget bytes.
    if top != P.layer_budget["partition_signal_max"]:
        bud["clock"]["pin_layer"] = P.layer_budget["partition_signal_max"]
    # Private explicit actual-LEF entry access. Default budget bytes remain unchanged.
    for row in bud["clock"]["core_taps"]:
        # QC-CB-GEN-1115 L4/L6: core_tap_rows names the PHYSICAL instance (u_bound.u_t22) once the kit declares physical_inst, the plan core the
        # logical one (u_t22): a lookup on c["inst"] alone dropped clock_entry_access from budget.json and the pin snapped 0.45 um off the access footprint
        core = next((c for c in t.get("hard_cores", []) if _core_is(c, row["inst"])), None)
        if core and core.get("clock_entry_access"):
            if row["pin"] != core["clock_entry_access"]["pin"]:
                raise ValueError("clock entry access pin differs from core tap")
            row["clock_entry_access"] = core["clock_entry_access"]
    # FLOW-11 10-30 (DIE-KV-48-CLK (b)): the type's PHY-edge clock pins (plan clock.edge_clocks, snapped like taps,
    # placed by tap_pins) are plan clock pins too; kit_contract clock_pin_geometry checks them like taps_snapped.
    # No edge clock: no key (byte-identical budget.json).
    _ec = edge_clock_pins(P, tn)
    if _ec:
        bud["clock"]["edge_clocks"] = [dict(name=n, xy=[x, y], period_mult=m) for n, x, y, m in _ec]
    import hard_clock_source as _HCS
    _hc = _HCS.sources(P, tn)
    if _hc:      # only a type with a clock from a hard-macro output (legacy_gate.declared_periods reads it); every other budget.json unchanged
        bud["clock"]["hard_clock_sources"] = list(_hc.values())
    # DH56-IOHP 11-03: a plan clock.ring_hold kit takes the measured sender min on its forwarded ring inputs
    # (sdc_lint._io_hold_ctx hold_in_min_ports_ps), so signoff.py applies the same parent obligation; without the plan
    # digest here that obligation could never be met (io_hold_qualification: 'parent plan differs').
    ring_a = ring_hold_obligation(P, tn)
    if head_hold:
        if ioh or ring_a:
            raise ValueError("HEAD port hold cannot replace an existing IO hold policy")
        bud["io_hold"] = head_hold
    if ioh or ring_a:
        from io_hold_qualification import plan_digest
        parent_raw = getattr(P, "io_hold_parent_raw", P.raw)
        bud["io_hold"] = dict(mode="sender_min", plan_sha256=plan_digest(parent_raw), requires_parent=True)
        if not ioh:
            bud['io_hold']['kind'] = 'ring_hold'
        if ioh and io_hold_mode(P, tn) == 'plan_demand':
            hd = P.clock['hold_demand']
            bud['io_hold'].update(mode='plan_demand', hold_demand=dict(
                derate=hd.get('derate'), cell=hd.get('cell'), windows_ps=hd.get('windows_ps'),
                pairs=len(hd.get('pairs') or {}), landed=len(hd.get('landed') or ())))
    _dsd = die_sta_hold_demand(P, tn)
    if _dsd:
        hd = P.clock['hold_demand']
        bud['hold_demand_die_sta'] = dict(
            file=hd['file'], sha256=hd['sha256'], gate_json_sha256=hd['gate_json_sha256'], tool_sha256=hd['tool_sha256'],
            input_bits=sum(1 for b in _dsd['inputs'].values() for v in b.values() if v[0]),
            output_bits=sum(1 for b in _dsd['outputs'].values() for v in b.values() if v[0]),
            hb4_cells=sum(v[0] for side in ('inputs', 'outputs') for b in _dsd[side].values() for v in b.values()))
    if ms is not None:
        bud["master_plan"] = ms
    if bump_ports:
        bud["bump_ports"] = [dict(b) for b in bump_ports]
    (kd / "budget.json").write_text(json.dumps(bud, indent=1) + "\n")
    write_cap_budget(P, tn, kd)
    shutil.copyfile(Path(__file__).with_name("pin_audit.py"), kd / "pin_audit.py")
    # ABSTRACT-EXACT 11-25 (COORD): do-generate_abstract writes write_abstract_lef -bloat_occupied_layers (one OBS rect per
    # layer, M4/M5 94-100 % blocked over 2-40 % real metal); the post-abstract step re-forms the blanket routing layers M4-M6
    # from the exact export of the same 6_final.odb (abstract_exact.py form: grown by >= min spacing, merged, pin zones open).
    # MERGED-GDS-DRC 11-25: the post-route gate signoff.py requires for kits that bind an exact-abstract view
    for _ae in ("abstract_exact.py", "abstract_detail.py", "kvpc_exact_m45.py", "merged_gds_drc.py", "merged_gds_drc_pya.py", "merged_net_witness.py", "merged_net_witness_odb.py", "view_sources.py", "kit_signoff_bind.py", "kit_views_per_corner.sh", "lib_corner_guard.py"):
        shutil.copyfile(Path(__file__).with_name(_ae), kd / _ae)
    shutil.copyfile(Path(__file__).with_name("native_pin_contract.py"), kd / "native_pin_contract.py")
    # KIT-VIEWS-PER-CORNER 12-23: views/ TT and FF libs come from corners.tcl, one process per corner (kit_views_per_corner.sh, run after
    # do-generate_abstract); ORFS' two-scene write_timing_model writes the bc scene as a TT-like "FF"
    shutil.copyfile(Path(__file__).resolve().parents[2] / "physical" / "common_flow" / "corners.tcl", kd / "corners.tcl")
    # SERDES-ECO 12-05 (arm4 recipe): OT_SERDES_FINAL_BIND=1 (gen env) -> run_kit.sh makes the exported 6_final.odb/.v/.def ONE database after the
    # ORFS finish (output_net_identity, then odb/v/def rewritten from it, antenna count) and, after the in-flow merged DRC, runs the all-layer
    # short scan + a fresh drt::check_drc on that same database and verifies every result against its sha256 (final_bind.json).
    # OT_SERDES_FINAL_BIND_CORES="MASTER=/path/core.gds,..." and OT_SERDES_FINAL_BIND_EMPTY="REGEX" add an explicit merged DRC on that database.
    if os.environ.get("OT_SERDES_FINAL_BIND", "0").strip() == "1":
        for _sf in ("serdes_final_bind.sh", "serdes_final_bind.py", "serdes_final_bind.tcl", "odb_short_scan.py"):
            shutil.copyfile(Path(__file__).with_name(_sf), kd / _sf)
        shutil.copyfile(Path(__file__).with_name("post_route_drv") / "output_net_identity.tcl", kd / "output_net_identity.tcl")
        _on = ["# serdes_final_bind marker (lines: core MASTER=GDS / allow-empty REGEX)"]
        _on += ["core " + c.strip() for c in os.environ.get("OT_SERDES_FINAL_BIND_CORES", "").split(",") if c.strip()]
        if os.environ.get("OT_SERDES_FINAL_BIND_EMPTY", "").strip():
            _on.append("allow-empty " + os.environ["OT_SERDES_FINAL_BIND_EMPTY"].strip())
        (kd / "serdes_final_bind.on").write_text("\n".join(_on) + "\n")
    # CP1-R10 / COORD 10-24: boundary-register guard on the Yosys netlist (run_kit.sh, right after synth)
    shutil.copyfile(Path(__file__).with_name("face_guard.py"), kd / "face_guard.py")
    shutil.copyfile(Path(__file__).with_name("hard_landing.py"), kd / "hard_landing.py")
    shutil.copyfile(Path(__file__).with_name("selrange_gate.py"), kd / "selrange_gate.py")
    # FLOW-CANARY / COORD 10-25: register fanout gate right after face_guard (kv3_astk B: Yosys merged replicas -> 2048 loads)
    shutil.copyfile(Path(__file__).with_name("reg_fanout_gate.py"), kd / "reg_fanout_gate.py")
    # GENBUG-5 (11-15): merged-replica census after synth, placed-database hop census before CTS; both OFF unless the
    # generator env OT_MERGE_CENSUS / OT_HOP_CENSUS is 1 (fail) or warn (log only).  The flag file is read by run_kit.sh.
    # (kits without an opt-in key stay byte-equal: the helpers are copied only with their flag)
    if t.get("clock", {}).get("private_leaf"):       # HEAD-SERDES-1115: post-CTS private leaf step (run_kit.sh), only with the row
        shutil.copyfile(Path(__file__).with_name("private_leaf.tcl"), kd / "private_leaf.tcl")
    _tt = {"1": "cts", "cts": "cts", "grt": "grt", "both": "both"}.get(os.environ.get("OT_TT_SETUP_REPAIR", "0").strip())
    (kd / "kit_effective_env.json").write_text(json.dumps(kit_effective_env(), indent=1) + "\n")   # r214 audit
    if _tt:     # FABLE-PD-HEAD-1650 f1: TT setup repair after CTS (placement RC) and/or after GRT (GRT RC, the gate basis)
        shutil.copyfile(Path(__file__).with_name("tt_setup_repair.tcl"), kd / "tt_setup_repair.tcl")
        stage_tt_vclk(kd)     # TT-VCLK-MEASURED 12-25
        shutil.copyfile(Path(__file__).with_name("grt_pg_replay.tcl"), kd / "grt_pg_replay.tcl")
        shutil.copyfile(Path(__file__).with_name("ot_overlap_fix.tcl"), kd / "ot_overlap_fix.tcl")   # OVERLAP-FIX 12-24
        shutil.copyfile(Path(__file__).with_name("tt_setup_keep.py"), kd / "tt_setup_keep.py")
        for _f in ("tt_path_dump.tcl", "tt_corr.py"):     # TOOL-RCCAL: TT path dump / report + CTS-vs-GRT correlation
            shutil.copyfile(Path(__file__).with_name(_f), kd / _f)
        for _f in ("grt_cal.py",):     # GRT-CAL 12-06: advisory 'calibrated estimate' line next to the GRT path dump (never a gate)
            shutil.copyfile(Path(__file__).with_name(_f), kd / _f)
        (kd / "grt_cal_tables").mkdir(exist_ok=True)
        for _t in (Path(__file__).with_name("grt_cal_tables")).glob("*.json"):
            shutil.copyfile(_t, kd / "grt_cal_tables" / _t.name)
        (kd / "tt_setup_repair.on").write_text(_tt + "\n")
        shutil.copyfile(Path(__file__).with_name("grt_repairs.py"), kd / "grt_repairs.py")     # GRT-REPAIRS 12-25: both repairs once per global route
        if _tt in ("grt", "both") and _hold_after_tt_on():     # HOLD-AFTER-TT 11-17: hold repair after the GRT TT setup repair
            shutil.copyfile(Path(__file__).with_name("hold_after_tt.sh"), kd / "hold_after_tt.sh")
            shutil.copyfile(Path(__file__).with_name("hold_after_tt_keep.py"), kd / "hold_after_tt_keep.py")
    import stage_profile as _STG; _STG.write_kit_marker(kd)     # STAGE1-PROFILE 12-06: K/stage = gen env OT_STAGE (default 1), read by run_kit.sh
    _pps = postplace_stop_ps()       # PLACE-SETUP-STOP: run_kit measures TT setup of 3_place.odb and stops below this (flag file read by run_kit.sh)
    if probe_through():              # PROBE-THROUGH-1122: measure post-place setup at the normal stop, record it, never stop (run_kit.sh)
        _pps = -300.0 if _pps is None else _pps
        shutil.copyfile(Path(__file__).with_name("probe_report.py"), kd / "probe_report.py")
        (kd / "probe_through.on").write_text("OT_PROBE_THROUGH=1 (PROBE-THROUGH-1122): estimate mode past triage stops; never a sign-off\n")
    if _pps is not None:
        stage_tt_vclk(kd)
        for _f in ("tt_setup_repair.tcl", "grt_pg_replay.tcl", "ot_overlap_fix.tcl", "postplace_setup_stop.py", "tt_path_dump.tcl"):
            shutil.copyfile(Path(__file__).with_name(_f), kd / _f)
        (kd / "postplace_setup_stop.on").write_text(f"{_pps:g}\n")
    if os.environ.get("OT_POSTPLACE_MEASURE", "1").strip() != "0":   # KV-HGRR 12-03: goal=place kits report the propagated-clock post-place setup
        stage_tt_vclk(kd)
        for _f in ("tt_setup_repair.tcl", "grt_pg_replay.tcl", "ot_overlap_fix.tcl", "postplace_setup_stop.py", "tt_path_dump.tcl"):
            shutil.copyfile(Path(__file__).with_name(_f), kd / _f)
        (kd / "postplace_measure.on").write_text("report only (OT_POSTPLACE_MEASURE=0 = off)\n")
    _mc = os.environ.get("OT_MERGE_CENSUS", "0").strip()
    if _mc in ("1", "warn"):
        shutil.copyfile(Path(__file__).with_name("merged_replica_census.py"), kd / "merged_replica_census.py")
        (kd / "merge_census.on").write_text(("64" if _mc == "1" else "999999999") + "\n")
    _hc = os.environ.get("OT_HOP_CENSUS", "0").strip()
    if _hc in ("1", "warn"):
        shutil.copyfile(Path(__file__).with_name("hop_census.py"), kd / "hop_census.py")
        (kd / "hop_census.on").write_text(_hc + "\n")
    shutil.copyfile(Path(__file__).with_name("hold_gate.tcl"), kd / "hold_gate.tcl")
    shutil.copyfile(Path(__file__).with_name("net_load_gate.tcl"), kd / "net_load_gate.tcl")
    # LEC 10-24: RTL vs synthesised netlist equivalence (run_kit.sh, right after face_guard; NOT EQUIVALENT stops)
    shutil.copyfile(Path(__file__).with_name("lec.py"), kd / "lec.py")
    # FLOW-21 / COORD 11-01: the pre-route LEC runs beside place/CTS/route (lec_async.sh, OT_LEC_ASYNC=0 = inline)
    shutil.copyfile(Path(__file__).with_name("lec_async.sh"), kd / "lec_async.sh")
    shutil.copyfile(Path(__file__).with_name("stage_odb_cap.py"), kd / "stage_odb_cap.py")   # STAGE-CAP 11-17
    shutil.copyfile(Path(__file__).with_name("kit_reports.py"), kd / "kit_reports.py")
    for _ka in ("kit_advisory.py", "kit_m9_cap_check.py", "tap_group_sinks_check.py"):   # GRT-TOOLING: pre-launch G0 advisory (report-only)
        shutil.copyfile(Path(__file__).with_name(_ka), kd / _ka)
    shutil.copyfile(Path(__file__).resolve().parents[1] / "fleet" / "seal_gate.py", kd / "seal_gate.py")           # FLEET-OPS 11-25 F-06: run_kit.sh seal gate
    shutil.copyfile(Path(__file__).resolve().parents[1] / "autopilot" / "kit_resume.py", kd / "kit_resume.py")           # FLOW-FIX-2045: run_kit.sh writes its own resume file for an in-place restart       # FLOW-FIX-2045: run_kit.sh quarantines reports that are not this kit's own
    import core_flow; core_flow.stage_grt183(kd)   # FLOW-28 11-04: GRT-0183 fresh-process re-run (run_kit.sh)
    shutil.copyfile(Path(__file__).with_name("adder_map_dontuse.py"), kd / "adder_map_dontuse.py")   # ruling 4 (10-25)
    for f in ("face_keep.tcl", "face_keep_release.tcl"):   # CP1-R10 (restored: lost in main merge 0ce45ab03c)
        shutil.copyfile(Path(__file__).with_name(f), kd / f)
    zl_netlist_hook(kd)   # LOCKUP-STATION-1130: POST_SYNTH netlist lockup when clock.zl_lockup.<T>.netlist wrote zl_netlist.txt
    # Copy the current shared hook and its conditional helpers beside each generated kit.
    for f in KEEP_REGS_HOOK:
        shutil.copyfile(_common_flow_file(f, Path(__file__).resolve().parents[2]), kd / f)
    _abc_install(P.budgets, tn, kd, Path(__file__).resolve().parents[2])   # KIT-SYNTH-TARGET-1119
    # SIGNOFF 10-24: uniform sign-off as the final kit-flow step (run_kit.sh after route): signoff.py + its helpers
    from signoff import copy_signoff_bundle
    copy_signoff_bundle(kd, extra=("kit_preflight.py", "kit_define_parity.py", "legacy_gate.py", "core_clock_band.py",
                                    "core_clock_comp.py"))
    # CRASH-TRIAGE 10-25: 6_report PDNSim IR is deferred out of the route container (partition_ir.py patch +
    # OT_DEFER_PARTITION_IR=1 in run_kit.sh).  10 autopilot CRASH rows (kv3_io_ft/_v1 x8, coll_ftm x2) were killed
    # at the memory cap (25/33/50 GB at --mem 24/32/48) inside analyze_power_grid AFTER 6_final.odb/.spef existed.
    # IR stays NOT_RUN for the kit; partition_ir.py sidecar KIT --mem-gb 64 runs it as its own admitted job.
    shutil.copyfile(Path(__file__).with_name("partition_ir.py"), kd / "partition_ir.py")
    (kd / "pins.json").write_text(json.dumps([dict(bus=b, bit=i, layer=l, x=x, y=y, face=f)
                                              for b, i, l, x, y, f in pins]) + "\n")
    # face buses = planned pins + the type's declared landing-contract inputs (cland_dn_ready_/fault_<n> monitor rings)
    lc_in = {str(x["name"]) for x in P.types[tn].get("clock", {}).get("landing_contract", {}).get("pins", [])
             if x.get("dir") == "in" and x.get("kind") != "clock"}
    plain = plain_ring_land_slots(kd / "rtl", {b for b, *_ in pins} | lc_in) if plain_rings else {}
    if plain:                                   # DIE-S81-26: plain forwarded-clock rings (S81 stations), merged
        from clock_landings import LAND_SLOTS_SCHEMA
        land_slots = dict(land_slots or {"schema": LAND_SLOTS_SCHEMA, "buses": {}})
        clash = sorted(set(plain) & set(land_slots.get("buses", {})))
        if clash:
            import gen_rtl
            raise gen_rtl.GenError(f"type {tn}: buses declared by both the landing sidecar and a plain ring: {clash[:5]}")
        land_slots["buses"] = {**land_slots.get("buses", {}), **plain}
    land_slots = export_land_slots(P.types[tn], land_slots)
    if land_slots is not None:
        import hard_landing
        land_slots = hard_landing.emit(t, land_slots, kd,
                                      Path(root) if root else Path(__file__).resolve().parents[2])
        # FABLE-FIX-QC-N N4.1 (D) 11-18: hard cland write clock insertion target = ring input max + 45 ps + cland lib
        # setup; a row + POST_CTS hook only where the capture edge alone does not give it (cland_fclk_target.py)
        import cland_fclk_target
        cland_fclk_target.emit(P, tn, land_slots, kd, unit_ps=LIB_TIME_UNIT_PS)
        # CLAND-FCLK-SLEW 12-03: static plan precheck of the hard-landing forwarded clocks + the fail-closed post-CTS slew check
        import cland_fclk_slew
        cland_fclk_slew.emit(land_slots, kd)
    if land_slots is not None:                  # face_guard reads it beside pins.json (count-aligned landing rings)
        (kd / "land_slots.json").write_text(json.dumps(land_slots, indent=1) + "\n")
    port_pins = port_bind_pin_records(P, tn, pins, bump_ports)
    (kd / "port_bind_pins.json").write_text(json.dumps(port_pins, indent=1) + "\n")
    if S.full_area_hard_ip(t) and any(c.get("registered_pins") for c in t.get("contents", []) or []):
        # QC-PHY-1 11-14 (COORD ruling): a bare full-area hard IP has no face flops, its registered FDI pins are the
        # boundary registers; the macro pin is timed from its lib, so every plan bus is a declared timed face.
        (kd / "timed_face.json").write_text(json.dumps(dict(
            schema="opentallas.kit_timed_face.v1", buses=sorted({b["name"] for b in t.get("buses", [])}),
            ruling="COORD 11-14 QC-PHY-1", reason="bare hard IP with registered FDI pins: no face flops, macro pin timed from its lib"), indent=1) + "\n")
    if spare_out:                               # DIE-S81-46: declared spare-out bits (kit_rtl.json), face_guard
        from face_guard import SPARE_SCHEMA
        (kd / "spare_out.json").write_text(json.dumps(dict(schema=SPARE_SCHEMA, bits=list(spare_out)), indent=1) + "\n")
    if dead_inputs:                             # DIE-S81-51/SPARE: narrow plan input bits kit-rtl leaves unconnected
        (kd / "dead_inputs.json").write_text(json.dumps(dead_inputs, indent=1) + "\n")
    declared_straps = logical_strap_names(t)
    if declared_straps:
        # Logical declaration is required by synthesis/LEC gates even before physical strap sites are planned.
        # Missing sites remain absent from pins.json and keep their ordinary physical qualification obligations.
        (kd / "straps.json").write_text(json.dumps(dict(straps=declared_straps), indent=1) + "\n")
    private_clock_pins, private_clock_info = [], None
    if private_clock_mesh is not None:
        if not trial:
            raise ValueError("private historical clock source requires explicit --trial")
        import hhp_clock_mesh_role as HMR
        private_clock_pins, private_clock_info = HMR.install_generated_partition(kd, private_clock_mesh, tn, macros)
        bud["native_infrastructure"] = dict(pins=len(private_clock_pins), arcs=4, data_cycles_added=0,
            role="exact private intentional clock mesh", qualification="HOLD: actual HEAD joins and timing not run")
        (kd / "budget.json").write_text(json.dumps(bud, indent=1) + "\n")
    import infra_rtl as IR
    infra = IR.type_ports(t)
    if infra:
        if private_clock_mesh is not None:
            raise ValueError("private native clock cut cannot mix with generic infrastructure ports")
        import ft_ports as FT
        decl = FT.declaration(t.get("infra_arcs", []), f"die plan {P.name} type {tn}: explicit native hard-core interfaces")
        if {p["name"] for p in infra} != {p["name"] for p in decl["ports"]}:
            raise ValueError("native infrastructure ports/arcs disagree")
        FT.install(kd, decl)
        (kd / "infra_ports.json").write_text(json.dumps(infra, indent=1) + "\n")
        bud["native_infrastructure"] = dict(pins=len(infra), arcs=len(decl["arcs"]), data_cycles_added=0, timing="die-timed FT interfaces; actual characterisation required")
        (kd / "budget.json").write_text(json.dumps(bud, indent=1) + "\n")
    from ft_full_stage import install as install_ft_full_stage
    install_ft_full_stage(t, getattr(P, "path", None) or str(Path.cwd()/"plan.json"), kd)
    # HEAD-TILE-C9: reviewed canonical placement, scoped to s81_head hd_tile and guarded by recipe/netlist identity.
    import head_tile_c9
    head_tile_c9.install(P, tn, kd)
    import pregrt_ff_hold
    pregrt_ff_hold.set_die_clock(getattr(P, "clock", None))
    pregrt_ff_hold.install(t, kd)
    planned_pins = plan_pin_records(P, tn, pins, bump_sites) + private_clock_pins
    from landing_place import validate_pinslot_plan_pins
    validate_pinslot_plan_pins(tn, t, planned_pins)
    # pins.json remains the boundary-flop contract consumed by face_guard.
    # The physical audit also checks all other non-exempt declared ABI pins.
    audit_pins = audit_pin_records(json.loads((kd / "pins.json").read_text()), planned_pins)
    (kd / "audit_pins.json").write_text(json.dumps(audit_pins, indent=1) + "\n")
    prepare_signed_parent_source(P, tn, kd, macros, root)
    # HEAD-SERDES-SECONDARY 11-14: OT_GEN_SECONDARY_CLOCK="<type>:<port>:<clock>:<target>:<dmax_um>:<radius_um>" installs the
    # explicit pad-source density tree (secondary_clock.install) on that type only; unset = kit unchanged.
    _sec = os.environ.get("OT_GEN_SECONDARY_CLOCK", "")
    if _sec and _sec.split(":")[0] == tn:
        import secondary_clock as _SEC
        _f = _sec.split(":")
        _SEC.install(kd, dict(port=_f[1], clock=_f[2], target=int(_f[3]), dmax_um=float(_f[4]), radius_um=float(_f[5])))
    # Bind repair to the final golden SDC after every native/secondary-clock installer.
    import hold_flow
    hold_flow.install(kd)
    import hold_sdc_check as _HSC
    _hf = _HSC.kit_findings(kd)
    if _hf:
        raise ValueError(f"type {tn}: hold stages do not see the sign-off SDC ({len(_hf)}): " + "; ".join(_hf[:4]))
    install_svc_site_pack(kd, P.name, tn)
    import stack13
    _ceil = stack13.resolve(P.layer_budget, os.environ)   # LAYER-DEFAULT 12-17: default M1-M9; refuses a low stack / M10-M11 without the documented override / listed exception
    if os.environ.get("OT_GEN_HEAD_START_PADS") == "1" and not _ceil["wanted"]:
        raise ValueError("OT_GEN_HEAD_START_PADS requires stack13")
    if _ceil["wanted"]:   # OWNER 12-08: THE adopted stack (ASAP7 + 4), per kit at generation (the default since 12-17)
        if os.environ.get("OT_GEN_HEAD_START_PADS") == "1":
            import reset_tree as start_tree
            if P.name != "s81_head" or not start_tree.start_broadcast(P):
                raise ValueError("OT_GEN_HEAD_START_PADS requires the HEAD START broadcast")
            stack13.patch(kd, stack13.taps_of(P, tn), _ceil["max_layer"], pins=planned_pins, head_start=True)
        else:
            stack13.patch(kd, stack13.taps_of(P, tn), _ceil["max_layer"], pins=planned_pins)
        if P.layer_budget.get("require_signal_m9"):
            import kit_m9_cap_check as _M9C
            _mf = _M9C.kit_findings(kd)
            if _mf:
                raise ValueError(f"type {tn}: " + "; ".join(_mf))
    stack13.write_ceiling_receipt(kd, _ceil, "gen_phys")      # after the patch: the receipt reads the kit's own config.mk
    if os.environ.get("OT_GEN_STACK14", "0").strip() == "1" and os.environ.get("OT_ALLOW_STACK14") != "1":
        raise SystemExit("gen phys: stack14 is superseded (OWNER 12-08): use OT_GEN_STACK13=1")
    if os.environ.get("OT_GEN_STACK14", "0").strip() == "1":   # OWNER 12-07 14-layer stack, opt-in per kit at generation:
        import stack14                                          # replaces the plan's layer_budget M8/M9 grant and max layer
        stack14.patch(kd, stack14.taps_of(P, tn), os.environ.get("OT_GEN_STACK14_MAX", stack14.SIGNAL_TOP))
    import dpl_unstick                                   # R19 12-07: diamond kits start cells outside macros (3_5 stall)
    dpl_unstick.install(kd)
    if os.environ.get("OT_CTS_ROW_SEED") == "1":
        import cts_row_seed
        cts_row_seed.install(kd)
    import die_bays
    _spots = die_bays.spot_list(P.name, tn)     # the die's clock / relay spots of this type are reserved by default (HEAD-FIX 12-08)
    check_die_spots(t, _spots)
    if _spots or os.environ.get("OT_GEN_DIE_BAYS", "0").strip() == "1":
        die_bays.patch(kd)
        if _spots:
            die_bays.add_spots(kd, _spots)
            check_die_spots(t, Path(kd) / "die_spots.tsv")
        _stn = os.environ.get("OT_TAP_STATION_OBS", "").strip() or "full"     # TAP-STATION-OBS: unset / full writes nothing (same kit bytes)
        if die_bays.add_station_obs(kd, _stn):
            print("DIE_BAYS_STATION_OBS type %s mode %s written to config.mk" % (tn, _stn), flush=True)
    _halo = (P.types[tn].get("clock") or {}).get("die_bays_macro_halo_um")      # DIE-BAYS-HALO 12-09: opt-in per type, absent = 2.0 um
    if _halo:        # STACK-TOOLS 12-10 (PLACE-S81-LEAF: 5 leaf arms had the plan key but no config line): written whenever the plan type has the key,
        die_bays.add_macro_halo(kd, _halo)       # also for a kit without a spot list / OT_GEN_DIE_BAYS (the halo gate then verifies, it does not edit)
        (Path(kd) / "die_bays_halo.json").write_text(json.dumps(dict(type=tn, die_bays_macro_halo_um=_halo, config_line="export DIE_BAYS_MACRO_HALO_UM"), indent=1) + "\n")
        print("DIE_BAYS_HALO type %s macro_halo_um %s written to config.mk" % (tn, _halo), flush=True)
    install_pin_gap_guard(kd, tn, t)  # PIN-GAP 12-22: default on; plan key pin_gap_guard false + pin_gap_guard_waiver = report only
    install_pad_keepout(kd, tn, t)    # PAD-KEEPOUT 12-13: plan key pad_keepout, any type; key absent = off (S81-LEAF-OVF 12-17)
    install_place_blockages(kd, tn, t)   # PLACE-BLOCKAGE 12-23: plan key place_blockages; key absent = nothing written
    install_rowless_block(kd, tn, t)     # ROWLESS 12-24: plan key rowless_block; key absent = nothing written
    install_reg_chain_even(kd, tn, t)      # REG-CHAIN-EVEN 12-25: plan key reg_chain_even; key absent = nothing written
    if (t.get("reset") or {}).get("pin_entry_delay"):   # PIN-ENTRY-RECOUNT 12-25: the entry's delay buffers counted again after CTS and after detailed route
        import pin_entry_delay
        pin_entry_delay.install_recount(kd, tn, t, _last_hook)
    install_repair_mode(kd, tn, t)       # REPAIR-MODE 12-23: plan key repair_mode 'stage1' = no 3_4 / 5_1 repair (nr_patch.sh); absent / 'none' = nothing
    write_partition_freeze(P, tn, kd, planned_pins, private_clock_mesh=private_clock_info)
    if os.environ.get("OT_HOOK_MANIFEST", "0").strip() == "1":   # GENBUG-4 opt-in: hooks.manifest (kits stay byte-equal without it)
        import hook_manifest   # sha of every hook copied into the kit vs the generating tree (check vs main in the wave preflight)
        hook_manifest.write(kd, Path(__file__).resolve().parent)
    import kit_hooks_check                                 # SILENT-SKIP 12-08: ORFS skips a missing *_TCL hook file without a word
    kit_hooks_check.assert_complete(kd, pending_native_sram=native_sram_paths)
    return kd


def prepare_signed_parent_source(P, tn, kd, macros, root=None):
    # Immutable ordinary helper bundles need no new dependency by default.
    if P.types[tn].get('signed_parent_source') is None:
        return None
    try:
        import signed_parent_adapter
    except ImportError as exc:
        raise ValueError('signed_parent_source opt-in requires staged signed_parent_adapter.py') from exc
    return signed_parent_adapter.prepare_generated_type(P, tn, kd, macros, root)


def unread_lep_defines(tn, flags, rtl_dir):
    """A kit that defines OT_S81SL_LEP_<x> which none of its RTL files reads stops here: these names select registers of the slice
    lep, and an ignored one (a lep copy without that form) builds other cycles than the plan prices.  Other names: type_define_effect."""
    import type_define_effect as _TDE
    want = {_TDE.bare(d) for d in flags if _TDE.bare(d).startswith("OT_S81SL_LEP_")}
    if not want:
        return
    read = set()
    for f in sorted(Path(rtl_dir).rglob("*")):
        if f.suffix in _TDE.SRC_SUFFIX:
            read |= _TDE.readers_of(f.read_text(errors="replace"))
    if want - read:
        raise ValueError(f"type {tn}: {sorted(want - read)} defined, but no RTL file of the kit reads it")


def type_verilog_defines(t, kit_defines=None):
    """One declared source profile for synthesis, RTL lint and the LEC gold reader.  kit_defines (--kit-rtl,
    kit_rtl_defines): the as-built defines the bind elaborated the bound partition with, after the plan's own."""
    values = t.get("verilog_defines", [])
    if not isinstance(values, list) or any(not isinstance(v, str) or
            not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", v) for v in values):
        raise ValueError("type verilog_defines must be a list of bare Verilog macro names")
    # S81-OWN-SLICE 11-24 (COORD): the as-built die defines the bind applies may carry a value (OT_SVC_GP=1076,
    # OT_SVC_SRX=7); the kit must get -DNAME=VALUE, or the RTL default (SRX 0) builds a different design than the bind.
    kd = list(kit_defines or [])
    if any(not isinstance(v, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*(=[A-Za-z0-9_.]+)?", v) for v in kd):
        raise ValueError("kit defines must be NAME or NAME=VALUE (VALUE a plain token)")
    return list(dict.fromkeys(["-DSYNTHESIS"] + ["-D" + v for v in values + kd]))


RESET_CHAIN_SPREAD_HOOK = "\n# FABLE-FIX-S81-COLTAP 11-16: reset_replicate copy_depth chains on the line common flop -> region copy\nsource /work/reset_chain_spread.tcl\n"


def reset_chain_depth(t):
    """the deepest reset_replicate copy_depth of a type (0 = no key, 1 = one copy per region: no chain flops)."""
    return max([int(sp.get("copy_depth") or 1) for sp in (t or {}).get("reset_replicate") or []] or [0])


STAGE_BALANCE_HOOK = "\n# TOOL-STAGEBAL 11-28 (FABLE-TOOLING T1): stations / relays to their slack-balance points after GPL\nsource /work/stage_balance.tcl\n"
STAGE_BALANCE_KNOBS = ("OT_STAGEBAL_PS_PER_UM", "OT_STAGEBAL_AUTO", "OT_STAGEBAL_EXTRA_RE", "OT_STAGEBAL_TARGET_PS", "OT_STAGEBAL_MAX_MOVE_UM", "OT_STAGEBAL_KIND_RE",
                       "OT_STAGEBAL_HALO_UM", "OT_STAGEBAL_DEPTH", "OT_STAGEBAL_FANOUT_CAP",
                       "OT_STAGEBAL_AUTO_MAX_MOVE_UM", "OT_STAGEBAL_MAX_UTIL", "OT_STAGEBAL_T0_PS", "OT_STAGEBAL_FREEZE_RE",
                       "OT_STAGEBAL_DRIVER", "OT_STAGEBAL_DRIVER_PORT_RE",   # C-PV-SOFTSEAT driver seeding (sb_drivers)
                       "OT_STAGEBAL_CELL_CAP", "OT_STAGEBAL_CELL_HEADROOM", "OT_STAGEBAL_CELLS_PER_GB",
                       "OT_STAGEBAL_UNCHAIN", "OT_STAGEBAL_UNCHAIN_MIN_UM")  # 400k OpenROAD cell cap guard (stage_balance_run)
# COORD ruling 506f8ff (11-29): the stage balancer is the DEFAULT for every kit-wave kit (public and private: kit-wave only
# generates types that are not signed off, so signed types are never touched) on all dies.  Applied only when the gen env leaves
# OT_STAGEBAL unset; OT_STAGEBAL=0 / off opts a kit out, report / move choose explicitly.  The default knobs are the B-arm set
# of the 11-29 A/B (TOOL-STAGEBAL specs2..7); an explicitly set knob wins.
# TOOL-AB 11-29: a gen_phys default turned on needs a tools/release/tool_ab/tool_ab.py no-harm verdict (release probe default_flip)
STAGE_BALANCE_DEFAULT = {"OT_STAGEBAL": "move", "OT_STAGEBAL_AUTO": "1", "OT_STAGEBAL_PS_PER_UM": "0.62"}


def wave_profile(kd, env):
    """WAVEPROFILE_1202 (COORD URGENT 12-02, S10): the wave defaults (stage balancer, cone pull) were conditioned on '/kit-wave/' in the kit dir
    path, so a private kit built from a --work dir elsewhere (S10's row1-place-1202/<type>/kit) silently ran WITHOUT them.  A kit is a wave-profile
    kit when its dir is under /kit-wave/, OR kit_wave.py run-item built it (it exports OT_KIT_WAVE=1 into every kit gen shell, wave and private-spec
    alike), OR OT_WAVE_PROFILE=1 says so explicitly; OT_WAVE_PROFILE=0 turns the profile off.  gen_phys run by hand with none of these
    (closure / signed trees) stays unchanged."""
    v = str(env.get("OT_WAVE_PROFILE", "")).strip().lower()
    if v in ("0", "off", "no", "false"):
        return False
    return (v in ("1", "on", "yes", "true") or str(env.get("OT_KIT_WAVE", "")).strip() == "1"
            or "/kit-wave/" in str(Path(kd).resolve()) + "/")


def stage_balance_env(kd, env):
    """the effective OT_STAGEBAL* env of kit dir kd: env itself, or env + STAGE_BALANCE_DEFAULT for a kit-wave kit whose gen env
    leaves OT_STAGEBAL unset"""
    if env.get("OT_STAGEBAL", "").strip() or not wave_profile(kd, env):
        return env
    return {**env, **{k: v for k, v in STAGE_BALANCE_DEFAULT.items() if not env.get(k, "").strip()}}


def install_stage_balance(kd, env=None):
    """TOOL-STAGEBAL 11-28 (FABLE-TOOLING T1, owner via COORD "do all the tooling"): the stage balancer at PRE_RESIZE (after
    global placement, before repair_design buffers the legs).  Every generator-seated station / relay / pipeline-stage flop
    (ot_face_flops.txt kinds of OT_STAGEBAL_KIND_RE and ot_relay_mid.txt rows) moves with its group to the point where its
    worst in and out legs have equal slack (stage_balance.tcl extract + STA, stage_balance.py solver); no netlist change.
    Opt-in: gen env OT_STAGEBAL=report (solve and report only, DB unchanged) or move; unset = kit byte-identical.  The
    OT_STAGEBAL_* knobs of the gen env are copied into config.mk.  Appended to the kit's PRE_RESIZE hook (the PLACE-NOCONVERGE
    gate and the other PRE_RESIZE passes run first), or the hook itself when the kit has none.  Returns True when installed."""
    env = stage_balance_env(kd, os.environ if env is None else env)
    mode = env.get("OT_STAGEBAL", "").strip()
    if mode in ("", "0", "off"):
        return False
    if mode not in ("report", "move"):
        raise SystemExit(f"OT_STAGEBAL must be report or move, got {mode!r}")
    kd = Path(kd)
    for f_ in ("stage_balance.tcl", "stage_balance.py"):
        shutil.copyfile(Path(__file__).with_name(f_), kd / f_)
    mk = (kd / "config.mk").read_text()
    m_ = re.search(r"^export PRE_RESIZE_TCL = /work/(\S+)\s*$", mk, re.M)
    if m_ and (kd / m_.group(1)).is_file():
        with (kd / m_.group(1)).open("a") as f_:
            f_.write(STAGE_BALANCE_HOOK)
        mk = mk.rstrip("\n") + "\n"
    elif m_:
        raise ValueError(f"stage_balance: PRE_RESIZE_TCL {m_.group(1)} is not a kit file")
    else:
        mk = mk.rstrip("\n") + "\nexport PRE_RESIZE_TCL = /work/stage_balance.tcl\n"
    lines = ["# TOOL-STAGEBAL 11-28: stage balancer after GPL (stage_balance.tcl; report = DB unchanged)", f"export OT_STAGEBAL = {mode}"]
    for k_ in STAGE_BALANCE_KNOBS:
        v_ = env.get(k_, "").strip()
        if v_:
            if "\n" in v_ or "$" in v_.replace("$_", ""):
                raise SystemExit(f"{k_}: refused value {v_!r}")
            lines.append(f"export {k_} = {v_}")
    (kd / "config.mk").write_text(mk + "\n".join(lines) + "\n")
    return True


# PLACE-F 12-01 (class "logic cone displaced from its endpoint flops", PLACE-CAUSES-1201 f-logic): cone_pull.tcl moves the interior cells
# of a failing flop-to-flop path whose logic went out and back toward the midpoint of its two flops, after GPL and before repair_design.
# Opt-in: gen env OT_CONEPULL=report|move (0|off = none).  PLACE-F probes: kv3_pc r825eb3cd0 post-place WNS -502 -> -399 ps, TNS -552k -> -280k
# (6000-endpoint census); S81 c1x_C__t9 WNS -280 -> -298 ps, TNS flat (neutral, 453 moves): default flip waits for tool_ab.
CONE_PULL_KNOBS = ("OT_CONEPULL_ROUNDS", "OT_CONEPULL_STEP", "OT_CONEPULL_PATHS", "OT_CONEPULL_MIN_EXCESS_UM",
                   "OT_CONEPULL_MAX_MOVE_UM", "OT_CONEPULL_MAX_CELLS")
CONE_PULL_DEFAULT = {}   # opt-in (gen env OT_CONEPULL=report|move); default flip needs the tool_ab no-harm verdict (tools/release/tool_ab)


def cone_pull_env(kd, env):
    """the effective OT_CONEPULL* env of kit dir kd: env itself, or env + CONE_PULL_DEFAULT for a kit-wave kit whose gen env leaves
    OT_CONEPULL unset"""
    if env.get("OT_CONEPULL", "").strip() or not wave_profile(kd, env):
        return env
    return {**env, **{k: v for k, v in CONE_PULL_DEFAULT.items() if not env.get(k, "").strip()}}


def install_cone_pull(kd, env=None):
    """TOOL-CONEPULL (PLACE-F 12-01): cone_pull.tcl chained on the kit's PRE_RESIZE hook behind the stage balancer.  Coordinates only,
    no netlist change.  Returns True when installed."""
    env = cone_pull_env(kd, os.environ if env is None else env)
    mode = env.get("OT_CONEPULL", "").strip()
    if mode in ("", "0", "off"):
        return False
    if mode not in ("report", "move"):
        raise SystemExit(f"OT_CONEPULL must be report or move, got {mode!r}")
    kd = Path(kd)
    shutil.copyfile(Path(__file__).with_name("cone_pull.tcl"), kd / "cone_pull.tcl")
    cfg = (kd / "config.mk").read_text().rstrip("\n").split("\n")
    cfg += stage_hook_lines(cfg, kd, "PRE_RESIZE_TCL", ["cone_pull.tcl"], "pre_resize_conepull_chain.tcl")
    cfg.append("# TOOL-CONEPULL 12-01: displaced logic cones pulled toward their end flops after GPL (cone_pull.tcl; report = DB unchanged)")
    cfg.append(f"export OT_CONEPULL = {mode}")
    for k_ in CONE_PULL_KNOBS:
        v_ = env.get(k_, "").strip()
        if v_:
            if not re.fullmatch(r"[0-9.]+", v_):
                raise SystemExit(f"{k_}: refused value {v_!r}")
            cfg.append(f"export {k_} = {v_}")
    (kd / "config.mk").write_text("\n".join(cfg) + "\n")
    return True


TAP_ASSIGN_KNOBS = ("OT_TAP_ASSIGN_TARGET", "OT_TAP_ASSIGN_CAP", "OT_TAP_ASSIGN_SPAN_UM", "OT_TAP_ASSIGN_REACH_UM", "OT_TAP_ASSIGN_PAIR_UM",
                    "OT_TAP_ASSIGN_MIN_SINKS", "OT_TAP_ASSIGN_LAT_ROUNDS", "OT_TAP_ASSIGN_LAT_WINDOW_PS", "OT_TAP_ASSIGN_LAT_XPAIR_PS",
                    "OT_TAP_ASSIGN_LAT_REF_BOX_UM")
# acceptance-gate waivers (COORD 11-29): "check=reason;check=reason", a named check of tap_assign.GATE_CHECKS with a plain-text reason
TAP_ASSIGN_WAIVE_RE = r"(fallback|under_min|over_cap|over_span|unassigned)=[A-Za-z0-9 _.,:+-]{4,120}"


def install_tap_assign(kd, env=None):
    """TOOL-TAPASSIGN 11-28 (FABLE-TOOLING T3, owner via COORD "do all the tooling"): placement-driven clock tap assignment in the
    kit's PRE_CTS clock_taps.tcl (tap_assign_apply.tcl + tap_assign.py), after the nearest split and the cohort pass, before the cap
    pass.  The candidates are the plan's own tap ports (a dense grid is authored as clock.added_taps); unused ports stay unloaded.
    Opt-in: gen env OT_TAP_ASSIGN=report (solve + log, DB unchanged) or apply; unset = kit byte-identical.  The OT_TAP_ASSIGN_*
    knobs of the gen env (numbers only) are copied into config.mk.  Returns True when installed.
    COORD 11-29 (ruling 506f8ff): in the kit the tool's acceptance gate is advisory (ACCEPT FAIL is logged, the assignment is
    applied); only a tap over the cap stops the stage.  OT_TAP_ASSIGN=force is an alias of apply; OT_TAP_ASSIGN_WAIVE=
    "check=reason;..." waives named checks with a reason (tap_assign_apply.tcl header)."""
    env = os.environ if env is None else env
    mode = env.get("OT_TAP_ASSIGN", "").strip()
    if mode in ("", "0", "off"):
        return False
    if mode not in ("report", "apply", "force"):
        raise SystemExit(f"OT_TAP_ASSIGN must be report, apply or force, got {mode!r}")
    kd = Path(kd)
    for f_ in ("tap_assign.py", "tap_assign_apply.tcl"):
        shutil.copyfile(Path(__file__).with_name(f_), kd / f_)
    lines = ["# TOOL-TAPASSIGN 11-28: placement-driven tap assignment in clock_taps.tcl (report = DB unchanged)", f"export OT_TAP_ASSIGN = {mode}"]
    for k_ in TAP_ASSIGN_KNOBS:
        v_ = env.get(k_, "").strip()
        if v_:
            if not re.fullmatch(r"[0-9]+(\.[0-9]+)?", v_):
                raise SystemExit(f"{k_}: refused value {v_!r} (a number)")
            lines.append(f"export {k_} = {v_}")
    wv_ = env.get("OT_TAP_ASSIGN_WAIVE", "").strip()
    if wv_:
        if not all(re.fullmatch(TAP_ASSIGN_WAIVE_RE, x_.strip()) for x_ in wv_.split(";")):
            raise SystemExit(f"OT_TAP_ASSIGN_WAIVE: refused value {wv_!r} (check=reason;... with a reason of 4..120 plain characters)")
        lines.append("export OT_TAP_ASSIGN_WAIVE = " + ";".join(x_.strip() for x_ in wv_.split(";")))
    mk = (kd / "config.mk").read_text()
    (kd / "config.mk").write_text(mk.rstrip("\n") + "\n" + "\n".join(lines) + "\n")
    return True


def install_reset_chain_spread(kd, t):
    """FABLE-FIX-S81-COLTAP 11-16: a type with a reset_replicate copy_depth > 1 gets reset_chain_spread.tcl at PRE_RESIZE
    (after global placement, before repair_design buffers the hops).  GPL puts every chain flop u_x_r<k>_s<j> next to the
    loads of its region, so the way from the common flop was one hop (col_h9_r2, copy_depth 3: 836..1,174 um, -181 ps at
    CTS; with the hook the longest hop is 315 um).  Appended to the kit's PRE_RESIZE hook (the PLACE-NOCONVERGE gate runs
    first), or the hook itself when the kit has none.  No copy_depth > 1: the kit is byte-identical.  Returns True when
    installed."""
    if reset_chain_depth(t) < 2:
        return False
    kd = Path(kd)
    shutil.copyfile(Path(__file__).with_name("reset_chain_spread.tcl"), kd / "reset_chain_spread.tcl")
    mk = (kd / "config.mk").read_text()
    m_ = re.search(r"^export PRE_RESIZE_TCL = /work/(\S+)\s*$", mk, re.M)
    if m_ and (kd / m_.group(1)).is_file():
        with (kd / m_.group(1)).open("a") as f_:
            f_.write(RESET_CHAIN_SPREAD_HOOK)
        mk = mk.rstrip("\n") + "\n"
    elif m_:
        raise ValueError(f"reset_chain_spread: PRE_RESIZE_TCL {m_.group(1)} is not a kit file")
    else:
        mk = mk.rstrip("\n") + "\nexport PRE_RESIZE_TCL = /work/reset_chain_spread.tcl\n"
    (kd / "config.mk").write_text(mk + "# reset_replicate copy_depth chains are spread after global placement (reset_chain_spread.tcl)\n"
                                       "export OT_RESET_CHAIN_SPREAD = 1\n")
    return True


def place_regions_tcl(regions):
    """"region before cycle" (FABLE-CLOSURE-STRATEGY lever 5, FABLE-FIX-S81-GLUE 11-19): the Tcl data of the plan key
    partition_types.<type>.place_regions = [{name, inst_re, util (default 0.55), centre_um [x, y] | near_re | box_um [x0, y0, x1, y1],
    radius_um, kind fence (default) | soft, cone auto (default) | between | exact}] for
    place_regions.tcl (one placement region per named logic cone, sized for the target utilisation).  -> text, '' when absent.
    Regexes are Tcl braces-quoted, so a brace or a backslash-newline in one is refused here."""
    if not regions:
        return ""
    rows, seen = [], set()
    for r in regions:
        name, util = r["name"], float(r.get("util", 0.55))
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", name) or name in seen:
            raise ValueError(f"place_regions: bad or repeated region name {name!r}")
        seen.add(name)
        if not 0.1 <= util <= 0.9:
            raise ValueError(f"place_regions {name}: util {util} outside 0.1 .. 0.9")
        for k in ("inst_re", "near_re"):
            v = r.get(k, "")
            if any(c in v for c in "{}\n") or (k == "inst_re" and not v):
                raise ValueError(f"place_regions {name}: {k} is empty or has a brace / newline")
            re.compile(v)
        c = r.get("centre_um")
        if c is not None and r.get("near_re"):
            raise ValueError(f"place_regions {name}: centre_um and near_re are exclusive")
        x, y = (f"{float(c[0]):g}", f"{float(c[1]):g}") if c is not None else ("{}", "{}")
        row = f"  {{{name} {{{r['inst_re']}}} {util:g} {x} {y} {{{r.get('near_re', '')}}}"
        # PLACE-GROUP (FABLE-FIX-CONE-SCATTER 11-22, class LOCAL-CONE-SCATTER): optional kind / box_um / radius_um.  Rows without them
        # keep the 6-field form byte for byte (existing kits unchanged).  kind fence (default) keeps the region through DPL; soft steers
        # global placement only and is released before DPL (place_regions_release.tcl).  box_um = an explicit box (um, die coords);
        # radius_um = a box of side 2r around the centre (centre_um / near_re / cone macros / core centre); both grow to fit the cells.
        kind, box, rad, cone = r.get("kind", "fence"), r.get("box_um"), r.get("radius_um"), r.get("cone", "auto")
        if cone not in ("auto", "between", "exact"):
            raise ValueError(f"place_regions {name}: cone {cone!r} is not auto, between, or exact")
        if cone == "exact" and box is None:
            raise ValueError(f"place_regions {name}: exact membership requires an explicit box_um")
        if kind not in ("fence", "soft"):
            raise ValueError(f"place_regions {name}: kind {kind!r} is not fence or soft")
        if box is not None and rad is not None:
            raise ValueError(f"place_regions {name}: box_um and radius_um are exclusive")
        if box is not None:
            box = [float(v) for v in box]
            if len(box) != 4 or not (box[0] < box[2] and box[1] < box[3]):
                raise ValueError(f"place_regions {name}: box_um {box} is not [x0, y0, x1, y1] with x0 < x1, y0 < y1")
            if c is not None or r.get("near_re"):
                raise ValueError(f"place_regions {name}: box_um fixes the place; centre_um / near_re do not apply")
        if rad is not None and not float(rad) > 0:
            raise ValueError(f"place_regions {name}: radius_um {rad} must be > 0")
        if "kind" in r or box is not None or rad is not None or "cone" in r:
            bx = "{" + " ".join(f"{v:g}" for v in box) + "}" if box is not None else "{}"
            row += f" {kind} {bx} " + (f"{float(rad):g}" if rad is not None else "{}")
            # cone between (11-22): only the cells on member -> member paths join the group (place_regions_cone.tcl ot_pr_cone_between)
            if "cone" in r:
                row += f" {cone}"
        rows.append(row + "}")
    return "# GENERATED by gen_phys from partition_types.<type>.place_regions (place_regions.tcl)\nset ::ot_place_regions {\n" + "\n".join(rows) + "\n}\n"


PLACE_REGIONS_FILE_TOP = frozenset({"type", "regions", "replace"})
PLACE_REGIONS_FILE_ROW = frozenset({"name", "inst_re", "util", "centre_um", "near_re", "note", "kind", "box_um", "radius_um", "cone"})


def place_regions_hints(t, tn, path):
    """TOOLFIX hints file (COORD 12-24): the external place_regions of ONE type, merged into the kit's place_regions_data.tcl WITHOUT touching the plan
    (the plan sha, and with it BIND-PLAN-MISMATCH, stay as they are).  Gen env OT_PLACE_REGIONS_FILE (kit_wave: spec key place_regions_file).
    File = JSON {"type": "<tn>" (optional, must equal the type being built), "regions": [rows in the structure of partition_types.<type>.place_regions],
    "replace": ["plan region name", ...] (optional: those plan regions are dropped, everything else of the plan stays)}.
    Refused (ValueError, the gen stops): unreadable / not JSON / not an object, an unknown top-level or row key, a row that place_regions_tcl refuses,
    kind fixed (the file carries no fixed_sites), a hint name equal to a kept plan region, a replace name the plan does not have, a box_um / centre_um
    outside the partition outline [0, w] x [0, h].  -> (merged regions, record) ; record = {path, sha256, type, regions, replace, kept}."""
    import hashlib
    path = str(path)
    try:
        raw = Path(path).read_bytes()
        doc = json.loads(raw)
    except (OSError, ValueError) as e:
        raise ValueError(f"place_regions file {path}: unreadable or not JSON ({e})")
    if not isinstance(doc, dict) or not PLACE_REGIONS_FILE_TOP >= set(doc) or not isinstance(doc.get("regions"), list):
        raise ValueError(f"place_regions file {path}: must be an object with a 'regions' list and only the keys {sorted(PLACE_REGIONS_FILE_TOP)}")
    if doc.get("type", tn) != tn:
        raise ValueError(f"place_regions file {path}: is for type {doc.get('type')!r}, this kit builds {tn}")
    rep = doc.get("replace", [])
    plan_rows = list(t.get("place_regions") or [])
    have = {r["name"] for r in plan_rows}
    if not isinstance(rep, list) or not all(isinstance(x, str) for x in rep) or set(rep) - have:
        raise ValueError(f"place_regions file {path}: replace must name regions of the plan type {tn} (plan has {sorted(have)}); got {rep!r}")
    w, h = t["outline_um"]
    eps = 1e-6
    rows = []
    for r in doc["regions"]:
        if not isinstance(r, dict) or not isinstance(r.get("name"), str) or set(r) - PLACE_REGIONS_FILE_ROW:
            raise ValueError(f"place_regions file {path}: a region must be an object with a name and only the keys {sorted(PLACE_REGIONS_FILE_ROW)}; "
                             f"got {sorted(r) if isinstance(r, dict) else r!r}")
        if r.get("kind") == "fixed":
            raise ValueError(f"place_regions file {path}: region {r['name']}: kind fixed needs fixed_sites, which a hints file does not carry")
        b, c = r.get("box_um"), r.get("centre_um")
        if b is not None and not (isinstance(b, list) and len(b) == 4 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in b)
                                  and -eps <= b[0] and -eps <= b[1] and b[2] <= w + eps and b[3] <= h + eps):
            raise ValueError(f"place_regions file {path}: region {r['name']}: box_um {b} is not inside the partition outline [0, {w}] x [0, {h}]")
        if c is not None and not (isinstance(c, list) and len(c) == 2 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in c)
                                  and -eps <= c[0] <= w + eps and -eps <= c[1] <= h + eps):
            raise ValueError(f"place_regions file {path}: region {r['name']}: centre_um {c} is not inside the partition outline [0, {w}] x [0, {h}]")
        rows.append(dict(r))
    kept = [r for r in plan_rows if r["name"] not in rep]
    merged = kept + rows
    place_regions_tcl([r for r in merged if r.get("kind") != "fixed"])               # names unique across plan + hints, util / regex / box rules of every row (raises ValueError)
    sha = hashlib.sha256(raw).hexdigest()
    return merged, {"path": path, "sha256": sha, "type": tn, "regions": [r["name"] for r in rows], "replace": list(rep), "kept": [r["name"] for r in kept]}


def install_place_regions_file(kd, t, tn, path):
    """OT_PLACE_REGIONS_FILE set: merge it into the type's place_regions, write the kit (place_regions_data.tcl via install_place_regions) and the record
    K/place_regions_file.json (path, sha256, region names; kit_env_provenance.json carries it), print 'PLACE-REGIONS-FILE <sha12> <path>' -> config lines"""
    merged, rec = place_regions_hints(t, tn, path)
    cfg = install_place_regions(kd, merged)
    (Path(kd) / "place_regions_file.json").write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
    print(f"PLACE-REGIONS-FILE {rec['sha256'][:12]} {rec['path']}", flush=True)
    return cfg + [f"# PLACE-REGIONS-FILE sha256 {rec['sha256']} {rec['path']}: {len(rec['regions'])} hinted region(s), plan regions replaced: "
                  f"{','.join(rec['replace']) or 'none'} (the plan and its sha are unchanged)"]


def install_place_regions(kd, regions):
    """write place_regions_data.tcl + copy place_regions.tcl into the kit; absent key = nothing written, kit unchanged"""
    regions = [row for row in (regions or []) if row.get("kind") != "fixed"]
    text = place_regions_tcl(regions)
    if not text:
        return []
    (Path(kd) / "place_regions_data.tcl").write_text(text)
    for _f in ("place_regions.tcl", "place_regions_cone.tcl", "place_regions_inherit.tcl", "place_regions_release.tcl"):
        shutil.copyfile(Path(__file__).resolve().parent / _f, Path(kd) / _f)
    return [f"# PLACE-REGION (lever 5): {len(regions)} placement region(s) from the plan: " + ", ".join(r["name"] for r in regions)]


def install_gp_noconverge_gate(kd, cfg, die=None):
    """KW-FIX-44 PLACE-NOCONVERGE (COORD 11-10): PRE_RESIZE_TCL gate that ends the run at place when global placement
    stopped at the Nesterov iteration cap (GPL-1010) above overflow 0.1, before resize and DPL spend hours on it.
    The kit keeps a PRE_RESIZE_TCL of its own (no gate then); OT_GPL_NOCONV = 0 in the kit config turns the gate off."""
    if any(re.match(r"\s*(?:override\s+)?export\s+PRE_RESIZE_TCL\b", c) for c in cfg):
        return []
    here = Path(__file__).resolve().parent
    shutil.copyfile(here / "gp_noconverge_gate.tcl", kd / "gp_noconverge_gate.tcl")
    fo = place_max_fanout(die)
    shutil.copyfile(here.parent / "autopilot" / "gp_noconverge.py", kd / "gp_noconverge.py")
    shutil.copyfile(here / "place_wire_ratio.tcl", kd / "place_wire_ratio.tcl")      # lever 7: post-place zero-logic wire check (report-only)
    return ["# KW-FIX-44 PLACE-NOCONVERGE: GPL at its iteration cap with overflow > 0.1 ends the run before resize",
            "export PRE_RESIZE_TCL = /work/gp_noconverge_gate.tcl"] + (
        [f"# PLACE-HPWL (FABLE-PD-S81-STRIP): GPL exit HPWL > {hr} x the run minimum ends the run before resize",
         f"export OT_GPL_HPWL_RATIO = {hr}"] if (hr := gpl_hpwl_ratio(die)) else []) + (
        [f"# GPL-OVERFLOW (FABLE-PD-S81-STRIP pilot): global placement stops at overflow {ov:g}, not 0.1",
         f"export GLOBAL_PLACEMENT_ARGS = -overflow {ov:g}"] if (ov := gpl_overflow(die)) else []) + (
        [f"# KW-FIX-45 PLACE-FANOUT: place-stage repair_design limit (gp_noconverge_gate.tcl set_max_fanout)",
         f"export OT_PLACE_MAX_FANOUT = {fo}"] if fo else []) + (
        [f"# PLACE-SLEW (CORE-LIB-LIMITS-1330): design max_transition for place repair; hard-core pins have no liberty limit",
         f"export OT_PLACE_MAX_TRANSITION = {mt:g}"] if (mt := place_max_transition(die)) else [])


def probe_through(env=None):
    """PROBE-THROUGH-1122 (COORD 18:5x, "each fix exposes the next problem a day later"): OT_PROBE_THROUGH=1 in the gen environment makes a
    full-depth PROBE kit.  run_kit.sh runs past the triage stops (post-place PLACE-SETUP-STOP, post-CTS/GRT SETUP_TRIAGE and insertion band
    gate, FF structural hold gate, GRT policy gate, hop census) -- each is a line in K/PROBE_STOPS.log instead of a FAIL_* marker -- with GRT
    congestion allowed, then writes K/PROBE.json (probe_report.py: every failing class: setup paths by class, clock insertion vs target,
    congestion hotspots, hold, DRV).  signoff.py never signs a probe kit (reason probe_through).  Run it beside the real kit, never instead."""
    env = os.environ if env is None else env
    return env.get("OT_PROBE_THROUGH", "").strip() == "1"


def postplace_stop_ps(env=None):
    """PLACE-SETUP-STOP (FLEET-WATCH-1630, owner rule 11-20): the TT setup WNS (ps) below which a kit ends after detail place, else None.
    Default -300 (OT_POSTPLACE_SETUP_STOP_PS).  Only KIT-WAVE gens have it: run_item exports OT_KIT_WAVE=1 into the gen shell, so every kit a lane
    runs by hand (private kits, lane proofs, with or without OT_LANE) is exempt.  Exempt wave rows: re-sign rows (the pick tag _resign, spec
    resign, exported as OT_RESIGN=1) and rows flagged keep_going (item_env OT_KEEP_GOING=1); OT_POSTPLACE_SETUP_STOP=0 turns it off.  ECO rows
    run after route (the queue chain), hold-only failures are never measured here (only setup is), so neither needs a key."""
    env = os.environ if env is None else env
    if env.get("OT_KIT_WAVE", "").strip() != "1" or env.get("OT_LANE", "").strip():
        return None
    if env.get("OT_POSTPLACE_SETUP_STOP", "").strip() == "0" or env.get("OT_RESIGN", "").strip() == "1" or env.get("OT_KEEP_GOING", "").strip() == "1":
        return None
    v = env.get("OT_POSTPLACE_SETUP_STOP_PS", "").strip()
    try:
        r = float(v) if v else -300.0
    except ValueError:
        raise ValueError(f"OT_POSTPLACE_SETUP_STOP_PS must be a number (ps), got {v!r}") from None
    return r if r < 0 else None


def gpl_sparse_overflow(die=None, tn=None, env=None):
    """SPARSE EXIT (FABLE-FIX-S81-STRIP 11-16): the gen environment's OT_GPL_SPARSE_OVERFLOW (0 = off, else a number in
    (0, 1)) -> the Nesterov exit overflow of a sparse kit (face_flops.tcl OT_GPL_GUARD rule 3), else 0.25 on the S81 die
    and off elsewhere.  S81 strip leaves (movable util < 1 %): the phase from overflow 0.25 to the 0.10 default moved the
    median cell 98 um on t75 and left t47 / t75 / t8fix at 1.8-2.4 x the HPWL the run had reached; exit at 0.25 is
    1.026 x with 2.0 um average detailed-placement displacement.  Not measured on the other dies."""
    v = (os.environ if env is None else env).get("OT_GPL_SPARSE_OVERFLOW", "").strip()
    if v:
        try:
            r = float(v)
        except ValueError:
            raise ValueError(f"OT_GPL_SPARSE_OVERFLOW must be a number (0 = off, else in (0, 1)), got {v!r}") from None
        if not 0 <= r < 1:
            raise ValueError(f"OT_GPL_SPARSE_OVERFLOW must be 0 (off) or in (0, 1), got {v!r}")
        return r or None
    # FLOW-NOADV-R2 11-20 (FABLE-FIX-HEAD-SERDES-R2): the S81 die by EXACT name.  The prefix test also matched s81_head, so every HEAD
    # kit (hd_serdes: signed sd9g3 kit -1316 ps / GRT overflow 1428 with the exit) stopped global place at overflow 0.25 / 0.29
    # FLOW-NOADV-R3 11-20 (COORD, FABLE-FIX-HEAD-SERDES-R2): the default is for the S81 STRIP LEAVES it was measured on (t47 / t75 / t8fix),
    # not every S81 type.  Archived signed slice_station kits (5 types with and without it, same cores): place WNS -128 ps mean with the
    # exit (-110 vs +117 on t8, 38 vs 128 on t42, 23 vs 129 on t40), wire +5 %, CTS WNS -19 ps; 5 of 13 with it have negative place WNS
    # against 1 of 32 without.  An explicit OT_GPL_SPARSE_OVERFLOW above still applies to any die and type.  tn=None keeps the die rule.
    # S81-SVC-HPWL-CLASS 12-16 (COORD): the svc_lo dsdv service types (GPL_SVC_LO_RE) take the exit too, but only OPT-IN
    # (SVC_LO_RECIPE_FLAG; see gpl_svc_lo_recipe_on).  Their movable utilisation (6.8-7.4 %) sits above the 5 % sparse default, so
    # routability-driven GPL ran, reverted (GPL-0087/0089) and left HPWL 1.4-11 x the converged minimum; with the class sparse threshold
    # (gpl_sparse_util_cfg) and no exit, the late Nesterov phase (overflow 0.25 -> 0.20) cost t5 +27 % and diverged on t1 VID1
    # (HPWL 6.35e7 at overflow 0.246 -> 2.56e8, PLACE-HPWL 4.04 x).  With the exit, w__t1 arm A legalised (DPL 2 h 10 min, max
    # displacement 112.5 um) and went on to CTS.
    if str(die or "") != "s81":
        return None
    if tn is not None and not (str(tn).startswith("ot_s81sl_leaf")
                               or (GPL_SVC_LO_RE.match(str(tn)) and gpl_svc_lo_recipe_on(env))):
        return None
    return 0.25


# S81-SVC-HPWL-CLASS 12-16: the svc_lo class recipe is OPT-IN, off by default (AGENTS.md: "sits behind an opt-in parameter, off by
# default, until its exact gate passes").  Its gate is one matched unit built with it reaching routed export + DRC 0 + timing pass; the
# measured evidence stops at CTS (w__t1 arm A legalised and entered CTS).  Unset / off -> every kit is byte-identical to before.
SVC_LO_RECIPE_FLAG = "OT_GPL_SVC_LO_RECIPE"


# OT_GPL_PLAIN_OPTIN: explicit opt-in that lets ANY type (with or without ft_slots) take plain global placement (as --gpl-plain does for pure-FT
# corridor kits).  Off by default: plain GPL drops timing-driven repair-buffer keeping, so the explicit --gpl-plain refusal stays for non-FT kits.
GPL_PLAIN_OPTIN_FLAG = "OT_GPL_PLAIN_OPTIN"


def gpl_plain_optin_on(env=None):
    """True when the gen env opts a type (any) into plain GPL (OT_GPL_PLAIN_OPTIN=1)."""
    env = os.environ if env is None else env
    return str(env.get(GPL_PLAIN_OPTIN_FLAG, "")).strip().lower() in ("1", "true", "on", "yes")


def gpl_svc_lo_recipe_on(env=None):
    """True when the gen env opts this kit into the svc_lo class recipe (OT_GPL_SVC_LO_RECIPE=1)."""
    env = os.environ if env is None else env
    return str(env.get(SVC_LO_RECIPE_FLAG, "")).strip().lower() in ("1", "true", "on", "yes")


def gpl_svc_lo_recipe(die=None, tn=None, env=None, gpl_plain=False):
    """True when the svc_lo class recipe is what the kit runs: opted in (gpl_svc_lo_recipe_on), die s81, a GPL_SVC_LO_RE type, neither
    OT_GPL_SPARSE_UTIL nor OT_GPL_SPARSE_OVERFLOW set in the gen env (an explicit value, 0 included, replaces the class default) and not a
    --gpl-plain kit (no timing-driven GPL to keep).  Only then do config.mk and the 3_3 log name the recipe (OT_GPL_RECIPE)."""
    env = os.environ if env is None else env
    return bool(str(die or "") == "s81" and GPL_SVC_LO_RE.match(str(tn or "")) and not gpl_plain and gpl_svc_lo_recipe_on(env)
                and not str(env.get("OT_GPL_SPARSE_UTIL", "")).strip() and not str(env.get("OT_GPL_SPARSE_OVERFLOW", "")).strip())


def gpl_sparse_overflow_cfg(die=None, tn=None, gpl_plain=False, env=None):
    """config.mk lines of the sparse exit (none when it is off)."""
    v = gpl_sparse_overflow(die, tn, env)
    if not v:
        return []
    if gpl_svc_lo_recipe(die, tn, env, gpl_plain):
        return [f"# SVC-LO CLASS RECIPE (S81-SVC-HPWL-CLASS 12-16): sparse rule at {SVC_LO_SPARSE_UTIL} + SPARSE EXIT {v:g}: global placement stops",
                "# before the late Nesterov phase that diverged on t1 VID1 (PLACE-HPWL 4.04 x); timing-driven GPL kept",
                f"export OT_GPL_SPARSE_OVERFLOW = {v:g}"]
    return [f"# SPARSE EXIT (FABLE-FIX-S81-STRIP): a sparse kit leaves global placement at overflow {v:g}, before the die-scale drift",
            f"export OT_GPL_SPARSE_OVERFLOW = {v:g}"]


GPL_ROUTE_LEAF_RE = re.compile(r"^ot_s81sl_(kv_)?leaf__")
# S81-SVC-HPWL-CLASS 12-16: the svc_lo dsdv service types (svc_lo_dsdv_svc_rs__t1..t7, svc_lo_dsdv_svc_rs_w__t1) on die s81
GPL_SVC_LO_RE = re.compile(r"^svc_lo_dsdv_svc_rs(_w)?__t\d+$")
SVC_LO_SPARSE_UTIL = "0.10"     # the class reads 6.8-7.4 % movable util; 0.10 keeps every member on the sparse branch (COORD 12-16)


def gpl_sparse_util_cfg(die=None, tn=None, env=None, gpl_plain=False):
    """ROUTABILITY-DRIVEN GPL BY DEFAULT FOR S81 LEAVES (S81-ROWS-R2/LEAF 12-02): face_flops.tcl drops routability-driven global placement
    for a kit whose movable utilisation is under OT_GPL_SPARSE_UTIL (default 5 %).  Every S81 leaf (movable util 0.7 %) took that branch, so no
    congestion feedback ran and t70 / t35 / kv_leaf t4 placed a 0.93-density cell pile beside an SRAM bank (GRT-0116, overflow 2203).  For die s81
    types ot_s81sl_leaf__* / ot_s81sl_kv_leaf__* config.mk now exports OT_GPL_SPARSE_UTIL = 0 (rule off, routability-driven GPL on whatever the
    utilisation; the GPL-0305 plain retry stays). An explicit OT_GPL_SPARSE_UTIL is exported for every type: n > 0 sets the sparse
    threshold and 0 disables it. Other dies and types keep their existing default when the env is unset or blank.
    S81-SVC-HPWL-CLASS 12-16 (COORD): die s81 svc_lo dsdv service types (GPL_SVC_LO_RE, movable util 6.8-7.4 %) export
    SVC_LO_SPARSE_UTIL (0.10) when the kit OPTS IN with OT_GPL_SVC_LO_RECIPE=1 (gpl_svc_lo_recipe_on): under the 5 % face_flops default
    their routability-driven GPL reverted (GPL-0087/0089) and left HPWL 1.4-11 x the converged minimum.  Opted in, the class also takes
    the sparse exit (gpl_sparse_overflow).  Unset / off -> no line, kit byte-identical."""
    env = os.environ if env is None else env
    leaf = die == "s81" and GPL_ROUTE_LEAF_RE.match(str(tn or ""))
    svc = die == "s81" and GPL_SVC_LO_RE.match(str(tn or "")) and gpl_svc_lo_recipe_on(env)
    given = str(env.get("OT_GPL_SPARSE_UTIL", "")).strip()
    v = given or ("0" if leaf else SVC_LO_SPARSE_UTIL if svc else "")
    if not v:
        return []
    try:
        r = float(v)
    except ValueError:
        raise ValueError(f"OT_GPL_SPARSE_UTIL must be a number >= 0 (0 = routability-driven GPL on), got {v!r}") from None
    if not 0 <= r < float("inf"):
        raise ValueError(f"OT_GPL_SPARSE_UTIL must be a number >= 0 (0 = routability-driven GPL on), got {v!r}")
    line = f"export OT_GPL_SPARSE_UTIL = {v}"
    if svc and not given:
        out = [f"# SVC-LO CLASS SPARSE RULE (S81-SVC-HPWL-CLASS 12-16): threshold {SVC_LO_SPARSE_UTIL} (class movable util 6.8-7.4 %; routability-driven",
               "# GPL reverted and inflated HPWL under the 5 % default); OT_GPL_SPARSE_UTIL in the gen env overrides", line]
        return out + (["export OT_GPL_RECIPE = svc_lo_sparse_exit"] if gpl_svc_lo_recipe(die, tn, env, gpl_plain) else [])
    if not leaf:
        return [line]
    return ["# S81 LEAF (S81-ROWS-R2/LEAF): routability-driven GPL on whatever the movable utilisation (OT_GPL_SPARSE_UTIL = n > 0 restores the sparse rule)",
            line]


def firm_resize_freeze_cfg(env=None, kd=None):
    """FIRM-RESIZE-FREEZE DEFAULT ON FOR NEW KITS (TOOLFIX 12-23, COORD after KV-WIDE's sys_c finding): repair_design in the 3_5 hook resized FIRM
    std cells AFTER the release check and they grew into fixed neighbours (sys_c: 14 cells, INVx8 -> CKINVDCx20 beside a FIRM cell).  face_flops.tcl
    (ot_firm_resize_guard, 3_3) records the master of every at-risk FIRM cell in $RESULTS_DIR/ot_firm_size_lock.txt and face_flops_release.tcl
    (ot_firm_size_restore, 3_5) swaps them back; both only run with OT_FIRM_RESIZE_FREEZE = 1.  config.mk of a NEWLY generated kit now exports it.
    A kit that already exists keeps its config.mk (no line added, a re-run of it is unchanged); gen env OT_FIRM_RESIZE_FREEZE=0 is the switch
    (no line, kit as before).  Any other non-empty value is refused.
    REGENERATION OF AN EXISTING KIT FOLDER (PR-REVIEW on #862): write_type_kit rewrites config.mk, and a new line would change the recorded config sha of
    counted units (kit_resume then redoes them from placement).  So when the setting is NOT explicit and kd/config.mk already exists without the key, no line is
    added (old behaviour) and one line says so; an explicit OT_FIRM_RESIZE_FREEZE=0|1 always wins; a brand-new kit folder gets 1."""
    env = os.environ if env is None else env
    v = str(env.get("OT_FIRM_RESIZE_FREEZE", "")).strip()
    if v == "0":
        return []
    if v not in ("", "1"):
        raise ValueError(f"OT_FIRM_RESIZE_FREEZE must be 0 (off) or 1 (on, the default), got {v!r}")
    old = Path(kd) / "config.mk" if kd is not None else None
    if not v and old is not None and old.is_file() and not re.search(r"^\s*export\s+OT_FIRM_RESIZE_FREEZE\b", old.read_text(errors="replace"), re.M):
        print(f"OT_FIRM_RESIZE_FREEZE: existing kit {Path(kd).name} has a config.mk without the key: not added (config sha unchanged); set OT_FIRM_RESIZE_FREEZE=1 to add it")
        return []
    return ["# FIRM RESIZE FREEZE (TOOLFIX 12-23): the 3_3 guard writes ot_firm_size_lock.txt, the 3_5 hook restores those masters after repair_design; "
            "gen env OT_FIRM_RESIZE_FREEZE=0 turns it off",
            "export OT_FIRM_RESIZE_FREEZE = 1"]


def gpl_sparse_spread_cfg(env=None):
    """SPARSE SPREAD (face_flops.tcl OT_GPL_GUARD, opt-in): config.mk exports of OT_GPL_SPARSE_DENSITY / OT_GPL_SPARSE_PAD from the gen env.
    face_flops.tcl reads both from $::env, so without the export a kit-wave item_env / A-B key never reached the flow (KV-STREET 11-29:
    the arm was refused ENV-EFFECT KNOB-NOT-REACHED).  Unset or empty -> no line (kit unchanged)."""
    env = os.environ if env is None else env
    out = []
    for k, line in (("OT_GPL_SPARSE_DENSITY", "export OT_GPL_SPARSE_DENSITY = {}"), ("OT_GPL_SPARSE_PAD", "export OT_GPL_SPARSE_PAD = {}")):
        v = str(env.get(k, "")).strip()
        if not v:
            continue
        try:
            r = float(v)
        except ValueError:
            raise ValueError(f"{k} must be a number >= 0, got {v!r}") from None
        if not 0 <= r < float("inf"):
            raise ValueError(f"{k} must be a number >= 0, got {v!r}")
        out.append(line.format(v))
    return ["# SPARSE SPREAD (opt-in): density cap / cell padding of a sparse kit global placement"] + out if out else []


def gpl_hpwl_ratio(die=None):
    """PLACE-HPWL (FABLE-PD-S81-STRIP 11-16): the gen environment's OT_GPL_HPWL_RATIO (a number > 1; 0 = off) -> the kit's
    PLACE-HPWL limit, else 1.3 on the S81 die (strip leaves t47 / t75 / t8fix diverged to 1.8-2.4 x, good leaves 1.01-1.05)
    and off elsewhere: other dies' exit / minimum ratio is not yet measured (their table minimum can sit at a clustered
    initial placement)."""
    v = os.environ.get("OT_GPL_HPWL_RATIO", "").strip()
    if v:
        try:
            r = float(v)
        except ValueError:
            raise ValueError(f"OT_GPL_HPWL_RATIO must be a number (0 = off, else > 1), got {v!r}") from None
        if r != 0 and r <= 1:
            raise ValueError(f"OT_GPL_HPWL_RATIO must be 0 (off) or > 1, got {v!r}")
        return r or None
    # HEAD-PLAN-R4 11-17: the S81 die by exact name; the old prefix test (split("_")[0] == "s81") also matched s81_head,
    # whose hd_tile stopped at 2.26 x a clustered-start minimum (the unmeasured-die case this docstring keeps off)
    return 1.3 if str(die or "") == "s81" else None


def gpl_overflow(die=None):
    """GPL-OVERFLOW (FABLE-PD-S81-STRIP 11-16): global placement target overflow for the kit (ORFS GLOBAL_PLACEMENT_ARGS
    -overflow).  Gen env OT_GPL_OVERFLOW (0 < v < 1; 0 = off, ORFS default 0.1) wins, else 0.2 on the S81 die, off
    elsewhere.  S81 strip leaves at 0.7 % movable util spent the last Nesterov phase (overflow 0.2 -> 0.1) pushing logic out
    of the bins that FIRM ring / station flops fill: HPWL x1.6-2.4.  Place-only pilot from the same 3_2 (gpl_pilot):
    t47 exit/min 2.36 -> 1.26, DPL HPWL 2.59e7 -> 1.40e7 um, CTS read (x1.45) -3956 ps / 15,893 paths -> -1320 / 1,773;
    t75 1.91 -> 1.06, 2.66e7 -> 1.51e7, -1454 / 10,091 -> -1191 / 1,324 (ring class gone).  timing-driven off, keep 0
    and density 0.65 / 0.9 did not converge (1.30-2.07)."""
    v = os.environ.get("OT_GPL_OVERFLOW", "").strip()
    if v:
        try:
            r = float(v)
        except ValueError:
            raise ValueError(f"OT_GPL_OVERFLOW must be a number (0 = off, else 0 < v < 1), got {v!r}") from None
        if r != 0 and not 0 < r < 1:
            raise ValueError(f"OT_GPL_OVERFLOW must be 0 (off) or 0 < v < 1, got {v!r}")
        return r or None
    return 0.2 if str(die or "") == "s81" else None            # exact name: s81_head is not the S81 strip (FLOW-NOADV-R2 11-20)


def place_max_fanout(die=None):
    """KW-FIX-45 PLACE-FANOUT (COORD 11-12, VISLAYOUT2-QC coll_n): the gen environment's OT_PLACE_MAX_FANOUT (a positive
    integer from the die's gen_env / item_env) -> the kit's place-stage fanout limit, else the R-FLOW default 32 for a
    die plan in RFLOW_DIES (0 = off elsewhere).
    coll_n s25: codec bank-select flops (g_bank[*].u_store.hit_age*) fanned through placement buffers to 60+ loads, 209 TT
    slew pins up to 397 ps (limit 320) at sign-off, whose FANOUT_MAX 64 is a WARN only.  The limit goes into the STA
    session before the place repair_design (PRE_RESIZE gate), so repair_design splits the wide nets there; write_sdc
    carries it to the later repair_design passes.  Sign-off reads the kit's own constraint.sdc: no gate changes."""
    v = os.environ.get("OT_PLACE_MAX_FANOUT", "").strip()
    if not v:
        return RFLOW["place_max_fanout"] if rflow_on(die) else 0   # R-FLOW 11-13: 32 for the RFLOW_DIES classes
    if not v.isdigit() or not 2 <= int(v) <= 1000:
        raise ValueError(f"OT_PLACE_MAX_FANOUT must be an integer 2..1000, got {v!r}")
    return int(v)


def tap_core_direct(clock=None):
    """CORE-DIRECT (FABLE-FIX-KV-HGI 11-20): True when the kit's tap_balance.tcl must not pad a direct core tap.
    An early core tap (clock.core_taps, port clk_c<k>) of the KV head cores is a die-spine port at the core centre, right
    over the core's M5 clock pin.  tap_balance.tcl pads every tap more than local_tol_ps (10) under the plan insertion with
    BUFx4 cells seeded at the tap port; inside a 216-um core they legalise outside it, so one "18 ps" stage is a wire out
    of the core and back: kv3_hgi_v1 kR clk_c13 effective 230 -> 312 ps at placement RC, and at GRT RC the core pin sat
    381 ps (FF) behind its port: 5,105 head-core front pins failed hold to -277.6 ps and the core outputs lost the same
    time in setup.  With the rule on, such a tap keeps its direct connection (shortfall logged as OT_TAP_CORE_DIRECT).
    Opt-in, so no bound kit changes: plan clock.core_tap_direct true, or OT_TAP_CORE_DIRECT=1 in the gen environment
    (kit_wave die_gen_env); OT_TAP_CORE_DIRECT=0 forces it off."""
    v = os.environ.get("OT_TAP_CORE_DIRECT", "").strip()
    if v not in ("", "0", "1"):
        raise ValueError(f"OT_TAP_CORE_DIRECT must be 0 or 1, got {v!r}")
    if v:
        return v == "1"
    return bool((clock or {}).get("core_tap_direct", False))


def place_max_transition(die=None):
    """PLACE-SLEW (CORE-LIB-LIMITS-1330, FABLE-CLOSURE-1315 lever 1): the gen environment's OT_PLACE_MAX_TRANSITION (ps;
    0 = off, else 20..2000) -> set_max_transition on the design before the place repair_design (PRE_RESIZE hook), else
    320 on every die (COORD 11-20 after the legalized t60 proof: place WNS -1,123 -> -393, TNS -59,496 -> -14,087).
    The hard-core view libs are write_timing_model ETMs with no max_transition / max_capacitance, and OpenSTA checks a
    slew limit at the load pin from that pin's own library: a net whose loads are core input pins had no limit to
    violate, so repair_design left it as one wire (S81 leaf t60 u_vsw/o_f -> u_vs/sw_fi, 66 bits, 423 um: 5.0 ns slew,
    1,576 ps wire; kv_leaf t1/t4, leaf t57/t43, slice C t9 the same class).  320 equals the ASAP7 stdcell
    default_max_transition, and OpenSTA takes the tighter of the design and liberty limits, so stdcell pins are unchanged.
    write_sdc carries the limit to the later repair passes; sign-off reads the kit's own constraint.sdc (no gate change)."""
    v = os.environ.get("OT_PLACE_MAX_TRANSITION", "").strip()
    if not v:
        return RFLOW["place_max_transition"]
    try:
        r = float(v)
    except ValueError:
        raise ValueError(f"OT_PLACE_MAX_TRANSITION must be a number of ps (0 = off, else 20..2000), got {v!r}") from None
    if r != 0 and not 20 <= r <= 2000:
        raise ValueError(f"OT_PLACE_MAX_TRANSITION must be 0 (off) or 20..2000 ps, got {v!r}")
    return r or 0


RUN_KIT = r"""#!/bin/bash
# GENERATED by gen.py phys. Pre-floorplan gates fail closed. CTS is measured at
# FF before hold repair; structural failures return before global/detail route.
# grt is a measurement screen through standard GRT repair/policy, never DRT, abstract or signoff.
# Heavy: run_kit.sh KITDIR [GOAL=route] [MEM_GB=16] [CPUS=8] through ot-run.
# Kit IR (CRASH-TRIAGE 10-25): 6_report PDNSim is deferred (partition_ir.py; IR NOT_RUN in the kit, run it with
# partition_ir.py sidecar KIT --mem-gb 64 --threads 8).  OT_KIT_IR=inline restores the in-route analysis.
# LEC (10-24): lec.py proves the Yosys netlist equivalent to the kit RTL read with the OTHER HDL frontend, right after
# face_guard: NOT EQUIVALENT stops the kit; UNPROVEN / tool error is a warning in lec/lec.json.  FLOW-21 11-01: by
# default it runs beside place/CTS/route (lec_async.sh) and a NOT EQUIVALENT stops the route where it is.
# Gate exit codes (classify by the FAIL_PREFLOOR / FAIL_POSTCTS marker text): 3 selrange, 4 FF structural hold gate,
# 5 LEC NOT EQUIVALENT, 6 pre-route insertion gate (FLOW 10-25), 7 reg_fanout (FLOW-CANARY 10-25: register > 64 data
# loads on the Yosys netlist = replicas merged by Yosys); other non-zero = sdc_lint / face_guard / flow step rc.
# KW-FIX-4 11-03 (COORD 12:01): an OpenROAD crash in the GRT-RC tap pre-pass (tapbal_grt.tcl; 'Signal N received', e.g.
# the SIGABRT in sta::RequiredCmp::requiredSet on HEAD hd_st_str / hd_st_n3_transit) is a tool failure, not a design
# verdict: 4_cts.odb is restored from the pre-pass copy and the kit takes the plain GRT path (OT_TAPBAL_FALLBACK line,
# tapbal_fallback.log).  'export OT_TAPBAL_FALLBACK = 0' in config.mk keeps the old FAIL_POSTCTS stop.
# KW-FIX-4/BAND 11-03 (OWNER 19:12, all dies): the pre-route insertion gate (post-CTS gate TT/FF on 5_1_grt.odb) is
# ADVISORY: a FAIL line prints OT_POSTCTS_ADVISORY (postcts_advisory.log), no FAIL_POSTCTS / rc 6, the kit routes on and
# signoff.py records the band as signoff.json insertion_band.  'export OT_POSTCTS_BAND_GATE = 1' restores the stop.
# The FF structural hold gate (OT_HOLD_GATE, rc 4) is unchanged.
set -uo pipefail
K=$(cd "$1" && pwd); GOAL=${2:-route}; MEM=${3:-16}; CPUS=${4:-8}
# LAYER-DEFAULT 12-17 CEILING-GUARD (OWNER: the default routing stack is M1-M9, M1-M8 is never attempted): a refusal check only, no physical step, judged here so a run
# OUTSIDE ot-run is judged too (ot-run's admission, tools/fleet/ot_m12_hold.py, is the same rule).  Any goal but synth / floorplan / place / geom / cts routes (the
# default goal is route; the goal is read case-insensitively).  The kit's effective signal ceiling = the lower of config.mk MAX_ROUTING_LAYER (unset = M7, the platform
# default) and OT_CONS_SIGNAL_MAX; below M9 it stops (exit 17) unless a reason is on record: OT_ALLOW_LOW_STACK=1 + OT_ALLOW_LOW_STACK_REASON in the environment, or
# K/stack_ceiling.json low_stack_reason.  There is no opt-out switch.  An unreadable config.mk stops too.  # KWRS-BEGIN
case "$(printf %s "$GOAL" | tr 'A-Z' 'a-z')" in synth|floorplan|place|geom|cts) ;; *)
  python3 -I - "$K" <<'LSG_EOF' >&2 || { echo "run_kit: CEILING-GUARD refused (LAYER-DEFAULT 12-17): goal $GOAL on a kit below the default stack M1-M9; convert it (m9apply.py / regenerate) or record OT_ALLOW_LOW_STACK=1 OT_ALLOW_LOW_STACK_REASON=<reason>" >&2; exit 17; }
import json, os, re, sys
k = sys.argv[1]
def last(t, key):
    h = re.findall(r'(?m)^(?:override\s+)?export\s+' + key + r'\s*[:?]?=\s*M(\d+)\s*$', t)
    return int(h[-1]) if h else None
try:
    cfg = open(k + '/config.mk').read()
except OSError as e:
    print('CEILING-GUARD: config.mk unreadable (%s)' % e); sys.exit(3)
mx, cs = last(cfg, 'MAX_ROUTING_LAYER'), last(cfg, 'OT_CONS_SIGNAL_MAX')
eff = min(mx if mx is not None else 7, cs if cs is not None else 99)
if eff >= 9:
    sys.exit(0)
why = os.environ.get('OT_ALLOW_LOW_STACK_REASON', '').strip() if os.environ.get('OT_ALLOW_LOW_STACK', '').strip() == '1' else ''
if not why:
    try:
        rec = json.load(open(k + '/stack_ceiling.json'))
        why = str(rec.get('low_stack_reason') or '').strip()
        sc = rec.get('low_stack_scope')       # the stage-2 sign-off receipt: this path, under OT_STAGE=2, nothing else
        if sc is not None and not (os.environ.get('OT_STAGE') == '2' and isinstance(sc, dict) and sc.get('scope') == 'stage2' and os.path.realpath(str(sc.get('path'))) == os.path.realpath(k)):
            why = ''
    except (OSError, ValueError, AttributeError):
        why = ''
if why:
    print('CEILING-GUARD: low-stack override on record: ' + why); sys.exit(0)
print('CEILING-GUARD: effective signal ceiling M%d (MAX_ROUTING_LAYER %s, OT_CONS_SIGNAL_MAX %s) is below the default stack M1-M9 and no reason is on record' % (eff, mx if mx is not None else 'unset (M7)', cs if cs is not None else 'unset'))
sys.exit(3)
LSG_EOF
  ;; esac
# KWRS-END
# AUTO-RESUME block (FLOW-FIX-2045; S81-GEOM-OPUS 39ed0e56: an in-place restart with no resume.json redid floorplan onward): a kit that already has stage results and no wave resume plan gets K/resume.json for
# the newest valid step (complete, passed, inputs not newer); OT_RESUME=0 opts out; any doubt = the full flow as before.  Refusal-free; no physical step  # KWRS-BEGIN
# FLEET-OPS 11-25 (F-06): a kit whose physical/ holds a symlink into another lane's scratch tree is reported (1 h), then refused; OT_SEAL_GATE=0 disables
if [ -f "$K/seal_gate.py" ]; then python3 -I "$K/seal_gate.py" "$K" run_kit >&2; [ $? = 4 ] && { echo "run_kit: SEAL-GATE refused (symlink into another scratch tree)" >&2; exit 4; }; fi
# FLOW-RESUME 12-06 (COL-TILES ET01..ET04: rc 6 after CTS, the kit copy had no signoff_profile.py): the sign-off bundle is whole before the first physical step; a missing member is copied
# from the run's rt snapshot, else the run stops here (exit 15, KIT_TOOLS_MISSING) instead of hours later; OT_TOOLCHECK=0 opts out
if [ "${OT_TOOLCHECK:-1}" != 0 ] && [ -f "$K/kit_resume.py" ] && grep -q '"toolcheck"' "$K/kit_resume.py"; then python3 -I "$K/kit_resume.py" toolcheck "$K" >&2 || { [ $? = 15 ] && { echo "FAIL_PREFLOOR KIT_TOOLS_MISSING (sign-off bundle incomplete; see the line above)" | tee -a "$K/FAIL_PREFLOOR"; exit 15; }; }; fi
if [ "${OT_RESUME:-1}" != 0 ] && [ ! -f "$K/.no_auto_resume" ] && [ -f "$K/kit_resume.py" ] && [ "$GOAL" != synth ] && ls "$K"/run/results/asap7/*/base/1_synth.odb >/dev/null 2>&1; then
  python3 -I "$K/kit_resume.py" auto "$K" "$GOAL" >&2 || true
fi
# KWRS-END
# RESYNTH-GUARD block: a refusal check only, no physical step, so it stays outside the resume runner fingerprint  # KWRS-BEGIN
# KW-FIX-32 RESYNTH-GUARD (COORD 20:2x, DIE-QC-91 20:15): a kit assembled by copying stage checkpoints (cp -p keeps the
# old mtimes) re-synthesises under a make-chain goal when config.mk / sdc / rtl are newer than the restored results, so
# the proved netlist silently changes inside the same kit.  Kits that restored results and have no stage-resume plan
# (resume.json = the do-* path) refuse instead; fresh kits (no results yet) and GOAL=synth are unchanged.
if [ "$GOAL" != synth ] && [ "${OT_ALLOW_RESYNTH:-0}" != 1 ] && [ ! -f "$K/resume.json" ]; then
  RG_O=$(ls -tr "$K"/run/results/asap7/*/base/1_*.v "$K"/run/results/asap7/*/base/[2-5]_*.odb 2>/dev/null | head -1)
  if [ -n "$RG_O" ]; then
    RG_N=$(find "$K/config.mk" "$K"/*.sdc "$K/rtl" -type f -newer "$RG_O" 2>/dev/null | head -3 | tr '\n' ' ')
    if [ -n "$RG_N" ]; then
      echo "RESYNTH-GUARD: make goal $GOAL would rebuild from synth: ${RG_N}newer than the restored $(basename "$RG_O"); drive this kit with do-* targets (or OT_ALLOW_RESYNTH=1 to rebuild it)" >&2
      exit 12
    fi
  fi
fi
# KWRS-END
# KIT-REPORTS block (FLOW-FIX-2045; COORD, FABLE-FIX-S81-SERDES: H23 / H25 carried H21's tt_setup_repair_grt.log): reports older than this kit's own synthesis start (or present before it has synthesised) are
# copies from another kit; move them to stale_reports/ so no reader quotes them.  Refusal-free; no physical step  # KWRS-BEGIN
[ ! -f "$K/kit_reports.py" ] || python3 -I "$K/kit_reports.py" quarantine "$K" >&2 || true
# KWRS-END
# STAGE-CAP block (COORD 11-17, FLEET-OPS-R): bounds the stage ODBs this kit writes from now on; refusal-free, no physical step  # KWRS-BEGIN
# Keeps 1_synth, the step boundaries (2_floorplan 3_place 4_cts 5_1_grt = diagnosis anchors) and the latest final; drops the
# other intermediates once the successor stage is written (stage_odb_cap.py).  OT_KEEP_STAGE_ODBS=1 or K/.keep_stage_odbs opts out.
if [ "${OT_KEEP_STAGE_ODBS:-0}" != 1 ] && [ ! -f "$K/.keep_stage_odbs" ] && [ -f "$K/stage_odb_cap.py" ]; then
  nohup python3 -I "$K/stage_odb_cap.py" --watch "$K/run/results/asap7" --kit "$K" --max-hours 36 --parent $$ >>"$K/stage_odb_cap.log" 2>&1 </dev/null &
fi
# KWRS-END
# STAGE-ODB-GUARD (FLOW-FIX-2045, FABLE-PD-HEAD-2040): older STAGE-CAP watchers deleted 2_x / 3_x / 4_1 ODBs that make lists as prerequisites; say so when this run starts on such a kit  # KWRS-BEGIN
[ ! -f "$K/stage_odb_cap.py" ] || python3 -I "$K/stage_odb_cap.py" --guard "$K" --need 5_1_grt.odb >&2 || exit 13
# KWRS-END
# ENV-PROVENANCE block (FLOW-PROC-A 11-21, FABLE-FLOW-0800 a: 7+ private kits ran on hand-written env subsets): before place, the kit's gen env  # KWRS-BEGIN
# must be its wave env (K/kit_env_provenance.json, written by kit_wave.py run-item; private kits come from kit_wave.py private-spec) up to
# plan-derived keys and the spec's declared A/B keys.  A refusal check only (exit 14, FAIL_PREFLOOR ENV-PROVENANCE); a placed kit only warns.
if [ "$GOAL" != synth ] && [ -f "$K/env_provenance.py" ]; then
  EPV=$(python3 -I "$K/env_provenance.py" check "$K" 2>&1); EPR=$?; echo "$EPV" >&2
  if [ $EPR = 14 ]; then case "${OT_STAGE:-$(head -1 "$K/stage" 2>/dev/null)}" in 2|3) echo "FAIL_PREFLOOR $(echo "$EPV" | grep -m1 'ENV-PROVENANCE FAIL' | cut -c1-500)" | tee -a "$K/FAIL_PREFLOOR"; exit 14;; *) echo "STAGE1-ADVISORY ENV-PROVENANCE: $(echo "$EPV" | grep -m1 'ENV-PROVENANCE FAIL' | cut -c1-300) (provenance record is paperwork: not a stop in stage 1; OT_STAGE=2 restores it)" | tee -a "$K/STAGE1_ADVISORY.log" >&2;; esac; fi
elif [ "$GOAL" != synth ] && [ "${K#*/kit-wave/}" = "$K" ] && [ -f "${OT_RT_TOOLS:-/srv/opentallas-scratch2/claude/rt/current/tools}/autopilot/env_provenance.py" ]; then
  # FLOW-OPS-0900 (FABLE-FLOW-0745 g): a kit with no checker copy that is not a kit-wave attempt (gen_phys run by hand) is judged by the rt copy
  EPV=$(python3 -I "${OT_RT_TOOLS:-/srv/opentallas-scratch2/claude/rt/current/tools}/autopilot/env_provenance.py" check "$K" 2>&1); EPR=$?; echo "$EPV" >&2
  if [ $EPR = 14 ]; then case "${OT_STAGE:-$(head -1 "$K/stage" 2>/dev/null)}" in 2|3) echo "FAIL_PREFLOOR $(echo "$EPV" | grep -m1 'ENV-PROVENANCE FAIL' | cut -c1-500)" | tee -a "$K/FAIL_PREFLOOR"; exit 14;; *) echo "STAGE1-ADVISORY ENV-PROVENANCE: $(echo "$EPV" | grep -m1 'ENV-PROVENANCE FAIL' | cut -c1-300) (provenance record is paperwork: not a stop in stage 1; OT_STAGE=2 restores it)" | tee -a "$K/STAGE1_ADVISORY.log" >&2;; esac; fi
fi
# KWRS-END
# STALE-KIT-TOOL (FLEET-FIX 12-17, COORD): the kit's own copies of flow tools (grt183_make.sh, failfast_rules.py, ...) are only ever copied when MISSING; a kit built from an  # KWRS-BEGIN
# older source kit keeps the old one (the 11-12 grt183_make.sh has no GRT-0116 retry).  Advisory ONLY: one STAGE1-ADVISORY line per stale copy (md5 vs rt); nothing is replaced
# during a run. Use the standalone checker before preflight for explicit refresh. Never stops the run.
if [ "$GOAL" != synth ] && [ -f "${OT_RT_TOOLS:-/srv/opentallas-scratch2/claude/rt/current/tools}/die_plan/stale_kit_tools.py" ]; then
  OT_STALE_KIT_TOOLS=warn python3 -I "${OT_RT_TOOLS:-/srv/opentallas-scratch2/claude/rt/current/tools}/die_plan/stale_kit_tools.py" check "$K" 2>&1 | sed 's/^STALE-KIT-TOOL/STAGE1-ADVISORY STALE-KIT-TOOL/' >&2 || true
fi
# KWRS-END
if [ -f "$K/signed_parent_source.json" ]; then
  if [ "$GOAL" = synth ] && [ "${OT_SIGNED_PARENT_PREP_SYNTH:-0}" = 1 ]; then
    [ -f "$K/signed_parent_synth_prep.sh" ] || { echo 'HELD: missing explicit SYNTH-only PREP helper'; exit 78; }
    exec bash "$K/signed_parent_synth_prep.sh" "$K" "$MEM" "$CPUS"
  fi
  echo 'HELD: signed parent source PREP; native-parent expanded-child EQ and actual flattened parent/die census required'
  exit 78
fi
IMAGE=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}
NAME=dpkit-$(basename "$K")-$$
# GRT-PATCH-1 11-11 (OWNER 01:1x/01:2x halving-off parallel arm, opt-in): K/grt_transition_mode (written at gen from the  # GRTM
# gen env OT_GRT_TRANSITION_MODE, e.g. kit_wave item_env) or the host env selects the patched router image for the ORFS  # GRTM
# main run ONLY (OpenROAD 6cb3f2b704 + transition-layer mode; image unset-env = stock behaviour) and passes the mode.  # GRTM
# LEC and sign-off keep $IMAGE.  No mode: GIMAGE=$IMAGE and GRTD is empty, so the main run is the stock run.  # GRTM
GIMAGE=$IMAGE; GRTD=(); GRTM=${OT_GRT_TRANSITION_MODE:-$(head -1 "$K/grt_transition_mode" 2>/dev/null)}  # GRTM
if [ -n "$GRTM" ]; then  # GRTM
  case "$GRTM" in off|edge|edge_outline) ;; *) echo "FAIL_PREFLOOR grt transition mode '$GRTM' (off|edge|edge_outline)" | tee -a "$K/FAIL_PREFLOOR"; exit 10;; esac  # GRTM
  GIMAGE=${OT_GRT_IMAGE:-opentallas/orfs:asap7lock-grtoff}  # GRTM
  GID=$(${OT_DOCKER:-docker} image inspect --format '{{.Id}}' "$GIMAGE" 2>/dev/null) && [ -n "$GID" ] || { echo "FAIL_PREFLOOR grt transition image $GIMAGE missing on $(hostname)" | tee -a "$K/FAIL_PREFLOOR"; exit 10; }  # GRTM
  GRTD=(-e OT_GRT_TRANSITION_MODE="$GRTM")  # GRTM
  printf '{"mode": "%s", "image": "%s", "image_id": "%s", "goal": "%s"}\n' "$GRTM" "$GIMAGE" "$GID" "$GOAL" > "$K/grt_transition.json"  # GRTM
  echo "GRTM mode $GRTM image $GIMAGE $GID"  # GRTM
fi  # GRTM
# GRT-ABORT-PASS 12-18 (COORD): each GRT knob in tools/fleet/grt_env_pass.py GRT_PASS_ENV set non-empty in the launching env  # KWRS
# (e.g. OT_GRT_ABORT=0) goes into the container as -e NAME=value; unset or empty adds nothing (docker argv unchanged); a value  # KWRS
# outside [A-Za-z0-9._-] stops here.  KWRS-tagged line + KWRS_GRTA token: the runner fingerprint is unchanged.  # KWRS
KWRS_GRTA=; for v in OT_GRT_ABORT OT_GRT_ABORT_ITER OT_GRT_ABORT_ITER_OVF OT_GRT_ABORT_FINAL_OVF OT_GRT_ABORT_FALL_SPAN OT_GRT_ABORT_FALL_PCT OT_GRT_ABORT_LAST_WAIT OT_GRT_RESID_BINS OT_GRT_RESID_SINGLE; do if [ -n "${!v:-}" ]; then case "${!v}" in *[!A-Za-z0-9._-]*) echo "FAIL_PREFLOOR GRT knob $v='${!v}' (values are [A-Za-z0-9._-])" | tee -a "$K/FAIL_PREFLOOR"; exit 10;; esac; KWRS_GRTA+="-e $v=${!v} "; fi; done  # KWRS
# TOOL-ORPATCH 11-28: K/orfs_image (gen env OT_KIT_ORFS_IMAGE) or host env OT_KIT_ORFS_IMAGE selects the patched OpenROAD image  # ORPATCH
# (tools/openroad_patches: asap7lock + grt transition-mode v3 + opt-in patches) for the ORFS main run ONLY; LEC and sign-off keep  # ORPATCH
# $IMAGE.  It replaces the GRTM image too (ot1 carries the v3 transition patch; FAIL_GRT_MODE still checks GRT-9103).  # ORPATCH
OIMG=${OT_KIT_ORFS_IMAGE:-$(head -1 "$K/orfs_image" 2>/dev/null)}  # ORPATCH
if [ -n "$OIMG" ]; then  # ORPATCH
  OID=$(${OT_DOCKER:-docker} image inspect --format '{{.Id}}' "$OIMG" 2>/dev/null) && [ -n "$OID" ] || { echo "FAIL_PREFLOOR patched image $OIMG missing on $(hostname)" | tee -a "$K/FAIL_PREFLOOR"; exit 10; }  # ORPATCH
  GIMAGE=$OIMG  # ORPATCH
  printf '{"image": "%s", "image_id": "%s", "goal": "%s"}\n' "$OIMG" "$OID" "$GOAL" > "$K/orfs_image.json"  # ORPATCH
  echo "ORPATCH image $OIMG $OID"  # ORPATCH
fi  # ORPATCH
# KW-RESUME-1 OT_STAGE_RESUME_V1: K/resume.json (kit_wave.py stage resume) names the first ORFS step to run; the  # KWRS
# steps before it are hardlinked from the previous attempt.  Every make call then goes through kwrs_make.sh, which  # KWRS
# skips the reused steps and runs the later ones as dependency-free do-* targets (a make dependency check would  # KWRS
# rebuild the reused files and write through the links).  Gates always re-run.  All edits are '# KWRS' lines, the  # KWRS
# KWRS-BEGIN/END block and the ${KWRS_M} token: without them this is the runner without stage resume.  # KWRS
RS=0; KWRS_M=  # KWRS
if [ -f "$K/resume.json" ]; then  # KWRS
  RS=$(python3 -I -c 'import json,sys; print({"floorplan":1,"place":2,"cts":3,"grt":4,"route":5}[json.load(open(sys.argv[1]))["start"]])' "$K/resume.json") || { echo 'FAIL_PREFLOOR stage resume: resume.json unreadable' | tee -a "$K/FAIL_PREFLOOR"; exit 10; }  # KWRS
  [ "$GOAL" = finish ] && { echo "KWRS stage resume: goal finish runs as route (route is this runner's sign-off goal; RESUME-GOAL-1122)"; GOAL=route; }  # KWRS
  case "$GOAL" in floorplan|place|cts|grt|route) ;; *) echo "FAIL_PREFLOOR stage resume: goal $GOAL unsupported" | tee -a "$K/FAIL_PREFLOOR"; exit 10;; esac  # KWRS
  cat > "$K/kwrs_make.sh" <<'KWRS_MAKE'  # KWRS-BEGIN
#!/bin/bash
# kwrs_make.sh RS make VAR=.. TARGET..: stage-resume make filter (generated by run_kit.sh from K/resume.json)
RS=$1; shift; prog=$1; shift; vars=(); tg=(); out=()
for a in "$@"; do case "$a" in *=*) vars+=("$a");; *) tg+=("$a");; esac; done
# KW-FIX-30 11-07 (DIE-KV-89 Wi: PLACE never ran): the done list was /work/.kwrs_done.<parent pid>, and that pid is 1 in every
# container, so a kit copied with an older run's list (spill/back-copy/hand copy) skipped those steps.  Now: the list is
# keyed by this kit's resume.json (r<cksum>; .kwrs_done.<digits> of old runners are never read), a step is written to it
# only after its make call returned 0, and a listed step counts as done only while its stage output is in run/results.
D=${KWRS_DONE:-/work/.kwrs_done.r$(cksum < /work/resume.json 2>/dev/null | cut -d" " -f1)}; touch "$D"
W=$(dirname "$D"); B=$(ls -d "$W"/run/results/asap7/*/base 2>/dev/null | head -1)
outf() { case "$1" in do-floorplan) echo 2_floorplan.odb;; do-place) echo 3_place.odb;; do-cts) echo 4_cts.odb;; do-grt) echo 5_1_grt.odb;;
  do-5_2_route) echo 5_2_route.odb;; do-5_3_fillcell) echo 5_3_fillcell.odb;; do-5_route) echo 5_route.odb;; do-5_route.sdc) echo 5_route.sdc;; esac; }
done_ok() { local f; grep -qx -- "$1" "$D" || return 1; f=$(outf "$1"); [ -n "$f" ] && [ -n "$B" ] && [ -s "$B/$f" ]; }
# KW-FIX-22 11-06 (S81-RCK-2): a stage target runs every not-reused step up to it, as plain make would through its
# dependencies (start floorplan + goal route called only '$M cts' -> do-cts without do-floorplan/do-place, 3_place.odb
# missing).  Steps already run in this runner are skipped through the done list.
up() { local n=$1 s; local st=(x do-floorplan do-place do-cts do-grt); for s in 1 2 3 4; do [ "$s" -le "$n" ] && [ "$s" -ge "$RS" ] && echo "${st[$s]}"; done; true; }
for t in "${tg[@]}"; do
  case "$t" in
    synth) m=;;
    floorplan) m=$(up 1);;
    place) m=$(up 2);;
    cts) m=$(up 3);;
    grt) m=$(up 4);;
    route) m="$(up 3) do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc";;
    run) m=run; [ "$RS" -ge 4 ] && printf '%s\n' "${vars[@]}" | grep -q '^RUN_SCRIPT=.*tapbal_grt.tcl$' && m=;;
    do-*|print-*) m=$t;;
    *) echo "STAGE_RESUME make target $t unsupported on a resumed kit" >&2; exit 10;;
  esac
  for x in $m; do
    case "$x" in do-floorplan|do-place|do-cts|do-grt|do-5_*) done_ok "$x" && continue;; esac
    case " ${out[*]} " in *" $x "*) continue;; esac
    out+=("$x")
  done
  [ -n "$m" ] || echo "STAGE_RESUME skip make $t (reused step, start step $RS)"
done
[ "${#out[@]}" -gt 0 ] || exit 0
echo "STAGE_RESUME make ${out[*]}"
$prog "${vars[@]}" "${out[@]}"; rc=$?
if [ "$rc" = 0 ]; then for x in "${out[@]}"; do case "$x" in do-floorplan|do-place|do-cts|do-grt|do-5_*) grep -qx -- "$x" "$D" || echo "$x" >> "$D";; esac; done; fi
exit $rc
KWRS_MAKE
# KWRS-END
  KWRS_M="M=\"bash /work/kwrs_make.sh $RS \$M\"; "  # KWRS
  echo "STAGE_RESUME start step $RS ($(python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(",".join(d["reused_steps"]), "from", d["source"]["host"]+":"+d["source"]["kit"])' "$K/resume.json"))"  # KWRS
fi  # KWRS
# KW-FIX-5 11-04: see kwrs_busfit.py below; fit libs in K/.busfit are read by OpenROAD once a stage ODB exists.  # KWRS
cat > "$K/kwrs_busfit.py" <<'KWRS_BUSFIT'  # KWRS-BEGIN
#!/usr/bin/env python3
# kwrs_busfit.py (KW-FIX-5 11-04, generated by run_kit.sh): a child LEF can carry pins its module does not have (hcpost_lane_pr
# r0[15:0], rxsf o_u[31]).  They have no liberty port and OpenSTA all_registers -clock_pins segfaults on them.  fit writes
# K/.busfit/<lib> with those pins added, direction only and NO timing arcs; K/macros stays as it is, because Yosys and LEC read
# it and a wider bus there would bind the black box to the wrong bits.  patch wraps read_liberty from ORFS util.tcl, in OpenROAD
# only (not Yosys), once a stage ODB exists, so nothing links a netlist against a fit lib.  No fit file is written when LEF and lib agree.
import hashlib, json, os, re, shutil, sys, tempfile
BUS = re.compile(r"^([^\[\]]+)\[(\d+)\]$")
def lef_macros(text):
    out = {}
    for m in re.finditer(r"^\s*MACRO\s+(\S+)(.*?)^\s*END\s+\1\s*$", text, re.M | re.S):
        pins = {}
        for p in re.finditer(r"^\s*PIN\s+(\S+)(.*?)^\s*END\s+\1\s*$", m.group(2), re.M | re.S):
            if re.search(r"^\s*USE\s+(POWER|GROUND)\b", p.group(2), re.M):
                continue
            d = re.search(r"^\s*DIRECTION\s+(\w+)", p.group(2), re.M)
            pins[p.group(1).replace("\\", "")] = (d.group(1).lower() if d else "input")
        out[m.group(1)] = pins
    return out
def close_of(t, i):
    # index of the } closing the { at t[i]
    depth, q = 0, False
    while i < len(t):
        c = t[i]
        if c == '"':
            q = not q
        elif not q:
            if t.startswith("/*", i):
                i = t.index("*/", i) + 1
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    return i
        i += 1
    raise ValueError("unbalanced liberty group")
def group(t, kind, name):
    return re.search(r"\b%s\s*\(\s*\"?%s\"?\s*\)\s*\{" % (kind, re.escape(name)), t)
def bus_range(t, s, e):
    m = re.search(r"\bbus_type\s*:\s*\"?(\w+)\"?\s*;", t[s:e])
    if not m:
        return None, None, None
    ty = group(t, "type", m.group(1))
    if not ty:
        return m.group(1), None, None
    b = t[ty.end():close_of(t, ty.end() - 1)]
    f, o = re.search(r"bit_from\s*:\s*(\d+)", b), re.search(r"bit_to\s*:\s*(\d+)", b)
    return m.group(1), int(f.group(1)), int(o.group(1))
def present(t):
    have = set(re.findall(r"\bpin\s*\(\s*\"?([^\")\s]+)\"?\s*\)\s*\{", t))
    for m in re.finditer(r"\bbus\s*\(\s*\"?(\w+)\"?\s*\)\s*\{", t):
        _, f, o = bus_range(t, m.end(), close_of(t, m.end() - 1))
        if f is not None:
            have |= {f"{m.group(1)}[{i}]" for i in range(min(f, o), max(f, o) + 1)}
    return have
def pin_text(name, d):
    return f'    pin("{name}") {{\n      direction : {d};\n      capacitance : 0.0000;\n    }}\n'
def type_text(name, f, o):
    return (f'  type ("{name}") {{\n    base_type : array;\n    data_type : bit;\n    bit_width : {abs(f - o) + 1};\n'
            f'    bit_from : {f};\n    bit_to : {o};\n  }}\n')
def fit_text(t, pins):
    # -> (liberty text with every missing pin of the LEF pin map added, sorted names added)
    c = re.search(r"\bcell\s*\(\s*\"?[^\")\s]+\"?\s*\)\s*\{", t)
    have = present(t)
    miss = {n: d for n, d in pins.items() if n not in have}
    buses, added = {}, sorted(miss)
    # Textual timed members can already exist outside the declared bus range.
    # Visit every physical LEF bit, while adding pin bodies only when missing.
    for n, d in pins.items():
        m = BUS.match(n)
        if m:
            buses.setdefault(m.group(1), {})[int(m.group(2))] = d
    for n, d in miss.items():
        if not BUS.match(n):
            e = close_of(t, c.end() - 1)
            t = t[:e] + pin_text(n, d) + t[e:]
    for name, bits in sorted(buses.items()):
        g = group(t, "bus", name)
        body = "".join(pin_text(f"{name}[{i}]", bits[i]) for i in sorted(bits, reverse=True)
                       if f"{name}[{i}]" in miss)
        if not g:
            if not body:
                continue
            f, o = max(bits), min(bits)
            e = close_of(t, c.end() - 1)
            ty = f"{name}_busfit"
            d = next(iter(bits.values()))
            t = (t[:e] + type_text(ty, f, o) + f'  bus("{name}") {{\n    bus_type : {ty};\n    direction : {d};\n' + body + "  }\n" + t[e:])
            continue
        s, e = g.end(), close_of(t, g.end() - 1)
        ty, f, o = bus_range(t, s, e)
        if f is None:
            raise ValueError(f"bus {name}: no bit range")
        lo, hi = min(f, o, *bits), max(f, o, *bits)
        nf, no = (hi, lo) if f >= o else (lo, hi)
        if not body and (nf, no) == (f, o):
            continue
        t = t[:e] + body + t[e:]
        new = f"{name}_busfit"
        t = t[:s] + re.sub(r"\bbus_type\s*:\s*\"?\w+\"?\s*;", f"bus_type : {new};", t[s:], count=1)
        tg = group(t, "type", ty)
        t = t[:tg.start()] + type_text(new, nf, no).lstrip() + "  " + t[tg.start():]
    return t, added
def fit(k, out=None):
    k = str(k)
    mdir, out = os.path.join(k, "macros"), out or os.path.join(k, ".busfit")
    shutil.rmtree(out, ignore_errors=True)  # never leave a fit from an older lib behind
    macros = {}
    if not os.path.isdir(mdir):
        return {}
    for n in sorted(os.listdir(mdir)):
        if n.endswith(".lef"):
            macros.update(lef_macros(open(os.path.join(mdir, n), errors="replace").read()))
    report = {}
    for n in sorted(os.listdir(mdir)):
        if not n.endswith(".lib"):
            continue
        p = os.path.join(mdir, n)
        raw = open(p, "rb").read()
        sha = hashlib.sha256(raw).hexdigest()
        t = raw.decode(errors="replace")
        c = re.search(r"\bcell\s*\(\s*\"?([^\")\s]+)\"?\s*\)\s*\{", t)
        dst = os.path.join(out, n)
        if not c or c.group(1) not in macros:
            continue
        ft, added = fit_text(t, macros[c.group(1)])
        if ft == t:
            continue
        os.makedirs(out, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=out)
        with os.fdopen(fd, "w") as f:
            f.write(f"/* OT_BUSFIT lib_sha256 {sha} */\n" + ft)
        os.chmod(tmp, 0o664)
        os.replace(tmp, dst)
        report[n] = {"added": added, "lib_sha256": sha}
    if report:
        with open(os.path.join(out, "report.json"), "w") as f:
            json.dump(report, f, indent=1)
    return report
PROC = "\n".join((
    'if { [llength [info commands ::sta::worst_slack_cmd]] && ![llength [info commands ::ot_busfit_read_liberty]] } {',
    '  rename ::read_liberty ::ot_busfit_read_liberty',
    '  proc ::read_liberty { args } {',
    '    if { [info exists ::env(RESULTS_DIR)] && [llength [glob -nocomplain $::env(RESULTS_DIR)/*.odb]] } {',
    '      set g /work/.busfit/[file tail [lindex $args end]]',
    '      set f [lindex $args end]',
    '      if { [file exists $g] && [file exists $f] } {',
    '        set c [open $g]; gets $c h; close $c',
    '        if { [string first [lindex [exec sha256sum -- $f] 0] $h] >= 0 } { set args [lreplace $args end end $g] }',
    '      }',
    '    }',
    '    uplevel 1 [list ::ot_busfit_read_liberty {*}$args]',
    '  }',
    '}',
    ""))
def patch(path):
    t = open(path).read()
    if "ot_busfit" in t:
        return
    open(path, "w").write(t.rstrip("\n") + "\n" + PROC)
if __name__ == "__main__":
    if sys.argv[1] == "fit":
        r = fit(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
        print("OT_BUSFIT", json.dumps({k: len(v["added"]) for k, v in r.items()}))
    elif sys.argv[1] == "patch":
        patch(sys.argv[2])
KWRS_BUSFIT
# KWRS-END
python3 -I "$K/kwrs_busfit.py" fit "$K" || echo 'OT_BUSFIT fit failed, macros libs used'  # KWRS
KWRS_F='python3 -I /work/kwrs_busfit.py patch /OpenROAD-flow-scripts/flow/scripts/util.tcl; '  # KWRS
# FLOW-28 11-04: GRT-0183 inside the post-GRT repair gets one fresh-process re-run (physical/common_flow/grt183_make.sh).  # KWRS
KWRS_G="if [ '${OT_GRT183_RESUME:-1}' != 0 ] && [ -f /work/grt183_make.sh ]; then M=\"bash /work/grt183_make.sh \$M\"; fi; "  # KWRS
# Preserve existing gate verdicts when a corrected kit reuses a run directory.
HISTORY="$K/preflight_history/$(date +%Y%m%d_%H%M%S)_$$"
for f in rtl_lint.json sdc_lint.json selrange.json port_bind.json face_guard.json face_guard_odb.json reg_fanout.json; do
  if [ -f "$K/$f" ]; then mkdir -p "$HISTORY"; cp -p "$K/$f" "$HISTORY/$f"; fi
done
# Static checks run before starting the expensive synthesis/route container.
PREFLIGHT="$K/kit_preflight_$(date +%Y%m%d_%H%M%S)_$$.json"
if ! python3 -I "$K/kit_preflight.py" "$K" --out "$PREFLIGHT"; then
  echo 'FAIL_PREFLOOR kit_preflight' | tee -a "$K/FAIL_PREFLOOR"
  exit 10
fi
LEC_SUPERSET_DEFAULT=0
if [ -f "$K/lec_options.json" ]; then
  LEC_SUPERSET_DEFAULT=$(python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); assert set(d)=={"superset_vec"} and type(d["superset_vec"]) is bool; print(int(d["superset_vec"]))' "$K/lec_options.json") || { echo 'FAIL_PREFLOOR lec_options' | tee -a "$K/FAIL_PREFLOOR"; exit 10; }
fi
# LEC-IQN proof option forwarding: env wins over the kit's explicit 0/1 selections.
LEC_MATCH_ENV=$(python3 -I - "$K/config.mk" <<'LEC_MATCH_CONFIG'
import os,re,sys
cfg={}
lines=open(sys.argv[1],errors='replace') if os.path.isfile(sys.argv[1]) else ()
for line in lines:
    m=re.match(r'^\s*(?:override\s+)?(?:export\s+)?([A-Z0-9_]+)\s*[:?]?=\s*(.*?)\s*$',line.split('#',1)[0])
    if m:cfg[m[1]]=m[2]
for key in ('OT_LEC_REPLICA_MATCH','OT_LEC_MEM_LANES','OT_LEC_ENABLE_FILL_GUARD'):
    value=os.environ.get(key) or cfg.get(key)
    if not value:continue
    value=value.strip()
    if value not in ('0','1'):raise SystemExit('LEC CONFIG ERROR '+key+' must be 0 or 1')
    print(key+'='+value)
LEC_MATCH_CONFIG
) || { echo 'FAIL_PREFLOOR lec_match_config: OT_LEC_REPLICA_MATCH/OT_LEC_MEM_LANES/OT_LEC_ENABLE_FILL_GUARD must be 0 or 1 (env or config.mk)' | tee -a "$K/FAIL_PREFLOOR"; exit 10; }
LEC_MATCH_DOCKER=()
while IFS= read -r setting; do
  [ -n "$setting" ] || continue
  export "$setting"
  LEC_MATCH_DOCKER+=(-e "$setting")
done <<< "$LEC_MATCH_ENV"
# End LEC-IQN proof option forwarding.
# Explicit proof methods must be implemented by the copied driver, not silently ignored.
LEC_REQUIRED=()
[ "${OT_LEC_REPLICA_MATCH:-0}" = 1 ] && LEC_REQUIRED+=(OT_LEC_REPLICA_MATCH)
[ "${OT_LEC_MEM_LANES:-0}" = 1 ] && LEC_REQUIRED+=(OT_LEC_MEM_LANES)
[ "${OT_LEC_ENABLE_FILL_GUARD:-0}" = 1 ] && LEC_REQUIRED+=(OT_LEC_ENABLE_FILL_GUARD)
[ "${OT_LEC_HINTS_PRESEED:-0}" = 1 ] && LEC_REQUIRED+=(OT_LEC_HINTS_PRESEED)
[ "${OT_LEC_EARLY_COMPARE:-0}" = 1 ] && LEC_REQUIRED+=(OT_LEC_EARLY_COMPARE)
[ "${OT_LEC_SUPERSET_VEC:-$LEC_SUPERSET_DEFAULT}" = 1 ] && LEC_REQUIRED+=(OT_LEC_SUPERSET_VEC)
if [ "${#LEC_REQUIRED[@]}" -gt 0 ]; then
  if ! python3 -I "$K/lec.py" --require-options "${LEC_REQUIRED[@]}"; then
    echo "LEC CONFIG ERROR: copied driver does not support requested options: ${LEC_REQUIRED[*]}" >&2
    echo 'FAIL_PREFLOOR lec_options_unsupported' | tee -a "$K/FAIL_PREFLOOR"
    exit 10
  fi
fi
# FLOW-21 / COORD 11-01 05:1x (closure first): the pre-route LEC no longer gates placement.  The flow container hands
# the LEC command to lec_async.sh at its LEC step and goes straight on to floorplan/place/CTS/route; the LEC runs in its
# admitted flow container (same cgroup).  NOT EQUIVALENT stops the flow container there (FAIL_PREFLOOR LEC NOT EQUIVALENT, rc 5), and
# the kit waits for the LEC verdict before sign-off.  OT_LEC_ASYNC=0 restores the inline LEC; flow + LEC share the admitted memory cap.
export OT_LEC_SUPERSET_VEC="${OT_LEC_SUPERSET_VEC:-$LEC_SUPERSET_DEFAULT}"
# OWNER 11-13 R-MINIMAL (PROFILE-1): the pre-place LEC is DROPPED (one post-route LEC per type, advisory/async).  The marker
# K/lec_preplace.off turns the in-flow LEC step into a no-op (the async watcher / phase receipts are unchanged).
# OT_PREPLACE_LEC=1 or OT_SIGNOFF_PROFILE=legacy keeps the pre-place LEC as before.
rm -f "$K/lec_preplace.off"
if [ "${OT_PREPLACE_LEC:-0}" != 1 ] && [ "${OT_SIGNOFF_PROFILE:-minimal}" != legacy ]; then echo "R-MINIMAL: pre-place LEC dropped" > "$K/lec_preplace.off"; fi
LECA=
# STAGE1-PROFILE 12-06 (OWNER rule 1: stage 1 = exported detailed routing only; tools/die_plan/stage_profile.py).  S1=1 (DEFAULT) runs
# synth .. CTS .. GRT .. detail route .. 6_final.odb without hold / setup repair, timing stops, LEC or merged DRC, then the stage-1 record
# (signoff.py stage1: short scan + PG connectivity) and the export spool.  env OT_STAGE=2|3 or K/stage = 2|3 is the full flow (timing).
S1=1; ST=$(head -1 "$K/stage" 2>/dev/null); ST=${OT_STAGE:-${ST:-1}}; case "$ST" in 2|3) S1=;; esac
# stage 1 also: no per-stage layout render (OT_LAYOUT_RENDER=0 unless set; KV-RESET: 420 s of a 3,600 s budget after GRT, blocking the next stage) and the
# existing GRT-0116 residual retry of the GRT make wrapper (one re-run of the stage with -allow_congestion when the last congestion report is small and
# concentrated) takes residuals up to 999 instead of 500 (OT_GRT_RESID_MAX; OVERFLOW-STOP 12-06: overflow >= 1,000 never goes to repair / route).
if [ -n "$S1" ]; then echo "STAGE1-PROFILE stage 1: route + short scan + PG + export only; hold / setup repair, timing gates, LEC and merged DRC are not run (OT_STAGE=2 restores them)" | tee -a "$K/STAGE1_ADVISORY.log"; echo "STAGE1-PROFILE: LEC is stage 3" > "$K/lec_preplace.off"; fi
# FLEET 12-07 (R17: the single-threaded abstract step took 40+ min): the stage-1 record (short scan + PG) is written as soon as the route is
# done, beside the abstract steps, by this waiter; the block after the container run uses it (or writes it, as before).
S1BG=
if [ -n "$S1" ] && [ "$GOAL" = route ]; then rm -f "$K/route_done" "$K/stage1.early"
  ( while [ ! -f "$K/route_done" ]; do sleep 15; kill -0 $$ 2>/dev/null || exit 0; done
    O="$K/stage1"; [ ! -e "$O/signoff.json" ] || O="$K/stage1_$(date +%Y%m%d_%H%M%S)_$$"
    SIGNOFF_DOCKER=${SIGNOFF_DOCKER:-docker} python3 -I "$K/signoff.py" stage1 --run-dir "$K/run" --kit "$K" --out "$O" --image "$IMAGE" > "$O.log" 2>&1
    echo "$O" > "$K/stage1.early" ) < /dev/null &
  S1BG=$!
fi
if [ -z "$S1" ] && { [ "${OT_LEC_ASYNC:-1}" != 0 ] || [ -f "$K/lec_async.on" ] || [ -f "$K/lec_async.identity" ]; } && [ -f "$K/lec_async.sh" ] && [ -f "$K/lec.py" ]; then
  LECA=1; bash "$K/lec_async.sh" start "$K" "$NAME" "$IMAGE" "$MEM" "$CPUS" docker "$GOAL" || exit $?
fi
# KIT-OPS-1 11-13 (COORD: two serdes kits sat >1 h in a blocking inline LEC): async LEC requested but the kit has no
# lec_async.sh = fail fast; the inline LEC runs only when asked for (OT_LEC_ASYNC=0, no lec_async.on/.identity).
# WF-1 11-14 (COORD/OWNER: LEC is advisory under R-MINIMAL; a missing LEC script must never fail a build; it killed both TYPE-GUNIT-L1F
# forms with exit 13): async LEC requested but the kit has no lec_async.sh = WARN, mark the in-flow LEC a no-op and go on (never the
# blocking inline LEC, never exit 13).  The routed LEC is the advisory post-route one.
if [ -z "$S1" ] && [ -z "$LECA" ] && { [ "${OT_LEC_ASYNC:-1}" != 0 ] || [ -f "$K/lec_async.on" ] || [ -f "$K/lec_async.identity" ]; } && [ -f "$K/lec.py" ] && [ ! -f "$K/lec_async.sh" ]; then
  echo "LEC_ASYNC KIT WARNING: async LEC is on but $K/lec_async.sh is missing; LEC skipped, flow continues (LEC is advisory, R-MINIMAL). Copy tools/die_plan/lec_async.sh into the kit to get the async LEC." >&2
  echo "LEC skipped: lec_async.sh missing" > "$K/lec_preplace.off"
fi
# KW-FIX-30 11-07 (COORD 15:01 (b), FLOW-CHILD-ETM-CONTEXT from DIE-HBM-87): the GRT clock gate counts a composed child
# ETM only with the parent's flow tag (OT_FLOW_TAG) and the child's signed record (signoff.json, PROVENANCE.json, lec.json at
# the host-absolute paths its view provenance names).  The container saw neither, so such parents could not pass without
# hand edits.  Pass the tag (host env, else K/flow_tag written at gen) and mount each signed child record read-only at its
# own path (KWCHILD).  No provenance sidecar in K/macros = no mount; an unset tag stays unset (the gate says so).
FT=${OT_FLOW_TAG:-$(head -1 "$K/flow_tag" 2>/dev/null)}
CHILD_RO=()
while IFS= read -r p; do [ -n "$p" ] && CHILD_RO+=(-v "$p:$p:ro"); done < <(python3 -I - "$K" <<'KWCHILD'
import json, os, sys
from pathlib import Path
K = Path(sys.argv[1]); out = set()
for pf in sorted((K / 'macros').glob('*.provenance.json')):
    try:
        prov = json.loads(pf.read_text())
    except (OSError, ValueError):
        continue
    so = (prov.get('export') or {}).get('signoff')
    if not so:
        continue
    if not os.path.isabs(so):
        so = str((pf.parent / so).resolve())
    rec = Path(so).parent.parent
    if rec.is_dir():
        out.add(str(rec))
    try:
        lec = json.loads((rec / 'PROVENANCE.json').read_text()).get('lec')
    except (OSError, ValueError, AttributeError):
        lec = None
    if lec and os.path.isabs(lec) and Path(lec).exists():
        out.add(str(Path(lec).parent))
# S81-COL-REP 12-05: the in-flow merged-DRC step (merged_gds_drc.py kit --local) runs inside this container and finds core GDS
# of a bound exact-abstract view only through the host COREGDS-PACK; unmounted, every pack-resolved core read as "without its core
# GDS" (col_h9_r2 pvdc7d4221: 3 views, merged DRC ERROR although the pack held all three).  Mount the pack dirs read-only at
# their own path (same glob / OT_CORE_GDS_PACK list as merged_gds_drc.pack_dirs) when the kit binds macro views.
if list((K / 'macros').glob('*.lef')):
    import glob
    envp = os.environ.get('OT_CORE_GDS_PACK')
    packs = [x for x in envp.split(':') if x] if envp else sorted(glob.glob('/srv/opentallas-scratch*/claude/COREGDS-PACK'))
    out.update(d for d in packs if os.path.isdir(d))
k = os.path.realpath(K)
for p in sorted(out):
    r = os.path.realpath(p)
    if r != k and not r.startswith(k + '/') and ':' not in p:
        print(p)
KWCHILD
)
[ ${#CHILD_RO[@]} = 0 ] || echo "KWCHILD read-only child records: ${CHILD_RO[*]}"
# LINT-CACHE 12-23: OT_RTL_LINT_CACHE=<host dir> (off when unset) lets rtl_lint.py reuse a PASS of the yosys lint when every input is identical;
# the dir is mounted read-write at /lintcache, and nothing else of the host is visible.  An unset or missing dir mounts nothing.
# LINT-JOIN 12-24 (COORD): the cache is ON by default in a per-host dir (OT_RTL_LINT_CACHE= empty turns it off); only a PASS is stored (rtl_lint.py), key = RTL + defines + params + liberties
OT_RTL_LINT_CACHE=${OT_RTL_LINT_CACHE-/srv/opentallas-scratch2/claude/lint-cache}; [ -z "$OT_RTL_LINT_CACHE" ] || mkdir -p "$OT_RTL_LINT_CACHE" 2>/dev/null || true
# GATE-REUSE 12-24 (COORD): same for the selrange gate (OT_SELRANGE_CACHE, mounted at /selrangecache; empty = off); PASS only, key = sha of all inputs
OT_SELRANGE_CACHE=${OT_SELRANGE_CACHE-/srv/opentallas-scratch2/claude/selrange-cache}; [ -z "$OT_SELRANGE_CACHE" ] || mkdir -p "$OT_SELRANGE_CACHE" 2>/dev/null || true
LINTJ=${OT_LINT_JOIN:-}; case "$LINTJ" in ""|grt) ;; *) echo "FAIL_PREFLOOR OT_LINT_JOIN=$LINTJ (only grt or unset)" | tee -a "$K/FAIL_PREFLOOR"; exit 3 ;; esac
GLJ=${OT_GEN_LINT_JOIN:-}; case "$GLJ" in ""|grt) ;; *) echo "FAIL_PREFLOOR OT_GEN_LINT_JOIN=$GLJ (only grt or unset)" | tee -a "$K/FAIL_PREFLOOR"; exit 3 ;; esac   # GEN-LINT-JOIN 12-24
if [ -n "$GLJ" ]; then echo "GEN-LINT-JOIN $GLJ: kit gen_lint may still run (LINT_PENDING); no pre-grt hold or global route before its PASS for exactly this RTL hash"; fi
MEMC=$MEM; if [ -n "$LINTJ" ]; then case "$MEM$OT_LINT_JOIN_MEM_GB" in *[!0-9]*) ;; *) MEMC=$((MEM + ${OT_LINT_JOIN_MEM_GB:-1})) ;; esac; fi   # LINT-JOIN MEM-UPLIFT 12-24: the lint beside the flow (measured yosys peak 0.09 GB QC, 0.46 GB S81 slice) shares the container cap: +1 GB
if [ -n "$LINTJ" ]; then printf '{"schema": "opentallas.lint_join.v1", "OT_LINT_JOIN": "%s"}\n' "$LINTJ" > "$K/lint_join.json"; echo "LINT-JOIN $LINTJ: rtl_lint runs beside synth / floorplan / place and is joined before global route"; else rm -f "$K/lint_join.json"; fi
LINTC=(); if [ -n "${OT_RTL_LINT_CACHE:-}" ] && [ -d "$OT_RTL_LINT_CACHE" ]; then LINTC=(-v "$OT_RTL_LINT_CACHE":/lintcache -e OT_RTL_LINT_CACHE=/lintcache -e OT_RTL_LINT_CACHE_HOST="$OT_RTL_LINT_CACHE"); echo "LINT-CACHE on: $OT_RTL_LINT_CACHE"; fi
if [ -n "${OT_SELRANGE_CACHE:-}" ] && [ -d "$OT_SELRANGE_CACHE" ]; then LINTC+=(-v "$OT_SELRANGE_CACHE":/selrangecache -e OT_SELRANGE_CACHE=/selrangecache -e OT_SELRANGE_CACHE_HOST="$OT_SELRANGE_CACHE"); echo "SELRANGE-CACHE on: $OT_SELRANGE_CACHE"; fi
# PRETHREADS (FLEET-LOAD 12-06: 40-90 kit containers per 96-core host each ran floorplan / placement / CTS at 8-32 threads, load 174-410, and  # KWRS-BEGIN
# detail routes got a fraction of a core): every ORFS step except global_route / detail_route runs with at most OT_PREROUTE_THREADS (4; 0 = off)
# openroad threads, and idle OpenMP threads sleep instead of spinning.  Inside the container only (flow.sh is patched there); routes keep CPUS.
PT=${OT_PREROUTE_THREADS:-4}; KWRS_PT=
case "$PT$CPUS" in *[!0-9]*) ;; *)
  if [ "$PT" -gt 0 ] && [ "$PT" -lt "$CPUS" ]; then
    KWRS_PT='export OMP_WAIT_POLICY=PASSIVE; sed -i "/^set -euo pipefail/a case \"\${2:-}\" in global_route|detail_route) ;; *) OPENROAD_CMD=\${OPENROAD_CMD/-threads '"$CPUS"'/-threads '"$PT"'} ;; esac" /OpenROAD-flow-scripts/flow/scripts/flow.sh || true; '
    echo "PRETHREADS floorplan / place / CTS steps at $PT threads (route steps $CPUS)"
  fi ;;
esac
# KWRS-END
S1F="${OT_TOOLSTALE_RT:-/srv/opentallas-scratch2/claude/rt/current}/tools/autopilot/stage1_fast.py"   # KWRS
# RESEAT-GUARD-BUG 12-15: refuse a stage-1 kit whose own code reads OT_S1 in a line no shipped source carries -- a step that   # KWRS
# skips itself would make this run report the unchanged baseline as its result (stage1_fast.py check / LAUNCH_CHECK)   # KWRS
if [ -n "$S1" ]; then if [ -f "$S1F" ]; then python3 -I "$S1F" check "$K"; S1C=$?; if [ $S1C = 3 ]; then if [ "${OT_S1_FOREIGN_OK:-0}" = 1 ]; then echo "STAGE1-FAST FOREIGN GUARD launched anyway (OT_S1_FOREIGN_OK=1)" | tee -a "$K"/STAGE1_ADVISORY.log; else echo "FAIL_PREFLOOR STAGE1-FOREIGN-GUARD: kit code reads OT_S1 in a line no shipped source carries, so a step can skip itself and the run would report the unchanged baseline as its result (stage1_fast.jsonl names the lines; OT_S1_FOREIGN_OK=1 launches anyway)" | tee -a "$K"/FAIL_PREFLOOR; exit 10; fi; elif [ $S1C != 0 ]; then echo "STAGE1-FAST CHECK DID NOT RUN (rc $S1C): foreign guards were NOT checked for this launch" | tee -a "$K"/STAGE1_ADVISORY.log; fi; else echo "STAGE1-FAST CHECK DID NOT RUN ("$S1F" missing): foreign guards were NOT checked for this launch" | tee -a "$K"/STAGE1_ADVISORY.log; fi; fi   # KWRS
if [ -n "$S1" ] && [ "${OT_S1_FAST:-1}" != 0 ] && [ -f "$S1F" ]; then python3 -I "$S1F" apply "$K" || true; fi   # KWRS
# ROUTECUT-FORCE 12-16: OT_ROUTECUT_FORCE sets the pre-CTS routing supply/demand gate (routecut.tcl) for THIS run only --
# 'OT_ROUTECUT_FORCE=report' makes a 'export OT_ROUTECUT = stop' kit report-and-continue without editing config.mk (a
# synth-stage resume input: editing it discards the placement checkpoint).  It is read after make's own config.mk export,
# which is why plain OT_ROUTECUT cannot do this.  Unset here stays unset in the container, so the default path is unchanged.
docker run --rm --name "$NAME" --cpus="$CPUS" --memory="${MEMC}g" --memory-swap="${MEMC}g" -v "$K":/work "${CHILD_RO[@]}" "${LINTC[@]}" -e OT_FLOW_TAG="$FT" \
  -e HUID=$(id -u) -e HGID=$(id -g) -e OT_S1="$S1" -e OT_STAGE_SITE_CHECK="${OT_STAGE_SITE_CHECK:-}" -e OT_STAGE_SITE_MAX_UM="${OT_STAGE_SITE_MAX_UM:-}" -e OT_STAGE_HOP_MAX_UM="${OT_STAGE_HOP_MAX_UM:-}" -e OT_LAYOUT_RENDER="${OT_LAYOUT_RENDER:-${S1:+0}}" -e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}" -e OT_ROUTECUT_FORCE="${OT_ROUTECUT_FORCE:-}" -e OT_LINT_JOIN="$LINTJ" -e OT_GEN_LINT_JOIN="$GLJ" "${LEC_MATCH_DOCKER[@]}" "${GRTD[@]}" ${KWRS_GRTA}-e OT_KIT_IR=${OT_KIT_IR:-defer} -e OT_LEC_HINTS_PRESEED="${OT_LEC_HINTS_PRESEED:-0}" -e OT_LEC_EARLY_COMPARE="${OT_LEC_EARLY_COMPARE:-0}" -e OT_LEC_SUPERSET_VEC="${OT_LEC_SUPERSET_VEC:-$LEC_SUPERSET_DEFAULT}" -w /OpenROAD-flow-scripts/flow "$GIMAGE" bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; \
  M='make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=$CPUS'; ${KWRS_PT}${KWRS_F}${KWRS_M}${KWRS_G}rc=0; if [ -f /work/orfs_hold_mm.py ] && grep -q 'def patch_intermediate_power' /work/orfs_hold_mm.py; then python3 -I /work/orfs_hold_mm.py /OpenROAD-flow-scripts/flow/scripts --metrics-only > /work/orfs_metrics.log 2>&1 || { cat /work/orfs_metrics.log; echo 'INTERMEDIATE_POWER optimization unavailable: full power reporting retained'; }; fi; \
  python3 -I /work/native_bb.py /OpenROAD-flow-scripts/flow/scripts/synth_preamble.tcl --physical-synth /OpenROAD-flow-scripts/flow/scripts/synth.tcl || exit 9; \
  [ ! -f /work/abc_kit.script ] || cp /work/abc_kit.script /OpenROAD-flow-scripts/flow/scripts/abc_speed.script || exit 9; \
  if [ -f /work/partition_ir.py ] && [ \"\$OT_KIT_IR\" = defer ]; then python3 -I /work/partition_ir.py patch /OpenROAD-flow-scripts/flow/scripts && export OT_DEFER_PARTITION_IR=1 || echo 'PARTITION_IR WARNING: patch refused, kit IR runs inline in 6_report'; fi; \
  python3 -I /work/sdc_lint.py /work --liberty \$(ls /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_*RVT_*.lib* 2>/dev/null | grep -v FAKE) > /work/sdc_lint.log 2>&1; rc=\$?; tail -3 /work/sdc_lint.log; \
  if [ \$rc != 0 ]; then echo 'FAIL_PREFLOOR sdc_lint' | tee -a /work/FAIL_PREFLOOR; fi; \
  OTSID=\$(sed 's/.*) //' /proc/\$\$/stat 2>/dev/null | cut -d' ' -f4); ownkill() { for p in /proc/[0-9]*; do n=\${p#/proc/}; [ \"\$n\" != \"\$\$\" ] || continue; sd=\$(sed 's/.*) //' \$p/stat 2>/dev/null | cut -d' ' -f4); [ -n \"\$sd\" ] && [ \"\$sd\" = \"\$OTSID\" ] || continue; case \"\$(cat \$p/comm 2>/dev/null)\" in make|openroad|yosys|yosys-abc) kill -TERM \$n 2>/dev/null;; esac; done; }; \
  lintjoin() { [ -n \"\$RLP\" ] || return 0; wait \$RLP; lj=\$?; RLP=; [ -s /work/rtl_lint.rc ] && lj=\$(head -1 /work/rtl_lint.rc) || lj=2; [ \"\$lj\" = 0 ] && return 0; if [ \"\$lj\" = 75 ]; then echo 'FAIL_PREFLOOR rtl_lint KILLED (yosys signal, host memory; not a design result)' | tee -a /work/FAIL_PREFLOOR; else echo 'FAIL_PREFLOOR rtl_lint (FAIL or NOT RUN)' | tee -a /work/FAIL_PREFLOOR; fi; return 8; }; \
  RLP=; rm -f /work/rtl_lint.rc; \
  glstate() { python3 -I /work/rtl_lint.py --gen-lint-state /work --expect \"\$GLH\"; }; \
  gljoin() { [ -n \"\$GLW\" ] || return 0; while :; do GLT=\$(glstate); gc=\$?; [ \$gc = 2 ] || break; sleep \${OT_GEN_LINT_POLL_S:-10}; done; GLW=; [ \$gc = 0 ] && return 0; echo \"FAIL_PREFLOOR gen_lint (FAIL or NOT RUN): \$GLT\" | tee -a /work/FAIL_PREFLOOR; return 8; }; \
  if [ \$rc = 0 ] && [ \"\$OT_LINT_JOIN\" = grt ]; then ( python3 -I /work/rtl_lint.py /work; echo \$? > /work/rtl_lint.rc.tmp; mv -f /work/rtl_lint.rc.tmp /work/rtl_lint.rc; [ \"\$(cat /work/rtl_lint.rc)\" = 0 ] || ownkill ) & RLP=\$!; \
  elif [ \$rc = 0 ]; then python3 -I /work/rtl_lint.py /work; rc=\$?; if [ \$rc = 75 ]; then echo 'FAIL_PREFLOOR rtl_lint KILLED (yosys signal, host memory; not a design result)' | tee -a /work/FAIL_PREFLOOR; rc=8; elif [ \$rc != 0 ]; then echo 'FAIL_PREFLOOR rtl_lint (FAIL or NOT RUN)' | tee -a /work/FAIL_PREFLOOR; rc=8; fi; fi; \
  GLW=; GLWP=; GLH=; if [ \$rc = 0 ] && [ \"\$OT_GEN_LINT_JOIN\" = grt ]; then GLH=\$(python3 -I /work/rtl_lint.py --rtl-hash /work); GLT=\$(glstate); gc=\$?; echo \"GEN-LINT-JOIN \$GLT\"; \
    if [ -z \"\$GLH\" ] || [ \$gc = 1 ]; then echo \"FAIL_PREFLOOR gen_lint (FAIL or NOT RUN): \${GLT:-no RTL hash}\" | tee -a /work/FAIL_PREFLOOR; rc=8; \
    elif [ \$gc = 2 ]; then GLW=1; ( while :; do sleep \${OT_GEN_LINT_POLL_S:-10}; GLT=\$(glstate); gc=\$?; [ \$gc = 2 ] && continue; [ \$gc = 0 ] || ownkill; break; done ) & GLWP=\$!; fi; fi; \
  SRP=; if [ \$rc = 0 ]; then (python3 -I /work/selrange_gate.py /work > /work/selrange.log 2>&1; echo \$? > /work/selrange.rc) & SRP=\$!; fi; \
  if [ \$rc = 0 ] && [ -f /work/adder_map_dontuse.py ]; then python3 -I /work/adder_map_dontuse.py gen --platform-dir /OpenROAD-flow-scripts/flow/platforms/asap7 --out /work/adder_map_dontuse.v --report /work/adder_map_dontuse.json; rc=\$?; if [ \$rc != 0 ]; then echo 'FAIL_PREFLOOR adder_map_dontuse' | tee -a /work/FAIL_PREFLOOR; fi; fi; \
  MVS=; grep -q '^export OT_MULTIVT ' /work/config.mk && MVS=OT_MULTIVT_SYNTH=1; \
  if [ \$rc = 0 ]; then \$M synth \$MVS; rc=\$?; fi; \
  if [ \$rc = 0 ] && [ -n \"\$MVS\" ] && grep -qE '_ASAP7_75t_(L|SL)\\b' \$(ls /work/run/results/asap7/*/base/1_2_yosys.v | tail -1); then echo 'FAIL_PREFLOOR multivt_synth (synthesis mapped _L/_SL cells; OT_MULTIVT kits synthesise RVT only)' | tee -a /work/FAIL_PREFLOOR; rc=3; fi; \
  if [ \$rc = 0 ] && [ -f /work/adder_map_dontuse.py ]; then python3 -I /work/adder_map_dontuse.py check --platform-dir /OpenROAD-flow-scripts/flow/platforms/asap7 --netlist \$(ls /work/run/results/asap7/*/base/1_2_yosys.v | tail -1) --report /work/dont_use_check.json; rc=\$?; if [ \$rc != 0 ]; then echo 'FAIL_PREFLOOR dont_use_check' | tee -a /work/FAIL_PREFLOOR; fi; fi; \
  if [ -n \"\$SRP\" ]; then wait \$SRP; S=\$(cat /work/selrange.rc 2>/dev/null || echo 2); tail -3 /work/selrange.log; if [ \"\$S\" = 75 ]; then echo 'FAIL_PREFLOOR selrange KILLED (yosys signal, host memory; not a design result)' | tee -a /work/FAIL_PREFLOOR; rc=3; elif [ \"\$S\" != 0 ]; then echo 'FAIL_PREFLOOR selrange (FAIL or NOT RUN)' | tee -a /work/FAIL_PREFLOOR; rc=3; fi; fi; \
  N=\$(ls /work/run/results/asap7/*/base/1_2_yosys.v 2>/dev/null | tail -1); LN=\$N; [ -f /work/zl_netlist.txt ] && LN=/work/1_synth_odb.v; \
  if [ \$rc = 0 ]; then python3 -I /work/port_bind_gate.py \"\$N\" /work > /work/port_bind.log 2>&1; rc=\$?; tail -2 /work/port_bind.log; if [ \$rc != 0 ]; then echo 'FAIL_PREFLOOR port_bind' | tee -a /work/FAIL_PREFLOOR; fi; fi; \
  FG=\$(grep -c '^export OT_FACE_GUARD_GATE = 1' /work/config.mk); \
  if [ \$rc = 0 ]; then python3 -I /work/face_guard.py \$N --pins /work/pins.json --out /work/face_guard.json; fg=\$?; if [ \$fg != 0 ]; then if [ \$FG != 0 ]; then echo 'FAIL_PREFLOOR face_guard' | tee -a /work/FAIL_PREFLOOR; rc=\$fg; else echo 'WARN face_guard ADVISORY (R-MINIMAL: pin registration is not a blocking gate, see face_guard.json; export OT_FACE_GUARD_GATE = 1 restores the stop)'; fi; fi; fi; \
  if [ \$rc = 0 ]; then python3 -I /work/reg_fanout_gate.py \$N --out /work/reg_fanout.json > /work/reg_fanout.log 2>&1; rc=\$?; head -12 /work/reg_fanout.log; if [ \$rc != 0 ]; then echo 'WARN reg_fanout ADVISORY (KIT-OPS-4 11-14 COORD: register > 64 data loads or NOT RUN, see reg_fanout.json; not a gate)'; rc=0; fi; fi; \
  if [ \$rc = 0 ] && [ -f /work/merge_census.on ] && [ -f /work/merged_replica_census.py ]; then python3 -I /work/merged_replica_census.py /work --gate \$(head -1 /work/merge_census.on) --json /work/merge_census.json > /work/merge_census.log 2>&1; mc=\$?; grep -h -E '^OT_MERGE_CENSUS|^MRG' /work/merge_census.log | head -8; if [ \$mc != 0 ]; then echo 'FAIL_PREFLOOR merge_census (GENBUG-5: flops merged away by Yosys in short sibling instances, see merge_census.log)' | tee -a /work/FAIL_PREFLOOR; rc=7; fi; fi; \
  D=\$(ls /work/run/results/asap7/*/base/1_synth.odb 2>/dev/null | tail -1); \
  if [ \$rc = 0 ]; then printf 'read_db %s\\nwrite_verilog /work/1_synth_odb.v\\n' \$D > /work/synth_odb_v.tcl; openroad -exit /work/synth_odb_v.tcl > /work/synth_odb_v.log 2>&1; rc=\$?; \
    if [ \$rc != 0 ]; then echo 'FAIL_PREFLOOR synth_odb_v (openroad write_verilog)' | tee -a /work/FAIL_PREFLOOR; fi; \
    if [ \$rc = 0 ]; then python3 -I /work/face_guard.py /work/1_synth_odb.v --types-from \$N --pins /work/pins.json --out /work/face_guard_odb.json; fg=\$?; \
      if [ \$fg != 0 ]; then if [ \$FG != 0 ]; then echo 'FAIL_PREFLOOR face_guard_odb' | tee -a /work/FAIL_PREFLOOR; rc=\$fg; else echo 'WARN face_guard_odb ADVISORY (R-MINIMAL; export OT_FACE_GUARD_GATE = 1 restores the stop)'; fi; fi; fi; fi; \
  if [ \$rc = 0 ] && [ -s /work/1_synth_odb.v ] && [ -f /work/kit_advisory.py ]; then KA=\$(python3 -I /work/kit_advisory.py /work --netlist /work/1_synth_odb.v 2>&1); [ -z \"\$KA\" ] || echo \"\$KA\" | tee -a /work/KIT_ADVISORY.log; fi; \
  if [ \$rc = 0 ] && [ -s /work/1_synth_odb.v ] && [ \"\${OT_FLOORPLAN_REPAIR:-auto}\" = auto ]; then FPN=\$(grep -cE '^ +[^ ]+ +[^ ]+ +[(]' /work/1_synth_odb.v); FPC=\${OT_FLOORPLAN_REPAIR_MAX_INST:-1500000}; \
    if [ \"\${FPN:-0}\" -gt \"\$FPC\" ]; then M=\"\$M REMOVE_ABC_BUFFERS=1\"; echo \"OT_FLOORPLAN_REPAIR SKIPPED class=SIZE: \$FPN instances > \$FPC: the floorplan-stage repair_timing (wire-load model, every endpoint) is not run, only remove_buffers (S81 svc_lo_dsdv_svc_rs__t7: 4,992,695 instances, 45,249 endpoints, RSZ-0505 runtime 21,913 s, then 30 min per metrics report); OT_FLOORPLAN_REPAIR=on keeps it\" | tee -a /work/floorplan_repair_skipped.log; fi; fi; \
  if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -f /work/lec_async.sh ] && { [ -f /work/lec_async.on ] || [ -f /work/lec_async.identity ]; }; then bash /work/lec_async.sh check-synth /work '$NAME'; rc=\$?; fi; \
  if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -f /work/lec.py ] && { [ -f /work/lec_async.on ] || [ -f /work/lec_async.identity ]; } && [ ! -f /work/lec_async.ready ]; then if [ -f /work/lec_preplace.off ]; then printf '1\\necho LEC_PREPLACE_DROPPED R-MINIMAL\\n' > /work/lec_async.ready; else printf '1\\npython3 -I /work/lec.py /work --netlist %s --out /work/lec > /work/lec_run.log 2>&1\\n' \$LN > /work/lec_async.ready; fi; echo 'LEC_ASYNC: pre-route LEC runs beside the flow (lec_async.log)'; fi; \
  if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -f /work/lec.py ] && [ ! -f /work/lec_preplace.off ] && [ ! -f /work/lec_async.on ] && [ ! -f /work/lec_async.identity ]; then python3 -I /work/lec.py /work --netlist \$LN --out /work/lec > /work/lec_run.log 2>&1; lr=\$?; tail -1 /work/lec_run.log; \
    if [ \$lr = 1 ]; then echo 'FAIL_PREFLOOR LEC NOT EQUIVALENT (lec/lec.json)' | tee -a /work/FAIL_PREFLOOR; rc=5; elif [ \$lr != 0 ]; then echo \"LEC WARNING (exit \$lr): not proved, recorded in lec/lec.json; the flow continues\"; fi; fi; \
  if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -f /work/hop_census.on ] && { [ $GOAL = cts ] || [ $GOAL = grt ] || [ $GOAL = route ] || [ $GOAL = finish ]; }; then \$M place; rc=\$?; \
    if [ \$rc = 0 ]; then PO=\$(ls /work/run/results/asap7/*/base/3_place.odb 2>/dev/null | head -1); GATE=1 ODB=\$PO TAG='$NAME' OUT=/work/hop_census.json openroad -python -exit /work/hop_census.py > /work/hop_census.log 2>&1; hc=\$?; grep -h -E '^HOPSUM|^OT_HOP_CENSUS' /work/hop_census.log; \
      if [ \$hc != 0 ] && ! grep -q warn /work/hop_census.on; then echo 'FAIL_POSTPLACE hop census (GENBUG-5.2: zero-logic hops over reach / across a hard core, see hop_census.log)' | tee -a \$( [ -f /work/probe_through.on ] && echo /work/PROBE_STOPS.log || echo /work/FAIL_POSTCTS); [ -f /work/probe_through.on ] || rc=6; fi; fi; fi; \
  if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -f /work/postplace_setup_stop.on ] && [ -f /work/postplace_setup_stop.py ] && { [ $GOAL = cts ] || [ $GOAL = grt ] || [ $GOAL = route ] || [ $GOAL = finish ]; }; then \$M place; rc=\$?; \
    if [ \$rc = 0 ]; then PP3=\$(ls /work/run/results/asap7/*/base/3_place.odb 2>/dev/null | head -1); \
      if [ -n \"\$PP3\" ]; then OT_TT_SETUP_MEASURE=1 OT_POSTPLACE_WORST=1 ODB=\"\$PP3\" openroad -exit /work/tt_setup_repair.tcl > /work/postplace_setup.log 2>&1; \
        python3 -I /work/postplace_setup_stop.py --log /work/postplace_setup.log --stop \$(head -1 /work/postplace_setup_stop.on) --marker \$( [ -f /work/probe_through.on ] && echo /work/PROBE_STOPS.log || echo /work/FAIL_POSTCTS) --json /work/place_setup_stop.json; ppr=\$?; \
        if [ \$ppr = 6 ] && [ ! -f /work/probe_through.on ]; then rc=6; fi; fi; fi; fi; \
  if [ \$rc = 0 ] && { [ -n \"\$RLP\" ] || [ -n \"\$GLW\" ]; } && grep -Eq '^export (OT_TAP_GRT_PRE|OT_PINREG_PAD) = 1' /work/config.mk 2>/dev/null && { [ $GOAL = cts ] || [ $GOAL = grt ] || [ $GOAL = route ] || [ $GOAL = finish ]; }; then echo 'LINT-JOIN before the CTS step: this kit runs the GRT-RC tap pre-pass (a global route) inside cts'; lintjoin; rc=\$?; if [ \$rc = 0 ]; then gljoin; rc=\$?; fi; fi; \
  if [ \$rc = 0 ] && { [ $GOAL = cts ] || [ $GOAL = grt ] || [ $GOAL = route ] || [ $GOAL = finish ]; }; then \
    CTSRAN=1; CB=\$(stat -c %Y \$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1) 2>/dev/null); \
    \$M cts SKIP_CTS_REPAIR_TIMING=\$([ -z \"\$OT_S1\" ] && grep -q '^export OT_TOOLPLACE_CTS_REPAIR = 1' /work/config.mk && echo 0 || echo 1); rc=\$?; \
    CM=\$(stat -c %Y \$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1) 2>/dev/null); \
    G5X=; G5F=\$(ls /work/run/results/asap7/*/base/5_1_grt.odb 2>/dev/null | head -1); C4F=\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1); \
    if [ \$rc = 0 ] && [ -n \"\$G5F\" ] && [ -n \"\$C4F\" ] && [ \"\$G5F\" -nt \"\$C4F\" ]; then G5X=1; echo \"OT_CTS_HOOKS_SKIPPED 5_1_grt.odb is newer than 4_cts.odb (resumed goal, FLOW-OPS-1000): tapbal / private_leaf / tt_setup cts / pregrt_ff_hold are not re-run, 4_cts.odb is kept so GRT is not redone on a rewritten CTS DB\" | tee -a /work/cts_hooks_skipped.log; fi; \
    if [ \$rc = 0 ] && [ -z \"\$G5X\" ] && grep -Eq '^export OT_(TAP_GRT_PRE|PINREG_PAD) = 1' /work/config.mk; then TB=\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1); [ -z \"\$TB\" ] || cp -p \"\$TB\" /work/4_cts_pretapbal.odb; \
      \$M run RUN_SCRIPT=/work/tapbal_grt.tcl RUN_LOG_NAME_STEM=4_2_tapbal_grt CORNER=TC CORNERS=tc; rc=\$?; \
      TL=\$(ls /work/run/logs/asap7/*/base/4_2_tapbal_grt.log 2>/dev/null | head -1); \
      if [ \$rc != 0 ] && [ -n \"\$TB\" ] && [ -f /work/4_cts_pretapbal.odb ] && [ -n \"\$TL\" ] && ! grep -q '^export OT_TAPBAL_FALLBACK = 0' /work/config.mk && grep -Eq 'Signal [0-9]+ received' \"\$TL\"; then \
        mv -f /work/4_cts_pretapbal.odb \"\$TB\"; echo \"OT_TAPBAL_FALLBACK tapbal_grt.tcl tool crash (rc \$rc: \$(grep -Em1 'Signal [0-9]+ received' \"\$TL\"); \$(grep -Eom1 'sta::[A-Za-z_]+::[A-Za-z_]+' \"\$TL\" | head -1)): 4_cts.odb restored to the CTS result, plain GRT path (no GRT-RC tap pre-pass; crash log kept as /work/4_2_tapbal_grt_crash.log)\" | tee -a /work/tapbal_fallback.log; mv -f \"\$TL\" /work/4_2_tapbal_grt_crash.log; rc=0; fi; \
      rm -f /work/4_cts_pretapbal.odb; \
      if [ \$rc != 0 ]; then echo 'FAIL_POSTCTS GRT-RC tap pre-pass (tapbal_grt.tcl)' | tee -a /work/FAIL_POSTCTS; rc=6; fi; fi; \
    if [ \$rc = 0 ] && [ -z \"\$G5X\" ] && [ -f /work/private_leaf.tcl ] && [ $GOAL != cts ]; then PL4=\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1); \
      if [ -n \"\$PL4\" ]; then cp -p \"\$PL4\" /work/4_cts_pre_leaf.odb; ODB=\"\$PL4\" OUT=\"\$PL4.pl\" openroad -exit /work/private_leaf.tcl > /work/private_leaf.log 2>&1; plrc=\$?; grep -h 'OT_PRIVATE_LEAF' /work/private_leaf.log | tail -6; \
        if [ \$plrc = 0 ] && [ -s \"\$PL4.pl\" ]; then mv -f \"\$PL4.pl\" \"\$PL4\"; else rm -f \"\$PL4.pl\"; if [ \$plrc != 0 ]; then echo \"OT_PRIVATE_LEAF FALLBACK step rc \$plrc (private_leaf.log): 4_cts.odb unchanged\" | tee -a /work/private_leaf_fallback.log; else grep -h 'OT_PRIVATE_LEAF FALLBACK' /work/private_leaf.log | tee -a /work/private_leaf_fallback.log; fi; fi; fi; fi; \
    if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -z \"\$G5X\" ] && [ ! -f /work/tt_setup_repair.tcl ] && grep -Eq '^(cts|both)' /work/tt_setup_repair.on 2>/dev/null && [ $GOAL != cts ]; then echo 'FAIL_POSTCTS the CTS TT setup repair is switched on (tt_setup_repair.on cts|both) but tt_setup_repair.tcl is missing from the kit: refusing instead of skipping the step' | tee -a /work/FAIL_POSTCTS; rc=9; fi; \
    if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -z \"\$G5X\" ] && [ -f /work/tt_setup_repair.tcl ] && grep -Eq '^(cts|both)' /work/tt_setup_repair.on 2>/dev/null && [ $GOAL != cts ]; then TC4=\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1); \
      if [ -n \"\$TC4\" ]; then cp -p \"\$TC4\" /work/4_cts_pre_tt.odb; ODB=\"\$TC4\" OUT=\"\$TC4.tt\" openroad -exit /work/tt_setup_repair.tcl > /work/tt_setup_repair.log 2>&1; trc=\$?; grep -h 'OT_TT_SETUP_REPAIR' /work/tt_setup_repair.log | tail -3; \
        if [ \$trc = 0 ] && [ -s \"\$TC4.tt\" ] && OT_TT_PATH_DUMP=/work/tt_paths_cts.tsv OT_TT_SETUP_MEASURE=1 ODB=\"\$TC4.tt\" openroad -exit /work/tt_setup_repair.tcl > /work/tt_setup_measure.log 2>&1 && ( KL=\$(python3 -I /work/tt_setup_keep.py /work/tt_setup_repair.log /work/tt_setup_measure.log); kk=\$?; echo \"\$KL\" | tee -a /work/tt_setup_keep.log; exit \$kk ); then mv -f \"\$TC4.tt\" \"\$TC4\"; elif [ \$trc != 0 ] || [ ! -s \"\$TC4.tt\" ]; then rm -f \"\$TC4.tt\"; ST=TCL_ERROR; [ \$trc -ge 128 ] && ST=CRASH; [ \$trc = 0 ] && ST=NO_OUTPUT; echo \"FAIL_POSTCTS CTS_REPAIR_\$ST tt_setup_repair step rc \$trc (tt_setup_repair.log: \$(grep -h -m1 -E '^(\\[ERROR|Error)' /work/tt_setup_repair.log | cut -c1-160)): the CTS repair did not run; 4_cts.odb is UNREPAIRED and is not sent to GRT\" | tee -a /work/tt_setup_repair_fallback.log \$( [ -f /work/probe_through.on ] && echo /work/PROBE_STOPS.log || echo /work/FAIL_POSTCTS); [ -f /work/probe_through.on ] || rc=4; else rm -f \"\$TC4.tt\"; echo \"OT_TT_SETUP_REPAIR FALLBACK keep step (measure / keep decision, tt_setup_keep.log): 4_cts.odb unchanged\" | tee -a /work/tt_setup_repair_fallback.log; fi; fi; fi; \
    if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ]; then C=\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1); S=\$(ls /work/run/results/asap7/*/base/4_cts.sdc 2>/dev/null | head -1); \
      PLIBS=\"\$(\$M print-BC_LIB_FILES 2>/dev/null | sed -n 's/^BC_LIB_FILES *[:=] *//p')\" ODB=\"\$C\" SDC=\"\$S\" PLATFORM_DIR=/OpenROAD-flow-scripts/flow/platforms/asap7 \
        OT_VCLK_TT=\$(sed -n 's/^export OT_VCLK_TT = //p' /work/config.mk) OT_VCLK_FF=\$(sed -n 's/^export OT_VCLK_FF = //p' /work/config.mk) \
        OT_HOLD_IN_MIN=\$(sed -n 's/^export OT_HOLD_IN_MIN = //p' /work/config.mk) OT_HOLD_OUT_MIN=\$(sed -n 's/^export OT_HOLD_OUT_MIN = //p' /work/config.mk) \
        OT_TAP_WINDOW=\$(sed -n 's/^export OT_TAP_WINDOW = //p' /work/config.mk) \
        OT_HOLD_STOP_PS=\$(sed -n 's/^export OT_HOLD_STOP_PS = //p' /work/config.mk) \
        LAYER_PARASITICS_FILE=\$(sed -n 's/^export LAYER_PARASITICS_FILE = //p' /work/config.mk) \
        openroad -exit /work/hold_gate.tcl > /work/hold_gate.log 2>&1; rc=\$?; tail -3 /work/hold_gate.log; \
      if [ \$rc != 0 ]; then { grep -h 'OT_HOLD_GATE FAIL' /work/hold_gate.log || echo 'NOT RUN (no OT_HOLD_GATE verdict, see hold_gate.log)'; } | sed 's/^/FAIL_POSTCTS FF structural hold gate: /' | tee -a \$( [ -f /work/probe_through.on ] && echo /work/PROBE_STOPS.log || echo /work/FAIL_POSTCTS); [ -f /work/probe_through.on ] || rc=4; fi; fi; fi; \
  if [ \$rc = 0 ] && { [ -n \"\$RLP\" ] || [ -n \"\$GLW\" ]; } && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; }; then lintjoin; rc=\$?; if [ \$rc = 0 ]; then gljoin; rc=\$?; fi; fi; \
  if [ \$rc = 0 ] && [ -z \"\$G5X\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; } && [ -z \"\$OT_S1\" ] && grep -q '^export OT_PREGRT_FF_HOLD = 1' /work/config.mk; then C=\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1); S=\$(ls /work/run/results/asap7/*/base/4_cts.sdc 2>/dev/null | head -1); \
    PLIBS=\"\$(\$M print-BC_LIB_FILES 2>/dev/null | sed -n 's/^BC_LIB_FILES *[:=] *//p')\" TLIBS=\"\$(\$M print-TC_LIB_FILES 2>/dev/null | sed -n 's/^TC_LIB_FILES *[:=] *//p')\" ODB=\"\$C\" SDC=\"\$S\" PLATFORM_DIR=/OpenROAD-flow-scripts/flow/platforms/asap7 \
      OT_VCLK_TT=\$(sed -n 's/^export OT_VCLK_TT = //p' /work/config.mk) OT_VCLK_FF=\$(sed -n 's/^export OT_VCLK_FF = //p' /work/config.mk) \
      OT_HOLD_IN_MIN=\$(sed -n 's/^export OT_HOLD_IN_MIN = //p' /work/config.mk) OT_HOLD_OUT_MIN=\$(sed -n 's/^export OT_HOLD_OUT_MIN = //p' /work/config.mk) \
      OT_TAP_WINDOW=\$(sed -n 's/^export OT_TAP_WINDOW = //p' /work/config.mk) \
      OT_PREGRT_HOLD_GUARD=\$(sed -n 's/^export OT_PREGRT_HOLD_GUARD = //p' /work/config.mk) OT_PREGRT_HOLD_PORT_MARGIN=\$(sed -n 's/^export OT_PREGRT_HOLD_PORT_MARGIN = //p' /work/config.mk) OT_PREGRT_HOLD_PORTS=\$(sed -n 's/^export OT_PREGRT_HOLD_PORTS = //p' /work/config.mk) OT_PREGRT_HOLD_CORE_LAUNCH=\$(sed -n 's/^export OT_PREGRT_HOLD_CORE_LAUNCH = //p' /work/config.mk) OT_PREGRT_HOLD_R2R_MARGIN=\$(sed -n 's/^export OT_PREGRT_HOLD_R2R_MARGIN = //p' /work/config.mk) OT_PREGRT_HOLD_R2R_CHUNK_BUFS=\$(sed -n 's/^export OT_PREGRT_HOLD_R2R_CHUNK_BUFS = //p' /work/config.mk) OT_PREGRT_SKIP_SETUP_PS=\$(sed -n 's/^export OT_PREGRT_SKIP_SETUP_PS = //p' /work/config.mk) \
      LAYER_PARASITICS_FILE=\$(sed -n 's/^export LAYER_PARASITICS_FILE = //p' /work/config.mk) \
      openroad -exit /work/pregrt_ff_hold.tcl > /work/pregrt_ff_hold.log 2>&1; pgrc=\$?; grep -h OT_PREGRT_FF_HOLD /work/pregrt_ff_hold.log | tail -4; \
    rm -f \"\$C.pg_tmp\"; if [ \$pgrc = 200 ] && grep -q '^OT_PREGRT_FF_HOLD.* STOP ' /work/pregrt_ff_hold.log; then grep -h '^OT_PREGRT_FF_HOLD.* STOP ' /work/pregrt_ff_hold.log | tail -1 | sed 's/^/FAIL_POSTCTS /; s/\$/ (pregrt_ff_hold.log)/' | tee -a /work/pregrt_ff_hold_fallback.log /work/FAIL_POSTCTS; rc=9; \
    elif [ \$pgrc -ge 128 ]; then echo \"OT_PREGRT_FF_HOLD CRASH step rc \$pgrc (pregrt_ff_hold.log): the tool died (signal \$((pgrc-128))); 4_cts.odb is the UNREPAIRED copy and is not sent to GRT\" | tee -a /work/pregrt_ff_hold_fallback.log; echo \"FAIL_POSTCTS pregrt_ff_hold crashed rc \$pgrc (pregrt_ff_hold.log): no unrepaired 4_cts.odb goes to GRT\" | tee -a /work/FAIL_POSTCTS; rc=9; \
    elif [ \$pgrc != 0 ]; then echo \"OT_PREGRT_FF_HOLD FALLBACK step rc \$pgrc (pregrt_ff_hold.log): 4_cts.odb unchanged, the in-flow GRT hold repair takes the whole debt\" | tee -a /work/pregrt_ff_hold_fallback.log; echo \"PREGRT_HOLD_FALLBACK tool rc \$pgrc: 4_cts.odb unchanged (pregrt_ff_hold.log)\" | tee -a /work/pregrt_ff_hold_fallback.log; \
    elif grep -q 'OT_PREGRT_FF_HOLD FALLBACK' /work/pregrt_ff_hold.log; then grep -h 'OT_PREGRT_FF_HOLD FALLBACK' /work/pregrt_ff_hold.log | tail -1 | sed 's/^.*OT_PREGRT_FF_HOLD FALLBACK */PREGRT_HOLD_FALLBACK guard /' | tee -a /work/pregrt_ff_hold_fallback.log; fi; fi; \
  if [ \$rc = 0 ] && [ -z \"\$G5X\" ] && { [ $GOAL = cts ] || [ $GOAL = grt ] || [ $GOAL = route ] || [ $GOAL = finish ]; } && grep -Eq '^export OT_NET_LOAD_GATE = (stop|warn)' /work/config.mk; then \
    PLIBS=\"\$(\$M print-BC_LIB_FILES 2>/dev/null | sed -n 's/^BC_LIB_FILES *[:=] *//p')\" ODB=\"\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1)\" PLATFORM_DIR=/OpenROAD-flow-scripts/flow/platforms/asap7 OUT=/work/net_load.tsv \
      LAYER_PARASITICS_FILE=\$(sed -n 's/^export LAYER_PARASITICS_FILE = //p' /work/config.mk) openroad -exit /work/net_load_gate.tcl > /work/net_load.log 2>&1; nlrc=\$?; grep -h OT_NET_LOAD /work/net_load.log | tail -1; \
    if [ \$nlrc != 0 ]; then NLW='NOT CHECKED, the step did not finish (net_load.log)'; [ \$nlrc = 3 ] && NLW='input nets above the limit without a buffer tree (net_load.tsv)'; \
      if grep -q '^export OT_NET_LOAD_GATE = stop' /work/config.mk; then echo \"FAIL_POSTCTS net load after CTS: \$NLW\" | tee -a \$( [ -f /work/probe_through.on ] && echo /work/PROBE_STOPS.log || echo /work/FAIL_POSTCTS); [ -f /work/probe_through.on ] || rc=4; \
      else echo \"WARN net load after CTS: \$NLW\" | tee -a /work/net_load_warn.log; fi; fi; fi; \
  CA=\$(stat -c %Y \$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1) 2>/dev/null); CS=1; [ -z \"\$OT_S1\" ] && CS=2; if [ \$rc = 0 ] && [ -n \"\${CTSRAN:-}\" ] && [ -n \"\$CA\" ] && [ \"\$CM\" != \"\$CB\" ]; then echo \"stage=\$CS odb_mtime=\$CA\" > /work/4_cts.stage; fi; \
  HM=; if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ ! -f /work/HOLD_SKIPPED_SETUP ]; then HMR=\$(\$M print-OT_HOLD_FF_MARGIN 2> /work/hold_margin_read.log); hmr=\$?; \
    if [ \$hmr != 0 ]; then cat /work/hold_margin_read.log; echo 'FAIL_POSTCTS hold margin Make read' | tee -a /work/FAIL_POSTCTS; rc=9; \
    else HM=\$(printf '%s\\n' \"\$HMR\" | sed -nE 's/^OT_HOLD_FF_MARGIN[[:space:]]*[:=][[:space:]]*//p'); \
      if [ -n \"\$HM\" ] && ! python3 -c 'import math,re,sys; s=sys.argv[1].strip(); valid=re.fullmatch(r\"[+-]?(?:[0-9]+(?:[.][0-9]*)?|[.][0-9]+)(?:[eE][+-]?[0-9]+)?\",s); x=float(s) if valid else float(\"nan\"); sys.exit(not math.isfinite(x))' \"\$HM\" > /work/hold_margin_value.log 2>&1; then \
        echo \"FAIL_POSTCTS invalid OT_HOLD_FF_MARGIN [\$HM]: expected a finite number\" | tee -a /work/FAIL_POSTCTS; rc=9; fi; fi; fi; \
  if [ \$rc = 0 ] && [ -n \"\$HM\" ] && [ -f /work/stage_odb_cap.py ]; then python3 -I /work/stage_odb_cap.py --guard /work --need 4_cts.odb > /work/stage_odb_guard.log 2>&1; sgr=\$?; cat /work/stage_odb_guard.log; if [ \$sgr != 0 ]; then echo 'FAIL_POSTCTS stage ODB missing: the FF GRT make would rebuild from floorplan (stage_odb_guard.log)' | tee -a /work/FAIL_POSTCTS; rc=\$sgr; fi; fi; \\
  if [ \$rc = 0 ] && [ -n \"\$HM\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; }; then MF=\$M; if [ -f /work/macro_ff_repair.mk ]; then MF=\"\$M DESIGN_CONFIG=/work/macro_ff_repair.mk\"; fi; OT_VCLK_CORNER=ff \$MF grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN=\$HM; rc=\$?; fi; \
  GRR=; GRT0=\$(date +%s); if [ \$rc = 0 ] && [ -n \"\$HM\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; } && [ -f /work/grt_repairs.py ] && [ -f /work/grt_repairs.json ]; then python3 -I /work/grt_repairs.py done /work && GRR=1; fi; \
  if [ \$rc = 0 ] && [ -n \"\$HM\" ] && [ -z \"\$GRR\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; } && [ -f /work/tt_setup_repair.tcl ] && grep -Eq '^(grt|both)' /work/tt_setup_repair.on 2>/dev/null; then TG5=\$(ls /work/run/results/asap7/*/base/5_1_grt.odb 2>/dev/null | head -1); \
    if [ -n \"\$TG5\" ]; then cp -p \"\$TG5\" /work/5_1_grt_pre_tt.odb; OT_TT_SETUP_RC=grt OT_TT_SETUP_GUIDE=\"\$(dirname \"\$TG5\")/route.guide.tt\" ODB=\"\$TG5\" OUT=\"\$TG5.tt\" openroad -exit /work/tt_setup_repair.tcl > /work/tt_setup_repair_grt.log 2>&1; trc=\$?; grep -h 'OT_TT_SETUP_REPAIR' /work/tt_setup_repair_grt.log | tail -3; \
      if [ \$trc = 0 ] && [ -s \"\$TG5.tt\" ] && OT_TT_SETUP_RC=grt OT_TT_SETUP_MEASURE=1 ODB=\"\$TG5.tt\" openroad -exit /work/tt_setup_repair.tcl > /work/tt_setup_measure_grt.log 2>&1 && ( KL=\$(python3 -I /work/tt_setup_keep.py /work/tt_setup_repair_grt.log /work/tt_setup_measure_grt.log); kk=\$?; echo \"\$KL\" | tee -a /work/tt_setup_keep.log; exit \$kk ); then mv -f \"\$TG5.tt\" \"\$TG5\"; [ ! -s \"\$(dirname \"\$TG5\")/route.guide.tt\" ] || mv -f \"\$(dirname \"\$TG5\")/route.guide.tt\" \"\$(dirname \"\$TG5\")/route.guide\"; else rm -f \"\$TG5.tt\" \"\$(dirname \"\$TG5\")/route.guide.tt\"; echo \"OT_TT_SETUP_REPAIR FALLBACK grt step rc \$trc (tt_setup_repair_grt.log): 5_1_grt.odb unchanged\" | tee -a /work/tt_setup_repair_fallback.log; \
        if [ \$trc != 0 ]; then echo \"OT_TT_SETUP_REPAIR FAIL class=tt_setup_repair_fallback\" | tee -a /work/tt_setup_repair_fallback.log; echo \"WARNING: OT_TT_SETUP_REPAIR GRT step failed (rc \$trc, $(grep -o 'RSZ-[0-9]*' /work/tt_setup_repair_grt.log 2>/dev/null | head -1)) after its re-route attempts: 5_1_grt.odb is the UNREPAIRED DB (tt_setup_repair_grt.log)\" | tee -a /work/tt_setup_repair_fallback.log; fi; \
        rm -f /work/OT_TT_VCLK_MARK.txt; if grep -hq 'OT_TT_VCLK MARK' /work/tt_setup_repair.log /work/tt_setup_measure.log /work/tt_setup_repair_grt.log /work/tt_setup_measure_grt.log 2>/dev/null; then grep -h 'OT_TT_VCLK MARK' /work/tt_setup_repair.log /work/tt_setup_measure.log /work/tt_setup_repair_grt.log /work/tt_setup_measure_grt.log 2>/dev/null | sort -u | cut -c1-300 > /work/OT_TT_VCLK_MARK.txt; cat /work/OT_TT_VCLK_MARK.txt; fi; fi; fi; fi; \
  if [ \$rc = 0 ] && [ -n \"\$OT_S1\" ]; then grep -Eq '^(grt|both)' /work/tt_setup_repair.on 2>/dev/null && echo 'STEP-SKIPPED tt_setup_repair(grt) stage 1 (OT_S1)'; grep -q '^export OT_HOLD_AFTER_TT = 1' /work/config.mk 2>/dev/null && echo 'STEP-SKIPPED hold_after_tt stage 1 (OT_S1)'; grep -Eq '^(cts|both)' /work/tt_setup_repair.on 2>/dev/null && echo 'STEP-SKIPPED tt_setup_repair(cts) stage 1 (OT_S1)'; true; fi; \
  if [ \$rc = 0 ] && [ -n \"\$HM\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; } && grep -q '^export OT_HOLD_AFTER_TT = 1' /work/config.mk && grep -Eq '^(grt|both)' /work/tt_setup_repair.on 2>/dev/null && { [ ! -f /work/hold_after_tt.sh ] || [ ! -f /work/hold_after_tt_keep.py ]; }; then echo 'FAIL_POSTCTS hold-after-TT step is switched on (OT_HOLD_AFTER_TT = 1 in config.mk) but hold_after_tt.sh or hold_after_tt_keep.py is missing from the kit: refusing instead of skipping the hold repair' | tee -a /work/FAIL_POSTCTS; rc=9; fi; \
  if [ \$rc = 0 ] && [ -n \"\$HM\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; } && grep -Eq '^(grt|both)' /work/tt_setup_repair.on 2>/dev/null && [ ! -f /work/tt_setup_repair.tcl ]; then echo 'FAIL_POSTCTS the GRT TT setup repair is switched on (tt_setup_repair.on grt|both) but tt_setup_repair.tcl is missing from the kit: refusing instead of skipping the step' | tee -a /work/FAIL_POSTCTS; rc=9; fi; \
  if [ \$rc = 0 ] && [ -n \"\$HM\" ] && [ -z \"\$GRR\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; } && [ -f /work/hold_after_tt.sh ] && grep -q '^export OT_HOLD_AFTER_TT = 1' /work/config.mk && grep -Eq '^(grt|both)' /work/tt_setup_repair.on 2>/dev/null; then M=\"\$M\" MF=\"\${MF:-\$M}\" HM=\"\$HM\" bash /work/hold_after_tt.sh; fi; \
  if [ \$rc = 0 ] && [ -n \"\$HM\" ] && [ -z \"\$GRR\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; } && [ -f /work/grt_repairs.py ] && grep -Eq '^(grt|both)' /work/tt_setup_repair.on 2>/dev/null; then python3 -I /work/grt_repairs.py mark /work --since \$GRT0; fi; \
  if [ \$rc = 0 ] && [ -n \"\$HM\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; }; then O5=\$(ls /work/run/results/asap7/*/base/5_1_grt.odb | tail -1); \
    BG=\$(grep -c '^export OT_POSTCTS_BAND_GATE = 1' /work/config.mk); rm -f /work/postcts_advisory.log; \
    awk '/^OT_HOLD_GATE (INFO|PASS) FF wns_ps/ && \$5 < -200 {print \"OT_POSTCTS_ADVISORY HOLD_REPORT FF hold after the clock step worse than -200 ps (not a stop, user rule 11-03): \" \$0}' /work/hold_gate.log 2>/dev/null | tee -a /work/postcts_advisory.log; [ -s /work/postcts_advisory.log ] || rm -f /work/postcts_advisory.log; \
    for c in TT FF; do OT_POSTCTS_BAND_GATE=\$BG OT_POSTCTS_GRT=1 OT_CORNER=\$c ODB=\$O5 openroad -exit /work/postcts_gate.tcl > /work/postcts_gate_\$c.log 2>&1; \
      grep -h OT_POSTCTS_GATE /work/postcts_gate_\$c.log || echo \"OT_POSTCTS_GATE \$c no result FAIL\" | tee -a /work/postcts_gate_\$c.log; done; \
    if [ ! -s /work/postcts_paths_TT.rpt ] && [ -f /work/tt_setup_repair.tcl ] && [ -f /work/tt_path_dump.tcl ]; then OT_TT_SETUP_RC=grt OT_TT_SETUP_MEASURE=1 ODB=\$O5 OT_TT_PATH_N=500 OT_TT_PATH_DUMP=/work/postcts_paths_TT.tsv OT_TT_PATH_REPORT=/work/postcts_paths_TT.rpt openroad -exit /work/tt_setup_repair.tcl > /work/tt_paths_grt.log 2>&1; grep -h 'OT_TT_PATH' /work/tt_paths_grt.log; fi; if [ -s /work/postcts_paths_TT.tsv ] && [ -f /work/grt_cal.py ]; then python3 -I /work/grt_cal.py warn --g /work/postcts_paths_TT.tsv --design \$(sed -n 's/^export DESIGN_NAME *[:?]*= *//p' /work/config.mk | head -1) --tables /work/grt_cal_tables >> /work/grt_cal.log 2>&1 || true; tail -n 1 /work/grt_cal.log; fi; \
    if [ -s /work/tt_paths_cts.tsv ] && [ -s /work/postcts_paths_TT.tsv ] && [ -f /work/tt_corr.py ]; then TCP=\$(sed -n 's/^export OT_TT_CORR_PS *= *//p' /work/config.mk | tail -1); python3 -I /work/tt_corr.py corr /work/tt_paths_cts.tsv /work/postcts_paths_TT.tsv --top 200 --threshold \${TCP:-20} --json /work/tt_corr.json > /work/tt_corr.log 2>&1; cat /work/tt_corr.log; fi; \
    if grep -hq 'OT_POSTCTS_GATE.*SETUP_REPORT' /work/postcts_gate_TT.log /work/postcts_gate_FF.log; then echo '=== SETUP BELOW THE REPORT LIMIT AFTER THE CLOCK STEP (the kit goes on: only sign-off blocks) ==='; \
      grep -h 'OT_POSTCTS_GATE.*SETUP_REPORT' /work/postcts_gate_*.log | sed 's/^/OT_POSTCTS_ADVISORY SETUP_REPORT (not a stop, user rule 11-03): /' | tee -a /work/postcts_advisory.log; \
      if [ -f /work/probe_through.on ]; then grep -h 'OT_POSTCTS_GATE.*SETUP_REPORT' /work/postcts_gate_*.log | sed 's/^/FAIL_POSTCTS SETUP_TRIAGE pre-route setup estimate below the stop: /' >> /work/PROBE_STOPS.log; fi; fi; \
    if grep -hq 'OT_POSTCTS_GATE.*FAIL' /work/postcts_gate_TT.log /work/postcts_gate_FF.log; then \
      if [ \$BG != 0 ]; then grep -h OT_POSTCTS_GATE /work/postcts_gate_*.log | sed 's/^/FAIL_POSTCTS pre-route insertion gate: /' >> \$( [ -f /work/probe_through.on ] && echo /work/PROBE_STOPS.log || echo /work/FAIL_POSTCTS); [ -f /work/probe_through.on ] || rc=6; \
      else grep -h OT_POSTCTS_GATE /work/postcts_gate_*.log | sed 's/^/OT_POSTCTS_ADVISORY pre-route insertion gate (not a stop, OWNER 11-03 19:12; signoff.json insertion_band): /' | tee -a /work/postcts_advisory.log; fi; fi; fi; \
  if [ \$rc = 0 ] && { [ $GOAL = grt ] || [ $GOAL = route ] || [ $GOAL = finish ]; }; then \
    if [ -z \"\$HM\" ]; then \
      if [ -n \"\$OT_S1\" ]; then echo 'STAGE1-PROFILE GRT without hold / setup repair (SKIP_INCREMENTAL_REPAIR=1; timing is stage 2)' | tee -a /work/STAGE1_ADVISORY.log; \$M grt SKIP_INCREMENTAL_REPAIR=1 OT_GRT_NONPORT_HOLD=0; rc=\$?; \
      elif grep -q '^export OT_GRT_NONPORT_HOLD = 1' /work/config.mk; then \
        MF=\$M; if [ -f /work/macro_ff_repair.mk ]; then MF=\"\$M DESIGN_CONFIG=/work/macro_ff_repair.mk\"; fi; \
        GRT_SKIP=; if [ -f /work/HOLD_SKIPPED_SETUP ]; then GRT_SKIP=SKIP_INCREMENTAL_REPAIR=1; fi; \
        OT_VCLK_CORNER=ff \$MF grt CORNER=BC CORNERS=bc \$GRT_SKIP; rc=\$?; \
      else \$M grt; rc=\$?; fi; \
    fi; \
    if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ]; then python3 -I /work/legacy_gate.py /work grt; rc=\$?; \
      if [ \$rc != 0 ]; then echo 'FAIL_POSTCTS final GRT released TT/FF policy (grt_policy.json)' | tee -a \$( [ -f /work/probe_through.on ] && echo /work/PROBE_STOPS.log || echo /work/FAIL_POSTCTS); [ -f /work/probe_through.on ] || rc=6; fi; fi; fi; \
  if [ \$rc = 0 ] && { [ $GOAL = route ] || [ $GOAL = finish ]; } && [ ! -f /work/stage_site_long.accept ] && cat /work/run/results/asap7/*/base/ot_stage_sites_long.txt 2>/dev/null | grep -q .; then echo 'FAIL_STAGE_SITE a route has a first hop over the limit, detailed routing refused (ot_stage_sites_long.txt: slot, bits, um, pin, stage; fix the plan row)' | tee -a /work/FAIL_STAGE_SITE; rc=7; fi; \
  if [ \$rc = 0 ] && [ $GOAL != grt ]; then \$M $GOAL; rc=\$?; fi; \
  if [ \$rc = 0 ] && [ $GOAL = place ] && [ -f /work/postplace_measure.on ]; then PPM=\$(ls /work/run/results/asap7/*/base/3_place.odb 2>/dev/null | head -1); \
    if [ -n \"\$PPM\" ]; then OT_TT_SETUP_MEASURE=1 OT_POSTPLACE_WORST=1 ODB=\"\$PPM\" openroad -exit /work/tt_setup_repair.tcl > /work/postplace_setup.log 2>&1; \
      python3 -I /work/postplace_setup_stop.py --log /work/postplace_setup.log --report-only --json /work/place_setup_stop.json; fi; fi; \
  if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -f /work/core_infra_post.v ] && [ -f /work/lec.py ]; then python3 -I /work/lec.py /work --netlist /work/core_infra_post.v --out /work/lec_post > /work/lec_post.log 2>&1; lr=\$?; tail -1 /work/lec_post.log; \
    if [ \$lr != 0 ]; then echo \"FAIL_POSTPLACE clock-gate copy LEC exit \$lr (lec_post/lec.json): copies not proved equivalent\" | tee -a /work/FAIL_POSTCTS; rc=5; fi; fi; \
  if [ \$rc = 0 ] && [ $GOAL = route ]; then \$M do-finish; rc=\$?; fi; \
  if [ \$rc = 0 ] && [ -n \"\$OT_S1\" ] && [ $GOAL = route ] && [ ! -f /work/serdes_final_bind.on ]; then touch /work/route_done; fi; \
  if [ \$rc = 0 ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then if grep -q '^export BC_LIB_FILES' /work/config.mk; then \$M do-generate_abstract \"CORNERS=tc bc\"; else \$M do-generate_abstract; fi; rc=\$?; fi; \
  if [ \$rc = 0 ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then M=\"\$M\" bash /work/kit_views_per_corner.sh > /work/kit_views.log 2>&1; rc=\$?; tail -n 1 /work/kit_views.log; fi; \
  if [ \$rc = 0 ] && [ -f /work/m8_grant.json ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then for L in /work/run/results/asap7/*/base/*.lef; do [ -f \"\$L\" ] && python3 -I /work/m8_grant.py fixlef --grant /work/m8_grant.json \"\$L\"; done; fi; \
  if [ \$rc = 0 ] && [ -f /work/stack14_kit.json ] && [ -f /work/stack14.py ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then for L in /work/run/results/asap7/*/base/*.lef; do [ -f \"\$L\" ] && python3 -I /work/stack14.py fixlef --kit /work \"\$L\"; done; fi; \
  if [ \$rc = 0 ] && [ -f /work/stack13_kit.json ] && [ -f /work/stack13.py ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then for L in /work/run/results/asap7/*/base/*.lef; do [ -f \"\$L\" ] && python3 -I /work/stack13.py fixlef --kit /work \"\$L\"; done; fi; \
  if [ \$rc = 0 ] && [ -f /work/serdes_final_bind.on ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then bash /work/serdes_final_bind.sh bind > /work/serdes_final_bind.log 2>&1; rc=\$?; echo \"SERDES_FINAL_BIND bind rc \$rc\" | tee -a /work/serdes_final_bind.log; fi; \
  if [ \$rc = 0 ] && [ -f /work/abstract_exact.py ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then O6=\$(ls /work/run/results/asap7/*/base/6_final.odb 2>/dev/null | tail -1); AC=; \
    if [ -n \"\$O6\" ]; then if AE_CUTS_ODB=\"\$O6\" AE_CUTS_OUT=/work/abstract_exact_cuts.json openroad -python -no_init -exit /work/abstract_exact.py > /work/abstract_exact_cuts.log 2>&1; then AC=\"--cuts /work/abstract_exact_cuts.json\"; \
      else echo \"ABSTRACT_EXACT cut export failed: the views get no cut OBS (/work/abstract_exact_cuts.log)\"; fi; fi; \
    AC=\"\$AC --require-cuts\"; \
    for L in /work/run/results/asap7/*/base/*.lef; do [ -f \"\$L\" ] && [ -n \"\$O6\" ] || continue; \
      printf 'read_db %s\\nwrite_abstract_lef -bloat_factor 0 %s\\n' \"\$O6\" /work/abstract_exact_b0.lef > /work/abstract_exact.tcl; \
      if openroad -no_init -exit /work/abstract_exact.tcl > /work/abstract_exact.log 2>&1 && cp \"\$L\" \"\$L.blanket\"; then \
        python3 -I /work/abstract_exact.py form --base \"\$L.blanket\" --detail /work/abstract_exact_b0.lef --out \"\$L\" --receipt /work/abstract_exact_receipt.json \$AC >> /work/abstract_exact.log 2>&1; ar=\$?; \
        [ \$ar = 2 ] && cp \"\$L.blanket\" \"\$L\"; echo \"ABSTRACT_EXACT rc \$ar \$L\" | tee -a /work/abstract_exact.log; rm -f /work/abstract_exact_b0.lef; \
      else echo \"ABSTRACT_EXACT export failed \$L (blanket view kept)\" | tee -a /work/abstract_exact.log; fi; done; fi; \
  if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -f /work/merged_gds_drc.py ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then python3 -I /work/merged_gds_drc.py kit --kit /work --local > /work/merged_gds_drc.log 2>&1; echo \"MERGED_GDS_DRC rc \$? (/work/merged_gds_drc/verdict.json; signoff.py gates it when an exact-abstract view is bound)\" | tee -a /work/merged_gds_drc.log; fi; \
  if [ \$rc = 0 ] && [ -f /work/serdes_final_bind.on ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then bash /work/serdes_final_bind.sh post >> /work/serdes_final_bind.log 2>&1; echo \"SERDES_FINAL_BIND post rc \$?\" | tee -a /work/serdes_final_bind.log; fi; \
  O=\$(ls /work/run/results/asap7/*/base/5_route.odb /work/run/results/asap7/*/base/6_final.odb 2>/dev/null | tail -1); \
  if [ \$rc = 0 ] && [ $GOAL != grt ] && [ -n \"\$O\" ]; then ODB=\$O PINS=/work/audit_pins.json OUT=/work/pin_audit.json openroad -python -exit /work/pin_audit.py; rc=\$?; fi; \
  if [ -n \"\$RLP\" ]; then if [ \$rc = 0 ] || [ -s /work/rtl_lint.rc ]; then lintjoin; lr=\$?; [ \$lr = 0 ] || rc=\$lr; else kill \$RLP 2>/dev/null; fi; fi; \
  if [ -n \"\$GLW\" ] && { [ \$rc = 0 ] || [ ! -f /work/LINT_PENDING ]; }; then gljoin; gr=\$?; [ \$gr = 0 ] || rc=\$gr; fi; [ -z \"\$GLWP\" ] || kill \$GLWP 2>/dev/null; \
  if [ -z \"\$OT_S1\" ] && [ -f /work/lec_async.sh ] && { [ -f /work/lec_async.on ] || [ -f /work/lec_async.identity ]; }; then bash /work/lec_async.sh wait /work '$NAME' '$GOAL' \$rc; fi; chown -R \$HUID:\$HGID /work; exit \$rc" > "$K/run_$GOAL.log" 2>&1
rc=$?
[ -z "$LECA" ] || rc=$(bash "$K/lec_async.sh" finish "$K" "$rc" 5 "$NAME" "$GOAL")
if [ -n "$GRTM" ] && [ $rc = 0 ]; then GL=$(ls "$K"/run/logs/asap7/*/base/5_1_grt.log 2>/dev/null | tail -1)  # GRTM
  if [ -n "$GL" ] && ! grep -q "GRT-9103\] OT transition-layer mode $GRTM " "$GL"; then echo "FAIL_GRT_MODE $GRTM: $GL has no matching GRT-9103 (mode not applied)" | tee -a "$K/FAIL_GRT_MODE"; rc=1; fi  # GRTM
fi  # GRTM
docker run --rm -v "$K":/work "$IMAGE" chown -R $(id -u):$(id -g) /work >/dev/null 2>&1
# Read the actual global route Liberty commands. The Stage 1 path uses the kit
# default while repair can request BC. A resumed route can reuse the same log.
if [ "$rc" = 0 ] && { [ "$GOAL" = route ] || [ "$GOAL" = finish ] || [ "$GOAL" = grt ]; }; then
  python3 -I - "$K" >> "$K/run_$GOAL.log" <<'GRT_CORNER_EOF' || :
import re
import sys
from pathlib import Path

logs = list(Path(sys.argv[1]).glob("run/logs/asap7/*/base/5_1_grt.log"))
loads = []
if len(logs) == 1:
    try:
        with logs[0].open(errors="replace") as log:
            for line in log:
                cmd = line.split()
                if not cmd or cmd[0] != "read_liberty":
                    continue
                name = Path(cmd[-1]).name
                tags = set(re.findall(r"(?:^|[_.-])(TT|FF|SS)(?=$|[_.-])", name.upper()))
                loads.append(tags.pop() if len(tags) == 1 else "UNKNOWN")
    except OSError:
        loads.clear()
known = set(loads) - {"UNKNOWN"}
if len(known) > 1:
    corner = "MIXED"
elif not known or "UNKNOWN" in loads:
    corner = "UNKNOWN"
else:
    corner = known.pop()
print(f"OT_GRT_REPORT_CORNER {corner} (5_1_grt.log Liberty filenames, {len(loads)} loads, estimate only)")
GRT_CORNER_EOF
fi
tail -5 "$K/run_$GOAL.log"
# PROBE-THROUGH-1122 (COORD 18:5x): a probe kit (OT_PROBE_THROUGH=1 at gen) ran past the triage stops; PROBE.json lists every class found.
if [ -f "$K/probe_through.on" ] && [ -f "$K/probe_report.py" ]; then python3 -I "$K/probe_report.py" "$K" --goal "$GOAL" --rc "$rc" 2>&1 | tail -1; fi
# FABLE-FIX-HEAD-MESH 11-18: detail route that dies on [ERROR DRT-0255] / 'make do-5_2_route Error 1' left no FAIL_* marker (a silent stop: only the make error in run_route.log).  Any non-zero make exit
# with no FAIL_* marker of this run writes FAIL_route carrying the first DRT error line (or the make exit), so the autopilot / wave classify it (DRT-0255 -> class DRT-NOPATH with the net name).
if [ $rc != 0 ] && ! ls "$K"/FAIL_* >/dev/null 2>&1; then
  FE=$(grep -hE '\[ERROR DRT-[0-9]+\]' "$K"/run/logs/asap7/*/base/5_2_route.log "$K/run_$GOAL.log" 2>/dev/null | head -1 | cut -c1-300)
  # FLOW-PROC-A 11-21 (FABLE-FLOW-0800 e: 7 'make exit 2 (see run_route.log)' lines with no cause; kv3_hub_Wo was a cts.tcl Tcl error): no DRT line -> the FIRST
  # tool / Tcl error line of the stage log that stopped (the newest ORFS log), named with its log, so the per-cause cap and the fail key see the cause
  FERE='^\[ERROR [A-Z]+-[0-9]+\]|^\[ERROR\] LEF Cell .* has no matching GDS/OAS cell\.|^Error: |^ERROR: |can.t read "|invalid command name|^Traceback|Segmentation fault|Signal 11 received'
  if [ -z "$FE" ]; then for LL in $(ls -t "$K"/run/logs/asap7/*/base/*.log 2>/dev/null | head -1) "$K/run_$GOAL.log"; do
      FL=$(grep -m1 -E "$FERE" "$LL" 2>/dev/null | cut -c1-260)
      if [ "$(basename "$LL")" = 5_1_grt.log ] && [[ "$FL" == "[ERROR RSZ-0060]"* ]]; then
        DPL=$(python3 -I "$K/kit_resume.py" grt-terminal-dpl "$LL" 2>/dev/null)
        if [ -n "$DPL" ]; then FL="$DPL"; fi
      fi
      [ -z "$FL" ] || { FE="make exit $rc: $(basename "$LL"): $FL"; break; }; done; fi
  # STACK-TOOLS 12-10 (dead-with-no-error-line class: 'make exit 2 (Error 241)'): no tool error line anywhere -> the last make error line and the last log lines
  if [ -z "$FE" ]; then
    ML=$(grep -hE 'make.*\*\*\*.*Error [0-9]+' "$K/run_$GOAL.log" 2>/dev/null | tail -1 | cut -c1-200)
    TL=$(tail -n 3 "$K/run_$GOAL.log" 2>/dev/null | tr '\n' '|' | cut -c1-260)
    case "$ML" in *"Error 241"*) FE="make exit $rc: stopped by signal 15 (make Error 241; unit stopped from outside, not a tool error): $ML";; *) [ -z "$ML$TL" ] || FE="make exit $rc: ${ML:-no make error line}: tail ${TL}";; esac
  fi
  echo "FAIL_route ${FE:-make exit $rc (see run_$GOAL.log)}" | tee -a "$K/FAIL_route"
fi
# a route that finished but whose later step failed still has its record: let the early writer end; a run that never routed has none
if [ -n "$S1BG" ] && [ $rc != 0 ]; then if [ -f "$K/route_done" ]; then wait "$S1BG"; else kill "$S1BG" 2>/dev/null; fi; S1BG=; fi
# Route success alone is not sign-off. Preserve previous failed verdicts.
if [ $rc = 0 ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then
  # STAGE1-PROFILE 12-06: stage 1 writes the stage-1 record (router DRC count, all-layer short scan, PG connectivity, database sha256) and spools
  # the tier ROUTED export instead of the timing sign-off (stage 2); never changes rc
  if [ -n "$S1" ]; then S1O=
    if [ -n "$S1BG" ] && [ -f "$K/route_done" ]; then wait "$S1BG"; S1O=$(cat "$K/stage1.early" 2>/dev/null); S1BG=; fi
    if [ -z "$S1O" ] || [ ! -f "$S1O/signoff.json" ]; then
    S1O="$K/stage1"; [ ! -e "$S1O/signoff.json" ] || S1O="$K/stage1_$(date +%Y%m%d_%H%M%S)_$$"
    SIGNOFF_DOCKER=${SIGNOFF_DOCKER:-docker} python3 -I "$K/signoff.py" stage1 --run-dir "$K/run" --kit "$K" --out "$S1O" --image "$IMAGE" > "$S1O.log" 2>&1
    fi
    grep -E '^STAGE1|^AUTO_EXPORT|^  - ' "$S1O.log" | head -12
    # AUTO-CLOSE 12-06 (OWNER: automatic setup + hold closure on every routed block; stage 2 never gates stage 1): queue stage2_close.py in
    # its own scope.  It holds $K (a routed kit with no live process is deleted and the export keeps no database), yields to stage 1 for
    # memory and runs at stage-2 CPU priority.  OT_STAGE2_CLOSE=0 turns it off.  Never changes rc.
    S2Q="${OT_TOOLSTALE_RT:-/srv/opentallas-scratch2/claude/rt/current}/tools/die_plan/stage2_queue.sh"
    if [ "${OT_STAGE2_CLOSE:-1}" != 0 ] && [ -f "$S2Q" ] && [ -f "$S1O/signoff.json" ]; then
      ( cd "$K" && nohup setsid bash "$S2Q" "$K" > "$K/s2close.queue.log" 2>&1 < /dev/null & ) || true
      echo "STAGE2-CLOSE queued for $K (log s2close.queue.log)" | tee -a "$K/STAGE1_ADVISORY.log"
    fi
  else
  SO="$K/signoff"; [ ! -e "$SO/signoff.json" ] || SO="$K/signoff_$(date +%Y%m%d_%H%M%S)_$$"
  # KW-FIX-32 11-07 (COORD 19:0x, FLOW-CHILD-ETM-CONTEXT at sign-off, DIE-HBM-89 q_spb2 vE): signoff.py runs on the
  # host and counts an unexpanded child ETM only with the parent flow tag; give it the GRT gate's FT (env, else
  # K/flow_tag).  The child records are read at their host paths (no mount needed on the host).  Unset FT = as before.
  SIGNOFF_DOCKER=${SIGNOFF_DOCKER:-docker} python3 -I "$K/signoff.py" run --run-dir "$K/run" --kit "$K" \
    --out "$SO" --image "$IMAGE" --corners tt,ff ${FT:+--flow-tag "$FT"} > "$SO.log" 2>&1
  grep -E '^SIGNOFF|^  - ' "$SO.log" | head -12
  fi
fi
exit $rc
"""
import sys as _sys_gt                                    # FLOW-FLEET-R2 C1: run_kit.sh's stage-resume goal lines are written from the one goal table
_sys_gt.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
import goal_table as _GT                                  # noqa: E402
RUN_KIT = _GT.shell_resume(RUN_KIT)


_CLAND_RING = re.compile(r"\b(ot_dp_clk_landing_cas?)\s*#\(([^;]*?)\)\s*u_cland_(\w+)\s*\(")


def write_kit_runner(out, kits):
    """OT_EXACT_DEF_PIN_STACK=1 at generation selects a strict same-ODB export."""
    runner = RUN_KIT
    if os.environ.get("OT_EXACT_DEF_PIN_STACK", "0").strip() == "1":
        # Keep the ordinary runner byte-identical, including its resume fingerprint.
        # Replace only the post-route export. Missing tools must fail the opt-in run.
        begin = r'  if [ \$rc = 0 ] && [ -f /work/abstract_exact.py ]'
        end = r'  if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ] && [ -f /work/merged_gds_drc.py ]'
        if runner.count(begin) != 1 or runner.count(end) != 1:
            raise ValueError("cannot identify the post-route abstract export")
        new = (r'  if [ \$rc = 0 ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; '
               r'then python3 -I /work/exact_def_stack.py || exit 2; fi; ' + "\\\n")
        runner = runner[:runner.index(begin)] + new + runner[runner.index(end, runner.index(begin)):]
        for kit in kits:
            for name in ("exact_def_stack.py", "pinstack_def.py", "view_eol_lint.py", "view_eol_rule.py"):
                shutil.copyfile(Path(__file__).with_name(name), Path(kit) / name)
    (out / "run_kit.sh").write_text(runner)

    # Preflight lives below this launcher. Bind the advisory to the exact script
    # we generated so an unrelated ../run_kit.sh cannot imply a BC abstract.
    fingerprint = _hashlib.sha256(runner.encode()).hexdigest() + "\n"
    for k in kits:
        kit = Path(k)
        if kit.parent == out and not kit.is_symlink() and (kit / "config.mk").is_file():
            proof = kit / "abstract_runner.sha256"
            proof.unlink(missing_ok=True)
            proof.write_text(fingerprint)


def kit_rtl_land_slots(lands, tn, rtl_files):
    """land_slots of a --kit-rtl type (DIE-KV-31): Landings.land_slots(tn), fail-closed against the bound RTL text.
    Every declared hold_mux ring <b> (cland_dn_ready_/fault_<b> ride ring <b>) must be an ot_dp_clk_landing_ca/_cas
    instance u_cland_<b> with DEPTH == D; every ring_start must name a declared ring; an origin_start origin must be
    an ot_dp_landing_origin[_s] or ot_dp_landing_relay instance (or, without copies/stages, the rx_pin_plain ot_dp_rrelay pin flop); and every count-aligned u_cland_* ring in the bound RTL must be declared
    (no undeclared ring, no declared ring that the binder did not build).  None when the type lands nothing."""
    import copy
    import clock_landings
    import gen_rtl
    ls = copy.deepcopy(lands.land_slots(tn))
    txt = "\n".join(Path(f).read_text(errors="replace") for f in rtl_files if Path(f).suffix in (".sv", ".v"))
    built = {}
    for m in _CLAND_RING.finditer(txt):
        d = re.search(r"\.DEPTH\s*\(\s*(\d+)\s*\)", m.group(2))
        if not d:
            raise gen_rtl.GenError(f"type {tn}: bound ring u_cland_{m.group(3)} ({m.group(1)}) has no literal DEPTH")
        built[m.group(3)] = int(d.group(1))
    # Named hard wrappers preserve the ring at u_cland_<bus>, but no longer
    # instantiate the parameterized base in the parent. The binder checks the
    # exact base/parameters before this rename (param_wrap.wrap_bound).
    raw_plan = getattr(lands, "plan", None) or {}
    for hc in raw_plan.get("partition_types", {}).get(tn, {}).get("hard_cores", []):
        pw = hc.get("param_wrap") or {}
        if pw.get("base") not in ("ot_dp_clk_landing_ca", "ot_dp_clk_landing_cas"):
            continue
        inst = hc.get("physical_inst", "").removeprefix("u_bound.")
        master = hc.get("physical_master") or hc["module"]
        if not inst.startswith("u_cland_") or "." in inst:
            raise gen_rtl.GenError(f"type {tn}: hard landing wrapper has invalid path {inst}")
        if not re.search(r"\b" + re.escape(master) + r"\s+" + re.escape(inst) + r"\s*\(", txt):
            raise gen_rtl.GenError(f"type {tn}: hard landing wrapper {master} {inst} missing from bound RTL")
        r = inst.removeprefix("u_cland_")
        if r in built:
            raise gen_rtl.GenError(f"type {tn}: ring {r} has both native and hard-wrapper instances")
        built[r] = int(pw["params"]["DEPTH"])
    buses = (ls or {}).get("buses", {})
    rings = {}
    for b, v in buses.items():
        if v.get("form") == "hold_mux":
            r = re.sub(r"^cland_dn_(ready|fault)_", "", b)
            if r not in built:
                raise gen_rtl.GenError(f"type {tn}: land_slots ring {r}: no ot_dp_clk_landing_ca/_cas u_cland_{r} "
                                       "in the bound RTL")
            if built[r] != int(v["D"]):
                raise gen_rtl.GenError(f"type {tn}: land_slots ring {r}: D {v['D']} != bound DEPTH {built[r]}")
            rings[r] = built[r]
    for b, v in buses.items():
        if v.get("form") == "ring_start":
            for r in ([v["ring"]] if isinstance(v["ring"], str) else v["ring"]):
                if r not in rings:
                    raise gen_rtl.GenError(f"type {tn}: land_slots {b}: ring_start of undeclared ring {r}")
        elif v.get("form") == "origin_start":
            # FACEDECL-GEN (HEAD-ALLFIX 11-25, W8b hd_lep0N_w gen): with landing_relay_rx_pin_plain the typed origin u_cland_rstart_rx_p0
            # is a bare ot_dp_rrelay pin flop (clock_landings RX-PIN-PLAIN); face_guard already accepts it (FACEDECL 426bc4b641c),
            # so the gen-side bound check accepts it too -- only without copies/stages, which still require typed relays.
            module = r"ot_dp_landing_relay" if v.get("copies") or v.get("stages") else r"(?:ot_dp_landing_origin(?:_s)?|ot_dp_landing_relay|ot_dp_rrelay)"
            path = _kit_inst_path(txt, v["origin"], module)
            if path is None:
                raise gen_rtl.GenError(f"type {tn}: land_slots {b}: origin {v['origin']} is not one bound "
                                       "ot_dp_landing_origin[_s] or ot_dp_landing_relay instance under one instance path")
            v["origin"] = path      # face_guard matches the synthesized instance path (kit top -> u_bound -> origin)
            if v.get("copies"):
                copies = []
                for copy in v["copies"]:
                    cp = _kit_inst_path(txt, copy, r"ot_dp_landing_relay")
                    if cp is None:
                        raise gen_rtl.GenError(f"type {tn}: land_slots {b}: copy {copy} is not one bound relay instance")
                    copies.append(cp)
                v["copies"] = copies
            if v.get("stages"):
                stages = []
                for stage in v["stages"]:
                    sp = _kit_inst_path(txt, stage, r"ot_dp_landing_relay")
                    if sp is None:
                        raise gen_rtl.GenError(f"type {tn}: land_slots {b}: stage {stage} is not one bound relay instance")
                    stages.append(sp)
                if "stage_fanout" in v:
                    paths = dict(zip(v["stages"], stages))
                    fanout = {}
                    for stage, names in v["stage_fanout"].items():
                        row = []
                        for child in names:
                            target = _kit_inst_path(txt, child, r"ot_dp_landing_relay")
                            if target is None:
                                raise gen_rtl.GenError(f"type {tn}: land_slots {b}: missing unique writer relay {child}")
                            row.append(target)
                        fanout[paths[stage]] = row
                    v["stage_fanout"] = fanout
                v["stages"] = stages
    # a FREG-1 ring is behind ordinary face registers (Landings.land_slots declares nothing for it)
    freg = {r for r in built if (clock_landings.ring_write_reg(getattr(lands, "plan", None) or {}, tn, r) or {}).get("freg")}
    extra = sorted(set(built) - set(rings) - freg)
    if extra:
        raise gen_rtl.GenError(f"type {tn}: bound count-aligned rings not declared by the landing sidecar: {extra[:5]}")
    return ls


def _kit_rooted_rtl(text, top):
    """Restrict hierarchy queries to definitions reachable from the explicit kit top."""
    from kit_assembly import _masked_rtl
    masked = _masked_rtl(text)
    definitions = {}
    for match in re.finditer(r"^\s*module\s+(\w+)(.*?)\bendmodule\b", masked, re.S | re.M):
        definitions.setdefault(match[1], []).append(match)
    selected, visiting = set(), set()
    call = re.compile(r"\b(\w+)\s*(?:#\([^;]*?\))?\s+(\w+)\s*\(")

    def visit(name):
        if name in visiting:
            raise ValueError(f"recursive selected kit hierarchy at {name}")
        if name in selected:
            return
        if len(definitions.get(name, [])) != 1:
            raise ValueError(f"selected kit module {name} is missing or duplicated")
        visiting.add(name)
        body = definitions[name][0][2]
        for cell in call.finditer(body):
            # DIE-HBM-91-KCLS 11-08 (class k2): a module that instantiates ITSELF is a generate-terminated recursive
            # tree (ot_hdc_v41x_addtree #(.N(N/2)) u_l/u_r under `else begin : g_rec`); its one definition is already
            # being selected, so the self-cell adds nothing.  Mutual recursion (A -> B -> A) still fails closed.
            if cell[1] == name:
                continue
            if cell[1] in definitions:
                visit(cell[1])
        visiting.remove(name)
        selected.add(name)

    visit(top)
    return "\n".join(text[m.start():m.end()]
                     for name, matches in definitions.items() if name in selected
                     for m in matches)


def _kit_inst_path(txt, inst, mod_re, owner_module=None):
    """Dotted instance path of the ONE `<mod_re> inst (` instance from the kit top of the bound RTL text (each enclosing
    module instantiated exactly once up to a module nobody instantiates, e.g. kit top -> u_bound -> inst); else None.
    owner_module restricts the local name to an already verified reset-forest owner."""
    txt = re.sub(r"//[^\n]*|/\*.*?\*/", "", txt, flags=re.S)       # "bound module X" in a header comment
    mods = {m.group(1): m.group(2) for m in re.finditer(r"^\s*module\s+(\w+)(.*?)\bendmodule\b", txt, re.S | re.M)}
    own = [mn for mn, body in mods.items()
           if (owner_module is None or mn == owner_module) and re.search(rf"\b{mod_re}\s*(?:#\([^;]*?\))?\s*{re.escape(inst)}\s*\(", body)]
    if len(own) != 1:
        return None
    path, mn = [inst], own[0]
    for _ in range(len(mods)):
        up = [(pn, m.group(1)) for pn, body in mods.items() if pn != mn
              for m in re.finditer(rf"\b{re.escape(mn)}\s*(?:#\([^;]*?\))?\s*(\w+)\s*\(", body)]
        if not up:
            return ".".join(reversed(path))
        if len(up) != 1:
            return None
        mn = up[0][0]
        path.append(up[0][1])
    return None


def _bound_reset_identity(tree):
    """A reset tree without what gen adds later: physical_inst on core_resets is resolved before install, the bound receipt never has it."""
    tree = json.loads(json.dumps(tree))
    for c in (tree or {}).get("core_resets") or []:
        c.pop("physical_inst", None)
    return tree


def _report_bound_reset_mismatch(tn, captured, solved, solve_error):
    """Emit the GEN worker's actual comparison, including hierarchy-wide changes on locally short trees."""
    detail = reset_identity_detail(tn, captured, solved, solve_error)
    print("gen phys: RESET_IDENTITY " + json.dumps(detail, sort_keys=True), flush=True)


def reset_identity_detail(tn, captured, solved, solve_error):
    """RESET_IDENTITY mismatch facts (sha / relay count / changed keys / first changed relay): the ONE text the generator prints and the plan gate reports."""
    import bound_reset_contract as BRC

    def summary(tree):
        return dict(sha256=BRC.digest(tree), relays=len(tree.get("relays") or []),
                    depth=tree.get("depth"), reach_um=tree.get("reach_um"), max_hop_um=tree.get("max_hop_um"))

    detail = dict(type=tn, captured=summary(captured))
    if isinstance(solved, dict):
        detail["solved"] = summary(solved)
        detail["changed"] = sorted(k for k in captured.keys() | solved.keys()
                                   if k not in captured or k not in solved or captured[k] != solved[k])
        old = {r["name"]: r for r in captured.get("relays") or [] if isinstance(r, dict) and isinstance(r.get("name"), str)}
        new = {r["name"]: r for r in solved.get("relays") or [] if isinstance(r, dict) and isinstance(r.get("name"), str)}
        name = next((n for n in sorted(old.keys() | new.keys()) if old.get(n) != new.get(n)), None)
        if name is not None:
            detail["first_changed_relay"] = dict(name=name, captured=old.get(name), solved=new.get(name))
    else:
        detail["solve_error"] = solve_error or "no solved tree"
    return detail


def install_collector_event(P, tn, lands, rtl_files, plan_tree=None):
    """KW-FIX-27 11-07 three-reset-tree class (DIE-S81-73, Codex): the collector RTL comes from the sidecar event tree,
    the native u_rrl_* relays from the captured solve, and install_bound_native_reset puts that solve in the contract's
    collector_tree.  Collector placement (landing_place) therefore names collector nodes from the sidecar event, kept
    apart from the bound_reset mapping, and they must be the collectors the bound RTL holds: a kit that cannot agree
    stops here instead of at OT_CLAND in global place.  No event or inactive collector: nothing changes.

    DIE-S81-85 11-09 (dsdv_slice_kv512_C__t1, plan 65648816, bind6): the bind emits the collectors on
    LC.effective_tree(plan type, table tree) (S81-OTHERFAIL-1: a soft plan landing_contract.collector_tree wins over
    the table copy), and clock_landing_verify checks that same tree.  plan_tree is that plan collector_tree as the plan
    file holds it, taken BEFORE install_bound_native_reset may replace it with the native solve.  Candidate event trees:
    the bind's choice first, then the plain sidecar tree (KW-FIX-27 form); the first whose collectors equal the bound
    RTL is installed.  No plan_tree: only the sidecar tree, as before."""
    import gen_rtl
    import landing_collector as LC
    import landing_place as LP
    info = ((getattr(lands, "collector", None) or {}).get("types") or {}).get(tn)
    contract = P.types[tn].get("clock", {}).get("landing_contract")
    if not info or not contract or not info["mask"].get("active") or lands.dataflow:
        return
    sources = _live_local_sources(tn, info["local_sources"], contract, rtl_files)
    trees = [info["tree"]]
    if plan_tree is not None:
        bind_tree = LC.effective_tree(dict(clock=dict(landing_contract=dict(collector_tree=plan_tree))), info["tree"])
        if bind_tree is not info["tree"]:
            trees.insert(0, bind_tree)
    events = [dict(tree=tr, collector_root_node=info.get("collector_root_node", "rst_root_n"),
                   local_sources=sources, children=info["children"],
                   collector_egress_um=contract.get("collector_egress_um")) for tr in trees]
    pat = re.compile(r"\bot_dp_landing_collect\b[^;]*?\b(u_cland_collect_\w+)\s*\(")
    bound = set()
    for f in rtl_files:
        if Path(f).suffix in (".sv", ".v"):
            text = Path(f).read_text(errors="replace")
            if "ot_dp_landing_collect" in text:
                bound.update(pat.findall(text))
    for k, event in enumerate(events):
        expected = LP.collector_instances(event)
        if bound == expected:
            break
    else:
        raise gen_rtl.GenError(f"type {tn}: sidecar collector event differs from the bound collector RTL: "
                               f"event only {sorted(expected - bound)[:5]}, RTL only {sorted(bound - expected)[:5]} "
                               f"({len(expected)} vs {len(bound)}); bind and --clock-landing are from different events"
                               + (" (plan collector_tree checked too)" if len(events) > 1 else ""))
    contract["collector_event"] = event
    src = "the plan collector_tree (bind effective tree)" if len(events) > 1 and k == 0 else "the sidecar event"
    print(f"gen phys: type {tn}: collector placement from {src}, {len(expected)} collectors = bound RTL", flush=True)


def _live_local_sources(tn, sources, contract, rtl_files):
    """KV-HUB 11-30 (kv3_hub_C ft22_i, kv3_hub_Ei ft50_i, kv3_hroot i_host_die_rst_n on plan C2): a plan row removed the
    bus from the type, the as-built sidecar kept its collector local source, and global place died after floorplan with
    'OT_CLAND missing actual status net landing_ready_<bus>'.  A sidecar source is stale, and gets no status seat, only when
    BOTH the plan contract's collector_local_sources and the bound RTL lack it; a source either of them still holds is
    kept (placement fails closed as before).  No published plan rows or no bound landing status RTL: all kept."""
    planned = {s.get("name") for s in contract.get("collector_local_sources") or []}
    extra = [s for s in sources if s.get("name") not in planned]
    if not planned or not extra:
        return sources
    wired = set()
    for f in rtl_files:
        if Path(f).suffix in (".sv", ".v"):
            wired.update(re.findall(r"\blanding_(?:ready|fault)_(\w+)", Path(f).read_text(errors="replace")))
    if not wired:
        return sources
    stale = [s.get("name") for s in extra if s.get("name") not in wired]
    if not stale:
        return sources
    print(f"gen phys: type {tn}: CLAND-STALE-SOURCE {len(stale)} sidecar collector source(s) absent from the plan contract "
          f"and the bound RTL, no status seat: {stale}", flush=True)
    return [s for s in sources if s.get("name") not in stale]


HEAD_RAW_EXPORT_PAIR_CELL = """module ot_dp_head_raw_export_pair (
    input wire clk, d,
    (* keep *) output reg q,
    (* keep *) output reg export_q
);
    always @(posedge clk) begin
        q <= d;
`ifdef OT_HEAD_RAW_EXPORT_MUTANT_LATE
        export_q <= q;
`else
        export_q <= d;
`endif
    end
endmodule
"""


def bound_reset_identity(P, tn, source_contract, cap_scope=None):
    """THE reset-identity comparison (the generator's and the plan gate's one function): the captured bound reset tree of SOURCE_CONTRACT against the tree the
    tools solve now for type TN of plan P, with the cap the tree was bound with (FLOW-NOADV-R2/R3).  -> (captured, solved, solve_error); solved == captured = identity holds."""
    import copy
    import bound_reset_contract as BRC
    import reset_tree as RT
    import cbc_rules as _CBC
    tree = copy.deepcopy(source_contract["tree"])
    solve_error = None
    solved = None
    captured = _bound_reset_identity(tree)
    # FLOW-NOADV-R2/R3: solve with the cap the tree was BOUND with (receipt reach_cap_um), not the tool default or env.
    # A receipt without the field (written before it) probes the caps that were ever in force and takes the one whose
    # solve IS the captured tree; tree.reach_um is the per-type reach, never the cap.
    explicit = BRC.reach_cap_um(source_contract) or BRC.reach_cap_um(tree)
    for cap in ([explicit] if explicit else list(BRC.LEGACY_CAPS) + [None]):
        try:
            with _CBC.bound_reset_hop_cap(cap):
                solved = _bound_reset_identity(RT.for_type(P, tn))
            solve_error = None
        except Exception as exc:
            solved = None
            solve_error = f"{type(exc).__name__}: {exc}"
        if solved == captured:
            if cap_scope is not None and not explicit and cap:
                cap_scope.enter_context(_CBC.bound_reset_hop_cap(cap))
            break
    return captured, solved, solve_error


def install_bound_native_reset(P, tn, rtl_files, source_contract=None, cap_scope=None):
    """Opt-in bound reset authority: verify the explicit tree against the ONE native hierarchy.

    Isolated physical plans do not define the native reset entry role. No guessed
    singleton root or newly solved relay topology may replace already bound RTL.
    """
    import copy
    import math
    from functools import cache
    import gen_rtl
    import reset_tree as RT
    import bound_reset_contract as BRC
    source_contract = source_contract or BRC.kit(rtl_files, tn)
    landing_contract = P.types[tn].get("clock", {}).get("landing_contract", {})
    declared_tree = landing_contract.get("collector_tree")
    if source_contract:
        BRC.validate(source_contract, tn)
        tree = copy.deepcopy(source_contract["tree"])
        if declared_tree is not None and any(tree.get(k) != v for k, v in declared_tree.items()):
            # The plan's published collector_tree is a snapshot; bind emits RT.for_type(plan). A snapshot older than the
            # solve is provably stale when the current solve IS the captured tree: the RTL is right, use its tree and say so.
            # Any other difference (bind from another plan, edited graph) still stops.
            captured, solved, solve_error = bound_reset_identity(P, tn, source_contract, cap_scope)
            if solved != captured:
                _report_bound_reset_mismatch(tn, captured, solved, solve_error)
                raise gen_rtl.GenError(f"type {tn}: physical collector_tree differs from captured bound reset identity; preserve original IDs/edges/coordinates")
            P.types[tn].setdefault("clock", {}).setdefault("landing_contract", {})["collector_tree"] = copy.deepcopy(tree)
            print(f"gen phys: NOTE type {tn}: published collector_tree is stale, the current solve equals the captured bound reset tree; using the captured tree", flush=True)
    else:
        tree = copy.deepcopy(declared_tree)
    if not isinstance(tree, dict) or tree.get("entry") not in ("sync", "relayed"):
        raise gen_rtl.GenError(f"type {tn}: bound native reset requires explicit collector_tree entry/topology")
    if tree.get("type") != tn or tree.get("sync_stages") != 2:
        raise gen_rtl.GenError(f"type {tn}: bound native reset requires matching type and two entry stages")
    # KV-PLAN-2 11-09 (kv3_hub_C, the die's root type: entry sync + PLL lock): the root lock qualifier is verified
    # exactly instead of refused.  reset_tree._root_entry_lines emits u_rst_root (.sync_rst_n(rst_por_n)) ->
    # ot_dp_lockq #(.STABLE(stable)) u_rst_lockq (.d(rst_por_n), .locked(LOCK_SRC), .q(rst_root_n)) and bind.py drives
    # LOCK_SRC from the one declared leaf output {inst}.{pin}; every one of those facts is checked below.  A tree
    # without lock is unchanged; a lock on a relayed entry (never emitted by reset_tree) still stops.
    lock = tree.get("lock")
    if lock and tree.get("entry") != "sync":
        raise gen_rtl.GenError(f"type {tn}: bound native root lock qualification requires a sync entry")
    if lock and (not isinstance(lock, dict) or (not lock.get("tied") and (not lock.get("inst") or not lock.get("pin")))
                 or type(lock.get("stable")) is not int or lock["stable"] < 1
                 or lock.get("stages") != lock["stable"] + RT.LOCKQ_EXTRA):
        raise gen_rtl.GenError(f"type {tn}: bound native root lock qualifier declaration is incomplete "
                               f"(inst, pin, stable >= 1, stages = stable + {RT.LOCKQ_EXTRA})")
    if tree.get("relay_driver"):
        raise gen_rtl.GenError(f"type {tn}: bound native paired reset drivers require a separately qualified placement contract")
    try:
        pin_copies = RT.pin_root_copies(tree)
        start_copies = RT.pin_start_copies(tree)
    except RT.ResetError as exc:
        raise gen_rtl.GenError(f"type {tn}: {exc}") from exc
    w, h = P.types[tn]["outline_um"]
    overlay = landing_contract.get("bound_reset_placement")
    # Cropping may exclude a historical coordinate in the immutable bound tree.
    # Only an explicitly authored overlay for that receipt can replace it.
    # BRC.placement still checks the effective sites, image, hierarchy and reach.
    resites = {}
    if (source_contract and isinstance(overlay, dict)
            and overlay.get("schema") == "opentallas.bound_reset_placement.v1"
            and overlay.get("source_tree_sha256") == source_contract["tree_sha256"]
            and isinstance(overlay.get("sites"), dict)):
        resites = overlay["sites"]
    entry_names = ({"root": "u_rst_root", "start_in": "u_run_root"} if tree["entry"] == "sync"
                   else {"root": "u_rst_in", "start_in": "u_run_in"})
    for label, xy in [("root", tree.get("root")), ("start_in", tree.get("start_in"))] + [
            (r.get("name", "relay"), r.get("xy")) for r in tree.get("relays", [])] + [
            (c['name'], c['xy']) for c in pin_copies + start_copies]:
        if label == "start_in" and not tree.get("start"):
            continue
        name = entry_names.get(label, label)
        if (not isinstance(xy, (list, tuple)) or len(xy) != 2
                or any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in xy)
                or (name not in resites and not (0 <= xy[0] <= w and 0 <= xy[1] <= h))):
            raise gen_rtl.GenError(f"type {tn}: native reset {label} coordinate outside outline")
    relays = tree.get("relays")
    if (not isinstance(relays, list) or not relays
            or len({r.get("name") for r in relays}) != len(relays)
            or len({r.get("q") for r in relays}) != len(relays)):
        raise gen_rtl.GenError(f"type {tn}: native reset requires unique explicit relay names/nets")
    by_net = {r["q"]: r for r in relays}
    depths = {"rst_root_n": 0}
    def depth(q, visiting):
        if q in depths:
            return depths[q]
        if q not in by_net or q in visiting:
            raise gen_rtl.GenError(f"type {tn}: native reset has missing/cyclic topology at {q}")
        r = by_net[q]
        value = depth(r["d"], visiting | {q}) + 1
        if r.get("depth") != value:
            raise gen_rtl.GenError(f"type {tn}: native reset declared depth differs at {r['name']}")
        depths[q] = value
        return value
    for q in by_net:
        depth(q, set())
    for i in range(len(tree.get("taps", []))):
        if depths.get(f"rst_n_t{i}") != tree.get("depth"):
            raise gen_rtl.GenError(f"type {tn}: native reset tap {i} release depth differs")
    text = "\n".join(Path(f).read_text() for f in rtl_files if Path(f).suffix in (".sv", ".v"))
    scoped_text = text
    top = P.types[tn].get("module")
    if top is not None:
        try:
            scoped_text = _kit_rooted_rtl(text, top)
        except ValueError as exc:
            raise gen_rtl.GenError(f"type {tn}: native reset selected hierarchy: {exc}") from exc
    clean = re.sub(r"//[^\n]*|/\*.*?\*/", "", scoped_text, flags=re.S)
    modules = re.findall(r"^\s*module\s+(\w+)(.*?)\bendmodule\b", clean, re.S | re.M)
    # A forest can have thousands of relays but only a few cell classes. Index the headers once per
    # class and memoize the owner path. Inspect the exact statement and its pins only for each hit.
    statement_end = re.compile(r"([^;]*?)\)\s*;")

    @cache
    def instance_headers(module):
        pattern = re.compile(rf"\b{re.escape(module)}\s*(?:#\(([^;]*?)\))?\s*(\w+)\s*\(")
        headers = {}
        for module_name, body in modules:
            for match in pattern.finditer(body):
                headers.setdefault(match[2], []).append((module_name, body, match[1], match.end()))
        return headers

    @cache
    def owner_prefix(module):
        path = []
        for _ in modules:
            parents = [(name, parent) for name, rows in instance_headers(module).items()
                       for parent, _, _, _ in rows if parent != module]
            if not parents:
                return ".".join(reversed(path))
            if len(parents) != 1:
                break
            name, module = parents[0]
            path.append(name)
        return None

    paths, owner = {}, None
    verified_cell_classes = set()
    reset_cells = gen_rtl.CELLS + getattr(gen_rtl, "LOCKUP_CELLS", "")
    if tree.get("pin_entry_fall"):
        reset_cells += gen_rtl.ENTRY_FALL_CELLS
    entry_delay = tree.get("pin_entry_delay") or {}
    if entry_delay:
        import pin_entry_delay as PED
        if tree["entry"] != "relayed" or any(
                tree.get(key) for key in ("pin_entry_fall", "pin_entry_phase", "root_entry_negedge",
                                          "pin_root_copies", "pin_start_copies")):
            raise gen_rtl.GenError(f"type {tn}: native pin entry delay needs a plain rising-edge entry")
        reset_cells += PED.CELL_RTL
    # KV-OWN-HG: FLOW-6 private reader-START copy.  The raw relay of a wavefront OUT tap may be the exact canonical
    # ot_dp_head_raw_export_pair (same clk/D/Q, export_q <= D); its canonical body is the repo cell, never the bound text.
    PAIR = "ot_dp_head_raw_export_pair"
    reset_cells += "\n" + HEAD_RAW_EXPORT_PAIR_CELL      # embedded: an rt tools tree has no rtl/ (test pins it to the repo cell)
    _nck = RT.consumer_count(tree)
    out_raw = {f"rr_t{_nck + k}" for k in range(len(tree.get("outs") or []))} if tree.get("start") else set()

    def canonical_cell(src, module):
        src = re.sub(r"//[^\n]*|/\*.*?\*/", "", src, flags=re.S)
        found = re.findall(rf"\bmodule\s+{re.escape(module)}\b(.*?)\bendmodule\b", src, re.S)
        return re.sub(r"\s+", "", found[0]) if len(found) == 1 else None

    def check(name, module, ports, *, delay_count=None):
        nonlocal owner
        if module not in verified_cell_classes:
            actual_cell = canonical_cell(text, module)
            if module == "ot_dp_head_raw_export_pair" and actual_cell is None:
                # kit-rtl runs this check before the closure step adds the shared landing cell file: an absent definition is
                # resolved to the repo cell there (undefined at synth otherwise); a PRESENT definition must still equal it.
                actual_cell = canonical_cell(reset_cells, module)
            if actual_cell is None or actual_cell != canonical_cell(reset_cells, module):
                raise gen_rtl.GenError(f"type {tn}: native reset cell {module} source differs from canonical stage/gate behavior")
            verified_cell_classes.add(module)
        hits = [row for row in instance_headers(module).get(name, ()) if owner is None or row[0] == owner[0]]
        owners = {row[0] for row in hits}
        prefix = owner_prefix(next(iter(owners))) if len(owners) == 1 else None
        if prefix is None:
            raise gen_rtl.GenError(f"type {tn}: native reset {name}: missing/duplicate/wrong-module hierarchy")
        if len(hits) != 1:
            raise gen_rtl.GenError(f"type {tn}: native reset {name}: ambiguous instance")
        module_name, body, parameter_text, offset = hits[0]
        statement = statement_end.match(body, offset)
        if statement is None:
            raise gen_rtl.GenError(f"type {tn}: native reset {name}: ambiguous instance")
        connection_text = statement[1]
        pin_pattern = r"\.(\w+)\s*\(\s*([^()]*)\s*\)"
        connections = re.findall(pin_pattern, connection_text)
        actual = dict(connections)
        if delay_count is not None:
            count = re.fullmatch(r"\s*\.N\s*\(\s*(\d+)\s*\)\s*", parameter_text or "")
            if count is None or int(count[1]) != delay_count:
                raise gen_rtl.GenError(f"type {tn}: native reset {name}: expected explicit delay count {delay_count}")
            named_pins = rf"\s*{pin_pattern}(?:\s*,\s*{pin_pattern}){{{len(ports)-1}}}\s*"
            if not re.fullmatch(named_pins, connection_text) or actual.keys() != ports.keys():
                raise gen_rtl.GenError(f"type {tn}: native reset {name}: clock/data/reset topology differs")
        if any(re.sub(r"\s+", "", actual.get(k, "")) != re.sub(r"\s+", "", v) for k, v in ports.items()):
            raise gen_rtl.GenError(f"type {tn}: native reset {name}: clock/data/reset topology differs")
        if owner is not None and owner != (module_name, prefix):
            raise gen_rtl.GenError(f"type {tn}: native reset instances do not share the declared wrapper hierarchy")
        owner = module_name, prefix
        paths[name] = f"{prefix}.{name}" if prefix else name
        return body

    sync = tree["entry"] == "sync"
    ent = "u_rst_root" if sync else "u_rst_in"
    # Reset and START may have independently declared input delays.
    mod = "ot_dp_rsync_s2" if sync else "ot_dp_rrelay_fn" if tree.get("pin_entry_fall") else "ot_dp_rrelay"

    def check_entry(name, role, source, target):
        count = entry_delay.get(role, 0)
        if type(count) is not int or count < 0:
            raise gen_rtl.GenError(f"type {tn}: native reset {name}: invalid delay count")
        return check(name, "ot_dp_rrelay_delay" if count else mod,
                     {"clk": "clk", "async_rst_n" if sync else "d": source,
                      "sync_rst_n" if sync else "q": target}, delay_count=count or None)

    body = check_entry(ent, "reset", "arst_n", "rst_por_n" if lock else "rst_root_n")
    for c in pin_copies[1:]:
        check(c['name'], "ot_dp_rrelay", {"clk": "clk", "d": "arst_n", "q": c['q']})
    for c in start_copies[1:]:
        check(c['name'], "ot_dp_rrelay", {"clk": "clk", "d": "start_i", "q": c['q']})
    if pin_copies or start_copies:
        for c in pin_copies + start_copies:
            references = len(re.findall(r"\b" + re.escape(c['q']) + r"\b", body))
            if references != 2 + len(c['loads']):
                raise gen_rtl.GenError(f"type {tn}: pin reset copy {c['name']} has undeclared loads or drivers")
    lock_path = None
    if lock:
        check("u_rst_lockq", "ot_dp_lockq", {"clk": "clk", "d": "rst_por_n",
                                             "locked": RT.HOLD_TIED if lock.get("tied") else RT.LOCK_SRC, "q": "rst_root_n"})
        # kept out of native_paths: the qualifier is no relay node (reset_tree.tcl places none for it), and captured
        # receipts of lock-free trees stay comparable
        lock_path = paths.pop("u_rst_lockq")
        stable = re.findall(r"\bot_dp_lockq\s*#\(\s*\.STABLE\(\s*(\d+)\s*\)\s*\)\s*u_rst_lockq\s*\(", body)
        if stable != [str(lock["stable"])]:
            raise gen_rtl.GenError(f"type {tn}: native reset lock qualifier STABLE differs from the tree ({lock['stable']})")
        drv = re.findall(rf"\bassign\s+{RT.LOCK_SRC}\s*=\s*([^;]+);", body)
        if lock.get("tied"):
            if drv:
                raise gen_rtl.GenError(f"type {tn}: tied root stable counter (reset.source.hold) carries a lock source "
                                       f"{RT.LOCK_SRC}")
        net = re.fullmatch(r"\s*(\w+)\s*(?:\[\s*0\s*\])?\s*", drv[0]) if len(drv) == 1 else None
        if net is None and not lock.get("tied"):
            raise gen_rtl.GenError(f"type {tn}: native reset lock source {RT.LOCK_SRC} needs exactly one plain driver")
        users = [] if lock.get("tied") else \
            re.findall(rf"\.(\w+)\s*\(\s*{re.escape(net.group(1))}\s*(?:\[[^\]]*\])?\s*\)", body)
        if not lock.get("tied") and users.count(lock["pin"]) != 1:
            raise gen_rtl.GenError(f"type {tn}: native reset lock source is not exactly one {lock['inst']}.{lock['pin']} "
                                   "leaf output")
        if len(re.findall(r"\brst_por_n\b", re.sub(r"\bwire\s+rst_por_n\s*;", "", body))) != 2:
            raise gen_rtl.GenError(f"type {tn}: native reset rst_por_n must join only u_rst_root and u_rst_lockq")
    if tree.get("start"):
        check_entry("u_run_root" if sync else "u_run_in", "start", "start_i", "run_root")
    # The verified entry must reach the physical kit ports through the exact
    # native wrapper, never a tied or privately substituted reset/clock input.
    child = owner[0]
    checked_wrappers = set()
    while child not in checked_wrappers:
        checked_wrappers.add(child)
        parents = []
        for rows in instance_headers(child).values():
            for module_name, parent_body, _, offset in rows:
                statement = statement_end.match(parent_body, offset)
                pins = re.findall(r"\.(\w+)\s*\(\s*([^()]*)\s*\)", statement[1]) if statement else []
                parents.append((module_name, dict(pins)))
        if not parents:
            break
        if len(parents) != 1 or any(re.sub(r"\s+", "", parents[0][1].get(port, "")) != port for port in ("clk", "arst_n")):
            raise gen_rtl.GenError(f"type {tn}: native reset wrapper clock/reset entry is not an exact passthrough")
        child = parents[0][0]
    else:
        raise gen_rtl.GenError(f"type {tn}: native reset wrapper hierarchy contains a cycle")
    expected_outs = {f"rst_o_{k}" for k in range(len(tree.get("outs", [])))}
    actual_outs = set(re.findall(r"\boutput\s+(?:wire\s+)?(rst_o_\d+)\b", body))
    if actual_outs != expected_outs:
        raise gen_rtl.GenError(f"type {tn}: native reset output inventory differs")
    expanded = RT.physical_reset_relays(tree)
    physical_nodes = []
    output_relays = RT.out_relays(tree)
    # RLK-1108 latch form (reset_tree.lockup_hops): the bound RTL carries one hop lockup latch ot_dp_lk in front of
    # each internal hop's capture relay; verify it exactly (launch q -> latch -> relay d) and record its hierarchy so
    # reset_tree.tcl places it at the hop midpoint.  No latch form = no lockup hops = unchanged checks.
    lockup = {r["name"]: RT.lockup_latch_names(r["name"]) for r in RT.lockup_hops(tree)}
    for r in expanded:
        gated = r.get("role") == "gated"
        ports = {"clk": "clk", "d": r["d"], "q": r["q"]}
        if r["name"] in lockup:
            li, lq = lockup[r["name"]]
            check(li, "ot_dp_lk", {"clk": "clk", "d": r["d"], "q": lq})
            ports["d"] = lq
        if gated:
            ports["run"] = r["run"]
        output = output_relays.get(r["q"])
        if output is not None:
            ports["q"] = f"rst_o_{output}"
        cell = RT.relay_cell(tree, r, gated=gated)
        if (cell == "ot_dp_rrelay" and r.get("role") == "raw" and r["q"] in out_raw
                and r["name"] in instance_headers(PAIR)):
            cell = PAIR
            ports["export_q"] = f"{r['q']}_reader_raw"
        check(r["name"], cell, ports)
        physical_nodes.append(dict(r, q=ports["q"], d=r.get("dlab", r["d"]), optional=False))
        if output is not None:
            copy_name = r["name"] + "_t"
            check(copy_name, RT.relay_cell(tree, r, gated=gated), dict(ports, q=r["q"]))
            physical_nodes.append(dict(r, name=copy_name, optional=True))
    actual_nodes = set(re.findall(r"\bot_dp_(?:r(?:relay|gate)(?:_drive|_nl)?|head_raw_export_pair)\s+(u_[rs]rl_\w+)\s*\(", body))
    for k in range(len(out_raw)):
        net = f"rr_t{_nck + k}"
        if not (re.search(rf"\bassign\s+rst_o_{k}\s*=\s*{net}\s*;", body)
                and re.search(rf"\bassign\s+start_o_{k}\s*=\s*rn_{net}\s*;", body)):
            raise gen_rtl.GenError(f"type {tn}: native reset out rst_o_{k} is not the registered raw tap {net} of its own relay")
    if actual_nodes != {r["name"] for r in physical_nodes}:
        raise gen_rtl.GenError(f"type {tn}: native reset has undeclared or missing relay nodes")
    entry_parameters = r"(?:#\([^;]*?\)\s*)?" if entry_delay else ""
    entries = set(re.findall(rf"\bot_dp_r\w+\s+{entry_parameters}(u_(?:rst|run)_(?:in|root)(?:_\w+)?)\s*\(", body))
    expected_entries = {ent} | ({"u_run_root" if sync else "u_run_in"} if tree.get("start") else set())
    expected_entries |= {c['name'] for c in pin_copies + start_copies}
    if entries != expected_entries:
        raise gen_rtl.GenError(f"type {tn}: native reset entry role disagrees with the actual wrapper")
    if source_contract and source_contract.get("native_paths") and source_contract["native_paths"] != paths:
        raise gen_rtl.GenError(f"type {tn}: native reset hierarchy differs from captured kit receipt")
    try:
        physical_nodes, placement_sites, placement_review, planned_native_max_hop = BRC.placement(P, tn, tree, physical_nodes, paths, source_contract)
    except ValueError as exc:
        raise gen_rtl.GenError(f"type {tn}: {exc}") from exc
    contract = dict(tree=tree, entry_path=paths[ent], native_paths=paths, physical_nodes=physical_nodes,
                    placement_sites=placement_sites, placement_review=placement_review, planned_native_max_hop_um=planned_native_max_hop,
                    source="captured bound tree + exact native RTL hierarchy/port topology" if source_contract else "explicit collector_tree + exact bound RTL hierarchy/port topology",
                    source_authority=source_contract, core_reset_policy="preserve bound connections; no native core-port rewiring",
                    verified_cell_classes=sorted(verified_cell_classes), opt_in=True)
    if lock:
        contract["lock_qualifier"] = dict(lock, path=lock_path, source=RT.HOLD_TIED if lock.get("tied") else RT.LOCK_SRC)
    if not hasattr(P, "_bound_native_reset_contracts"):
        P._bound_native_reset_contracts = {}
    P._bound_native_reset_contracts[tn] = contract
    return contract


def bound_parent_id_plan(raw, kit_rtl):
    """Project already declared child ID inputs promoted by bind into bound-kit metadata.

    The bind manifest supplies the physical name; plan declarations remain the
    authority for the exact child, identity port and width. No arbitrary bound
    port is accepted, and the caller's plan is never changed.
    """
    import copy
    from parent_id_straps import type_parent_id_straps, with_sub_core_id_leaves
    from bind import short_id
    from bound_r8_straps import project
    raw = project(raw, kit_rtl)
    result = raw
    for tn, filelist in (kit_rtl or {}).items():
        t = raw["partition_types"][tn]
        if not type_parent_id_straps(t):
            continue
        kj = Path(filelist).with_name("kit_rtl.json")
        kr = json.loads(kj.read_text())
        # DIE-HBM-90-TSTRAP 11-07: the bind promotes a sub-core's declared ID on the as-built leaf that holds it
        # (exact asbuilt.sub_core_leaf table, Binder.__init__ sets parent_id_leaf), e.g. plan hard core
        # u_sfucore_Q_lane14__fr (physical_inst u_sfucore_Q_lane14.u_fcore.u_core.u_fr) -> bound leaf
        # u_sfucore_Q_lane14.map_lane_j.  Resolve the declarations with the same table from the producer manifest
        # the kit records, so the manifest row and the plan declaration name the same leaf.  Width, name and the
        # actual kit input are still checked exactly below; no table = unchanged behaviour.
        import bound_r8_straps as _BRS          # FLOW-PROC-A 11-21: kit copy of the as-built leaf tables first (fp7: as-built on one host only)
        sub_core_leaf = _BRS.asbuilt_leaf(kj, kr).get("sub_core_leaf") or {}
        t = with_sub_core_id_leaves(t, sub_core_leaf)
        declarations = type_parent_id_straps(t)
        import bound_r8_straps as _BRS          # FLOW-PROC-A 11-21: kit copy first, then bind_out; a miss names the paths + host
        rows = _BRS.read_bind_json(kj, kr, "bind_parent_id_straps.json").get("types", {}).get(kr.get("bound_type", tn), {})
        actual = {r["port"]: (r["dir"], r["width"]) for r in kr.get("bound_only_pins", [])}
        additions = []
        declared_top = {r["name"]: r["width"] for r in t.get("id_straps", []) + t.get("count_straps", [])}
        import landing_tie_children as LTC
        declared_top.update(LTC.physical_use_pins(t))
        for name, row in rows.items():
            if "leaf" not in row:
                if declared_top.get(name) != row.get("width"):
                    raise ValueError(f"type {tn}: undeclared top-level ID {name} in bind manifest")
                continue
            leaf, port, width = row["leaf"], row["port"], row["width"]
            # A physical alias is represented by the native port in the bind manifest.
            desc = next((d for d in t.get("contents", []) + t.get("hard_cores", [])
                         if d.get("parent_id_leaf", d.get("inst")) == leaf
                         and (d.get("straps") or d.get("parent_id_straps"))), {})
            alias = {v: k for k, v in (desc.get("physical_id_alias") or {}).items()}
            declared = declarations.get(leaf, {}).get(alias.get(port, port))
            if (not declared or declared["width"] != width
                    or name != short_id(f"strap_{leaf}__{port}", 80)
                    or actual.get(name) != ("input", width)):
                raise ValueError(f"type {tn}: bound parent ID {name} disagrees with plan or kit ports")
            if name in declared_top:
                # DIE-QC-61 11-01: the plan already declares this validated child ID as a top-level strap (QC CB batch
                # b1fef12091e: tile_id under count_straps).  Promoting it again duplicated the kit strap list
                # (sdc_lint straps: duplicate names, 12 QC CB types).  Same name + width = already declared.
                if declared_top[name] != width:
                    raise ValueError(f"type {tn}: bound parent ID {name} width {width} != declared {declared_top[name]}")
                continue
            additions.append(dict(name=name, width=width))
        if additions:
            if result is raw:
                result = copy.deepcopy(raw)
            target = result["partition_types"][tn]
            existing = {r["name"]: r for r in target.get("id_straps", [])}
            for row in additions:
                if row["name"] in existing and existing[row["name"]]["width"] != row["width"]:
                    raise ValueError(f"type {tn}: conflicting promoted ID width {row['name']}")
                existing.setdefault(row["name"], row)
            target["id_straps"] = list(existing.values())
    return result


FT_HOP_MAXWIRE_UM = 110.0   # FT-HOP-M2-WIRE: repeater pitch on ft-station hop nets (ft_hop_maxwire.tcl)


def ft_hop_maxwire_um(t):
    """OT_FT_MAXWIRE_UM of type t (ft_hop_maxwire.tcl), 0 = off: types with ft slots (FT-HOP-M2-WIRE) or clock-landing
    bands (CLAND-RING-LOCALITY 11-12: the ring -> capture hop); partition_types.<t>.ft_hop_maxwire_um overrides."""
    if not (t.get("ft_slots") or ((t.get("clock") or {}).get("landing_contract") or {}).get("bands")):
        return 0
    return t.get("ft_hop_maxwire_um", FT_HOP_MAXWIRE_UM)


def _bound_kit_plan(raw, kit_rtl, plan_path):
    # Only the bound kit metadata receives promoted child inputs. The plan-only
    # die emitter retains its original parent declarations and tie values.
    P = S.Plan(bound_parent_id_plan(raw, kit_rtl), plan_path)
    # KW-FIX-1/S81PF 11-02 (default on): a bound kit places its plan macros by their bound netlist path (bind flattens
    # u_r0.u_bn0 -> u_bound.u_u_r0_u_bn0); declared as the kit-only physical identity, receipt in each kit.
    praw, macro_paths = BMP.project(P.raw, kit_rtl)
    if macro_paths:
        P = S.Plan(praw, plan_path)
    # io_hold_parent hashes the die plan. Kit-only name projections can differ
    # even with the same input plan when callers generate different type subsets.
    P.io_hold_parent_raw = raw
    return P, macro_paths


def _plan_sha(raw, plan_path=None):
    """sha256 of the plan file the kit was generated from (the canonical JSON of the plan when there is no file)"""
    import hashlib
    if plan_path and Path(plan_path).is_file():
        return hashlib.sha256(Path(plan_path).read_bytes()).hexdigest()
    return hashlib.sha256(json.dumps(raw, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def write_phys(raw, out, rtl_root=None, types=None, util=0.5, proof=False, kit_rtl=None,
               hold_ff_margin=HOLD_FF_MARGIN_DEFAULT, margins=None, skip_ir=False, max_wire_um=None, plan_path=None,
               rc_cal=True, master_slice=None, trial=False, gpl_plain=(), landing=None, hard_wrappers=(), cland_pinslot=(), bound_native_reset=(), private_clock_mesh=None,
               region_guide=None, dpl_diamond=(), native_cell_cap=None, type_overlay=None,
               prepared_type_overlay=None, landing_sidecar=None):
    """gpl_plain: types whose kit places on plain-wirelength GPL (pure-FT corridors, --gpl-plain).
    dpl_diamond: types whose kit legalizes with the diamond DPL (--dpl-diamond; FIRM landing-band DPL stall)."""
    """landing (opt-in, DIE-HEAD-4b, gen phys --clock-landing): the clock_landing_plan sidecar of a composed landed plan.
    The kit wrapper is the SAME landed wrapper gen rtl --clock-landing emits (clock_landings.type_rtl: rings, ring
    reset relays, monitor), every type generated so the sidecar's type check sees all copies, and each kit carries the
    landing ring RTL its wrapper instantiates (LANDING_RTL).  Default None: byte-identical kits."""
    """margins (slew_pct, cap_pct): repair_design SLEW_MARGIN / CAP_MARGIN (None: the R-FLOW default, RFLOW)."""
    """kit_rtl {type: filelist}: G3 kits take the bound partition RTL (bind.py kit-rtl: the bound module inside a
    port-only wrapper with the plan type's module name and exact pins) instead of the generated plan wrapper"""
    import gen_rtl
    import master_slice as MS
    plan_scope = S.plan_scope_mode(None, trial, types)        # PLAN-SCOPE 12-24: a wrong value / no --trial / no --types refuses before anything is read
    # KIT-OVERLAY-1 (opt-in, gen phys --type-overlay FILE): a positions-only intra-type overlay (type_overlay.py) on the
    # die's last strict-bound plan.  Exactly one --types type, validated for that type only (type-scoped schema + G0
    # subset + EQ projection); default None = byte-identical kits, whole-plan validation as before.
    overlay_receipt = None
    if type_overlay is not None:
        import type_overlay as TO
        ov = type_overlay if isinstance(type_overlay, dict) else TO.load_json(type_overlay)
        if not types or list(types) != [ov.get("type")]:
            raise gen_rtl.GenError(f"type overlay for {ov.get('type')!r} requires exactly --types {ov.get('type')}")
        try:
            prepared = (TO.read_prepared(raw, ov, plan_path, type_overlay, prepared_type_overlay, Path(out).parent)
                        if prepared_type_overlay else None)
            if prepared is not None:
                raw, overlay_receipt = prepared
                print("TYPE_OVERLAY REUSED prepared validation")
            else:
                raw, overlay_receipt = TO.apply_validated(raw, ov, plan_path=plan_path)
        except TO.OverlayError as exc:
            raise gen_rtl.GenError(str(exc)) from exc
    if private_clock_mesh:
        if not trial or set(private_clock_mesh) != {"kv3_pc__cl5a95b461"} or not types or set(types) != set(private_clock_mesh):
            raise ValueError("private clock request requires exact single TYPE and explicit --trial/--types")
        if not kit_rtl or set(private_clock_mesh) - set(kit_rtl):
            raise ValueError("private clock request requires the actual bound --kit-rtl readset")
    if not master_slice and not trial and MS.required(raw):     # 12.7c: refuse before writing anything
        raise SystemExit(MS.REFUSE)
    # OPUS-FIX-S81-SLICEC 11-20 (class B, tap density from the placed sink count): plan clock.tap_density types get the taps
    # their placed registers need (tap_resolve.apply_density) before anything is written; no key = unchanged kits
    if any((t.get("clock") or {}).get("tap_grid", {}).get("regs") for t in (raw.get("partition_types") or {}).values()):
        import copy
        raw = copy.deepcopy(raw)
        tap_grid_density(raw, plan_path, types)       # TAP-GRID-2130: clock.tap_grid regs -> the tap_density solve below
    if any((t.get("clock") or {}).get("tap_density") for t in (raw.get("partition_types") or {}).values()):
        import copy
        import tap_resolve
        raw = copy.deepcopy(raw)
        tap_resolve.apply_density(raw, plan_path, types)
    # TAPKEY-SITE 11-24: name-keyed tap tables (tap_offset / tap_window per_port_ps, tap_pin_heights_um, tap_group.fixed_taps)
    # of a type with a site stamp (clock.tap_sites_um) follow their SITE onto the grid solved above, so a re-solve that renumbers
    # clk_t<i> cannot point a row at another place; no stamp = unchanged
    import tap_site as _TSITE
    if _TSITE.needs_rekey(raw):
        import copy
        raw = copy.deepcopy(raw)
        _TSITE.rekey_plan(raw, plan_path, types, P=S.Plan(raw, plan_path), log=lambda m: print(m, file=sys.stderr))
    # plan-relative declarations (hard-core pins_file for the reset wavefront) resolve against the plan file
    P = S.Plan(raw, plan_path)
    # HEAD-HL9 12-05: clock.tap_offset.sites_required types must carry rows proven to sit at their own tap site (refuse, never time
    # another place or fall back to the flat window)
    if _TSITE.guard_types(raw):
        _gerr = _TSITE.guard_errors(raw, P, types)
        if _gerr:
            raise gen_rtl.GenError("clock.tap_offset.sites_required: stale-keyed tap rows:\n  " + "\n  ".join(_gerr[:20]))
    # KV-KITS-23: hard PHY partitions may contain ordinary mapped boundary glue.
    # Explicit bound RTL is mandatory: a plan-only hard macro must never become
    # a synthesized shell merely because this switch is present.
    native_reset_types = set(bound_native_reset or ())
    for tn in sorted(native_reset_types):
        if tn not in P.types or P.types[tn].get("hard"):
            raise gen_rtl.GenError(f"bound native reset {tn}: requires a declared non-hard bound type")
        if not types or tn not in types or not kit_rtl or tn not in kit_rtl:
            raise gen_rtl.GenError(f"bound native reset {tn}: requires explicit --types and --kit-rtl")
    root = Path(rtl_root) if rtl_root else Path(__file__).resolve().parent.parent.parent
    wrappers = set(hard_wrappers or ())
    for tn in sorted(wrappers):
        if tn not in P.types or not P.types[tn].get("hard"):
            raise gen_rtl.GenError(f"hard wrapper {tn}: must name an existing hard type")
        if not types or tn not in types or not kit_rtl or tn not in kit_rtl:
            raise gen_rtl.GenError(f"hard wrapper {tn}: requires explicit --types and --kit-rtl")
        if not type_macros(P, tn, root):
            raise gen_rtl.GenError(f"hard wrapper {tn}: requires a placed macro with LEF and TT/FF views")
    if master_slice:                                            # 12.7c: every slice checked before any kit is written
        for tn, t in sorted(P.types.items()):
            if (not t.get("hard") or tn in wrappers) and (not types or tn in types):
                MS.resolve(master_slice, tn, t["outline_um"], raw, trial, kind="partition")
    out = Path(out)
    rtl_dir = out / "_rtl"
    # PLAN-SCOPE 12-24 (COORD, opt-in OT_PLAN_VALIDATE_SCOPE=type, trial kits only): port-geometry errors of blocks that are neither the kit's type
    # nor a direct partner are not stopped; they are printed, written to every kit (plan_validate_foreign.json) with the DO_NOT_COUNT_PLAN_ERRORS marker.
    foreign_errs = []
    gtypes = types
    if kit_rtl:                # kit-rtl types take the bound RTL: no generated plan wrapper for them
        gtypes = [tn for tn in (types or P.types) if tn not in kit_rtl]
    # DIE-KV-31 (opt-in): --kit-rtl + --clock-landing = declaration only.  The bound RTL already carries the landing
    # rings (the binder ran the same sidecar), so nothing is re-emitted; the sidecar only yields each kit's face_guard
    # land_slots.json, checked against the bound RTL's u_cland_* instances (kit_rtl_land_slots).  Every selected type
    # must then be a kit-rtl type (a generated wrapper would need the landed emitter).
    land_decl_only = landing is not None and bool(kit_rtl)
    if landing is not None:
        if land_decl_only:
            plain = [tn for tn in (types or P.types) if tn not in kit_rtl and not P.types[tn].get("hard")]
            if plain:
                raise gen_rtl.GenError(f"clock landing with --kit-rtl declares land_slots only; types {plain[:5]} "
                                       "have no bound RTL (landing kits use the landed wrapper)")
        else:
            gtypes = None          # the landed emitter checks every copy of every type
    if kit_rtl and gtypes == []:
        # Every selected kit already has its complete bound RTL filelist.
        # Keep the same plan validation, but do not build an unused whole-die
        # top/pad map (including every unrelated partition and reset relay).
        # With a declaration-only landing sidecar, Landings and the bound RTL
        # land-slot/collector checks below still validate that exact contract.
        errs = (S.scope_errors_typed(S.validate(raw), types, raw) if overlay_receipt else
                S.scope_errors(S.validate(raw), types))
        if plan_scope == "type" and errs and not overlay_receipt:
            errs, _fe = S.split_foreign_port_errors(errs, types, raw)
            foreign_errs.extend(_fe)
        if errs:
            raise gen_rtl.GenError("plan invalid:\n  " + "\n  ".join(errs[:20]))
        out.mkdir(parents=True, exist_ok=True)
        files = []
    else:
        # A native physical kit with an explicit type selection consumes only
        # those wrappers/cells. The whole-die top and its reset-open pad map
        # are not inputs to any selected kit. Landed, bound/mixed and full-die
        # callers retain their existing emission paths and validation.
        native_selected_only = bool(types) and not kit_rtl and landing is None
        files = gen_rtl.write_rtl(raw, rtl_dir, rtl_root, gtypes, plan_path=plan_path,
                                  landing=None if land_decl_only else landing, landing_sidecar=landing_sidecar,
                                  emit_die_top=not (native_selected_only or
                                                    (land_decl_only and gtypes == [])),
                                  validate_types=types, typed_scope=bool(overlay_receipt),
                                  foreign_out=foreign_errs if plan_scope == "type" else None)
    if foreign_errs:
        print(f"PLAN_VALIDATE_SCOPE=type: {len(foreign_errs)} port-geometry error(s) outside {sorted(types or ())} (no port end on it) NOT stopped "
              f"(kits get DO_NOT_COUNT_PLAN_ERRORS):\n  " + "\n  ".join(foreign_errs), file=sys.stderr)
    P, macro_paths = _bound_kit_plan(raw, kit_rtl, plan_path)
    lands = None
    if landing is not None:    # DIE-HEAD-21: the same Landings write_rtl just validated -> per-type land_slots.json
        import clock_landings as CL
        lands = CL.Landings(raw, landing, plan_path=plan_path)
    cells = rtl_dir / "ot_dp_cells.sv"
    rs = root / "rtl" / "lib" / "ot_reset_sync.sv"
    kits = []
    import contextlib as _ctxl
    _bound_cap_scope = _ctxl.ExitStack()           # FLOW-NOADV-R2 11-20: one type's bound reset cap is in force for that type only
    for tn, t in sorted(P.types.items()):
        _bound_cap_scope.close()
        if (t.get("hard") and tn not in wrappers) or (types and tn not in types):
            continue
        if kit_rtl and tn in kit_rtl:
            fl = [Path(x) for x in Path(kit_rtl[tn]).read_text().split() if x and not x.startswith(("+", "-"))]
            miss = [str(x) for x in fl if not x.is_file()]
            if miss:
                raise gen_rtl.GenError(f"type {tn}: kit-rtl filelist {kit_rtl[tn]} names missing files {miss[:5]}")
            if fl[0].name != f"{t['module']}.sv":
                raise gen_rtl.GenError(f"type {tn}: kit-rtl filelist must start with the wrapper {t['module']}.sv")
            names = [x.name for x in fl]
            dup = sorted({n for n in names if names.count(n) > 1})
            if dup:
                raise gen_rtl.GenError(f"type {tn}: kit-rtl files share a basename {dup[:5]} (the kit flattens rtl/)")
            mine = fl
        else:
            mine = [cells, rs, rtl_dir / f"{t['module']}.sv"] + [root / s for s in t.get("sources", [])]
            if landing is not None:
                have = {Path(x).resolve() for x in mine}
                mine += [f for f in landing_rtl(root, (rtl_dir / f"{t['module']}.sv").read_text())
                         if Path(f).resolve() not in have]
        import bound_reset_contract as BRC
        captured_reset = BRC.kit(mine, tn)
        import cbc_rules as _CBC_scope
        _bound_cap_scope.enter_context(_CBC_scope.bound_reset_hop_cap(BRC.reach_cap_um(captured_reset)))
        # DIE-S81-85: the plan collector_tree the bind walked, kept before a native reset install replaces it
        plan_ctree = json.loads(json.dumps(t.get("clock", {}).get("landing_contract", {}).get("collector_tree")))
        if tn in native_reset_types or captured_reset:
            install_bound_native_reset(P, tn, mine, source_contract=captured_reset, cap_scope=_bound_cap_scope)
        if land_decl_only:
            install_collector_event(P, tn, lands, mine, plan_tree=plan_ctree)
        bumps = kit_bump_ports(P, tn, kit_rtl[tn], root) if kit_rtl and tn in kit_rtl else None
        kits.append(write_type_kit(P, tn, out, [str(f) for f in mine], util, proof, root, hold_ff_margin, margins,
                                   skip_ir, max_wire_um, rc_cal, master_slice, trial, bump_ports=bumps,
                                   gpl_plain=tn in (gpl_plain or ()),
                                   dpl_diamond=tn in (dpl_diamond or ()),
                                   native_cell_cap=native_cell_cap,
                                   land_slots=(None if lands is None else
                                               kit_rtl_land_slots(lands, tn, mine) if land_decl_only else
                                               lands.land_slots(tn)),
                                   plain_rings=bool(kit_rtl and tn in kit_rtl),
                                   kit_defines=kit_rtl_defines(kit_rtl[tn], mine) if kit_rtl and tn in kit_rtl else None,
                                   kit_rtl_filelist=kit_rtl[tn] if kit_rtl and tn in kit_rtl else None,
                                   cland_pinslot=tuple(cland_pinslot or ()),
                                   region_guide=(region_guide or {}).get(tn),
                                   spare_out=kit_spare_out_bits(kit_rtl[tn]) if kit_rtl and tn in kit_rtl else (),
                                   dead_inputs=kit_dead_inputs(kit_rtl[tn]) if kit_rtl and tn in kit_rtl else None,
                                   private_clock_mesh=(private_clock_mesh or {}).get(tn)))
        if kit_rtl and tn in kit_rtl:
            import count_strap_evidence
            count_strap_evidence.write_for_kit(
                kits[-1], P.types[tn], Path(kit_rtl[tn]).with_name("kit_rtl.json"),
                parts=[(n, p) for n, p in P.parts.items() if p["type"] == tn], plan_path=plan_path)
            # GENBUG (COORD r107): the kit records the source tree it was generated from and the kit-rtl filelist, so
            # kit_gen_lint can reject a source path outside that tree (a stale B6gsl/src beside the kit's own src_rel2 copy)
            Path(kits[-1]).mkdir(parents=True, exist_ok=True)       # trial mode has not created the kit dir yet
            closure_meta = Path(kit_rtl[tn]).with_name("kit_rtl.json")
            closure = json.loads(closure_meta.read_text()).get("input_closure") if closure_meta.is_file() else None
            (Path(kits[-1]) / "kit_rtl_paths.json").write_text(json.dumps(dict(
                schema="opentallas.kit_rtl_paths.v1", src_tree=str(Path(root).resolve()), filelist=str(Path(kit_rtl[tn]).absolute()),
                files=[str(x) for x in mine],
                input_closure=closure), indent=1) + "\n")
        if kit_rtl and tn in kit_rtl and (Path(kit_rtl[tn]).parent/'kit_topology.json').is_file():
            import kit_topology
            kit_topology.stage_inventory(Path(kit_rtl[tn]).parent,kits[-1],top=t['module'])
        if kit_rtl and tn in kit_rtl:           # BIND-RELEASE 12-25: the bind's record of the released files goes with the kit
            import bind_release
            bind_release.to_kit(Path(kit_rtl[tn]).with_name("kit_rtl.json"), kits[-1])
        if foreign_errs:
            S.write_foreign_receipt(kits[-1], _plan_sha(raw, plan_path), foreign_errs)
        if kit_rtl and tn in kit_rtl:           # TORN-WORD-SCOPED 12-25: the kit of a trial bind with torn svc words is never counted
            _kj = Path(kit_rtl[tn]).with_name("kit_rtl.json")
            _dnc = json.loads(_kj.read_text()).get("do_not_count") if _kj.is_file() else None
            if _dnc:
                S.mark_do_not_count(kits[-1], f"the bind is marked DO_NOT_COUNT ({_dnc.get('flag')})", _dnc.get("findings") or [])
            _ppm = json.loads(_kj.read_text()).get("pair_programme") if _kj.is_file() else None
            _ppf = Path(kits[-1]) / "PAIR_PROGRAMME_OPEN.json"      # PAIR-IMAGE 12-26 (COORD): the open link image goes with the kit; signoff.pair_image_guard reads it
            _ppf.unlink(missing_ok=True)
            (Path(kits[-1]) / "PAIR_PROGRAMME_CLOSED.json").unlink(missing_ok=True)      # a receipt of an earlier kit in this folder
            if _ppm:
                _ppf.write_text(json.dumps(dict(schema="opentallas.pair_programme_open.v1", pair_programme=_ppm), indent=1) + "\n")
            import bind_gate_scope as GSC            # GATE-SCOPE 12-25: findings the plan gate of a bind of some types did not judge go with the kit
            if GSC.kit_rtl_to_kit(_kj, kits[-1]):
                print(f"GATE-SCOPE {tn}: the bind's plan gate left findings on other types unjudged ({GSC.NOTE} in the kit); sign-off needs a later full gate")
        if os.environ.get("OT_PLAN_GATE_PRE") == "warn":        # GATE-WARN 12-25 (COORD): also without a bind record that says so
            import svc_arrival_check as SAC
            S.mark_do_not_count(kits[-1], "this kit was generated with OT_PLAN_GATE_PRE=warn", [SAC.gate_warn_line(_plan_sha(raw, plan_path))])
        if overlay_receipt:
            (Path(kits[-1]) / "type_overlay.json").write_text(json.dumps(overlay_receipt, indent=1, sort_keys=True) + "\n")
        if tn in macro_paths:
            (Path(kits[-1]) / BMP.RECEIPT).write_text(json.dumps(macro_paths[tn], indent=1) + "\n")
    write_kit_runner(out, kits)
    ft = os.environ.get("OT_FLOW_TAG", "")      # KW-FIX-30: the wave's die flow tag -> K/flow_tag (run_kit.sh passes it)
    if ft:
        if not re.fullmatch(r"[A-Za-z0-9_.+-]+", ft):
            raise ValueError(f"OT_FLOW_TAG {ft!r}: not a tag name")
        (out / "flow_tag").write_text(ft + "\n")
    write_grt_transition_mode(out)
    write_orfs_image(out)
    # VISLAYOUT2-QC 11-11: run_kit.sh reads K/flow_tag and K/grt_transition_mode with K = the KIT dir (out/<type>), not
    # out/, so both were silently dropped (docker env OT_FLOW_TAG= empty; stock router image on edge_outline / off arms).
    # Copy them into every kit dir as well.
    for k in kits:
        if not Path(k).is_dir():                # ROUTER-DEFAULT-1206: orfs_image is now always written; a bound-only type has no kit dir
            continue
        for f in ("flow_tag", "grt_transition_mode", "orfs_image"):
            if (out / f).is_file():
                (Path(k) / f).write_text((out / f).read_text())
    (out / "run_kit.sh").chmod(0o755)
    try:                                      # SIGNOFF-INTEG A: any post-route hook runs behind the router-database save
        import route_prehook
        for k in kits:
            route_prehook.wrap_new_kit(k)
    except Exception as e:  # noqa: BLE001 - protective only: never a generation failure
        print(f"OT_PREHOOK not applied: {type(e).__name__}: {e}", flush=True)
    _np_die = P.die.get("name") if isinstance(getattr(P, "die", None), dict) else None
    if os.environ.get("OT_NETPIPE", "").strip() not in ("", "0") or os.environ.get("OT_NETPIPE_AUTO_QC", "").strip() not in ("", "0") \
            or _np_die in ("QC", "qwen_compute"):                   # NETPIPE opt-in / QC auto switch; both off = kit and runner byte-identical
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "netpipe"))
        import netpipe_kit
        netpipe_kit.install_generated(out, kits, env=netpipe_kit.auto_env(os.environ, _np_die))
    _bound_cap_scope.close()
    return kits


GRT_TRANSITION_MODES = ("off", "edge", "edge_outline")


def write_grt_transition_mode(out, env=None):
    """GRT-PATCH-1 11-11: gen env OT_GRT_TRANSITION_MODE (kit_wave item_env) -> K/grt_transition_mode, read by run_kit.sh
    (patched router image for the ORFS main run).  Unset/empty = no file (stock run).  Bad value raises."""
    m = (os.environ if env is None else env).get("OT_GRT_TRANSITION_MODE", "")
    if not m:
        return None
    if m not in GRT_TRANSITION_MODES:
        raise ValueError(f"OT_GRT_TRANSITION_MODE {m!r}: one of {GRT_TRANSITION_MODES}")
    (Path(out) / "grt_transition_mode").write_text(m + "\n")
    return m


_DEFINE_USE = re.compile(r"`(?:ifdef|ifndef|elsif|undef)\s+(\w+)|`(\w+)")


def kit_rtl_defines(kit_rtl_filelist, files):
    """FLOW-KITFAIL-2 10-29 (S81-KITS-A LP lint: `nxt_rw2' implicitly declared, it exists only under
    OT_COLL_NATIVE32): bind.py kit-rtl elaborates the bound partition with the as-built defines (kit_rtl.json
    "defines") but the kit synth / RTL lint / LEC gold read only the plan type's verilog_defines, so a kit whose
    sources test those macros was a different design than the bind.  Returns the kit_rtl.json defines that the kit
    sources actually reference (`ifdef/`ifndef/`elsif/`undef NAME or `NAME), in kit_rtl.json order; [] without
    kit_rtl.json or when no source uses one (such kits keep byte-identical VERILOG_DEFINES)."""
    kj = Path(kit_rtl_filelist).with_name("kit_rtl.json")
    if not kj.is_file():
        return []
    defs = [d for d in json.loads(kj.read_text()).get("defines", []) if isinstance(d, str)]
    if not defs:
        return []
    used = set()
    for f in files:
        if Path(f).suffix in (".sv", ".v", ".svh", ".vh") and Path(f).is_file():
            for a, b in _DEFINE_USE.findall(Path(f).read_text(errors="ignore")):
                used.add(a or b)
    return [d for d in dict.fromkeys(defs) if d.split("=", 1)[0] in used]   # NAME=VALUE matches on NAME (S81-OWN-SLICE 11-24)


def bb_header_defines(kit_defines, kit_rtl_filelist, bb_files):
    """S81-CRS4 12-01: a generated hard-macro header may select its signed parameter default by an as-built define
    (dsfd_cfifo_crs4: `ifdef DSFD_CRS4_LGATE LGATE = 1).  The header is written after kit_rtl_defines ran, so the define
    was dropped, the header default read 0 and OT_SIGNED_PARAM_SERIALIZE refused the bound .LGATE(1) at synth.  Add the
    kit_rtl.json defines those headers test; kits whose headers test none keep byte-identical VERILOG_DEFINES."""
    if not kit_rtl_filelist or not bb_files:
        return kit_defines
    more = kit_rtl_defines(kit_rtl_filelist, bb_files)
    return list(dict.fromkeys(list(kit_defines or []) + more)) if more else kit_defines


LANDING_RTL = ("rtl/common/ot_dp_clk_landing.sv", "rtl/common/ot_dp_clk_landing_ca.sv")
# DIE-HEAD-7 10-28: library RTL the landing rings instantiate (ot_meso_ring / _dsel / _ohor / _sel / _wch live in
# ot_meso_fifo.sv); taken only when the closure reaches it (the HEAD r2 kit dropped it -> RTL_LINT u_ring missing).
LANDING_LIB = ("rtl/common/ot_meso_fifo.sv",)
_LAND_INST = r"^\s*(\w+)\s+(?:#\s*\(|\w+\s*\()"


def landing_rtl(root, wrapper_text):
    """the landing ring RTL files (LANDING_RTL, under root) defining a module the landed wrapper instantiates, plus
    (transitively) the LANDING_LIB files defining what those files instantiate."""
    import re
    def strip(t):
        return re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", " ", t, flags=re.S))
    need = set(re.findall(_LAND_INST, strip(wrapper_text), re.M))
    pool = []
    for rel in LANDING_RTL + LANDING_LIB:
        f = Path(root) / rel
        if f.is_file():
            t = strip(f.read_text())
            pool.append((f, set(re.findall(r"^\s*module\s+(\w+)", t, re.M)), set(re.findall(_LAND_INST, t, re.M))))
    taken, grew = set(), True
    while grew:
        grew = False
        for f, defs, uses in pool:
            if f not in taken and need & defs:
                taken.add(f)
                need |= uses
                grew = True
    return [f for f, _, _ in pool if f in taken]


# ------------------------------------------------------------------------------------------------- assembly (3d)
def macro_place_tcl(P):
    lines = ["# GENERATED by tools/die_plan/gen.py assembly: partitions at their exact plan origin / orient (abutted)."]
    for n, p in sorted(P.parts.items()):
        x, y = p["origin_um"]
        lines.append(_place_exact(n, x, y, p.get('orient', 'R0')))
    return "\n".join(lines) + "\n"


def die_pdn_tcl(P, domain_loads=None):
    if domain_loads is not None:
        import pg_regions
        return pg_regions.pdn_tcl(P.die, domain_loads)
    import pg_regions
    if pg_regions.domain_gaps(P.die):       # the legacy form below ignores die.pg.domains: its gaps_um would be silently dropped
        raise ValueError("die.pg.domains[].gaps_um needs the regional PDN (a pg map): die_pdn_tcl without domain_loads builds no domains")
    g = P.die.get("pg", {}).get("grid") or [dict(layer="M8", width_um=0.48, pitch_um=8.64, offset_um=4.32),
                                             dict(layer="M9", width_um=0.48, pitch_um=8.64, offset_um=4.32)]
    lines = ["# GENERATED by tools/die_plan/gen.py assembly: die PG on the die layers, strapping partition M7 pins.",
             "add_global_connection -net {VDD} -inst_pattern {.*} -pin_pattern {^VDD$} -power",
             "add_global_connection -net {VSS} -inst_pattern {.*} -pin_pattern {^VSS$} -ground",
             "global_connect",
             "set_voltage_domain -name {CORE} -power {VDD} -ground {VSS}",
             "define_pdn_grid -name {top} -voltage_domains {CORE}"]
    import pg_regions          # ONE PDN RULE (COORD 10-26 13:13): explicit die-lattice offset, spacing and parity
    lines += pg_regions.core_stripes_tcl(dict(P.die, outline_um=[P.W, P.H]), "{top}", g)
    ls = [s["layer"] for s in g]
    for a, b in zip(ls, ls[1:]):
        lines.append(f"add_pdn_connect -grid {{top}} -layers {{{a} {b}}}")
    lines += ["define_pdn_grid -name {parts} -voltage_domains {CORE} -macro -orient {R0 R180 MX MY} "
              "-halo {0 0 0 0} -default",
              f"add_pdn_connect -grid {{parts}} -layers {{M7 {ls[0]}}}"]
    return "\n".join(lines) + "\n"


def dropped_taps(P, views):
    """{type: {tap port}} of taps a kit's clock_taps.tcl found without sinks (views/<type>/ot_clock_taps.json, from
    the kit's RESULTS_DIR); a type keeps at least one connected tap."""
    out = {}
    for tn in P.types:
        f = Path(views) / tn / "ot_clock_taps.json"
        if f.is_file():
            d = json.loads(f.read_text())
            names = {n for n, _, _ in S.tap_grid(P, tn)}
            dr = set(d.get("dropped", [])) & names
            if dr and len(dr) < len(names):          # a type keeps at least one connected tap
                out[tn] = dr
    return out


def write_assembly(raw, out, views, rtl_root=None, plan_path=None, pg_map=None):
    """die assembly kit: ORFS config for the die top with every partition as a macro (views/<type>/<module>.lef/.lib
    from each kit's generate_abstract), exact placement, die PG, die IO pins, routing on M2..M9 (abutment nets are
    zero-length; the clock / reset spine drops from M8/M9 onto the interior M7 taps)."""
    import gen_rtl
    P = S.Plan(raw, plan_path)
    domain_loads = None
    if pg_map is not None:
        import pg_regions
        try:
            domain_loads = pg_regions.resolve_loads(P, views, pg_map)
        except ValueError as e:
            raise gen_rtl.GenError(str(e)) from e
    kd = Path(out) / "die"
    (kd / "rtl").mkdir(parents=True, exist_ok=True)
    ep = gen_rtl.bus_epochs(P)
    dropped = dropped_taps(P, views)
    (kd / "rtl" / f"{gen_rtl.sv_id(P.name)}_top.sv").write_text(gen_rtl.die_top(P, ep, dropped))
    (kd / "clock_taps.json").write_text(json.dumps(dict(dropped={k: sorted(v) for k, v in dropped.items()}),
                                                   indent=1) + "\n")
    (kd / "macro_place.tcl").write_text(macro_place_tcl(P))
    (kd / "pdn.tcl").write_text(die_pdn_tcl(P, domain_loads))
    if domain_loads is not None:
        (kd / "pg_bindings.json").write_text(json.dumps(domain_loads, indent=1) + "\n")
    (kd / "make_tracks.tcl").write_text(make_tracks_tcl(P))
    io = ["# GENERATED by tools/die_plan/gen.py assembly: die IO pins at the partition faces on the die edge."]
    for pid, pr in P.ports.items():
        if DIE_PART not in (pr["src"]["part"], pr["dst"]["part"]):
            continue
        bus = pr["src"]["bus"] if pr["src"]["part"] == DIE_PART else pr["dst"]["bus"]
        f = pr["face"]
        for bit, ln, c in P.port_pins(pid):
            lw = LAYER_W.get(ln, 0.04)
            if f in "EW":
                x = P.W - PIN_LEN_UM / 2 if f == "E" else PIN_LEN_UM / 2
                io.append(f"place_pin -pin_name {{{bus}[{bit}]}} -layer {ln} -location {{{x:.4f} {c:.4f}}} "
                          f"-pin_size {{{PIN_LEN_UM:.4f} {lw:.4f}}}")
            else:
                y = P.H - PIN_LEN_UM / 2 if f == "N" else PIN_LEN_UM / 2
                io.append(f"place_pin -pin_name {{{bus}[{bit}]}} -layer {ln} -location {{{c:.4f} {y:.4f}}} "
                          f"-pin_size {{{lw:.4f} {PIN_LEN_UM:.4f}}}")
    (kd / "io.tcl").write_text("\n".join(io) + "\n")
    lefs, libs = [], []
    for tn, t in sorted(P.types.items()):
        v = Path(views) / tn
        for ext, lst in ((".lef", lefs), (".lib", libs)):
            f = v / f"{t['module']}{ext}"
            if f.is_file():
                shutil.copyfile(f, kd / f.name)
            lst.append(f"/work/{t['module']}{ext}")
    per = t_lib(P.die["period_ps"])
    (kd / "constraint.sdc").write_text(f"create_clock -name clk -period {per:.4f} [get_ports clk]\n"
                                       f"set_clock_uncertainty {t_lib(unc_setup_ps()):.4f} -setup [all_clocks]\n"
                                       f"set_clock_uncertainty {t_lib(unc_hold_ps()):.4f} -hold [all_clocks]\n")
    cfg = [f"# GENERATED by tools/die_plan/gen.py assembly: die {P.name}. Do not edit.",
           f"export DESIGN_NICKNAME = dp_{P.name}_die",
           f"export DESIGN_NAME = {gen_rtl.sv_id(P.name)}_top",
           "export PLATFORM = asap7",
           f"export VERILOG_FILES = /work/rtl/{gen_rtl.sv_id(P.name)}_top.sv",
           "export SDC_FILE = /work/constraint.sdc",
           f"export DIE_AREA = 0 0 {_um(P.W)} {_um(P.H)}",
           f"export CORE_AREA = 0 0 {_um(P.W)} {_um(P.H)}",
           "export ADDITIONAL_LEFS = " + " ".join(lefs),
           "export ADDITIONAL_LIBS = " + " ".join(libs),
           "export MACRO_PLACEMENT_TCL = /work/macro_place.tcl",
           "export MACRO_PLACE_HALO = 0 0",
           "export CORNER = TC",
           *_nomcap_cfg(kd),                      # NOMCAP-1118 r708: nominal clock-pin load at die level too
           "export IO_CONSTRAINTS = /work/io.tcl",
           "export PDN_TCL = /work/pdn.tcl",
           # override: platforms/asap7/config.mk (read AFTER the design config) sets MAKE_TRACKS with a plain
           # export, which silently replaced the plan tracks (M7 offset 0.016, not 0.032) -> every plan pin off-track
           "override export MAKE_TRACKS = /work/make_tracks.tcl",
           "export MIN_ROUTING_LAYER = M2",
           "export MAX_ROUTING_LAYER = M9",
           "export SYNTH_HIERARCHICAL = 0",
           "export LEC_CHECK = 0",
           "export SKIP_LAST_GASP = 1"]
    (kd / "config.mk").write_text("\n".join(cfg) + "\n")
    import spine
    br = spine.branch_table(P, dropped)
    (kd / "spine_branch.json").write_text(json.dumps(br, indent=1) + "\n")
    (kd / "sta_die.tcl").write_text(sta_die_tcl(P, br))
    seams = []
    for pid, pr in sorted(P.ports.items()):
        if DIE_PART in (pr["src"]["part"], pr["dst"]["part"]):
            continue
        kind = "channel" if P.channel_of(pid) else "abutted"
        for bit in range(S.port_pins_count(pr)):
            seams.append(dict(net=f"w_{gen_rtl.sv_id(pid)}[{bit}]", port=pid, kind=kind,
                              src=gen_rtl.sv_id(pr["src"]["part"]), dst=gen_rtl.sv_id(pr["dst"]["part"])))
    (kd / "seams.json").write_text(json.dumps(dict(die=P.name, seams=seams), indent=0) + "\n")
    top_v = gen_rtl.die_top(P, ep, dropped)
    plain = "\n".join(re.sub(r"^endmodule\s*:.*$", "endmodule", l) for l in top_v.splitlines()
                      if not l.startswith("`"))
    (kd / "die_top_struct.v").write_text(plain + "\n")
    (kd / "die_flow.tcl").write_text(die_flow_tcl(P, [Path(x).name for x in lefs], [Path(x).name for x in libs]))
    shutil.copyfile(Path(__file__).with_name("abut_audit.py"), kd / "abut_audit.py")
    (kd / "run_die.sh").write_text(RUN_DIE)
    (kd / "run_die.sh").chmod(0o755)
    return kd


def sta_die_tcl(P, branch=None):
    """die STA over the REAL routed partitions: their final netlists + SPEF under the die top (+ the die SPEF), clocks
    propagated through each partition's own tree.  env: CORNER (TT|FF), PARTS (dir with <type>/6_final.v|.spef),
    DIE (dir with the die's 6_final.v|.spef, optional), OUT.
    CP2 spine branch model (branch = spine.branch_table, written to spine_branch.json): env SPINE=branch (the default
    for a pair plan, i.e. one with clock.spine.die_root_um) puts a generated clock on every connected partition tap
    pin with source latency = its offset_ps (the die H-tree branch mismatch, minus the early shift of a core tap); this
    REPLACES the pair die's own short spine RC up to that pin.  SPINE=routed: one clock from the die clk port through
    the routed pair spine (CP1 behaviour; early core taps then see no early shift)."""
    import gen_rtl
    top = f"{gen_rtl.sv_id(P.name)}_top"
    per = t_lib(P.die["period_ps"])
    lines = ["# GENERATED by tools/die_plan/gen.py assembly: die STA on the routed partitions (abutment proof).",
             "# MODE flat: partition 6_final.v + read_spef -path per instance (mock-array load_mock_array style, no -hier)",
             "# MODE etm : the partitions' generate_abstract timing models (.lib) under the die netlist + die SPEF",
             "set MODE [expr {[info exists ::env(MODE)] ? $::env(MODE) : \"flat\"}]",
             "set L /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM",
             # ETM runs in openroad, whose link_design needs the technology (ORD-2010): tech + std-cell LEF and the
             # partition abstracts as masters of the timing-model cells.  FLAT runs in standalone OpenSTA ('sta'):
             # openroad's link_design flattens the hierarchy, so read_spef -path <instance> finds no instance (STA-0276)
             "set PL /OpenROAD-flow-scripts/flow/platforms/asap7",
             "if {$MODE == \"etm\"} {",
             "  read_lef $PL/lef/asap7_tech_1x_201209.lef",
             "  read_lef $PL/lef/asap7sc7p5t_28_R_1x_220121a.lef",
             "}",
             "foreach f [glob $L/*RVT_$::env(CORNER)_nldm*.lib*] { read_liberty $f }",
             "if {$MODE == \"etm\"} {"]
    for tn, t in sorted(P.types.items()):
        lines.append(f"  read_lef $::env(DIE)/{t['module']}.lef")
        lines.append(f"  read_liberty $::env(DIE)/{t['module']}.lib")
    lines.append("} else {")
    for tn, t in sorted(P.types.items()):
        lines.append(f"  read_verilog $::env(PARTS)/{tn}/6_final.v")
    lines += ["}",
              f"if {{[info exists ::env(DIE)] && [file exists $::env(DIE)/6_final.v]}} {{",
              f"  read_verilog $::env(DIE)/6_final.v",
              "} else {",
              f"  read_verilog $::env(PARTS)/die_top.v",
              "}",
              f"link_design {top}",
              "if {$MODE == \"flat\"} {"]
    for n, p in sorted(P.parts.items()):
        lines.append(f"  read_spef -path {gen_rtl.sv_id(n)} $::env(PARTS)/{p['type']}/6_final.spef")
    lines.append("}")
    lines += ["if {[info exists ::env(DIE)] && [file exists $::env(DIE)/6_final.spef]} { read_spef $::env(DIE)/6_final.spef }",
              f"create_clock -name clk -period {per:.4f} [get_ports clk]"]
    pair = bool((P.clock.get("spine", {}) or {}).get("die_root_um"))
    lines.append(f"set SPINE [expr {{[info exists ::env(SPINE)] ? $::env(SPINE) : \"{'branch' if pair else 'routed'}\"}}]")
    if branch:
        lines.append(f"# spine branch model: die root {branch['die_root_um']}, {branch['branch_ps_per_mm']:g} ps/mm, "
                     f"leaf {branch['branch_leaf_um']:g} um, ref {branch['ref_branch_ps']:g} ps (spine_branch.json)")
        lines.append("if {$SPINE == \"branch\"} {")
        for n, r in sorted(branch["parts"].items()):
            for port, v in sorted(r["taps"].items()):
                ck = f"ck_{gen_rtl.sv_id(n)}_{port}"
                lines.append(f"  create_generated_clock -name {ck} -source [get_ports clk] -divide_by 1 "
                             f"[get_pins {gen_rtl.sv_id(n)}/{port}]")
                lines.append(f"  set_clock_latency -source {t_lib(v['offset_ps']):.4f} [get_clocks {ck}]   "
                             f";# branch {v['branch_ps']:g} ps ({v['length_um']:g} um), early {v['early_ps']:g}")
        lines.append("}")
    lines += ["puts \"OT_SPINE $SPINE\"",
              "set_propagated_clock [all_clocks]",
              f"set_clock_uncertainty {t_lib(unc_setup_ps()):.4f} -setup [all_clocks]",
              f"set_clock_uncertainty {t_lib(unc_hold_ps()):.4f} -hold [all_clocks]",
              "set_input_delay 0 -clock clk [lsearch -inline -all -not -exact [all_inputs] [get_ports clk]]",
              "set_output_delay 0 -clock clk [all_outputs]",
              "set fh [open $::env(OUT) w]",
              "puts $fh \"mode $MODE corner $::env(CORNER) spine $SPINE\"",
              # R4 revised: seam skew on RC = rise-edge clock arrival at the capture CK minus the launch CK (OpenSTA
              # arrival_max_rise of a CK pin can be the falling-edge arrival, + T/2)
              "proc ot_ck {pin} { if {[catch {set a [get_property $pin arrival_max_rise]}] || $a eq \"\"} { return \"\" }; "
              f"set h {per / 2.0:.4f}; if {{$a >= $h}} {{ set a [expr {{$a - $h}}] }}; return $a }}",
              # (endpoint_clock_pin segfaults OpenSTA here: go through the instances' CLK pins by name)
              "proc ot_ckpin {pin} { set i [file dirname $pin]; "
              "foreach c {CLK CK clk} { set q [get_pins -quiet $i/$c]; if {$q ne \"\"} { return $q } }; return \"\" }",
              # skew from NAMES: an arrival query re-runs the search and frees the PathEnd objects (segfault)
              "proc ot_skew {sp ep} { set s [ot_ckpin $sp]; set e [ot_ckpin $ep]; "
              "if {$s eq \"\" || $e eq \"\"} { return NA }; set a [ot_ck $s]; set b [ot_ck $e]; "
              "if {$a eq \"\" || $b eq \"\"} { return NA }; return [format %.1f [expr {$b - $a}]] }"]
    # every abutment port: the worst setup + hold path through its destination pins
    for pid, pr in sorted(P.ports.items()):
        if S.DIE_PART in (pr["src"]["part"], pr["dst"]["part"]):
            continue
        thr = f"{gen_rtl.sv_id(pr['dst']['part'])}/{gen_rtl.sv_id(pr['dst']['bus'])}[*]"
        for dly in ("max", "min"):
            lines.append(f"set ps [find_timing_paths -through [get_pins {thr}] -path_delay {dly} -group_path_count 1]")
            lines.append(f"set rows {{}}; foreach p $ps {{ lappend rows [list [get_property $p slack] "
                         f"[get_full_name [get_property $p startpoint]] [get_full_name [get_property $p endpoint]]] }}")
            lines.append(f"foreach r $rows {{ lassign $r sl sp ep; puts $fh \"PORT {pid} {dly} slack $sl "
                         f"skew [ot_skew $sp $ep] from $sp to $ep\" }}")
            lines.append(f"if {{[llength $ps] == 0}} {{ puts $fh \"PORT {pid} {dly} NO_PATH\" }}")
    # R4 face-flop spread (CP1-R10): rise-edge CK arrival over every pin register (u_bin_* / u_bout_* boundary flops)
    # per partition instance, and over the whole die: FFSPREAD <inst|ALL> n lo hi spread (ps, propagated, RC)
    lines += ["set ff_all {}",
              "foreach c [all_registers -cells] { set n [get_full_name $c]; "
              "if {![regexp {^([^/]+)/u_(bin|bout)_} $n -> pi]} { continue }; "
              "set q [ot_ckpin $n/D]; if {$q eq \"\"} { continue }; set a [ot_ck $q]; if {$a eq \"\"} { continue }; "
              "dict lappend ff_all $pi $a; dict lappend ff_all ALL $a }",
              "foreach k [dict keys $ff_all] { set v [lsort -real [dict get $ff_all $k]]; "
              "puts $fh [format \"FFSPREAD %s n %d lo %.1f hi %.1f spread %.1f\" $k [llength $v] [lindex $v 0] "
              "[lindex $v end] [expr {[lindex $v end] - [lindex $v 0]}]] }"]
    lines += ["puts $fh \"WNS [sta::worst_slack_cmd max] WHS [sta::worst_slack_cmd min]\"",
              "close $fh",
              "report_checks -path_delay max -through [get_pins -hierarchical */x_i*] -format full_clock_expanded "
              "-fields {cap slew fanout}",
              "report_checks -path_delay min -through [get_pins -hierarchical */x_i*] -format full_clock_expanded"]
    return "\n".join(lines) + "\n"


def die_flow_tcl(P, lefs, libs):
    """OpenROAD script for the die (CP1 recipe, COORD 10-23): partitions as macros at their exact plan origin / orient
    (place_macro -exact, halo 0), die PG macro grid over every instance + check_power_grid / analyze_power_grid, die IO
    + clock / reset roots, GRT + DRT of the die nets (clock / reset spine, die IO, planned-channel seams; abutted seams
    are pin-to-pin and skipped by GRT/DRT), routed ODB, die netlist and SPEF."""
    import gen_rtl
    top = f"{gen_rtl.sv_id(P.name)}_top"
    root = P.clock.get("spine", {}).get("root_um") or [P.W / 2, P.H / 2]
    L9, L8 = P.layer_budget["die_layers"][-1], P.layer_budget["die_layers"][0]
    t = [f"# GENERATED by tools/die_plan/gen.py assembly: die {P.name}.",
         "set PL /OpenROAD-flow-scripts/flow/platforms/asap7",
         "read_lef $PL/lef/asap7_tech_1x_201209.lef",
         "read_lef $PL/lef/asap7sc7p5t_28_R_1x_220121a.lef"]
    t += [f"read_lef /work/{x}" for x in lefs]
    t += ["foreach f [glob $PL/lib/NLDM/*RVT_TT_nldm*.lib*] { read_liberty $f }"]
    t += [f"if {{[file exists /work/{x}]}} {{ read_liberty /work/{x} }}" for x in libs]
    t += ["read_verilog /work/die_top_struct.v", f"link_design {top}",
          f"initialize_floorplan -die_area {{0 0 {_um(P.W)} {_um(P.H)}}} -core_area {{0 0 {_um(P.W)} {_um(P.H)}}} "
          "-site asap7sc7p5t",
          "source /work/make_tracks.tcl",
          "source /work/io.tcl"]
    for name, L, x, y in die_root_pins(P):
        sz = "{0.04 0.32}" if P.layers[L]["dir"] == "V" else "{0.32 0.04}"
        t.append(f"place_pin -pin_name {name} -layer {L} -location {{{x:.4f} {y:.4f}}} -pin_size {sz}")
    for n, p in sorted(P.parts.items()):
        x, y = p["origin_um"]
        t.append(_place_exact(gen_rtl.sv_id(n), x, y, p.get('orient', 'R0')))
    t += ["set t0 [clock seconds]",
          "source /work/pdn.tcl", "pdngen", "if {[llength [info procs ot_pg_connect_pins]]} { ot_pg_connect_pins }",
          "set ot_pg_nets {VDD VSS}; if {[info exists ot_pg_pin_rects]} { foreach q $ot_pg_pin_rects { lappend ot_pg_nets [lindex $q 0] } }; set ot_pg_nets [lsort -unique $ot_pg_nets]",
          "foreach n $ot_pg_nets { if {[catch {check_power_grid -net $n -error_file /work/pg_$n.rpt} e]} "
          "{ puts \"OT_PG_CHECK_FAIL $n $e\"; if {[info exists ot_pg_pin_rects]} {error $e} } else { puts \"OT_PG_CHECK_OK $n\" } }",
          f"set_routing_layers -signal M2-{L9} -clock M2-{L9}",
          "global_route -allow_congestion -verbose -congestion_report_file /work/die_grt_congestion.rpt",
          "puts \"OT_T_GRT [expr {[clock seconds]-$t0}]\"",
          "detailed_route -output_drc /work/die_drc.rpt -verbose 1",
          "puts \"OT_T_DRT [expr {[clock seconds]-$t0}]\"",
          "write_db /work/die_routed.odb",
          "write_verilog /work/6_final.v",
          "if {[catch {define_process_corner -ext_model_index 0 X; "
          "extract_parasitics -ext_model_file $PL/rcx_patterns.rules; write_spef /work/6_final.spef} e]} "
          "{ puts \"OT_RCX_FAIL $e\" }",
          "source $PL/setRC.tcl",
          "if {[catch {analyze_power_grid -net VDD -source_type STRAPS -error_file /work/psm_VDD.rpt} e]} "
          "{ puts \"OT_PSM_FAIL $e\" } else { puts OT_PSM_OK }",
          "puts OT_DONE"]
    return "\n".join(t) + "\n"


RUN_DIE = r"""#!/bin/bash
# GENERATED by tools/die_plan/gen.py assembly: route the die, audit the seams, die STA two ways (flat stitched: the
# routed partition netlists + per-instance SPEF; ETM: the partitions' abstract .lib + die SPEF) at SS / TT / FF
# (sign-off per AGENTS.md as restated 2026-10-24: setup at TT, hold at FF; SS is reported for information only and
# never gates -- CP1-R10 added the SS run as information).
#   run_die.sh DIEDIR PARTS_DIR [MEM_GB=32] [CPUS=8]   (heavy: through ot-run)   env OT_ORFS_IMAGE picks the image
#   PARTS_DIR/<type>/6_final.v|.spef = each partition kit's routed netlist + SPEF
set -uo pipefail
K=$(cd "$1" && pwd); PARTS=$(cd "$2" && pwd); MEM=${3:-32}; CPUS=${4:-8}
IMAGE=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}
echo "image $IMAGE $(docker image inspect --format '{{.Id}}' $IMAGE)" > "$K/image.txt"
docker run --rm --name dpdie-$$ --cpus="$CPUS" --memory="${MEM}g" --memory-swap="${MEM}g" -v "$K":/work -v "$PARTS":/parts \
  -e HUID=$(id -u) -e HGID=$(id -g) -w /work "$IMAGE" bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; \
  /usr/bin/time -v openroad -threads $CPUS -exit /work/die_flow.tcl > /work/die_flow.log 2>&1; echo FLOW_EXIT \$? >> /work/die_flow.log; \
  ODB=/work/die_routed.odb SEAMS=/work/seams.json OUT=/work/abut_audit.json openroad -python -exit /work/abut_audit.py > /work/abut_audit.log 2>&1; \
  for m in flat etm; do T=openroad; [ \$m = flat ] && T='sta -no_splash'; for c in SS TT FF; do MODE=\$m CORNER=\$c PARTS=/parts DIE=/work OUT=/work/sta_\${m}_\$c.txt \$T -exit /work/sta_die.tcl > /work/sta_\${m}_\$c.log 2>&1; done; done; \
  chown -R \$HUID:\$HGID /work"
tail -3 "$K/die_flow.log"; tail -2 "$K/abut_audit.log"; tail -n 3 "$K"/sta_*.txt 2>/dev/null
"""


def mock_lef(P, tn):
    """mock abstract of a partition type (bazel-orfs 'mock abstract'): exact plan pins (same rectangles as io.tcl),
    interior clk / arst_n tap pins, VDD / VSS M7 stripes as the kit PDN writes them, full OBS on M1..M7.  Lets the die
    flow and the seam audit run before the partitions are hardened.  No timing view."""
    t = P.types[tn]
    w, h = t["outline_um"]
    top = P.layer_budget["partition_signal_max"]
    L = ["VERSION 5.8 ;", 'BUSBITCHARS "[]" ;', 'DIVIDERCHAR "/" ;', f"MACRO {t['module']}", "  CLASS BLOCK ;",
         "  ORIGIN 0 0 ;", f"  SIZE {w:.4f} BY {h:.4f} ;"]

    def pin(name, d, use, rects):
        out = [f"  PIN {name}", f"    DIRECTION {d} ;", f"    USE {use} ;", "    PORT"]
        for ln, x0, y0, x1, y1 in rects:
            out += [f"      LAYER {ln} ;", f"        RECT {x0:.4f} {y0:.4f} {x1:.4f} {y1:.4f} ;"]
        return out + ["    END", f"  END {name}"]
    dirs = {}
    for b in t.get("buses", []):
        dirs[b["name"]] = "INPUT" if b["dir"] == "in" else "OUTPUT"
    for sl in t.get("ft_slots", []):
        dirs[sl["name"] + "_i"], dirs[sl["name"] + "_o"] = "INPUT", "OUTPUT"
    for bus, bit, ln, x, y, f in sorted(type_pins(P, tn), key=lambda p: (p[0], p[1])):
        lw = LAYER_W.get(ln, 0.04) / 2
        r = {"E": (x - PIN_LEN_UM, y - lw, x, y + lw), "W": (x, y - lw, x + PIN_LEN_UM, y + lw),
             "N": (x - lw, y - PIN_LEN_UM, x + lw, y), "S": (x - lw, y, x + lw, y + PIN_LEN_UM)}[f]
        L += pin(f"{bus}[{bit}]", dirs.get(bus, "INPUT"), "SIGNAL", [(ln, *r)])
    tw = LAYER_W.get(top, 0.032) / 2
    feed = htree_feed_pin(P, tn)
    for name, x, y in die_tap_pins(P, tn):
        if feed and name == feed[0]:       # arm D: the one feed pin on the trunk layer (clock_htree.tcl box)
            L += pin(name, "INPUT", "CLOCK", [(feed[3], x - HTREE_FEED_HALF_UM, y - HTREE_FEED_HALF_UM,
                                               x + HTREE_FEED_HALF_UM, y + HTREE_FEED_HALF_UM)])
            continue
        half=tap_pin_height(P,tn,name)/2
        L += pin(name, "INPUT", "SIGNAL" if name in ("arst_n", "start_i") else "CLOCK",
                 [(top, x - tw, y - half, x + tw, y + half)])
    for name, x, y in reset_out_pins(P, tn):
        L += pin(name, "OUTPUT", "SIGNAL", [(top, x - tw, y - 2 * PIN_LEN_UM, x + tw, y + 2 * PIN_LEN_UM)])
    # PG: the kit's M5 / M6 / M7 stripes (gen_phys.PDN; pdngen starts with GROUND: VDD one width + spacing after VSS)
    for net, j in (("VDD", 1), ("VSS", 0)):
        rects = []
        for ln, dr, pitch, off, wid, sp in (("M5", "V", 4.32, 2.064, 0.12, 0.072), ("M6", "H", 4.32, 1.968, 0.288, 0.096),
                                            ("M7", "V", 8.64, 4.128, 0.288, 0.096)):
            c = off + j * (wid + sp)
            ext = w if dr == "V" else h
            while c + wid / 2 < ext:
                rects.append((ln, c - wid / 2, 0.0, c + wid / 2, h) if dr == "V" else (ln, 0.0, c - wid / 2, w, c + wid / 2))
                c += pitch
        L += pin(net, "INOUT", "POWER" if net == "VDD" else "GROUND", rects)
    L += ["  OBS"] + [f"    LAYER M{i} ;\n      RECT 0 0 {w:.4f} {h:.4f} ;" for i in range(1, int(top[1:]) + 1)]
    L += ["  END", f"END {t['module']}", "END LIBRARY", ""]
    return "\n".join(L)


def write_mock_views(raw, out, phy_io=None):
    P = S.Plan(raw)
    res = []
    for tn, t in P.types.items():
        d = Path(out) / tn
        d.mkdir(parents=True, exist_ok=True)
        lef = mock_lef(P, tn)
        if phy_io is not None:
            import pg_regions
            lef = pg_regions.prototype_lef(P, tn, lef, phy_io)
        (d / f"{t['module']}.lef").write_text(lef)
        res.append(d)
    return res


def pg_free(P, layer, c):
    """coordinate c (across a stripe of `layer`) moved off the die PG stripes of that layer: to the midpoint between
    the two neighbouring stripe centres (all nets), snapped to the layer's track grid."""
    L = P.layers[layer]
    for g in P.die.get("pg", {}).get("grid", []):
        if g["layer"] != layer:
            continue
        k = max(1, len(g.get("nets", ["VDD", "VSS"])))
        step = g["pitch_um"] / k
        j = math.floor((c - g["offset_um"]) / step)
        lo = g["offset_um"] + j * step
        if min(c - lo, lo + step - c) < g["width_um"] / 2 + 0.5:
            c = lo + step / 2
    return round(L["offset_um"] + round((c - L["offset_um"]) / L["pitch_um"]) * L["pitch_um"], 4)


def die_start_pin(P):
    """die START input pin (reset.start broadcast): the layer of rst_n, 8.64 um beside it at the spine root, off the die PG
    stripes: (x, y, layer).  Not in die_root_pins (that list feeds the reset tree and the die PG flow)."""
    root = P.clock.get("spine", {}).get("root_um") or [P.W / 2, P.H / 2]
    L8 = P.layer_budget["die_layers"][0]
    x, y = root[0] + 2 * 8.64, root[1]
    if P.layers[L8]["dir"] == "V":
        x = pg_free(P, L8, x)
    else:
        y = pg_free(P, L8, y)
    return x, y, L8


def die_root_pins(P):
    """die clk / rst_n entry pins at the spine root, off the die PG stripes: [(name, layer, x, y)]."""
    root = P.clock.get("spine", {}).get("root_um") or [P.W / 2, P.H / 2]
    L8, L9 = P.layer_budget["die_layers"][0], P.layer_budget["die_layers"][-1]
    out = []
    for name, L, dx in (("clk", L9, 0.0), ("rst_n", L8, 8.64)):
        x, y = root[0] + dx, root[1]
        if P.layers[L]["dir"] == "V":
            x = pg_free(P, L, x)
        else:
            y = pg_free(P, L, y)
        out.append((name, L, x, y))
    return out
