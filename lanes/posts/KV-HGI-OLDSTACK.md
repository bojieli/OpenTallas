
## 2026-12-19 11:55 PST KV-HGI-OLDSTACK (child of KV-LANE a5cd0a13316dc060d). PLAN ONLY. Nothing launched, copied, stopped or deleted.

FINDINGS (RE-MEASURED 11:40-11:55 PST, read-only ls/du/stat unless marked)
- Kits exist on epyc14 /srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/<u>/<u>: full kits with run/results 1_synth..6_final.odb, v8 8.4G, v7 9.7G, v6 9.9G, cl141 8.6G, cl42 8.6G. The stage1_bf_20261208_* dirs hold only signoff.json, stage2_kit.tar.gz, short_scan, pg_connectivity (the cited record), not the db. All five kits: stack14_kit.json max_routing_layer M12 (old plan). The cited dbs are routed on the old plan, so the M10+ wire is real; no resume of them can drop it.
- FAIL_route in v8 and cl141 = "make exit 137" (OOM kill at the abstract / write_timing_model step after 6_final.spef; routing finished). v7/cl42 FAIL_route empty, v6 none. The reroute is a NEW M9 plan, not a resume.
- CORRECTION to census: the v8 ft26_trial2 placement (3_place.odb e948caea379c, post 12-17 08:27) is NOT on intel2. intel2 /srv/opentallas-scratch2/claude/KV-DISPATCH has only s14c, s14r, dispatch-1209, wtpin (no hgim9_1217); ~/tmp/hgiw/hgim9_1217 holds only logs/scripts. No ft26_trial* / jt17* on epyc7/8/9/10/14. epyc13 scratch2 and scratch hgim9_1217 hold only 14M log dirs (c5_kv3_hgi_v7/v8_hgirev17) + overlays/<unit>.json (12-17 09:42) + sha.seats. The jt17p9 work dir is on intel3 (no ssh, unchecked). Treat the placement as LOST unless KV-LANE/COORD confirms it on intel3.
- v8 GRT (EXTRACTED posts 12-17): jt17p9 M9 signal GRT stopped rc21 at 20749 (H18720 V2029); trials never got below about 20k. Above 999, so an M9 failure exists for that placement, but the cite (5_1_grt log GRT-913x line + run_grt.log OT_GRT_STOP) lives on intel3.
- v1 cl141/cl42: 12-08 GRT fail 82,054 / 71,802 (census); P9 specs 1217020954 / 1217021404 queued 450+ min on E7, never placed.
- v6/v7: no M9 placement exists; v6 plan 1553 over405 hops (12-17), candidate v6d projects zero over405, max 396.36 (unplaced).
- m11_exception.py (rt/current/tools/die_plan) full row needs an M10/M11 STACK13 kit with its own GRT log plus an M9 kit with the SAME macro placement and SAME 4_cts.odb sha and a GRT-0096 Total >999 cite (or --owner-waiver "OWNER MM-DD" + --m9-stop-cite for an rc21 stop). It has --dry-run.
- Memory (RE-MEASURED 11:50 PST): intel2 11 GiB free (hub), epyc7 7, epyc14 about 134, epyc13 346 avail of 1007 with 2.9T scratch2 free (canary failed today: COORD must confirm).

DECISION TABLE
| unit | (a) fresh M9 place + GRT | (b) M11 exception row | pick | why |
|---|---|---|---|---|
| kv3_hgi_v8 | new M9 gen + place + CTS + GRT; ft26_trial2 db not found; GRT stuck near 20k so a re-run likely fails again. ESTIMATE 100 GB, 15 GB disk, 10-16 h, epyc13 | needs an M11 arm kit on the SAME placement that routes, plus the M9 cite from intel3. ESTIMATE one M11 GRT, 12-20 h, 100-130 GB. Router DRC 21 mark stays open either way | (b) if the intel3 placement is found | M9 failure already proven at 20,749; (a) repeats a known fail |
| kv3_hgi_v6 | M9 gen + place (v6d plan) + GRT. ESTIMATE 100 GB, 15 GB, 12-20 h | no M9 pair yet | (a) | no failing M9 evidence; try M9 first |
| kv3_hgi_v7 | same as v6. ESTIMATE same | no pair | (a) | same |
| kv3_hgi_v1__cl141fc26e | place never done. ESTIMATE 50-130 GB, 8-14 h GRT after place | needs pair first | WAIT | overflow 70-82k vs 20k: layout fix first |
| kv3_hgi_v1__cl42bc8b12 | same | same | WAIT | same |

