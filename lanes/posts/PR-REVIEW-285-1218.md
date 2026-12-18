# Review: #285 GRT knob allow-list for ot-run and run_kit.sh / run_kit_kv.sh (12-18)

Read-only; scratch copies (deleted); throwaway `docker run --rm` of the local ubuntu:24.04 image; nothing merged, pushed, commented or published.

Head 409084ef3adfa632b2399e3e7f288e38328360e3 (gh + forced fetch; OPEN; ONE commit, parent = current main 5c2d6f8f971, which contains #280, #283 and #281). VERDICT: APPROVE (two low requests). A correction on my side first: my #283 review (APPROVE) checked the docker argv and the template diff but not kit_resume.runner_norm; the author is right that #283 changed the runner fingerprint. I reproduced it: on main test_grt183_kit::test_gen_phys_runner_fingerprint_unchanged is RED, on this head it is green, and runner_norm(head RUN_KIT) == runner_norm(RUN_KIT at 3797eb64, before #283) while runner_norm(main RUN_KIT) differs.

## (4) PR scope and the earlier branch mix-up
The PR diff against its base (= main tip) is exactly its six files: grt_env_pass.py (new, +50), ot-run (+12), gen_phys.py (+5/-4), run_kit_kv.sh (+5/-1), test_grt_abort_passthrough.py, test_ot_run_grt_env.py (new). Nothing else differs (diff -r of main vs head trees). #280 is intact (gen_env_exports defined once and used at both launch sites; scrub and flag-constant tests present) and #283's GRTA lines are replaced as described. On the head: kit_wave_gen_env_scrub + flag_constants + kit_keep_gpl + grt_abort_passthrough + grt_transition_mode + grt183_kit + partition_ir + ot_run_grt_env + ot_run_export_env = 69 passed, 2 failed; the 2 are test_grt183_kit legacy-core-generator cases that fail identically on main in my path-limited copy (data files not extracted), not the PR.

## (1) ot-run allow-list and real delivery
- Exactly the nine names are newly forwarded: with all nine set to a safe value the remote env words gain exactly OT_GRT_ABORT, _ITER, _ITER_OVF, _FINAL_OVF, _FALL_SPAN, _FALL_PCT, _LAST_WAIT, OT_GRT_RESID_BINS, OT_GRT_RESID_SINGLE; with none set the words are identical to main's (modulo the per-call tag); OT_GRT_RESID_MAX is not in the list, no other variable is forwarded.
- Unset and empty add nothing and print nothing. Unsafe values ("0 --privileged", "$(id)", 65 characters, a value with a newline; the author's test adds "1;true" and "*") are dropped and named on stderr ("GRT knob(s) NOT passed ... OT_GRT_ABORT"), never split into extra words; the value rule is [A-Za-z0-9._-]{1,64}.
- Delivery chain, run for real: ot-run's remote words (captured from m.run with a stubbed ssh) were applied as the environment of the real run_kit.sh docker line (real docker, ubuntu:24.04, command = env | grep OT_GRT_): unset -> no knob in the container; empty OT_GRT_ABORT -> none; OT_GRT_ABORT=0 -> OT_GRT_ABORT=0; ABORT=0 + ITER=7 + BINS=3 -> exactly those three; all nine =5 -> all nine; "0 --privileged" -> dropped by ot-run, container sees none. ot-heavy hands its caller's environment to the systemd scope, the same way OT_LANE and OT_EXPORT_* already travel.
- run_kit.sh started directly (no ot-run) with a hostile value: ABORT='0 --privileged', '$(id)', '1;true', '*' each exit 10 with "FAIL_PREFLOOR GRT knob ..." before docker runs.

## (2) templates
- gen_phys RUN_KIT: the #283 GRTA lines are replaced by three comment lines and one KWRS_GRTA line (all "# KWRS", so kit_resume.runner_norm strips them) plus the token ${KWRS_GRTA} (also stripped). runner_norm equals the pre-#283 runner (above). Docker argv versus the pre-#283 template with a stub docker: unset equal (37 args), all-empty equal, OT_GRT_ABORT=0 adds exactly "-e OT_GRT_ABORT=0" (39 args).
- run_kit_kv.sh: the same line verbatim; docker argv versus main: unset equal; with ABORT=0 and ITER=7 it adds exactly those two -e pairs. The loop variable v is not used anywhere else in either driver, and exit 10 matches the existing FAIL_PREFLOOR convention. Regenerated kits for real S81 HEAD types do not contain run_kit.sh (write_type_kit does not emit it), so kit files are unchanged; only the template moves, and by KWRS-neutral lines.

## (3) tests pin the single constant
test_allowlist_is_the_ruled_set pins GRT_PASS_ENV to the ruled nine; test_driver_carries_the_shell_line[...] compares both drivers' line to grt_env_pass.SHELL_LINE; test_ot_run_grt_env iterates GRT_PASS_ENV for ot-run. Mutants (17): constant loses a knob / gains OT_GRT_RESID_MAX; VALUE_RE allows a space; empty value passes; gen_phys line loses a knob; run_kit_kv line loses a knob; case guard disarmed; non-empty guard removed; token dropped from the gen_phys line and from the kv line; token quoted into one word; line not KWRS-tagged (fingerprint test); in ot-run: forwarding loop removed, unsafe names not reported, a private hard-coded list missing a name, the value check bypassed: ALL 17 KILLED.

## Findings (none blocking)
1. (LOW) ot-run falls back to a startswith("OT_GRT_ABORT") guess when grt_env_pass.py is missing (stale deployment): it then names every set OT_GRT_ABORT* key as not passed, which is the safe direction, but that branch has no test.
2. (LOW) the supported launch forms in the PR body are accurate, with one caveat the delivery run showed: the shell form (`OT_GRT_ABORT=0 ot-run ...`) works only once the ot-run deployment (~/.local/lib/fleet/ot-run-main/current) has this change AND the kit's run_kit.sh was generated after it; kits already on disk keep their old driver (as the body says for stage1_resume). Worth one sentence in the handover so nobody sets the variable and silently gets nothing.

## Verdict
#285 409084ef3adfa632b2399e3e7f288e38328360e3: APPROVE.
