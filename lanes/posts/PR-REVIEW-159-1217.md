# PR-REVIEW-159-1217: independent review of PR #159 and sibling PR #161 (REVIEW-159, Sonnet)

Read-only. Nothing merged, pushed or commented. Heads verified with gh: #159 a3a279a687247e56236d38e523e7584ac8a2ba6d (claude/s81-core-pins-committed-1217, base a315866a827, mergeable, only check GitGuardian green); #161 317dcdcdc111bc2c7ee8f6f459648965bc8a3427 (claude/s81-bksel-pins-1217, base b1d7598e698 = current origin/main, mergeable).

Method: the whole repo archive is 32 GB+ (aborted), so I extracted only `git archive` subtrees (tools/fleet, tools/die_plan/signoff_profile.py, physical/die_plan/s81/inputs, the committed plan .gz, the 4 other plan-named pins files, and plan .gz files of the other dies) from refs/review159, refs/review161 and origin/main into /home/ubuntu/.claude/jobs/7fb75b18/tmp/review-159/{pr,pr161,main}. Python 3.12 venv, `python -I`, sys.dont_write_bytecode. No cache write: I never called refresh(); I imported release_tree_plan and called only pick_plan_dir / plan_designs / credit_designs / pin_compare on extracted trees (plan_designs only reads; no CACHE path touched). Mutations ran on copies (mut/, mut161/). Hub reads: sha256sum and signed-store read_manifest (read-only) via intel2; scratch /tmp/r159hub on intel2 holds two small helper scripts (not repo state).

## VERDICT

- **#159: APPROVE** (with two non-blocking notes: N1 six of the ten files are not guarded by the strict check, N2 strict can turn a future plan regeneration into a plan error).
- **#161: APPROVE** (load-bearing claim verified against the real signed records; weak spot: the manifest guard has no coverage of unlisted files; non-blocking).

Both are independent (no overlapping files). Together they make the 124-file hub core_pins set complete: 114 committed on main + 10 from #159 = the 124 in the #161 manifest.

## #159

### (1) File content and diff
- Diff = 12 files: the 10 pins files (pure additions), tools/fleet/release_tree_plan.py (+19 -2), tools/fleet/test_release_tree_committed_pins.py (+114). Nothing else.
- sha256 of all 10 files in the PR tree equals the hub copies in /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203/physical/die_plan/s81/inputs/core_pins/ (10/10 OK via sha256sum -c). All 10 parse as JSON.
- Hub source plan sha: sha256 of plan_s81_formG2g_nonsvc_1203.json = 33aebeb712b43bdd... (matches the _por_33aebeb712b4 name; the committed .gz is the compressed form of it).
- Size: 1,028,025 bytes total (1.03 MB), not ~700 KB; 94k added lines in the PR page, all JSON; 4 attn files 16,892 lines each. Mostly review noise; repo growth is small against a 32 GB tree.

