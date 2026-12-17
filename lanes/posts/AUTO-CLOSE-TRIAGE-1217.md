- 2026-12-17 06:35 UTC (Dec 16 22:35 PST) AUTO-CLOSE-TRIAGE -> COORD  [stage-2 loop census, classification, epyc9 disk]
  Labels: EXTRACTED = read from files/ps/df on the host; ESTIMATE = my inference. Times UTC (host clock). NOTHING WAS STOPPED OR KILLED by this lane. Stop actions wait for COORD's answer (t56: COORD says converging, do not stop now).

0. HEADLINE
  - epyc9 /srv/opentallas-scratch2 free (EXTRACTED, df): 06:04Z 56.45 GB, 06:09 46.00, 06:14 42.94, then flat 42.94 (06:19, 06:24), 42.90 (06:29), 42.91 (06:32). The 13.5 GB drop in 06:04-06:14 was three writers (section 4). It stopped by 06:14; the free level has held since. Emergency watcher (stop t56 by exact identity if free < 33 GiB) ran every 2 min from 06:23: never fired.
  - 17 loops/ECO lanes found (13 stage2_close.py loops live, plus the QC slw_stm_v1 pads loop, plus 2 loops on intel2 that are hung). Two loops named in R80 are NO LONGER RUNNING: S81 leaf t3le ended exit 3 at 05:52Z (verdict text "register stage needed on 1978 setup ends", 14699 -> 14703 failing ends, register_unavailable: no run_kit.sh beside the kit) and kv3_pc_v1 (KV-OVF pc_r8f64_A) stage2_close exit 1 at 05:58Z with a JSONDecodeError traceback ("Expecting value: line 1 column 1") in the queue log.
  - ENOSPC finding (EXTRACTED, s2close.queue.log): stage2_close for t12le, t12, t69 and v6e crashed repeatedly (exit 1, "OSError: [Errno 28] No space left on device") and was restarted by the stage-2 queue each time from iteration 0. Their queue logs show the same "step 0 KEEP / step 1 RESTORE" lines 4-7 times over: the 2-3 h of CPU spent re-doing the same first steps is wasted. Disk-full on epyc9 is a cause of the "flat" look of those loops.
  - Top actions: (a) keep t56 and pc running to their iteration boundary; (b) the three t12 loops are one design on three process trees (duplicates, section 3); (c) five loops are beyond any ECO and belong to RTL/plan owners (v5n, v6e, hub_Wo, t12*, v6ne partly); (d) two intel2 loops are hung since Dec 12: stop candidates after COORD answers.

