"""Measure exactly the per-master ring polarity substitution on signed Verilog and STA models."""
import json,hashlib,re,collections
from pathlib import Path
d=Path.cwd(); stm=d.parent;lane=stm.parent
targets=json.load(open('selective_inputs.json'))
price=json.load(open('cycle_price.json'))['rows']
expected=json.load(open(stm/'pair/check.json'))['baseline']
def filehash(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
# Net names contain the physical tap clock root and original source pin. Require exact suffix;
# check all selected negative-edge instances whose own ring path/hierarchy matches.

seq = re.compile(rb"^\s*(DFFLQNx\d+_ASAP7_75t_\w+)\s+(\S+)\s+\(")
clk_pin = re.compile(rb"\.CLK\(([^)]+)\)")
clock = re.compile(rb"(?:^|_)fclk_in_(\w+)(?:\[0\])?$")
ring = re.compile(rb"\bu_cland_(\w+)/u_ring\.(\S+)")
adjacent = ("sle_stm_v1__clbe630b9c","x_fe_fw_i")

def inspect(path, selected, master, compact=False):
    before, after = hashlib.sha256(), hashlib.sha256()
    adjacent_before, adjacent_after = hashlib.sha256(), hashlib.sha256()
    named_before, named_after = hashlib.sha256(), hashlib.sha256()
    counts, broad = collections.Counter(), collections.Counter()
    roles, drives = collections.Counter(), collections.Counter()
    unchecked, outside = collections.Counter(), collections.Counter()
    examples, guard_examples = {}, {}
    writer_ids = []
    named_lines = named_size = adjacent_count = adjacent_size = 0
    needle = ("u_bound.u_cland_" + adjacent[1] + "/").encode()
    with path.open("rb") as stream:
        for first in stream:
            lines = [first]
            head = seq.match(first)
            out = first
            if head:
                while not lines[-1].rstrip().endswith(b");"):
                    lines.append(next(stream))
                original = b"".join(lines)
                pin = clk_pin.search(original)
                if not pin:
                    raise ValueError((path,head[2],"missing named CLK"))
                rc, cl = ring.search(head[2]), clock.search(pin[1].strip())
                name = rc[1].decode() if rc else None
                bus = cl[1].decode() if cl else None
                if name in selected and not cl:
                    role = rc[2].split(b".")[0].decode()
                    unchecked[role] += 1
                    guard_examples.setdefault(role, dict(instance=head[2].decode(), clock=pin[1].decode()))
                if bus in selected:
                    if name != bus:
                        outside[head[2].decode()] += 1
                    else:
                        out = first.replace(b"DFFLQN", b"DFFHQN", 1)
                        counts[bus] += 1
                        drives[head[1].decode()] += 1
                        writer_ids.append(head[2])
                        role = "data" if re.search(rb"(?:\.sd_c|\.sd|\.tag|\.tdata)\[",rc[2]) else "write_control"
                        key = f"{bus}/{role}"
                        roles[key] += 1
                        examples.setdefault(key, head[2].decode())
                if name and cl and not name.startswith("monitor_"):
                    broad[name] += 1
                if (master,name) == adjacent and bus == name:
                    adjacent_count += 1
                    adjacent_size += len(original)
                    adjacent_before.update(original)
                    adjacent_after.update(out + b"".join(lines[1:]))
            for i,line in enumerate(lines):
                updated = out if i==0 else line
                before.update(line)
                after.update(updated)
                if master == adjacent[0] and needle in line:
                    named_lines += 1
                    named_size += len(line)
                    named_before.update(line)
                    named_after.update(updated)
    assert all(counts[bus] > 0 for bus in selected)
    assert len(writer_ids) == len(set(writer_ids))
    return dict(before=before.hexdigest(),after_selective=after.hexdigest(),selected_writers=dict(counts),
                broad_writers=dict(broad),drive_strengths=dict(drives),roles=dict(roles),role_examples=examples,
                other_matching_forward_clock=dict(outside),target_ring_negative_flops_without_forward_clock_by_role=dict(unchecked),
                selected_writer_names_sha256=hashlib.sha256(b"\n".join(sorted(writer_ids))).hexdigest(),nonwrite_clock_examples=guard_examples,
                adjacent=dict(count=adjacent_count,bytes=adjacent_size,before=adjacent_before.hexdigest(),after=adjacent_after.hexdigest(),
                              all_ring_named_lines=named_lines,all_ring_named_bytes=named_size,all_ring_named_before=named_before.hexdigest(),
                              all_ring_named_after=named_after.hexdigest()) if adjacent_count else None)

compact={}; physical={}
for t,meta in targets.items():
    bus=set(meta['buses'])
    p=lane/'fast/integrated/parts_alias'/t/'6_final.v'
    v=inspect(p,bus,t,True)
    arm=stm/('fullrefine' if t.startswith('sle_') else 'refine_west')/'parts'/t/'6_final.v'
    v['measured_broad_sha256']=filehash(arm)
    v['identical_to_measured_compact']=(v['after_selective']==v['measured_broad_sha256'])
    compact[t]=v
Path('complete_compact_scope.json').write_text(json.dumps(compact,indent=1)+'\n')
print('compact byte identity', {t:v['identical_to_measured_compact'] for t,v in compact.items()},flush=True)
for t,meta in targets.items():
    p=Path('full')/Path(meta['source']).parent.name/'6_final.v'
    v=inspect(p,set(meta['buses']),t)
    assert v['before']==meta['sha256'],(t,v['before'],meta['sha256'])
    v['record']=meta['record'];physical[t]=v
rows={k:v for k,v in price.items() if v['type'] in targets and v['bus'] in targets[v['type']]['buses']}
mult={t:len({r['dst'] for r in rows.values() if r['type']==t}) for t in targets}
extras=[k for k,v in rows.items() if v['src']+'->'+v['dst']+'/'+v['bus'] not in expected]
summary=dict(target_groups=len(expected),master_ring_keys=sum(len(x['buses']) for x in targets.values()),affected_crossings=len(rows),additional_crossings=extras,master_writers=sum(sum(v['selected_writers'].values()) for v in physical.values()),instantiated_writers=sum(mult[t]*sum(v['selected_writers'].values()) for t,v in physical.items()),full_netlist_master_broad_count=sum(sum(v['broad_writers'].values()) for v in physical.values()),all_compact_models_byte_identical=all(x['identical_to_measured_compact'] for x in compact.values()),scope='full signed routed Verilog input; actual target writer flops identified by receiver ring and forwarded clock net; no plan/kit mutation; no K bound')
summary['compact_and_full_writer_identities_identical'] = all(physical[t]['selected_writer_names_sha256'] == compact[t]['selected_writer_names_sha256'] for t in targets)
Path('complete_scope.json').write_text(json.dumps(dict(summary=summary,full=physical,compact=compact,rows=rows),indent=1)+'\n');print(summary)
