#!/usr/bin/env python3
"""KV-PVFIX 12-06: the per-V-port EARLY E-READ LEAD (qkd_pv16_erlead LEAD / ADV, qkd_pv16_vport_be ER_LEAD) from a bind.

    kv_pv_erlead_regen.py regen BIND HALVES.json BOOT_AGES.json OUT.json   # table from the bind
    kv_pv_erlead_regen.py check BIND HALVES.json BOOT_AGES.json TABLE.json # exit 0 iff TABLE is this bind's table

HALVES.json = rtl/test/kv_pvalign_path/extract.py BIND (V halfword -> V port, header and command depths, pipes included).
Rule (per V port p, every halfword h it feeds, all depths LANDED):
    E(p, h)  = read(p -> owner 0) + sum over 7 hops (fwd + 2) [to the answering owner] + 7 + (bwd + 2) [back] + ret(owner 7 -> h.pe2)
    LEAD(p)  = E(p, h) - hdr(p -> ctl) - cmd(ctl -> h's bank)                    one value over all h of p, else FAIL
The e-read launched LEAD edges before out_valid puts E on the take edge of every bank of p (0 pe2 pads, take unmoved).
    ADV(p)   = max(0, LEAD - (DQ + RT + 2))      edges the request must reach the lead cell before the V port's pr pin
    DQ_min   = LEAD - RT - 2                     the boot DQ that gives ADV 0 (qkd_pv16_vport_be; needs the DQ bound >= it)
Fails closed: a port whose halfwords disagree, an owner hop whose forward / backward / address depths differ, LEAD < 1,
pr_valid and pr_t of a port arriving on different edges (landed stages + declared input pipe) (--allow-pr-skew reports the leads anyway),
ADV > 0 larger than the pad of the pr landing (landed - bound stages), fewer / more than 16 ports."""
import collections
import json
import re
import sys


class RuleError(Exception):
    pass


def lead_table(ports):
    """ports: {vp: dict(E=set of E - hdr - cmd over its halfwords, DQ, RT, pr_pad, halves)} -> {vp: row}; raises RuleError"""
    out, errs = {}, []
    for vp, p in sorted(ports.items()):
        if len(p["E"]) != 1:
            errs.append(f"{vp}: E lateness differs over its halfwords {sorted(p['E'])} (one lead per port cannot align it)")
            continue
        lead = next(iter(p["E"]))
        if lead < 1:
            errs.append(f"{vp}: lead {lead} < 1 (E is not late: this port needs an E pad or a later read, not a lead)")
            continue
        adv = max(0, lead - (p["DQ"] + p["RT"] + 2))
        if adv > 0 and adv > p["pr_pad"]:
            errs.append(f"{vp}: needs the request {adv} edges early, its pr landing has only {p['pr_pad']} pad stages")
        out[vp] = dict(LEAD=lead, ADV=adv, tap=p["DQ"] + p["RT"] + 2 + adv - lead, DQ=p["DQ"], RT=p["RT"],
                       DQ_min_for_ADV0=max(p["DQ"], lead - p["RT"] - 2), pr_pad=p["pr_pad"], halves=p["halves"],
                       read_vs_header=p.get("read_vs_header"))
    if len(ports) != 16:
        errs.append(f"{len(ports)} V ports (16 expected)")
    if errs:
        raise RuleError("; ".join(errs))
    return out


