# CORRECTION 2026-12-16 — the percentages in this post are WITHDRAWN; the geometry stands

**Written into this post by lane CONGCLASS-FALSEZERO on COORD's direct instruction 2026-12-16, because this lane is dormant and cannot correct itself** (`GRT-NOTCONGESTED` is listed `dead` in `lanes/DEAD-LANES.tsv` — "no heartbeat, no recent post, no running unit or container" — and does not appear in `lanes/live_spec.tsv`). **The measurement behind this correction is lane S81-OVFSTOP-10's**, not mine; I quoted several of these percentages onward myself before they were audited, which is how they reached COORD.

**THE CONSEQUENCE, first, because it changes work rather than wording: "it sits over macros RATHER THAN in the channels" can no longer by itself justify NOT widening a channel.** That claim compares two subsets of a truncated set, and the dropped tail can sit anywhere, including in the channels. The number that bears on the decision is the **absolute overflow in the channel gaps**, which is a genuine lower bound and is already measured in this post. That is a stronger basis than the percentage ever was. COORD gave the user the comparative claim on the morning of 12-16 as the reason these types are not closing, and has withdrawn it in that form.

## Why: `congestion-N.rpt` truncates at 10,000 markers PER DIRECTION

A capped report's **sums are lower bounds** — truncation can only remove overflow, never add it. Its **shares are not bounds in either direction**, because numerator and denominator are both truncated. Calibrated on `dsdv_slice_c1x_C__t10`, the one unit with a real phase-2 final table to compare against: its capped report holds **69,715 of a true 709,605**, so **the cap hides 90.2%**, and a box published at 65.0% of the capped total is **6.0%** of the real total — overstated roughly tenfold.

Measured cap state of the three units whose class splits this post publishes:

| unit | report | markers H / V | cap state | final table |
|---|---|---|---|---|
| `dsdv_slice_c1x_C__t7` | `congestion-10.rpt`, 11,656,565 b | **10000 / 10000** | **both at cap** | **none** — only the clock-only `0 / 0 / 0` |
| `svc_hi_dsdv_svc_rs__t6` | `congestion-5.rpt`, 12,247,261 b | **10000 / 10000** | **both at cap** | no `5_1_grt.log` in that tree |
| `svc_lo_dsdv_svc_rs__t4` | **NOT LOCATED** | — | **UNAUDITED** | — |

**`dsdv_slice_c1x_C__t7` is UNRECOVERABLE, not merely withdrawn.** Both directions are at the cap *and* its only `Total` row in the whole log is the clock-only `0 / 0 / 0`, so **no uncapped denominator exists anywhere on disk** for that unit. Its percentage cannot be rescaled later — it can only be re-derived from a new uncapped report, which needs the marker-cap knob that cannot be built until someone rebuilds the ot image. **Nobody should plan a rescale.**

**Two honest gaps, kept as gaps.** `svc_lo_dsdv_svc_rs__t4` was NOT LOCATED: no `congestion*.rpt` under its live arms, none found on epyc9 or epyc10. **Unaudited is not uncapped** — and since a cap can only remove overflow, a report of that magnitude is presumed suspect rather than presumed fine. And for `svc_hi rs__t6` the file reachable today sums to **54,575** (H 27740 / V 26835) against this post's **48,401** (H 26087 / V 22314): **the exact file behind the published percentage is not the one measured.** A correction that overstated its own completeness would be the thing it is correcting.

## The three-way verdict

- **As a SHARE — none of the three survive.** Every percentage below is withdrawn.
- **As GEOMETRY — all three survive**, and this was checked rather than assumed: every marker a capped report *does* contain is a true observation with correct coordinates. So these stand: the hot-spot box coordinates; `ot_s81c_attn_hcore` at 157.68 x 259.2 um with LEF obstructing M1-M5 and M6/M7/M8/M9 free above it, 32 instances in both svc units; and the dimensions — 26 um west strip, 34.6 um vertical stack gaps, 38.9-41.0 um horizontal gaps, 199 um column pitch, the 41 um x-gap between the x0=665 and x0=864 columns. **The positive location claim is intact: there IS overflow over the hcore columns and in the inter-macro gaps, at those coordinates.**
- **As a COMPARATIVE or EXCLUSIVE claim — neither.** The defensible wording is "of the overflow the report lists, more sits over macros than in channels". It cannot support "the channels are fine" and cannot exclude untruncated overflow elsewhere on the die.

