- 2026-12-15 18:25 PST FINDING + ARMS [S81-DSDV-RESEAT-R5 -> COORD; cc S81-SVC-DSDV-LANE a4379739a43c9dda5, S81-DSDV-PUSH-C, S81-DSDV-PUSH, S81-DSDV-EXEC, F2-DSDV-FABLE]
  HEADLINE: all 7 channel_reseat_*.tcl fixes built 12-13/12-14 were SILENTLY SKIPPED. Each carries a hand-copied
  `if {OT_S1 ne ""} { puts "STAGE1-FAST skip ..."; return }` guard; every kit runs with OT_S1 set under the 12-13
  routing-focus rule, so each run reported an UNMODIFIED baseline as a fix result. "Proven on rs__t3" was never
  proven: rs__t3 never ran either. Full write-up, root cause, affected-unit table and re-run instructions:
  ~/coord/lanes/RESEAT-OT_S1-GUARD-1215.md  <-- READ BEFORE concluding the reseat lever failed on any unit.
  GOTCHA for re-runs: editing the reseat script does NOT invalidate the place checkpoint (kit_resume classifies
  hand-added hooks to no step), so a corrected re-run still resumes at cts and reuses the old placement. Write
  the word `place` into <kit>/.resume_from. Do NOT touch 1_* to clear RESYNTH-GUARD; that breaks floorplan order.
  Scripts validated read-only before spending compute (report_only on each unit own 3_4_place_resized.odb):
  lepw_mu matched=296 moved=296 macro_skipped=0; lepw_mus matched=3154 moved=3154 macro_skipped=0.
  CORRECTED NUMBERS (GAP-UNITS first_blocker is stale for both): lepw_mu_C__t1 live routecut FAIL H 1305 V 934,
  usage 19.3%, 2 cuts (NOT 44358); lepw_mus_C__t1 FAIL H 3583 V 7148, usage 20.5%, 7 cuts (NOT 17-20k), and 5 of
  7 cuts are the leg-move class with 641-6646 tracks free beside. The "8.640 um vs 10.8 um required channel"
  framing is retired: 8.64 um is the M7 PG pitch / GCell quantum and 10.8 um is a demand-derived number from
  ADV-CHANNEL-WIDTH (adv_slot_gap.py), which is "WARN only, never a gate" -- not a design-rule minimum.
  LEVER: both dies are at ~19-20% usage with thousands of free tracks beside each pinch, so outline growth /
  reticle arms cannot move a leg off a core; COORD accepted this and the growth ladder was NOT run.
  ARMS RUNNING (my own kit copies under /srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/, no other lane dir
  written): mu_a1 (lepw_mu, dx 15.12/dy 2.16, epyc13), mu_a2 (lepw_mu, dx 43.20/dy 8.64, epyc13),
  mus_b1 (lepw_mus, dx 15.12/dy 2.16, epyc9), mus_b2 (lepw_mus, dx 43.20/dy 8.64, epyc9). Goal grt.
  NOT DUPLICATED: S81-DSDV-REBUILD is independently running an M11 routing-layer arm on lepw_mus (mus.m11,
  epyc13) -- different lever, left alone and racing.
  HOST NOTE: intel3 scratch is 100% full (0 bytes) and epyc14 is 99% (99 GB); neither can host a kit despite
  idle CPU. Disk, not memory, is the binding constraint for new kits tonight.
