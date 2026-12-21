# TOOLFIX-PR 12-21
PR A #579 (toolfix-a-1221): stage-1 record tier: bound PASS-WITH-DIE-OBLIGATION -> ROUTED via auto_export.routed_tier_pass (no copied logic), unbound stays NOT-ROUTED, stage1_scan_died no longer retries it.
 Mutations (all RED): exact-PASS rule; died-set without the verdict; binding check always True.
PR B #580 (toolfix-b-1221): tools/die_plan/m11_exception.py (not tools/autopilot) --launch-host reads the ot-run record on the launch host; record sha256[:12] printed; hub-only without the flag.
 Mutations (all RED): kit-name check dropped; --launch-host ignored; sha prefix emptied.
Not merged; review and merge are COORD's.

## Round 2 (review fixes), 12-21
Note: another author (Codex) pushed parallel fixes to both branches while I worked; I merged them (no force-push) and added only what was still missing.
#579 head bb791789219f: the shared predicate is now routed_tier_check.py (Codex), staged in kits; added: unavailable/failed bound check is NOT-ROUTED with reason "bound-check unavailable: ..." plus stderr line (was silent False); tests: loud failure, verdict gate (FAIL verdict says nothing about unavailable), only die verdict reaches predicate. Mutations RED: verdict gate removed, loud failure back to silent, predicate bypass, reason dropped, wrong module name, fresh_die dropped.
 B2 (record_meta PG_RULED): affects the TALLY (power evidence NO-EVIDENCE for a bound verdict except sha f948c5ee), not the stage-1 tier, export or retry. Not changed: record_meta is stdlib-only on the archive host and a bound-evidence clause there would copy the binding logic and change what counts; needs a COORD count ruling.
#580 head e80aad092661: (Codex) fixed absolute status dir, record host identity; added: LAUNCH_HOSTS allow-list (intel2, hub hostname, intel3, epyc7-14), localhost/loopback/own non-fleet name/any other refused before contact, docs updated; tests for refusal (7 hosts, never contacted), injected launch reader used and host-matched. Mutations RED: allow-list off, intel3 dropped, own-host-local branch, injected reader ignored, reader host check off. New rows carry "record sha256 <12hex>" also without the flag (CANCEL-DESIGN-FAIL rows too).

## Round 3 (new PRs from main, 12-21)
A2 PR #589 head 65fdb619a687 (toolfix-a2-1221): loud failure + routed_tier_check.py mandatory early SIGNOFF_BUNDLE member (kit_resume cuts the tuple at first ")", so it must be early) + running kit tolerant + heal tests. F1 file not on this branch.
B2 PR #590 head 58ba49f98171 (toolfix-b2-1221): LAUNCH_HOSTS allow-list without epyc11/12 (terminated), refusal before contact, docs, tests. Not merged.

PR D #599 (toolfix-d-1221 193d54c566ff): tests for inert guards #431 #427 #414 #452 #428 (test-only; mutations in the PR text).

PR E #600 (toolfix-e-1221 32f52969f34d): export archives constraint.sdc/sdc_lint.json/config.mk/kit_plan.json/kit_env_provenance.json, loud fail when a live kit lacks any (default; OT_EXPORT_KIT_BINDING=0 relaxes; count risk named in PR).
PR F #601 (toolfix-f-1221 4cd04c57381d): DIE-FIT.tsv in PUBLISH_INPUTS and REQUIRED_LEDGERS; RELEASE-HISTORY not done (not small).
PR E #600 re-head b01615b5a40d (default LISTING + KIT-BINDING log line; strict opt-in OT_EXPORT_KIT_BINDING=1; env-var test patches reverted).
PR D #599 re-head f3c055bbe1ac (nits N1-N4); PR G (tests, 42f58a8bbb35) see below.
PR F #601 re-head 0c00a4ba6b73 (optional ledger kept); PR G #602 42f58a8bbb35; PR D #599 f3c055bbe1ac.
PR E #600 re-head e2375dfc003a (F1-F5: plan rtx bulk + manifest, hub-side strict, best-effort pull, logs). PR F #601 0c00a4ba6b73 (optional ledger). PR G #602 42f58a8bbb35. PR D #599 f3c055bbe1ac.
PR G #602 re-head da23bf8ae0cc; PR F #601 re-head d6ffef0e960c.
PR E #600 re-head 765392425074 (N1 regression fixed, N3 exact deferral, N4 e2e tests, N5, N6).
PR H (private-spec bind-out plan check) toolfix-h-1221 18f26cf1681f
PR E #600 head d78397c668c6 (R1 stub, nits, deployment text). PR H #603 head e6239c69a027 (full spec: plan, rt, fail closed, plan waiver).
PR H #603 re-head 009ed7ffdae3 (cut back: plan check only via bind_plan_refusal, local fail closed, rt warn, no waiver, smoke+autoloop shapes tested).
PR I (follow-up to #603) toolfix-i-1221 b120d4439387
PR J (rt note nits of #604) toolfix-j-1221 95e5ff785221
PR J #605 re-head 449b2225c7a7 (note unable to raise).