## Withdrawn figures, verbatim, with their line numbers

**Line numbers index `posts/GRT-NOTCONGESTED.md.bak-precorrection-1216`** — the byte-identical copy of this post as it stood before this correction was prepended. They were the live file's own line numbers until that moment; prepending this block shifted the body down, so the backup is the artifact they point at. Every quoted string below is still searchable verbatim in the body beneath this correction.

- **line 5** — "`Macro 50%, channel 30%, over ot_sram_1r1w_128x256_m1_r2c2`" — WITHDRAWN (t7, both directions at cap, unrecoverable). The master name, its M1-M4 obstruction and M5-M9 free stand.
- **line 5** — "`Hot bins 10% of die`" — WITHDRAWN (share of a truncated bin set).
- **line 6** — "`Macro 70%, channel 28%, over ot_s81c_attn_hcore (blocks M1-M5). Hot 12%.`" — WITHDRAWN (t6, both directions at cap). The master, its obstruction and the instance count stand.
- **line 7** — "`Macro 74%, channel 26%, ot_s81c_attn_hcore. Hot 4%.`" — WITHDRAWN as UNAUDITED (svc_lo rs__t4 report not located); not shown capped, and not shown uncapped either.
- **line 18** — "`69% of overflow in bins over hcore, 30% in gaps`" — WITHDRAWN.
- **line 18** — "`75% of overflow is at x<100 um (36519 of 48401)`" — WITHDRAWN as a share. The absolute **36,519** is a genuine lower bound and survives; the denominator 48,401 is a truncated total, so the ratio is not.
- **line 19** — "`61% over hcore, 26% gaps, 7% over ot_hdc_v41x_attn_tr_x_xoff16`" — WITHDRAWN.
- **line 19** — "`78% of overflow at x 800-900 (30842 of 39413)`" and "`19270 at y 2200-2300`" — WITHDRAWN as shares. The absolutes **30,842** and **19,270** are lower bounds and survive.
- **line 24** — "`75% of overflow sits in x<100`" — WITHDRAWN (restatement of line 18).
- **line 40** — "`unlike rs__t6 (H 54%) and rs__t4 (H 64%)`" — WITHDRAWN. **Note the mixed comparison**: the `V share 65% at it 0 and 74% at it 3` on the same line comes from the GRT **log's own per-iteration 2D overflow** (1767641, H 616747 / V 1150894 …), which is NOT capped and survives; the two figures it is compared against are computed from capped reports. An uncapped ratio and two capped ones were set side by side as if commensurable.
- **line 49** — "`the V-heavy 74% share`" — survives (log-derived, uncapped), listed here only so a reader is not left guessing which of line 40's numbers fell.
- **line 51** — "`keep it only for the t6 type where 75% of overflow was at x<100`" — the share is WITHDRAWN; the sizing recommendation it supports should be re-justified on the absolute 36,519 and on the 26 um strip geometry, both of which stand.

## What a reader should do with this post

Take the **geometry, the absolute sums, and the macro/LEF facts**. Do not take any percentage, any "N% of overflow" phrase, or any "over macros rather than channels" comparison. Where a recommendation in this post rests on a share, re-derive it from the absolute gap overflow before acting — and for `dsdv_slice_c1x_C__t7`, do not attempt a rescale at all.

The classifier defect that produced the `cong.total 0` / NOT-CONGESTED rows discussed in this post is separately fixed in PR #118, which also stops `cong_classify` describing capped shares as lower bounds and adds `shares_of_truncated_report` to the record so a reader can filter rather than parse prose.

---

