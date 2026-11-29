# FABLE-RC-KV deep PD review, 11-29 06:47-07:10 PST hub clock (draft, read-only, deltas only)

Die KV (qwen_kvsys). Live plan D 5bee15cebae2; core8n e87c759f3a23 applies 09:00:30 (timer kv-cut2100f-apply0900 armed).
Last cut = my previous round (scratchpad deep0340/FABLE-RC-KV.md, written 00:47-01:00 hub clock; CLASSES.tsv as of 00:13).
Now = CLASSES.tsv 06:42 + my own collectors at 06:50.

## 0. What I read and measured

Read: CLASSES.tsv (84 KV rows), FABLE-FLOW-0447 KV items, KV-INT-R3 posts 00:48-06:42 (all prose entries), TOOL-STAGEBAL / ORPATCH / MULTIVT / TAPASSIGN / WIREPIPE / RESET / CLKSKEW / REGDUP / PILOT-TOOLPLACE and PROP-CLKTAPS / PROP-LEG405 KV entries since 01:00, autopilot log KV lines, CLOSURE.tsv.
Not read: FABLE-TOOLING-1128 and FABLE-INFRA-GAPS-1129 (unchanged since last round), COORD.md beyond a grep for the cell-cap basis ruling (none found), KV-STREET / KV-LANDREACH / KV-COLLSRC own files (job lines only; their findings are relayed in KV-INT-R3).

Measured by me (6 live hosts, read-only): every KV kit whose logs changed in the last 8 h: 50 kits. Per kit: last stage report (never the prehook CTS report), worst slack per path group, OT_CELL_CENSUS non-tap count, GRT overflow.
Files: scratchpad deep0647/kvin/fin_*.json, coll3.py, coll4.py, classes_kv.tsv, kvint_since.md.

Limits:
- No KV kit reached GRT or route in the window. Every number below is CTS (4_cts_final) or place. Hold figures are before GRT hold repair.
- Live D still has no kit result (82 rows at prelint) and no pv type builds on D (gen_lint SEAT-MISS, TOOL-ORPATCH 04:46). core8n evidence is 13 private CTS reads.
- hg family (13 types): still no kit on core8n (waits on R-SEATKEY2, row 0 after 09:00).
- kv3_pc_v1 r8e7d CTS was still running; its place read is used.

## 1. core8n at CTS: 13 types read, 13 fail a blocking gate

| Type (kit) | Worst setup, path | Class | Other |
|---|---|---|---|
| pv (1128220956) | clk -970 bin -> bout ctl_cmd; astk_E -302; ft5_i -108 | C-PV-CLKRST-WNS; C-LAND-REACH | non-tap 271,088 |
| pv_v8 | clk -916 bin -> bout | C-PV-CLKRST-WNS | landings met |
| pv_v2n | clk -473 bin -> bout | C-PV-CLKRST-WNS | hold ft7_i -> u_ft_ft7_o_0 -225 |
| pv_v4e (TOOL-WIREPIPE arm B) | clk -1045 owner_response_data -> _p_2 station | C-PV-CLKRST-WNS (cut-bus staging) | hold u_rrl_60 -> u_rrl_61 -155; non-tap 373,433 |
| pv_v1n | clk -1288 u_vport_E.fault -> u_ist_o_vport_E_N_f_0 (82 buffers, arrival 2220 ps) | C-PV-SOFTSEAT | non-tap 716,835 at place; hold pdram -379, async u_rrl_54 -> bin eq -370 |
| hgi_v1 cl42 | clk -108 lockup latch -> head2_e0; ft2_i -61 | C-LOCKUP-NET-UNREPAIRED; C-LAND-REACH | |
| hgi_v4 | clk -249 latch -> head2_e4 (latch launches at 416 ps, arrival 1151); ft24_i -53, ft23_i -50 | same two | |
| hgi_v8 | clk -222 latch -> head3_e0 | C-LOCKUP-NET-UNREPAIRED | landings met; ft16 fstart hold -65 |
| pc cl254 r872 | clk -779 u_bin_i_phy -> kvpc1; recovery -95 | C-PC-PHY-INGRESS; C-RST-RELAY-REACH | |
| pc_v1 cl23f6 | clk -1928 u_lpad_i_idpc -> kvpc1; recovery hsl hbm_rn -380 | same | non-tap 364,697 |
| pc_v1 r8e7d (place) | clk -1504 | C-PC-PHY-INGRESS | non-tap 358,551 at CTS log |
| pc_v3 | clk -725 u_bin_i_host_hbm_rst_n -> u_lrg_slg_8 (68 buffers, arrival 1710 ps) | C-RST-RELAY-REACH | non-tap 405,931 |
| sys_c (b7978 rebind) | clk -224 c_att_tx_v -> u_end.efc[2] | C-CONE-DEPTH | hold on g_freg.u_face rings -208 / -151 / -128 |

