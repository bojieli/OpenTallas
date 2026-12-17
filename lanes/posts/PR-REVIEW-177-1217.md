# PR-REVIEW-177 (Sonnet reviewer REVIEW-177) - PR #177 head 036b97f0276971cb8a3cb338e0f4593c1fb0c494 (verified with gh; base 616c1b24dd8 = merged #168)

pad_keepout review-168 N1-N4 (S81-LEAF-OVF). Reviewed by code read + local tests (head vs parent) + real OpenROAD runs on epyc13 (docker image tag openroad/orfs:asap7lock-ot6, image id on epyc13 0ccf995aeaef; the PR's runs used sha256:ba2281ec... on epyc7: a different image id under the same tag, not reconciled) + 12 own mutants + own N3 attack harness + own N1 scan. Nothing merged, pushed or commented.

## VERDICT: APPROVE (non-blocking findings M1-M4 below; none changes default-off behaviour)

N2 and N3 are closed for the stated cases and N1 reproduces as "no flip". N4 is closed for what it claims (creation cost, guided-then-DRT at fixture scale), with the real-scale route-impact honestly left open. M1 is a real (low) hole in "fail closed", reachable only with OT_PAD_ECO=0 plus an older pad_keepout.tcl.

## N3 fail closed (tried to defeat it; real OpenROAD, epyc13)
Harness: the PR's own fixture (keepout arm 5_1_grt.odb: 46 tagged obstructions + OT_PAD_KEEPOUT_ROUTE), the real capskew_eco_route.tcl + eco_drt_guard.tcl staged as capskew_eco_run does, /padko mount varied. 15 variants, all run for real (script: REVIEW-177/n3drv.py on epyc13):

| variant | default env | OT_PAD_ECO=0 |
|---|---|---|
| file missing, db tagged+property | REFUSED, rc 1, no out db | rc 0, "46 tagged removed", 0 tagged written, routes through pads (8 pg / 4 tap hits, as an opt-out should) |
| file EMPTY (0 bytes) | REFUSED, rc 1, no db | same as missing: 0 tagged written |
| file = pre-#168 version (no ot_pad_eco_* procs) | REFUSED, rc 1, no db | 0 tagged written |
| file = #168 version (has begin/end, no drop) | rc 0, 0 tagged (property -> wanted -> laid and removed) | **rc 0, 46 TAGGED WRITTEN into out.odb** (see M1) |
| file present, unreadable (chmod 000) | rc 1 (`couldn't read file`), no db: fails closed, by Tcl error | not run |
| file = head version | rc 0, 0 tagged, 0 pad hits | rc 0, 0 tagged written, but 0 pad hits: it routed WITH the stale keepouts, stripped at end (M2) |
| db tagged, property absent, file missing | REFUSED (tagged count alone triggers) | not run |
| db tagged, property absent, head file | rc 0, 0 tagged, 0 pad hits (routed with stale keepouts, stripped at end) | not run |
| clean db (control arm), file missing | rc 0, no obstruction touched, no OT_PAD_ECO line (no-op) | same |

The PR's own tests, run for real on epyc13 (`-k "n3 or eco"`): 3 passed in 188 s (n3 capskew pair, n3 eco_reroute pair, f5 ECO).

- M1 (low, real hole). "Fail closed" is keyed to the presence of the proc NAME ot_pad_eco_begin, not to a version. A pad_keepout.tcl of the #168 generation (e.g. a kit's /work/pad_keepout.tcl copy, which eco2_session.tcl and eco_drt_guard.tcl try before the tree copy) defines begin/end but not the tagged-drop, so with OT_PAD_ECO=0 and a db holding tagged keepouts the session writes them: measured 46 tagged in out.odb. Needs OT_PAD_ECO=0 (explicit opt-out), so default behaviour is safe. Fix: have the session scripts (not only pad_keepout.tcl) call the property drop at end regardless of which file was sourced, or have `ot_pad_eco_nofile end` run whenever `ot_pad_keepout_drop_tagged` is not defined.
- M2 (info). OT_PAD_ECO=0 means two different things: file missing -> keepouts removed at begin, routes through the pads (8/4 hits); file present -> begin is a no-op, DRT runs WITH the stale keepouts, removed at end (0 hits). PR text says "OT_PAD_ECO=0 re-routes without it": true only for the no-file path.
- Not run for real (static identity pin only): hold_eco.tcl and eco2_session.tcl copies of the proc (test_n3_... pins the four copies byte-identical and checks begin/end calls). In hold_eco.sh the orun is `|| true`, so a REFUSED session just leaves no output db; the downstream gate behaviour with no 6_final.odb was not run.

## N2 pins (mutants M16-M20 of the #168 review)
Own 12 mutants (each applied to the head copy, pytest of pad_keepout, eco_reroute, capskew, eco_guard, eco2, hold_eco_macro_pins, then restored):
- K1 hold_eco.sh forward value wrong (`OT_PAD_ECO=1`): RED (test_m16)
- K2 eco2_run.sh cp -> true: RED (test_m18)
- K3 eco2.py drop "../pad_keepout.tcl": RED (test_m17)
- K4 eco_reroute.py drop the copy: RED (test_m19)
- K5 capskew mount of the wrong dir: RED (test_m20)
- K6 capskew OT_PAD_KEEPOUT_TCL wrong path: RED (test_m20)
- K7 hold_eco.tcl nofile proc early return: RED (test_n3 identity)
- K8 eco2 skips nofile: RED (test_n3)
- K9 hold_eco.tcl end skips nofile: RED (test_n3)
- K10 eco_reroute.tcl REFUSED error -> puts: RED, but only via the identity test locally (the real-route test is skipped without an image)
- K11 eco_drt_guard drop of the destroy line: RED, same
- K12 pad_keepout.tcl `ot_pad_eco_end` drop-tagged -> `return 0`: **GREEN locally** (156 passed). Real-route run of this mutant: see below.
So the five N2 pins are real. The pins are text/line based (e.g. test_m16 requires exactly one line containing OT_PAD_ECO and PK_ENV), so a harmless rewrite of those lines turns them red: acceptable for pins.

K12 real-route (n3 + f5 subset on epyc13, same 3 tests, mutated copy): **3 passed, still GREEN**. So `ot_pad_eco_end` dropping tagged leftovers when the file IS present (the new pad_keepout.tcl half of N3, claimed in the PR body: "closes the same leak when the file is present") is pinned by NO test, local or real-route; my own variant f_valid_tagged_off (head file, OT_PAD_ECO=0, tagged db: 0 tagged written) shows the behaviour is right today, but nothing fails if it regresses.

## N1 (override export / := scan)
Own independent scan (REVIEW-177/n1scan.py: same regexes old/new, same hook lookup `find parent-of-kit maxdepth 3` by basename, same greps, `/src/` one-level check against the tree copy), over EVERY config.mk found under /srv/opentallas-scratch{,2,3}/claude and ~/ot-scratch on epyc13: 30,879 files, 1,985 have extra hooks under the new scan, **0 flip ECO_PK or ECO_MEG** (positive control: a synthetic kit with `override export PRE_GLOBAL_ROUTE_TCL := /work/x_pk.tcl` flips PK 0 -> 1 in the same script). This reproduces the PR's all-hosts figure for the part of it I can read (epyc13 only; the other 7 hosts, the counted-kit sha join (297 located) and intel3 were NOT re-run by me). The hold_eco.sh change in this PR is only a comment recording that measurement; the behaviour change stays, which is what #168's review asked to be acknowledged. Closed as measured, with the PR's own coverage caveat (kits only on the hub/archives not scanned).

## N4 measurements
- (a) cost: numbers are real and labelled as measured: I read epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/padko_pr/n4a/n4a.log (read-only). It is a real run of ot_pad_list / ot_pad_keepout x2 / remove on a COPY of t15's counted 6_final.odb (DB_SHA 82730a19...), image sha256:ba2281ec, OpenROAD 26Q3-1510: read_db 20.2 s, pad_list 12.1 s (93,435 pads), keepout 20.6 s then 30.5 s (186,870 obstructions), remove 12.8 s, RSS 2.8 -> 5.3 GB. Body table matches the log. Caveats: the host load was 154/96 at the time (not stated in the PR), so wall times are upper-ish; the input db was deleted after the run (in/ is empty), so I could not re-run it; and the part of N4 that matters for the route (effect of 187k extra obstructions on that session's own GRT/DRT time and memory) is NOT measured: the PR says so ("Not measured") in the N4 section. Open, honestly labelled.
- (b) guided-then-DRT: real fixture-scale arms (n4b_guided_on 0/0 hits, 0 DRT violations, 13/13 wired; off: 8/4 hits): same test passes for real in the PR's final run; I ran the n3 and f5 tests (3 passed), not n4b separately on epyc13 beyond the full-subset run above. Real-leaf scale UNVERIFIED, as the PR says.

