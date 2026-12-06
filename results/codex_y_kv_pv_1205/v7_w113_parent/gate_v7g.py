from pathlib import Path
import json,os,shlex,sys
root=Path.cwd(); g=Path('/srv/opentallas-scratch2/claude/PV-CONG/gate_v7g')
release=json.loads((g/'ROW-READY.json').read_bytes())
cmd=shlex.split(release['cmd'])
assert '--cow' in cmd and '--local' in cmd and cmd[cmd.index('--types')+1]=='kv3_pv_v7'
for k,v in [('--out',str(root/'gate')),('--plan-name','plan_row_CODEX_Y_W113.json'),('--lane','CODEX-Y')]:
    cmd[cmd.index(k)+1]=v
rt=release['rt']['path'];tree=release['src_tree']['path']
cmd+=['--row',f'script:{root}/row.py::{{in}} {{out}} {{report}} --rt {rt} --model {root}/model --rtl {g}/bind/rtl/kv3_pv_v7_part.sv --tree {tree}']
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OT_ROW_GATE_CACHE='0')
print(shlex.join(cmd),flush=True)
os.execve(sys.executable,[sys.executable,'-I','-B',*cmd],env)
