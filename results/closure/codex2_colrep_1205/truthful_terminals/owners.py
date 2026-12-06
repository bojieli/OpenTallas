import json,sys
from pathlib import Path
sys.path.insert(0,'/lane/fullcheck/source/tool')
from merged_net_witness_odb import block_of,owners
rows=json.loads(Path('changes.json').read_text())
for master in sorted({r['master'] for r in rows}):
 b=block_of('/lane/merged/cores/'+master+'.odb'); subset=[r for r in rows if r['master']==master]
 # Query the full interior (0.5 nm inset to eliminate adjacent-boundary owners).
 qs=[(r['layer'],[4*c+(2 if i<2 else -2) for i,c in enumerate(r['rect'])]) for r in subset]
 actual=owners(b,qs,True,{'M4','M5'})
 for r,got in zip(subset,actual):
  r['actual']=got
  assert list(got)==[b.findBTerm(r['pin']).getNet().getName()],r
Path('owners.json').write_text(json.dumps(rows,indent=1))
print("EXACT_SAME_OWNER",len(rows),flush=True)
