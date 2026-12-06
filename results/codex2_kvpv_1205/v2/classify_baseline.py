"""Locate the historical final two-dimensional overflow markers on a whole PV type."""
from collections import Counter
from pathlib import Path
import json
import re
import sys

kit = Path(sys.argv[1])
rpt = next((kit/'run/reports/asap7').glob('*/base/congestion.rpt'))
locations = []
for line in (kit/'macro_place.tcl').read_text().splitlines():
    m = re.search(r'-macro_name \{(.*?)\} -location \{([.\d]+) ([.\d]+)\}',line)
    if not m:
        continue
    name,x,y = m.groups()
    master = ('kv3_pv_pair' if 'u_pvg' in name else 'ot_qwen_tp8_pv_join_t' if 'u_pv_u' in name
              else 'kv_cland_w259_ns_fce84' if 'cland' in name else 'ot_sram_1r1w_128x256_m1_r2c2')
    w,h = map(float,re.search(r'\bSIZE ([.\d]+) BY ([.\d]+)',(kit/'macros'/f'{master}.lef').read_text()).groups())
    locations.append((name,float(x),float(y),w,h))
weight = 0
total = 0
bins, macro, direction, capacity = (Counter() for _ in range(4))
for line in rpt.open():
    if line.startswith('violation type:'):
        axis = line.split(':')[-1].split()[0]
    elif 'comment: capacity:' in line:
        cap,use,weight = map(int, re.findall(r':(\d+)',line))
        assert use-cap == weight
    elif 'bbox = ' in line:
        x1,y1,x2,y2 = map(float,re.findall(r'[\d.]+',line))
        x,y = (x1+x2)/2, (y1+y2)/2
        bins[f'{int(x//50)*50},{int(y//50)*50}'] += weight
        boxes=[n for n,l,b,w,h in locations if l<=x<=l+w and b<=y<=b+h]
        macro[','.join(boxes) or 'outside'] += weight
        capacity['zero' if cap==0 else 'positive'] += weight
        direction[axis]+=weight
        total+=weight
print(json.dumps(dict(source=str(rpt),sum_2d_marker_excess=total,direction=direction,capacity=capacity,macros=macro,top_50um_bins=bins.most_common(15)),indent=2))
