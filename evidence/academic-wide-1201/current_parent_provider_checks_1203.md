# Current parent provider checks, December 3

## HEAD W14a R23

R23 TT GRT completed on plan `24ed59fea755d023de44bec76a3a61a2af34f73bb058298da4c9d63d9ffe5a56`, reporting 49,925 routed nets and zero overflow. The 969.8 MB checkpoint SHA `931c9699af7711566c360965080fddec22940535478c49dee84412b928b41736` comes from `epyc2:/srv/opentallas-scratch2/claude/HEAD-FULL-DIE/DIE/r23/r23/drt_m4m7/ck/ckpt_grt.odb`.

The stock current native binder emitted 14,176 actual M7 ITerms, with derived checkpoint SHA `0536a966c18e543a36a9e4d7cfb083f54b5224f0fd1f78eb506c25e9921ba85c` and binding manifest SHA `f69f9ed5ed96d60c3724e747a43b52f9372b227a13ec097ebea3b1a909ed5886`. Raw outputs are under the adjacent `academic_native_m7` scope. All 14,176 M7 port boxes are identical to the R21 academic checkpoint. Only 2,151 provider net names agree. For example, R23 ctl/clk is attached to ck_qn5776_t_ctl__clk, and the R21 measured route used ck_n5760. R23 binding is a checkpoint preparation step. The separate R21 extracted measurement is in [the routed clock evidence](head_ctl_native_route_1203.md).

The exact R23 stock cut of the lep0N 600 µm escape window clipped 284,000 obstructions and found 25 of 44 local clock-cell pins fully blocked immediately above on M2. The same reserved W14a bay supports the representative buffer relocation at unchanged orientation and two unchanged net names. The legal lower via pads are on distinct actual M1 pin geometry, with the two arrival-side columns in the existing reservation and the maximum Manhattan pin-neighbor distance reduced from 106.327 to 81.720 µm. The moved candidate ODB preserved the obstruction inventory. The actual geometry review is `academic_escape_bay/head_r23_lep0N_escape_1203.png`. The source cut had no explicit local special PG wires, and R23 still has no signed hd_lep0N metal map. The candidate stays at geometry review with those physical gates pending.

## S81 FormG2g

The current 33aebe plan keeps the affected s_0S_x01 exact instance and t36 child type. The current clock network places the fault-relay M7 box at x 9342.013–9342.125 µm and the clock input at x 9342.224–9342.256 µm, leaving 99 nm horizontal separation on the previously touching pair. Direct report `epyc8:/srv/opentallas-scratch2/claude/DIE-INTEG-1203/S81CLK/33aebe_signal/pair.log`. The full current signal-only abut job is separate and does not provide routed clock signoff.

## KV R5F

Current plan `11ede0580d2cb37da3675d34ddb1d874c3827c3a20de56690c6bad81f6335bb6` reproduces all 35 M7 contacts previously measured on the exact c0d7 parent gate input. Each pair retains both exact pin boxes and has distinct logical nets in the current stock landing emitter. There were zero unresolved bindings in this four-instance set (hub_C, hub_Ei, hub_Wi and hub_Wo). Raw data `epyc10:/srv/opentallas-scratch2/claude/DIE-INTEG-1203/KV/R5F/{compare.log,INPUT_OUTPUT.sha}`. This is the current parent abstract geometry gate. It does not certify the absence or presence of additional, previously unmeasured contacts.

## QC r002m

Current plan `081d10e994109a459388bc7f66ba8314880c4a02752213583052a647e1b05c50` changes 97 type records relative to r002l, so the earlier one-million-pair route-netlist evidence requires a current check before reuse. Exact current bound RTL SHA `5fcb4ec56bf647f22c84dbe5f4d31295d703b30b0ef79609a39ae756459442ae` declares 313 loaded regional clock inputs with 2,528 direct structural pin references. Of 36 clock landing monitor relays, 11 have a direct regional clock-port reference; the others use local forwarded-clock chains. Independent bound RTL report `intel1:/srv/opentallas-scratch2/claude/DIE-INTEG-1203/QC/r002m_provider/qc_r002m_bound_clock_census.json`. This structurally defines the current provider consumer set. Physical provider, route and PG checks remain independently required.
