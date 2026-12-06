"""Compare the same 1,025 input chains on two independently loaded databases."""
from pathlib import Path
import json
out={}
before=None
def center(box):
    return (box[0]+box[2])//2,(box[1]+box[3])//2
def d(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])
for label,fn in [("north_only","east_paths.json"),("north_and_east","legal_paths.json")]:
    data=json.loads(Path(fn).read_bytes())
    keys=[]
    metrics=[[],[],[]]
    for row in data:
        capture,=row["captures"]
        b,f=capture["cells"]
        load,=capture["loads"]
        if label=="north_and_east":
            assert b[3]==f[3]=="FIRM"
        p=center(row["pin"])
        keys.append((row["bit"],row["pin"],b[:2],f[:2],load[:2]))
        buf,ff,q=map(center,(b[2],f[2],load[2]))
        for v,z in zip(metrics,(d(p,buf)+d(buf,ff),d(ff,q),d(p,buf)+d(buf,ff)+d(ff,q))):
            v.append(z)
    if before is None:
        before=keys
    else:
        assert before==keys
    out[label]={}
    for name,vals in zip(("port_via_buffer_to_capture","capture_to_next_load","sum"),metrics):
        v=sorted(vals)
        out[label][name]={"p50_um":v[len(v)//2]/1000,"p90_um":v[int(.9*(len(v)-1))]/1000,"max_um":max(v)/1000,"total_um":round(sum(v)/1000,3)}
out["paths"]=len(before)
out["metric"]="sum of native Manhattan center-to-center distances; pre-route geometry"
Path("east_measured.json").write_text(json.dumps(out,indent=2)+"\n")
print(out)
