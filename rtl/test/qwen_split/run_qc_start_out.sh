#!/bin/bash
# START source bench.  usage: run_qc_start_out.sh OUTDIR [ROOT]   needs verilator 5; exit 0 only if the good runs PASS and every mutant FAILs
set -eu
OUT=$(mkdir -p "$1" && readlink -f "$1"); H=$(cd "$(dirname "$0")" && pwd); R=${2:-$(cd "$H/../../.." && pwd)}; V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
rm -rf "$OUT/face"; python3 "$R/physical/die_plan/qwen_compute/plan_of_record/rtl_repair_glue/mk_glue_start_out.py" "$OUT/face"
python3 - "$R" "$OUT" <<'PY'
import re,sys,os
R,O=sys.argv[1:]
f=O+"/face/qfd_sys_face_lctx3_wrapped.sv"; t=re.sub(r"//[^\n]*","",open(f).read())
head=re.search(r"\) \((ck, rst_n,.*?)\);",t,re.S).group(1); names=[x.strip() for x in head.split(",")]
con={"ck":"ck","rst_n":"rst_n","fault":"face_fault","d2d_epoch_abort":"abort","boot_ok_o":"boot_ok"}
out=[]
for n in names:
    d=re.search(r"^\s*(input|output)\s+(?:wire\s+|reg\s+)?(\[[^\]]+\]\s*)?"+re.escape(n)+r"\s*;",t,re.M); assert d,n
    out.append(".%s(%s)"%(n,con.get(n,"'0" if d.group(1)=="input" else "")))
open(O+"/face_inst.svh","w").write("qfd_sys_face_lctx3_wrapped #(.DQ_COPIES(1), .L_CONTEXTS(1)) u_dut (%s);\n"%", ".join(out))
# sources: the closure of the instantiated modules, first definition under rtl/
idx={}
for d,_,fs in sorted(os.walk(R+"/rtl")):
    if "/test" in d: continue
    for x in sorted(fs):
        if x.endswith((".sv",".v")):
            for m in re.findall(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+(\w+)",open(d+"/"+x,errors="replace").read(),re.M): idx.setdefault(m,[]).append(d+"/"+x)
for r in ("physical/asap7_memory_macros",):
    for d,_,fs in sorted(os.walk(R+"/"+r)):
        for x in sorted(fs):
            if x.endswith(".v"):
                for m in re.findall(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+(\w+)",open(d+"/"+x,errors="replace").read(),re.M): idx.setdefault(m,[]).append(d+"/"+x)
for n in ("core","wrapped"): idx["qfd_sys_face_lctx3_"+n]=[O+"/face/qfd_sys_face_lctx3_%s.sv"%n]     # the counted face + boot_ok_o
files,todo,done=[],["qfd_sys_face_lctx3_wrapped","ot_qc_start_out"],{"ot_rom_4096x72_m8"}
pref=lambda c:sorted(c,key=lambda p:("/qwen_split/" not in p,"/qwen_sys/" not in p,p))[0]
while todo:
    m=todo.pop()
    if m in done or m not in idx: continue
    done.add(m); p=pref(idx[m])
    if p not in files: files.append(p)
    s=re.sub(r"//[^\n]*","",open(p,errors="replace").read()); done|=set(re.findall(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+(\w+)",s,re.M))
    todo+=[x for x in set(re.findall(r"\b([a-zA-Z_]\w*)\s*(?:#\s*\(|\s\w+\s*\()",s)) if x in idx and x not in done]
open(O+"/files.f","w").write("\n".join(files)+"\n"); print(len(files),"source files")
PY
"$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-TIMESCALEMOD '-DCORE=u_dut.u_ot_pr_core' -I"$OUT" -I"$R/rtl/qwen_sys/d2d_static_20261015" -I"$R/rtl/qwen_split" -j 4 --Mdir "$OUT/obj" --top-module tb_qc_start_out -o sim "$H/tb_qc_start_out.sv" -f "$OUT/files.f" > "$OUT/build.log" 2>&1 || { grep -m12 "%Error" "$OUT/build.log"; exit 2; }
rc=0
while read -r MODE MUT WANT; do
    "$OUT/obj/sim" +MODE=$MODE +MUT=$MUT > "$OUT/run_${MODE}_$MUT.log" 2>&1 || true
    L=$(grep -E "^QC_START_" "$OUT/run_${MODE}_$MUT.log" | tail -1); echo "$L (want $WANT)"; grep -h "^INFO" "$OUT/run_${MODE}_$MUT.log" | head -2 || true
    case "$L" in QC_START_$WANT*) ;; *) rc=1;; esac
done <<'T'
0 0 PASS
1 0 PASS
2 0 PASS
0 1 FAIL
0 2 FAIL
1 3 FAIL
0 4 FAIL
T
exit $rc
