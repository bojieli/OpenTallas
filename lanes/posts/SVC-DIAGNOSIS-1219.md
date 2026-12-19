# SVC-DIAGNOSIS-1219 (S81-SVC-OWNER, 12-19 ~13:40 UTC)

Owner directive: diagnose first, no blind retry, fix by class. EXTRACTED = read from the file named. NOT MEASURED = I did not read it. Stop lines are `NEXT_ITERATION.json` in `.../kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/<lane>/<unit>_<stamp>/gen/<unit>/` (abbreviated K/). Overflow = the stop-decision total at GRT iteration 10 (not a final total). No unit has a final GRT total <= 999.

## Classes

| Class | Units | One fix serves the class? |
|---|---|---|
| A. hcore-face over-macro H (W/E faces of ot_s81c_attn_hcore) | pvso_entry__t1, pvso_entry__t2, rs__t4_att, rs__t5_att | Not found. Growth failed (t4_att). Open: exact-view M11 (t2 arm running), column re-spacing (SVC-COLSPACE), per-layer face capacity (NOT MEASURED). |
| B. channel-dominated | rs__t3 (growth and gutter arms alike) | Candidate: CONG_FIX CHANNEL = cong_rung.py --rung widen (plan row, regenerate). Not tried. |
| C. DIE-WIDE (needs outline growth) | pvso_entry__t1_rs, pvso_entry__t2_rs | Cascade shelved by COORD: cascade-unit list for the family decision. |
| D. DPL-1101 diamond legalizer silent | rs__t1, rs__t6, svc_lo rs__t2, (rs__t3 earlier) | Yes: default negotiation legalizer + gutter, resume from 3_4 odb (iteration 5 passes on rs__t3 89,863 and rs__t1 100,720; legal odb not yet written anywhere). |
| E. diverged / stuck global placement | svc_lo rs__t1, svc_lo rs__t7 | Per unit; see rows. |
| F. never started | svc_hi rs__t5 | Type split (11.5 M flat cells). |
| G. lost to disk-full / sweep | negotiation copies on epyc10, gutter binds, D1 binds | Fixed by moving work to epyc13/epyc7 under ot-run. |
| H. old tally stops, no current arm | svc_lo rs__t4, rs__t5, rs__t6_rs | See rows. |

## Per-unit table

