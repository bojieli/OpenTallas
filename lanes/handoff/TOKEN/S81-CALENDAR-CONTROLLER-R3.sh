#!/bin/bash
set -euo pipefail
here=$(dirname "$(readlink -f "$0")")
root=/srv/opentallas-scratch2/claude
receipt="$root/S81-FORMG2/formg2f_col3pg_25fb_gate/ROW-READY.json"
base=physical/die_plan/s81/plan_s81_formG2f_col3pg_25fb_1201.json
exec 9>"$here/current_source_gate.lock"
flock -n 9
deadline=$((SECONDS+43200))
prior=""
while ((SECONDS<deadline)); do
    if [[ -s "$receipt" ]]; then
        verdict=$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["verdict"])' "$receipt")
        if [[ "$verdict" != READY ]]; then
            printf 'FormG2f whole source gate terminal %s; %s\n' "$verdict" "$receipt"
            exit 1
        fi
    fi
    if state=$(bash "$here/current_base.sh"); then
        read -r enabled plan_sha plan src rt <<<"$state"
        if [[ "$state" != "$prior" ]]; then
            printf '%s active S81 %s\n' "$(date -u +%FT%TZ)" "$state"
            prior="$state"
        fi
        if [[ "$enabled" == True && "$src" == "$root/S81-INT-R3/formG/"* && "$plan" == "$src/$base" &&
              -s "$receipt" && -s "$src/.src-manifest.sha256" && -s "$plan" &&
              "$(readlink "$root/rt/current")" == "$rt" ]]; then
            read -r ready_sha ready_rt < <(python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d["plan"]["sha256"],d["rt"]["sha"])' "$receipt")
            if [[ "$rt" != "$ready_rt" || "$plan_sha" != "$ready_sha" || "$(sha256sum "$plan" | cut -d' ' -f1)" != "$ready_sha" ]]; then
                sleep 30
                continue
            fi
            # The worker repeats these checks after queue admission. Monitor
            # the admitted or waiting client as well, including runtime drift.
            env OT_LANE=TOKEN "$HOME/.local/bin/ot-run" --die --mem 160 --threads 12 --disk 95 \
                --hosts epyc8 --dir "$here" -- bash "$here/run_current_source_gate_r3.sh" "$plan_sha" "$rt" "$src" &
            child=$!
            stop_owned_client() {
                if kill -0 "$child" 2>/dev/null; then
                    "$HOME/.local/bin/ot-run" --cancel "$child" || kill -TERM "$child"
                fi
            }
            trap 'stop_owned_client; exit 143' TERM INT
            while kill -0 "$child" 2>/dev/null; do
                if now=$(bash "$here/current_base.sh") && [[ "$now" != "$state" ]]; then
                    echo "Exact S81 base or promoted runtime changed; retiring owned stock source gate client $child"
                    stop_owned_client
                    wait "$child" || true
                    trap - TERM INT
                    child=""
                    break
                fi
                sleep 30
            done
            if [[ -z "$child" ]]; then
                continue
            fi
            wait "$child"
            exit $?
        fi
    fi
    sleep 55
done
echo "Timed out before matching sealed live FormG2f+COL3; no source gate launched" >&2
exit 1