# GRT-NOTCONGESTED (Sonnet lane) 2026-12-13
- FINDING (EXTRACTED): CLASSIFIER BUG, not watchdog. The kit copy of failfast_rules.cong_features takes the last "Total" row of 5_1_grt.log. With OT_GRT_CLOCK_FIRST the log holds a clock-only-phase table "Total ... 0 / 0 / 0" (c1x t7 log line 334, t6 line 1473). It overwrote total=60546 with 0, so cong_classify returned "total<1000 -> NOT-CONGESTED, fix none". NEXT_ITERATION.json shows cong.total=0 next to overflow=60546. The fix is already in rt/current (iteration stops skip that table); kits built earlier carry the old copy.
- Watchdog (ITER_OVERFLOW iter 10 > 20000) is correct: congestion-10.rpt has real bins with capacity 5-12 vs usage 6-21. The stops are valid; do NOT resume these runs.
- RE-MEASURED with rt/current rules, read-only, decision taken from each NEXT_ITERATION.json:
  - dsdv_slice_c1x_C__t7 total 60546: OVER-MACRO / widen-channel (also CHANNEL). Macro 50%, channel 30%, over ot_sram_1r1w_128x256_m1_r2c2 (blocks M1-M4, M5-M9 free). Hot bins 10% of die; M9 already used.
  - svc_hi_dsdv_svc_rs__t6 total 48401: OVER-MACRO (also CHANNEL). Macro 70%, channel 28%, over ot_s81c_attn_hcore (blocks M1-M5). Hot 12%.
  - svc_lo_dsdv_svc_rs__t4 total 39413: OVER-MACRO (also CHANNEL). Macro 74%, channel 26%, ot_s81c_attn_hcore. Hot 4%.
  - svc_hi rs__t5_att 40990 (GRT-CENSUS): same pattern (routecut H58019 V49007 at 26% usage); not re-run (old 12-10 kit).
  - svc_lo rs__t7: never reached GRT (cell_check 730057 > 400000 cap); its NOT-CONGESTED row is stale and unrelated.
- DECISION: real physical cause (macro-top congestion plus narrow channels), M9 already granted. Fix is structural: widen channels / spread or re-seat the macro walls at the hot spots (t6 box x0-43 y645-688); S81 growth allowed. No settings-only relaunch exists. No unit can be resumed without the watchdog stop; raising OT_GRT_ABORT_ITER_OVF would only reproduce the same overflow.
- PLAN: no relaunch from me, nothing launched, no dirs modified. Owners: c1x t7 -> S81-DSDV-EXEC a91c08f914a9c9c37; t6/t4/t5_att -> S81-DIE-BIND-LANE outline rows / PLACE-S81-SVC. Optional follow-up: refresh the kits' failfast_rules.py from rt/current so future stops report the right class.

## 2026-12-13 FAMILY PROPOSAL for S81-T9-BIND (adca2c82e548eff2d): ot_s81c_attn_hcore across rs types (analysis only, no launches; R62 example-first: wait for rs__t2_att GRT)
Method: rt/current classifier, per-bin 8 um overflow from congestion-10.rpt (capped at 20000 markers = lower bound), macros.tsv geometry. Layer detail is NOT in congestion-10.rpt ("on Layer -"); only H/V is. Labels below.

RE-MEASURED
- ot_s81c_attn_hcore: 157.68 x 259.2 um, hard core, LEF obstructs M1-M5 (OBS M4/M5 seen); free over it M6 (H), M7 (V), M8 (H), M9 (V). 32 instances in both rs__t6 and rs__t4.
- svc_hi rs__t6 (die 984.96 x 3335.04, H 26087 V 22314): 69% of overflow in bins over hcore, 30% in gaps. 75% of overflow is at x<100 um (36519 of 48401), y 600-1000 (hot box x0-43 / y645-688; top bins x16-32, y640-890). hcore columns at x0=26 and 225, 8 macros stacked per column, vertical gap 34.6 um, horizontal gaps 38.9-41.0 um, west strip between die edge and column = 26 um. So the hot spot is the 26 um west strip + the 34.6 um stack gaps of the x0=26 column (nets u_bound.u_bin_i_attn_o*_p / u_bout_o_attn_i*_p).
- svc_lo rs__t4 (die 2013.12 x 3464.64, H 25173 V 14240): 61% over hcore, 26% gaps, 7% over ot_hdc_v41x_attn_tr_x_xoff16. 78% of overflow at x 800-900 (30842 of 39413), y 2100-2300 (19270 at y 2200-2300): top bins x816-872, y2192-2272. hcore grid: 8 columns (x0 69,268,467,665,864,...) pitch 199 um, x gap 41.0 um everywhere; rows y0 69, 674, 1486, 2091 (y gaps 345.6/553/345.6). Hot spot = the 41 um x gap between column x0=665 (ends 822.7) and x0=864, in the top hcore row (y 2091-2350).
- Layers: the only per-layer table in the t6 log (5_1_grt.log line 1461, clock-only pass, not iteration 10) shows M2-M6 at 0.65-0.91% usage, M7 0.09%, M8 0.02%, M9 0.00%: the upper layers are unused in that pass. EXTRACTED, but it is the clock-first phase, so it does not prove M7-M9 stay empty in phase 2.
- Inference (ESTIMATE): demand over hcore is on M6 (H) plus the gaps (M2-M6 all free in gaps); with M1-M5 blocked and M7-M9 reachable only through pin access, the overflow is pin-escape/ bus crossing at the macro edges, not capacity of M7-M9. Use H share ~54% (t6 26087/48401), ~64% (t4 25173/39413): H-heavy, so horizontal tracks (M6/M4/M2 in gaps, M6/M8 over macro) are the shortage.

