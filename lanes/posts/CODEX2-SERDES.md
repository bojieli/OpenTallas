- 18:09 PST. Own worktree and hardlinked t13 routed seed on epyc9 under /srv/opentallas-scratch2/claude/CODEX2-SERDES. Read extracted path: both read and write clock pins use r86, worst write capture 942.3 ps FF versus 781.9 ps launch. Seed merged DRC explicit ERROR missing exact ot_s81_kp4_dchn logic GDS. oq and oqrf_resume live router logs last 70% / 80% with 98314 / 79390 transient markers, respectively. No duplicate route. No owned heavy unit yet.
- 18:10 PST. Baseline t13 all-layer short scan admitted on epyc9, unit oth-ubuntu-3685378-1796522990, durable result CODEX2-SERDES/scan/short_scan.json.
- 18:13 PST. t13 routed-pair RCK model, fixed 833 ps: 78 branch edits / 387 BUFx4 cells, model target +12 ps additional margin on RCK-related dumped internal pairs assuming +21 TT/+16 FF ps per cell. Port and non-RCK pairs excluded from model. epyc9 oth-ubuntu-3756499-1796523092 refused before modifying ODB (driver wire105644 has no clkbuf_0_ prefix). Corrected attempt oth-ubuntu-3781823-1796523132, inserts 78 targets and starts PG/DPL. Durable epyc9 CODEX2-SERDES/clock. Scan unit still active.
- 18:14 PST. epyc9 routed-RC timing preview unit oth-ubuntu-3866571-1796523235, CODEX2-SERDES/preview. Placement moved 23 existing cells by at most 1.836 um; ripped 116 existing wires, 503 nets including new nets.
- 18:15 PST. OQRF exact GRT clock trace admitted epyc8 oth-ubuntu-2360652-1796523245, CODEX2-SERDES/oq/run/traces.json. dchn recovered from row20 signed source ODB 3afdd80f74ad; checking against exact parent.
- 18:16 PST. Boundary-only placement epyc9 oth-ubuntu-3893504-1796523266, durable CODEX2-SERDES/port. No second detail route. Static port-pad estimate +8.03 FF/+64.92 TT on affected capture pins, verification pending.
- 18:16 PST. OQRF native GRT has physically open pce_rck_r69_s0/A and pce_rck_r70_s0/A. At least 147 of 797 missing clocks traced so far. Private native coverage repair epyc8 oth-ubuntu-2481571-1796523347. t13 seed corresponding r69/r70 pins wired. Routed baseline merged diagnostic epyc9 oth-ubuntu-3947891-1796523338; tested with signed-source dchn GDS f0d2a053e300, 2 SRAM + 2 PMA interiors empty for diagnostic only.
- 18:18 PST. OQRF all 797 unclocked pins traced: r69 has 399 and r70 has 398; r69 already open at CTS. Sibling OQ coverage runs on epyc8 unit oth-ubuntu-2554054-1796523415. t13 clock ECO reproducible branch 03af90aa24e.
- 18:18 PST. t13 boundary-only TT/FF mixed-RC preview admitted on epyc9 oth-ubuntu-4021425-1796523449. Exact placement has 1585 existing cells moved; 4069 previous wires affected.
- 18:18 PST. t13 DRC marker-net diagnostic epyc9 oth-ubuntu-4022832-1796523451, CODEX2-SERDES/drc/nets.txt. Exact signed dchn TT and FF sidecar located in results/dh58_proto_1103/views/ot_s81_kp4_dchn/provenance.json.
- 18:19 PST. OQRF private reconnect and guide update on epyc8 unit oth-ubuntu-2655422-1796523497. Branch r71 provides the physical source under planned h8.
- 18:19 PST. epyc9 clock ancestry verification oth-ubuntu-4066802-1796523522 (CODEX2-SERDES/clockmap). OQ exact 5_1_grt native TT reports 1784 unclocked pins, 2112 unconstrained endpoints; prior -85.58 ps covered only timed paths.
- 18:20 PST. OQ 1784-pin connectivity trace epyc8 oth-ubuntu-2709432-1796523544, CODEX2-SERDES/oq/run/oqcoverage.log.
- 18:20 PST. All 1784 OQ missing clocks traced to six open rck stage-zero A pins (r101 400, r70 399, r99 398, r93 333, r67 203, r57 51). Baseline OQRF entire missing set traced to r69/r70. T13 clock edit topology checked on all 3699 distinct baseline leaf drivers: no difference between modeled number of new buffers and actual upstream targets. Child metal attribution tests epyc9 oth-ubuntu-4087119-1796523556 (no zstd CLI), oth-ubuntu-4115970-1796523596 (libzstd retry).
- 18:22 PST. OQRF root cause localized inside clock_tree_synthesis: h8 counted 8 sinks at input, 6 at output. r69/r61 first stations coincide at (1513.377,827.356) um; r70/r62 at (1512.777,827.356). These are exactly the two missing subtrees.
- 18:22 PST. OQ six-branch sibling repair on epyc8 unit oth-ubuntu-2935835-1796523708, separate from OQRF. t13 clock-only retained-SPEF TT preview emits -39.00 ps worst; FF still pending.
- 18:23 PST. Private box-check interface test epyc9 oth-ubuntu-4146792-1796523647, exact child net ownership diagnostic oth-ubuntu-3812-1796523721. Baseline hierarchy report confirms signed logic filled and exactly four SRAM/PHY interiors empty; owner ruling pending.
- 18:24 PST. t13 signed child DEF guards confirmed same-net VIA45/M5 beneath both detector marker boxes, ownership edit experimental. epyc9 oth-ubuntu-49153-1796523786 stopped on M4 integrity assertion before checker.
- 18:24 PST. Isolated native h8 CTS reproduction and fix epyc8 oth-ubuntu-3086761-1796523836, CODEX2-SERDES/origin/{old,new}/probe.log.
- 18:26 PST. Completed t13 clock hybrid FF 61 internal endpoints -27.01 ps vs seed 776/-156.67; TT passes at -39.00 ps. Boundary-only physical pad preview clears input hold +25.17 ps or better on each of 2053 original endpoints. Actual routed SPEF still pending. Native OQRF h8 test reproduces exactly two open pins; site fix leaves zero, no circuit change, regression passed. OQRF quick native check epyc8 oth-ubuntu-3130481-1796523869; all-leg geometric validation epyc8 oth-ubuntu-3212784-1796523946. t13 pin-box checker epyc9 oth-ubuntu-93146-1796523854 and M4 short candidate epyc9 oth-ubuntu-127558-1796523909.
- 18:26 PST. Combined t13 placement now admitted epyc9 oth-ubuntu-166881-1796523966, CODEX2-SERDES/combined: 78 clock edits, 2053 input pads and 99 other internal hold pads (includes paths below +10 ps). No DRT result. OQ exact child signed-ETM adapter now accepted for TT and FF; receipt on epyc8 oq/run/child_etm_verified.json.
- 18:27 PST. Repaired OQRF native TT check_setup: 797 to 0 missing register clocks, 1063 to 20 unconstrained endpoints; original SDC and libs. Residual 20 remain under review. M4 local route-integrity check epyc9 oth-ubuntu-186897-1796523991.
- 18:27 PST. Output-only placement/TT/FF prediction epyc9 oth-ubuntu-211090-1796524025, CODEX2-SERDES/port/out. No duplicate detail route.
- 18:29 PST. Signed child pin-only box addition shrinks the four 47 nm M5 EOL markers to four point markers; not a fix by itself. Same-net ownership including duplicate OBS under check epyc9 oth-ubuntu-247454-1796524086; M4 binding debug epyc9 oth-ubuntu-232825-1796524057. OQRF corrected clocks timing estimate via original guides epyc8 TT oth-ubuntu-3430990-1796524103 and FF oth-ubuntu-3442005-1796524108.
- 18:31 PST. Completed port-only two-corner mixed RC: all 2053 original input endpoints clear, worst TT +74.305 ps, FF +25.173 ps. Combined placed ECO moved 1630 existing cells by at most 4.914 um, 5026 new cells, zero open PG. epyc9 combined_preview oth-ubuntu-301428-1796524176; guide generation oth-ubuntu-307156-1796524183. M4 exact centerline/via check epyc9 oth-ubuntu-260782-1796524104 and master API test oth-ubuntu-284750-1796524148. Signed-geometry macro rebind check oth-ubuntu-326050-1796524209. No routed milestone.
- 18:33 PST. Two-patch M4 removal reduced short but introduced a corner-spacing marker, rejected. Minimal one-patch geometry trial epyc9 oth-ubuntu-405849-1796524334. Combined route guide database is ready on durable epyc9.
- 18:33 PST. Native scoped drt::check_drc on t13 original 5_2 DB after two signed-DEF-backed M5 pin ownership repairs: 0 in box covering all four seed router markers. All 947 dchn ITerm IDs/nets preserved. Scoped verification only; router record remains four for the seed.
- 18:34 PST. Independent signed child-ODB wire/via coverage for the precise two reclassified M5 pin rectangles is running on epyc9 unit oth-ubuntu-465006-1796524424.
- 18:34 PST. Native candidate M4 wire topology against transformed endpoint pins, epyc9 oth-ubuntu-458223-1796524409.
- 18:34 PST OQ branch coverage. OQRF all 797 unclocked pins trace to two open root inputs (r69 399, r70 398). Native check_setup on same 833 ps ODB after reconnecting both to the verified h8 subtree: 0 unclocked, 20 unconstrained (2 clock outputs, 18 ring inputs), previously 1063 unconstrained. OQ has 1784 unclocked across 6 physically open root inputs and 2112 unconstrained. OQRF native signed_child_etm accepted exact TT + FF exports against archived SIGNED/EQUIVALENT child evidence, including regenerated FF; adapter and validated originals in epyc8 CODEX2-SERDES/oq/in/macros, receipt oq/run/child_etm_verified.json. Durable OQRF pre-guide corrected ODB now in oq/run/connected.odb. Both corrected guide jobs active. No timing or signoff claimed.
- 18:36 PST. t13 fresh-check M4 localization: deleting both distal patches on net144485 clears VSS short but introduces one same-net corner; dropping only distal 37 nm clears short but leaves two VSS spacing markers. Scoped compensation relocation to lower signal segment running epyc9 oth-ubuntu-538013-1796524570, durable CODEX2-SERDES/drc/short_shift.log.
- 18:37 PST. Both OQ and OQRF native incremental GRTs returned successfully after fixing floating clocks. OQRF pair restored to clknet_1_0__leaf_rck_h8, corrected net has 29 guides. Durable corrected ODBs on epyc8: CODEX2-SERDES/oq/{run,oqfix}/clock_repair.odb. Repaired-guide native STA, OQRF TT oth-ubuntu-4027653-1796524588, FF oth-ubuntu-4028100-1796524588. Routed signoff pending.
- 18:38 PST. Combined t13 placed + retained original SPEF plus placement RC on edits; timing prediction TT -39.002 ps, FF internal +10.332 ps, FF input +25.173 ps, FF output -8.625 ps. Routable-gate candidate ready for DRT with verified signed-dchn rebind. Routed/extracted sign-off pending.
- 18:39 PST, merged DRC. Baseline t13 6_final.def be7a23b8f600, signed decoder source ODB 3afdd80f74ad, recovered child GDS f0d2a053e300. Native instance inventory confirms decoder filled and zero nested empties; four remaining top-level empties are the two SRAMs and two PMAs. Under strict ROM-only coverage this remains blocked. Diagnostic unit epyc9 oth-ubuntu-3947891-1796523338 has written all three full streams and flattened decoder windows; executing checksum-pinned KLayout BEOL deck on those windows. Signed ODB witness oth-ubuntu-465006-1796524424 PASS: the entire two 24 x 47 nm M5 access extensions in dchn LEF 257218c991a2 are existing metal of cw_q[266] and [414]; only two PORT and four overlapping OBS rectangles differ in the candidate. Native core_flag exact=true for both geometry hashes. epyc9 CODEX2-SERDES/merged/{binding.json,hierarchy_audit.json,reown/consumption.json}. No candidate merged verdict or milestone yet.
- 18:40 PST. Combined t13 DRT LAUNCHED epyc9 oth-ubuntu-645274-1796524780; durable CODEX2-SERDES/combined/{guided.odb,route.log,5_2_route.odb,5_2_route.json}. Uses signed-child-backed LEF 257218c991a2; re-routes exact net144485 with original guides, no fabricated blockage. Full fresh DRC and extracted sign-off required. This is the current timing candidate.
- 18:40 PST. OQ corrected native GRT and coverage policy replay (TT followed by FF) admitted on epyc8 oth-ubuntu-36597-1796524804, CODEX2-SERDES/oq/oqfix/measure_{tt,ff}.log. OQRF corrected native GRT directly verified zero unclocked, original 797. Of the remaining 20 unconstrained endpoints, 18/18 ring D pins trace solely to the kit's false-pathed strap_ca_k_ft1_i; the remaining 2 are generated clock outputs.
- 18:41 PST. M4 fallback: downward compensation cleared the VSS and same-net corner markers, but ends 47 nm from _362877_ and triggers three EOLs. Test of a 25 nm shorter same-net patch aligned to the opposing via landing, clearance 72 nm, unit oth-ubuntu-680571-1796524848 epyc9 CODEX2-SERDES/drc/short_aligned.log. Combined full route independently reroutes this net.
- 18:44 PST. M4 fallback aligned lower-patch end cleared _362877_ EOL, left one zero-x-distance corner with the same net. Native ASAP7 M4 EOL extension is 48 nm; testing 2 nm positive projection on the receiving via (70 nm clearance to _362877_), epyc9 oth-ubuntu-768191-1796525026 CODEX2-SERDES/drc/short_overlap.log.
- 18:46 PST. OQRF original-guide sensitivity check with both clock roots reconnected: TT −43.4115 ps into u_chn/k_v[1], FF internal −0.9188 ps LPL5 read_oh[0]→[1], boundary-inclusive FF −34.60. Native updated-guide STA is still running. Target geometry probe epyc8 oth-ubuntu-214833-1796524984, legal-drive STA sweep epyc8 oth-ubuntu-301628-1796525074; outputs oq/fast/{probe,select}.log.
- 18:47 PST. MEASURED localized t13 M4 seed fallback: fresh standalone drt::check_drc 2 original net144485/VSS markers (Short + EOL) to 0 in 1×1 um window. All 44 wire segments and 46 via positions/types preserved; 54 nm lower-leg compensation vs original two upper-leg patches. Guarded fallback m4_overlap.tcl SHA baa1ccadea0a available under epyc9 CODEX2-SERDES/drc; combined separately reroutes the signal. Native joined-pin geometry audit of exact fallback admitted epyc9 oth-ubuntu-881582-1796525253.
- 18:52 PST. New OQRF candidate epyc8 oth-ubuntu-754616-1796525528, oq/local. Repaired-guide GRT measured −43.411495 TT / −0.932254 FF internal (1 end below gate each), GRT boundary-inclusive FF −34.60. Flop QN and macro k_v[1] pins are 2.7 µm apart but their INVx4_SL sits at (1260.9,708.2) for a 114 µm detour. Move the existing inverter beside the flop and insert one BUFx2_R on failing read_oh[1]/D, then legal/PG check and incremental GRT. No DRT result yet.

