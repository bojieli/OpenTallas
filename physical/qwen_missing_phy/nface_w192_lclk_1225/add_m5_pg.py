# assumed UCIe PHY view: VDD / VSS get vertical M5 stripes (0.120 wide, pitch 4.32, y 1.0..776.6, below the signal pin row at 777.408) so the parent's M6 straps can land
import re,sys
i,o=sys.argv[1:]; t=open(i).read(); n={}
for net,c0 in(('VSS',2.064),('VDD',2.256)):
    m=re.search(r'(  PIN %s\n.*?PORT\n)(.*?)(    END\n  END %s\n)'%(net,net),t,re.S); assert m,net
    r=[]; k=0
    while c0+4.32*k+0.06<777.1: x=c0+4.32*k; r.append('      RECT %.3f 1.000 %.3f 776.600 ;\n'%(x-.06,x+.06)); k+=1
    n[net]=k; t=t[:m.end(2)]+'      LAYER M5 ;\n'+''.join(r)+t[m.start(3):]
open(o,'w').write(t); print(n)
