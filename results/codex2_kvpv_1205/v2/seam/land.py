from pathlib import Path
import json,collections
p=Path(__file__).resolve().parent
pins={n:(int(x)/1000,int(y)/1000) for n,layer,x,y in [l.split() for l in (p/'check.tsv').read_text().splitlines()]}
rows=json.loads((p.parent/'seam-v3/graph.json').read_bytes())
stats={}
for dr in 'EW':
    lens=[];classes=collections.Counter()
    for bit in range(672):
        n=f'i_vport_{dr}_N_vo_d2[{bit}]';x,y=pins[n]
        for (xe,ye),m in rows[n][0].values():
            lens.append(abs(x-xe)+abs(y-ye));classes[m]+=1
    stats[dr]={'pins':672,'endpoint_classes':classes,'max_um':max(lens),'p90_um':sorted(lens)[(len(lens)*9-1)//10],'over405':sum(v>405 for v in lens)}
(p/'landing.json').write_text(json.dumps(stats,indent=2))
print(stats)
