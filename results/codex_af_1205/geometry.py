from pathlib import Path
from decimal import Decimal
import json,re,subprocess
root=Path(__file__).resolve().parent
results=[]
for lane,bit in [(0,423),(1,546)]:
 top=f'qfd_qc_su_lane_w_l{lane}'
 lef=(root/'parent9'/(top+'.lef')).read_text()
 orig={}
 for name,body in re.findall(r'  PIN (\S+)\n(.*?)  END \1\n',lef,re.S):
  if name=='clk' or name.startswith('c_i['):
   rect=re.search(r'LAYER (\w+) ;\s*RECT\s+([\d. -]+) ;',body)
   orig[name]=(rect[1],tuple(int(Decimal(x)*1000) for x in rect[2].split()))
 pins={}
 proc=subprocess.Popen(['zstdcat',next(root.glob(top+'__*/6_final.def.zst'))],stdout=subprocess.PIPE,text=True)
 found=False;lines=[]
 for line in proc.stdout:
  if line.startswith('UNITS DISTANCE MICRONS'):assert line.split()[3]=='1000'
  if line.startswith('PINS '):found=True
  if found:lines.append(line)
  if line.startswith('END PINS'):break
 proc.stdout.close();proc.wait()
 for b in ''.join(lines).split(';'):
  m=re.search(r'\s- (c_i\[\d+\]|clk) \+ NET',b)
  if not m:continue
  rect=re.search(r'\+ LAYER (\w+) \( (-?\d+) (-?\d+) \) \( (-?\d+) (-?\d+) \)',b)
  loc=re.search(r'\+ (?:FIXED|PLACED) \( (-?\d+) (-?\d+) \) N\b',b)
  assert rect and loc
  x,y=map(int,loc.groups())
  pins[m[1]]=(rect[1],tuple(int(v)+o for v,o in zip(rect.groups()[1:],[x,y,x,y])))
 assert len(orig)==len(pins)==761
 same=[p for p in orig if orig[p]==pins[p]]
 results.append(dict(lane=lane,compared=len(orig),exact_matches=len(same),mismatches=[p for p in orig if p not in same],clock_match='clk' in same,reported_bit_match=f'c_i[{bit}]' in same))
print(json.dumps(results))
