
## 20:34 PST
- Route workspace built on epyc7 and intel3 (/srv/opentallas-scratch2/claude/COL-REBUILD/op): copy of the S81-COL route and check scripts, all S81-COL-WAVE paths moved under op/, inner cuts of the counted cores + the D2 cores (op/cuts, 23 files). S81-COL files not changed. Hub launcher: evidence/COL-REBUILD/run/oproute.sh HOST UNIT (needs PICTURE_OK).
- Pre-route stage: pv81a5dbf4 (intel3) and pvf1445dce (epyc7) passed cut list, die pads and pg_core_links; signal-short recount running. No column routed or signed.
- Open: fit check of the new cores' clock pins covers only the remaining ot_s81_sstn_base566 instances, not *_d3 / *_x2c3 / payload536_d2m3 etc.; the merged DRC set needs the D2 core databases, which are not booked.

## 20:43 PST
- BLOCKER: pre-route recount shorts2.py (TOOLFIX) crashes on pvf1445dce (getLayerRule AttributeError, fails closed). Sent to TOOLFIX a7e66d1266e8c6f3e; not edited here. pv81a5dbf4 recount still running.

## 20:49 PST
- D2 preps done (READY-FOR-PICTURE): pv81a5dbf4 pvf1445dce pv291547b4 pvee6f8140 pv22267ca0 pvf9acce4c; pvc6132d1e still running. Their pre-route stage waits for TOOLFIX shorts3.py (auto2 runs cut list and die pads meanwhile; recount fails closed).
- Launched D2 preps: pv110cabb8 pv37074264 (intel2), pv8995e794 pvfb42a1ad (epyc7).

## 20:59 PST
- pvee6f8140: pre-route passed; 5 column views checked against core metal and added to op/wv/core_missing.json (front_roots 1 piece on pin x0[124], cfg7_seq_bfp pins q4[4] q3[64]; bf16 has 2 view pins outside core metal, not resolved); picture viewed; route submitted epyc7 100 GB, queued for memory (asked FLEET).

## 21:15 PST
- pvee6f8140 route: moved epyc7 -> epyc8 (FLEET), shas equal; queued in ot-heavy on epyc8 for memory.
- pre-route: pv291547b4 recount stopped rc 7 (0 shorted nets, 1 net near added metal by the +-200 nm patch approximation); waits for TOOLFIX shorts3.py with the two crash cases.
- FLEET: no new routes on intel2; ask before routes 3-6.

## 21:19 PST
- pvee6f8140 route ADMITTED and running on epyc8 (first route of this lane). intel3 not used; partial copy left at intel3 prep/pvee6f8140 (77 MB, not deleted). Ask FLEET before route 2.

## 21:50 PST
- TOOLFIX shorts3.py (sha 1557792d0196) released: crst2.sh now uses it with its gate SHORTS VERDICT PASS (the shorts2 near-patch count is no longer a stop, per TOOLFIX; shorts3 reads exact patch rects). Old script kept as run/crst2.shorts2-old. Rerunning pre-route for pv291547b4 pv22267ca0 pvf9acce4c (intel2), pv81a5dbf4 pvc6132d1e (intel3), pvf1445dce (epyc7).

## 22:45 PST
- shorts3 VERDICT PASS: pvf1445dce pv81a5dbf4 pv291547b4 pv8995e794 (+pvee6f8140 earlier); pictures viewed, PICTURE_OK written. New view fingerprints (payload536_d2m3, payload536_d3, cfg7_seq_bfp d6ed) being compared with core metal.
- pvee6f8140 first route pass still running on epyc8.

## 22:56 PST
- Routes: pvee6f8140 (epyc8, running), pvf1445dce (epyc8, admitted 22:51), pv8995e794 (epyc14, queued). Kits copied with equal shas; core_missing 5f8ee0f31d42 on all route hosts. pv81a5dbf4 pv291547b4 wait for a FLEET host (ask when a 90 GB prep ends).
- Partial unused copy also at epyc10 prep/pv8995e794 (not deleted).

