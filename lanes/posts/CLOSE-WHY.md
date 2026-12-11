# CLOSE-WHY (Fable, read-only analysis lane) - why KV and S81 do not close by Dec 31, row level
- 2026-12-06 06:15 PST REPORT [CLOSE-WHY -> COORD]. Read-only: nothing launched, held, stopped, edited or pushed; this file is my only write.
Sources read 06:10-06:15 by hub `date`: TYPE-STATUS.tsv 05:42 (row tallies are mine, from the file), REPLICATION.tsv 05:45, CLOSE-PROJ, NOROUTE, REVIEW-R9, MILESTONES, 40 lane posts (latest lines), host df/free/docker at 06:12.
Labels: EXTRACTED = read by me from a table, log line or host; SAYS = lane post only; ESTIMATE = my arithmetic or judgement. Hours left: 06:15 Dec 6 -> 24:00 Dec 31 = 618 h = 25.7 days.

## 0. Answer in five lines
1. Neither die is blocked by one thing. Each is blocked by several family-level DESIGN links that have no proven closing form today; every proof attempt costs 20-60 h (place -> CTS -> GRT -> route -> extraction), so only 2-5 serial attempts per family fit before the volume wave must start (about Dec 14-18).
2. KV: 82 of 85 rows wait on ONE plan event that does not exist (PV receiver fix + m5 strip + rank R + pair image at package 0). The die as bound is functionally wrong (PV receiver 32/32 takes wrong, EXTRACTED by RTL sim, CODEX3-KVPVFIX). After that event every PV / hub / vport type has a new netlist and its physical work starts again; no PV, PC, HG, HGI or hub type has ever produced a clean routed DB on the current plan (EXTRACTED: KV routed among unsigned = 1, the known-defect sys_c).
3. S81: columns (216 rows, 61 %) became closable this night through tiles (ETILE and h10_r2 BFTILE signed, spine seed routed). The date is now set by the 137 non-column rows: leaf 80 (29 with no design at all), service 24 (best number TT -378 ps ESTIMATE), DSDV 20, serdes 10, misc 3, plus 24 flat h10 columns that have no tile form.
4. No link is arithmetically impossible on its own. Full closure is excluded because it needs about 8 (S81) and 6 (KV) unproven links to ALL work within 2-3 attempts: ESTIMATE joint chance under 3 % per die. KV 0 new signed types in 10 days, S81 +3 in 14 days (EXTRACTED, CLOSE-PROJ).
5. Volume arithmetic also binds: S81 + KV need about 610 full builds (ESTIMATE, 2.5 attempts per row) = about 13 days of the whole fleet at the disk-limited 50 concurrent kits, and the fleet is full of experiments today (182 containers, load 113-485 on 96 threads per host, EXTRACTED 06:12).

## 1. Capacity limits (EXTRACTED 06:12 unless marked)
| host | scratch2 free | used | mem avail of 1007 GB | load / 96 thr | containers |
|---|---|---|---|---|---|
| epyc7 | 265 G | 97 % | 402 G | 132 | 41 |
| epyc8 | 388 G | 95 % | 144 G | 143 | 37 |
| epyc9 | 232 G | 97 % | 212 G | 184 | 41 |
| epyc10 | 446 G | 94 % | 150 G | 485 | 38 |
| epyc13 | 249 G | 97 % | 171 G | 113 | 31 |
- Disk binds first. Free total 1,580 GB; the new target (>= 400 GB free per host) is met by epyc10 only (46 GB over). Under that floor the fleet admits ZERO new kits today. Routed kit dir 13-42 GB (13 samples, REPLICATION), column 20 GB (1 sample). If delete-all-finished-dirs lifts each host to 700 GB free: (700-400) x 5 / 30 GB = 50 kits in flight (ESTIMATE). OPS-HYGIENE SAYS 739 GB per host is not reachable by cleanup of idle trees alone.
- Memory: 1,079 GB available of 5,035; container RSS sum 3,400 GB over 182 containers (19 GB mean). Peaks: column DRT 41 GB, HEAD clock fixture DRT 84 GB (R9). At 40 GB peak the fleet holds about 110 builds if nothing else runs (ESTIMATE). Jobs queue for memory now on epyc8 and epyc10 (ET02, KV-PVFIX gates, CODEX3-KVPVROW v12-a waited 20+ min: SAYS).
- Threads: 480. Load is 1.2-5x the thread count, so every DRT runs stretched. One column build = 16.5 h median / 28.2 p90 + 4.2 h sign-off (n=12 / n=4, EXTRACTED by REPLICATE from result mtimes, wall time including waits). Stage split of one column: synth-place 1.0 h, CTS 3.9 h, GRT 4.7 h, DRT 6.2 h (NOROUTE, pvfd79e8b6).
- Throughput ceiling (ESTIMATE): 50 kits in flight x 24 h / 25 h per build = 48 builds per day.
- Hosts are NOT the limit for the design links; they are the limit for (a) iteration latency under 5x oversubscription and (b) the volume wave.

