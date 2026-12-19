# COUNT-AUDIT fit check of the COUNTED database of QC slw_stm_v1__cle34a73c3 (12-19, read-only)
counted: record 70854576d493, db c0899d3fe2bf (tally row stage1 yes, signed no). ODB pulled from AGIdock (sha256 c0899d3fe2bfa47f...), DEF written on epyc8 with openroad/orfs:asap7lock-ot6 (epyc8:/srv/opentallas-scratch2/claude/COUNT-AUDIT-WIRECENSUS/fit/, checker fit_check.py there). Plan row: plan_roll_qwen_compute_r002t partition_types (hub plan of record; die 613.44 x 1831.68 = the DEF die).

| check | counted c0899d3fe2bf | SIGNOFF-CENSUS control 622632507994 (older db, plain path, NOT counted) | candidate 5100b5bb0dc2 |
|---|---|---|---|
| bus bits (6955) | 6953 ok, 2 missing (flt_o, flt_ctl_i), 0 wrong | 6953 ok (their number) | 6953 ok (their number) |
| feedthrough OUT pins (face, window, layer) | 5645 ok, 0 wrong | not reported | not reported |
| feedthrough IN pins | NOT EVALUATED (the plan row has no in-window; my first run compared them with the out window: 3204 false misses, discarded) | - | - |
| clock/reset consumer sites (79) | 0 of 79 (clk plan (307.808,938.016) vs (307.808,1031.392); clk_t1 plan (17.76,17.312) vs (167.392,8.672)) | 79 of 79 (their number) | 0 of 79 |

Reading: the counted database has the SAME tap layout as the candidate (0/79), not the older one. Only the older database 622632507994 matches the plan row's taps. On the "pre-SUC-N pins" reason: the plan row already carries the SUC-N shift (row note: x_su_c_ctl +108.0 um; ft_slot x_su_c_ctl out window 575.904-591.584); the counted pin cland_fstart_out_x_su_c_ctl_o[0] sits at x 592.48 (0.9 um beyond the window), fclk_out_x_su_c_ctl_o[0] at 583.84 (inside): not a +108 miss.

Other things that keep the unit off signed: AUTO-RESIGN-HOLD line 7 (CODEX QC4 private-base hold), the 12-08 COUNT-DO-NOT-COUNT hold row (db 5aa17eddcefc, a different database), and the unit's own rebuild in flight (SIGN-QC-HEAD-R2 rows 11 / 94: lifts with its rebuild record). Timing and DRC of the counted record were not re-read here.

RECOMMENDATION: KEEP the exclusion; it needs a DIE-QC ruling on which tap layout is the die plan of record (the hub plan row's 79 taps match only the older database; the counted and the candidate databases were built to the kit's own tap layout). No lift, no swap.

RULE (COORD 12-19): candidate 5100b5bb0dc2 (record f4746b516689) does not fit the 79-tap plan row: 0/79. No SWAP-ALLOWED row will be written for it (swap guard #310 requires an explicit row). The SIGNED-EXCLUDE line 20 reason names the candidate and this post.
