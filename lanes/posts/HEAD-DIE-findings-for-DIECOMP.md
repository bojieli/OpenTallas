# HEAD die (s81_head W14a 24ed59fea755): die-level findings for DIECOMP (sub-lane DIE, 2026-12-03)

## 1. How the die is composed
359 abutted instances of 27 types (264 hd_tile), 95 channels, 17712 x 17738 um. Block-to-block signals join by pin abutment: 230,891 touching pairs, 0 mismatch (r21 kit netlist_report PASS). The parent routes only ~2,457 signal nets (HPWL 140.6 mm) plus the die clock (14,176 partition taps + root, ~48k die clock cells, many placed INSIDE block outlines on M1-M7 bays): 49.9-50.5k routable nets. 12 bound "clk" nets are not in the route netlist.
Records: epyc2:/srv/opentallas-scratch2/claude/DIE-INTEG-1201/CLKBAY/headbay/{r21,in} and headbay_{kit.py,grt.sh,arr.sh,ca.sh} (reproducible chain).

## 2. Signed records against the W14a die bind, per type (measured 12-03 18:45; supersedes the earlier partial version)
Method: DEF of every SIGNED export in rtx-pro:/home/ubuntu/signed-export-1114/s81_head (167 records) against the W14a plan abstracts (outline, every signal/clock pin name+layer+rect overlap, strap pins against plan count_straps/id_straps sites), plus partition_types[type] block of the record's plan against W14a (note fields stripped, paths by basename). Scripts + raw rows: scratchpad HEAD-FULL-DIE/DIE/{defpins,blk,strap,cores}.py, defpins.jsonl. Block identity does NOT prove RTL source bytes (sources are listed by name): RTL identity NOT VERIFIED for any type.
| type | best signed record vs W14a bind | verdict |
|---|---|---|
| hd_ctl_e | a350408a (r18w12) pins, straps, block identical | MATCH |
| hd_ctl_n | 98ab6a16 (W14a) identical | MATCH |
| hd_host_n | e028b95d (r18w13s) identical | MATCH |
| hd_spn_end | 97f5279c (W14a) identical | MATCH |
| hd_spn_eshim_rx / _tx | 37a20c4f / e430faed (r18w13s) identical | MATCH |
| hd_spn_wshim_rx / _tx | a5ea4f0e / 6123686a (r18w13s) identical | MATCH |
| hd_st_k5, hd_st_m, hd_st_turn | db22e890, 39faa3b0, 03e3f573 (r18w12) identical | MATCH |
| hd_st_n3_transit, _n3_turn, _n4, _str | 1835e54c, ec0e39f3, 112bac37, 1ca61e99 (r18w13s) identical | MATCH |
| hd_turn_a, hd_turn_b | d1ad2183, 4acee67e (r18w13s) identical | MATCH |
| hd_ctl | f0936b69 (eco 12-01) pins+straps match; record's plan block not resolved | MATCH physical, block UNRESOLVED |
| hd_mesh | fc0e0d70 (eco 12-01) pins+straps match; block not resolved | MATCH physical, block UNRESOLVED |
| hd_mesh_e | 284c9a61 (r18w9) pins match; 6 count-strap bits strap_ca_k_m_tx_ft_i at old sites (x 414-428 vs 825-829 um) | MISMATCH (straps) |
| hd_serdes | 3c080a48 (r18w10) signal/clock pins+straps match; view has 1,091 extra pma_* pins absent from the die abstract; block differs: clock (tap_group, landing_reader_start, reserved_sites), relay_sites | MISMATCH (block internals; pma pins) |
| hd_spn | c81b06ed (r18gw): 7 clk taps missing (clk_t42..), 48 strap bits moved; block differs: clock, count_straps, internal_stations, reset, reset_start_raw_exports | MISMATCH: re-sign |
| hd_host_w | newest 00c3dd1d (NF13a): 44 clk taps missing, 40 clk moved, 8 strap bits moved/absent | MISMATCH: re-sign |
| hd_lep0N_w | fbf33a85 (eco 12-01, plan f7801937): 25 clk missing, 30 clk + 3 cland_* moved, 18 strap bits moved | MISMATCH: re-sign (EAST WEST) |
| hd_tile | pin positions match NF6/NF15d2r1 records; htr eco 8b520bfc (11-29, DEF written from ODB): 1,207/1,207 pins match, but 8 strap bits moved (strap_ca_efall, k_i[], pad) and strap_rst_ph absent; NF15d2r1 block also differs: contents, internal_stations, id_straps, clock, reset pin_entry_phase (264 instances) | MISMATCH (straps + rst_ph): re-sign or prove tie/phase |
| hd_host_e | only export he12h (11-17): 33 clk taps missing. W14a attempt_2 view (epyc2, being re-signed by HOSTE): signal/clock pins match (strap sites by LEF extras only) | PENDING (HOSTE) |
| hd_lep0N | no signed record | UNSIGNED (EAST) |
| cores elemA_cv, elemB_cv, kp4_dchn, he_epc | outline + all pins match the W14a core LEFs | MATCH |
| core lep_pair | only DEF-bearing export 488b2012 (11-20): outline ok, 2,141/2,142 pins, rst_n moved; newer 44c8f27e/ve28 exports carry no DEF | NOT VERIFIED (1 pin differs on 488b) |
Count: 17 MATCH, 2 physical match/block unresolved (ctl, mesh), 6 MISMATCH (mesh_e, serdes, spn, host_w, lep0N_w, tile), host_e pending, lep0N unsigned. Cores 4 match, 1 not verified.
The die kit's stand-in abstracts omit strap pins (tied at parent per plan); die netlist strap ties NOT VERIFIED.
All 25 signed views exist on rtx-pro (ODB+SDC+SPEF+V); host_w/serdes/spn have no copy on a live build host.
COMPILER MUST: choose each view by pin+strap+outline exact match and plan-block identity (fail closed, list the type); never by newest name; keep view bytes reachable; include strap pins in abstract and die netlist.