## 2. S81: 353 rows by family (EXTRACTED counts and stages from TYPE-STATUS 05:42)
| family | rows | furthest stage today | routed DB exists | closing form proven |
|---|---|---|---|---|
| col_h9_r2 | 60 | signoff 16 (10 hold-only, 4 known-defect, 2 DRC), route 1, grt 12, cts 4, place 3, none 24 | 17 | tiles: BFTILE signed, ET00 signed, ET01 building, spine h9r2 NOT built |
| col_h9_r1 | 60 | signoff 2 (DRC), grt 15, cts 7, place 4, none 32 | 2 | no: not cut into tiles, no spine, no routed pass |
| col_h9_r0 p1-p6 | 60 | signoff 2, route 1, grt 6, cts 7, place 7, none 37 | 3 | no: not cut, 4 spine kinds not built, seam DRC on p2/p3 |
| col_h10_r2 | 12 | signoff 6 (5 known-defect), grt 1, none 5 | 6 | tiles: BFTILE h10_r2 signed 05:51, spine seed routed (merged FAIL 42, repair in DRT), ET01/ET02 building |
| col_h10_r1 / r0_p1 / r0_p4 | 24 | signoff 2, grt 3, cts 7, place 2, none 10 | 2 | no tile form exists (no spine kind, no BFTILE/BFROOT/BFTAIL: SPINE-H10); flat only |
| leaf + kv_leaf | 80 | signoff 2 (DRC), route 1, grt 14, cts 10, place 3, floorplan 7, none 43 | 3 | t74 class only (6 types static); t60 band 10 static; 29 hichain: no design, no owner |
| service svc_hi / svc_lo | 24 | place 11, floorplan 4, none 9 (no wave row past place, no route ever) | 0 | no: t4 TT -347.4 legal placement, -377.9 post-CTS (ESTIMATE, CODEX3-SVCRT); arrival event gate-event2 not ROW-READY |
| DSDV | 20 | signoff 2 (DRC), route 1, grt 1, cts 4, place 9, none 3 | 3 | power: static 18/18 PASS (DSDV-PG); timing: no. pg3 -257.4, pg4 -92.2, baseline -106.5 post-place; NH t1 signed privately TT -37.73 (4.3 ps margin, not in index) |
| serdes | 10 | signoff 3, grt 3, cts 4 | 3 | partly: arm4 rep TT -32.14 / FF +7.88 from a one-off ECO; t13 EXTRACTED TT -136.15 / FF -156.67; kit_oq stopped after 26.5 h at 7 markers |
| misc (eng, bk_sel, gunit) | 3 | signoff 1 (DRC 4), cts 2 | 1 | eng near; bk_sel/gunit power fix static only |
163 of 353 rows have no run at all; 36 are at sign-off stage and none of them counts (EXTRACTED header).

