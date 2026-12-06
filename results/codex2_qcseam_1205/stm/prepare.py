"""Build a parent cut with existing routed interface models. Flip only the falling
write-side flops in rings carrying specified SC->STM channels, including write
control. Read-side logic and reset synchronizers keep their production edge."""
import collections, hashlib, json, os, re, subprocess, sys
from pathlib import Path
ROOT=Path('/srv/opentallas-scratch2/claude')
P=ROOT/'PARENT-HOLD/qc'
D=Path.cwd()
instances=sys.argv[1].split(',')
ids=[f'sl_{r}_{t}' for r in instances for t in ['sc','stm']]
subprocess.run(['python3',str(ROOT/'QC-SEAMS/pairs.py'),str(D/'cut'),','.join(ids)],check=True)
top=(D/'cut/top.v').read_text()
models=dict(re.findall(r'^    (\S+) (\S+) \($',top,re.M))
types={i:t for t,i in re.findall(r'^    (\S+) (\S+) \($',top,re.M)}
groups=collections.defaultdict(set)
for fn in sorted((P/'cl').glob('*/run/die_sta.json')):
    j=json.loads(fn.read_text())
    for s,st in j['corners']['TT']['seams'].items():
        cap=s.split('->')[1].split('/')[0]
        if cap in ids and cap.endswith('_stm') and (st.get('max') or {}).get('worst',1)<-42:
            groups[types[cap]].add(s.split('/')[1])
# The partial parent assembler aliases absent forwarded clocks to primary clk.
# When their real drivers are missing from this cut, disconnect those inputs.
omitted=[]
def drop(m):
    omitted.append(m[1])
    return f'.{m[1]}()'
top=re.sub(r'\.(fclk_in_\w+)\(clk\)',drop,top)
(D/'cut/top.v').write_text(top)
(D/'libs').symlink_to(P/'libs',target_is_directory=True)
changed={}
for t in sorted(set(types.values())):
    src=P/'parts'/t
    dst=D/'parts'/t
    dst.mkdir(parents=True)
    if t not in groups:
        for f in src.iterdir(): (dst/f.name).symlink_to(f)
        continue
    for f in src.iterdir():
        if f.name!='6_final.v': (dst/f.name).symlink_to(f)
    counts=collections.Counter()
    with (src/'6_final.v').open() as fi,(dst/'6_final.v').open('w') as fo:
        for line in fi:
            m=re.match(r'  DFFLQNx[123]_ASAP7_75t_[RL] \\u_bound\.u_cland_(\w+)/u_ring\.',line)
            if m and m[1] in groups[t] and 'fclk_in_' in line:
                line=line.replace('  DFFLQN','  DFFHQN',1)
                counts[m[1]]+=1
            fo.write(line)
    assert counts.keys()==groups[t],(t,counts,groups[t])
    changed[t]=dict(counts)
(D/'changes.json').write_text(json.dumps(dict(changes=changed,disconnected_unprovided_fclk=omitted),indent=2)+'\n')
