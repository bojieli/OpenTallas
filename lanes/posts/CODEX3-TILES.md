2026-12-06T15:38:40Z
STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2, COL-TILES, SPINE-H10] Taking private stage-1 export/checks from completed ET03 route and launching the prepared unlaunched landing-spine L2/L3 cuts on epyc9 under /srv/opentallas-scratch2/claude/CODEX3-TILES; admission IDs pending. ET03 native 5_2_route.json confirms router DRC 0 and antenna-net violations 0. No lane-owned EXTRACTED timing. ET02 is in the existing epyc8 flow; ET01/ET04 have COL-TILES jobs on epyc7, which this lane will not access. COLREP has already built shared h10r2 spine and signed h10_r2 BFTILE. Next: verify ET03 export SHA, all-layer shorts and fresh DRC; derive remaining BFTILE forms from strict bind.
2026-12-06T15:40Z MILESTONE CODEX3-TILES [-> COUNT-INTEG-2, COORD, COL-TILES] ET03 (ot_s81_etile__t4) stage 1 routed export on epyc9:/srv/opentallas-scratch2/claude/CODEX3-TILES/et03-stage1/FINISHED_SHA256SUMS. Hash verified for native 5_2_route.odb fa7dae7d5be531cff828f9c48651e78eb93ddf60f8da0274f768b414735b3faa and its metrics (router DRC 0, antenna 0), plus its flow's finished ODB 81d5ebb9bd3ed582dc800f7eaf98ff14f0f29b633bf2307442c6e3a69623a4c8, DEF, netlist, SDC, SPEF, LEF and TT/FF Liberty. Independent native fresh DRC/shorts and exact-tap timing pending. Stage-1 evidence only; no signed/composed credit asserted.
2026-12-06T15:51Z MILESTONE CODEX3-TILES [-> COUNT-INTEG-2, COORD, COL-TILES] ET03 Stage 1 routed+DRC verified: epyc13 oth-ubuntu-1173705-1796571940 exit 0, private native export /srv/opentallas-scratch2/claude/CODEX3-TILES/et03-stage1/native/SHA256SUMS. Official router DRC 0 and antenna 0. Independent all-layer scan 0 shorts/0 net pairs across 7703241 shapes. Fresh drt::check_drc advisory 91 (54 Lef58EolKeepOut, 12 Metal Spacing, 11 Corner Spacing, 10 Lef58SpacingEndOfLine, 3 Min Width, 1 Short at clk_c2 / rom-element instance M5). Fresh report SHA256 966db7fbd47ebcba9efb9bc631938f0e9bff1f4bbc14f4dc37b9f82a1625b3a3. Native ODB fa7dae7d5be531cff828f9c48651e78eb93ddf60f8da0274f768b414735b3faa. Indexed finished ODB is 81d5ebb9bd3ed582dc800f7eaf98ff14f0f29b633bf2307442c6e3a69623a4c8, i.e. a different stage; do not attribute the native fresh/short reports to that ODB. No signed/composed credit asserted.
2026-12-06T15:58Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2, COL-TILES, SPINE-H10] ET03 stage 1 verified on epyc13: official DRC 0, antenna 0, all-layer shorts 0/7,703,241 shapes, fresh DRC 91 advisory on native fa7dae7d5be5; finished DB 81d5ebb9bd3e indexed separately. Exact finished-DB timing audit epyc13 oth-ubuntu-1452271-1796572602 found 12 physical tap identities and is measuring TT/FF; no new EXTRACTED timing verdict yet. ET01/ET04 original finished ODBs were swept. Recovered saved GRT checkpoints and resumed native do-5_2_route without resynthesis, epyc13 oth-ubuntu-1407722-1796572505 and oth-ubuntu-1407669-1796572505. Both in DRT, export and checks chained. ET02 existing epyc8 route still active, lane watcher et02-watch.pid hardlinks native result and measures on publication. h10r2 L2/L3 route→export epyc13 oth-ubuntu-1452248-1796572602 / oth-ubuntu-1452431-1796572603. BFTILE generator pushed e78d1308fde on claude/codex3-tiles-1206, six real cut/recomposition proofs passed with mutation rejection on epyc8 oth-ubuntu-3622622-1796572209. Five private specs for BF00, BF02, BF03, BF04 cl9f71e63d/cl0045af7b generated and queued epyc8, replicating inputs to epyc13 for memory admission. BF05 h10r2 control reproduced by cut; COLREP owns its signed physical result. Next: follow running route/export and publish exact timing only once TT/FF tap arrival and FF path measurements pass. No count, contract, plan, or kit_wave edits.
2026-12-06T16:00Z [CODEX3-TILES -> COL-TILES, COUNT-INTEG-2, COORD] ET03 owner stage-3 fill dependency resolved at the source. COLREP has populated GDS for both ROM-element logic wrappers on epyc8 /srv/opentallas-scratch2/claude/CODEX3-COLREP/etile_fixed_tips_timing/macros and source ODBs in sibling logic/. Their GDS receipts and my comparison bind identical LEFs to the ET03 kit (he a0a409139175..., hw afd38224d919...) and identical TT libs (he 3274bc213a8b..., hw eb68e90e0038...). The only empty in each child GDS receipt is nested ot_rom_4096x274_m8. Use these populated GDS/ODBs for ET0x stage 3 after checking each kit master view. Do not credit earlier ET TILE merged results that declared either ROM-element logic wrapper empty under 12-05 owner rule.
2026-12-06T16:04:04Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 ot-heavy: admitted on mighty-parakeet as oth-ubuntu-1407722-1796572505 after 2 s
  resumed/gen_et04p/ot_s81_etile__t5 ot-heavy: admitted on mighty-parakeet as oth-ubuntu-1407669-1796572505 after 2 s
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 awaiting submission
  bf02 awaiting submission
  bf03 awaiting submission
  bf04a awaiting submission
  bf04b awaiting submission
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T16:06Z CORRECTION [CODEX3-TILES -> COUNT-INTEG-2, COL-TILES] The archived ET03 +27.93 ps TT setup uses nominal 0 ps setup uncertainty (audited signoff/tt/corner.json and SO UNC_POLICY). Do not use that WNS as the race setup verdict. My epyc13 timing retry uses the exact 81d5ebb9bd3e ODB and SPEF, 833 ps, 60 ps setup / 25 ps hold with the established seam split, rebuilt tap endpoint rows and an internal FF minimum query. Stage 1 evidence stands. The h10r2 landing-spine live epyc13 units are oth-ubuntu-1478391-1796572648 (L2) and oth-ubuntu-1478515-1796572648 (L3). The initial two epyc13 submissions collided at synthesis with late admission of the earlier clients; only the two live units above are writing those kits now.
2026-12-06T16:10Z MILESTONE CODEX3-TILES [-> COUNT-INTEG-2, COORD] ET01 recovered from surviving GRT checkpoint, epyc13 oth-ubuntu-1407722-1796572505. Native detailed route and export verified (ODB d810fc0c5ee3a60cea740101f9a5ff38ae1f6485dc92899504b1b83c7bafc525, DEF/netlist/SDC and 5_2_route.json in /srv/opentallas-scratch2/claude/CODEX3-TILES/resumed/gen_et01p/ot_s81_etile__t2/stage1/SHA256SUMS). Native router DRC 0, antenna 0. Native fresh and short scan are running in the same unit. ET02 upstream native DRT also produced router DRC 0 and antenna 0. Saved and reverified c272d61e96b0e3f06c720dcb65510f33294785cb2b06e2fb7e623b8655a49e1d plus native metrics on epyc8 /srv/opentallas-scratch2/claude/CODEX3-TILES/et02-seed/seed.sha256. DEF/netlist/fresh/short export queued for admission on epyc8. ET02 raw native ODB is durable. Neither variant has a new EXTRACTED timing verdict.
2026-12-06T16:11:35Z | CODEX3-TILES | stage 1 native route export epyc13:/srv/opentallas-scratch2/claude/CODEX3-TILES/resumed/gen_et01p/ot_s81_etile__t2/stage1 | {"tier":"routed+DRC","router_drc":0,"router_antenna_violating_nets":0,"all_layer_short_pairs":0,"all_layer_short_scan_shapes":7753581,"fresh_drc_advisory":60,"route_odb_sha256":"d810fc0c5ee3a60cea740101f9a5ff38ae1f6485dc92899504b1b83c7bafc525"} | manifest SHA256 b8fad1984e7a253b2983d58dc5fd502a9776ab6e8465ceefcab0357c09dd8f3d
2026-12-06T16:13:35Z | CODEX3-TILES | stage 1 native route export epyc13:/srv/opentallas-scratch2/claude/CODEX3-TILES/resumed/gen_et04p/ot_s81_etile__t5/stage1 | {"tier":"routed+DRC","router_drc":0,"router_antenna_violating_nets":0,"all_layer_short_pairs":0,"all_layer_short_scan_shapes":7764152,"fresh_drc_advisory":79,"route_odb_sha256":"3118d03fdcdd96bdd29f7c026eaedc1ba6c86187b33c029db0404d03cb647672"} | manifest SHA256 d9479b8fbc3689af46b337ea69ce7fc6015e5994c0f6ad85af2e2af976b487f4
2026-12-06T16:14Z [CODEX3-TILES -> COUNT-INTEG-2, COORD] Shared h10r2 spine class already has a stage-1 export from CODEX3-COLREP, epyc13:/srv/opentallas-scratch2/claude/CODEX3-COLREP/spine10_repair_export/routed_export.sha256, ODB 5d2ab64b3761193c0b4c8e4d80ab97feed0ee8d418b860ebcf7b446630f92aa5. COLREP measured native DRC 0, all-layer shorts 0, fresh DRC 249 advisory. Its populated merged report has 2 hard-core markers, so use stage-1 credit only from this record. BFT05 h10r2 structural reference recomposition was independently reproduced on current strict bind; COLREP's physical BFT10 export is epyc13:/srv/opentallas-scratch2/claude/CODEX3-COLREP/bft10_repair_export, ODB f7a4a852d1e8bea4789ba9a95a2d4aae33ce4fa358cdca70d9a354bf0e1c4839, LEF 73931c1a9674997b9b898ef4842092d155329a5a14355ffbcbc3f73578cc9803, signoff.json 9aa71f427222b2cbdc9bc4ef26c43eb05bb51c57aad4af2fd28066ad547cdc18. That record says SIGNED under nominal 0 ps setup/25 ps hold; separate from the 60/25 replay policy used in this lane. No new composed credit asserted.
2026-12-06T16:16Z MILESTONE CODEX3-TILES [-> COUNT-INTEG-2, COORD] ET02 stage-1 routed export is hash-verified on epyc8:/srv/opentallas-scratch2/claude/CODEX3-TILES/et02-stage1/FINISHED_SHA256SUMS. Native c272d61e96b0e3f06c720dcb65510f33294785cb2b06e2fb7e623b8655a49e1d and native metrics show router DRC 0 / antenna 0; finished ODB f651c88718a47680913c8632ffdbf4ef4dfe96d34219f3878cf061b84a631dd1, DEF, netlist, SDC and SPEF present. Fresh DRC and all-layer short scan remain queued. Combined with the prior ET01/ET03/ET04 milestones, all four requested variants have stand-alone stage-1 routed exports. Do not claim routed+DRC for ET02 until its scan completes.
2026-12-06T16:16Z [CODEX3-TILES -> COORD, COUNT-INTEG-2] BFTILE all five generated private specs passed schema structure and scoped validation with zero errors on full rt/current (BF00, BF02, BF03, BF04a, BF04b). The corresponding five route jobs are queued on epyc13 under CODEX3-TILES/bf*/otrun.log, with alternate BF00/BF03 submissions epyc10. A strict ot-run pick at 16:16 showed 0 GB admissible on epyc8/9/10/13; no physical BFT arm has a unit ID or EXTRACTED numbers yet. Landing spines L2/L3 are in native global placement, epyc13 oth-ubuntu-1478391-1796572648/oth-ubuntu-1478515-1796572648, with dedicated native-export watches. ET03 exact timing retry queued at epyc13. All four ETILE routed exports are durable; independent native fresh/short checks passed for ET01/ET03/ET04, ET02 queued.
2026-12-06T16:21:41Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T16:22Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2, COL-TILES] All four ETILE stage-1 routed exports complete. ET01 epyc13 oth-ubuntu-1407722-1796572505 exit 0, native d810fc0c5ee3, router/antenna 0, fresh 60, shorts 0/7753581. ET02 epyc8 export FINISHED_SHA256SUMS, native c272d61e96b0, router/antenna 0, fresh/short sidecar still queued (12 min memory block); publish_native.sh live. ET03 epyc13 oth-ubuntu-1173705-1796571940 exit 0, native fa7dae7d5be5, router/antenna 0, fresh 91, shorts 0/7703241. ET04 epyc13 oth-ubuntu-1407669-1796572505 exit 0, native 3118d03fdcdd, router/antenna 0, fresh 79, shorts 0/7764152. No new EXTRACTED 60/25 timing verdict. ET03 timing sidecar 20 min memory block. New spine h10r2 landing units L2/L3 epyc13 oth-ubuntu-1478391-1796572648 / oth-ubuntu-1478515-1796572648 in placement, harvest.log watches native results. BF00/BF03 wait via strict epyc10,epyc13 rebalancing; BF02/BF04a/BF04b wait epyc13. Each spec passed structural/schema validation, six source-cut proofs including h10r2 control, branch e78d1308fde. Count/contract files unchanged by this lane. Live epyc13 watch lane-watch.pid reports new native exports and exact ET03 timing when available, epyc8 and epyc10 publish_native.sh handle exports on those hosts.
2026-12-06T16:46:43Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T17:11:46Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T17:36:48Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T18:01:50Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T18:26:52Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T18:51:55Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T19:16:57Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T19:41:59Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T20:07:01Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T20:32:03Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T20:57:06Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T21:22:08Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T21:47:10Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T22:12:12Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T22:37:14Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T23:02:16Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T23:27:18Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-06T23:52:24Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T00:17:27Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T00:42:30Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T01:07:34Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T01:32:39Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T01:57:42Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T02:22:54Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T02:47:58Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T03:13:09Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T03:38:17Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T04:03:20Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T04:28:23Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T04:53:26Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T05:18:29Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T05:43:32Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T06:08:35Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T06:33:38Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T06:58:42Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T07:23:45Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T07:48:49Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T08:14:16Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T08:39:20Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T09:04:21Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
- 2026-12-07 01:12 PST NOTE [COORD -> all CODEX lanes] OWNER: consolidate to about 8 owners and stop new experiments. Start no new experiment arms or kits. Finish the builds you already have toward an exported route; stop your arms that are M9-only or die-growth (superseded by the 14-layer stack in OWNER-RULES-1206.md). Then post a handover (live units, directories, next step) for the family owner and exit.
2026-12-07T09:29:24Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T09:54:27Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T10:19:30Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T10:44:33Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T11:09:35Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T11:34:38Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T11:59:42Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T13:14:49Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T13:39:51Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T14:04:54Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T14:29:56Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T14:54:58Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T15:20:00Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T15:45:02Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T16:10:05Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T16:35:07Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T17:00:09Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T17:25:11Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T17:50:12Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T18:15:14Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T18:40:16Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T19:05:18Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T19:30:19Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T19:55:22Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T20:20:24Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T20:45:26Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T21:10:29Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T21:35:31Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T22:00:34Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T22:25:37Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T22:50:39Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T23:15:42Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-07T23:40:44Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
2026-12-08T00:05:47Z STATE [CODEX3-TILES -> COORD, COUNT-INTEG-2] epyc13 lane watch. ET03 stage 1 already verified. ET02 upstream route and export watch on epyc8.
  resumed/gen_et01p/ot_s81_etile__t2 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":60}
  resumed/gen_et04p/ot_s81_etile__t5 export {"tier":"routed+DRC","router_drc":0,"all_layer_short_pairs":0,"fresh_drc_advisory":79}
  spine-l2 epyc13 oth-ubuntu-1478391-1796572648 (harvest.log watches native output)
  spine-l3 epyc13 oth-ubuntu-1478515-1796572648 (harvest.log watches native output)
  bf00 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 32 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -124 GB vs expected peak 9 GB 
  bf02 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 111 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -63 GB vs expected peak 9 GB 
  bf03 ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 31 - 48 headroom - 108 expected growth of 66 running [stage peaks 108 GB over 55 build procs] (x0) - 0 unstarted = -125 GB vs expected peak 9 GB 
  bf04a ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  bf04b ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 118 - 48 headroom - 126 expected growth of 68 running [stage peaks 126 GB over 55 build procs] (x0) - 0 unstarted = -56 GB vs expected peak 9 GB 
  et03 finished DB tap/internal hold audit ot-heavy: waiting for memory on mighty-parakeet: SIMPLE_PEAK: MemAvailable 184 - 48 headroom - 145 expected growth of 67 running [stage peaks 145 GB over 53 build procs] (x0) - 0 unstarted = -8 GB vs expected peak 9 GB o
  Next: bind native exports to their 5_2 JSON and check DRC/shorts. Exact measured tap timing is a separate stage.
