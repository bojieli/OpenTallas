#!/bin/bash
# svcrtl_deadin_other.sh TREE ASBUILT OUTDIR [BASE_PROOF]    (SVC-RTL 12-25)  Dead-input proof for the binds of all types that are NOT service types.
# All declarations of the base proof named in ASBUILT are proven anew on the sources of TREE under exactly ASBUILT's define list.
# Writes OUTDIR/proof.json and OUTDIR/plan_entries.tsv (the plan's dead_inputs entries to repoint).  Changes neither plan nor as-built.
set -eu
D=$(dirname "$(realpath "$0")"); E=$(realpath "$1"); M=$(realpath "$2"); O=$(realpath -m "$3")
Y=${YOSYS:-$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys}; [ -x "$Y" ] || { echo "no yosys 0.68 at $Y"; exit 2; }
[ ! -e "$O/proof.json" ] || { echo "exists already: $O/proof.json"; exit 2; }
mkdir -p "$O"; W=$(mktemp -d /dev/shm/svcrtl_deadin.XXXX); trap 'rm -rf -- "$W"' EXIT
python3 -I -c 'import json,sys
d=json.load(open(sys.argv[1])); p=d["dead_input_proofs"]; assert len(p)==1,p
print(p[0]); print(d["defines"][0])' "$M" > "$W/args"
{ read -r OLD; read -r DEF; } < "$W/args"; OLD=${4:-$OLD}; [ -s "$E/$OLD" ] || { echo "no base proof $E/$OLD (4th argument: its path in the tree)"; exit 2; }      # one --define already in the list makes the tool write the as-built's list into the proof
YOSYS=$Y PYTHONDONTWRITEBYTECODE=1 python3 - "$D" "$E/$OLD" "$M" "$E" "$W/old.json" <<'P0'     # parameters the modules gained since the base proof
import json,sys; sys.path.insert(0,sys.argv[1]); from complete_params import complete
o=json.load(open(sys.argv[2])); print('parameters added:',' '.join(complete(o['declarations'],sys.argv[4],json.load(open(sys.argv[3]))['defines'])) or 'none'); json.dump(o,open(sys.argv[5],'w'),indent=1)
P0
PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT=$E python3 "$D/dead_inputs_reprove.py" --root "$E" --proof "$W/old.json" --manifest "$M" --out "$O/proof.json" --define "$DEF" \
  --workdir "$W/r" --yosys "sed -i 's#/w/#{dir}/#g' {dir}/run.ys && $Y -Q -T -s {dir}/run.ys" > "$W/log" 2>&1 || { tail -5 "$W/log" | cut -c1-600; exit 1; }
python3 -I - "$M" "$O" "$W/old.json" "$OLD" <<'P'
import json,sys
m,o,old,rel=json.load(open(sys.argv[1])),sys.argv[2],json.load(open(sys.argv[3])),sys.argv[4]
n=json.load(open(o+'/proof.json'))
strip=lambda p:[{k:v for k,v in d.items() if k!='module_sha256'} for d in p['declarations']]
assert n['verdict']=='PASS' and n['defines']==m['defines'], 'verdict or define list'
assert strip(n)==strip(old), 'ports or parameters differ from the base proof'
assert [d['module'] for d in n['dependency_modules']]==[d['module'] for d in old['dependency_modules']]
with open(o+'/plan_entries.tsv','w') as f:
    f.write('partition_type\tmodule\tparameters\told_module_sha256\tnew_module_sha256\told_proof\n')
    for a,b in zip(old['declarations'],n['declarations']):
        f.write('\t'.join([a['partition_type'],a['module'],json.dumps(a.get('parameters',{}),sort_keys=True),a['module_sha256'],b['module_sha256'],rel])+'\n')
seen=sorted({(d['module'],d['module_sha256'][:12]) for d in n['declarations']+n['dependency_modules']})
print('DEADIN_OTHER PASS',len(n['declarations']),'declarations',len(n['defines']),'defines',seen)
P
sha256sum "$O/proof.json" "$O/plan_entries.tsv"
