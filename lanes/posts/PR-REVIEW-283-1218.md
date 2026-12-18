# Review: #283 run_kit.sh passes OT_GRT_ABORT into the ORFS container (12-18)

Read-only; scratch copies only (deleted); one throwaway `docker run --rm` of the local ubuntu:24.04 image per case; nothing merged, pushed, commented or published.

Head 6918fdb93e462d5e6eda2f19099fe3ab5622df12 (gh + forced fetch; OPEN; branch grt-abort-passthrough). VERDICT: APPROVE, with two requests (a delivery caveat through ot-run, and one quoting test).

## Special check: the branch mix-up
- The PR is ONE commit (6918fdb9, parent c24784d32b45, which is #280's squash commit on main) and its diff against that base is exactly two files: tools/die_plan/gen_phys.py (+4/-1) and tools/die_plan/test_grt_abort_passthrough.py (+75). gh lists the same two files. The base is not the very tip of main: main has since moved to 3797eb64 (#282, which only touches stale_kit_tools.py and its test), so a raw diff of the head against main shows four files; that is #282, not the PR.
- #280 is intact on main and on the merge result: gen_env_exports is defined once and called at both launch sites in kit_wave.py, the scrub test and test_kit_flag_constants exist, the gen_phys marker line is present. Merge result (main 3797eb64 + the two PR files, which merge without conflict because main's changes are in other files): test_kit_wave_gen_env_scrub + test_kit_flag_constants + test_kit_keep_gpl + test_grt_abort_passthrough + test_grt_transition_mode + test_partition_ir + test_stale_kit_tools = 52 passed. (test_stage1_resume has one failure, test_launch_queues_the_new_client_then_stops_the_old_unit, that fails identically on clean main in my copy: not the PR.)

## Behaviour
- Generated script: RUN_KIT gains exactly 3 lines (two comments and the GRTA=() line) and one token "${GRTA[@]}" on the docker line (diff of the emitted template, main vs head: 5 changed lines = 3 added, 1 line replaced). Not byte-identical, as stated. A regenerated kit of two real S81 HEAD types (hd_mesh, hd_turn_a, 233 and 234 files) is byte-identical to main in every file: write_type_kit does not emit run_kit.sh, so kits change only through the template.
- Real docker (local ubuntu:24.04, the docker line cut from the head's RUN_KIT, command replaced by a printf of the variable): unset -> container sees UNSET; empty string -> UNSET (not passed, same as unset); "0" -> 0; "1" -> 1. The value is quoted as one argv element: "0 --privileged", "$(id)", x"y, "a b", a two-line value and "0 -e OT_X=1" all arrive as the literal string in OT_GRT_ABORT and nothing else is added (CapEff identical to the no-variable run, so no privilege injection). The author's stub-docker test shows the same argv (37 args unset/empty).
- Existing consumers: no other code anchors on the docker line around "${GRTD[@]}" (only test_grt_transition_mode, which passes); stage1_resume's docker-line patching tests pass apart from the pre-existing failure above.

## Findings, ranked
1. (MEDIUM, delivery) "set in the launching env" does NOT reach the remote run_kit.sh through ot-run. ot-run runs the job on the chosen host over ssh and builds the remote environment from an explicit allow-list (the code comment in tools/fleet/ot-run says "env is an allow-list": OT_LANE, OT_EXPORT_*, OT_KIT_ORFS_IMAGE, OT_ORFS_IMAGE_IDS, BASH_ENV, OT_HEAVY_*, the event env); OT_GRT_ABORT is not in it. So `OT_GRT_ABORT=0 ot-run ... run_kit.sh` leaves the variable unset in the container. It reaches the container only when it is in the command itself (`ot-run ... env OT_GRT_ABORT=0 bash run_kit.sh ...`, `env` is a recognised wrapper) or when run_kit.sh is started locally without ot-run. kit_wave has no mention of OT_GRT_ABORT, so the wave cannot set it either. The PR body says "set by the launcher"; state the supported form (env VAR=... in the ot-run command) or add the key to the allow-list.
2. (LOW, test gap) mutant "value unquoted" (GRTA=(-e OT_GRT_ABORT=$OT_GRT_ABORT)) SURVIVES: the tests only use values 0 and 1, so nothing guards the quoting that I verified by hand; word splitting of "0 --privileged" would hand the user extra docker flags (privilege escalation of the kit owner's own command line). Add a case with a space and a --flag in it.
3. (INFO) the three open questions in the body (hand-kept core drivers run_kit_hbm.sh / run_kit_kv.sh, old kits patched by stage1_resume, the other OT_GRT_ABORT_* knobs) remain open; none is a defect of this change. Kits already on disk keep their old script.

## Mutants (10): 9 killed, 1 survived
Killed: token dropped, GRTA unconditional, wrong variable tested, empty counted as set, name without value, token as one quoted word, wrong env name passed, token moved/removed from the docker line, GRTA line removed. Survived: unquoted value (finding 2).

## Verdict
#283 6918fdb93e462d5e6eda2f19099fe3ab5622df12: APPROVE (findings 1-2 are follow-ups; finding 1 should be answered before anyone relies on setting the variable in the shell that calls ot-run).