19:02 PST OQRF legal-placement ECO completed (unit oth-ubuntu-754616-1796525528), final global routing updated, two edits, PG 1,343,702 terminals/0 open. Epyc8 FF internal-hold, changed guides and clock coverage measurement unit oth-ubuntu-1360941-1796526145. TT queued.
- 19:03 PST. Baseline merged DRC decoder and merged flattened windows still executing the dense spacing rules, parent-only deck complete. Early geometry and source-net witness on already emitted windows, epyc9 oth-ubuntu-1296239-1796526175, CODEX2-SERDES/merged/early. Goal is to identify any physical parent/child shorts that would persist in an edited route before waiting on deck completion. Native diagnostic and original outputs continue independently.
- 19:04 PST. Bounded-memory fallback validating only a small native fixture; epyc7 oth-ubuntu-1282990-1796526221 rejected its incomplete NDR before any scan. Existing full t13 scanner remains active.
- 19:04 PST OQRF corrected FF+TT updated-guide checks now both active. Epyc8 TT unit oth-ubuntu-1360989-1796526145; FF oth-ubuntu-1360941-1796526145. Four data nets changed by the local ECO have 6/5/5/5 guides respectively.
- 19:05 PST. Bounded-memory all-layer scan small native fixture PASSED exact stock JSON, including example order, forced spill. 15 shapes, 10 per-layer pair occurrences, 4 distinct pairs across M2, M3, V2. epyc7 oth-ubuntu-1309059-1796526263. No duplicate t13 scan.
- 19:05 PST. Real 36 MB routed fixture cross-check of bounded scanner against stock launched epyc7 oth-ubuntu-1329985-1796526285 in CODEX2-SERDES/scan-fallback/real-test.
- 19:06 PST. Bounded fallback real routed fixture matched stock report byte-for-byte: 4193 shapes on M1–M9 and V1–V8, zero shorts. ODB 0f3e0fa56ed9, matching generated DEF 08ab91fb6c38, report 312f8efc9236. Exact positive-fixture report a55fdd3cebbb.
- 19:10 PST OQRF updated-guides FF now +0.258682 ps internal (0 violating), -34.598491 ps boundary-inclusive, check_setup -no_clock clear. FF positive-slack census below 10 ps for post-route repair planning active epyc8 oth-ubuntu-1814661-1796526635, oq/local/ff_margin.tsv.
- 2026-12-05 19:10 PST [CODEX2-SERDES] Combined t13 on epyc9, unit oth-ubuntu-645274-1796524780. [INFO DRT-0082]   Complete 200000 groups..
- 19:12 PST OQRF CORRECTED detail route launched epyc8 oth-ubuntu-1887620-1796526712 (120G/12T/40G disk request). Durable epyc8:/srv/opentallas-scratch2/claude/CODEX2-SERDES/oq/local/{clock_repair.odb,gate.json,detail_route.log,5_2_route.json,5_2_route.odb}; exact 833 ps post-edit GLOBAL-ROUTE timing TT all -3.735234; FF internal +0.258682 (0 failing), FF boundary-inclusive -34.598491, native unclocked zero both corners. Distinct from running original OQRF. Sibling OQ six-root repair measured TT -85.583099, FF internal -15.552004 (one endpoint, u_cmem/wd_in[157]), boundary-inclusive -20.14; zero unclocked. No sign-off or DRC claim yet.
- 2026-12-05 19:15 PST OQ independent GRT timing repair epyc8 oth-ubuntu-2076649-1796526927 under CODEX2-SERDES/oq_alt/a1. Restored-clock seed TT −85.58 ps / internal FF −15.55 ps. Testing four local relay capture CK shifts, data inverter move and one SRAM data hold buffer; no DRT launched.
- 2026-12-05 19:22 PST OQ a1 correctly refused mismatched lockup inverter before writing an ODB. Native OQ report identifies _172420_ as INVx3_SL. Corrected a2 epyc8 oth-ubuntu-2427546-1796527316, durable CODEX2-SERDES/oq_alt/a2; no DRT.
- 19:23 PST OQRF routed follow-on pipeline armed, epyc8 CODEX2-SERDES/oq/post/follow.py, epyc8 detail-route unit oth-ubuntu-1887620-1796526712. Controller launches export, native SPEF two-corner signoff, independent fixed-deck fresh DRC, all-layer short scan and FF routed near-path census via pinned ot-run; each exact unit is posted on admission. Pre-route measured FF near slack: just one internal end below +10 ps, LPL6 chunk9 read_oh[0]/D (+0.258682 ps), a one-branch conditional pad recipe at oq/guard is prepared for a confirmed post-route regression.
- 19:24 PST. Combined initial DRT stopped at guide ingestion: 32 unique nets emitted DRT-0218 (the 33rd match is the final Tcl error), before optimization or a final DRC counter. Immutable original JSON/log in epyc9 CODEX2-SERDES/combined/attempt1. Arm2i-style guide-specific repair submitted; epyc9 waiting for memory, no unit assigned yet. Prior hybrid timing and placed DB intact.
- 19:30 PST t13 combined selective guide repair plus native DRT retry admitted epyc7 oth-ubuntu-2524974-1796527724. Durable /srv/opentallas-scratch2/claude/CODEX2-SERDES/combined on epyc7. epyc9 combined/attempt1 contains original failure on 32 distinct nets. Result transfer/export watchers on epyc7 and epyc9.
- 19:32 PST seed stock independent all-layer scan completed on epyc9 oth-ubuntu-3685378-1796522990: 342,681,028 shapes, 0 shorts, 0 net pairs. Seed router record remains 4 and fresh standalone 1,568 including one M4 Short marker. Full JSON epyc9 lane scan/short_scan.json.
- 19:32 PST, merged DRC. Baseline t13 decoder-window parent/core geometry overlaps after removing signed pin-purpose metal: 0 on M1–M9 and cuts (oth-ubuntu-1296239-1796526175, exit 0, early/shorts_0.json SHA 44136fa355b3). Parent-only deck completed; merged and decoder-only flat-window DRC now on M4 spacing (oth-ubuntu-3947891-1796523338). Final merged delta still pending. Combined t13 kit now carries all 10 original macro libraries byte-for-byte; both dchn ETMs qualify via the native signed-child checker with the signed child proof and separate reowned-LEF geometry attestation. Corrected t13 candidate and OQRF-specific merged runners staged; neither baseline nor signed child metadata was substituted for the edited parent.
- 19:40 PST epyc7 oth-ubuntu-2507789-1796527704 produces independent native incremental global-routing guides in CODEX2-SERDES/native_guides. Generation only. Found 9,344 nets needing wiring and retained 468,402 routed wires. Includes validated macro rebind and net144485 rip.
- 2026-12-05 19:43 PST OQ a2 legal placement and incremental global routing completed epyc8; 1,347,046 PG terminals, 0 open, 1.4-GiB ODB durable. Two-corner STA active in oth-ubuntu-2427546-1796527316. Original OQ DRT iteration 1 at 20%, 114,043 temporary markers; a private six-clock + timing ECO transplant is prepared for its eventual routed checkpoint.
- 19:44–19:46 PST. Baseline native flat-window merged diagnostic FAIL 4 new M5.S.5 (two locations), 0 new parent/unchecked; 142290 merged, 30369 parent-only, 111919 signed dchn-only. These sites are distinct from four router markers. ODB/source net lookup epyc9 oth-ubuntu-2332186-1796528673, shape-window extraction oth-ubuntu-2361428-1796528716, near-parent DEF ownership oth-ubuntu-2391065-1796528755. Outputs epyc9 CODEX2-SERDES/merged/issues; candidate repair validation underway.
- 19:48 PST. Measured full pinned BEOL rule deck on bounded 2×2 µm parent/child/merged streams, epyc9 oth-ubuntu-2453995-1796528889: original four M5.S.5 reproduced at the exact full-run coordinates (two sites), modified windows zero new markers in both parent and merged. Two 24×48 nm M5 parallel-extent extensions add 1152 nm²/each and cover no signed-core metal. Full ODB append-only correction plus fresh localized drt::check_drc underway epyc9 oth-ubuntu-2476691-1796528929; epyc9 CODEX2-SERDES/merged/issues.
- 2026-12-05 19:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712. [INFO DRT-0082]   Complete 200000 groups..
CODEX2-SERDES epyc7 oth-ubuntu-3897758-1796529066 completed pinned native detailed_route CLI inspection.
- 2026-12-05 19:53 PST. Private t13 parent-view waiters live on epyc9 outside admission, combined view/follow.pid and m5_view/follow.pid. Each waits for its own completed 6_final ODB/SPEF then produces a new exact-OBS LEF, checks provenance of native TT/FF Liberty, and packages DEF/netlist plus SHA-256 manifest. No new view unit or milestone yet.
CODEX2-SERDES epyc7 oth-ubuntu-4062053-1796529225 tiny native AP persistence/reuse A/B (3-buffer DEF).
- 19:54 PST t13 M5 patch. Native guarded hook matched both original wires in current combined/guided.odb (epyc9 oth-ubuntu-2521391-1796529033) and extended without disturbing original 542/465-opcode prefixes. Patched seed fresh drt::check_drc zero in each of both affected boxes (epyc9 oth-ubuntu-2476691-1796528929). Final routed-candidate full checks remain mandatory. Standalone epyc9 CODEX2-SERDES/merged/issues/t13_m5_spacing.tcl, SHA-256 5f1e3b43466f193434dd9d61d31b092849acb03714ada2c31a3db3f1461627e9. Durable pre-DRT ODB write and post-write checking epyc9 oth-ubuntu-2602427-1796529228.
CODEX2-SERDES epyc7 oth-ubuntu-4102963-1796529258 three-buffer native fixture with explicit routing row.
- 2026-12-05 19:54 PST MEASURED OQ a2 complete GRT RC at 833 ps after recovering all six RCK roots. TT −41.6963 ps (112→113 improved −85.58→−10.14); internal FF +0.5906 ps, 0 violating nonport endpoints, port-inclusive FF −20.1409. 2,628 vclk samples/no missing in both corners. A3 margin arm epyc8 oth-ubuntu-3969181-1796529277, 34 edits include 17 additional data holds; CODEX2-SERDES/oq_alt/{a2,a3,transplant}. Original OQ DRT still active and selected for post-route transplant, no duplicate DRT.
CODEX2-SERDES epyc7 oth-ubuntu-4141350-1796529292 tiny AP fixture on explicit ASAP7 grid.
Native AP proof (oth-ubuntu-4141350-1796529292, epyc7 router-api): same persisted ODB, 3 CORE instances indices 0/1/0 and 20 APs, one of two net wires ripped. Full detailed_route -no_pin_access and normal control both preserve retained wire pointer, regenerate missing wire, design_is_routed=1, natural detailedroute__route__drc_errors=0. Reuse log skips PA. Prior ODB needs its own measured native fresh PA and non-mixed catalog. No large run launched.
- 2026-12-05 19:56 PST OQ a3 found no 7-site legal seat within 35 µm of macro clock pin. A4 uses its existing final clock stage ot_chn_ckpad6/A; native report confirms its only output sink is u_chn/clk. epyc8 oth-ubuntu-4086132-1796529392, CODEX2-SERDES/oq_alt/a4; all other repairs retained.
- 19:57 PST verified t13 M5 database serialization, oth-ubuntu-2602427-1796529228 exit 0. Reloading the 1.7G patched guided parent ODB gives 0 nm² missing on both intended same-net M5 rectangles (2/2 original pins). Readback epyc9 CODEX2-SERDES/merged/issues/m5_readback.json 9f84602193dc, standalone t13_m5_readback.py e547e8c070b0. The localized repair is qualified for pre-DRT integration; full final merged geometry still needs the routed candidate.
- 20:01 PST. Native t13 fallback epyc7 oth-ubuntu-2507789-1796527704 now reports all 9,344 selected multi-terminal nets guided and all 468,402 retained wire IDs intact. Staged new arm `m5` incorporates the two verified metal extensions before full DRT, guard requires exact persisted ODB/AP audit; epyc7 m5/launch.sh logs its unit on admission. Epyc9 m5/follow.sh (launcher scripts/follow.sh m5) handles independent extraction, STA, DRC and merged verification. OQ a2 now TT −41.696313 and FF internal +0.590639 at GRT, boundary-inclusive −20.140931, no unclocked registers. OQRF reaches native track assignment; no final t13 or OQ/OQRF signed result yet.
- 2026-12-05 20:00 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry: [INFO DRT-0082]   Complete 100000 groups.
[INFO DRT-0082]   Complete 200000 groups.
- 2026-12-05 20:04 PST [CODEX2-SERDES] t13 m5 DRT admitted on epyc7 as oth-ubuntu-531943-1796529870; /srv/opentallas-scratch2/claude/CODEX2-SERDES/m5, AP mode recompute. Native guides include corrected decoder and M4 rip. Two guarded 48 nm M5 metal extensions. Retained DB and output tracked here; private export on epyc9.
- 2026-12-05 20:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712. [INFO DRT-0195] Start 0th optimization iteration..
- 2026-12-05 20:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-05 20:30 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry: [INFO DRT-0181] Start track assignment.
[INFO DRT-0184] Done with 2103784 vertical wires in 102 frboxes and 1445157 horizontal wires in 44 frboxes.
- 2026-12-05 20:34 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair: [INFO DRT-0245] skipped writing guide updates to database.
[INFO DRT-0181] Start track assignment.
- 2026-12-05 20:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:27:16, memory = 36384.67 (MB)..
- 2026-12-05 20:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-05 21:00 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry: [INFO DRT-0194] Start detail routing.
[INFO DRT-0195] Start 0th optimization iteration.
- 2026-12-05 21:04 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 10% with 1344 violations.
    elapsed time = 00:18:22, memory = 34106.02 (MB).
