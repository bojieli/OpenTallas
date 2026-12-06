"""Exercise join-local added stages and result-header lane deltas at receiver boundaries."""
from pathlib import Path
from collections import defaultdict
import argparse
import hashlib
import json
import subprocess
from join_paths import production_join_paths


def run(*cmd):
    return subprocess.check_output(cmd, text=True)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def profiles(bind):
    p = json.loads((bind / "bind_core_input_pipe.json").read_text())
    groups = json.loads((bind / "bus_groups.json").read_text())["landing"]
    joins = defaultdict(list)
    headers = defaultdict(list)
    for pair in range(2):
        for join in range(32):
            leaf = f"pvw_{pair}__u_s{join}_j"
            depths = []
            for bank in range(8):
                key = f"{leaf}.ts{bank//2}"
                start = 512*(bank%2)
                depth, = {p.get(f"{key}[{k}]", p.get(key, 0)) for k in range(start,start+512)}
                depths.append(depth)
            go = leaf+".join_go"
            depths.append(p.get(go+"[0]",p.get(go,0)))
            joins[tuple(depths)].append(leaf)
        leaf = f"pvw_{pair}__u_RH_r0"
        ports = {}
        for group in groups:
            if group["sink"] != leaf:
                continue
            for row in group["members"]:
                ports[row["sink_port"]] = row["landed_stages"]-row["asbuilt_stages"]
        for port in ("a0", "a1"):
            assert ports[port] == ports[port+"t"] == ports[port+"v"]
        headers[tuple(ports[k] for k in ("a0","a1","b0","b1"))].append(leaf)
    observed,flags=production_join_paths(bind,p)
    return {"join":joins,"header":headers,"production_join":observed},flags


def scores(ref,obs,shift):
    obs = {edge-shift:word for edge,word in obs.items()}
    return {"observations":len(obs),"valid_edges":len(ref.keys()^obs.keys()),
            "bad_words":sum(ref[edge]!=obs[edge] for edge in ref.keys()&obs.keys())}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bind",type=Path)
    parser.add_argument("out",type=Path)
    parser.add_argument("--held-join", action="store_true",
                        help="retain sum pipes and repair the join-go and controller return flags only")
    args=parser.parse_args()
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    tb=Path(__file__).resolve().parent
    repo=Path(run("git","-C",str(tb),"rev-parse","--show-toplevel").strip())
    recorded=json.loads((args.bind/"bind_sources.json").read_text())["sha256"]
    def source(path,pinned=False):
        data=subprocess.check_output(["git","-C",repo,"show",f"HEAD:{path}"])
        if pinned:
            digest,={v for k,v in recorded.items() if k.endswith("/"+path)}
            assert digest==sha(data),(path,digest,sha(data))
        target=out/Path(path).name
        target.write_bytes(data)
        return target
    design={"header":[source("rtl/qwen_sys/split_20261014/qkd_pv_rtrunk.sv",True)],
            "join":[source("rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_pair.sv",True)]
                    +[source("rtl/hdc/"+n+".sv") for n in
                      ("ot_hdc_fp32_add_lat","ot_hdc_fastfp","ot_hdc_prefix")]}
    results={}
    if args.held_join:
        pipe = json.loads((args.bind / "bind_core_input_pipe.json").read_text())
        paths, flags, fault_flags = production_join_paths(args.bind, pipe, return_faults=True)
        tests = {"production_join": paths}
    else:
        tests,flags=profiles(args.bind)
    results["go_plus_return_by_leaf"]=flags
    go_pads = {}
    for name,items in tests.items():
        kind="join" if name=="production_join" else name
        binary=out/name
        run("iverilog","-g2012","-s","tb_"+kind,"-o",binary,tb/("tb_"+kind+".sv"),*design[kind])
        cache={}
        def replay(depth):
            if depth not in cache:
                mask=sum(d<<(4*i) for i,d in enumerate(depth))
                raw=run("vvp",binary,f"+depth={mask:x}")
                (out/f"{kind}-{mask:x}.log").write_text(raw)
                rows=[line.split() for line in raw.splitlines() if line.startswith("Y ")]
                cache[depth]={int(row[1]):" ".join(row[2:]) for row in rows}
            return cache[depth]
        width=9 if kind=="join" else 4
        ref=replay((0,)*width)
        assert len(ref)==(4 if kind=="join" else 32)
        assert all("x" not in value.lower() for value in ref.values())
        result=[]
        for depth,names in items.items():
            shift=depth[-1] if kind=="join" else max(depth)
            actual=scores(ref,replay(depth),shift)
            high=max(depth)
            fixed=scores(ref,replay((high,)*width),high)
            assert fixed["valid_edges"]==fixed["bad_words"]==0
            item = dict(depth=depth, names=names, shift=shift, actual=actual,
                        fixed_common_stage=high, fixed=fixed)
            if args.held_join:
                # The held tree sum for bank b must arrive by its first
                # operand slot (go + 1 + b // 2). No early-sum delay is needed.
                added = max(0, *(d - shift - (1 + b // 2) for b, d in enumerate(depth[:-1])))
                fixed_depth = (*depth[:-1], shift + added)
                held = scores(ref, replay(fixed_depth), shift + added)
                assert held["valid_edges"] == held["bad_words"] == 0
                item.update(held_go_add=added, held_exact=held)
                if added:
                    mutant_depth = (*depth[:-1], shift + added - 1)
                    bad = scores(ref, replay(mutant_depth), shift + added - 1)
                    assert bad["valid_edges"] or bad["bad_words"]
                    item["one_stage_early_go_mutant"] = bad
                for leaf in names:
                    go_pads[leaf] = added
            result.append(item)
        mutant=(3,)+(0,)*(width-1)
        negative=scores(ref,replay(mutant),0)
        assert negative["valid_edges"] or negative["bad_words"]
        results[name]=dict(profiles=result,negative=negative,reference_count=len(ref))
    for name in ("bind_core_input_pipe.json","bus_groups.json","bind_sources.json"):
        results[name]=sha((args.bind/name).read_bytes())
    if args.held_join:
        assert len(go_pads) == 64 and sum(go_pads.values()) > 0
        target = max(age + go_pads[leaf] for table in (flags, fault_flags) for leaf, age in table.items())
        intervals = []
        for leaf, added in sorted(go_pads.items()):
            if added:
                intervals.append([leaf, "join_go", 0, 0, added])
            pair, column = leaf.split("__u_s")
            index = int(column.removesuffix("_j"))
            for port, table in (("col_valid", flags), ("col_fault", fault_flags)):
                delta = target - table[leaf] - added
                if delta:
                    intervals.append([pair + "__u_ctl", port, index, index, delta])
        provenance = json.loads((args.bind / "provenance_bind.json").read_text())["provenance"]
        receipt = {
            "plan_sha256": provenance["plan_sha256"],
            "input_sha256": {name: results[name] for name in
                             ("bind_core_input_pipe.json", "bus_groups.json", "bind_sources.json")},
            "go_pad_cycles": go_pads,
            "go_plus_return_cycles": target,
            "fields": ["instance", "port", "lo", "hi", "additional_cycles"],
            "intervals": intervals,
            "added_register_bits": sum(row[-1] for row in intervals),
        }
        (out / "held_join_rows.json").write_text(json.dumps(receipt, indent=2) + "\n")
    (out/"verdict.json").write_text(json.dumps(results,indent=2)+"\n")


if __name__=="__main__":
    main()