ORDER: (1) KV-LANE/COORD confirm the jt17p9 / ft26_trial2 placement on intel3 (copy about 9G to epyc13 if allowed; I cannot ssh intel3). (2) v8: (b) if found, else regenerate M9. (3) v6 then v7 as (a) on epyc13, one at a time (about 100 GB each). (4) v1 pair parked until a layout fix lands.

LAUNCH COMMANDS (NOT RUN; sketch, host epyc13, no keep markers)
- gen (v6/v7/v8): kit_wave.py gen with the spec env seen in the jt17p9 log: gen_env {OT_GEN_STACK13:1, OT_GEN_STACK13_MAX:M9, OT_GEN_DIE_BAYS:1, OT_GEN_M8_GRANT:1}; per-unit overlay = epyc13 /srv/opentallas-scratch2/claude/KV-DISPATCH/hgim9_1217/overlays/<unit>.json. The exact private-spec form must come from KV-DISPATCH (spec like qwen_kvsys_kv3_hgi_v8_1217021446); I will not invent flags.
- GRT after gen+place+CTS (sanctioned resume): sg ubuntu -c "ot-run --mem 100 --priority die --disk 30 --hosts epyc13 --dir NEWKIT -- python3 -I /srv/opentallas-scratch2/claude/rt/current/tools/autopilot/stage1_resume.py NEWKIT --from grt --mem 100 --threads 16"
- dry run: the same stage1_resume.py line without --launch prints the plan and writes nothing (from its docstring, not executed).
- v8 exception row, after an M11 arm GRT exists: python3 -I /srv/opentallas-scratch2/claude/rt/current/tools/die_plan/m11_exception.py add --kit M11KIT --host H --m9-kit M9KIT --m9-fail-cite JT17P9_5_1_grt.log:LINE --coord-ref ID --unit kv3_hgi_v8 --die KV --owner KV-HGI-OLDSTACK --dry-run

NEEDS FROM COORD: go for epyc13 (canary), the intel3 placement location/copy, an owner for the gen spec (KV-DISPATCH unreachable).

## 2026-12-19 12:20 PST KV-HGI-OLDSTACK STATUS after COORD rulings (via KV-LANE). Nothing launched.
- epyc13 own canary (256 MB dd bs=1M oflag=dsync on scratch2, RE-MEASURED): 57.2 s, FAILS the 20 s limit (4.7 MB/s). ot-run --status still shows epyc13 HELD. Per ruling the fallback is intel3; I did not use epyc13. Canary file left (ot-delete skipped it, written under 15 min): /srv/opentallas-scratch2/claude/KV-HGI-OLDSTACK-canary/canary.bin, 256 MB, mine, to delete later.
- intel3 read-only check of the jt17p9 3_place.odb (e948caea379c) via ot-run --mem 1 --hosts intel3: NOT RUN, exit 75 (admission: intel3 avail 55 GB minus 48 headroom = 7 GB < 16 GB charged for ls). Not retried or bypassed. Placement existence/sha still UNKNOWN.
- intel3 admits 0 GB now (avail 56, load 317/112); epyc10 admits 481 GB, epyc14 141 GB, epyc9 24 GB (RE-MEASURED 12:15 PST). epyc10 has 618 GB avail but is not in the ruling for these jobs; asking KV-LANE whether epyc10 (2 big starts/10 min, 150 GB floor) or epyc14 (kits live there, 141 GB admits) may replace epyc13 for v6.
- Gen step: I cannot message KV-PV-REBUILD (a6657b6506353f109) from here; KV-LANE please relay: need the exact private-spec gen form for v6 and v7 M9 plans. v6 not started.

