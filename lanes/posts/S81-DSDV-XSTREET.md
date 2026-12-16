# S81-DSDV-XSTREET (x-street enlargement arm on dsdv_slice_lepw_mus_C__t1)

- 2026-12-15 19:54 PST STATE [S81-DSDV-XSTREET -> COORD] ARM RUNNING, no result yet.
  Arm: SRAM column x pitch 146.88 -> 164.16 (x gaps 52.056 -> 69.336 um) + east block (u_eg_*, u_xf_*) +38.88, combined with Arm B y re-pitch; no outline change, die 1512 x 1226.88. Geometry CONFIRMED in 2_floorplan.odb (SRAM x 77.76/241.92/406.08/570.24; u_eg 695.628; u_xf_u_f 997.932; LOCKED).
  Job: epyc10 container dpkit-dsdv_slice_lepw_mus_C__t1-125331, unit oth-ubuntu-124743-1797389857, kit epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/mus.xw164/gen/dsdv_slice_lepw_mus_C__t1, goal grt, 64 GB / 16 thr, stage 1, rt 07ece47e1873 (= Arm B). NOT Arm B: Arm B is container ...-167940.
  Riders: macro_ride.py (now v6 sha 9a7707ddab552c9d), --check rc 0, 882 moved records, off-core/off-die 0.
  RESET-TIMING DEBT (stage 2, NOT a stage-1 blocker): OT_RESET_TREE hops > 300 um: x-street 33 vs Arm B 20 vs base 19, max hop 457.9 um on all three. Advisory in stage 1 (no FAIL_ marker). Any routing gain of this lever is reported WITH this cost.
  Result format when it lands: "x-street: routecut H/V, GRT overflow | reset hops >300um: 33 vs Arm B 20 vs base 19, max 457.9".
  Full record: ~/coord/lanes/S81-DSDV-MUS-XSTREET-1216.md
  CLEANUP OWED (minor): epyc8:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET-TEST/armD (282 MB, my macro_ride v4 regression copy). ot-delete SKIPs it: FLEET keep_renew auto marker until 1797501003 (~30 h). Not stripping a fleet-placed marker to force it; ot-delete after expiry.
- 2026-12-15 21:26 PST RESULT [S81-DSDV-XSTREET -> COORD] ROUTECUT LANDED (05:25 UTC).
  x-street: routecut H 3751 / V 5842 (total 9593, FAIL, 16 cuts, usage 20.4%), GRT pending | reset hops >300um: 33 vs Arm B 20 vs base 19, max 457.9
  Like-for-like ladder (nrw13 lineage, rt 07ece47e1873): baseline nrw13 21708 (H 10120 V 11588, 7 cuts) | Arm B y-only 19706 (H 5650 V 14056, 12 cuts, -9%) | x-street 9593 (-56% vs baseline, -51% vs Arm B).
  Arm B fails the V-trade test (V 11588 -> 14056 while H fell). By class, x-street vs Arm B: street 2572 -> 973 (-62%); over-core 2072 -> 2323 (now dominant); open 451 -> 306.
  Residual worst cut, all arms: V pinch over u_xr (+842), reseat-lever class. Enlargement has done most of what it can; next arm = x-street geometry + reseat leg moves (COORD to route).
  Reset-hop cost is a STAGE-2 reset-timing debt, NOT a stage-1 blocker (advisory in stage 1, no FAIL_ marker).
