# shape_probe.py -- ODB shapes under each DRC marker (FABLE-REVIEW-S81-PHYS probe.py, taken over unchanged by PHYSLOOP/CORE).
# Read-only.  env ODB RPT OUT [K = markers per marker class] [R = window um]:  ot-run ... openroad -no_splash -exit -python shape_probe.py
# phys_classify.py --shapes OUT reads the result.
import odb, os, re, collections
ODB=os.environ['ODB']; RPT=os.environ['RPT']; K=int(os.environ.get('K','2')); R=float(os.environ.get('R','0.30'))
db=odb.dbDatabase.create(); odb.read_db(db,ODB); blk=db.getChip().getBlock(); tech=db.getTech(); dbu=tech.getDbUnitsPerMicron()
out=open(os.environ['OUT'],'w')
def P(*a): out.write(' '.join(str(x) for x in a)+'\n'); out.flush()
txt=open(RPT,errors='replace').read()
v=re.findall(r'violation type: (.*)\n\s*srcs: (.*)\n(?:.*\n)*?\s*bbox = \(\s*([-\d.]+), ([-\d.]+)\s*\) - \(\s*([-\d.]+), ([-\d.]+)\s*\) on Layer (\S+)',txt)
def norm(s): return re.sub(r'\d+','#',s)
cls=collections.OrderedDict()
for m in v:
    k=(m[0],m[6],norm(m[1]))
    cls.setdefault(k,[]).append(m)
P('ODB',ODB,'markers',len(v),'classes',len(cls))
def um(r): return '(%.4f %.4f %.4f %.4f)'%(r.xMin()/dbu,r.yMin()/dbu,r.xMax()/dbu,r.yMax()/dbu)
def hit(r,b): return not (r.xMax()<b[0] or r.xMin()>b[2] or r.yMax()<b[1] or r.yMin()>b[3])
tracks={}
for tg in blk.getTrackGrids():
    l=tg.getTechLayer().getName()
    try:
        gx=[tg.getGridPatternX(i) for i in range(tg.getNumGridPatternsX())]; gy=[tg.getGridPatternY(i) for i in range(tg.getNumGridPatternsY())]
        tracks[l]=(gx,gy)
    except Exception as e: pass
macros=[i for i in blk.getInsts() if i.getMaster().isBlock()]
P('macros',len(macros))
snets=[n for n in blk.getNets() if n.isSpecial()]
def TR(inst,g):
    o=str(inst.getOrient()); ox,oy=inst.getOrigin()[:2]
    sx=-1 if o in ('MY','R180') else 1; sy=-1 if o in ('MX','R180') else 1
    xs=sorted((sx*g.xMin()+ox,sx*g.xMax()+ox)); ys=sorted((sy*g.yMin()+oy,sy*g.yMax()+oy))
    return odb.Rect(xs[0],ys[0],xs[1],ys[1])
def inst_shapes(inst,layer,b,want_obs=True):
    res=[]
    for mt in inst.getMaster().getMTerms():
        for mp in mt.getMPins():
            for g in mp.getGeometry():
                if g.getTechLayer() is None or g.getTechLayer().getName()!=layer: continue
                r=TR(inst,g)
                if hit(r,b): res.append(('IPIN',inst.getName()[-60:]+'/'+mt.getName(),um(r)))
    if want_obs:
        n=0
        for g in inst.getMaster().getObstructions():
            if g.getTechLayer() is None or g.getTechLayer().getName()!=layer: continue
            r=TR(inst,g)
            if hit(r,b):
                n+=1
                if n<=12: res.append(('OBS',inst.getName()[-60:],um(r)))
        if n>12: res.append(('OBS','... total',n))
    return res
