set -eu
cd /dev/shm/CODEX-L/half_rate
k=../route833/slw_su_c__cl92142dac
f=$(ls "$k"/run/results/asap7/*/base/3_place.sdc)
python3 - "$f" <<'PY'
import re,sys
from pathlib import Path
s=Path(sys.argv[1]).read_text().replace(chr(92)+"\n"," ")
result=[]
counts={}
for line in s.splitlines():
    cmd=line.split(" ",1)[0]
    if cmd=="create_clock":
        assert "-period 833.0000" in line
        assert "-waveform" not in line
        line=line.replace("-period 833.0000","-period 1666.0000")
    elif cmd=="set_max_delay":
        assert re.search(r"\b416\.5000\b",line)
        line=line.replace("416.5000","833.0000")
    elif cmd in ("set_input_delay","set_output_delay") and " -max " in line:
        fields=line.split(" ",2)
        fields[1]=format(2*float(fields[1]),".4f")
        line=" ".join(fields)
    elif cmd=="set_clock_uncertainty" and "-setup " in line:
        line=re.sub(r"-setup [0-9.]+","-setup 60.0000",line)
    else:
        result.append(line)
        continue
    counts[cmd]=counts.get(cmd,0)+1
    result.append(line)
assert len(counts)==5,counts
Path("slow.sdc").write_text("\n".join(result)+"\n")
print(counts)
PY
for corner in TT FF; do
  sed -e 's@read_db .*@read_db /seed.odb@' -e "s@_TT\*@_${corner}*@g" -e "s@_tt.lib@_${corner,,}.lib@g" -e 's@read_sdc .*@read_sdc /out/slow.sdc@' -e '/^set sinkName/,$d' ../paired/probe.tcl > "$corner.tcl"
  printf 'estimate_parasitics -placement\nreport_checks -path_delay %s -digits 3 > /out/%s_checks.txt\n' "$([ "$corner" = TT ] && echo max || echo min)" "$corner" >> "$corner.tcl"
  docker run --rm --user "$(id -u):$(id -g)" --cpus 4 -v "$(realpath "$k"):/kit:ro" -v "$(realpath ../paired/repeat.odb):/seed.odb:ro" -v "$PWD:/out" -w /out openroad/orfs:asap7lock bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 4 -exit /out/$corner.tcl" > "$corner.log" 2>&1
done
