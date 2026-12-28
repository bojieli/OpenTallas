"""kit_flags.py -- the one registry of the opt-in kit flags the die_plan generators read (P-FLAG-SCHEMA-UNREGISTERED, STATION-BITORDER 11-27).

A flag is REGISTERED when it is listed here, with where it can be set and who consumes it.  test_kit_flag_registry.py scans gen_phys.py for
every `os.environ.get("OT_*")` and every `budgets.get("<key>")` and fails when one is neither registered here (or in LEGACY_GEN_ENV, the frozen
list of keys that predate the registry) nor, for a budgets key, declared in schema.py (PRE SCHEMA-UNKNOWN-KEY would refuse the plan).  So a new
flag cannot ship as a hand edit of a flow script: it needs a generator export, a schema key and a line here.

KIT_FLAGS[name] = {"set": where it is set, "budgets": plan keys (all must be in the schema), "config": the config.mk export the generator
writes (or the input key for a generation-only flag), "consumer": the flow script that reads it, "default": behaviour when unset}.  Settings are recorded per kit by env_provenance:
the gen env as "env", the exported value as "config_ot".
"""

KIT_FLAGS = {
    "OT_GEN_BRIDGE_CTS": {
        "set": "generation environment =1, only for the five phy_bridge types (bridge_cts.py); any other type or value stops the generation",
        "budgets": (), "config": "OT_GEN_BRIDGE_CTS",
        "consumer": "bridge_cts_post.tcl", "default": "off (kit byte-identical)"},
    "OT_GEN_PORT_DELAY_CELLS": {
        "set": "generation environment = folder with one <type>.tsv per street (port_delay_cells.py); any other type or a missing list stops the generation",
        "budgets": (), "config": "OT_GEN_PORT_DELAY_CELLS",
        "consumer": "port_delay_cells.tcl", "default": "off (kit byte-identical)"},
    "OT_DPL_DEFER_PERIOD_REPORTS": {
        "set": "generation environment =1 to omit only detailed-place period and Fmax reports",
        "budgets": (), "config": "OT_DPL_DEFER_PERIOD_REPORTS",
        "consumer": "../../physical/common_flow/grt183_make.sh", "default": "off"},
    "OT_FT_LANE_MONO": {
        "set": "DEFAULT ON for S81 kv_leaf ft_slots types (11-30); off: item_env OT_FT_LANE_MONO=0 or plan budgets.ft_lane_mono false; "
               "elsewhere opt-in: item_env =1 or plan budgets.ft_lane_mono / budgets.ft_lane_mono_types",
        "budgets": ("ft_lane_mono", "ft_lane_mono_types"), "config": "OT_FT_LANE_MONO",
        "consumer": "face_flops.tcl", "default": "on for s81 kv_leaf ft_slots types; off elsewhere (byte-identical placement)"},
    "OT_FT_LANE_MONO_SLOTS": {
        "set": "plan ft_slots[].lane_mono true (gen_phys.ft_lane_mono_exports); OT_FT_LANE_MONO=0 in the gen env suppresses it",
        "budgets": (), "config": "OT_FT_LANE_MONO_SLOTS", "consumer": "face_flops.tcl", "default": "unset (no slot listed)"},
    "OT_FT_LANE_MONO_RING_UM": {
        "set": "kit-wave item_env, only with OT_FT_LANE_MONO on", "budgets": (), "config": "OT_FT_LANE_MONO_RING_UM",
        "consumer": "face_flops.tcl", "default": "20 um"},
    "OT_FT_LANE_MONO_FILL": {
        "set": "kit-wave item_env, only with OT_FT_LANE_MONO on", "budgets": (), "config": "OT_FT_LANE_MONO_FILL",
        "consumer": "face_flops.tcl", "default": "0.5 (channel-capacity warning threshold)"},
    "OT_REGDUP": {
        "set": "OPT-IN (OWNER 11-29): plan partition_types.<t>.regdup true / {cap, radius_um, fanout, bbox_um, refuse_re} or kit-wave "
               "item_env OT_REGDUP=1; regdup false wins over the env (TOOL-REGDUP N3)",
        "budgets": (), "config": "OT_REGDUP", "consumer": "regdup.tcl",   # knobs RD_CAP / RD_RADIUS / RD_FANOUT / RD_BBOX_UM / RD_REFUSE_RE
        # sourced first in pre_cts.tcl: register duplication before clock taps / TritonCTS; merge record /work/regdup.merge.json
        "default": "off (kit byte-identical to pre-regdup); opted in: export OT_REGDUP = 1 + pre_cts.tcl hook"},
    "OT_GPL_SPARSE_UTIL": {
        "set": "DEFAULT 0 (rule off: routability-driven GPL on at any utilisation) for die s81 types ot_s81sl_leaf__* / ot_s81sl_kv_leaf__* "
               "(gen_phys.gpl_sparse_util_cfg, 12-02); gen env / item_env OT_GPL_SPARSE_UTIL=<n> with n > 0 restores the sparse rule at n; "
               "0.10 for die s81 svc_lo dsdv service types svc_lo_dsdv_svc_rs(_w)__t<n> (gen_phys.GPL_SVC_LO_RE) only when the kit opts in with "
               "OT_GPL_SVC_LO_RECIPE=1 (S81-SVC-HPWL-CLASS 12-16); other dies and types: not exported, face_flops.tcl default 0.05",
        "budgets": (), "config": "OT_GPL_SPARSE_UTIL", "consumer": "face_flops.tcl",
        "default": "0 on s81 leaf / kv_leaf types (routability-driven GPL on); 0.05 elsewhere (kit byte-identical); the svc_lo class 0.10 is opt-in"},
    "OT_FIRM_RESIZE_FREEZE": {
        "set": "DEFAULT ON for NEWLY generated kits (gen_phys.firm_resize_freeze_cfg, TOOLFIX 12-23): config.mk exports OT_FIRM_RESIZE_FREEZE = 1; "
               "gen env / item_env OT_FIRM_RESIZE_FREEZE=0 is the switch (no line). Existing kits keep their config.mk and are unchanged on re-run",
        "budgets": (), "config": "OT_FIRM_RESIZE_FREEZE", "consumer": "face_flops.tcl",
        "default": "1 in a new kit's config.mk; absent (= off) in kits generated before 12-23"},
    "OT_GPL_SVC_LO_RECIPE": {
        "set": "OPT-IN (AGENTS.md:57, off by default until the class gate passes): kit-wave item_env, a private-spec --ab or the gen env; "
               "=1 makes a die s81 GPL_SVC_LO_RE type take the class recipe (OT_GPL_SPARSE_UTIL 0.10 + OT_GPL_SPARSE_OVERFLOW 0.25, "
               "timing-driven GPL kept).  An explicit OT_GPL_SPARSE_UTIL / OT_GPL_SPARSE_OVERFLOW still wins over it",
        "budgets": (), "config": "OT_GPL_RECIPE", "consumer": "face_flops.tcl",
        "default": "off: no class recipe, kit byte-identical (gate = one matched unit on this recipe at routed export + DRC 0 + timing pass)"},
    "OT_GPL_PLAIN_OPTIN": {
        "set": "OPT-IN: gen env or a private-spec --ab; =1 puts any type (with or without ft_slots) on plain GPL as --gpl-plain does (gen_phys.gpl_plain_optin_on); "
               "the explicit --gpl-plain argument still refuses a type without ft_slots",
        "budgets": (), "config": "GPL_ROUTABILITY_DRIVEN", "consumer": "gen_phys.py",
        "default": "off: kit byte-identical (plain GPL drops timing-driven repair-buffer keeping)"},
    "OT_GPL_RECIPE": {
        "set": "gen_phys.gpl_sparse_util_cfg writes it (svc_lo_sparse_exit) for an opted-in s81 svc_lo dsdv service type, S81-SVC-HPWL-CLASS 12-16, "
               "only while the whole class recipe is in effect (gen_phys.gpl_svc_lo_recipe): not written without OT_GPL_SVC_LO_RECIPE=1, when the "
               "gen env sets OT_GPL_SPARSE_UTIL or OT_GPL_SPARSE_OVERFLOW, nor for a --gpl-plain kit",
        "budgets": (), "config": "OT_GPL_RECIPE", "consumer": "face_flops.tcl",
        "default": "unset (no OT_GPL_RECIPE line); face_flops.tcl only logs it, no behaviour"},
    "OT_GEN_SLEW_MARGIN": {
        "set": "opt-in: kit-wave item_env or a private-spec --ab (gen_phys.gen_slew_margin, S81-SVC-HPWL-CLASS 12-16); an explicit --slew-margin wins",
        "budgets": (), "config": "SLEW_MARGIN", "consumer": "gen_phys.py",
        "default": "unset: the R-FLOW default (50 on RFLOW_DIES, none elsewhere; kit byte-identical).  Gen-time only: gen_phys resolves it "
                   "into the ORFS key SLEW_MARGIN, which ORFS repair_design reads at place 3_4 and grt_maxwire.tcl re-reads post-GRT"},
    "OT_GPL_SPARSE_DENSITY": {
        "set": "opt-in: kit-wave item_env or a private-spec --ab (gen_phys.gpl_sparse_spread_cfg)",
        "budgets": (), "config": "OT_GPL_SPARSE_DENSITY", "consumer": "face_flops.tcl", "default": "unset (density unchanged)"},
    "OT_GPL_SPARSE_PAD": {
        "set": "opt-in: kit-wave item_env or a private-spec --ab (gen_phys.gpl_sparse_spread_cfg)",
        "budgets": (), "config": "OT_GPL_SPARSE_PAD", "consumer": "face_flops.tcl", "default": "unset (padding unchanged)"},
    "OT_RC_WIRE_CAL": {
        "set": "DEFAULT ON per die entry of rc_wire_cal.json (TOOL-RCCAL, ab record rccal-default-1129); item_env OT_RC_WIRE_CAL=0 turns it off, "
               "=1 without a die entry is refused",
        "budgets": (), "config": "OT_RC_WIRE_CAL_TCL", "consumer": "tt_setup_repair.tcl",
        "default": "on for dies whose rc_wire_cal.json entry sets default true"},
    "OT_KEY_RESOLVE": {
        "set": "kit-wave item_env OT_KEY_RESOLVE=1 (opt-in until a tool_ab verdict); gen records it in kit_effective_env.json",
        "budgets": (), "config": "OT_KEY_RESOLVE", "consumer": "key_resolve.py", "default": "off (report only)"},
    "OT_FWDCLK_BALANCE": {
        "set": "DEFAULT ON 11-29 (C-FWDCLK-PHASE-BALANCE, ef75a602027; ab record tools/release/ab/fwdclk-balance-default-1129.json); "
               "kit-wave item_env OT_FWDCLK_BALANCE=0 turns it off; OT_FWB_HI / LO / GAIN / MAX / BUFS / CLOCK / WIN_HI / WIN_LO / SINGLE_START "
               "pass through",
        "budgets": (), "config": "OT_FWDCLK_BALANCE", "consumer": "cts_post.tcl",   # -> fwdclk_balance.tcl
        "default": "on (export OT_FWDCLK_BALANCE = 1 + cts_post.tcl hook); OT_FWDCLK_BALANCE=0 -> no export branch balance"},
    "OT_LOOP_STRIP": {
        "set": "DEFAULT ON for dies in gen_phys.LOOP_STRIP_DIES (qwen_kvsys, s81); elsewhere opt-in: gen env / item_env OT_LOOP_STRIP=1; "
               "OT_LOOP_STRIP=0 turns it off.  A default die also gets export OT_STAGEBAL_UNCHAIN_TREE = 1 (stage_balance.tcl fan-out untree)",
        "budgets": (), "config": "OT_LOOP_STRIP", "consumer": "loop_strip.tcl",
        "default": "on for qwen_kvsys and s81 (loop_strip.tcl + face_flops_release.tcl hook); off elsewhere (kit byte-identical)"},
    "OT_RELAY_KEEP": {
        "set": "OPT-IN (KVT-REPLKEEP 12-01): kit-wave item_env OT_RELAY_KEEP = 1 / 0 / module names, or plan relay_keep (plan-level or "
               "partition_types[t]); env wins (gen_phys.relay_keep_modules)",
        "budgets": (), "config": "OT_RELAY_KEEP", "consumer": "replica_keep.py",
        "default": "off (no relay stage registers added to OT_KEEP_WIRES; kit byte-identical)"},
    "OT_CORE_CLOCK_COMP": {
        "set": "gen env OT_CORE_CLOCK_COMP=1 (CORE-CLK-COMP, OWNER 12-03): passed as the enable argument of core_clock_comp.kit_pass; the pass is report-only and refuses 1 until the boundary-slack solver exists",
        "budgets": (), "config": "OT_CORE_CLOCK_COMP", "consumer": "gen_phys.py",
        "default": "off (report-only record of each placed core's balance value beside its bound Liberty; kit unchanged)"},
    "OT_NETPIPE": {
        "set": "gen env OT_NETPIPE = 1 (post: after placement, before CTS, when measured post-place TT setup is below target) | pre | 0 (forces off); an explicit 1|pre wins on any die; auto-set to 1 on die QC by OT_NETPIPE_AUTO_QC",
        "budgets": (), "config": "OT_NETPIPE", "consumer": "../netpipe/netpipe_kit.py",
        "default": "off on every die except QC (netpipe_kit.auto_env turns it on for die QC / qwen_compute); off = kit and run_kit.sh byte-identical"},
    "OT_NETPIPE_AUTO_QC": {
        "set": "gen env OT_NETPIPE_AUTO_QC = 0 | 1 overrides netpipe_kit.AUTO_QC_DEFAULT; only die QC / qwen_compute reacts",
        "budgets": (), "config": "OT_NETPIPE_AUTO_QC", "consumer": "../netpipe/netpipe_kit.py",
        "default": "on for QC (AUTO_QC_DEFAULT = 1, flipped 12-04); other dies stay off"},
    "OT_POSTPLACE_MEASURE": {
        "set": "gen env OT_POSTPLACE_MEASURE=0 turns it off (KV-HGRR 12-03)",
        "budgets": (), "config": "OT_POSTPLACE_MEASURE", "consumer": "gen_phys.py",
        "default": "on: goal=place kits stage tt_setup_repair.tcl, postplace_setup_stop.py, tt_path_dump.tcl and postplace_measure.on to report the propagated-clock post-place setup (report only; no repair step, no tt_setup_repair.on)"},
    "OT_RELAY_MID_FIT_THIN_FF": {
        "set": "gen env OT_RELAY_MID_FIT_THIN_FF = N (S81-STATION-R3 12-03); written only for kits with macros",
        "budgets": (), "config": "OT_RELAY_MID_FIT_THIN_FF", "consumer": "relay_mid.tcl",
        "default": "unset: no export, kits unchanged (set: relay_mid.tcl clusters of <= N flops try their line at every margin before a ring seat)"},
    "OT_SEAM_TIP_FINAL": {
        "set": "gen env OT_SEAM_TIP_FINAL=1, only for types with hard_cores",
        "budgets": (), "config": "OT_SEAM_TIP_FINAL", "consumer": "gen_phys.py",
        "default": "off (the cut re-creates tech-LEF M5 corner-spacing violations on hd_host_e, 15 of 15); on: seam_tip_final.tcl + clk_freeze.tcl staged and the macro-seam patch tips cut after the final detail route"},
    "OT_ALLOW_STACK14": {
        "set": "gen env OT_ALLOW_STACK14=1 permits the superseded OT_GEN_STACK14 option",
        "budgets": (), "config": "OT_ALLOW_STACK14", "consumer": "gen_phys.py",
        "default": "off, refuse OT_GEN_STACK14=1"},
    "OT_GEN_STACK14": {
        "set": "gen env OT_GEN_STACK14=1 requests the superseded 14-layer patch and requires OT_ALLOW_STACK14=1",
        "budgets": (), "config": "OT_GEN_STACK14", "consumer": "gen_phys.py",
        "default": "off"},
    "OT_GEN_STACK14_MAX": {
        "set": "gen env OT_GEN_STACK14_MAX sets the requested signal top when patching stack14",
        "budgets": (), "config": "OT_GEN_STACK14_MAX", "consumer": "gen_phys.py",
        "default": "M12"},
    "OT_GEN_DIE_BAYS": {
        "set": "gen env OT_GEN_DIE_BAYS=1 applies the die bay patch even without a spot list",
        "budgets": (), "config": "OT_GEN_DIE_BAYS", "consumer": "gen_phys.py",
        "default": "patch only with a spot list"},
    "OT_S81_SVC_SITE_PACK": {
        "set": "gen env OT_S81_SVC_SITE_PACK=1 installs the pre-DPL packing hook on s81 svc_hi_ types",
        "budgets": (), "config": "OT_S81_SVC_SITE_PACK", "consumer": "gen_phys.py",
        "default": "off"},
    "OT_SERDES_FINAL_BIND": {
        "set": "gen env OT_SERDES_FINAL_BIND=1 stages the post-ECO final database binding",
        "budgets": (), "config": "OT_SERDES_FINAL_BIND", "consumer": "gen_phys.py",
        "default": "off"},
    "OT_SERDES_FINAL_BIND_CORES": {
        "set": "gen env OT_SERDES_FINAL_BIND_CORES lists comma-separated MASTER=GDS pairs with final binding",
        "budgets": (), "config": "OT_SERDES_FINAL_BIND_CORES", "consumer": "gen_phys.py",
        "default": "empty"},
    "OT_SERDES_FINAL_BIND_EMPTY": {
        "set": "gen env OT_SERDES_FINAL_BIND_EMPTY supplies the allow-empty regex with final binding",
        "budgets": (), "config": "OT_SERDES_FINAL_BIND_EMPTY", "consumer": "gen_phys.py",
        "default": "empty"},
    "OT_VIEW_SOURCES": {
        "set": "gen env OT_VIEW_SOURCES = path of a view-sources file (view_sources.load); entries for the kit's masters are added to the view scan",
        "budgets": (), "config": "OT_VIEW_SOURCES", "consumer": "gen_phys.py",
        "default": "unset: no extra view sources"},
    "OT_VIEW_STORE": {
        "set": "gen env OT_VIEW_STORE = signed-store directory scanned for macro views (view_sources.with_store)",
        "budgets": (), "config": "OT_VIEW_STORE", "consumer": "gen_phys.py",
        "default": "~/coord/signed-store"},
    "OT_VIEW_TREE_SCAN": {
        "set": "gen env OT_VIEW_TREE_SCAN=1 also scans the base tree for views (view_sources.scan_root)",
        "budgets": (), "config": "OT_VIEW_TREE_SCAN", "consumer": "gen_phys.py",
        "default": "off (only the core view dirs, the signed store and OT_VIEW_SOURCES)"},
    "OT_HOLD_AFTER_TT_SETUP_TOL_PS": {
        "set": "gen env: TT setup wns the hold_after_tt.sh keep script may lose (ps) (TOOL-HOLD2; exported to config.mk only when set, read by hold_after_tt.sh / tt_setup_repair.tcl)",
        "budgets": (), "config": "OT_HOLD_AFTER_TT_SETUP_TOL_PS", "consumer": "gen_phys.py",
        "default": "0.5 ps"},
    "OT_HOLD2_SETUP_TOL_PS": {
        "set": "gen env: two-scene in-session guard, TT setup wns loss allowed (ps); per-run override (TOOL-HOLD2; exported to config.mk only when set, read by hold_after_tt.sh / tt_setup_repair.tcl)",
        "budgets": (), "config": "OT_HOLD2_SETUP_TOL_PS", "consumer": "tt_setup_repair.tcl",
        "default": "0.5 ps"},
    "OT_HOLD2_TNS_TOL_PS": {
        "set": "gen env: two-scene in-session guard, TT setup tns loss allowed (ps); per-run override (TOOL-HOLD2; exported to config.mk only when set, read by hold_after_tt.sh / tt_setup_repair.tcl)",
        "budgets": (), "config": "OT_HOLD2_TNS_TOL_PS", "consumer": "tt_setup_repair.tcl",
        "default": "1.0 ps"},
    "OT_HOLD2_SETUP_MARGIN": {
        "set": "gen env: TT setup slack (ps) a two-scene hold buffer must leave (TOOL-HOLD2; exported to config.mk only when set, read by hold_after_tt.sh / tt_setup_repair.tcl)",
        "budgets": (), "config": "OT_HOLD2_SETUP_MARGIN", "consumer": "tt_setup_repair.tcl",
        "default": "0 ps"},
    "OT_PREGRT_HOLD_SETUP_RESERVE": {
        "set": "gen env: TT setup slack (ps) the hold build before global route leaves on every path; two-scene arm and pad floor of that build only (HOLD-SETUP-RESERVE)",
        "budgets": (), "config": "OT_PREGRT_HOLD_SETUP_RESERVE", "consumer": "pregrt_ff_hold.py",
        "default": "unset: one-scene repair, pad floor 0"},
    "OT_HOLD_PAD_SETUP_FLOOR": {
        "set": "gen env: TT setup slack (ps) a planned hold pad must leave, in the hold build before global route",
        "budgets": (), "config": "OT_HOLD_PAD_SETUP_FLOOR", "consumer": "pregrt_ff_hold.py",
        "default": "0 ps"},
    "OT_PREGRT_HOLD_CORE_LAUNCH": {
        "set": "gen env: 1 = the cross-tap guard of the hold build also covers paths launched at a core tap (also plan clock.pregrt_hold_core_launch)",
        "budgets": (), "config": "OT_PREGRT_HOLD_CORE_LAUNCH", "consumer": "pregrt_ff_hold.py",
        "default": "off"},
    "OT_SEAM_LEAD_FIX": {
        "set": "gen env: /PATH:SHA256 of one released correction of clock.seam_sum.pin_lead_ps, for ALL kits of the plan it names (a lead sits in the neighbours' limits too)",
        "budgets": (), "config": "OT_SEAM_LEAD_FIX", "consumer": "seam_sum.py",
        "default": "unset: the plan's own numbers"},
    "OT_SEAM_IN_BITS": {
        "set": "gen env: TYPE:PORT:BIT[+BIT...]@/PATH:SHA256, the measured time of every bit of a finished sender: the named late bits get their own input limit, the rest of the bus the latest of the rest",
        "budgets": (), "config": "OT_SEAM_IN_BITS", "consumer": "seam_sum.py",
        "default": "unset: one limit per port"},
}

