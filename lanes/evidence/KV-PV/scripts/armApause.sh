#!/bin/bash
# armApause.sh stop|cont : SIGSTOP / SIGCONT the EDA tool processes inside MY arm A container (survives the fleet docker unpause)
W=/srv/opentallas-scratch2/claude/KV-PV; sig=STOP; [ "$1" = cont ] && sig=CONT
for c in $(docker ps --format '{{.Names}}' | grep kv3_pv_v12e); do
  m=$(docker inspect $c --format '{{range .Mounts}}{{if eq .Destination "/work"}}{{.Source}}{{end}}{{end}}')
  [ "$m" = $W/ex13/kv3_pv_v12e ] || continue
  [ "$(docker inspect $c --format '{{.State.Paused}}')" = true ] && docker unpause $c >/dev/null
  docker exec $c bash -c "for d in /proc/[0-9]*; do n=\$(cat \$d/comm 2>/dev/null); case \$n in openroad|yosys*|sta) kill -$sig \${d#/proc/} && echo $sig \$n \${d#/proc/};; esac; done; sleep 2; for d in /proc/[0-9]*; do case \$(cat \$d/comm 2>/dev/null) in openroad|yosys*) grep -E '^(State|VmRSS|VmSwap)' \$d/status | tr '\n' ' '; echo;; esac; done"
  if [ $sig = STOP ]; then echo $c > $W/ex13/PAUSED_BY_KVPV; else mv $W/ex13/PAUSED_BY_KVPV $W/ex13/PAUSED_BY_KVPV.resumed 2>/dev/null; fi
done
