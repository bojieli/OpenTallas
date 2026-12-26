# mutants.py SOURCE [NAME OUT] : faults in the register stages of dsdv_idx_rg3 for run.sh mutants; without NAME it lists the names.
# Not red in this bench, so not proven to be caught: count_before_write (the beat counters run ahead of the landing write by LWS stages; the
# read comes PAS stages and the scale / code stages later, so with these stage counts the data are there), slot_free_early (a freed slot is only
# written again after a new request has come back) and head_flag_not_cleared (cause not studied).
import sys
M={
"valid_early":("assign o_v1 = v[SQS-1];","assign o_v1 = v[SQS-2];"),
"key_bits_trunk":("assign kk_c = tk_k[544*KBC +: 544];","assign kk_c = {tk_k[544*KBC+64 +: 480], tk_k[544*(KBC-1) +: 64]};"),
"column_early":("CD = (KT - KBC) + SRS;","CD = (KT - KBC) + SRS - (gc == 2 ? 1 : 0);"),
"count_before_write":("if (lx_v[gu] && lx_sl[gu] == 4'(s3))","if (lw_v[gu] && lw_sl[gu] == 4'(s3))"),
"head_flag_not_cleared":(" && !(irw[e4][2] && hwc[e4]);",";"),
"list_limit_early":("assign lf_wv = n;","assign lf_wv = lf_wn;"),
"emission_late":("- 16'(EOS);",";"),
"select_too_soon":("assign gs_ok = ok;","assign gs_ok = 1'b1;"),
"list_data_early":("assign lf_x = x[LAS+LQS+GSS-1];","assign lf_x = x[LAS+LQS+GSS-3];"),
"query_valid_early":("assign qv_c = tk_v[KBC];","assign qv_c = tk_v[KBC-1];"),
"slot_free_early":("if (pa_c && pa_it[34]) cons_v[pa_it[33]]","if (ipop_c && ih[34]) cons_v[ih[33]]"),
"header_missing_stage":("tch + 20'(2 + HXS) : tch;","tch + 20'(1 + HXS) : tch;"),
}
s=open(sys.argv[1]).read()
if len(sys.argv)<4: print(" ".join(k for k in M if M[k][1])); sys.exit()
a,b=M[sys.argv[2]]; assert s.count(a)==1,(sys.argv[2],s.count(a)); s=s.replace(a,b)
if sys.argv[2]=="slot_free_early":
    c="cons_s[0] <= pa_it[32:29]; cons_s[1] <= pa_it[32:29];"; assert s.count(c)==1; s=s.replace(c,"cons_s[0] <= h_s; cons_s[1] <= h_s;")
open(sys.argv[3],"w").write(s)
