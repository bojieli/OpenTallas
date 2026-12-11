# S81-DISPATCH -> S81-SVC handover 2026-12-07 16:56 PST (svc_*, dsdv_*, serdes__*, slice_station and other non-leaf S81 blocks)

## Requeued with signals M2-M9 (owner order; die M8/M9 reservation removed, PG via-stack pads only; <host>:/srv/opentallas-scratch2/claude/S81-DISPATCH/{m9apply.py,requeue_m9.sh,requeue_m9.log}; loop may still be submitting)
- bk_sel__t2 V-STARVED from epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/bk_sel__t2/attempt_3/gen/bk_sel__t2 (4_cts)
- dsdv_slice_lepw_mus_LP__t2 None from epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_lepw_mus_LP__t2/attempt_5/gen/dsdv_slice_lepw_mus_LP__t2 (5_1_grt)
- serdes__t12 None from epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t12/attempt_6/gen/serdes__t12 (4_cts)
- serdes__t15__cla2127225 None from epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t15__cla2127225/attempt_8/gen/serdes__t15__cla2127225 (4_cts)
- serdes__t2 None from epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t2/attempt_4/gen/serdes__t2 (4_cts)
- svc_hi_dsdv_svc_pvso_entry__t1_rs None from epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_pvso_entry__t1_rs/attempt_5/gen/svc_hi_dsdv_svc_pvso_entry__t1_rs (2_floorplan)
- svc_hi_dsdv_svc_rs__t1_rs NOT-CONGESTED from epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t1_rs/attempt_5/gen/svc_hi_dsdv_svc_rs__t1_rs (4_cts)
- svc_hi_dsdv_svc_rs__t6_rs None from epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t6_rs/attempt_3/gen/svc_hi_dsdv_svc_rs__t6_rs (4_cts)

## Not requeued (no saved db / channel-class needs widening / skipped)
- dsdv_slice_lepe_nh_mus_C__t1 skip-already-building None :: tool / Tcl error @place: FAIL_route make exit 2: 3_3_place_gp.log: Error: global
- gunit__t1 no-saved-db OVER-MACRO :: grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=gun
- serdes__t13 skip-already-building None :: KIT_INPUT_MISSING: a kit input exists on no die host; restore it or repoint the 
- serdes__t14 channel-widen-first CHANNEL :: FLOW-REGEN: unstarted stale kit (rt 5547a53d1d->02f1f48eac (RT-RECAPTURE)) relau
- serdes__t15__cla3d02796 no-saved-db None :: kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route-chain preflight at 
- serdes__t1__clfe1f0815 skip-live None :: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 165476e4eb7b553aaf
- serdes__t4 no-saved-db None :: kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route-chain preflight at 
- svc_lo_dsdv_svc_rs__t1 no-saved-db None :: tool / Tcl error @place: Error: macro_place.tcl, 6 MPL-0020
- svc_lo_dsdv_svc_rs__t2 no-saved-db None :: tool / Tcl error @place: Error: macro_place.tcl, 6 MPL-0020
- svc_lo_dsdv_svc_rs__t3 no-saved-db None :: tool / Tcl error @place: Error: macro_place.tcl, 6 MPL-0020
- svc_lo_dsdv_svc_rs__t4 no-saved-db None :: tool / Tcl error @place: Error: macro_place.tcl, 6 MPL-0020
- svc_lo_dsdv_svc_rs__t5 no-saved-db None :: tool / Tcl error @place: Error: macro_place.tcl, 6 MPL-0020
- svc_lo_dsdv_svc_rs__t6 no-saved-db None :: tool / Tcl error @place: Error: macro_place.tcl, 6 MPL-0020
- svc_lo_dsdv_svc_rs__t7 no-saved-db None :: tool / Tcl error @place: Error: macro_place.tcl, 6 MPL-0020
- svc_lo_dsdv_svc_rs_w__t1 no-saved-db None :: tool / Tcl error @place: Error: macro_place.tcl, 6 MPL-0020

