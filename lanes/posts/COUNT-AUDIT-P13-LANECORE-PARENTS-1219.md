# COUNT-AUDIT R86 P13: signed QC parents that contain lane-core children (12-19, read-only, hub evidence only)
Scope: the 12 plan-roll types of evidence/CLOSURE-QC-STAGE/tooling/plan_cores.json (hard cores qfd_qc_su_lane_w_l0..l7 and qfd_dv_s8_crh_rp1: su_c x3, su_l0 x5, su_l1 x4). Other QC parent types have no lane cores: out of scope.
All 12 units are counted (stage 1 yes). SIGNED: 3 of 12.
| signed unit | counted record | record generated | vs 12-09 lane-core rebuild |
| sle_su_l1__clc6d66f5b | 0ee7f2c48f3a | 11-25 19:16 | BEFORE (timed on pre-rebuild cores) |
| slw_su_l1__clcc9d0155 | 221e2c49d93d | 12-05 02:35 | BEFORE |
| sle_su_l1__cl5ea486db | 41d18913da1f | 12-11 18:16 | after the rebuild by date; but the plan tree served the 11-11 views until now, so date alone does not clear it |
Answer by date: 2 of the 3 signed lane-core parents were signed before the rebuild; the third is undecided until its kit view dir is read. The other 9 units of the 12 are not signed (their exclusions carry the timing reason).
NOT DONE: (c) the kit snapshot / view dir each sign-off used (su_parent_retime_1210 and kw45/snap_qwen_compute on epyc7/epyc14): the sign-off bodies carry no child binding (all 109 masters unbound, see COUNT-AUDIT-CHILD-VIEW-CENSUS-1219). Next step: read the three kits own view dirs.

NOTE (COORD 12-19): the two stale holds (db:02a485897360/, db:02d4463061de/ in COUNT-DO-NOT-COUNT.tsv) are KEPT ON PURPOSE: they guard against a re-export of those exact databases; the HOLD-PROBLEMS warning is harmless. The dry diff COUNT-AUDIT-HOLD-STALE2-DRYDIFF-1219 will not be written.

## Part (c) result (12-19)
All 3 signed lane-core parents were timed against the pre-rebuild (11-11 qcviews_1111) views: sle_su_l1__clc6d66f5b (11-25, before the rebuild by date), slw_su_l1__clcc9d0155 (12-05; so9 re-sign reproduces it exactly on the 11-11 views, SIGN-QC-HEAD-R2), sle_su_l1__cl5ea486db (12-11: its children block lef/lib shas l4..l7 equal the 11-11 view shas that SIGN-QC-HEAD-R2 lists). The plan_cores.json shas are the 11-11 views too (the plan tree served them until now). Answer to R86 P13: 3 of 3. Dry diff: COUNT-AUDIT-P13-EXCLUDE3-DRYDIFF-1219 (signed 410 -> 407).
MISFILED NON-CANDIDATE: record 6c80834929f0 (db fce4b766627d) is in INDEX.tsv line 2680 as die s81_head, element dp_slw_su_l1__clcc9d0155 (s81_head/dp_slw_su_l1__clcc9d0155__ax_fce4b76662/), enqueued with --die qwen_compute by mistake: not a candidate, not credited, row untouched, no re-enqueue until a re-sign with the counted cores.