### 2a. Columns, 216 rows: dependency chain
Two paths exist. Tile path (192 abutted names: composition.json lists bftile x1 + etile x4 + one spine per type, COL-TILES) and flat path (16.5 h + 4.2 h per type).
| link | state today | hours per link (evidence) | critical | parallel |
|---|---|---|---|---|
| T1 ETILE ET01-ET04 signed | 4 full flows launched 03:25, ET02 queued for memory | flow 1.9 h (ET00: unit start 20:48 -> signoff.json 22:39, EXTRACTED), then merged + trim + rebuild about 4 h = 6 h (ESTIMATE from ET00 history: 2 rounds) | yes for every type using ET01-04 (all h9_r2: 3 x ET00 + 1 x ET01) | 4 in parallel |
| T2 spine h10r2_n (9 names) | seed routed TT +13.67 / FF +11.0, merged FAIL 42; repair DRT iteration 1 | 3.5 h to routed + extracted (02:04 -> 05:37, EXTRACTED); repair + merged 3-6 h (ESTIMATE) | yes for h10_r2 | yes |
| T3 spines L1 / L2 / L3 (3 names) | L1b in GRT; L2, L3 kits ready, NOT launched | 1 h 53 min to GRT on 9 GB (SPINE-H10); full 4-8 h (ESTIMATE) | yes for 3 names | 3 in parallel |
| T4 spine h9r2 + landing classes for 60 names | NOT built; class cut not done (h10_r2: 12 names needed 4 spine classes and the cl hash did not predict them) | cut + proof: minutes per name, 1 lane-day for 60; builds 4-8 h each, N = 1-8 unknown | YES: longest unknown on h9_r2 | yes after the cut |
| T5 h9_r1 / h9_r0: cut 120 names, BFTILE stage forms, spine kinds h9r1, h9r0a/b1/b2/c + landing classes | nothing cut ("h9_r1, h9_r0_p1/p3/p4/p5/p6 not cut", COL-TILES) | 2 lane-days cut (ESTIMATE) + 6-25 small builds at 4-8 h | YES for 120 rows | yes |
| T6 credit rows: TILE-CONTRACTS + composition lef_sha256 | 2 rows registered (BFTILE h9_r2, ET00); the three Codex signed tiles are private exports in no index (R9 8a) | minutes per row; export through spool to rtx-pro + AGIdock: unowned | yes | - |
| T7 composition rule + type-level proof | NOT written (R9 item 10). Kit wrapper not in the proof; variants sampled one pv per cl group, not every pv; no type-level merged DRC or seam timing of a tile-composed column has ever run; sibling abutted flat records failed merged DRC with 1,624-1,972 markers | 2-4 days to write and run on the first type (ESTIMATE); then about 1-2 h per type x 192 | YES: gates every tile credit | per type |
| F1 flat/gapped representative | pvdc7d4221 placed, WAIT-VISUAL since 02:42, reviewer lane dead; gapped plan r4 unpublished; CODEX3-COLREP full column in DRT iteration 0, 26 interim markers | 20.7 h per type; 0 columns pass on the current plan; abutted form stalls at 123-218 M4 eolKeepOut (9 runs, NOROUTE) | critical for the 24 flat h10 names; fallback for the rest | 24 in parallel = 480 GB disk |
| F2 hold-only ECO (11 rows) | 1 in DRT replay (pv1489a898: 72 HB4, 1,242 abutment nets proven) | ECO route + extraction + merged about 12-24 h (ESTIMATE); merged failed on siblings | no | yes |
Column critical path (ESTIMATE): T7 rule (2-4 d) in parallel with T4/T5 cut + builds (3-6 d) -> credit by about Dec 10 (h10_r2, h9_r2) and Dec 13-16 (h9_r1, h9_r0) IF the composition rule is accepted as sign-off. Without tile credit: 216 x 20.7 h = 4,470 build-hours at unproven yield; at 50 in flight that is 4-9 days after a representative signs, and no representative has signed.