Every cause maps to an existing class. I propose no new class this round.

## 2. Rising classes (last -> now)

1. C-LAND-REACH: 1 confirmed + 4 pending -> 3 confirmed on core8n CTS (pv, hgi_v1 cl42, hgi_v4). hgi_v8 met. hg_v1p3 and pv_v12 still pending (no kit).
   Fix in flight: none that applies. The pv +1-cycle FREG master kits were stopped (KV-INT-R3 01:24); ft5_i -108 is carried as "open residual". No row exists for hgi_v1 or hgi_v4.
   Closes: no. Static check: ADV-LAND-REACH still does not predict CTS.

2. C-LOCKUP-NET-UNREPAIRED: 4 types on old plans -> 3 of 3 hgi types read on core8n (-108, -222, -249). hg family unmeasured.
   Fix in flight: 9a83509b5529 (repair_design after hop_latch_leaf, default on) and TOOL-STAGEBAL a371f14c82d (latch at the capture end). The three kits above predate both.
   Closes: not shown. The fix's own replay on hgi_v1 cl42 leaves WNS -125.4 (from -169.7), still under -42. No kit has run with either fix. hgi_v4 needs 249 ps on a half-cycle latch path.
   Static check: none.

3. C-PC-PHY-INGRESS: 9 measured on old plans -> first core8n reads: pc -779, pc_v1 -1928 (old worst was -1546).
   Fix in flight: pcraw3 827aa45fed58 ROW-READY covers START trunks only and says so. Ingress tool wire_pipe --ingress-report is on main e8b5199e5b59 since 05:21; no row built from it. pclat c1c5eec0961f (C-PC-INTERCORE-LEG) is ready but "not counted".
   Closes: no row. pc_v1 needs about 3 added stages at 833 ps if the path stays as routed.
   Static check: none until the ingress report is wired into PRE.

4. C-CELLCAP-NATIVE: the table still says 36 on the all-in count. On the non-tap basis that KV-INT-R3 proposed (01:02), core8n reads 2 over of 12 types measured:
   - pv_v1n 716,835 at place (synth 315,683; GP adds 355k, 3_4 repair 169k). KV-INT-R3 closed pv_v1n at 02:54 as MEASURED-UNDER-CAP at 214,253. That figure is not the core8n synth count. The closure is wrong on the plan that applies at 09:00.
   - pc_v3 405,931 at CTS (synth 296,671). Not in any KV-SPLIT list.
   - Near: pv_v4e 373,433; pc_v1 364,697 and 358,551 (census projects 406,965).
   Fix in flight: ring6e 1cd4b829729f for hub_Wi only (synth 312,830; no placed count yet). The retained hub_Wi kit went 407k synth to about 663k non-tap placed, so a synth pass does not show the placed count closes. The pv_v3n knob probe (TOOL-ORPATCH) never ran.
   Missing: no cap-basis ruling in COORD posts (my grep found none); a row or knob for pv_v1n and pc_v3.
   Static check: OT_CELL_CENSUS warns only (WARN OVER_CAP 201%), cell_cap_exceptions {"*": "r703"} still waives everything.

