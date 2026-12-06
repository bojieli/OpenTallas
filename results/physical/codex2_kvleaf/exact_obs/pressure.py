"""Same-layer track crossings at original congestion sample locations, with physical pin/PG exclusions."""
import argparse,bisect,json,re,sqlite3
from pathlib import Path
from collections import Counter,defaultdict
class Spatial:
    def __init__(self):
        self.c=sqlite3.connect(':memory:')
        self.tables={}
    def load(self,key,boxes):
        name='r'+str(len(self.tables))
        self.c.execute(f'create virtual table {name} using rtree_i32(id,x0,x1,y0,y1)')
        self.c.executemany(f'insert into {name} values (null,?,?,?,?)',((x0,x1,y0,y1) for x0,y0,x1,y1 in boxes))
        self.tables[key]=name
    def hits(self,key,r):
        return bool(self.c.execute(f'select 1 from {self.tables[key]} where x0<? and x1>? and y0<? and y1>? limit 1',(r[2],r[0],r[3],r[1])).fetchone())
def material(path):
    group=None; layer=None; out=defaultdict(list)
    for ln in path.open():
        tok=ln.strip().split()
        if not tok: continue
        if tok[0]=='OBS': group='obs';layer=None
        elif tok[0]=='PIN': group='pin';layer=None
        elif tok[0]=='LAYER': layer=tok[1]
        elif tok[0]=='RECT' and group and layer in layers:
            if len(tok)!=6: raise ValueError(f'Unsupported RECT in {path}: {ln}')
            out[(group,layer)].append(tuple(round(float(x)*1000) for x in tok[1:5]))
        elif tok[0]=='POLYGON' and group and layer in layers: raise ValueError(f'Nonrectangular {path}:{layer}')
        elif tok[0]=='END' and len(tok)==2: group=layer=None
    return out
def markers(path):
    for line in path.open():
        if line.startswith('violation type:'): direction=line.split(':')[1].split()[0].upper()
        elif 'comment: capacity:' in line: cap,used,over=map(int,re.findall(r'\d+',line))
        elif 'bbox = ' in line:
            coords=tuple(round(float(x)*1000) for x in re.findall(r'\d+\.\d+',line))
            yield direction, coords, cap, used, over
def to_master(r,place):
    x0,y0,x1,y1=r
    ox,oy=place['origin']
    signs={'R0':(1,1),'R180':(-1,-1),'MY':(-1,1),'MX':(1,-1)}
    sx,sy=signs[place['orient']]
    x=sorted((sx*(x0-ox),sx*(x1-ox)));y=sorted((sy*(y0-oy),sy*(y1-oy)))
    return (x[0],y[0],x[1],y[1])
def grow(r,m): return (r[0]-m,r[1]-m,r[2]+m,r[3]+m)
p=argparse.ArgumentParser()
p.add_argument('--child',action='append',required=True,help='master=LEF')
p.add_argument('--out',required=True)
p.add_argument('--report',required=True)
a=p.parse_args()
here=Path(__file__).parent
meta=json.loads((here/'parent_meta.json').read_text())
children={x.split('=',1)[0]:Path(x.split('=',1)[1]) for x in a.child}
layers={k:v for k,v in meta['layers'].items() if k in ('M4','M5')}
space=Spatial()
for child,path in children.items():
    src=material(here.parent/'drt/macros'/f'{child}.lef')
    dst=material(path)
    for layer in layers:
        assert src['pin',layer]==dst['pin',layer],(child,layer)
        for name,boxes in (('old',src['obs',layer]),('new',dst['obs',layer]),('pin',src['pin',layer])):
            space.load((child,layer,name),boxes)
# Stream each metal layer to keep the spatial index compact and avoid a Python object per PG via.
for layer in layers:
    def pg_boxes():
        with (here/'parent_obstacles.tsv').open() as fh:
            for line in fh:
                _,l,*v=line.strip().split('\t')
                if l==layer: yield tuple(map(int,v))
    space.load(('parent',layer),pg_boxes())
allrows=Counter(); bykey=defaultdict(Counter)
for direction,rect,capacity,usage,overflow in markers(Path(a.report)):
    allrows['input_markers']+=1
    x0,y0,x1,y1=rect
    hit=[(m,instance) for m in children for instance in meta['masters'][m]
        if x0>=instance['bbox'][0] and y0>=instance['bbox'][1] and x1<=instance['bbox'][2] and y1<=instance['bbox'][3]]
    if not hit: continue
    assert len(hit)==1
    m,place=hit[0]
    allrows['fully_inside_selected_children']+=1
    for layer,info in layers.items():
        if info['direction']!=direction: continue
        row=bykey[(m,layer)]
        row['marker_edges']+=1
        row['sampled_2d_overflow']+=overflow
        h=direction=='HORIZONTAL'
        lo,hi=(y0,y1) if h else (x0,x1)
        coords=info['tracks']
        delta=(info['width']+1)//2+info['spacing']
        old=new=opened=0
        for t in coords[bisect.bisect_left(coords,lo):bisect.bisect_left(coords,hi)]:
            r=(x0,t,x1,t) if h else (t,y0,t,y1)
            grown=grow(r,delta)
            local=to_master(grown,place)
            row['track_crossings_checked']+=1
            if space.hits(('parent',layer),grown) or space.hits((m,layer,'pin'),local): continue
            oldblocked=space.hits((m,layer,'old'),local)
            newblocked=space.hits((m,layer,'new'),local)
            old+=not oldblocked;new+=not newblocked
            opened+=oldblocked and not newblocked
        row['old_open']+=old;row['new_open']+=new;row['newly_open']+=opened
        if opened: row['marker_edges_gaining_tracks']+=1
        if old>new:row['marker_edges_losing_tracks']+=1
res=dict(scope='Only sampled native 2D congestion report markers fully within target footprint. Counts full 0.570um preferred-direction segments at real parent tracks; expands by half wire width plus one layer spacing and excludes parent block OBS/supply/vias + same-layer child pins. These local geometric candidates are not a route or a native capacity measurement.',report=a.report,summary=allrows,by_master_layer={str(k):v for k,v in bykey.items()})
Path(a.out).write_text(json.dumps(res,indent=2)+'\n')
print('TRACK_PRESSURE',json.dumps(res),flush=True)