### 2b. Leaf, 80 rows
| class | rows | chain | hours (evidence) | state |
|---|---|---|---|---|
| t74 b0gap class | 6 (t74 t10 t13 t1 t31 t75; t14, t45 refused) | t74 routed sign-off -> generated row kit reproduces -> G0/bind -> 5 builds | t74: original route router 0 but merged FAIL 6 (trim proven) and timing excluded (moved clock sites); restored route DRT iteration 1 at 96. t10 gate B READY 05:31 (EXTRACTED), private kit in kit_rtl. Leaf build: place about 4 h, place->CTS 2.6 h (n=4), CTS->GRT 7.4 h (n=1), route 3.3 h (n=1) = >= 14 h + 4.2 h; congested t11: CTS 20.4 h, DRT 27.7 h (NOROUTE) | no leaf has reached final in wave logs |
| FT band, no growth | 10 | t60 routed pass -> row gate -> 10 builds | t60 regenerated kit in CTS; twin A2R diverged (13,528 markers in the NW corner); t75b band FAILED GRT (30,803) | static only |
| FT band, N growth | 10 | die plan event with neighbour restack: NOT designed | design 2-4 d (ESTIMATE) + event + builds | no design |
| hichain | 29 | register stage in the chain: no design, no proof, no owner (REPLICATION) | design + bench 2-3 d, event 0.5 d, representative 1-2.3 d per attempt, 29 builds 1.5-2.5 d = 7-11 d minimum with <= 2 attempts (ESTIMATE) | NOT STARTED: critical path of S81 |
| other / uncensused | 25 | 6 place+CTS probes launched 03:46 (LEAF-REG), kv_leaf t5 in CTS | probe 6 h each | unknown cause for 17 |
137 non-column rows have 129 distinct names (CLOSE-PROJ): one representative closes one type, not a family.

### 2c. Service, 24 rows
Chain: arrival plan event (gate-event2, started 02:07, G0 + PRE PASS, in bind at 05:55; 3.5-6 h ESTIMATE by its owner) -> adopt -> 3 representatives (lo t3, hi t3, hi t4_att) -> a routed t4 that meets -42 -> family hold lifts by itself for the other 23 (SVC-ARRIVAL).
Blocking fact: no service type has ever passed CTS. t4: -40.37 (ideal clock, placement) became -347.4 at legal placement and -377.9 after CTS (ESTIMATE). That is 9x the gate; the worst class is reset relay / reset tree, the next ROM delivery. No register-stage design is proven (SVC2: "not an isolated edit ... several hours" and not started). Hours per attempt: place 2.4-2.5 h, CTS 6.1-8.5 h more (DSDV-PG measured on the sibling), route unmeasured; >= 20 h per extracted number. Critical: yes. svc_lo has a separate global-placement non-convergence problem with no fix.

### 2d. DSDV 20, serdes 10, misc 3
- DSDV: power is closed statically (18/18), not by any floorplan of the 9 changed types (DSDV-PG: "NOT MEASURED"). Timing is open: three arms post-place -92 / -107 / -257; the 16 endpoints below -42 show only after CTS (8.5 h per CTS, EXTRACTED). One build 18.8 h (n=1) + 4.2 h. NH t1 is signed but uncounted (private export).
- Serdes: closing set for t13 is STATIC: clock rebalance round 2 + 10 multicycle rows + write lockup + about 180 hold pads (SERDES-ECO-STG). Chain: push -> rt promotion -> row gate -> kits -> 24.6 h build (n=1) -> ARM ECO -> 4.2 h. Earliest first serdes sign-off Dec 8-9 (ESTIMATE); 10 rows by Dec 12-14 if the staged form passes once.

### 2e. S81 arithmetic
- Design proof must end by about Dec 18: volume = 161 flat rows (137 + 24 h10) x 2.5 attempts x 25 h = 10,000 job-hours; at 30 kits in flight for S81 that is 14 days; at 50 it is 8.4 days.
- Hichain (29) needs 7-11 days from a start that has not happened; service needs a design that closes 336 ps; h9_r1 / h9_r0 need tiles that are not cut. Three independent links at 20-40 % each (ESTIMATE) already give under 5 %.