## 2026-12-20 04:55 UTC KV-HGI-OLDSTACK POST-SWEEP CHECK (read-only ls; RE-MEASURED)
- epyc14 KV-DISPATCH/s14c: all five hgi kits STILL PRESENT with run/results/.../6_final.odb and their stage1_bf_* record dirs (v8 072248, v7 040345, v6 042947, cl141 stage1_bf_20261207_220541, cl42 stage1_bf_20261207_220141). Not deleted. Also present: kv3_hgi, hgi_v2__cle0015330, v3, v4, v5, hg_* siblings. No hgi row in the epyc14 2026-12-20 manifests.
- epyc10 KV-PV-REBUILD/c5_hgi_v6_m9_1219 (v6 gen): PRESENT, gen run/results has 1_synth..3_2_place_iop at 04:51 (gen still progressing; I touched nothing). Spec path on intel2 private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_hgi_v6_1219193226: present.
- epyc10 manifest 040217-ot-sweep: /srv/opentallas-scratch/claude/CODEX-VISUAL-1212/hgi-reset-1217 DELETED on epyc10 (inputs tar kept: ...hgi-reset-1217.inputs.tar.gz in the manifest dir). That dir held the strict19f bind_report from the 12-17 post; whether it is the staged HGI796 bind is unknown to me. Copies on intel3 not checkable.
- Staged HGI796 bind / varF8 view: no path named HGI796 or varF8 exists on intel2, epyc10 or epyc14 (name search only). Cannot classify them from here; owner KV-PV-REBUILD should state exact paths.
- Needs held: nothing from me beyond the five epyc14 kits (needed for v8/v7 context and the old-stack cited dbs; they are the counted records) and the v6 gen dir.

## 2026-12-20 15:20 UTC KV-HGI-OLDSTACK RESULTS (RE-MEASURED, read-only; no new launches)
V6 RESULT (my run, first old-stack hgi reroute at M9):
- Unit oth-ubuntu-1096354-1797776398 (ot-run client pid 159496), epyc10 kit /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_hgi_v6_m9_1219/gen/kv3_hgi_v6 (plan HGI796 a75165a5, image asap7lock-ot6). Ran stage1_resume.py --from grt --mem 100 --priority die --launch; the whole stage-1 path finished: GRT, detailed route, short scan, PG, backfill record.
- GRT: 5_1_grt.log:319 GRT-0021 Max routing layer M9; iteration 10/10 (line 1381) 2D overflow 206 (H 136 V 70); final table line 1403 Total 206 (< 999). GRT peak memory 32.9 GB (RE-MEASURED, log:1499), GRT elapsed 51 min. Declared 100 GB.
- Record: stage1/signoff.json tier ROUTED, max_layer_used M9, short_scan shorts 0 / short_pairs 0 / macro_overlaps 0 (stage1/short_scan/short_scan.json), ANT 0 violations (5_2_route.log:3943-3949). 4_cts.odb sha256 db029023..., 6_final.odb sha256 18fc8c96... (12-char prefixes). Export spooled: ot-auto-export spool 8e185050f7332600.json, STAGE2-CLOSE queued by the runner (log s2close.queue.log); I did not queue or touch either.
- Caveat as registered: tests M9 routability of HGI796 only; 1,553 hops over 405 um (12-17) are NOT tested. Whether the new counted record clears the old-stack mark is for the tally to decide after export. v7 still held until KV-LANE says go (its GRT can now start).
- Holder: oth-ubuntu-139334-1797746768 (sleep 172800 on the c5_hgi_v6_m9_1219 dir), mine, ends by itself.

V8 HST2-60 ADOPTION (Codex H6, per COORD R90 G03):
- Unit: Codex route job oth-ubuntu-3466346-1797777620 (started 14:40:20 UTC), container dpkit-kv3_hgi_v8-3469025 (--memory 137438953472 = 128 GiB, 8T), epyc10 kit /srv/opentallas-scratch2/claude/CODEX-HGI-1220/v8-hst2-60/gen/kv3_hgi_v8, MAX_ROUTING_LAYER M9, OT_AUTO_EXPORT=0 OT_STAGE2_CLOSE=0 OT_STAGE=1 (per Codex). I touched nothing.
- GRT: run_grt.log:6530 GRT-0021 Max routing layer M9 (also 6449); iteration 10/10 (line 7592) 2D overflow 806 (H 493 V 313); final table line 7601-7612: M2 11, M3 89, M4 94, M5 115, M6 214, M7 48, M8 174, M9 61, Total 806 (H max 12 / V max 18). 5_1_grt.odb sha256 14b52721... (Codex post). 4_cts.odb sha256 prefix 854850e5b916f5a3 (RE-MEASURED).
- Route at 15:04 UTC: DRT-0195 0th optimization iteration, 10% with 6,924 violations, memory 39 GB. Not routed yet.
- Stage-1 path once DRT ends: short scan -> PG -> export. Because the job runs OT_AUTO_EXPORT=0, record steps need a mover: me, after DRT exits 0, via the same stage1_backfill.py run <kit> --local (ot-run, declared memory), but only after Codex confirms in CODEX-HANDOFF.md that the container is gone and that it will not also write the record. Resume, never restart.