## 23:00 PST
- Four routes: pvee6f8140 pvf1445dce pv81a5dbf4 (epyc8, running), pv8995e794 (epyc14, queued). Ready and waiting for a host: pv291547b4, pvc6132d1e (picture viewed). Pre-route pending: pv22267ca0 pvf9acce4c pvfb42a1ad pv110cabb8; prep pv37074264 running. No new preps until routes catch up.

## 23:25 PST
- Admitted: pvee6f8140 pvf1445dce pv81a5dbf4 (epyc8), pv8995e794 (intel3). Queued for memory: pvc6132d1e (epyc13), pv291547b4 (epyc7). Partial unused copies, not deleted: intel3 prep/pvee6f8140, epyc10 prep/pv8995e794.partial or prep/pv8995e794, epyc7 prep/pv291547b4.viewonly.

## 23:32 PST
- Ready for route (picture viewed, views all known): pvfb42a1ad (kit epyc7), pv22267ca0 (kit intel2). pvf9acce4c recount running; pv110cabb8 pv37074264 pre-route running. Queued: pvc6132d1e (epyc13) pv291547b4 (epyc7).

## 23:36 PST
- pv291547b4: epyc7 route waiter withdrawn on FLEET order (never admitted); kit on epyc7; re-queue when FLEET says.

## 27 Dec 00:45 PST
- pv8995e794: first pass on intel3 FAILED 00:14, DRT-1231 "no access point" on flop u_bound.u_u_r0_u_y_rt_4a_1.u.o[1] RESETN. pin_access had stored an M1 access point for it; no other flop of that master lacks one; root cause NOT found. Fix: flop moved 1 site left in adopt/reviewed.odb (swaps with a FILLERxp5, now R variant). New reviewed sha ef34b05a; old = reviewed.pre-move.odb 1db7beaf; failed run kept as kit/s2/eco.fail1, c3_adopt.fail1. Not yet rerun: asked FLEET for a host. Placement/power gate runs at the rerun's insert step; not yet run.
- pvee6f8140: first pass routed (123 markers, to the repair rounds); "rc 4 refused pg_obstructions_left" is the expected die-pad case, padfin.py running.
- pvf1445dce, pv81a5dbf4: first pass running. pvc6132d1e queued epyc13.
- Pre-route VERDICT PASS: pvf9acce4c, pv110cabb8, pv37074264 (new-view comparison and pictures still to do).

## 27 Dec 00:35 PST
- pv110cabb8, pv37074264, pvf9acce4c: viewed, PICTURE_OK; ready to route, waiting for hosts (FLEET: ask again 01:45).
- pv110cabb8 views compared with counted cores (cfg7 13ae, cfg7_bfp ba6f, qbank_N 7aed, col3_c 9228, node_NNfd 8b35): uncovered M4 core metal cfg7_bfp 18, col3_c 14, qbank_N 3 pieces; added to the lane's own core_missing (sha 0af51a51404b, old 5f8ee0f3 kept). node_NNfd: 1 of 2 view pins lies outside core metal (not resolved; same kind of note as bf16_half 0ac6).

