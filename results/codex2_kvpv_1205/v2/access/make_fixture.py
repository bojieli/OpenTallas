import hashlib
import json
import re
from pathlib import Path

root = Path('/w')
kit = Path('/kit')
budget = json.loads((kit / 'budget.json').read_text())
taps = {r['port']: r for r in budget['clock']['core_taps'] if r['pin'] == 's1__clk[0]'}
assert len(taps) == 8
names = {r['inst'] for r in taps.values()}
source = (root / 'source.def').read_text()

def section(name):
    m = re.search(rf'(?ms)^{name} \d+ ;\n.*?^END {name}\s*$', source)
    return m.group().strip() if m else ''

def entries(name):
    s = section(name)
    return re.findall(r'(?ms)^[ \t]*-\s+(\S+)\s+(.+?)\s*;\s*$', s)

def filtered(name, rows):
    return f"{name} {len(rows)} ;\n" + ''.join(f"- {key} {s} ;\n" for key,s in rows) + f"END {name}"

components = {key:s for key,s in entries('COMPONENTS') if key in names}
pins = {key:s for key,s in entries('PINS') if key in taps or key in ('VDD','VSS')}
assert len(components) == 8 and len(taps.keys() & pins.keys()) == 8, (list(components),list(pins))
nets = dict(entries('NETS'))
pg = []
stats = {}
for key,s in entries('SPECIALNETS'):
    assert key in ('VDD','VSS'),key
    conns,body = s.split('+',1)
    keep=[]
    for inst,pin in re.findall(r'\(\s*(\S+)\s+(\S+)\s*\)',conns):
        if inst in names or inst == '*' or (inst == 'PIN' and pin in pins):
            keep.append(f'( {inst} {pin} )')
    pg.append((key,' '.join(keep) + ' +' + body))
    stats[key] = dict(pg_body_sha256=hashlib.sha256(body.encode()).hexdigest(),
                      new_paths=body.count('NEW'), connections=len(keep))
assert len(pg)==2 and all(r['new_paths']>0 for r in stats.values()), stats
rows=[]
generated=[]
for port,tap in taps.items():
    name,pin=tap['inst'],tap['pin']
    pos=re.search(r'\+ (?:FIXED|PLACED) \( (\d+) (\d+) \) (\S+)',components[name])
    xy=re.search(r'\+ (?:FIXED|PLACED) \( (\d+) (\d+) \)',pins[port])
    assert pos and xy and 'LAYER M7' in pins[port], (port,pins[port])
    assert f'( {name} {pin} )' in nets[port],(port,nets[port][:500])
    rule=re.search(r'\+ NONDEFAULTRULE \S+',nets[port])
    ndr=rule.group() if rule else ''
    generated.append((port,f'( PIN {port} ) ( {name} {pin} ) + USE CLOCK {ndr}'))
    rows.append(dict(port=port,name=name,pin=pin,x=int(pos[1]),y=int(pos[2]),orient=pos[3],px=int(xy[1]),py=int(xy[2]),ndr=ndr))
prefix=re.findall(r'(?m)^(?:VERSION |DIVIDERCHAR |BUSBITCHARS |UNITS |DIEAREA |TRACKS |GCELLGRID ).*?;$',source)
prefix.insert(3,'DESIGN v2_clock_eight ;')
sections=[section(key) for key in ('VIAS','NONDEFAULTRULES')]
out='\n'.join(prefix+sections+[filtered('COMPONENTS',components.items()),filtered('PINS',pins.items()),
            section('BLOCKAGES'),filtered('SPECIALNETS',pg),filtered('NETS',generated),'END DESIGN',''])
(root/'fixture.def').write_text(out)
(root/'inputs.json').write_text(json.dumps(dict(pins=rows,pg=stats,
    donor='v2/kit/run/results/asap7/dp_kv3_pv_v2/base/4_cts.odb',
    source_def_sha256=hashlib.sha256(source.encode()).hexdigest(),
    view_sha256=hashlib.sha256((kit/'macros/kv3_pv_pair.lef').read_bytes()).hexdigest()),indent=2)+'\n')