## Local tests (path-limited extract of head and of parent 616c1b24dd8; physical/common_flow, tools/autopilot, mem_compiler, fleet, orfs_hold_mm.py, grt_nonport_hold.tcl added)
test_pad_keepout.py, physloop/actions/test_eco_reroute.py, test_eco_guard.py, test_m9apply.py, test_capskew_eco_run.py, closure_loop/test_hold_eco_{macro_pins,acceptance,corner_scope,resources}.py, die_plan/eco2/: head 176 passed; parent 169 passed, 1 failed (test_generated_leaf_kit_then_m9apply_runs_m9stack_before_the_keepout, the stack13 test the PR repairs). The route test file was run for real only as the subset above. Not run: the full tools/die_plan suite, physloop suite beyond test_eco_reroute, hold_eco/eco2/hei real sessions, any real-leaf route.

## Findings summary
- M1 low: fail-closed is bypassable with OT_PAD_ECO=0 + an older pad_keepout.tcl (46 tagged written, measured). Suggest closing in the sessions, not the file.
- M2 info: OT_PAD_ECO=0 semantics differ between the no-file and file paths (measured 8/4 vs 0/0 pad hits).
- M3 low (test gap): K12 stays green in the real-route run too: the file-present half of N3 (`ot_pad_eco_end` drops tagged leftovers) has no test. Suggest one more real arm: head file + OT_PAD_ECO=0 + the keepout arm's 5_1_grt.odb, assert 0 tagged in the output.
- M4 info: hold_eco.tcl / eco2 refusal is pinned by text identity only.

Artifacts: epyc13:/srv/opentallas-scratch2/claude/REVIEW-177/ (removed at the end); local review dir removed.
