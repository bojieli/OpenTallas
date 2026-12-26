#!/usr/bin/env python3
"""flow_fail (FLOW-RESUME 12-06): ONE answer to "did the tool / the fleet fail, or did the design fail?" for a dead flow attempt.

OWNER 12-06: "bind false failures, a missing signoff_profile.py, cached failure replays, frozen tool copies and sparse worktrees - these sign
off flows should be resumed from the failure point, rather than doing again from scratch".  A resume is only legal when the attempt did not
end on a design verdict, so every controller (kit_wave run-item, the wave tick, flow_resume.py, the census) asks this module.

classify(text, rc=None, stage=None) -> Verdict
    origin   tool    the flow / a tool copy / a gate implementation failed (missing module or file, bind false failure, cached failure replay,
                     stale or sparse tool tree, wave env mismatch, Tcl / Python error, tool crash, sign-off record incomplete)
             infra   the fleet failed (kill / OOM rc 137 / make Error 247, ssh drop, admission never granted, disk full, read-only dir, docker)
             design  the design was judged (timing, congestion, DRC, LEC, geometry, no-progress, a gate FAIL that names a measurement)
             cancel  somebody stopped it on purpose (ot-run --cancel, superseded, watchdog no-progress stop)
             unknown nothing matched
    cls      the class name (CLASSES below)
    fix      what the controller does before it resumes: retry | grow-mem | heal-tools | restore-input | invalidate-cache | rebind |
             fix-env | fix-flow | rerun-signoff | wait-disk | writable-copy | read-kill-ledger | none
    auto     True when the controller may resume by itself (bounded): the fix is mechanical and needs no person
    resume   True when the attempt may continue from its last good stage database (tool / infra origin); False for design / cancel / unknown
    line     the decisive log line

Tiers, first match wins inside a tier, tiers in order (so a design verdict is never read as infra, and a gate that died on its own import
error is never read as a design verdict):
  1 specific tool / infra signatures   2 measured design verdicts   3 kills   4 generic tool errors   5 generic gate FAIL   6 exit code
stage_of(text, cmd="") names the stage that died (synth floorplan place cts grt route finish signoff drc lec export bind gate gen push setup).
Stdlib only, pure: the same file is imported on the hub and copied beside ot_action.py / into a kit."""
import re
from collections import namedtuple

Verdict = namedtuple("Verdict", "origin cls fix auto resume line")

