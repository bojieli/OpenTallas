"""GRT-ABORT-PASS 12-18 (COORD): the ONE allowlist of stage-local GRT knobs that travel from the launching shell to the
ORFS container (grt183_make.sh / failfast_rules.py read env over config.mk).  Two hops use it:

  1. ot-run (tools/fleet/ot-run): the remote unit's env is an allow-list of words; env_words() adds each knob set
     non-empty in the caller's env.
  2. the kit drivers (gen_phys.RUN_KIT = each kit's run_kit.sh, and the KV core driver run_kit_kv.sh): SHELL_LINE.

Each name is passed only when set and non-empty; unset or empty adds nothing.  A value outside VALUE_RE is refused (ot-run
drops it and says so; the driver stops with exit 10 / FAIL_PREFLOOR), so '0 --privileged' can never become extra words.
OT_GRT_RESID_MAX is not in GRT_PASS_ENV (= SHELL_LINE): the drivers already pass it into the container themselves, as
`-e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}"`, with their stage-1 default.  But that expansion reads the DRIVER's env, and the
remote unit's env is ot-run's allow-list: an OT_GRT_RESID_MAX=15000 set in the caller's shell never reached the driver, which then used
its 999 default (KV-WIDE 12-23, measured on epyc7: container 999 while 15000 was set).  So ot-run (env_words, via OT_RUN_ENV) forwards it
too, to the driver only; the container line stays as it is (no duplicate -e, no change to the kit runner fingerprint).  Value: digits only
(grt183_make.sh tests it with `-gt`), and the in-container failfast_rules clamp (RESID_MAX <= OT_GRT_ABORT_FINAL_OVF - 1 when the abort is
on, OVERFLOW-STOP) still applies to whatever arrives.

SHELL_LINE builds the scalar KWRS_GRTA ("-e NAME=value " per set knob); the docker line expands it unquoted as
`${KWRS_GRTA}-e ...`.  The line ('# KWRS') and the token (${KWRS_*}) are exactly what kit_resume.runner_norm strips, so the
runner fingerprint (a synth-stage resume input) is the one of the runner without the pass-through.  The drivers are shell
and are read as text elsewhere (gen_phys.RUN_KIT through the AST by test_hbm_hold_margin; run_kit_kv.sh copied by cp in
eco/mk_eco.sh and pvpc_1025/mk_fd4.sh), so each carries SHELL_LINE verbatim and tools/die_plan/test_grt_abort_passthrough.py
fails when a driver's line differs.  The HBM runner is parked and left out (COORD 12-18).  This file sits in tools/fleet
because the ot-run deployment carries tools/fleet only."""
import re

GRT_PASS_ENV = (
    "OT_GRT_ABORT",
    "OT_GRT_ABORT_ITER",
    "OT_GRT_ABORT_ITER_OVF",
    "OT_GRT_ABORT_FINAL_OVF",
    "OT_GRT_ABORT_FALL_SPAN",
    "OT_GRT_ABORT_FALL_PCT",
    "OT_GRT_ABORT_LAST_WAIT",
    "OT_GRT_RESID_BINS",
    "OT_GRT_RESID_SINGLE",
)
OT_RUN_ENV = GRT_PASS_ENV + ("OT_GRT_RESID_MAX",)       # what ot-run forwards to the remote unit
VALUE_RE = re.compile(r"[A-Za-z0-9._-]{1,64}")
NUMERIC_ONLY = {"OT_GRT_RESID_MAX": re.compile(r"[0-9]{1,6}")}

SHELL_LINE = ('KWRS_GRTA=; for v in %s; do if [ -n "${!v:-}" ]; then case "${!v}" in *[!A-Za-z0-9._-]*) '
              'echo "FAIL_PREFLOOR GRT knob $v=\'${!v}\' (values are [A-Za-z0-9._-])" | tee -a "$K/FAIL_PREFLOOR"; exit 10;; '
              'esac; KWRS_GRTA+="-e $v=${!v} "; fi; done  # KWRS' % " ".join(GRT_PASS_ENV))


def env_words(environ):
    """-> (words, refused): 'NAME=value' for each knob set non-empty with a safe value; refused = names with unsafe values"""
    words, refused = [], []
    for k in OT_RUN_ENV:
        v = environ.get(k, "")
        if not v:
            continue
        if VALUE_RE.fullmatch(v) and (k not in NUMERIC_ONLY or NUMERIC_ONLY[k].fullmatch(v)):
            words.append(f"{k}={v}")
        else:
            refused.append(k)
    return words, refused