## 3. Die-level defect classes
| class | measured | cause | state / owner |
|---|---|---|---|
| bay-less die clock cells | record tree: 47,435 of 47,466 sites in blocks, row-legal but not on free bays of routed views; bay tree r20b/r21 45,744/49,738 on bays, 3 types unmapped then | tree built before views existed; stand-in abstracts cut under clock cells (re-opens real metal: M4 436k M5 628k M6 722k M7 362k um2) | bay tree exists, not tree of record; signed views need filler-removal view update (hd_tile union 3,855 bays: 0 viol; not applied to any record). DIE |
| touching feedthrough pins | old ft_slots netlist: 77,012 pairs on two nets (DIE-LEVEL-R2 count 19,788 on another cut) ; abut netlist: 230,891 joined, 0 mismatch | netlist form | FIXED in tool (--route-netlist abut, gate fails kit) |
| START ports | 1,484 provisional boundary ports with no pin geometry, not routed in W14a | START tree not in plan | rows v2 (2 abutting-output short, 2,157/6,068 START flops off bay) and v3/+4 never adopted; v3 gate outcome NOT VERIFIED here. DIE/plan |
| parent clock-map markers | native r21: 640 router markers in 201/775 tiles (at 188 tiles: M3 spacing 446, M3 short 124, M2 40, M1 10, M4/M5 20); worst t14_27 92 in lep0N, t25_3 45 (sst10), t21_27 37 (mesh7N); 3 opens; 0 seam spacing | clock cells inside block outlines over parent M1-M3 OBS (lep0N, mesh unmapped in r21); sst10 (mapped st_turn): no bay within 12 um passed exact access | OPEN. compiler: clock cell sites + pin access proven against the exact view |
| M7 clock input attach | T2: ctl 22/64, lep0N 46/218, turnE0a 0/7, turnE0b 1/5 attached; 14,176 stand-in BTerm, no logical binding; native binding step (branch codex/die-integ-native-clock-drop-1201, not on main) binds 14,176; canary 4/4, 22 nets 0 errors | planner stand-ins | tool unmerged. compiler: bind real ITerms by construction |
| block metal vs abstracts | 12-01 audit: M4-M7 real metal missing from abstracts 24/24 mapped HEAD types, M8 22 types (81,432 shapes x inst); die M8 clock strips hit block M8 in 126 places (hd_serdes 33, lep0N_w 22, wshim_rx 42, spn 20, ...), die PG M8 87 stripes on hd_serdes | stand-in abstracts (M1-M3 + cores); M8 grant | block_metal.py + gate on main, default report-only; die clock/PG moves not done |
| T2 tile markers | 16 M4/M5 spacing on 7 hd_tile instances, signed child OBS (elemA_cv/elemB_cv) intersects 6 of 16 | abstract OBS gap | superseded abstracts; reroute not done |
| core-edge markers hd_host_e | 31 merged-DRC (30 M5.S.5 1 nm parent patch beside core pin, 1 V5.S); attempt_2 M5-M7 uncovered core metal 0; old 27077f92 abstract lacked M6 3700/4174 um2 | cut layers never in LEF; patch rule invisible to router | block-level, sub-lane HOSTE. compiler: via/cut and patch rules at core pins |
| die clock gate | r22b (advisory): count-align fail 6 TT/6 FF of 473 (lep0N_w->lep0N L1_0/L3_0/L5_0 -120.7/-74.5), START skew 37/9 of 358, tap offset out 355/750; record tree 11/10, 6/3, 341/750; reach 402.3 PASS | tap offsets/count-align not satisfied by the tree; tap_offset rows must be re-cut from the tree, types re-signed | FAILING |
| seam / die hold | FF intra hold bound -307.4 (real views, 206,756 pairs, 104,652 unmeasured); r22b -322.8 all-pair / -142.6 kit-contract; landed FF -925.8 (record -1082.5 on 551,564); TT setup +378.3; parent IO hold hd_spn -71.8 FF (11-29), rest NOT_TIMED; 1104-bit kd/ku seam CA PASS (>=388.9 TT / 474.1 FF) | missing per-port arrivals (type-wide range); die clock skew | FAILING/bound. compiler: per-port clock arrivals exported by every view; hold budget closed at plan time |
| die PG | whole-die PDNSim killed at 446-489 GB; sub-agent DIE-PG measuring connectivity + windows now | single flat check | compiler: hierarchical/windowed PG proof; block PG views (hd_serdes island, hd_mesh stub per PG-AUDIT) |
| die DRC | none on a whole die; die_deck.py windows: M8/M9 platform LEF 40/40 nm vs deck 60-120 / 46-1000 nm (unruled); via AUX classes same as block baseline; M8.L.1 fixed by min_edge.py; die PG not in deck export; drt::check_drc disagrees with router on ruled wires (402-890 per window) | PDK deck/LEF gap | ruling needed (COORD/owner) |
| die DRT memory/form | monolithic DRT rc137 at 217-300 GB on every die; tiles (600 um) work: T2 774/774, ~4 h on 6 hosts, 272 core-h, peak 7.1 GB/tile; r21 native 198 core-h for 201 tiles, peak 16.4 GB | - | tiles.py on main |
| run data retention | T2/T3 merged die (epyc9 DIE-INTEG-1201/DRTNDR/tiles_head) no longer on epyc9; DIE-TIMING-1130 dir gone on epyc13; 3 signed views only on rtx-pro | cleanup | compiler: pin/lease die inputs and checkpoints |

