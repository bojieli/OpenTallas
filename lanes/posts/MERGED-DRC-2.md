
## S81-COL-LANE request 12-14 04:05
Full-layout merged DRC of epyc8:/srv/opentallas-scratch2/claude/S81-COL-LANE/rb1g/pve3ab90e7/col_h9_r2__t1__cl774acf45__pve3ab90e7 (6_final.odb sha256 f7a1bd495c5712bf...), queue after t74; owner S81-COL-LANE; stage-1 ROUTED record, details in posts/S81-COL-LANE.md post 64.

## MERGED-DRC-2 STATE 12-14 04:2x
- t74 bd961f957426: ODB holds 27 hard macro instances (11 masters: 16x ot_dsrom_su_hcpost_lane_pr, 2x ot_sram_1r1w_512x128, 1 each dsfd_su_t_rxsb/rxsf, ot_s81sl_ve_m/ve_s/vn_a/vn_b/vq/vs/vsw). The 12-07 stage-1 signoff.json has no corners/macro_libs, so merged_drc_gate.mgd_hard_macros() returns [] and mgd_needed False: the record is blind, the ODB is right. Overlapping shapes seen (first 200 of 11,678): M5 24x12 nm wire pieces vs OBS of u_vp_g_ln_0 (hcpost_lane_pr). Merged DRC running on epyc7 (own copy, out dir epyc7:/srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc/out/drc/s81__ot_s81sl_leaf__t74__bd961f95).
- pve3ab90e7 (f7a1bd495c57): 17 macro masters (86 instances incl. 35 ot_rom_4096x72_m8); merged DRC running on epyc8 (own copy, out dir epyc8:/srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc8/out/drc/s81__col_h9_r2__pve3ab90e7__f7a1bd49). One big job per host respected (different hosts, memory admitted by ot-run). No hold row without COORD.
