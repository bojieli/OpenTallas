"""Compare actual sequential clock-root tap and local clock net on all candidate FFs."""
import json,re,collections
from pathlib import Path
import odb
rx=re.compile(r'u_bound\.(u_(?:bin_i_vport_[EW]_N_vo_d3_p|ist_o_vport_[EW]_N_vo_\d+|bout_o_vport_[EW]_N_vo))/(?:q\\?\[(\d+)\\?\]\$_DFF_P_|eq\$_DFF_PN0_)$')
def scan(path):
    db=odb.dbDatabase.create();odb.read_db(db,path);b=db.getChip().getBlock();memo={}
    def roots(net):
        if net.getId() not in memo:
            rr={t.getName() for t in net.getBTerms() if str(t.getIoType())=='INPUT'}
            for t in net.getITerms():
                if str(t.getIoType())!='OUTPUT':continue
                i=t.getInst()
                if i.getMaster().isBlock():
                    rr.add(i.getName()+'.'+t.getMTerm().getName());continue
                for p in i.getITerms():
                    if str(p.getIoType())=='INPUT' and str(p.getSigType()) not in ('POWER','GROUND') and p.getNet():
                        rr.update(roots(p.getNet()))
            memo[net.getId()]=rr
        return memo[net.getId()]
    groups={}
    for i in b.getInsts():
        m=rx.fullmatch(i.getName())
        if not m:continue
        cp=[p for p in i.getITerms() if p.getMTerm().getName() in ('CLK','CK','CP','C','clk')]
        assert len(cp)==1,(i.getName(),[p.getMTerm().getName() for p in i.getITerms()])
        net=cp[0].getNet(); root,=roots(net)
        groups[m[1],int(m[2]) if m[2] else 671]=[net.getName(),root]
    return groups
base=scan('/seed/4_cts.odb');legal=scan('/out/legal.odb')
assert base==legal and len(base)==5376
result={'total_checked_FFs':len(base),'changed_local_clock_nets':0,'changed_root_taps':0,'banks':{}}
for dr,ct in [('E',1),('W',3)]:
    bus=f'o_vport_{dr}_N_vo'
    banks=[f'u_bin_i_vport_{dr}_N_vo_d3_p']+[f'u_ist_{bus}_{n}' for n in range(ct)]+['u_bout_'+bus]
    result['banks'][dr]=[dict(bank=name,taps=collections.Counter(base[name,bit][1] for bit in range(672))) for name in banks]
Path('/out/taps.json').write_text(json.dumps(result,indent=2))
print(result)
