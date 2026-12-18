slw_stm_v1__cle34a73c3 rebuild receipt (SIGN-QC-HEAD-R2, 2026-12-18), private overlay, NOT on main yet

LIVE wave tree (kit_wave.json dies.qwen_compute.src): /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205_cland23_1209
  forked (ot-tree-fork, nlink-1 real copy) to epyc14 /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/stm1_rebuild/tree_rx1_c23
Plan: counter/live plan sha 7180415f8a947cf4... ; private overlay plan_rx1/plan_roll_qwen_compute_r002t.json sha cd5d84d9bcb5ebad...
  2 keys: partition_types[slw_stm_v1__cle34a73c3].landing_relay_rx_stages = 1, .landing_relay_rx_pin_plain = true
Sidecar (the file the bind reads, as-built clock_landing_table): <fork>/physical/die_plan/qwen_compute/qc_start_1106/runtime/zz_sidecar_n46r4_final_preview.json
  1 key: count_aligned.parts.sl_W2_stm.stages 5 -> 6 (live sha 8229d69d03e0f6a5 -> edited, sha recorded at edit)
  (plan_rx1/zz_c1o_succ_landing_1125.json was also edited but is NOT read by the bind: a no-op copy, kept for the record)
R8 deliberate pin (the guard's own request; values only from files):
  as-built land_r8 = .../runtime/zz_r8_s29q103S4Q9N46V0EBQ.json sha256 14704c955cb04f1d72004fe454f5b85c55bdb51bedd9e22db6f0fd61df478ce8
    its note: "DIE-QC-102 pin_r8_v2.py extra=0"
  --r8-pin-pre <fork>/physical/die_plan/qwen_compute/qc_start_1106/runtime/zz_r8_s29q101O_g0.json sha256 f6d2f5e120f4357bd3257d1810aae5de4202250849d6168a70192c6afcec1069
  --r8-pin-extra 0
  pin tool: tools/die_plan/pin_r8_v2.py sha256 bb29bdea222d3f16b981d75b37c7cbc826d939ab842a2ab40fdd57b06aa40fb1 (rt 5c2d6f8f9711), the one land_r8_derive imports
  (a wrong pre table would fail land_r8_derive check, which re-applies the pin and compares: no silent pass)
PUBLISH RULE: the counted record must NOT publish before the plan PR merges, and that PR must carry BOTH the 2 plan-type keys AND the 1 sidecar key;
  otherwise the next regen from the plan/tree drops the fix.
Superseded: the _1205 fork stm1_rebuild/tree_rx1_full (60 GB, evidence only; delete after the live-fork bind passes, exact path).
