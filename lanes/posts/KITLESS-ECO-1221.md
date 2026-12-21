# KITLESS-ECO lane post (append-only, started 2026-12-21)

## 2026-12-21T09:16:17Z KITLESS-ECO: PLAN + REGISTERED PREDICTIONS (before any launch)
Recipe: SIGN-QC-HEAD-R2 frozen_eco_unit.sh (sha-checked at lanes/evidence/SIGN-QC-HEAD-R2/frozen_eco_recipe/SHA256SUMS.txt). Private kit per unit via tools/die_plan/kitless.py from main (golden SDC byte-copied from a donor; no donor -> stop that unit, report, go on). Counted db copied from the AGIdock INDEX row by sha, sha256 checked. One run per host, 64 GB declared, own subdir per unit. No ledger written by this lane.
Units in order (INDEX rows read-only):
- hd_host_w  HEAD  s81_head/t   counted 46480bbe84150fc6 (1 real, Corner Spacing M2, same-net)
- hd_st_turn HEAD  s81_head/t   counted 03e3f57313164502 (1 real, Lef58EolKeepOut M2, same-net)
- sta_region_nb0_h17_n7_s8_bt3 QC qwen_compute/c counted 59466e53427f3e56 (1 real, Corner Spacing M2, same-net)
PREDICTION (each unit): B-prime rips 1 net (the real marker own net); judged real 0; the only marker gone is the target; NEW-NOT-IN-BASE none; netdiff changed nets = the ripped net only (0 unrelated); netcount PASS (signal/wired/open unchanged, 0 warnings); route_bind drc 0; re-sign SIGNED with TT >= counted record (hd_host_w 34.55, hd_st_turn 101.3, sta_region_nb0 28.0) and FF not worse (-107.99 / -84.65 / -67.72); pins unchanged = fit the plan ports (HEAD ports_HEAD.json.gz, QC ports_QC.json.gz from RECORDS-HYGIENE/slot).
FALSIFIER (any one stops the unit, report, no second try): marker reproduces / judged real > 0; any marker not in the base set; netdiff changed nets != ripped nets (any unrelated net changed); netcount FAIL; TT or FF worse than counted record; re-sign not SIGNED; route_bind drc > 0; pins move / do not fit the plan ports.
Hosts: chosen by MemAvailable + dsync canary read after our own copies (epyc14, epyc10, epyc9, intel3; not epyc8; epyc13 only if canary clean). Memory seen 09:15Z: all five hosts 540-740 GB MemAvailable.

