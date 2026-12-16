# PR-REVIEW-C 12-16 (lane PR-REVIEW-C, Sonnet reviewer; nothing merged, pushed or commented)

Method: each PR head was archived from the exact sha into /home/ubuntu/.claude/jobs/7fb75b18/tmp/review-C/ (hub, Python 3.10.12; #117 also run on uv CPython 3.12.13). Suites run by me (CI runs none of tools/die_plan or tools/autopilot). Mutations made in the isolated copy only, verdict by pytest exit code. All 12 head shas re-checked at the end: none moved. Live worktree review-pr3 not touched (I only fetched PR refs into its shared object store as refs/prreview/*; they are deleted at the end).

## Table

| PR | head sha | VERDICT | one-line reason | mutations (red/n) | effect on published count if run now | acts on a host before promotion | ordering |
|---|---|---|---|---|---|---|---|
| #21 | 710700425de0 | APPROVE | report-only rows + loud "NOT CHECKED"; no verdict/gate moved | 12/12 | none (kit_preflight advisory; not in TOOL_FAIL/MACRO_GEOMETRY) | no | none |
| #84 | 05a125415476 | APPROVE | OT_ROUTECUT_FORCE read last in routecut.tcl, forwarded by all 5 runners that reach the gate; tclsh test runs the real script | 10/10 | none | no (kits generated after promotion only) | CONFLICTS with #104 on run_kit_kv.sh line 60; second one needs a 1-line rebase |
| #100 | fcfa5f7395d2 | REQUEST-CHANGES | new FAIL gate is untested where it matters: only judge_contacts is tested, hit-marking, the exit/verdict wiring, signoff gate and cache rule are all inert; author's own comment says it must not gate abutted dies until the abutment class is measured | 2/12 (10 INERT) | none until a unit is re-scanned; then every cached short_scan lacking macro_pin_contact is re-run (rule==1 reuse key) and any real or false open flips a verdict. Not runnable here without the unit DBs: UNVERIFIED | no | CONFLICTS with #132 (odb_short_scan.py, signoff.py) |
| #103 | f8b4ef789492 | APPROVE | docs only; removes the instruction that told lanes to self-merge; authorises nothing new | n/a (doc) | none | no | none |
| #104 | 8d81ef6b8de4 | APPROVE | run_kit_kv.sh 5000->999, early-out repair, CONFIG_WINS for OT_GRT_RESID_MAX; clamp FINAL_OVF-1 still applies | 11/11 | none (kit-time failfast_rules copy; no ledger read) | no | CONFLICTS with #84 (run_kit_kv.sh); clean with #118, #106 |
| #106 | 4d49da58091c | REQUEST-CHANGES | narrowing opens a measured false negative: a hand fix extensionless, mode 644, sourced via glob/eval-read is refused on main and launches on this head | 7/13 (6 INERT) | none | no | clean with #104/#127 |
| #117 | 1f365c036b81 | APPROVE | floor guard measured real: on 3.10 names the files that need a 3.12 parser, passes on 3.12; changes nothing in CI (Actions disabled) | 6/7 | none | no | none |
| #118 | f5bd2f50c4ad | APPROVE | UNMEASURED instead of NOT-CONGESTED; both guards, per-direction cap and cong_stale exemption each fail a named test | 11/12 | none (cong_class not read by any count tool; grep) | no | clean with #104, #21 |
| #120 | 9d2bee125168 | REQUEST-CHANGES (small; code is right) | PR body's count claim does not reproduce on today's ledger; 2 guards inert (checks.short_scan place, verdict==PASS) | 4/6 | RUN: routed +8 records, routed_drc +8, signed-off +0; routed (die,element) units +2: qwen_compute dp_sle_su_l0__cl7a55c676 and qwen_kvsys ot_qwen_tp8_pv_join_t__v5ebb1b850396. The 3 KV units named in the body (kv3_pv_v4/v5e/v6ne) do NOT gain: they fall to "outline of this database not read". 811/412 itself not recomputed (count_hourly not run) | no | none |
| #127 | 934a9a0ecd80 | APPROVE | re-heads a 9-col ledger with 11-field rows, lossless on a copy of the live file | 8/9 (log line inert) | none (NEXT-ITERATION.tsv read by no count tool; grep) | no | none |
| #132 | 9feef60a89a4 | APPROVE (note) | "unchecked" is no longer clean in all three gates; absent-vs-zero handled and pinned | 15/17 (scanner main() wiring inert) | none today: stored verdicts are not re-evaluated, the 3 vacuous PASS records stay PASS until re-scanned (no cache-key bump in this PR) | no | CONFLICTS with #100 |
| #136 | e2844d08c55f | APPROVE | test-only; merged_landing_check.py byte-identical to main; over-fire controls go red | 5/7 (2 inert fixture details) | none | no | none |

Merge-order facts (probed with git merge in my own clone): every PR merges cleanly onto origin/main d53c9045338565dc2dff4234522a9e68379d7b94; pairwise conflicts are #84/#104 (run_kit_kv.sh) and #100/#132 (odb_short_scan.py, signoff.py). Clean pairs: #104/#118, #21/#84, #21/#118, #104/#106, #106/#127. Not tested: combined suites after resolving either conflict (UNVERIFIED). Nothing reaches any host until promotion works (rt/current 5bedadaebd82); physical/ runner and rules files only take effect in kits generated after promotion.

## Notes per PR

### #21 kit_preflight NOT CHECKED
- Ran test_kit_contract_plan_fidelity.py + test_kit_contract.py + 5 neighbouring autopilot suites (kit_wave advisory, mpl_class, autobuild_pipe): all pass (74 passed in the autopilot-linked set; the contract files passed, count not recorded).
- Mutations (all red): checked flag, PASS-line suffix, FAIL-line unchanged, KIT_PLAN_FIDELITY / KIT_PLAN_FRAME print, mtime slack, 8.64 um envelope, DIE_AREA frame compare, island_macro_clear plan pass-through, moves-row basis, hard_cores precedence, own-kit-plan-only mtime rule, envelope constant.
- Consumers of "KIT_PREFLIGHT PASS" (place_k11.sh grep -q, fail_cause NOISE regex) match the new longer PASS line; kit_wave/ot_deathclass key on the unchanged FAIL line. island_macro_clear is not in TOOL_FAIL_CHECKS (kit_contract.py:1951).
- Scope note: the title says only "NOT CHECKED"; the PR also adds plan_fidelity / plan_frame rows and the island_macro_clear plan pass-through (advisory).

### #84 routecut force
- Test file runs the real routecut.tcl under tclsh and the real grt183_make.sh; discovery tests walk git HEAD for runners. Run in a sparse clone of the PR head: 24 passed.
- Mutations red 10/10: force block off, force assignment off, empty-string guard, force moved before the OT_ROUTECUT read (4); forward removed from each of the 5 runners (5); forward spelled without ${..:-} (1).
- Not verified: behaviour inside a real container (no docker run).
- Conflict with #104 is textual only (both edit the same `-e ... OT_GRT_RESID_MAX=... -w` line of run_kit_kv.sh).

### #100 macro pin contact: REQUEST-CHANGES
Failing evidence: mutating the SOURCE with the PR's own tests (test_macro_pin_contact, test_signoff_short_scan, test_odb_short_scan_pins, test_suspect_rects) all stay green for:
- `p["hit"] = True` -> `False` (no pin can ever be touched; every connected pin would read open)
- the rectangle overlap test replaced by `True`; the layer match removed
- `touch[0] = contacts.get(nm)` -> `None` (the whole streaming collection disabled)
- signal-pin filter / block-master filter in macro_contacts removed
- `noc` dropped from the --fail-exit expression; `noc and "macro_pin: ..."` dropped from signoff.short_scan_result (the record verdict!); `rule == 1` dropped from the cached-scan reuse rule; macro_pin_contact dropped from both record copies.
Only judge_contacts() is exercised, with hand-set `hit` flags; the 9 tests agree with the judge, not with the scanner. The author's two real-database runs (45,320 pin connections, 0 opens) are the only evidence for the collection path and are not reproducible from the repo; the author's own comment states the abutment-connected class is unrefuted and says it should not gate stage 1 on an abutted die. Request: (1) a fixture-DB or fake-odb test driving macro_contacts + put() that goes red when hit-marking is broken, (2) a test that short_scan_result turns FAIL on open_no_contact and that a cached scan lacking the rule is not reused, (3) either the abutment measurement the author proposed or the check shipped report-only. If merged as is, a sign-off re-scan can flip real units on an unmeasured false-positive class.
Environment: test_odb_short_scan.py::test_detailed_route_ends_before_neardrc fails in my sparse copy and on main alike (missing eco2 file), unrelated.

### #103 AGENTS.md
Changes line 71 only. It now says finished work is pushed as a PR and "A lane never merges its own PR"; merge is COORD's step; the -X ours/theirs prohibition is kept verbatim but re-addressed to whoever (COORD) merges. It grants no new authority and removes the contradictory authority. Residual: docs/coordination/coord_state_2026-10-24/BRIEFING.md:32 still quotes the old "merge finished work at once" (historical snapshot, not binding); "Delete the worktree after the merge" is now ambiguous for lanes (they must keep it until COORD merges).

### #104 residual ceiling
- 76 passed, 2 skipped, 1 failed: the failure (test_launch_queues_the_new_client_then_stops_the_old_unit) fails identically on origin/main, as the PR states.
- 11/11 red: KV runner back to 5000; early-out repair removed; repair compare; S1_ENV_DEFAULTS value; LAYOUT_RENDER default; note append; print; log write; CONFIG_WINS emptied; env-over-config for the key restored in two spellings.
- Semantics checked in config_values: env 5000 + empty config still clamps to FINAL_OVF-1 = 999; a lane's config.mk 2000 now beats a driver 5000 (was 3999) and also beats a driver 999 by design; the OVERFLOW-STOP clamp still applies on top.

### #106 foreign-guard scope: REQUEST-CHANGES
Reproduction (my probe /home/ubuntu/.claude/jobs/7fb75b18/tmp/review-C/probe106.py, run against both trees; kit = the repo's own _chained_kit with a run-time-writing .tcl): a hand fix with no suffix, mode 644, no shebang, containing the OT_S1 guard, reached by `foreach f [glob /work/fixes/*] { source $f }` -> main refuses (fixes/reseat), PR head launches (refused=False). Same for `foreach f [glob /work/*.fix] { eval [read [open $f]] }` with a file a.fix. Static and variable names still refuse. Rule 5 admits a file only if a reached code line names it as a token; a glob or eval-read of a directory names nothing. Request: when a reached line globs or reads a directory, admit that directory's text files (old behaviour) and keep the narrowing for kits with only static names; add the two kits above as tests. The motivating false refusal (EVIDENCE_ONLY prose) is correctly fixed and the 188 suite tests pass.
Mutations: red 7/13. Inert: the code_lines() vs raw lines tokenisation in code_names, the two path-suffix variants, the `outside` source contribution to `named`, and both receipt fields (`scanned` is never asserted in stage1_fast.jsonl). The "THE VACUOUS-CHECK RULE" receipt is therefore claimed but unpinned.

### #117 Python floor
- 11 tests pass on 3.10.12 and on 3.12.13. Mutations red 6/7; the only inert one is the "tracked but readable from neither working tree nor HEAD" branch.
- On 3.12 my copy parses 8,609 tracked-file copies under tools and physical with 0 problems; on 3.10 the same sweep fails and names gen_core_kit_hbm.py, kv_core_rtl.py, coretap_mean.py, latency_consumers.py, test_dly_spread.py, test_stage_lfcs_netlist.py (more files in the full tree; the PR names 10): the evidence is real.
- Nothing installs the package outside ci.yml (git grep for `pip install -e`), so the new requires-python >=3.12 breaks no host script. Hub is 3.10.12, intel2 3.14.4; hosts on 3.10 still cannot import those 10 files, the PR documents rather than fixes that. In CI nothing changes (Actions disabled, last run 2026-09-30); the guard runs only by hand or ot-push-main.

### #118 UNMEASURED
- 78 passed (test_cong_class, test_cong_macros_unknown, test_grt_overflow_abort; needs tools/fleet in the tree).
- 11/12 red: guard 1, guard 2, cong_stale exemption, per-direction cap constant, capped_hv in `capped`, per-direction counter, shares flag, bins fallback, fix=measure, total_source for the decision, total default. Inert: total_source naming the final GRT table (cosmetic).
- Narrower than the first claim, as the lane says: a fresh stop always carries the stop's own total, so the protection is for the re-read/None path and for records whose total contradicts their report.
- Uncommitted edits to failfast_rules.py and test_cong_class.py exist in the live review-pr3 worktree (another lane); not mine, not touched. #104 and #118 both edit failfast_rules.py and merge cleanly.

### #120 drop_unswept: REQUEST-CHANGES (small)
Counting check, run read-only on intel2 against copies of the live ledgers (agidock_archive_index.json 08:35, release_tree_plan_cache.json 08:40, tier_record_cache, coord/lanes top-level files plus pinsweep results and stage2_timing; COUNT_COORD_ALLOW_NONHUB=1 because the tree is a copy; python3 3.14.4), main vs head:
- routed records 2077 -> 2085 (+8); routed+drc 1726 -> 1734 (+8); routed+timing 1402 -> 1408 (+6); signed-off 1371 -> 1371 (0). 105 -> 21 "no pin-pair scan" (84 recovered, matching the body). 2,546 distinct records compared: no record lost any flag.
- Records that flip to routed: ot_s81_bfwing__t1, ot_qwen_tp8_pv_join_t, ot_qwen_tp8_pv_join_t__v5ebb1b850396, kv3_io_ft, kv3_io_ft_v1, ot_s81sl_leaf__t11, dp_sle_su_l0__cl7a55c676, ot_s81hd_ctl_nstrip. At (die, element) level routed units +2 (dp_sle_su_l0__cl7a55c676, ot_qwen_tp8_pv_join_t__v5ebb1b850396), signed-off units 0.
- The body says the fix changes the count for exactly 3 KV units (kv3_pv_v4, kv3_pv_v5e, kv3_pv_v6ne). Today those three still do not count: they move from "no pin-pair scan" to "outline of this database not read". So 75 recovered records drop into the outline gate, and the stated count change is wrong.
- 811 routed / 412 signed (type level) not recomputed; I did not run count_hourly.
Tests: 28 pass. Inert mutations: removing the `checks.short_scan` place from the loop (a stage-1 record, whose full scan sits under checks, would be dropped) and removing `verdict == "PASS"` (a FAIL scan with block_pin_shapes>0 would be accepted as evidence). Both are covered by the live run (no loss) but not by a test. Request: two tests (stage-1 layout still accepted; FAIL scan not accepted) and a corrected count claim.

### #127 re-head ledger
Live-file transform on a copy of intel2 NEXT-ITERATION.tsv (107 lines, header 9, rows {9:14, 11:92}): after, 107 lines, all rows 11 fields, 14 padded, 0 wider, every original row a prefix of its new row. 7 tests pass; 8/9 red (the migration log line is inert). No tool in tools/ reads the tsv by position (git grep). A pre-existing race remains: the writer is read-then-write_text of the whole file.

### #132 die_pads unchecked
- 49 passed. Red 15/17. Inert: `pad_bad = die_pads_bad(dp)` wiring in odb_short_scan.main() (reverting to the old inline condition keeps every test green) and the DIE-PADS-UNCHECKED print. The two signoff gates (record verdict, reservation_geometry) are each pinned, including the absent-vs-zero case.
- No retroactive effect: stored verdicts are not re-evaluated. The census shows 3 vacuous-reads-as-clean records; dsdv_svc_sx_hrow (s81; 4 records in my ledger copy, 2 of them signed-off) keeps its PASS until re-scanned, because prior_geometry_results is not changed here (compare #100, which bumps its reuse key). Say so if COORD expects the fix to revoke it.
- Conflicts textually with #100.

### #136 landing check tests
Source is byte-identical to main (cmp). test_staged_klayout_tech_has_no_unparsable_map fails in my sparse copy and on main alike (missing staged file). Mutations: patch pass firing on every op, a 10 um blob, a 1-unit widening, a 30-unit widening, and port_metal no longer reading patches: all red. Inert: the parent-side `wire_patches` feed in main() (chk.feed loop at line 260; its absence only causes false opens, never a false pass) and POINT_EXT decoding. The claim that dbWirePathItr drops RECT patches was measured by the author on 7 real databases with OpenROAD 26Q3; I did not re-run it (UNVERIFIED), the fixture merely encodes it.

## Housekeeping
- Temporary intel2 data copy: ~/review-C-scratch (529 MB) read-only copies; removed after the report. Report location: intel2 ~/coord/lanes/posts/PR-REVIEW-C-1216.md.
- Honest limits: I did not run any PR under CPython 3.12 except #117 (pytest not installed there; unittest used). Test suites ran in sparse copies, so a few environment-dependent tests are absent or fail identically on main (listed per PR).
