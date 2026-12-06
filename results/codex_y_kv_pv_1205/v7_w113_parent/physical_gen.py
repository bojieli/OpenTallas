import os,json,subprocess,sys
from pathlib import Path
seed=Path(sys.argv[1]); p=Path.cwd()
q=json.loads((seed/'kit_env_provenance.json').read_bytes())
rt=Path('/srv/opentallas-scratch2/claude/rt/582b457a3e2d')
src=p/'source'
sd=src/'physical/die_plan/qwen_kvsys/plan_of_record'
args=list(q['gen_args']);args[args.index('--clock-landing')+1]=str(sd/Path(args[args.index('--clock-landing')+1]).name)
args[args.index('--hold-ff-margin')+1]='20'
env=os.environ.copy();env.update({str(k):str(v) for k,v in q['env'].items() if v is not None})
env.update(PYTHONDONTWRITEBYTECODE='1',OT_REPO_ROOT=str(src),OT_RT_CURRENT=str(rt))
env["OT_SIGNED_VIEW_SHA"]=str(sd/"signed_view_sha_kv.json")
env["OT_BIND_TIE_AUDIT"]="/srv/opentallas-scratch2/claude/kv-int-r4/c3/gate-current/bind/bind_tie_audit.json"
cmd=[sys.executable,'-I',str(p/'early_gen.py'),str(seed),str(rt/'tools/die_plan/gen.py'),'phys',str(sd/'CODEX_Y_HARD113.json'),'--out',str(p/'generated-bound'),'--rtl-root',str(src),'--types','kv3_pv_v7','--kit-rtl','kv3_pv_v7='+str(p/'rtl-early/filelist.f'),*args]
print(cmd,flush=True)
subprocess.run(cmd,env=env,check=True)
