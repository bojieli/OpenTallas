"""KV-PVFIX: per-V-port E-phase bench depths from a bind (one witness halfword per port).  Prints one line of iverilog -D flags per port.
usage: extract_ephase.py BIND HALVES.json BOOT_AGES.json"""
import json, re, sys, collections
bind, halves, ages = sys.argv[1:4]
rows = collections.defaultdict(list)
for g in json.load(open(bind + "/bus_groups.json"))["landing"]:
    for m in g["members"]:
        rows[g["sink"], m["sink_port"]].append(m)
def d(sink, port, source):
    v = {m["landed_stages"] for m in rows[sink, port] if m["source"] == source}
    assert len(v) == 1, (sink, port, source, v)
    return v.pop()
A = json.load(open(ages))["ages"]
seen = {}
for v in json.load(open(halves)):
    vp = v["source"].split(".")[0]
    if vp in seen or v["intra"]:
        continue
    q, lane = vp.split("_")[1], int(vp[-1]); pair = "1" if q[1] == "N" else "0"
    ow = lambda i: f"astk_{q}__u_strip_g_er_chain_u_er_g_owner_{i}__u_owner"
    read = d(ow(0), "read_v", vp + ".out_valid"); assert read == d(ow(0), "read_addr", vp + ".out_t")
    hops = []
    for i in range(1, 8):
        h = {d(ow(i), "read_v", ow(i-1) + ".next_v"), d(ow(i), "read_addr", ow(i-1) + ".next_addr"),
             d(ow(i), "prev_v", ow(i-1) + ".response_v"), d(ow(i), "prev_data", ow(i-1) + ".response_data")}
        assert len(h) == 1; hops.append(h.pop())
    beg = v["lo"] // 8; ret = set()
    for m in rows[v["sink"], v["port"].replace("pv2", "pe2")]:
        sb = [i for a, b in m["sink_bits"] for i in range(a, b + 1)]
        if any(beg <= i < beg + 16 for i in sb):
            assert m["source"] == ow(7) + ".response_data"; ret.add(m["landed_stages"])
    assert len(ret) == 1
    ret = ret.pop(); hdr, cmd = v["land_h"], v["land_c"]
    assert hdr == d(f"pvw_{pair}__u_ctl", "in_valid", vp + ".out_valid")
    L = read + 21 + sum(hops) + ret - hdr - cmd
    dq, rt = A["vport"][vp]["DQ"], A["vport"][vp]["RT"]
    adv = max(0, L - (dq + rt + 2))
    seen[vp] = (f"{vp} -DFIA={A['pv'][pair]} -DHDR={hdr} -DCMD={cmd} -DREAD={read} -DRETURN={ret} -DDQ={dq} -DRT={rt} -DLEAD={L} -DADV={adv} -DLANE={lane} "
                + " ".join(f"-DHOP{i}={h}" for i, h in enumerate(hops, 1)))
assert len(seen) == 16
for k in sorted(seen): print(seen[k])
