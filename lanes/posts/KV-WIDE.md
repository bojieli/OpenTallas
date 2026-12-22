- 2026-12-22 03:21 PST 12-22 KV-WIDE START: kv3_hub_Eo (C5 3818.88x1676.16) + kv3_sys_c (C5 4320x1036.8) rebuild. No live job/lane on either (docker ps all 7 hosts, ot-run --status). Method = hub_C: private hardlink tree of the C5 tree (plan_row_KV-AREA-C5 original bytes sha 8357b39a; NOTE the varF8 replica copy on epyc7/10/13 was rewritten 12-20 16:16 (root_settle_cycles 763->796, sha 85dccdba); I use the original from KV-HUBC/hubC_pt). Plan = the C5 plan of record itself: pin_tall_rule moves 0 pins on both types (io.tcl overlap 0 old and new), so no private plan, no owed plan row. am/astk settled: bound RTL of C5 (varF8 bind-rebase kv3_hub_Eo_part.sv:10569/10594 and Wo :10780/10805) wires astk_EN<-i_ahub_am_EN, astk_ES<-i_ahub_am_ES (straight); C5 core_conns.json has no hub_Eo/Wo entry (the 12-02 crossed note is old). Scoped strict bind running on epyc13 (rt 45da5b9c4773) in /srv/opentallas-scratch2/claude/KV-WIDE/{eo,sysc}.
- 2026-12-22 04:24 PST 12-22 FACE CHECK (COORD order), unit pins = my io.tcl of plan C5+pin_tall (rt 45da5b9c4773) vs LEF of the neighbour in DIE-KV r1222/views, placed per plan_c5 (orient applied), matched geometrically (same layer, along-face centre within 0.05 um, full overlap range); MEASURED. Names cannot pair (ft*_i on both sides), so this proves position, not net identity.
  hub_Eo N hg_EN_7 (kv3_hg_v3 real, agidock-display): 1066 pins, 0 off, max 0.000.
  hub_Eo S hg_ES_7 (kv3_hg_v3 real): 1066, 0 off, max 0.000.
  hub_Eo E hroot_EN (kv3_hroot real odb-abstract): 2221 mine vs 2220 theirs, 1 off: cland_fstart_in_i_astk_EN__..owner_fault M7 at die y 13838.62 has no hroot pin; others 0 off max 0.000.
  hub_Eo E hroot_ES (real): 2221 vs 2220, 1 off: cland_fstart_in_i_astk_ES__..owner_fault M7 at y 12167.78 no partner; others 0.
  hub_Eo W hub_Ei (real odb-abstract): 5292 vs 5292, 0 off, max 0.000.
  hub_Wo N hg_WN_7 / S hg_WS_7 (kv3_hg_v3 real): 1066 each, 0 off, max 0.000.
  hub_Wo W hroot_WN / hroot_WS (real): 2220 each, 0 off, max 0.000.
  hub_Wo E hub_Wi (real odb-abstract): mine 5292, 0 off, max 0.000; Wi has 192 extra pins in range with no partner of mine (io_pad_die_id[0..2] M4 + 155 others, nearest 0.38-1.06 um): Wi pins, not mine.
  sys_c S pv_N_0 (kv3_pv_v8 real odb-abstract): sys_c has 0 pins on this face; v8 has 8 M5 strap_ca_k_ft1_i[*] pins there (no partner; count straps tied at parent).
  sys_c S pv_N_0e (kv3_pv_v8e real agidock-display): 0 pins mine; v8e has 36 M5 strap_ca_k_ft0_i[*] pins, no partner.
  sys_c E io_E5 (kv3_io_cor_v1): PLACEHOLDER, no real view (views_status missing); 2530 pins from C5 plan only.
  sys_c W io_W3 (kv3_io_cor): PLACEHOLDER (NO-MACRO in views_status); 2437 pins from C5 plan only.
  So no pin positions to change on any real face except the 2 Eo owner_fault corner pins (checking now). Script faces3.py in scratch KV-WIDE/ on epyc7. Binds strict n_errors 0 on all three (eo/sysc/wo); gen running on epyc13 (src_manifest stage).
