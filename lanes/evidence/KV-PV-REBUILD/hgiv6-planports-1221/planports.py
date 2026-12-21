# usage: planports.py PLAN UNITS.json OUT.json.gz   (units = [[unit, kind, module, pins_files, outline]])
import sys,json,gzip,os
from pathlib import Path
RT='/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/hgi-reset-1217/strict1/strict3/tree/tools/die_plan'; sys.path.insert(0,RT)
import schema as S, gen_phys as G, pin_sites as PS, real_views as RV
plan=sys.argv[1]; P=S.Plan(json.loads(Path(plan).read_text()),plan)
out={}
def find(f):
    b=os.path.dirname(plan)
    while b and b!='/':
        q=os.path.join(b,f)
        if os.path.isfile(q): return q
        b=os.path.dirname(b)
for unit,kind,mod,pins_files,outline in json.load(open(sys.argv[2])):
    o=dict(outline=None,pins={},errors=[])
    try:
        if kind=='type':
            if unit not in P.types: o['errors'].append('type not in plan')
            else:
                o['outline']=list(P.types[unit]['outline_um'])
                try:
                    for bus,bit,layer,x,y,face in G.type_pins(P,unit):
                        o['pins']['%s[%s]'%(bus,bit if bit is not None else 0)]=[layer,x,y,face]
                except Exception as e: o['errors'].append('bus pins: %s'%str(e)[:150])
                try:
                    for n,layer,x,y,src in PS.type_pins(P,unit):
                        o['pins'].setdefault(n if n.endswith(']') else n+'[0]',[layer,x,y,src])
                except Exception as e: o['errors'].append('interior pins: %s'%str(e)[:150])
        else:
            o['outline']=outline
            for f in (pins_files or [])[:1]:
                q=find(f)
                if not q: o['errors'].append('pins file missing '+f); continue
                for n,(layer,x,y) in RV._canon_rows(json.load(open(q))).items():
                    o['pins'][n if n.endswith(']') else n+'[0]']=[layer,x*RV.NM,y*RV.NM,'core']
    except Exception as e:
        o['errors'].append('%s: %s'%(type(e).__name__,str(e)[:150]))
    out[unit]=o
with gzip.open(sys.argv[3],'wt') as f: json.dump(out,f)
print('units',len(out),'with pins',sum(bool(v['pins']) for v in out.values()),'errors',sum(bool(v['errors']) for v in out.values()))
for u,v in [(u,v) for u,v in out.items() if v['errors']][:5]: print(' ',u,v['errors'][:2])
