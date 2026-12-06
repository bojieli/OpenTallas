"""Post evidence from the finished native jobs and keep the lane current during extraction."""
import json
import re
import subprocess
import sys
import time
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

arm = sys.argv[1]
if arm not in {'m5', 'combined'}:
    raise SystemExit('expected an owned t13 candidate')
root = Path(__file__).resolve().parent.parent / arm

def post(message):
    stamp = datetime.now(ZoneInfo('America/Los_Angeles')).strftime('%F %R %Z')
    line = f'- {stamp} t13 {arm} on epyc9: {message}\n'
    call = subprocess.run(['ssh','-o','ConnectTimeout=90','intel2','cat >> ~/coord/lanes/posts/CODEX2-SERDES.md'], input=line,text=True)
    return call.returncode == 0

def last_record(path):
    if not path.is_file():
        return ''
    with path.open('rb') as stream:
        stream.seek(0,2)
        stream.seek(max(0,stream.tell()-4096))
        lines=stream.read().decode(errors='replace').splitlines()
    endings=[s for s in lines if s.startswith(('ot-run: RAN','ot-run: NOT','ot-heavy: payload'))]
    return endings[-1][:200] if endings else 'running or awaiting admission'

def report():
    steps=('export','TT','FF','drc','native','merged')
    status={step:last_record(root/f'job_{step}.log') for step in steps}
    information=[f'{step} {s}' for step,s in status.items() if s]
    for path, keys in [('5_2_route.json',('detailedroute__route__drc_errors','route__drc_errors')),('merged/verdict.json',('new_hardcore','new_parent','new_unchecked','empty_allowed')),('signoff/short_scan/short_scan.json',('shorts','net_pairs','shapes'))]:
        try:
            data=json.loads((root/path).read_text())
            values={k:data[k] for k in keys if k in data and not isinstance(data[k], dict)}
            if values:
                information.append(f'{path} {values}')
        except (OSError,ValueError):
            pass
    if (root/'check_drc.rpt').exists() and 'SERDES_CHECK_DONE' in (root/'job_drc.log').read_text(errors='replace'):
        with (root/'check_drc.rpt').open() as f:
            count=sum(x.startswith('violation type:') for x in f)
        information.append(f'fresh full drt::check_drc markers {count}')
    return '. '.join(information)

while not (root/'job_export.log').exists():
    time.sleep(45)
pid=int((root/'follow.pid').read_text())
while Path(f'/proc/{pid}').exists():
    if post(report()):
        time.sleep(1800)
    else:
        time.sleep(60)
post(report())
