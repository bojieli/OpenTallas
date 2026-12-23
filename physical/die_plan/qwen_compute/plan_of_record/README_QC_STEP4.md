# QC plan line step4 (532825d22f8f) and its as-built set

Inputs of the QC-PIPE-RTL plan line (12-23), as accepted by COORD. All files are NEW; no existing file is changed.

| file | what | sha256 (starts) |
|---|---|---|
| `plan6p_step4.json.gz` | plan of record step4; `gunzip` gives `plan6p_step4.json` | 532825d22f8f797d (of the unzipped file) |
| `asbuilt_pad.json` | as-built for the step4 binds; no `base` key, so `base` defaults to the repository root; all paths repo-relative | 03bb3623d2a3 |
| `feed_s4q9m.json` | count-frame feed file (`OT_PLAN_ROOT`) | d073c78fa4c3 (git blob) |
| `zz_extra_qcpipe_w5s_links.json`, `zz_r8_refreshed_e39b1f269ef7.json` | files the as-built names (`land_extra`, `land_r8`) | |
| `physical/die_plan/qwen_compute/qc_start_1106/runtime/zz_extra_s29q103S4Q9N46V0EBQ_{0,1}.json`, `zz_extra_red_plus2_c4.json` | three more files the as-built names; they existed only in the cc_fork3 tree, not in the repository | 2a73836ff3b2 / 46a62e7f6597 / 3daaf93866cb |

`regions_s29.json` (d981a64844df) is already in this directory and byte-equal to the copy the binds used.

## Plan lineage
step1 (c2ff23bd0c69) + 4 rows (step2 c90ca3702c61: `lanes[c_W5_bf_00__bc01].fixed_cycles=2`, matching latency row, 1 station on `cbf_q00_s2` bus `bc_o01`, `landing_ring_slot_capture=['rx_flit_serdes_rx_i']` on cbf_q00_s2/cbf_q01_s2) + removal of `partition_types/slw_hc1__cl3449ea95/clock/tap_group` (step3 146a4ba1965f) + `partition_types.glue.leaf_params` (DQ_COPIES=1) and `logic_cluster_rects_um` (step4).

## Use
```
gunzip -k plan6p_step4.json.gz
OT_PLAN_ROOT=<tree>/physical/die_plan/qwen_compute python3 tools/die_plan/bind.py elab ... --asbuilt physical/die_plan/qwen_compute/plan_of_record/asbuilt_pad.json
```
`OT_PLAN_ROOT` must point at the tree whose `plan_of_record/` holds `feed_s4q9m.json` and `regions_s29.json`, else CLOCK_LANDING reports "count frame files not found".

## RTL
`rtl_counted/qfd_sys_face_lctx3_{core,wrapped}.sv` (sha256 945f05288362, 98edbd3c3f45) are the COUNTED glue RTL. They carry `DQ_COPIES` (default 0 = unchanged netlist) and differ from main's `rtl/qwen_split/` copies by an extra output `f16_auth` (core and wrapped) and no `(* keep *)` on `tcyc_inc`. They are versioned files; main is NOT overwritten (main already has `DQ_COPIES`, default 0, generate guarded `!= 0`). `asbuilt_pad.json` names them by repo-relative path in `files` and `prefer`, so the repository alone gives the counted glue. NOT yet proved by a bind from a clean checkout.

## cbf kits
cbf_q00_s2 / cbf_q01_s2 use the RCAP overlay (`ot_dp_clk_landing_ca.sv` c6d6f7ecc533, `ot_meso_fifo.sv` b654f45859e1), not in this PR.

## Effect on counted units
None: no existing file changes. A unit is affected only if a bind/kit is started with these files.

## Step 5 (12-23): plan6p_step5.json.gz (unzipped sha a8d54318d415)
= step4 + lane c_W5_bn_00__rsn fixed_cycles 4->6 (latency row 25/4/25 -> 27/6/27), so W5 near and far S words both land 2 edges later and
slw_st_a_v2__clf4365a62 keeps SKEW_S 11 (step4 gave 13) + the 24-tap clock row of coll_ft__cla4a25d77 (view_taps.py, provisional LEF 96d79dd1f637).
Test bind (slw_st_a type emitted, rc=0, 0 errors): SKEW_S/SKEW_N/BT_LAT per slice W0..W5 11/9/3, E0 10/9/3, E1..E5 8/7/3.

## Counted sources that are not (or no longer) in git (12-23)
rtl_counted/ also holds the three bind sources of the counted design that main lacks or has moved past; the as-built names
them (files + prefer) instead of the repo paths. sha256 (first 12): ot_qfd_coll_static_face.sv 8e088f6a8cb3 (git blob f60a9440, in no
commit; main's last change is 12-01), ot_qfd_xslice.sv 62b4db78abec (git blob 408c1908 = commit 1a2846af 11-18; main moved on with
c9db79d3 11-30), qfd_tt_ctlm_dv_hp13_rrloc_native32_f5_cpub39_1.sv b025318f6369 (git blob f8d94d69, 9.7 MB, never committed).
They are byte-equal to the files DIE-QC2's attempt-six bind read (bind_sources.json) and to the counted glue tree. Not proved by a bind from a clean checkout yet.

## Clean-checkout bind (QC-PIPE-RTL 12-23)

A clean checkout of this branch (git archive, no other tree) binds the step5 plan only with these files, which no earlier
commit held: the 120 sink-bin plan assets (plan_of_record/sink_bins/*, street_rule_bins x2, tap_density_class_1106/bins x5),
qc_start_1106/runtime/zz_sidecar_n46r4_final_preview.json (clock_landing_table, sha256 8229d69d03e0), dead_inputs_tt_ctlm_f16_obs.json,
deadin_qc_c1g_proof.json and n41_sites.json (same shas in the counted glue tree and in the attempt-six tree), and the three
rtl_counted/ sources.

ot_qfd_coll_static_face.sv (rtl_counted/, sha256 8e088f6a8cb3, in no commit): equal in function to main's version
(1538c6aea449, commit 1f59b593 of 12-01); main adds only the TCOPY / RXPIPE parameters (macros OT_QFD_FACE_TCOPY /
OT_QFD_FACE_RXPIPE, both off unless defined, and the as-built defines do not define them), which feed PTRREP / ABREP / HITREP /
RXPIPE of the submodules with 0, i.e. the counted logic; the counted file simply does not have those parameters.

Correction (same day): the native32_f5_cpub39_1 head (sha256 b025318f6369) lives at rtl/qwen_dv/headprep13/corepub39/, the
path the dead-input proof deadin/dead_inputs_tt_ctlm_f16_obs.json names as its source (dead_inputs.py requires that exact
file to be the unique preferred definition); the as-built files/prefer name it there, not under rtl_counted/.
