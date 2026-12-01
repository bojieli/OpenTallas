import json,os,subprocess,sys
T='/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/tree_closegate_1130'
os.chdir(T); d='physical/die_plan/qwen_kvsys/plan_of_record/'
sc=json.load(open(d+'sidecar_a5t9_g6_static_io_pc_pv_1126.json')); ca=sc['count_aligned']
print({k:str(ca[k])[:200] for k in ca if k not in ('ports','regions','parts')})
w='/srv/opentallas-scratch2/claude/kv-int-r4-row6'; os.makedirs(w,exist_ok=True)
cmd=['python3','-s',T+'/tools/die_plan/count_align_bind.py','/srv/opentallas-scratch2/claude/KV-DIE-1201/ca_F/count_align_plan.json','--plan-die',d+'plan_C2_LOCKUP_CLOSEGATE.json',
 '--table',d+'sidecar_a5t9_g6_static_io_pc_pv_1126.json','--table-out',w+'/sidecar_row6.json','--straps-out',w+'/straps_row6.json','--out',w+'/ca_bind_row6.json',
 '--root-settle',str(ca.get('root_settle_cycles'))]
if ca.get('strap_form'): cmd+=['--strap-form']
print(' '.join(cmd[2:]))
r=subprocess.run(cmd,capture_output=True,text=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),timeout=900)
print('rc',r.returncode); print(r.stdout[-1500:]); print(r.stderr[-1500:])

if r.returncode in (0,1) and os.path.exists(w+'/sidecar_row6.json'):
    n=json.load(open(w+'/sidecar_row6.json'))['count_aligned']
    for k in ('root','root_settle_cycles','strap_form','start_tree','relay_stages','start_reset_wave'): print(k,ca.get(k),'->',n.get(k))
    for k in ('ports','regions','parts','start_ports'): print(k,len(ca.get(k) or {}),'->',len(n.get(k) or {}))
    old,new=ca['ports'],n['ports']; both=set(old)&set(new)
    print('K changed',sum(old[p]['K']!=new[p]['K'] for p in both),'depth changed',sum(old[p]['depth']!=new[p]['depth'] for p in both),'lat changed',sum(old[p].get('sched_lat')!=new[p].get('sched_lat') for p in both),'freg lost',sum(old[p].get('freg') and not new[p].get('freg') for p in both),'only old',len(set(old)-set(new)),'only new',len(set(new)-set(old)))