## 27 Dec 01:00 PST - FLOW GAP, affects every rebuilt column (also in S81-COL.md)
- Cause (MEASURED): swapcore keeps old wiring; wires cross the new core's M4/M5 obstruction; only nets in w/o/v4nets.txt are released. pvee6f8140: 125 surviving overlap nets = exactly the pre-route overlap nets that the first pass had not selected (0 missing). Its run stopped at the first short scan (rc 8, 160 overlaps).
- Fix (COORD agreed): run/obsnets.sh W (flow's short scan on adopt/reviewed.odb) + run/addobs.sh W (append macro_sites nets to o/v4nets.txt, old kept .pre-obs). No check changed. Must be a standard step before every column route.
- Lists extended: pvee6f8140 29->337, pvf1445dce 10->407, pv81a5dbf4 11->115, pvc6132d1e 11->460, pv8995e794 29->354. Six ready columns: running.
- Running pvf1445dce, pv81a5dbf4 (epyc8), pvc6132d1e (epyc13) were launched with the short lists and will stop at the scan (225 and 103 unreleased overlap nets). Asked FLEET to restart them in the same slots.

## 27 Dec 01:1x PST - M1/V1 rules in the column reroute (FLEET/COORD M1/V1 scan)
- reviewed dbs carry the plain 18 nm M1/V1 spacing. Inlined DRC-FIX m1v1_route_rules.tcl (216bc9139b28; M1 25, V1 27) before pin_access in the lane's private route script (op/rtblk/50ed13b1ab68/.../hold_eco_internal_route.tcl) on epyc8, epyc13, intel3 (old: .pre-m1v1) before the queued routes started. Other hosts: patch at launch with run/patch_route_m1v1.py.
- Only rerouted nets are covered; frozen wiring is not. Every column result still owes the M1/V1 check. If a route fails DRT-1231 with these values, use the file's ::m1v1_nm fallback.

## 27 Dec 01:37 PST - correction to the M1/V1 entry above
- pvee6f8140, pvf1445dce, pv81a5dbf4, pvc6132d1e were admitted and their first-pass route scripts read BEFORE the patch landed (route logs born 01:09-01:29): first pass has NO M1/V1 rules. Repair rounds re-read the script and will carry them. pv8995e794 and later launches carry them from the first pass. All owe the M1/V1 check either way.

## 27 Dec 01:5x PST
- Release lists extended for the six ready columns: pvfb42a1ad 293->502, pv22267ca0 317->599, pv37074264 291->742, pv291547b4 34->105 (both kit copies), pv110cabb8 21->263, pvf9acce4c 1839->2095. Seven columns ready to route (with pv8995e794); FLEET: no host, ask again 02:30.

## 27 Dec 02:35 PST
- pv22267ca0 route launched and admitted on intel2 (FLEET 02:32), workspace op/ built there; first launch with the extended release list (599) and M1/V1 rules from the first pass. Next host request 03:45 (pvfb42a1ad epyc7, second intel2 unit).
- pvee6f8140, pvf1445dce, pv81a5dbf4, pvc6132d1e: first detailed-route iterations running.

## 27 Dec 02:5x PST - DRT-1231 (from SF-COL-DRC via COORD)
- Their cause fits pv8995e794: RESETN pin crossed a 3.99 um DRT box edge by 42 nm on a frozen net (my 1-site move made it 96 nm). Ran their opd/risk.py (sha 14bdc72f2cea, unchanged) on adopt/reviewed.odb of the 7 unlaunched columns, flagged nets appended to o/v4nets.txt (old .pre-risk): pvfb42a1ad +680, pv8995e794 +919, pv110cabb8 +921, pv291547b4 +1095, pv37074264 +696, pvf9acce4c +1044.
- Standard before every column route: run/obsnets.sh, run/addobs.sh, then risk.sh. The 5 running routes were launched without the risk nets; if one fails DRT-1231, run risk.sh and relaunch.
- Contingency for 'scan rc 8' in a repair round: their opd/col4pg_sf.sh line 38 (not applied, unproven).

## 27 Dec 03:4x PST
- DEFECT in my earlier fix: onepass3h.sh line 7 (FIRST launch of a column, when o/v4_old is absent) rewrites o/v4nets.txt with the via-conflict nets only, so the appended release nets were lost on first launches (pv22267ca0 launched with 15 nets). The four relaunched columns and pv8995e794 kept theirs; pv81a5dbf4 first scan now shows 0 macro overlaps, 23 shorts.
- Fix: per-column o/release_extra.txt (run/extra.sh) merged after line 7 by the private onepass3h.sh (run/patch_op_extra.py; intel2, intel3, epyc7; .pre-extra kept). Content: core-metal overlap nets + risk.py reset nets + run/risk_all.py (any std pin crossing a box edge by <=18 nm).
- pv22267ca0 FAILED 03:12 DRT-1231 on a CLK pin (12 nm sliver, frozen clknet_leaf_42_clk_t4), M1/V1 rules loaded. If it recurs with the widened list: m1v1_wire fallback (::m1v1_nm), recorded.

## 27 Dec 03:42 PST
- Launched per FLEET: pv22267ca0 again on intel2 (queued: intel2 short of its 128 GB headroom), pv8995e794 on intel3 (running; release_extra 10487 merged, 10513 nets released). release_extra built for all 7 unlaunched/relaunched columns (4975 to 12828 nets). Next host request 04:30: pvfb42a1ad (epyc7), a second intel2 unit.

## 27 Dec 03:50 PST
- pv8995e794 FAILED again 03:46: "Argument list too long: docker". The tool passes the release list as one docker env argument (limit 128 KB); 10513 nets exceed it. LIMIT for any release list: keep under ~3000 nets / 100 KB.
- Lists cut down (run/extra_small.py): core-metal overlap nets + risk.py reset nets + clock nets with <=18 nm box-edge sliver; 1184 to 1878 nets, <= 36 KB, all 7 columns. Signal-pin slivers are no longer released (a DRT-1231 there gets its net added by hand).
- pv8995e794 relaunched on intel3 (29 conflict + 1772 extra nets), queued for memory; pv22267ca0 still queued on intel2 and picks up the new list at admission.

## 27 Dec 04:35 PST
- M1/V1 rules REMOVED from the private route script (all op hosts): every route step that loaded them on a column db stopped DRT-1231 (3 repair rounds on buffer Y and flop CLK pins; earlier pv22267ca0 first pass). First passes without the rules had none. Column results owe the M1/V1 check as before.
- Private col4pg.sh: repair rounds also release macro_sites nets (as SF-COL-DRC col4pg_sf.sh); pass still needs 0 overlaps (.pre-macro kept). pvee6f8140 had stopped on 1 such net.
- Wire-overlap fix confirmed: first scan 0 macro overlaps on pvf1445dce, pv81a5dbf4, pvc6132d1e (23 to 267 shorts left for the rounds).
- Relaunched in place: pvee6f8140, pvf1445dce, pv81a5dbf4, pvc6132d1e resume from their first-pass db (scan + rounds only); pv8995e794, pv22267ca0 from the start.

## 27 Dec 05:27 PST (per FLEET moves)
- Running: pvee6f8140 (epyc7, resume), pv81a5dbf4 (epyc8, round 1), pvc6132d1e (epyc13, round 1, past pin access), pv8995e794 (intel3), pv22267ca0 (intel2), pvfb42a1ad (epyc9).
- Queued for memory: pvf1445dce (epyc7, resume), pv37074264 (epyc9). Kits moved with sha checks (reviewed, base, PICTURE_OK, hei_routed).
- Not launched: pv291547b4, pv110cabb8, pvf9acce4c (intel2). FLEET: no floor override after 08:45.

## 27 Dec 06:28 PST
- Repair rounds converging: pvc6132d1e 267 -> 3 shorts after round 1 (0 macro overlaps). pvee6f8140 (120 shorts, 1 overlap, now released), pvf1445dce (131), pv81a5dbf4 (23): round 1 running. No DRT-1231 in any route step since the M1/V1 rules were removed.
- First passes running: pv8995e794, pv22267ca0, pvfb42a1ad, pv37074264. pvf1445dce stayed on epyc7 (FLEET plan change); an unused kit copy sits on epyc14.

## 27 Dec 18:3x PST
- Results: pv81a5dbf4 sign-off SIGNED (sha b262bab811ce, hold 0 violators, DRC receipt 0, antenna 0); strict DRC STOPPED (load-box pass mismatch, 4 M4 markers), rerun + merged DRC owed, M1/V1 owed. Not counted.
- NOT SIGNED on hold FF: pvee6f8140 -10.49 ps/28, pvf1445dce -5.15/5, pv22267ca0 -24.28/83, pv37074264 -14.83/170, pvc6132d1e -11.77/26, pvfb42a1ad -7.95/24. Needs a second hold repair round.
- Strict DRC "real" 397-553 on six columns, 358-499 of them M5 Metal Spacing: one net each against the merged OBS slab of one station core (base566_d3 u_u_t7; pvee6f8140 a second location) in the abstract view. NOT dismissed; needs merged DRC with the real d3/x2c3 core dbs (those are not booked).
- pv8995e794 round 1 stopped on a CTS net name with plain brackets; private col4pg.sh no longer escapes clknet* names (.pre-clknet); resumed on intel3.
- Deleted with ot-delete (COORD confirmed): prep/pvee6f8140.old-epyc7, prep/pvf1445dce.old-epyc7 (19 GB).
- Not launched: pv291547b4, pv110cabb8, pvf9acce4c.

## HANDOVER 27 Dec (COL-REBUILD ends; S81 column family now lane a605c295557e780a5)
Running:
- pv8995e794 only: intel3, hub client `oproute.sh intel3 col_h9_r0_p5__t1__pv8995e794` (submitted 18:10, resume of repair rounds; log run/op_pv8995e794.log, result line in run/PROGRESS "pv8995e794 OP rc").
Paths:
- hub ~/coord/lanes/evidence/COL-REBUILD/run/ : crprep.sh (D2 prep), crst2.sh (pre-route), obsnets.sh + addobs.sh, extra.sh/extra_small.py (o/release_extra.txt; keep < ~3000 nets, docker arg limit), risk_sfcoldrc.py, patch_op_extra.py, fix_private_flow.py, fix_clknet.py, patch_route_m1v1.py (DO NOT apply: rules give DRT-1231), go3.sh/mv8.sh/oproute.sh, PROGRESS.
- build hosts /srv/opentallas-scratch2/claude/COL-REBUILD/ : prep/<k>/w, op/ (route workspace, private scripts patched), cores/, jobs/.
- final dbs: prep/<k>/w/kit/s2/c3_adopt/so_run/results/asap7/dp_<U>/base/6_final.odb ; strict DRC op/sdrc/<k>_op/drc.json ; hosts: pvee6f8140 epyc7, pvf1445dce epyc7, pv81a5dbf4 epyc8, pvc6132d1e epyc13, pv22267ca0 intel2, pvfb42a1ad epyc9, pv37074264 epyc9, pv8995e794 intel3.
Open (label per stage: routed / timing / DRC):
1. pv81a5dbf4: routed; timing signed (b262bab811ce, hold 0); DRC: router receipt 0, antenna 0, strict STOPPED (load-box mismatch, rerun), merged + M1/V1 owed.
2. pvee6f8140, pvf1445dce, pv22267ca0, pv37074264, pvc6132d1e, pvfb42a1ad: routed; timing FAIL hold FF (-10.49/28 ends, -5.15/5, -24.28/83, -14.83/170, -11.77/26, -7.95/24) = stage 2 repair needed; DRC: strict markers 397-553 real candidates, mostly M5 spacing against base566_d3 (u_u_t7; pvee6f8140 another place) merged OBS; not settled.
3. COORD instruction (27 Dec, NOT started): no special booking. Run merged DRC on the six with the real routed core dbs (base566_d3/x2c3, payload536_d2m3/d3), each named by full sha (newest router-clean one the parent was built against), record shas in evidence. Separately check those cores (router DRC, M1/V1, merged DRC, timing) and send COUNT packets for those that pass. HF failures are stage 2.
   Core dbs found on epyc7 cores/<d>/6_final.odb (router-clean status NOT checked by me):
     base566_d3 31f27b21c59a682774a60f0875ab44e26157d2252e2dead6b3daeefb7e5f42a5
     base566_x2c3 58a5402c8a8b3faaa604a7e11482c4cc2d60809cb930471c70fa5a13451e7c1d
     payload536_d2m3 cb4f0ea91e95b44c497767d9675681b03c44e1c2e0797aa0a6eb73a2f57fc358
     payload536_d3 9ad8f40b8a9d666304210130fbdcf2e26c8226dbc8ab9eeea331704774a34a9d
     payload536_d4 9a18a217a51e79783d6b493acbee81b310b105c9f8c80146b538949a3945b4a0
   S81-COL's merged DRC example: epyc14 /dev/shm/S81-COL/ck/md_pvcb813ee7_13ae/out/ ; counted core set ck/counted_13ae_99ff_cf7f.
4. Ready, never launched (pictures OK, lists built): pv291547b4 (intel2, copy epyc7), pv110cabb8, pvf9acce4c (intel2). Before route: release_extra present.
5. Other D2 carriers not yet prepared: rest of the ~139 (fp216.tsv).
6. Also owed: CKSDC OK line per db to COUNT before any count; route_bind base-sha ruling on swapped bases.

## Note 2026-12-30T23:35Z (from COORD)
FLEET2 paused container s81col-c3-pv74ebbc00-1219055-3 on epyc8 (disk at 51 GB, its floor). Not killed. Do not unpause; FLEET2 will when there is room. (Not independently checked by this lane.)
