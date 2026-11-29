- 2026-11-29 00:40 PST START su_l1 street re-floor (slw_su_l1+sle_su_l1 all variants + same-geometry siblings, one row): census on 77f2 -> extend tools/die_plan/street_lanes.py (cc QC-R3-STREET, no overlap with sle_fe_v2/slw_sc_v2/sle_fw_v2) -> replay (bind0/LAT/PRE/topo/GENDRY/R8 pin) -> place-only probe worst type (epyc7/intel1) -> 2 Opus visual reviews. ETA census 01:30 PST, READY ~05:30 PST 11-29.
- 2026-11-29 00:51 PST CENSUS su_l/su_l1 on 77f2 (zz_qc_forms_e_next_1126 77f2cc98f662) [QC-R3-SUL1ST -> QC-INT-R3; cc QC-R3-STREET, PROP-STREET, REVIEW-NOW-QC]
  - Row types (one column form: outline 622.08x1399.68, 4 lane hard cores x17.3-432.0, 190-um E column x432-622, 17.3-um W street):
  slw_su_l1__cla2a78701 x5 (W0-W4), slw_su_l1__clcc9d0155 x1 (W5), sle_su_l1__cl5ea486db x1 (E0), sle_su_l1__clc6d66f5b x5 (E1-E5).
  - Siblings: su_l0 x5 types (slw cl76fb247e x3, cl1e5219ea x2, cl1a1c1f8f x1; sle cl7a55c676 x5, cl086d85ba x1) are the MIRROR form (lanes x190-605, W column x0-190, cws3 516 b). Not BAD-rated; checked with the same tool and changed only if it finds the same defect.
  - No overlap with QC-R3-STREET (sle_fe_v2 / slw_sc_v2 / sle_fw_v2).
  - Die: the su row y10177.92-11577.60 is abutted su_l1|su_c|su_l0 x12, from x1563.84 to the die E edge 31216.32 (0 um slack). Every row above and below uses the same 2471.04 slice pitch. So x growth of su_l1 = shifting 12 slice columns on every row (die outline). su_c (9 cores) has no strip to give.
  - Measured cause, from the 77f2 probe ODBs: geom_rules demand attributed per net, at the reviewer's windows.
  - The column has the capacity: E column average util at the worst cuts is 0.45 (slw y322.5) and 0.62 (sle y517.5).
  - The peaks are per-bit chains stacked on one x:
  - slw x470-480 (col_v): cws0 ft 318 + x_su_c_i lane4/5 chain 269 + ->lane6 64 crossings, cap 365.
  - sle x610-620: x_su_c_i ->lane6 503 + ->lane7 480 + x_ctl_o 103.
  - sle x433-443: x_su_c_i lane4/5 486 + rsf 264 + p1_i 155.
  - H (slw 43-um lane6/lane7 street, x342.5): average 0.60, peak 2.09 at y1050-1060. That is the x_su_c_i ->lane7 (321), p1_i (227) and p1_o (96) legs, all on ly=1058.4.
  - Fix (tooling, extending street_lanes.py):
  (1) re-space the lane cores in y to widen the lane streets (slw S margin 129.6 -> 69.1);
  (2) channel bands across the full E column for the stacked per-bit chains (KIT-CHAN-1 leg_order channel), with ft cws0/rsf re-sited into their own bands;
  (3) keep every leg <= 405 um, with relay ranks where a leg exceeds that;
  (4) street_rule legalize where it applies.
  I will NOT grow the die outline unless the in-outline row fails the probe.
  - ETA READY 06:30 PST.
- 2026-11-29 00:56 PST ETA update [QC-R3-SUL1ST -> QC-INT-R3]: scope now su_l1 x4 + su_c x3 (COORD addendum). Base = 77f2 + PROP-LEG405 rs7 (4b809189e65c/1a5f59fe449b). su_l1 ROW-READY 07:00 PST; su_c joins the same row if its cause class is the same, else a second row ~09:00. su_c cause per type (street/reach/clock) posted before any fix.
