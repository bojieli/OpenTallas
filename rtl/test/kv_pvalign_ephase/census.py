"""Static E relative to bank take, using the same vport launch for E read and header."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys

bind, halves = map(Path, sys.argv[1:3])
groups = json.loads((bind / "bus_groups.json").read_bytes())
rows = defaultdict(list)
for g in groups["landing"]:
    for m in g["members"]:
        rows[g["sink"], m["sink_port"]].append(m)

def d(sink, port, source):
    vals = {m["landed_stages"] for m in rows[sink, port] if m["source"] == source}
    assert len(vals) == 1, (sink, port, source, vals)
    return vals.pop()

cost = {}
counts = Counter()
port_skews = defaultdict(dict)
for v in json.loads(halves.read_bytes()):
    vp, quadrant, lane = re.fullmatch(r"(vport_(\w\w)_(\d))\.out_v_(?:lo|hi)",v["source"]).groups()
    def owner(i):
        return f"astk_{quadrant}__u_strip_g_er_chain_u_er_g_owner_{i}__u_owner"
    assert v["hi"]-v["lo"]==127
    s,p = v["sink"], v["port"].replace("pv2","pe2")
    # Every bit must come from the same vport-selected ASTK channel.
    beg = v["lo"]//8
    end = beg + 16
    delays = {}
    for m in rows[s,p]:
        sb = [i for a,b in m["sink_bits"] for i in range(a,b+1)]
        src = [i for a,b in m["source_bits"] for i in range(a,b+1)]
        assert len(src)==len(sb)
        for i,j in zip(sb,src):
            if beg<=i<end:
                assert m["source"]==owner(7)+".response_data" and j//64==int(lane)
                assert i not in delays
                delays[i] = m["landed_stages"]
    assert set(delays)==set(range(beg,end))
    if vp not in cost:
        launch = d(owner(0),"read_v",vp+".out_valid")
        assert launch==d(owner(0),"read_addr",vp+".out_t")
        forward=[]
        backward=[]
        for i in range(1,8):
            f=d(owner(i),"read_v",owner(i-1)+".next_v")
            assert f==d(owner(i),"read_addr",owner(i-1)+".next_addr")
            b=d(owner(i),"prev_v",owner(i-1)+".response_v")
            assert b==d(owner(i),"prev_data",owner(i-1)+".response_data")
            forward.append(f+2)
            backward.append(b+2)
        ages = {launch+sum(forward[:k])+7+sum(backward[k:]) for k in range(8)}
        assert len(ages)==1
        cost[vp]=ages.pop()
    skew={cost[vp]+delay-v["land_h"]-v["land_c"] for delay in delays.values()}
    assert len(skew)==1
    lag = skew.pop()
    counts[lag]+=1
    port_skews[s,p][beg]=lag
assert sum(counts.values())==1024
print(json.dumps(dict(sorted(counts.items()))))
if len(sys.argv)>3:
    assert len(port_skews)==512 and all(set(v)=={0,16} for v in port_skews.values())
    Path(sys.argv[3]).write_text(json.dumps({s+"."+p:[v[0],v[16]] for (s,p),v in sorted(port_skews.items())},indent=1)+"\n")
