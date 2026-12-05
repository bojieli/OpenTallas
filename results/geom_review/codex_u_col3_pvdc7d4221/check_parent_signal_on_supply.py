"""Check the macro supply-pin polygons inside the merged deck's pin-purpose allowance."""
import json
import os
import sys
from pathlib import Path
sys.path.insert(0,'/src')
from merged_net_witness_odb import ORIENT, block_of, owners, to_local
p = block_of('/input/parent.odb')
queries = []
tags = []
for inst in p.getInsts():
    m = inst.getMaster()
    if m.getName() != 'ot_v41_bf_col3_c':
        continue
    x,y = inst.getLocation()
    pose = (0,0,ORIENT[str(inst.getOrient())],m.getWidth(),m.getHeight())
    for name in ('VDD','VSS'):
        mt = m.findMTerm(name)
        assert inst.findITerm(name).getNet().getName() == name
        for port in mt.getMPins():
            for s in port.getGeometry():
                assert not s.isVia()
                # Mirroring about the master outline is self-inverse.
                box = to_local((s.xMin(),s.yMin(),s.xMax(),s.yMax()),pose)
                rect = tuple((v+d)*4 for v,d in zip(box,(x,y,x,y)))
                queries.append((s.getTechLayer().getName(),rect))
                tags.append((inst.getName(), name))
assert len(queries)==184, len(queries)
hits = owners(p,queries,True,layers={l for l,_ in queries},skip_nets=('VDD','VSS'))
foreign=[dict(inst=i,rail_supply=n,layer=l,bbox_quarter_nm=r,foreign=nets) for (i,n),(l,r),nets in zip(tags,queries,hits) if nets]
Path('/out/parent_signal_on_supply.json').write_text(json.dumps(dict(rails=len(hits),foreign=foreign),indent=1))
print('parent signals on COL3 supply rails',len(foreign),'of',len(hits))
