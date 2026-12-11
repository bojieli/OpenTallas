# CLOSURE-DRILL (COORD lane, started 2026-12-01 ~19:10 PST)
Method: one closest unsigned rep per family driven end to end as a private kit; adopt live kits, no duplicates. Each sub-lane keeps its row in lanes/posts/CLOSURE-DRILL-<LANE>.md (rep | stage | last blocker | fix | next | job).
Disk at launch (scratch2 avail/use): intel1 97G 98%, epyc2 155G 82%, epyc7 330G 96%, epyc8 215G 98%, epyc9 371G 95%, epyc10 248G 97%, epyc13 173G 98%.
| lane | rep (start) | stage at start | last blocker | fix | next |
|---|---|---|---|---|---|
| S81-COLH9R2 | col_h9_r2__t1__cl774acf45__pvea45273b | routed, setup +9.7, DRC 0 | sign-off record missing (STRUCT-STOP 17:26) | - | resume sign-off |
| S81-COLH10R2 | col_h10_r2__t1__cl1f5d6c2a__pvf1512c16 | grt (epyc2 hat_gate_after_FF) | running | - | route |
| S81-COLH10R1 | col_h10_r1__t1__cl95b37463__pv69c7e9a6 | signoff | TT setup -147, FF hold -3 | - | tt_setup_repair live |
| S81-COLH9R0P | col_h9_r0_p5__t1__pvc93af856 / p4 pv91095415 | grt | DRC 1997 unfinished | - | pick closest |
| S81-LEAF | ot_s81sl_leaf__t24__cl81374cd8 | 5_2_route epyc2 | running | - | adopt |
| S81-DSDV-SVC | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route epyc2 | running; ck_k view gap | - | adopt, then svc |
| S81-SERDES | serdes__t13 | signoff | TT setup -132.7 | - | re-place live |
| KV-PC | closest kv3_pc* | place/cts | - | - | pick |
| KV-PV | kv3_pv_v4ne | grt tt_setup_repair | overflow 153k | - | assess |
| KV-HGI | kv3_hgi_v2__cl2862d491 | 5_2_route epyc9 | running | - | adopt, then hg/hub |
| QC-CB | cbn_q00__cld7bf7197 (or cbf_q11) | grt | overflow 352 | - | pick |
| QC-SU-COLL | sle_st_a_v1__cl989804f6__cl18eece69, then sle_su_c, coll_core | 5_2_route epyc2 | FF hold -14 | - | adopt |
