"""Extract PV V, command and header transport, including same-partition V edges."""
import argparse
import collections
import itertools
import json
import re
from pathlib import Path


def extract(bind):
    def read(name):
        return json.loads((bind / name).read_bytes())

    groups = read("bus_groups.json")
    pipe = read("bind_core_input_pipe.json")
    parts = {v: k.split(".")[0] for k, v in read("bind_names.json").items()}
    sinks = read("bind_sinks.json")
    members = {}
    for g in groups["landing"]:
        for m in g["members"]:
            port = m["sink_port"]
            if port not in {"in_valid", "in_t", "s0__pv2", "s1__pv2", "s0__bc", "s1__bc"}:
                continue
            for lo, hi in m["sink_bits"]:
                for i in range(lo, hi + 1):
                    k = f"{g['sink']}.{port}[{i}]"
                    assert k not in members
                    members[k] = m

    # _desc_json records crossing transport after landing, and local transport
    # after any INNER resize. This receiver has no such resizes. Refuse a
    # different bind until its original local stages are read from those rows.
    for m in groups.get("internal", []):
        if m["sink"].startswith("native_composite_pv_"):
            assert m["sink_port"] not in ("s0__pv2", "s1__pv2", "s0__bc", "s1__bc")
        if m["sink"] in ("pvw_0__u_ctl", "pvw_1__u_ctl"):
            assert m["sink_port"] not in ("in_t", "in_valid")

    def depths(pin):
        kind, src, landed, glue = sinks[pin]
        assert kind == "pin" and not glue
        source = src.split("[")[0]
        extra = pipe.get(pin, pipe.get(pin.split("[")[0], 0))
        intra = parts[source.split(".")[0]] == parts[pin.split(".")[0]]
        m = members.get(pin)
        if intra:
            assert m is None
            asb = landed
        else:
            assert m and m["source"] == source and m["landed_stages"] == landed, (pin, m, landed)
            asb = m["asbuilt_stages"]
        return source, asb, landed + extra, extra, intra

    hdr = collections.defaultdict(set)
    cmd = collections.defaultdict(set)
    vv = collections.defaultdict(list)
    for pin in sinks:
        if not pin.startswith(("native_composite_pv_", "pvw_0__u_ctl.", "pvw_1__u_ctl.")):
            continue
        stem, bit = pin.rsplit("[", 1)
        inst, port = stem.split(".")
        if re.fullmatch(r"pvw_[01]__u_ctl", inst) and port in ("in_valid", "in_t"):
            src, asb, land, _, _ = depths(pin)
            hdr[(inst, src.split(".")[0])].add((asb, land))
        if not inst.startswith("native_composite_pv_"):
            continue
        if port in ("s0__bc", "s1__bc"):
            src, asb, land, _, _ = depths(pin)
            cmd[(inst, port[:2])].add((src, asb, land))
        if port in ("s0__pv2", "s1__pv2"):
            vv[(inst,port)].append((int(bit[:-1]), depths(pin)))

    rows = []
    for (inst, port), bits in sorted(vv.items()):
        cm, = cmd[(inst,port[:2])]
        ctl, ac, lc = cm
        bank_bits = sorted(bits)
        assert [i for i, _ in bank_bits] == list(range(256))
        for (src,av,lv,pv,intra), group in itertools.groupby(bank_bits, key=lambda item:item[1]):
            ids = [i for i,_ in group]
            head, = hdr[ctl.split(".")[0],src.split(".")[0]]
            ah, lh = head
            rows.append(dict(sink=inst, port=port, lo=ids[0], hi=ids[-1], source=src, asb_v=av, land_v=lv,
                             pipe_v=pv, intra=intra, asb_c=ac, land_c=lc, asb_h=ah, land_h=lh,
                             vdh=(lv-av)-(lc-ac)-(lh-ah)))
    assert len(vv) == 512 and len(hdr) == 16
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bind", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    rows = extract(args.bind)
    args.out.write_text(json.dumps(rows, indent=1) + "\n")
    print(args.out, len(rows), collections.Counter((r["intra"],r["vdh"]) for r in rows))
