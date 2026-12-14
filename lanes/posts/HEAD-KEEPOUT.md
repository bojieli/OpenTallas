
## HEAD-KEEPOUT 2026-12-13 (sub-lane of HEAD-LANE): the 26 HEAD "DIE KEEPOUT VIOLATED" marks, census by class
Labels: EXTRACTED = read from hub files; RE-MEASURED = I ran it; ESTIMATE = judgement. Nothing counted, no live tree, no tally file touched.

### What the 26 is (EXTRACTED)
- Tally column `die_keepout` (STAGE1-TALLY.tsv col 20; STAGE1-SUMMARY "DIE KEEPOUT VIOLATED (mark only, counted): 91 (S81 22, HEAD 26, QC 37, KV 6)"). Mark only: it blocks nothing, it is counted as a mark.
- Sources of the text: (a) lanes/evidence/LAYERS2/DIE-KEEPOUT-VIOLATED.tsv, keyed by db sha256 (STACK-TOOLS 12-08: die CLOCK/RESET PAD rectangles hit by block metal; HEAD rows hd_host_e 3bc2808210f1 clk 12 / rst 6 pad hits, hd_lep0N 566976b27306 254/49, hd_st_turn 03e3f5731316 1/3); (b) lanes/DIE-KEEPOUT-EXTRA.tsv (die-lane findings, 12-09): rows keyed by sha (hd_spn 1bd3fd857837, hd_serdes, hd_tile) AND unit-level rows "HEAD <unit> ..." that apply to WHICHEVER database the tally cites (the text says so: "Unit-level: shows whichever database is cited"). The mirrored list is lanes/MARKS-TO-CLEAR.tsv (class "die keepout / clock-reset reservation conflict", owner HEAD-FIX, fix ECO).
- Rule violated (EXTRACTED tools/die_plan/die_bays.py on main 64b844ce487d, relaxed rule): the die clock/relay cell SPOTS are 3.24 x 0.81 um rectangles from die_spots/s81_head/<type>.tsv (rt/f25a1116dc9b/tools/die_plan/die_spots/s81_head). A spot is violated when block signal wire (any layer through M9) or a cell is drawn inside it. Strap-only PG over a spot with a clear via path is allowed (relaxed 12-09, hit class strap_only_via_clear). The tally text "N spots with signal wire over them of M checked" = the HEAD-FIX census of 12-08 21:24 on the die-bound dbs; the M ("checked") are stale/odd (e.g. st_str "47 of 37": 47 is a distinct-net count, the list has 328 spots; ctl_n "of 231" vs list 105): the hit numerators are real, the denominators are not the current list sizes.
- The checker is NOT in the tally script: the tally only copies text. The measuring tool is die_bays.py (run as in HEAD-FIX/ctlchk.sh: openroad -python, BAYS_ODB, BAYS_TSV).

