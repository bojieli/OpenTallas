"""Predict timing with extracted RC on retained wires and GRT RC on changed nets."""
from pathlib import Path
import re

def canonical(name):
    return name.replace('\\','')

def sections(path):
    raw=Path(path).read_text()
    head,*blocks=raw.split('\n*D_NET ')
    mapping={}
    if '*NAME_MAP\n' in head:
        table=head.split('*NAME_MAP\n',1)[1].split('\n*PORTS',1)[0]
        for line in table.splitlines():
            m=re.fullmatch(r'(\*\d+)\s+(.+)',line.strip())
            if m:mapping[m[1]]=m[2]
    result={}
    for block in blocks:
        name=block.split(maxsplit=1)[0]
        net=canonical(mapping.get(name,name))
        if net in result:raise ValueError(f'duplicate net {net!r}')
        result[net]=block
    return head,mapping,result

ex_header,ex_names,ex=sections('seed_extracted.spef')
gr_header,gr_names,gr=sections('guide_estimate.spef')
assert not gr_names and '*C_UNIT 1 FF' in gr_header and '*R_UNIT 1 KOHM' in gr_header
assert '*C_UNIT 1 PF' in ex_header and '*R_UNIT 1 OHM' in ex_header
assert '*DIVIDER /' in ex_header and '*DIVIDER /' in gr_header
retained={canonical(n) for n in Path('physically_routed.txt').read_text().splitlines()}
fixed=retained & ex.keys()
estimated=gr.keys()-fixed
def translated(block):
    first,*rest=block.splitlines()
    name,cap=first.split()
    yield name+' '+format(float(cap)*0.001,'.12g')
    mode=''
    for line in rest:
        fields=line.split()
        if line.startswith('*'):
            if line in ('*CAP','*RES','*CONN','*END'):mode=line
            if mode=='*CONN' and '*L' in fields:
                k=fields.index('*L')+1;fields[k]=format(float(fields[k])*.001,'.12g');line=' '.join(fields)
        elif fields and mode in ('*CAP','*RES'):
            fields[-1]=format(float(fields[-1])*(.001 if mode=='*CAP' else 1000),'.12g')
            line=' '.join(fields)
        yield line
with Path('mixed_predicted.spef').open('w') as out:
    out.write(ex_header.rstrip()+'\n')
    for n,raw in ex.items():
        if n in fixed:out.write('\n*D_NET '+raw.rstrip()+'\n')
    for n,raw in gr.items():
        if n in estimated:out.write('\n*D_NET '+'\n'.join(translated(raw)).rstrip()+'\n')
print(f'AC_MIX retained_extracted={len(fixed)} changed_or_unextracted_estimated={len(estimated)} old_only_removed={len(ex.keys()-fixed-gr.keys())} intact_without_extracted={len(retained-ex.keys())}')