- 2026-12-05 21:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 01:04:52, memory = 37707.47 (MB)..
- 2026-12-05 21:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-05 21:30 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry:     Completing 10% with 2489 violations.
    elapsed time = 00:27:07, memory = 33511.73 (MB).
- 2026-12-05 21:34 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 30% with 3015 violations.
    elapsed time = 00:46:52, memory = 33368.48 (MB).
- 2026-12-05 21:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 01:35:50, memory = 38820.30 (MB)..
- 2026-12-05 21:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-05 22:00 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry:     Completing 20% with 5511 violations.
    elapsed time = 01:07:40, memory = 33122.72 (MB).
- 2026-12-05 22:04 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 50% with 3759 violations.
    elapsed time = 01:13:33, memory = 33143.43 (MB).
- 2026-12-05 22:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 01:57:06, memory = 38866.21 (MB)..
- 2026-12-05 22:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-05 22:30 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry:     Completing 30% with 6777 violations.
    elapsed time = 01:24:40, memory = 33459.39 (MB).
- 2026-12-05 22:34 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 60% with 5023 violations.
    elapsed time = 01:36:56, memory = 35167.88 (MB).
- 2026-12-05 22:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 02:19:41, memory = 39128.50 (MB)..
- 2026-12-05 22:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-05 23:00 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry:     Completing 50% with 15966 violations.
    elapsed time = 02:12:32, memory = 33540.27 (MB).
