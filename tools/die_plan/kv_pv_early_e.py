#!/usr/bin/env python3
"""Derive the narrow PV-to-ASTK request fork and check all bound E halfwords."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re


def owner(stack, slot):
    return f"astk_{stack}__u_strip_g_er_chain_u_er_g_owner_{slot}__u_owner"


def bits(ranges):
    return [bit for lo, hi in ranges for bit in range(lo, hi + 1)]


def derive(bind, v_paths, boot, strip_map):
    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    groups_file = bind / "bus_groups.json"
    receipt = json.loads(groups_file.read_bytes())
    groups = defaultdict(list)
    membership = {}
    for group in receipt["landing"]:
        for member in group["members"]:
            groups[group["sink"], member["sink_port"]].append(member)
            membership[id(member)] = group

    def select(sink, port, source):
        matches = [m for m in groups[sink, port] if m["source"] == source]
        if not matches:
            raise ValueError(f"Missing landing {sink}.{port} from {source}")
        return matches

    def coherent(*members):
        depths = {m["landed_stages"] for group in members for m in group}
        depth, = depths
        return depth

    names_file = bind / "bind_names.json"
    names = {v: k for k, v in json.loads(names_file.read_bytes()).items()}
    ages = json.loads(boot.read_bytes())["ages"]
    manifest = json.loads(v_paths.read_bytes())
    strips = json.loads(strip_map.read_bytes())
    stacks = ("EN", "ES", "WN", "WS")
    routes = {}
    for stack in stacks:
        owners = [owner(stack, i) for i in range(8)]
        forward, backward = [], []
        for prev, node in zip(owners, owners[1:]):
            forward.append(coherent(select(node, "read_v", prev+".next_v"),
                                    select(node, "read_addr", prev+".next_addr")))
            backward.append(coherent(select(node, "prev_v", prev+".response_v"),
                                     select(node, "prev_data", prev+".response_data"),
                                     select(node, "prev_addr", prev+".response_addr")))
        routes[stack] = {"forward": forward, "backward": backward}
        offsets = {sum(forward[:i]) + sum(backward[i:]) for i in range(8)}
        if len(offsets) != 1:
            raise ValueError(f"{stack} E return differs by owner: {offsets}")

    vports = {}
    receivers = []
    for row in manifest:
        sink = row["sink"]
        port = row["port"]
        lo = row["lo"]
        vp, stack, lane = re.fullmatch(r"(vport_(..)_([0-3]))\.out_v_(?:lo|hi)", row["source"]).groups()
        lane = int(lane)
        head = owner(stack, 0)
        read_v = select(head, "read_v", vp+".out_valid")
        read_addr = select(head, "read_addr", vp+".out_t")
        if ([(bits(m["source_bits"]), bits(m["sink_bits"])) for m in read_addr]
                != [(list(range(7)) + list(range(9, 13)), list(range(lane*11, (lane+1)*11)))]
                or [(bits(m["source_bits"]), bits(m["sink_bits"])) for m in read_v]
                != [([0], [lane])]):
            raise ValueError(f"Unexpected ASTK address map for {vp}")
        launch = coherent(read_v, read_addr)
        e_port = port.replace("pv2", "pe2")
        e_source = owner(stack, 7)+".response_data"
        pins = {}
        for member in select(sink, e_port, e_source):
            for i, j in zip(bits(member["sink_bits"]), bits(member["source_bits"]), strict=True):
                if lo//8 <= i < lo//8+16:
                    if i in pins or j//64 != lane:
                        raise ValueError(f"Unexpected E source slice at {sink}.{e_port}[{i}]")
                    pins[i] = (j, member["landed_stages"])
        source_bits = [pins[i][0] for i in range(lo//8, lo//8+16)]
        if source_bits != list(range(source_bits[0], source_bits[0]+16)) or source_bits[0]%16:
            raise ValueError(f"Non-contiguous E at {sink}.{e_port}")
        ret, = {depth for _, depth in pins.values()}
        strip = strips[f"{sink}.{port}"][0]
        if row["asb_v"]+strip != row["asb_h"]+row["asb_c"]:
            raise ValueError(f"V/command phase mismatch at {sink}.{port}")
        # The E and command landing records already include the CL repeater phase.
        chain_edges = 7 + 2*7 + sum(routes[stack]["forward"])
        lag = launch + chain_edges + ret - row["land_h"] - row["land_c"]
        data = vports.setdefault(vp, dict(stack=stack, lane=lane, rt=ages["vport"][vp]["RT"],
                                        dq=ages["vport"][vp]["DQ"], request=launch, lag=lag,
                                        part=names[vp].split(".")[0], bind_vport=names[vp],
                                        bind_astk_head=names[head],
                                        launch_members=[
                                            dict(port=m["sink_port"], source=m["source"],
                                                 source_bits=m["source_bits"], sink_bits=m["sink_bits"],
                                                 sink_part=membership[id(m)]["sink_part"], lane=m["lane"])
                                            for m in (*read_v, *read_addr)
                                        ]))
        if (data["lag"], data["request"]) != (lag, launch):
            raise ValueError(f"Per-port ASTK lead is insufficient for {vp}")
        receivers.append(dict(vport=vp, sink=sink, port=e_port, half=lo//128, source_bit=source_bits[0],
                              e_return=ret, hdr=row["land_h"], cmd=row["land_c"],
                              strip=strip))
    if len(vports) != 16 or len(receivers) != 1024 or len({(r["sink"],r["port"],r["half"]) for r in receivers}) != 1024:
        raise ValueError("Incomplete PV E receiver census")
    v_wait = max(0, *(p["lag"]-p["rt"]-p["dq"]-2 for p in vports.values()))
    common = max(p["lag"] for p in vports.values())
    # Retain the old absolute E-read envelope under the preceding producer
    # schedule. The latest read ends at the delayed consumer's old deadline.
    start_wait = common-v_wait
    for name, port in vports.items():
        port["e_wait"] = v_wait + port["dq"] + port["rt"] + 2 - port["lag"]
        port["e_absolute_shift"] = common-port["lag"]
        port["fork_instance"] = f"{name}__pv_er_request"
        port["attach"] = {
            "pr_t": f"{name}.pr_t before v_request_wait",
            "pr_valid": f"{name}.pr_valid before v_request_wait",
            "er_addr": f"{owner(port['stack'], 0)}.read_addr[{11*port['lane']+10}:{11*port['lane']}]",
            "er_valid": f"{owner(port['stack'], 0)}.read_v[{port['lane']}]",
        }
    fia = {pair: n+v_wait for pair, n in ages["pv"].items()}
    return dict(schema="opentallas.kv_pv_early_e.v1", plan_sha256=json.loads((bind / "provenance_bind.json").read_text())["provenance"]["plan_sha256"],
                inputs={name: digest(path) for name, path in
                        (("bus_groups", groups_file), ("bind_names", names_file),
                         ("v_manifest", v_paths), ("boot_ages", boot), ("strip_map", strip_map))},
                fork={"registers": 2, "width": 12, "source": ["pr_valid", "pr_t[12:9]", "pr_t[6:0]"],
                      "v_request_wait": v_wait, "pv_start_wait": start_wait},
                compiler={"old_FIA": ages["pv"], "FIA": fia,
                          "old_D_RL": ages["attn"]["D_RL"], "D_RL": ages["attn"]["D_RL"]+v_wait,
                          "bank_shift": common},
                register_bit_estimate=(15*len(vports)*v_wait+2*start_wait+len(vports)+
                                       12*sum(2+p["e_wait"] for p in vports.values())),
                vports=vports, stacks=routes, receivers=receivers)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("bind", "v_paths", "boot", "strip_map", "out"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    result = derive(args.bind, args.v_paths, args.boot, args.strip_map)
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({k:result[k] for k in ("plan_sha256","fork","compiler","register_bit_estimate")}, sort_keys=True))


if __name__ == "__main__":
    main()
