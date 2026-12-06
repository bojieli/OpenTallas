"""Make a private v2/v3 seam row with bit-specific v2 register sites on actual rows."""
import argparse
from collections import defaultdict
from copy import deepcopy
import json,math,re,sys,statistics
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"tools/die_plan"))
import schema
from ft_bit_sites import validate_slot

SX,SY=2160,270
FW,FH=1404,270
LIMIT=405000
N=672

def get_phys(p):
    rx=re.compile(r'u_bound\.(u_(?:bin_i_vport_[EW]_N_vo_d3_p|ist_o_vport_[EW]_N_vo_\d+|bout_o_vport_[EW]_N_vo))/(?:q\\\[(\d+)\\\]\$_DFF_P_|eq\$_DFF_PN0_)$')
    cell={};blocks=[]
    for ln in p.read_text().splitlines():
        name,s=ln.split("\t");x,y,X,Y=map(int,s.split());m=rx.fullmatch(name)
        if m:cell[m[1],int(m[2]) if m[2] else 671]=((x+X)//2,(y+Y)//2)
        elif X-x>8000 and Y-y>8000:blocks.append((x,y,X,Y))
    return cell,blocks

def read_rows(p):
    rows=defaultdict(list)
    for ln in p.read_text().splitlines():
        _,x,y,X,Y,_=ln.split();rows[int(y)].append((int(x),int(X)))
    return rows

def xy_legal(q,rows,blocks,used):
    x,y=q
    if not any(a<=x and x+FW<=b for a,b in rows.get(y,())):return False
    if any(x+FW>a and x<X and y+FH>b and y<Y for a,b,X,Y in blocks):return False
    return all(x+FW<=a or a+fw<=x for a,fw in used.get(y,()))

def l1(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])
def center(q):return (q[0]+FW//2,q[1]+FH//2)
def pick(target,rows,blocks,used,prev=None,dest=None,remain=None):
    cx,cy=target[0]-FW//2,target[1]-FH//2
    bx,by=round(cx/SX)*SX,round(cy/SY)*SY
    for r in (3,8,20,48):
        choices=[]
        for dx in range(-r,r+1):
            for dy in range(-r*3,r*3+1):
                q=bx+dx*SX,by+dy*SY;c=center(q)
                if prev is not None and l1(c,prev)>LIMIT:continue
                if dest is not None and l1(c,dest)>remain*LIMIT:continue
                choices.append((l1(c,target),q))
        for _,q in sorted(choices):
            if xy_legal(q,rows,blocks,used):
                used[q[1]].append((q[0],FW));return q
    raise ValueError(("no row slot",target,prev,dest,remain))

def sites(plan,p0,cell,rows,blocks,fixed,west_lo,west_count=3):
    inst="pv_S_2"
    src_typ=plan.types["kv3_pv_v2"]
    ports=plan.ports
    used=defaultdict(list)
    for ry,items in fixed.items():used[ry].extend(items)
    for f in src_typ["ft_slots"]+src_typ["internal_stations"]:
        fw,fh=(round(a*1000) for a in f.get("bit_site_cell_um",[1.404,.27]))
        groups=(f.get("bit_sites_um") or [])+([f["face_bit_sites_um"]] if f.get("face_bit_sites_um") else [])
        for group in groups:
            for x,y in group:used[round(y*1000)].append((round(x*1000),fw))
    result={};tables={}
    for dr,num,pid in [("W",west_count,"L2393_0"),("E",1,"L2289_0")]:
        bus=f"o_vport_{dr}_N_vo";input_name=f"u_bin_i_vport_{dr}_N_vo_d3_p"
        old=p0.port_pins(pid);new=plan.port_pins(pid)
        assert len(old)==len(new)==N
        shift=[round((v[2]-u[2])*1000) for u,v in zip(old,new)]
        if min(shift)==max(shift)==0:raise ValueError(f"No pin moves for {bus}")
        assert all(u[:2]==v[:2] for u,v in zip(old,new))
        starts=[cell[input_name,i] for i in range(N)]
        ends0=[cell["u_bout_"+bus,i] for i in range(N)]
        # Hard face flip-flops choose real legal sites near their new per-bit BTerm deltas.
        faces=[pick((e[0]+shift[i],e[1]),rows,blocks,used) for i,e in enumerate(ends0)]
        banks=[[None]*N for _ in range(num)]
        hops=[[] for _ in range(num+1)]
        origin=plan.parts[inst]["origin_um"][0]
        dists=[]
        for i,(src,ff) in enumerate(zip(starts,faces)):
            end=center(ff);prev=src
            total=l1(src,end)
            if total>(num+1)*LIMIT:raise ValueError(("endpoint span",dr,i,total))
            for k in range(num):
                frac=(k+1)/(num+1)
                step=round(total*frac)
                x=src[0]+(end[0]-src[0])*frac
                # East of the pair bank until above its north edge. Keep the Manhattan
                # length to this candidate on the same equal-hop contour.
                yy=src[1]+step-abs(x-src[0])
                if yy<1295000 and x<938000:x=938000
                y=src[1]+step-abs(x-src[0])
                seat=pick((round(x),round(y)),rows,blocks,used,prev,end,num-k)
                banks[k][i]=seat;hops[k].append(l1(prev,center(seat)));prev=center(seat)
            hops[-1].append(l1(prev,end))
            dists.append(l1(end,(round((new[i][2]-origin)*1000),1520544)))
        mm=lambda a:[round(v/1000,3) for v in a]
        s=next(s for s in src_typ["internal_stations"] if s.get("conn")=="bus:"+bus)
        s["bit_site_cell_um"]=[FW/1000,FH/1000];s["bit_sites_um"]=[[mm(q) for q in bank] for bank in banks];s["face_bit_sites_um"]=[mm(q) for q in faces]
        s["regs_um"]=[mm([statistics.median([center(q)[k] for q in bank]) for k in [0,1]]) for bank in banks]
        s["from_um"]=mm([statistics.median([q[k] for q in starts]) for k in [0,1]])
        s["to_um"]=mm([statistics.median([center(q)[k] for q in faces]) for k in [0,1]])
        validate_slot(dict(width=671,stations=num+1,bit_sites_um=s["bit_sites_um"],bit_site_cell_um=s["bit_site_cell_um"]))
        result[dr]={"pins":N,"link_max_um":mm([max(a) for a in hops]),"per_link_over405":[sum(v>LIMIT for v in a) for a in hops],"pin_to_ff_p90_um":sorted(dists)[math.ceil(.9*N)-1]/1000,"pin_to_ff_max_um":max(dists)/1000,"planned_station_centers":s["regs_um"]}
        tables[dr]=[[round((r[2]-origin)*1000) for r in new],s["bit_sites_um"],s["face_bit_sites_um"]]
    return result,tables

def main():
    a=argparse.ArgumentParser();a.add_argument("base",type=Path);a.add_argument("directory",type=Path);a.add_argument("--west-extra",action="store_true");args=a.parse_args()
    d=args.directory;raw=json.loads(args.base.read_bytes());p0=schema.Plan(raw,args.base)
    phys,boxes=get_phys(d/"c.tsv");rows=read_rows(d/"rows.tsv")
    fixed=defaultdict(list)
    for line in (d/"fixed.tsv").read_text().splitlines():
        _,x,y,X,Y=line.split("\t"); x,y,X,Y=map(int,(x,y,X,Y))
        if Y-y>5000:boxes.append((x-54,y,X+54,Y));continue
        for ry in range((y//SY)*SY,Y,SY):fixed[ry].append((x-54,X-x+108))
    for west in ([5382.72] if args.west_extra else [5408.64,5412.96,5417.28,5421.60,5425.92,5430.24,5434.56]):
        new=deepcopy(raw)
        for p in new["ports"]:
            if p["id"]=="L2289_0":p["window_um"]=[5505.84,5635.44]
            if p["id"]=="L2393_0":p["window_um"]=[west,5503.68]
        if args.west_extra:
            for dr,info in json.loads((d/"epoch.json").read_text()).items():
                q,=info["drivers"];phys[f"u_bin_i_vport_{dr}_N_vo_d3_p",671]=[round(v*1000) for v in q["xy"]]
        plan=schema.Plan(new,args.base)
        try:summary,tables=sites(plan,p0,phys,rows,boxes,fixed,west,4 if args.west_extra else 3)
        except ValueError as e:print("reject",west,e,flush=True);continue
        summary["west_lo"]=west; print(json.dumps(summary),flush=True)
        (d/"qualified.json").write_text(json.dumps(summary,indent=2))
        (d/"tables.json").write_text(json.dumps(tables))
        (d/"bankplan.json").write_text(json.dumps(new,separators=(",",":")));return
    raise SystemExit("none placed")
if __name__=="__main__":main()