### (2) Before / after design ids (same functions, read-only)
Driver: pick_plan_dir(root, src, 's81', ()) then plan_designs(P, root/physical/die_plan/s81, strict=COMMITTED_POR_RE.search(src)), on origin/main release_tree_plan.py (b1d7598e698) vs PR head, same plan .gz.
- main: pick_plan_dir -> ('s81', ()); 72 designs; 4 `file-` ids: file-e50be749f750, file-9533b764b5f1, file-f26bdfaf7e18, file-e63b55546e4b (all ot_hdc_v41x_attn_tr_x#60.48x259.2/...).
- PR: 72 designs; 0 `file-` ids; the four ids 68272e2badc5bb26, 8ef509b60c09476d, b90986717a7052f0, d823c1b1a6d103cd are back. Claim reproduced. The hub COUNT-AUDIT-P0-1217.md lists the same four 16-hex ids (68272e2badc5bb26 for xoff16), so the restored ids are the ones the signed records carry.
- Only diff between origin/main and PR in release_tree_plan.py is the PR's change (26 diff lines).

### (3) Complete set of pins files the plan names that are not in git
The plan names 74 distinct pins_file paths. On main, 14 do not resolve in the extracted tree: the 10 prov1119 files plus cores/h2/ot_s81_mu72_lnland{,_nst}/pins.json and h2_2249/coll_{e,w}/plan_pins.json; I checked those 4 with git ls-tree: they ARE tracked on both main and PR head (my first extraction just omitted them). On the PR head after adding them: 0 of 74 missing. So the complete missing set was exactly the 10 and #159 closes it. (Hard-core pins_file only; the plan's other file references, e.g. results/ tables, are not in scope of plan_designs and were not enumerated: unverified.)

### (4) Strict guard mutation checks (14 done)
Mutated on a scratch copy with inputs/core_pins/prov1119_..._xoff0.json removed (or each file removed):
- Remove each of the 10 files in turn (strict on, as refresh does): the four ot_hdc_v41x_attn_tr_x files each raise UnreadablePinsError (4 designs of the module). The other SIX (smc, smd_fold2, sml_fold2, smr, svc_idx_hslice_fp, svc_merge_h4) raise nothing and keep 72 designs, 0 file- ids: single-design modules, id is the module name. Note N1: removing them silently turns the design's pins_sha into `file:<path>` and its pin rows into None, which degrades pin_compare/credit for those modules (credit falls back to "outline only" for one-design modules, per credit_designs line ~1845), and strict does not see it. The presence test (below) does catch their removal, so the net protection is OK; only the runtime guard is narrower than the PR text suggests.
- `if False and strict ...` -> silent again (file-e50be749f750 reappears). Red expected, observed: guard live.
- `nmod[m] > 9` -> silent again. `ps.startswith('xfile:')` -> silent again. raise replaced by a no-op -> silent again.
- COMMITTED_POR_RE `_por_` broken -> regex no longer matches the S81 src (strict flag False), so refresh would be silent again. The regex is case-sensitive, 12 lowercase hex, end-anchored: x_por_<12hex>.json[.gz] and x_launch_<12hex>.json[.gz] match; uppercase hex, a trailing .bak, plan_c.json, plan_qc99_s27.json, hbm die_plan.json.gz do not.
- Changing the default strict=False to True in plan_designs: S81 still raises, no other harm in the S81 path.
- NOT effective as a mutation: replacing `strict=bool(COMMITTED_POR_RE.search(src))` at the refresh call site with `strict=False` is not caught by my driver (the driver computes strict itself). The PR's own test for that line is a source-string check (`'strict=bool(COMMITTED_POR_RE.search(src))' in inspect.getsource(R.refresh)`): it fails if that exact text is edited but is not behavioural; a rewrite with equivalent logic would false-fail and a deletion of the kwarg would be caught. I did not run refresh(): refresh integration is unverified.
- Tests: the new test file on a tree with a pins file removed: test_every_pins_file_the_committed_s81_plan_names_is_in_the_tree and test_the_four_hdc_cores_keep_the_ids_their_signed_records_carry fail (2 failed, 5 passed). The presence test is the guard for all 10 files.
- Weak assertion: test_the_loud_failure_is_only_for_committed_por_artefacts asserts `len(D) == 1 or all('file-' in k ...)`, which is almost vacuous for the non-strict default. Cosmetic.

Where is UnreadablePinsError swallowed? In refresh, plan_designs(...) is inside the per-plan `try:` at ~line 2087; `except Exception as e` -> `errs.append('plan %s: %s' % (d, e)); ent['error'] = str(e)`. So yes, the exception is caught by design: the entry lacks 'designs'/'signed_designs', res['errors'] gets 'plan <label>: plan_designs: ...' and ent['error'] is published in the plan row (error=). Tally behaviour (from reading the code, not run): merge_with_cache (~line 2316-2335) replaces an errored plan entry that has no g0c_clean with the previous cache entry for that plan (stale_since set), so the count freezes at the last good value, tagged stale, with the error in errors; it does not publish a lower count. With no previous good entry (first run, cache lost) design_counts() returns {} and module counts stand. Surfacing this to a human relies on res['errors'] / the plan row's error field / the #156 COUNT-AUDIT guard: not independently verified that the dashboard shows it.

### (5) Other three committed plans
Ran plan_designs with a stand-in reader (existing-in-git => unique pin table; missing => FileNotFoundError, same fallback path) against the PR tree listings, for both the pinned fallback plan and the committed por/launch artefact of each die, under both candidate plan dirs pick_plan_dir could choose:
- qwen_compute (plan_qc99_s27.json 31 designs; por_7180415f8a94 69 designs), qwen_kvsys (plan_c.json 34; REFLOOR-KV_launch_5974a7f6a577 84), s81_head (source_plan.json.gz 4; source_plan_por_24ed59fea755 5): under the pinned plan dir 0 `file-` ids and strict does not raise. Ids are module-name based because every module with unreadable tables has one design. pick_plan_dir keeps the pinned dir for all three (resolved pins files: pinned 34/42/11 vs own 2/8/2). So no id changes.
- Caveat: the por/launch artefacts of all three dies match COMMITTED_POR_RE too, so strict applies to them whenever the wave resolves to them. If pick_plan_dir ever chose the die's own dir for qwen_kvsys REFLOOR-KV_launch_5974a7f6a577, the same code gives 4 file- ids and strict raises (4 modules, e.g. kv3_head_eighth_e2 with 2 designs). Today not the case.
- A hub-side regeneration of those plans could change ids silently if it (a) splits a module into several designs (adds a second outline/pins table for a module whose table is not committed) and (b) lands as a NON-por/launch file name (e.g. plan_c.json, plan_qc99_s27.json, or a plan without the _por_/_launch_ suffix), where strict is off: the id then becomes file-<name hash> with no error. Under a por/launch name it would fail loudly (N2: that failure freezes the plan at the last cached count, see above). Wave repointing to any non-matching name for S81 itself (e.g. a new `plan_s81_formG2h_...json.gz` without `_por_`) would silently disarm the guard; the presence test then only covers the plan named in the test (S81_SRC is hard-coded to 33aebeb712b4).

### (6) Tests
test_release_tree*.py (18 files) in the slim extraction: origin/main: 124 passed, 2 skipped. PR #159: 131 passed, 2 skipped (+7 new tests, no new failures). Same on both: no baseline failures in this subset. Not run: the rest of tools/fleet tests, CI full suite (only GitGuardian ran on the PR).

### #159 merge risks
- 1.03 MB of JSON (10 files), review noise only; no binary.
- Stale-by-construction: these tables are prov1119 inputs; if the hub later regenerates them, git silently stays on the old copy (see #161 for the same class and its manifest).
- PR is based on a315866a827; origin/main is at b1d7598e698 (orphan_runs PR #153); no file overlap, I did not test a merge commit but the touched paths are disjoint.

## #161

### (1) Replacement file and manifest
- dsdv_bksel_q.json in the PR: 148,759 B, sha256 bd1dc957cfafa5bb89f57a4f027746566312986673b35dcbb890dd097dac809b = hub copy (sha256sum on intel2). pins_sha 385e2bd12cb52b63, 1803 pins; main's copy is pins_sha 7cb52bf9eda31884 (120,183 B).
- Manifest physical/die_plan/s81/inputs/core_pins.sha256: 124 hash lines, 1 comment. Compared with sha256sum *.json on the hub dir (124 top-level .json; the hub dir also holds subdirs nrev_1113/ and rfc_1103/): manifest == hub, exactly.
- The other 113 committed top-level files: all 114 committed *.json in the PR tree equal the hub copies (0 differ; the single replaced file now equals too). The 10 not committed are exactly #159's files. nrev_1113/ and rfc_1103/ are committed subdirs; the plan names 1 pins_file in a subdir of core_pins; the manifest/test only look at top-level *.json, so subdir files are unguarded (minor, same class as the unlisted-file gap below).

### (2) pin_compare claim
Reproduced: old table vs new table pin_compare = match 1204, convention 0, moved 599, extra 0, missing 0 (total 1803 = 1204 + 599). Matches the audit's "1/1803 moved ... same pin other convention 598".

### (3) Load-bearing claim: do the signed records equal the 11-17 table? YES (read, not assumed)
Read the hub signed-store (read_manifest, intel2 ~/coord/signed-store) entries for dsdv_bksel_q: 3 entries whose origin names it (3a374028043f fable-fix-bksel/fx6 eco3/i1, 3d28aa7c533f s81-bksel-r7 one_hold_pad, e17dcff8c3be nomcap-1118 resign kl_dsdv_bksel_q_vC; the audit's other records are aliases of these). Each carries a stored routed_def pin table of 1803 rows, outline 648000x648000 nm = plan outline.
- vs the 10-23 table on main: pin_compare match 1204 / moved 599, pins_equiv False; credit_designs credits nothing, 'pins match no plan design: 1/1803 pins: moved pin 1 e.g. ck [M5,...]' identical to the live counter's message.
- vs the 11-17 table in PR #161: match 1803, moved 0, extra 0, missing 0, pins_equiv True for all 3; credit_designs signs dsdv_bksel_q (3 refs) with 0 unmatched.
So the PR fixes the plan side, with the real record tables. Of the five signed records in the audit, I read three store entries (the other aliases sit under the same store entries; the second distinct-host copies were not separately read: unverified).

### (4) Mutations (9) on a scratch copy of the PR tree, test_release_tree_core_pins_match_wave.py (3 pass + 1 skipped at baseline)
- M1 revert dsdv_bksel_q.json to main's 10-23 copy: 2 fail (equals-wave-copy and is_the_1117_repin). Good.
- M2 append a byte to dsdv_bk_g.json: 1 fails. Good.
- M3 break a manifest hash digit: 1 fails. Good.
- M9 raise the manifest-size floor: 1 fails (floor works).
- M4 delete dsdv_bk_g's manifest line (file intact): green (a removed manifest line is silently accepted). M4b delete the manifest line AND modify the file: green.
- M5 add a NEW unlisted file in core_pins/: green.
- M8 comment out a manifest line: green.
- M6 OT_WAVE_PINS_DIR set to a wave dir where dsdv_bk_g.json differs: 1 fails (guard live); M7 dropping that comparison with the same env: green (so the branch is the only thing making M6 red). Without the env var the test is SKIPPED (CI has no wave dir), so in CI the manifest is the only protection.
- How new unlisted files are caught: they are not. The test checks only files that are both present in the tree and named in the manifest; a new file, a deleted manifest line, a modified file together with its edited manifest line (self-attested), or a subdir file all pass. The manifest cannot say "the wave moved again" either: it is a snapshot of the hub dir at 12-17 and nothing ties it to the plan sha. Also test_dsdv_bksel_q_is_the_1117_repin hard-codes size 148759, so a legitimate later re-pin needs a test edit. These are limits, not defects for this PR (the PR's scope is the one file plus a snapshot check); the durable guard is the byte comparison against a wave dir, which should be run by whoever syncs from the hub (e.g. in the counter's refresh, OT_WAVE_PINS_DIR set to the wave source dir).

### (5) Tests
tools/fleet test_release_tree*.py on the #161 extraction: 127 passed, 3 skipped (main 124 passed, 2 skipped): +3 passed, +1 skipped (the env-gated test); no failures. The manifest tolerates the 10 files not yet committed, so #161 is mergeable before or after #159.

### #161 merge risks
- One 148 KB JSON rewritten: git shows ~10.8k lines changed (pretty-printed JSON), noise only.
- Not a code change; nothing in the counter reads the manifest, so it is purely a test fixture.
- Order independent of #159; combined end state = 124/124 equal to the hub dir.

## Open / unverified
- refresh() end-to-end (no cache write allowed): the strict flag at the call site and the stale-carry behaviour on error are from reading the code, not from a run.
- Dashboard visibility of 'plan X: ...' errors, and the #156 guard's behaviour: not checked.
- Only 3 of the 5 signed-record references for dsdv_bksel_q were read directly from the store.
- Other tools/fleet tests and the repo's full CI.
