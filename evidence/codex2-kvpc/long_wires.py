import collections
import sys
from corridor import length, path_between, position

def main():
    by_path=collections.defaultdict(list)
    for line in open(sys.argv[1]):
        g,slack,_,ep,pin,master,x,y,arrival=line.rstrip().split("\t")
        if float(slack)>-38:continue
        if not any(tag in ep for tag in ("u_prg_kvpc2_f_8/","u_hsl1.u_slice.u_boot","u_hsl3.")):continue
        by_path[g].append((pin,(int(x),int(y)),float(arrival)))
    boxes=[]
    for line in open(sys.argv[2]):
        if line.startswith("obstacle "):
            x0,y0,x1,y1=map(int,line.split()[2:])
            boxes.append((x0-700,y0-700,x1+700,y1+700))
    seen=set()
    with open(sys.argv[3],"w") as out:
        for group in by_path.values():
            for (src,xy,a),(dst,uv,b) in zip(group,group[1:]):
                if b-a<82 or length(xy,uv)<120000 or (src,dst) in seen:continue
                if src.rsplit("/",1)[0]==dst.rsplit("/",1)[0]:continue
                seen.add((src,dst))
                try:route=path_between(xy,uv,boxes)
                except ValueError:continue
                d=sum(length(i,j) for i,j in zip(route,route[1:]))
                if d>1.55*length(xy,uv):continue
                segments=max(2,round(d/72000))
                pts=[position(route,i*d/segments) for i in range(1,segments)]
                print(src,dst,round(b-a,1),d,*(f"{x},{y}" for x,y in pts),sep="\t",file=out)
if __name__=="__main__":main()
