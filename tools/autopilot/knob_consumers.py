"""KNOB_CONSUMERS (SHARED-GATES 11-29, P-KNOB-NOT-EXPORTED): OT_* gen-env keys that never appear in a kit config.mk and that no python tool reads
from os.environ / the gen env dict, each with the reference that says why that is fine.  env_effect.unreached() accepts a key found here.

A knob a flow Tcl script reads as $::env(OT_X) does NOT belong here: it must reach config.mk (that is the P-KNOB-NOT-EXPORTED bug).  Add a line only for
a pure label, a launcher / bind-time switch, or a switch consumed by a process that never sees config.mk, naming the consumer file."""

KNOB_CONSUMERS = {
    "OT_KW41_CLAND": "label: wave-41 clock-landing identity tag carried in the env record (kit_wave.py form identity); no flow consumer",
    "OT_KW42_CSTART": "label: wave-42 clock-start identity tag carried in the env record (kit_wave.py form identity); no flow consumer",
    "OT_KW42_CGROW": "label: wave-42 clock-grow identity tag carried in the env record (kit_wave.py form identity); no flow consumer",
    "OT_KV_HEAD_KST": "bind-time: the KV binder reads it from the environment (tools/autopilot/publish_apply.py:345, ot_build_hub.py:70)",
    "OT_GEN_M8_GRANT": "gen-time switch: tools/die_plan/m8_grant.py:382 GRANT_ENV maps OT_GEN_M8_GRANT / OT_GEN_M9_GRANT; kit_wave.py passes it on the gen command line",
    "OT_PLAN_VALIDATE_SCOPE": "gen-time: tools/die_plan/schema.py plan_scope_mode() reads it from the gen env through the constant PLAN_SCOPE_ENV",
    "OT_SEAM_SUM_WARN": "gen-time: tools/die_plan/seam_sum.py warn_ports() reads it from the gen env through the constant WARN_ENV; the kit SDC names every seam it opens",
    "OT_GPL_PLAIN_OPTIN": "gen-time: tools/die_plan/gen_phys.py gpl_plain_optin_on() reads it from the gen env through the constant GPL_PLAIN_OPTIN_FLAG; the kit gets plain global placement",
    "OT_GPL_SVC_LO_RECIPE": "gen-time: tools/die_plan/gen_phys.py gpl_svc_lo_recipe_on() reads it from the gen env through the constant SVC_LO_RECIPE_FLAG; it acts on the s81 svc_lo types only (GPL_SVC_LO_RE) and names itself in config.mk as OT_GPL_RECIPE",
    "OT_POROUS_VIEWS": "gen-time: tools/die_plan/porous_views.py:54 ENV = OT_POROUS_VIEWS, read from the gen env (env.get(ENV))",
    "OT_TAP_EST": "set-by-script: tools/die_plan/tapbal_grt.tcl:65 (and tap_balance_grt.tcl:12,22) sets ::env(OT_TAP_EST) grt itself for the GRT tap pre-pass (switch OT_TAP_GRT_PRE / clock.tap_grt_pre); tap_balance.tcl:77 only reads that value, a gen-env request is never an input",
    "OT_FLOW_TAG": "label: flow tag stamped into the env record (tools/autopilot/env_provenance.py); excluded from every form key",
}

# Label families (full-match regex -> reference).  P-KNOB-MARKER-REFUSED 11-29: item_env OT_KW43_FIX / OT_KW40_LANDING_EV refused HEAD LEP and
# QC glue wave kits.  OT_KW<wave>_<NAME> are form-identity tags the integrators write into item_env; no flow script reads one (test_knob_reach.py).
KNOB_CONSUMER_PATTERNS = {
    r"OT_KW\d+_[A-Z0-9_]*": "label: kit-wave identity tag carried in the env record (kit_wave.json item_env form identity); no flow consumer",
}
