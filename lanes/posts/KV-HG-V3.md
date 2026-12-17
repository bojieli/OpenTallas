
## KV-HG-V3 2026-12-16 - item for KV-AREA: pair-image compile refuses the view_T4 / varR59 bind (pvrq_WS_0 split V request arrival)
EXTRACTED (read-only, nothing installed): kv_pair_regen.py --no-install on epyc10 KV-OVF/hg/view_T4/bind_t4 with compiler root = git archive of origin/main 54470e3 (ONE-PERIOD run_mu833.sh):
  {"verdict": "FAIL", "why": "Refuse: run_mu833.sh img_need rc 1", "values": {"KST": "100,100,98,98,98,77,77", "HOST_REC_RT": 170, "EMB_RT": 164, "ZB_ADD": 97}}
  File physical/die_plan/qwen_kvsys/boot_v36/kv_boot_v36.py line 267 (prep) -> path_members line 169:
  ValueError: pvrq_WS_0: split V request arrival: pr_t@67 (L2429), pr_valid@78 (L1845)
  log: epyc10:/tmp/hgv3/pr/img_need.log
Meaning: the PV request lane pvrq_WS_0 lands pr_t at depth 67 (lane L2429) and pr_valid at 78 (L1845); the boot compiler needs one arrival depth. The stale pair image (param_regen PENDING in every bind of this chain: varF8 bind, varR59 bind_t4, view_T4 bind_t4) therefore cannot be recompiled until the two lanes are equalised in the plan. Owner needed: KV-AREA (R59/T4 chain). Not an hg item. hg ECTL 26/37 no longer waits for it (PR in progress applies the ECTL rule independent of the pair image).

## KV-HG-V3 2026-12-17 PRE-REGISTERED expectations (written before the launch of kv3_hg_v3)
Evidence so far (EXTRACTED): private scoped strict bind (PR commit 73a634e2 tools over rt 54470e3aba98, epyc10 KV-HG-V3/out_bind, BIND_RC 0, errors 0, 32 ectl frames 80->26 / 91->37); kv3_hg_v3_part.sv differs from the shared bind_t4 file in exactly line 5354 (91/80 -> 37/26).
EXPECT 1: gen_lint passes rtl_check and memory_bits (the 12-16 failure was only g_param_mismatch; that one line is now 37/26). If gen_lint fails for any OTHER reason I do not launch and report it.
EXPECT 2: kit config.mk after postgen carries OT_GEN_STACK13=1, OT_GEN_STACK13_MAX=M9, OT_GEN_DIE_BAYS=1, MAX_ROUTING_LAYER M9 (never M8); the first route-log GRT-0021 layer line shows M2-M9.
EXPECT 3 (overflow): same plan, density 0.35 and channel (T4, q3 +17.28 um) as hg_v1 arm A, whose signal-pass final overflow was 174 (arm B 535); the last kv3_hg_v3 route (T2 plan, stopped 12-14) overflowed 3203 at hot bin [2193,516,2236,559]. I expect hg_v3 under T4 above hg_v1's 174 and below 3203 (hundreds to low thousands). The 26/37 change alters two integers in a hard-core instantiation, not placement or routing, so no overflow change is attributable to it. Falsified if final overflow >= 3203 (T4 channel did not help hg_v3) or < 174.
