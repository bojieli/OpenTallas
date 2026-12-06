import csv,re,sys,collections
from pathlib import Path
g=('u_bound.u_ist_o_slg_E_N_rsp_d1_p_0/','u_bound.u_bout_o_vport_E_N_vo_d4/','u_bound.u_bin_i_slg_E_N_rsp_d1/')
hits=collections.defaultdict(list)
for section in Path(sys.argv[1]).read_text().split('violation type:')[1:]:
 m=re.search(r'bbox = \(([-0-9.]+), ([-0-9.]+)\) - \(([-0-9.]+), ([-0-9.]+)\) on Layer M2\b',section)
 if not m:continue
 x,y=map(float,m.group(1,2))
 if y>20:continue
 for n in set(re.findall(r'net:(\S+)',section.splitlines()[1])):
  if n.startswith(g):hits[n].append((x,y))
with open('targets.tsv','w') as f:
 print('net\tmarkers\tx_um\ty_um',file=f)
 for n,xy in sorted(hits.items(),key=lambda kv:(-len(kv[1]),kv[0])):
  print(n,len(xy),round(sum(p[0] for p in xy)/len(xy),4),round(sum(p[1] for p in xy)/len(xy),4),sep='\t',file=f)
print('south hot nets',len(hits))
