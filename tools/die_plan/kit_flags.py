"""kit_flags.py -- the one registry of the opt-in kit flags the die_plan generators read (P-FLAG-SCHEMA-UNREGISTERED, STATION-BITORDER 11-27).

A flag is REGISTERED when it is listed here, with where it can be set and who consumes it.  test_kit_flag_registry.py scans gen_phys.py for
every `os.environ.get("OT_*")` and every `budgets.get("<key>")` and fails when one is neither registered here (or in LEGACY_GEN_ENV, the frozen
list of keys that predate the registry) nor, for a budgets key, declared in schema.py (PRE SCHEMA-UNKNOWN-KEY would refuse the plan).  So a new
flag cannot ship as a hand edit of a flow script: it needs a generator export, a schema key and a line here.

KIT_FLAGS[name] = {"set": where it is set, "budgets": plan keys (all must be in the schema), "config": the config.mk export the generator
writes, "consumer": the flow script that reads it, "default": behaviour when unset}.  Settings are recorded per kit by env_provenance:
the gen env as "env", the exported value as "config_ot".
"""

KIT_FLAGS = {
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
               "other dies and types: not exported, face_flops.tcl default 0.05",
        "budgets": (), "config": "OT_GPL_SPARSE_UTIL", "consumer": "face_flops.tcl",
        "default": "0 on s81 leaf / kv_leaf types (routability-driven GPL on); 0.05 elsewhere (kit byte-identical)"},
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
               "kit-wave item_env OT_FWDCLK_BALANCE=0 turns it off; OT_FWB_HI / LO / GAIN / MAX / BUFS / CLOCK / WIN_HI / WIN_LO "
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