### Unit table (26). cited sha = STAGE1-TALLY odb_sha256 (12 chars; full sha in the tally row). hits = census text on the cited db unless noted.
| unit | cited db sha | keepout text (short) | class | real / artifact | better db or fix |
|---|---|---|---|---|---|
| hd_ctl | 2504eecda99a | "123 of 856 occupied (old arm), being rebuilt (clkspot-v2)" | K1 | STALE TEXT: cited 2504 IS the rebuilt+ECO db; RE-MEASURED below: 163 bays, 0 hits | delete the mark (RECORDS-HYGIENE) |
| hd_spn_wshim_rx | a5ea4f0eb40c | "10 of 10 occupied (old arm)" | K2 | real on cited db; clean db exists | 35ca612ce7f9 spot 0/199, DRC 0, pins ok (HEAD-FIX, EXTRACTED) |
| hd_st_n3_turn | ec0e39f336ca | "42 of 160 occupied (old arm)" | K2 | real on cited db; clean db exists | 9d2d889126ae spot 0/87 (EXTRACTED); d842b7de5dee has 51/87, do not use |
| hd_spn_wshim_tx | 6123686adf0f | "7 spots ... of 13" | K2 | real on cited; list now 122 spots | 14298ca87242 spot 0/122 (r2 kit, EXTRACTED) |
| hd_spn_eshim_rx | 37a20c4fb6ab | "6 spots ... of 9" | K2 | real on cited | cce5171cc52d spot 0/24, classifier real 0 |
| hd_turn_a | d1ad21838626 | "74 spots ... of 416" | K2 | real on cited | 1e604561ba5b spot 0/104 (83 strap-only), classifier real 1 |
| hd_host_n | e028b95da2a8 | "17 spots ... of 68" | K2 | real on cited | 37e766ce7843 (clock leaf rung): signal/cell 0 of 48 bays, strap-only 34 clear, drc_truth real 0 = same 56 markers as counted; timing NOT MEASURED |
| hd_host_e | 3bc2808210f1 | "die keepout violated" (STACK-TOOLS pad rule: clk 12, rst 6 pad hits, 8 taps) + HEAD-FIX strict 117/127 | K2 | real on cited | 4bdf37819cc6 spot 0/127 but drc_truth real 3 and TT -125 ps (r2 closer 52bc3c16a11c TT -54.9): not signable yet |
| hd_mesh_e | 19b42862ae4e | "10 of 10 checked" | K3 | real, 1 spot left (PG M7 in bay [297.97,59.13,299.59,59.40]) | re-site that one spot (die side) |
| hd_turn_b | 4acee67e5567 | "9 of 20" | K3 | real on cited; ECO db 0cd9e99915fc: 1 of 77 (M7 clk_t4), real DRC 0 | re-site 1 spot or clock-leaf rung |
| hd_mesh | fc0e0d70a653 | "641 of 2032 occupied (old arm)" | K3 | real on cited; rebuild ada281f28eab has 2 spots (M7 clk_t56, clk_t114), DRC 1 | re-site 2 spots / clock-leaf rung |
| hd_st_m | 3a540500bed0 (map: 39faa3b05fd7) | "16 of 18" | K3 | real on cited; 2aa4b7654a1b: 3 spots | 3 spots: 2 M4 wire, 1 DFF cell (u_rrl_7) -> clock-leaf rung / re-site |
| hd_spn_eshim_tx | e430faed255b | "10 of 11" | K3 | real on cited (10/28) | rip-only ECO or re-site 10 |
| hd_ctl_e | a350408a6122 | "6 of 12" | K3 | real on cited (6/17) | arm refused STUCK DRC-RESIDUAL x3; re-site 6 spots |
| hd_st_n3_transit | 1835e54c14a4 | "14 of 25" | K3 | real on cited (14/63); r2 85d9bf98fba2 has 9 | re-site 9-14 spots |
| hd_st_k5 | db22e890b443 | "35 of 90" | K3 | real on cited (35/151); ECO 427b596528a9: 10 left, DRC real 0 | clock-leaf rung on the 10 |
| hd_serdes | 7853e16df296 | "808 of 3524" | K4 | real (808 signal/cell + 360 strap-only of 1321), repaired db, no kit | re-site (legalizer says 0 re-sites possible) or Track B 808-net reroute (unconfirmed) |
| hd_spn | 1bd3fd857837 | "414 of 2290" + EXTRA "430 of 436" | K4 | real | rebuild with spots on, or re-site; no job |
| hd_st_turn | 03e3f5731316 | "240 of 624" + pad keepout (1 clk, 3 rst) | K4 | real (list 574) | rebuild with spots; r2 c8206444ca5f still 17 hits |
| hd_lep0N_w | b51199abd078 | "232 of 1676" | K4 | real (list 272); r2 89032149383b 21 wire + 4 cell | rebuild; has 10 real DRC markers too |
| hd_host_w | 46480bbe8415 | "180 of 1308" | K4 | real (list 231) | rebuild; block hold ECO result exists, spots untouched |
| hd_spn_end | 97f5279c0184 | "158 of 890" | K4 | real (list 255); r2 16cc10a1d0a8 has 20 | rebuild |
| hd_st_n4 | 112bac378925 | "49 of 93" | K4 | real (49/112) | rebuild (arm refused, 5 added) |
| hd_st_str | 1ca61e990b40 | "47 of 37" | K4 | real (47 nets, list 328); denominator is an artifact | rebuild; r2 f50bf7a68eb8 has 16 |
| hd_ctl_n | 98ab6a16c03c | "42 of 231" | K4 | real (42/105) | rebuild (arm refused STUCK x8) |
| hd_lep0N | 566976b27306 | "die spot check pending (frame)" + pad keepout clk 254 / rst 49 | K5 | STAND-IN db (real block 5248e8b4ce5d not adopted, v8h legalization failed); cannot be judged | resolves only with the real lep0N db (v9 repower running, HEAD-LANE) |