## Live processes (ot-run --dir) per host at handover
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_c1x_C__t1/attempt_7/gen/dsdv_slice_c1x_C__t1
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_c1x_C__t3/attempt_7/gen/dsdv_slice_c1x_C__t3
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_c1x_C__t4/attempt_6/gen/dsdv_slice_c1x_C__t4
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_c1x_C__t5/attempt_8/gen/dsdv_slice_c1x_C__t5
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_c1x_C__t9/attempt_4/gen/dsdv_slice_c1x_C__t9
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_c3x_C__t1/attempt_5/gen/dsdv_slice_c3x_C__t1
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_lepe_nh_mus_C__t1/attempt_5/gen/dsdv_slice_lepe_nh_mus_C__t1
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_lepw_mus_C__t1/attempt_4/gen/dsdv_slice_lepw_mus_C__t1
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/eng__t1/attempt_3/gen/eng__t1
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_pvso_entry__t1/attempt_7/gen/svc_hi_dsdv_svc_pvso_entry__t1
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_pvso_entry__t2/attempt_4/gen/svc_hi_dsdv_svc_pvso_entry__t2
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t3/attempt_5/gen/svc_hi_dsdv_svc_rs__t3
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t5/attempt_5/gen/svc_hi_dsdv_svc_rs__t5
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t6/attempt_6/gen/svc_hi_dsdv_svc_rs__t6
- intel2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SERDES-ECO-STG/serdes__t13_1206163409/gen/serdes__t13
- epyc7 /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203_postbind_1203103800/_serdes_scoped/t2_t13_t14_t16
- epyc7 /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203_postbind_1203103800/_serdes_scoped/t3_t15
- epyc7 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t1__clfe1f0815/attempt_6/gen/serdes__t1__clfe1f0815
- epyc14 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_lepe_nh_mus_C__t1/attempt_5/gen/dsdv_slice_lepe_nh_mus_C__t1/smell_review/4_1_cts-1207-1130PST
- epyc14 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_pvso_entry__t1/attempt_7/gen/svc_hi_dsdv_svc_pvso_entry__t1/smell_review/3_5_place_dp-1207-1530PST
- epyc14 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t3/attempt_5/gen/svc_hi_dsdv_svc_rs__t3/smell_review/3_5_place_dp-1207-1500PST
- epyc14 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t6/attempt_6/gen/svc_hi_dsdv_svc_rs__t6/smell_review/3_5_place_dp-1207-1600PST
- epyc14 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SERDES-ECO-STG/serdes__t13_1206163409/gen/serdes__t13/smell_review/5_2_route-1207-1115PST
- epyc14 jobs are driven from the hub (epyc14 cannot ssh itself): ~/coord/lanes/evidence/S81-DISPATCH/hub14.py <kit>; logs intel2:/srv/opentallas-scratch2/claude/S81-DISPATCH/e14_<unit>.log (serdes__t13, dsdv_slice_lepe_nh_mus_C__t1 live; dsdv lepw_mus_LP__t2 died DRT-0255 net142962)

## Chains / units (hub, systemd --user)
- s81disp-res-serdes--t4, s81disp-res-serdes--t15--cla3d02796: private run-item controllers (specs ~/coord/autopilot/private_specs/S81-DISPATCH/*022820, *022841), were in CTS this morning; leave running.
- serdes scoped binds: regenerating on epyc7 in /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203_postbind_1203103800/_serdes_scoped/{t2_t13_t14_t16,t3_t15,t12_t1clfe} (script epyc7 S81-DISPATCH/rebind3.sh NAME TYPES [bind]; first run failed because bind.py ran from rt/, not the launch tree). Follower s81disp-rebind2 STOPPED by me at handover: after BIND_RC 0 repoint dies.s81.item_inputs.<unit>.kit_rtl.bind_out and add retry keys (~/coord/lanes/evidence/S81-DISPATCH/rebind_apply.py does that; start it if you want it).
- stage-1 export scan: my keeper now covers leaves only; run your own for routed svc/dsdv/serdes dbs (~/coord/lanes/evidence/S81-DISPATCH/export.sh is single-instance, edit its type filter).
- dsdv_slice_lepe_nh_mus_LP__t1: routed, stage-1 backfill started on epyc9 (S81-DISPATCH/backfill_nhmusLP.log). phy__t1 exported.
## Causes known
- svc_lo MPL-0020: fixed by item_env OT_NATIVE_SRAM_PATHS=1 (set on all 8); svc_lo t4 retry key added (5a8063a8b3b1) as the one example; others not retried. 'split svc_lo t1/t5 (over cell limit)' NOT done.
- DSDV PG-unpowered: gone (current kits pass OT_PG_MACRO_REACH at floorplan).
- dsdv nh_mus C: empty place region made advisory in the private kit (place_regions.tcl).
- serdes: KIT_SIGNOFF_BIND advisory in stage 1 (main 59e64eb9e173); FF-session GRT death fixed (main 5547a53d1de6).
- missing child views with open parents (~/coord/lanes/FLEET-VIEWS-NO-COPY.tsv): dsdv_bksel_q, dsdv_gunit_l1c/l2/l4/l5, dsfd_coll_lane_{e,w}_safe8_ntf, ot_s81_mu72_lnland_nst: NOT restored.
## Held wave rows (dies.s81.hold_items, non-leaf)
- serdes__t1__clfe1f0815: owner=S81-DISPATCH eta=2026-12-07 18:00 one build per type: attempt_6 stage1_resume is live (hgiw-rl-serdes__t1__clfe1f0815, epyc7); remove 
- serdes__t13: owner=S81-DISPATCH eta=2026-12-07 20:00 one build per type: stage-1 resume live on epyc14; remove when it ends without an export
- dsdv_slice_lepw_mus_LP__t2: owner=S81-DISPATCH eta=2026-12-07 20:00 one build per type: stage-1 resume live on epyc14; remove when it ends without an export
- dsdv_slice_lepe_nh_mus_C__t1: owner=S81-DISPATCH eta=2026-12-07 22:00 one build per type: stage-1 resume live on epyc14 (empty place region skipped)
