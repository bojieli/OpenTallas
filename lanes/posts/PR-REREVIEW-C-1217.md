# PR-REREVIEW-C 12-16/17 (lane RE-REVIEW-C, Sonnet reviewer; nothing merged, pushed or commented)

Method: each head exported with `git archive` from the exact sha (tools/die_plan, tools/autopilot, tools/fleet, physical/common_flow, plus tools/explorer for #120; ~224 MB per tree) into /home/ubuntu/.claude/jobs/7fb75b18/tmp/rereview-C/{main,p100,p106,p120,p145} (never the live worktree). Python 3.12.13 venv (review-A/v312). Mutations: hard-link copy of the tree, one source edit, pytest exit code decides (scripts in rereview-C-scripts/mut.py). Heads checked at start, none moved: #100 6bd1192a40b81bb72a1221bd7b5d80175f444987, #106 93a147bf6dcf426ac3665f410f745094f6899f89, #120 8b36b68842ea1c515ead7e4988a4dc1bd82e15f4, #145 469f18c4b3d41632be924c542ed4bcfe29b3c614. "main" = origin/main 54470e3aba9884887da9ef3aa407bbb21fca7c11 (contains #132). Sizes examined: diffs 660 / 540 / 143 / 193 lines.

## Verdict table

| PR | head | VERDICT | reason |
|---|---|---|---|
| #100 | 6bd1192a40b8 | REQUEST-CHANGES | the test gap is fixed (27 of 29 source mutations red) but (1) the check still FAILs abutted dies although the abutment class is unmeasured: the first review's request 3 (measure, or ship report-only) is not met, repro below; (2) GitHub says CONFLICTING/DIRTY against main (#132 landed; base is c55b0448); (3) two fixture-blind lines (place_rect, via offsets) |
| #106 | 93a147bf6dcf | REQUEST-CHANGES | the two reviewed repros are fixed, but the same false-negative class survives when the directory is held in a variable: `set d /work/fixes; foreach f [glob $d/*] {source $f}` is refused on main and launches on this head |
| #120 | 8b36b68842ea | APPROVE | both inert guards now pinned, body count claim corrected, live re-run reproduces the corrected numbers; 206 tests pass |
| #145 | 469f18c4b3d4 | APPROVE | 11/11 source mutations red; single reuse site; note: merges with #100 only after a 2-fixture reconciliation (below) |

## The two "author-reported" environment failures: verified on a clean main, not trusted
- Clean `main` archive (54470e3), `test_stage2_close.py` + `autopilot/test_stage1_resume.py`: 5 failed, 102 passed, 3 skipped. The 4 failing queue tests (test_queue_yields_while_stage1_waits_for_memory, test_at_most_two_stage2_jobs_per_host, test_queue_releases_duplicate_and_observes_completion_while_waiting, test_reserved_slot_runs_one_stage2_job_while_stage1_waits) exit 4 because stage2_queue.sh:141 gives a kit up when `df` of the kit is >= OT_STAGE2_DISK_PCT (default 85) and this host's volume is 99% full. Proof: with only that default mutated 85 -> 101 on main, test_stage2_close.py is 88 passed, 0 failed.
- `test_stage1_resume.py::test_launch_queues_the_new_client_then_stops_the_old_unit` fails identically on main and on the #106 head: ssh_ok() (stage1_resume.py:297) shells out to `ssh <node> true` and the first recorded call is `('stop','true')` on this host. Host-dependent, not caused by any of the four PRs.
- On #145 the same 4 queue tests are the only failures (4 failed, 213 passed). On #100 the broad set (12 files, 271 tests) gives 10 failed, 261 passed; the identical 10 (4 queue + 6 in test_signoff.py) fail on the #100 merge base c55b0448 (10 failed, 232 passed): no failure is introduced by #100.

## #100 macro pin contact: REQUEST-CHANGES

Earlier findings, one by one:
- "10 of 12 mutations inert": FIXED. New test_macro_pin_contact_scan.py drives the real load_odb() over a fake odb, main() --fail-exit, short_scan_result() and prior_geometry_results(). I re-ran my own mutation set (29 distinct source edits; 2 anchors were wrong and re-run): 27 red. Red: hit flag, overlap test -> True, layer match, all four edge comparisons, touch[0] disabled, cwired.add, signal filter, block-master filter (macro_contacts occurrence), noc in --fail-exit, unrouted skip in judge, inverted hit test, via branch, net-None guard, limit in result, limit print, NO-CONTACT print, connected_pins, mark call in put(), record-verdict term, both record copies, reuse `rule == 1` dropped and changed. INERT (green): `place_rect` replaced by identity (fixture instance sits at origin 0, R0), and the via x0/y0 offsets dropped (fixture via layers have equal boxes, offsets are 0). Both are the placement/translation code of the real scan; breaking them reads every pin open (loud, not silent), so I class it minor.
- Reuse key: FIXED and tested (rule absent, other rule, current rule).
- Abutted-die limit: NOT RESOLVED. The PR documents it (CONTACT_LIMIT, in the record and in the FAIL reason) but the check still gates: signoff.short_scan_result turns FAIL and --fail-exit exits 1. Failing repro (rereview-C-scripts/abut100.py, run against the head with the PR's own fake-odb helpers): three block macros on one wired net, A and B pin metal abutting (no wire needed), C reached by the wire -> `connected_pins 3 checked 3 open_no_contact 2 ['A','B']`, `record verdict: FAIL | macro_pin: 2 routed connection(s) have no wire on the pin's own metal (open; LIMIT: unmeasured on abutted dies ...)`. The programme has abutted dies (S81 columns, memory "abutted type counts when tiles signed"), and the author's two databases are not shown to contain the construct (45,320 pin connections, 0 opens, `checked == connected_pins` on wall/t22). Request: ship the open_no_contact verdict report-only (leave `noc` out of the --fail-exit expression and out of the `bad` chain, keep it in the record and the log) until the abutment count is run, or run that count and put the number in the PR.
- Merge state: `gh pr view 100`: CONFLICTING / DIRTY. Textual conflicts with main (#132) in odb_short_scan.py (die_pads tail of main()) and signoff.py (three places: pad_bad chain, both record copies). It needs a rebase on 54470e3.

## #106 foreign-guard scope: REQUEST-CHANGES
Earlier findings:
- Glob / eval-read false negative: FIXED for literal directories. Original probe (review-C/probe106.py), main vs head: glob_sources_extensionless_fix, eval_read_dir, computed_name, named_no_suffix all `refused=True` on both.
- Receipt not pinned: FIXED (scanned in unguard and check receipts, SCANNED print lines, size inventory: all red when removed).
- Mutations: 32 source mutations, 27 red. Inert: `fn in named` term of _admitted; the bare-wildcard-on-a-listing-line variant of code_globs (`lists or`); the `./` strip in _kit_relative; the scope labels "named-text" and "outside" (the receipt's scope field is never asserted for those two). Minor.
New failing repro (rereview-C-scripts/probe106b.py, kit built with the repo's own `_chained_kit`, hand fix `fixes/reseat` extensionless, mode 644, run-time-writing .tcl): 

| kit line | main | #106 head |
|---|---|---|
| `set d /work/fixes` / `foreach f [glob $d/*] { source $f }` | refused | **launches (refused=False)** |
| `source /work/fixes/${n}_fix` (file fixes/a_fix, name computed) | refused | launches |
| `source [file join /work fixes ${n}z]` (file fixes/az) | refused | launches |
| `glob -directory /work/fixes *` ; `glob fixes/*` | refused | refused |
| `# see /work/notes/*` + file notes/EVIDENCE_ONLY | refused | not refused (the intended fix) |

The first row is the same class the first review reported (a reached line globs a directory) with the directory spelled through a variable: code_globs drops `$d/*` because the token `/*` is absolute outside /work and `_kit_relative` returns None. The result is a step skipped silently with the baseline reported as the result, the exact failure the guard exists for. Request: when a reached code line globs/lists a directory and no kit-relative directory can be resolved from the line, admit every text file (old behaviour) rather than none; add the `$d/*` kit as a test. Rows 2-3 (computed file names) are the inherent cost of the narrowing: state them in the SCOPE RULE comment or admit the named directory's files when a code line names a directory plus a variable.
Suite: test_stage1_fast.py + test_stage1_resume.py: 225 passed, 1 failed (the host-dependent ssh test, same on main), 3 skipped.

## #120 drop_unswept: APPROVE (head 8b36b68842ea1c515ead7e4988a4dc1bd82e15f4)
- The 13-suite set named in the body: 206 passed (reproduced). Source mutations: 15, 12 red; both reported inert guards (checks.short_scan place, verdict == PASS) now red, as are sha binding (strict and lenient forms), `> 0`, swept return, candidate guard, isinstance guard, reason, excluded flag, routed_drc flag. Green: swapping the loop order (equivalent by design), the pre-existing `rec if isinstance(rec, dict) else {}`, and the pre-existing `tier=SO if signed_off` branch: none is new behaviour.
- Body: the count claim is withdrawn in a CORRECTION block at the top; the original false "exactly 3 KV units" text remains underneath, flagged as withdrawn. Acceptable.
- Live re-run, read-only, on copies of the live ledgers on intel2 (agidock_archive_index.json, release_tree_plan_cache.json, tier_record_cache, coord/lanes top-level + pinsweep results + stage2_timing; ledger copied this session, python 3.14.4, COUNT_COORD_ALLOW_NONHUB=1), main 54470e3 vs head, 2,554 records compared:

| | main | head | delta |
|---|---|---|---|
| routed records | 2084 | 2092 | +8 |
| routed+DRC records | 1726 | 1734 | +8 |
| routed+timing records | 1402 | 1408 | +6 |
| signed-off records | 1371 | 1371 | 0 |
| "no pin-pair scan" drops | 106 | 21 | -85 |
| "outline of this database not read" | 38 | 114 | +76 |

(die, element) units: routed +2 (qwen_compute dp_sle_su_l0__cl7a55c676, qwen_kvsys ot_qwen_tp8_pv_join_t__v5ebb1b850396), routed+DRC +2, routed+timing +2, signed-off units 643 -> 643 (0); no unit lost any flag. 8 records flip to routed (ot_s81_bfwing__t1, ot_qwen_tp8_pv_join_t, ot_qwen_tp8_pv_join_t__v5ebb1b850396, kv3_io_ft, kv3_io_ft_v1, ot_s81sl_leaf__t11, dp_sle_su_l0__cl7a55c676, ot_s81hd_ctl_nstrip). Against the published 812 routed / 412 signed: signed does not move (0), routed gains at most +2 units. The published numbers are type-level; I did not run count_hourly, so the type-level 812 -> ? is UNVERIFIED (the unit delta is the bound).

## #145 scanner version in the reuse key: APPROVE (head 469f18c4b3d41632be924c542ed4bcfe29b3c614)
- One reuse site (`grep` for the landing-rule reuse and odb_sha256 consumers: signoff.py:3170 only); version written by main() into the report and into both records of short_scan_result that exist (bad and pass; the NOT RUN copies carry no scan); unversioned, other, str and None versions are re-scanned, FAIL too.
- Suite: 213 passed, 4 failed (the 4 disk-guard queue tests, same on main).
- Mutations 11/11 red: scanner writes no version / version 0 / SCANNER_VERSION bumped without the signoff constant (the equality test fires); reuse term dropped; accepts None; accepts >=; accepts str; each record copy dropping the field; signoff constant changed or None.
- Effect when run: every stored short_scan without scanner_version is re-run once at its next sign-off (all existing records). Intended; cost only.
- Throwaway merge with #100 (merge base c55b0448; 3-way by diff3 on the 4 shared files, conflicts resolved by hand in rereview-C/merge): signoff.py reuse line takes both terms, `macro_pin_contact rule == 1 and scanner_version == const`. Suites on the merged tree: 158 passed, 2 failed. The two failures are fixture-only: test_scanner_version_reuse.py::test_a_scan_by_the_current_scanner_is_reused (its cached() record has no macro_pin_contact) and test_macro_pin_contact_scan.py::test_a_scan_with_the_current_contact_rule_is_reused (its record has no scanner_version). With each fixture given the other PR's key, 36 passed. So the two PRs are each green and jointly red until one of them adds the other's key to its fixture; whichever merges second must carry that. (stage2_close fixtures auto-merged to contain both keys; the 4 queue tests excluded as environment.)

## Not verified
- count_hourly type-level 812 / 412 not run. Real OpenROAD scans of any database (the #100 collection path is judged only through the author's fake odb module; no real abutted database examined). No docker. #106 behaviour inside a real kit launch not exercised. #100 re-scan effect on units is not measurable without the unit databases.

## Housekeeping
Temporary: intel2 ~/rereview-C-scratch (374 MB, read-only copies) and /tmp/{rc_x,rc_y}.tgz, /tmp/setup2.sh, /tmp/run_rt2.sh, /tmp/diff_rt.py removed after this report; local trees under /home/ubuntu/.claude/jobs/7fb75b18/tmp/rereview-C (about 1.2 GB) removed after. During setup I wrote a 35 GB tar by mistake (git archive of the whole tree) and filled the volume to 0 MB free for about a minute before deleting it; no other job's files were touched. I also fetched refs/prreview/r120 and r145 into the shared object store (deleted at the end).