## 3. KV: 85 rows by family (EXTRACTED from TYPE-STATUS 05:42)
| family | rows | furthest stage today | routed DB | what it waits on |
|---|---|---|---|---|
| PV (pv 30 + pve 1) | 31 | grt 13, cts 4, place 12, floorplan 1, none 1 | 0 | functional receiver fix; a floorplan that reaches GRT overflow 0 (every arm plateaus at 6,560-8,295; v7 19,426; kv3_pv live at overflow 50,703 / 224,804 route markers) |
| PC (pc 4, pc_v1 19, pc_v3 1) | 24 | grt 1, cts 1, place 9, floorplan 3, none 10 | 0 | closing form: best GRT ESTIMATE -49.0; post-CTS -179.5 / -216.6 / -689 (reset release paths); three patched routes at 65k-166k markers in iteration 0-1; DRT-0255 three times |
| HG | 12 | grt 10, cts 1, place 1 | 0 | hgcol ea + ec hard cores, rank R, HXK re-harden, plan apply; 9 HG/HGI rows have GRT overflow that spreading cannot cure (86 % on zero-capacity cells over cores, NOROUTE) |
| HGI | 11 | grt 7, cts 4 | 0 | as HG; kv3_hgi also fails the powered-macro precheck (MX head2_e0 / head3_e0 unpowered in the BASE plan, PWR-PRECHECK) |
| hub (C, Eo, Wi, Wo) | 4 | grt 1, cts 2, floorplan held 1 | 0 | PV fix E fork needs 192 bits of hub_C egress, 0 free (CODEX3-KVPVROW, EXTRACTED census); hub build 27.3 h (n=1) |
| sys_c | 1 | signoff, KNOWN-DEFECT C-XDIE-ABI-MISMATCH | 1 | pair image / package decision |
| qkd_ahub, qkd_hr_cdc_ch | 2 | ahub merged DRC 47-89 markers; cdc_ch signed without flow tag | 1 | cdc_ch: one sign-off step (4.2 h) |

### 3a. The KV plan-event chain (gates 82 of 85 rows)
| link | state today | hours (evidence) | critical |
|---|---|---|---|
| K1 pick the PV receiver fix | 3 candidates, no decision: CODEX3-KVPVFIX +258,611 flops (RTL sim V 32,768/32,768, E 65,536/65,536), KV-PVALIGN v2 586,752 flops, KV-PVFIX lead-cell form (gates tA2/tB2/tC3 admitted 03:42, no verdict; first round lost to a kill) | decision: 0; found 12-05 19:09, 35 h without a combined bind | YES |
| K2 E fork placement | hub_C egress 0 free of 192 needed: "new or reassigned egress or a different architecture" | design 1-3 d (ESTIMATE) | YES |
| K3 hgcol ea signed | s11d (+3 stations) EXTRACTED TT internal 0.0, all paths -48.97 (5 output ports), FF internal -17.7 / 17 endpoints, router 0; ECO p1 routing | ECO route + extraction 4-8 h, merged + sign-off 4-6 h (ESTIMATE; ec took 2 further ECO rounds) | yes (fixes R) |
| K4 hgcol ec signed | SIGNED privately 04:54 (TT -22.40, FF +0.43, merged PASS); not in index; LEC NOT EQUIVALENT as written on 4 clock pins; must be padded to R = max(ea, ec) (KV-LAG) | re-pad: one ECO or rebuild, 0.5-1.5 d (ESTIMATE) | yes |
| K5 rank compile + HXK | ea +3 over lkf = +4 net; HXK hard cores q0..q3 hardened at 15, need 15 + R: 4 core rebuilds + netlist regen + recompile (pad 166) | 1-2 d (ESTIMATE, no measurement) | YES |
| K6 pair image | package 0 / PHY 6 / CAL_OFS -7 pinned on a branch; passes 360/360 at package 0, ABORTS at -1 and +1: zero tolerance, value DERIVED not measured; compiler-only part on main, content pins not applied | re-pin + linked bench 0.5 d | yes |
| K7 combined row + gate | does not exist. m5 (strip only) ROW-READY, apply HELD. Gate time 10,069 s = 2.8 h (EXTRACTED m5) | script 1 d + 2.8 h per gate run, 1-2 reruns | YES |
| K8 apply + post-bind + QC glue rebuild | - | 0.5 d + one QC rebuild | YES |
Sum K1-K8 (ESTIMATE): 4-6 days if decided today -> plan event Dec 10-12. Not decided today -> day for day.

