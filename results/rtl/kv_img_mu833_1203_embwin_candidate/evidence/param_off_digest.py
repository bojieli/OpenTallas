import sys, pickle, json, hashlib
sys.path.insert(0,'.'); sys.path.insert(0,'tools/qwen_kv_die'); sys.path.insert(0,'tools')
from tools.qwen_static_schedule import mu_calendar as MC, mu_opcal as O
from tools.qwen_static_schedule.calendar import ScheduleError
fs = pickle.load(open('/srv/opentallas-scratch2/claude/KV-BOOT/gate/fs_in.pkl','rb')); MC.KV_PHASE.update(fs['PHASE']); MC.KV_ATT_END = fs['ATT_END']
rd = lambda p: [int(x,16) for x in open(p).read().split()]
su = rd('/srv/opentallas-scratch2/claude/KV-BOOT/gate/cmp_su/target1.hex')
rows = MC.kv_rows_from_image(su)
def dig(cal):
    pb = O.playback(cal); L = O.leaf_list(cal, pb)
    o = dict(H=cal['H'], tok=cal['aggregate_tok_s'], sched={u:[(n,t,sorted(b['windows'].items())) for n,t,b in s] for u,s in cal['schedule'].items()},
             starts=pb['starts'], fires=pb['fires'], rom=O.rom_words(cal,L), pw=pb['pw'], dw=pb['dw'], keys=sorted(cal))
    return hashlib.sha256(repr(o).encode()).hexdigest()
out = {}
st, cal = MC.kv_frame_search(rows, 5, filler_tokens=1)
gaps,_ = MC.kv_gap_table(cal)
img = MC.kv_layer_image_mu(su, gaps)
rec = rd('/srv/opentallas-scratch2/claude/KV-CAL/C/wt/results/rtl/kv_img_mu833_1203_vreq/target1.hex')
out['F5'] = dict(starts=st, H=cal['H'], agg=cal['aggregate_tok_s'], digest=dig(cal), image_equals_record=img==rec)
for F in (2,3,4):
    try: MC.kv_frame_search(rows, F, filler_tokens=1, tries=int(sys.argv[1]) if len(sys.argv)>1 else 400); out[f'F{F}']='compiles'
    except ScheduleError as e: out[f'F{F}']=str(e)
out['default_F16'] = dig(O.compile_frame(16))
out['default_L2'] = dig(O.compile_frame(16, layers=2))
print(json.dumps(out, indent=1))
