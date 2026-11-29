# REVIEW-NOW-KV gen_lint seat_miss evidence on core8n e87c759f3a23 (11-29 00:3x PST; for PROP-SEATKEY)
tuple: tree kv_a5t9_g6v6r3_c2100f_core8n_1127, manifest 203891e46687, postbind 1128200824, rt dd297e399df5, goal cts private probes.

## qwen_kvsys_kv3_hg_1129002443  (hub path ~/coord/autopilot/private_specs/REVIEW-NOW-KV/qwen_kvsys_kv3_hg_1129002443/gen_lint.log; spec ~/coord/autopilot/private_specs/REVIEW-NOW-KV/qwen_kvsys_kv3_hg_1129002443/spec.json; result.json stage gen_lint FAIL)
```
KIT_RTL_CLOSURE {}
GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_bits=PASS seat_miss=FAIL
  - GEN_LINT FAIL seat_miss: SEAT-MISS 0 of 1916 plan relay_sites keys seat nothing in this kit's RTL (); 12 UNKNOWN key(s) not judged (UNKNOWN fails; first: u_ectl.u_cols.u_columns.u_q0.u_rst_pin_relay_rst_n[0].g_r.r[0], u_ectl.u_cols.u_columns.u_q0.u_rst_pin_relay_rst_n[0].g_r.r[1], u_ectl.u_cols.u_columns.u_q0.u_rst_pin_relay_rst_n[0].g_r.r[2])
ot-run: epyc9          admits   811 GB (avail 941, reserve 0, fresh 0, peak 122.5, headroom 0, waiters 3/30 GB, oldest 0.0 h) load 33/96 running 22 disk 875 GB 
ot-run: -> epyc9
ot-run: rt pinned for this unit: OT_TOOLSTALE_RT=/srv/opentallas-scratch2/claude/rt/49b789e75451 (current; TOOLSTALE reference for the whole run)
ot-heavy: admitted on renewed-glider as oth-ubuntu-1454762-1795941224 after 3 s
ot-run: RAN on epyc9 (unit oth-ubuntu-1454762-1795941224): exit 1
```

## qwen_kvsys_kv3_hg_v1p3__r81da466fe_1129002421  (hub path ~/coord/autopilot/private_specs/REVIEW-NOW-KV/qwen_kvsys_kv3_hg_v1p3__r81da466fe_1129002421/gen_lint.log; spec ~/coord/autopilot/private_specs/REVIEW-NOW-KV/qwen_kvsys_kv3_hg_v1p3__r81da466fe_1129002421/spec.json; result.json stage gen_lint FAIL)
```
KIT_RTL_CLOSURE {}
GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_bits=PASS seat_miss=FAIL
  - GEN_LINT FAIL seat_miss: SEAT-MISS 0 of 1916 plan relay_sites keys seat nothing in this kit's RTL (); 12 UNKNOWN key(s) not judged (UNKNOWN fails; first: u_ectl.u_cols.u_columns.u_q0.u_rst_pin_relay_rst_n[0].g_r.r[0], u_ectl.u_cols.u_columns.u_q0.u_rst_pin_relay_rst_n[0].g_r.r[1], u_ectl.u_cols.u_columns.u_q0.u_rst_pin_relay_rst_n[0].g_r.r[2])
ot-run: epyc9          admits   812 GB (avail 942, reserve 0, fresh 0, peak 122.7, headroom 0, waiters 0/0 GB, oldest 0.0 h) load 34/96 running 22 disk 875 GB 
ot-run: -> epyc9
ot-run: rt pinned for this unit: OT_TOOLSTALE_RT=/srv/opentallas-scratch2/claude/rt/49b789e75451 (current; TOOLSTALE reference for the whole run)
ot-heavy: admitted on renewed-glider as oth-ubuntu-1452633-1795941223 after 1 s
ot-run: RAN on epyc9 (unit oth-ubuntu-1452633-1795941223): exit 1
```

## qwen_kvsys_kv3_sys_c_1129002804  (hub path ~/coord/autopilot/private_specs/REVIEW-NOW-KV/qwen_kvsys_kv3_sys_c_1129002804/gen_lint.log; spec ~/coord/autopilot/private_specs/REVIEW-NOW-KV/qwen_kvsys_kv3_sys_c_1129002804/spec.json; result.json stage gen_lint FAIL)
```
KIT_RTL_CLOSURE {}
GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_bits=PASS seat_miss=FAIL
  - GEN_LINT FAIL seat_miss: SEAT-MISS 0 of 28 plan relay_sites keys seat nothing in this kit's RTL (); 8 UNKNOWN key(s) not judged (UNKNOWN fails; first: u_d2d_kv.u_core.u_reset_regions.rst_n[4]__rs0, u_d2d_kv.u_core.u_reset_regions.rst_n[4]__rs1, u_d2d_kv.u_core.u_reset_regions.rst_n[4]__rs2)
ot-run: epyc8          admits   510 GB (avail 884, reserve 0, fresh 0, peak 415.9, headroom 0, waiters 0/0 GB, oldest 0.0 h) load 50/96 running 19 disk 760 GB 
ot-run: -> epyc8
ot-run: rt pinned for this unit: OT_TOOLSTALE_RT=/srv/opentallas-scratch2/claude/rt/45c62b21a0fa (current; TOOLSTALE reference for the whole run)
ot-heavy: admitted on outgoing-giraffe as oth-ubuntu-4192164-1795941066 after 1 s
ot-run: RAN on epyc8 (unit oth-ubuntu-4192164-1795941066): exit 1
```

Kits on gen hosts: hg + hg_v1p3 on epyc9, sys_c on epyc8, under .../kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/REVIEW-NOW-KV/<item>_<stamp>/gen/<item>/ (gen_lint output there too).