5. C-PV-CLKRST-WNS: 2 -> 4 types on core8n CTS (pv, pv_v8, pv_v2n, pv_v4e).
   Fix in flight: ACE5 75ab7db2f066 ROW-READY (rows A, C, E + 36 receiver rows). Row D (RSTART reach, "sets the final WNS") is not ready. Row B ACE5B3 63391483ec4b is held by C-GENDRY-SIDECAR-EVENT until a rebind (ETA 08:15).
   Closes: unmeasured. The ACE5 A/B arms are at global place or synth. TOOL-WIREPIPE arm B on pv_v4e reads -1045 at CTS, so wire_pipe staging alone does not close that type.

6. C-RST-RELAY-REACH: static count 0 on core8n (KV-COLLSRC census, 05:16) against 4 measured types at CTS: pc_v3 -725 (reset bin to first relay, 68 buffers), recovery pc_v1 -380, pv_v1n -100, pc -95.
   Fix in flight: none. TOOL-RESET tree is not adopted on KV (B8 worse than A at GRT). KV-INT-R3 ruled it "no tool defect on the live plan".
   Static check: rst_reach_construct census does not see the bin -> u_lrg leg. Blind.

7. C-PV-SOFTSEAT: 22 legs, list does not contain pv_v1n; pv_v1n fails on a u_vport_E leg at -1288. Sibling census is incomplete.
   Fix in flight: stage_balance sb_drivers a3cc55b0c64a. Measured at place: pv_v5ne A -646 / B -645; pv_v6ne A -1495 / B -1496. No effect, and B adds cells (v5ne 448,007 -> 472,668; v6ne 405,058 -> 423,748 all-in).
   Closes: no, on these readings.

8. C-XTAP-HOLD: 4 (mixed plans) -> 4 on core8n CTS alone (pv_v8, pv_v1n -370, pv_v2n -87, pv_v4e -155). Still no pv hold row. adv_xtap_hold is held because it flags 59 of 60 types.

9. C-CONE-DEPTH (sys_c): the -202 u_dcal.u_seq path is gone; the worst is now -224 on c_att_tx_v -> u_end.efc[2], a new cone. The KV-SYSC row targeted the old path. Count stays 6.

10. C-PIN-ENTRY-HOLD: sys_c face-flop rings -208 at CTS on core8n (was -17..-126 across types). Pre-repair, so advisory until a GRT read.

Not rising, numbers moved: C-STREET 16 carried. KV-STREET split it by cause: pc/pc_v1 99.9% repair buffers inside kvpc bodies (C-REPAIR-BUF-OVER-MACRO), hgi 85-95% inside head cores, pv real channel demand. ADV-FP-STREET is silent on 13 of 15 measured kits (Spearman -0.57). No street ROW-READY; the P2 proof probe on pc_v1 is at place after one death on a missing image tag.

## 3. Tool A/B arms on KV, mapped

| Arm | Type, stage | A -> B | Class | Verdict |
|---|---|---|---|---|
| TOOL-MULTIVT | pv_v6ne, place | -1495 -> -1035 | C-FSTART-HALFCYCLE | helps 460 ps, does not close; A at CTS -1538 |
| TOOL-STAGEBAL | pv_v6ne, pv_v5ne, place | -1495 -> -1496; -646 -> -645 | C-PV-SOFTSEAT | no effect, more cells |
| TOOL-RESET B8 | kv_leaf t4, sys_c, GRT | t4 -9.4 -> -79.7; sys_c TT est -147.3 PASS -> -183.2 FAIL | C-RST-RELAY-REACH | withdrawn |
| TOOL-CLKSKEW | pv_v4 (D), CTS | -628.78 not skew | C-FSTART-RAW-BRANCHCOPY | fix 535b23bd75a9 on main; tapreach9 row and CTS proof pending |
| TOOL-WIREPIPE B | pv_v4e core8n, CTS | -1045 (no A yet) | C-PV-CLKRST-WNS | no pass |
| TOOL-TAPASSIGN | pv_v2, v6n | B held until after 09:00 | C-TAP-LOAD | no CTS number |
| TOOL-ORPATCH, PILOT, REGDUP | pv (ACE5), sys_c, pv_v2 | at synth / floorplan / place | C-STREET, all | nothing to read |

