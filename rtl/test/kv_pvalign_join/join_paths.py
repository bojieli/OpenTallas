"""Read command/sum/return ages at the real join and compute replay delays."""
from collections import defaultdict
import json
import mmap
import re


def production_join_paths(bind, pipe, *, return_faults=False):
    key=re.compile(rb'"((?:pvw_[01]__u_s\d+_j\.(?:join_go\[0\]|ts[0-3]\[\d+\]))|(?:pvw_[01]__u_ctl\.col_(?:valid|fault)\[\d+\])|(?:native_composite_pv_\w+\.s[01]__bc\[17\]))": \["pin", "([^"]+)", (\d+), false\]')
    depths={}
    sources={}
    with (bind/"bind_sinks.json").open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as data:
        for m in key.finditer(data):
            k,src,d=m.groups()
            k=k.decode()
            depths[k]=int(d)+pipe.get(k,pipe.get(k.split("[")[0],0))
            sources[k]=src.decode()
    paths=defaultdict(list)
    flags={}
    fault_flags={}
    for pair in range(2):
        for j in range(32):
            leaf=f"pvw_{pair}__u_s{j}_j"
            go=depths[leaf+".join_go[0]"]
            sums=[]
            for b in range(8):
                ts=leaf+f".ts{b//2}[{(b%2)*512}]"
                m=re.fullmatch(r"(.*\.s[01])__ts\[0\]",sources[ts])
                assert m, sources[ts]
                bc=m[1]+"__bc[17]"
                assert sources[bc]==f"pvw_{pair}__u_ctl.cmd[25]"
                bank_start = (b % 2) * 512
                for bit in range(512):
                    lane = leaf + f".ts{b//2}[{bank_start+bit}]"
                    assert sources[lane] == f"{m[1]}__ts[{bit}]", lane
                    assert depths[lane] == depths[ts], lane
                sums.append(depths[bc]+depths[ts])
            lowest=min(sums+[go])
            paths[tuple(age-lowest for age in sums+[go])].append(leaf)
            valid=f"pvw_{pair}__u_ctl.col_valid[{j}]"
            assert sources[valid]==leaf+".y_valid[0]"
            flags[leaf]=go+depths[valid]
            if return_faults:
                fault=f"pvw_{pair}__u_ctl.col_fault[{j}]"
                assert sources[fault]==leaf+".fault[0]", sources[fault]
                fault_flags[leaf]=go+depths[fault]
    if return_faults:
        return paths, flags, fault_flags
    return paths,flags
