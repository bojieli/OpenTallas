import re,math
from pathlib import Path
src=Path('/m/6_final.def')
f=Path('/m/reset/fixture')
name='net66599'
with Path('/h/r1/route.guide').open() as inp:
 for ln in inp:
  if ln.strip()==name:break
 assert next(inp).strip()=='('
 guide=[]
 for ln in inp:
  if ln.strip()==')':break
  guide.append(ln)
(f/'input.guide').write_text(name+'\n(\n'+''.join(guide)+')\n')
g=[list(map(int,l.split()[:4])) for l in guide]
bounds=[(min(a[d] for a in g)//3990-1)*3990 for d in (0,1)]+[(max(a[d] for a in g)//3990+2)*3990 for d in (2,3)]
net=[]; tracks=[]; components=[]; cells=False; capture=False
component=re.compile(r'^\s*- (\S+) (\S+) .*?\+ (?:PLACED|FIXED|COVER) \( (\d+) (\d+) \)')
with src.open() as inp:
 for ln in inp:
  if ln.startswith('TRACKS '):
   _,ax,at,_,_,_,step,_,layer,_=ln.split();d=int(ax=='Y');step=int(step);at=int(at)
   at+=max(0,math.ceil((bounds[d]-at)/step))*step
   count=(bounds[d+2]-at)//step+1;tracks.append(f'TRACKS {ax} {at} DO {count} STEP {step} LAYER {layer} ;\n')
  elif ln.startswith('COMPONENTS '):cells=True
  elif ln.startswith('END COMPONENTS'):cells=False
  elif cells:
   m=component.match(ln)
   if not m:continue
   inst,master,x,y=m.groups();x=int(x);y=int(y)
   if bounds[0]<=x<=bounds[2] and bounds[1]<=y<=bounds[3] and not (master.startswith('FILL') or master.startswith('TAP')):components.append(ln)
  elif ln.startswith('    - '+name+' '):capture=True
  elif capture and ln.startswith('    - '):break
  if capture:net.append(ln)
assert len(net)>5 and len(components)>5,(net,components)
text=''.join(net)
cellnames={l.split()[1] for l in components}
assert not set(re.findall(r'\( (\S+) (?:RESETN|Y) \)',text))-cellnames
x,y,xx,yy=bounds
header='VERSION 5.8 ;\nDIVIDERCHAR "/" ;\nBUSBITCHARS "[]" ;\nDESIGN reset_control ;\nUNITS DISTANCE MICRONS 1000 ;\n'
grid=f'GCELLGRID X {x} DO {(xx-x)//570} STEP 570 ;\nGCELLGRID Y {y} DO {(yy-y)//570} STEP 570 ;\n'
out=header+f'DIEAREA ( {x} {y} ) ( {xx} {yy} ) ;\n'+''.join(tracks)+grid+f'COMPONENTS {len(components)} ;\n'+''.join(components)+'END COMPONENTS\nNETS 1 ;\n'+text+'END NETS\nEND DESIGN\n'
(f/'input.def').write_text(out)
print('FIXTURE',bounds,len(components),len(guide),len(net))
