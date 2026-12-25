"""Apply the common-target E retiming to an emitted V-aligned bank RTL overlay.

On every bank, read back the port wiring in the candidate and use those exact
cell parameters in the timing/identity fixture. The stimulus enters at the
bank boundary after the earlier V correction and before the candidate cells.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

BANK = re.compile(r"    // as-built (native_composite_pv_\w+)\n    kv3_pv_pair (\w+) \(\n(.*?)\n    \);", re.S)
CELL = re.compile(r"kv_pv_e_align #\(\.TARGET\((\d+)\),\.LO_PAD\((\d+)\),\.HI_PAD\((\d+)\)\) (\w+)")
FIELDS = [("pv2", "v", 256), ("bc", "bc", 23), ("bcx", "bcx", 6), ("pe2", "e", 32)]


def attach(match, phase, target, seen):
    sink, inst, body = match.groups()
    before = []
    for half in ("s0", "s1"):
        key = f"{sink}.{half}__pe2"
        if key in seen:
            raise ValueError(f"repeated receiver {key}")
        seen.add(key)
        lo, hi = phase[key]
        stem = f"ec_{inst}_{half}"
        ins = [".clk(clk)"]
        outs = []
        for port, name, bits in FIELDS:
            pin = re.compile(r"(        \."+half+"__"+port+r"\()([^\n]+?)(\),?)(?=\n|$)")
            m, = pin.finditer(body)
            net = stem+"_"+name
            before.append(f"    wire [{bits-1}:0] {net};")
            ins.append(f".{name}({m[2]})")
            outs.append(f".{name}o({net})")
            body = body[:m.start(2)]+net+body[m.end(2):]
        params = f".TARGET({target}),.LO_PAD({target-lo}),.HI_PAD({target-hi})"
        before.append(f"    kv_pv_e_align #({params}) {stem}("+", ".join(ins+outs)+");")
    return "\n".join(before)+"\n"+match[0].replace(match[3],body)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("bind","overlay","phase","out"):
        p.add_argument(key,type=Path)
    a=p.parse_args()
    here=Path(__file__).resolve().parent
    phase=json.loads(a.phase.read_text())
    target=max(max(v) for v in phase.values())
    assert len(phase)==512
    a.out.mkdir(parents=True,exist_ok=False)
    src_cell=a.out/"kv_pv_e_align.sv"
    shutil.copyfile(here/"kv_pv_e_align.sv",src_cell)
    cells=a.bind/"rtl/bind_cells.sv"
    seen=set()
    lines=[]
    manifest=[]
    for raw in sorted((a.bind/"rtl").glob("kv3_pv*.sv")):
        source=a.overlay/raw.name
        if not source.exists():
            source=raw
        content=source.read_text()
        candidate=BANK.sub(lambda m:attach(m,phase,target,seen),content)
        if candidate==content:
            continue
        out=a.out/raw.name
        out.write_text(candidate)
        emitted=out.read_text()
        devices={name:(int(t),int(l),int(h)) for t,l,h,name in CELL.findall(emitted)}
        count=0
        for bank in BANK.finditer(emitted):
            sink,inst,body=bank.groups()
            for half in ("s0","s1"):
                key=f"{sink}.{half}__pe2"
                stem=f"ec_{inst}_{half}"
                for port,name,_ in FIELDS:
                    if f".{half}__{port}({stem}_{name})" not in body:
                        raise ValueError(f"unbound {key} {port}")
                t,l,h=devices[stem]
                lo,hi=phase[key]
                assert (t,l,h)==(target,target-lo,target-hi)
                i=len(lines)
                lines.append(f"trial #(.ID({i}),.T({t}),.L({l}),.H({h}),.S0({lo}),.S1({hi})) u{i}(clk,tick);")
                count+=1
        assert count==len(devices)
        manifest.append({"file":out.name,"input_sha256":sha(source),"sha256":sha(out),"receivers":count})
    if seen!=set(phase) or len(lines)!=512:
        raise ValueError(f"missing receiver {len(lines)}")
    (a.out/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    bench=(here/"tb_group.sv").read_text().replace("// BANK_TRIALS","\n".join(lines)).replace("TARGET_FOR_RUN",str(target))
    tb=a.out/"group.sv"
    tb.write_text(bench)
    binary=a.out/"group.vvp"
    subprocess.run(["iverilog","-g2012","-s","tb","-o",str(binary),str(cells),str(src_cell),str(tb)],check=True)
    subprocess.run(["vvp",str(binary)],check=True)
    print(f"overlay {len(lines)} banks / {len(manifest)} partitions, target {target}, sha256 {sha(a.out/'manifest.json')}")


if __name__=="__main__":
    main()
