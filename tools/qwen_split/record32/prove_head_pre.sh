#!/bin/bash
# prove_head_pre.sh [--mutate=owner|late]    (S81-RTL-MAIN 2026-12-25)
# qfd_mu_head_context_tx_lctx32p with desc_we bound as the face builds it == qfd_mu_head_context_tx_lctx32: every register next state and every
# output, arbitrary state and inputs (registers exposed and paired by name, one SAT problem).  A mutant must fail.
set -eu
cd "$(dirname "$0")/../../.."
Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}; D=rtl/qwen_split/mu
W=$(mktemp -d "${TMPDIR:-/tmp}/headpre.XXXXXX"); trap 'rm -rf "$W"' EXIT
OWN="descriptor_tag[44:43]==u"; V=descriptor_v
case "${1:-}" in "") ;; --mutate=owner) OWN="descriptor_tag[43:42]==u";; --mutate=valid) V="1'b1";; *) echo "unknown $1"; exit 2;; esac
python3 -I tools/qwen_split/record32/mk_head_pre.py $D/qfd_mu_head_context_tx_lctx32.sv "$W/p.sv"
cmp "$W/p.sv" $D/qfd_mu_head_context_tx_lctx32p.sv || { echo "HEAD_PRE_STALE: regenerate $D/qfd_mu_head_context_tx_lctx32p.sv"; exit 1; }
P="input wire ck,descriptor_v,input wire[58:0]descriptor_tag,input wire[1:0]descriptor_generation,input wire send_slot,input wire[1:0]send_user,
 input wire program_ready,installed_fusedcap,input wire[15:0]program_epoch,input wire[63:0]program_digest,output wire tx_v,output wire[547:0]tx_record,
 output wire fault,input wire[5:0]source_copies,input wire[39:0]rst_leaf,output wire[22:0]tx_v_pub"
C=".ck(ck),.descriptor_v(descriptor_v),.descriptor_tag(descriptor_tag),.descriptor_generation(descriptor_generation),.send_slot(send_slot),.send_user(send_user),
 .program_ready(program_ready),.installed_fusedcap(installed_fusedcap),.program_epoch(program_epoch),.program_digest(program_digest),.tx_v(tx_v),.tx_record(tx_record),
 .fault(fault),.source_copies(source_copies),.rst_leaf(rst_leaf),.tx_v_pub(tx_v_pub)"
python3 -I - "$W" "$D/qfd_mu_head_context_tx_lctx32.sv" "$D/qfd_mu_head_context_tx_lctx32p.sv" <<'PY'
# registers cut open: q free and common, d and reset pin compared per register ID
import re, sys
w = sys.argv[1]; sets = []
for tag, f in zip('gp', sys.argv[2:]):
    t = open(f).read(); ids = []
    def cut(m):
        k = int(m[1]); k = k - 200000 + 900 if k >= 200000 else k          # the tx_v publications have IDs from 200000
        ids.append(k); p = dict(re.findall(r'\.(\w+)\(((?:[^()]|\([^)]*\))*)\)', m[2]))
        return f"assign {p['Q']}=ot_q[{k}];assign ot_d[{k}]={p['D']};assign ot_r[{k}]={p['R']};assign ot_c[{k}]={p['C']};"
    t = re.sub(r'(?:\(\* [^*]*\*\) *)?qfd_headtx32_dff_pn0 #\(\.ID\((\d+)\)\) u_\w+\(([^;]*)\);', cut, t)
    assert 'dff' not in t and max(ids) < 1000
    t, n = re.subn(r'module \w+\(', f'module {tag}_cut(ot_q,ot_d,ot_r,ot_c,', t); assert n == 1
    t = t.replace('input wire [0:0] descriptor_v;', 'input wire[999:0]ot_q;output wire[999:0]ot_d,ot_r,ot_c;\ninput wire [0:0] descriptor_v;')
    un = sorted(set(range(1000)) - set(ids))
    t = t.replace('\nendmodule', '\n' + ''.join(f'assign ot_d[{i}]=1\'b0;assign ot_r[{i}]=1\'b0;assign ot_c[{i}]=1\'b0;' for i in un) + '\nendmodule')
    open(f'{w}/{tag}.sv', 'w').write(t); sets.append(ids)
assert sorted(sets[0]) == sorted(sets[1]) and len(set(sets[0])) == len(sets[0]), 'register sets differ'
print('registers compared', len(sets[0]))
PY
cat > "$W/w.sv" <<V
module gold($P,input wire[999:0]q,output wire[999:0]d,r,c); g_cut u($C,.ot_q(q),.ot_d(d),.ot_r(r),.ot_c(c)); endmodule
module gate($P,input wire[999:0]q,output wire[999:0]d,r,c); wire[11:0]we;
 for(genvar u=0;u<4;u=u+1) assign we[3*u+:3]={3{$V&&($OWN)}};
 p_cut u($C,.desc_we(we),.ot_q(q),.ot_d(d),.ot_r(r),.ot_c(c)); endmodule
V
sed 's/(\* keep_hierarchy="yes" \*)//' $D/qfd_mu_head_context_tx_lctx32_helpers.sv > "$W/h.sv"; sed -i 's/(\* keep_hierarchy="yes" \*)//' "$W/g.sv" "$W/p.sv"
if "$Y" -Q -q -l "$W/log" -p "read_verilog -sv $W/h.sv $W/g.sv $W/p.sv $W/w.sv
 hierarchy -check; proc; miter -equiv -flatten gold gate m; hierarchy -top m; flatten; opt_clean
 select -assert-none t:*dff*; sat -verify -prove trigger 0 -set-def-inputs m" > "$W/out" 2>&1; then echo HEAD_PRE_PROOF_PASS; exit 0; fi
grep -E 'ERROR|FAIL' "$W/log" "$W/out" | head -3; echo HEAD_PRE_PROOF_FAIL; exit 1
