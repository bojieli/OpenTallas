# PLACE-CAUSES 2026-12-01: why post-place setup is bad (census of 95 unsigned types)

Lane FLEET-OPS-R5 / PLACE-CAUSES-1201. Read-only. Evidence = every S81/KV/QC (+1 HEAD) type in TYPE-STATUS 12-01 18:42 whose last evidence is "TT setup N at place", PLACE-SETUP-STOP or the pre-route (GRT estimate) triage. HBM excluded (parked). Per type the saved 3_place.odb (or 5_1_grt/4_cts for the triage rows) was replayed read-only with each kit's own TT session (tools PATHCENSUS: path_census.py, ideal clocks at place), the worst <=500 violating endpoints dumped with per-pin coordinates, and every path classified (script: PLACE-CAUSES-1201/classify.py, data per type in lanes/PLACE-CAUSES-1201.tsv).

## 1. Answer

Of 95 types, 94 were read (1 not read: kit DB gone or still queued on a loaded host). Of those: 6 CLEAN in the replay (nothing below -42 with the kit's current session: the TYPE-STATUS number was from an older session/plan or an artifact), 11 ARTIFACT-ONLY (every violating read path is an input/output port, macro clk->q or ideal-clock-latency path that only CTS can judge), 77 REAL.

Where the time goes on the worst real path of a REAL type (median over 77 types): data delay 1077 ps = logic cells 92 ps (9%) + repeater/buffer cells 510 ps (47%) + wire 468 ps; path length 1769 um with 19 buffers (about 91 um per buffer; 72 of 77 types have >= 80% of those buffers named place*/wire*, i.e. inserted by the placement-stage resizer / repair_design, RSZ-0038 inserts 50-70k buffers per KV pc kit). One 833 ps cycle therefore buys roughly 1200-1400 um of routed distance (about 0.5-0.6 ps/um, the STAGEBAL model). Only 12 of 77 REAL types have >= 250 ps of real logic on the worst path (dsdv_slice_kv512 955 ps, c1x_t10 447, kv3_pc r817e 404, svc_hi t3/t4/t5 336-412 on top of 925-1445 ps of repeaters), so RTL depth is a minor, not the dominant, cause at place.

Kits read already carry: OT_TOOLPLACE=1 on 77 of 94, OT_STAGEBAL=move on 81, MULTIVT on 81 (kit generation dates in the TSV): the failures below are mostly NOT on pre-fix kits, they remain after TOOLPLACE/STAGEBAL/MULTIVT.

REAL types by class of their worst non-artifact path: long wire / far hop (a) 12, reset/start tree leg (e) 19, logic cone displaced from its endpoint flops so the path goes out and back (f-logic) 26, repeaters stranded off the endpoints (f-repeater) 17, station/relay pair moved apart (g) 3, deep logic (b) 0, fanout (c) 0.

Cause ranking (types): the dominant real cause is PHYSICAL/PLAN-driven path geometry (a, e, g: seats/regions/relay depth leave a leg that no placer can shorten) plus PLACER/TOOL detours (f: end flops adjacent, path 5-60x longer than the ends need). Deep logic (b) and fanout (c) are the worst path of no type in this census (RTL depth is a secondary term on the 9 types listed above; the QC tt_ctlm / serdes u_enc cones were censused earlier, not in this set). The ideal-clock/port artifact (d) is the largest class by endpoints (hundreds of port-start endpoints per type) but only 11 types have no real path below -42.

Placer: every kit already runs `global_placement -timing_driven` (config + GPL-0100/0106 lines in 3_3_place_gp.log), so "wirelength-only GPL" is not the fault. Its own timing view sees the problem before it can act: GPL-0106 first worst slack (median per family, ps): HEAD:HEAD 46, KV:kv3_hg -186, KV:kv3_hub -2192, KV:kv3_pc -379, KV:kv3_pv -402, QC:cbn -278, QC:cbx -278, QC:slw -167, S81:col_h10 -373, S81:col_h9_r0 -285, S81:col_h9_r1 -176, S81:dsdv_slice -352, S81:leaf -539, S81:leaf-kv -385, S81:serdes -410, S81:svc_hi -1385. The extra timing-driven reweight (plan key gpl_td) WAS A/B-measured: GPL-TD-AB 11-20 (8 runs, leaf and col): leaf WNS -759 -> -674 but TNS -24.3k -> -44.9k, other arms worse; col -181 -> -94 only with +55% GPL time and +57% area; HEAD hd_lep0N/hd_spn/hd_st_turn probes 11-29/30: no repeatable gain (an equivalent stock run gave -172/-15.9k against the gpl_td -93/-387 and control -678/-161k, so run-to-run spread exceeds the effect). Owner ruling 11-29 22:17 keeps gpl_td off. Conclusion: the timing-driven placer is not the lever; the 405-um/seat/reset-depth plan and the stranded-repeater tools are.

## 2. Per die and family (types by verdict; verdict = class of the worst non-artifact violating path)

| die | family | types | CLEAN | ARTIFACT-ONLY | REAL:a | REAL:e | REAL:fL | REAL:fR | REAL:g | NODB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S81 | col_h10 | 1 |  |  |  |  |  | 1 |  |  |
| S81 | col_h9_r0 | 5 | 1 | 2 | 1 | 1 |  |  |  |  |
| S81 | col_h9_r1 | 1 | 1 |  |  |  |  |  |  |  |
| S81 | dsdv_slice | 13 |  | 1 | 3 | 4 | 2 | 3 |  |  |
| S81 | leaf | 25 | 1 | 3 |  | 12 | 4 | 5 |  |  |
| S81 | leaf-kv | 2 | 1 |  | 1 |  |  |  |  |  |
| S81 | serdes | 1 |  |  |  |  |  | 1 |  |  |
| S81 | svc_hi | 8 |  |  |  |  | 5 | 3 |  |  |
| **S81 total** |  | 56 | **4** | **6** | **5** | **17** | **11** | **13** |  |  |
| KV | kv3_hg | 3 |  |  | 1 |  | 2 |  |  |  |
| KV | kv3_hub | 1 |  |  | 1 |  |  |  |  |  |
| KV | kv3_pc | 17 |  |  | 1 |  | 11 | 4 |  | 1 |
| KV | kv3_pv | 9 | 1 | 2 | 2 | 2 | 1 |  | 1 |  |
| **KV total** |  | 30 | **1** | **2** | **5** | **2** | **14** | **4** | **1** | **1** |
| QC | cbn | 4 |  | 2 |  |  |  |  | 2 |  |
| QC | cbx | 1 |  | 1 |  |  |  |  |  |  |
| QC | slw | 3 | 1 |  | 1 |  | 1 |  |  |  |
| **QC total** |  | 8 | **1** | **3** | **1** |  | **1** |  | **2** |  |
| HEAD | HEAD | 1 |  |  | 1 |  |  |  |  |  |
| **HEAD total** |  | 1 |  |  | **1** |  |  |  |  |  |

Path level (worst <=500 violating endpoints per type, summed; a=long wire, b=logic, c=fanout, d=artifact, e=reset/start, f=detour/stranded, g=station hop):

| die | a | b | c | d | e | f (logic displaced / repeaters) | g |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S81 | 279 | 0 | 0 | 3979 | 318 | 2267 (1426 / 841) | 2 |
| KV | 341 | 0 | 0 | 2060 | 80 | 3316 (1506 / 1810) | 3 |
| QC | 24 | 0 | 0 | 753 | 2 | 6 (1 / 5) | 92 |
| HEAD | 2 | 0 | 0 | 3 | 0 | 0 (0 / 0) | 0 |

## 3. Class -> cause attribution and fix status

| class | what the path looks like | cause group | types (worst path) | fix(es) with measured effect (merged where) |
| --- | --- | --- | --- | --- |
| d | port start / port end / macro clk->q / ideal launch-capture latency gap | ARTIFACT (ideal clock, virtual port clock, unbuilt capture tree) | 11 | PRECTS-INSERTION f4b01c2413f (input paths >= -2 on 64 DBs); FLOW-PLACEMEAS 3ed87c352a (fclk -301 -> -71); RCCAL 2e3eaf869ad; judge at CTS |
| a | ends or a hop > 405 um (plan seat/region distance) | PLAN/DESIGN (seats, regions, floorplan, relay depth), GPL cannot shorten | 12 | LEG405 rows, PROP-STREET, KV-LANDREACH Row D (1557 -> 389 um), TOOLPLACE bounded (opt-in); no placed-WNS before/after posted for most |
| e | reset / start broadcast leg (lpad leafdn q[594] -> rs stages -> u_rr rst_n; rrl / rtap hops) | PLAN/DESIGN + TOOL (reset relay depth / rst_tree) | 19 | rst_tree + leg tap b451a2180ffc (S81 t12 post-CTS -634 -> -385), PV-SPINE row (pve -237 -> -201); BLK-S81-LPADRST owns the leaf class |
| f-logic | start and end flops adjacent, but the logic cone between them sits > 200 um away: path goes out and back (e.g. kv3_pc u_boot.u_test phase -> ok: ends 4 um apart, 1650 um of wire, 16 buffers) | PLACER (WL-driven GPL pulls the cone to its other connections) + PLAN (no region/seat holds the cone) | 26 | none merged for the cone itself; STAGEBAL skips these types (>392k cells); TOOLPLACE does not touch logic cones; candidate: per-type cone/flop co-region or regdup of the control flop |
| f-rep | path 2-60x longer than its ends: repeaters stranded / looped round macros | TOOL (dly_spread wall model, stage_balance, loop strip) | 17 | dly_spread jump c1fcc89dcd0 (pv_v3n -561 -> -445, loop paths 1467 -> 170), LOOPSTRIP 215b184932a (hg -270 -> -179), STAGEBAL untree (pv_v5 -714 -> -238) |
| g | relay/station flop pair moved apart | PLACER/TOOL (unseated stations) | 3 | STAGEBAL=move 941cd46aab4 (pv_v6ne -491 -> +4), TOOLPLACE 386b63babc0e / bounded a39654b2a26f (leaf t12 172 hops > 405 um remain) |
| b | deep logic, no long wire | RTL (needs added stage) | 0 | MULTIVT 8bee7f17203e; none of the censused types has b as worst path |
| c | fanout / control net | RTL/TOOL | 0 | REGDUP bdc722ff893 (0 cells changed) |

Note on (g): station identity is inferred from instance names (u_ist/u_cst/u_lst/u_bin/lpad relay/_rsN); FIRM-vs-PLACED seat status is not in the dumped paths, so (g) is a lower bound and many station hops are counted under (e) or (f-rep).

## 4. Fix ledger (merged, default, measured effect)

| fix | target class | merged (main sha / date) | default now | measured effect | caveat / owner |
|---|---|---|---|---|---|
| PRECTS-INSERTION (pre-CTS ideal clock latency = type's bound insertion, not the 250 ps die budget) | d artifact | f4b01c2413f 11-30 | on after rt promotion | 64 S81 place DBs replayed: input paths >= -2 (old failing numbers were artifacts), 10 types +20 ps or better, 4 types no violation below -42, none worse; leaf t30 re-placed -73.7/-18932 -> -32.4/-33 | PATHCENSUS-S81 (closed); 1 re-placed type; fclk_in place artifacts not fixed (need CTS) |
| FLOW-PLACEMEAS-1121 (port-born macro clock timed propagated at place; reset recovery out of the stop) | d artifact, e | 3ed87c352a 11-21 | on | slw_st_a_v2 cl f4365a62 fclk -301.7 -> -70.7 (passes stop) | old stopped kits are stale verdicts |
| TOOL-RCCAL (placement/GRT RC calibration) | d (estimate optimism) | 2e3eaf869ad 11-29 | on for unclosed types | CTS->GRT top-500 median gap QC tt_ctlm 166 -> -12 ps, S81 t12 72 -> 31, KV sys_c 69 -> 2 | improves the estimate, not the design; 1 run per arm |
| gpl_td (extra timing-driven GPL reweight passes) | placer | row on S81 plan 8f80f6e33988 11-29; no code default | OFF (COORD 11-29 22:17) | GPL-TD-AB 8/8 (11-21): leaf WNS -759 -> -674 but TNS -24.3k -> -44.9k, rw4 worse, e10 worse; col -181 -> -94 (+55% GPL time, +57% area) only gain; HEAD hd_lep0N 1 run/arm -677/-161k vs -93/-387 post-place, but an equivalent stock run gave -172/-15.9k so the gain is within run-to-run spread; hd_spn/hd_st_turn: no benefit | GPL already runs -timing_driven in every kit config; closed |
| OT_TOOLPLACE (unseat generator FIRM seats before timing-driven GPL) | g unseated, a | 386b63babc0e 11-29 18:20 | on for unclosed types (OT_TOOLPLACE=0 opts out) | S81 t12 A (control) CTS -675/-26354 -> B CTS -254, GRT -16.3/-73, route stalled at 458 DRC; QC tt_ctlm DRC 0 but setup -98; KV sys_c DRC 0, hold -1.8 | 1 run per arm; bounded variant (a39654b2a26f, OT_TOOLPLACE_BOUND_UM=405) opt-in, leaf t12 still 172 direct hops > 405 um |
| OT_STAGEBAL=move (stage balancer moves station/relay flops by delay) | g, f | 941cd46aab4 11-29 | on in wave kits | KV pv_v6ne worst leg -491 -> +3.7 (132 -> 0 failing groups); pv_v5ne -804 -> -315; with untree pv_v5 class H 5,282 stale repeaters removed, -714 -> -238 | silently SKIPS types over ~392k cells (OT_STAGEBAL_CELL_CAP 400000): every kv3_pc_v1 kit (439-441k cells) and kv3_hub_Wi; KVT-PC-HSL owns the change |
| dly_spread jump fix (route may cross a macro up to 100 um) | f stranded | c1fcc89dcd0 11-29 | on (types with r_dly_spread) | pv_v3n WNS -561 -> -445, failing endpoints 6255 -> 3132, 500-um repeater-loop paths 1467 -> 170; pv_v3 -595 -> -301 | does not close; rest are plan items |
| KVT-LOOPSTRIP (dly_spread anchors + stage_balance untree + loop_strip ECO) | f stranded | 215b184932a 12-01 | on, qwen_kvsys only; needs a kit generated from that rt | hg post-place -269.6 -> -179.0 (TNS -22.7k -> -12.2k); pve post-place -236.6 -> -236.5 (no gain); pve 4_cts -101 -> -58 | 1 run each |
| rst_tree + leg tap (TOOL-RESET) | e reset | b451a2180ffc 11-29 | on | S81 t12 post-CTS -634.5 -> -385.4 (recovery +249); KV t4 -350 -> -329 | remaining worst paths are functional chains, not reset |
| KVT-PVRST row PV-SPINE | e | 16eef54ca80 12-01 (READY) | not composed | pve post-place -236.6 -> -200.6; v8e -269 -> -176 | probe lacked OT_STAGEBAL=move; rerun in progress |
| KV-LANDREACH Row D / KV-PCIN / KVT-PVRELAY | a far hop, e | 2c08cf39a48, 07fbee996bb, 0c91dd08894 | rows READY / probes | Row D: 1557 um leg -> 389 um worst hop on 15 pv types; PVRELAY v1 made pv_v4n worse (-254 -> -421, voided) | no placed-WNS delta posted |
| C-LEG405 (405 um hop legalization) + PROP-STREET | a | reader c79625257d6 11-26; street default e99d13c832a6 11-28 | report-only reader; street on, strict per type | KV 0 of 28 types street-applied, QC 1 of 48; 15 refused | blocked by ft hops > 405 um and points under cores |
| TOOL-MULTIVT (LVT+SLVT) | b, a (cell delay) | 8bee7f17203e 11-29 | on for unclosed types | QC glue est -234 -> -16 (routed -9.35, DRC 0); S81 t12 est -296 -> -148; KV pv_v6ne CTS -1538 -> -1098; HEAD hd_lep0N_w CTS -1126 -> -110 | arm rts differ; 1 run each |
| TOOL-REGDUP (trial-gated flop duplication) | c fanout | bdc722ff893 11-29 | on, trial-gated | 0 cells changed on measured types (hd_serdes: all trials rejected) | no net effect yet |
| QC no_latch (nk hard-core input lockup latch) | d-like half cycle | schema 5c5d5c154c1 11-30 | row; needs rt | 13 QC types; cbn_q11 980 -> 3 core pins below -42, -245 -> -85 | do not apply before rt has the code |
| CTS-MULTISCENE (TT setup + FF hold in one CTS repair) | CTS stage only | 9e16b8dbb4 11-29 | on | t12 CTS -634.5 -> -343.6, FF hold -118 -> +2.3 | acts after place; does not change post-place numbers |


Unfixed or unproven (from posts): STAGEBAL cell cap skips kv3_pc_v1 (18 rows) and kv3_hub_Wi; leaf lpad reset broadcast still the dominant S81 leaf path after rst_tree; S81 t12 post-CTS x_qd_q buffer chain; KV pv lockup latch -> flop (195 endpoints, no no_latch row because latches protect hold); DRT EOL stalls (458-638 DRC) block measuring the TOOLPLACE/LVT gain; LEG405 legs under cores block street widening. Almost every measured effect is one run per arm, on kits that differ in rt.

## 5. Per type

| die | type | evidence | replay WNS | verdict | worst real slack | dist um | max hop um | path um | bufs | n a/e/fL/fR/g/d | kit TOOLPLACE/STAGEBAL/MULTIVT | GPL first TD slack ps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HEAD | hd_host_e | -150.88 | -150.88 | REAL:a | -150.88 | 414.5 | 243.5 | 414.5 | 5 | 2/0/0/0/0/3 | -/move/lvt+slvt | 46 |
| KV | kv3_hg_v1p2 | -310.8 | -308.35 | REAL:fL | -308.35 | 512.2 | 271.3 | 1268.2 | 23 | 0/1/199/0/0/0 | 1/move/lvt+slvt | -186 |
| KV | kv3_hg_v1p4 | -468.9 | -437.9 | REAL:fL | -437.9 | 345.8 | 207.0 | 1629.2 | 26 | 31/0/128/41/0/0 | 1/move/lvt+slvt | -163 |
| KV | kv3_hg_v3 | -445.9 | -409.62 | REAL:a | -409.62 | 1350.4 | 270.1 | 2138.6 | 32 | 152/46/0/1/0/1 | 1/move/lvt+slvt | -280 |
| KV | kv3_hub_Wi | -1685.9 | -1576.74 | REAL:a | -1064.22 | 2041.5 | 390.0 | 2681.3 | 33 | 9/0/28/0/0/163 | 1/move/lvt+slvt | -2192 |
| KV | kv3_pc__cl5a95b461__r882954158 |  | not read |  |  |  |  |  |  |  |  |  |
| KV | kv3_pc_v1__cl4ea58a5c__r828e1c2a5 | -650.1 | -601.7 | REAL:fR | -601.7 | 462.6 | 273.7 | 1782.2 | 24 | 0/0/140/60/0/0 | 1/move/lvt+slvt | -391 |
| KV | kv3_pc_v1__cl4ea58a5c__r84d0332e1 | -564.7 | -504.52 | REAL:fL | -504.52 | 3.8 | 273.1 | 1828.8 | 17 | 88/0/46/63/0/3 | 1/move/lvt+slvt | -380 |
| KV | kv3_pc_v1__cl4ea58a5c__r884969661 | -663.1 | -608.74 | REAL:fL | -608.74 | 6.4 | 272.5 | 1981.0 | 17 | 0/0/14/186/0/0 | 1/move/lvt+slvt | -369 |
| KV | kv3_pc_v1__cl4ea58a5c__r8afe1e027 | -383.9 | -348.79 | REAL:a | -274.97 | 1604.2 | 273.3 | 1824.4 | 19 | 1/1/0/0/0/198 | 1/move/lvt+slvt | -256 |
| KV | kv3_pc_v1__cl4ea58a5c__r8c9cba7ae | -561.5 | -511.13 | REAL:fL | -511.13 | 108.7 | 248.9 | 2180.9 | 20 | 0/0/165/35/0/0 | 1/move/lvt+slvt | -374 |
| KV | kv3_pc_v1__cl4ea58a5c__r8ef700d7c | -688.1 | -626.4 | REAL:fL | -626.4 | 5.5 | 270.7 | 1941.1 | 16 | 0/0/24/176/0/0 | 1/move/lvt+slvt | -383 |
| KV | kv3_pc_v1__cl7f648944__r817e6c402 | -782.9 | -737.84 | REAL:fR | -737.84 | 489.2 | 169.5 | 2179.4 | 26 | 0/0/19/180/0/1 | 1/move/lvt+slvt | -385 |
| KV | kv3_pc_v1__cl7f648944__r825eb3cd0 | -547.2 | -502.35 | REAL:fL | -502.35 | 4.2 | 273.4 | 1653.0 | 16 | 0/0/8/192/0/0 | 1/move/lvt+slvt | -370 |
| KV | kv3_pc_v1__cl7f648944__r8422a4b86 | -586.0 | -545.25 | REAL:fL | -545.25 | 126.9 | 276.1 | 1673.1 | 25 | 0/0/200/0/0/0 | 1/move/lvt+slvt | -379 |
| KV | kv3_pc_v1__cl7f648944__r87bd89c1f | -584.0 | -541.25 | REAL:fL | -541.25 | 3.6 | 256.6 | 1828.4 | 15 | 0/0/10/190/0/0 | 1/move/lvt+slvt | -379 |
| KV | kv3_pc_v1__cl7f648944__r8898d69cf | -580.8 | -418.96 | REAL:fL | -418.96 | 2.2 | 246.8 | 1594.2 | 18 | 34/0/12/153/0/1 | 1/move/lvt+slvt | -390 |
| KV | kv3_pc_v1__cl7f648944__r8b2213035 | -643.3 | -591.78 | REAL:fL | -591.78 | 5.3 | 273.0 | 1861.3 | 17 | 0/0/9/191/0/0 | 1/move/lvt+slvt | -379 |
| KV | kv3_pc_v1__cl7f648944__r8c6505067 | -752.2 | -703.43 | REAL:fR | -703.43 | 430.1 | 273.1 | 1835.3 | 25 | 0/0/180/18/2/0 | 1/move/lvt+slvt | -385 |
| KV | kv3_pc_v1__cl7f648944__r8d9b5d53e | -882.8 | -817.68 | REAL:fL | -817.68 | 48.8 | 262.9 | 2527.8 | 29 | 0/0/200/0/0/0 | 1/move/lvt+slvt | -380 |
| KV | kv3_pc_v1__cl7f648944__r8e08b358d | -555.4 | -461.62 | REAL:fL | -461.62 | 5.2 | 273.1 | 1544.6 | 21 | 0/0/13/184/1/2 | 1/move/lvt+slvt | -390 |
| KV | kv3_pc_v1__cl7f648944__r8f64f1de3 | -631.9 | -592.77 | REAL:fR | -592.77 | 389.0 | 146.9 | 2161.6 | 25 | 0/31/28/140/0/1 | 1/move/lvt+slvt | -379 |
| KV | kv3_pv | -502.20 | -502.2 | REAL:e | -472.84 | 1566.5 | 165.0 | 2063.1 | 24 | 0/1/0/0/0/199 | -/-/- | -308 |
| KV | kv3_pv_v1 | -321.4 | -171.75 | REAL:a | -119.99 | 618.6 | 144.8 | 989.6 | 15 | 0/0/0/0/0/200 | 1/move/lvt+slvt | -405 |
| KV | kv3_pv_v1e | -328.6 | -483.09 | REAL:a | -173.41 | 1141.3 | 230.4 | 1504.9 | 14 | 0/0/0/0/0/200 | 1/move/lvt+slvt | -437 |
| KV | kv3_pv_v2 | -192.3 | -29.24 | CLEAN (no endpoint < -42 in replay) | 0.0 | 423.2 | 154.1 | 435.6 | 4 | 26/0/0/0/0/174 | 1/move/lvt+slvt | -429 |
| KV | kv3_pv_v2e | -446.9 | -405.27 | REAL:fL | -405.27 | 491.8 | 180.4 | 1775.8 | 18 | 0/0/83/0/0/117 | -/move/lvt+slvt | -359 |
| KV | kv3_pv_v3n | -366.6 | -346.59 | REAL:g | -146.38 | 1832.9 | 91.5 | 1894.5 | 27 | 0/0/0/0/0/200 | 1/move/lvt+slvt | -402 |
| KV | kv3_pv_v3ne | -361.7 | -213.82 | REAL:e | -115.85 | 989.1 | 236.5 | 1214.9 | 16 | 0/0/0/0/0/200 | 1/move/lvt+slvt | -467 |
| KV | kv3_pv_v5e | -366.5 | -267.97 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/200 | 1/move/lvt+slvt | -324 |
| KV | kv3_pv_v7e | -350.3 | -232.14 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/200 | 1/move/lvt+slvt | -310 |
| QC | cbn_q00__cl622f65d2 | -397.4 | -72.48 | REAL:g | -72.48 | 471.2 | 173.1 | 1619.4 | 16 | 0/0/0/0/92/5 | -/-/- |  |
| QC | cbn_q00__cldbcda913 | -407.8 | -219.27 | REAL:g | -80.84 | 474.6 | 187.1 | 1632.8 | 16 | 0/0/0/0/0/200 | 1/move/lvt+slvt | -278 |
| QC | cbn_q01__cldd6ea846 | -164.84 | -164.84 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/59 | -/move/lvt+slvt | -278 |
| QC | cbn_q11__cl5cc92dfe | -297.61 | -297.61 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/200 | -/move/lvt+slvt | -278 |
| QC | cbx_q10__cl89936551_h | -169.26 | -169.26 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/79 | 1/move/lvt+slvt | -278 |
| QC | slw_fe_v1__clfe325744__cl08d14f0d | -53.4 | 48.09 | CLEAN (no endpoint < -42 in replay) |  |  |  |  |  | 0/0/0/0/0/200 | 1/move/lvt+slvt | 48 |
| QC | slw_su_c__cl19bb38ef | -199.68 | -199.68 | REAL:a | -199.68 | 1200.5 | 159.0 | 1766.7 | 24 | 22/0/0/5/0/0 | 1/move/lvt+slvt | -167 |
| QC | slw_su_c__cl92142dac | -457.7 | -130.23 | REAL:fL | -130.23 | 757.7 | 239.6 | 1466.9 | 17 | 2/2/1/0/0/10 | 1/move/lvt+slvt | -167 |
| S81 | col_h10_r0_p1__t1__cl911743eb | -634.2 | -587.96 | REAL:fR | -587.96 | 769.0 | 326.6 | 1550.2 | 9 | 125/0/0/75/0/0 | -/-/- | -373 |
| S81 | col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 | -42.3 | -30.27 | CLEAN (no endpoint < -42 in replay) |  |  |  |  |  | 0/0/0/0/0/192 | 1/move/lvt+slvt | -97 |
| S81 | col_h9_r0_p5__t1__pv35382794 | -105.0 | -92.74 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/100 | -/-/- | -285 |
| S81 | col_h9_r0_p5__t1__pvbca8d846 | -173.32 | -173.32 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/12 | -/-/- | -277 |
| S81 | col_h9_r0_p6__t1__pv0012ba28 | -139.1 | -89.22 | REAL:a | -89.22 | 903.1 | 511.3 | 963.1 | 4 | 2/0/0/0/0/18 | -/-/- | -304 |
| S81 | col_h9_r0_p6__t1__pv082a7609 | -544.3 | -679.2 | REAL:e | -679.2 | 1619.5 | 207.6 | 1793.3 | 20 | 7/193/0/0/0/0 | -/-/- | -317 |
| S81 | col_h9_r1__t1__cl49d7a23e__pv8aaf8508 | 40.2 | -40.74 | CLEAN (no endpoint < -42 in replay) |  |  |  |  |  | 0/0/0/0/0/83 | 1/move/lvt+slvt | -176 |
| S81 | dsdv_slice_c1x_C__t1 | -252.7 | -235.17 | REAL:e | -235.17 | 1453.5 | 171.6 | 1548.7 | 13 | 0/3/0/0/0/197 | 1/move/lvt+slvt | -280 |
| S81 | dsdv_slice_c1x_C__t10 | -585.1 | -597.37 | REAL:fR | -460.99 | 74.1 | 168.6 | 818.1 | 9 | 0/0/0/5/0/195 | 1/move/lvt+slvt | -488 |
| S81 | dsdv_slice_c1x_C__t3 | -299.8 | -313.69 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/200 | 1/move/lvt+slvt | -395 |
| S81 | dsdv_slice_c1x_C__t4 | -491.0 | -475.25 | REAL:a | -391.43 | 870.5 | 238.5 | 1223.1 | 8 | 16/1/0/0/0/183 | 1/move/lvt+slvt | -352 |
| S81 | dsdv_slice_c1x_C__t5 | -340.7 | -401.89 | REAL:fR | -359.33 | 630.3 | 240.9 | 2037.7 | 16 | 0/0/0/2/0/198 | 1/move/lvt+slvt | -667 |
| S81 | dsdv_slice_c1x_C__t7 | -311.6 | -288.46 | REAL:e | -95.48 | 1059.3 | 195.5 | 1120.1 | 10 | 0/0/0/0/0/200 | 1/move/lvt+slvt | -255 |
| S81 | dsdv_slice_c1x_C__t8 | -271.7 | -245.32 | REAL:e | -177.17 | 1069.2 | 206.2 | 1219.0 | 9 | 0/1/0/2/0/197 | 1/move/lvt+slvt | -275 |
| S81 | dsdv_slice_c1x_C__t9 | -280.3 | -293.07 | REAL:fL | -275.75 | 542.0 | 198.5 | 1805.4 | 14 | 0/0/1/2/0/197 | 1/move/lvt+slvt | -458 |
| S81 | dsdv_slice_c3x_C__t1 | -604.8 | -583.28 | REAL:a | -555.04 | 1108.7 | 249.3 | 1461.9 | 9 | 48/0/0/0/0/152 | 1/move/lvt+slvt | -312 |
| S81 | dsdv_slice_iq_C__t1 | -796.0 | -730.75 | REAL:fL | -730.75 | 212.0 | 182.5 | 2934.0 | 27 | 0/0/159/0/0/41 | 1/move/lvt+slvt | -432 |
| S81 | dsdv_slice_kv512_C__t1 | -1374.2 | -1193.97 | REAL:fR | -1193.97 | 46.2 | 150.5 | 1104.6 | 10 | 0/0/22/178/0/0 | 1/move/lvt+slvt | -546 |
| S81 | dsdv_slice_lepw_mu_C__t1 | -292.3 | -262.2 | REAL:e | -190.01 | 1356.0 | 197.4 | 1600.2 | 12 | 0/6/0/0/0/194 | 1/move/lvt+slvt | -287 |
| S81 | dsdv_slice_lepw_mus_C__t1 | -240.5 | -233.3 | REAL:a | -106.09 | 1471.7 | 197.5 | 1718.5 | 14 | 1/0/0/0/0/199 | 1/move/lvt+slvt | -119 |
| S81 | ot_s81sl_leaf__t1 | -537.7 | -549.62 | REAL:fL | -549.62 | 57.5 | 226.6 | 1852.3 | 30 | 0/2/32/80/0/86 | 1/move/lvt+slvt | -528 |
| S81 | ot_s81sl_leaf__t10 | -444.6 | -419.89 | REAL:fR | -419.89 | 752.2 | 212.3 | 1768.8 | 28 | 0/0/8/44/0/52 | 1/move/lvt+slvt | -541 |
| S81 | ot_s81sl_leaf__t11 | -92.2 | -69.75 | REAL:e | -69.75 | 781.2 | 171.7 | 1422.4 | 15 | 0/3/0/0/0/0 | 1/move/lvt+slvt | -167 |
| S81 | ot_s81sl_leaf__t14 | -459.3 | -407.03 | REAL:fR | -407.03 | 766.1 | 196.8 | 1857.7 | 27 | 0/0/26/41/0/133 | 1/move/lvt+slvt | -529 |
| S81 | ot_s81sl_leaf__t16 | -198.08 | -198.08 | REAL:e | -125.35 | 780.8 | 121.6 | 943.8 | 19 | 3/8/0/0/0/28 | 1/move/lvt+slvt | -549 |
| S81 | ot_s81sl_leaf__t25__cl55642d17 | -169.6 | -173.22 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/3 | 1/move/lvt+slvt | -559 |
| S81 | ot_s81sl_leaf__t27 | -227.33 | -227.33 | REAL:e | -227.33 | 1167.6 | 99.0 | 1444.6 | 23 | 1/32/0/0/0/12 | -/-/- | -557 |
| S81 | ot_s81sl_leaf__t31 | -371.5 | -360.44 | REAL:fL | -360.44 | 118.5 | 218.7 | 1647.7 | 28 | 0/0/7/41/0/45 | 1/move/lvt+slvt | -547 |
| S81 | ot_s81sl_leaf__t34 | -204.1 | -152.63 | REAL:fL | -152.63 | 346.7 | 302.1 | 1159.7 | 12 | 0/0/5/0/0/49 | -/-/- | -167 |
| S81 | ot_s81sl_leaf__t36 | -296.7 | -264.22 | REAL:e | -264.22 | 2028.3 | 180.4 | 2030.3 | 23 | 0/3/0/0/0/0 | 1/move/lvt+slvt | -539 |
| S81 | ot_s81sl_leaf__t4 | -550.7 | -522.17 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/3 | 1/move/lvt+slvt | -167 |
| S81 | ot_s81sl_leaf__t40__clf8bbdae1 | -224.7 | -209.85 | REAL:e | -181.28 | 446.4 | 179.8 | 1699.8 | 18 | 0/2/0/0/0/1 | 1/move/lvt+slvt | -167 |
| S81 | ot_s81sl_leaf__t43 | -68.7 | -65.33 | REAL:e | -65.33 | 764.9 | 123.8 | 870.5 | 10 | 0/3/0/0/0/0 | 1/move/lvt+slvt | -557 |
| S81 | ot_s81sl_leaf__t45 | -499.5 | -467.41 | REAL:fL | -467.41 | 192.0 | 208.3 | 1870.4 | 25 | 0/2/10/24/0/92 | 1/move/lvt+slvt | -512 |
| S81 | ot_s81sl_leaf__t53__cl958451dd | -278.4 | -255.02 | REAL:e | -255.02 | 918.6 | 248.2 | 1832.6 | 16 | 0/2/0/0/0/0 | 1/move/lvt+slvt | -167 |
| S81 | ot_s81sl_leaf__t53__clb66fa5cb | -202.69 | -202.69 | REAL:e | -168.48 | 730.8 | 114.7 | 1905.0 | 28 | 16/27/121/1/0/15 | -/-/- | -167 |
| S81 | ot_s81sl_leaf__t54__cl501e5681 | -228.3 | -191.81 | REAL:e | -191.81 | 629.6 | 162.7 | 1830.6 | 19 | 0/2/0/0/0/0 | 1/move/lvt+slvt | -547 |
| S81 | ot_s81sl_leaf__t55 | -493.7 | -501.99 | REAL:e | -501.99 | 805.7 | 188.4 | 1489.5 | 15 | 0/2/0/0/0/11 | 1/move/lvt+slvt | -194 |
| S81 | ot_s81sl_leaf__t62 | -361.3 | -392.43 | REAL:e | -93.88 | 740.5 | 127.6 | 803.5 | 9 | 0/7/0/0/0/60 | 1/move/lvt+slvt | -540 |
| S81 | ot_s81sl_leaf__t67 | -133.6 | -140.78 | ARTIFACT-ONLY (every read endpoint is class d) |  |  |  |  |  | 0/0/0/0/0/43 | 1/move/lvt+slvt | -552 |
| S81 | ot_s81sl_leaf__t68 | -267.7 | -253.79 | REAL:fR | -253.79 | 322.7 | 196.4 | 1232.5 | 18 | 0/4/0/3/0/39 | -/-/- | -167 |
| S81 | ot_s81sl_leaf__t70 | -490.7 | -477.72 | REAL:e | -477.72 | 850.7 | 260.3 | 2241.9 | 23 | 0/3/0/0/0/2 | 1/move/lvt+slvt | -541 |
| S81 | ot_s81sl_leaf__t74 | -287.3 | -240.82 | REAL:fR | -240.82 | 513.5 | 191.8 | 1536.9 | 21 | 0/0/3/40/0/63 | 1/move/lvt+slvt | -543 |
| S81 | ot_s81sl_leaf__t75 | -357.7 | -366.58 | REAL:fR | -366.58 | 625.8 | 211.1 | 1584.4 | 25 | 0/9/15/34/0/31 | 1/move/lvt+slvt | -522 |
| S81 | ot_s81sl_leaf__t8 | -74.5 | -2.57 | CLEAN (no endpoint < -42 in replay) | -2.57 | 645.1 | 318.5 | 932.3 | 5 | 0/1/0/0/1/0 | 1/move/lvt+slvt | -554 |
| S81 | ot_s81sl_kv_leaf__t1 | -150.2 | -20.23 | CLEAN (no endpoint < -42 in replay) | -20.23 | 1438.5 | 164.5 | 1468.3 | 10 | 0/1/0/0/0/1 | 1/move/lvt+slvt | -548 |
| S81 | ot_s81sl_kv_leaf__t4 | -169.01 | -169.01 | REAL:a | -169.01 | 818.3 | 123.0 | 1219.5 | 14 | 51/0/0/0/0/149 | -/-/- | -223 |
| S81 | serdes__t12 | -470.80 | -470.8 | REAL:fR | -470.8 | 45.4 | 123.7 | 1781.6 | 22 | 0/0/0/196/0/4 | -/-/- | -410 |
| S81 | svc_hi_dsdv_svc_pvso_entry__t1 | -2357.1 | -2256.22 | REAL:fL | -2256.22 | 847.0 | 226.0 | 4932.8 | 38 | 0/0/200/0/0/0 | 1/move/lvt+slvt | -2442 |
| S81 | svc_hi_dsdv_svc_rs__t1_rs | -2581.8 | -2567.99 | REAL:fL | -2567.99 | 1679.9 | 246.5 | 5876.1 | 52 | 0/0/165/5/0/30 | 1/move/lvt+slvt | -839 |
| S81 | svc_hi_dsdv_svc_rs__t2 | -1391.2 | -1346.46 | REAL:fL | -1346.46 | 1038.7 | 265.7 | 3759.7 | 34 | 1/0/9/0/0/190 | 1/move/lvt+slvt | -1195 |
| S81 | svc_hi_dsdv_svc_rs__t2_att | -1553.9 | -1295.75 | REAL:fR | -1295.75 | 1299.8 | 220.4 | 3184.6 | 36 | 0/0/196/4/0/0 | 1/move/lvt+slvt | -1385 |
| S81 | svc_hi_dsdv_svc_rs__t3 | -2747.9 | -2610.81 | REAL:fL | -2610.81 | 557.1 | 347.2 | 6008.7 | 47 | 0/1/199/0/0/0 | 1/move/lvt+slvt | -1872 |
| S81 | svc_hi_dsdv_svc_rs__t4 | -1872.3 | -1831.99 | REAL:fR | -1831.99 | 1173.0 | 217.4 | 4324.8 | 37 | 8/0/0/20/1/171 | 1/move/lvt+slvt | -935 |
| S81 | svc_hi_dsdv_svc_rs__t5 | -2227.8 | -2122.91 | REAL:fR | -2122.91 | 1909.7 | 201.2 | 5064.3 | 56 | 0/0/48/44/0/108 | 1/move/lvt+slvt | -1386 |
| S81 | svc_hi_dsdv_svc_rs__t5_att | -2367.9 | -2334.52 | REAL:fL | -2334.52 | 643.8 | 254.5 | 5386.8 | 41 | 0/0/200/0/0/0 | 1/move/lvt+slvt | -1776 |
