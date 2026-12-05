# dump.py : env DB LAYER BOX="x1 y1 x2 y2"(um) MARG(um) OUT  -- dump all shapes on LAYER near BOX
import odb, os, sys
db=odb.dbDatabase.create(); odb.read_db(db, os.environ['DB'])
tech=db.getTech(); blk=db.getChip().getBlock(); U=blk.getDbUnitsPerMicron()
LN=os.environ['LAYER']; lay=tech.findLayer(LN)
bx=[int(round(float(v)*U)) for v in os.environ['BOX'].split(',')]; M=int(float(os.environ.get('MARG','0.3'))*U)
wx1,wy1,wx2,wy2=bx[0]-M,bx[1]-M,bx[2]+M,bx[3]+M
out=open(os.environ['OUT'],'w')
def P(*a): out.write('\t'.join(str(x) for x in a)+'\n')
P('#DBU',U,'block',blk.getName(),'layer',LN,'box',*bx)
def tr(f):
    try: return f()
    except Exception as e: return 'ERR:'+type(e).__name__
P('#RULE','width',lay.getWidth(),'spacing',lay.getSpacing(),'pitch',tr(lay.getPitch),'dir',tr(lay.getDirection),'rectonly',tr(lay.isRectOnly),'minwidth',tr(lay.getMinWidth),'area',tr(lay.getArea))
for r in tr(lay.getV54SpacingRules) if not isinstance(tr(lay.getV54SpacingRules),str) else []:
    P('#V54SP',r.getSpacing(), tr(lambda:r.getEol()), tr(lambda:r.getRange()))
for r in lay.getTechLayerSpacingEolRules():
    d={}
    for g in dir(r):
        if (g.startswith('get') or g.startswith('is')) and g not in('getImpl','getId','getObjName','getObjectType','getName','getDb','getTypeName','isValid','getDebugName'):
            v=tr(getattr(r,g))
            if v not in (0,False) and not str(v).startswith('ERR') and not str(v).startswith('<'): d[g]=v
    P('#EOL',d)
for r in lay.getTechLayerEolKeepOutRules():
    d={}
    for g in dir(r):
        if (g.startswith('get') or g.startswith('is')) and g not in('getImpl','getId','getObjName','getObjectType','getName','getDb','getTypeName','isValid','getDebugName'):
            v=tr(getattr(r,g))
            if v not in (0,False) and not str(v).startswith('ERR') and not str(v).startswith('<'): d[g]=v
    P('#EOLKO',d)
try:
    for p in odb.dbProperty.getProperties(lay): P('#PROP',p.getName(), tr(lambda:odb.dbStringProperty.getValue(p)) if hasattr(odb,'dbStringProperty') else '')
except Exception as e: P('#PROPERR',e)
def hit(a,b,c,d): return a<=wx2 and c>=wx1 and b<=wy2 and d>=wy1
def viaboxes(via,ox,oy):
    for b in via.getBoxes():
        l=b.getTechLayer()
        if l is not None and l.getName()==LN: yield (b.xMin()+ox,b.yMin()+oy,b.xMax()+ox,b.yMax()+oy)
nn=0
for net in blk.getNets():
    nn+=1; nm=net.getName()
    ndr=net.getNonDefaultRule(); nd=ndr.getName() if ndr else '-'
    w=net.getWire()
    if w:
        it=odb.dbWireShapeItr(); it.begin(w); s=odb.dbShape()
        while it.next(s):
            if not hit(s.xMin(),s.yMin(),s.xMax(),s.yMax()): continue
            if s.isVia():
                via=s.getTechVia() or s.getVia(); vb=via.getBBox()
                ox=s.xMin()-vb.xMin(); oy=s.yMin()-vb.yMin()
                for q in viaboxes(via,ox,oy): P('VIA',nm,nd,*q,via.getName())
            elif s.getTechLayer().getName()==LN: P('WIRE',nm,nd,s.xMin(),s.yMin(),s.xMax(),s.yMax(),'')
    for sw in net.getSWires():
        for sb in sw.getWires():
            if not hit(sb.xMin(),sb.yMin(),sb.xMax(),sb.yMax()): continue
            if sb.isVia():
                via=sb.getTechVia() or sb.getBlockVia(); vb=via.getBBox()
                ox=sb.xMin()-vb.xMin(); oy=sb.yMin()-vb.yMin()
                for q in viaboxes(via,ox,oy): P('SVIA',nm,nd,*q,via.getName())
            elif sb.getTechLayer().getName()==LN: P('SWIRE',nm,nd,sb.xMin(),sb.yMin(),sb.xMax(),sb.yMax(),sw.getWireType())
    if nd!='-' and (nm in os.environ.get('NETS','').split(',')):
        lr=ndr.getLayerRule(lay); P('#NDR',nm,nd,'width',lr.getWidth() if lr else None,'spacing',lr.getSpacing() if lr else None)
P('#nets',nn)
for inst in blk.getInsts():
    bb=inst.getBBox()
    if not hit(bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax()): continue
    xf=inst.getTransform(); m=inst.getMaster()
    for mt in m.getMTerms():
        it_=inst.findITerm(mt.getName()); n=it_.getNet() if it_ else None
        for mp in mt.getMPins():
            for b in mp.getGeometry():
                l=b.getTechLayer()
                if l is None or l.getName()!=LN: continue
                r=b.getBox(); xf.apply(r)
                if hit(r.xMin(),r.yMin(),r.xMax(),r.yMax()): P('IPIN',n.getName() if n else '(nc)',inst.getName()+'/'+mt.getName(),r.xMin(),r.yMin(),r.xMax(),r.yMax(),m.getName())
    for b in m.getObstructions():
        l=b.getTechLayer()
        if l is None or l.getName()!=LN: continue
        r=b.getBox(); xf.apply(r)
        if hit(r.xMin(),r.yMin(),r.xMax(),r.yMax()): P('IOBS','(obs)',inst.getName(),r.xMin(),r.yMin(),r.xMax(),r.yMax(),m.getName())
for bt in blk.getBTerms():
    for bp in bt.getBPins():
        for b in bp.getBoxes():
            l=b.getTechLayer()
            if l is not None and l.getName()==LN and hit(b.xMin(),b.yMin(),b.xMax(),b.yMax()): P('BPIN',bt.getNet().getName() if bt.getNet() else bt.getName(),bt.getName(),b.xMin(),b.yMin(),b.xMax(),b.yMax(),'')
for b in blk.getObstructions():
    bb=b.getBBox(); l=bb.getTechLayer()
    if l is not None and l.getName()==LN and hit(bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax()): P('BOBS','(obs)','-',bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax(),'')
try:
    for f in blk.getFills():
        if f.getTechLayer().getName()==LN:
            r=f.getRect()
            if hit(r.xMin(),r.yMin(),r.xMax(),r.yMax()): P('FILL','(fill)','-',r.xMin(),r.yMin(),r.xMax(),r.yMax(),'')
except Exception as e: P('#FILLERR',e)
P('#DONE'); out.close(); print('OT_DONE')
