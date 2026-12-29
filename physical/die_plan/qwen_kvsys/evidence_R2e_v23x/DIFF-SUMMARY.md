# KV plan-of-record candidate v23x (DIE-KV helper, 2026-12-24)
plan: R2e_v23x_plan.json  sha256 5690e27212f7967158f93500d10b606241e80af11f500aa64b8335da7eddc1da  (G0: 0 errors, PASS; in plan_of_record layout)
chain: R2e_v21 (19b1c93b17d861d6d0a1aea577b100040dd14e2681764c3cffe8521cca135e11)
  + v22 source_clock_port on 378 bridge pins (35e5fd33...)
  + halo die_bays_macro_halo_um 2.0 on 4 counted types (measured, h21/halo/out/*.json)  -> v23u b0c12af7ef626c8f484f42f1184b1c206f7bc111df92df4e177bc918cdff96f8 (also carries the 22 bridge start_tree.uses from v23t 0336da79...)
  + v23x = v23u + kv3_pv_v7e slot ft35 regs_um repositioned evenly (11 stations, max leg 329.8 um) + DO_NOT_COUNT note on that type; nothing else differs from v23u
vs plan_row_REFLOOR-KV 5974a7f6a57773dd...: types 93 -> 115 (22 new kv3_bb_*), partitions 175 -> 197, ports 4663 -> 5041 (378 new)
counted dbs: 110/110 db outlines match v23x (76 v23x-only, 34 both, 0 REFLOOR-only/neither) - counted_db_outline_vs_plans.tsv
NOT DONE: pin (ft_slots / face pins) comparison against the counted dbs; kit params; KVHALO needs PR #1152 + built file for the 4 exempt types
