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

## PR K design (R98 Y98, before coding)
Problem: in `pull_unit` the receipt that makes the hub write the AGIdock INDEX row (`reports.append(ok)`) is only SENT at the start of the next unit or the end of the pass, and the bulk copy (hours, `copy_bulk` = one `tar` stream, no resume, 6 h timeout) runs between the append and the send; and once the hub has processed the receipt the unit leaves `pending_rtx.json`, so a killed or failed bulk is never resumed (c1x/t72 orphan). Design: (1) in `pull_unit`, send the receipt (`send_receipts`, under `rcpt_lock`) immediately after the rtx INDEX row and BEFORE the bulk loop; it carries `bulk_left=[files]`. A bulk outcome can never withdraw it (it is already gone); a hub error keeps it queued as today. (2) `copy_bulk` becomes resumable and bounded: each file streams as `tail -c +N` from the source into `<dest>/<f>.rtxpart` (resume at the part's size, sha256 checked against the hub's sha before the rename; a wrong sha deletes the part), with a per-pass budget per unit (`OT_RTX_BULK_BUDGET_S`, default 3 h) and a stall timeout (`OT_RTX_BULK_STALL_S`, default 600 s: no byte for that long kills the ssh); the old 6 h tar timeout is gone. Same name and return value (error text or ''), so stubs still apply. (3) hub `finish()` keeps a receipt's `bulk_left` as `u['bulk_pending']` on the (now `done`) unit and `save_ledger` keeps such units in `pending_rtx.json`; the pull then skips the "already in INDEX" early return for a unit with `bulk_pending`, copies only the missing bulk files (resuming `.rtxpart`), and sends `bulk_done` / `bulk_left` / `bulk_lost` receipts: done clears the pending state, left keeps it (count `bulk_tries`, given up at `OT_RTX_BULK_TRIES`=6 as lost), lost (source gone per `source_missing`) clears it with a log line. DEPLOYMENT ORDER: either order is safe. New pull + old hub: the early receipt just writes the INDEX row sooner (old hub ignores `bulk_*`); no resume. Old pull + new hub: a `bulk_pending` unit stays in pending_rtx.json, the old pull answers "already in rtx INDEX" each pass (hub ignores it for a done unit), nothing is lost. The full effect needs the installed archive-host copy (~/bin/ot-auto-export/auto_export.py, refreshed by cron.sh from rt/current, silently falling back to the installed copy) to run the new code: check `grep -c bulk_pending` on it after promotion. This stacks on #600 (same function): PR base = toolfix-e-1221 until #600 merges.
PR K #606 head cb37a2d9f378 (receipt before bulk, resumable bounded bulk, bulk_pending); stacked on #600.
PR O (#607 follow-up) toolfix-o-1221 d4f47ce93aea; PR K head 1bc8bd84de8a.

## PR P (multi-arm unrouted rows) - #610, branch toolfix-q-1221, head 70ba19664c44
Several bound unrouted arm rows per unit keyed by (unit, kit path, macro_place sha); strike (--kit) and renew per arm; ot_m12_hold.row_key makes the hold decide by the same key. Also T1, N2, N3 (unlimited renewal stated). 66 tests, 19 mutations RED. Not merged; review is COORD's.

- 2026-12-21 COUNT-AUDIT request: lanes/posts/COUNT-AUDIT-TOOLFIX-REQUEST-1221.md (GRT total <= 999 writer check with a 1,000 fixture; signed_on_other_db tally column; publish inputs line; OWNER-M11-UNROUTED arm class).

## PR R (plan gate RESETID) - #611, branch toolfix-r-1221, head 255a53f87afb
plan_gate_pre runs the generator reset-identity solve (shared gen_phys.bound_reset_identity); FAIL on mismatch naming the first changed relay; WARN when no bind OUT. 11 tests, 15 mutations RED. Not merged.

## PLATEAU-ALLOW - #612, branch toolfix-l-1221, head d74b896dc3c7
Per-arm PLATEAU-ALLOW.json honoured for the DRT-PLATEAU rise rule only; ALLOWED row in CANCEL-DESIGN-FAIL; replay uses the same judge. 26 tests, 22 mutations RED. Not merged.

## #606 round 3 - head 3826a6d287fc
R1 (backfill removed, unlink dropped), R2 (pass id on every receipt, bounded seen list, finish() replay test), S3 pull-side progress, test gaps, dead host leaves the group, absent-dir leak, PR text rewritten. 17 new mutations RED plus the round-2 set RED. Merged with current main; `git diff origin/main --stat` lists the three files only.

## 12-21 later
- #613 (ot-run --forward-env + warning), head b636ad29fd1f, rebuilt on current main; #611 (RESETID) head 101f15a7c77f rebuilt on current main (diff stat in both bodies).
- #615 (follow-up to #610: M1 supersede/full add never blocked by an unrouted arm; M2 strike --sha; L1 twin token; L2 hold keys only arm rows), head 7d056de43961. 77 tests, 21 mutations (20 RED, 1 equivalent).
- #617 (path_respace / rebank_proposal: empty bit_sites_um is no exact bank), branch toolfix-t-1221. 3 tests, 3 mutations RED.
- #606 round 3 pushed (head 3826a6d287fc): all review items; backfill script removed; bodies rewritten.
- #612 rework in progress (B1-B2, M1-M4).

## #612 round 2 (PLATEAU-ALLOW) - head 155548bc543c, rebuilt on current main (diff: 3 files)
B1 rebuilt; B2 flat/high still cancel after a rise; M1 COORD-issued lanes/PLATEAU-ALLOW-REFS.tsv + safe read; M2 written_at + COORD expiry, clamps; M3 never stops a cancel; M4 own ledger lanes/PLATEAU-ALLOWED.tsv, committed by the hub pass. 53 tests, 46 mutations RED (4 equivalent documented, 1 hang-by-design).

## Stage-2 insert-kill - #618, branch toolfix-p-1221, head 6f308cf0e306 (from current main; 4 files)
insert_cmd names the insert container prd-s2eco-<unit>-<pid>-ins (late ECO, ot-oom-age 0); stage2_close.killed_insert + eco() retries a killed insert 3 times from scratch after the memory wait; frame guard, crashes and own errors are not retried. 11 new tests, 15 mutations RED (1 equivalent). DRT-1231 excluded.
## Other open PRs
#606 round 3 (3826a6d287fc), #611 (101f15a7c77f), #612 round 2 (155548bc543c), #613 (b636ad29fd1f), #615 (7d056de43961), #617 (path_respace empty bank).

## 12-21 night
- #612 round 3 pushed (8213e7b2885a): judged ON THE HUB against COORD's own list (host forwards the file; nothing to push to hosts), mandatory sha pin, NM1 rise-start reference, best_ref bound, per-unit dedupe, any valid COORD line. 72 tests, 60 mutations RED.
- #619 (drc_sweep driver: RETRY=1 refuses the master results.tsv unless SWEEP_ALLOW_MASTER=1), head 2ce7aae0afec. 8 mutations RED.
- #620 (#617 follow-up F1-F3: no station added to an empty-bank slot, bank helpers, tests), branch toolfix-v-1221. 15 mutations (13 RED, 2 documented).
- Still queued: #613 N1-N4, #606 R3 nits, #618 nits (ot-oom-age -ins regexes, attempt dirs), counted-row GRT<=999 writer check, die-PG flow evidence.

## 12-22 round 3
- #619 toolfix-u-1221 head 0f28ccd584a6 (rebased; RETRY=1 no-master test; both mutants RED)
- #620 toolfix-v-1221 head 9592fe0aed9f (plan_lane empty_banks_addable; rigid_refloor passes it; CLI still refuses; valid F2 fixture; 4 mutations RED)
- #611 toolfix-r-1221 head e2bb8d0e4f8c (RESETID in kit_wave private-spec on --bind-out; no-RTL types not capture errors; 14 mutations RED)

## 12-22 round 4
- #637 toolfix-net2-1222 e73754eb077f (wire-census old-stack mark M12+ only)
- #638 toolfix-wv2-1222 0bdf1196274f (#634 follow-ups a,c,d,e; finding b: hub flat release_tree_plan.py sha 7a851f4f..., NOT edited)
- #639 toolfix-deck-1222 b4725c15f778 (deck-only M4.S.5/M5.S.5 class)
- #629 toolfix-dpg-1221 9d6209a946ae (round 3: net count fix, real OpenROAD run on epyc14, 14 survivors killed)
- epyc14 private dir /srv/opentallas-scratch2/claude/TOOLFIX-PR-REAL/ (~60 MB) still to delete: ot-delete skips files <15 min old