T, I, D, C = "tool", "infra", "design", "cancel"
# (tier, class, origin, fix, auto, regex)
RULES = (
    # ---- tier 1: specific tool / infra signatures
    # FLOW-RESUME 12-06 kill ledger (tools/fleet/ot_kill_ledger.py): the stopper said why.  M: of 494 SIGTERM deaths 11-20..12-06 only 10 were memory /
    # drain; the attributable rest were deliberate (ot-run --cancel 119, noprog 18, hub watchdog 10), so an UNNAMED SIGTERM is never resumed automatically
    (1, "killed-design", C, "none", False, r"OT-KILL unit \S+ stopped by [^\n]*class (?:design|hang|manual|retire)\)|\"cls\": \"(?:design|hang|manual|retire)\"[^\n]*\"tool\""),
    (1, "killed-infra", I, "retry", True, r"OT-KILL unit \S+ stopped by [^\n]*class (?:infra|oom|drain)\)|\"cls\": \"(?:infra|oom|drain)\"[^\n]*\"tool\""),
    (1, "cached-fail", T, "invalidate-cache", True,
     r"OT-ACTION (?:HIT|TOOLFAIL-ENTRY)[^\n]*(?:\n(?!OT-ACTION)[^\n]*){0,400}?(?:Traceback \(most recent call last\)|ModuleNotFoundError|ImportError|No such file or directory)"
     r"|(?:Traceback \(most recent call last\)|ModuleNotFoundError|ImportError)[^\n]*(?:\n[^\n]*){0,400}?\nOT-ACTION HIT\b|CACHED-TOOL-FAILURE"),
    (1, "missing-module", T, "heal-tools", True,
     r"ModuleNotFoundError|ImportError: (?:cannot import|No module)|No module named|signoff_profile\.py not staged|KIT_TOOLS_MISSING"
     r"|kit signoff\.py lacks|lacks [\w., ]+\(sign-off would crash"),
    (1, "bind-false", T, "rebind", False,
     r"KIT_SIGNOFF_BIND FAIL|bind: ERROR preferred HDL source missing|bogus hard core|BIND-STALE|bind worker (?:memory )?limit|KIT_SIGNOFF_BIND NA"),
    (1, "missing-input", T, "restore-input", False,
     r"KIT_INPUT_MISSING|INFRA-VIEW-MISSING|RUNTIME-INPUT-MISSING|not on any host|exists on no (?:die )?host|not in the store|missing_input"
     r"|sparse(?:-| )checkout|sparse clone|pruned bind worktree|No such file or directory: '[^']*/tools/"),
    (1, "env-mismatch", T, "fix-env", False,
     r"ENV-PROVENANCE FAIL|KW_LAUNCH_ENV (?:mismatch|refused)|wave env (?:mismatch|differs)|FLOW-REFRESH-PARTIAL|bind_toolskew FAIL|TOOLSTALE|tool skew"
     r"|flow[_ ]tag mismatch|OT_CLOCK_FAMILY|OT_SINKLAT_EMPTY"),
    (1, "stale-tools", T, "heal-tools", False,
     r"frozen tool copy|run bound to rt \w+, not visible|rt snapshot [^\n]* (?:missing|not materiali[sz]ed)|patched image \S+ missing|grt transition image \S+ missing"),
    (1, "resume-refused", T, "fix-flow", False,
     r"stage resume: goal \w+ unsupported|RESYNTH-GUARD|STAGE_RESUME make target|REVIEWED PLACE REFUSED|KW_PRIVATE_VISUAL refused|SEAL-GATE refused"
     r"|kit already routed / signed off|kit carries FAIL_\w+ from an earlier run|resume\.json unreadable"),
    # a sign-off line that names a measured FAIL is a verdict even when the same record also lacks a receipt / a gate that did not run
    (1, "timing", D, "none", False, r"\b(?:setup_tt|hold_ff)[:= ]+FAIL\b|\bWNS -[\d.]+ ps <"),
    (1, "drc", D, "none", False, r"(?<![\w_])drc[:= ]+FAIL\b|\bdrc: \d*[1-9]\d* (?:violations|markers)"),
    (1, "receipt-missing", T, "rerun-signoff", True,
     r"SIGNOFF_MISSING|signoff tool failed without a record|no (?:router |route )?receipt|receipt (?:is )?missing|missing (?:router |route |drc )?receipt"
     r"|merged_gds_drc(?:\.py)?[: ]+NOT[ _]RUN|ff_ref_missing|LEC_MISSING|NOT RUN \(no \w+ verdict"),
    (1, "disk-full", I, "wait-disk", True, r"No space left on device|ENOSPC|[Dd]isk quota exceeded|disk floor|NOT-RUN disk-ETA hold"),
    (1, "read-only", I, "writable-copy", False, r"Read-only file system|EROFS|is read-only in this job|PermissionError: \[Errno 13\]|Permission denied"),
    (1, "ssh-drop", I, "retry", True,
     r"ssh: connect to host|Connection (?:reset by peer|closed by remote host|timed out|refused)|Could not resolve hostname|[Bb]roken pipe|client_loop: send disconnect"
     r"|kex_exchange_identification|KW_SSH_RETRY|^client lost|Timeout, server \S+ not responding"),
    (1, "admission", I, "retry", True,
     r"^NOT-RUN\b|ot-(?:run|job): NOT RUN\b|no host (?:with --dir has|qualifies|admits)|admission (?:timeout|timed out|refused)|KW_PLACE_RC=78\b"
     r"|restaged: unstarted ot-run waiter|queued \d+ min with no container|ADMISSION_TOOLS FAIL"),
    (1, "docker", I, "retry", True,
     r"Cannot connect to the Docker daemon|docker: Error response from daemon|OCI runtime (?:create|exec) failed|^bwrap: |error during connect"),
    # --- FLOW-RESUME 12-06: classes read from a sample of the 2,355 deaths the first rule set left unclassified (1,226 job-hours)
    (1, "docker-usage", T, "fix-flow", False, r"Run 'docker run --help' for more information|docker: invalid reference format|unknown flag: --"),
    (1, "missing-input", T, "restore-input", False,
     r"ot-run: \S+ skipped: no /|ot-run: NEEDS: \S+ lacks /|HELPER_MISSING|TREE-COW REFUSED|SPILL not possible: absolute symlink|lacks the (?:kit|tree|input)"),
    (1, "admission", I, "retry", True, r"REBALANCE: not admitted|LOAD SPILL not possible|ot-run: \S+ +admits +\d+ GB \(avail"),
    (1, "state-not-death", C, "none", False, r"WAIT-PLAN-VISUAL|WAIT-VISUAL|WAIT-FORM|ROW-GATE NOT-READY|STOP_REPUB"),
    (1, "manual-cancel", C, "none", False,
     r"OT-RUN-CANCEL reason=(?:hang|design|manual)|KW_STAGE_CANCELLED|QUEUE-CANCELLED|\bSUPERSEDED\b|WITHDRAW-REQUESTED"
     # FLOW-RESUME 12-14: the project's own deliberate-stop markers (grt183_make.sh gstop, failfast_rules.py OVERFLOW-STOP) - a policy-correct
     # stop, not a memory kill, even when the outer container also exits 137; must win over tier 3's generic mem-kill rc/signal match
     r"|OT_GRT_STOP \S+: stage rc -?\d+ -> \d+ \(no re-run\)|OT_GRT_OVERFLOW_ABORT\b"),
    # ---- tier 2: measured design verdicts
    (2, "timing", D, "none", False,
     r"PLACE-SETUP-STOP|SETUP_TRIAGE|OT_HOLD_GATE FAIL|FF structural hold gate|pre-route insertion gate|setup_tt[= ]+FAIL|hold_ff[= ]+FAIL"
     r"|physical signoff did not pass|signoff gates not PASS|NOT[ _]SIGNED"),
    (2, "congestion", D, "none", False, r"GRT-0116|GRT-0118|GRT-0183|GRT-0228|GRT-0273|OT_GRT_CONGESTED_FAIL|routing congestion|overflow plateau"),
    (2, "no-progress", D, "none", False, r"NO_PROGRESS|NOCONVERGE|NOPROG(?:-KILL| stop)|non-convergence|hop census"),
    (2, "lec", D, "none", False, r"NOT EQUIVALENT|LEC_FAIL|LEC exit [1-9]|\bLEC_RC [1-9]"),
    (2, "bind", D, "none", False,
     r"\bELAB_FAIL\b|\bRC_ELAB [1-9]|\bBIND_RC [1-9]|bind: plan_gate_pre[^\n]* refused|bind: ERROR kit-rtl: no partition type|\bRC_BIND [1-9]|compare FAIL|\bEMIT \S+: "),
    (2, "rtl-error", D, "none", False, r"%Error: Exiting due to|%Error(?:-\w+)?: [^\n]*\.s?v:\d+|syntax error[^\n]*\.s?v"),
    (2, "stage-site", D, "none", False, r"\bFAIL_STAGE_SITE\b|OT_STAGE_SITE_CHECK: \d+ ft stages"),   # planned against placed ft stages: fix the plan row
    (2, "geom", D, "none", False, r"AUTO-GEOM FAIL|GEOM VERDICT[^\n]*\bBAD\b"),
    (2, "drc", D, "none", False, r"MERGED_GDS_DRC[^\n]*FAIL|merged[- ]DRC FAIL|\bdrc[= ]+FAIL|M\d\.S\.\d|shorts? [1-9]\d* "),
    (2, "legalize", D, "none", False, r"\[ERROR DPL-\d+\]|Error: [^\n]*\bDPL-\d+"),
    (2, "buffer-cap", D, "none", False, r"RSZ-0060"),
    (2, "pin-access", D, "none", False, r"DRT-0073|No access point"),
    # ---- tier 3: kills
    (3, "infra-cancel", I, "retry", True, r"OT-RUN-CANCEL reason=infra|INFRA_KILLED"),
    (3, "mem-kill", I, "grow-mem", True,
     r"\] Error 247\b|\brc[ =]+137\b|\bexit(?: code)?[ =]+137\b|make exit 137|signal 9\b|SIGKILL|^Killed\b|\bKilled\s+(?:python|openroad|yosys|make)|bad_alloc|[Oo]ut of memory"
     r"|OOMKilled|EARLYOOM|earlyoom|LEC_OOM|oom-kill"),
    (3, "stopped", I, "read-kill-ledger", False,
     r"\] Error 241\b|stopped by signal 15|signal 15:|SystemExit: 143|make exit 143|\brc[ =]+143\b|terminated by signal 15|stopped from outside|host reboot"),
    # ---- tier 4: generic tool errors
    (4, "drt-nopath", T, "fix-flow", False, r"DRT-0255|DRT-1231"),
    (4, "tool-crash", T, "retry", True,
     r"Segmentation fault|Signal (?:6|11) received|SIGSEGV|SIGABRT|core dumped|\brc[ =]+139\b|CRASH step rc|\d+# _start in openroad|^Aborting\.\.\."),
    (4, "flow-script", T, "fix-flow", False,
     r"Error: [\w./-]+\.tcl, \d+|can't read \"|invalid command name \"|Traceback \(most recent call last\)|^(?:\w+\.)*\w+(?:Error|Exception): "
     r"|command not found|No such file or directory|FileNotFoundError|usage: |unrecognized arguments|schema failed|cut\.tcl|: unbound variable"),
    (4, "tool-error", T, "fix-flow", False, r"\[ERROR [A-Z]+-\d+\]"),
    # ---- tier 5: a gate said FAIL and named nothing above: a verdict
    # the job reached its own end marker / wrote a verdict and still exited non-zero: findings of a checker, not a crash (ot_deathclass CHECKER-RC)
    (5, "checker-findings", D, "none", False, r"\(finished, exit rc \d+: findings or verdict\)|\"stage_check\": \"PASS\"[^\n]*\(finished"),
    (5, "gate", D, "none", False, r"^FAIL_(?:POSTCTS|PREFLOOR|POSTPLACE|route|GRT_MODE)\b|^[A-Z][A-Z0-9_]+ FAIL\b|: FAIL\b|\"verdict\": \"FAIL\""),
)
CLASSES = tuple(r[1] for r in RULES) + ("rc-kill", "rc-term", "rc-ssh", "rc-notrun", "rc-segv", "rc-setup", "rc-docker", "rc-timeout", "unknown")
_RX = tuple((t, c, o, f, a, re.compile(rx, re.M)) for t, c, o, f, a, rx in RULES)
# exit codes alone (tier 6): only what the code itself proves
RC_ONLY = {137: ("rc-kill", I, "grow-mem", True), -9: ("rc-kill", I, "grow-mem", True), 247: ("rc-kill", I, "grow-mem", True),
           143: ("rc-term", I, "read-kill-ledger", False), -15: ("rc-term", I, "read-kill-ledger", False), 241: ("rc-term", I, "read-kill-ledger", False),
           255: ("rc-ssh", I, "retry", True), 141: ("rc-ssh", I, "retry", True), 78: ("rc-notrun", I, "retry", True), 75: ("rc-notrun", I, "retry", True),
           139: ("rc-segv", T, "retry", True), 127: ("rc-setup", T, "fix-flow", False), 126: ("rc-setup", T, "fix-flow", False),
           125: ("rc-docker", T, "fix-flow", False), 124: ("rc-timeout", I, "read-kill-ledger", False)}
