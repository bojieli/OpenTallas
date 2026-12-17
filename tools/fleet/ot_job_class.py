"""ot_job_class: the ONE definition of which commands are die-level / plan class (FLEET-FIX 12-17, COORD ruling after the epyc7 06:22 OOM).

ot-run (placement) and ot-heavy-reconcile (the admission gate, run by ot-heavy on the host) used to carry their own copies of these regexes and
disagreed: ot-run said "will queue: admits 38 GB < 64 GB" while ot-heavy classified the same command as plan class and admitted it 1 s later.
Both now import this module, so what ot-run predicts is what ot-heavy does.

PLAN_DEFAULT_RE lists ONLY the die-level plan classes of the owner rule 11-24 ("die-level first: binds / gates / compose before type work, never
queued, skip load + mem checks"; DIECLASS_1125 in ot-heavy-reconcile):
  strict-bind / bind-strict      the strict die-plan bind
  die-proto                      the die prototype chain
  g0, g0*.sh                     the G0 connectivity gate (g0c.sh, g0only.sh)
  chain*.sh                      the gate chain scripts (DIECLASS_1125: "gate chain scripts"; chain_d4g0.sh)
  run_bind*.sh, run_gate*.sh     the bind / gate launchers (DIECLASS_1125: bind*.sh launchers, run_gate*)
  launch_strict*.sh              the strict-bind trial launcher
  kit-gen-proof                  the kit-generation proof gate (a gate: PLAN_PRIO 11-14)
NOT plan class (they were until 12-17, via LATEECO_1114): late ECO / repair / reroute scripts (`run_eco.sh`, `eco_loop.py`, `eco_pad.tcl`,
`eco ... --from grt`).  They are type-level work like any other job and are subject to memory admission.  `padfix_a8/run_eco.sh` (96 GB) was
admitted ahead of the growth reserve for that reason and was the proximate cause of the epyc7 OOM of 12-17 06:22 together with two 64 GB binds.
"""
import re

PLAN_DEFAULT_RE = re.compile(
    r"(?i)(strict[-_ ]?bind|bind[-_]?strict|die[-_]?proto|(?:^|[/_ -])g0(?:[/_. -]|$)|chain[A-Za-z0-9_]*\.sh|kit[-_]gen[-_]proof"
    # PR-REVIEW-189: die-level launchers that matched neither this nor DIE_LEVEL_RE (DIECLASS_1125 names bind*.sh, run_gate*, gate chain scripts):
    r"|(?:^|[/\s])run_(?:bind|gate)[A-Za-z0-9_]*\.sh|(?:^|[/\s_-])g0[A-Za-z0-9]*\.sh|(?:^|[/\s])launch_strict[A-Za-z0-9_]*\.sh)")

# DIECLASS_1125 (OWNER 11-24 00:05): die-level tools are die class automatically: plan PRE / gate checks, bind phases, die-plan bind / check (never the
# per-kit `bind.py kit-rtl` of a wave kit: BYPASS-ENV-1119), plan compose scripts, gate chain scripts, bind*.sh launchers, plan census.
DIE_LEVEL_RE = re.compile(r"(?i)(plan_gate_pre\.py|bind_phases|die_plan/bind\.py\s+(?!kit-rtl\b)[a-z]|die_plan/check\.py|plan_census|"
                          r"(?:^|[/\s])[A-Za-z0-9_]*compose[A-Za-z0-9_]*\.(?:py|sh)\b|(?:^|[/\s])(?:run_)?gate_[A-Za-z0-9_]*\.sh\b|(?:^|[/\s])run_[A-Za-z0-9_]*_gate\.sh\b|"
                          r"(?:^|[/\s])bind[A-Za-z0-9_]*\.sh\b)")

SCRIPT_DIE_RE = re.compile(r"plan_gate_pre\.py|die_plan/bind\.py\s+(?!kit-rtl\b)[a-z]|die_plan/check\.py|bind_phases|plan_census")


def plan_default(text):
    """True when `text` (command line + cwd) names one of the die-level plan classes above"""
    return bool(PLAN_DEFAULT_RE.search(text or ""))


def die_level(text):
    """True when the command line names a die-level tool (never a `kit-rtl` wave-kit bind)"""
    return bool(DIE_LEVEL_RE.search(text or "")) and not re.search(r"\bkit-rtl\b", text or "")