| Unit | Stopped (stage, time) | Root cause (EXTRACTED, evidence) | Lever | Tried and measured | Next action, host, prediction / falsifier | Owner |
|---|---|---|---|---|---|---|
| svc_hi pvso_entry__t1 | GRT stop it.10, 12-18 ~23:00 | OVER-MACRO, 58,701, hot 12 %, shares macro 62 / channel 29 / open 7 (K stop line, S81-SVC-HI-STACK kit, intel3). Older 12-13 run: 17,304, over-hcore H 9,487, only 24 % within 15 um of a face (lanes/evidence/S81-SVC-OWNER/congestion-10_pvso_entry__t1_dens_t1.rpt) | none credible; class A | arms G/L of HI-STACK (results NOT MEASURED by me) | no arm: no honest prediction. NOT MEASURED: why 58,701 vs 17,304 | S81-SVC-OWNER |
| svc_hi pvso_entry__t1_rs | DEAD at cts, older run | DIE-WIDE 262,028 (GAP-UNITS row; the 12-13 CODEX-VISUAL trial log is stale) | outline growth = cascade (shelved) | seam count for +138.24 um cascade: 38,541 misaligned port bits, die +138.24 um | D1 gutter bind on epyc13 (queued), then kit. Prediction: stays > 100k (gutter does not address DIE-WIDE); falsifier < 25,000 | S81-SVC-OWNER |
| svc_hi pvso_entry__t2 | M11 arm stop 21,618 it.10; M9 uncapped 146,782 | 81.6 % over-macro, hcore 11,112; 99 % of over-hcore H within 15 um of a face, W 5,796 / E 5,088 (congestion-10 report, hot.py, face.py); sealed hcore view f6b367c8 = full M1-M4 OBS | exact hcore view c852362c (M4 22 %, M5 40 % of area blocked) | M11 sealed: 21,618. Stop-line label LOCAL-DENSITY is wrong | (1) epyc7 spec s81_svc_hi_dsdv_svc_pvso_entry__t2_1219131514: exact view, M11, abort off, DRT probe; final <= 14,000, over-hcore H <= 4,000; falsifier >= 21,618. (2) epyc14 sparse-util arm (M9). (3) column re-spacing by SVC-COLSPACE | S81-SVC-OWNER, SVC-COLSPACE |
| svc_hi pvso_entry__t2_rs | GRT stop it.10, 12-19 ~01:00 | DIE-WIDE 56,084, hot 4 %, shares 74 / 22 / 1 (K stop line, intel3) | outline growth = cascade | none | on the cascade-unit list; no arm | S81-SVC-OWNER |
| svc_hi rs__t1 | place, DPL-1101 silent: 3 kits since 12-17 10:55 / 12-18 21:58 / 23:39; hung 33-41 h placers on intel3 / epyc10 | DPL diamond legalizer (DPL-HANG-2 post 12-17: 100 % in Opendp::diamondSearch) | negotiation legalizer + gutter | gutter arm copy gw_t1 iteration 5 = 100,720 (< 120,000; plain 142,985) | epyc13 dplneg2-gw_t1 running (writes 3_5 odb); when legal, resume the kit from it, then end the live container by exact id. Falsifier: > 120,000 at it.5 or no legal odb | S81-SVC-OWNER |
| svc_hi rs__t3 | GRT stop it.10, 12-19 ~11-12 UTC, two arms | CHANNEL: gutter arm 54,775 (macro 38 / channel 59 / open 2, hot 17 %); growth +120.96 arm 54,880 (30 / 65 / 3, hot 19 %) | channel widening | growth: no effect (54,880 vs 54,775); gutter fixed placement but not routing | CANDIDATE: cong_rung --rung widen on rs__t3; NOT launched. Prediction: iteration-10 total < 30,000; falsifier >= 45,000 | S81-SVC-OWNER |
| svc_hi rs__t4_att | GRT stop it.10, 12-19 05:56 | OVER-MACRO 34,074 (82 / 17 / 0, hot 24 %); over-hcore H 21,454, 99 % on the W face (c10_t4att.rpt, face.py); exact view c852362c already staged | none credible | growth +120.96 um: DPL passed unaided at 02:03Z, GRT 34,074 > 20,000 target. No third round (COORD 12-18) | NO PATH KNOWN | S81-SVC-OWNER |
| svc_hi rs__t5 | never started | SPLIT-NEEDED, 11,502,051 flat cells > 400,000 (GAP-UNITS) | type split | none | proposal owed (not written) | S81-SVC-OWNER |
| svc_hi rs__t5_att | GRT stop it.10, 12-19 ~06:00 | OVER-MACRO 48,749 (71 / 27 / 0, hot 34 %) (K stop line, epyc8) | none | 0.498 macro fraction, no gap | NO PATH KNOWN; no face histogram yet (NOT MEASURED) | S81-SVC-OWNER |
| svc_hi rs__t6 | place, DPL-1101 silent: kits 12-18 21:51 / 23:45 | same as rs__t1 | negotiation + gutter | gw_t6 at iteration 3: 113,735 (it.5 not read) | epyc13 dplneg2-gw_t6 running; same prediction | S81-SVC-OWNER |
| svc_hi rs__t6_rs | DEAD at cts, older | OVER-MACRO 80,633 (GAP-UNITS row) | none | seam cost of +120.96 cascade: 59,832 bits | D1 gutter bind queued on epyc13 | S81-SVC-OWNER |
| svc_lo rs__t1 | diverged global placement, 12-17 04:08 (dens_gpl9_lo1 run_route.log, iteration 82,900, overflow 0.4682) | stale evidence; old tally 56,663 OPEN-HOTSPOT | gutter plan + plain GPL (rebuild) | none since | bind queued on epyc13; kit after | S81-SVC-OWNER |
| svc_lo rs__t2 | place, DPL-1101 silent since 12-18 ~16:00 | DPL (DPL-HANG-2: window = cap 400, util 74.1 %, 29 bins > 100 %) | negotiation (+ gutter regen) | DPL-HANG-2 negotiation copy it.3 131,693 | DPL-HANG-2 owns the copy (epyc13 t2neg); NOT MEASURED lately | DPL-HANG-2, S81-SVC-OWNER |
| svc_lo rs__t3 | cts job (epyc10 3195724) + 3 old jobs | placer fixed via capped copy; GRT NOT MEASURED | n/a | cap-200 copy reached negotiation: 4,015,830 -> 1,173,472 (it.5) on the gutter proof | NOT MEASURED current state of the cts job | S81-SVC-OWNER |
| svc_lo rs__t4 | DEAD at cts, older | NOT-CONGESTED 33,032, fix none (GAP-UNITS) | none | none | D1 gutter bind queued; stop label NOT-CONGESTED needs a look | S81-SVC-OWNER |
| svc_lo rs__t5 | DEAD at cts, older | OPEN-HOTSPOT 61,939 (GAP-UNITS) | grt-discriminator | none | NOT MEASURED; no arm | S81-SVC-OWNER |
| svc_lo rs__t6 | gutter arm in GRT, iteration 4 (intel3) | early-iteration 2D 3,505,992: not a verdict | n/a | none yet | read iteration 10 when it lands | S81-SVC-OWNER |
| svc_lo rs__t7 | gutter arm global placement, log silent since 12-19 00:23 (epyc14) | NOT MEASURED (13 h without a log line) | n/a | older epyc7 job is in GRT | measure first: container state, gp log tail | S81-SVC-OWNER |
| svc_lo rs_w__t1 | gutter arm in GRT, iteration 8 (epyc10), 2D 878,125 | early-iteration count: not a verdict | n/a | none yet | read iteration 10 when it lands | S81-SVC-OWNER |

## Known gaps
- Per-layer capacity at hcore face gcells (SVC-OVER-HCORE-ANALYSIS step 1b): not done.
- Final (uncapped) per-layer GRT table: none exists yet for any svc unit.
- Rows marked NOT MEASURED above are the first reads for the next hour.
- No arm has yet written a legal 3_5 odb from the negotiation recipe.

Evidence copies: lanes/evidence/S81-SVC-OWNER/.
