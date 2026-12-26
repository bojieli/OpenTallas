# shift every M5 pin rectangle of the assumed UCIe PHY view by +0.012 um in x: view drawn on the platform M5 offset 0.012, plan kits use offset 0.024 (pitch / 2)
import re,sys
i,o,dx=sys.argv[1],sys.argv[2],float(sys.argv[3]); out=[]; lay=None; pin=None; n=0
for l in open(i):
    m=re.match(r'\s*PIN (\S+)',l); pin=m.group(1) if m else (None if re.match(r'\s*(END %s|OBS)\b'%re.escape(pin or '~'),l) else pin)
    m=re.match(r'\s*LAYER (\S+)',l); lay=m.group(1) if m else lay
    m=re.match(r'(\s*RECT )(\S+) (\S+) (\S+) (\S+)(.*)$',l)
    if m and pin and lay=='M5':
        l='%s%.3f %s %.3f %s%s\n'%(m[1],float(m[2])+dx,m[3],float(m[4])+dx,m[5],m[6]); n+=1
    out.append(l)
open(o,'w').writelines(out); print('shifted',n)
