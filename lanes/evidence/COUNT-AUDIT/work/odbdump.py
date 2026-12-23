import odb,os,json,gzip
x=json.loads(os.environ["OT_REC"])
r=dict(die=x['die'],unit=x['unit'],sha=x['sha'],bbox=None,pins={},error=None,src='odb')
db=odb.dbDatabase.create(); odb.read_db(db,'/in.odb'); b=db.getChip().getBlock(); u=float(b.getDefUnits()); a=b.getDieArea()
r['bbox']=[a.xMin()/u,a.yMin()/u,a.xMax()/u,a.yMax()/u]
for t in b.getBTerms():
    if t.getSigType() in ('POWER','GROUND'): continue
    for p in t.getBPins():
        for bx in p.getBoxes():
            r['pins'][t.getName().replace('\\','')]=[bx.getTechLayer().getName(),(bx.xMin()+bx.xMax())/2/u,(bx.yMin()+bx.yMax())/2/u]
            break
        break
open('/out/%s.json'%x['sha'],'w').write(json.dumps(r))
