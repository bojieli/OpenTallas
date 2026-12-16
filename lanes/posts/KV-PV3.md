## KV-PV3 2026-12-16 03:05 UTC - kv3_pv_v3: cause found (band reserve under FIT_RESERVE=resize), band widened east, relaunched to route (epyc10)

**Premise check (brief said: maybe a stale hand-built kit on an old 2160-wide variant; rebuild on plan_row_REFLOOR-KV.json).** Not the case for this unit. EXTRACTED:
- The kit (epyc10 KV-PV3E-F8/sibR59c/kv3_pv_v3) is kit_wave-built: spec/spec.json and run_item.log with the sealed stages (src_manifest, bind, kit_rtl, ff_exact, resume_inputs). Plan = R59 pv3c row sha256 050f19c4... = plan of record 8357b39a47656d5b plus one band row (KV-AREA-R59 12-14).
- Outline: kit DIE_AREA 2160 x 1520.64 = SLOT-OUTLINES.tsv line 111 (KV kv3_pv_v3 2160 1520.64, plan sha 8357b39a, the counted plan).
- plan_row_REFLOOR-KV.json in the R59 view tree is the 12-04 row, sha256 5974a7f6a57773dd. Its kv3_pv_v3 outline is 1080 x 1520.64 and its die is 11404.8 wide. That is the OLD lineage, so a rebuild on it would move kv3_pv_v3 off the counted outline. For kv3_pv_v3, 2160 is the current width, not the stale one. No rebuild on REFLOOR-KV was done. COORD: if "plan_row_REFLOOR-KV.json" means a different, live copy of 8357b39a, name its path and sha.

**Cause (RE-MEASURED, read-only OpenROAD on the kit's 3_2_place_iop.odb, unit oth-ubuntu-77299-1797389756):** the kit runs `OT_CLAND_FIT_RESERVE = resize` (config.mk line 24). There, cland_put reserves rw = max(w/0.4, widest drive of the cell's family) per cell. But the BAND FAIL line and the up-front cland_band_fit bound use w/0.4 only. Ring i_vport_W_N_vo_d2, 16703 cells:
- body 2197.5 um2; need at w/0.4 = 5558.0 um2 (the printed "ratio 0.91"); need at the real resize reserve = **6120.3 um2 vs band 6109.6 um2 = ratio 1.002**. 4809 cells reserve more than w/0.4. Main ones: 4122 INVx1 at 0.81 um instead of 0.432, and 555 BUFx2 at 1.62 instead of 0.702.
- The failed run placed 16382 of 16703 (98.1 percent; 10182 in rect 1, 6200 in rect 2, top row y 237.33). No foreign cell in the strip. So it is not tapcell fragmentation and not shape. The band is simply about 0.2 percent too small for the reservation actually used. This also explains why KV-LANE's 5490 -> 5685 -> 6075 um2 regrows failed: their true ratios were about 1.11 / 1.08 / 1.01.

**Fix (fix class BAND-EAST-RESIZE, kit-side, plan row owed):**
- Private copy epyc10 /srv/opentallas-scratch2/claude/KV-PV3/pv3w/work/gen/kv3_pv_v3 (2.7 GB). It carries no run/reports, no FAIL marker, no 3_* outputs or logs, and no ot_face_* files; only the synth and floorplan logs that belong to those checkpoints came over. The original kit is untouched.
- One edit: landing_placement.tcl lines 246-247, both ring rects x1 2141.64 -> 2149.524 (on the site grid). Band 6109.6 -> 7761.5 um2: real-reserve ratio 0.789, w/0.4 ratio 0.716. Pre-edit file kept: landing_placement.tcl.kvpv3_pre_band.
- Geometry checks (same 3_2 odb): west is pvg2_p3 (x <= 2107.78, 4 um halo to 2111.78), so no room. Above y 237.6 is the cland_w672 hard child (y >= 241.93, halo 237.93). The east add-on x 2141.64-2149.524, y 28.08-237.6 holds only 8 rrl:tap15 relays (FIRM before the cland pass, so first-fit skips them) and taps. The ist:o_vport_W_N_vo station column starts at x 2150.01, outside the band. No die bay or blockage falls inside the widened band (nearest: 2149.58-2153.03 at y 149.58). No macro moved, no FIRM cell under a macro. The contract's own halo_repaired_from_um was [2108.16, 67.5, 2158.492, 176.58], so the band originally reached east.
- landing_contract.json left unchanged (only gates and kit_resume read it).
- No OT_S1 guard written by me.

**Launch:** stage1_resume.py (rt d3d13ac05a56) --from place --goal route --mem 96 --threads 16 --priority die, epyc10, ot-heavy unit **oth-ubuntu-238024-1797390121** (admitted 0 s; MemAvailable about 764 GB, disk 308 GB free on scratch2). Log: epyc10 /srv/opentallas-scratch2/claude/KV-PV3/pv3w/work/gen/kv3_pv_v3.stage1_resume.log.
- KW_RESUME_AUTO: **none, full flow** ("inputs newer than synth and changed ...: landing_placement.tcl"). kit_resume classifies landing_placement.tcl as synth because die_bays.tcl, a floorplan hook that reads it for bay keep-outs, is named by no config var and so defaults to synth. `.resume_from` can only move the start earlier. Synth and floorplan therefore rerun, on the same inputs (about 45 min, per the 12-14 timings). I let it run rather than defeat the content guard.

**Code fixes for COORD (not applied, shared worktree untouched):**
1. landing_placement.tcl (generator template): cland_band_fit and cland_band_need should compute the per-cell reserve with the same rule as cland_put: rr = ceil(max(w/0.4*sp, fw)/sw)*sw, with fw = cland_family_w when OT_CLAND_FIT_RESERVE=resize or ::cland_pinslot_fit is set. Today they use w/0.4 only. The up-front bound then passes a band that cannot fit, and the BAND FAIL line prints a ratio that understates the real one (0.91 vs 1.002 here). Any plan row sized from that ratio is too small. This probably affects other ring bands under `resize`.
2. kit_resume.py classify: die_bays.tcl is read at floorplan, so the files it names (landing_placement.tcl, place_fixed_sites_data.tcl, ft_bit_sites.tcl) should rank at floorplan, not synth. Today any band edit forces a full rerun from synth.
3. Owed plan row (KV-AREA-R59): kv3_pv_v3 band i_vport_W_N_vo_d2 rects_um x1 2141.64 -> 2149.524 in both rects (rect_um = rects_um[0]). Outline unchanged.

Next: report at 3_3 (whether the band fits), then place / CTS / GRT / route numbers.
## KV-PV3 2026-12-16 04:08 UTC - kv3_pv_v3 3_3 PASSED: ring band fits (unit oth-ubuntu-238024-1797390121, epyc10)
- EXTRACTED 3_3_place_gp.log: no BAND FAIL, no Error line; ring i_vport_W_N_vo_d2 filled rect 1 {2112.48 28.08 2149.524 132.84} then rect 2 from u_ring.dch[3].sd_c[96] (was dch[1].sd_c[22] on the narrow band). 3_3 elapsed 35:40, peak 6.5 GB.
- Fix class BAND-EAST-RESIZE confirmed at place. Run continues 3_4/3_5 -> CTS -> GRT -> route (stage-1 profile); numbers follow.