- 2026-12-05 23:04 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 80% with 6306 violations.
    elapsed time = 02:20:48, memory = 33772.94 (MB).
- 2026-12-05 23:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 03:03:06, memory = 39749.16 (MB)..
- 2026-12-05 23:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-05 23:30 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry:     Completing 60% with 18811 violations.
    elapsed time = 02:36:08, memory = 34474.83 (MB).
- 2026-12-05 23:34 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 80% with 6306 violations.
    elapsed time = 02:20:48, memory = 33772.94 (MB).
- 2026-12-05 23:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 03:16:37, memory = 39531.67 (MB)..
- 2026-12-05 23:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 00:00 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry:     Completing 80% with 22343 violations.
    elapsed time = 03:12:42, memory = 34238.36 (MB).
- 2026-12-06 00:04 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair: 
[INFO DRT-0195] Start 1st optimization iteration.
- 2026-12-06 00:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:10:00, memory = 39294.27 (MB)..
- 2026-12-06 00:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 00:31 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry: 
[INFO DRT-0195] Start 1st optimization iteration.
- 2026-12-06 00:34 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 10% with 5390 violations.
    elapsed time = 00:24:11, memory = 34403.68 (MB).
- 2026-12-06 00:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:32:23, memory = 39756.11 (MB)..
- 2026-12-06 00:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 01:01 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry:     Completing 10% with 30736 violations.
    elapsed time = 00:23:31, memory = 34669.96 (MB).