# generator keys that predate the registry (frozen 11-27): a NEW key is not added here, it gets a KIT_FLAGS entry.
LEGACY_GEN_ENV = (
    "OT_ABC_RECIPE", "OT_ABC_TARGET_PS", "OT_CLAND_STRIP_DENS",
    "OT_CLASS_KEEP", "OT_COLLS_RX_STABLE", "OT_CONS_STRIP_ROWS",
    "OT_CORE_OUT_LAND", "OT_CORE_PIN_RELAY", "OT_CTS_TAP_CENTROID",
    "OT_FLOW_TAG", "OT_FSM_NONE_WIRES", "OT_FT_POLARITY_LOCAL",
    "OT_GEN_SECONDARY_CLOCK", "OT_GEN_TAP_GRT_PRE", "OT_GPL_HPWL_RATIO",
    "OT_GPL_OVERFLOW", "OT_GPL_SPARSE_OVERFLOW", "OT_GRT_ALLOW_CONGESTION",
    "OT_GRT_CLOCK_FIRST", "OT_GRT_CONG_ITERS", "OT_GRT_NONPORT_HOLD",
    "OT_GRT_PORT_HOLD_MARGIN_PS", "OT_GRT_PORT_HOLD_PORTS", "OT_GUTTER_BLOCK_KEEP",
    "OT_GUTTER_BLOCK_MIN_SPAN_UM", "OT_GUTTER_BLOCK_UM", "OT_HEAD_POST_GPL_RESEAT",
    "OT_HEAD_WEST_CK5", "OT_HOLD_AFTER_TT", "OT_HOLD_FF_MARGIN_PS",
    "OT_HOLD_STOP_PS", "OT_HOLD_TWOSCENE", "OT_HOOK_COVERAGE", "OT_HOOK_MANIFEST",
    "OT_HOP_CENSUS", "OT_HOP_LATCH_CAPTURE_TAP", "OT_IO_HOLD",
    "OT_KEEP_MODULES", "OT_KEEP_THROUGH", "OT_KEEP_WIRES", "OT_LAND_RESERVE",
    "OT_LEAF_AFF_ASYNC", "OT_LOGIC_CLUSTER_POST_GPL", "OT_MAXWIRE_POST_SKIP",
    "OT_MERGE_CENSUS", "OT_MIDFLOP_RE", "OT_NATIVE_SRAM_PATHS",
    "OT_PGCAP", "OT_PG_CELL_KEEPOUT", "OT_PG_DIE_PHASE",
    "OT_PG_FACE_CUT", "OT_PG_PAIR_ROW_KEEPOUT", "OT_PG_PIN_CHECK",
    "OT_PG_RAIL_CHECK", "OT_PG_ROW_GUIDES", "OT_PG_TRACK_TRUTH_MODE",
    "OT_PLACE_MAX_FANOUT", "OT_PLACE_MAX_TRANSITION", "OT_RC_SIGNAL",
    "OT_RC_SIGNAL_SCALE", "OT_RELAY_MID_FIT", "OT_RELAY_MID_FIT_CHAIN",
    "OT_RELAY_MID_RE", "OT_RELAY_MID_SOFT_FRAC", "OT_RELAY_MID_STAGGER",
    "OT_RELAY_MID_TAIL", "OT_RELAY_POLY", "OT_RELAY_POLY_FAIL",
    "OT_REPLICA_KEEP", "OT_RESERVED_SNAP", "OT_REVIEWED_STATION_PREPARE",
    "OT_REVIEWED_STATION_PREPARE_SHA256", "OT_RFLOW", "OT_RTL_LINT_DEAD_OUTPUT_MODULES",
    "OT_S81_P2_CROP_REVIEW_GUIDES", "OT_S81_SSTN_M5_BLOCK", "OT_S81_SVC_LIVE_SITES",
    "OT_S81_VPW_BANK", "OT_SIGNOFF_PROFILE", "OT_SKIP_PRECTS_METRICS",
    "OT_STAGE_SEAT_RE_EXTRA", "OT_SYNTH_ARGS", "OT_TAP_CORE_DIRECT",
    "OT_TAP_ESCAPE_CLEAR_UM", "OT_TAP_MAX_SINKS", "OT_TAP_SPAN_UM",
    "OT_TT_SETUP_REPAIR",
)

