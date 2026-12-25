#!/bin/bash
set -u
D=/srv/opentallas-scratch2/claude/KV-BOOT-R5F; R=$D/root; cd $R
set -a; . $D/img/compile.env; set +a
export OT_KV_CORE_SPLITS=/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_c3_pub_current_1201/physical/die_plan/qwen_kvsys/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json
export PYTHONDONTWRITEBYTECODE=1 PATH=$HOME/.local/opentallas-tools/bin:$PATH
PLAN=$OT_KV_PLAN_JSON
A="--ages $D/img/prep/die_ages_bound_padded.json --rs $D/img/prep/relay_stages_bound.json --mu --native-contract results/rtl/native_die_cfg_contract_1713/contract.json --capability 1"
python3 $D/check_pc_group_mixed.py --root $R --plan $PLAN --work $D/golden -- $A > $D/golden.json 2> $D/golden.err; echo golden rc=$?
python3 $D/check_pc_group_mixed.py --root $R --plan $PLAN --work $D/mut --mutate no-pad -- $A > $D/mutation.json 2> $D/mutation.err; echo mutation rc=$?
(cd $D/golden/mixed && sha256sum target*.hex boot_bundle.json) > $D/mixed.sha; (cd $D/img/cmp_mu833 && sha256sum target*.hex boot_bundle.json) | diff - $D/mixed.sha && echo IMAGE-REPRODUCED-BY-CHECK
head -c 2500 $D/golden.json; echo; python3 -c "
import json;j=json.load(open('$D/mutation.json'));print({k:j[k] for k in ('verdict','checked','failures','first')})"
tail -3 $D/golden.err