def from_bind(bind, halves, ages, allow_pr_skew=False):
    rows = collections.defaultdict(list)
    for g in json.load(open(bind + "/bus_groups.json"))["landing"]:
        for m in g["members"]:
            rows[g["sink"], m["sink_port"]].append(m)

    def d(sink, port, source, key="landed_stages"):
        v = {m[key] for m in rows[sink, port] if m["source"] == source}
        if len(v) != 1:
            raise RuleError(f"{sink}.{port} <- {source}: depths {sorted(v)}")
        return v.pop()
    pipes = json.load(open(bind + "/bind_core_input_pipe.json"))

    def pipe(inst, port, bit):
        return pipes.get(f"{inst}.{port}[{bit}]", pipes.get(f"{inst}.{port}", 0))
    A = json.load(open(ages))["ages"]["vport"]
    ports, cost, skew = {}, {}, []
    for v in json.load(open(halves)):
        vp, q = re.fullmatch(r"(vport_(\w\w)_\d)\.out_v_(?:lo|hi)", v["source"]).groups()
        lane = int(vp[-1])
        ow = lambda i: f"astk_{q}__u_strip_g_er_chain_u_er_g_owner_{i}__u_owner"   # noqa: E731
        ctl = f"pvw_{1 if q[1] == 'N' else 0}__u_ctl"
        if vp not in cost:
            read = d(ow(0), "read_v", vp + ".out_valid")
            if read != d(ow(0), "read_addr", vp + ".out_t"):
                raise RuleError(f"{vp}: read_v / read_addr depths differ")
            f, b = [], []
            for i in range(1, 8):
                fv, fa = d(ow(i), "read_v", ow(i-1) + ".next_v"), d(ow(i), "read_addr", ow(i-1) + ".next_addr")
                bv, bd = d(ow(i), "prev_v", ow(i-1) + ".response_v"), d(ow(i), "prev_data", ow(i-1) + ".response_data")
                if fv != fa or bv != bd:
                    raise RuleError(f"{vp}: owner hop {i} valid / payload depths differ")
                f.append(fv + 2); b.append(bv + 2)
            ages_k = {read + sum(f[:k]) + 7 + sum(b[k:]) for k in range(8)}
            if len(ages_k) != 1:
                raise RuleError(f"{vp}: the chain latency depends on the answering owner {sorted(ages_k)}")
            hdr = d(ctl, "in_valid", vp + ".out_valid")
            pr = {k: d(vp, "pr_valid", ctl + ".req_valid", k) for k in ("landed_stages", "asbuilt_stages", "bound_stages")}
            # arrival = landed stages + the declared core input pipe of the pin (bind_core_input_pipe.json); the binds
            # equalise pr_t / pr_valid with a D1 input pipe on four ports, so landed stages alone are NOT the arrival
            pv = {pr["landed_stages"] + pipe(vp, "pr_valid", 0)}
            pt = {d(vp, "pr_t", ctl + ".req_t") + pipe(vp, "pr_t", i) for i in range(14)}
            if pt != pv:
                skew.append(f"{vp}: pr_valid arrives at {sorted(pv)}, pr_t at {sorted(pt)} (landed + input pipe; a request is "
                            "issued on every edge: the tag must arrive with its valid)")
            pr["landed_stages"] = pv.pop()
            cost[vp] = ages_k.pop()
            ports[vp] = dict(E=set(), halves=0, pr_pad=pr["landed_stages"] - pr["bound_stages"],
                             read_vs_header=[read + sum(f[:k]) - hdr for k in range(8)], **A[vp])
        beg, ret = v["lo"] // 8, {}
        for m in rows[v["sink"], v["port"].replace("pv2", "pe2")]:
            sb = [i for a, b2 in m["sink_bits"] for i in range(a, b2 + 1)]
            src = [i for a, b2 in m["source_bits"] for i in range(a, b2 + 1)]
            for i, j in zip(sb, src):
                if beg <= i < beg + 16:
                    if m["source"] != ow(7) + ".response_data" or j // 64 != lane:
                        raise RuleError(f"{v['sink']}.{v['port']} bit {i}: E is not this V port's owner-chain lane")
                    ret[i] = m["landed_stages"]
        if set(ret) != set(range(beg, beg + 16)):
            raise RuleError(f"{v['sink']}.{v['port']}: E bits of half {beg // 16} not all found")
        ports[vp]["E"] |= {cost[vp] + r - v["land_h"] - v["land_c"] for r in ret.values()}
        ports[vp]["halves"] += 1
    if skew and not allow_pr_skew:
        raise RuleError("; ".join(skew))
    return ports


def main(argv):
    allow = "--allow-pr-skew" in argv
    argv = [a for a in argv if a != "--allow-pr-skew"]
    if len(argv) != 6 or argv[1] not in ("regen", "check"):
        sys.exit(__doc__)
    mode, bind, halves, ages, path = argv[1:]
    try:
        tab = lead_table(from_bind(bind, halves, ages, allow))
    except RuleError as e:
        print("KV_PV_ERLEAD FAIL", e)
        return 1
    if mode == "regen":
        json.dump(dict(schema="opentallas.kv_pv_erlead.v1", rule="LEAD = E path - header - command, one per V port", ports=tab),
                  open(path, "w"), indent=1)
        print("KV_PV_ERLEAD regen", {k: (v["LEAD"], v["ADV"]) for k, v in tab.items()},
              "line flops (15 b x (tap bound + 1), DQ 15 / RT 95 bounds):", sum(15 * (15 + 95 + 2 + v["ADV"] - v["LEAD"] + 1) for v in tab.values()))
        return 0
    have = json.load(open(path))["ports"]
    bad = {k: (have.get(k, {}).get("LEAD"), have.get(k, {}).get("ADV"), v["LEAD"], v["ADV"]) for k, v in tab.items()
           if (have.get(k, {}).get("LEAD"), have.get(k, {}).get("ADV")) != (v["LEAD"], v["ADV"])}
    print("KV_PV_ERLEAD check", "PASS" if not bad else f"FAIL (table LEAD, ADV vs bind) {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
