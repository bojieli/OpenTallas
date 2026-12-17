
## KV-HG-V3 2026-12-16 - item for KV-AREA: pair-image compile refuses the view_T4 / varR59 bind (pvrq_WS_0 split V request arrival)
EXTRACTED (read-only, nothing installed): kv_pair_regen.py --no-install on epyc10 KV-OVF/hg/view_T4/bind_t4 with compiler root = git archive of origin/main 54470e3 (ONE-PERIOD run_mu833.sh):
  {"verdict": "FAIL", "why": "Refuse: run_mu833.sh img_need rc 1", "values": {"KST": "100,100,98,98,98,77,77", "HOST_REC_RT": 170, "EMB_RT": 164, "ZB_ADD": 97}}
  File physical/die_plan/qwen_kvsys/boot_v36/kv_boot_v36.py line 267 (prep) -> path_members line 169:
  ValueError: pvrq_WS_0: split V request arrival: pr_t@67 (L2429), pr_valid@78 (L1845)
  log: epyc10:/tmp/hgv3/pr/img_need.log
Meaning: the PV request lane pvrq_WS_0 lands pr_t at depth 67 (lane L2429) and pr_valid at 78 (L1845); the boot compiler needs one arrival depth. The stale pair image (param_regen PENDING in every bind of this chain: varF8 bind, varR59 bind_t4, view_T4 bind_t4) therefore cannot be recompiled until the two lanes are equalised in the plan. Owner needed: KV-AREA (R59/T4 chain). Not an hg item. hg ECTL 26/37 no longer waits for it (PR in progress applies the ECTL rule independent of the pair image).