### 3b. After the event: per-type physical chain
| family | per-attempt hours (evidence) | attempts that fit before a Dec 24 freeze | comment |
|---|---|---|---|
| PV 31 | fp->place 2.9 h, place->CTS 11.9 / 22.3 h (n=17), CTS->GRT 8.8 / 13.4 h (n=9) = 23.6 h median just to SEE GRT overflow; route never completed; + extraction 4.2 h: >= 40 h | 5-6 serial from Dec 12 | netlist grows by 258k-587k flops on a floorplan that already fails GRT; needs a PV re-floor with growth = die plan change touching hg / pc / hub pin faces |
| HG / HGI 23 | place->CTS 5.9 / 21.5 h (n=10), CTS->GRT 18.4 / 27.1 h (n=10), no route in wave logs: >= 35-60 h | 4-6 | first route of the family has not happened; DRT-0255 patch opt-in, image on one host |
| PC 24 | fp->place 2.9 / 3.5 h (n=11); G3-form route running since 12-05 | open | not gated by K1-K8 except pin faces; own closing form unproven; GRT is 2-6x optimistic on KV long hops (ea: GRT -89 vs EXTRACTED -279.7) |
| hub 4 | 27.3 h (n=1) + 4.2 h | 8 | hub_C waits on K2 |
### 3c. KV arithmetic
Event Dec 10-12 -> first PV / HG representatives extracted Dec 13-15 -> second attempt Dec 15-18 -> third Dec 17-21 -> volume 80 rows x 2.5 x 45 h = 9,000 job-hours = 7.5 days at 50 in flight (the whole disk budget) -> Dec 25-29 -> sign-off + fix-ups. Zero slack with the event on Dec 10, two-attempt convergence on PV, and the fleet given to KV alone. PV has not converged in more than 10 parallel arms. ESTIMATE chance all 85 signed by Dec 31: under 3 %.
Also not in the type count: no as-bound datapath co-simulation exists (4089.4 tok/s is a compiled number); parent hold NOT TIMED on 80 of 81 KV records; 0 dies have a die GRT or die STA.

## 4. Four-tier projection for Dec 31 (ESTIMATE; rows of the unsigned 353 / 85 that reach the tier)
| die | case | routed | routed + DRC 0 | routed + timing | signed off |
|---|---|---|---|---|---|
| S81 (353) | today (rows at sign-off stage) | 36 | 24 | 9 | 0 |
| S81 | with confidence (>= 70 %) | 130 | 100 | 70 | 57 |
| S81 | median | 230 | 205 | 185 | 170 |
| S81 | stretch (about 25 %) | 300 | 280 | 265 | 255 |
| KV (85) | today | 1 | 1 | 1 | 0 |
| KV | with confidence | 8 | 6 | 3 | 2 |
| KV | median | 35 | 28 | 20 | 18 |
| KV | stretch | 55 | 45 | 35 | 30 |
"Today" row is my tally of TYPE-STATUS 05:42 by cause class (EXTRACTED): S81 36 rows at sign-off stage = DRC 12, hold 11, known-defect 9, setup 4; DRC 0 = the 24 that are not DRC; timing passing = the 9 known-defect records (held, not counted). 4 more are in route. KV: sys_c only (known defect). Signed-off by family, confident / stretch: h9_r2 40/60, h10_r2 6/12, h9_r1 0/60, h9_r0 0/50, h10 flat 0/12, leaf 4/26, serdes 2/8, service 0/8, DSDV 4/16, misc 1/3 = 57 / 255. KV: qkd_hr_cdc_ch + sys_c confident; stretch adds HG/HGI 23, hub 3, PC 2. PV: 0 in every case but full closure.
The column numbers assume the tile credit is accepted as signed off under a written composition rule; without it subtract 46 (confident) and about 180 (stretch).