NO_EVIDENCE_RE = re.compile(r"^\s*$|^rc[ =]*-?\d+(?: after \d+ s)?[,;:]? *(?:no log|the log holds only ot-run lines)|^rc=\d+$|^-?\d+$")


def no_evidence(text):
    """True when a death left nothing to classify: no cause text, no log, or a log that holds only the launcher's own lines.  Such a death is
    'unknown' for want of evidence, not for want of a rule (M 12-06: 1,613 of the 2,355 unclassified died posts, 890 of 1,226 h)"""
    return bool(NO_EVIDENCE_RE.search(str(text or "").strip()[:200]))
ADMISSION_NOISE = re.compile(r"^(?:ot-run: (?:waiting|queued|RAN on|admitted)|ot-heavy: (?:admitted|waiting))[^\n]*\n?", re.M)


def _line(text, m):
    a = text.rfind("\n", 0, m.start()) + 1
    b = text.find("\n", m.start())
    return re.sub(r"\s+", " ", text[a:b if b >= 0 else len(text)]).strip()[:300]


def classify(text, rc=None, stage=None):
    """-> Verdict.  text = the attempt's log tail / reason / markers (any mix); rc = its exit code when known; stage is kept for callers' keys only"""
    text = ADMISSION_NOISE.sub("", str(text or ""))
    for _t, c, o, f, a, rx in _RX:                       # RULES is in tier order: the first rule that matches wins
        m = rx.search(text)
        if m:
            return Verdict(o, c, f, a, o in (T, I), _line(text, m))
    try:
        rc = int(rc) if rc is not None else None
    except (TypeError, ValueError):
        rc = None
    if rc in RC_ONLY:
        c, o, f, a = RC_ONLY[rc]
        return Verdict(o, c, f, a, True, f"exit {rc}")
    return Verdict("unknown", "unknown", "none", False, False, "")


