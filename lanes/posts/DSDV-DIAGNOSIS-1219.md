# DSDV-DIAGNOSIS-1219 -- the 16 unrouted dsdv_slice units: one row each (S81-DSDV-PREFLOOR, COORD 12-19 owner directive)

Owner directive (quote): "push all the unrouted types asap; do not retry blindly; you must fix all the problems; diagnose the problems first."
Date 2026-12-19 ~16:30 UTC.  Sources (read-only): hub lanes/GAP-AUDIT/GAP-UNITS.tsv (05:20 PST, rows 13-28), lanes/CANCEL-DESIGN-FAIL.tsv,
lanes/posts/{S81-OVFSTOP-10,S81-DSDV-PREFLOOR,S81-DSDV-XSTREET}.md, and one low-priority probe of each unit's newest kit
(/tmp/s81preflo/diag_probe.sh, output intel2:/tmp/s81preflo/diag_probe.out -- xrt1/norm_finish LEF sha, `grep -n PG-CORECONN-2 pdn.tcl`,
u_xr origin/orient + y mod 0.064, NEXT_ITERATION.json, last OT_GRT_STOP / GRT-0096 / GRT-0116 lines, FAIL markers).  No launch, no write on build hosts.
Kit paths below drop the prefix /srv/opentallas-scratch2/claude/.  E = EXTRACTED (file:line), I = INFERENCE.

