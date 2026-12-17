# PR-REVIEW-182-1217 (REVIEW-182, Sonnet, independent)

PR #182, branch claude/resume-layer-stage-local-1216, head 52eb5abeae91f3535d633a17677aaf1e393337e2 (confirmed with gh). Merge-base 8521838f059a; kit_resume.py and stage1_resume.py are identical on main 8f3e430a8e1e and at the merge-base, so main-vs-head = the PR diff.

## VERDICT: REQUEST-CHANGES (one real hole in the byte-identical proof; the fix is a regex tightening)

### Findings
1. BLOCKING (guard bypass): STAGE_LOCAL_LINE_RE ends in `[^\n]*`, so the knob line's whole VALUE is stripped before the sha compare. A value is not inert. `export OT_GRT_ABORT := $(eval export MAX_ROUTING_LAYER = M11)0` (also `= $(shell ...)`) appended to config.mk is ACCEPTED by auto_plan (start=grt, synth..cts reused), although it changes MAX_ROUTING_LAYER at parse time. Verified in real make: with `export MAX_ROUTING_LAYER = M9` followed by that line, make prints layer=M11 abort=0. Repro: build a kit with test_kit_resume_auto.kit(tmp,"cts"), KR.write_inputs, append that line, utime newer, KR.auto_plan(k,"route") -> start=grt. Fix: accept only a plain value, e.g. `[ \t]*[:?]?=[ \t]*-?\d+[ \t]*(?:#[^\n]*)?(?:\n|\Z)` (failfast_rules.config_values itself honours only `-?\d+`), so `$(`, `;` and backslash are not stripped and the file stays different -> refuse. Add tests for `$(eval` and `$(shell`.
2. Minor: OT_GRT_STOP is on the allow-list but is a retired knob. kit_preflight.retired_grt_stop (tools/die_plan/kit_preflight.py:565) FAILS any kit whose config.mk sets OT_GRT_STOP*, and grt183_make.sh reads no OT_GRT_STOP config variable (it only prints a marker, lines 455/464). Listing it saves nothing and passes a line preflight rejects. Drop it from STAGE_LOCAL_GRT or document.
3. Test gaps (surviving mutations, below): the rstrip variants in config_without_stage_local are untested (M4), and the `^` anchor is untested (M9).

### (2) Stage-local claim: CONFIRMED (grt-only readers)
Whole-tree `git grep -l 'OT_GRT_(ABORT|RESID|STOP)'` at head (all dirs). Non-test, non-doc readers:
- physical/common_flow/grt183_make.sh (:100-150 gates installed into the 5_1_grt scripts, :455-464, :472-487 resid): it is the grt stage script.
- physical/common_flow/failfast_rules.py (config_values :77-90 and the judge/ovf/resid/gate verbs, invoked only from grt183_make.sh; hold_decide uses OT_FF_HOLD*, not on the list).
- tools/autopilot/{autopilot,flow_fail,type_status,noprog_watchdog}.py, tools/fleet/gap_audit.py: log-marker classification or a hardcoded 500; none consumes config.mk before grt.
- tools/die_plan/gen_phys.py:12237 and physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh:64 pass OT_GRT_RESID_MAX from the ENVIRONMENT into the container; config.mk does not feed it.
- tools/die_plan/kit_preflight.py:565 (finding 2).
No synth/floorplan/place/cts script or gen_phys template reads these from config.mk. NOT proved: that the patched OpenROAD binary does not read them from env (binary not in repo), and that ORFS make does not itself rebuild upstream when config.mk mtime is newer (same path as the existing sha-equal handling; not run end to end).