def is_tool_failure(text, rc=None):
    """True when a non-zero result is a tool / infra failure and therefore not a verdict to keep, cache or count against the design"""
    return classify(text, rc).origin in (T, I)


STAGE_RULES = (
    ("cts", r"FAIL_POSTCTS"), ("place", r"FAIL_POSTPLACE"), ("floorplan", r"FAIL_PREFLOOR"), ("route", r"FAIL_STAGE_SITE"), ("place", r"OT_STAGE_SITE_CHECK: "), ("route", r"FAIL_route"), ("grt", r"FAIL_GRT_MODE"),
    ("bind", r"KIT_SIGNOFF_BIND|native_bind|bind_core|bind_toolskew|bind_landing|bind_plan"),
    ("push", r"ot-push-main|PUSH-(?:CONFLICT|GATE|REFUSED)"),
    ("export", r"auto_export|export_view|EXPORT\.json|signed_compress|archive"),
    ("lec", r"lec_routed|LEC_(?:FAIL|OOM|MISSING)|\blec\.py\b|lec_async"),
    ("drc", r"merged_gds_drc|MERGED_GDS_DRC|short_scan|check_drc|merged[- ]DRC"),
    ("signoff", r"signoff\.py|SIGNOFF_|NOT[ _]SIGNED|signoff_chain|die_sta|\bSTA\b|6_final\.spef|extract"),
    ("finish", r"do-finish|6_final|6_report|generate_abstract|6_1_fill"),
    ("route", r"5_2_route|do-5_|FAIL_route|\bDRT-\d+|detail(?:ed)? rout"),
    ("grt", r"5_1_grt|do-grt|\bGRT-\d+|global rout|FAIL_GRT_MODE"),
    ("cts", r"4_1_cts|4_cts|do-cts|FAIL_POSTCTS|\bCTS-\d+|tapbal|hold_gate"),
    ("place", r"3_\d_place|3_place|do-place|FAIL_POSTPLACE|PLACE-SETUP-STOP|\bGPL-\d+|\bDPL-\d+|KW_PLACE"),
    ("floorplan", r"2_\d_floorplan|2_floorplan|do-floorplan|FAIL_PREFLOOR|\bPDN-\d+|\bIFP-\d+"),
    ("synth", r"1_synth|1_1_yosys|yosys|do-synth|\bsynth\b"),
    ("bind", r"\bbind\b|native_bind|bind_core|KIT_SIGNOFF_BIND|emit\.py"),
    ("gate", r"row_gate|publish_gate|\bG0\b|check\.py|precheck|PRECHECK|plan_gate|ROW-GATE"),
    ("gen", r"gen\.py|gen_phys|kit_rtl|kit_snap|KIT_PREFLIGHT|kit_preflight|run-item"),
)
_SRX = tuple((s, re.compile(rx)) for s, rx in STAGE_RULES)
GOAL_RE = re.compile(r"run_kit\w*\.sh\s+\S+\s+(synth|floorplan|place|cts|grt|route|finish)\b")


def stage_of(text, cmd=""):
    """the flow stage an attempt died in, from its decisive text first, then its command line ('setup' when nothing names one)"""
    for src in (str(text or ""), str(cmd or "")):
        for s, rx in _SRX:
            if rx.search(src):
                return s
        m = GOAL_RE.search(src)
        if m:
            return m.group(1)
    return "setup"


if __name__ == "__main__":
    import json
    import sys
    a = sys.argv[1:]
    rc = int(a[a.index("--rc") + 1]) if "--rc" in a else None
    files = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] != "--rc")]
    txt = "".join(open(f, errors="replace").read()[-400000:] for f in files) if files else sys.stdin.read()
    v = classify(txt, rc)
    print(json.dumps(dict(v._asdict(), stage=stage_of(v.line or txt))))
