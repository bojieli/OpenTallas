# REVIEW-179 (Sonnet): PR #179 stage2-freeze-1217, head e29868d71dbed6bcdb683d58953a43c305ce1cea (base merge-base b00c9e2822a7857a1dde83421382ac1b09c0a29d)

VERDICT: REQUEST-CHANGES (one real defect that kills a legal net mix late, one fail-open path in the non-default release policy, tests do not guard the identity check). The core idea and the identity check itself held up under every adversarial case I ran; the fixes are small.

## What I ran (real)
- Path-limited git archive of the head (tools/die_plan tools/fleet physical/common_flow tests tools/autopilot) in the review tmp dir; tclsh/pytest there.
- OpenROAD 26Q3-1510-g6cb3f2b704 (image openroad/orfs:asap7lock-ot6, same image the ECO uses) on epyc13, private dir /srv/opentallas-scratch2/claude/REVIEW-179/ (memory read first: 829 GB available; tiny db built in memory with odb, no routing). Scenarios drove the PR's own procs (ot_fz_freeze / ot_fz_after_grt / ot_fz_thaw) and simulated the router's effect by editing wires.
- Local OpenROAD v2.0-17598 only for opcode dump (its Tcl dbITerm has no getId, so the freeze code cannot run there; irrelevant to the image).

## Findings

### F1 (blocking) thaw fails on any net that mixes NOSHIELD with another wire type
ot_fz_thaw passes `[lsort -unique -integer $wt]` as want_types to ot_clk_encode_wire, but ot_clk_wire_types (clk_freeze.tcl:119) returns `[lsort -unique $t]` (ASCII sort). ASCII `{128 96}` != integer `{96 128}`. Repro (OpenROAD, image): nets with path types {ROUTED NOSHIELD FIXED} -> after the route, thaw errors `OT_CLK_FREEZE FAIL: FIXED encode of mixed is not byte-identical to the routed wire`, no hei_routed.odb written (the whole detail route is lost; resume from hei_grt.odb fails the same way). Single-type NOSHIELD nets and {ROUTED FIXED} pass. Any unrelated net with a 128 plus a 32/64/96 path hits it (also {0,128,...}). Fail-closed, but it can burn a 4,000-9,000 s route on a design that has such a net; the real case simply had none. Fix: in thaw pass the types in the same order ot_clk_wire_types returns (`lsort -unique`), or compare as sorted-integer on both sides. Add a case with a ROUTED+NOSHIELD net to the OpenROAD smoke.

### F2 (medium, non-default policy) `array unset ::$a $nm` takes a glob pattern
In ot_fz_after_grt release branch, net names are used as patterns. Repro (tclsh): release of a net named `bus\[3\]` leaves its entry in the arrays, so thaw then reports it "changed or lost" (OpenROAD run, OT_HEI_FZ_DIRTY=release: thaw FAIL on `bus\[3\]`; restore policy is fine). Worse: a net named `n1*` unsets n1, n12 ... too (tclsh: only `other` remains), so those nets silently drop OUT of the identity check = fail-open. Fix: `unset -nocomplain ::${a}($nm)`.

### F3 (medium) the unit tests do not guard the identity check
pytest: 9 passed, 1 skipped (smoke off). I applied 8 semantic mutants to eco_freeze_unrelated.tcl, each run through test_eco_freeze_unrelated.py: ALL 8 stayed GREEN: (1) `if {[llength $bad]} { error` -> `if {0}`; (2) same for $gained; (3) same for $moved; (4) opcode set back to the old `{0 1 2 3}` bug; (5) stale detection loop deleted; (6) specials not skipped; (7) release cap disabled; (8) post-GRT FIXED encode replaced by a puts. The "mutants" in the PR are text-presence checks of one needle string, so a change that keeps the string passes. Only the opt-in OpenROAD smoke would catch these, and it needs a prebuilt db. Suggest: commit my in-memory scenario driver (about 60 lines, no routing, builds the db with odb in seconds) as the default-off-by-image test, and assert each error line fires.