### Classes (one owner each)
- K1 stale text, cited db clean (1: hd_ctl). Owner RECORDS-HYGIENE/COORD (drop the unit-level EXTRA row). Removing it takes HEAD 26 -> 25, total 91 -> 90 (ESTIMATE; I did not edit anything).
- K2 cited db violates, a spot-clean replacement exists (7). Owner HEAD-FIX + SIGN-QC-HEAD. The mark clears only when the replacement is the cited/counted db, i.e. after stage-2 timing, LEC and DRC of the replacement; host_e is not signable yet (TT -125/-55 ps, 3 real DRC).
- K3 residual 1-14 spot hits (8). Owner DIE-ASSEMBLY (re-site those spots; rt/current die_spots has moves.tsv for ctl, host_e, mesh, wshim_rx, n3_turn, tile) with HEAD-FIX clock-leaf rung as backup (it cleared hd_host_n 5 -> 0).
- K4 large (>=35 hits, 9 units). Owner HEAD-FIX rebuild with spots reserved (clkspot-v2 recipe, ~96 GB each, ESTIMATE) or DIE-ASSEMBLY re-site; expensive, last.
- K5 frame-pending (1: hd_lep0N). Owner HEAD-LEP0N lane.

### Cheapest fixing order (ESTIMATE)
1 K1 (zero physical work, one tally row) -> 2 K3 re-sites (die side, no block change, 8 units, <=14 spots each) -> 3 K2 replacements as their stage-2 signs (host_n first: DRC identical to counted, only timing missing; then wshim_rx, n3_turn, wshim_tx, eshim_rx, turn_a; host_e last) -> 4 K4 rebuilds -> 5 K5 with lep0N. Real physical fixes are reroute (clock leaf rung) or die-side spot re-site, not data-net rip.

### Class progress
- K1 DONE as proof (RE-MEASURED 2026-12-13 06:13-06:20 UTC, epyc9, ot-run unit oth-ubuntu-156041-1797142314, --mem 26, copy hd_ctl_2504.odb sha256 2504eecda99a59007d8598b7305e11f6d6fde3e8547f06684b4ef876b97eed12, spot list rt/f25a1116dc9b die_spots/s81_head/hd_ctl.tsv): `DIE_BAYS_CHECK PASS rule relaxed bays 163 ... shapes 5099478 with_metal 0 signal_or_cell 0 strap_only_via_clear 0 strap_only_via_blocked 0`. So the cited db has zero hits; the tally text is the old-arm text. Router DRC 0 / short scan 0 / PG pass for this db: EXTRACTED from HEAD-FIX (spot 0/163, classifier real 0, pins = f0936b698c, 12-12 02:25 UTC), not re-run by me; no ECO was needed so nothing was changed. Files: epyc9 /srv/opentallas-scratch2/claude/HEAD-KEEPOUT/{db,o/ctl2504}; script ~/hk-scripts/chk.sh (read-only).
- K2/K3/K4/K5: census only (no ECO run; the K3 re-sites are DIE-ASSEMBLY work on spot lists and I did not hold the die tool chain). Next, if COORD says go: run the same chk.sh on each K3 ECO db to prove its spot counts, then give DIE-ASSEMBLY the hit-spot lists.

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.
