from pathlib import Path
import re
p=Path(__file__).parent
cuts=set()
for path in (p.parent/'drive2/fail.rpt').read_text().split('Startpoint:')[1:]:
    launch=path.strip().splitlines()[0]
    if not ('.lpc_status' in launch or '.u_lpad_i_host_' in launch): continue
    if float(re.search(r'(-?[\d.]+)\s+slack', path)[1])>=-38:continue
    for line in path.split('data arrival time',1)[0].splitlines():
        m=re.search(r'[\^v]\s+(\S+)/(\S+) \((\S+)\)',line)
        if not m:continue
        name,pin,master=m.groups()
        if name==launch or master.startswith(('BUFx','INVx')):continue
        cuts.add((launch,name,pin))
        break
(p/'cuts.tsv').write_text(''.join('\t'.join(row)+'\n' for row in sorted(cuts)))
print('cut pins',len(cuts))