### (3) Adversarial config.mk appends (auto_plan on the test kit shape)
ACCEPT, expected: plain line, CRLF, tabs, leading spaces, no trailing newline, trailing comment, `= $(MAX_ROUTING_LAYER)` (value copy only), `= $(if ...)`.
ACCEPT but NOT inert: `:= $(eval export MAX_ROUTING_LAYER = M11)0` (finding 1); `= $(shell touch ...)` runs a command in every make invocation including synth.
ACCEPT, harmless by make semantics only: `export OT_GRT_ABORT = 0; export MAX_ROUTING_LAYER = M11` (the `; ...` becomes part of the VALUE: verified, layer stays empty), `= 0 ; PLACE_DENSITY = 0.9`, `= 0 \` at EOF.
REFUSE, correct: continuation into the next variable, previous line ending in `\`, OT_GRT_ABORTX, OT_GRT_RESID_MAXX, knob inside ifeq or define block, no `export`, `unexport` after.

### (4) Baseline
config_baseline_sha: base["config.mk"] (prior plan input_sha + .kit_resume_inputs.json) else .kw_inputs.json files.config.mk. Missing baseline -> refuse (tested). A stale baseline is conservative: an older baseline sha than the current non-knob content makes stripped != baseline -> refuse. I found no false-valid case; a baseline that already contains knob lines refuses on any appended knob (documented). Not tested: a hand-written .kit_resume_inputs.json (that file is trusted).

### (5) Layer resume
Real stage1_resume.check_sets at head: `MAX_ROUTING_LAYER=M11` accepted for --from place (and floorplan, synth), refused for --from cts and --from grt with "first affects place ... (restart with --from place, or regenerate the kit)". var_stage reads kit_resume RUNNER_VARS then VAR_STAGE (kit_resume.py:211 maps MIN/MAX_ROUTING_LAYER to place). The reported "first affects synth" can only come from var_stage's fallback (`except ImportError` -> SET_STAGE.get(key,"synth")), i.e. kit_resume not importable, or an rt older than #126: plausible, not reproduced. NOT run: an actual launch / re-placement (needs kit, runner, hosts).

### (6) Tests
- PR tests: 23 passed.
- Neighbours (test_kit_resume*.py, test_stage1_resume.py, test_stage1_alias.py, test_flow_resume.py, test_resume_gate_bundle.py, test_resume_launch_env.py): head 4 failed / 123 passed; main versions of the two files 4 failed / 123 passed, identical set: TestImageScope::test_tables_equal_the_series_files, test_launch_queues_the_new_client_then_stops_the_old_unit, plus two caused by my path-limited checkout lacking non-.py files (test_stage2_reuses_the_cts_hook_when_resuming_later, test_core_kit_post_grt_repair_hooks_are_gated). No regression from the PR.
- My mutations of kit_resume.py vs the PR tests: M1 drop `IDX[s] < IDX["grt"]` red(1); M2 check always True red(5); M5 drop `[:?]?=` after the name red(1); M6 drop RUNNER_VARS.update red(11); M7 corrupt OT_GRT_STOP in the list red(1); M8 drop the content check at the call site red(5). SURVIVED: M3 drop `bool(want)` (equivalent: sha==None never matches); M4 variants reduced to [stripped]; M9 drop the `^` anchor. 6 killed, 1 equivalent, 2 real test gaps. I did not run the author's 8 mutations.

### Not done
No end-to-end resume on a real kit or host; no OpenROAD binary inspection. Path-limited archive only (tools/autopilot, tools/fleet, physical/common_flow, tools/die_plan/*.py), deleted afterwards. Nothing merged, pushed or commented.

---
# ROUND 2 (delta 52eb5abe -> 207c40f25cbc9d386396621951497ffa985818a4, head confirmed with gh)

## VERDICT: APPROVE (one non-blocking edge case below, recommended follow-up)

Delta: kit_resume.py +6/-4 (value now `-?\d+[ \t]*(?:#[^\n]*)?`, OT_GRT_STOP removed), test file +51. Path-limited archive, deleted afterwards.

### Round-1 findings
- BLOCKING value-stripping bypass: FIXED. auto_plan on the test kit shape, appended line -> result: `$(eval export MAX_ROUTING_LAYER = M11)0` refuse; `1$(eval ...)` refuse; `$(shell ...)` refuse; backticks refuse; `0; export MAX_ROUTING_LAYER = M11` refuse; `0 export X = ..` refuse; continuation refuse; comment ending in `\` plus next line refuse; `0x1` refuse; empty value refuse; two-line (knob then MAX_ROUTING_LAYER line) refuse. ACCEPT (all benign): plain, `-0`, tabs, CRLF (file is read in text mode so it normalises), unicode digit value (Python \d; make just stores the string, verified), and `:= 1 # $(eval MAX_ROUTING_LAYER = M11)`: real make parsed config.mk with `MAX_ROUTING_LAYER = M9` then that line and printed layer=M9 abort=[1 ] (make drops the comment before expansion), so the comment part cannot hide an assignment.
- MINOR OT_GRT_STOP: FIXED (not in STAGE_LOCAL_GRT or RUNNER_VARS; a test asserts it).
- Test gaps: FIXED. Both round-1 survivors (rstrip variants, `^` anchor) are now killed (1 red each).

### Tests
PR file 35 passed (was 23). Neighbour set: same 4 failures as round 1 / main (TestImageScope, test_launch_queues..., and the two sparse-checkout artefacts); no regression.

### Mutations (12, mine, against the new file)
Killed (1 red each unless noted): variants reduced to [stripped]; drop rstrip("\n") variant; drop add-newline variant; drop `^`; any-value regex (7 red); drop `-?`; drop comment alternative; drop `override`; OT_GRT_STOP put back in list; drop `[:?]` before `=`; digits made optional `\d*`. SURVIVED: drop the leading `[ \t]*` before export (an indented knob line is then not stripped -> file differs -> refuse): conservative, safe, only an untested accept path. I did not have the author's 7 delta mutants; mine overlap them in kind.

### New finding (non-blocking, edge)
A pre-existing baseline line ending in a backslash swallows the appended knob line as its continuation. Verified in real make: `export PLACE_DENSITY = 0.4 \` followed by `export OT_GRT_ABORT = 0` gives PLACE_DENSITY="0.4 export OT_GRT_ABORT = 0" and OT_GRT_ABORT empty, yet auto_plan on that shape ACCEPTS (start=grt) because the stripped file equals the baseline sha. Needs a config.mk whose last (or any preceding) line ends in `\`; I did not check whether any generated config.mk does. Suggested fix: refuse when the text immediately before a stripped line ends in a backslash. Not run: end-to-end resume on a real kit; patched OpenROAD binary.
