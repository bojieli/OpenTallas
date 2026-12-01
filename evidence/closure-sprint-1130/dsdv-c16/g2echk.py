import json,sys,glob,warnings,subprocess,os
D='/srv/opentallas-scratch2/claude'; W=D+'/S81-DSDVDENS-CL1130'; F=D+'/S81-INT-R3/formG'; S=F+'/source_s81_formG2e_1201'
sys.path.insert(0,D+'/rt/b7d798867af6/tools/die_plan'); import leaf_leg_exact as L
warnings.simplefilter('ignore')
plans=sorted(glob.glob(S+'/physical/die_plan/s81/plan_s81_formG2e*.json')); P=plans[0]; print('plan',P)
types=open(W+'/types.txt').read().strip().split(',')
# apply the row to the G2e plan
out=W+'/g2e'; os.makedirs(out,exist_ok=True)
r=subprocess.run(['python3','-I',W+'/row_dsdv_xr.py',P,out+'/plan.json',out+'/rep.json'],capture_output=True,text=True); print('row rc',r.returncode,r.stdout[-300:],r.stderr[-600:])
if r.returncode: sys.exit(1)
d=json.load(open(out+'/plan.json'))
for t in types:
    ty=d['partition_types'][t]; dc=L.default_core_of(ty)
    pins=L.resolve_core_pins(ty,P,None,S+'/physical/die_plan/s81',only={dc}); assert dc in pins
    A=L.bit_map_for_type(ty,F+'/source_s81_formG2e_1201_bind/rtl',pins,("leafdn","leafup"))
    B=L.bit_map_for_type(ty,F+'/run_hp9cd/bind/rtl',pins,("leafdn","leafup"))
    diff=[b for b in A['lanes'] if json.dumps(A['lanes'][b].get('bits'),sort_keys=True)!=json.dumps(B['lanes'].get(b,{}).get('bits'),sort_keys=True)]
    res=L.legs(ty,A,pins,lanes=list(L.leaf_buses(ty,("leafdn","leafup"))),budgets=d['budgets'],type_name=t)
    over={c:(v['n_over'],v['worst_um'],v['n_stations']) for c,v in res['rows'].items() if v['n_over']}
    print(t,'bitmap-diff-vs-hp9cd',diff,'over',over,flush=True)
