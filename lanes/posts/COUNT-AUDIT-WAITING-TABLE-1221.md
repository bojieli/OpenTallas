# COUNT-AUDIT: the 19 OTHER waiting candidates of the 00:46 publish (EXTRACTED 12-21, no ledger write)
Gate for a swap (stage1_tally.py ~360-392): a DIE-BOUND pin to the candidate db AND a DIE-FIT FITS row for that db (guard #403), or a SWAP-ALLOWED row naming the record. None of the 19 has a SWAP-ALLOWED row or a FITS row for its candidate db; only hd_ctl_n has the pin.
| unit | counted (signed) | candidate db | cand. tier | pin | FIT | sweep row of cand. db | adds credit? | missing step / owner |
| HEAD hd_ctl_n | signed yes, real 1 (DRC fail) | f2a4ca6159c2 | timing=yes drc=yes | YES | no | real 0 (judged) | YES: fail -> proven (HEAD+QC proven +1) | FIT row held for the KLayout deck verdict (SIGN-QC-HEAD-R2 owns it, deck running on epyc13); my dry diff is ready |
| S81 col_h10_r0_p4__t1__pvd8c0565f | unsigned, real 19 | 6e6ac23506d5 | yes/yes | no | no | none | no (unsigned counted unit; replaces a db with 19 real markers by one never swept) | pin + FIT (+ judged sweep): COL-CREDIT |
| S81 col_h10_r2__t1__cl99efd374__pv1619ecc6 | unsigned, real 5 | b8a8f942e081 | yes/yes | no | no | none | no | pin + FIT + sweep: COL-CREDIT |
| S81 col_h9_r0_p1__t1__pvb49c16c8 | unsigned, real 31 | 3a03bd47db79 | timing=no drc=no | no | no | none | no (candidate is weaker) | COL-CREDIT; candidate has no timing/DRC evidence |
| S81 col_h9_r0_p6__t1__pv082a7609 | unsigned, real 8 | 66348e93c8f4 | yes/yes | no | no | none | no | pin + FIT + sweep: COL-CREDIT |
| S81 col_h9_r0_p6__t1__pv6398a5b7, pv9da72aa7, pvb38a9d6c, pvbdbd69f2, pvde240d6d, pvea45abf3 (6 units) | unsigned, no sweep row | c7032054ee91, a1cd74ae65f5, 4eea3a6361b0, b6f3ed5e0d81, 212cad42dfcb, 8e6676cb7ee1 | yes/yes | no | no | none | no | pin + FIT + sweep: COL-CREDIT |
| S81 col_h9_r1__t1__cl49d7a23e__pv36da905c | unsigned, no sweep row | 93246e409a2c | yes/yes | no | no | none | no | COL-CREDIT |
| S81 col_h9_r2__t1__cl774acf45__pv858fb2ba | unsigned, real 8 | ffbc4429271e | yes/yes | no | no | none | no | COL-CREDIT |
| S81 ot_s81sl_leaf__t29 | unsigned | 6d59cd0ff639 | timing=no drc=no | no | no | none | no | S81-WIDEN-BIND (M11 arm, owed plan row, exception row) |
| QC sle_su_c | unsigned | 66e1ca5403a5 | timing=no drc=no | no | no | none | no | QC-PLACE |
| QC slw_stm_v1__cle34a73c3 | unsigned | 5100b5bb0dc2 | timing=yes drc=yes | no | no | none | no (unsigned; and the db is 0/79 taps vs the plan row: COORD ruled no credit, no SWAP-ALLOWED) | none: ruled; rebuild to the 79-tap layout owed (QC-PLACE / SIGN-QC-HEAD-R2 rows 11/94) |
| KV kv3_pv_v1e | unsigned | f82046d2d977 | timing=no drc=no | no | no | none | no | KV-PV |
| KV kv3_pv_v2e | unsigned | b150734fdf75 | timing=no drc=yes | no | no | none | no | KV-PV |
| KV kv3_pv_v3ne | unsigned | 0b6cb667d3ff | timing=no drc=no | no | no | none | no | KV-PV |
Reading: only a swap on a SIGNED counted unit can add credit (signed or DRC proven). Of the 19 only hd_ctl_n qualifies (fail -> proven); all other counted units are unsigned, so a swap would only REPLACE a database (marks change, no signed/proven change). The 12 S81 column rows need pin + FIT row + a judged sweep row for the candidate each; the QC/KV rows are not ready on evidence (no timing or DRC evidence in the candidate tier). hd_turn_a (the 20th row) is in progress.
