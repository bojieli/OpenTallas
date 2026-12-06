import pathlib
import re
import shlex
import subprocess
import sys
import time

host = sys.argv[1]
root = pathlib.Path.cwd()
script = pathlib.Path(__file__).resolve().with_name('strict_merged.sh')
route = root / 'router/route.receipt'
checks = root / 'checks'
design = 'dp_kv3_pc_v1__cl23f6a148'
export = root / 'router/run/results/asap7' / design / 'base/6_final.def'
receipt = checks / 'merged.receipt'

def post(message):
    command = 'bash ~/coord/bin/post.sh CODEX2-KVPC ' + shlex.quote(message)
    return subprocess.run(['ssh','-n','-o','ConnectTimeout=90','intel2',command]).returncode == 0

while not receipt.exists():
    if export.is_file() and export.stat().st_size and 'ot-run: RAN' in route.read_text(errors='replace')[-3000:]:
        with receipt.open('x') as out:
            job = subprocess.Popen([str(pathlib.Path.home()/'.local/bin/ot-run'),'--hosts',host,'--dir',str(checks),'--threads','8','--mem','64','--','bash',str(script)],stdout=out,stderr=subprocess.STDOUT)
        break
    if 'ot-run: RAN' in route.read_text(errors='replace')[-3000:] and not export.exists():
        sys.exit(0)
    time.sleep(45)
while True:
    log = receipt.read_text(errors='replace')
    unit = re.search(r'admitted on \S+ as (oth-\S+)',log)
    if unit and post(f'{host} strict merged GDS DRC unit {unit[1]}, real PCC and PCF GDS, only ROM allowed empty. {receipt}'):
        break
    if not unit and 'ot-run: RAN' in log:
        sys.exit(1)
    time.sleep(30)