## 5. Day by day (ESTIMATE). M = what must have happened by that day for FULL closure; counts = median cumulative new signed rows
| day | S81 must (M) | S81 median | KV must (M) | KV median |
|---|---|---|---|---|
| Dec 6 | ET01-04 signed; composition rule owner named; hichain design lane started; disk >= 400 GB per host | 0 | PV fix picked; E fork owner; ea p1 extracted | 0 |
| Dec 7 | NH t1 + 3 Codex tiles in the index; spine h10r2_n + L1-L3 signed; gate-event2 adopted; serdes STG on rt | 1 | ea signed; R fixed; HXK rebuilds launched | 0 |
| Dec 8 | h9_r2 spine classes cut, builds launched; t74 + t10 signed; svc representatives placed | 2 | combined row script; pair re-pin | 1 |
| Dec 9 | composition rule proven on one h10_r2 type; h9_r1 / h9_r0 cut done | 4 | combined gate PASS; linked bench PASS | 1 |
| Dec 10 | h10_r2 12 credited; first serdes signed; hichain bench PASS | 8 | APPLY + post-bind green; QC glue rebuilt | 1 |
| Dec 11 | h9_r2 60 credited; svc t4 routed pass; DSDV timing representative extracted | 10 | PV re-floor row gated; PV / HG / hub representatives launched | 1 |
| Dec 12 | FT-band growth event applied; hichain event applied | 14 | PC representative extracted pass | 2 |
| Dec 13 | h9_r1 tiles signed | 30 | first PV GRT overflow 0 | 2 |
| Dec 14 | h9_r0 tiles signed; flat h10 representative signed; hichain representative routed | 50 | first HG routed | 2 |
| Dec 15 | all 192 tile credits in; leaf / svc / DSDV family holds lifted | 66 | first PV routed + extracted | 3 |
| Dec 16 | volume wave 1 launched: 161 flat rows | 72 | PV second attempt launched if needed | 3 |
| Dec 17 | | 76 | HG / HGI representative signed | 3 |
| Dec 18 | LAST day a representative may still be unproven | 80 | PV representative signed; volume launched (80 rows) | 4 |
| Dec 19 | wave 1 routed | 84 | | 5 |
| Dec 20 | wave 1 sign-off; failures regrouped | 90 | | 6 |
| Dec 21 | wave 2 (failures) launched | 100 | volume routed (p50) | 7 |
| Dec 22 | | 110 | volume sign-off; failures regrouped | 8 |
| Dec 23 | | 120 | wave 2 launched | 9 |
| Dec 24 | wave 2 sign-off | 128 | | 10 |
| Dec 25 | wave 3 (ECO only) | 134 | | 11 |
| Dec 26 | | 140 | wave 2 sign-off | 12 |
| Dec 27 | | 146 | ECO-only wave | 13 |
| Dec 28 | last full build may start (20.7 h + sign-off + export) | 152 | last full build may start (45 h) on Dec 27 | 14 |
| Dec 29 | | 158 | | 15 |
| Dec 30 | last ECO sign-off | 164 | last ECO sign-off | 17 |
| Dec 31 | 353 | 170 | 85 | 18 |
Any M slipping by one day before Dec 18 moves full closure out by at least one day; there is no float.