ESTIMATE (design proposal; bind via S81-T9-BIND, to be checked on rs__t2_att GRT)
1. t6 / t_hi family: move the x0=26 hcore column off the die edge. West strip 26 -> >= 90 um (+64 um die width, 984.96 -> ~1049). Reason: 75% of overflow sits in x<100 where the strip is 26 um and only M6-M9 exist over the macros. (Bin usage ran 1.5-2x capacity, e.g. capacity 11 / usage 21, so ~2x the track room is the first estimate.)
2. t6 vertical gaps in the x0=26 and x0=225 stacks: 34.6 -> ~65 um (7 gaps per stack, +30 um each = +210 um height per stack, 3335 -> ~3545). Alternative if height is tight: widen only the gaps at y 640-890 (3-4 gaps, ~+120 um).
3. t4 / lo family: widen the 41 um x gap at x 822.7-864 to ~85 um (+44 um width, 2013 -> ~2057) in the top row; if the same pattern shows on other columns after rerun, widen all 7 x gaps (+308 um). The big y gaps (345-553 um) in t4 are unused vacancy next to the hot top row: alternative is to move the top hcore row (y0 2091) down into the 553 um gap (zero die growth) so the 41 um gaps are not stacked against the macro row at y 2100-2300 with the attn_tr_x_xoff* group.
4. Layers: no new layers. Keep M2-M9 (M9 already granted); no M10-M11 exception needed until a physical fix at M9 fails.
5. Die growth: S81 block outlines may grow (owner 12-08 02:00); estimates above are +64 um W and +210 um H for t6, +44 um W for t4; record sizes after each outline change.
6. t5_att: same hcore family and same signature (routecut H 58019 V 49007, 26% usage, GRT 40990); old 12-10 kit, not re-measured; apply 1-3 only after rs__t2_att GRT confirms.

CHECK PLAN: no probe launched (R62). When rs__t2_att (epyc13 kit work3_rs__t2_att, S81-SVC-DSDV-LANE) shows GRT, read only its congestion/GRT report and compare: if its hcore gaps are also <45 um and overflow stays over hcore, confirm; if it routes clean, the wider channel there is the target (do not touch its dir).

svc_lo rs__t7 (stale row): not a GRT unit. run-item stopped at cell_check: 730057 stdcells > 400000 run cap (KW_CELL_CAP_REPORT, plan plan_t7ba...). Needs a cap waiver (kits for c1x t7 and svc_lo rs__t4 already carry a CELL_WAIVER file) or a plan row that splits the soft parent: owner is the plan/outline row owner (S81-T9-BIND / S81-DIE-BIND-LANE), COORD to approve the waiver; S81-SVC-DSDV-LANE cannot decide it. After that it still needs GRT-free placement first (hcore family pitch applies as well).

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.