## 2026-12-21T09:27:37Z KITLESS-ECO: hd_host_w kit built, chain LAUNCHED on epyc14
- Staged: counted db (INDEX s81_head/hd_host_w t, sha 46480bbe84150fc6...) streamed from AGIdock to epyc14 .../claude/KITLESS-ECO/hd_host_w/base.odb, sha256 matches; record dir copied (no display). Canary dsync 64 MB 0.11 s after the copies; MemAvailable 610 GB.
- kitless.py (main 330a9026, = rt/current) FIRST STOPPED: archived record applied out_min 26 and no sdc_lint.json donor (the split plan hold_out_min_ps + tap window is not recoverable from the record). The golden constraint.sdc is in the exact-sha record dir (sha df002210...). Surviving donor found: epyc9 HEAD-FIX/hd_host_w_r2__s2aff/hd_host_w/{constraint.sdc,sdc_lint.json}: its constraint.sdc is byte-identical (df00221088a5...), its sdc_lint.json (sha 3d831d50...) carries hold_out_min 0 + tap_window 26 = the record's out_min 26, in_min -90 = the record. I copied ONLY those two files as --donor (no other context file, no SDC edited or written). Macro libs ot_sram_1r1w2c_{256x64,32x64}_m1_{tt,ff}.lib: --macro-root DIE-S1-OTHERS/headcnt_kit/rt/physical/asap7_memory_macros_v2 (epyc14 repo copy). kitless then BUILT the kit (KITLESS.json, timing_vts RVT/LVT/SLVT).
- Re-sign base dir will hold the record 6_final.v + the new db only (the kit's decompressed 6_final.spef belongs to the OLD db and is left out; session re-extracts). No 1_2_yosys.v / clock_period.txt exist in the record: my copy of frozen_eco_unit.sh (orig sha 8749fba5, diff: lane paths, OT_LANE, optional sobase files) tolerates their absence. Risk noted: face_guard NOT RUN in the re-sign would show as a verdict difference; judged then against the falsifier.
- Chain pid (ot-fleet-hold) 3134229 on epyc14, log /srv/opentallas-scratch2/claude/KITLESS-ECO/hd_host_w/rip.log, 64 GB declared per step.

## 2026-12-21T09:35:52Z KITLESS-ECO: hd_st_turn and sta_region_nb0_h17_n7_s8_bt3 BLOCKED (no golden SDC donor of the counted db); read-only search result
- AGIdock records of both (hd_st_turn__ax_03e3f57313, sta_region_nb0_h17_n7_s8_bt3__ax_59466e5342): no constraint.sdc, no stage2_kit.tar.gz; the records name the gone kits (epyc7 kw43-wave .../REVIEW-NOW-HEAD/hd_st_turn_1128223526/gen/hd_st_turn; epyc2/epyc3-scratch3 QC-STA-BTLAT3/.../sta_region_nb0_h17_n7_s8_bt3_synth0) and carry NO sha of their sdc.
- Search (find constraint.sdc / stage2_kit* / *kit*.tar* with the unit name in the path, depth 12, scratch, scratch2, scratch3) on epyc7, epyc9, epyc10, epyc14, intel3 and AGIdock /archive: 
  - hd_st_turn: (a) epyc7 autopilot/closed/s81_head/hd_st_turn__6d2e187f0d/kit/constraint.sdc sha eed3f1d4d32c...: a closed kit of ANOTHER db (6d2e187f0d) of the same unit, its own kit_effective_env/MD5SUMS present; NOT proven equal to the counted 03e3f57313 SDC (no sdc sha in the counted record). (b) epyc10 tools-converge/v2smoke/head/hd_st_turn/rtl/bootstrap/hd_st_turn/constraint.sdc sha 2658d63c...: a bootstrap smoke SDC, different bytes from (a), not golden. The two differ, so at most one can be the counted one; I used neither.
  - sta_region_nb0_h17_n7_s8_bt3: nothing on any reachable host or on AGIdock. epyc2 is not resolvable from intel2 (no ssh alias), so its scratch3 QC-STA-BTLAT3 tree was NOT searched.
- Marked BLOCKED, nothing launched for either (no SDC derived or stripped, per COORD ruling). hd_st_turn staging copy (counted db, sha-checked) sits in epyc10 .../claude/KITLESS-ECO/hd_st_turn (record dir, base.odb); unused. If COORD rules (a) is acceptable as the exact golden SDC (e.g. the autopilot MD5SUMS/PROVENANCE ties it to the kit that routed 03e3f57313), I run hd_st_turn at once.
- hd_host_w chain progress: A drc_truth base 307 230 1 (real 1); B plan rc=3 (no two-net marker) -> B' 1 real marker, 1 net to rip, 0 skipped. Continuing.

## $(date -u +%FT%TZ) KITLESS-ECO: CORRECTION hd_st_turn is NOT blocked: exact-db kit found; chain LAUNCHED on epyc10
- The epyc7 autopilot/closed/s81_head/hd_st_turn__6d2e187f0d kit (KIT-WAVE-5, PROVENANCE verdict SIGNED 11-29 21:42) holds base/6_final.odb whose sha256 = 03e3f57313164502500b3dd860b1a0e005c98598cefbee6c78f5fed22efb300d = the COUNTED db, so its constraint.sdc (sha256 eed3f1d4d32c...) and kit are the golden kit that routed the counted db (SDC md5 e78a3b35769b7ada153c2f1c8e406fc3 = its MD5SUMS entry). kitless.py is not needed: the recipe runs as for hd_turn_a on a copy of that kit (no run/), sobase = its base 1_2_yosys.v, 6_final.v, 6_final.sdc (no clock_period.txt exists; the script tolerates it). Counted db copy on epyc10 sha-checked (AGIdock). Read-only on epyc7; nothing edited.
- Prediction/falsifier as registered above. epyc10 canary + MemAvailable read after our copies (see chain log). Chain on epyc10 .../KITLESS-ECO/hd_st_turn, 64 GB declared.
- sta_region_nb0_h17_n7_s8_bt3 still BLOCKED (no donor found; epyc2 not reachable by name from intel2). Will re-check by sha: same trick on the QC db sha 59466e53427f in any kit tree found.

## 2026-12-21T09:40:45Z KITLESS-ECO: sta_region_nb0_h17_n7_s8_bt3 BLOCKED (final for now)
Hub scratch/scratch2/scratch3 and /home searched too: no constraint.sdc / stage2_kit of this unit anywhere reachable (epyc7, epyc9, epyc10, epyc14, intel3, hub, AGIdock). The original kit host epyc2 is not reachable by name from intel2, so its QC-STA-BTLAT3 tree is unsearched. Missing donor: golden constraint.sdc (+ sdc_lint.json) of the kit sta_region_nb0_h17_n7_s8_bt3_synth0 that routed db 59466e53427f. Needs an epyc2 path/alias or COORD to name a donor. Not launched.

## 2026-12-21T09:41:09Z KITLESS-ECO: DEVIATION LIST vs SIGN-QC-HEAD-R2 recipe (COORD condition 1); verdict rule
Common to both units: frozen_eco_unit.sh is my copy of the R2 script (orig sha 8749fba5c681, kept as ~/KITLESS-ECO/orig_frozen_eco_unit.sh); diffs: (a) paths .../SIGN-QC-HEAD-R2/rip/ -> .../KITLESS-ECO/, (b) OT_LANE=KITLESS-ECO instead of SIGN-QC-HEAD-R2, (c) step F sobase copy: 6_final.v required, 6_final.sdc/clock_period.txt/1_2_yosys.v/1_synth.v copied only if present (was: all four required). rip_scripts are the 5 sha-checked originals. rt = rt/current 1e08f0b7cf39.
hd_host_w: (d) kit built by kitless.py (not the original kit); (e) sdc_lint.json from epyc9 HEAD-FIX/hd_host_w_r2__s2aff donor (constraint.sdc byte-identical to the record); (f) macro libs from DIE-S1-OTHERS/headcnt_kit/rt/physical/asap7_memory_macros_v2; (g) sobase = record 6_final.v only (no 1_2_yosys.v, clock_period.txt, 6_final.sdc); the kit SPEF (old db) is NOT in sobase; (h) kit context limited to what kitless copies (face_guard.json, land_slots.json, sdc_lint.json); pins.json, ft_ports etc. absent.
hd_st_turn: (d) kit = copy of the original epyc7 kit (no run/), no deviation there; (g) sobase = epyc7 base 1_2_yosys.v, 6_final.v, 6_final.sdc (no clock_period.txt exists there).
VERDICT RULE: if the re-sign shows face guard NOT RUN, or its profile (checks run, overlays) differs from the counted record, the result is EVIDENCE ONLY, not a count candidate, and I say so. Pins of hd_host_w and hd_st_turn are checked against ports_HEAD.json.gz BEFORE the export (condition 2).

## 2026-12-21T09:41:13Z KITLESS-ECO: sta_region_nb0 FINAL BLOCKED: SIGN-QC-HEAD-R2 confirms epyc2 is terminated (no path); the synth0 kit (constraint.sdc, sdc_lint.json) is unrecoverable unless a copy surfaces elsewhere. Not launched.

## 2026-12-21T10:03:16Z KITLESS-ECO: hd_st_turn STOPPED at step B' (recipe cannot rip it); hd_host_w step C + netcount gate PASSED
- hd_st_turn (epyc10, base 03e3f5731316): A real 1 (Lef58EolKeepOut M2 box [165609,1103418,165618,1103436]); B plan rc=3; B' real_nets.py rc=3 "nets 0 skipped 1": the marker's only net is clknet_leaf_2_clk_t23_regs, a CLOCK-pattern net, which real_nets.py lists in skipped_clock_or_supply (the recipe rips signal nets only, and its freeze keeps clock nets FIXED). Nothing to rip, no reroute launched, nothing written outside the run dir. Not a design verdict; prediction (rip 1 net) not testable by this recipe. A clock-net marker needs a different arm (rip+reroute of a clock leaf net = a clock-net ECO, not the frozen single-signal-net recipe): COORD to rule; I do NOT improvise one. DRT-1231 option (i) not relevant (no route ran).
- hd_host_w (epyc14): C route rc=0, 3490 clock-pattern nets re-encoded FIXED, OT_HEI_ROUTE_DONE nets 1 (no DRT-1231); GATE netcount PASS signal 186253->186253, wired 186253->186253, open 0->0, warnings 0. Step D/E/F running.

## 2026-12-21T10:03:46Z KITLESS-ECO: hd_st_turn clock-leaf-net arm: NOT RUN, needs a code change (COORD condition 1)
Looked for an option: rip_scripts/real_nets.py (sha b25c.. no: 5c2cf70f..) hard-codes CLOCK_RE = (^|/)(clk|clknet|fclk|otstb_cnet|cts_|clkbuf) and VDD/VSS and drops matching nets into skipped_clock_or_supply; it takes no env/arg (usage: DIE_PLAN_DIR MARKS_JSON OUTDIR). frozen_eco_unit.sh exits at "B' nothing to rip" when real_nets rc != 0 and has no switch to take a hand-given net list; eol_ripset.py plan returned rc 3 (ft {not_this_class: 1}). So ripping clknet_leaf_2_clk_t23_regs needs a change to real_nets.py (or the script), which I must not patch. Stopped, no prediction registered, nothing launched. Also: the marker is in the real list of drc_truth (class labeled real candidate by classify, base 63 44 1); I did not look for a K3/#401 exempt() label because no new judge ran. Offer: if COORD wants it, a tooling PR adding e.g. OT_RIP_ALLOW_NETS to real_nets.py + a script switch, reviewed, then the one arm on epyc10 (staged, kit + counted db there).

## 2026-12-21T10:04:35Z KITLESS-ECO: hd_st_turn CLOCK-LEAF ARM: private patched recipe copy + REGISTERED prediction (not launched until SIGN-QC-HEAD-R2 OK)
PRIVATE patched copy (COORD ruling): only real_nets.py changes; frozen_eco_unit.sh (my copy, sha 286b686af3cf) is unchanged: the env var is inherited from the launch command (OT_RIP_ALLOW_NETS=clknet_leaf_2_clk_t23_regs); no script switch needed.
real_nets.py.orig sha256 5c2cf70fa30f822ce02aab2de23fca9c3cea4f88fca0e1563a346e64faaf6f8a (= recipe note SHA256SUMS 5c2cf70f...); patched real_nets.py sha256 0ea9f93c5ac630d3fa288a5cb35b857b54793960e70fe1eb2bc5a6a227290ecf. Unified diff (also ~/KITLESS-ECO/arm_clock/real_nets.diff):
--- real_nets.py.orig	2026-12-21 02:04:11.072590928 -0800
+++ real_nets.py	2026-12-21 02:04:11.096594969 -0800
@@ -8,6 +8,8 @@
 sys.path.insert(0, dp)
 import drc_truth as T                      # noqa: E402
 CLOCK_RE = re.compile(r"(^|/)(clk|clknet|fclk|otstb_cnet|cts_|clkbuf)")
+import os
+ALLOW = set(x for x in os.environ.get("OT_RIP_ALLOW_NETS", "").split(",") if x)   # KITLESS-ECO private copy: lift the clock skip ONLY for these exact nets
 marks = json.load(open(marks_f))
 def ns(m): return [s[4:] for s in m.get("srcs", ()) if s.startswith("net:")]
 patches = [x for x in marks if x.get("rule") in ("Min Width", "Min Step") and len(ns(x)) == 1 and len(x["srcs"]) == 1]
@@ -20,7 +22,7 @@
         continue
     keep = []
     for n in ns(m):
-        if n in ("VDD", "VSS") or CLOCK_RE.search(n):
+        if n in ("VDD", "VSS") or (CLOCK_RE.search(n) and n not in ALLOW):
             skipped.append(n); continue
         keep.append(n)
         if n not in nets: nets.append(n)
Effect: with OT_RIP_ALLOW_NETS unset the file behaves exactly as the original; set, the CLOCK_RE skip is lifted only for the exact listed net names (VDD/VSS never). Every other clock net stays FIXED by the freeze (fz_skip.txt stays empty); thaw check unchanged.
PREDICTION (hd_st_turn, base 03e3f5731316, 1 real Lef58EolKeepOut M2 on clknet_leaf_2_clk_t23_regs): B' rips exactly 1 net; reroute completes (no DRT-1231 / DRT-0155); marker gone, 0 new markers (keep-all list new vs base); netdiff thaw: changed nets = that one net, all others byte-identical; netcount PASS; route_bind drc 0; re-sign SIGNED with TT/FF equal to the counted record (TT 101.3, FF -84.65) within the usual numbers, face guard not NOT-RUN, same profile as the counted record; clock insertion/skew of the t23 regs: compared via the signoff.json clock numbers (insertion, endpoint latency spread) counted record vs new plus the net's wire/via diff in netdiff.json: unchanged within noise. I report the drc_truth class label of the marker (real candidate in the counted list) and whether the new db drops it.
FALSIFIER: any of the above fails, marker reproduces, an unrelated net (clock or signal) changes, timing worse beyond the usual numbers, re-sign not SIGNED or face guard NOT RUN: stop, no second try. Verdict will say it ran with the patched private recipe copy (hashes above). One arm on epyc10, 64 GB declared.

## 2026-12-21T10:05:00Z KITLESS-ECO: SIGN-QC-HEAD-R2 OK on the real_nets.py patch; four items ADDED to the falsifier; hd_st_turn clock-leaf arm LAUNCHED (epyc10)
Added falsifier items (R2): (1) route log OT_FREEZE line must read re-encoded FIXED N with N = (clock-pattern nets of the counted db) - 1; (2) NDR of clknet_leaf_2_clk_t23_regs (getNonDefaultRule) on base and new db must be the same rule and the rerouted widths must match it (default-width leaf = stop); (3) netdiff stats of that net: total wire length within +20 percent of base, same layer set; (4) re-sign: internal FF hold not worse than counted, pair skew TT/FF not worse than the counted record beyond its own spread; plus netcount wired/open unchanged and netdiff n_changed = 1. Any failure = stop, no second try.
Launch: patched real_nets.py (sha 0ea9f93c...) copied over epyc10 hd_st_turn/rip_scripts/real_nets.py (original kept as real_nets.py.orig there), OT_RIP_ALLOW_NETS=clknet_leaf_2_clk_t23_regs, same chain command, 64 GB declared.

## 2026-12-21T10:23:34Z KITLESS-ECO: conflicting instructions on DRT-1231 second arm (noted)
COORD ruling (kept, not withdrawn): if DRT-1231 appears in a unit's FIRST reroute: stop, post, MAY run exactly ONE second arm with option (i) (OT_FZ_SKIP = nets owning top-level CLOCK pins stay ROUTED, thaw byte-identical on them), registered first; for hd_st_turn the second arm = clock-leaf allow-list + option (i). Contrary message: SIGN-QC-HEAD-R2 (a3a1b82ea12ad5044), 12-21 ~12:0xZ, retraction: hd_spn arm 2 with option (i) (freeze count 2896 -> 2848) STILL failed DRT-1231 on clk_t33, so (i) does not fix it; it said stop and report on any DRT-1231. I follow COORD; I will note R2's evidence in the registration and ask COORD to confirm if it actually occurs. Neither run has hit DRT-1231 so far (hd_host_w first reroute rc=0; hd_st_turn clock-leaf arm in reroute).

## 2026-12-21T10:23:47Z KITLESS-ECO: hd_host_w FALSIFIER HIT at step D (marker reproduces; reroute changed nothing)
C route rc=0 (1 net ripped, 3490 clock-pattern nets FIXED, no DRT-1231), netcount gate PASS (186253/186253/0 open, 0 warnings). D: new db 2af77c7f1647 (rr1/out/hei_routed.odb): drc_truth markers 307, class_a 230, REAL 1 (= the base count 307/230/1); netdiff nets_a 186620 nets_b 186620 n_changed 0: the ripped net was rerouted to the SAME wiring, so the Corner Spacing M2 marker reproduces. Falsifier "marker reproduces" => STOP, no second try on this unit, nothing exported, no judged sweep, no count candidate. The remaining chain steps (E route_bind, F re-sign) may still print into rip.log because the script does not stop on a D result; they are evidence only and are not used. (I did not kill the chain; no pattern kill; exact-pid only if ordered.)

## 2026-12-21T10:25:07Z KITLESS-ECO: hd_host_w ONE PERTURBATION ARM (COORD ruling): temporary M2 routing blockage around the marker; REGISTERED before launch (review by SIGN-QC-HEAD-R2 requested)
Choice (a). (b) does not apply: the Corner Spacing M2 marker box [52367,197496,52375,197514] is own-metal: srcs = net5631 + its own flop inst u_core.u_lane0.u_ln.u.u_gb.g_cc[21].cs[2] (RESETN pin of net5631, SETN pin = net38999 is 3 tracks away); there is no second neighbour NET to rip.
Mechanism = existing, no route.tcl change: hold_eco_internal_route.tcl OT_HEI_BLOCK_DIR (block_M2.tsv, um rects): obstructions created for this route only, destroyed before write_db hei_routed.odb, then the script ERRORS if the obstruction count != base (OT_HEI_ROUTE obstructions base N written N temporary 1 line in route.log), and step E route_bind check --base-odb enforces the same set. So a left-behind blockage is a stop (c=base count check + route_bind).
Rect: marker box expanded by 36 nm (2 x M2 min spacing 18 nm) each side: 52.331 197.460 52.411 197.550 um, layer M2 (block_M2.tsv sha 58ca455b0d55).
Private patched copy of the script (R2 OK requested): ~/KITLESS-ECO/arm_blk/frozen_eco_unit.sh (sha 66fa4dae0ccb; base copy frozen_eco_unit.sh.orig sha 286b686af3cf = my arm-1 copy of the recipe 8749fba5...): two lines: mkdir/cp of block_M2.tsv into r1/blk before the route, and -e OT_HEI_BLOCK_DIR=/w/blk on the docker run. Unified diff: ~/KITLESS-ECO/arm_blk/frozen_eco_unit_blk.diff (below).
--- frozen_eco_unit.sh.orig	2026-12-21 02:24:38.765193945 -0800
+++ frozen_eco_unit.sh	2026-12-21 02:24:38.790031073 -0800
@@ -52,7 +52,7 @@
   PLAN=$R/plan_real
 elif [ $prc != 0 ]; then echo "B FAILED rc $prc (plan.log)"; exit 2; fi
 # C  (fixfz.sh recipe with this unit's paths; the route Tcl is the current rt's, freeze injected as in fixfz)
-W=$R/r1; mkdir -p $W/out; cp $R/base.odb $W/in.odb; : > $W/libs.txt; printf 'x\tx\tnone\n' > $W/cells.tsv
+W=$R/r1; mkdir -p $W/blk; cp $R/block_M2.tsv $W/blk/block_M2.tsv; mkdir -p $W/out; cp $R/base.odb $W/in.odb; : > $W/libs.txt; printf 'x\tx\tnone\n' > $W/cells.tsv
 python3 - "$DP" "$W" <<'PY'
 import sys
 dp, w = sys.argv[1:3]
@@ -77,7 +77,7 @@
 $RUN --mem 64 --threads 8 -- docker run --rm --network none --memory 64g --user $(id -u):$(id -g) -v $W:/w -v $DP:/dp:ro \
   -e OT_HEI_IN=/w/in.odb -e OT_HEI_CELLS=/w/cells.tsv -e OT_HEI_OUT=/w/out -e OT_HEI_LIBS=/w/libs.txt -e OT_HEI_THREADS=8 \
   -e "OT_HEI_EXTRA_NETS=$(cat $PLAN/nets.txt)" -e "OT_FZ_SKIP=$(cat $PLAN/fz_skip.txt 2>/dev/null)" -e OT_HEI_ALLOW_CONGESTION=50 \
-  -e "OT_HEI_FORCE_TOP=$(cat $PLAN/ft.txt 2>/dev/null)" $IMG $OR -threads 8 -no_init -exit /w/route.tcl > $W/route.log 2>&1
+  -e "OT_HEI_FORCE_TOP=$(cat $PLAN/ft.txt 2>/dev/null)" -e OT_HEI_BLOCK_DIR=/w/blk $IMG $OR -threads 8 -no_init -exit /w/route.tcl > $W/route.log 2>&1
 echo "C route rc=$? $(grep -h -E 'OT_FREEZE|OT_HEI_ROUTE_DONE|OT_HEI_ROUTE ceiling|DRT-0155' $W/route.log | tr '\n' ' ' | cut -c1-300)"
 [ -s $W/out/hei_routed.odb ] || { echo "C FAILED: no routed odb"; exit 4; }
 # GATE (COORD 12-18, the pv1a6ec9c2 trap: a reroute that lost bracketed net names left 94 nets WITHOUT WIRE while DRC and
Run dir: epyc14 .../KITLESS-ECO/hd_host_w_blk (hardlinked counted base.odb, kit, marks.json, netinfo cached), arm-1 dir hd_host_w kept untouched. rt/current now resolves to a newer rt (920cd88cb445) than arm 1 (1e08f0b7cf39): deviation, noted. Launch only after the arm-1 chain on epyc14 ends (one run per host) and after R2's OK.
PREDICTION: reroute completes (no DRT-1231), route.log shows 'blocked 1 rect(s) on M2' and 'obstructions base N written N temporary 1'; netcount PASS; thaw: n_changed = 1 (the ripped net5631, whose wiring now differs) and all other nets byte-identical; marker (Corner Spacing M2 near net5631) gone, 0 new markers (keep-all new vs base), judged real 0; route_bind drc 0; re-sign SIGNED, TT/FF not worse than counted (34.55 / -107.99), face guard not NOT-RUN, same profile; pins unchanged vs ports_HEAD.
FALSIFIER: marker reproduces (or any new marker, incl. one created by the detour), n_changed != 1 or any unrelated net changes, netcount FAIL, obstruction count differs from base (blockage left in the db), DRT-1231/DRT error, re-sign not SIGNED/face guard NOT RUN/timing worse: stop, no second try. Ran with a private patched script copy: hashes above.

## 2026-12-21T10:25:57Z KITLESS-ECO: hd_host_w blockage arm AMENDED per SIGN-QC-HEAD-R2 review (before launch)
R2: OT_HEI_BLOCK_DIR obstructions exist BEFORE route.tcl pin_access, so the earlier rect (52.331-52.411 x 197.460-197.550) would remove access points of the RESETN pin box (y 197.478-197.496). NEW rect, M2 only: x 52.349 52.393, y 197.496 197.532 (marker x +-18 nm, y from the pin top edge 197.496 up to marker top 197.514 + 18 nm); the whole pin box stays free. block_M2.tsv sha now 736f073de87c. Everything else as registered.
Falsifier ADDS (R2): DRT-1231 or any 'does not have access point' in route.log = stop; netdiff changed nets = net5631 only; obstruction count after route = base's and route_bind --base-odb clean; if the marker reproduces with this rect: stop, no rect growth without COORD.

## 2026-12-21T10:28:00Z KITLESS-ECO: qfd_tile_nl_a0c NOT STARTED (COORD condition 1 not met)
COUNT-AUDIT-REPAIR-RANK row: 2 real markers, two classes (Lef58EolKeepOut M2; Metal Spacing M4), nets per marker 1;1 = TWO nets to rip. COORD condition 1 requires one same-net class with a single net to rip; this unit has two markers of two different classes and two nets, so I stop and post, nothing staged or launched. If COORD wants the 2-net recipe pass anyway (B-prime rips 2 nets; kit gone, AGIdock record has the golden constraint.sdc so kitless.py applies; no top-level clock-tap pins per R2), say so and I register and run it on the host with most MemAvailable.

## 2026-12-21T10:37:27Z KITLESS-ECO: qfd_tile_nl_a0c BLOCKED at kitless.py (no sdc_lint donor)
Staged on intel3 (counted db 0e593a1b4435 sha-checked, record dir copied: constraint.sdc 1374 B, libs, 1_synth.v, 6_final.v/.def/.spef, signoff.json). kitless.py (rt 920cd88cb445) FAILED-INPUT: archived record has no insertion binding / ports: no sdc_lint context can be written. A donor sdc_lint.json (kit context) of this unit is needed. Read-only search for sdc_lint.json / stage2_kit* with qfd_tile_nl_a0c in the path on epyc9, epyc7, intel3, epyc10, epyc14, epyc13, epyc8 and AGIdock /archive: nothing. Missing donor: sdc_lint.json of the original kit (epyc9 QC-NLCORE/an/kit, gone). Not launched; no SDC/lint hand-written. Staging copy stays on intel3 .../KITLESS-ECO/qfd_tile_nl_a0c (about 0.5 GB).

## 2026-12-21T11:31:25Z KITLESS-ECO: hd_host_w blockage arm FALSIFIER HIT (marker reproduces); unit CLOSED, no third try
Arm 2 (hd_host_w_blk, epyc14, rt 197d7ff7c884, amended rect 52.349 197.496 52.393 197.532 M2): route.log "OT_HEI_ROUTE blocked 1 rect(s) on M2 from block_M2.tsv" and "obstructions base 3954 written 3954 temporary 1" (blockage applied and removed, count equals base); C rc=0, no DRT-1231; netcount PASS 186253/186253/0. D: new db bf5df02329ff drc_truth markers 307 class_a 230 real 1 (same as base), netdiff n_changed 0: even with the blockage the ripped net5631 came back with byte-identical wiring, so the Corner Spacing M2 marker is not produced by the net5631 wire the router lays (it is fixed by cell/pin geometry of the flop RESETN pin shape or the pin-access stub the router must reuse). Verdict hd_host_w: NOT REPAIRABLE by this frozen single-net recipe (2 arms: plain rip, M2 blockage); no export, no sweep, no count candidate. Remaining chain steps (E/F) of arm 2 are not used.