def wire_shapes(net,layer,b):
    res=[]; w=net.getWire()
    if w is not None:
        dec=odb.dbWireDecoder(); dec.begin(w); cur=None; prev=None
        while True:
            op=dec.next()
            if op==odb.dbWireDecoder.END_DECODE: break
            if op in (odb.dbWireDecoder.PATH,odb.dbWireDecoder.JUNCTION,odb.dbWireDecoder.SHORT,odb.dbWireDecoder.VWIRE):
                cur=dec.getLayer(); prev=None
            elif op in (odb.dbWireDecoder.POINT,odb.dbWireDecoder.POINT_EXT):
                pt=dec.getPoint()[:2]
                if prev is not None and cur is not None and cur.getName()==layer:
                    hw=cur.getWidth()//2
                    r=odb.Rect(min(prev[0],pt[0])-hw,min(prev[1],pt[1])-hw,max(prev[0],pt[0])+hw,max(prev[1],pt[1])+hw)
                    if hit(r,b): res.append(('WIRE',net.getName()[-70:],um(r)))
                prev=pt
            elif op in (odb.dbWireDecoder.VIA,odb.dbWireDecoder.TECH_VIA):
                cur=dec.getLayer()
    for sw in net.getSWires():
        for sb in sw.getWires():
            if sb.isVia(): continue
            tl=sb.getTechLayer()
            if tl is None or tl.getName()!=layer: continue
            if hit(sb,b): res.append(('SWIRE',net.getName()[-70:],um(sb),sw.getWireType()))
    return res
for k,ms in cls.items():
    P('\n### CLASS',k[0],k[1],'count',len(ms),'srcs',k[2][:200])
    for m in ms[:K]:
        x1,y1,x2,y2=[float(q) for q in m[2:6]]; layer=m[6]
        b=(int((x1-R)*dbu),int((y1-R)*dbu),int((x2+R)*dbu),int((y2+R)*dbu))
        P('  MARKER',m[1][:260],'bbox',m[2:6],layer)
        for s in m[1].split():
            kind,nm=s.split(':',1)
            if kind=='net':
                n=blk.findNet(nm)
                if n is None: P('    net not found',nm); continue
                its=n.getITerms(); P('    NET',nm[-70:],'sig',n.getSigType(),'iterms',len(its),'bterms',len(n.getBTerms()),'ndr',n.getNonDefaultRule().getName() if n.getNonDefaultRule() else '-')
                for it_ in list(its)[:6]:
                    i=it_.getInst(); bb=i.getBBox()
                    P('      ITERM',i.getName()[-70:],it_.getMTerm().getName(),i.getMaster().getName(),um(bb),i.getOrient(), 'BLOCK' if i.getMaster().isBlock() else '')
                    if i.getMaster().isBlock():
                        for q in inst_shapes(i,layer,(b[0]-3*dbu,b[1]-3*dbu,b[2]+3*dbu,b[3]+3*dbu),False):
                            if q[1].endswith('/'+it_.getMTerm().getName()): P('        ',*q)
                for bt in n.getBTerms():
                    for bp in bt.getBPins():
                        for bx in bp.getBoxes(): P('      BTERM',bt.getName(),bx.getTechLayer().getName(),um(bx))
                for q in wire_shapes(n,layer,b)[:14]: P('      ',*q)
            elif kind=='inst':
                i=blk.findInst(nm)
                if i: P('    INST',nm[-70:],i.getMaster().getName(),um(i.getBBox()),i.getOrient())
        for i in macros:
            if hit(i.getBBox(),b):
                P('    MACRO-AT',i.getName()[-70:],i.getMaster().getName(),um(i.getBBox()),i.getOrient())
                for q in inst_shapes(i,layer,b)[:30]: P('      ',*q)
        for n in snets:
            for q in wire_shapes(n,layer,b)[:8]: P('      ',*q)
        for o in blk.getObstructions():
            bx=o.getBBox()
            if bx.getTechLayer().getName()==layer and hit(bx,b): P('      BLOCK-OBS',um(bx))
        if layer in tracks: P('    TRACKS',layer,'X',tracks[layer][0][:3],'Y',tracks[layer][1][:3])
P('DONE')
