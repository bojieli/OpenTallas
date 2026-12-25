"""flow_fail: tool / infra vs design, on the failures the owner named 12-06 and on the design verdicts that must never be resumed"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flow_fail as F  # noqa: E402


def c(text, rc=None):
    v = F.classify(text, rc)
    return v.origin, v.cls


def test_owner_named_tool_failures():
    # ET01..ET04 rc 6: the kit copy had no signoff_profile.py
    v = F.classify("FAIL_POSTCTS: signoff.py ModuleNotFoundError: No module named 'signoff_profile'", 6)
    assert (v.origin, v.cls, v.fix, v.auto, v.resume) == ("tool", "missing-module", "heal-tools", True, True)
    # KITBIND: LEF PROPERTYDEFINITIONS read as a hard core named "width"
    assert c("KIT_SIGNOFF_BIND FAIL: autopilot stopped before physical runner", 1) == ("tool", "bind-false")
    # COL-PLAN2: a kit input that exists on no host
    assert c("stage kit_snap FAIL KIT_INPUT_MISSING: 2 files named by the col3 child views' provenance exist on no host", 1) == ("tool", "missing-input")
    # LEAF-REG: frozen tool copy from a sparse clone, then the cached replay of that failure
    assert c("ft_band retap ModuleNotFoundError: No module named 'goal_table'", 1) == ("tool", "missing-module")
    assert c("row_gate: cached declared action\nTraceback (most recent call last):\n  File \"ft_band.py\"\nModuleNotFoundError: No module named 'goal_table'\n"
             "OT-ACTION HIT row_gate pk 12ab entry 34cd", 1) == ("tool", "cached-fail")
    # QC-INTEGRATOR: the sign-off record said NOT SIGNED for a missing receipt
    v = F.classify("signoff: NOT SIGNED: drc: no router receipt (5_2_route.json missing)", 1)
    assert (v.origin, v.cls, v.fix) == ("tool", "receipt-missing", "rerun-signoff")
    assert c("KW_PRIVATE_VISUAL refused: no unchanged private spec with an exact held placement", 2) == ("tool", "resume-refused")
    assert c("FAIL_PREFLOOR ENV-PROVENANCE FAIL: OT_X differs from the wave", 14) == ("tool", "env-mismatch")


def test_infra():
    assert c("make: *** [Makefile:1: do-5_2_route] Error 247", 2) == ("infra", "mem-kill")
    assert c("", 137) == ("infra", "rc-kill")
    assert c("some unrelated text", 143) == ("infra", "rc-term")
    assert not F.classify("some unrelated text", 143).auto                      # an unnamed SIGTERM: who sent it? (kill ledger)
    assert not F.classify("make: *** [x] Error 241", 2).auto
    v = F.classify("ot-run: OT-KILL unit oth-ubuntu-1-2 stopped by noprog_watchdog (ot-heavy-stop, class design): design: no-progress", 143)
    assert (v.origin, v.cls, v.resume) == ("cancel", "killed-design", False)
    v = F.classify("ot-run: OT-KILL unit oth-ubuntu-1-2 stopped by host_drain (ot-heavy-stop, class drain): disk floor", 143)
    assert (v.origin, v.cls, v.auto) == ("infra", "killed-infra", True)
    assert c("ssh: connect to host epyc9 port 22: Connection timed out", 255) == ("infra", "ssh-drop")
    assert c("ot-run: NOT RUN: no host with --dir has 48 GB", 78) == ("infra", "admission")
    assert c("OSError: [Errno 28] No space left on device", 1) == ("infra", "disk-full")
    assert c("OSError: [Errno 30] Read-only file system: '/home/ubuntu/x'", 1) == ("infra", "read-only")
    assert F.classify("", 137).auto and F.classify("", 137).resume


def test_design_is_never_resumed():
    for text, cls in (("PLACE-SETUP-STOP wns -356.85\nrc=137", "timing"), ("[ERROR GRT-0116] Global routing finished with congestion", "congestion"),
                      ("FAIL_POSTCTS FF structural hold gate: OT_HOLD_GATE FAIL worst -231", "timing"), ("lec: NOT EQUIVALENT", "lec"),
                      ("AP_AUTO_GEOM AUTO-GEOM FAIL grt=FAIL(12)", "geom"), ("OT_DRT_NO_PROGRESS markers 13528", "no-progress"),
                      ("FAIL_POSTCTS something measured: FAIL", "gate"),
                      ("FAIL_STAGE_SITE a route has a first hop over the limit, detailed routing refused\nmake: *** Error 7", "stage-site"),
                      ("Error: global_place.tcl, 5 OT_STAGE_SITE_CHECK: 1 ft stages are more than 50.0 um from their planned site", "stage-site")):
        v = F.classify(text, 1)
        assert (v.origin, v.cls) == ("design", cls), (text, v)
        assert not v.resume and not v.auto
    # a kill on a log that already carries a design verdict stays a design verdict (19 of 22 'infra-oom' posts 11-23 were PLACE-SETUP-STOP)
    assert c("PLACE-SETUP-STOP\nmake: *** Error 247", 2)[0] == "design"


def test_gate_that_died_on_its_own_error_is_tool():
    assert c("FAIL_POSTCTS GRT-RC tap pre-pass (tapbal_grt.tcl)\nError: tapbal_grt.tcl, 89 can't read \"tb_cdirect\": no such variable", 6) == ("tool", "flow-script")
    assert c("Signal 11 received\nStack trace:", 1) == ("tool", "tool-crash")
    assert c("[ERROR DRT-0255] Maze Route cannot find path of net x", 1) == ("tool", "drt-nopath")


def test_info_lines_are_not_verdicts():
    assert c("[INFO DPL-0006] Core area: 1747248.54 um^2\n[INFO DPL-0020] Mirrored 30009 instances", 1) == ("unknown", "unknown")
    assert c("[ERROR DPL-0033] detailed placement failed", 1) == ("design", "legalize")
    assert c("Error: global_route.tcl, 198 DPL-0033", 1) == ("design", "legalize")


def test_signoff_record_with_a_measured_fail_is_design_even_when_a_gate_did_not_run():
    assert c("NOT_SIGNED hold_ff: FAIL WNS -202.14 ps < 0; merged_gds_drc: NOT RUN (exact-abstract view bound)", 1) == ("design", "timing")
    assert c("NOT_SIGNED merged_gds_drc: NOT RUN (exact-abstract view bound; real-GDS DRC of the routed block)", 1) == ("tool", "receipt-missing")
    assert c("NOT_SIGNED setup_tt: FAIL WNS -224.14 ps < -42 (P_die 833 ps)", 1) == ("design", "timing")


def test_classes_from_the_unclassified_sample_1206():
    for text, rc, want in (
            ("Run 'docker run --help' for more information", 125, ("tool", "docker-usage")),
            ("", 125, ("tool", "rc-docker")),
            ("ot-run: epyc9 skipped: no /srv/opentallas-scratch2/claude/x/kit", 1, ("tool", "missing-input")),
            ("ot-run: NEEDS: epyc8 lacks /srv/opentallas-scratch2/claude/tree_mat", 1, ("tool", "missing-input")),
            ("ot-run: REBALANCE: not admitted on epyc9 within 1800 s; placing again", 1, ("infra", "admission")),
            ("%Error: Exiting due to 3 error(s)", 1, ("design", "rtl-error")),
            ("ELAB_FAIL", 1, ("design", "bind")), ("BIND_RC 1", 1, ("design", "bind")),
            ("bind: ERROR kit-rtl: no partition type sle_su_l1 in the plan", 1, ("design", "bind")),
            ("LEC_RC 2", 2, ("design", "lec")),
            ("ELAB_PASS (finished, exit rc 1: findings or verdict)", 1, ("design", "checker-findings")),
            ("x.sh: line 4: RUN: unbound variable", 1, ("tool", "flow-script")),
            ("7# _start in openroad", 1, ("tool", "tool-crash")),
            ("KW_STAGE plan_visual 2026-12-01 10:00 UTC :: WAIT-PLAN-VISUAL: missing fresh plan image", 1, ("cancel", "state-not-death"))):
        assert c(text, rc) == want, text
    assert F.no_evidence("") and F.no_evidence("rc 1 after 44 s, no log") and F.no_evidence("rc=1")
    assert F.no_evidence("rc 1 after 5 s; the log holds only ot-run lines (the command wrote its output to x)")
    assert not F.no_evidence("ELAB_FAIL") and not F.no_evidence("make: *** [x] Error 1")


def test_cancel_and_unknown():
    assert c("OT-RUN-CANCEL reason=design", 143) == ("cancel", "manual-cancel")
    assert c("OT-RUN-CANCEL reason=infra", 143) == ("infra", "infra-cancel")
    assert c("", 1) == ("unknown", "unknown")
    assert not F.classify("", 1).resume
    assert not F.is_tool_failure("", 1) and F.is_tool_failure("ModuleNotFoundError: x", 1)


def test_deliberate_grt_stop_beats_the_generic_mem_kill_rule():
    # FLOW-RESUME 12-14: grt183_make.sh's own gstop ("OT_GRT_STOP ...: stage rc N -> 21 (no re-run)") is a policy-correct
    # stop, not a memory kill - even when the line itself carries a stage rc of 137, or the outer container also exits
    # 137.  Before this rule, tier 3's generic "make exit 137" / "\brc[ =]+137\b" pattern won and the watchdog tried to
    # auto-resume a deliberately-stopped kit.
    v = F.classify("OT_GRT_STOP noconverge: stage rc 137 -> 21 (no re-run)", 137)
    assert (v.origin, v.cls, v.fix, v.auto, v.resume) == ("cancel", "manual-cancel", "none", False, False)
    v = F.classify("[INFO DRT-0195] congested\nOT_GRT_STOP drt_no_progress: stage rc 143 -> 21 (no re-run)\nmake: *** [do-5_2_route] Error 247", 137)
    assert (v.origin, v.cls) == ("cancel", "manual-cancel")
    v = F.classify("OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=leaf__t1 rule=r1 overflow=1294 hot=M9; (OVERFLOW-STOP)", 137)
    assert (v.origin, v.cls, v.resume) == ("cancel", "manual-cancel", False)


def test_admission_chatter_is_not_evidence():
    assert c("ot-run: waiting for memory: no host admits 48 GB now\nPLACE-SETUP-STOP", 1)[0] == "design"


def test_stage_of():
    assert F.stage_of("FAIL_POSTCTS: signoff.py ModuleNotFoundError") == "cts"
    assert F.stage_of("make: *** [do-5_2_route] Error 247") == "route"
    assert F.stage_of("", "ot-run --mem 48 -- bash /x/gen/run_kit.sh /x/gen/t route 48 8") == "route"
    assert F.stage_of("KIT_SIGNOFF_BIND FAIL") == "bind"
    assert F.stage_of("SIGNOFF NOT SIGNED") == "signoff"
    assert F.stage_of("", "python3 row_gate.py --row x") == "gate"
    assert F.stage_of("nothing") == "setup"


def test_every_rule_names_a_known_origin_and_fix():
    fixes = {"read-kill-ledger", "retry", "grow-mem", "heal-tools", "restore-input", "invalidate-cache", "rebind", "fix-env", "fix-flow", "rerun-signoff", "wait-disk", "writable-copy", "none"}
    tiers = [r[0] for r in F.RULES]
    assert tiers == sorted(tiers)
    for _t, cls, origin, fix, auto, _rx in F.RULES:
        assert origin in ("tool", "infra", "design", "cancel") and fix in fixes, cls
        assert not (auto and origin in ("design", "cancel")), cls
