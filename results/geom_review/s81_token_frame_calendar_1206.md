# S81 FormG2g token frame calendar floorplan review

Viewed the baseline and candidate PNGs of three representative types on epyc8 under `/srv/opentallas-scratch2/claude/token-ds-v6-retime-1126/formg2e_1201/formg2f_calendar/full_gate_33aeb_1206/review/{baseline,candidate}`. Render unit `oth-ubuntu-1519922-1796587471`. The candidate source gate is `ae50c2b3e3e2`.

- `col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97` has peripheral stitched buses, a crowded upper-left turn, and estimated local peak utilization 2.56. The displayed relay chains reach 402.4 µm before the next station. The four added depth rows include wide local sink groups at `u_r0_u_bs4` and `u_r0_u_e1`. Existing plan geometry gives no view of their cell seats.
- `col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8` has a narrow northern top-edge channel whose estimate reaches 1.04. Displayed max hop is 397.4 µm and all shown hops are within 405 µm. The row adds or replaces 16 internal relay-depth records and keeps the shown face windows and macro aisles.
- `col_h9_r2__t1__cl774acf45__pv11b6518d` has a wider central aisle and a 356.5 µm maximum shown hop. The renderer labels routing demand unmodeled. Two added or changed sink-depth rows still need their placed geometry checked.

These static renders show where the existing channels and displayed stations sit. They leave the new sink-register locations, clock-tap loads after seating, detailed pin access and PDN continuity unobserved. No route verdict is issued. Use actual candidate placement images to review the upper turn and new register banks before routing.
