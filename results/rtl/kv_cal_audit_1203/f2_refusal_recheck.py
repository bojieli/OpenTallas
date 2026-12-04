"""KV-CAL-A: re-run of the KV-PROG17 F2 refusal (r16 rows, 768 beat) with the fixed compiler; run from the repo root"""
import sys,json,time
sys.path.insert(0,'tools')
from tools.qwen_static_schedule import mu_calendar as MC
from tools.qwen_static_schedule import mu_frame_brute as B
rows=json.load(open('results/arch/kv_prog17_1020/rows_r16_ew595.json'))
MC.KV_PHASE.update(PH0=0,lo=200,hi=600,groups=68,core_u=625,beat_u=768); MC.KV_ATT_END=1998
t=time.time()
try:
    st,cal=MC.kv_frame_search(rows,2,tries=400)
    g,_=MC.kv_gap_table(cal)
    print('F2 FOUND',st,cal['aggregate_tok_s'],B.check_frame(cal['schedule'],cal['H'])['clashes'][:2],B.check_kv(rows,g,MC.kv_frame_starts(cal),cal['H'],1998,MC.KV_LP_ROOTS[:8],MC.KV_GO_ROOTS,MC.KV_META_HOLD)['clashes'][:2])
except MC.ScheduleError as e:
    print('F2 none',e)
print(round(time.time()-t),'s')
