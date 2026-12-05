from pathlib import Path
from collections import defaultdict
import re,json
top=Path('kit/slw_su_l0__cl1a1c1f8f/6_final.v')
out=Path('clean')
text=top.read_text()
pattern=r'(?m)^( BUFx\w+_ASAP7_75t_R )(cland_fwd_fclk_out_\w+)( \()'
cells=re.findall(pattern,text)
names={name for _,name,_ in cells}
assert len(names)==len(cells)==8
newname=lambda n:n+'_AO_instance'
assert all(newname(n) not in text for n in names)
new=re.sub(pattern,lambda m:m[1]+newname(m[2])+m[3],text)
assert all(re.search(r' wire '+n+r';',new) for n in names)
assert new.replace('_AO_instance','')==text
(out/'parent.v').write_text(new)
mapids={};kinds=defaultdict(set);src=Path('stitch/die.core.spef')
for line in src.open():
    if m:=re.match(r'^\*(\d+) (cland_fwd_fclk_out_\w+)\s*$',line):
        if m[2] in names:mapids[m[1]]=m[2]
    elif line.startswith(('*D_NET ','*I ')):
        m=re.match(r'^(\*D_NET|\*I) \*(\d+)\b',line)
        if m and m[2] in mapids:kinds[m[2]].add(m[1])
for name in names:
    assert sorted(sorted(kinds[i]) for i,n in mapids.items() if n==name)==[['*D_NET'],['*I']]
with (out/'parent.spef').open('w') as dest,src.open() as stream:
    for line in stream:
        m=re.match(r'^\*(\d+) (cland_fwd_fclk_out_\w+)\s*$',line)
        if m and kinds[m[1]]=={'*I'}:line=line.replace(m[2],newname(m[2]))
        dest.write(line)
kid=Path('kit/qfd_qc_su_lane_w_l1/6_final.v')
text=kid.read_text()
new,removed=re.subn(r'(?m)^ DECAP\w+_ASAP7_75t_R FILLER_\w+ \(\);\n','',text)
assert removed>0
(out/'lane1.v').write_text(new)
print('Instance/net names disambiguated:',len(names),'Unconnected physical-only decaps omitted:',removed)
for c,d in [('FF','min'),('TT','max')]:
    base=Path('flat_FF.tcl' if c=='FF' else 'primary_TT.tcl').read_text().split(f'set delay {d}\n')[0]
    base=base.replace(str(top),'clean/parent.v').replace(str(kid),'clean/lane1.v').replace('stitch/die.core.spef','clean/parent.spef')
    base=base.replace('_'+c+'_*.lib.gz ../','_'+c+'_nldm_211120.lib.gz ../')
    (out/f'{c}.tcl').write_text(base+f'set delay {d}\n'+Path('internal_paths.tcl').read_text())