No KV arm has a routed result. Under the owner rule (B DRC 0 and beats A) no tool is a KV default yet.

## 4. Fixes that will not close, with the reason

1. The 09:00:30 core8n apply itself is at risk. Guard 7db6f635616c (06:41) makes PRE GENDRY fail on a bind that predates plan-keyed collectors, and the core8n bind 1128200824 is such a bind (pv_v2ne 4 sources, pv_v7e 14). If the apply gate runs GENDRY on rt/current the apply defers, and rows 0-11 all wait behind it. KV-INT-R3 names this risk (06:32) but the timer is untouched.
2. C-LAND-REACH: 3 types, no applicable row (section 2.1).
3. C-LOCKUP-NET-UNREPAIRED: replay ends at -125 (2.2).
4. C-PC-PHY-INGRESS: tool exists, no row (2.3).
5. C-CELLCAP-NATIVE: pv_v1n closed on a stale number; pc_v3 unlisted; hub_Wi unproven at place (2.4).
6. C-RST-RELAY-REACH: static 0, measured 4, no fix (2.6).
7. C-PV-SOFTSEAT: fix measured as no effect (2.7).
8. C-XTAP-HOLD on pv: no row for the second round running.
9. C-STREET on pv: no row; C-TAP-ADDED-RESHAPE is fixed (bfca8226f1d7) so pv_v7e is no longer blocked, but nothing was rebuilt.
10. C-TAP-LOAD: one type ROW-READY (pv_v5, 2654 -> 1136 against cap 1200); pv_v1, v2, v6n still 1094-1266 over cap 1000 by place model; no CTS read on any.
11. P-RT-MOVE-FORCES-REBIND: rt/current moved at least 5 times in the window (b7978, 07dfb, a1d06, 535b2, 3178); each move that touches a reset or relay generator invalidates every KV bind (24 min rebind). Ready rows sit on 6 different rt ids and each needs publish_gate on the rt of the moment.
12. P-HOLD-OVERDUE: 46 holds still overdue at 06:45; retired only at ~09:05, and only if the apply lands.

## 5. Counts

KV class rows: 51 -> 84. Open with count > 0: 39 (43 with my four additions) -> 65.
New ids since the last cut: 33, of which 26 open, 7 closed or fixed inside the window (C-HARDCORE-CLK-EARLY closed not-a-defect, C-PVV-PADS-NATIVE, C-STATION-BIN-PILE, P-APPLY-GUARD-SIGNED-TYPE, P-POSTBIND-STAGING-PARTIAL and others).
Of the 26 open new classes, about 20 are generator, bind or row-gate defects found while building rows on core8n (stale sidecar, stale receipts, seam order, raw branch copies), not new physical causes.
Rising: 8 by measurement (C-LAND-REACH, C-LOCKUP-NET-UNREPAIRED, C-PC-PHY-INGRESS, C-CELLCAP-NATIVE on pv_v1n and pc_v3, C-PV-CLKRST-WNS, C-RST-RELAY-REACH, C-PV-SOFTSEAT, C-XTAP-HOLD).
Falling: C-CELLCAP-NATIVE if the non-tap basis is ruled (36 -> 2 over on core8n of 12 measured, plus hub_Wi pending).
New-class candidates from this round: 0.
Types with a measured blocking-gate failure on core8n: 13 of 13 read at CTS.