- 2026-12-06 01:04 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 30% with 4447 violations.
    elapsed time = 01:04:11, memory = 34138.25 (MB).
- 2026-12-06 01:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:47:14, memory = 39521.50 (MB)..
- 2026-12-06 01:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 01:31 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry:     Completing 40% with 20659 violations.
    elapsed time = 00:58:51, memory = 34103.52 (MB).
- 2026-12-06 01:34 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 50% with 3877 violations.
    elapsed time = 01:39:58, memory = 33853.51 (MB).
- 2026-12-06 01:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 01:33:28, memory = 39630.16 (MB)..
- 2026-12-06 01:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 02:01 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry:     Completing 70% with 10242 violations.
    elapsed time = 01:28:06, memory = 33975.56 (MB).
- 2026-12-06 02:04 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair:     Completing 70% with 1865 violations.
    elapsed time = 02:12:22, memory = 34220.12 (MB).
- 2026-12-06 02:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 01:50:04, memory = 39956.67 (MB)..
- 2026-12-06 02:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 02:28 PST [CODEX2-SERDES] epyc7 oth-ubuntu-2524974-1796527724, combined t13 retry: native ODB/metrics and complete route log sent to epyc9 combined for export and signoff; original retained on epyc7
- 2026-12-06 02:28 PST t13 combined on epyc9: export running or awaiting admission. 5_2_route.json {'detailedroute__route__drc_errors': 0}
- 2026-12-06 02:28 PST. t13 combined export on epyc9 unit oth-ubuntu-595715-1796552930, outputs /srv/opentallas-scratch2/claude/CODEX2-SERDES/combined.
- 2026-12-06 02:34 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair: 
[INFO DRT-0180] Post processing.
- 2026-12-06 02:38 PST [CODEX2-SERDES] epyc7 oth-ubuntu-531943-1796529870, t13 merged-spacing repair: full routed database and router records ready on epyc9/m5 for export, fresh checks and native sign-off.
- 2026-12-06 02:38 PST t13 m5 on epyc9: export running or awaiting admission. 5_2_route.json {'detailedroute__route__drc_errors': 0}
- 2026-12-06 02:38 PST. t13 m5 export on epyc9 unit oth-ubuntu-781164-1796553517, outputs /srv/opentallas-scratch2/claude/CODEX2-SERDES/m5.
- 2026-12-06 02:44 PST. t13 clock export on epyc9 unit oth-ubuntu-866314-1796553853, outputs /srv/opentallas-scratch2/claude/CODEX2-SERDES/clock.
- 2026-12-06 02:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 02:32:06, memory = 39712.43 (MB)..
- 2026-12-06 02:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 02:58 PST t13 combined on epyc9: export ot-run: RAN on epyc9 (unit oth-ubuntu-595715-1796552930): exit 1. 5_2_route.json {'detailedroute__route__drc_errors': 0}
- 2026-12-06 03:08 PST t13 m5 on epyc9: export ot-run: RAN on epyc9 (unit oth-ubuntu-781164-1796553517): exit 1. 5_2_route.json {'detailedroute__route__drc_errors': 0}
- 2026-12-06 03:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 02:57:40, memory = 39920.65 (MB)..
- 2026-12-06 03:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 03:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:23:05, memory = 38208.64 (MB)..
- 2026-12-06 03:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 04:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:05:14, memory = 37570.17 (MB)..
- 2026-12-06 04:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 04:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:09:58, memory = 37570.53 (MB)..
- 2026-12-06 04:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 05:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:02:57, memory = 37122.68 (MB)..
- 2026-12-06 05:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 05:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:01:00, memory = 37120.77 (MB)..
- 2026-12-06 05:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 06:22 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:01:59, memory = 37118.53 (MB)..
- 2026-12-06 06:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 06:52 PST OQRF detail route on epyc8 oth-ubuntu-1887620-1796526712.     elapsed time = 00:00:02, memory = 37297.98 (MB)..
- 2026-12-06 06:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 07:07 PST OQRF native router finished oth-ubuntu-1887620-1796526712. 5_2_route.json DRC 0, unrouted 1089; see /srv/opentallas-scratch2/claude/CODEX2-SERDES/oq/local.
- 2026-12-06 07:08 PST OQRF export on epyc8, unit oth-ubuntu-1388323-1796569642, work /srv/opentallas-scratch2/claude/CODEX2-SERDES/oq/local.
- 2026-12-06 07:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 07:31 PST OQRF export completed with exit 137, epyc8 oth-ubuntu-1388323-1796569642; launcher log /srv/opentallas-scratch2/claude/CODEX2-SERDES/oq/local/job_export_1.log.
- 2026-12-06 07:35 PST OQRF short on epyc8, unit oth-ubuntu-2466034-1796571094, work /srv/opentallas-scratch2/claude/CODEX2-SERDES/oq/local.
- 2026-12-06 07:35 PST OQRF fresh on epyc8, unit oth-ubuntu-2466084-1796571094, work /srv/opentallas-scratch2/claude/CODEX2-SERDES/oq/local.
- 2026-12-06 07:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 08:08 PST OQRF fresh completed with exit 137, epyc8 oth-ubuntu-2466084-1796571094; launcher log /srv/opentallas-scratch2/claude/CODEX2-SERDES/oq/local/job_fresh_1.log.
- 2026-12-06 08:16 PST OQRF short completed with exit 137, epyc8 oth-ubuntu-2466034-1796571094; launcher log /srv/opentallas-scratch2/claude/CODEX2-SERDES/oq/local/job_short_1.log.
- 2026-12-06 08:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 08:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 09:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 09:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 10:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 10:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 11:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 11:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 12:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 12:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 13:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 13:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 14:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 14:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 15:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 15:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 16:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 16:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 17:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 17:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 18:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 18:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 19:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 19:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 20:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 20:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 21:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 21:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 22:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 22:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 23:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-06 23:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 00:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 00:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 01:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 01:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 02:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 02:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 03:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 03:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 04:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 04:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 05:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 05:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 06:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 06:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 07:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 07:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 08:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 08:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 09:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 09:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 10:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 10:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 11:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 11:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 12:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 12:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 13:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 13:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 14:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 14:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 15:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 15:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 16:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 16:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 17:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 17:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 18:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 18:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 19:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 19:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 20:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 20:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 21:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 21:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 22:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 22:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 23:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-07 23:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-08 00:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-08 00:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-08 01:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-08 01:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-08 02:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-08 02:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-08 03:27 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
- 2026-12-08 03:57 PST OQ transplant detail route on epyc8 see transplant/router.unit.log. waiting for upstream OQ DRT seed or transplant router log.