## 4. Tools / checkpoints
Work: die_trial.py kit (--bay-maps --block-metal --clock-row-sites --route-netlist abut), clock_bay_maps_die.py, block_metal.py, die_region_drt/{region_drt,tiles,die_deck,min_edge}.py (all origin/main 894bbe80997); r21 checkpoint chain (tree 1c81f798, native ckpt 8b92df98 epyc9 academic-wide-1201/head_r21_native, 201 tiles routed, no live unit).
Unmerged: native M7 clock bind (codex/die-integ-native-clock-drop-1201, 58c4305dd7a); native arrival reader.
Stale: r21/r22 maps (hd_mesh etc. unmapped), r22 private host_e/host_w tie, /home/ubuntu/OpenTallas lat package vs live plan (see FUNC).

## 5. Pending change (provisional, not built): DIE-EVENT LEP0N-EAST-SPLIT-1
hd_lep0N is cut at type x 855.36 into R = hd_lep0N (855.36x1408.32) and H = hd_lep0N_h (216.00x1408.32) at die (8640.00,14999.04). Outer footprint and outer face pins unchanged; one new internal seam (4,528 bits); 28 types. The East abstract becomes two. Added cycles (estimates: West lanes up to +3 each way, rg0/rg3 +1) will change count-align and clock numbers on those lanes. Plan: hub lanes/handoff/HEAD-FULL-DIE/EAST-PLAN-SPLIT1.md; rows lanes/handoff/DIECOMP/HEAD-EAST-SPLIT1.cores.provisional.json. R23 (W14a) measurements stay valid outside East. Do not rebuild the die kit until the place probes of R and H pass.

