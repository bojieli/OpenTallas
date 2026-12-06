from pathlib import Path
import sys
import re
import time
import shlex
import subprocess
root=Path.cwd()
host=sys.argv[1]
checks=root/'checks'
route=root/'router/route.receipt'
base=root/'router/run/results/asap7/dp_kv3_pc_v1__cl23f6a148/base'
receipt=checks/'guided.receipt'
def post(msg):
    return subprocess.run(['ssh','-n','-o','ConnectTimeout=90','intel2','bash ~/coord/bin/post.sh CODEX2-KVPC '+shlex.quote(msg)]).returncode==0
while not receipt.exists():
    pre=(base/'grt_pre_repair_timing.txt').exists()
    # Use the timestamp from the completed GRT stage to avoid a partly written ODB.
    complete=bool(list((root/'router/run/logs/asap7/dp_kv3_pc_v1__cl23f6a148/base').glob('5_1_grt.json'))) and (base/'5_1_grt.odb').is_file()
    if pre or complete:
        name='grt_pre_repair.odb' if pre else '5_1_grt.odb'
        with receipt.open('x') as out:
            p=subprocess.Popen([str(Path.home()/'.local/bin/ot-run'),'--hosts',host,'--dir',str(checks),'--threads','8','--mem','32','--','bash',str(Path(__file__).with_name('guided_sta.sh').resolve()),name],stdout=out,stderr=subprocess.STDOUT)
        break
    if route.exists() and 'ot-run: RAN' in route.read_text(errors='replace')[-1000:]: sys.exit(0)
    time.sleep(45)
reported=False
while True:
    s=receipt.read_text(errors='replace')
    m=re.search(r'admitted on \S+ as (oth-\S+)',s)
    if m and not reported: reported=post(f'RUN {host} {m[1]} guided TT STA, {receipt}. Global-route estimate; detailed-route milestone tracked separately.')
    if 'ot-run: RAN' in s and (not m or reported):
        log=checks/'guided.log'
        rows=[x for x in log.read_text(errors='replace').splitlines() if 'OT_TT_SETUP_REPAIR measure' in x] if log.exists() else []
        if post(f'{host} {receipt}: '+(rows[-1]+' with global-route RC' if rows else 'no valid global-route timing measurement')): break
    time.sleep(45)