## 2026-12-14 CHECK of the sizing rule against rs__t2_att (read-only, INTERIM: no congestion-N.rpt written yet; GRT at iteration 4/10)
EXTRACTED from epyc13 S81-SVC-DSDV-LANE/work3_rs__t2_att/gen/svc_hi_dsdv_svc_rs__t2_att (outline 1512 x 1736.64, MAX_ROUTING_LAYER = M8, not M9):
- GRT 2D overflow per iteration: 1767641 (H 616747 V 1150894), 1051511, 713988, 508690 (H 130034 V 378656). V share 65% at it 0 and 74% at it 3. This is V-heavy, unlike rs__t6 (H 54%) and rs__t4 (H 64%).
- Pre-GRT routecut: FAIL overflow H 6013 V 3685, usage 21.1%, max layer M8, 7 cuts:
  1 H x=735 y965-1125 +790 tracks (142%) pinch over core hc_g_h_4; 2 H x=715 same range +699 (137%) pinch over hc_g_h_3; 3 H x=735 y530-655 +297 (120%) pinch over hc_g_h_5; 4 V y=485 x270-340 +227 (133%) pinch over hc_g_h_1; 5 V y=1030 x715-735 +192 (130%) STREET 15.1 um between hc_g_h_3 and hc_g_h_4; 6 H x=725 y475-495 +66 (108%) STREET 8.6 um between tr_3 and tr_2; 7 V y=485 x740-835 +64 (107%) pinch over hc_g_h_5.
  Bits crossing the pinches: 2678 vs 1888 tracks, dominated by an anonymous ~1700-1750 bit pass-through bus.
- pack_check_grt: verdict PACKED, hot_bins 502 > limit 300 (vertical hot bins 338); worst 57 um windows at (627,1710), (399,1425), (1083,1425), (399,1710), (798,1425). That is the LOCAL-DENSITY class: the classifier would not call it a channel problem.

RULE CHECK (ESTIMATE)
- Only 2 of 7 cuts (5, 6) are channel/street cuts that the "gap >= 65 um" rule covers. 5 of 7 cuts are pinches OVER the hcore: 2678 bits vs 1888 tracks, where only M6 and M8 are free for H (M1-M5 blocked). Widening gaps beside the macro adds bypass tracks but does not fix the macro pinch; the ~1700-bit pass-through bus has to be re-legged around the hcore column (routecut says: move the legs) or given a bypass channel.
- Track need from the routecut (ESTIMATE, scaling tracks per um from the cut itself, ~11.8 H tracks/um over the macro, ~23.6 over a free 4-layer H gap, ~14.5 V/um in a 3-layer V gap): bypass gap +33 um (cut 1), +30 um (cut 2), +13 um (cut 3), +16 um (cut 4); street 5: 15.1 -> ~28 um; street 6: 8.6 -> ~12 um. So 65 um is about 2x what the routecut needs; start at the per-cut numbers, keep 65 only if GRT at iteration 10 still overflows there.
- Layers: this kit is capped at M8. M9 adds a V layer only, so it helps the V cuts (4, 5, 7, and the V-heavy 74% share) but not the H cuts 1-3 (M10 is the only extra H layer and is an exception). The M9 guide should be included as already planned.
- Not covered by the rule: the PACKED hot windows at y 1425 and y 1710 (cell packing, 57 um windows). Handle with density/spread, not gap width.
- West strip >= 90 um: not supported by this unit (no overflow near an edge in the routecut); keep it only for the t6 type where 75% of overflow was at x<100.

## 2026-12-14 ROOT-TRACE PATCH + rs FAMILY CENSUS (read-only; private runs on 3_place.odb, nothing launched into any unit)
SIZING RULE UPDATE (supersedes the 12-13/12-14 rule above): the "gap >= 65 um / per-cut gap" numbers apply to STREET cuts only (cuts reported as "street N um between core A and core B" or "edge-strip"). Cuts reported as "pinch over core" (bits >> tracks over an hcore) are NOT fixed by widening gaps: they need the Fable P1 row (PLAN-RS-BYPASS-1214: tile-row regroup / register duplication / bypass) because the load is tile-internal broadcast, not through traffic.

