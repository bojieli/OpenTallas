#!/bin/bash
# stop the vfix chain once 4_cts.odb exists: no routing on the superseded stack14
until ls /srv/opentallas-scratch2/claude/KV-PV/vfix/kv3_pv_v12e/run/results/asap7/*/base/4_cts.odb >/dev/null 2>&1; do systemctl --user is-active -q kvpv-vfix || exit 0; sleep 20; done
sleep 60; bash /home/ubuntu/tmp/kv-pv/stopmine.sh /srv/opentallas-scratch2/claude/KV-PV/vfix/kv3_pv_v12e kvpv-vfix kvpv-vfix-bf