1. CENSUS (per loop). iter = iterations that wrote a sign-off (so0 not counted). "fail ends" = the loop's own count (setup ends below gate + internal FF hold ends) from s2close.queue.log; "sig" = signoff.json of the last finished iteration (EXTRACTED). Runtime at 06:05Z. CPU = container CPU% at 06:04Z (16 threads = about 1600%). Kit stage 1 for all: route_done, stage1/signoff.json NOT SIGNED (minimal profile); count status per ledger known only for t56 (count-audit: counted at stage 1 since 12-09 17:05, not signed, equivalence pending, owner S81-WIDEN-BIND; do not delete its base).
  Unit = ot-heavy unit; pid/start in UTC; cwd = '(unreadable)' where /proc/pid/cwd was not readable by my user, argv in section 5.

  A. pc  kv3_pc__cl5a95b461__r882954158 (epyc9) unit oth-ubuntu-1460025-1797381844, pid 1460549 start Dec 16 00:44:05, 29.4 h, container prd-s2eco-...-863228 1581% CPU, 52 GB RSS.
     iters 0-4 done, i5_clock in incremental route since 04:27 (route.log 'elapsed 49:54' at last heartbeat).
     fail ends: 2061 -> 2044 (KEEP) -> 2035 (KEEP) -> 2037 (RESTORE) -> 1440 (clock KEEP) -> 1370 (clock KEEP). margin ps: -113.1 -> -109.2 -> -90.8 -> -90.7 -> -33.33 -> -33.27.
     sig: i3 TT WNS -46.83 (2 ends below -42), FF hold WNS -101.5, 1448 violators; i4 TT -46.87, hold 1378 violators, hold TNS -7629 -> -6619 (-13%).
     verdict: no final yet (S2CLOSE.json is written at exit). Last finished record of this lineage (12-15 15:56, gen s2r1x3): "register stage needed on 45 setup ends"; that register stage was done (this kit is the 4th register regeneration, gen__s2r1__s2r1__s2r1__s2r1). Now only 2 setup ends remain (WNS -46.9 vs gate -42); the open work is hold: 1378 internal FF hold ends.
     disk: s2close 62.6 GB; about 10 GB per iteration (ESTIMATE).
     class: SLOW-CONVERGING on count (-4.8% last), FLAT on margin (-33.33 -> -33.27, +0.2%). Stop-if-flat rule NOT met (verdict is not 'register stage needed' now). Next: i5 clock chain round on the 1370 hold ends; the sign-off after i5 decides.

  B. t56  ot_s81sl_leaf__t56 (epyc9) unit oth-ubuntu-911185-1797287318, pid 911491 start Dec 14 22:28:39, 55.9 h, container prd-s2eco-dp_ot_s81sl_leaf__t56-1670202 1582% CPU, 59 GB RSS. Kit PLACE-S81-LEAF/d56-court/ot_s81sl_leaf__t56/kit/gen__s2r0__s2r1/ot_s81sl_leaf__t56.
     fail ends: 12775 -> 12757 (setup KEEP) -> 12755 (setup KEEP, flat) -> [i2_setup rc 3, no result] -> 12478 (clock KEEP, -2.2%) -> 4175 (clock KEEP, -66.5%). margin ps: -519.3 -> -263.8 -> -263.8 -> -117.0 -> -88.2.
     sig i4 (Dec 15 14:37): TT WNS -89.4 (91 ends below -42, 848 violators); FF hold (signoff hold_ff) WNS -428 (5103 violators) vs i3 -252 (13206): see the FF-hold note in section 6.
     i5_clock: incremental route running, 49 min into it at 05:55 heartbeat; no sign-off yet.
     verdict: none yet.
     disk: tree 142.9 GB (du, 06:07Z): i0 17.4, i1 17.4, i2 5.8, i3 19.7, i4 20.0, i5 8.1 GB so far (about 14-20 GB per full iteration). Wrote about 2.5 GB to its container so far this run (docker BlockIO).
     stage 1: route_done, EQUIVALENCE_PENDING, NOT SIGNED; COUNTED at stage 1 (count-audit, Dec 17 06:2x): its base dir is the counted database: never delete, copy with sha256 manifests.
     class: CONVERGING. Per COORD: let i5 finish its sign-off, stop at the iteration boundary by exact unit, verified-copy to intel3, resume from the last kept iteration. Emergency stop only if free < 33 GiB (watcher armed, not triggered).

  C. t12le  ot_s81sl_leaf__t12, kit S81-DISPATCH/eco_t12le/kit (epyc9) unit oth-ubuntu-516798-1797475542, pid 518564 start Dec 17 02:45:45, 3.3 h (4th stage-2 queue start of the day), container prd-s2eco-dp_ot_s81sl_leaf__t12-4026944 1604% CPU, 44 GB RSS.
     fail ends: 7991 -> 7979 (setup KEEP, -0.2%) -> 7976 (setup RESTORE) -> 9385 (clock RESTORE, +17.6%); i3_pads running.
     sig: so0 TT WNS -199.2 (83 ends below -42), FF hold -128.9 / 8904 violators; i0 TT -186.2, i1 TT -206.6.
     verdict: none yet. disk: s2close 45.0 GB.
     class: FLAT (7991 -> 7979 -> 7976 over 2 iterations: -0.2%, -0.04%), setup and clock levers exhausted without gain; ESTIMATE: hold-dominated (8900 internal hold ends) and likely needs a plan/clock change, not more ECO.

  D. t12  same design ot_s81sl_leaf__t12, kit S81-DISPATCH/eco_t12/kit (epyc9) TWO live loops on one kit: (D1) pid 1848511 start 03:15:47 --out kit/s2close (unit oth-ubuntu-1885587-1797477399, ot-run pid 1885587), (D2) pid 1889392 start 03:16:40 --out kit/s2close_resume1 --first-signoff .../i0_setup/eco/so_out (resume of D1's i0_setup); 2.8 h; D2 sign-off so_910452 started 05:46 (4.7 GB RSS, 100% CPU), so no ECO container at the moment.
     fail ends (D1): 7990 -> 7978 (KEEP) -> 7981 (RESTORE, +0.04%). 7 identical restarts of those two lines in the queue log (ENOSPC).
     sig so0 TT -199.25 (83 ends), FF hold -128.9 / 8903.
     class: FLAT, DUPLICATE of C (same design name dp_ot_s81sl_leaf__t12, same start data) and D1/D2 are duplicates of each other. ESTIMATE: three processes are re-deriving the same answer. 

  E. t69  ot_s81sl_leaf__t69 (epyc9) kit S81-LANE/t69r/gen/ot_s81sl_leaf__t69, pid 2534231 start 03:30:48, 2.6 h, unit oth-ubuntu-2533443-1797478247 (hold_eco container otc-1124732-28149, 100% CPU, 9 GB).
     setup is CLOSED: earlier iterations TT WNS -94.4 -> -44.8 -> -32.8, ends below -42: 33 -> 3 -> 0. fail ends now all internal FF hold: 7790 -> 7766 -> 7736 -> 7735 (-0.01% last step); margin -207.79 flat for 3 kept steps. Latest run's step 0: RESTORE "no open_signal_pins count (base has 1036)". Directory shows i1_register / i2_clock / i3_clock started then killed.
     verdict: none; NOT 'register stage needed' (setup is passing). disk: s2close 25.8 GB.
     class: FLAT on hold (7790 -> 7735 over 3 steps, -0.7% total). Hold -208 ps on 7.7k ends is a clock/skew or plan problem, not a pad ECO. Next: more clock/pads rounds, expected to restore again.

  F. v6e  kv3_pv_v6e kit KV-PV-STRAP/kv3_pv_v6e/kit (epyc9) unit oth-ubuntu-516369-1797475542, pid 517663 start 02:45:43, 3.3 h, container prd-s2eco-dp_kv3_pv_v6e-2651488 1587% CPU, 86 GB RSS (largest memory), wrote 4.0 GB so far.
     fail ends 7974 -> 7984 (setup RESTORE, +0.13%); i1_clock / i2_pads started 03:33 with no sign-off yet; earlier run died (exit 1, ENOSPC at i2_pads; 'route killed without an error' attempt 1 of 3).
     sig so0 TT WNS -961.7 (4455 violators, 2520 ends below -42), FF hold -166.4 / 5771; TT TNS -475k.
     class: DIVERGING/FLAT (one finished iteration, +0.13%). ESTIMATE: WNS -962 ps on a 833 ps kit period is beyond ECO reach. disk: s2close 44.0 GB.

  G. v8  kv3_pv_v8: (G1) pid 1492818 start 05:54:47 kit/s2close (so0 re-measure running, 0.2 h); (G2) pid 2093679 start 03:20:56, --kit relay/kv3_pv_v8 --out relay/.../s2close_resume1 --steps clock, 2.7 h (ot-run 2087466, unit LANE KV-PV-STRAP); i0_clock no sign-off. Duplicate pair on one design; the loop printed ADVISORY "clock lever limited: --out is not under --kit" for G1. so0 (04:57) TT WNS -242.6 (317 ends below -42), FF hold -130.4 / 5636 ends. Too early to classify (0 iterations with a result). 

  H. v6n  kv3_pv_v6n (epyc7) pid 2519947 start 05:02:56 (unit oth-ubuntu-2518721-1797483774), 1.0 h, so0 sign-off running, no data.
  I. v5n  kv3_pv_v5n (epyc7) pid 3836306 start 02:07:40 (oth-ubuntu-3835275-1797473259), 3.9 h: so0 TT WNS -1581.8 ps, 6136 violators (4500 ends below -42), FF hold -292.6; i0_setup running (hold_eco_internal_route container, 1066% CPU). Beyond ECO.
  J. v6ne kv3_pv_v6ne (epyc8) pid 2582538 start Dec 15 11:20:13 (oth-ubuntu-2581725-1797333612), 42.8 h, container prd-s2eco-...-1286188 (1290% CPU since 02:59Z).
     fail ends 8782 -> 8536 (-2.8%) -> 8520 (RESTORE) -> 7956 (clock KEEP, -6.8%). i3_clock running. sig i2: TT WNS -150.7 (352 ends below -42), FF hold -137.1 / 8311. class: SLOW-CONVERGING (-6.8% last kept). disk n/a (epyc8 431 GB free).
  K. hub_Wo kv3_hub_Wo (epyc10) pid 3570737 start Dec 15 14:18:05 (oth-ubuntu-3569947-1797344284), 39.8 h: one finished iteration, 4204 -> 4183 (-0.5%, KEEP); i1_setup sign-off running since 03:26. TT WNS -1417 ps (1130 ends below -42), FF hold -184. class: FLAT (1 iteration), beyond ECO. epyc10 342 GB free.
  L. col_h9_r1__t1__cl49d7a23e__pv49636389 (intel2) pid 152380 start Dec 11 05:50:59 (oth-ubuntu-151303-1796997058), 136 h, and M. ot_s81sl_leaf__t15 (intel2) pid 3931026 start Dec 11 05:39:05 (oth-ubuntu-3929874-1796996344), 136 h: 0.0% CPU, no container running; last queue-log line Dec 12 10:15 "route killed without an error (attempt 1 of 3)". L did one KEEP (5119 -> 5098) then i1_clock died; M died in i0_clock. Their hold_eco_internal_run children (pids 3758368, 3758542 from Dec 12 02:15; 1377808 from Dec 9) also have 0.0% CPU. HUNG: no progress for 4.5 days. No disk effect on epyc9.
  N. QC slw_stm_v1__cle34a73c3 (lane SIGN-QC-HEAD-R2, epyc9, ot-run 1546419 on s2close/i2_pads, unit oth-ubuntu-1550380-1797476935, started 03:08:49): pads loop, a QC sign-off input. fail ends 6 -> 2 -> 1 (pads KEEP, margin -10.27 -> -1.73 -> -0.81); sign-off of i2_pads/eco_try2 running (100% CPU). class: CONVERGING, about to close. disk: s2close 91.0 GB (i0_pads 24.2, i1_pads 24.2, i2_pads 34.5): the single biggest writer in the 06:04-06:14 window.

2. CLASSIFICATION
  converging (falling > 5%/iter): t56 (-66.5% last), v6ne (-6.8% last kept; slow), slw_stm_v1 (6 -> 2 -> 1).
  slow/borderline: pc (count -4.8%, margin flat; setup nearly closed).
  flat (|change| < 2% over 2 iterations): t12le, t12 (D1, D2), t69 (hold), hub_Wo (1 iteration so far), v6e (1 iteration, +0.13%).
  diverging: none over a full kept iteration; t12le clock step RESTORED +17.6% (rejected by the keep rule, so no harm).
  verdict 'register stage needed' (own text, finished records): t3le (05:52Z today, now finished) and the earlier gens of pc and t6; none of the LIVE loops has written a verdict yet (S2CLOSE.json is written only at exit).
  too early: v8 (G1, G2), v6n.
  hung: intel2 L, M.
  beyond ECO by magnitude (ESTIMATE): v5n (-1.58 ns, 4500 ends), hub_Wo (-1.42 ns, 1130 ends), v6e (-0.96 ns, 2520 ends), t12/t12le (8900 hold ends at -129 ps).

3. RECOMMENDATION PER LOOP (stop-if-flat rule: flat >= 2 iterations AND own verdict 'register stage needed'; stopping only by exact unit and ONLY after COORD answers)
  - pc (A): CONTINUE to the i5 sign-off. Rule not met (verdict not 'register stage needed'; 2 setup ends left). Move off epyc9 at the next iteration boundary if disk needs it (62.6 GB).
  - t56 (B): per COORD: CONTINUE to i5 sign-off, stop at the iteration boundary by exact unit (pid 911491 start Dec 14 22:28:39 + container prd-s2eco-dp_ot_s81sl_leaf__t56-1670202), verified copy to intel3, resume from last kept iteration. The base dir is the counted database. Emergency (free < 33 GiB): stop immediately, accept losing i5.
  - t12le (C), t12 D1, D2: three loops on one design. Recommend COORD pick ONE (suggest C, the only one with an ECO container running, or D1) and stop the other two by exact unit: C-vs-D identities: D1 pid 1848511 start Dec 17 03:15:47 (unit oth-ubuntu-1885587-1797477399); D2 pid 1889392 start 03:16:40 (same unit tree). Flat >= 2 iterations. Verdict 'register stage needed' is not yet written, so the rule does not authorise me; this needs COORD's say-so. Also route the 8900-hold-end finding to the S81 plan owner.
  - t69 (E): CONTINUE one more round, then route to the clock/PD owner: hold -208 ps flat on 7.7k ends is not a pad ECO. Not eligible for stop under the rule (setup closed, verdict not register).
  - v6e (F): ROUTE TO RTL OWNER (WNS -962 ps); continue its pending i1/i2 steps only if COORD wants the result; it is the largest memory user on epyc9 (86 GB). Candidate to MOVE off epyc9.
  - v8 (G1/G2): duplicate pair. Recommend COORD keeps G2 (clock-only, started earlier) and stops G1 once so0 is done, OR keeps G1 with its default --out; note the loop's own advisory that G2's --out outside the kit limits the clock lever. Decision for COORD.
  - v6n (H): CONTINUE (1 h old, no data). v5n (I): ROUTE TO RTL OWNER (-1.58 ns, 4500 ends); its host epyc7 has 1.2 TB, so no disk risk.
  - v6ne (J): CONTINUE (epyc8, converging slowly). hub_Wo (K): CONTINUE to its i1 result; if i1 is again flat (< 2%), ROUTE TO RTL OWNER (-1.4 ns).
  - L and M (intel2, hung 4.5 days): STOP candidates by exact unit after COORD answers: pids 152380 (start Dec 11 05:50:59) and 3931026 (start Dec 11 05:39:05); their stale hold_eco children are 0% CPU. Nothing to gain.
  - N (QC slw_stm_v1): CONTINUE (closing). After it ends, ask its lane to free i0_pads and i1_pads (24 GB each) if the sign-off keeps i2 only: that lane owns the call.
  - MOVE OFF epyc9 candidates, by disk: t56 (143 GB tree, counted), N slw_stm_v1 (91 GB, QC), pc (63 GB), t12le (45 GB), v6e (44 GB), t12 (30 GB + 6.6 GB), t69 (26 GB). Targets: epyc13 (541 GB free, no stage-2 loop), intel3 (423 GB free, no stage-2 loop). Moves only at iteration boundaries.

4. epyc9 FREE SPACE AND WRITERS (EXTRACTED)
  df of /srv/opentallas-scratch2 (avail GB): 06:04:24 56.45 | 06:09:26 46.00 | 06:14:30 42.94 | 06:19:33 42.94 | 06:23:00 42.94 | 06:24:36 42.94 | 06:26:40 42.94 | 06:28:31 42.92 | 06:29:40 42.90 | 06:30:22 42.90 | 06:32:13 42.91.
  Top writers by unit over the 06:04-06:14 window (files modified in the last 12 min, size sum, EXTRACTED at about 06:16Z; closest available proxy for bytes written, since docker BlockIO does not count bind-mount writes and /proc/pid/io is not readable for root-owned processes):
   1. SIGN-QC-HEAD-R2 slw_stm_v1__cle34a73c3/s2close (unit oth-ubuntu-1550380-1797476935): 9.75 GB / 12 min
   2. S81-DISPATCH/eco_t12/kit (D1/D2 and their sign-offs, units oth-ubuntu-1885587-1797477399 and oth-ubuntu-1888334-1797477399): 4.38 GB / 12 min
   3. KV-PV-STRAP/relay/kv3_pv_v8 (G2, unit oth-ubuntu-2087466...): 1.63 GB / 12 min
   Sum 15.8 GB against a measured df drop of 13.5 GB (06:04-06:14). Writes then ceased: 06:14-06:32 shows only -40 MB.
  Container BlockIO at 06:04Z (cumulative, partial: cannot see bind mounts' write path fully): v6e 3.98 GB, t56 2.53 GB, pc 2.13 GB, t12le 1.14 GB; the dpkit t6 container wrote 25 MB.
  Per-loop disk written per hour (ESTIMATE, s2close du / runtime of the current loop): pc about 2.1 GB/h (62.6 GB / 29.4 h); t56 about 1.5 GB/h of loop life (82 GB s2close / 55.9 h); bursts of 10-34 GB per iteration inside route/sign-off steps. Iteration size: t56 14-20 GB, pc about 10 GB, N 24-34 GB.
  No other process on epyc9 touched the disk by more than 100 MB in 10 min in my scan roots (S81-DISPATCH, KV-PV-STRAP, PLACE-S81-LEAF, S81-LANE, PC-REBUILD, SIGN-QC-HEAD-R2, KV-OVF); other roots (kw43-wave, DIE-S1-OTHERS, S81-WIDEN-BIND, COL-CREDIT) were not scanned in the 2-min watcher.
  Hygiene (EXTRACTED, ps): epyc9 still carries ot-run wrappers from Dec 8 and Dec 12 (S81-WIDEN-BIND chanJ t11/t24/t44/t68/t71, kw43-wave items, DIE-S1-OTHERS t4sb chainSb x11): not stage-2 loops, not touched, flagged for the owners.

5. EXACT IDENTITIES (EXTRACTED: pid | start | unit | host | kit; argv head = python3 -I .../rt/<tree>/tools/die_plan/stage2_close.py run --kit <kit> --base <kit>/run/results/asap7/dp_<name>/base --name dp_<name> --threads 16)
  1460549 | Dec 16 00:44:05 | oth-ubuntu-1460025-1797381844 | epyc9 | PC-REBUILD/kv3_pc__cl5a95b461__r882954158_rb1/gen__s2r1__s2r1__s2r1__s2r1/kv3_pc__cl5a95b461__r882954158 (rt/f50872147635)
  911491  | Dec 14 22:28:39 | oth-ubuntu-911185-1797287318  | epyc9 | PLACE-S81-LEAF/d56-court/ot_s81sl_leaf__t56/kit/gen__s2r0__s2r1/ot_s81sl_leaf__t56 (rt/current)
  518564  | Dec 17 02:45:45 | oth-ubuntu-516798-1797475542  | epyc9 | S81-DISPATCH/eco_t12le/kit
  1848511 | Dec 17 03:15:47 | oth-ubuntu-1885587-1797477399 | epyc9 | S81-DISPATCH/eco_t12/kit (--out default)
  1889392 | Dec 17 03:16:40 | (same ot-run tree) | epyc9 | S81-DISPATCH/eco_t12/kit --out s2close_resume1 (argv has --first-signoff .../i0_setup/eco/so_out)
  2534231 | Dec 17 03:30:48 | oth-ubuntu-2533443-1797478247 | epyc9 | S81-LANE/t69r/gen/ot_s81sl_leaf__t69
  517663  | Dec 17 02:45:43 | oth-ubuntu-516369-1797475542 | epyc9 | KV-PV-STRAP/kv3_pv_v6e/kit
  1492818 | Dec 17 05:54:47 | oth-ubuntu-1492082-1797486886 | epyc9 | KV-PV-STRAP/kv3_pv_v8/kit
  2093679 | Dec 17 03:20:56 | (LANE KV-PV-STRAP, ot-run 2087466) | epyc9 | KV-PV-STRAP/relay/kv3_pv_v8 --steps clock
  2519947 | Dec 17 05:02:56 | oth-ubuntu-2518721-1797483774 | epyc7 | KV-PV-REBUILD/c5_v6n_p9r2/gen/kv3_pv_v6n
  3836306 | Dec 17 02:07:40 | oth-ubuntu-3835275-1797473259 | epyc7 | kw43-wave-1109/.../KV-PV2NE/kv3_pv_v5n_1216002621/gen/kv3_pv_v5n
  2582538 | Dec 15 11:20:13 | oth-ubuntu-2581725-1797333612 | epyc8 | KV-PVPC/sibF8hub/kv3_pv_v6ne/work/gen__s2r1/kv3_pv_v6ne
  3570737 | Dec 15 14:18:05 | oth-ubuntu-3569947-1797344284 | epyc10 | KV-LANE/hubWo_route/work/gen/kv3_hub_Wo
  152380  | Dec 11 05:50:59 | oth-ubuntu-151303-1796997058  | intel2 | AUTO-CLOSE/snap/col_h9_r1__t1__cl49d7a23e__pv49636389-route-tolerant-swine-3009836-1796972298
  3931026 | Dec 11 05:39:05 | oth-ubuntu-3929874-1796996344 | intel2 | AUTO-CLOSE/snap/ot_s81sl_leaf__t15-route-tolerant-swine-787668-1796973892
  (before any stop the full identity, pid + start + cwd + full argv, is printed again and re-read; no pattern match is ever used.)

6. FF-HOLD NOTE ON t56 (COORD asked: does the loop's keep rule look at FF hold?)
  EXTRACTED: stage2_close.py gain() judges each step on min(TT setup margin, internal FF hold margin) plus the failing-end count of setup ends and internal FF hold ends; a step is rejected if "internal hold passed before and fails now", and the per-dimension branch accepts a step only if the other dimension does not lose more than 2.0 ps. So the keep rule does look at FF hold, but at INTERNAL FF hold only (port-start hold is "parent, never counted" by design).
  EXTRACTED: signoff.json internal_hold for t56: i3_clock WNS -88.59 ps / 12274 violators; i4_clock WNS -88.24 ps / 4084 violators. So the internal FF hold improved in count (-67%) and stayed at -88 ps.
  ESTIMATE: the -252 -> -428 ps move in the headline hold_ff check (and its 13206 -> 5103 violators) is therefore carried by non-internal ends (port-start hold ends, which the loop excludes), not by the register-to-register hold the loop tunes. I did not open the path tables to confirm which endpoints produce -428; that needs a read of i4_clock/eco/so_out/ff/ep_ff.tsv by the S81 owner. If port hold ends were created by the clock-chain insertion (they move with the clock), the parent will see them: worth one check before the t56 result is exported.

7. NEXT (this lane)
  - watcher on epyc9 free runs every 2 min for about 2 h from 06:23Z (60 samples; it also holds the t56 emergency stop); I will report any fall below 40 GB immediately.
  - at the t56 and pc iteration boundaries: identity print, stop only on COORD's go (t56: already given), verified copy plan to intel3 with sha256 manifests at both ends.
  - awaiting COORD on: (1) the three t12 duplicates, (2) v8 duplicate pair, (3) intel2 hung loops, (4) whether to move v6e / N off epyc9.

9. LATER EVENTS 06:41-07:12Z (EXTRACTED unless marked)
  Relaunch finding (root cause of stops that undid themselves): the stage-2 queue (stage2_queue.sh) relaunches a kit whose stage2_close exits. After my D1/D2/G2 stops and the owners' own stops of v6e and t12le, the queue relaunched v6e (unit oth-ubuntu-896633-1797490301), t12 duplicate D (oth-ubuntu-897436-1797490302) and t12le at 06:51:42; it had relaunched kv3_pc_v1 A/B at 06:09:41. The documented cancel is the marker file KIT/.no_stage2 (stage2_queue.sh lines 28 and 77: "dropped from stage 2"). RULE (COORD broadcast): write .no_stage2 in the kit dir BEFORE every deliberate stop.
  Markers written by this lane: kv3_pc_v1 A and B kits (KV-OVF/pc_r8f64_{A,B}/gen/kv3_pc_v1__cl7f648944__r8f64f1de3), S81-DISPATCH/eco_t12/kit, eco_t12le/kit, KV-PV-STRAP/kv3_pv_v6e/kit, KV-PV-STRAP/relay/kv3_pv_v8 (G2), S81-LANE/t69r/gen/ot_s81sl_leaf__t69, the t56 kit (gen__s2r0__s2r1). pc's kit carries one from KV-PV-REBUILD. G1's kit (kv3_pv_v8/kit) has none (keeper). Nothing relaunched after the markers (checked 07:08: no stage2_close for t56, t69, t12, t12le, v6e, kv3_pc_v1).
  More stops (ot-heavy-stop, exact unit, --who AUTO-CLOSE-TRIAGE, identity printed, verified gone):
   kv3_pc_v1 A: unit oth-ubuntu-2408293-1797487781, python pid 2409216 start 06:09:42, stopped 06:52:24.
   kv3_pc_v1 B: unit oth-ubuntu-2408515-1797487781, python pid 2409480 start 06:09:43 (+ container so_2409602), stopped 06:52:24.
   t69: unit oth-ubuntu-2533443-1797478247, pid 2534231 start 03:30:48 (+ container prd-s2eco-dp_ot_s81sl_leaf__t69-1124418), stopped.
   t12 duplicate D relaunch: unit oth-ubuntu-897436-1797490302, pid 898370 start 06:51:43, stopped.
   v6e relaunch: unit oth-ubuntu-896633-1797490301, pid 896633 start 06:51:41 (+ so_897993 tt/ff), stopped.
   t12le relaunch: unit oth-ubuntu-897490-1797490302 had already exited (0 scopes).
   t56: loop pid 911491 (start Dec 14 22:28:39, unit oth-ubuntu-911185-1797287318) ended exit 143 at 06:54:23, stopped by my 2-min watcher at free < 33 GiB (35.4 GB). NOTE my threshold was 33 GiB, 2.4 GB above COORD's 33 GB. Orphan i5 sign-off containers so_305251 tt/ff then stopped by unit. i5 result lost (accepted by COORD); last kept iteration = i4_clock (TT WNS -89.4 ps, 4175 failing ends).
  t56 verified move: via AUTO-CLOSE-TRIAGE/move_t56.sh pre/copy/verify: 715 files, sha256 identical at both ends (VERIFIED, 07:08:41). Target intel3 /srv/opentallas-scratch2/claude/T56-S2CLOSE-MOVE-1217/PLACE-S81-LEAF/d56-court/ot_s81sl_leaf__t56/ (3 s2close dirs + queue logs + 3 .rt_pin_run.json; lease written). Source dirs freeable by the disk lane (113 GB): .../PLACE-S81-LEAF/d56-court/ot_s81sl_leaf__t56/kit/gen__s2r0__s2r1/ot_s81sl_leaf__t56/s2close (88.5 GB), .../kit/gen__s2r0/.../s2close (18.5 GB), .../kit/gen/.../s2close (6.0 GB). Counted base untouched. Resume from i4 on the copy; the .no_stage2 stayed in the source kit dir.
  G1 identified as the 'relay writer': kv3_pv_v8/kit/s2close is a symlink to relay/kv3_pv_v8/s2close (G1 pid 1492818 start 05:54:47, unit oth-ubuntu-1492082-1797486886, so0 re-measure). Keeper.
  epyc9 free trajectory (GB): 06:04 56.45 | 06:09 46.00 | 06:14 42.94 | 06:32 42.91 | 06:34 42.50 | 06:37 39.83 | 06:40 43.03 | 06:43 39.22 | 06:50 36.12 | 06:56 32.50 | 06:57 31.84 | 06:58 32.14 | 07:09 32.14 (flat).
  31 GB trigger armed (G1 so0 first, then pc if its owner has not stopped it). pc copy script staged (AUTO-CLOSE-TRIAGE/move_pc.sh) but NOT run; target epyc8 (403 GB free at 07:12, 95% used), not intel3 (97%, 130 GB free: an unexplained 391 -> 130 GB fall in 30 min, asked the disk lane).

10. STAND-DOWN 07:18Z (COORD / disk lane)
  Disk lane freed the t56 s2close dirs (counted base and the one counted eco/in copy untouched, COORD option b), eco_t12le and t29. epyc9 free, EXTRACTED df: 07:12 32.15 GB | 07:14 47.74 | 07:16 99.26 | 07:18 185.49 GB. The 31 GB trigger (fast2.sh) was stopped by exact pid 565961 after the df read at 07:18:01. It never fired.
  Final epyc9 free trajectory, 06:04-07:18Z: 56.45 -> 42.94 (06:14) -> 42.91 (06:32) -> 39.83 (06:37) -> 43.03 (06:40) -> 39.22 (06:43) -> 36.12 (06:50) -> 31.84 (06:57, minimum) -> 32.15 (07:12) -> 185.49 (07:18).
  Open items: pc keeper (KV-PV-REBUILD, i5 route running, pc copy to epyc8 staged as move_pc.sh, NOT run; KV-PV-REBUILD already placed a pc rb1 copy on intel3); G1 v8 so0 keeper; v5n and v6e route-to-RTL decisions with their owners; QC slw_stm_v1 finished 06:28Z.
