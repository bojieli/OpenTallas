# REVIEW-HEAD11 (independent visual review, plan hl11 pieces R and H) - 2026-12-06 06:24 PST

State found: both requests were NOT pending any more. AUTO-VISUAL-REVIEW wrote visual_review.json GOOD (R 05:49, H 06:06 PST) and the
controller resumed both (epyc9 units private-visual-resume-1cff0a52... and -cdb88ba5..., in 4_1_cts at 06:20 PST). Nothing was stopped.
Identity: 3_place.odb sha256 on epyc9 = request odb_sha256 for both (R e2d520bb..., H 008fc488...); images viewed have the same
sha256 as in the auto reviews (auto_geom.png, layout.png, density.png). visual_review.json of both requests replaced by mine
(verdict GOOD = accept, same hashes/fingerprint; the previous reviewer string was "AUTO-VISUAL-REVIEW measured placement").
Viewed: geom/auto_geom.png + auto_geom.json + geom.tsv + placed_scan.tsv, layout_review/place/{layout,density}.png + smells.json.
Cut counts below are my own static count on geom.tsv (nets whose placed pins lie on both sides of a cut; raw tracks = all M3+M5+M7+M9
tracks, no power-grid derate). They are static estimates, not a router result; GRT was deferred and has not run on either piece.

## R hd_lep0N (855.36x1408.32, request 1cff0a52...) : ISSUES-ACCEPT
- Arrangement: 2 hard cores (u_rg3.u_pair x 8.6-786.2 y 17.3-509.8; u_rg0.u_pair x 67.4-845.0 y 846.7-1339.2, both block M1-M7),
  10 SRAMs in two aligned stacks in the middle band (x 304-473 y 588-789; x 613-782 y 631-833, 14 um channels between them).
  Placement legal: 0 violations, 0 cells on macros, 0 unregistered pins, clock entry not on a macro.
- Pin faces: W 2785 pins on the middle band only (28 % of the face, opposite the logic: correct), E 5812 pins y 0-865, N 513.
  Peak 8.3 pins/um combined, 0.26 of the tracks of one layer: no pin-access problem.
- Channels (static): middle band vertical cuts 0.11-0.20 raw use, horizontal 0.07: open. West strip beside rg0 0.02-0.22, top strip ~0.
- WATCH (route risk, not proven): east strip beside rg3, x 786-851 (65 um) y 300-510: 3613-3656 nets cross y 400-500 against
  4964 raw vertical tracks = 0.73-0.74 raw use (auto-geom channel_v 3.3 at x 817-827 y 387 is the same place). The E-face buses for
  the lower half all turn north here. Relief exists on M8/M9 over the core. If GRT overflows, it will be here.
- SIGN-OFF defect that is not a placement defect: post-place setup WNS -318.6 ps ideal clock (-247 ps propagated frame), 19 endpoints,
  TNS -430 ps. Gate is -42 ps. Unstationed long paths: u_rrl_25 -> u_cland_rst_monitor 1000 um, u_rrl_5 -> u_cland_origin_rst 884 um
  (no plan row, as HEAD-HL9 already reported), u_ist_i_rs0_p_3 / rs3_p_3 -> u_rg0/u_rg3 txl u_st/v_o 801-828 um (19 bits each).
  This placement will route, but R will not sign off on timing until those rows get stations / the tap rebalance lands.
  Running it to route is still useful (measures the east strip and the real endpoint list).
- AUTO-GEOM FAILs r2r, r2r_count, partial_face (W, by design), relay_collapse, channel_h 1.21 (y 510-520, my cut count 0.07): advisory.

## H hd_lep0N_h (216.0x1408.32, request cdb88ba5...) : ISSUES-ACCEPT
- Arrangement: 5 SRAMs 92x39 um at x 12-170 y 249-480, 20 SRAMs 51x21 um scattered (not arrayed) over x 19-202 y 454-904; macros
  block M1-M4 only. All logic (247k instances) sits in y 130-1050, densest y 480-880; y 0-130 and y 1050-1408 are empty
  (62 % empty, fill 0.113). Placement legal: 0 violations, 0 cells on macros.
- Timing is clean at this stage: setup WNS +40.8 ps ideal clock (-27 ps propagated frame), 0 setup violators. The 1684 unregistered pins
  (cland_* / coll_i3 / lepf / lepk / unit landing pins), 12 opposite-face pins (E-face lepf_i0 pins to cells at x 48-57, 150-170 um
  across the strip), r2r 929 um x4802 and relay collapse 2076 therefore do not show as a timing problem: advisory.
- Aspect 6.52 itself blocks nothing, but it causes the one real risk:
  WATCH (route risk, not proven): vertical congestion in the logic band. Nets crossing a horizontal cut over the full 207 um width:
  y 625: 11544, y 650: 12251, y 675: 11399, y 700: 12238, y 725: 12032, y 750-800: 11161-11966, against 13057-15915 raw vertical
  tracks (M3 lost under macros) = 0.75-0.88 raw use from y 550 to y 800 (0.54-0.67 at y 450-525, 0.39-0.44 above y 850).
  After power-grid and pin-access loss this is at or over capacity; local density there is 0.81. I expect GRT overflow first
  around x 0-110 y 600-750 (auto-geom col_v 4.5 at x 20 y 732; channel_h 1.6 at y 777-799).
  It is NOT a floorplan dead end: remedy if GRT overflows = spread the logic and the 20 small SRAMs into the empty 62 %
  (lower placement density / stretch the macro seats over y 200-1100), same outline, no plan change.
- Not blocking by owner rule (aspect, fill, empty, pin-register, relay, channel estimates are advisory; no proven routing blocker).

## Not done
No GRT, no STA, no re-run by me. Nothing stopped or launched. No verdict on West (hd_lep0N_w, request f2b0ab8c..., not in my task).