## Per-class count (a unit can be in several classes)
| class | units | n |
|---|---|---|
| A. xrt1 off the power grid (pdn.tcl `PG-CORECONN-2 ... u_xr skipped, view has no landable PG geometry`) | t1 t3 t5 t6 t7 t8 t10 c3x_t1 iq kv512 lepe_mu lepe_nh_mus lepw_mu (t4 kit: 0 lines; t9 plan-of-record kits: 0; lepw_mus: not probed) | 13 |
| B. sealed-plan norm_finish off the power grid (`u_xf_u_f skipped ... xfin_signed_1104 ... VDD has no PG pin geometry`) | t3 t6 lepe_nh_mus | 3 |
| C. old xrt1 view 88d1ce73 in the kit (DRT edge-pin EOL access; proven on t6) | t3 (DB-swapped arms only) t6 (DB-swapped arm only) lepe_nh_mus | 3 |
| D. GRT overflow above the gate (real congestion, located below) | t3 t4 t5 t7 t8 t10 c3x_t1 kv512 lepe_mu lepw_mu lepe_nh_mus lepw_mus (M11 1,163) | 12 |
| E. NOPROG watchdog false positive killed a valid arm (round restart / slow host; fix PR #353 not merged) | t3 (rows 417, 420, 422, 423) t6 (421) c3x_t1 (419, 5.8 h no new report) t4 (414, 416: I, round-reset form) | 4 |
| F. GRT residual under 999 refused by the 3-bin concentration rule (#348 raises it to 12 bins) | iq (770) | 1 |
| G. routed clean but stage-1 NOT-ROUTED on PG | t1 | 1 |
| H. routed DB, record/ECO pending (no routing blocker) | lepw_mus | 1 |
| I. in progress on the fixed (plan-of-record, exact-view) placement | t9 | 1 |

Common next step for every class-A/B unit: regenerate from the LIVE plan 33aebeb712b4 (norm_finish xfin_signed_1126sgn with VDD/VSS; xrt1 exact aaece3e8 via
EXTERNAL-VIEWS) and gate before launch: `grep -c PG-CORECONN-2 pdn.tcl` == 0, xrt1 sha aaece3e8, u_xr R0 y mod 0.064 == 0.028 (MX kits read 0.036 = mirror, I: on grid).
Class D then needs a unit-specific placement lever measured on that new placement -- not an identical retry.

## Units
| unit | stopped (stage, time UTC) | EXTRACTED root cause + evidence | lever (proven / candidate) | tried + measured | next action + host + prediction / falsifier | owner |
|---|---|---|---|---|---|---|
| c1x_C__t1 | routed (DRT final 1, 13 it, 7h09m), stage-1 NOT-ROUTED | A + G: E epyc13 S81-OVFSTOP-10/m11arms/t1_m11/.../pdn.tcl:19 u_xr skipped (xrt1 c1f0a4ab); E S81-OVFSTOP-10.md:2310 "stage-1 NOT-ROUTED on PG", 2 PSM-0039 defects (xrt1 VSS/VDD 46 M5 shapes); GRT final 646 (5_1_grt.log:1392) | proven: exact xrt1 view puts u_xr in core_pg_M5 (t9pr: 0 skips, S81-OVFSTOP-10.md:2313) | M11 + 11-30 view: GRT 646, DRT final 1 (E 2310) | live-plan regen running: spec s81_dsdv_slice_c1x_C__t1_1219045354 (E S81-OVFSTOP-10.md:2327); predict PG gate 0 skips -> stage-1 ROUTED; falsified if pg_connectivity still blocks | S81-OVFSTOP-10 a2fa52a98aeb34fd3 |
| c1x_C__t3 | GRT, cancelled 12-19 01:22-ish (dcap020) | A + B (E epyc7 S81-DSDV-PREFLOOR/c1x_t3.dcap020/.../pdn.tcl:16-17) + D: face-flop band (E S81-DSDV-PREFLOOR.md 12-18 23:55 + 12-19 13:15 sections: bin (700,0) util 0.448-0.459 = FIRM face flops of leafdn_o3 530 / leafup_i3 154 port pins beside u_xr; abort hot box (688,43)-(731,86) 19%, OPEN-HOTSPOT) + E (rows 417, 420, 422, 423) | candidate: move u_xr north (positions-only overlay; port seats are not overlayable, S81-DSDV-PREFLOOR.md 12-19 16:00) | M9 80-101k; M11 iter-10 36,952; +exact xrt1 34,258 (not met); density cap 0.20 47,379 (FALSIFIED); all on sealed placement 5ba3de2e | live-plan regen + u_xr-north overlay, epyc7/epyc13; registration owed (proposed: bin (700,0) <= 0.30, box -40%; falsified if box < -20% or total >= 32,000) -- awaits COORD | S81-DSDV-PREFLOOR (us) |
| c1x_C__t4 | GRT abort iter 10 | D: E epyc9 S81-DSDV-OUTLINE/arm_xout_m11/.../run_grt.log:9894 `ITER_OVERFLOW overflow=46401 hot=(301,559)-(344,602)um share=13% OVER-MACRO fix=widen-channel`; 10-um re-read: x 300-340, y 480-720 = east edge of g_bank[1] SRAM column (x 242-337) + 69-um channel to g_bank[2] (E S81-DSDV-PREFLOOR.md 12-19 16:00). No PG skip lines in this kit (I: pdn differs; check). E: rows 414, 416 (I: round reset) | candidate: move g_bank[1] u_mem column west 34.56 um (channel 69 -> ~104 um) | M11 + 11-30 view: 46,401 at iter 10 | positions-only overlay on the live plan, epyc13; proposed: hotspot -50% at iter 10; falsified if < -20% or a new bank0/bank1 hotspot > old peak -- awaits COORD | S81-DSDV-PREFLOOR (us; COORD 12-19) |
| c1x_C__t5 | GRT abort iter 10 | A (E epyc9 S81-OVFSTOP-10/m11regen/t5_m11/.../pdn.tcl:19) + D: E run_grt.log:10910 `overflow=60675 hot=(430,215)-(473,258)um share=19% cong_class=NOT-CONGESTED` (classifier stale, GAP-UNITS:17 "UNMEASURED"); I: box straddles u_xr's west/top edge (u_xr R0 440.748, 69.276; 207x164) | NOT MEASURED: per-bin class of congestion-10.rpt (cheap: cong_class.py on that kit) | M11 + 11-30 view: 60,675 at iter 10 | measure class first (cong_class.py, epyc9, minutes); then live-plan regen with exact views; owner registers | S81-OVFSTOP-10 |
| c1x_C__t6 | DRT running (swap arm, it 49); M9/M11 live regen being built | A + B (E epyc9 S81-DSDV-PREFLOOR/c1x_t6.m11eol/.../pdn.tcl:16-17) + C: old view 5,379 Lef58EolKeepOut on u_xr stalled DRT at 5,623 (E S81-DSDV-PREFLOOR.md 12-18 14:20); E row 421 | PROVEN: 11-30/exact xrt1 view (swap arm: u_xr EOL 25, DRT 393,415 -> 481 at it14 -> 233 at it43; GRT 18) | M9 10.9-24.9k; M11 17 (old view, DRT stall); M9 at density 0.5 6,764 (it20); swap arm as above | live-plan regen (exact xrt1 + 1126sgn norm_finish), ONE build -> M11 + M9 arms (same macro_place), fork running; predict PG gate 0 skips and M11 GRT <= 999, M9 > 999 | S81-DSDV-PREFLOOR (us) |
| c1x_C__t7 | GRT abort iter 10 | A (E .../t7_m11/.../pdn.tcl:19) + D: E run_grt.log:10664 `overflow=25825 hot=(430,473)-(473,516)um share=34% NOT-CONGESTED` (stale class); S81-OVFSTOP-10.md:1885 newest canary ended at CTS normally | NOT MEASURED: cong class of congestion-10 | M11 + 11-30 view: 25,825 at iter 10 | measure class (cong_class.py, epyc9); live-plan regen; owner registers | S81-OVFSTOP-10 |
| c1x_C__t8 | GRT final (FINAL_OVERFLOW) | A (E .../t8_m11/.../pdn.tcl:19 -- skip although macros/ holds exact aaece3e8: pdn.tcl generated from the older view, I) + D: E 5_1_grt.log:1440 Total 17,170; :1450 `hot=(430,43)-(473,86)um share=21% OVER-MACRO fix=m9-grant` (south face below u_xr's west corner -- I: same face-band class as t3) | candidate: face-band / u_xr move (as t3) | M11 + exact xrt1 file: 17,170 final | regen from live plan (pdn.tcl regenerated with exact view); owner registers | S81-OVFSTOP-10 |
| c1x_C__t9 | GRT in progress (plan of record) | old hand-edited macro_place off grid by 0.048 um (E S81-OVFSTOP-10.md:2262-2290, PR #345); regenerated from plan of record: u_xr (475.308, 69.276) on grid, 0 PG skips (E :2296-2313) | proven fix applied (regen) | t9pr_m11 iter 6: 6,155; t9pr_m9 iter 5: 101,086 (E :2323) | owner: if M11 final <= 999 and M9 > 999 -> exception row-replace dry diff, then route | S81-OVFSTOP-10 |
| c1x_C__t10 | GRT final, GRT-0116 | A (E .../t10_m11/.../pdn.tcl:19) + D: E 5_1_grt.log:1392 Total 208,755 (H 49 / V 35); census 709,605 earlier (E S81-OVFSTOP-10.md:1556) | NOT MEASURED: where the 208,755 sits (cong_class.py on congestion.rpt) | M11 + 11-30 view: 208,755 final | measure (epyc9); die-wide magnitude -> I: needs a plan-level outline/placement change, not a knob; owner registers | S81-OVFSTOP-10 |
| c3x_C__t1 | GRT abort iter 10 | A (E .../c3x_t1_m11/.../pdn.tcl:19) + D: E run_grt.log:12401 `overflow=59163 hot=(387,344)-(430,387)um share=7% NOT-CONGESTED` (spread; stale class) + E row 419 (78,757 flat 5.8 h: slow-host form) | NOT MEASURED: cong class (spread, 7% top box) | M11 + 11-30: 59,163 at iter 10; earlier uncapped >= 78,757 | measure class; live-plan regen; owner registers | S81-OVFSTOP-10 |
| iq_C__t1 | GRT final 770, refused | A (E intel2 S81-OVFSTOP-10/m11regen/iq_t1_m11/.../pdn.tcl:19) + F: E 5_1_grt.log:1434 Total 770 (H 13 / V 20) then run_grt.log:13956 `GRT-0116 ... above the residual allowance` (770 <= 999 -> concentration rule, 3 bins) | candidate: #348's 12-bin rule (or an explicit OT_GRT_RESID_BINS) -> DRT; PG via regen | M11 + 11-30: 770 final | live-plan regen running (spec s81_dsdv_slice_iq_C__t1_1219045451, E S81-OVFSTOP-10.md:2327); predict GRT accepted under 12 bins, then DRT; falsified if CONCENTRATION still refuses | S81-OVFSTOP-10 |
| kv512_C__t1 | GRT abort iter 10 | A (E .../kv512_t1_m11/.../pdn.tcl:19) + D: E run_grt.log:11324 `overflow=144942 hot=(387,387)-(430,430)um share=10% NOT-CONGESTED` (stale) | NOT MEASURED: cong class | M11 + 11-30: 144,942 at iter 10 | measure; magnitude -> I: plan-level change; owner registers | S81-OVFSTOP-10 |
| lepe_mu_C__t1 | GRT final, GRT-0116 | A (E .../lepe_mu_t1_m11/.../pdn.tcl:19) + D: E 5_1_grt.log:1435 Total 152,736 (H 37 / V 37); census 565,040 (E S81-OVFSTOP-10.md:1622) | NOT MEASURED: where it sits | M11 + 11-30: 152,736 final | measure; plan-level change; owner registers | S81-OVFSTOP-10 |
| lepe_nh_mus_C__t1 | GRT running since 12-16 (orphan container, ot-run client died 12-16) | A + B (E epyc8 S81-DSDV-PREFLOOR/lepe_nh_mus/.../pdn.tcl:16-17) + C (xrt1 88d1ce73) + D: M9 (5_1_grt.tmp.log:224), watchdog notice 55,498 flat at round 10 (E FLEET-WATCH-1015.md 12-16 14:45) | none on this kit: every class-A/B/C defect is in it | M9 old view: ~55k flat | STOP-by-exact-id candidate (it cannot produce a routable result) and live-plan regen with exact views at M9 first; register after regen | S81-DSDV-PREFLOOR (us) |
| lepw_mu_C__t1 | GRT final (FINAL_OVERFLOW) | A (E .../lepw_mu_t1_m11b/.../pdn.tcl:19) + D: E run_grt.log:15365 Total 2,128; :15376 `hot=(516,344)-(559,387)um share=83% OPEN-HOTSPOT fix=grt-discriminator` (one concentrated box) | candidate: local density cap / channel at that one box (83% in one 43-um bin) | M11 + 11-30: 2,128 final | live-plan regen running (S81-OVFSTOP-10.md:2307); then a one-box lever; owner registers | S81-OVFSTOP-10 |
| lepw_mus_C__t1 | routed DB (M9 base), clk_t87 ECO record pending | H: E S81-DSDV-XSTREET.md:256 clk_t87 ECO base 55691c39 -> eb6c99f6 (epyc14 .../t87fix/fixrun), owed plan row (PR #263); M11 arm 1,163 (E :224, :243 spread 43 bins, top-3 26%) | proven for routing (M9 base routed); M11 A' arm registered (E :244-255) | M9 base routed; M11 1,163 | finish the ECO'd record + stage-1 checks (owner); A' M11 pair registered | S81-LEPW-MUS aa8122b115846ad98 |

## NOT MEASURED (cheap reads still owed)
- c1x_t5, c1x_t7, c3x_t1, kv512: per-bin congestion class of their iteration-10 congestion-10.rpt (cong_class.py, epyc9, minutes each) -- the kit classifier wrote NOT-CONGESTED, which GAP-UNITS already marks stale.
- c1x_t10, lepe_mu: location of the final 208,755 / 152,736 (cong_class.py on congestion.rpt, epyc9).
- c1x_t4: why its arm_xout_m11 pdn.tcl has NO PG-CORECONN-2 line (grep its pdn.tcl source/version; may hide a different PG gap).
- lepw_mus: pdn.tcl PG-CORECONN-2 / view shas of the routed kit (epyc14 t87fix) were not probed.


## ADDENDUM 2026-12-19 (S81-DSDV-PREFLOOR): the NOT-MEASURED cells, measured (read-only)

cong_class.py (per-bin class of the cited report; each kit's own failfast_rules.py for the total), epyc9
S81-OVFSTOP-10/m11regen/<arm>/gen/<unit>; full output intel2:/tmp/s81preflo/diag_measure.out (script diag_measure.sh).
'over-macro' = inside a macro outline; 'channel' = within 20 um of one; 'open' = elsewhere.

| unit (report) | total | H / V | over-macro | channel | open | hottest macros (over/nearest) | top 50-um hotspots outside macros |
|---|---|---|---|---|---|---|---|
| c1x_t5 (c-10) | 60,675 | 28,327 / 32,348 | 45% | 27% | 28% | u_cap 23,430; u_xr 18,420 | (400,250) 8,931; (350,250) 6,976; (400,200) 6,150 |
| c1x_t7 (c-10) | 25,825 | 24,198 / 1,627 | 29% | 56% | 16% | u_cap 7,720; u_mem 7,701 / 3,737 / 1,780 | (450,450) 7,953; (450,500) 5,942 |
| c3x_t1 (c-10) | 59,163 | 32,344 / 26,819 | 26% | 11% | 63% | u_xf_g_cp_0_u_e 21,040 | (400,350) 3,897; (350,300) 3,714; (350,350) 3,525 -- spread |
| kv512_t1 (c-10) | 144,942 | 74,790 / 70,152 | 5% | 10% | 85% | u_xf_g_cp_0_u_e 15,769 | (400,400) 20,050; (400,250) 16,964; (400,300) 13,544 -- x 350-450 column |
| c1x_t10 (final congestion.rpt) | 53,133 | 33,267 / 19,866 | 4% | 5% | 92% | u_cap 2,997 | (500,650) 8,371; (500,700) 6,315; (350,650) 4,730 |
| lepe_mu_t1 (final congestion.rpt) | 52,978 | 32,845 / 20,133 | 17% | 16% | 67% | u_cal_time 11,839; u_mem 4,403 | (450,650) 5,069; (400,200) 4,745; (350,200) 4,642 |

Notes: (1) t10 and lepe_mu: the m11regen kits' final congestion.rpt totals are 53,133 and 52,978 (c-10 57,843 / 53,409) --
NOT 208,755 / 152,736 as in the table above; those figures belong to another run/report: correct the row before acting.
(2) Classes the measurement supports: t5 = over-macro on u_cap + u_xr (xrt1 view lever + cap channel); t7 = CHANNEL beside the
u_mem SRAM column at x 450, y 450-550, nearly all horizontal (H 94%) -- a channel-width lever like t4's, not density; c3x_t1,
kv512, t10, lepe_mu = OPEN-AREA local density (63-92% open), kv512 concentrated in one x 350-450 column, the others spread.
(3) t4's pdn.tcl (epyc9 S81-DSDV-OUTLINE/arm_xout_m11, written 12-17 04:03 UTC) has NO PG-CORECONN-2 skip:
pdn.tcl:23 '9 placed macro(s) with M5 PG pins onto the tile M6 straps' (t6's sealed-plan pdn.tcl: 7 + two skips).  So
on that generation xrt1 (11-30 view c1f0a4ab) and norm_finish LANDED -- the skip is a property of the generator/plan
version that wrote pdn.tcl, not of the LEF alone (consistent with t8: exact LEF in macros/ but a skip from an older pdn.tcl).