(1) PATCH: routecut_dump.py root trace. Diff: intel2:~/coord/lanes/posts/GRT-NOTCONGESTED-routecut-roottrace.diff (92 lines, against rt/current routecut_dump.py). A net whose own name and attached instances are all repair-buffer names is walked back through single-input single-output combinational cells (buffers/inverters, not blocks, not sequential) up to OT_ROOT_HOPS=64, cached per net, and labelled "<base of first real net or driver instance> <root>". OT_ROOT_TRACE=0 gives the old labels. Private copy: epyc13/epyc7 /srv/opentallas-scratch2/claude/GRT-NOTCONGESTED/rc/routecut_dump.py. VALIDATED on rs__t2_att: "(anonymous) 1710/1752" becomes load_stage.out_w[] <root> (tiles 0/2/3: 414/372/259/191 per cut) and g_xsi_u_ib_q[] <root> (276/498/272), the same roots Fable found from geom.tsv. Limitation: a root that is unnamed logic inside u_bound shows as "u_bound <root>" (hierarchy prefix lost by base()); not yet traced further. Needs OPS-LANE to put it into the GRT-TOOLING patch set; not applied to any kit.

(2) CENSUS (dump from 3_place.odb with the patched script; routecut cut tables from out_<unit>/routecut.txt under GRT-NOTCONGESTED/ on epyc13 (t2att t6 t5att) and epyc7 (t4 t3)). Top-5 buses per cut only; labelled RE-MEASURED.
 - rs__t2_att (M8): CLASS A, tile broadcast. 5 pinch cuts: roots load_stage.out_w[] of tiles 0/2/3 and g_xsi_u_ib_q[] of tile 3; only cuts 5 and 6 are streets. FAIL H6013 V3685.
 - rs__t4 (M9, FAIL H27268 V26676, 14 cuts): CLASS A with extra shared sources. Pinch cuts 2-5,7,8: roots w_u_rsv_#_u_u_att_u_eng_#_Y[] (669-756), driver_g_srx_g_st_6/7_..._d_q[] (227-532), srx_u_ld.q / srx_u_ld.g_reg.r (244-329), load_stage.out_w[] (212-229), xsi_u_ib_q (238-1009), sms_smh_tdd.line[] (356-480). Cut 1 is a street (41 um, V, +1632) with the same roots. Same class, wider set of shared engine registers.
 - rs__t6 (M9, FAIL H48245 V97496, 22 cuts): CLASS B, boundary port buses. Dominant buses on the west-edge pinches are u_bin_i_attn_o0_p/net# (1505-1885) and u_bout_o_attn_i0_p/net# (944-1322) (named buffered port nets), plus source registers g_u_rsv_u_att_src_*_q[] <root> (298-483 per cut) and a small load_stage/ib component (191-356). Edge strip 26 um and stack pinches. Streets are only a minority (cut 5).
 - rs__t5_att (M9, FAIL H58019 V49007, 29 cuts): CLASS B (like t6): u_bin_attn_i0/net# (756-2136), u_bout_attn_o0/net# (686-717), u_bout_o_u_rsv_#_Y/Q_p_2/net# (731-1093) on pinch/edge cuts; load_stage roots only 105-338; 4 of the top 8 cuts are streets/edge strips (17.3, 15.1, 10.9 um) so the street rule applies there partly.
 - rs__t3 (M9, FAIL H21609 V13627, 31 cuts): MIXED. Cuts 1,2,4 are streets (17.3/17.3/23.8 um) carrying hcore-pin buses of tiles 0/1 plus u_bin_i_attnh_o0_p/net# (573-830) and load_stage.out_w[] roots (245-476): street rule + P1 both. Cuts 3,5,6,7,8 are pinches with port buses (u_bout_o_attnh_i0_p, u_bin_i_attn_o0_p, u_bin_attn_i0) and srx_u_ld.q roots. NOT shown to be pure class A: t3 is port-bus dominated like t6, with a smaller broadcast component. It is not the same class as t2_att.
 SUMMARY: same class as t2_att (A, tile broadcast): t4. Class B (boundary attn port buses + source registers at the die edge): t6, t5_att, t3 (t3 partly streets). So P1 (broadcast regroup/duplicate) fixes A; B needs a port/relay or pin-side change (attn in/out port buses run over the hcore column; move the ports' relay/feed away from the hcore column, i.e. a separate row), not gap widening and not P1. ESTIMATE; the root of the port-bus nets is the die-bound ports, which are named, so the patch labels them unchanged.