## 6. What would have to be true, and what is impossible
S81 full closure needs ALL of: (1) tile composition accepted as sign-off, rule written and run by Dec 9; (2) 180 h9 names cut, every spine / BFTILE kind signed by Dec 14; (3) a hichain design that passes on the first or second routed attempt, started today; (4) service t4 from -378 ps to >= -42 ps by Dec 11; (5) DSDV timing arm proven by Dec 11; (6) 30-50 S81 kits in flight Dec 16-28 = disk >= 400 GB floor + 900-1,500 GB working room on the fleet (today: 0 GB above the floor on four hosts); (7) first-pass yield >= 40 % in the volume wave (measured on the current plan: 19-23 passing of 57 routed, and 57 routed of 467 rows).
KV full closure needs ALL of: (1) PV fix + E fork decided today; (2) plan event by Dec 10; (3) a PV re-floor that reaches GRT overflow 0 within two attempts with a larger netlist; (4) first-ever clean routes of HG, HGI, PC and hub families within two attempts each; (5) the fleet's whole disk budget for KV from Dec 18.
Impossible in arithmetic: (a) S81 columns by flat builds alone on this fleet together with KV volume: 216 x 2.5 x 20.7 h + S81 flat 10,000 h + KV 9,000 h = 30,000 job-hours = 25 days at 50 in flight, starting today with no proven representative; (b) KV with the plan event later than about Dec 14: event + 40 h x 2 attempts + 7.5 d volume + sign-off passes Dec 31; (c) any die-level definition (die GRT / die STA / parent hold): never run on any die, run time unknown, inputs incomplete.
Not impossible, but excluded at the 97 % level: everything else in "full closure", because of the joint probability in section 0.

## 7. Single changes that move the date most (largest first, ESTIMATE)
1. S81: rule that a tile-composed column is signed off when every tile is signed with contract + LEF match and one composition check per type passes. Moves 192 rows (54 % of S81) from 4,000+ build-hours to about 30 small builds: S81 median Dec 31 count 170 instead of about 45.
2. KV: decide the PV fix and the E fork TODAY, in one combined event with rank R and the package-0 pair image. Each day of delay is one day on all 82 rows. Nothing else on KV matters until this exists.
3. Use the 12-03 owner allowance (lower rate / multicycle) as a plan row for service (24), leaf hichain (29) and PC (24) instead of new register-stage RTL: turns three design links of days into SDC rows + one bench each. Not verified by anyone; needs the uarch model check.
4. Stop duplicates and give the freed threads to representatives: three ea arms, three spine / two BFT10 builds, 5 PV lanes, t46 routes at 275k-293k markers, CODEX2 probes on a PV netlist that will change (R9 items 4, 6, 10). Load 485 on 96 threads means each proof attempt takes 2-5x its unloaded time.
5. Hosts: +5 hosts change nothing before about Dec 16; in the volume phase they halve it (8-13 days -> 4-7). Disk is the same lever cheaper: 700 GB free per host instead of 250-450 doubles kits in flight.
6. Scope: report KV at tier "routed + timing" per family on the post-event netlist and leave PV out of the Dec 31 claim; report S81 without service + hichain (53 rows). Then S81 300 of 353 and KV HG/HGI/hub/PC partial are reachable at the stretch level.
7. Replication by family helps columns only (216 rows = 26 classes, and tiles do better than that). 137 non-column S81 rows have 129 names; KV 85 rows = 58 base names: little to inherit.

## 8. Not checked
No DB opened; stage hours are the lanes' and REPLICATE's measurements; the "today" tier row is CLOSE-PROJ / NOROUTE arithmetic, not a fresh scan; h9 spine class count, composition-check run time, HXK rebuild time, PV re-floor feasibility and every probability are ESTIMATES with no measurement behind them. "PV mechanism C" is named in my brief; I found no post using that name and did not use it. Tile credit for h9_r2 assumes spine h9r2 can be generated like h10r2 (COL-SPINE2 derived h10r2 from the h9r2 floorplan); no h9 spine build exists in any post.
