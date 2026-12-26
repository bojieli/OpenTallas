# mutants.py SOURCE [NAME OUT] : faults in the register stages of dsdv_idx_rg3 for run.sh mutants; without NAME it lists the names.
# count_before_write runs with its own stage counts (LWS 16, PAS 0).  With the counts of the types (LWS 3, PAS 5) it changes nothing: the read comes
# after PAS, HRS and 2 more edges, the write is through by then.
# Not red, measured only: slot_free_early (5 edges earlier release; a new write needs the allocation stages, a request and the memory first; no
# rule broken with PAS 200 either) and head_flag_not_cleared (matters only when an item enters an empty head while the entry still names a ready
# slot; in 802 runs / 9,624 jobs items entered an empty head no more often than there were jobs, never over such an entry).
import sys
M={
"valid_early":("assign o_v1 = v[SQS-1];","assign o_v1 = v[SQS-2];"),
"key_bits_trunk":("assign kk_c = tk_k[544*KBC +: 544];","assign kk_c = {tk_k[544*KBC+64 +: 480], tk_k[544*(KBC-1) +: 64]};"),
"column_early":("CD = (KT - KBC) + SRS;","CD = (KT - KBC) + SRS - (gc == 2 ? 1 : 0);"),
"count_before_write":("if (lx_v[gu] && lx_sl[gu] == 4'(s3))","if (lw_v[gu] && lw_sl[gu] == 4'(s3))"),
"head_flag_not_cleared":(" && !(irw[e4][2] && hwc[e4]);",";"),
"head_always_ready":("assign h_ok = |(er & hrc);","assign h_ok = 1'b1;"),
"list_limit_early":("assign lf_wv = n;","assign lf_wv = lf_wn;"),
"emission_late":("- 16'(EOS + QCS);",";"),
"select_too_soon":("assign gs_ok = ok;","assign gs_ok = 1'b1;"),
"list_data_early":("assign lf_x = x[LAS+LQS+GSS-1];","assign lf_x = x[LAS+LQS+GSS-3];"),
"query_valid_early":("assign qv_c = tk_v[KBC];","assign qv_c = tk_v[KBC-1];"),
"slot_free_early":("if (rl_v && rl_it[34]) cons_v[rl_it[33]]","if (ipop_c && ih[34]) cons_v[ih[33]]"),
"land_data_early":("assign h0q[gu] = q[LRQ-1][0];","assign h0q[gu] = q[LRQ-2][0];"),
"land_select_early":("assign sd_it = si_[LR-1];","assign sd_it = si_[LR-2];"),
"land_write_late":("assign wd = d[LRS-1];","assign wd = d[LRS-2];"),
"copy_not_priced":("- 16'(EOS + QCS);","- 16'(EOS);"),
"header_missing_stage":("tch + 20'(2 + HXS) : tch;","tch + 20'(1 + HXS) : tch;"),
}
s=open(sys.argv[1]).read()
if len(sys.argv)<4: print(" ".join(k for k in M if M[k][1])); sys.exit()
a,b=M[sys.argv[2]]; assert s.count(a)==1,(sys.argv[2],s.count(a)); s=s.replace(a,b)
if sys.argv[2]=="slot_free_early":
    c="cons_s[0] <= rl_it[32:29]; cons_s[1] <= rl_it[32:29];"; assert s.count(c)==1; s=s.replace(c,"cons_s[0] <= h_s; cons_s[1] <= h_s;")
open(sys.argv[3],"w").write(s)