### F4 (low/design) resume mixes with the switch are not bound
grt_checkpoint() checks only hei_grt.odb + selected_nets.txt. (a) checkpoint from a frozen run resumed WITHOUT the switch: hei_grt.odb holds FIXED wires on ~150k nets, no thaw, they leak into hei_routed.odb. (b) switch on with a non-frozen checkpoint: errors clearly (no fz_state.tsv) - fine. Suggest: refuse (a) by writing a marker (fz_state.tsv present) and erroring in Tcl when it exists but hei_fz=0.

### F5 (limit, not a bug) stale rule depends on OP_ITERM
A net is stale only when its wire has an OP_ITERM naming an iterm no longer on the net. A net whose wire has no iterm op for the moved pin stays frozen and the identity check (against the input) passes: tested (wire without iterm op + pin disconnected -> frozen, thaw OK, by code and by the driver's mechanism). A pin moved ONTO an unselected frozen net also leaves it unrouted and passes. Both are as before (the old route also did not touch them) but "pin moved off is ripped" is only as good as the iterm ops drt writes; I did NOT check a drt-written wire for them (no routed db used). Bterm moves are not checked.

## Requested items
2. DEFAULT-OFF: diff main..head of hold_eco_internal_route.tcl is 22 additions, 0 deletions; every added executable line sits behind `if {$hei_fz}` (hei_fz is false unless env eq "1"; names hei_fz/fz_state are unique). Python adds only inside `if freeze_unrelated_on(...)`; eco_once adds the flag only when HEI_FREEZE_UNRELATED. freeze_unrelated_on: '0' False, '' False, 'false' False, 'true' False, '1' True (host env 1 turns it on for every ECO route, as documented). The container only receives -e OT_HEI_FREEZE_UNRELATED when on, so Tcl and Python agree. I compared the diff and the on/off function, not an executed docker command line (dry-run needs a kit); nothing differs when off. clk_freeze.tcl change: default arg `{64}` = old literal, other callers unchanged. Not blocking.
3. IDENTITY CHECK (OpenROAD image, tiny db, 8 scenarios, crc over the full raw opcode:data stream so counts, via ids, coordinates, types all count): untouched = OK; one coordinate +1 -> FAIL; one path type FIXED->ROUTED -> FAIL; frozen net renamed -> FAIL; frozen wire lost -> FAIL; wireless net gaining a wire -> FAIL; identical re-encode -> OK; GRT-dirtied net with bracket/escaped name restored byte for byte (restore policy) -> OK; stale net (iterm disconnected) -> ripped, rest OK. Multi-path nets, escaped bracket names, NOSHIELD-only: OK. Mixed NOSHIELD: F1. Special nets are skipped by design (PG not checked). crc32 per net (not a hash of a cryptographic kind) is fine for accident, not for adversary.
4. PIN MOVED: see F5. Stale-wire-stays-frozen can pass because identity compares to the input.
5. FIXED leakage: thaw gives back the recorded type per path op (selected nets keep drt's ROUTED); nets originally all-FIXED stay FIXED as in the input; final crc == input crc for all frozen nets in my runs. Leak only via F4(a) and via failed thaw (no db written).
6. Opcodes: dumped in the image's neighbour build (v2.0-17598): PATH 0, SHORT 1, VWIRE 13 (0x0D) in path-start ops with type bits in 0xE0 (NONE 0, COVER 32, FIXED 64, ROUTED 96, NOSHIELD 128), property operand 12, rule 3. JUNCTION =2 taken from the PR and clk_freeze.tcl, not separately dumped. {0 1 2 13} is the right set. I did not dump the 26Q3 image's enum by itself; its scenarios ran fine with it.
7. Tests: 9 passed 1 skipped (tclsh); stage2 test_stage2_close.py in my full archive: 88 passed (the 4 failing queue tests of the author pass with the whole tools/ tree). 8 own mutants: all green = F3.

## NOT run
Real route / drt on the 150k-net db; merged short scan, drc_truth, timing; the OT_FZ_OPENROAD_SMOKE test; a drt-written wire inspected for OP_ITERM; docker command-line diff with a kit; epyc7 result sha 1fb793e8... not re-verified.

Cleanup: local tmp dirs removed. /srv/opentallas-scratch2/claude/REVIEW-179/ on epyc13 (about 20 KB of tcl scripts) was NOT deleted: ot-delete refuses it as too shallow; remove by hand. No pushes, merges or comments.

---
# ROUND 2: delta e29868d71db -> cedc822efa1e9923daa1afb9888319140b3901c2 (REVIEW-179, Sonnet)

VERDICT: APPROVE. F1-F4 are fixed and verified; F5 is documented. Remaining items are residual notes, none blocking.

Delta: eco_freeze_unrelated.tcl (+8/-2), hold_eco_internal_route.tcl (+3), tests (new model + odb tests). Python files (run.py, stage2_close.py) unchanged in the delta.

- F1 FIXED, re-tested on real OpenROAD (image asap7lock-ot6, in-memory db, epyc13 private dir): thaw now passes `lsort -unique $wt`. Nets {ROUTED NOSHIELD FIXED}, {ROUTED NOSHIELD}, {ROUTED FIXED}, {NOSHIELD}, {COVER ROUTED NOSHIELD}, a 2-path net with a RULE-op (NDR via dbTechLayerRule) and a FIXED-only net: freeze/restore-after-GRT (mixed3 and ruled net dirtied and restored)/thaw all OK, "thaw OK: 11 unrelated nets ... byte for byte".
- F2 FIXED, re-tested: nets n1, n12, `n1*`, `bus\[3\]` released (policy release): `n1*` and `bus\[3\]` leave the check, n1 and n12 stay in it. Tampering n12 or n1 after release -> thaw FAIL naming exactly that net (before: n1/n12 silently dropped). Restore policy of `n1*`/`bus\[3\]`: OK.
- F3 FIXED: pytest test_eco_freeze_unrelated.py + _model.py: 30 passed (1 skipped smoke); test_eco_freeze_unrelated_odb.py with the image wrapper (OT_FZ_OPENROAD): 7 passed. My 8 round-1 semantic mutants (bad/gained/moved errors disarmed, old opcodes {0 1 2 3}, stale detection deleted, specials not skipped, release cap off, post-GRT restore off): ALL RED now (were all green). Note: the odb test run on the host's local openroad v2.0-17598 fails (its Tcl dbITerm has no getId): it needs the image, as the PR says (OT_FZ_OPENROAD); with no openroad it skips.
- F4 FIXED: route tcl resume now errors when fz_state.tsv is next to the checkpoint and the switch is off (wiring test + mutant). Defeat attempts by reasoning on the code (not executed against a real checkpoint): (a) fz_state.tsv deleted by hand: not detectable by a file test, the FIXED wires would leak; (b) hei_grt.odb copied to another directory without the file (OT_HEI_GRT_IN): same; (c) partial fz_state.tsv: the file is written before hei_grt.odb and the python resume mounts the whole route dir, so a crash cannot leave a partial file next to a usable checkpoint; a hand-truncated file with whole lines dropped would shrink the checked set (no count/header line). All need operator tampering; suggest a net-count header line later. Not blocking.
- F5 documented in the file header (iterm-op dependence, pin onto an unselected net, BTerm moves). Agreed limits, unchanged behaviour.
- DEFAULT-OFF: route tcl main..head now 25 additions, 0 deletions; the new resume guard runs with the switch off but only errors if fz_state.tsv exists, which no non-frozen route writes, so off + no state file behaves as before. Python unchanged since round 1 (off: '0','','false','true' -> off). Real diff of the diff, not an executed docker command line.

NOT run (round 2): real drt route, merged short scan, drc_truth, timing; a real frozen checkpoint resume; the epyc7 result.
Cleanup: local tmp dirs removed; /srv/opentallas-scratch2/claude/REVIEW-179b/ on epyc13 (a few hundred KB of copied sources and scripts) NOT deleted: raw rm is blocked and ot-delete refuses a shallow path; REVIEW-179 (round 1) likewise. Remove by hand.
