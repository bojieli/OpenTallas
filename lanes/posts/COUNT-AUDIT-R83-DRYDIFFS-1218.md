# COUNT-AUDIT R83 dry diffs (12-18 13:1x, private copies of the live 13:08 state; nothing written)
## A. P1: two DIE-BOUND rows appended (last row per unit wins in the reader)
QC sle_cland_w457_e_s9  dbc8f86a87b7fdce6a7802e921382d240bc028763c655c704560baf79d7000a1  (repaired db, record c2ee9e194962, SIGNED; replaces pin 83ec8d8b)
QC sle_cland_w517_n_s10_2  fc082a9674e9048a2ba32b1a553392b22b0c3192b04ca8ef32346ff3fcad0319  (repaired db, record 0bd2451dac44, SIGNED; replaces pin 97b8d14d)
Result: routed 827 / signed 410 unchanged; both units stay stage1 yes signed yes; 2 COUNT-CHANGES swap rows (83ec8d8b6862 -> dbc8f86a87b7, 97b8d14d347f -> fc082a9674e9); the DRC FAIL die-obligation text of both units (written on the old dbs) stays on the new db: stale marks (see the die_obligation PR). su_l0__cl7a55c676 left out.
## B. v7e / v3ne conversion (DIE-BOUND rows added, RECORD-PICK-LEGACY rows for both removed)
Result vs live: identical to the state with the legacy pins kept: v7e back to 49273290 / a6029367 (one swap-back row, same as legacy), v3ne stays 54c78470 / b292c0e7 (no row), v4e stays d5cedea3, routed 827 / signed 410, no other unit changes. The only COUNT-CHANGES rows in both cases: v3n -> dd06c124, v4e back, v7e back.