## 6. R23 measurements on W14a (12-03 19:17-20:30; epyc2 HEAD-FULL-DIE/DIE/r23), existing tools only
- Kit: 26/27 mapped (hd_lep0N unmapped), 49,925 routed nets, GRT overflow 0. 1,484 terminals omitted, all START (358 requests + 1,126 raw reset outputs).
- Native clock bind GRT -> M7 ITerms 14,176/14,176 (r23/academic_native_m7). Uses unmerged native-bind code: compiler requirement.
- Clock: tap-offset 331/750 outside (203 East, 103 West, 25 ctl; max 106.3 ps clk_t79 TT). Count-align TT 9/473 worst -119.8, FF 7 worst -73.6; start-skew 10 TT / 5 FF of 358.
- STA with GRT-RC arrivals, real views types 23/27, cores 0/13 (core records carry no pins identity -> contract): TT intra setup +356.75; TT landed -447.17 (53,615 neg); FF intra hold -328.23 (617,697 neg of 618,146 measured); FF landed -1061.54. Requirement: core views must publish pins identity; die hold must be closed in the clock plan (offsets), not by block re-signs.
- PG connectivity: 12/12 PHY domains and core window c11 PASS; remaining core windows and whole-die check running. Windowed PSM costs 56 min per core window with IR; connectivity-only mode wanted as a tool option.
- Die deck (r21 partial merge, 201 tiles, M4-M9): 63,121 markers: V7.M8.AUX.2 28,676, V5.M6.AUX.2 23,132, M8/M9 width/spacing ~9,100, M4.S.5 2,108, M5.S.5 54. Classification of M4.S.5/M5.S.5 NOT DONE.
- Tile DRT on R23 native checkpoint: needs the unmerged pruned-cut code (epyc9 academic-wide-1201/head_r21_native/code_prune); main tiles.py cuts ~700 MB per tile (775 tiles would not fit on disk). Requirement: merge pruning.
- Routed-RC die STA: NOT MEASURED; missing a die-level RCX + arrival composition over tiled routes (native arrival reader handles single nets/scopes only).
- hd_ctl f0936b69: standalone drt::check_drc 718 markers, router re-check 0. Requirement: die/block DRC checkers must use the router (iter0) method, not check_drc.

## 7. E5 PG check against routed DBs (12-03 20:50)
- ctl f0936b69 / mesh fc0e0d70 / lep0N_w fbf33a85: published LEF has one full-outline M8 OBS, PG pins M7 only; routed DEF has 0 block M8 segments on die-reserved tracks -> view defect. Requirement: every ECO-finish LEF export runs m8_grant fixlef; the compiler refuses a LEF with a blanket OBS on a granted layer.
- PG window runs use synthetic irblk macros: they do not test block supply pins. Requirement: PG proof binds the real abstracts of record.
- st_n4: R23 maps from 450d66ae (959.04 wide), not the 993.6 view.
## 8. Standalone drt::check_drc is not a DRC authority
Same 718 on the router-clean 5_2_route.odb; hd_ctl_e 24 / turn_b 20 on clean records; iter0 changes 0 of 3,665 nets and reports 0 while check_drc stays 24. Requirement: compiler DRC gates use router iter0 (rr1) plus the KLayout deck; blocks without hard cores currently get no deck run at all.

## 9. Die PDN on real block views (12-03 22:00): subset pdngen of the W14a kit pdn.tcl, 17 instances (epyc2 HEAD-FULL-DIE/DIE/tie)
- hd_serdes x12: VSS core group 333-337/397 M7 rects contacted, PHY group 334/668: both tied. VDDPHY 333/666 M7 rects. **VDD core: 0/383 rects, 0 vias on every instance**: instances sit in VDDPHY/VSS region grids (ot_pg_2, ot_pg_10). FAIL.
- ctl, lep0N_w, mesh0S/7N/7S: with m8_grant fixlef LEFs every VDD/VSS M7 rect contacted; with the published LEFs pdngen aborts PDN-0006 (VSS blocked by M8 obstruction, ctl).
- Kit pdn.tcl: region grid ot_pg_12 is empty -> PDN-0233, no database.
Requirements: (1) VDD domain over the serdes core part and a macro grid connecting VDD, VDDPHY, VSS; (2) no empty region grid; (3) fixlef on every published LEF; (4) PG proof counts vias per block pin group on real views, after pdngen (a geometric strap-crossing test misses a wrong-domain grid).
