"""Report measured extracted setup, or a routed setup milestone, for this host."""
import json
import math
from pathlib import Path
import re
import shlex
import subprocess
import sys
import time

host=sys.argv[1]
root=Path.cwd()
row='dp_kv3_pc_v1__cl23f6a148/base'
kit=root/'router'
base=kit/'run/results/asap7'/row
metric=kit/'run/logs/asap7'/row/'5_2_route.json'
record=root/'checks/signoff/signoff.json'
receipt=kit/'route.receipt'
lane='CODEX2-KVPC'

def hub(script):
    return subprocess.run(['ssh','-n','-o','ConnectTimeout=90','intel2',script]).returncode

def post(message):
    return hub('bash ~/coord/bin/post.sh CODEX2-KVPC '+shlex.quote(message))

unit=None
while not unit:
    if receipt.is_file():
        m=re.search(r'admitted on \S+ as (oth-\S+)',receipt.read_text(errors='replace')[:12000])
        if m: unit=m[1]
    if not unit: time.sleep(45)
if host in ('epyc10','epyc13'):
    while post(f'RUN {host} {unit}, 833 ps branchhold route. Durable {receipt}.'):
        time.sleep(60)
while not record.exists():
    if receipt.is_file() and 'ot-run: RAN' in receipt.read_text(errors='replace')[-512:] and not (base/'6_final.spef').exists():
        sys.exit(0)
    time.sleep(60)
time.sleep(2)
s=json.loads(record.read_text())
tt=s['corners']['tt']
assert tt['done'] and tt['rc']==0 and not tt['errors'] and tt['parasitics']=='spef'
assert Path(s['inputs']['odb'])==base/'6_final.odb' and Path(s['inputs']['spef'])==base/'6_final.spef'
assert (base/'5_2_route.odb').is_file() and all((base/f).stat().st_size>0 for f in ['6_final.odb','6_final.spef'])
clock=re.search(r'^create_clock -name clk -period ([0-9.]+)',(kit/'constraint.sdc').read_text(),re.M)
assert clock and float(clock[1])==833 and s['policy']['period_ps']==833
setup=s['checks']['setup_tt']
assert setup['verdict'] in ('PASS','FAIL') and math.isfinite(setup['wns_ps'])
drc=json.loads(metric.read_text())['detailedroute__route__drc_errors']
msg=f"833 ps kv3_pc_v1, extracted TT WNS {setup['wns_ps']:.6f} ps, router DRC {drc}, unit {unit}. {host}:{record}. FF, fresh DRC, all-layer shorts, merged DRC and export receipts evaluated independently."
if setup['wns_ps']>=-42:
    key='MILESTONE kv3_pc_v1 routed setup at 833 ps'
    # One milestone for the first qualified form, serialized across route hosts.
    inner='if ! grep -Fq '+shlex.quote(key)+' "$HOME/coord/lanes/posts/MILESTONES.md"; then bash "$HOME/coord/bin/milestone.sh" CODEX2-KVPC '+shlex.quote(key+' | '+msg)+'; fi'
    while hub('flock "$HOME/coord/lanes/posts/.CODEX2-KVPC-milestone.lock" bash -c '+shlex.quote(inner)):
        time.sleep(60)
while post(msg):
    time.sleep(60)
