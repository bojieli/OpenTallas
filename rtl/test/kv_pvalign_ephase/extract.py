"""Extract the first WS0 E-read path and the boot FIA for an isolated receiver test."""
import json
import sys
from pathlib import Path

bind, image = map(Path, sys.argv[1:])
groups = json.loads((bind / "bus_groups.json").read_text())["landing"]
rows = [(g["sink"], m) for g in groups for m in g["members"]]
def depth(sink, port, source):
    matches = [m["landed_stages"] for inst, m in rows if inst == sink
               and m["sink_port"] == port and m["source"] == source]
    assert len(set(matches)) == 1, (sink, port, source, matches)
    return matches[0]
def owner(i):
    return f"astk_WS__u_strip_g_er_chain_u_er_g_owner_{i}__u_owner"
bank = "native_composite_pv_S_0_pvg0_p0"
ctl = "pvw_0__u_ctl"
vport = "vport_WS_0"
def equal(*values):
    assert len(set(values)) == 1
    return values[0]
fi = json.loads((image / "prep/boot_ages_bound_padded.json").read_text())["ages"]["pv"]["0"]
hdr = equal(depth(ctl, "in_valid", vport+".out_valid"), depth(ctl,"in_t",vport+".out_t"))
read = equal(depth(owner(0),"read_v",vport+".out_valid"),depth(owner(0),"read_addr",vport+".out_t"))
hops = [equal(depth(owner(i),"prev_v",owner(i-1)+".response_v"),
              depth(owner(i),"prev_data",owner(i-1)+".response_data"),
              depth(owner(i),"read_v",owner(i-1)+".next_v")) for i in range(1,8)]
cmd = depth(bank, "s0__bc", ctl+".cmd")
e = depth(bank,"s0__pe2",owner(7)+".response_data")
print(f"-DFIA={fi} -DHDR={hdr} -DREAD={read} -DCMD={cmd} -DRETURN={e}", *(f"-DHOP{i}={n}" for i,n in enumerate(hops,1)))
